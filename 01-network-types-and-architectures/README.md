# Module 01: Network Types and Architectures

> **Prerequisites**: [Module 00: Introduction](../00-introduction/README.md)  
> **Estimated Time**: 4-6 hours  
> **Previous Module**: [← Previous: Module 00](../00-introduction/README.md)  
> **Next Module**: [Next: Module 02 →](../02-network-models/README.md)  
> **Home**: [🏠 Repository Root](../README.md)

---

## 📖 Module Introduction

This module explores the different ways networks can be classified and organized. You'll learn to distinguish networks by geographic scope (PAN through WAN), understand architectural patterns (client-server vs peer-to-peer), and analyze how topology choices affect performance, reliability, and cost. These concepts form the vocabulary for describing any network you encounter.

---

## 🎯 Learning Objectives

By the end of this module, you will be able to:

- [ ] Classify networks by geographic scope (PAN, LAN, WLAN, CAN, MAN, WAN, SAN)
- [ ] Differentiate Internet, intranet, and extranet
- [ ] Compare peer-to-peer vs client-server architectures
- [ ] Analyze network topologies: bus, star, ring, mesh, tree, hybrid
- [ ] Distinguish physical vs logical topology
- [ ] Apply network design considerations

---

## 📚 Table of Contents

| # | Topic | Status | Key Concepts |
|---|-------|--------|--------------|
| 01.1 | [PAN (Personal Area Network)](pan/README.md) | 📋 Planned | Bluetooth, Zigbee, NFC, body area networks |
| 01.2 | [LAN (Local Area Network)](lan/README.md) | 📋 Planned | Ethernet, Wi-Fi, single broadcast domain |
| 01.3 | [WLAN (Wireless LAN)](wlan/README.md) | 📋 Planned | IEEE 802.11, access points, stations |
| 01.4 | [CAN (Campus Area Network)](can/README.md) | 📋 Planned | Multi-building, fiber backbone |
| 01.5 | [MAN (Metropolitan Area Network)](man/README.md) | 📋 Planned | City-wide, Metro Ethernet, dark fiber |
| 01.6 | [WAN (Wide Area Network)](wan/README.md) | 📋 Planned | Leased lines, MPLS, Internet, global scope |
| 01.7 | [SAN (Storage Area Network)](san/README.md) | 📋 Planned | Fibre Channel, iSCSI, block storage |
| 01.8 | [Enterprise Networks](enterprise-networks/README.md) | 📋 Planned | Hierarchical design, core/distribution/access |
| 01.9 | [Data Center Networks](data-center-networks/README.md) | 📋 Planned | Spine-leaf, high bandwidth, low latency |
| 01.10 | [Home Networks](home-networks/README.md) | 📋 Planned | Router/AP combo, NAT, simple topology |
| 01.11 | [Internet, Intranet, Extranet](internet-intranet-extranet/README.md) | 📋 Planned | Public vs private vs partner access |
| 01.12 | [Peer-to-Peer Architecture](peer-to-peer-architecture/README.md) | 📋 Planned | Equal nodes, no central server, BitTorrent |
| 01.13 | [Client-Server Architecture](client-server-architecture/README.md) | 📋 Planned | Request/response, scalability patterns |
| 01.14 | [Centralized vs Decentralized](centralized-vs-decentralized/README.md) | 📋 Planned | Control plane distribution |
| 01.15 | [Network Topologies Overview](network-topologies-overview/README.md) | 📋 Planned | Taxonomy, selection criteria |
| 01.16 | [Bus Topology](bus-topology/README.md) | 📋 Planned | Shared medium, CSMA/CD, obsolete |
| 01.17 | [Star Topology](star-topology/README.md) | 📋 Planned | Central hub/switch, dominant today |
| 01.18 | [Ring Topology](ring-topology/README.md) | 📋 Planned | Token passing, FDDI, resilient variants |
| 01.19 | [Mesh Topology](mesh-topology/README.md) | 📋 Planned | Full vs partial, routing complexity |
| 01.20 | [Tree Topology](tree-topology/README.md) | 📋 Planned | Hierarchical, scalable, root failure risk |
| 01.21 | [Hybrid Topology](hybrid-topology/README.md) | 📋 Planned | Combining types, real-world networks |
| 01.22 | [Physical vs Logical Topology](physical-vs-logical-topology/README.md) | 📋 Planned | Wiring vs signal flow, Wi-Fi example |
| 01.23 | [Network Design Considerations](network-design-considerations/README.md) | 📋 Planned | Scalability, availability, cost, security |

---

## 🔑 Key Terms Introduced

| Term | Definition | Module Reference |
|------|------------|------------------|
| **PAN** | Personal Area Network (~10m range) | 01.1 |
| **LAN** | Local Area Network (building/campus) | 01.2 |
| **WLAN** | Wireless Local Area Network | 01.3 |
| **CAN** | Campus Area Network | 01.4 |
| **MAN** | Metropolitan Area Network (city) | 01.5 |
| **WAN** | Wide Area Network (global) | 01.6 |
| **SAN** | Storage Area Network | 01.7 |
| **Topology** | Arrangement of network elements | 01.15 |
| **Physical Topology** | Actual cable layout | 01.22 |
| **Logical Topology** | Signal/data flow paths | 01.22 |
| **Intranet** | Private organizational network | 01.11 |
| **Extranet** | Controlled external access to intranet | 01.11 |

---

## 📐 Mermaid Diagrams

| Diagram | Description | File |
|---------|-------------|------|
| Network Scope Comparison | PAN→LAN→CAN→MAN→WAN scale | `diagrams/network-scopes.mmd` |
| Topology Gallery | All 6 topologies side-by-side | `diagrams/topologies.mmd` |
| Enterprise Hierarchical | Core/Distribution/Access layers | `diagrams/enterprise-hierarchical.mmd` |
| Data Center Spine-Leaf | Modern DC topology | `diagrams/spine-leaf.mmd` |
| Physical vs Logical | Wi-Fi star physical, mesh logical | `diagrams/physical-vs-logical.mmd` |

---

## 🧪 Lab Exercises

| Lab | Description | Skills Practiced |
|-----|-------------|------------------|
| [Lab 01.1: Identify Network Type](../labs/01-identify-network-type/README.md) | Classify networks by scope | Network classification |
| [Lab 01.2: Topology Analysis](../labs/01-topology-analysis/README.md) | Map physical vs logical | Topology mapping |
| [Lab 01.3: Home Network Design](../labs/01-home-network-design/README.md) | Design SOHO network | Requirements → topology |

---

## 📖 Further Reading

### Standards
- [IEEE 802.3](https://standards.ieee.org/ieee/802.3/) — Ethernet (LAN)
- [IEEE 802.11](https://standards.ieee.org/ieee/802.11/) — Wi-Fi (WLAN)
- [ANSI T11](https://www.t11.org/) — Fibre Channel (SAN)

### Textbooks
- Kurose & Ross, Ch. 1.3-1.4 (Network types, topologies)
- Tanenbaum & Wetherall, Ch. 2 (Physical layer, topologies)

### Architecture References
- [Cisco Enterprise Architecture](https://www.cisco.com/c/en/us/solutions/enterprise/enterprise-network-architecture.html)
- [Leaf-Spine Architecture](https://www.cisco.com/c/en/us/solutions/data-center-virtualization/leaf-spine-architecture.html)

---

## ✅ Completion Checklist

- [ ] All 23 topics written with 16-section structure
- [ ] All Mermaid diagrams created and validated
- [ ] Cross-references to Modules 00, 02, 10, 11 working
- [ ] Glossary terms added to [GLOSSARY.md](../GLOSSARY.md)
- [ ] RFC/IEEE references added to [REFERENCES.md](../REFERENCES.md)
- [ ] Lab exercises created and tested
- [ ] Peer review completed

---

## 🔗 Cross-References

| Topic | Related Modules | Connection |
|-------|----------------|------------|
| Network Classification (PAN/LAN/WAN) | [Module 00](../00-introduction/README.md), [Module 10](../10-wireless-and-mobile-networks/README.md) | Basic definitions → wireless/mobile specifics |
| Topologies | [Module 04](../04-data-link-layer/README.md), [Module 11](../11-network-devices-and-infrastructure/README.md) | Logical topologies → physical switch/router implementations |
| Client-Server vs P2P | [Module 08](../08-application-layer/README.md), [Module 15](../15-modern-internet-architecture/README.md) | Architecture patterns → application/CDN architectures |
| Circuit vs Packet Switching | [Module 00](../00-introduction/README.md#008-packet-switching-history), [Module 05](../05-network-layer/README.md) | Historical concept → modern IP forwarding |
| Enterprise/Data Center Design | [Module 11](../11-network-devices-and-infrastructure/README.md), [Module 14](../14-virtualization-and-cloud-networking/README.md) | Network design → cloud/virtualized infrastructure |

---



<div align="center">

**[⬆ Back to Top](#module-01-network-types-and-architectures)** | **[📖 Previous Module](../00-introduction/README.md)** | **[📖 Next Module →](../02-network-models/README.md)** | **[🏠 Repository Root](../README.md)**

</div>