# 04. Encapsulation & Decapsulation

> **Navigation:** [Home](../../../README.md) > [Module 02](../README.md) > **Encapsulation & Decapsulation**  
> **Previous:** [03. Layer Responsibilities Mapping](../03-layer-responsibilities-mapping/README.md)  
> **Module Index:** [Module 02 Overview](../README.md)

---

## 🎯 Learning Objectives

- [ ] Define encapsulation, decapsulation, SDU, PCI, PDU
- [ ] Trace a packet through full encapsulation (App → Wire) and decapsulation (Wire → App)
- [ ] Draw encapsulation diagrams for HTTP/HTTPS, DNS, SSH, QUIC
- [ ] Explain router vs host decapsulation differences
- [ ] Identify header fields added at each layer
- [ ] Understand MTU, fragmentation, and reassembly

---

## 📖 Core Concepts

| Term | Definition | Example |
|------|------------|---------|
| **SDU** (Service Data Unit) | Payload passed **down** from upper layer | TCP segment passed to IP |
| **PCI** (Protocol Control Information) | Header/trailer added **by** this layer | TCP header, IP header, Ethernet header+FCS |
| **PDU** (Protocol Data Unit) | SDU + PCI = complete unit at this layer | IP packet = IP header + TCP segment |
| **Encapsulation** | Wrapping SDU with PCI to form PDU | Application data → TCP segment → IP packet → Ethernet frame |
| **Decapsulation** | Stripping PCI, passing SDU up | Ethernet frame → IP packet → TCP segment → Application data |

---

## 🔄 Full Encapsulation: HTTPS over Ethernet (Step by Step)

```
┌─────────────────────────────────────────────────────────────────────┐
│ APPLICATION DATA (L7)                                               │
│  HTTP Request: "GET /index.html HTTP/1.1\r\nHost: example.com\r\n" │
└─────────────────────────────┬───────────────────────────────────────┘
                              │ L6/L5: TLS Record Layer adds header
                              ▼
┌─────────────────────────────────────────────────────────────────────┐
│ TLS Record Header (5 bytes) │ Encrypted HTTP Data                   │
│ Content Type=23, Version, Length                                    │
└─────────────────────────────┬───────────────────────────────────────┘
                              │ L4: TCP adds header (20+ bytes)
                              ▼
┌─────────────────────────────────────────────────────────────────────┐
│ TCP Header                              │ TLS/HTTP Data             │
│ Src Port: 54321  Dst Port: 443                                      │
│ Seq: 1000  Ack: 1  Flags: PSH,ACK  Window: 65535  Checksum        │
└─────────────────────────────┬───────────────────────────────────────┘
                              │ L3: IPv4 adds header (20 bytes)
                              ▼
┌─────────────────────────────────────────────────────────────────────┐
│ IPv4 Header                           │ TCP Segment                 │
│ Ver=4  IHL=5  DSCP=0  Total Len=1500                                │
│ ID=0x1234  Flags=DF  FragOffset=0  TTL=64  Proto=6 (TCP)           │
│ Checksum  Src IP: 192.0.2.10  Dst IP: 192.0.2.1                    │
└─────────────────────────────┬───────────────────────────────────────┘
                              │ L2: Ethernet adds header (14B) + trailer (4B)
                              ▼
┌─────────────────────────────────────────────────────────────────────┐
│ Eth Header            │ IPv4 Packet          │ FCS (CRC32)          │
│ Dst MAC: aa:bb:cc:dd:ee:ff                                            │
│ Src MAC: 11:22:33:44:55:66  Type: 0x0800 (IPv4)                     │
└─────────────────────────────┬───────────────────────────────────────┘
                              │ L1: Physical encodes bits
                              ▼
┌─────────────────────────────────────────────────────────────────────┐
│ Preamble (7B)  SFD (1B)  │  Ethernet Frame  │  Inter-frame Gap     │
│ 10101010...    10101011   │                  │  96 bit times        │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 📦 PDU Names by Layer

| Layer | PDU Name | TCP/IP Equivalent |
|-------|----------|-------------------|
| **L7** | **Data / Message** | Application Data |
| **L6** | **Data** | (merged) |
| **L5** | **Data** | (merged) |
| **L4** | **Segment** (TCP) / **Datagram** (UDP) | Segment / Datagram |
| **L3** | **Packet** | Packet / Datagram |
| **L2** | **Frame** | Frame |
| **L1** | **Bits / Symbols** | Bits / Symbols |

---

## 🔧 Header Fields Added at Each Layer

### Layer 4: Transport (TCP Header — 20+ bytes)
| Field | Size | Purpose |
|-------|------|---------|
| Source Port | 16 bits | Sending application |
| Destination Port | 16 bits | Receiving application |
| Sequence Number | 32 bits | Byte ordering, reliability |
| Acknowledgment Number | 32 bits | Next expected byte |
| Data Offset | 4 bits | Header length (32-bit words) |
| Flags | 9 bits | SYN, ACK, FIN, RST, PSH, URG, ECE, CWR, NS |
| Window Size | 16 bits | Flow control (bytes) |
| Checksum | 16 bits | Header + data integrity |
| Urgent Pointer | 16 bits | Urgent data offset |
| Options | Variable | MSS, Window Scale, SACK, Timestamps |

### Layer 3: Network (IPv4 Header — 20 bytes base)
| Field | Size | Purpose |
|-------|------|---------|
| Version | 4 bits | 4 |
| IHL | 4 bits | Header length (32-bit words) |
| DSCP/ECN | 8 bits | QoS + congestion marking |
| Total Length | 16 bits | Entire packet bytes |
| Identification | 16 bits | Fragment reassembly ID |
| Flags | 3 bits | DF (Don't Fragment), MF (More Fragments) |
| Fragment Offset | 13 bits | Position in original packet |
| TTL | 8 bits | Hop limit (decrement per router) |
| Protocol | 8 bits | Next header: 6=TCP, 17=UDP, 1=ICMP |
| Header Checksum | 16 bits | Header integrity only |
| Source IP | 32 bits | Sender address |
| Destination IP | 32 bits | Receiver address |
| Options | Variable | Rare (security, timestamp, RR) |

### Layer 2: Data Link (Ethernet II Frame — 14B header + 4B trailer)
| Field | Size | Purpose |
|-------|------|---------|
| Destination MAC | 48 bits | Next hop / final destination |
| Source MAC | 48 bits | Sender interface |
| EtherType | 16 bits | Payload protocol: 0x0800=IPv4, 0x86DD=IPv6, 0x0806=ARP |
| **Payload** | 46–1500B | IP packet (padded to 46B min) |
| **FCS (CRC32)** | 32 bits | Error detection |

### Layer 1: Physical (Ethernet Preamble + SFD)
| Field | Size | Purpose |
|-------|------|---------|
| Preamble | 7 bytes | 10101010... clock synchronization |
| SFD (Start Frame Delimiter) | 1 byte | 10101011 — marks frame start |

---

## 🔄 Decapsulation: Router vs Host

### At a Router (Layer 3 Forwarding)
```
Ingress Frame → L1: Signals→Bits
              → L2: Check FCS ✓ → Strip Eth Header/FCS → Pass IPv4 Packet to L3
              → L3: Verify Header Checksum ✓
                   TTL > 1? → TTL-- → Recalc Checksum
                   Route Lookup (Dst IP) → Next Hop Interface
                   → L2: Add NEW Eth Header (new Src/Dst MAC) + FCS
                   → L1: Encode & Transmit
```
**Key:** Router processes **L1→L2→L3→L2→L1** — never goes to L4+.

### At Destination Host (Full Decapsulation)
```
Ingress Frame → L1: Signals→Bits
              → L2: Check FCS ✓ → Strip Eth Header/FCS → EtherType=0x0800 → Pass to IPv4
              → L3: Verify Checksum ✓ → Dst IP matches? → Protocol=6 → Pass to TCP
              → L4: Verify TCP Checksum ✓ → Seq/Ack valid? → Port 443 → Deliver to TLS socket
              → L6: TLS Decrypt → Verify MAC → Strip TLS Record → Pass HTTP to App
              → L7: Application receives "GET /index.html..."
```

---

## 📏 MTU, Fragmentation & Reassembly

| Concept | IPv4 | IPv6 |
|---------|------|------|
| **MTU** | Link-layer max payload (e.g., 1500B Ethernet) | Same |
| **Fragmentation** | **Routers** may fragment if DF=0 | **Only sender** fragments (no router frag) |
| **Reassembly** | **Destination host** only | **Destination host** only |
| **DF Bit** | Set=Don't Fragment → ICMP "Packet Too Big" | Implicit (no DF bit) |
| **PMTUD** | ICMP Fragmentation Needed (Type 3 Code 4) | ICMPv6 Packet Too Big (Type 2) |
| **Minimum MTU** | 576 bytes (historical) | 1280 bytes (mandatory) |

### Fragmentation Header Fields (IPv4)
```
Flags:  [Reserved] [DF] [MF]
Offset: 13 bits (units of 8 bytes)

Example: 3000B packet → 1500B MTU
  Frag 1: Offset=0,    MF=1, 1480B data
  Frag 2: Offset=185,  MF=1, 1480B data  (185×8=1480)
  Frag 3: Offset=370,  MF=0, 40B data    (370×8=2960)
```

---

## 🔀 Encapsulation Variants

### Tunneling (Encapsulation within Same Layer)
| Tunnel Type | Outer Header | Inner Payload | Use Case |
|-------------|--------------|---------------|----------|
| **IP-in-IP** | IPv4 (proto=4) | IPv4 Packet | Simple tunneling |
| **GRE** | IPv4 (proto=47) | Any L3 protocol | VPNs, multicast over unicast |
| **IPsec Tunnel** | IPv4 (proto=50 ESP) | Full IPv4 Packet | Site-to-site VPN |
| **VXLAN** | UDP (port 4789) + VXLAN | Ethernet Frame | Overlay networks, DC fabric |
| **Geneve** | UDP (port 6081) + Geneve | Ethernet Frame | Extensible overlay |
| **WireGuard** | UDP (port 51820) | IP Packet | Modern VPN |

### Protocol Transformations
| Transformation | Example | Layers Involved |
|----------------|---------|-----------------|
| **Compression** | ROHC (Robust Header Compression) | L2/L3/L4 headers compressed |
| **Encryption** | IPsec ESP, TLS, DTLS, QUIC | Payload encrypted, headers visible |
| **Translation** | NAT64 (IPv6→IPv4), NAT44 | L3 addresses rewritten |
| **Segmentation** | TCP MSS, IPv6 Fragmentation | Large PDU → smaller PDUs |

---

## 📊 Encapsulation Diagram: Common Stacks

### DNS over UDP (Query)
```
DNS Query (L7)
    │
    ├── UDP Header (L4): Src=54321, Dst=53, Len=45, Checksum
    │
    ├── IPv4 Header (L3): Src=192.0.2.10, Dst=192.0.2.1, Proto=17, TTL=64
    │
    ├── Ethernet Header (L2): Dst=GW MAC, Src=My MAC, Type=0x0800
    │
    └── Physical (L1): Preamble + Frame + IFG
```

### SSH over IPv6/Wi-Fi
```
SSH Data (L7)
    │
    ├── TCP Header (L4): Src=54321, Dst=22, Seq, Ack, Flags, Window
    │
    ├── IPv6 Header (L3): Src=2001:db8::10, Dst=2001:db8::1, Next=6, HL=64
    │
    ├── 802.11 Header (L2): FC, Duration, Addr1/2/3/4, SeqCtrl, QoS, HT
    │       FCS (CRC32)
    │
    └── 802.11 PHY (L1): PLCP Preamble + SIGNAL + DATA (OFDM symbols)
```

### QUIC (HTTP/3) — Collapsed Layers
```
HTTP/3 Frames (L7)
    │
    ├── QUIC Packet (L4+L6+L5):
    │   ├── Long/Short Header: DCIL, SCIL, Version, Packet Number
    │   ├── Encrypted Payload: Frames (STREAM, ACK, CRYPTO, MAX_DATA...)
    │   └── Auth Tag (AEAD)
    │
    ├── UDP Header (L4): Src=54321, Dst=443, Len, Checksum
    │
    ├── IPv6 Header (L3): Next=17 (UDP)
    │
    └── Ethernet (L2) → Physical (L1)
```

---

## ✅ Self-Check Questions

1. **Trace**: Draw encapsulation for `ping 8.8.8.8` (ICMP Echo Request) over Ethernet.
2. **Identify**: A Wireshark capture shows EtherType=0x86DD, Next Header=58, Type=128. What protocol stack?
3. **Explain**: Why does a router not decapsulate to L4? What would break if it did?
4. **Calculate**: IPv4 packet 2500B, MTU=1500B, DF=0. How many fragments? Sizes? Offsets?
5. **Compare**: IPv4 vs IPv6 fragmentation — who fragments, where is reassembly?
6. **Analyze**: In QUIC, what layers are "collapsed"? What are the trade-offs?

---

## 🔗 Related Topics & Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Module 00: Introduction](../../README.md) | 00 | Preview of encapsulation concept |
| [OSI Reference Model](../01-osi-reference-model/README.md) | 02 | OSI layer encapsulation theory |
| [TCP/IP Model](../02-tcp-ip-model/README.md) | 02 | TCP/IP practical encapsulation |
| [Data Units (PDU/SDU)](../05-data-units/README.md) | 02 | PDU naming at each layer |
| [Protocol Data Units](../08-protocol-data-units/README.md) | 02 | Detailed PDU structures |
| [Physical Layer](../../03-physical-layer/README.md) | 03 | **L1 encoding details** |
| [Data Link Layer](../../04-data-link-layer/README.md) | 04 | **L2 framing, FCS, Ethernet/Wi-Fi headers** |
| [Network Layer (IP)](../../05-network-layer/README.md) | 05 | **L3 fragmentation, IPv4/IPv6 headers** |
| [Transport Layer (TCP/UDP)](../../07-transport-layer/README.md) | 07 | **L4 segment structure, TCP/UDP headers** |

---

## 📖 Key References

| Reference | Link |
|-----------|------|
| RFC 791 | [IPv4 Specification](https://www.rfc-editor.org/rfc/rfc791) |
| RFC 793 | [TCP Specification](https://www.rfc-editor.org/rfc/rfc793) |
| RFC 8200 | [IPv6 Specification](https://www.rfc-editor.org/rfc/rfc8200) |
| RFC 894 | [IP over Ethernet](https://www.rfc-editor.org/rfc/rfc894) |
| RFC 2460 | [IPv6 Fragmentation](https://www.rfc-editor.org/rfc/rfc2460) |
| RFC 9000 | [QUIC Transport](https://www.rfc-editor.org/rfc/rfc9000) |

---

## 🧭 Navigation

| Previous | Next |
|----------|------|
| [03. Layer Responsibilities Mapping](../03-layer-responsibilities-mapping/README.md) | [05. Data Units (PDU/SDU)](../05-data-units/README.md) |