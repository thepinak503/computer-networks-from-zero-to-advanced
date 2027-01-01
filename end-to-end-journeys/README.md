# End-to-End Communication Journeys

> **Prerequisites**: Modules 00-08 (Foundation + Core Stack)  
> **Purpose**: Deep-dive explanations of complete communication flows from start to finish

---

## 🎯 Overview

These journeys trace **every layer, protocol, device, and packet transformation** in chronological order for fundamental networking scenarios. Each journey includes Mermaid sequence diagrams and packet-level analysis.

---

## 🗺️ The 10 Core Journeys

| # | Journey | Description | Key Protocols | Modules |
|---|---------|-------------|---------------|---------|
| 1 | [Same-LAN Communication](journey-01-same-lan/README.md) | Two computers on same Ethernet segment | ARP, Ethernet, IPv4, ICMP | 04, 05 |
| 2 | [Cross-Network Communication](journey-02-cross-network/README.md) | Computer to device on different network | Routing, IP forwarding, NAT | 05, 06 |
| 3 | [Opening a Website](journey-03-open-website/README.md) | Browser to web server complete flow | DNS, TCP, TLS, HTTP/2 | 05, 07, 08, 09 |
| 4 | [DNS Resolution](journey-04-dns-resolution/README.md) | Recursive resolution from root to authoritative | DNS, UDP/TCP, EDNS0 | 08 |
| 5 | [TCP Connection Lifecycle](journey-05-tcp-lifecycle/README.md) | SYN → ESTABLISHED → data → FIN | TCP, congestion control | 07 |
| 6 | [Router Packet Forwarding](journey-06-router-forwarding/README.md) | Inside a router: ingress → LPM → egress | IP forwarding, LPM, ECMP | 06 |
| 7 | [HTTPS Secure Communication](journey-07-https/README.md) | TLS 1.3 handshake + application data | TLS 1.3, certificates, AEAD | 09, 08 |
| 8 | [Wi-Fi Data Transmission](journey-08-wifi/README.md) | Association → authentication → data frames | 802.11, WPA3, EAPOL | 10, 04 |
| 9 | [Smartphone Internet Connection](journey-09-smartphone/README.md) | Cellular attach → PDU session → Internet | 5G NR, GTP-U, IPsec | 10, 05, 09 |
| 10 | [Global Packet Travel](journey-10-global-packet/README.md) | Packet across Internet: ISP → IXP → Tier 1 → CDN | BGP, peering, anycast | 15, 06 |

---

## 📖 Journey Structure

Each journey follows this format:

```markdown
# Journey XX: [Title]

## Trigger
What initiates this communication

## Participants
Devices, protocols, and their roles

## Step-by-Step Flow
1. **Layer 7**: Application action
2. **Layer 4**: Transport setup
3. **Layer 3**: Routing/forwarding
4. **Layer 2**: Framing/MAC
5. **Layer 1**: Physical transmission

## Packet Evolution
Show how packet changes at each hop:
- Original packet
- After NAT
- After encapsulation
- etc.

## Mermaid Sequence Diagram
```mermaid
sequenceDiagram
    participant A
    participant B
    A->>B: Packet
```

## Wireshark Capture Filters
Ready-to-use filters for each stage

## Key Takeaways
Conceptual lessons from this journey
```

---

## 🔗 Navigation

- **Start here**: [Journey 1: Same-LAN →](journey-01-same-lan/README.md)
- **Prerequisites**: Complete Modules 00-08 first
- **Reference**: [Packet Examples](../packet-examples/README.md) for detailed captures
- **Practice**: [Labs](../labs/README.md) for hands-on replication

---

## 📐 Diagram Standards

All journey diagrams use:
- **Sequence diagrams** for temporal flows
- **Color coding**: Blue=client, Green=server, Orange=network devices, Red=security
- **Packet annotations**: Header fields shown at each step
- **Timing notes**: RTT, processing delays marked

---

<div align="center">

**[⬆ Back to Top](#end-to-end-communication-journeys)** | **[🚀 Start Journey 1 →](journey-01-same-lan/README.md)** | **[🏠 Repository Root](../README.md)**

</div>