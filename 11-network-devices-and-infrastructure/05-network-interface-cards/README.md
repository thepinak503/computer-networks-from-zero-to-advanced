[Home](../../README.md) > [Module 11](../README.md) > Network Interface Cards (SmartNICs, DPUs)

---

# Network Interface Cards (SmartNICs, DPUs)

> **Module 11, Topic 5** | **Status**: 📋 Planned | **Estimated Effort**: 3-4 hours

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Explain the evolution from basic NIC → SmartNIC → DPU → IPU
- [ ] Describe NIC offload capabilities (TSO, LRO, RSS, checksum, TLS)
- [ ] Understand SmartNIC architectures (ASIC, FPGA, SoC, programmable)
- [ ] Analyze DPU architecture and use cases (storage, security, networking)
- [ ] Compare DPDK, XDP/eBPF, and kernel bypass approaches
- [ ] Evaluate container networking integration (CNI, Multus, SR-IOV)

---

## 🧠 Mental Model

```
┌─────────────────────────────────────────────────────────────────────┐
│                    NIC EVOLUTION TIMELINE                            │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  BASIC NIC (1990s-2000s)        SMARTNIC (2010s)                  │
│  ┌─────────────────────┐         ┌─────────────────────┐          │
│  │  MAC + PHY          │         │  Basic NIC +        │          │
│  │  DMA to host memory │         │  Onboard CPU        │          │
│  │  Interrupt per pkt  │         │  (ARM, MIPS)        │          │
│  │  Host CPU does all  │         │  Offload: TSO, LRO, │          │
│  │  processing         │         │  RSS, Checksum      │          │
│  │                     │         │  Some L2/L3 logic   │          │
│  └─────────────────────┘         └─────────────────────┘          │
│          │                                 │                        │
│          ▼                                 ▼                        │
│  DPU / IPU (2020s+)                                                       │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │  SmartNIC +                                                │    │
│  │  • Multi-core ARM complex (8-16+ cores)                   │    │
│  │  • Programmable pipeline (P4, eBPF)                       │    │
│  │  • Hardware accelerators: Crypto, Compression, RegEx      │    │
│  │  • Local memory (DDR/HBM), NVMe storage                   │    │
│  │  • Runs independent OS (Linux, RTOS)                      │    │
│  │  • Infrastructure offload: Storage, Security, Networking  │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 📚 Core Concepts

### 1. NIC Offload Capabilities

#### Standard Offloads (Basic NIC)
```
┌─────────────────────────────────────────────────────────────┐
│              STANDARD NIC OFFLOADS                           │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  CHECKSUM OFFLOAD                                           │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Host:   [IP Header] [TCP Header] [Payload]         │    │
│  │           │         │           │                   │    │
│  │           ▼         ▼           ▼                   │    │
│  │  NIC:    Calc      Calc        Pass                 │    │
│  │          IP csum   TCP csum    through              │    │
│  │                                                    │    │
│  │  Rx: NIC verifies, strips checksum                 │    │
│  │  Tx: NIC calculates, inserts checksum              │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  TSO (TCP Segmentation Offload) / LSO                       │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Host:   [Large TCP Segment ~64KB]                  │    │
│  │                                                    │    │
│  │  NIC:    Segments into MTU-sized packets           │    │
│  │          Recalculates per-packet checksums         │    │
│  │          Updates IP ID, TCP seq/ack                │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  LRO (Large Receive Offload)                                │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  NIC:    Reassembles multiple TCP segments         │    │
│  │          into single large buffer                  │    │
│  │          Presents to host as one "packet"          │    │
│  │                                                    │    │
│  │  Host:   Processes one large buffer instead of     │    │
│  │          many small interrupts                     │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  RSS (Receive Side Scaling)                                 │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  NIC:    Hash(5-tuple) → Queue Index               │    │
│  │          Distributes flows across CPU cores        │    │
│  │          Per-flow ordering preserved               │    │
│  │                                                    │    │
│  │  Host:   Each queue → dedicated CPU core           │    │
│  │          No lock contention on receive path        │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Advanced Offloads (SmartNIC/DPU)
```
┌─────────────────────────────────────────────────────────────┐
│              ADVANCED OFFLOADS (SMARTNIC/DPU)               │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  TLS/SSL OFFLOAD                                            │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • Record layer encryption/decryption              │    │
│  │  • AES-GCM, ChaCha20-Poly1305 (TLS 1.2/1.3)       │    │
│  │  • Key management, session resumption              │    │
│  │  • Zero-copy with kernel TLS (kTLS)                │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  VIRTUALIZATION OFFLOAD                                     │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • VXLAN/GENEVE encap/decap (overlay)              │    │
│  │  • VLAN insert/strip                                │    │
│  │  • SR-IOV: Virtual Functions (VFs) per VM          │    │
│  │  • Virtio-net/vhost-user acceleration              │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  STORAGE OFFLOAD                                            │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • NVMe-oF (TCP/RDMA/FC) target/initiator          │    │
│  │  • iSCSI offload                                    │    │
│  │  • Compression (Zstd, LZ4) / Deduplication         │    │
│  │  • Erasure coding, RAID offload                     │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  SECURITY OFFLOAD                                           │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • IPsec (ESP/AH) encrypt/decrypt                  │    │
│  │  • WireGuard acceleration                           │    │
│  │  • Regex/DPI pattern matching                      │    │
│  │  • DDoS mitigation (SYN cookie, rate limiting)     │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

### 2. SmartNIC Architectures

#### Architecture Comparison
| Architecture | Description | Pros | Cons | Examples |
|--------------|-------------|------|------|----------|
| **ASIC-based** | Fixed-function pipeline | High perf, low power | Inflexible, long dev cycle | Broadcom Stingray, Mellanox BlueField (ASIC portion) |
| **FPGA-based** | Reconfigurable logic | Flexible, low latency | High power, complex dev | Napatech, Eideticom, Xilinx Alveo |
| **SoC-based** | ARM cores + accelerators | Programmable, Linux OS | Lower pkt rate than ASIC | Marvell Octeon, NVIDIA BlueField, Intel IPU |
| **Hybrid** | ASIC data path + CPU control | Best of both | Complex | Pensando DSC, Fungible DPU |

#### BlueField DPU Architecture (Example)
```
┌─────────────────────────────────────────────────────────────┐
│              NVIDIA BLUEFIELD-3 DPU BLOCK DIAGRAM            │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │              ARM CORE COMPLEX (16x Armv8 A78)       │    │
│  │  • 16 cores @ 2.6 GHz                               │    │
│  │  • 32 MB L3 cache                                   │    │
│  │  • Runs DOCA SDK, Linux, containers                │    │
│  └─────────────────────┬────────────────────────────────┘    │
│                        │                                      │
│         ┌──────────────┼──────────────┐                       │
│         ▼              ▼              ▼                       │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐                │
│  │  NETWORK   │ │  STORAGE   │ │  SECURITY  │                │
│  │  SUBSYSTEM │ │  SUBSYSTEM │ │  SUBSYSTEM │                │
│  │            │ │            │ │            │                │
│  │ • 2x 200GbE│ │ • NVMe-oF  │ │ • IPsec    │                │
│  │ • P4 prog. │ │   target   │ │ • TLS      │                │
│  │ • RoCE v2  │ │ • RAID     │ │ • RegEx    │                │
│  │ • Cong.ctl │ │ • Compress │ │ • DDoS     │                │
│  └────────────┘ └────────────┘ └────────────┘                │
│         │              │              │                       │
│         └──────────────┼──────────────┘                       │
│                        ▼                                      │
│  ┌─────────────────────────────────────────────────────┐    │
│  │              DDR5 / HBM MEMORY CONTROLLER           │    │
│  │  • Up to 64GB DDR5 or 16GB HBM3                     │    │
│  │  • Shared with ARM cores and accelerators           │    │
│  └─────────────────────────────────────────────────────┘    │
│                        │                                      │
│                        ▼                                      │
│  ┌─────────────────────────────────────────────────────┐    │
│  │              PCIe GEN 5 x16 / CXL 2.0               │    │
│  │  • Host interface (to server CPU)                   │    │
│  │  • Peer-to-peer with GPU, other DPUs                │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

### 3. DPU (Data Processing Unit) Use Cases

```
┌─────────────────────────────────────────────────────────────┐
│                    DPU USE CASE MATRIX                       │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌─────────────────┬─────────────────────────────────────┐  │
│  │  NETWORKING     │  • Overlay (VXLAN/GENEVE) encap/decap│  │
│  │  OFFLOAD        │  • Service mesh sidecar (Envoy)      │  │
│  │                 │  • Load balancing (L4/L7)            │  │
│  │                 │  • Firewall / micro-segmentation     │  │
│  │                 │  • Telemetry (INT, flow export)      │  │
│  ├─────────────────┼─────────────────────────────────────┤  │
│  │  STORAGE        │  • NVMe-oF target (block storage)    │  │
│  │  OFFLOAD        │  • Compression / deduplication       │  │
│  │                 │  • Erasure coding / RAID             │  │
│  │                 │  • Snapshots / replication           │  │
│  ├─────────────────┼─────────────────────────────────────┤  │
│  │  SECURITY       │  • IPsec / WireGate termination      │  │
│  │  OFFLOAD        │  • TLS 1.3 offload (kTLS)            │  │
│  │                 │  • DDoS mitigation (L3/L4)           │  │
│  │                 │  • IPS/IDS regex acceleration        │  │
│  │                 │  • Key management (HSM integration)  │  │
│  ├─────────────────┼─────────────────────────────────────┤  │
│  │  COMPUTE        │  • AI/ML preprocessing               │  │
│  │  OFFLOAD        │  • Data filtering / transformation   │  │
│  │                 │  • MapReduce / Spark shuffle         │  │
│  └─────────────────┴─────────────────────────────────────┘  │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### DPU vs SmartNIC vs NIC
| Feature | Basic NIC | SmartNIC | DPU |
|---------|-----------|----------|-----|
| **CPU Offload** | Basic (TSO, LRO, RSS) | Advanced (overlay, crypto) | Full infrastructure |
| **Onboard Compute** | None | Lightweight (1-4 cores) | Heavy (8-16+ ARM cores) |
| **Memory** | Small buffer | ~1-4 GB | 16-64+ GB DDR/HBM |
| **Storage** | None | Optional NVMe | Native NVMe-oF target |
| **Programmability** | Fixed | Limited (firmware) | Full (P4, eBPF, Linux) |
| **OS** | None | RTOS / Bare metal | Full Linux + containers |
| **Primary Role** | Packet I/O | Network acceleration | Infrastructure offload |

---

### 4. Kernel Bypass & High-Performance Packet Processing

#### DPDK (Data Plane Development Kit)
```
┌─────────────────────────────────────────────────────────────┐
│                    DPDK ARCHITECTURE                         │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  TRADITIONAL KERNEL PATH (Slow)                             │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  NIC → Driver → sk_buff → Network Stack → App       │    │
│  │       │         │          │              │          │    │
│  │       ▼         ▼          ▼              ▼          │    │
│  │   Interrupt   Copy      Process       System Call    │    │
│  │   + Context Switch per packet                       │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  DPDK PATH (Fast)                                           │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  NIC → PMD (Poll Mode Driver) → DPDK App            │    │
│  │       │                    │                        │    │
│  │       ▼                    ▼                        │    │
│  │   Busy Poll          Zero-Copy                       │    │
│  │   No Interrupt     Hugepages                        │    │
│  │   No Context Switch  NUMA-aware                     │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  Key Components:                                            │
│  • EAL (Environment Abstraction Layer)                     │
• Mempool / Ring / Hash / LPM libraries                      │
│  • PMDs for 50+ NIC vendors                                │
│  • Pipeline framework (graph, eventdev)                    │
│                                                              │
│  Use Cases: VNFs, OVS-DPDK, test equipment, 5G UPF         │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### XDP/eBPF (eXpress Data Path)
```
┌─────────────────────────────────────────────────────────────┐
│                    XDP/BPF PROCESSING                        │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  PACKET ARRIVES AT NIC DRIVER                                │
│        │                                                     │
│        ▼                                                     │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  XDP HOOK (before sk_buff allocation)               │    │
│  │                                                     │    │
│  │  Return Codes:                                     │    │
│  │  • XDP_DROP    - Drop packet (fastest)            │    │
│  │  • XDP_PASS    - Continue to kernel stack         │    │
│  │  • XDP_TX      - TX back out same NIC             │    │
│  │  • XDP_REDIRECT - Redirect to another NIC/CPU     │    │
│  │  • XDP_ABORTED - Exception (shouldn't happen)     │    │
│  └─────────────────────────────────────────────────────┘    │
│        │                                                     │
│        ▼ (XDP_PASS)                                         │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  sk_buff allocation → Kernel Network Stack          │    │
│  │  (TC ingress → Netfilter → Routing → TC egress)    │    │
│  │                                                     │    │
│  │  TC (Traffic Control) BPF hooks:                   │    │
│  │  • clsact (ingress/egress)                         │    │
│  │  • Can modify, redirect, drop                      │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  BPF Maps (Shared State):                                   │
│  • Hash maps, Array maps, LRU, Ring buffer                 │
│  • Per-CPU, NUMA-aware                                     │
│  • Accessible from userspace (bpftool, libbpf)             │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### AF_XDP (Zero-Copy to Userspace)
```
┌─────────────────────────────────────────────────────────────┐
│                    AF_XDP SOCKET                             │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Kernel Space                    Userspace                   │
│  ┌─────────────────────┐        ┌─────────────────────┐     │
│  │  XDP Program        │        │  AF_XDP Socket      │     │
│  │  • XDP_REDIRECT     │───────►│  • UMEM (hugepages) │     │
│  │    → AF_XDP map     │        │  • RX Ring (descs)  │     │
│  │                     │        │  • TX Ring (descs)  │     │
│  │                     │        │  • Completion Ring  │     │
│  │                     │        │  • Fill Ring        │     │
│  └─────────────────────┘        └─────────────────────┘     │
│        ▲                                        │            │
│        │           Zero-Copy (no sk_buff)       │            │
│        └────────────────────────────────────────┘            │
│                                                              │
│  Performance: ~20M pps/core, < 1μs latency                 │
│  Use Cases: DDoS mitigation, L4 LB, packet capture         │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

### 5. Container Networking Integration

#### CNI Plugins for SmartNICs/DPUs
```
┌─────────────────────────────────────────────────────────────┐
│              CONTAINER NETWORKING WITH DPUS                  │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  SR-IOV (Single Root I/O Virtualization)                    │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Physical Function (PF) - DPU manages              │    │
│  │       │                                              │    │
│  │       ├── Virtual Function (VF) 1 → Pod A          │    │
│  │       ├── Virtual Function (VF) 2 → Pod B          │    │
│  │       └── Virtual Function (VF) N → Pod N          │    │
│  │                                                      │    │
│  │  • Near-native performance                         │    │
│  │  • Hardware-enforced isolation                     │    │
│  │  • Limited flexibility (no L7, no overlay)         │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  Multus CNI (Multi-interface pods)                          │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  eth0: Primary (Cluster network - Flannel/Calico)  │    │
│  │  net1: Secondary (SR-IOV VF - Data plane)          │    │
│  │  net2: Tertiary (Host network - Mgmt)              │    │
│  │                                                      │    │
│  │  NetworkAttachmentDefinition CRDs define each      │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  SmartNIC CNI (e.g., Mellanox, Intel, NVIDIA)               │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • Offloads CNI plugin (VXLAN, IPsec, LB)          │    │
│  │  • Integrates with Kubernetes NetworkPolicy        │    │
│  │  • Exposes DPU accelerators to pods                │    │
│  │  • Hardware-offloaded service mesh (Cilium)        │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Cilium + eBPF on SmartNICs
```
┌─────────────────────────────────────────────────────────────┐
│              CILIUM ON SMARTNIC/DPU                          │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Standard Cilium (Host CPU):                                │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  XDP/TC BPF on host → Processes all pod traffic     │    │
│  │  Limitation: Host CPU bottleneck at 100Gbps+        │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  Cilium on DPU (Offloaded):                                 │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Host: Cilium Agent (control plane only)            │    │
│  │       │                                              │    │
│  │       ▼ (gRPC/CRD sync)                             │    │
│  │  DPU:  Cilium Datapath (BPF on ARM cores)           │    │
│  │       • L3/L4 policy enforcement                    │    │
│  │       • L7 policy (Envoy sidecar on DPU)            │    │
│  │       • Encryption (WireGuard/IPsec on DPU)         │    │
│  │       • Load balancing (MAGLEV on DPU)              │    │
│  │       • Observability (Hubble metrics on DPU)       │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Physical Layer / Ethernet** | [Module 03](../03-physical-layer/10-ethernet-physical-layer-evolution/README.md) | NIC PHY/MAC implementation |
| **eBPF/XDP for Networking** | [Module 16](../16-advanced-networking/04-ebpf-xdp-networking/README.md) | Kernel bypass, XDP details |
| **DPDK & High-Performance Packet Processing** | [Module 16](../16-advanced-networking/05-dpdk-high-performance-packet-processing/README.md) | DPDK architecture, PMDs |
| **Linux Kernel Networking** | [Module 16](../16-advanced-networking/06-linux-kernel-networking/README.md) | sk_buff, net_device, qdisc |
| **Container Networking (CNI)** | [Module 14](../14-virtualization-and-cloud-networking/04-container-networking/README.md) | CNI plugins, Multus, SR-IOV |
| **Kubernetes Networking** | [Module 14](../14-virtualization-and-cloud-networking/05-kubernetes-networking/README.md) | Pod networking, NetworkPolicy |

---

## 🧪 Practical Exercises

### Lab 1: NIC Offload Inspection (Linux)
```bash
# Check NIC capabilities and offloads
ethtool -k eth0
ethtool -i eth0
ethtool -S eth0 | grep -i "offload\|queue\|drop"

# Enable/disable offloads
ethtool -K eth0 tso on lro on rx on tx on
ethtool -K eth0 gro off  # Disable GRO for testing

# Check RSS configuration
ethtool -x eth0
ethtool -X eth0 hfunc toeplitz

# Multi-queue setup
ethtool -L eth0 combined 8  # 8 RSS queues
```

### Lab 2: DPDK Test Application
```bash
# Install DPDK
git clone https://dpdk.org/git/dpdk
cd dpdk && meson build && ninja -C build install

# Bind NIC to vfio-pci
modprobe vfio-pci
dpdk-devbind.py --bind=vfio-pci 0000:03:00.0

# Run testpmd (packet generator/forwarder)
testpmd -l 0-3 -n 4 -- -i --portmask=0x1 --nb-cores=2

# Inside testpmd
testpmd> start tx_first
testpmd> show port stats all
testpmd> set fwd mac
```

### Lab 3: XDP Program (Drop all TCP SYN)
```c
// xdp_drop_syn.c
#include <linux/bpf.h>
#include <bpf/bpf_helpers.h>
#include <linux/if_ether.h>
#include <linux/ip.h>
#include <linux/tcp.h>

SEC("xdp")
int drop_syn(struct xdp_md *ctx) {
    void *data = (void *)(long)ctx->data;
    void *data_end = (void *)(long)ctx->data_end;
    
    struct ethhdr *eth = data;
    if ((void *)(eth + 1) > data_end) return XDP_PASS;
    if (eth->h_proto != __constant_htons(ETH_P_IP)) return XDP_PASS;
    
    struct iphdr *ip = (void *)(eth + 1);
    if ((void *)(ip + 1) > data_end) return XDP_PASS;
    if (ip->protocol != IPPROTO_TCP) return XDP_PASS;
    
    struct tcphdr *tcp = (void *)ip + (ip->ihl * 4);
    if ((void *)(tcp + 1) > data_end) return XDP_PASS;
    
    if (tcp->syn && !tcp->ack) return XDP_DROP;
    
    return XDP_PASS;
}

char _license[] SEC("license") = "GPL";
```

```bash
# Compile and load
clang -O2 -target bpf -c xdp_drop_syn.c -o xdp_drop_syn.o
ip link set dev eth0 xdp obj xdp_drop_syn.o sec xdp

# Verify
ip link show dev eth0
bpftool prog show
```

### Lab 4: SR-IOV Configuration
```bash
# Enable SR-IOV on PF
echo 4 > /sys/class/net/eth0/device/sriov_numvfs

# Verify VFs created
ip link show eth0
lspci | grep -i virtual

# Configure VF MAC/VLAN
ip link set eth0 vf 0 mac 00:11:22:33:44:55 vlan 100
ip link set eth0 vf 1 mac 00:11:22:33:44:66 vlan 200

# In Kubernetes (with SR-IOV device plugin)
# 1. Install SR-IOV device plugin
# 2. Create SriovNetworkNodePolicy CR
# 3. Create SriovNetwork CR
# 4. Pod requests VF via resource: intel.com/sriov_net
```

---

## 📖 Further Reading

### Vendor Documentation
- [NVIDIA BlueField DPU](https://www.nvidia.com/en-us/networking/data-processing-unit/)
- [Intel IPU (Infrastructure Processing Unit)](https://www.intel.com/content/www/us/en/products/details/ipu.html)
- [Marvell Octeon DPU](https://www.marvell.com/processors/octeon/)
- [Fungible DPU](https://www.fungible.com/)
- [Pensando Distributed Services Card](https://pensando.io/products/distributed-services-card/)

### Open Source Projects
- [DPDK](https://www.dpdk.org/) - Data Plane Development Kit
- [Cilium](https://cilium.io/) - eBPF-based networking & security
- [FD.io VPP](https://fd.io/) - Vector Packet Processing
- [OVS-DPDK](https://docs.openvswitch.org/en/latest/intro/install/dpdk/) - Open vSwitch with DPDK
- [P4.org](https://p4.org/) - Programmable data planes

### Academic Papers
- "The Design and Implementation of the DPDK" (Intel)
- "XDP: eXpress Data Path" (Facebook/Netronome)
- "P4: Programming Protocol-Independent Packet Processors" (SIGCOMM 2014)
- "SmartNICs: A Survey" (IEEE Communications Surveys 2021)

---

## 🔄 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [← Firewalls & Security Appliances](../04-firewalls-security-appliances/README.md) | [Module 11 Overview](../README.md) | [Cabling & Structured Wiring →](../06-cabling-structured-wiring/README.md) |

---

*Last Updated: 2024 | Module 11: Network Devices & Infrastructure*