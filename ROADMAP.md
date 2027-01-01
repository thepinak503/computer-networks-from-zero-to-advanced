# Roadmap — Computer Networks: Zero to Advanced

> **Last Updated**: 2024-01-15  
> **Version**: 0.1.0 (Initial Planning)  
> **Status Legend**: 📋 Planned | 🚧 In Progress | ✅ Complete | 🔄 Review Needed | ⏸️ Blocked

---

## 📊 Overall Progress

```
Modules:     ░░░░░░░░░░░░░░░░░░░░  0/18 Complete (0%)
Topics:      ░░░░░░░░░░░░░░░░░░░░  0/~150 Complete (0%)
Diagrams:    ░░░░░░░░░░░░░░░░░░░░  0/~300 Complete (0%)
Packet Caps: ░░░░░░░░░░░░░░░░░░░░  0/~50 Complete (0%)
Labs:        ░░░░░░░░░░░░░░░░░░░░  0/~30 Complete (0%)
```

---

## 🗂️ Module Status Tracker

### Foundation Modules (00–02)

| Module | Title | Status | Topics Planned | Topics Done | Priority | Assignee | Target Date |
|--------|-------|--------|----------------|-------------|----------|----------|-------------|
| [00](00-introduction/README.md) | Introduction to Computer Networks | 📋 Planned | 6 | 0 | P0 | — | 2024-Q1 |
| [01](01-network-types-and-architectures/README.md) | Network Types & Architectures | 📋 Planned | 8 | 0 | P0 | — | 2024-Q1 |
| [02](02-network-models/README.md) | Network Models (OSI, TCP/IP) | 📋 Planned | 10 | 0 | P0 | — | 2024-Q1 |

### Core Protocol Stack (03–08)

| Module | Title | Status | Topics Planned | Topics Done | Priority | Assignee | Target Date |
|--------|-------|--------|----------------|-------------|----------|----------|-------------|
| [03](03-physical-layer/README.md) | Physical Layer | 📋 Planned | 12 | 0 | P1 | — | 2024-Q2 |
| [04](04-data-link-layer/README.md) | Data Link Layer | 📋 Planned | 15 | 0 | P1 | — | 2024-Q2 |
| [05](05-network-layer/README.md) | Network Layer & IP | 📋 Planned | 18 | 0 | P0 | — | 2024-Q2 |
| [06](06-routing/README.md) | Routing | 📋 Planned | 14 | 0 | P0 | — | 2024-Q3 |
| [07](07-transport-layer/README.md) | Transport Layer (TCP/UDP) | 📋 Planned | 16 | 0 | P0 | — | 2024-Q3 |
| [08](08-application-layer/README.md) | Application Layer | 📋 Planned | 12 | 0 | P1 | — | 2024-Q3 |

### Specialized Domains (09–13)

| Module | Title | Status | Topics Planned | Topics Done | Priority | Assignee | Target Date |
|--------|-------|--------|----------------|-------------|----------|----------|-------------|
| [09](09-network-security/README.md) | Network Security | 📋 Planned | 15 | 0 | P1 | — | 2024-Q4 |
| [10](10-wireless-and-mobile-networks/README.md) | Wireless & Mobile Networks | 📋 Planned | 12 | 0 | P1 | — | 2024-Q4 |
| [11](11-network-devices-and-infrastructure/README.md) | Network Devices & Infrastructure | 📋 Planned | 10 | 0 | P2 | — | 2025-Q1 |
| [12](12-network-performance/README.md) | Network Performance & Congestion | 📋 Planned | 10 | 0 | P1 | — | 2025-Q1 |
| [13](13-network-management-and-troubleshooting/README.md) | Network Management & Troubleshooting | 📋 Planned | 8 | 0 | P2 | — | 2025-Q1 |

### Modern & Advanced (14–17)

| Module | Title | Status | Topics Planned | Topics Done | Priority | Assignee | Target Date |
|--------|-------|--------|----------------|-------------|----------|----------|-------------|
| [14](14-virtualization-and-cloud-networking/README.md) | Virtualization & Cloud Networking | 📋 Planned | 10 | 0 | P1 | — | 2025-Q2 |
| [15](15-modern-internet-architecture/README.md) | Modern Internet Architecture | 📋 Planned | 12 | 0 | P1 | — | 2025-Q2 |
| [16](16-advanced-networking/README.md) | Advanced Networking Concepts | 📋 Planned | 12 | 0 | P2 | — | 2025-Q3 |
| [17](17-emerging-networking/README.md) | Emerging & Specialized Networking | 📋 Planned | 8 | 0 | P3 | — | 2025-Q3 |

---

## 📝 Detailed Topic Breakdown

### Module 00: Introduction to Computer Networks
| # | Topic | Status | Notes |
|---|-------|--------|-------|
| 00.1 | What is Communication? | 📋 Planned | Signals, encoding, bandwidth, latency |
| 00.2 | What is a Network? | 📋 Planned | Nodes, links, topology basics |
| 00.3 | Why Do Networks Exist? | 📋 Planned | Resource sharing, communication, distributed computing |
| 00.4 | Basic Terminology | 📋 Planned | Host, node, link, packet, protocol, layer |
| 00.5 | Network Edge vs Core | 📋 Planned | Access networks, ISPs, IXPs, backbone |
| 00.6 | Measuring Network Performance | 📋 Planned | Bandwidth, throughput, latency, jitter, loss |

### Module 01: Network Types & Architectures
| # | Topic | Status | Notes |
|---|-------|--------|-------|
| 01.1 | PAN / LAN / MAN / WAN | 📋 Planned | Scope, ownership, technology differences |
| 01.2 | Client-Server vs Peer-to-Peer | 📋 Planned | Architectural patterns, trade-offs |
| 01.3 | Network Topologies | 📋 Planned | Bus, star, ring, mesh, tree, hybrid |
| 01.4 | Circuit vs Packet Switching | 📋 Planned | Historical context, statistical multiplexing |
| 01.5 | Connection-Oriented vs Connectionless | 📋 Planned | Virtual circuits, datagrams |
| 01.6 | Service Models | 📋 Planned | Reliable/unreliable, ordered/unordered, flow control |
| 01.7 | Protocol Layering | 📋 Planned | Why layers? Encapsulation, separation of concerns |
| 01.8 | Internet Architecture | 📋 Planned | Decentralized, heterogeneous, best-effort |

### Module 02: Network Models (OSI, TCP/IP)
| # | Topic | Status | Notes |
|---|-------|--------|-------|
| 02.1 | OSI Reference Model (7 Layers) | 📋 Planned | ISO 7498, each layer responsibility |
| 02.2 | TCP/IP Model (4/5 Layers) | 📋 Planned | DoD model, practical vs theoretical |
| 02.3 | Layer Responsibilities Mapping | 📋 Planned | OSI ↔ TCP/IP comparison table |
| 02.4 | Encapsulation & Decapsulation | 📋 Planned | PDU names per layer, header/trailer addition |
| 02.5 | Data Units: Bit, Frame, Packet, Segment, Message | 📋 Planned | Terminology precision |
| 02.6 | Addressing at Each Layer | 📋 Planned | Physical, MAC, IP, Port, Application |
| 02.7 | Multiplexing & Demultiplexing | 📋 Planned | How layers share lower-layer services |
| 02.8 | Protocol Data Units (PDUs) | 📋 Planned | Detailed structure per layer |
| 02.9 | Cross-Layer Interactions | 📋 Planned | When layering breaks (ECN, PMTUD, etc.) |
| 02.10 | Model Critiques & Modern Relevance | 📋 Planned | Why TCP/IP won, where OSI still matters |

### Module 03: Physical Layer
| # | Topic | Status | Notes |
|---|-------|--------|-------|
| 03.1 | Signals: Analog vs Digital | 📋 Planned | Continuous vs discrete, periodic vs aperiodic |
| 03.2 | Transmission Media | 📋 Planned | Copper (UTP, coax), Fiber (SMF, MMF), Wireless |
| 03.3 | Encoding Schemes | 📋 Planned | NRZ, NRZI, Manchester, 4B/5B, 8B/10B, 64B/66B |
| 03.4 | Bandwidth & Data Rate | 📋 Planned | Nyquist, Shannon-Hartley, SNR |
| 03.5 | Multiplexing: FDM, TDM, WDM, CDM | 📋 Planned | Sharing the medium |
| 03.6 | Spread Spectrum: FHSS, DSSS | 📋 Planned | Wi-Fi, Bluetooth foundations |
| 03.7 | Modulation: ASK, FSK, PSK, QAM | 📋 Planned | Constellation diagrams |
| 03.8 | Error Detection at Physical Layer | 📋 Planned | Parity, checksums in line coding |
| 03.9 | Synchronization & Clock Recovery | 📋 Planned | Manchester, PLL, scrambling |
| 03.10 | Ethernet Physical Layer Evolution | 📋 Planned | 10BASE5 → 400GBASE-R, auto-negotiation |
| 03.11 | Fiber Optics Deep Dive | 📋 Planned | Modes, wavelengths, dispersion, attenuation |
| 03.12 | Wireless Physical Layer | 📋 Planned | OFDM, MIMO, beamforming (preview for Module 10) |

### Module 04: Data Link Layer
| # | Topic | Status | Notes |
|---|-------|--------|-------|
| 04.1 | Framing Methods | 📋 Planned | Byte/bit stuffing, flag-based, length-based |
| 04.2 | Error Detection: CRC, Checksum | 📋 Planned | Polynomial codes, Hamming distance |
| 04.3 | Error Correction: Hamming, Reed-Solomon | 📋 Planned | FEC vs ARQ |
| 04.4 | Flow Control: Stop-and-Wait, Sliding Window | 📋 Planned | Go-Back-N, Selective Repeat |
| 04.5 | MAC: Random Access (ALOHA, CSMA, CSMA/CD, CSMA/CA) | 📋 Planned | Contention-based |
| 04.6 | MAC: Controlled Access (Polling, Token, Reservation) | 📋 Planned | Scheduled access |
| 04.7 | MAC: Channelization (FDMA, TDMA, CDMA, OFDMA) | 📋 Planned | Channel partitioning |
| 04.8 | Ethernet (IEEE 802.3) | 📋 Planned | Frame format, addresses, FCS, evolution |
| 04.9 | VLANs (IEEE 802.1Q) | 📋 Planned | Tagging, trunking, native VLAN |
| 04.10 | Spanning Tree Protocol (STP/RSTP/MSTP) | 📋 Planned | Loop prevention, port states, convergence |
| 04.11 | Link Aggregation (LACP, 802.3ad) | 📋 Planned | Bonding, load balancing |
| 04.12 | PPP & HDLC | 📋 Planned | Point-to-point framing |
| 04.13 | Wi-Fi Data Link (802.11 MAC) | 📋 Planned | DCF, PCF, RTS/CTS, frame types (preview Module 10) |
| 04.14 | Data Center Ethernet: PFC, ETS, DCBX | 📋 Planned | Lossless Ethernet (preview Module 14) |
| 04.15 | Link Layer Discovery Protocol (LLDP) | 📋 Planned | Neighbor discovery |

### Module 05: Network Layer & IP
| # | Topic | Status | Notes |
|---|-------|--------|-------|
| 05.1 | Network Layer Functions | 📋 Planned | Forwarding, routing, addressing, fragmentation |
| 05.2 | IPv4 Addressing | 📋 Planned | Classes, CIDR, VLSM, private/public, special |
| 05.3 | IPv4 Header Structure | 📋 Planned | Field-by-field, options, header checksum |
| 05.4 | Subnetting & Supernetting | 📋 Planned | Binary math, subnet calculators, design |
| 05.5 | IP Forwarding & Longest Prefix Match | 📋 Planned | Routing table, FIB, trie data structures |
| 05.6 | Fragmentation & Reassembly | 📋 Planned | MTU, DF bit, ID/flags/offset, PMTUD |
| 05.7 | ICMPv4 | 📋 Planned | Echo, redirect, time exceeded, parameter problem |
| 05.8 | ARP & RARP | 📋 Planned | Address resolution, proxy ARP, gratuitous ARP |
| 05.9 | IPv6 Addressing | 📋 Planned | Format, types (GUA, ULA, link-local, multicast), EUI-64 |
| 05.10 | IPv6 Header & Extension Headers | 📋 Planned | Fixed header, hop-by-hop, routing, fragment, AH, ESP |
| 05.11 | ICMPv6 & NDP | 📋 Planned | RS/RA, NS/NA, redirect, DAD, prefix delegation |
| 05.12 | DHCPv4 & DHCPv6 | 📋 Planned | Lease process, options, relay agents, prefix delegation |
| 05.13 | NAT & PAT | 📋 Planned | Types, ALG, hairpinning, IPv6 transition |
| 05.14 | IPv6 Transition Mechanisms | 📋 Planned | Dual stack, 6to4, 6rd, DS-Lite, MAP-E, NAT64/DNS64 |
| 05.15 | IPsec (AH, ESP, IKE) | 📋 Planned | Transport/tunnel mode, SA, SPD/PAD (security preview) |
| 05.16 | Multicast (IGMP, MLD, PIM) | 📋 Planned | Group management, sparse/dense mode |
| 05.17 | Anycast & Load Balancing | 📋 Planned | DNS-based, routing-based, ECMP |
| 05.18 | Network Layer Security | 📋 Planned | IPsec, source validation, SAVI, RA Guard |

### Module 06: Routing
| # | Topic | Status | Notes |
|---|-------|--------|-------|
| 06.1 | Routing vs Forwarding | 📋 Planned | Control plane vs data plane |
| 06.2 | Static Routing | 📋 Planned | Next-hop, recursive lookup, floating static |
| 06.3 | Distance Vector Protocols (RIP, EIGRP) | 📋 Planned | Bellman-Ford, count-to-infinity, split horizon |
| 06.4 | Link State Protocols (OSPF, IS-IS) | 📋 Planned | Dijkstra, LSA/LSP, areas, hierarchy |
| 06.5 | Path Vector (BGP) | 📋 Planned | Policy routing, attributes, communities, route reflectors |
| 06.6 | Interior vs Exterior Gateway Protocols | 📋 Planned | IGP vs EGP, administrative distance |
| 06.7 | Routing Metrics & Path Selection | 📋 Planned | Cost, bandwidth, delay, reliability, composite |
| 06.8 | Route Redistribution & Filtering | 📋 Planned | Seed metrics, route maps, prefix lists |
| 06.9 | Convergence & Fast Reroute | 📋 Planned | FRR, LFA, TI-LFA, BGP PIC |
| 06.10 | Traffic Engineering | 📋 Planned | RSVP-TE, SR-TE, PCEP, FlexAlgo |
| 06.11 | BGP in Practice | 📋 Planned | Peering, transit, IXP, route servers, RPKI |
| 06.12 | Segment Routing (SR-MPLS, SRv6) | 📋 Planned | SID, label stack, SID types, EVPN integration |
| 06.13 | Routing Security | 📋 Planned | RPKI, BGPsec, prefix filtering, MANRS |
| 06.14 | Data Plane Programming (P4, eBPF/XDP) | 📋 Planned | Programmable forwarding (preview Module 16) |

### Module 07: Transport Layer (TCP/UDP)
| # | Topic | Status | Notes |
|---|-------|--------|-------|
| 07.1 | Transport Layer Services | 📋 Planned | Port addressing, multiplexing, reliability, flow control |
| 07.2 | UDP | 📋 Planned | Header, checksum, use cases, UDP-Lite |
| 07.3 | TCP Connection Management | 📋 Planned | 3-way handshake, 4-way teardown, states, simultaneous open/close |
| 07.4 | TCP Segment Structure | 📋 Planned | Header fields, options (MSS, WS, SACK, TS, MPTCP) |
| 07.5 | TCP Reliability: Sequence/ACK, Retransmission | 📋 Planned | RTO, RTO calculation, Karn's algorithm |
| 07.6 | TCP Flow Control | 📋 Planned | Sliding window, window scaling, zero window, persist timer |
| 07.7 | TCP Congestion Control | 📋 Planned | Tahoe, Reno, NewReno, CUBIC, BBR, Vegas, DCTCP |
| 07.8 | TCP Timers | 📋 Planned | Retransmission, persist, keepalive, TIME_WAIT, FIN_WAIT_2 |
| 07.9 | TCP Optimization | 📋 Planned | Nagle, delayed ACK, selective ACK, FACK, TSO/LRO |
| 07.10 | TCP Security | 📋 Planned | SYN floods, sequence prediction, RST injection, TCP-AO |
| 07.11 | QUIC & HTTP/3 | 📋 Planned | UDP-based, streams, 0-RTT, connection migration |
| 07.12 | SCTP | 📋 Planned | Multi-homing, multi-streaming, partial reliability |
| 07.13 | DCCP | 📋 Planned | Datagram congestion control |
| 07.14 | Transport Layer Multiplexing Deep Dive | 📋 Planned | Ephemeral ports, SO_REUSEADDR/PORT, connection tuples |
| 07.15 | Middlebox Interactions | 📋 Planned | NAT traversal, firewall timeouts, TCP normalization |
| 07.16 | Transport Layer Evolution | 📋 Planned | QUIC, WebTransport, MASQUE, future directions |

### Module 08: Application Layer
| # | Topic | Status | Notes |
|---|-------|--------|-------|
| 08.1 | Application Layer Paradigms | 📋 Planned | Client-server, P2P, hybrid, serverless |
| 08.2 | DNS | 📋 Planned | Hierarchy, resolution, record types, DNSSEC, DoH/DoT |
| 08.3 | HTTP/1.1, HTTP/2, HTTP/3 | 📋 Planned | Evolution, headers, framing, push, prioritization |
| 08.4 | TLS/SSL | 📋 Planned | Handshake, certificates, cipher suites, 1.3 vs 1.2 |
| 08.5 | Email: SMTP, IMAP, POP3 | 📋 Planned | MIME, DKIM, SPF, DMARC, submission |
| 08.6 | File Transfer: FTP, SFTP, SCP, rsync | 📋 Planned | Active/passive, SSH subsystem |
| 08.7 | Remote Access: SSH, Telnet, RDP, VNC | 📋 Planned | Tunneling, port forwarding, agent forwarding |
| 08.8 | Network Time: NTP, PTP | 📋 Planned | Stratum, synchronization algorithms, hardware timestamping |
| 08.9 | Network Management: SNMP, NETCONF, gNMI | 📋 Planned | MIBs, YANG models, streaming telemetry |
| 08.10 | Directory Services: LDAP, Active Directory | 📋 Planned | DIT, bind, search, replication |
| 08.11 | Streaming & Real-Time: RTP/RTCP, RTSP, WebRTC | 📋 Planned | Jitter buffer, congestion control, ICE/STUN/TURN |
| 08.12 | Emerging Protocols: gRPC, GraphQL, MQTT, CoAP | 📋 Planned | RPC, pub/sub, IoT protocols |

### Module 09: Network Security
| # | Topic | Status | Notes |
|---|-------|--------|-------|
| 09.1 | Security Principles & Threat Models | 📋 Planned | CIA triad, attacker models, defense in depth |
| 09.2 | Cryptography Foundations | 📋 Planned | Symmetric, asymmetric, hash, MAC, KDF, PKI |
| 09.3 | Network Access Control: 802.1X, NAC | 📋 Planned | EAP methods, RADIUS, posture assessment |
| 09.4 | Firewall Technologies | 📋 Planned | Packet filter, stateful, proxy, NGFW, eBPF-based |
| 09.5 | Intrusion Detection/Prevention (IDS/IPS) | 📋 Planned | Signature, anomaly, hybrid, Suricata, Zeek |
| 09.6 | VPNs: IPsec, SSL/TLS, WireGuard | 📋 Planned | Site-to-site, remote access, split tunneling |
| 09.7 | Zero Trust Architecture | 📋 Planned | Never trust, always verify, micro-segmentation |
| 09.8 | DDoS Mitigation | 📋 Planned | Volumetric, protocol, application layer, scrubbing |
| 09.9 | Secure Routing: RPKI, BGPsec, ROA | 📋 Planned | Origin validation, path validation |
| 09.10 | Network Segmentation & Micro-segmentation | 📋 Planned | VLAN, VRF, VXLAN, policy-based |
| 09.11 | Threat Intelligence & Hunting | 📋 Planned | IOCs, MITRE ATT&CK, threat feeds |
| 09.12 | Security Monitoring & SIEM | 📋 Planned | Log collection, correlation, UEBA |
| 09.13 | Incident Response | 📋 Planned | Preparation, detection, containment, eradication, recovery |
| 09.14 | Compliance & Standards | 📋 Planned | NIST, ISO 27001, PCI-DSS, GDPR implications |
| 09.15 | Emerging Threats | 📋 Planned | Supply chain, AI-powered, quantum readiness |

### Module 10: Wireless & Mobile Networks
| # | Topic | Status | Notes |
|---|-------|--------|-------|
| 10.1 | Wireless Fundamentals | 📋 Planned | Spectrum, propagation, fading, MIMO, beamforming |
| 10.2 | Wi-Fi (802.11 a/b/g/n/ac/ax/be) | 📋 Planned | PHY/MAC evolution, OFDMA, MU-MIMO, BSS coloring |
| 10.3 | Wi-Fi Security: WEP/WPA/WPA2/WPA3 | 📋 Planned | 4-way handshake, SAE, OWE, enterprise |
| 10.4 | Cellular: 2G/3G/4G/5G Architecture | 📋 Planned | Core network, RAN, interfaces, evolution |
| 10.5 | 5G Deep Dive | 📋 Planned | NR, mmWave, network slicing, MEC, URLLC, mMTC |
| 10.6 | Mobile IP & Roaming | 📋 Planned | Home/foreign agent, handover, PMIPv6, GTP |
| 10.7 | Satellite Networks | 📋 Planned | GEO/MEO/LEO, Starlink, OneWeb, latency challenges |
| 10.8 | IoT Wireless: LoRaWAN, Zigbee, Thread, Matter | 📋 Planned | LPWAN, mesh, IP-based, application layer |
| 10.9 | Bluetooth & BLE | 📋 Planned | Piconet/scatternet, GATT, mesh, direction finding |
| 10.10 | Vehicular Networks (V2X) | 📋 Planned | DSRC, C-V2X, 802.11p, WAVE, safety apps |
| 10.11 | Wireless Network Planning & Optimization | 📋 Planned | Site surveys, channel planning, capacity, roaming |
| 10.12 | Emerging Wireless: Wi-Fi 7/8, 6G, THz, Li-Fi | 📋 Planned | Future spectrum, AI-native air interface |

### Module 11: Network Devices & Infrastructure
| # | Topic | Status | Notes |
|---|-------|--------|-------|
| 11.1 | Switch Architecture | 📋 Planned | ASIC, TCAM, buffer, forwarding pipeline |
| 11.2 | Router Architecture | 📋 Planned | Control plane, data plane, RIB/FIB, line cards |
| 11.3 | Load Balancers | 📋 Planned | L4/L7, algorithms, health checks, DSR, MAGLEV |
| 11.4 | Firewalls & Security Appliances | 📋 Planned | Stateful inspection, App-ID, SSL inspection |
| 11.5 | Network Interface Cards (SmartNICs, DPUs) | 📋 Planned | Offload, XDP, DPDK, P4 programmable |
| 11.6 | Cabling & Structured Wiring | 📋 Planned | TIA/EIA-568, fiber types, patch panels, labeling |
| 11.7 | Data Center Topologies | 📋 Planned | Leaf-spine, fat-tree, Clos, Jellyfish, BCube |
| 11.8 | Power & Cooling | 📋 Planned | PDU, UPS, hot/cold aisle, liquid cooling |
| 11.9 | Out-of-Band Management | 📋 Planned | IPMI, Redfish, serial console, management network |
| 11.10 | Network Documentation & Diagramming | 📋 Planned | NetBox, Nautobot, topology maps, IPAM |

### Module 12: Network Performance & Congestion
| # | Topic | Status | Notes |
|---|-------|--------|-------|
| 12.1 | Performance Metrics & Measurement | 📋 Planned | Latency, throughput, loss, jitter, availability |
| 12.2 | Queueing Theory for Networks | 📋 Planned | M/M/1, M/M/k, Little's Law, buffer sizing |
| 12.3 | Congestion Control Theory | 📋 Planned | AIMD, fairness, stability, control theory view |
| 12.4 | Active Queue Management (AQM) | 📋 Planned | RED, CoDel, PIE, FQ-CoDel, CAKE |
| 12.5 | Explicit Congestion Notification (ECN) | 📋 Planned | ECT/CE marking, TCP response, deployment challenges |
| 12.6 | Quality of Service (QoS) | 📋 Planned | DiffServ, IntServ, policing, shaping, WFQ, CBWFQ |
| 12.7 | Traffic Engineering for Performance | 📋 Planned | RSVP-TE, SR-TE, load balancing, failure recovery |
| 12.8 | Network Benchmarking Tools | 📋 Planned | iperf3, netperf, flent, TRex, RFC 2544/6349 |
| 12.9 | Performance Troubleshooting | 📋 Planned | Top-down, bottom-up, divide-and-conquer, flame graphs |
| 12.10 | Capacity Planning | 📋 Planned | Baselines, forecasting, headroom, scaling triggers |

### Module 13: Network Management & Troubleshooting
| # | Topic | Status | Notes |
|---|-------|--------|-------|
| 13.1 | Network Management Architectures | 📋 Planned | FCAPS, centralized vs distributed, cloud-managed |
| 13.2 | SNMP Deep Dive | 📋 Planned | v1/v2c/v3, MIB structure, traps, informs, bulk |
| 13.3 | Modern Management: NETCONF/RESTCONF/gNMI | 📋 Planned | YANG, datastores, subscriptions, telemetry streaming |
| 13.4 | Configuration Management & IaC | 📋 Planned | Ansible, Terraform, Nornir, GitOps for networks |
| 13.5 | Monitoring & Observability | 📋 Planned | Metrics, logs, traces, RED/USE methods, Prometheus/Grafana |
| 13.6 | Troubleshooting Methodologies | 📋 Planned | Scientific method, OSI bottom-up, top-down, divide-conquer |
| 13.7 | Packet Analysis with Wireshark | 📋 Planned | Display filters, conversation analysis, IO graphs, expert info |
| 13.8 | Common Failure Scenarios & Runbooks | 📋 Planned | Flapping, blackholes, MTU, asymmetric routing, DNS issues |

### Module 14: Virtualization & Cloud Networking
| # | Topic | Status | Notes |
|---|-------|--------|-------|
| 14.1 | Network Virtualization Concepts | 📋 Planned | Overlay vs underlay, encapsulation, control plane |
| 14.2 | VXLAN & EVPN | 📋 Planned | VNI, VTEP, BGP EVPN routes (Type 2/3/5), multihoming |
| 14.3 | Network Namespaces & Linux Bridge | 📋 Planned | netns, veth, bridge, VLAN filtering, iptables/nftables |
| 14.4 | Container Networking (CNI, CNI plugins) | 📋 Planned | Flannel, Calico, Cilium, Weave, Multus |
| 14.5 | Kubernetes Networking | 📋 Planned | Pod CIDR, Service, Ingress, NetworkPolicy, CNI integration |
| 14.6 | Service Mesh (Istio, Linkerd, Cilium) | 📋 Planned | Sidecar, mTLS, traffic management, observability |
| 14.7 | Cloud Networking (AWS, GCP, Azure) | 📋 Planned | VPC/VNet, subnet, routing, GW, peering, Transit Gateway |
| 14.8 | Multi-Cloud & Hybrid Networking | 📋 Planned | Interconnect, VPN, Direct Connect, Cloud WAN |
| 14.9 | Serverless & Edge Networking | 📋 Planned | Lambda@Edge, Cloudflare Workers, Fastly Compute@Edge |
| 14.10 | Data Center Interconnect (DCI) | 📋 Planned | OTN, DWDM, IP/MPLS over DWDM, SR-DCI |

### Module 15: Modern Internet Architecture
| # | Topic | Status | Notes |
|---|-------|--------|-------|
| 15.1 | Internet Architecture Evolution | 📋 Planned | ARPANET → NSFNET → Commercial Internet → Today |
| 15.2 | Autonomous Systems & Peering | 📋 Planned | Tier 1/2/3, settlement-free, paid peering, IXPs |
| 15.3 | Content Delivery Networks (CDNs) | 📋 Planned | Edge caching, anycast, DNS-based steering, purge |
| 15.4 | DNS Infrastructure at Scale | 📋 Planned | Root servers, TLD, authoritative, recursive, anycast |
| 15.5 | Internet Routing Security | 📋 Planned | RPKI deployment, ROV, ASPA, ROA, IRR |
| 15.6 | Internet Measurement & Atlas | 📋 Planned | RIPE Atlas, CAIDA, M-Lab, routing observatories |
| 15.7 | Internet Governance | 📋 Planned | ICANN, IANA, IETF, RIRs, IGF, policy processes |
| 15.8 | Web Performance & Core Web Vitals | 📋 Planned | LCP, FID/INP, CLS, resource hints, 103 Early Hints |
| 15.9 | Privacy on the Internet | 📋 Planned | Tracking, fingerprinting, ECH, Oblivious DoH, MASQUE |
| 15.10 | Censorship & Circumvention | 📋 Planned | Filtering techniques, VPN, Tor, domain fronting, Snowflake |
| 15.11 | Internet Resilience & Critical Infrastructure | 📋 Planned | Root server diversity, RPKI, time sync, routing incidents |
| 15.12 | Future Internet Architectures | 📋 Planned | SCION, RINA, Named Data Networking, Quantum Internet |

### Module 16: Advanced Networking Concepts
| # | Topic | Status | Notes |
|---|-------|--------|-------|
| 16.1 | MPLS & MPLS-TE | 📋 Planned | Label stacking, LDP/RSVP-TE/SR, FRR, L3VPN/L2VPN |
| 16.2 | Segment Routing (SR-MPLS, SRv6) | 📋 Planned | SID, label stack, TI-LFA, EVPN-VPWS, FlexAlgo |
| 16.3 | Data Plane Programming (P4) | 📋 Planned | Architecture, parser, control, deparser, Tofino, BMv2 |
| 16.4 | eBPF/XDP for Networking | 📋 Planned | Socket filters, tc, XDP, AF_XDP, BTF, CO-RE |
| 16.5 | DPDK & High-Performance Packet Processing | 📋 Planned | Poll-mode drivers, hugepages, ring, mempool, crypto |
| 16.6 | Linux Kernel Networking | 📋 Planned | sk_buff, net_device, qdisc, tc, nftables, netfilter |
| 16.7 | Network Function Virtualization (NFV) | 📋 Planned | VNF, MANO, ETSI NFV, cloud-native NFV (CNF) |
| 16.8 | Software-Defined Networking (SDN) | 📋 Planned | OpenFlow, P4Runtime, gNMI, ONOS, OpenDaylight, Ryu |
| 16.9 | Intent-Based Networking | 📋 Planned | Translation, assurance, closed-loop, Apstra, Cisco DNA |
| 16.10 | In-Band Network Telemetry (INT) | 📋 Planned | Metadata insertion, hop-by-hop, postcard, direct export |
| 16.11 | Time-Sensitive Networking (TSN) | 📋 Planned | 802.1AS, Qbv, Qbu, Qci, industrial/auto/avionics |
| 16.12 | Deterministic Networking (DetNet) | 📋 Planned | Flow identification, replication/elimination, latency bounds |

### Module 17: Emerging & Specialized Networking
| # | Topic | Status | Notes |
|---|-------|--------|-------|
| 17.1 | Quantum Networking | 📋 Planned | QKD, entanglement distribution, quantum repeaters, QKD networks |
| 17.2 | Interplanetary Networking (DTN) | 📋 Planned | Bundle Protocol, store-and-forward, custody transfer, CFDP |
| 17.3 | Underwater Acoustic Networks | 📋 Planned | Propagation challenges, modulation, routing, delay-tolerant |
| 17.4 | Molecular & Nanoscale Communication | 📋 Planned | Diffusion-based, molecular motors, DNA storage networks |
| 17.5 | Neuromorphic & Brain-Computer Interfaces | 📋 Planned | Spike-based communication, event-driven, neural data |
| 17.6 | 6G & Beyond | 📋 Planned | THz, AI-native, holographic MIMO, integrated sensing/comm |
| 17.7 | Network Coding & Information-Centric Networking | 📋 Planned | Random linear coding, NDN, CCN, content naming, caching |
| 17.8 | AI/ML for Networking | 📋 Planned | Traffic classification, anomaly detection, predictive routing, RAN optimization |

---

## 🎯 Milestones

| Milestone | Target Date | Criteria |
|-----------|-------------|----------|
| **M1: Foundation Complete** | 2024-03-31 | Modules 00–02 ✅ Complete, all diagrams, packet examples |
| **M2: Core Stack Complete** | 2024-09-30 | Modules 03–08 ✅ Complete, cross-references verified |
| **M3: Specialized Domains Complete** | 2025-03-31 | Modules 09–13 ✅ Complete, labs for each module |
| **M4: Modern & Advanced Complete** | 2025-09-30 | Modules 14–17 ✅ Complete, end-to-end journeys done |
| **M5: v1.0 Release** | 2025-12-31 | All modules ✅, PDF export, translations started, print-ready |

---

## 🔄 Dependency Graph

```
Module 00 (Introduction)
    └─→ Module 01 (Types & Architectures)
            └─→ Module 02 (Models)
                    ├─→ Module 03 (Physical)
                    ├─→ Module 04 (Data Link)
                    │       └─→ Module 10 (Wireless MAC preview)
                    ├─→ Module 05 (Network/IP)
                    │       ├─→ Module 06 (Routing)
                    │       └─→ Module 14 (Overlay/IPsec)
                    ├─→ Module 07 (Transport)
                    │       ├─→ Module 08 (Application)
                    │       └─→ Module 11 (Devices)
                    ├─→ Module 09 (Security) ← depends on 05,07,08
                    ├─→ Module 10 (Wireless) ← depends on 03,04
                    ├─→ Module 12 (Performance) ← depends on 04,05,07
                    ├─→ Module 13 (Management) ← depends on 05,08
                    ├─→ Module 14 (Cloud) ← depends on 04,05,07,11
                    ├─→ Module 15 (Internet) ← depends on 05,06,08
                    ├─→ Module 16 (Advanced) ← depends on 05,06,14
                    └─→ Module 17 (Emerging) ← depends on 03,10,16
```

---

## 📋 Contribution Tracking

| Contributor | Modules Contributed | Topics Completed | Diagrams Created | Packet Captures | Last Active |
|-------------|---------------------|------------------|------------------|-----------------|-------------|
| — | — | — | — | — | — |

*Add yourself when you contribute!*

---

## 🏷️ Labels for Issue Tracking

| Label | Meaning |
|-------|---------|
| `module-XX` | Pertains to specific module |
| `topic-YY` | Specific topic within module |
| `type:content` | New content creation |
| `type:diagram` | Mermaid diagram needed |
| `type:packet-capture` | PCAP file needed |
| `type:lab` | Hands-on exercise needed |
| `type:review` | Technical review needed |
| `type:translation` | Translation contribution |
| `priority:P0` | Blocking / foundation |
| `priority:P1` | Core curriculum |
| `priority:P2` | Important but not blocking |
| `priority:P3` | Nice to have / future |
| `status:planned` | Not started |
| `status:in-progress` | Actively being worked on |
| `status:review` | Submitted for review |
| `status:blocked` | Waiting on dependency |
| `good-first-issue` | Suitable for new contributors |

---

## 📈 Progress Update Protocol

**Weekly** (automated via GitHub Actions):
- Update module/topic completion counts
- Refresh progress bars in this file
- Flag stale in-progress items (>14 days no commits)

**Monthly** (manual):
- Review milestone progress
- Re-prioritize based on community feedback
- Update target dates
- Celebrate completed modules!

**Per Release**:
- Generate CHANGELOG.md entry
- Update version in README badges
- Tag release on GitHub

---

*Roadmap is a living document. Update it as work progresses!*