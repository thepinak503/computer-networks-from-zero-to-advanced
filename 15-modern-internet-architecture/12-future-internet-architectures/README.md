[Home](../../README.md)
> [Module 15: Modern Internet Architecture](../README.md)
> 12. Future Internet Architectures

[← Previous Topic](../11-internet-resilience/README.md)
[Module Index](../README.md)
[Next Topic →](../16-advanced-networking/README.md)

---

# 12. Future Internet Architectures

[Home](../../README.md) > [Module 15](../README.md) > Future Internet Architectures

---

## Overview

The Internet architecture is evolving beyond the ossified TCP/IP hourglass. **Programmable data planes**, **path-aware networking**, **information-centric networking**, **quantum-secure communications**, and **AI-native operations** are reshaping what the network can do. This topic surveys the architectural directions that will define the next decade.

---

## Architectural Shifts

```mermaid
graph TB
    subgraph "Current: Ossified Hourglass"
        CURR_APP[Applications<br/>HTTP, QUIC, gRPC, Custom]
        CURR_TRAN[Transport<br/>TCP, UDP, QUIC]
        CURR_NET[Network<br/>IPv4/IPv6 (fixed header)]
        CURR_LINK[Link<br/>Ethernet, WiFi, 5G, Satellite]
        CURR_APP --> CURR_TRAN
        CURR_TRAN --> CURR_NET
        CURR_NET --> CURR_LINK
    end

    subgraph "Future: Programmable Waist"
        FUT_APP[Intent-Based Applications<br/>AI-native, Policy-driven]
        FUT_TRAN[Programmable Transport<br/>QUIC extensions, MASQUE, Custom]
        FUT_NET[Programmable Network<br/>P4, SRv6, eBPF/XDP, NDN]
        FUT_LINK[Smart Link Layer<br/>In-network compute, TSN, Deterministic]
        FUT_APP --> FUT_TRAN
        FUT_TRAN --> FUT_NET
        FUT_NET --> FUT_LINK
    end

    CURR_NET -.->|Evolves to| FUT_NET
    CURR_TRAN -.->|Extends via| FUT_TRAN
```

---

## 1. Programmable Data Planes

### P4 (Programming Protocol-independent Packet Processors)

```mermaid
graph LR
    P4_SRC[P4 Source Code] --> P4C[P4 Compiler<br/>p4c]
    P4C --> TARGETS[
        • Tofino (Barefoot/Intel)
        • BMv2 (Software switch)
        • DPDK/eBPF (SmartNIC)
        • FPGA (Netronome, Xilinx)
        • NPUs (Cisco, Juniper, Broadcom)
    ]

    TARGETS --> RUNTIME[P4Runtime<br/>gRPC Control Plane API]
    RUNTIME --> CONTROL[Control Plane<br/>gNMI, gNOI, ONOS, Stratum]
```

| Capability | Description |
|------------|-------------|
| **Protocol Independence** | Define headers, parsers, actions programmatically |
| **Reconfigurability** | Load new pipeline without hardware change |
| **Stateful Processing** | Registers, counters, meters, registers for algorithms |
| **In-Network Functions** | Load balancing, NAT, firewall, telemetry, caching |

### eBPF / XDP (Linux Kernel Programmability)

```mermaid
graph TB
    NIC[NIC Driver] --> XDP[XDP Hook<br/>Early packet processing]
    XDP --> ACTION{Action}
    ACTION -->|PASS| STACK[Kernel Network Stack]
    ACTION -->|DROP| DROP[Drop Early]
    ACTION -->|TX| REDIRECT[Redirect to CPU/Queue]
    ACTION -->|REDIRECT| MAP[BPF Map<br/>Stateful logic]

    STACK --> TC[TC Hook<br/>Ingress/Egress]
    TC --> BPF_PROG[eBPF Programs<br/>Socket ops, cgroup, trace]
```

| Use Case | eBPF/XDP Advantage |
|----------|-------------------|
| **L4 Load Balancer** | Katran, Cilium — 10M+ pps, kernel bypass |
| **DDoS Mitigation** | XDP drop at 100Gbps+ line rate |
| **Observability** | Per-packet INT, flow records, no sampling |
| **Security** | Runtime enforcement, syscall filtering |
| **Service Mesh** | Cilium, Istio Ambient — sidecar-less |

### SmartNICs / DPUs / IPUs

| Device | Programmability | Use Case |
|--------|-----------------|----------|
| **NVIDIA BlueField (DPU)** | DOCA (P4-like), eBPF | Storage, security, networking offload |
| **Intel IPU (Mount Evans)** | P4, eBPF | Infrastructure offload for cloud |
| **AMD Pensando (DPU)** | P4, custom | Distributed services platform |
| **Napatech / Ethernity** | FPGA, custom | 5G UPF, telecom workloads |

---

## 2. Segment Routing & SRv6

### SRv6 (Segment Routing over IPv6)

```mermaid
graph TB
    SRH[SRH: Segment Routing Header<br/>IPv6 Extension Header] --> SEGMENTS[Segment List<br/>SID[0] SID[1] ... SID[n]]
    SEGMENTS --> SID_TYPES[
        • END: Endpoint (basic)
        • END.X: Layer 3 cross-connect
        • END.T: Specific IPv6 table lookup
        • END.B6.Encaps: Binding SID (encapsulation)
        • END.DT4/6: Decapsulation + table
        • END.BM: Bound to SR-MPLS
    ]

    subgraph "SID Structure"
        LOC[Locator<br/>Node/Function identifier<br/>(e.g., 2001:db8:1::/48)]
        FUNC[Function<br/>Behavior (END, END.X, etc.)<br/>(e.g., ::100)]
        ARG[Args<br/>Optional parameters<br/>(e.g., VRF ID, metadata)]
    end

    LOC --> SID[SID = Locator + Function + Args]
    FUNC --> SID
    ARG --> SID
```

### SRv6 Capabilities

| Capability | Description | Benefit |
|------------|-------------|---------|
| **Traffic Engineering** | Explicit paths via SID lists | No RSVP-TE, no LDP |
| **Service Chaining** | SID = service function (FW, LB, NAT) | Network slicing, 5G UPF |
| **Network Slicing** | Flex-Algo + SRv6 | Isolation, SLA per slice |
| **Mobile User Plane** | 3GPP 5G UPF on SRv6 | Seamless mobility, low latency |
| **Data Center Fabric** | SRv6 uSID (micro-SID) | Scalable, no MPLS |

### SRv6 uSID (Micro-SID, draft-ietf-spring-srv6-usid)

- **Compresses SIDs**: 16-bit per segment vs 128-bit
- **Format**: `Locator:Function:Args` in single IPv6 address
- **Enables**: 10+ segments in single SRH, hardware-friendly

---

## 3. Information-Centric Networking (ICN/NDN)

### Named Data Networking (NDN)

```mermaid
graph TB
    CONSUMER[Consumer] --> INTEREST[Interest Packet<br/>Name: /edu/ucla/video/seg1]
    INTEREST --> ROUTER[NDN Router<br/>FIB + PIT + CS]
    ROUTER --> PRODUCER[Producer<br/>Data Packet<br/>Name + Content + Signature]

    subgraph "NDN Data Structures"
        FIB[FIB: Forwarding Information Base<br/>Name prefix → Next hop(s)]
        PIT[PIT: Pending Interest Table<br/>Interest → Incoming face(s)]
        CS[CS: Content Store<br/>Cache: Name → Data packet]
    end
```

| ICN Principle | Contrast with IP |
|---------------|------------------|
| **Named Content** | Not host address (IP) |
| **In-Network Caching** | Every router caches (CS) |
| **Data-Centric Security** | Sign content, not channel |
| **Multi-Source Fetch** | Parallel from any cache |
| **No DDoS Target** | Interest floods self-rate-limit (PIT) |

### ICN Deployments
- **NDN Testbed**: 50+ sites globally
- **Cisco CCNx**: Commercial implementation
- **HFN (Hybrid Fog Networking)**: Edge computing + ICN
- **Vehicle Networks**: NDN for V2X (low latency, intermittent connectivity)

---

## 4. Path-Aware Networking: SCION

### SCION (Scalability, Control, and Isolation On Next-generation Networks)

```mermaid
graph TB
    subgraph "Isolation Domain (ISD)"
        ISD_CORE[ISD Core ASes<br/>Root of trust]
        ISD_CORE --> CORE_AS[Core ASes<br/>Transit within ISD]
        CORE_AS --> NON_CORE[Non-Core ASes<br/>Access, customers]
    end

    subgraph "Path Construction"
        PC[Path Construction Beacons (PCBs)] --> SEG[Path Segments]
        SEG --> UP[Up-segment<br/>AS → Core]
        SEG --> DOWN[Down-segment<br/>Core → AS]
        SEG --> CORE[Core-segment<br/>Core ↔ Core]
        UP --> FULL[End-to-End Path<br/>Up + Core + Down]
        DOWN --> FULL
        CORE --> FULL
    end

    subgraph "Data Plane"
        FULL --> SCION_PKT[SCION Packet<br/>Path in Header]
        SCION_PKT --> FORWARD[Forwarding<br/>No lookup, follow path]
    end
```

### SCION Properties

| Property | Description |
|----------|-------------|
| **Path Control** | Endpoints choose from multiple cryptographically verified paths |
| **Isolation** | ISDs = trust domains (e.g., Swiss, EU, China, Enterprise) |
| **No Hijack** | Path authorized by all ASes on path (cryptographic) |
| **Fast Failover** | Multiple disjoint paths pre-computed |
| **Deployability** | Runs over IP (UDP), incremental deployment |
| **Production** | Swiss SWITCH, Anapaya, SCIONLab, 10+ ISDs |

---

## 5. Quantum-Secure Internet

### Threat Timeline

```mermaid
timeline
    title Quantum Threat Timeline
    2024 : NIST PQC Standards Finalized (ML-KEM, ML-DSA, SLH-DSA)
    2025 : TLS 1.3 Hybrid KEM (X25519MLKEM768) Deployed
    2026 : "Harvest Now, Decrypt Later" Risk Peak
    2027 : Mandatory PQC for Gov/Finance (US CNSA 2.0)
    2030 : Large-scale CRQC (Cryptographically Relevant QC) Estimated
    2035 : Full PQC Migration Deadline (Many Sectors)
```

### Post-Quantum Cryptography (PQC) Standards (NIST)

| Algorithm | Type | NIST Standard | Use Case |
|-----------|------|---------------|----------|
| **ML-KEM (CRYSTALS-Kyber)** | KEM | FIPS 203 | Key encapsulation (TLS, IPsec, SSH) |
| **ML-DSA (CRYSTALS-Dilithium)** | Signature | FIPS 204 | Digital signatures (TLS certs, code signing) |
| **SLH-DSA (SPHINCS+)** | Signature | FIPS 205 | Stateless hash-based (long-term, conservative) |
| **FN-DSA (FALCON)** | Signature | Upcoming | Compact signatures (constrained) |

### Hybrid Deployment Strategy

```mermaid
graph LR
    CLASSICAL[Classical<br/>X25519 / ECDSA] --> HYBRID[Hybrid<br/>X25519MLKEM768<br/>ECDSA+ML-DSA]
    HYBRID --> PQC[Pure PQC<br/>ML-KEM / ML-DSA]
    
    TLS13[TLS 1.3] --> HYBRID_KEX[Hybrid Key Exchange<br/>RFC 9370]
    TLS13 --> HYBRID_SIG[Hybrid Signatures<br/>RFC 9371]
```

- **Harvest Now, Decrypt Later**: Adversaries store encrypted traffic for future decryption
- **Migration**: Hybrid → Pure PQC over 5-10 years

### Quantum Key Distribution (QKD)

| Aspect | Description |
|--------|-------------|
| **Physics** | BB84, E91 protocols, photon detectors |
| **Range** | ~100-200 km (fiber), satellite (Micius) |
| **Key Rate** | kbps to Mbps (improving) |
| **Use Case** | High-value links (gov, finance, backbone) |
| **Integration** | QKD + PQC hybrid, key management standardization (ETSI, ITU) |

---

## 6. Delay/Disruption Tolerant Networking (DTN)

### Bundle Protocol (RFC 9171)

```mermaid
graph TB
    DTN[DTN Architecture] --> BP[Bundle Protocol<br/>Store-Carry-Forward]
    BP --> CUSTODY[Custody Transfer<br/>Hop-by-hop reliability]
    BP --> FRAG[Fragmentation<br/>Large bundles]
    BP --> SEC[Security<br/>BIB (integrity), BCB (confidentiality)]

    subgraph "Convergence Layers"
        CL1[TCPCL v4<br/>RFC 9174]
        CL2[LTP<br/>RFC 5326/5327]
        CL3[UDPCL<br/>Draft]
        CL4[LoRaWAN / BLE<br/>Custom]
    end

    BP --> CL1
    BP --> CL2
    BP --> CL3
    BP --> CL4
```

### Use Cases
- **Space Communications**: NASA DTN on ISS, Mars rovers, Artemis
- **Remote/Disconnected**: Maritime, polar, disaster zones
- **IoT/Mobile**: Intermittent connectivity, duty-cycled sensors
- **Tactical Military**: Ad-hoc, disrupted environments

---

## 7. AI-Native Network Operations

### AIOps for Networks

```mermaid
graph TB
    TELEMETRY[High-Fidelity Telemetry<br/>Streaming, INT, eBPF] --> ML[ML Pipeline]
    ML --> ANOMALY[Anomaly Detection<br/>Unsupervised, time-series]
    ML --> PREDICT[Predictive Maintenance<br/>Failure forecasting]
    ML --> ROOTCAUSE[Root Cause Analysis<br/>Causal inference, graphs]
    ML --> OPTIMIZE[Optimization<br/>Traffic engineering, capacity]
    ML --> AUTOREMED[Auto-Remediation<br/>Closed-loop control]

    ANOMALY --> ALERT[Actionable Alerts<br/>Low noise, high context]
    PREDICT --> PLAN[Capacity/Change Planning]
    ROOTCAUSE --> RUNBOOK[Automated Runbooks]
    OPTIMIZE --> CONFIG[Intent-Based Config<br/>Declarative, verified]
    AUTOREMED --> CLOSED[Closed-Loop Assurance]
```

### Intent-Based Networking (IBN)

| Level | Description | Example |
|-------|-------------|---------|
| **Level 0** | Manual CLI | `configure terminal` |
| **Level 1** | Automation/Scripting | Ansible, Python, Nornir |
| **Level 2** | Declarative/State-based | Terraform, gNMI, NETCONF |
| **Level 3** | Intent-Based | "Ensure 99.99% availability for app X" |
| **Level 4** | AI-Native/Autonomous | Self-healing, self-optimizing, predictive |

---

## 8. 6G & Integrated Space-Air-Ground Networks

### 6G Vision (2030+)

| Pillar | Technologies |
|--------|--------------|
| **Native AI** | AI in protocol stack, air interface, management |
| **Integrated Sensing & Comm (ISAC)** | Radar + comms joint waveform |
| **Terahertz (THz)** | 100 GHz - 3 THz, ultra-wideband |
| **Non-Terrestrial Networks (NTN)** | LEO/MEO/GEO satellites, HAPS, seamless handover |
| **Deterministic/URLLC+** | Sub-ms, 99.99999% reliability, TSN integration |
| **Sustainability** | Energy proportionality, green metrics |

### Space-Air-Ground Integration

```mermaid
graph TB
    GROUND[Ground Network<br/>Fiber, 5G/6G, WiFi 7/8] <---> LEO[LEO Constellation<br/>Starlink, Kuiper, OneWeb]
    GROUND <---> MEO[MEO<br/>SES O3b mPOWER]
    GROUND <---> GEO[GEO<br/>Viasat, Hughes]
    LEO <-- ISL[Inter-Satellite Links<br/>Laser, RF] --> LEO
    LEO <---> HAPS[HAPS<br/>Stratospheric Platforms]
    HAPS <---> GROUND
```

---

## Architecture Comparison

| Architecture | Maturity | Key Innovation | Deployment Model |
|--------------|----------|----------------|------------------|
| **P4/SRv6** | Production | Programmable forwarding, TE without MPLS | Incremental (DC, 5G, backbone) |
| **eBPF/XDP** | Production | Kernel programmability, SmartNIC offload | Linux hosts, cloud, edge |
| **NDN/ICN** | Research/Testbed | Named content, in-network caching, data security | Niche (CDN, IoT, V2X, space) |
| **SCION** | Early Production | Path control, isolation domains, no hijack | ISPs, finance, critical infra |
| **PQC/TLS** | Standardizing | Quantum-resistant crypto | Global, mandatory migration |
| **DTN** | Production (Space) | Store-carry-forward, custody transfer | Space, remote, tactical |
| **AIOps/IBN** | Emerging | ML-driven ops, intent → config | Cloud, enterprise, telco |
| **6G/NTN** | Research | AI-native, THz, integrated space | 2030+ standardization |

---

## Migration Strategies

### Incremental Deployment Principles

1. **Backward Compatibility**: New protocols over UDP/IP (QUIC, SCION, DTN)
2. **Islands of Deployment**: DC fabrics, 5G cores, enterprise WAN
3. **Overlay First**: SRv6 over MPLS, SCION over IP, NDN over IP
4. **Dual Stack**: Run old + new during transition (IPv6 model)
5. **Intent-Based Abstraction**: Hide complexity behind declarative APIs

### Skills for Network Engineers (2025-2030)

| Skill Area | Priority |
|------------|----------|
| **P4 / eBPF Programming** | High |
| **SRv6 / Segment Routing** | High |
| **gNMI / gNOI / YANG Modeling** | High |
| **Telemetry/INT Pipeline Design** | High |
| **ML/AI for Network Analytics** | Medium-High |
| **PQC Migration Planning** | High (urgent for long-lived data) |
| **SCION/Path-Aware Concepts** | Medium |
| **DTN/Bundle Protocol** | Niche (space, tactical) |
| **Quantum Networking Basics** | Awareness |

---

## Further Reading

- **P4.org** — <https://p4.org/> (Language spec, tutorials, targets)
- **eBPF.io** — <https://ebpf.io/> (Projects: Cilium, bpftrace, katran, Tetragon)
- **SRv6 Book** — "Segment Routing with IPv6" (Clad, Filsfils, et al.)
- **NDN** — <https://named-data.net/> (NFD, NDN tools, testbed)
- **SCION** — <https://www.scion.org/> (Anapaya, SCIONLab, papers)
- **NIST PQC** — <https://csrc.nist.gov/projects/post-quantum-cryptography>
- **DTN** — RFC 9171 (BPv7), RFC 9174 (TCPCLv4), IETF DTN WG
- **IETF NMRG** — Network Management Research Group (AI/ML for networks)
- **6G** — 3GPP TR 38.874, Hexa-X, Next G Alliance white papers
- **Quantum Internet** — "Quantum Networking" (Wehner, Elkouss, Hanson, Science 2018)

---

## Summary

| Direction | Timeline | Impact |
|-----------|----------|--------|
| **Programmable Data Plane (P4/eBPF)** | Now → 2027 | Fundamental shift: software-defined forwarding |
| **SRv6 / Segment Routing** | Now → 2028 | Replaces MPLS, enables slicing, TE, mobile |
| **Post-Quantum Crypto** | 2024 → 2030 | Mandatory for all long-lived confidentiality |
| **Path-Aware (SCION)** | 2025 → 2030 | User-chosen paths, cryptographic isolation |
| **ICN/NDN** | 2025 → 2035 | Content-centric, caching, security model shift |
| **AI-Native Operations** | 2026 → 2030 | Closed-loop assurance, intent-based networking |
| **DTN / Space Networking** | Now (Space) → 2030 | Interplanetary, remote, resilient comms |
| **6G / Integrated NTN** | 2028 → 2035 | Ubiquitous, AI-native, sensing + comms |

---

*Previous: [11. Internet Resilience](../11-internet-resilience/README.md) | Module 15 Complete*

---

## Module 15: Quick Reference Index

| # | Topic | Key Focus |
|---|-------|-----------|
| 01 | [Internet Architecture Evolution](../01-internet-architecture-evolution/README.md) | Historical phases, architectural tensions |
| 02 | [Autonomous Systems & Peering](../02-autonomous-systems-peering/README.md) | AS relationships, IXPs, peering policy |
| 03 | [Content Delivery Networks](../03-content-delivery-networks/README.md) | CDN architecture, caching, edge compute |
| 04 | [DNS Infrastructure at Scale](../04-dns-infrastructure-scale/README.md) | Authoritative/recursive, DoH/DoT, DNSSEC |
| 05 | [Internet Routing Security](../05-internet-routing-security/README.md) | RPKI, ROA, ASPA, BGPsec, filtering |
| 06 | [Internet Measurement & Atlas](../06-internet-measurement-atlas/README.md) | RIPE Atlas, BGPStream, INT, methodology |
| 07 | [Internet Governance](../07-internet-governance/README.md) | Multi-stakeholder, ICANN, IETF, fragmentation |
| 08 | [Web Performance & CWV](../08-web-performance-core-web-vitals/README.md) | LCP/INP/CLS, HTTP/3, optimization |
| 09 | [Privacy on the Internet](../09-privacy-on-internet/README.md) | TLS 1.3, ECH, DoH, MASQUE, Tor, fingerprinting |
| 10 | [Censorship & Circumvention](../10-censorship-circumvention/README.md) | GFW techniques, OONI, obfuscation, pluggable transports |
| 11 | [Internet Resilience](../11-internet-resilience/README.md) | Fast failover, diversity, observability, chaos engineering |
| 12 | [Future Internet Architectures](../12-future-internet-architectures/README.md) | P4, SRv6, NDN, SCION, PQC, DTN, AI-native, 6G |

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Emerging Networking (Module 17)](../17-emerging-networking/README.md) | Quantum | Quantum internet |
| [Emerging Networking (Module 17)](../17-emerging-networking/README.md) | Icn | Information-centric networking |
| [Emerging Networking (Module 17)](../17-emerging-networking/README.md) | Scion | SCION architecture |


<div align="center">
**[⬆ Back to Top](#12-future-internet-architectures)** | **[📖 Module Index](../README.md)** | **[← Previous](../11-internet-resilience/README.md)** | **[Next →](../16-advanced-networking/README.md)**
</div>
