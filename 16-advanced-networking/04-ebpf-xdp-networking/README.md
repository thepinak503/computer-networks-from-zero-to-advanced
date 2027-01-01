[Home](../../README.md)
> [Module 16: Advanced Networking Concepts](../README.md)
> eBPF/XDP Networking

[← Previous Topic](../03-data-plane-programming-p4/README.md)
[Module Index](../README.md)
[Next Topic →](../05-dpdk-high-performance/README.md)

---

# eBPF/XDP Networking

**eBPF (extended Berkeley Packet Filter)** enables safe, programmable kernel networking. **XDP (eXpress Data Path)** runs eBPF at the earliest point in the RX path for high-performance packet processing.

## Learning Objectives

- [ ] Understand eBPF architecture: verifier, JIT, maps, helpers
- [ ] Write XDP programs for DDoS mitigation, load balancing, routing
- [ ] Use tc-BPF for egress and socket filtering
- [ ] Leverage BTF/CO-RE for portable kernel programs
- [ ] Integrate with userspace via libbpf, bpftool, cilium

---

## eBPF Architecture

```mermaid
graph TD
    A[Source: C/Rust/Go] --> B[Clang/LLVM]
    B --> C[eBPF Bytecode]
    C --> D[Verifier]
    D --> E[JIT Compiler]
    E --> F[Native Machine Code]
    
    F --> G[XDP Hook]
    F --> H[tc Hook]
    F --> I[Socket Filter]
    F --> J[Kprobe/Uprobe]
    F --> K[Tracepoint]
    
    G --> L[XDP_DROP/ABORTED/PASS/TX/REDIRECT]
    H --> M[TC_ACT_OK/SHOT/REDIRECT]
```

### Hook Points Comparison

| Hook | Layer | Direction | Use Case | Performance |
|------|-------|-----------|----------|-------------|
| **XDP** | Driver (pre-SKB) | Ingress | L3/L4 processing, DDoS, LB | ~10-20M pps |
| **tc-BPF (ingress)** | qdisc (post-SKB) | Ingress | Full stack access, nat | ~5-10M pps |
| **tc-BPF (egress)** | qdisc (pre-TX) | Egress | Egress shaping, mirroring | ~5-10M pps |
| **Socket Filter** | Socket layer | Both | Per-socket policy | Low overhead |
| **cgroup-BPF** | Cgroup v2 | Both | Container networking | Per-cgroup |

---

## XDP Program Structure

```c
#include <linux/bpf.h>
#include <bpf/bpf_helpers.h>
#include <bpf/bpf_endian.h>

struct {
    __uint(type, BPF_MAP_TYPE_HASH);
    __uint(max_entries, 10000);
    __type(key, __u32);      // src IP
    __type(value, __u64);    // packet count
} xdp_stats SEC(".maps");

SEC("xdp")
int xdp_ddos_mitigate(struct xdp_md *ctx) {
    void *data_end = (void *)(long)ctx->data_end;
    void *data = (void *)(long)ctx->data;
    
    struct ethhdr *eth = data;
    if ((void *)(eth + 1) > data_end) return XDP_PASS;
    
    if (eth->h_proto != bpf_htons(ETH_P_IP)) return XDP_PASS;
    
    struct iphdr *ip = (void *)(eth + 1);
    if ((void *)(ip + 1) > data_end) return XDP_PASS;
    
    __u32 src_ip = ip->saddr;
    __u64 *count = bpf_map_lookup_elem(&xdp_stats, &src_ip);
    
    if (count) {
        if (*count > 10000) return XDP_DROP;
        __sync_fetch_and_add(count, 1);
    } else {
        __u64 init = 1;
        bpf_map_update_elem(&xdp_stats, &src_ip, &init, BPF_ANY);
    }
    
    return XDP_PASS;
}

char _license[] SEC("license") = "GPL";
```

---

## eBPF Map Types

| Map Type | Key/Value | Use Case | Concurrency |
|----------|-----------|----------|-------------|
| **HASH** | Any/Any | Flow tables, NAT, counters | Per-CPU / RCU |
| **ARRAY** | Index/Any | Counters, config, jump tables | Per-CPU |
| **LRU_HASH** | Any/Any | LRU eviction caches | RCU |
| **LPM_TRIE** | Prefix/Any | IP routing, ACL | RCU |
| **RINGBUF** | -/Any | High-perf event logging | Lock-free |
| **PERF_EVENT_ARRAY** | CPU/Events | Perf events | Per-CPU |
| **XSKMAP** | Queue/FD | AF_XDP socket mapping | Lock-free |
| **DEVMAP** | Ifindex/FD | XDP redirect, tc redirect | RCU |

---

## XDP Actions

```c
#define XDP_ABORTED  0  // Error, drop
#define XDP_DROP     1  // Drop silently
#define XDP_PASS     2  // Continue to kernel stack
#define XDP_TX       3  // TX out same interface
#define XDP_REDIRECT 4  // Redirect to another iface/cpumap

// XDP_TX example: reflect packet back
SEC("xdp")
int xdp_reflect(struct xdp_md *ctx) {
    void *data_end = (void *)(long)ctx->data_end;
    void *data = (void *)(long)ctx->data;
    
    struct ethhdr *eth = data;
    if ((void *)(eth + 1) > data_end) return XDP_DROP;
    
    // Swap MAC addresses
    __u8 tmp[ETH_ALEN];
    memcpy(tmp, eth->h_source, ETH_ALEN);
    memcpy(eth->h_source, eth->h_dest, ETH_ALEN);
    memcpy(eth->h_dest, tmp, ETH_ALEN);
    
    return XDP_TX;
}
```

---

## AF_XDP for Userspace Processing

```mermaid
graph LR
    A[NIC RX Ring] --> B[XDP Program]
    B --> C{XDP_REDIRECT}
    C -->|XSKMAP| D[AF_XDP Socket]
    D --> E[Userspace App]
    E --> F[Process Packets]
    F --> G[TX via XDP_TX]
    
    style B fill:#fff3e0
    style D fill:#e3f2fd
    style E fill:#e8f5e9
```

### AF_XDP Setup (libbpf)

```c
// Create XSK map
struct {
    __uint(type, BPF_MAP_TYPE_XSKMAP);
    __uint(max_entries, 64);
    __uint(key_size, sizeof(int));
    __uint(value_size, sizeof(int));
} xsks_map SEC(".maps");

// Redirect to AF_XDP
SEC("xdp")
int xdp_redirect_userspace(struct xdp_md *ctx) {
    int cpu = bpf_get_smp_processor_id();
    return bpf_redirect_map(&xsks_map, cpu, 0);
}
```

---

## tc-BPF for Egress

```c
SEC("tc")
int tc_egress_mirror(struct __sk_buff *skb) {
    // Clone and redirect to mirror interface
    bpf_clone_redirect(skb, &mirror_map, mirror_ifindex, 0);
    return TC_ACT_OK;
}

// L4 load balancing with consistent hashing
SEC("tc")
int tc_l4_lb(struct __sk_buff *skb) {
    struct iphdr *ip = (void *)skb->data + skb->network_header;
    struct tcphdr *tcp = (void *)ip + (ip->ihl << 2);
    
    __u32 hash = bpf_get_hash_recalc(skb);
    __u32 backend = hash % NUM_BACKENDS;
    
    // Redirect via devmap
    return bpf_redirect(backend_ifindex[backend], 0);
}
```

---

## BTF & CO-RE (Compile Once, Run Everywhere)

```c
// BTF-enabled: no kernel headers needed at compile time
// Use bpf_core_read() for safe kernel struct access

struct task_struct *task = (struct task_struct *)bpf_get_current_task();
__u32 pid = BPF_CORE_READ(task, pid);  // CO-RE read
```

### Build with libbpf

```bash
# Install dependencies
sudo apt install clang llvm libbpf-dev linux-headers-$(uname -r)

# Compile with CO-RE
clang -O2 -target bpf -D__TARGET_ARCH_x86 \
  -I/usr/include/bpf -c xdp_prog.c -o xdp_prog.o

# Load with bpftool
sudo bpftool prog load xdp_prog.o /sys/fs/bpf/xdp_prog \
  type xdp pinmaps /sys/fs/bpf/
sudo bpftool net attach xdp pinned /sys/fs/bpf/xdp_prog dev eth0
```

---

## Cross-References

| Module | Topic | Relationship |
|--------|-------|--------------|
| [Module 11](../../11-smartnics-dpdk/README.md) | SmartNICs | XDP offload to SmartNIC (BlueField) |
| [Module 07](../../07-transport-layer/README.md) | Transport Layer | TCP/UDP processing in XDP |
| [Module 16](../05-dpdk-high-performance/README.md) | DPDK | XDP vs DPDK: kernel vs userspace |
| [Module 16](../06-linux-kernel-networking/README.md) | Kernel Networking | eBPF extends kernel networking |
| [Module 14](../../14-service-provider-mpls/README.md) | Container Networking | Cilium, Calico eBPF dataplane |

---

## Hands-On Lab

```bash
# List XDP programs
bpftool prog show type xdp

# XDP stats
bpftool map dump pinned /sys/fs/bpf/xdp_stats

# Trace eBPF programs
bpftool prog tracelog

# Cilium eBPF dataplane
cilium status --verbose
cilium bpf lb list

# XDP tutorial
git clone https://github.com/xdp-project/xdp-tutorial
cd xdp-tutorial && make
```

---

## Further Reading

- [eBPF Documentation](https://docs.kernel.org/bpf/index.html)
- [XDP Documentation](https://docs.kernel.org/networking/xdp.html)
- [libbpf](https://libbpf.github.io/)
- [bpftool](https://man7.org/linux/man-pages/man8/bpftool.8.html)
- [Cilium eBPF Datapath](https://docs.cilium.io/en/stable/bpf/)
- [XDP Tutorial](https://github.com/xdp-project/xdp-tutorial)
- [eBPF Summit Videos](https://ebpf.io/summit/)

---

[<< Previous: P4 Data Plane Programming](../03-data-plane-programming-p4/README.md) | [Module 16 Index](../README.md) | [Next: DPDK High Performance >>](../05-dpdk-high-performance/README.md)

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Network Devices (Module 11)](../11-network-devices-and-infrastructure/README.md) | Nic | XDP/AF_XDP |
| [Cloud Networking (Module 14)](../14-virtualization-and-cloud-networking/README.md) | Cni | Cilium |
| [Transport Layer (Module 07)](../07-transport-layer/README.md) | Tcp | TCP optimization |


<div align="center">
**[⬆ Back to Top](#ebpfxdp-networking)** | **[📖 Module Index](../README.md)** | **[← Previous](../03-data-plane-programming-p4/README.md)** | **[Next →](../05-dpdk-high-performance/README.md)**
</div>
