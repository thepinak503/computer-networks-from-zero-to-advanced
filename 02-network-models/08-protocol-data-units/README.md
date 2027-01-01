# 08. Protocol Data Units (PDU) Deep Dive

> **Navigation:** [Home](../../../README.md) > [Module 02](../README.md) > **Protocol Data Units**  
> **Previous:** [07. Multiplexing & Demultiplexing](../07-multiplexing-demultiplexing/README.md)  
> **Module Index:** [Module 02 Overview](../README.md)

---

## 🎯 Learning Objectives

- [ ] Diagram complete header structures for Ethernet, IPv4, IPv6, TCP, UDP
- [ ] Explain every field in common protocol headers
- [ ] Calculate header sizes and identify variable-length fields
- [ ] Understand extension headers (IPv6), options (TCP/IPv4), TLV encoding
- [ ] Recognize PDU structures in Wireshark captures

---

## 📦 PDU Overview by Layer

| Layer | Protocol | PDU Name | Min Header | Max Header | Trailer |
|-------|----------|----------|------------|------------|---------|
| **L2** | Ethernet II | Frame | 14 B | 14 B | 4 B FCS |
| **L2** | 802.1Q VLAN | Frame | 18 B | 18 B | 4 B FCS |
| **L2** | Wi-Fi (802.11) | Frame | 24 B | 30+ B | 4 B FCS |
| **L3** | IPv4 | Packet | 20 B | 60 B | — |
| **L3** | IPv6 | Packet | 40 B | 40 B* | — |
| **L3** | ICMPv4/v6 | Message | 8 B | Variable | — |
| **L4** | TCP | Segment | 20 B | 60 B | — |
| **L4** | UDP | Datagram | 8 B | 8 B | — |
| **L4** | QUIC | Packet | ~17 B | Variable | Auth Tag |
| **L7** | TLS | Record | 5 B | 5 B | MAC/Tag |

> *IPv6 base header fixed at 40B; extension headers chained after.

---

## 🔧 Layer 2: Ethernet II Frame (802.3)

```
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Destination MAC Address (48 bits)           |
|                                                                |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Source MAC Address (48 bits)                |
|                                                                |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|         EtherType (16)          |                              |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+                              |
|                                                               |
|                    Payload (46-1500 bytes)                    |
|                                                               |
|                                                               |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Frame Check Sequence (32 bits, CRC32)      |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

| Field | Size | Description |
|-------|------|-------------|
| **Dst MAC** | 6 bytes | Next hop or final destination |
| **Src MAC** | 6 bytes | Sender's interface |
| **EtherType** | 2 bytes | ≥1536 (0x0600): Protocol (IPv4=0x0800, IPv6=0x86DD, ARP=0x0806)<br/>≤1500: IEEE 802.3 length (legacy) |
| **Payload** | 46-1500 B | IP packet (padded to 46B min for collision detection) |
| **FCS** | 4 bytes | CRC32 over Dst+Src+Type+Payload |

### 802.1Q VLAN Tag (Inserted after Src MAC)
```
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|      TPID=0x8100      |  PCP  |D|       VLAN ID (12 bits)      |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|         Original EtherType (0x0800, 0x86DD, etc.)             |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

| Field | Bits | Description |
|-------|------|-------------|
| **TPID** | 16 | Tag Protocol Identifier = 0x8100 |
| **PCP** | 3 | Priority Code Point (0-7, 802.1p) |
| **DEI** | 1 | Drop Eligible Indicator (formerly CFI) |
| **VID** | 12 | VLAN Identifier (0-4095, 0/4095 reserved) |

---

## 🔧 Layer 3: IPv4 Header (RFC 791)

```
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|Version|  IHL  |    DSCP/ECN     |       Total Length (16)       |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|       Identification (16)       |Flags|   Fragment Offset (13) |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|  TTL (8)  | Protocol (8) |      Header Checksum (16)          |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Source IP Address (32 bits)                 |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Destination IP Address (32 bits)            |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Options (Variable, 0-40 bytes)              |
|                    Padding (to 32-bit boundary)                |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

| Field | Size | Description |
|-------|------|-------------|
| **Version** | 4 bits | 4 |
| **IHL** | 4 bits | Header Length in 32-bit words (min 5 = 20B, max 15 = 60B) |
| **DSCP** | 6 bits | Differentiated Services Code Point (QoS) |
| **ECN** | 2 bits | Explicit Congestion Notification |
| **Total Length** | 16 bits | Entire packet (header + payload) in bytes (max 65,535) |
| **Identification** | 16 bits | Fragment reassembly ID (same for all fragments) |
| **Flags** | 3 bits | `0` Reserved, `DF` Don't Fragment, `MF` More Fragments |
| **Fragment Offset** | 13 bits | Offset in 8-byte units (0-8191) |
| **TTL** | 8 bits | Time To Live (hop limit, decrement per router) |
| **Protocol** | 8 bits | Next header: 6=TCP, 17=UDP, 1=ICMP, 47=GRE, 50=ESP, 51=AH |
| **Header Checksum** | 16 bits | Ones' complement of header only (recalculated at each hop) |
| **Source IP** | 32 bits | Sender |
| **Destination IP** | 32 bits | Receiver |
| **Options** | Variable | Rare: Record Route, Timestamp, Security, LSRR, SSR |

### Common IPv4 Options (TLV Format)
| Option | Type | Length | Value | Purpose |
|--------|------|--------|-------|---------|
| **End of Options** | 0 | 1 | — | Padding to 32-bit boundary |
| **No Operation** | 1 | 1 | — | Padding |
| **Record Route** | 7 | Variable | List of IPs | Trace path (limited to 9 hops) |
| **Timestamp** | 68 | Variable | Timestamps | Measure latency |
| **Loose Source Route** | 131 | Variable | IPs | Suggested path |
| **Strict Source Route** | 137 | Variable | IPs | Mandatory path |

---

## 🔧 Layer 3: IPv6 Header (RFC 8200)

```
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|Version| Traffic Class (8) |         Flow Label (20)            |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|      Payload Length (16)      |  Next Header (8)  | Hop Limit |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                                                               |
|                    Source Address (128 bits)                  |
|                                                               |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                                                               |
|                    Destination Address (128 bits)             |
|                                                               |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

| Field | Size | Description |
|-------|------|-------------|
| **Version** | 4 bits | 6 |
| **Traffic Class** | 8 bits | DSCP (6) + ECN (2) — same as IPv4 |
| **Flow Label** | 20 bits | Identifies flow for QoS/load balancing (RFC 6437) |
| **Payload Length** | 16 bits | Payload only (excludes base header), max 65,535 (Jumbo: Hop-by-Hop) |
| **Next Header** | 8 bits | First extension header or upper-layer protocol (same values as IPv4 Protocol) |
| **Hop Limit** | 8 bits | TTL equivalent (decrement per hop) |
| **Source Address** | 128 bits | Sender |
| **Destination Address** | 128 bits | Receiver |

### IPv6 Extension Headers (Chained via Next Header)
```
Base Header (Next Header = 58)
    │
    ├── Hop-by-Hop Options (Next Header = 60) — Processed by EVERY router
    │       └── (Jumbo Payload, Router Alert, PadN, Pad1)
    │
    ├── Destination Options (Next Header = 44) — Processed by destination
    │       └── (Padding, Home Address, etc.)
    │
    ├── Routing Header (Next Header = 43) — Source routing (Segment Routing)
    │       └── (Type 0 deprecated, Type 2 Mobile IPv6, Type 4 SRH)
    │
    ├── Fragment Header (Next Header = 44) — Fragmentation info
    │       └── (Identification, Fragment Offset, M flag)
    │
    ├── Authentication Header (AH) (Next Header = 51) — IPsec integrity
    │
    ├── Encapsulating Security Payload (ESP) (Next Header = 50) — IPsec encrypt
    │
    └── Upper-Layer Protocol (6=TCP, 17=UDP, 58=ICMPv6, 132=SCTP, etc.)
```

**Ordering Rule (RFC 8200):** Fixed order — Hop-by-Hop → Dest Options (1) → Routing → Fragment → AH → ESP → Dest Options (2) → Upper Layer

---

## 🔧 Layer 4: TCP Header (RFC 793, RFC 9293)

```
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|      Source Port (16)         |      Destination Port (16)     |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Sequence Number (32 bits)                   |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Acknowledgment Number (32 bits)             |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|Data Offset| Reserved | Flags |        Window Size (16)         |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|        Checksum (16)          |      Urgent Pointer (16)       |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Options (Variable, 0-40 bytes)              |
|                    Padding (to 32-bit boundary)                |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

| Field | Size | Description |
|-------|------|-------------|
| **Source Port** | 16 bits | Sender's port |
| **Destination Port** | 16 bits | Receiver's port |
| **Sequence Number** | 32 bits | Byte offset of first data byte (SYN=ISN) |
| **Acknowledgment Number** | 32 bits | Next expected byte (if ACK flag set) |
| **Data Offset** | 4 bits | Header length in 32-bit words (min 5=20B, max 15=60B) |
| **Reserved** | 3 bits | Must be zero |
| **Flags** | 9 bits | `NS` `CWR` `ECE` `URG` `ACK` `PSH` `RST` `SYN` `FIN` |
| **Window Size** | 16 bits | Receive window (scaled by Window Scale option) |
| **Checksum** | 16 bits | Pseudo-header + TCP header + data |
| **Urgent Pointer** | 16 bits | Offset from Seq (if URG flag) — rarely used |

### TCP Flags (9 bits, left to right)
| Bit | Flag | Name | Purpose |
|-----|------|------|---------|
| 0 | **NS** | Nonce Sum | ECN-nonce (experimental) |
| 1 | **CWR** | Congestion Window Reduced | Sender reduced cwnd (ECN response) |
| 2 | **ECE** | ECN-Echo | Receiver detected ECN mark |
| 3 | **URG** | Urgent | Urgent pointer valid |
| 4 | **ACK** | Acknowledgment | Ack number valid |
| 5 | **PSH** | Push | Deliver data to app immediately |
| 6 | **RST** | Reset | Abort connection |
| 7 | **SYN** | Synchronize | Initiate connection |
| 8 | **FIN** | Finish | Close connection |

### Common TCP Options (TLV Format)
| Kind | Length | Name | Purpose |
|------|--------|------|---------|
| **0** | 1 | **EOL** | End of Option List |
| **1** | 1 | **NOP** | No Operation (padding) |
| **2** | 4 | **MSS** | Maximum Segment Size (SYN only) |
| **3** | 3 | **Window Scale** | Shift count for window (SYN only) |
| **4** | 2 | **SACK Permitted** | Enable Selective ACK (SYN only) |
| **5** | Variable | **SACK** | Selective ACK blocks (left/right edges) |
| **8** | 10 | **Timestamp** | TSval + TSecr (RTT measurement, PAWS) |
| **14** | 3 | **TCP Alternate Checksum** | Alternate checksum algorithm |
| **254** | Variable | **Experimental** | For testing |

**Typical SYN Packet Options:** `[MSS=1460] [NOP] [WS=7] [SACK Permitted] [Timestamp]`
**Total Option Bytes:** 4 + 1 + 3 + 2 + 10 = 20 bytes → Header = 40 bytes

---

## 🔧 Layer 4: UDP Header (RFC 768)

```
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|      Source Port (16)         |      Destination Port (16)     |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|        Length (16)            |      Checksum (16)             |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                                                               |
|                    Payload (Variable)                         |
|                                                               |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

| Field | Size | Description |
|-------|------|-------------|
| **Source Port** | 16 bits | Sender's port (0 if not needed) |
| **Destination Port** | 16 bits | Receiver's port |
| **Length** | 16 bits | UDP header + data (min 8) |
| **Checksum** | 16 bits | Pseudo-header + UDP header + data (0 = disabled, IPv4 only) |

**Pseudo-Header (for Checksum):**
```
IPv4:  Src IP (32) + Dst IP (32) + Zero (8) + Protocol=17 (8) + UDP Length (16)
IPv6:  Src IP (128) + Dst IP (128) + UDP Length (32) + Zero (24) + Next Header=17 (8)
```

---

## 🔧 Layer 4: QUIC Packet (RFC 9000)

```
QUIC Long Header (Initial, 0-RTT, Handshake, Retry)
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|1|  Version (31 bits)                                          |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
| DCIL (8) |  Destination Connection ID (0-20 bytes)            |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
| SCIL (8) |  Source Connection ID (0-20 bytes)                 |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                                                               |
|                    Payload (Frames)                           |
|                                                               |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Auth Tag (16 bytes, AEAD)                  |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+

QUIC Short Header (1-RTT, established)
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|0|K|P|P| Key Phase | Spin |  DCIL  |  Destination Conn ID...   |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Packet Number (8-32 bits)                  |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Payload (Frames)                           |
|                                                               |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Auth Tag (16 bytes, AEAD)                  |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

### QUIC Frames (Inside Payload)
| Frame Type | Value | Purpose |
|------------|-------|---------|
| **PADDING** | 0x00 | Padding |
| **PING** | 0x01 | Liveness |
| **ACK** | 0x02-0x03 | Acknowledgment (with ECN) |
| **RESET_STREAM** | 0x04 | Cancel stream |
| **STOP_SENDING** | 0x05 | Ask peer to stop |
| **CRYPTO** | 0x06 | TLS handshake data |
| **NEW_TOKEN** | 0x07 | Address validation token |
| **STREAM** | 0x08-0x0F | Stream data (with offset, length, FIN) |
| **MAX_DATA** | 0x10 | Flow control (connection) |
| **MAX_STREAM_DATA** | 0x11 | Flow control (stream) |
| **MAX_STREAMS** | 0x12-0x13 | Stream limits |
| **DATA_BLOCKED** | 0x14 | Flow control blocked |
| **STREAM_DATA_BLOCKED** | 0x15 | Stream flow control blocked |
| **STREAMS_BLOCKED** | 0x16-0x17 | Stream limit blocked |
| **NEW_CONNECTION_ID** | 0x18 | Migration support |
| **RETIRE_CONNECTION_ID** | 0x19 | Retire old CID |
| **PATH_CHALLENGE** | 0x1A | Path validation |
| **PATH_RESPONSE** | 0x1B | Path validation response |
| **CONNECTION_CLOSE** | 0x1C-0x1D | Close connection |
| **HANDSHAKE_DONE** | 0x1E | Handshake complete |
| **DATAGRAM** | 0x30-0x31 | Unreliable datagram (HTTP/3) |

---

## 🔧 Layer 7: TLS Record (RFC 8446)

```
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
| Content Type (8) |  Legacy Version (16)  |   Length (16)      |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                                                               |
|                    Encrypted Payload (Variable)               |
|                    (includes inner Content Type)              |
|                                                               |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Auth Tag (16-32 bytes, AEAD)               |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

| Content Type | Value | Description |
|--------------|-------|-------------|
| **Change Cipher Spec** | 20 | Legacy (TLS 1.2) |
| **Alert** | 21 | Warning/Fatal alerts |
| **Handshake** | 22 | Handshake messages |
| **Application Data** | 23 | Encrypted application data |
| **Heartbeat** | 24 | RFC 6520 (Heartbleed) |

**TLS 1.3:** All records after ServerHello are encrypted. Inner plaintext has:
```
[Content Type (1)] [Application Data...] [Padding (optional)] [Padding Length (1)]
```

---

## 📊 Header Size Summary

| Protocol | Base Header | Typical Options/Ext | Total Typical | Max |
|----------|-------------|---------------------|---------------|-----|
| Ethernet II | 14 B | — | 14 B | 14 B |
| 802.1Q | +4 B | — | 18 B | 18 B |
| IPv4 | 20 B | 0-40 B | 20-40 B | 60 B |
| IPv6 | 40 B | Ext headers | 40-80+ B | Variable |
| TCP | 20 B | 0-40 B | 20-40 B | 60 B |
| UDP | 8 B | — | 8 B | 8 B |
| QUIC (Long) | ~17 B + CID | Frames | ~50-200 B | MTU |
| QUIC (Short) | ~10 B + CID | Frames | ~40-200 B | MTU |
| TLS Record | 5 B | — | 5 B + cipher | 16 KB |

---

## ✅ Self-Check Questions

1. **Diagram**: Draw IPv4 header with all fields. Mark which change at each router hop.
2. **Calculate**: IPv4 packet with 20B header + 1460B TCP segment. Total Length field value? Header Checksum covers what?
3. **Compare**: IPv6 vs IPv4 header — what fields removed? What added? Why no checksum?
4. **Parse**: TCP header Data Offset = 0xA (10). Header size? Options size?
5. **Identify**: QUIC Long Header first byte = 0xc1. Version? Type?
6. **Analyze**: Why does TLS 1.3 encrypt the Content Type? What attacks does this prevent?

---

## 🔗 Related Topics & Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Data Units (PDU/SDU)](../05-data-units/README.md) | 02 | PDU naming and concepts |
| [Encapsulation & Decapsulation](../04-encapsulation-decapsulation/README.md) | 02 | How headers stack |
| [Multiplexing & Demultiplexing](../07-multiplexing-demultiplexing/README.md) | 02 | Header fields as demux keys |
| [Addressing at Each Layer](../06-addressing-at-each-layer/README.md) | 02 | Address fields in headers |
| [Physical Layer](../../03-physical-layer/README.md) | 03 | **L1 encoding, preamble, FCS detail** |
| [Data Link Layer](../../04-data-link-layer/README.md) | 04 | **Ethernet, Wi-Fi, PPP frame detail** |
| [Network Layer (IP)](../../05-network-layer/README.md) | 05 | **IPv4/IPv6 header detail, fragmentation, options** |
| [Transport Layer (TCP/UDP)](../../07-transport-layer/README.md) | 07 | **TCP/UDP header detail, options, QUIC** |
| [Application Layer Protocols](../../08-application-layer/README.md) | 08 | **TLS record detail, HTTP/2 frames, QUIC frames** |

---

## 📖 Key References

| Reference | Link |
|-----------|------|
| RFC 791 | [IPv4](https://www.rfc-editor.org/rfc/rfc791) |
| RFC 8200 | [IPv6](https://www.rfc-editor.org/rfc/rfc8200) |
| RFC 793 / RFC 9293 | [TCP](https://www.rfc-editor.org/rfc/rfc9293) |
| RFC 768 | [UDP](https://www.rfc-editor.org/rfc/rfc768) |
| RFC 9000 | [QUIC](https://www.rfc-editor.org/rfc/rfc9000) |
| RFC 8446 | [TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446) |
| IEEE 802.3 | [Ethernet](https://standards.ieee.org/ieee/802.3/) |
| RFC 894 | [IP over Ethernet](https://www.rfc-editor.org/rfc/rfc894) |

---

## 🧭 Navigation

| Previous | Next |
|----------|------|
| [07. Multiplexing & Demultiplexing](../07-multiplexing-demultiplexing/README.md) | [09. Cross-Layer Interactions](../09-cross-layer-interactions/README.md) |