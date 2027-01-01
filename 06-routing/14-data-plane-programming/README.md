# 06.14 Data Plane Programming (P4, eBPF/XDP)

> **Module**: [06 Routing](../README.md) | **Topic**: 14 of 14 | **Estimated Time**: 60-90 min

---

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Explain programmable data planes: P4, eBPF/XDP, DPDK
- [ ] Understand P4 architecture: parser, match-action, deparser
- [ ] Understand eBPF/XDP: kernel bypass, networking use cases
- [ ] Compare P4 vs eBPF vs DPDK trade-offs
- [ ] Identify use cases: load balancing, telemetry, security, SRv6

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [13 Routing Security](../13-routing-security/README.md) | [Module 06: Routing](../README.md) | — |

**Breadcrumb**: [Home](../../README.md) > [Module 06](../README.md) > **06.14 Data Plane Programming**

---

## 📖 Related Topics

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Routing vs Forwarding](../01-routing-vs-forwarding/README.md) | 06.1 | Control plane vs data plane separation |
| [Router Architecture](../../11-network-devices-and-infrastructure/02-router-architecture/README.md) | 11.2 | ASIC, NPU, SmartNIC, pipeline |
| [Segment Routing](../12-segment-routing/README.md) | 06.12 | SRv6 SID processing in P4/eBPF |
| [Advanced Networking](../../16-advanced-networking/03-data-plane-programming/README.md) | 16.3 | P4 deep dive, Tofino, BMv2 |
| [Advanced Networking](../../16-advanced-networking/04-ebpf-xdp/README.md) | 16.4 | eBPF/XDP deep dive, CO-RE, AF_XDP |

---

## 🔑 Key Concepts

### Why Programmable Data Planes?

> **Traditional ASICs are fixed-function** — New protocols/features require hardware respin (years)
> 
> **Programmable data planes** = Define packet processing in software, compile to target

```mermaid
graph TB
    subgraph Traditional[Traditional Fixed-Function ASIC]
        P1[Parser: Fixed headers]
        M1[Match-Action: Fixed tables]
        D1[Deparser: Fixed format]
        P1 --> M1 --> D1
    end
    
    subgraph Programmable[Programmable Data Plane]
        P2[Parser: User-defined]
        M2[Match-Action: User-defined]
        D2[Deparser: User-defined]
        P2 --> M2 --> D2
    end
    
    style Traditional fill:#ffcdd2
    style Programmable fill:#e8f5e9
```

### Target Platforms

| Platform | Type | Use Case |
|----------|------|----------|
| **Barefoot Tofino** | P4 ASIC | High-performance switch (6.5 Tbps) |
| **Intel Tofino 2/3** | P4 ASIC | Next-gen, 12.8-25.6 Tbps |
| **Netronome SmartNIC** | P4 / eBPF | Server offload |
| **Xilinx/AMD FPGA** | P4 / HLS | Custom acceleration |
| **Linux Kernel (eBPF/XDP)** | Software | Host networking, observability |
| **DPDK / VPP** | Userspace | High-perf userspace networking |
| **BMv2 (Behavioral Model)** | Software Switch | P4 development, testing |

---

## 🔵 P4 (Programming Protocol-independent Packet Processors)

### P4 Architecture

```mermaid
graph LR
    PKT[Packet In] --> PAR[Parser<br/>State machine]
    PAR --> MA[Match-Action Pipeline<br/>Tables + Actions]
    MA --> DEP[Deparser<br/>Reassemble]
    DEP --> OUT[Packet Out]
    
    CTRL[Control Plane<br/>P4Runtime / gNMI] -->|Table entries| MA
    CTRL -->|Config| PAR
    CTRL -->|Config| DEP
```

### P4_16 Core Components

```p4
// Example: Simple IPv4 Forwarding
parser MyParser(packet_in packet,
                out headers hdr,
                inout metadata meta,
                inout standard_metadata_t sm) {
    state start {
        packet.extract(hdr.ethernet);
        transition select(hdr.ethernet.etherType) {
            0x0800: parse_ipv4;
            default: accept;
        }
    }
    state parse_ipv4 {
        packet.extract(hdr.ipv4);
        transition select(hdr.ipv4.protocol) {
            6: parse_tcp;
            17: parse_udp;
            default: accept;
        }
    }
}

control MyIngress(inout headers hdr,
                  inout metadata meta,
                  inout standard_metadata_t sm) {
    // Tables
    table ipv4_lpm {
        key = { hdr.ipv4.dstAddr: lpm; }
        actions = { ipv4_forward; drop; }
        size = 1024;
        default_action = drop();
    }
    
    // Actions
    action ipv4_forward(macAddr_t dstMac, port_t port) {
        hdr.ethernet.dstAddr = dstMac;
        hdr.ethernet.srcAddr = sm.ingress_port; // Simplified
        hdr.ipv4.ttl = hdr.ipv4.ttl - 1;
        standard_metadata.egress_spec = port;
    }
    
    apply {
        ipv4_lpm.apply();
    }
}

control MyEgress(inout headers hdr,
                 inout metadata meta,
                 inout standard_metadata_t sm) {
    apply { }
}

control MyDeparser(packet_out packet, in headers hdr) {
    apply {
        packet.emit(hdr.ethernet);
        packet.emit(hdr.ipv4);
    }
}

package MySwitch(MyParser(), MyIngress(), MyEgress(), MyDeparser());
```

### P4 Target Abstractions

| Abstraction | Description |
|-------------|-------------|
| **Externs** | Target-specific functions (checksum, hash, random, counter) |
| **Architecture** | Target pipeline model (PSA, PNA, V1Model) |
| **P4Runtime** | Control plane API (gRPC) for table population |
| **PI (P4 Intermediate)** | Compiler IR for multiple backends |

---

## 🟣 eBPF/XDP (Extended Berkeley Packet Filter)

### eBPF in Kernel Networking

```mermaid
graph TB
    subgraph Userspace[Userspace]
        APP[Application<br/>bpftool, libbpf, Cilium, etc.]
        LOAD[BPF Loader<br/>libbpf, bcc]
    end
    
    subgraph Kernel[Kernel Space]
        VER[Verifier<br/>Safety, termination]
        JIT[JIT Compiler<br/>x86, ARM, RISC-V]
        MAPS[BPF Maps<br/>Hash, Array, LRU, Ringbuf]
        PROG[BPF Programs<br/>XDP, TC, Socket, CGROUP]
    end
    
    APP -->|Load| LOAD
    LOAD -->|Bytecode| VER
    VER -->|Safe| JIT
    JIT -->|Native Code| PROG
    PROG <--> MAPS
```

### XDP (eXpress Data Path) — Early Drop/Redirect

```mermaid
graph LR
    NIC[NIC Driver] --> XDP[XDP Program]
    XDP -->|XDP_DROP| DROP[Drop Early]
    XDP -->|XDP_PASS| SKB[Continue to SKB]
    XDP -->|XDP_TX| TX[Tx Back Out Same NIC]
    XDP -->|XDP_REDIRECT| REDIR[Redirect to NIC/CPUMAP]
    XDP -->|XDP_ABORTED| ABORT[Error]
    
    style XDP fill:#fff3e0
```

### XDP Use Cases

| Use Case | Description |
|----------|-------------|
| **DDoS Mitigation** | Drop attack traffic at line rate (XDP_DROP) |
| **Load Balancing** | XDP_REDIRECT to CPUMAP (Katran, Cilium) |
| **Firewall** | Early packet filtering |
| **Telemetry** | Flow export, packet sampling |
| **Encapsulation** | VXLAN/GENEVE decap/encap |
| **SRv6** | End.DX2, End.DT46 processing |

### eBPF/XDP Example (C)

```c
// xdp_drop_icmp.c - Drop ICMP echo requests
#include <linux/bpf.h>
#include <bpf/bpf_helpers.h>
#include <linux/if_ether.h>
#include <linux/ip.h>
#include <linux/icmp.h>

SEC("xdp")
int xdp_drop_icmp(struct xdp_md *ctx) {
    void *data_end = (void *)(long)ctx->data_end;
    void *data = (void *)(long)ctx->data;
    
    struct ethhdr *eth = data;
    if ((void *)(eth + 1) > data_end) return XDP_PASS;
    if (eth->h_proto != bpf_htons(ETH_P_IP)) return XDP_PASS;
    
    struct iphdr *ip = (void *)(eth + 1);
    if ((void *)(ip + 1) > data_end) return XDP_PASS;
    if (ip->protocol != IPPROTO_ICMP) return XDP_PASS;
    
    struct icmphdr *icmp = (void *)ip + (ip->ihl * 4);
    if ((void *)(icmp + 1) > data_end) return XDP_PASS;
    if (icmp->type == ICMP_ECHO) return XDP_DROP;
    
    return XDP_PASS;
}

char _license[] SEC("license") = "GPL";
```

### eBPF Maps (Stateful Data)

| Map Type | Use Case |
|----------|----------|
| **BPF_MAP_TYPE_HASH** | Flow tables, NAT, counters |
| **BPF_MAP_TYPE_ARRAY** | Counters, config, histograms |
| **BPF_MAP_TYPE_LRU_HASH** | Connection tracking (auto-evict) |
| **BPF_MAP_TYPE_RINGBUF** | High-perf event logging to userspace |
| **BPF_MAP_TYPE_CGROUP_ARRAY** | Per-cgroup policies |
| **BPF_MAP_TYPE_XSKMAP** | AF_XDP socket map (zero-copy) |

---

## 🟢 DPDK / VPP (Userspace Networking)

### DPDK Architecture

```mermaid
graph TB
    APP[DPDK App] --> EAL[EAL<br/>Environment Abstraction Layer]
    EAL --> PMD[PMD<br/>Poll Mode Driver]
    PMD --> HW[NIC Hardware<br/>VFIO/IGB_UIO]
    
    APP --> MEM[Hugepages<br/>Mempool, Ring]
    APP --> RING[Lockless Rings<br/>Inter-core comm]
```

### VPP (Vector Packet Processing)

- **Batch processing**: Vectors of packets (cache-friendly)
- **Graph-based**: Nodes = functions, edges = next node
- **Plugins**: Extensible (IPsec, NAT, ACL, SRv6, Memif)

---

## 📊 Comparison: P4 vs eBPF vs DPDK

| Dimension | P4 (Tofino) | eBPF/XDP | DPDK/VPP |
|-----------|-------------|----------|----------|
| **Performance** | Line rate (Tbps) | Near line rate (100Gbps+) | Line rate (userspace) |
| **Programmability** | Full (parser, MA, deparser) | Limited (no parser rewrite) | Full (C/C++) |
| **Target** | Switch ASIC, SmartNIC | Linux kernel (host, SmartNIC) | Userspace (host, NFV) |
| **State** | Registers, counters, meters | BPF Maps (rich) | Shared memory, rings |
| **Verification** | Compiler + target checks | Kernel verifier (safety) | Manual |
| **Deployment** | Network devices | Hosts, SmartNICs, CNFs | Hosts, VNFs/CNFs |
| **Ecosystem** | P4.org, ONF, OpenConfig | Cilium, bpftrace, Katran | FD.io, OpenStack, Kubernetes |
| **Best For** | Switching, routing, SRv6 | Host networking, observability, LB | NFV, high-perf apps |

---

## 🔧 Use Cases in Routing Context

### 1. **SRv6 SID Processing in P4**

```p4
// Simplified SRv6 End.DX2 (L2 cross-connect)
action srv6_end_dx2(srv6_sid_t sid) {
    // Parse SRH, decrement Segments Left
    // Lookup SID in table
    // If End.DX2: pop SRH, forward to L2 interface
    // Update IPv6 header (DA = next SID or final)
}
```

### 2. **BGP FlowSpec in eBPF**

```c
// XDP program enforcing FlowSpec rules
// Match: dst_prefix, src_prefix, protocol, ports, tcp_flags
// Action: drop, rate-limit, redirect, mark
```

### 3. **INT (In-Band Network Telemetry) in P4**

```p4
// Insert INT metadata at each hop
// Switch ID, ingress/egress port, timestamp, queue depth
// Export at path end
```

### 4. **Programmable Load Balancer (Katran, Cilium)**

- **XDP_REDIRECT** to CPUMAP → userspace LB logic
- Consistent hashing, MagLev, session affinity

---

## 📋 Summary Checklist

- [ ] Programmable data planes: Define packet processing in software
- [ ] P4: Domain-specific language for packet processing (parser, match-action, deparser); targets: Tofino, BMv2, SmartNIC
- [ ] eBPF/XDP: Safe kernel programmability; XDP = early drop/redirect at driver level
- [ ] DPDK/VPP: Userspace, poll-mode, vector processing; NFV/CNF
- [ ] Use cases: SRv6 processing, FlowSpec, INT, load balancing, telemetry, security
- [ ] Trade-offs: Performance vs flexibility vs deployment target
- [ ] Future: P4 on SmartNICs, eBPF CO-RE (compile once, run everywhere), WASM for data plane

---

## 🧪 Quick Self-Test

<details>
<summary><b>Q1: What is the key difference between P4 and eBPF programmability?</b></summary>
P4 allows custom parser/deparser (new headers). eBPF/XDP works with existing kernel headers (no parser rewrite).
</details>

<details>
<summary><b>Q2: What is XDP_REDIRECT used for?</b></summary>
Redirect packet to another NIC queue, CPUMAP (userspace), or BPF map (for load balancing, DDoS mitigation).
</details>

<details>
<summary><b>Q3: Why does eBPF need a verifier?</b></summary>
Safety: ensures program terminates, no out-of-bounds memory access, no kernel crashes.
</details>

<details>
<summary><b>Q4: What is CO-RE (Compile Once, Run Everywhere) in eBPF?</b></summary>
BTF (BPF Type Format) enables portable bytecode that adapts to kernel struct layout at load time.
</details>

<details>
<summary><b>Q5: Can P4 and eBPF work together?</b></summary>
Yes — P4 on SmartNIC/ASIC for line-rate, eBPF on host for last-mile logic; or P4 compiles to eBPF (p4c-ebpf backend).
</details>

---

## 📚 Further Reading

- **P4 Language Spec** — p4.org
- **P4_16 Reference Compiler** — p4c (GitHub)
- **P4Runtime API** — p4.org/runtime
- **eBPF Docs** — ebpf.io, kernel.org/doc/html/latest/bpf
- **XDP Paper** — "XDP: eXpress Data Path" (Netdev 2018)
- **DPDK** — dpdk.org
- **VPP** — fd.io
- **Cilium** — cilium.io (eBPF for Kubernetes)
- [Module 11.2: Router Architecture](../../11-network-devices-and-infrastructure/02-router-architecture/README.md)
- [Module 16.3: P4 Deep Dive](../../16-advanced-networking/03-data-plane-programming/README.md)
- [Module 16.4: eBPF/XDP Deep Dive](../../16-advanced-networking/04-ebpf-xdp/README.md)

---

<div align="center">

**[⬆ Top](#0614-data-plane-programming-p4-ebpfxdp)** | **[⬅ Prev: Routing Security](../13-routing-security/README.md)** | **[📖 Module Index](../README.md)** | **[🏠 Repository Root](../../README.md)**

</div>