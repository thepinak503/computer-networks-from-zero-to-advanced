[Home](../../README.md) > **Module 16: Advanced Networking Concepts**

---

# Module 16: Advanced Networking Concepts

This module covers cutting-edge networking technologies that enable programmable, deterministic, and intelligent networks. From data plane programming to intent-based operations, these concepts define the future of network infrastructure.

## Learning Path

```mermaid
graph LR
    A[01: MPLS & MPLS-TE] --> B[02: Segment Routing]
    B --> C[03: P4 Data Plane]
    C --> D[04: eBPF/XDP]
    D --> E[05: DPDK]
    E --> F[06: Kernel Networking]
    F --> G[07: NFV]
    G --> H[08: SDN]
    H --> I[09: Intent-Based]
    I --> J[10: INT]
    J --> K[11: TSN]
    K --> L[12: DetNet]
    
    style A fill:#e8f5e9
    style L fill:#e3f2fd
```

## Topics Overview

| # | Topic | Description | Key Technologies |
|---|-------|-------------|------------------|
| **01** | [MPLS & MPLS-TE](./01-mpls-mpls-te/README.md) | Label switching with traffic engineering | LDP, RSVP-TE, CSPF, FRR, DS-TE |
| **02** | [Segment Routing](./02-segment-routing/README.md) | Source routing with segment lists | SR-MPLS, SRv6, SR-PCE, TI-LFA |
| **03** | [P4 Data Plane Programming](./03-data-plane-programming-p4/README.md) | Programmable packet processing | P4_16, P4Runtime, BMv2, Tofino |
| **04** | [eBPF/XDP Networking](./04-ebpf-xdp-networking/README.md) | Kernel-level packet processing | XDP, tc-BPF, AF_XDP, CO-RE |
| **05** | [DPDK High Performance](./05-dpdk-high-performance/README.md) | Userspace packet processing | EAL, PMD, rte_flow, Cryptodev |
| **06** | [Linux Kernel Networking](./06-linux-kernel-networking/README.md) | Kernel networking internals | sk_buff, netfilter, tc, io_uring |
| **07** | [Network Function Virtualization](./07-network-function-virtualization/README.md) | VNF/CNF lifecycle management | ETSI NFV, MANO, VNFD, NSD, CNF |
| **08** | [Software-Defined Networking](./08-software-defined-networking/README.md) | Centralized control & programmability | OpenFlow, P4Runtime, gNMI, ONOS |
| **09** | [Intent-Based Networking](./09-intent-based-networking/README.md) | Declarative network operations | Intent compilation, assurance, GitOps |
| **10** | [In-Band Network Telemetry](./10-in-band-network-telemetry/README.md) | Per-hop per-flow telemetry | INT header, P4, eBPF, analytics |
| **11** | [Time-Sensitive Networking](./11-time-sensitive-networking/README.md) | Deterministic Ethernet | 802.1AS, Qbv, Qbu, Qci, CB |
| **12** | [Deterministic Networking](./12-deterministic-networking/README.md) | L3 deterministic transport | DetNet, PREOF, SR-Policy, ATS |

---

## Prerequisites

| Module | Topic | Why Needed |
|--------|-------|------------|
| [03](../../03-physical-layer/README.md) | Physical Layer | PHY, Ethernet, optics basics |
| [04](../../04-ethernet-switching/README.md) | Ethernet Switching | VLAN, QinQ, L2 forwarding |
| [05](../../05-forwarding-plane/README.md) | Forwarding Plane | MPLS, IP forwarding, FIB |
| [06](../../06-routing-control-plane/README.md) | Routing & Control | IGP, BGP, TE, RSVP |
| [07](../../07-transport-layer/README.md) | Transport Layer | TCP/UDP, congestion control |
| [11](../../11-smartnics-dpdk/README.md) | SmartNICs/DPDK | Hardware offload, DPDK basics |
| [12](../../12-network-telemetry/README.md) | Network Telemetry | Metrics, logging, streaming |
| [13](../../13-network-management/README.md) | Network Management | Automation, GitOps, NMS |
| [14](../../14-service-provider-mpls/README.md) | Service Provider MPLS | L3VPN, EVPN, SRv6 services |
| [15](../../15-carrier-networks/README.md) | Carrier Networks | 5G transport, peering, scale |

---

## Cross-Module Dependencies

```mermaid
graph TD
    M16[Module 16] --> M05[Module 05: Forwarding]
    M16 --> M06[Module 06: Routing/TE]
    M16 --> M11[Module 11: SmartNICs]
    M16 --> M14[Module 14: SP MPLS]
    M16 --> M15[Module 15: Carrier]
    M16 --> M17[Module 17: Future]
    
    M05 --> M16
    M06 --> M16
    M11 --> M16
    M14 --> M16
    M15 --> M16
```


---

## Hands-On Environment

### Recommended Lab Setup

```bash
# Option 1: Full VM (Ubuntu 22.04+)
# CPU: 8+ cores, RAM: 32GB, Disk: 100GB
# Nested virtualization enabled

# Option 2: Cloud (AWS/GCP/Azure)
# c5.2xlarge or equivalent
# Ubuntu 22.04 LTS

# Option 3: Container-based (lighter)
docker run -it --privileged --net=host \
  -v /lib/modules:/lib/modules \
  ubuntu:22.04
```

### Core Tools Installation

```bash
# Kernel headers & build tools
sudo apt update && sudo apt install -y \
  linux-headers-$(uname -r) build-essential \
  clang llvm libbpf-dev libelf-dev \
  pkg-config cmake meson ninja-build

# DPDK
git clone https://github.com/DPDK/dpdk && cd dpdk
meson build && ninja -C build && sudo ninja -C build install

# P4 tools
git clone https://github.com/p4lang/p4c && cd p4c
meson build && ninja -C build && sudo ninja -C build install

# BMv2 (P4 software switch)
git clone https://github.com/p4lang/behavioral-model && cd behavioral-model
./install_deps.sh && ./autogen.sh && ./configure && make -j$(nproc) && sudo make install

# ONOS / Stratum / gNMI tools
# See individual topic READMEs

# Linux PTP (gPTP)
sudo apt install linuxptp

# Traffic control
sudo apt install iproute2 tcpreplay
```

---

## Certification & Career Paths

| Role | Relevant Topics | Certifications |
|------|-----------------|----------------|
| **Network Architect** | All | CCDE, CNCC |
| **SDN/Automation Engineer** | 08, 09, 03 | CCA, ONF Certified |
| **Cloud/NFV Engineer** | 07, 14, 08 | ETSI NFV, OpenStack |
| **Systems Programmer** | 04, 05, 06, 03 | eBPF, DPDK, P4 |
| **5G Transport Engineer** | 01, 02, 11, 12 | 5G Transport, TSN |
| **Industrial Networking** | 11, 12, 04 | ISA/IEC 62443, TSN |
| **Research/Innovation** | 03, 10, 09 | PhD, Papers, Patents |

---

## Next Steps

After completing Module 16, proceed to:

| Module | Focus |
|--------|-------|
| **[Module 17: Future Networks](../../17-future-networks/README.md)** | 6G, Quantum, AI/ML Networking, Satellite |
| **[Module 18: Security Deep Dive](../../18-security-deep-dive/README.md)** | Zero Trust, SASE, Post-Quantum Crypto |

---

## Resources

### Standards Bodies
- [IETF DetNet](https://datatracker.ietf.org/wg/detnet/)
- [IETF SPRING](https://datatracker.ietf.org/wg/spring/)
- [IETF BF](https://datatracker.ietf.org/wg/bpf/)
- [IEEE 802.1 TSN](https://1.ieee802.org/tsn/)
- [P4.org](https://p4.org/)
- [ETSI NFV](https://www.etsi.org/nfv)
- [ONF](https://opennetworking.org/)

### Key Repositories
- [p4lang/tutorials](https://github.com/p4lang/tutorials)
- [xdp-project/xdp-tutorial](https://github.com/xdp-project/xdp-tutorial)
- [DPDK/dpdk](https://github.com/DPDK/dpdk)
- [Cilium/cilium](https://github.com/cilium/cilium) (eBPF dataplane)
- [ONOS/onos](https://github.com/onosproject/onos)
- [Stratum/stratum](https://github.com/stratum/stratum)
- [OpenConfig/public](https://github.com/openconfig/public)

### Books & Courses
- *"Programming Protocol-independent Packet Processors"* - P4 Book
- *"eBPF: Observe, Secure, and Optimize"* - Liz Rice
- *"DPDK for Network Engineers"* - Various
- *"Time-Sensitive Networking"* - IEEE Press
- *"Deterministic Networking"* - IETF/Books

---

## Navigation

[<< Home](../../README.md) | [Next: Module 17 - Future Networks](../../17-future-networks/README.md)

---

## 🔗 Cross-References

| Topic | Related Modules | Connection |
|-------|----------------|------------|
| MPLS & MPLS-TE | [Module 05](../05-network-layer/README.md), [Module 06](../06-routing/README.md), [Module 14](../14-virtualization-and-cloud-networking/README.md), [Module 15](../15-modern-internet-architecture/README.md) | IP forwarding, Routing, Cloud networking, Internet architecture |
| Segment Routing (SR-MPLS, SRv6) | [Module 06](../06-routing/README.md), [Module 14](../14-virtualization-and-cloud-networking/README.md), [Module 15](../15-modern-internet-architecture/README.md) | Routing protocols, VXLAN/EVPN, Internet BGP |
| P4 Data Plane Programming | [Module 11](../11-network-devices-and-infrastructure/README.md), [Module 14](../14-virtualization-and-cloud-networking/README.md), [Module 16](../16-advanced-networking/README.md#04-ebpfxdp-networking) | SmartNICs/DPUs, Cloud networking, eBPF/XDP |
| eBPF/XDP Networking | [Module 11](../11-network-devices-and-infrastructure/README.md), [Module 07](../07-transport-layer/README.md), [Module 16](../16-advanced-networking/README.md#05-dpdk-high-performance) | SmartNICs/DPUs, Transport layer, DPDK |
| DPDK High Performance | [Module 03](../03-physical-layer/README.md), [Module 11](../11-network-devices-and-infrastructure/README.md), [Module 16](../16-advanced-networking/README.md#06-linux-kernel-networking) | Physical layer, Network devices, Kernel networking |
| Linux Kernel Networking | [Module 05](../05-network-layer/README.md), [Module 07](../07-transport-layer/README.md), [Module 14](../14-virtualization-and-cloud-networking/README.md), [Module 16](../16-advanced-networking/README.md#04-ebpfxdp-networking) | IP stack, TCP/UDP, Cloud CNI, eBPF |
| Network Function Virtualization (NFV) | [Module 14](../14-virtualization-and-cloud-networking/README.md), [Module 16](../16-advanced-networking/README.md#08-software-defined-networking), [Module 11](../11-network-devices-and-infrastructure/README.md) | Cloud/VNF, SDN, Network devices |
| Software-Defined Networking (SDN) | [Module 06](../06-routing/README.md), [Module 14](../14-virtualization-and-cloud-networking/README.md), [Module 16](../16-advanced-networking/README.md#03-data-plane-programming-p4) | Control plane, Cloud controller, P4Runtime |
| Intent-Based Networking | [Module 13](../13-network-management-and-troubleshooting/README.md), [Module 14](../14-virtualization-and-cloud-networking/README.md), [Module 16](../16-advanced-networking/README.md#09-intent-based-networking) | Management/automation, Cloud GitOps, Intent compilation |
| In-Band Network Telemetry (INT) | [Module 12](../12-network-performance/README.md), [Module 13](../13-network-management-and-troubleshooting/README.md), [Module 16](../16-advanced-networking/README.md#03-data-plane-programming-p4) | Performance measurement, Monitoring, P4 |
| Time-Sensitive Networking (TSN) / DetNet | [Module 04](../04-data-link-layer/README.md), [Module 11](../11-network-devices-and-infrastructure/README.md), [Module 17](../17-emerging-networking/README.md) | Ethernet switching, Industrial networks, 6G/emerging |

---



*Last updated: 2027 | Part of "Computer Networks: From Zero to Advanced"*