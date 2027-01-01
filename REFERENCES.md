# References — RFCs, Standards & Authoritative Sources

> **Purpose**: Centralized reference library for all RFCs, standards documents, books, and papers cited across the repository.  
> **Maintenance**: Update when adding new references to any module. Keep alphabetized within each category.  
> **Format**: `[RFC/Standard Number] — Title, Author(s), Date, [Link](URL)`

---

## 📋 Quick Reference Index

| Category | Count | Key Documents |
|----------|-------|---------------|
| **IETF RFCs** | 200+ | Core Internet protocols |
| **IEEE Standards** | 50+ | Ethernet, Wi-Fi, bridging |
| **ITU-T Recommendations** | 20+ | Telephony, xDSL, GPON |
| **Books** | 30+ | Textbooks, deep-dives, references |
| **Papers & Articles** | 100+ | Seminal & recent research |
| **Tools & Implementations** | 20+ | Reference implementations |

---

## 🌐 IETF RFCs (Request for Comments)

### Network Layer (IP, ICMP, Addressing)

| RFC | Title | Relevance | Module |
|-----|-------|-----------|--------|
| [RFC 791](https://www.rfc-editor.org/rfc/rfc791) | Internet Protocol (IPv4) | **Foundational** | 05 |
| [RFC 792](https://www.rfc-editor.org/rfc/rfc792) | Internet Control Message Protocol (ICMPv4) | Core | 05 |
| [RFC 826](https://www.rfc-editor.org/rfc/rfc826) | Ethernet Address Resolution Protocol (ARP) | Core | 04, 05 |
| [RFC 919](https://www.rfc-editor.org/rfc/rfc919) | Broadcasting Internet Datagrams | Historical | 05 |
| [RFC 922](https://www.rfc-editor.org/rfc/rfc922) | Broadcasting Internet Datagrams in Subnets | Historical | 05 |
| [RFC 950](https://www.rfc-editor.org/rfc/rfc950) | Internet Standard Subnetting Procedure | Historical | 05 |
| [RFC 1071](https://www.rfc-editor.org/rfc/rfc1071) | Computing the Internet Checksum | Algorithm | 04, 05, 07 |
| [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122) | Host Requirements - Communication Layers | **Foundational** | 02, 05, 07 |
| [RFC 1123](https://www.rfc-editor.org/rfc/rfc1123) | Host Requirements - Application & Support | **Foundational** | 08 |
| [RFC 1191](https://www.rfc-editor.org/rfc/rfc1191) | Path MTU Discovery | Core | 05 |
| [RFC 1323](https://www.rfc-editor.org/rfc/rfc1323) | TCP Extensions for High Performance (Window Scale, Timestamps, PAWS) | Core | 07 |
| [RFC 1519](https://www.rfc-editor.org/rfc/rfc1519) | Classless Inter-Domain Routing (CIDR) | **Foundational** | 05 |
| [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812) | Requirements for IP Version 4 Routers | Core | 05, 06 |
| [RFC 1918](https://www.rfc-editor.org/rfc/rfc1918) | Address Allocation for Private Internets | Core | 05 |
| [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131) | Dynamic Host Configuration Protocol (DHCPv4) | Core | 05 |
| [RFC 2328](https://www.rfc-editor.org/rfc/rfc2328) | OSPF Version 2 | Core | 06 |
| [RFC 2460](https://www.rfc-editor.org/rfc/rfc2460) | Internet Protocol, Version 6 (IPv6) — **Obsoleted by RFC 8200** | Historical | 05 |
| [RFC 2581](https://www.rfc-editor.org/rfc/rfc2581) | TCP Congestion Control — **Obsoleted by RFC 5681** | Historical | 07 |
| [RFC 2780](https://www.rfc-editor.org/rfc/rfc2780) | IANA Allocation Guidelines | Process | 05 |
| [RFC 2893](https://www.rfc-editor.org/rfc/rfc2893) | Transition Mechanisms for IPv6 — **Obsoleted** | Historical | 05 |
| [RFC 3056](https://www.rfc-editor.org/rfc/rfc3056) | 6to4 — **Deprecated by RFC 7526** | Historical | 05 |
| [RFC 3315](https://www.rfc-editor.org/rfc/rfc3315) | DHCPv6 — **Obsoleted by RFC 8415** | Historical | 05 |
| [RFC 3513](https://www.rfc-editor.org/rfc/rfc3513) | IPv6 Addressing Architecture — **Obsoleted by RFC 4291** | Historical | 05 |
| [RFC 3769](https://www.rfc-editor.org/rfc/rfc3769) | Requirements for IPv6 Prefix Delegation | Core | 05 |
| [RFC 3927](https://www.rfc-editor.org/rfc/rfc3927) | Dynamic Configuration of IPv4 Link-Local Addresses | Core | 05 |
| [RFC 4022](https://www.rfc-editor.org/rfc/rfc4022) | MIB for TCP — **Obsoleted by RFC 4022** | Management | 13 |
| [RFC 4113](https://www.rfc-editor.org/rfc/rfc4113) | MIB for UDP | Management | 13 |
| [RFC 4193](https://www.rfc-editor.org/rfc/rfc4193) | Unique Local IPv6 Unicast Addresses | Core | 05 |
| [RFC 4291](https://www.rfc-editor.org/rfc/rfc4291) | IPv6 Addressing Architecture | **Foundational** | 05 |
| [RFC 4294](https://www.rfc-editor.org/rfc/rfc4294) | IPv6 Node Requirements | Core | 05 |
| [RFC 4301](https://www.rfc-editor.org/rfc/rfc4301) | Security Architecture for IP (IPsec) | Core | 05, 09 |
| [RFC 4303](https://www.rfc-editor.org/rfc/rfc4303) | Encapsulating Security Payload (ESP) | Core | 05, 09 |
| [RFC 4364](https://www.rfc-editor.org/rfc/rfc4364) | BGP/MPLS IP VPNs | Advanced | 14, 16 |
| [RFC 4443](https://www.rfc-editor.org/rfc/rfc4443) | ICMPv6 — **Obsoleted by RFC 4443bis** | Core | 05 |
| [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861) | Neighbor Discovery for IPv6 (NDP) | **Foundational** | 05 |
| [RFC 4862](https://www.rfc-editor.org/rfc/rfc4862) | IPv6 Stateless Address Autoconfiguration (SLAAC) | Core | 05 |
| [RFC 4893](https://www.rfc-editor.org/rfc/rfc4893) | BGP Support for Four-Octet AS Number Space | Core | 06 |
| [RFC 5340](https://www.rfc-editor.org/rfc/rfc5340) | OSPF for IPv6 (OSPFv3) | Core | 06 |
| [RFC 5505](https://www.rfc-editor.org/rfc/rfc5505) | BGPsec | Security | 06, 09 |
| [RFC 5681](https://www.rfc-editor.org/rfc/rfc5681) | TCP Congestion Control | **Foundational** | 07 |
| [RFC 5737](https://www.rfc-editor.org/rfc/rfc5737) | IPv4 Address Blocks Reserved for Documentation | Reference | 05 |
| [RFC 5880](https://www.rfc-editor.org/rfc/rfc5880) | Bidirectional Forwarding Detection (BFD) | Core | 06, 11 |
| [RFC 5905](https://www.rfc-editor.org/rfc/rfc5905) | Network Time Protocol Version 4 (NTPv4) | Core | 08 |
| [RFC 5925](https://www.rfc-editor.org/rfc/rfc5925) | TCP Authentication Option (TCP-AO) | Security | 07, 09 |
| [RFC 6106](https://www.rfc-editor.org/rfc/rfc6106) | IPv6 Router Advertisement Options for DNS | Core | 05, 08 |
| [RFC 6241](https://www.rfc-editor.org/rfc/rfc6241) | NETCONF Protocol | Core | 13, 14 |
| [RFC 6242](https://www.rfc-editor.org/rfc/rfc6242) | NETCONF over SSH | Core | 13, 14 |
| [RFC 6265](https://www.rfc-editor.org/rfc/rfc6265) | HTTP State Management (Cookies) — **Obsoleted by RFC 6265bis** | Core | 08 |
| [RFC 6333](https://www.rfc-editor.org/rfc/rfc6333) | Dual-Stack Lite (DS-Lite) | Core | 05 |
| [RFC 6353](https://www.rfc-editor.org/rfc/rfc6353) | LISP (Locator/ID Separation Protocol) | Advanced | 16 |
| [RFC 6555](https://www.rfc-editor.org/rfc/rfc6555) | Happy Eyeballs (Dual-Stack Connection) | Core | 05, 07 |
| [RFC 6624](https://www.rfc-editor.org/rfc/rfc6624) | Incremental IPv6 Deployment | Reference | 05 |
| [RFC 6793](https://www.rfc-editor.org/rfc/rfc6793) | BGP Support for Four-Octet AS Number Space (Updates) | Core | 06 |
| [RFC 6890](https://www.rfc-editor.org/rfc/rfc6890) | Special-Purpose IP Address Registries | Reference | 05 |
| [RFC 6952](https://www.rfc-editor.org/rfc/rfc6952) | Analysis of BGP Path Attributes | Core | 06 |
| [RFC 7230-7235](https://www.rfc-editor.org/rfc/rfc7230) | HTTP/1.1 — **Obsoleted by RFC 9110-9114** | Historical | 08 |
| [RFC 7258](https://www.rfc-editor.org/rfc/rfc7258) | Pervasive Monitoring Is an Attack | Security | 09 |
| [RFC 7432](https://www.rfc-editor.org/rfc/rfc7432) | BGP MPLS-based Ethernet VPN (EVPN) | **Foundational** | 14, 16 |
| [RFC 7526](https://www.rfc-editor.org/rfc/rfc7526) | 6to4 Deprecation | Core | 05 |
| [RFC 7567](https://www.rfc-editor.org/rfc/rfc7567) | Rethinking the IP Model for Mobile Networks | Reference | 10 |
| [RFC 7605](https://www.rfc-editor.org/rfc/rfc7605) | Recommendations for IANA Considerations | Process | — |
| [RFC 7686](https://www.rfc-editor.org/rfc/rfc7686) | The .onion Special-Use Domain Name | Reference | 08, 15 |
| [RFC 7761](https://www.rfc-editor.org/rfc/rfc7761) | PIM Sparse Mode (PIM-SM) | Core | 05 |
| [RFC 7799](https://www.rfc-editor.org/rfc/rfc7799) | Mapping Between IPv6 and IPv4 | Core | 05 |
| [RFC 7858](https://www.rfc-editor.org/rfc/rfc7858) | DNS over TLS (DoT) | Core | 08, 09 |
| [RFC 7927](https://www.rfc-editor.org/rfc/rfc7927) | TLS 1.3 Certificate Request Extension | Core | 08, 09 |
| [RFC 7950](https://www.rfc-editor.org/rfc/rfc7950) | The YANG 1.1 Data Modeling Language | Core | 13, 14 |
| [RFC 7951](https://www.rfc-editor.org/rfc/rfc7951) | JSON Encoding of YANG Data | Core | 13, 14 |
| [RFC 8040](https://www.rfc-editor.org/rfc/rfc8040) | RESTCONF Protocol | Core | 13, 14 |
| [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174) | Ambiguity of Uppercase vs Lowercase in RFC 2119 Keywords | Reference | — |
| [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200) | Internet Protocol, Version 6 (IPv6) | **Foundational** | 05 |
| [RFC 8201](https://www.rfc-editor.org/rfc/rfc8201) | Path MTU Discovery for IPv6 | Core | 05 |
| [RFC 8305](https://www.rfc-editor.org/rfc/rfc8305) | Happy Eyeballs Version 2 (IPv6/IPv4) | Core | 05, 07 |
| [RFC 8415](https://www.rfc-editor.org/rfc/rfc8415) | DHCPv6 | **Foundational** | 05 |
| [RFC 8446](https://www.rfc-editor.org/rfc/rfc8446) | TLS 1.3 | **Foundational** | 08, 09 |
| [RFC 8484](https://www.rfc-editor.org/rfc/rfc8484) | DNS over HTTPS (DoH) | Core | 08, 09 |
| [RFC 8569](https://www.rfc-editor.org/rfc/rfc8569) | Geneve (Generic Network Virtualization Encapsulation) | Core | 14 |
| [RFC 8655](https://www.rfc-editor.org/rfc/rfc8655) | Segment Routing Policy Architecture | **Foundational** | 16 |
| [RFC 8754](https://www.rfc-editor.org/rfc/rfc8754) | In-situ OAM (IOAM) | Advanced | 12, 16 |
| [RFC 8760](https://www.rfc-editor.org/rfc/rfc8760) | Segment Routing for SRv6 | **Foundational** | 16 |
| [RFC 8776](https://www.rfc-editor.org/rfc/rfc8776) | Common YANG Data Types | Core | 13, 14 |
| [RFC 8805](https://www.rfc-editor.org/rfc/rfc8805) | A Format for Self-Describing Network Data (IPFIX) | Core | 12, 13 |
| [RFC 8808](https://www.rfc-editor.org/rfc/rfc8808) | BGP FlowSpec for Traffic Filtering | Advanced | 06, 09 |
| [RFC 8893](https://www.rfc-editor.org/rfc/rfc8893) | Trailing Fields in YANG | Core | 13, 14 |
| [RFC 8895](https://www.rfc-editor.org/rfc/rfc8895) | Requirements for IPsec | Core | 09 |
| [RFC 8986](https://www.rfc-editor.org/rfc/rfc8986) | SRv6 Network Programming | **Foundational** | 16 |
| [RFC 9000](https://www.rfc-editor.org/rfc/rfc9000) | QUIC Transport Protocol | **Foundational** | 07, 08 |
| [RFC 9001](https://www.rfc-editor.org/rfc/rfc9001) | QUIC TLS Mapping | Core | 07, 08, 09 |
| [RFC 9002](https://www.rfc-editor.org/rfc/rfc9002) | QUIC Loss Detection and Congestion Control | **Foundational** | 07 |
| [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110) | HTTP Semantics | **Foundational** | 08 |
| [RFC 9111](https://www.rfc-editor.org/rfc/rfc9111) | HTTP Caching | Core | 08 |
| [RFC 9112](https://www.rfc-editor.org/rfc/rfc9112) | HTTP/1.1 | **Foundational** | 08 |
| [RFC 9113](https://www.rfc-editor.org/rfc/rfc9113) | HTTP/2 | **Foundational** | 08 |
| [RFC 9114](https://www.rfc-editor.org/rfc/rfc9114) | HTTP/3 | **Foundational** | 08 |
| [RFC 9180](https://www.rfc-editor.org/rfc/rfc9180) | Hybrid Public Key Encryption (HPKE) | Core | 09 |
| [RFC 9197](https://www.rfc-editor.org/rfc/rfc9197) | BGP Prefix Origin Validation (RPKI) | Security | 06, 09 |
| [RFC 9204](https://www.rfc-editor.org/rfc/rfc9204) | Multi-Path QUIC | Advanced | 07 |
| [RFC 9252](https://www.rfc-editor.org/rfc/rfc9252) | BGPsec Algorithms | Security | 06, 09 |
| [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293) | Transmission Control Protocol (TCP) | **Foundational** | 07 |
| [RFC 9297](https://www.rfc-editor.org/rfc/rfc9297) | Extended Token for CoAP | Core | 08 |
| [RFC 9325](https://www.rfc-editor.org/rfc/rfc9325) | TLS/DTLS 1.3 Profiles for IoT | Core | 09, 10 |
| [RFC 9340](https://www.rfc-editor.org/rfc/rfc9340) | TLS 1.3 Certificate Compression | Core | 08, 09 |
| [RFC 9341](https://www.rfc-editor.org/rfc/rfc9341) | SRv6 SID Structure | Advanced | 16 |
| [RFC 9358](https://www.rfc-editor.org/rfc/rfc9358) | gNMI: gRPC Network Management Interface | Core | 13, 14 |
| [RFC 9400](https://www.rfc-editor.org/rfc/rfc9400) | MPLS Upstream Label Assignment | Advanced | 16 |
| [RFC 9418](https://www.rfc-editor.org/rfc/rfc9418) | BGP Path Attributes for IPv6 | Core | 06 |
| [RFC 9423](https://www.rfc-editor.org/rfc/rfc9423) | YANG Catalog | Reference | 13, 14 |
| [RFC 9451](https://www.rfc-editor.org/rfc/rfc9451) | QUIC Version Negotiation | Core | 07 |
| [RFC 9481](https://www.rfc-editor.org/rfc/rfc9481) | BGP Communities for Traffic Engineering | Advanced | 06 |

> **Note**: This is a curated subset. Full RFC index maintained in [resources/rfc-index.csv](resources/rfc-index.csv).

---

## ⚡ IEEE Standards (802 Family)

| Standard | Title | Relevance | Module |
|----------|-------|-----------|--------|
| [IEEE 802.1Q](https://standards.ieee.org/ieee/802.1Q/) | Bridges and Bridged Networks (VLANs) | **Foundational** | 04, 14 |
| [IEEE 802.1X](https://standards.ieee.org/ieee/802.1X/) | Port-Based Network Access Control | Core | 09 |
| [IEEE 802.1AB](https://standards.ieee.org/ieee/802.1AB/) | LLDP (Link Layer Discovery Protocol) | Core | 04, 11 |
| [IEEE 802.1AX](https://standards.ieee.org/ieee/802.1AX/) | Link Aggregation (LACP) | Core | 04, 11 |
| [IEEE 802.1AS](https://standards.ieee.org/ieee/802.1AS/) | Timing and Synchronization (gPTP) | Core | 16 |
| [IEEE 802.1CB](https://standards.ieee.org/ieee/802.1CB/) | Frame Replication and Elimination (FRER) | Advanced | 16 |
| [IEEE 802.1Qbv](https://standards.ieee.org/ieee/802.1Qbv/) | Time-Aware Shaper (TAS) | Advanced | 16 |
| [IEEE 802.1Qbu](https://standards.ieee.org/ieee/802.1Qbu/) | Frame Preemption | Advanced | 16 |
| [IEEE 802.1Qci](https://standards.ieee.org/ieee/802.1Qci/) | Per-Stream Filtering and Policing | Advanced | 16 |
| [IEEE 802.3](https://standards.ieee.org/ieee/802.3/) | Ethernet (all clauses) | **Foundational** | 03, 04, 11 |
| [IEEE 802.3af/at/bt](https://standards.ieee.org/ieee/802.3bt/) | Power over Ethernet (PoE) | Core | 11 |
| [IEEE 802.3br](https://standards.ieee.org/ieee/802.3br/) | Interspersing Express Traffic | Advanced | 16 |
| [IEEE 802.3by](https://standards.ieee.org/ieee/802.3by/) | 25G/50G/100G/200G/400G Ethernet | Core | 03, 11 |
| [IEEE 802.3cn](https://standards.ieee.org/ieee/802.3cn/) | 50G/100G/200G/400G over SMF | Core | 03, 11 |
| [IEEE 802.11](https://standards.ieee.org/ieee/802.11/) | Wi-Fi (all amendments) | **Foundational** | 04, 10 |
| [IEEE 802.11a/b/g/n](https://standards.ieee.org/ieee/802.11n/) | Legacy Wi-Fi (OFDM, HT) | Core | 10 |
| [IEEE 802.11ac](https://standards.ieee.org/ieee/802.11ac/) | Wi-Fi 5 (VHT) | Core | 10 |
| [IEEE 802.11ax](https://standards.ieee.org/ieee/802.11ax/) | Wi-Fi 6/6E (HE) | Core | 10 |
| [IEEE 802.11be](https://standards.ieee.org/ieee/802.11be/) | Wi-Fi 7 (EHT) | **Foundational** | 10 |
| [IEEE 802.11ay](https://standards.ieee.org/ieee/802.11ay/) | 60 GHz Wi-Fi (NG60) | Advanced | 10 |
| [IEEE 802.15.4](https://standards.ieee.org/ieee/802.15.4/) | Low-Rate WPAN (Zigbee, Thread, Matter) | Core | 10 |
| [IEEE 802.15.1](https://standards.ieee.org/ieee/802.15.1/) | Bluetooth | Core | 10 |
| [IEEE 802.16](https://standards.ieee.org/ieee/802.16/) | WiMAX | Historical | 10 |
| [IEEE 802.1Qav](https://standards.ieee.org/ieee/802.1Qav/) | Credit-Based Shaper (CBS) | Advanced | 12, 16 |
| [IEEE 802.1Qcc](https://standards.ieee.org/ieee/802.1Qcc/) | Stream Reservation Protocol (SRP) | Advanced | 16 |

---

## 📡 ITU-T Recommendations

| Rec. | Title | Relevance | Module |
|------|-------|-----------|--------|
| [G.652](https://www.itu.int/rec/T-REC-G.652) | Standard Single-Mode Fiber | Core | 03 |
| [G.655](https://www.itu.int/rec/T-REC-G.655) | Non-Zero Dispersion-Shifted Fiber | Core | 03 |
| [G.657](https://www.itu.int/rec/T-REC-G.657) | Bend-Insensitive Fiber | Core | 03 |
| [G.709](https://www.itu.int/rec/T-REC-G.709) | OTN (Optical Transport Network) | Advanced | 14 |
| [G.711](https://www.itu.int/rec/T-REC-G.711) | PCM (μ-law/A-law) | Historical | 08 |
| [G.729](https://www.itu.int/rec/T-REC-G.729) | CS-ACELP Speech Codec | Historical | 08 |
| [G.992.1](https://www.itu.int/rec/T-REC-G.992.1) | ADSL (G.dmt) | Historical | 10 |
| [G.992.5](https://www.itu.int/rec/T-REC-G.992.5) | ADSL2+ | Core | 10 |
| [G.993.2](https://www.itu.int/rec/T-REC-G.993.2) | VDSL2 | Core | 10 |
| [G.994.1](https://www.itu.int/rec/T-REC-G.994.1) | Handshake Procedures | Core | 10 |
| [G.984.x](https://www.itu.int/rec/T-REC-G.984) | GPON (Gigabit PON) | Core | 10, 14 |
| [G.987.x](https://www.itu.int/rec/T-REC-G.987) | XGS-PON / NG-PON2 | Core | 10, 14 |
| [G.988](https://www.itu.int/rec/T-REC-G.988) | OMCI (ONT Management) | Core | 14 |
| [H.248](https://www.itu.int/rec/T-REC-H.248) | Megaco/H.248 Gateway Control | Historical | 08 |
| [H.323](https://www.itu.int/rec/T-REC-H.323) | Packet Multimedia | Historical | 08 |
| [X.25](https://www.itu.int/rec/T-REC-X.25) | Packet Switched Networks | Historical | 01 |
| [X.509](https://www.itu.int/rec/T-REC-X.509) | PKI Certificates | Core | 09 |

---

## 📚 Books (Textbooks & Deep References)

### Core Textbooks

| Book | Authors | Edition | Year | Module Coverage |
|------|---------|---------|------|-----------------|
| **Computer Networking: A Top-Down Approach** | Kurose & Ross | 8th | 2021 | All (primary textbook) |
| **Computer Networks** | Tanenbaum & Wetherall | 6th | 2021 | All (alternate textbook) |
| **TCP/IP Illustrated, Vol 1: Protocols** | Stevens & Fall | 2nd | 2011 | 02, 05, 07, 08 |
| **TCP/IP Illustrated, Vol 2: Implementation** | Stevens & Wright | 1st | 1995 | 07, 16 |
| **Internetworking with TCP/IP, Vol 1** | Comer | 6th | 2013 | 05, 06, 07 |
| **High Performance Browser Networking** | Ilya Grigorik | 1st | 2013 | 08, 12, 15 |
| **Network Warrior** | Gary Donahue | 2nd | 2011 | 11, 13 |
| **The Practice of System & Network Administration** | Limoncelli et al. | 3rd | 2016 | 11, 13 |

### Specialized Deep Dives

| Book | Authors | Edition | Year | Module Coverage |
|------|---------|---------|------|-----------------|
| **Routing TCP/IP, Vol 1** | Doyle & Carroll | 2nd | 2005 | 06 |
| **Routing TCP/IP, Vol 2** | Doyle & Carroll | 1st | 2001 | 06 |
| **MPLS Fundamentals** | Luc De Ghein | 1st | 2006 | 16 |
| **MPLS-TP** | Borman et al. | 1st | 2013 | 16 |
| **Segment Routing** | Filsfils et al. | 1st | 2019 | 16 |
| **BGP** | Iljitsch van Beijnum | 1st | 2002 | 06 |
| **The Complete IS-IS Routing Protocol** | Beau Williamson | 1st | 2008 | 06 |
| **OSPF: Anatomy of an Internet Routing Protocol** | John Moy | 1st | 1998 | 06 |
| **Wireless Communications** | Andrea Goldsmith | 1st | 2005 | 10 |
| **Fundamentals of Wireless Communication** | Tse & Viswanath | 1st | 2005 | 10 |
| **5G NR: The Next Generation Wireless Access** | Dahlman et al. | 2nd | 2020 | 10 |
| **Network Security Essentials** | William Stallings | 6th | 2017 | 09 |
| **Applied Cryptography** | Bruce Schneier | 20th Anniv | 2015 | 09 |
| **Cryptography Engineering** | Ferguson, Schneier, Kohno | 1st | 2010 | 09 |
| **DNS and BIND** | Cricket Liu & Paul Albitz | 5th | 2006 | 08 |
| **Learning OpenFlow** | Jeff Doyle | 1st | 2014 | 16 |
| **P4: Programming Protocol-independent Packet Processors** | Bosshart et al. | 1st | 2014 | 16 |
| **Linux Kernel Networking** | Rami Rosen | 1st | 2014 | 16 |
| **DPDK: Data Plane Development Kit** | Hasanin et al. | 1st | 2020 | 16 |
| **eBPF: A Practical Guide** | Liz Rice | 1st | 2023 | 16 |

---

## 📄 Seminal Papers & Articles

### Historical / Foundational

| Paper | Authors | Year | Venue | Module |
|-------|---------|------|-------|--------|
| A Protocol for Packet Network Intercommunication | Cerf & Kahn | 1974 | IEEE Trans. Comm. | 02, 05 |
| Ethernet: Distributed Packet Switching for Local Computer Networks | Metcalfe & Boggs | 1976 | CACM | 04 |
| Congestion Avoidance and Control | Jacobson | 1988 | SIGCOMM | 07 |
| Analysis of the Congestion Control Algorithm | Chiu & Jain | 1989 | Computer Comm. Review | 07 |
| The Design Philosophy of the DARPA Internet Protocols | Clark | 1988 | SIGCOMM | 02, 05 |
| End-to-End Arguments in System Design | Saltzer, Reed, Clark | 1984 | ACM Trans. Comp. Sys. | 02, 07 |
| Scalable Internet Routing | Varadhan et al. | 1997 | SIGCOMM | 06 |
| Border Gateway Protocol (BGP) | Rekhter & Li | 1995 | RFC 1771 | 06 |

### Modern / Active Research

| Paper | Authors | Year | Venue | Module |
|-------|---------|------|-------|--------|
| BBR: Congestion-Based Congestion Control | Cardwell et al. | 2016 | ACM Queue | 07 |
| CUBIC: A New TCP-Friendly High-Speed TCP Variant | Ha et al. | 2008 | IEEE/ACM Trans. Net. | 07 |
| QUIC: A UDP-Based Multiplexed and Secure Transport | Iyengar & Thomson | 2021 | RFC 9000 | 07, 08 |
| In-Band Network Telemetry (INT) | Kim et al. | 2015 | SIGCOMM | 16 |
| P4: Programming Protocol-Independent Packet Processors | Bosshart et al. | 2014 | SIGCOMM | 16 |
| The Case for Bufferbloat | Gettys & Nichols | 2011 | ACM Queue | 12 |
| CoDel: Controlling Queue Delay | Nichols & Jacobson | 2012 | ACM Queue | 12 |
| Fastly's TLS 1.3 Deployment | various | 2018 | — | 08, 09 |
| Zero Trust Architecture | Rose et al. | 2020 | NIST SP 800-207 | 09 |
| Segment Routing | Filsfils et al. | 2015 | IETF Draft | 16 |
| SRv6 Network Programming | Filsfils et al. | 2019 | IETF Draft | 16 |

---

## 🛠️ Reference Implementations & Tools

| Tool | Language | Purpose | Module |
|------|----------|---------|--------|
| **Wireshark** | C/Lua | Packet analysis | All |
| **tcpdump / libpcap** | C | Packet capture | All |
| **scapy** | Python | Packet crafting/analysis | 04, 05, 07 |
| **iperf3** | C | Throughput testing | 12 |
| **flent** | Python | Bufferbloat/latency testing | 12 |
| **TRex** | C++/Lua | Stateful traffic generator | 12, 16 |
| **Mininet** | Python | Network emulation | 13, 14, 16 |
| **FRRouting (FRR)** | C | BGP/OSPF/RIP implementation | 06, 13 |
| **BIRD** | C | BGP/OSPF implementation | 06 |
| **GoBGP** | Go | BGP implementation | 06 |
| **Open vSwitch (OVS)** | C | Virtual switch | 14, 16 |
| **Cilium / eBPF** | Go/C | Kubernetes networking, eBPF | 14, 16 |
| **P4C (P4 Compiler)** | C++ | P4 to target compilation | 16 |
| **BMv2 (Behavioral Model)** | C++ | P4 software switch | 16 |
| **DPDK** | C | High-speed packet processing | 16 |
| **NetBox / Nautobot** | Python | NetOps / IPAM / DCIM | 11, 13 |
| **Prometheus / Grafana** | Go/TS | Monitoring / observability | 12, 13 |
| **Zeek (Bro)** | C++ | Network security monitoring | 09, 13 |
| **Suricata** | C | IDS/IPS | 09 |
| **OpenVPN / WireGuard** | C/Go | VPN implementations | 09 |
| **Knot / PowerDNS / CoreDNS** | C/Go | DNS servers | 08 |

---

## 📊 Standards Bodies & Organizations

| Body | Scope | Key Outputs |
|------|-------|-------------|
| **IETF** | Internet standards | RFCs, BCP, STD, FYI |
| **IEEE 802** | LAN/MAN standards | 802.3, 802.11, 802.1Q, 802.1X |
| **ITU-T** | Telecom standards | G.x, H.x, X.x series |
| **3GPP** | Cellular standards | 4G LTE, 5G NR, 6G |
| **Wi-Fi Alliance** | Wi-Fi certification | WPA3, Wi-Fi 6/7, EasyMesh |
| **Bluetooth SIG** | Bluetooth standards | Core spec, Mesh, LE Audio |
| **LoRa Alliance** | LoRaWAN | LoRaWAN 1.1, TS001 |
| **Thread Group** | Thread protocol | Thread 1.3, Matter |
| **Matter (CSA)** | Smart home IP protocol | Matter 1.2+ |
| **ONF** | SDN/OpenFlow | OpenFlow, P4Runtime |
| **P4.org** | P4 language | P4_16, P4Runtime |
| **eBPF Foundation** | eBPF ecosystem | CO-RE, BTF, libbpf |
| **CNCF** | Cloud-native networking | Cilium, Envoy, gRPC |
| **Linux Foundation Networking** | Open source networking | FD.io, ONAP, OPNFV |
| **NIST** | US standards, cybersecurity | SP 800 series, FIPS |
| **ISO/IEC** | International standards | OSI, MPEG, JPEG |

---

## 🔗 Online Resources (Curated)

### Learning & Reference

- **IETF Datatracker** — https://datatracker.ietf.org/ (RFC search, WG status)
- **RFC Editor** — https://www.rfc-editor.org/ (authoritative RFC text)
- **IEEE Xplore** — https://ieeexplore.ieee.org/ (IEEE standards, papers)
- **ITU-T** — https://www.itu.int/en/ITU-T/ (telecom recommendations)
- **Cloudflare Learning Center** — https://www.cloudflare.com/learning/ (accessible explanations)
- **Wireshark Wiki** — https://wiki.wireshark.org/ (protocol analysis)
- **Julia Evans' Zines** — https://jvns.ca/zines/ (networking fundamentals)
- **Beej's Guide to Network Programming** — https://beej.us/guide/bgnet/ (sockets)
- **High Performance Browser Networking** — https://hpbn.co/ (web performance)

### Tools & Playgrounds

- **PacketLife.net** — https://packetlife.net/ (cheat sheets, captures)
- **Wireshark Sample Captures** — https://wiki.wireshark.org/SampleCaptures
- **Cloudflare Radar** — https://radar.cloudflare.com/ (Internet observability)
- **RIPE Atlas** — https://atlas.ripe.net/ (Internet measurement)
- **BGPStream** — https://bgpstream.caida.org/ (BGP data)
- **NetBlocks** — https://netblocks.org/ (Internet shutdown tracking)

### Specifications (HTML/PDF)

- **TCP/IP Guide** — http://www.tcpipguide.com/ (comprehensive reference)
- **IPv6 Guide** — https://www.ipv6guide.net/
- **MPLS Resource Center** — http://www.mplsresourcecenter.com/
- **Segment Routing** — https://segment-routing.net/

---

## 📝 Citation Template

When adding a new reference to any module, use this format:

```markdown
### Inline Citation
As specified in [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200) §3...

### In Module's Section 16 (Further Reading)
#### Standards & RFCs
- [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200) — Internet Protocol, Version 6 (IPv6), Deering & Hinden, July 2017

#### IEEE Standards
- [IEEE 802.11ax](https://standards.ieee.org/ieee/802.11ax/) — IEEE Standard for Information Technology—Telecommunications and Information Exchange Between Systems Local and Metropolitan Area Networks—Specific Requirements—Part 11: Wireless LAN Medium Access Control (MAC) and Physical Layer (PHY) Specifications—Amendment 6: Enhancements for High Efficiency WLAN, 2021

#### Books
- *TCP/IP Illustrated, Volume 1: The Protocols*, 2nd Ed., Stevens & Fall, Addison-Wesley, 2011

#### Papers
- "BBR: Congestion-Based Congestion Control", Cardwell et al., ACM Queue, 2016
```

---

## 🔄 Maintenance Checklist

- [ ] New RFC added to module → Add to this file
- [ ] RFC obsoleted → Mark with **Obsoleted by RFC XXXX**
- [ ] New book edition → Update edition/year
- [ ] Broken link found → Fix or replace
- [ ] Quarterly: Check for new RFCs in relevant areas
- [ ] Annually: Review book list for new editions

---

*This reference list is a living document. Contribute additions via PR!*