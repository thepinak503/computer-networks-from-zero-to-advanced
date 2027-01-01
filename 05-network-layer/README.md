# Module 05: Network Layer and IP

> **Prerequisites**: [Module 04: Data Link Layer](../04-data-link-layer/README.md)  
> **Estimated Time**: 8-10 hours  
> **Next Module**: [06-routing](../06-routing/README.md)

---

## 🎯 Learning Objectives

By the end of this module, you will be able to:

- [ ] Explain network layer responsibilities: logical addressing, routing, forwarding
- [ ] Master IPv4: packet structure, addressing, subnetting, CIDR, VLSM
- [ ] Understand IPv6: addressing, packet structure, extension headers
- [ ] Compare IPv4 vs IPv6
- [ ] Explain ICMP, ARP, NDP
- [ ] Understand NAT, PAT, DHCP
- [ ] Perform subnetting calculations step-by-step

---

## 📚 Table of Contents

| # | Topic | Status | Key Concepts |
|---|-------|--------|--------------|
| 05.1 | [Network Layer Responsibilities](nl-responsibilities/README.md) | 📋 Planned | Logical addressing, routing, forwarding |
| 05.2 | [Logical Addressing](logical-addressing/README.md) | 📋 Planned | IP addresses, hierarchy, scalability |
| 05.3 | [IPv4 Overview](ipv4-overview/README.md) | 📋 Planned | History, RFC 791, 32-bit addresses |
| 05.4 | [IPv4 Packet Structure](ipv4-packet-structure/README.md) | 📋 Planned | Header fields, options, fragmentation |
| 05.5 | [IPv4 Addressing](ipv4-addressing/README.md) | 📋 Planned | Dotted decimal, classes (historical) |
| 05.6 | [Network ID and Host ID](network-id-host-id/README.md) | 📋 Planned | Classful boundaries, subnet mask |
| 05.7 | [Address Classes (Historical)](address-classes-historical/README.md) | 📋 Planned | A/B/C/D/E, why obsolete |
| 05.8 | [Public and Private Addresses](public-private-addresses/README.md) | 📋 Planned | RFC 1918, RFC 6598 (CGNAT) |
| 05.9 | [Special IPv4 Addresses](special-ipv4-addresses/README.md) | 📋 Planned | Loopback, multicast, broadcast, zero |
| 05.10 | [Loopback](loopback-ipv4/README.md) | 📋 Planned | 127.0.0.0/8, ::1/128 |
| 05.11 | [APIPA](apipa/README.md) | 📋 Planned | 169.254.0.0/16, link-local |
| 05.12 | [Subnet Masks](subnet-masks/README.md) | 📋 Planned | Binary, prefix length, /24 notation |
| 05.13 | [CIDR](cidr/README.md) | 📋 Planned | Classless Inter-Domain Routing, RFC 4632 |
| 05.14 | [Subnetting](subnetting/README.md) | 📋 Planned | **Extensive examples, step-by-step math** |
| 05.15 | [VLSM](vlsm/README.md) | 📋 Planned | Variable Length Subnet Masks |
| 05.16 | [Supernetting](supernetting/README.md) | 📋 Planned | Route aggregation, summarization |
| 05.17 | [Network Address](network-address/README.md) | 📋 Planned | First address, subnet identifier |
| 05.18 | [Broadcast Address](broadcast-address/README.md) | 📋 Planned | Last address, all-hosts |
| 05.19 | [Usable Host Ranges](usable-host-ranges/README.md) | 📋 Planned | First usable to last usable |
| 05.20 | [IPv4 Fragmentation](ipv4-fragmentation/README.md) | 📋 Planned | ID, flags, offset, reassembly |
| 05.21 | [MTU](mtu/README.md) | 📋 Planned | Maximum Transmission Unit, 1500 default |
| 05.22 | [Path MTU Discovery](pmtud/README.md) | 📋 Planned | DF bit, ICMP Packet Too Big |
| 05.23 | [IPv6 Overview](ipv6-overview/README.md) | 📋 Planned | RFC 8200, 128-bit, no broadcast |
| 05.24 | [IPv6 Addressing](ipv6-addressing/README.md) | 📋 Planned | Hex notation, /64 standard prefix |
| 05.25 | [IPv6 Packet Structure](ipv6-packet-structure/README.md) | 📋 Planned | Fixed header, extension headers |
| 05.26 | [IPv6 Address Compression](ipv6-address-compression/README.md) | 📋 Planned | :: zero compression, leading zeros |
| 05.27 | [Link-Local and Global Addresses](link-local-global-ipv6/README.md) | 📋 Planned | fe80::/10, 2000::/3 |
| 05.28 | [Multicast and Anycast](multicast-anycast-ipv6/README.md) | 📋 Planned | ff00::/8, anycast from unicast |
| 05.29 | [IPv6 Extension Headers](ipv6-extension-headers/README.md) | 📋 Planned | Hop-by-hop, routing, fragment, ESP, AH |
| 05.30 | [IPv4 vs IPv6](ipv4-vs-ipv6/README.md) | 📋 Planned | Header, addressing, features comparison |
| 05.31 | [ICMP](icmp/README.md) | 📋 Planned | Error reporting, diagnostics |
| 05.32 | [ICMPv4](icmpv4/README.md) | 📋 Planned | Echo, redirect, time exceeded, PMTUD |
| 05.33 | [ICMPv6](icmpv6/README.md) | 📋 Planned | NDP integration, MLD, error/info |
| 05.34 | [IP Forwarding](ip-forwarding/README.md) | 📋 Planned | Routing table lookup, longest prefix |
| 05.35 | [Default Gateways](default-gateways/README.md) | 📋 Planned | 0.0.0.0/0, ::/0 routes |
| 05.36 | [Routing Tables](routing-tables-nl/README.md) | 📋 Planned | Destination, next hop, interface |
| 05.37 | [ARP](arp/README.md) | 📋 Planned | IPv4→MAC, request/reply, cache |
| 05.38 | [Neighbor Discovery Protocol (NDP)](ndp/README.md) | 📋 Planned | IPv6: RS/RA, NS/NA, redirect |
| 05.39 | [NAT](nat/README.md) | 📋 Planned | Network Address Translation, RFC 3022 |
| 05.40 | [PAT](pat/README.md) | 📋 Planned | Port Address Translation (NAPT) |
| 05.41 | [Static and Dynamic Addressing](static-dynamic-addressing/README.md) | 📋 Planned | Manual vs DHCP vs SLAAC |
| 05.42 | [DHCP](dhcp/README.md) | 📋 Planned | DORA, lease, options, relay agent |
| 05.43 | [DHCP Lease Process](dhcp-lease-process/README.md) | 📋 Planned | Discover, Offer, Request, ACK |
| 05.44 | [Address Assignment](address-assignment/README.md) | 📋 Planned | Dynamic, static, reserved |
| 05.45 | [Network Troubleshooting Fundamentals](network-troubleshooting-fundamentals/README.md) | 📋 Planned | Ping, traceroute, ip, ss, dig |

---

## 🔑 Key Terms Introduced

| Term | Definition | Module Reference |
|------|------------|------------------|
| **IP Address** | Logical Layer 3 address | 05.2 |
| **Subnet Mask** | Defines network/host portions | 05.12 |
| **CIDR** | Classless Inter-Domain Routing | 05.13 |
| **Subnetting** | Dividing network into subnets | 05.14 |
| **VLSM** | Variable Length Subnet Masks | 05.15 |
| **MTU** | Maximum Transmission Unit | 05.21 |
| **PMTUD** | Path MTU Discovery | 05.22 |
| **NAT** | Network Address Translation | 05.39 |
| **PAT/NAPT** | Port Address Translation | 05.40 |
| **DHCP** | Dynamic Host Configuration Protocol | 05.42 |
| **NDP** | Neighbor Discovery Protocol | 05.38 |
| **SLAAC** | Stateless Address Autoconfiguration | 05.41 |

---

## 📐 Mermaid Diagrams

| Diagram | Description | File |
|---------|-------------|------|
| IPv4 Header | Field-by-field breakdown | `diagrams/ipv4-header.mmd` |
| IPv6 Header | Fixed header + extensions | `diagrams/ipv6-header.mmd` |
| Subnetting Visual | Binary subdivision example | `diagrams/subnetting.mmd` |
| VLSM Example | Multiple subnet sizes | `diagrams/vlsm.mmd` |
| Fragmentation | IP packet fragmentation flow | `diagrams/fragmentation.mmd` |
| ARP Flow | Request/reply sequence | `diagrams/arp.mmd` |
| NDP Flow | RS/RA/NS/NA sequence | `diagrams/ndp.mmd` |
| NAT/PAT | Translation table visualization | `diagrams/nat-pat.mmd` |
| DHCP DORA | 4-message exchange | `diagrams/dhcp-dora.mmd` |
| Routing Table Lookup | Longest prefix match | `diagrams/routing-lookup.mmd` |

---

## 🧪 Lab Exercises

| Lab | Description | Skills Practiced |
|-----|-------------|------------------|
| [Lab 05.1: Subnetting Practice](../labs/05-subnetting-practice/README.md) | 20+ worked examples | Subnetting math |
| [Lab 05.2: IPv6 Configuration](../labs/05-ipv6-config/README.md) | Address assignment, SLAAC, DHCPv6 | IPv6 operations |
| [Lab 05.3: NAT/PAT Lab](../labs/05-nat-pat-lab/README.md) | Configure, verify, troubleshoot | NAT operations |
| [Lab 05.4: DHCP Troubleshooting](../labs/05-dhcp-troubleshooting/README.md) | Capture analysis, common issues | DHCP analysis |

---

## 📖 Further Reading

### RFCs (Primary Sources)
- [RFC 791](https://www.rfc-editor.org/rfc/rfc791) — IPv4
- [RFC 792](https://www.rfc-editor.org/rfc/rfc792) — ICMPv4
- [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200) — IPv6
- [RFC 4443](https://www.rfc-editor.org/rfc/rfc4443) — ICMPv6
- [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861) — NDP
- [RFC 4632](https://www.rfc-editor.org/rfc/rfc4632) — CIDR
- [RFC 1918](https://www.rfc-editor.org/rfc/rfc1918) — Private Addresses
- [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131) — DHCP
- [RFC 3022](https://www.rfc-editor.org/rfc/rfc3022) — NAT

### Textbooks
- Kurose & Ross, Ch. 4 (Network Layer)
- Tanenbaum & Wetherall, Ch. 4 (Network Layer)
- *TCP/IP Illustrated Vol 1*, Ch. 3-4 (IP, Subnetting)

---

## ✅ Completion Checklist

- [ ] All 45 topics written with 16-section structure
- [ ] Subnetting section has 20+ worked examples
- [ ] All Mermaid diagrams created and validated
- [ ] Cross-references to Modules 04, 06, 07, 09 working
- [ ] Glossary terms added to [GLOSSARY.md](../GLOSSARY.md)
- [ ] RFC references added to [REFERENCES.md](../REFERENCES.md)
- [ ] Lab exercises created and tested
- [ ] Peer review completed

---

## 🔗 Cross-References

| Topic | Related Modules | Connection |
|-------|----------------|------------|
| IPv4/IPv6 Addressing & Subnetting | [Module 04](../04-data-link-layer/README.md#045-mac-addresses), [Module 06](../06-routing/README.md#064-routing-tables), [Module 14](../14-virtualization-and-cloud-networking/README.md#144-cloud-provider-networking) | MAC/IP mapping → Routing tables → Cloud VPC subnets |
| IP Forwarding & LPM | [Module 04](../04-data-link-layer/README.md#0433-mac-learning), [Module 06](../06-routing/README.md#063-router-architecture), [Module 11](../11-network-devices-and-infrastructure/README.md#112-router-architecture) | Switch MAC lookup → IP LPM → Router FIB |
| ICMP, ARP, NDP | [Module 04](../04-data-link-layer/README.md#046-unicast-multicast-broadcast), [Module 13](../13-network-management-and-troubleshooting/README.md#138-packet-capture--analysis) | Neighbor discovery → Troubleshooting tools |
| Fragmentation & MTU/PMTUD | [Module 03](../03-physical-layer/README.md#0339-twisted-pair-cable), [Module 07](../07-transport-layer/README.md#0727-tcp-options), [Module 12](../12-network-performance/README.md#124-tcp-performance-optimization) | Physical MTU → TCP MSS → Performance tuning |
| NAT, DHCP, IPv6 Transition | [Module 08](../08-application-layer/README.md#085-email-protocols), [Module 14](../14-virtualization-and-cloud-networking/README.md#143-kubernetes-networking-cni), [Module 15](../15-modern-internet-architecture/README.md#156-peering-strategy--economics) | App-layer protocols → Container networking → Internet routing |

---



<div align="center">

**[⬆ Back to Top](#module-05-network-layer-and-ip)** | **[📖 Previous Module](../04-data-link-layer/README.md)** | **[📖 Next Module →](../06-routing/README.md)** | **[🏠 Repository Root](../README.md)**

</div>