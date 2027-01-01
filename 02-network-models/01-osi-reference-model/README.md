# 01. OSI Reference Model (ISO/IEC 7498-1)

> **Navigation:** [Home](../../../README.md) > [Module 02](../README.md) > **OSI Reference Model**

---

## 🎯 Learning Objectives

- [ ] List all 7 OSI layers in order with their primary responsibilities
- [ ] Identify 2+ protocols/standards per layer
- [ ] Explain why OSI was created and its prescriptive philosophy
- [ ] Map real-world protocols to OSI layers (with caveats)
- [ ] Use OSI mnemonics for quick recall

---

## 📖 The 7-Layer OSI Reference Model

| Layer | Name | Primary Responsibility | Key Protocols & Standards |
|-------|------|------------------------|---------------------------|
| **7** | **Application** | User-facing services, data representation, API | HTTP, HTTPS, SMTP, DNS, DHCP, SSH, TLS, FTP, SNMP, NTP |
| **6** | **Presentation** | Translation, encryption, compression, serialization | TLS/SSL, ASN.1, XDR, JPEG, MPEG, GZIP, Protobuf, Avro |
| **5** | **Session** | Dialog control, synchronization, checkpointing | NetBIOS, RPC, PPTP, SIP, SQL*Net, AppleTalk ASP |
| **4** | **Transport** | End-to-end delivery, reliability, flow control, multiplexing | **TCP**, **UDP**, SCTP, DCCP, QUIC (transport), RSVP |
| **3** | **Network** | Routing, logical addressing, fragmentation, QoS | **IPv4**, **IPv6**, ICMP, IPsec, OSPF, BGP, IS-IS, RIP |
| **2** | **Data Link** | Framing, MAC addressing, error detection, flow control | **Ethernet (802.3)**, **Wi-Fi (802.11)**, PPP, HDLC, Frame Relay, ATM |
| **1** | **Physical** | Bits → signals, connectors, voltages, modulation, line coding | 802.3 (copper/fiber), 802.11 (radio), USB, DSL, DOCSIS, OTN, SONET |

---

## 🧠 Mnemonics for Layer Order

| Direction | Mnemonic |
|-----------|----------|
| **Bottom → Top** (L1→L7) | **P**lease **D**o **N**ot **T**hrow **S**ausage **P**izza **A**way |
| **Top → Bottom** (L7→L1) | **A**ll **P**eople **S**eem **T**o **N**eed **D**ata **P**rocessing |

---

## 🔍 Layer Deep Dives

<details>
<summary><strong>Layer 7: Application</strong> — User Interface & Network Services</summary>

**Responsibilities:**
- Provides services directly to user applications
- Identifies communication partners, determines resource availability
- Synchronizes communication

**Key Protocols:**
| Protocol | Port | Purpose |
|----------|------|---------|
| HTTP/HTTPS | 80/443 | Web content transfer |
| DNS | 53 | Name resolution |
| SMTP | 25 | Email submission |
| SSH | 22 | Secure remote access |
| TLS | — | Transport security (also L6) |
| SNMP | 161 | Network management |

**Note:** Many "application layer" protocols span L5–L7 (e.g., TLS does encryption at L6, session at L5, API at L7).
</details>

<details>
<summary><strong>Layer 6: Presentation</strong> — Translation, Encryption, Compression</summary>

**Responsibilities:**
- **Translation**: Character encoding (ASCII ↔ EBCDIC), serialization formats
- **Encryption/Decryption**: TLS, SSL, IPsec (also L3/L4)
- **Compression**: GZIP, LZ4, Zstandard
- **Serialization**: ASN.1 (BER/DER), XDR, Protobuf, Avro, MessagePack

**Why it's often invisible:**
- In TCP/IP, merged into Application layer
- Modern APIs handle serialization in libraries (JSON, gRPC)
- TLS sits between L4 and L7, blurring boundaries
</details>

<details>
<summary><strong>Layer 5: Session</strong> — Dialog Control & Synchronization</summary>

**Responsibilities:**
- **Session establishment/maintenance/teardown**
- **Dialog control**: Half-duplex vs full-duplex, turn-taking
- **Synchronization**: Checkpoints for recovery (rarely used in practice)
- **Token management**: Prevent simultaneous critical operations

**Protocols with explicit session layers:**
- **NetBIOS** (legacy LAN sessions)
- **RPC** (ONC RPC, DCE/RPC) — session semantics
- **SIP** (VoIP signaling) — dialog state
- **PPTP** (VPN) — control session
- **SQL*Net** (Oracle) — database sessions

**In practice:** Most apps manage sessions at L7 (cookies, JWT, WebSocket state).
</details>

<details>
<summary><strong>Layer 4: Transport</strong> — End-to-End Delivery</summary>

**Responsibilities:**
- **Segmentation & reassembly**
- **Connection management** (TCP: 3-way handshake, teardown)
- **Reliability**: ACKs, retransmission, sequencing (TCP)
- **Flow control**: Sliding window (TCP)
- **Congestion control**: Slow start, CUBIC, BBR (TCP)
- **Multiplexing**: Ports (source/destination)

**Protocol Comparison:**
| Feature | TCP | UDP | SCTP | QUIC |
|---------|-----|-----|------|------|
| Connection-oriented | ✅ | ❌ | ✅ | ✅ (streams) |
| Reliable | ✅ | ❌ | ✅ | ✅ |
| Ordered | ✅ | ❌ | ✅ (per stream) | ✅ |
| Flow control | ✅ | ❌ | ✅ | ✅ |
| Congestion control | ✅ | ❌ | ✅ | ✅ |
| Multihoming | ❌ | ❌ | ✅ | ❌ |
| Head-of-line blocking | Yes | N/A | No (streams) | No (streams) |

**Ports:** 16-bit identifiers (0–65535)
- **Well-known (0–1023)**: HTTP=80, HTTPS=443, SSH=22, DNS=53
- **Registered (1024–49151)**: PostgreSQL=5432, MySQL=3306
- **Ephemeral (49152–65535)**: Client-side dynamic allocation
</details>

<details>
<summary><strong>Layer 3: Network</strong> — Routing & Logical Addressing</summary>

**Responsibilities:**
- **Logical addressing**: IPv4 (32-bit), IPv6 (128-bit)
- **Routing**: Path determination (OSPF, BGP, IS-IS, RIP, static)
- **Forwarding**: Packet switching based on destination IP
- **Fragmentation/Reassembly**: MTU handling
- **QoS/DiffServ**: DSCP marking, ECN
- **Error reporting**: ICMP (v4/v6)

**Key Protocols:**
| Protocol | Role |
|----------|------|
| IPv4 / IPv6 | Core packet delivery |
| ICMP / ICMPv6 | Errors, diagnostics (ping, traceroute) |
| IPsec | Encryption/authentication at L3 |
| OSPF / IS-IS | Interior gateway routing (link-state) |
| BGP | Exterior gateway routing (path-vector) |
| ARP / NDP | L2 address resolution (technically L2.5) |

**Addressing:**
- **IPv4**: 32-bit, ~4.3B addresses, CIDR notation (192.168.1.0/24)
- **IPv6**: 128-bit, 3.4×10³⁸ addresses, hex notation (2001:db8::/32)
</details>

<details>
<summary><strong>Layer 2: Data Link</strong> — Framing & Local Delivery</summary>

**Responsibilities:**
- **Framing**: Encapsulate packets into frames with boundaries
- **MAC addressing**: 48-bit (EUI-48) or 64-bit (EUI-64) hardware addresses
- **Error detection**: CRC32 (Ethernet), FCS
- **Flow control**: PAUSE frames (802.3x), credit-based (802.1Qbb)
- **Media access**: CSMA/CD (half-duplex Ethernet), CSMA/CA (Wi-Fi)

**Sublayers (IEEE 802):**
| Sublayer | Standard | Responsibility |
|----------|----------|----------------|
| **LLC** (Logical Link Control) | 802.2 | Multiplexing, flow control, SAPs |
| **MAC** (Media Access Control) | 802.3, 802.11, etc. | Framing, addressing, media access |

**Common Technologies:**
| Technology | Standard | Typical MTU | Addressing |
|------------|----------|-------------|------------|
| Ethernet | 802.3 | 1500 bytes | MAC (48-bit) |
| Wi-Fi | 802.11 | 2304 bytes | MAC (48-bit) |
| PPP | RFC 1661 | 1500 bytes | None (point-to-point) |
| Frame Relay | ITU Q.922 | Variable | DLCI |
| MPLS | RFC 3031 | Variable | Labels (20-bit) |
</details>

<details>
<summary><strong>Layer 1: Physical</strong> — Bits to Signals</summary>

**Responsibilities:**
- **Encoding**: NRZ, Manchester, 4B/5B, 8B/10B, 64B/66B, PAM4
- **Signaling**: Voltage levels, light pulses, radio modulation
- **Connectors**: RJ45, LC/SC (fiber), SMA, MPO
- **Media**: Copper (UTP, STP, coax), Fiber (SMF, MMF), Radio, Free-space optical
- **Synchronization**: Clock recovery, preamble, training sequences
- **Topology**: Point-to-point, bus, star, ring, mesh

**Key Standards:**
| Medium | Standard | Speed | Reach | Encoding |
|--------|----------|-------|-------|----------|
| Copper (Cat5e) | 802.3ab | 1 Gbps | 100m | 4D-PAM5 |
| Copper (Cat6a) | 802.3an | 10 Gbps | 100m | 64B/66B + PAM16 |
| Fiber (SMF) | 802.3ae | 10 Gbps | 40km | 64B/66B |
| Fiber (SMF) | 802.3bs | 400 Gbps | 10km | 64B/66B + PAM4 |
| Wi-Fi 6 | 802.11ax | 9.6 Gbps | ~50m | OFDMA + 1024-QAM |
| 5G NR | 3GPP | 20 Gbps | km | OFDM + LDPC |
</details>

---

## 🔗 OSI vs Reality: Mapping Protocols

> **Critical Insight:** Real protocols rarely fit neatly into one OSI layer.

```mermaid
graph TB
    subgraph "Real Protocol Stack (HTTPS over Wi-Fi)"
        A[HTTP/2] --> B[TLS 1.3]
        B --> C[TCP]
        C --> D[IPv6]
        D --> E[802.11ax]
        E --> F[Radio PHY]
    end
    
    subgraph "OSI Mapping"
        L7[L7: Application] -.-> A
        L6[L6: Presentation] -.-> B
        L5[L5: Session] -.-> B
        L4[L4: Transport] -.-> C
        L3[L3: Network] -.-> D
        L2[L2: Data Link] -.-> E
        L1[L1: Physical] -.-> F
    end
    
    style B fill:#fff3e0
    style L5 fill:#fff3e0
    style L6 fill:#fff3e0
```

| Protocol | Spans Layers | Why |
|----------|--------------|-----|
| **TLS/SSL** | 5, 6, 7 | Session (handshake), Presentation (crypto), Application (API) |
| **QUIC** | 4, 5, 6, 7 | Transport + crypto + streams + HTTP/3 |
| **IPsec** | 3, 4 | Network (AH/ESP) + Transport (UDP encapsulation) |
| **MPLS** | 2.5 | Between L2 and L3 — "shim" label |
| **ARP/NDP** | 2.5 | L3 address → L2 address resolution |

---

## 📚 Historical Context

| Year | Milestone |
|------|-----------|
| 1977 | ISO initiates OSI project |
| 1984 | **ISO/IEC 7498-1** published (OSI Reference Model) |
| 1988 | RFC 1122/1123 define TCP/IP host requirements |
| 1990s | TCP/IP wins commercially; OSI protocols (TP4, CLNP, FTAM) fade |
| 2000s | OSI model remains as **teaching/design vocabulary** |

**Why OSI protocols lost:**
- Committee-designed, complex, slow to standardize
- TCP/IP: "rough consensus and running code" — pragmatic, open, deployed first
- Internet scale favored IP's simplicity over OSI's comprehensive scope

---

## ✅ Self-Check Questions

1. **Recall**: List the 7 layers bottom-to-top without looking.
2. **Map**: Place these in OSI layers: BGP, TLS, Ethernet CRC, TCP window scaling, JPEG, SIP, IPv6.
3. **Explain**: Why is TLS often said to span L5–L7?
4. **Contrast**: What does OSI separate that TCP/IP merges? (Two answers)
5. **Apply**: A network engineer says "Layer 2 problem." What could they mean? List 3 possibilities.

---

## 🔗 Related Topics & Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| [TCP/IP Model](../02-tcp-ip-model/README.md) | 02 | Alternative layering model — descriptive vs prescriptive |
| [Layer Responsibilities Mapping](../03-layer-responsibilities-mapping/README.md) | 02 | Detailed comparison of each layer's duties |
| [Encapsulation & Decapsulation](../04-encapsulation-decapsulation/README.md) | 02 | How OSI layers add headers in practice |
| [Physical Layer](../../03-physical-layer/README.md) | 03 | **Deep dive on OSI Layer 1** |
| [Data Link Layer](../../04-data-link-layer/README.md) | 04 | **Deep dive on OSI Layer 2** |
| [Network Layer (IP)](../../05-network-layer/README.md) | 05 | **Deep dive on OSI Layer 3** |
| [Transport Layer (TCP/UDP)](../../07-transport-layer/README.md) | 07 | **Deep dive on OSI Layer 4** |

---

## 📖 Key References

| Reference | Link |
|-----------|------|
| ISO/IEC 7498-1 | [ISO Standard](https://www.iso.org/standard/20269.html) |
| RFC 1122 | [Host Requirements](https://www.rfc-editor.org/rfc/rfc1122) |
| RFC 1123 | [Updated Requirements](https://www.rfc-editor.org/rfc/rfc1123) |
| ITU-T X.200 | [OSI Reference Model (ITU)](https://www.itu.int/rec/T-REC-X.200) |

---

## 🧭 Navigation

| Previous | Next |
|----------|------|
| [Module 02 Overview](../README.md) | [02. TCP/IP Model](../02-tcp-ip-model/README.md) |