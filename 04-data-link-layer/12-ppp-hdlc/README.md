[Home](../../README.md)
> [Module 04: Data Link Layer](../README.md)
> 12. PPP & HDLC

[← Previous Topic](../11-link-aggregation/README.md)
[Module Index](../README.md)
[Next Topic →](../13-wifi-data-link/README.md)

---

# 12. PPP & HDLC

> **Point-to-Point links — Serial, DSL, VPN, and the foundation of modern WAN framing**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [11. Link Aggregation](../11-link-aggregation/README.md) | [Module 04: Data Link Layer](../README.md) | [13. Wi-Fi Data Link](../13-wifi-data-link/README.md) |

**Related Topics:**
- [01. Framing Methods](../01-framing-methods/README.md#byte-stuffing-character-oriented) — HDLC/PPP byte stuffing
- [02. Error Detection](../02-error-detection-crc/README.md) — FCS in HDLC/PPP
- [Module 05: Network Layer](../../05-network-layer/README.md) — IP over PPP, NCP
- [13. Wi-Fi Data Link](../13-wifi-data-link/README.md) — Different medium, similar framing concepts

---

## 🎯 Learning Objectives

- [ ] Understand HDLC frame structure and variants (ISO, Cisco, PPP)
- [ ] Explain PPP architecture: LCP, NCP, Authentication (PAP/CHAP/EAP)
- [ ] Decode PPP frame with Protocol field (IP, IPv6, MPLS, LCP, etc.)
- [ ] Compare synchronous vs asynchronous HDLC
- [ ] Configure PPP on serial/DSL/VPN links

---

## 🤔 HDLC — High-Level Data Link Control

**ISO 13239 / ISO 3309** — Bit-oriented, synchronous, code-transparent.

### HDLC Frame Structure:
```
┌────────┬────────┬────────┬────────────┬─────┐
│ Flag   │ Address│ Control│ Information│ FCS │ Flag │
│ 0x7E   │  1 B   │  1 B   │  Variable  │ 2/4B│ 0x7E │
└────────┴────────┴────────┴────────────┴─────┴──────┘
```

| Field | Size | Description |
|-------|------|-------------|
| **Flag** | 1 B | `01111110` (0x7E) — Frame delimiter |
| **Address** | 1 B | Secondary address (poll/final) — 0xFF = all stations |
| **Control** | 1/2 B | Frame type: I (Information), S (Supervisory), U (Unnumbered) |
| **Information** | Var | Payload (only in I-frames, some U-frames) |
| **FCS** | 2/4 B | CRC-16 (CCITT) or CRC-32 |

### HDLC Frame Types (Control Field):

| Type | Format | Purpose |
|------|--------|---------|
| **I-Frame** (Information) | `0 N(S) P N(R)` | Data + piggybacked ACK |
| **S-Frame** (Supervisory) | `1 0 S P N(R)` | Flow/error control (RR, RNR, REJ) |
| **U-Frame** (Unnumbered) | `1 1 M M P M M` | Link management (SABM, DISC, UA, DM, FRMR) |

#### Common U-Frame Commands:
| Command | Code | Meaning |
|---------|------|---------|
| **SABM** | 0x2F | Set Asynchronous Balanced Mode (start link) |
| **DISC** | 0x43 | Disconnect |
| **UA** | 0x63 | Unnumbered Acknowledgment |
| **DM** | 0x0F | Disconnected Mode |
| **FRMR** | 0x87 | Frame Reject (error condition) |
| **XID** | 0xAF | Exchange Identification |
| **TEST** | 0xE3 | Test link |

---

## 🌐 Cisco HDLC (Proprietary)

**Adds Protocol Type field** to support multi-protocol.

```
Cisco HDLC Frame:
┌────────┬────────┬────────┬──────────┬────────────┬─────┐
│ Flag   │ Address│ Control│ Protocol │ Information│ FCS │ Flag │
│ 0x7E   │ 0x0F   │ 0x00   │ 2 B      │ Variable   │ 2/4B│ 0x7E │
└────────┴────────┴────────┴──────────┴────────────┴─────┴──────┘
  Fixed      Fixed    Fixed    0x0800=IP    Payload     CRC
             (Unicast) (UI-frame) 0x86DD=IPv6
```

- **Default on Cisco serial interfaces** (no config needed)
- **Proprietary** — Only works Cisco-to-Cisco
- **No authentication, no compression, no multilink**

---

## 🔗 PPP — Point-to-Point Protocol (RFC 1661/1662)

**Standard for**: Serial links, DSL (PPPoE/PPPoA), VPN (PPTP, L2TP/IPsec), Dial-up.

### PPP Architecture (Layered):
```
┌─────────────────────────────────────┐
│     Network Layer Protocols         │  ← IP, IPv6, MPLS, IPX, Appletalk
│  (NCP: IPCP, IPv6CP, MPLSCP, etc.)  │
├─────────────────────────────────────┤
│        Link Control Protocol        │  ← LCP: Establish, configure, test
├─────────────────────────────────────┤
│      Authentication (Optional)      │  ← PAP, CHAP, EAP
├─────────────────────────────────────┤
│      PPP Framing (HDLC-like)        │  ← Byte stuffing, FCS
├─────────────────────────────────────┤
│         Physical Layer              │  ← Serial, Ethernet, ATM, SONET
└─────────────────────────────────────┘
```

### PPP Frame Format (HDLC-like with Protocol Field):
```
┌────────┬────────┬────────┬──────────┬────────────┬─────┐
│ Flag   │ Address│ Control│ Protocol │ Information│ FCS │ Flag │
│ 0x7E   │ 0xFF   │ 0x03   │ 2 B      │ Variable   │ 2/4B│ 0x7E │
└────────┴────────┴────────┴──────────┴────────────┴─────┴──────┘
  Fixed      Fixed    Fixed    Variable   Payload     CRC
  (All-Stn)  (UI-frame)  (0x0021=IP, 0x0057=IPv6, 0xC021=LCP, 0x8021=IPCP)
```

### Protocol Field Values (Common):
| Protocol | Value | Description |
|----------|-------|-------------|
| **LCP** | 0xC021 | Link Control Protocol |
| **PAP** | 0xC023 | Password Authentication Protocol |
| **CHAP** | 0xC223 | Challenge Handshake Authentication Protocol |
| **EAP** | 0xC227 | Extensible Authentication Protocol |
| **IPCP** | 0x8021 | IP Control Protocol |
| **IPv6CP** | 0x8057 | IPv6 Control Protocol |
| **MPLS CP** | 0x80FD | MPLS Control Protocol |
| **IP** | 0x0021 | IPv4 Packet |
| **IPv6** | 0x0057 | IPv6 Packet |
| **MPLS Unicast** | 0x0281 | MPLS Label |
| **MPLS Multicast** | 0x0283 | MPLS Label |
| **Compressed** | 0x002D | Van Jacobson TCP/IP |

---

## ⚙️ LCP — Link Control Protocol

**Establishes, configures, tests, and terminates the link.**

### LCP Packet Types:
| Code | Name | Purpose |
|------|------|---------|
| 1 | **Configure-Request** | Propose options |
| 2 | **Configure-Ack** | Accept options |
| 3 | **Configure-Nak** | Reject some, propose alternatives |
| 4 | **Configure-Reject** | Reject unrecognized options |
| 5 | **Terminate-Request** | Close link |
| 6 | **Terminate-Ack** | Confirm close |
| 7 | **Code-Reject** | Unknown code |
| 8 | **Protocol-Reject** | Unknown protocol |
| 9 | **Echo-Request** | Link test |
| 10 | **Echo-Reply** | Link test response |
| 11 | **Discard-Request** | Testing |

### LCP Options (Configure-Request):
| Option | Type | Description |
|--------|------|-------------|
| **MRU** | 1 | Maximum Receive Unit (default 1500) |
| **Async Control Char Map** | 2 | Which control chars to escape (async) |
| **Authentication Protocol** | 3 | PAP (0xC023), CHAP (0xC223), EAP (0xC227) |
| **Magic Number** | 5 | Loopback detection (random) |
| **PFC (Protocol Field Compression)** | 7 | Omit Protocol=0x00/0x01 if negotiated |
| **ACFC (Addr/Ctrl Field Compression)** | 8 | Omit Address/Control (0xFF03) if negotiated |
| **Callback** | 13 | Server calls back client |
| **Multilink (MP)** | 17 | Multilink PPP (RFC 1990) |
| **Link Quality Monitoring** | 4 | Quality protocol (LQR) |

---

## 🔐 PPP Authentication

### PAP (Password Authentication Protocol) — RFC 1334
```
Client                    Server
  │                         │
  ├── Authenticate-Req ────►│  (Username, Password in CLEAR TEXT)
  │                         │
  │◄── Authenticate-Ack ────┤  (or Nak)
```
**Weakness**: Password sent in cleartext. Only use if CHAP/EAP unavailable.

### CHAP (Challenge Handshake Authentication Protocol) — RFC 1994
```
Client                    Server
  │                         │
  │◄── Challenge ───────────┤  (Random challenge, ID, Name)
  │                         │
  ├── Response ────────────►│  (Hash(challenge + secret), ID, Name)
  │                         │
  │◄── Success/Failure ─────┤
```
**Features**:
- **Three-way handshake**
- **Secret never sent** — Only hash (MD5)
- **Periodic re-challenge** (configurable)
- **Mutual authentication** possible

### EAP (Extensible Authentication Protocol) — RFC 3748
- **Framework** for multiple methods: EAP-MD5, EAP-TLS, EAP-TTLS, EAP-PEAP, EAP-SIM, EAP-AKA
- **Used in**: 802.1X, Wi-Fi (WPA-Enterprise), VPN, PPPoE
- **Carries** arbitrary authentication conversation

---

## 🌐 NCP — Network Control Protocols

**One per network layer protocol.**

### IPCP (IP Control Protocol) — RFC 1332
```
Options:
  1: IP Address (deprecated — use 3)
  2: IP Compression (VJ TCP/IP)
  3: IP Address (primary)
  4: Primary DNS
  5: Secondary DNS
  6: Primary NBNS (WINS)
  7: Secondary NBNS
```

**Flow**:
```
LCP Up → Auth (optional) → IPCP Configure-Request (IP, DNS)
                              → IPCP Configure-Ack
                              → IP link UP
```

### IPv6CP (IPv6 Control Protocol) — RFC 5072
```
Options:
  1: Interface Identifier (64-bit) — For link-local address
```

---

## 📦 PPPoE / PPPoA — PPP over Ethernet/ATM

### PPPoE (RFC 2516) — DSL, Ethernet WAN
```
Ethernet Frame:
┌────────┬────────┬────────┬────────────────┬─────┐
│Dst MAC │Src MAC │Type=0x8863/8864│ PPP Frame  │ FCS │
└────────┴────────┴────────┴────────────────┴─────┘
  Session (0x8864) or Discovery (0x8863)
```

**PPPoE Session**:
```
PPPoE Header (6 bytes):
┌────────┬────────┬────────┬────────┐
│Ver/Type│ Code   │Session ID│ Length│
│ 0x11   │ 0x00   │  2 B     │  2 B  │
└────────┴────────┴────────┴────────┘
  Followed by PPP frame (with Protocol field)
```

**Discovery Stage** (4 steps):
1. **PADI** (Active Discovery Initiation) — Broadcast
2. **PADO** (Active Discovery Offer) — Server responds
3. **PADR** (Active Discovery Request) — Client chooses server
4. **PADS** (Active Discovery Session-confirm) — Server confirms, assigns Session ID

### PPPoA (RFC 2364) — ATM DSL
- PPP frames encapsulated in **AAL5** (ATM Adaptation Layer 5)
- VC (VPI/VCI) based multiplexing

---

## 🔀 Multilink PPP (MLPPP) — RFC 1990

**Bundle multiple physical links** into one logical pipe.

```
MLPPP Frame:
┌────────┬────────┬────────┬──────────┬────────────┬─────┐
│ Flag   │ 0xFF   │ 0x03   │ 0x003D   │ Fragment   │ FCS │
└────────┴────────┴────────┴──────────┴────────────┴─────┘
                                     │
                    ┌────────────────┼────────────────┐
                    ▼                ▼                ▼
              ┌──────────┐     ┌──────────┐     ┌──────────┐
              │ Seq Num  │     │ Data     │     │ Padding  │
              │ (12/24b) │     │ (Fragment)│     │ (to MRU) │
              └──────────┘     └──────────┘     └──────────┘
```

- **Fragmentation** + **Sequencing** → Reassembly at receiver
- **Load balancing** across links
- **Link failure** = continue on remaining links

---

## 💡 Key Takeaways

| Concept | Insight |
|---------|---------|
| **HDLC** | ISO standard, bit-stuffing, I/S/U frames, Cisco adds Protocol field |
| **PPP** | HDLC-like + Protocol field + LCP + NCP + Auth — The WAN standard |
| **LCP** | Link establishment, options (MRU, Auth, Magic, Compression) |
| **Auth** | PAP (cleartext), CHAP (challenge-response, MD5), EAP (framework) |
| **NCP** | IPCP (IP), IPv6CP, MPLSCP — Configure network layer |
| **PPPoE** | PPP over Ethernet (0x8863/8864) — DSL, FTTH |
| **MLPPP** | Fragmentation + Sequencing across multiple links |

---

---

## ✅ Self-Check

- [ ] Can decode HDLC frame: Flag, Address, Control, Info, FCS
- [ ] Know PPP frame format and common Protocol values
- [ ] Understand LCP option negotiation (Configure-Request/Ack/Nak/Reject)
- [ ] Can explain PAP vs CHAP vs EAP
- [ ] Know IPCP options (IP address, DNS)
- [ ] Understand PPPoE discovery (PADI/PADO/PADR/PADS) and session stages

---

| Previous | Module Index | Next |
|----------|--------------|------|
| [11. Link Aggregation](../11-link-aggregation/README.md) | [Module 04: Data Link Layer](../README.md) | [13. Wi-Fi Data Link](../13-wifi-data-link/README.md) |

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Network Layer (Module 05)](../05-network-layer/README.md) | Ip | Point-to-point IP |
| [Network Security (Module 09)](../09-network-security/README.md) | Vpns | VPN tunnels |


<div align="center">
**[⬆ Back to Top](#12-ppp-hdlc)** | **[📖 Module Index](../README.md)** | **[← Previous](../11-link-aggregation/README.md)** | **[Next →](../13-wifi-data-link/README.md)**
</div>
