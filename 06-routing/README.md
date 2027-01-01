# Module 06: Routing

> **Prerequisites**: [Module 05: Network Layer](../05-network-layer/README.md)  
> **Estimated Time**: 6-8 hours  
> **Next Module**: [07-transport-layer](../07-transport-layer/README.md)

---

## 🎯 Learning Objectives

By the end of this module, you will be able to:

- [ ] Explain what routing is and why routers are needed
- [ ] Understand router architecture: control plane vs data plane
- [ ] Analyze routing tables and longest prefix match
- [ ] Compare static vs dynamic vs default routing
- [ ] Understand routing metrics and administrative distance
- [ ] Explain distance-vector, link-state, path-vector algorithms
- [ ] Configure/understand RIP, OSPF, IS-IS, BGP
- [ ] Understand route aggregation, redistribution, ECMP
- [ ] Explain convergence, loop prevention (split horizon, poison reverse)

---

## 📚 Table of Contents

| # | Topic | Status | Key Concepts |
|---|-------|--------|--------------|
| 06.1 | [What is Routing?](what-is-routing/README.md) | 📋 Planned | Path selection, forwarding vs routing |
| 06.2 | [Why Routers Are Needed](why-routers-needed/README.md) | 📋 Planned | Inter-network communication, broadcast containment |
| 06.3 | [Router Architecture](router-architecture/README.md) | 📋 Planned | Control plane, data plane, RIB, FIB |
| 06.4 | [Routing Tables](routing-tables/README.md) | 📋 Planned | Entries: prefix, next hop, interface, metric |
| 06.5 | [Routing Decisions](routing-decisions/README.md) | 📋 Planned | Longest prefix match, administrative distance |
| 06.6 | [Longest Prefix Match](longest-prefix-match/README.md) | 📋 Planned | Most specific route wins, trie lookup |
| 06.7 | [Static Routing](static-routing/README.md) | 📋 Planned | Manual, predictable, no overhead |
| 06.8 | [Dynamic Routing](dynamic-routing/README.md) | 📋 Planned | Automatic adaptation, protocol-based |
| 06.9 | [Default Routing](default-routing/README.md) | 📋 Planned | 0.0.0.0/0, ::/0, gateway of last resort |
| 06.10 | [Connected Routes](connected-routes/README.md) | 📋 Planned | Directly attached networks, AD=0 |
| 06.11 | [Administrative Distance](administrative-distance/README.md) | 📋 Planned | Trustworthiness, Cisco/Juniper values |
| 06.12 | [Routing Metrics](routing-metrics/README.md) | 📋 Planned | Hop count, bandwidth, delay, cost, composite |
| 06.13 | [Distance-Vector Routing](distance-vector-routing/README.md) | 📋 Planned | Bellman-Ford, periodic updates, slow convergence |
| 06.14 | [Link-State Routing](link-state-routing/README.md) | 📋 Planned | Dijkstra SPF, LSDB, fast convergence |
| 06.15 | [Path-Vector Routing](path-vector-routing/README.md) | 📋 Planned | BGP, AS path, loop prevention |
| 06.16 | [RIP](rip/README.md) | 📋 Planned | RFC 2453, hop count ≤15, timers |
| 06.17 | [OSPF](ospf/README.md) | 📋 Planned | RFC 2328, areas, LSA types, DR/BDR |
| 06.18 | [IS-IS](isis/README.md) | 📋 Planned | ISO 10589, Level 1/2, CLNS/TLV |
| 06.19 | [EIGRP Overview](eigrp-overview/README.md) | 📋 Planned | Cisco proprietary, DUAL, composite metric |
| 06.20 | [BGP](bgp/README.md) | 📋 Planned | RFC 4271, path vector, policy-rich |
| 06.21 | [Autonomous Systems](autonomous-systems/README.md) | 📋 Planned | AS numbers, 16-bit/32-bit, private/public |
| 06.22 | [Interior Gateway Protocols (IGP)](igp/README.md) | 📋 Planned | OSPF, IS-IS, RIP, EIGRP within AS |
| 06.23 | [Exterior Gateway Protocols (EGP)](egp/README.md) | 📋 Planned | BGP between ASes |
| 06.24 | [Route Aggregation](route-aggregation/README.md) | 📋 Planned | Summarization, supernetting, CIDR |
| 06.25 | [Route Redistribution](route-redistribution/README.md) | 📋 Planned | Between protocols, seed metrics, filtering |
| 06.26 | [ECMP](ecmp/README.md) | 📋 Planned | Equal-Cost Multi-Path, load balancing |
| 06.27 | [Policy-Based Routing](policy-based-routing/README.md) | 📋 Planned | PBR, source-based, ACL-driven |
| 06.28 | [Routing Loops](routing-loops/README.md) | 📋 Planned | Count to infinity, prevention |
| 06.29 | [Split Horizon](split-horizon/README.md) | 📋 Planned | Don't advertise back to source |
| 06.30 | [Poison Reverse](poison-reverse/README.md) | 📋 Planned | Advertise infinite metric back |
| 06.31 | [Convergence](convergence/README.md) | 📋 Planned | Time to consistent routing tables |
| 06.32 | [Control Plane and Data Plane](control-plane-data-plane/README.md) | 📋 Planned | Separation, RIB→FIB, SDN implications |
| 06.33 | [Routing Decisions with Examples](routing-decisions-examples/README.md) | 📋 Planned | Realistic scenario walkthroughs |

---

## 🔑 Key Terms Introduced

| Term | Definition | Module Reference |
|------|------------|------------------|
| **Routing** | Path selection for packet forwarding | 06.1 |
| **Control Plane** | Routing protocols, RIB construction | 06.3 |
| **Data Plane** | Packet forwarding using FIB | 06.3 |
| **RIB** | Routing Information Base | 06.3 |
| **FIB** | Forwarding Information Base | 06.3 |
| **Administrative Distance** | Route source trustworthiness | 06.11 |
| **Convergence** | Time to consistent routing state | 06.31 |
| **IGP** | Interior Gateway Protocol | 06.22 |
| **EGP** | Exterior Gateway Protocol | 06.23 |
| **ECMP** | Equal-Cost Multi-Path | 06.26 |
| **AS** | Autonomous System | 06.21 |

---

## 📐 Mermaid Diagrams

| Diagram | Description | File |
|---------|-------------|------|
| Router Architecture | Control plane vs data plane | `diagrams/router-architecture.mmd` |
| Longest Prefix Match | Trie-based lookup | `diagrams/lpm-trie.mmd` |
| Distance Vector | Bellman-Ford iteration | `diagrams/distance-vector.mmd` |
| Link State | SPF tree construction | `diagrams/link-state-spf.mmd` |
| OSPF Areas | Backbone, stub, NSSA | `diagrams/ospf-areas.mmd` |
| BGP Path Selection | Decision process flowchart | `diagrams/bgp-decision.mmd` |
| Route Redistribution | Protocol boundary exchange | `diagrams/redistribution.mmd` |
| Convergence Timeline | Event → update → SPF → FIB | `diagrams/convergence.mmd` |

---

## 🧪 Lab Exercises

| Lab | Description | Skills Practiced |
|-----|-------------|------------------|
| [Lab 06.1: Static Routing](../labs/06-static-routing/README.md) | Configure, verify, troubleshoot | Static routes |
| [Lab 06.2: OSPF Configuration](../labs/06-ospf-config/README.md) | Areas, LSAs, DR election | OSPF operations |
| [Lab 06.3: BGP Basics](../labs/06-bgp-basics/README.md) | eBGP/iBGP, path attributes | BGP operations |
| [Lab 06.4: Route Redistribution](../labs/06-redistribution/README.md) | OSPF↔BGP, filtering | Redistribution |

---

## 📖 Further Reading

### RFCs (Primary Sources)
- [RFC 2453](https://www.rfc-editor.org/rfc/rfc2453) — RIPv2
- [RFC 2328](https://www.rfc-editor.org/rfc/rfc2328) — OSPFv2
- [RFC 5340](https://www.rfc-editor.org/rfc/rfc5340) — OSPFv3
- [RFC 1195](https://www.rfc-editor.org/rfc/rfc1195) — IS-IS
- [RFC 4271](https://www.rfc-editor.org/rfc/rfc4271) — BGP-4
- [RFC 4456](https://www.rfc-editor.org/rfc/rfc4456) — BGP Route Reflection
- [RFC 7911](https://www.rfc-editor.org/rfc/rfc7911) — BGP Add-Paths

### Textbooks
- Kurose & Ross, Ch. 4.3-4.4 (Routing algorithms)
- Tanenbaum & Wetherall, Ch. 5 (Network Layer: Routing)
- Doyle, *Routing TCP/IP* Vol 1 & 2
- Halabi, *Internet Routing Architectures* (BGP)

---

## ✅ Completion Checklist

- [ ] All 33 topics written with 16-section structure
- [ ] All Mermaid diagrams created and validated
- [ ] Cross-references to Modules 05, 07, 15, 16 working
- [ ] Glossary terms added to [GLOSSARY.md](../GLOSSARY.md)
- [ ] RFC references added to [REFERENCES.md](../REFERENCES.md)
- [ ] Lab exercises created and tested
- [ ] Peer review completed

---

## 🔗 Cross-References

| Topic | Related Modules | Connection |
|-------|----------------|------------|
| Static vs Dynamic Routing | [Module 05](../05-network-layer/README.md#0534-ip-forwarding), [Module 11](../11-network-devices-and-infrastructure/README.md#112-router-architecture) | IP forwarding → Router control/data plane |
| Distance Vector (RIP, EIGRP) | [Module 07](../07-transport-layer/README.md#0714-timers), [Module 15](../15-modern-internet-architecture/README.md#153-bgp-in-the-global-internet) | Timer-based updates → BGP path vector |
| Link State (OSPF, IS-IS) | [Module 11](../11-network-devices-and-infrastructure/README.md#112-router-architecture), [Module 14](../14-virtualization-and-cloud-networking/README.md#142-vxlan-data-plane--control-plane) | SPF on routers → SPF in EVPN control plane |
| Path Vector (BGP) | [Module 15](../15-modern-internet-architecture/README.md#153-bgp-in-the-global-internet), [Module 16](../16-advanced-networking/README.md#02-segment-routing) | Internet BGP → Segment Routing BGP |
| Route Redistribution & Policy | [Module 14](../14-virtualization-and-cloud-networking/README.md#144-cloud-provider-networking), [Module 15](../15-modern-internet-architecture/README.md#156-peering-strategy--economics) | Cloud route leaking → Peering policy communities |
| Convergence & Fast Reroute | [Module 12](../12-network-performance/README.md#126-data-center-network-performance), [Module 16](../16-advanced-networking/README.md#01-mpls--mpls-te) | Data center performance → MPLS FRR/TI-LFA |
| Segment Routing (SR-MPLS, SRv6) | [Module 16](../16-advanced-networking/README.md#02-segment-routing), [Module 14](../14-virtualization-and-cloud-networking/README.md#142-vxlan-data-plane--control-plane) | Core SR → SRv6 in EVPN services |

---



<div align="center">

**[⬆ Back to Top](#module-06-routing)** | **[📖 Previous Module](../05-network-layer/README.md)** | **[📖 Next Module →](../07-transport-layer/README.md)** | **[🏠 Repository Root](../README.md)**

</div>