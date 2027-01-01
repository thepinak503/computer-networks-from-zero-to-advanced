# Topic 04: TCP Segment Structure

> **Module**: [07 - Transport Layer](../README.md) | **Status**: 📋 Planned | **Prerequisites**: [Topic 03: TCP Connection Management](03-tcp-connection-management/README.md)

---

## 📖 Overview

The TCP segment consists of a **20-byte mandatory header** plus **optional fields** (up to 40 bytes). This topic provides a field-by-field breakdown of the TCP header, explains the purpose of each option, and shows how options are negotiated during connection establishment.

---

## 🎯 Learning Objectives

- [ ] Diagram the TCP header with all fields and bit positions
- [ ] Explain the purpose of each header field
- [ ] Describe TCP options: MSS, Window Scale, SACK, Timestamps, MPTCP
- [ ] Understand option negotiation during handshake
- [ ] Calculate header length from Data Offset field
- [ ] Identify options in packet captures

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [03: TCP Connection Management](03-tcp-connection-management/README.md) | [Module 07](../README.md) | [05: TCP Reliability](05-tcp-reliability/README.md) |

**Breadcrumb**: [Home](../../README.md) > [Module 07](../README.md) > TCP Segment Structure

---

## 🔗 Related Topics

| Topic | Module | Relationship |
|-------|--------|--------------|
| [TCP Reliability](05-tcp-reliability/README.md) | 07 | Uses sequence/ack fields |
| [TCP Flow Control](06-tcp-flow-control/README.md) | 07 | Uses Window field |
| [TCP Congestion Control](07-tcp-congestion-control/README.md) | 07 | Uses ECN bits, timestamps |
| [TCP Security](10-tcp-security/README.md) | 07 | Sequence prediction, options |

---

## 📚 Key Concepts

### TCP Header Structure

```
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|          Source Port          |       Destination Port        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                        Sequence Number                        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                     Acknowledgment Number                     |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|  Data |           |U|A|P|R|S|F|                               |
| Offset| Reserved  |R|C|S|S|Y|I|            Window             |
|       |           |G|K|H|T|N|N|                               |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|           Checksum            |         Urgent Pointer        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Options (Variable)                         |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                          Data                                 |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

### Mandatory Header Fields (20 bytes)

| Field | Size | Description |
|-------|------|-------------|
| **Source Port** | 16 bits | Sender's port number |
| **Destination Port** | 16 bits | Receiver's port number |
| **Sequence Number** | 32 bits | Byte stream position of first data byte (or ISN if SYN) |
| **Acknowledgment Number** | 32 bits | Next expected byte (if ACK flag set) |
| **Data Offset** | 4 bits | Header length in 32-bit words (5–15 → 20–60 bytes) |
| **Reserved** | 3 bits | Must be zero (was ECN-Nonce, now deprecated) |
| **Flags** | 9 bits | Control bits (see below) |
| **Window** | 16 bits | Receive window size (scaled by Window Scale option) |
| **Checksum** | 16 bits | Header + data + pseudo-header (mandatory) |
| **Urgent Pointer** | 16 bits | Offset from sequence number (if URG flag set) |

### Flag Bits (9 bits)

| Bit | Flag | Name | Purpose |
|-----|------|------|---------|
| 8 | **CWR** | Congestion Window Reduced | Sender reduced cwnd (ECN response) |
| 7 | **ECE** | ECN-Echo | Receiver experienced congestion (ECN) |
| 6 | **URG** | Urgent | Urgent pointer field valid |
| 5 | **ACK** | Acknowledgment | Acknowledgment number valid |
| 4 | **PSH** | Push | Push data to application immediately |
| 3 | **RST** | Reset | Abort connection / reject |
| 2 | **SYN** | Synchronize | Initiate connection / negotiate options |
| 1 | **FIN** | Finish | Terminate connection gracefully |
| 0 | *(NS)* | Nonce Sum | ECN-Nonce (experimental, deprecated) |

**Common Flag Combinations**:
- `SYN` = Connection request
- `SYN, ACK` = Connection acceptance
- `ACK` = Data acknowledgment
- `FIN, ACK` = Graceful close initiation
- `RST` = Immediate abort
- `PSH, ACK` = Data with push

### Window Field & Scaling

**Base Window**: 16 bits → max 65,535 bytes (insufficient for high-BDP paths)

**Window Scale Option** (RFC 1323):
- Shift count (0–14) sent in SYN
- True window = Window field × 2<sup>scale</sup>
- Max scale 14 → max window = 65,535 × 2<sup>14</sup> = **1,073,725,440 bytes (~1 GB)**

---

## ⚙️ TCP Options

Options occupy the variable space after the mandatory header (max 40 bytes).

### Option Format

```
Kind (1 byte) | Length (1 byte) | Value (Length-2 bytes)
```

**Single-byte options** (Kind only, no Length/Value):
- **0** = End of Options List (EOL)
- **1** = No Operation (NOP) — padding for alignment

### Common Options

| Kind | Name | Length | Description | Negotiated In |
|------|------|--------|-------------|---------------|
| **2** | **MSS** | 4 | Maximum Segment Size | SYN only |
| **3** | **Window Scale** | 3 | Window scaling shift count | SYN only |
| **4** | **SACK Permitted** | 2 | Enable Selective ACK | SYN only |
| **5** | **SACK** | 2+8n | Selective ACK blocks | Data segments |
| **8** | **Timestamps** | 10 | TSval + TSEcr | SYN + Data |
| **19** | **MPTCP** | Variable | Multipath TCP | SYN + Data |
| **25** | **TCP-AO** | Variable | TCP Authentication Option | SYN + Data |
| **28** | **Exp Auth Opt** | Variable | Experimental auth | SYN + Data |

---

### Option Details

#### 1. Maximum Segment Size (MSS) — Kind 2
```
Kind=2 | Len=4 | MSS Value (16 bits)
```
- **Purpose**: Largest segment receiver can accept (IP MTU - 40 bytes)
- **Typical**: 1460 (Ethernet MTU 1500 - 20 IP - 20 TCP)
- **Sent only in SYN**; not negotiable later
- **IPv6**: 1440 (1280 min MTU - 40) or 1460 if MTU > 1500

#### 2. Window Scale — Kind 3
```
Kind=3 | Len=3 | Shift Count (0-14)
```
- **Purpose**: Scale 16-bit Window field for high-bandwidth paths
- **Sent only in SYN**; both sides must send to enable
- **Shift count** = log₂(scaling factor)

#### 3. SACK Permitted — Kind 4
```
Kind=4 | Len=2
```
- **Purpose**: Enable Selective Acknowledgment (RFC 2018)
- **Sent only in SYN**; both sides must offer
- **Enables**: SACK option (Kind 5) in data segments

#### 4. Selective Acknowledgment (SACK) — Kind 5
```
Kind=5 | Len=2+8n | Left Edge 1 | Right Edge 1 | ... | Left Edge n | Right Edge n
```
- **Purpose**: Report non-contiguous received blocks
- **Max 3-4 blocks** per SACK (40-byte option limit)
- **Used with**: Fast Recovery, loss recovery

#### 5. Timestamps — Kind 8
```
Kind=8 | Len=10 | TSval (32 bits) | TSEcr (32 bits)
```
- **TSval**: Sender's timestamp clock
- **TSEcr**: Timestamp Echo Reply (last received TSval)
- **Uses**:
  - **RTT Measurement** (RFC 7323): TSval now - TSEcr = RTT sample
  - **PAWS** (Protection Against Wrapped Sequence): Detect old duplicates
  - **TCP Keepalive**: Probe liveness
- **Required for**: TCP-AO, MPTCP

#### 6. Multipath TCP (MPTCP) — Kind 19 (RFC 8684)
```
Kind=19 | Len=Variable | Subtype | Data...
```
- **Subtypes**: MP_CAPABLE, MP_JOIN, DSS, ADD_ADDR, REMOVE_ADDR, MP_PRIO, MP_FAIL, MP_FASTCLOSE
- **Enables**: Multiple subflows over different paths/interfaces
- **Negotiated**: MP_CAPABLE in SYN

#### 7. TCP Authentication Option (TCP-AO) — Kind 25 (RFC 5925)
```
Kind=25 | Len=Variable | KeyID | RNextKeyID | MAC
```
- **Replaces**: MD5 Signature Option (Kind 19, deprecated)
- **Purpose**: Per-segment authentication (BGP, LDP)
- **Algorithms**: AES-CMAC, HMAC-SHA-1, etc.

---

## 🤝 Option Negotiation

```mermaid
sequenceDiagram
    participant Client
    participant Server
    
    Client->>Server: SYN + MSS=1460, WS=7, SACK-perm, TS
    Note right of Client: Offers all supported
    
    Server->>Client: SYN-ACK + MSS=1440, WS=6, SACK-perm, TS
    Note right of Server: Selects common subset
    
    Client->>Server: ACK
    Note right of Client: Connection uses negotiated options
```

**Negotiation Rules**:
| Option | Rule |
|--------|------|
| MSS | Minimum of both values |
| Window Scale | Both must send; use each side's value independently |
| SACK Permitted | Both must send to enable |
| Timestamps | Both must send to enable |
| MPTCP | Both must send MP_CAPABLE |

---

## 📊 Option Space Constraints

```
Maximum TCP Header = 60 bytes
Mandatory Header   = 20 bytes
Option Space       = 40 bytes

Typical SYN Options:
- MSS:           4 bytes
- Window Scale:  3 bytes
- SACK Permit:   2 bytes
- Timestamps:   10 bytes
- NOP (padding): 3 bytes (align TS to 4-byte boundary)
- MP_CAPABLE:   12 bytes (if used)
Total:          34-46 bytes (may exceed 40!)
```

**NOP Usage**: Align multi-byte options to 4-byte boundaries for performance.

---

## 🧪 Hands-On: Header Analysis

```bash
# Capture TCP segments with options
tcpdump -i eth0 -n 'tcp[tcpflags] & tcp-syn != 0' -v

# View options in Wireshark
# Frame → TCP → Options

# Display filters
tcp.options.mss                # MSS option
tcp.options.wscale             # Window Scale
tcp.options.sack_perm          # SACK Permitted
tcp.options.timestamp          # Timestamps
tcp.options.mptcp              # MPTCP

# Check kernel option defaults
sysctl net.ipv4.tcp_timestamps
sysctl net.ipv4.tcp_window_scaling
sysctl net.ipv4.tcp_sack
sysctl net.ipv4.tcp_mtu_probing
```

### Example: Decoding Options from Hex

```
TCP Header (hex): 
45 00 00 3c ... 06 ... c0 a8 01 01 c0 a8 01 64
00 50 01 bb 00 00 00 00 00 00 00 00 60 02 20 00
00 00 02 04 05 b4 01 03 03 04 02 08 0a 00 0a 1c 07 00 00 00 00 01 03 03 07
```

**Decoded**:
- Source Port: 0x0050 = 80
- Dest Port: 0x1bb = 443
- Seq: 0
- Ack: 0
- Data Offset: 0x6 = 6 × 4 = 24 bytes header
- Flags: 0x02 = SYN
- Window: 0x2000 = 8192
- **Options**:
  - 02 04 05 b4 = MSS (Kind=2, Len=4, Value=1460)
  - 01 = NOP
  - 03 03 07 = Window Scale (Kind=3, Len=3, Shift=7)
  - 04 02 = SACK Permitted (Kind=4, Len=2)
  - 08 0a 00 0a 1c 07 00 00 00 00 = Timestamps (Kind=8, Len=10, TSval=0xa1c07, TSEcr=0)
  - 01 03 03 07 = NOP + Window Scale (duplicate? or MPTCP)

---

## 📝 Summary

- **TCP Header**: 20 bytes mandatory + up to 40 bytes options
- **Key Fields**: Ports (16b), Seq/Ack (32b), Data Offset (4b), Flags (9b), Window (16b), Checksum (16b), Urgent Ptr (16b)
- **Flags**: CWR, ECE, URG, ACK, PSH, RST, SYN, FIN
- **Options**: MSS, Window Scale, SACK, Timestamps, MPTCP, TCP-AO
- **Negotiation**: Occurs in SYN/SYN-ACK; both sides must agree for most options
- **Option Space**: Limited to 40 bytes; NOP used for alignment

---

## 🔍 Check Your Understanding

<details>
<summary>Click to reveal questions</summary>

1. What is the maximum TCP header size and why is it limited?
2. How does the Data Offset field relate to option length?
3. Why must both sides send Window Scale option for it to work?
4. How many SACK blocks can fit in a single segment?
5. What is PAWS and how do timestamps enable it?
6. Why is MSS only sent in SYN and not negotiable later?
7. What happens if options exceed 40 bytes?

</details>

---

## 📚 Further Reading

- [RFC 793](https://tools.ietf.org/html/rfc793) — TCP Header Format
- [RFC 1323](https://tools.ietf.org/html/rfc1323) — TCP Extensions (Window Scale, Timestamps)
- [RFC 2018](https://tools.ietf.org/html/rfc2018) — TCP SACK
- [RFC 7323](https://tools.ietf.org/html/rfc7323) — TCP Extensions for High Performance (obsoletes 1323)
- [RFC 8684](https://tools.ietf.org/html/rfc8684) — MPTCP
- [RFC 5925](https://tools.ietf.org/html/rfc5925) — TCP-AO
- Stevens, "TCP/IP Illustrated Vol. 1", Chapter 17: TCP Header

---

> **Previous**: [03: TCP Connection Management](03-tcp-connection-management/README.md) | **Next**: [05: TCP Reliability](05-tcp-reliability/README.md)