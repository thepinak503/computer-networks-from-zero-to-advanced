# Computer Networks — Zero to Advanced

[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/pinak/computer-networks-from-zero-to-advanced?style=social)](https://github.com/pinak/computer-networks-from-zero-to-advanced)
[![GitHub Issues](https://img.shields.io/github/issues/pinak/computer-networks-from-zero-to-advanced)](https://github.com/pinak/computer-networks-from-zero-to-advanced/issues)
[![Last Commit](https://img.shields.io/github/last-commit/pinak/computer-networks-from-zero-to-advanced)](https://github.com/pinak/computer-networks-from-zero-to-advanced/commits/main)

A comprehensive, textbook-quality Computer Networks learning resource that takes you from **absolute zero** to **advanced networking concepts**. Built for deep conceptual understanding — not exam prep, not cheat sheets, not definition dumps.

---

## 🧭 Quick Navigation

| **Start Here** | **Navigate** | **Reference** |
|:---:|:---:|:---:|
| **[🚀 Click here to get started](00-introduction/README.md)** | **[📋 Explore the complete syllabus](ROADMAP.md)** | **[📖 View glossary](GLOSSARY.md)** |
| | **[📚 Browse all modules](#learning-modules)** | **[🔗 Browse references](REFERENCES.md)** |

> **💡 Navigation Pattern**: Every page in this repository follows a consistent breadcrumb: **Homepage → Learning Path → Module → Chapter → Related Concepts → Next Chapter**. You'll always know where you are, what you're learning, and where to go next.

---

## 🎯 Mission

This repository exists to answer the **why** and **how** of computer networks:

- **Why** do computer networks exist?
- **How** are networks designed?
- **How** do devices communicate?
- **How** do protocols work?
- **What happens internally** when data travels across a network?
- **How** do modern networking technologies operate?
- **How** do different networking concepts fit together?

We think like a **university professor**, **networking engineer**, **protocol designer**, and **technical author** — all at once.

---

## 📚 Learning Philosophy

| Principle | Description |
|-----------|-------------|
| **Zero Assumptions** | You know nothing about networking. Every concept starts from first principles. |
| **Depth Over Breadth** | We explain *why* before *what*. No unexplained technical definitions. |
| **Real-World Analogies** | Complex topics grounded in intuitive, everyday comparisons. |
| **Packet-Level Thinking** | See what actually happens to data at every layer. |
| **Historical Context** | Understand *why* protocols were designed this way. |
| **Security-First Mindset** | Security implications woven into every topic. |

### Every Major Topic Follows This Structure

1. **Introduction** — What is it?
2. **Historical Background** — Why was it developed?
3. **Problem** — What problem does it solve?
4. **Intuition** — Real-world analogies
5. **Fundamentals** — Prerequisites
6. **Technical Explanation** — How it works
7. **Internal Working** — Behind the scenes
8. **Architecture** — Components & relationships
9. **Mermaid Diagrams** — Visual process flows
10. **Practical Examples** — Realistic scenarios
11. **Packet-Level Explanation** — Data transformation
12. **Protocol Details** — Standards & specifications
13. **Edge Cases** — Unusual situations
14. **Common Misconceptions** — Correcting assumptions
15. **Security Implications** — Relevant concerns
16. **Further Reading** — Authoritative references

---

## 🛤️ How to Use This Repository

### Choose Your Starting Point

| Your Background | Recommended Path |
|-----------------|------------------|
| **Complete beginner** — Never studied networking | [🚀 Start at Module 00](00-introduction/README.md) — What is communication? What is a network? Why do networks exist? Basic terminology. |
| **Some CS background** — Know basics of computers | [⏭️ Jump to Module 02](02-network-models/README.md) — OSI model, TCP/IP model, layer responsibilities, encapsulation. |
| **Networking experience** — Want advanced topics | [🔬 Explore Module 16](16-advanced-networking/README.md) — MPLS, Segment Routing, P4, eBPF, DPDK, Linux kernel networking. |
| **Want the big picture first** | [🗺️ Read End-to-End Journeys](end-to-end-journeys/README.md) — Complete communication flows: LAN, cross-network routing, website loading, DNS, TCP handshake, HTTPS, Wi-Fi, mobile internet, global packet travel. |
| **Reference lookup** | [🔍 Search the Glossary](GLOSSARY.md) or [📚 Browse References](REFERENCES.md) for RFCs and standards. |

### Learning Path Structure

```
┌─────────────────────────────────────────────────────────────────────┐
│  HOMEPAGE (this README)                                             │
│  ├── Quick Navigation → Module 00 → Module 01 → ... → Module 17    │
│  ├── Progress Tracker → Check off topics as you complete them       │
│  └── Reference Links → Glossary, References, Roadmap, Diagrams      │
└─────────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────────┐
│  MODULE README (e.g., 05-network-layer/README.md)                   │
│  ├── Module Overview & Learning Objectives                          │
│  ├── Prerequisites (links to prior modules)                         │
│   ├── Topic 1 → Topic 2 → Topic 3 (sequential learning)            │
│  ├── Cross-References (related concepts in other modules)           │
│  └── Next Steps (what to study after this module)                   │
└─────────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────────┐
│  TOPIC README (e.g., 05-network-layer/ipv4/README.md)               │
│  ├── Breadcrumb: Homepage → Module 05 → IPv4                       │
│  ├── 16-section structured content (per Learning Philosophy)        │
│  ├── Mermaid diagrams (render natively on GitHub)                   │
│  ├── Packet-level walkthroughs                                      │
│  ├── "Related Concepts" sidebar (bidirectional links)               │
│  └── "Next Chapter" / "Previous Chapter" navigation                 │
└─────────────────────────────────────────────────────────────────────┘
```

### Study Tips for Maximum Retention

1. **Read sequentially** within each module — topics build on each other
2. **Use the glossary** — every technical term links to its definition
3. **Visualize with diagrams** — all Mermaid diagrams render on GitHub
4. **Trace packets** — follow the packet examples in `packet-examples/`
5. **Do the labs** — hands-on exercises in `labs/` reinforce concepts
6. **Check cross-references** — "Related Concepts" sections connect ideas across modules
7. **Review the roadmap** — track your progress in [ROADMAP.md](ROADMAP.md)

---

## ✅ Progress Tracker

Track your learning journey by checking off completed topics. **Tip**: Open [ROADMAP.md](ROADMAP.md) in a separate tab for a detailed, interactive checklist.

### Foundation Modules (00–02)
- [ ] **Module 00** — [Introduction to Computer Networks](00-introduction/README.md)
  - [ ] What is Communication?
  - [ ] What is a Computer Network?
  - [ ] Why Do Networks Exist?
  - [ ] Basic Network Terminology
  - [ ] Network Classification
- [ ] **Module 01** — [Network Types & Architectures](01-network-types-and-architectures/README.md)
  - [ ] LAN, WAN, MAN, PAN, CAN
  - [ ] Network Topologies (Bus, Star, Ring, Mesh, Hybrid)
  - [ ] Client-Server vs Peer-to-Peer
  - [ ] Network Architecture Overview
- [ ] **Module 02** — [Network Models (OSI, TCP/IP)](02-network-models/README.md)
  - [ ] OSI 7-Layer Model Deep Dive
  - [ ] TCP/IP 4-Layer Model
  - [ ] Layer Responsibilities & Encapsulation
  - [ ] Protocol Data Units (PDUs)
  - [ ] Comparing OSI vs TCP/IP

### Core Protocol Stack (03–08)
- [ ] **Module 03** — [Physical Layer](03-physical-layer/README.md)
  - [ ] Signals, Bandwidth, Throughput, Latency
  - [ ] Transmission Media (Copper, Fiber, Wireless)
  - [ ] Encoding & Modulation
  - [ ] Multiplexing (TDM, FDM, CDM, WDM)
  - [ ] Physical Layer Standards
- [ ] **Module 04** — [Data Link Layer](04-data-link-layer/README.md)
  - [ ] Framing, Error Detection, Flow Control
  - [ ] MAC Addressing & ARP
  - [ ] Ethernet (IEEE 802.3) Deep Dive
  - [ ] Switching & VLANs
  - [ ] PPP, HDLC, Wireless Data Link
- [ ] **Module 05** — [Network Layer & IP](05-network-layer/README.md)
  - [ ] IPv4 Addressing & Subnetting
  - [ ] IPv6 Addressing & Transition
  - [ ] IP Routing & Forwarding
  - [ ] ICMP, IGMP
  - [ ] NAT & Private Addressing
- [ ] **Module 06** — [Routing](06-routing/README.md)
  - [ ] Static vs Dynamic Routing
  - [ ] Distance Vector (RIP, EIGRP)
  - [ ] Link State (OSPF, IS-IS)
  - [ ] Path Vector (BGP)
  - [ ] Route Redistribution & Policy
- [ ] **Module 07** — [Transport Layer (TCP/UDP)](07-transport-layer/README.md)
  - [ ] Ports, Sockets, Multiplexing
  - [ ] UDP — Connectionless Transport
  - [ ] TCP — Reliable Byte Stream
  - [ ] TCP Connection Management (3-Way Handshake)
  - [ ] TCP Flow Control, Congestion Control, Retransmission
- [ ] **Module 08** — [Application Layer](08-application-layer/README.md)
  - [ ] DNS — Domain Name System
  - [ ] HTTP/HTTPS — Web Protocols
  - [ ] Email (SMTP, POP3, IMAP)
  - [ ] File Transfer (FTP, SFTP, TFTP)
  - [ ] Network Management (SNMP, Netconf)

### Specialized Domains (09–13)
- [ ] **Module 09** — [Network Security](09-network-security/README.md)
  - [ ] Cryptography Foundations
  - [ ] TLS/SSL Deep Dive
  - [ ] IPsec & VPNs
  - [ ] Firewalls & IDS/IPS
  - [ ] Network Attacks & Mitigations
- [ ] **Module 10** — [Wireless & Mobile Networks](10-wireless-and-mobile-networks/README.md)
  - [ ] Wi-Fi (IEEE 802.11) Standards
  - [ ] Cellular Networks (4G LTE, 5G NR)
  - [ ] Mobile IP & Handover
  - [ ] Wireless Security (WPA2, WPA3)
  - [ ] IoT Protocols (LoRaWAN, Zigbee, BLE)
- [ ] **Module 11** — [Network Devices & Infrastructure](11-network-devices-and-infrastructure/README.md)
  - [ ] Routers, Switches, Firewalls
  - [ ] Load Balancers, Proxies, Gateways
  - [ ] Data Center Architecture
  - [ ] Network Cabling & Patch Panels
  - [ ] Power & Cooling Considerations
- [ ] **Module 12** — [Network Performance & Congestion](12-network-performance/README.md)
  - [ ] Latency, Jitter, Throughput, Loss
  - [ ] QoS & Traffic Shaping
  - [ ] Congestion Control Algorithms
  - [ ] Network Monitoring & Telemetry
  - [ ] Capacity Planning
- [ ] **Module 13** — [Network Management & Troubleshooting](13-network-management-and-troubleshooting/README.md)
  - [ ] Network Monitoring Tools
  - [ ] Logging & Alerting
  - [ ] Troubleshooting Methodology
  - [ ] Packet Analysis with Wireshark
  - [ ] Common Issues & Solutions

### Modern & Advanced (14–17)
- [ ] **Module 14** — [Virtualization & Cloud Networking](14-virtualization-and-cloud-networking/README.md)
  - [ ] VXLAN, Geneve, NVGRE
  - [ ] SDN & OpenFlow
  - [ ] Kubernetes Networking (CNI, Service Mesh)
  - [ ] Cloud Networking (AWS VPC, Azure VNet, GCP VPC)
  - [ ] eBPF & XDP for Networking
- [ ] **Module 15** — [Modern Internet Architecture](15-modern-internet-architecture/README.md)
  - [ ] CDNs & Edge Computing
  - [ ] DNS at Scale
  - [ ] BGP in the Real World
  - [ ] Internet Exchange Points (IXPs)
  - [ ] Peering & Transit Economics
- [ ] **Module 16** — [Advanced Networking Concepts](16-advanced-networking/README.md)
  - [ ] MPLS & Segment Routing
  - [ ] P4 Programmable Data Planes
  - [ ] DPDK & High-Performance Packet Processing
  - [ ] Linux Kernel Networking (XDP, TC, nftables)
  - [ ] QUIC & HTTP/3
- [ ] **Module 17** — [Emerging & Specialized Networking](17-emerging-networking/README.md)
  - [ ] Intent-Based Networking
  - [ ] Network Automation (Ansible, NAPALM, Netmiko)
  - [ ] Time-Sensitive Networking (TSN)
  - [ ] Satellite Networks (Starlink, OneWeb)
  - [ ] Quantum Networking

---

## 📖 Learning Modules

> **Navigation**: Click any module to open its README with full table of contents. Each module README contains links to individual topic pages.

### Foundation Modules (00–02)
| # | Module | Topic | Description | Status |
|:---:|:-------|:------|:------------|:------:|
| 00 | [00-introduction](00-introduction/README.md) | **Introduction to Computer Networks** | What is communication? What is a network? Why do networks exist? Basic terminology and classification. | 📋 Planned |
| 01 | [01-network-types-and-architectures](01-network-types-and-architectures/README.md) | **Network Types & Architectures** | LAN/WAN/MAN/PAN/CAN, topologies (bus, star, ring, mesh, hybrid), client-server vs P2P. | 📋 Planned |
| 02 | [02-network-models](02-network-models/README.md) | **Network Models (OSI, TCP/IP)** | OSI 7-layer model, TCP/IP 4-layer model, layer responsibilities, encapsulation, PDUs. | 📋 Planned |

### Core Protocol Stack (03–08)
| # | Module | Topic | Description | Status |
|:---:|:-------|:------|:------------|:------:|
| 03 | [03-physical-layer](03-physical-layer/README.md) | **Physical Layer** | Signals, bandwidth, media (copper/fiber/wireless), encoding, modulation, multiplexing. | 📋 Planned |
| 04 | [04-data-link-layer](04-data-link-layer/README.md) | **Data Link Layer** | Framing, error detection, MAC addressing, Ethernet, switching, VLANs, PPP, wireless DLC. | 📋 Planned |
| 05 | [05-network-layer](05-network-layer/README.md) | **Network Layer & IP** | IPv4/IPv6 addressing, subnetting, routing, ICMP, IGMP, NAT, private addressing. | 📋 Planned |
| 06 | [06-routing](06-routing/README.md) | **Routing** | Static/dynamic routing, distance vector (RIP/EIGRP), link state (OSPF/IS-IS), path vector (BGP). | 📋 Planned |
| 07 | [07-transport-layer](07-transport-layer/README.md) | **Transport Layer (TCP/UDP)** | Ports, sockets, UDP, TCP reliability, 3-way handshake, flow/congestion control, retransmission. | 📋 Planned |
| 08 | [08-application-layer](08-application-layer/README.md) | **Application Layer** | DNS, HTTP/HTTPS, email (SMTP/POP3/IMAP), file transfer, network management (SNMP/Netconf). | 📋 Planned |

### Specialized Domains (09–13)
| # | Module | Topic | Description | Status |
|:---:|:-------|:------|:------------|:------:|
| 09 | [09-network-security](09-network-security/README.md) | **Network Security** | Cryptography, TLS/SSL, IPsec/VPN, firewalls, IDS/IPS, attacks & mitigations. | 📋 Planned |
| 10 | [10-wireless-and-mobile-networks](10-wireless-and-mobile-networks/README.md) | **Wireless & Mobile Networks** | Wi-Fi (802.11), cellular (4G/5G), mobile IP, wireless security, IoT protocols. | 📋 Planned |
| 11 | [11-network-devices-and-infrastructure](11-network-devices-and-infrastructure/README.md) | **Network Devices & Infrastructure** | Routers, switches, firewalls, load balancers, data center design, cabling, power/cooling. | 📋 Planned |
| 12 | [12-network-performance](12-network-performance/README.md) | **Network Performance & Congestion** | Latency, jitter, throughput, loss, QoS, congestion control, monitoring, capacity planning. | 📋 Planned |
| 13 | [13-network-management-and-troubleshooting](13-network-management-and-troubleshooting/README.md) | **Network Management & Troubleshooting** | Monitoring tools, logging/alerting, troubleshooting methodology, Wireshark, common issues. | 📋 Planned |

### Modern & Advanced (14–17)
| # | Module | Topic | Description | Status |
|:---:|:-------|:------|:------------|:------:|
| 14 | [14-virtualization-and-cloud-networking](14-virtualization-and-cloud-networking/README.md) | **Virtualization & Cloud Networking** | VXLAN/Geneve/NVGRE, SDN/OpenFlow, Kubernetes CNI, cloud VPCs, eBPF/XDP. | 📋 Planned |
| 15 | [15-modern-internet-architecture](15-modern-internet-architecture/README.md) | **Modern Internet Architecture** | CDNs, edge computing, DNS at scale, BGP reality, IXPs, peering/transit economics. | 📋 Planned |
| 16 | [16-advanced-networking](16-advanced-networking/README.md) | **Advanced Networking Concepts** | MPLS/SR, P4, DPDK, Linux kernel networking (XDP/TC/nftables), QUIC/HTTP/3. | 📋 Planned |
| 17 | [17-emerging-networking](17-emerging-networking/README.md) | **Emerging & Specialized Networking** | Intent-based networking, automation, TSN, satellite networks, quantum networking. | 📋 Planned |

> **Status Legend**: 📋 **Planned** | 🚧 **In Progress** | ✅ **Complete** | 🔄 **Review Needed**

---

## 🗂️ Supporting Resources

| Resource | Purpose | Link |
|----------|---------|------|
| **Roadmap** | Detailed progress tracker, milestones, contribution roadmap | [ROADMAP.md](ROADMAP.md) |
| **Glossary** | 500+ technical terms with definitions, cross-references | [GLOSSARY.md](GLOSSARY.md) |
| **References** | Authoritative RFCs, IEEE standards, books, papers curated by topic | [REFERENCES.md](REFERENCES.md) |
| **End-to-End Journeys** | Complete packet flows: LAN, internet, DNS, TCP, HTTPS, Wi-Fi, mobile, global | [end-to-end-journeys/README.md](end-to-end-journeys/README.md) |
| **Diagrams** | All Mermaid diagrams organized by topic, viewable on GitHub | [diagrams/README.md](diagrams/README.md) |
| **Packet Examples** | Real packet captures (.pcap) with annotated walkthroughs | [packet-examples/README.md](packet-examples/README.md) |
| **Labs** | Hands-on exercises: Wireshark, tcpdump, scapy, Mininet, GNS3 | [labs/README.md](labs/README.md) |
| **Additional Resources** | Books, courses, videos, tools, certifications | [resources/README.md](resources/README.md) |

---

## 🔗 Cross-Reference Navigation

This repository uses **GitHub-flavored Markdown cross-references** extensively — all links work both on GitHub and locally.

### Relative Links (Work on GitHub & Locally)
```markdown
[Module 05 - Network Layer](../05-network-layer/README.md)
[Subnetting Guide](../05-network-layer/subnetting/README.md)
[TCP Handshake Diagram](../diagrams/tcp-handshake.mmd)
```

### Anchor Links (Jump to Sections)
```markdown
[TCP Three-Way Handshake](../07-transport-layer/tcp/README.md#three-way-handshake)
[IPv4 Header Fields](../05-network-layer/ipv4/README.md#header-structure)
```

### External References (RFCs, Standards)
```markdown
[RFC 791 - IPv4](https://www.rfc-editor.org/rfc/rfc791)
[RFC 9293 - TCP](https://www.rfc-editor.org/rfc/rfc9293)
[IEEE 802.3 - Ethernet](https://standards.ieee.org/ieee/802.3/)
```

### Breadcrumb Navigation (Used on Every Topic Page)
```markdown
> **Navigation**: [Home](../README.md) → [Module 05](../05-network-layer/README.md) → [IPv4](./README.md) → [Subnetting](../subnetting/README.md)
```

---

## 🎨 Diagram Standards

All diagrams use **Mermaid.js** — rendering natively on GitHub without any plugins:

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: SYN (seq=1000)
    Server->>Client: SYN-ACK (seq=2000, ack=1001)
    Client->>Server: ACK (ack=2001)
    Note over Client,Server: Connection Established
```

> **View all diagrams**: [diagrams/README.md](diagrams/README.md)

---

## 📦 Packet-Level Learning

Dedicated packet analysis for major protocols — real `.pcap` files with annotated explanations:

| Protocol | Packet Guide | Example Capture |
|:---------|:-------------|:----------------|
| Ethernet | [Frame Structure](../packet-examples/ethernet/README.md) | [Sample](../packet-examples/ethernet/sample.pcap) |
| IPv4 | [Header Fields](../packet-examples/ipv4/README.md) | [Sample](../packet-examples/ipv4/sample.pcap) |
| IPv6 | [Header & Extension Headers](../packet-examples/ipv6/README.md) | [Sample](../packet-examples/ipv6/sample.pcap) |
| TCP | [Segment Analysis](../packet-examples/tcp/README.md) | [Sample](../packet-examples/tcp/sample.pcap) |
| UDP | [Datagram Structure](../packet-examples/udp/README.md) | [Sample](../packet-examples/udp/sample.pcap) |
| TLS 1.3 | [Handshake Packets](../packet-examples/tls/README.md) | [Sample](../packet-examples/tls/sample.pcap) |
| DNS | [Query/Response](../packet-examples/dns/README.md) | [Sample](../packet-examples/dns/sample.pcap) |
| HTTP/2 | [Frames & Streams](../packet-examples/http2/README.md) | [Sample](../packet-examples/http2/sample.pcap) |
| QUIC | [Packet Types](../packet-examples/quic/README.md) | [Sample](../packet-examples/quic/sample.pcap) |
| BGP | [Message Formats](../packet-examples/bgp/README.md) | [Sample](../packet-examples/bgp/sample.pcap) |

**Tools to open captures**: [Wireshark](https://www.wireshark.org/) (GUI) • [tcpdump](https://www.tcpdump.org/) (CLI) • [Python + scapy](https://scapy.net/) (programmable)

---

## 🛠️ Prerequisites

### Required: **None.** Truly zero.

This resource assumes **no prior networking knowledge**. Every concept starts from first principles.

### Optional: Tools for Hands-On Experimentation

| Tool | Purpose | Platform | Install |
|:-----|:--------|:---------|:--------|
| **Wireshark** | GUI packet analyzer, protocol dissection, flow graphs | Windows/macOS/Linux | [wireshark.org](https://www.wireshark.org/) |
| **tcpdump** | CLI packet capture & filtering | Linux/macOS/WSL | `sudo apt install tcpdump` / `brew install tcpdump` |
| **Python + scapy** | Programmable packet crafting, sniffing, analysis | Cross-platform | `pip install scapy` |
| **Mininet** | Network emulator for SDN/topology testing | Linux/WSL | `sudo apt install mininet` |
| **GNS3** | Graphical network simulator (real IOS images) | Windows/macOS/Linux | [gns3.com](https://www.gns3.com/) |
| **netcat (nc)** | TCP/UDP connection testing | Built-in / `apt install netcat` | Most systems |
| **iperf3** | Network throughput testing | Cross-platform | `apt install iperf3` / `brew install iperf3` |

> **💡 Pro Tip**: Start with Wireshark for visualization, then graduate to scapy for programmable experiments. All labs in the `labs/` directory specify required tools.

---

## 🤝 Contributing

We welcome contributions! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for:

- Writing standards (textbook quality)
- Diagram guidelines (Mermaid syntax)
- RFC citation format
- Review process
- Code of conduct

### Quick Contribution Ideas
- 🐛 Fix technical inaccuracies
- 📝 Expand explanations with better analogies
- 🎨 Add missing Mermaid diagrams
- 📚 Add RFC references to topics
- 🌐 Translate to other languages
- 🧪 Create lab exercises
- 📖 Add packet captures with annotations
- 🔗 Improve cross-reference coverage

---

## 📄 License

[MIT License](LICENSE) — Free to use, modify, and distribute.

---

## 🙏 Acknowledgments

Built with reference to authoritative sources:

- **IETF RFCs** — [rfc-editor.org](https://www.rfc-editor.org/)
- **IEEE 802 Standards** — [standards.ieee.org](https://standards.ieee.org/)
- **Cloudflare Learning Center** — [cloudflare.com/learning](https://www.cloudflare.com/learning/)
- **Wireshark Documentation** — [wireshark.org/docs](https://www.wireshark.org/docs/)
- **Linux Kernel Networking Docs** — [docs.kernel.org/networking](https://docs.kernel.org/networking/)
- **Cisco Networking Academy** — [netacad.com](https://www.netacad.com/)
- **Computer Networking: A Top-Down Approach** (Kurose & Ross)
- **TCP/IP Illustrated** (Stevens, Fall, Wright)

---

## 📞 Connect

- **Issues**: [GitHub Issues](https://github.com/pinak/computer-networks-from-zero-to-advanced/issues)
- **Discussions**: [GitHub Discussions](https://github.com/pinak/computer-networks-from-zero-to-advanced/discussions)
- **Roadmap**: [ROADMAP.md](ROADMAP.md)

---

<div align="center">

**Navigation**: [🏠 Home](#computer-networks---zero-to-advanced) • [🚀 Start Learning →](00-introduction/README.md) • [📋 View Roadmap](ROADMAP.md) • [📖 Glossary](GLOSSARY.md) • [🔗 References](REFERENCES.md)

</div>