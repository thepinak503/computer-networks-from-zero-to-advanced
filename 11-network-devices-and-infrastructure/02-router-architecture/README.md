[Home](../../README.md) > [Module 11](../README.md) > Router Architecture

---

# Router Architecture

> **Module 11, Topic 2** | **Status**: 📋 Planned | **Estimated Effort**: 3-4 hours

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Distinguish control plane vs data plane responsibilities
- [ ] Explain RIB (Routing Information Base) and FIB (Forwarding Information Base) construction
- [ ] Describe line card architecture and distributed forwarding
- [ ] Understand packet processing pipeline (ingress → fabric → egress)
- [ ] Analyze router redundancy and high availability mechanisms
- [ ] Compare software vs hardware-based forwarding

---

## 🧠 Mental Model

```
┌─────────────────────────────────────────────────────────────────────┐
│                         ROUTER ARCHITECTURE                          │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │                    CONTROL PLANE (CPU)                       │    │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐    │    │
│  │  │ Routing  │  │  RIB     │  │  FIB     │  │  Mgmt    │    │    │
│  │  │ Protocols│──►│ (Routes) │──►│ (HW Fwd) │──►│  Plane   │    │    │
│  │  │ OSPF,BGP │  │          │  │  Push    │  │  SSH/SNMP│    │    │
│  │  │ IS-IS,RIP│  │          │  │  to LCs  │  │  Netconf │    │    │
│  │  └──────────┘  └──────────┘  └────┬─────┘  └──────────┘    │    │
│  └───────────────────────────────────│──────────────────────────┘    │
│                                      │ FIB Download                   │
│                                      ▼                               │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │                    DATA PLANE (LINE CARDS)                   │    │
│  │                                                              │    │
│  │  LC1 ──┐  LC2 ──┐  LC3 ──┐  LC4 ──┐        ┌──────────┐     │    │
│  │  ▼      ▼      ▼      ▼      ▼        │  FABRIC  │     │    │
│  │ ┌─────────────────────────────────────┐ │ (Crossbar│     │    │
│  │ │        INGRESS PIPELINE             │ │  / Clos) │     │    │
│  │ │  Parse → Lookup → Modify → Queue    │ └────┬─────┘     │    │
│  │ └─────────────────────────────────────┘      │           │    │
│  │                                              ▼           │    │
│  │ ┌─────────────────────────────────────────────────────┐  │    │
│  │ │              EGRESS PIPELINE                         │  │    │
│  │ │  Queue → Schedule → Modify → Encapsulate → Transmit │  │    │
│  │ └─────────────────────────────────────────────────────┘  │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 📚 Core Concepts

### 1. Control Plane vs Data Plane

| Aspect | Control Plane | Data Plane |
|--------|---------------|------------|
| **Function** | Build topology, compute routes | Forward packets at line rate |
| **Processing** | Complex, variable latency | Simple, deterministic latency |
| **Hardware** | General-purpose CPU (x86, ARM) | Specialized ASICs, NPUs |
| **Protocols** | OSPF, IS-IS, BGP, RSVP, LDP | IPv4/IPv6, MPLS, VXLAN |
| **State** | RIB, LSDB, BGP table, ARP/NDP | FIB, Adjacency table, Labels |
| **Failure Impact** | Routing convergence | Packet loss (if no redundancy) |

#### Control Plane Responsibilities
```
┌─────────────────────────────────────────────────────────────┐
│                  CONTROL PLANE TASKS                         │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  1. NEIGHBOR DISCOVERY                                       │
│     ├── Hello / Keepalive processing                        │
│     ├── Adjacency formation (OSPF, IS-IS, BGP)             │
│     └── BFD (Bidirectional Forwarding Detection)           │
│                                                              │
│  2. TOPOLOGY BUILDING                                        │
│     ├── Link-State Database (LSDB) - OSPF/IS-IS            │
│     ├── BGP Path Database                                   │
│     └── Traffic Engineering Database (TED)                 │
│                                                              │
│  3. ROUTE COMPUTATION                                        │
│     ├── SPF (Dijkstra) - OSPF/IS-IS                        │
│     ├── BGP Best Path Selection                             │
│     ├── CSPF (Constrained SPF) - RSVP-TE/SR-TE             │
│     └── ECMP / Unequal Cost Load Balancing                 │
│                                                              │
│  4. RIB MAINTENANCE                                          │
│     ├── Route installation / withdrawal                     │
│     ├── Redistribution between protocols                    │
│     ├── Policy application (route-maps, prefix-lists)      │
│     └── RIB → FIB compilation                               │
│                                                              │
│  5. MANAGEMENT & MONITORING                                  │
│     ├── CLI / NETCONF / gNMI / RESTCONF                     │
│     ├── SNMP / Streaming Telemetry                          │
│     ├── Logging / Syslog / Trace                            │
│     └── High Availability (NSR, NSF, GR)                   │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

### 2. RIB (Routing Information Base) & FIB (Forwarding Information Base)

```
┌─────────────────────────────────────────────────────────────┐
│              RIB → FIB COMPILATION FLOW                      │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Routing Protocols                                           │
│  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐            │
│  │  OSPF   │ │  IS-IS  │ │   BGP   │ │ Static  │            │
│  └────┬────┘ └────┬────┘ └────┬────┘ └────┬────┘            │
│       │           │           │           │                  │
│       └───────────┼───────────┼───────────┘                  │
│                   ▼                                           │
│         ┌─────────────────┐                                   │
│         │   RIB (Control  │  All routes, all attributes,     │
│         │    Plane View)  │  multiple paths per prefix       │
│         └────────┬────────┘                                   │
│                  │                                            │
│      ┌───────────┼───────────┐                                │
│      ▼           ▼           ▼                                │
│  ┌─────────┐ ┌─────────┐ ┌─────────┐                          │
│  │ Best    │ │ Policy  │ │ ECMP    │                          │
│  │ Path    │ │ Filter  │ │ Group   │                          │
│  │ Select  │ │ Apply   │ │ Form    │                          │
│  └────┬────┘ └────┬────┘ └────┬────┘                          │
│       │           │           │                                │
│       └───────────┼───────────┘                                │
│                   ▼                                           │
│         ┌─────────────────┐                                   │
│         │   FIB (Data     │  One entry per prefix,           │
│         │    Plane View)  │  optimized for lookup (trie)     │
│         └────────┬────────┘                                   │
│                  │                                            │
│         ┌────────┴────────┐                                   │
│         ▼                 ▼                                   │
│   ┌──────────┐       ┌──────────┐                             │
│   │ Line     │       │ Line     │  FIB pushed to             │
│   │ Card 1   │  ...  │ Card N   │  all line cards            │
│   └──────────┘       └──────────┘                             │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### RIB vs FIB Comparison

| Property | RIB | FIB |
|----------|-----|-----|
| **Location** | Control Plane (RP/CPU) | Data Plane (Line Card ASIC) |
| **Content** | All learned routes + attributes | Best path only, forwarding-ready |
| **Structure** | Prefix tree, protocol-specific | Optimized trie / hash / TCAM |
| **Update Rate** | Seconds to minutes | Milliseconds (incremental) |
| **Size** | 1M+ routes (full internet) | Same prefixes, compressed |
| **Lookup** | Not used for forwarding | Every packet |

---

### 3. Line Card Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    LINE CARD BLOCK DIAGRAM                   │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                  PHYSICAL INTERFACES                 │    │
│  │  ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐      │    │
│  │  │ 100G │ │ 100G │ │ 400G │ │ 400G │ │ 10G  │ ...  │    │
│  │  │ QSFP │ │ QSFP │ │ QSFP │ │ QSFP │ │ SFP+ │      │    │
│  │  └──┬───┘ └──┬───┘ └──┬───┘ └──┬───┘ └──┬───┘      │    │
│  └─────┼─────────┼─────────┼─────────┼──────────────┘    │
│        │         │         │         │                    │
│        ▼         ▼         ▼         ▼                    │
│  ┌─────────────────────────────────────────────────────┐    │
│  │              MAC / PHY LAYER (SerDes)                │    │
│  │  PCS/PMA/PMD, FEC (RS-FEC, FC-FEC, KR-FEC)          │    │
│  └─────────────────────┬────────────────────────────────┘    │
│                        │                                      │
│                        ▼                                      │
│  ┌─────────────────────────────────────────────────────┐    │
│  │              INGRESS PROCESSING PIPELINE             │    │
│  │  ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐        │    │
│  │  │ Parse  │ │ Lookup │ │ Modify │ │ Queue  │        │    │
│  │  │ /Edit  │ │(FIB/ACL)│ │(TTL,QoS)│ │ Manager│        │    │
│  │  └────────┘ └────────┘ └────────┘ └────────┘        │    │
│  └─────────────────────┬────────────────────────────────┘    │
│                        │                                      │
│                        ▼                                      │
│  ┌─────────────────────────────────────────────────────┐    │
│  │              FABRIC INTERFACE                        │    │
│  │  Cell segmentation, VOQ, Credit-based flow control  │    │
│  └─────────────────────┬────────────────────────────────┘    │
│                        │                                      │
│                        ▼                                      │
│  ┌─────────────────────────────────────────────────────┐    │
│  │              EGRESS PROCESSING PIPELINE              │    │
│  │  ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐        │    │
│  │  │ Queue  │ │Schedule│ │ Modify │ │Encaps/ │        │    │
│  │  │ Mgmt   │ │(WFQ/SP)│ │(Rewrite)│ │ Transmit│       │    │
│  │  └────────┘ └────────┘ └────────┘ └────────┘        │    │
│  └─────────────────────────────────────────────────────┘    │
│                        │                                      │
│                        ▼                                      │
│  ┌─────────────────────────────────────────────────────┐    │
│  │              MAC / PHY LAYER (SerDes)                │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │              LINE CARD CPU (Optional)                │    │
│  │  Local control, diagnostics, slow-path packets      │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Line Card Types

| Type | Description | Use Case |
|------|-------------|----------|
| **Fixed-Function ASIC** | Hardcoded pipeline (IPv4/IPv6/MPLS) | High-density, cost-effective |
| **Programmable (P4)** | User-defined parse/match/action | Flexibility, new protocols |
| **NPU-based** | Network Processor (EZchip, Cavium) | Complex features, deep inspection |
| **Hybrid** | Fixed + programmable regions | Best of both worlds |

---

### 4. Packet Processing Pipeline

#### Ingress Pipeline
```
Packet In
    │
    ▼
┌─────────────────────┐
│  PARSER / EDIT      │  • Identify headers (L2/L3/L4/MPLS/VXLAN)
│                     │  • Strip/insert tags (VLAN, MPLS, VXLAN)
│  • Header extract   │  • Compute metadata (hash, class)
│  • Key generation   │  • Checksum verification (optional)
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│  LOOKUP (TCAM/SRAM) │  • LPM: IPv4/IPv6 destination
│                     │  • Exact: MAC, MPLS label, ACL
│  • FIB lookup       │  • Policy: PBR, ACL, QoS class
│  • Adjacency fetch  │  • Result: Next-hop, interface, action
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│  MODIFY / ACTION    │  • TTL decrement, checksum update
│                     │  • QoS marking (DSCP, PCP, EXP)
│  • Header rewrite   │  • MPLS push/swap/pop
│  • Encap/decap      │  • VXLAN/GRE encaps/decap
│  • Counter update   │  • Sample for telemetry
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│  QUEUE / VOQ        │  • Virtual Output Queue per egress
│                     │  • Priority Group (PG) assignment
│  • Enqueue          │  • Buffer allocation (dynamic/static)
│  • Congestion mark  │  • PFC / ECN marking
└─────────────────────┘
```

#### Egress Pipeline
```
Fabric Cell In
    │
    ▼
┌─────────────────────┐
│  REASSEMBLE         │  • Cell → Packet reconstruction
│                     │  • Reorder if needed
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│  QUEUE / SCHEDULE   │  • Per-port, per-priority queues
│                     │  • SP, WRR, DWRR, WFQ, CIR/PIR
│  • Dequeue          │  • Shaping / Policing
│  • Scheduler        │  • Hierarchical QoS (H-QoS)
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│  MODIFY / REWRITE   │  • MAC rewrite (src/dst)
│                     │  • VLAN push/pop/swap
│  • Header rewrite   │  • MPLS TTL decrement
│  • Checksum         │  • Tunnel encap (VXLAN, GRE)
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│  TRANSMIT           │  • SerDes, PCS, FEC
│                     │  • Timestamp (PTP/IEEE 1588)
│  • PHY/MAC          │  • Loopback / mirror
└─────────────────────┘
    │
    ▼
Packet Out
```

---

### 5. Router Redundancy & High Availability

| Mechanism | Scope | Switchover Time | Description |
|-----------|-------|-----------------|-------------|
| **NSR** (Non-Stop Routing) | Control Plane | 0 ms | Backup RP has full routing state |
| **NSF** (Non-Stop Forwarding) | Data Plane | < 50 ms | Line cards continue forwarding during RP failover |
| **GR** (Graceful Restart) | Protocol | Seconds | Neighbors help maintain forwarding |
| **BFD** | Link/Path | < 50 ms | Sub-second failure detection |
| **VRRP/HSRP** | Gateway | < 1 sec | First-hop redundancy |
| **MC-LAG** | Link | < 50 ms | Multi-chassis link aggregation |

```
┌─────────────────────────────────────────────────────────────┐
│              HIGH AVAILABILITY ARCHITECTURE                  │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│   ┌──────────────────┐     ┌──────────────────┐             │
│   │   ACTIVE RP      │     │   STANDBY RP     │             │
│   │  (Control Plane) │────►│  (Hot Standby)   │             │
│   │                  │ Sync│                  │             │
│   │  • Routing Prot  │     │  • Mirrored RIB  │             │
│   │  • RIB/FIB Build │     │  • State Sync    │             │
│   │  • Mgmt Plane    │     │  • Ready to take │             │
│   └────────┬─────────┘     └────────┬─────────┘             │
│            │                        │                        │
│            │    FIB Download        │                        │
│            ▼                        ▼                        │
│   ┌──────────────────────────────────────────┐              │
│   │            LINE CARDS (Data Plane)       │              │
│   │  ┌────────┐ ┌────────┐ ┌────────┐        │              │
│   │  │  LC 1  │ │  LC 2  │ │  LC N  │ ...    │              │
│   │  │        │ │        │ │        │        │              │
│   │  │ Local  │ │ Local  │ │ Local  │        │              │
│   │  │ FIB    │ │ FIB    │ │ FIB    │        │              │
│   │  └────────┘ └────────┘ └────────┘        │              │
│   └──────────────────────────────────────────┘              │
│                                                              │
│   ✓ NSR: Standby has full routing state                      │
│   ✓ NSF: LCs keep forwarding during RP switchover           │
│   ✓ ISSU: In-Service Software Upgrade                       │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **IP Forwarding / LPM** | [Module 05](../05-network-layer/05-ip-forwarding-longest-prefix-match/README.md) | Core data plane function |
| **Routing Protocols** | [Module 06](../06-routing/README.md) | Control plane route computation |
| **BGP / Policy** | [Module 06](../06-routing/11-bgp-in-practice/README.md) | Internet routing control plane |
| **Segment Routing** | [Module 06](../06-routing/12-segment-routing/README.md) | Modern forwarding paradigm |
| **Linux Kernel Forwarding** | [Module 16](../16-advanced-networking/06-linux-kernel-networking/README.md) | Software router implementation |
| **Cloud Router** | [Module 14](../14-virtualization-and-cloud-networking/07-cloud-networking/README.md) | Virtualized router in cloud |

---

## 🧪 Practical Exercises

### Lab 1: Control Plane Exploration
```bash
# Cisco IOS-XR / NX-OS
show rib ipv4 summary
show rib ipv4 192.168.1.0/24 detail
show cef ipv4 192.168.1.0/24 detail
show cef inconsistency

# Juniper JunOS
show route table inet.0 extensive
show route forwarding-table destination 192.168.1.0/24
show krt queue
```

### Lab 2: Data Plane Verification
```bash
# Check FIB sync across line cards
show platform hardware cef synchronization
show cef state

# Packet capture on line card
debug platform packet-trace start
debug platform packet-trace stop
show platform packet-trace summary
```

### Lab 3: HA State Verification
```bash
# NSR/NSF status
show nsr summary
show nsf status
show redundancy state

# BFD sessions
show bfd neighbors detail
```

---

## 📖 Further Reading

### Vendor Architecture Guides
- [Cisco IOS-XR Architecture](https://www.cisco.com/c/en/us/td/docs/iosxr/architecture/ios-xr-architecture.html)
- [Juniper PTX Series Architecture](https://www.juniper.net/documentation/us/en/software/ptx/ptx-architecture/topics/concept/ptx-architecture-overview.html)
- [Arista EOS Architecture](https://www.arista.com/assets/data/pdf/Whitepapers/Arista-EOS-Architecture.pdf)
- [Nokia 7750 SR Architecture](https://www.nokia.com/networks/routers/7750-service-router/)

### Academic Papers
- "Router Architecture for the Next Generation Internet" (Partridge et al.)
- "High Performance Router Architecture" (McKeown)
- "The Case for Programmable Routers" (Bosshart et al., P4)

### Standards & RFCs
- RFC 3684 - "Router Requirements"
- RFC 4724 - "Graceful Restart Mechanism for BGP"
- RFC 5880 - "Bidirectional Forwarding Detection (BFD)"
- RFC 8342 - "Network Management Datastore Architecture (NMDA)"

---

## 🔄 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [← Switch Architecture](../01-switch-architecture/README.md) | [Module 11 Overview](../README.md) | [Load Balancers →](../03-load-balancers/README.md) |

---

*Last Updated: 2024 | Module 11: Network Devices & Infrastructure*