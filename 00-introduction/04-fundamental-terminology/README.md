[Home](../../README.md)
> [Module 00: Introduction to Computer Networks](../README.md)
> Fundamental Terminology

[← Previous Topic](../03-why-do-networks-exist/README.md)
[Module Index](../README.md)
[Next Topic →](../05-packet-level-thinking/README.md)

---

# Fundamental Terminology

> **Prerequisites**: [Why Do Networks Exist?](../03-why-do-networks-exist/README.md)  
> **Estimated Time**: 30-40 minutes  
> **Learning Objective**: Master the essential vocabulary used throughout computer networking

---

## 🎯 Learning Outcomes

By the end of this topic, you will be able to:

- [ ] Define and use 50+ core networking terms correctly
- [ ] Distinguish between similar-sounding concepts (bandwidth vs. throughput, latency vs. jitter)
- [ ] Identify terms by layer (physical, data link, network, transport, application)
- [ ] Build a personal glossary for ongoing reference
- [ ] Avoid common terminology mistakes that cause miscommunication

---

## 📖 Why Terminology Matters

> "The beginning of wisdom is the definition of terms." — Socrates

In networking, **precise language prevents costly errors**. A "slow network" could mean:
- Low bandwidth (capacity issue)
- High latency (distance/processing issue)
- High jitter (congestion/queueing issue)
- Packet loss (reliability issue)
- Low throughput (combination of above)

Each requires a *different fix*. Vague terminology leads to wrong diagnoses.

---

## 📚 Core Term Categories

```mermaid
graph TD
    TERM[Networking Terms] --> PHY[Physical Layer]
    TERM --> DLL[Data Link Layer]
    TERM --> NET[Network Layer]
    TERM --> TRANS[Transport Layer]
    TERM --> APP[Application Layer]
    TERM --> PERF[Performance Metrics]
    TERM --> ARCH[Architecture Concepts]
```

---

## 🔤 Essential Glossary (Alphabetical)

### A–C

| Term | Definition | Layer | Related |
|------|------------|-------|---------|
| **ACK** | Acknowledgment packet confirming receipt | Transport | TCP, sliding window |
| **API** | Application Programming Interface | Application | REST, gRPC, GraphQL |
| **ARP** | Address Resolution Protocol (IP → MAC) | Data Link | NDP (IPv6), RARP |
| **Bandwidth** | Maximum theoretical data rate (bits/sec) | Physical | Throughput, capacity |
| **BGP** | Border Gateway Protocol (inter-domain routing) | Network | OSPF, IS-IS, EIGRP |
| **Bit** | Binary digit (0 or 1), smallest data unit | Physical | Byte, nibble, word |
| **Broadcast** | One-to-all transmission | Data Link | Multicast, unicast |
| **Buffer** | Temporary memory for storing packets | All | Queue, congestion |
| **Byte** | 8 bits (octet) | Physical | Bit, word, packet |
| **CIDR** | Classless Inter-Domain Routing | Network | Subnet mask, VLSM |
| **Client** | Requests services from a server | Application | Server, peer-to-peer |
| **Collision** | Two signals overlap on shared medium | Data Link | CSMA/CD, backoff |
| **Congestion** | Traffic exceeds capacity | Network/Transport | QoS, RED, ECN |
| **CPE** | Customer Premises Equipment | Physical | Modem, router, ONT |

### D–H

| Term | Definition | Layer | Related |
|------|------------|-------|---------|
| **DHCP** | Dynamic Host Configuration Protocol | Application | BOOTP, SLAAC (IPv6) |
| **DNS** | Domain Name System (name → IP) | Application | Root servers, resolvers |
| **Domain** | Administrative boundary (DNS, AD) | Application | Zone, TLD, FQDN |
| **Duplex** | Communication direction (half/full) | Physical | Simplex, auto-negotiation |
| **Encapsulation** | Wrapping data with headers/trailers | All | Decapsulation, PDU |
| **Ethernet** | IEEE 802.3 wired LAN standard | Data Link | Wi-Fi (802.11), frames |
| **Fiber** | Glass/plastic cable using light | Physical | Copper, wireless |
| **Firewall** | Traffic filter by rules | Network/Application | ACL, WAF, NGFW |
| **Frame** | Data Link PDU (header + payload + FCS) | Data Link | Packet, segment |
| **FQDN** | Fully Qualified Domain Name | Application | DNS, hostname |
| **Gateway** | Router connecting networks | Network | Default gateway, NAT |
| **Header** | Control info prepended to payload | All | Trailer, payload |
| **Host** | End device with IP address | All | Node, endpoint, client/server |
| **HTTP/HTTPS** | Hypertext Transfer Protocol (secure) | Application | REST, WebSocket |

### I–M

| Term | Definition | Layer | Related |
|------|------------|-------|---------|
| **ICMP** | Internet Control Message Protocol | Network | Ping, traceroute, errors |
| **IP** | Internet Protocol (addressing, routing) | Network | IPv4, IPv6, CIDR |
| **ISP** | Internet Service Provider | Business | Tier 1/2/3, peering |
| **Jitter** | Variation in packet arrival time | Transport | Latency, bufferbloat |
| **LAN** | Local Area Network (< 1 km) | Architecture | WAN, MAN, PAN, VLAN |
| **Latency** | Time for packet source→destination | Transport | RTT, propagation delay |
| **MAC** | Media Access Control address (48-bit) | Data Link | OUI, EUI-64, ARP |
| **MTU** | Maximum Transmission Unit (bytes) | Data Link | Fragmentation, jumbo frames |
| **Multicast** | One-to-many (group) transmission | Network | IGMP, PIM, broadcast |
| **NAT** | Network Address Translation | Network | PAT, CGNAT, STUN |

### N–R

| Term | Definition | Layer | Related |
|------|------------|-------|---------|
| **NIC** | Network Interface Card | Physical | Driver, MAC, PHY |
| **Node** | Any device on network | All | Host, router, switch |
| **OSI Model** | 7-layer reference model | Architecture | TCP/IP model |
| **Packet** | Network Layer PDU | Network | Frame, segment, datagram |
| **PDU** | Protocol Data Unit | All | Frame, packet, segment |
| **Ping** | ICMP Echo Request/Reply test | Network | Traceroute, latency |
| **Port** | Transport layer endpoint (0-65535) | Transport | Well-known, ephemeral |
| **Protocol** | Rules for communication | All | Standard, proprietary |
| **QoS** | Quality of Service (traffic prioritization) | All | DiffServ, IntServ |
| **Router** | Layer 3 forwarding device | Network | Switch, gateway, L3 switch |
| **RTT** | Round-Trip Time (ping time) | Transport | Latency, bandwidth-delay |

### S–Z

| Term | Definition | Layer | Related |
|------|------------|-------|---------|
| **Segment** | Transport Layer PDU (TCP) | Transport | Packet, datagram (UDP) |
| **Server** | Provides services to clients | Application | Client, peer |
| **Socket** | IP + Port combination | Transport | Bind, listen, connect |
| **Subnet** | Logical IP network division | Network | CIDR, VLSM, mask |
| **Switch** | Layer 2 forwarding device | Data Link | Hub, router, L3 switch |
| **TCP** | Transmission Control Protocol | Transport | UDP, QUIC, reliability |
| **Throughput** | Actual achieved data rate | Transport | Bandwidth, goodput |
| **TLS/SSL** | Transport Layer Security | Transport/Application | HTTPS, certificates |
| **TTL** | Time To Live (hop limit) | Network | Traceroute, loops |
| **UDP** | User Datagram Protocol | Transport | TCP, unreliable, fast |
| **VLAN** | Virtual LAN (logical segmentation) | Data Link | 802.1Q, trunk, access |
| **VPN** | Virtual Private Network | Network/Application | IPsec, WireGuard, TLS |
| **WAN** | Wide Area Network (unlimited scope) | Architecture | LAN, MAN, SD-WAN |

---

## ⚠️ Commonly Confused Pairs

| Pair | Difference | Memory Aid |
|------|------------|------------|
| **Bandwidth vs. Throughput** | Capacity vs. actual | "Width of pipe" vs. "Water flowing" |
| **Latency vs. Bandwidth** | Time vs. capacity | "How long" vs. "How much" |
| **Latency vs. Jitter** | Average vs. variation | "Delay" vs. "Unpredictability" |
| **Packet vs. Frame** | Layer 3 vs. Layer 2 | "Routed" vs. "Switched" |
| **TCP vs. UDP** | Reliable vs. best-effort | "Phone call" vs. "Postcard" |
| **Switch vs. Router** | Layer 2 vs. Layer 3 | "MAC table" vs. "Routing table" |
| **Public vs. Private IP** | Internet-routable vs. internal | "Global" vs. "Local" |
| **Hub vs. Switch** | Broadcast vs. intelligent | "Dumb" vs. "Smart" |

---

## 📝 Key Takeaways

- [ ] Precise terminology enables precise troubleshooting
- [ ] Terms organize by layer: Physical → Application
- [ ] 50+ core terms form the vocabulary foundation
- [ ] Confused pairs cause the most miscommunication
- [ ] Build and maintain your personal glossary

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [Why Do Networks Exist? ←](../03-why-do-networks-exist/README.md) | [Module Index](../README.md) | [Packet-Level Thinking →](../05-packet-level-thinking/README.md) |

---

## 📚 Further Reading

- [RFC 1983](https://www.rfc-editor.org/rfc/rfc1983) — Glossary of Networking Terms
- [IEEE 802 Standards Glossary](https://standards.ieee.org/standard/802-2014.html)
- [Cisco Networking Academy Glossary](https://www.netacad.com/)

---

<div align="center">

**[⬆ Back to Top](#fundamental-terminology)** | **[📖 Next Topic: Packet-Level Thinking →](../05-packet-level-thinking/README.md)**

</div>