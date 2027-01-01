# 02. TCP/IP Model (DoD Model / Internet Model)

> **Navigation:** [Home](../../../README.md) > [Module 02](../README.md) > **TCP/IP Model**  
> **Previous:** [01. OSI Reference Model](../01-osi-reference-model/README.md)  
> **Module Index:** [Module 02 Overview](../README.md)

---

## 🎯 Learning Objectives

- [ ] List the 4/5 TCP/IP layers and their responsibilities
- [ ] Map each layer to OSI equivalents
- [ ] Explain the "descriptive vs prescriptive" philosophy difference
- [ ] Identify key protocols at each TCP/IP layer
- [ ] Understand why TCP/IP won commercially over OSI protocols

---

## 📖 The TCP/IP Layer Model

| TCP/IP Layer | Name | OSI Equivalent | Key Protocols |
|--------------|------|----------------|---------------|
| **4/5** | **Application** | L5 + L6 + L7 | HTTP/HTTPS, DNS, SMTP, TLS, SSH, QUIC, DHCP, SNMP, NTP, SIP |
| **4** | **Transport** | L4 | **TCP**, **UDP**, SCTP, DCCP, QUIC (transport), RSVP |
| **3** | **Internet** | L3 | **IPv4**, **IPv6**, ICMP/ICMPv6, IPsec, IGMP, MLD |
| **2** | **Network Access / Link** | L1 + L2 | Ethernet, Wi-Fi, PPP, ARP, NDP, MPLS, Frame Relay, ATM |
| **1*** | *(Physical)* | *L1* | *(Often implicit in Link Layer)* |

> **Note:** Some texts count 5 layers (explicit Physical), others 4 (Link = L1+L2). Both are used.

---

## 🔄 OSI ↔ TCP/IP Layer Mapping

```mermaid
graph LR
    subgraph "OSI Model (7 Layers)"
        O7[L7: Application]
        O6[L6: Presentation]
        O5[L5: Session]
        O4[L4: Transport]
        O3[L3: Network]
        O2[L2: Data Link]
        O1[L1: Physical]
    end
    
    subgraph "TCP/IP Model (4-5 Layers)"
        T4[T4/5: Application]
        T3[T4: Transport]
        T2[T3: Internet]
        T1[T2: Network Access]
        T0[T1: Physical*]
    end
    
    O7 -.-> T4
    O6 -.-> T4
    O5 -.-> T4
    O4 -.-> T3
    O3 -.-> T2
    O2 -.-> T1
    O1 -.-> T1
    O1 -.-> T0
    
    style T4 fill:#e3f2fd
    style T3 fill:#e8f5e9
    style T2 fill:#fff3e0
    style T1 fill:#fce4ec
    style T0 fill:#f3e5f5
```

**Key Mergers:**
| TCP/IP Layer | Merges OSI Layers | Rationale |
|--------------|-------------------|-----------|
| **Application** | 5 (Session) + 6 (Presentation) + 7 (Application) | Apps handle sessions, encryption, serialization internally |
| **Network Access** | 1 (Physical) + 2 (Data Link) | Hardware + framing tightly coupled; driver manages both |

---

## 🏛️ Philosophy: Prescriptive vs Descriptive

| Aspect | OSI Model | TCP/IP Model |
|--------|-----------|--------------|
| **Origin** | ISO committee (1984) | DARPA/Internet evolution (1970s) |
| **Philosophy** | **Prescriptive** — how networks *should* be designed | **Descriptive** — how the Internet *actually works* |
| **Standards process** | Committee, formal, slow | "Rough consensus and running code" (RFC) |
| **Protocol binding** | Standards-first, then implement | Implement-first, standardize what works |
| **Layer boundaries** | Strict, well-defined | Pragmatic, sometimes blurry |
| **Primary use case** | Design, teaching, procurement, architecture | Implementation, debugging, operations |

> **"OSI is a beautiful theory. TCP/IP is a working reality. You need both."**

---

## 📦 TCP/IP Protocol Suite — Layer by Layer

### Layer 4/5: Application Layer
**Combines:** Session + Presentation + Application

| Protocol | Port(s) | Purpose | Notes |
|----------|---------|---------|-------|
| **HTTP/1.1** | 80 | Web transfer | Text-based, stateless |
| **HTTP/2** | 443 | Web transfer | Binary, multiplexed, header compression |
| **HTTP/3** | 443 (UDP) | Web transfer | QUIC transport, 0-RTT |
| **DNS** | 53 (UDP/TCP) | Name resolution | Hierarchical, cached |
| **TLS/SSL** | — | Encryption | Sits between App & Transport |
| **SMTP** | 25/587 | Email submission | Store-and-forward |
| **IMAP/POP3** | 143/993, 110/995 | Email retrieval | IMAP=server sync, POP3=download |
| **SSH** | 22 | Secure shell | Encrypted remote access |
| **QUIC** | 443 (UDP) | Transport + App | Combines TCP+TLS+HTTP/2 |
| **DHCP** | 67/68 (UDP) | Address assignment | Broadcast discovery |
| **SNMP** | 161/162 (UDP) | Network management | Trap-based monitoring |
| **NTP** | 123 (UDP) | Time synchronization | Hierarchical strata |

### Layer 4: Transport Layer
**Direct equivalent to OSI L4**

| Protocol | Reliability | Ordering | Use Case |
|----------|-------------|----------|----------|
| **TCP** | ✅ | ✅ | Web, email, SSH, databases |
| **UDP** | ❌ | ❌ | DNS, VoIP, gaming, streaming |
| **SCTP** | ✅ | ✅ (per stream) | Telecom signaling, multihoming |
| **DCCP** | ❌ | ✅ | Datagram congestion control |
| **QUIC** | ✅ | ✅ (per stream) | HTTP/3, multiplexed streams |
| **RSVP** | N/A | N/A | Resource reservation (QoS) |

### Layer 3: Internet Layer
**Direct equivalent to OSI L3**

| Protocol | Number | Purpose |
|----------|--------|---------|
| **IPv4** | 4 | 32-bit addressing, ~4.3B hosts |
| **IPv6** | 6 | 128-bit addressing, mandatory IPsec |
| **ICMPv4** | 1 | Errors, ping, traceroute |
| **ICMPv6** | 58 | Errors, NDP, MLD, PMTUD |
| **IPsec AH** | 51 | Authentication header |
| **IPsec ESP** | 50 | Encapsulating security payload |
| **IGMP** | 2 | IPv4 multicast group management |
| **MLD** | — | IPv6 multicast listener discovery |

### Layer 2: Network Access / Link Layer
**Combines OSI L1 + L2**

| Technology | Standard | Addressing | MTU |
|------------|----------|------------|-----|
| **Ethernet** | IEEE 802.3 | MAC (48-bit) | 1500 (9000 jumbo) |
| **Wi-Fi** | IEEE 802.11 | MAC (48-bit) | 2304 |
| **PPP** | RFC 1661 | None (p2p) | 1500 |
| **ARP** | RFC 826 | IPv4 → MAC | — |
| **NDP** | RFC 4861 | IPv6 → MAC | — |
| **MPLS** | RFC 3031 | Labels (20-bit) | Variable |

---

## ⏳ The Hourglass Model (TCP/IP View)

```mermaid
graph TB
    subgraph "Many Applications"
        A1[HTTP]
        A2[DNS]
        A3[SMTP]
        A4[SSH]
        A5[QUIC]
        A6[Custom]
    end
    
    subgraph "Few Transport Protocols"
        T1[TCP]
        T2[UDP]
        T3[SCTP]
        T4[QUIC]
    end
    
    subgraph "Single Universal Network Layer"
        IP[IP v4/v6]
    end
    
    subgraph "Many Link Layers"
        L1[Ethernet]
        L2[Wi-Fi]
        L3[5G/LTE]
        L4[Satellite]
        L5[Fiber]
        L6[PPP/Serial]
    end
    
    A1 --> T1
    A2 --> T2
    A3 --> T1
    A4 --> T1
    A5 --> T4
    A6 --> T1
    A6 --> T2
    
    T1 --> IP
    T2 --> IP
    T3 --> IP
    T4 --> IP
    
    IP --> L1
    IP --> L2
    IP --> L3
    IP --> L4
    IP --> L5
    IP --> L6
    
    style IP fill:#ffeb3b,stroke:#f57f17,stroke-width:3px
```

**Insight:** IP is the **"thin waist"** — everything converges to IP, IP diverges to everything. This enables:
- Innovation **above** IP (new apps, transports) without changing network
- Innovation **below** IP (new links, PHY) without changing apps

---

## 🆚 TCP/IP vs OSI — When to Use Which

| Scenario | Preferred Model | Why |
|----------|-----------------|-----|
| **Designing a new protocol stack** | OSI | Complete framework, clear separation |
| **Teaching networking fundamentals** | OSI | Pedagogically complete, 7 layers map to concerns |
| **Procurement / RFP requirements** | OSI | Vendor-neutral, standard terminology |
| **Implementing Internet software** | TCP/IP | Matches reality, fewer layers to manage |
| **Debugging production issues** | TCP/IP | Tools (Wireshark, tcpdump) show TCP/IP layers |
| **Network operations / monitoring** | TCP/IP | Metrics align with TCP/IP stack |
| **Cross-layer optimization analysis** | OSI | Explicit layer boundaries highlight violations |
| **Embedded/IoT protocol design** | TCP/IP | Lightweight, matches constrained stacks |

---

## 📜 Historical Perspective

| Year | Event |
|------|-------|
| 1974 | Cerf & Kahn publish "A Protocol for Packet Network Intercommunication" (TCP) |
| 1978 | TCP split into TCP (L4) + IP (L3) — RFC 791, 793 |
| 1983 | **Flag Day**: ARPANET switches from NCP to TCP/IP |
| 1984 | ISO publishes OSI Reference Model (7498-1) |
| 1989 | RFC 1122/1123 formalize TCP/IP host requirements |
| 1990s | Commercial Internet explosion; OSI protocols (CLNP, TP4, FTAM) abandoned |
| 1995 | RFC 1958 "Architectural Principles of the Internet" |
| 2010s | IPv6 deployment accelerates; QUIC emerges at transport |
| 2020s | HTTP/3 (QUIC) adoption; TCP/IP model still describes reality |

---

## ✅ Self-Check Questions

1. **Recall**: Name the 4 core TCP/IP layers bottom-to-top.
2. **Map**: Place each in TCP/IP layers: BGP, ARP, TLS, TCP, IPv6, HTTP/3, Wi-Fi.
3. **Explain**: Why does TCP/IP merge Session+Presentation+Application?
4. **Contrast**: "Descriptive vs Prescriptive" — give a concrete example of each.
5. **Analyze**: In the hourglass model, what happens if we replace IP with something else?

---

## 🔗 Related Topics & Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| [OSI Reference Model](../01-osi-reference-model/README.md) | 02 | Theoretical counterpart — 7 layers vs 4/5 |
| [Layer Responsibilities Mapping](../03-layer-responsibilities-mapping/README.md) | 02 | Side-by-side duty comparison |
| [Encapsulation & Decapsulation](../04-encapsulation-decapsulation/README.md) | 02 | How TCP/IP layers encapsulate in practice |
| [Network Layer (IP)](../../05-network-layer/README.md) | 05 | **Deep dive on TCP/IP Layer 3 (Internet)** |
| [Transport Layer (TCP/UDP)](../../07-transport-layer/README.md) | 07 | **Deep dive on TCP/IP Layer 4** |
| [Data Link Layer](../../04-data-link-layer/README.md) | 04 | **Deep dive on TCP/IP Layer 2 (Network Access)** |
| [Application Layer Protocols](../../08-application-layer/README.md) | 08 | **Deep dive on TCP/IP Layer 5** |

---

## 📖 Key References

| Reference | Link |
|-----------|------|
| RFC 1122 | [Requirements for Internet Hosts](https://www.rfc-editor.org/rfc/rfc1122) |
| RFC 1123 | [Host Requirements — Application/Transport](https://www.rfc-editor.org/rfc/rfc1123) |
| RFC 1958 | [Architectural Principles](https://www.rfc-editor.org/rfc/rfc1958) |
| RFC 3439 | [Internet Architectural Guidelines](https://www.rfc-editor.org/rfc/rfc3439) |
| RFC 871 | [TCP/IP Protocol Suite (1982)](https://www.rfc-editor.org/rfc/rfc871) |
| Clark 1988 | [Design Philosophy of DARPA Internet](https://www.cs.princeton.edu/courses/archive/spr05/cos561/papers/clark88design.pdf) |

---

## 🧭 Navigation

| Previous | Next |
|----------|------|
| [01. OSI Reference Model](../01-osi-reference-model/README.md) | [03. Layer Responsibilities Mapping](../03-layer-responsibilities-mapping/README.md) |