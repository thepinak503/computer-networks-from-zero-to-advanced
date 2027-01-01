[Home](../../README.md)
> [Module 16: Advanced Networking Concepts](../README.md)
> DPDK High Performance Networking

[← Previous Topic](../04-ebpf-xdp-networking/README.md)
[Module Index](../README.md)
[Next Topic →](../06-linux-kernel-networking/README.md)

---

# DPDK High Performance Networking

**DPDK (Data Plane Development Kit)** provides userspace libraries and drivers for fast packet processing, bypassing kernel networking stack for deterministic low-latency, high-throughput performance.

## Learning Objectives

- [ ] Understand DPDK architecture: EAL, PMD, mempool, ring, rte_flow
- [ ] Configure hugepages, NUMA affinity, CPU isolation
- [ ] Build packet processing pipelines: L2/L3 forwarding, NAT, LB, IPsec
- [ ] Use rte_flow for hardware-accelerated classification
- [ ] Integrate with control plane and orchestration (K8s, VPP)

---

## DPDK Architecture

```mermaid
graph TD
    A[Application] --> B[EAL: Environment Abstraction Layer]
    B --> C[PMD: Poll Mode Drivers]
    B --> D[Mempool]
    B --> E[Ring]
    B --> F[Mbuf]
    B --> G[rte_flow]
    B --> H[Cryptodev]
    B --> I[Eventdev]
    
    C --> J[NIC: ixgbe, i40e, mlx5, vfio-pci]
    C --> K[Vhost: virtio, vhost-user]
    C --> L[PCAP: pcap, af_packet]
    
    style B fill:#fff3e0
    style C fill:#e3f2fd
```

### Core Libraries

| Library | Purpose | Key Structures |
|---------|---------|----------------|
| **EAL** | Environment setup | `rte_eal_init`, `rte_lcore_id` |
| **Mempool** | Object caches | `rte_mempool`, `rte_pktmbuf_pool_create` |
| **Mbuf** | Packet buffers | `rte_mbuf`, headroom, data, refcnt |
| **Ring** | Lockless queues | `rte_ring`, SP/SC, MP/MC |
| **PMD** | NIC drivers | `rte_eth_dev`, RX/TX queues |
| **rte_flow** | Flow classification | `rte_flow`, pattern, actions |
| **Cryptodev** | Crypto offload | `rte_cryptodev`, sessions |
| **Eventdev** | Event scheduling | `rte_eventdev`, ports, queues |

---

## DPDK Application Structure

```c
#include <rte_eal.h>
#include <rte_ethdev.h>
#include <rte_mbuf.h>
#include <rte_mempool.h>
#include <rte_ring.h>

#define NUM_MBUFS 8191
#define MBUF_CACHE_SIZE 250
#define BURST_SIZE 32

struct rte_mempool *mbuf_pool;
struct rte_ring *worker_ring;

int main(int argc, char **argv) {
    // 1. Initialize EAL
    int ret = rte_eal_init(argc, argv);
    if (ret < 0) rte_exit(EXIT_FAILURE, "EAL init failed\n");
    argc -= ret; argv += ret;
    
    // 2. Create mempool
    mbuf_pool = rte_pktmbuf_pool_create("MBUF_POOL", NUM_MBUFS,
        MBUF_CACHE_SIZE, 0, RTE_MBUF_DEFAULT_BUF_SIZE, rte_socket_id());
    
    // 3. Initialize ports
    init_port(0);  // Port 0
    init_port(1);  // Port 1
    
    // 4. Launch workers on lcores
    RTE_LCORE_FOREACH_WORKER(lcore_id) {
        rte_eal_remote_launch(packet_worker, NULL, lcore_id);
    }
    
    // 5. Main thread can also process
    packet_worker(NULL);
    
    return 0;
}

static void init_port(uint16_t port_id) {
    struct rte_eth_conf port_conf = { 0 };
    port_conf.rxmode.mq_mode = RTE_ETH_MQ_RX_RSS;
    port_conf.rx_adv_conf.rss_conf.rss_hf = RTE_ETH_RSS_IP | RTE_ETH_RSS_TCP | RTE_ETH_RSS_UDP;
    
    rte_eth_dev_configure(port_id, 1, 1, &port_conf);
    rte_eth_rx_queue_setup(port_id, 0, 1024, rte_eth_dev_socket_id(port_id), NULL, mbuf_pool);
    rte_eth_tx_queue_setup(port_id, 0, 1024, rte_eth_dev_socket_id(port_id), NULL);
    rte_eth_dev_start(port_id);
    rte_eth_promiscuous_enable(port_id);
}

static int packet_worker(void *arg) {
    struct rte_mbuf *pkts[BURST_SIZE];
    
    while (!force_quit) {
        // RX burst
        uint16_t nb_rx = rte_eth_rx_burst(0, 0, pkts, BURST_SIZE);
        
        // Process packets
        for (int i = 0; i < nb_rx; i++) {
            process_packet(pkts[i]);
        }
        
        // TX burst
        uint16_t nb_tx = rte_eth_tx_burst(1, 0, pkts, nb_rx);
        
        // Free unsent
        for (int i = nb_tx; i < nb_rx; i++) {
            rte_pktmbuf_free(pkts[i]);
        }
    }
    return 0;
}
```

---

## rte_flow: Hardware Flow Classification

```mermaid
graph LR
    A[Pattern: Match Fields] --> B[rte_flow]
    B --> C[Actions: Modify/Forward]
    
    A --> A1[ETH: src/dst MAC, type]
    A --> A2[VLAN: ID, PCP]
    A --> A3[IPv4/IPv6: src/dst, proto, DSCP]
    A --> A4[TCP/UDP: src/dst port, flags]
    A --> A5[GTP: TEID]
    A --> A6[ESP: SPI]
    
    C --> C1[QUEUE: RSS queue]
    C --> C2[DROP]
    C --> C3[PASSTHRU]
    C --> C4[MARK: flow ID]
    C --> C5[COUNT: stats]
    C --> C6[MODIFY: header fields]
    C --> C7[ENCAP/DECAP: VXLAN, GTP]
    C --> C8[JUMP: flow table]
```

### rte_flow Example: 5-Tuple Redirect

```c
struct rte_flow_attr attr = {
    .group = 0,
    .priority = 10,
    .ingress = 1,
};

struct rte_flow_item pattern[] = {
    { .type = RTE_FLOW_ITEM_TYPE_ETH },
    { .type = RTE_FLOW_ITEM_TYPE_IPV4,
      .spec = &(struct rte_flow_item_ipv4){
        .hdr = {
          .src_addr = rte_cpu_to_be_32(0xC0A80101),  // 192.168.1.1
          .dst_addr = rte_cpu_to_be_32(0xC0A80102),  // 192.168.1.2
          .next_proto_id = IPPROTO_TCP,
        },
      },
    },
    { .type = RTE_FLOW_ITEM_TYPE_TCP,
      .spec = &(struct rte_flow_item_tcp){
        .hdr = {
          .src_port = rte_cpu_to_be_16(12345),
          .dst_port = rte_cpu_to_be_16(80),
        },
      },
    },
    { .type = RTE_FLOW_ITEM_TYPE_END },
};

struct rte_flow_action actions[] = {
    { .type = RTE_FLOW_ACTION_TYPE_QUEUE,
      .conf = &(struct rte_flow_action_queue){ .index = 7 } },
    { .type = RTE_FLOW_ACTION_TYPE_COUNT,
      .conf = &(struct rte_flow_action_count){ .shared = 1,
        .id = counter_id } },
    { .type = RTE_FLOW_ACTION_TYPE_END },
};

struct rte_flow_error error;
struct rte_flow *flow = rte_flow_create(port_id, &attr, pattern, actions, &error);
```

---

## Performance Tuning

### Hugepages & NUMA

```bash
# Reserve 1GB hugepages (2MB each)
echo 512 > /sys/kernel/mm/hugepages/hugepages-2048kB/nr_hugepages

# Reserve 1GB hugepages (1GB each)  
echo 4 > /sys/kernel/mm/hugepages/hugepages-1048576kB/nr_hugepages

# Mount
mount -t hugetlbfs nodev /mnt/huge

# CPU isolation (kernel cmdline)
isolcpus=1-15 nohz_full=1-15 rcu_nocbs=1-15
```

### DPDK EAL Parameters

```bash
# Basic
./dpdk-app -l 1-4 -n 4 -- -p 0x3

# NUMA-aware
./dpdk-app -l 1-7 --master-lcore=1 \
  --socket-mem=1024,1024 \
  --socket-limit=1024,1024 \
  --file-prefix=dpdk0 \
  -w 0000:01:00.0 -w 0000:02:00.0
```

| Parameter | Description |
|-----------|-------------|
| `-l` | CPU core list for workers |
| `--master-lcore` | Main thread core |
| `-n` | Memory channels |
| `--socket-mem` | Hugepage memory per socket (MB) |
| `-w` | PCI device allowlist |
| `--file-prefix` | Shared memory prefix |
| `--single-file-segments` | Contiguous hugepages |

---

## DPDK vs XDP vs Kernel

| Aspect | DPDK | XDP | Kernel Stack |
|--------|------|-----|--------------|
| **Context** | Userspace | Kernel | Kernel |
| **Latency** | ~1-2 µs | ~2-5 µs | ~10-50 µs |
| **Throughput** | Line rate | ~20-40M pps | ~5-10M pps |
| **Flexibility** | Full control | Limited (verifier) | Full features |
| **Isolation** | Process | Per-program | Shared |
| **Ecosystem** | Mature libs | Growing | Universal |
| **Hardware Offload** | rte_flow, cryptodev | XDP offload | Limited |

---

## Cross-References

| Module | Topic | Relationship |
|--------|-------|--------------|
| [Module 03](../../03-physical-layer/README.md) | Physical Layer | NIC hardware, PCIe, DMA |
| [Module 11](../../11-smartnics-dpdk/README.md) | SmartNICs | DPDK on BlueField, IPU |
| [Module 16](../06-linux-kernel-networking/README.md) | Kernel Networking | DPDK vs kernel, KNI, vhost |
| [Module 14](../../14-service-provider-mpls/README.md) | Container Networking | DPDK in VPP, OVS-DPDK |

---

## Hands-On Lab

```bash
# Install DPDK
git clone https://github.com/DPDK/dpdk
cd dpdk && meson build && ninja -C build && sudo ninja -C build install

# Bind NIC to vfio-pci
sudo modprobe vfio-pci
sudo dpdk-devbind.py --bind=vfio-pci 0000:01:00.0

# Run testpmd (interactive)
sudo build/app/dpdk-testpmd -l 1-3 -n 4 -- -i --portmask=0x1 --nb-cores=2

# L2 forwarding example
cd examples/l2fwd && meson build && ninja -C build
sudo build/l2fwd -l 1-2 -n 4 -- -p 0x3 -q 1
```

---

## Further Reading

- [DPDK Programmer's Guide](https://doc.dpdk.org/guides/prog_guide/)
- [DPDK API Reference](https://doc.dpdk.org/api/)
- [DPDK Sample Apps](https://doc.dpdk.org/guides/sample_app_ug/)
- [rte_flow Guide](https://doc.dpdk.org/guides/prog_guide/rte_flow.html)
- [DPDK Performance Report](https://doc.dpdk.org/guides/perf_report/)
- [FD.io VPP (DPDK-based)](https://wiki.fd.io/view/VPP)

---

[<< Previous: eBPF/XDP Networking](../04-ebpf-xdp-networking/README.md) | [Module 16 Index](../README.md) | [Next: Linux Kernel Networking >>](../06-linux-kernel-networking/README.md)

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Network Devices (Module 11)](../11-network-devices-and-infrastructure/README.md) | Nic | Poll-mode drivers |
| [Advanced Networking (Module 16)](../16-advanced-networking/README.md) | P4 | P4 + DPDK |
| [Performance (Module 12)](../12-network-performance/README.md) | Benchmarking | High-perf benchmarking |


<div align="center">
**[⬆ Back to Top](#dpdk-high-performance-networking)** | **[📖 Module Index](../README.md)** | **[← Previous](../04-ebpf-xdp-networking/README.md)** | **[Next →](../06-linux-kernel-networking/README.md)**
</div>
