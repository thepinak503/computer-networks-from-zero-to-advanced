[Home](../../README.md) > [Module 05](../README.md) > IPv4 Header Structure

# IPv4 Header Structure

The IPv4 header is **variable length** (20–60 bytes) due to the Options field. Minimum header = 20 bytes (no options).

## Header Format

```
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|Version|  IHL  |Type of Service|          Total Length         |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|         Identification        |Flags|      Fragment Offset    |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|  Time to Live |    Protocol   |         Header Checksum       |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                       Source Address                          |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Destination Address                        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Options (if IHL > 5)                       |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

## Field Details

| Field | Size | Description |
|-------|------|-------------|
| **Version** | 4 bits | Always `4` for IPv4 |
| **IHL** | 4 bits | Internet Header Length in 32-bit words (min 5 = 20 bytes, max 15 = 60 bytes) |
| **Type of Service (ToS)** | 8 bits | DSCP (6 bits) + ECN (2 bits) — QoS marking |
| **Total Length** | 16 bits | Entire packet size (header + data) in bytes, max 65,535 |
| **Identification** | 16 bits | Unique ID for fragmentation reassembly |
| **Flags** | 3 bits | `0` (reserved) \| `DF` (Don't Fragment) \| `MF` (More Fragments) |
| **Fragment Offset** | 13 bits | Offset in 8-byte units from original payload start |
| **Time to Live (TTL)** | 8 bits | Hop count decrement; prevents loops (default 64/128/255) |
| **Protocol** | 8 bits | Next header protocol (TCP=6, UDP=17, ICMP=1, etc.) |
| **Header Checksum** | 16 bits | Ones' complement sum of header only (recomputed at each hop) |
| **Source Address** | 32 bits | Sender IPv4 address |
| **Destination Address** | 32 bits | Receiver IPv4 address |
| **Options** | Variable | Rarely used (source routing, timestamp, security) |

## ToS / DSCP / ECN Breakdown

```
ToS Byte (8 bits):
┌──────────────────────┬──────────┐
│      DSCP (6 bits)   │ ECN (2)  │
├──────────────────────┼──────────┤
│  CS0–CS7, EF, AFxx   │ 00=Non-ECT  │
│  (RFC 2474, 3246)    │ 01=ECT(1)   │
│                      │ 10=ECT(0)   │
│                      │ 11=CE       │
└──────────────────────┴──────────┘
```

| DSCP Value | Name | Use Case |
|------------|------|----------|
| 0 (000000) | CS0 / Best Effort | Default |
| 46 (101110) | EF | VoIP, real-time (RFC 3246) |
| 10 (001010) | AF11 | Low priority, low drop |
| 12 (001100) | AF12 | Low priority, medium drop |
| 14 (001110) | AF13 | Low priority, high drop |
| 18 (010010) | AF21 | ... |
| 34 (100010) | AF41 | High priority, low drop |
| 48 (110000) | CS6 | Network control |
| 56 (111000) | CS7 | Network control |

## Common Protocol Numbers

| Protocol | Number | Description |
|----------|--------|-------------|
| ICMP | 1 | Control messages |
| IGMP | 2 | Multicast group mgmt |
| TCP | 6 | Transmission Control |
| UDP | 17 | User Datagram |
| IPv6 Encap | 41 | IPv6 in IPv4 |
| GRE | 47 | Generic Routing Encap |
| ESP | 50 | IPsec ESP |
| AH | 51 | IPsec AH |
| OSPF | 89 | OSPF routing |
| SCTP | 132 | Stream Control |

Full list: [IANA Protocol Numbers](https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml)

## Fragmentation Fields

| Flag | Bit | Meaning |
|------|-----|---------|
| Reserved | 0 | Must be 0 |
| **DF (Don't Fragment)** | 1 | If 1, drop & send ICMP Fragmentation Needed |
| **MF (More Fragments)** | 2 | If 1, more fragments follow; if 0, last fragment |

**Fragment Offset**: 13 bits × 8 bytes = max offset 65,528 bytes. Fragments must be 8-byte aligned (except last).

## Header Checksum Algorithm

```python
def ipv4_checksum(header_bytes):
    # Sum 16-bit words in ones' complement arithmetic
    total = 0
    for i in range(0, len(header_bytes), 2):
        word = (header_bytes[i] << 8) + header_bytes[i+1]
        total += word
        # Add carry back
        total = (total & 0xFFFF) + (total >> 16)
    return ~total & 0xFFFF  # Ones' complement
```

> **Note**: Only the header is checksummed. Payload integrity is L4 responsibility (TCP/UDP checksums).

## Options (Rare)

| Option | Class | Number | Length | Purpose |
|--------|-------|--------|--------|---------|
| EOL | 0 | 0 | 1 | End of Options List |
| NOP | 0 | 1 | 1 | No Operation (padding) |
| Record Route | 0 | 7 | Variable | Trace path |
| Timestamp | 2 | 4 | Variable | Record timestamps |
| Source Route (Loose/Strict) | 0 | 3/9 | Variable | Force path |

> **Security**: Source routing is widely disabled (firewalls drop).

## Minimum vs Maximum Header

| Scenario | IHL | Header Size |
|----------|-----|-------------|
| No options | 5 | 20 bytes |
| With options (max) | 15 | 60 bytes |

## Related Topics

- [Fragmentation & Reassembly](06-fragmentation-reassembly/README.md) — How fragmentation works
- [IPv6 Header](10-ipv6-header-extension-headers/README.md) — Simplified fixed header
- [Module 07: Transport](../07-transport-layer/README.md) — Protocol field values (TCP/UDP)
- [Module 13: Troubleshooting](../13-network-management-and-troubleshooting/README.md) — Analyzing headers in captures

---

**Previous:** [IPv4 Addressing](02-ipv4-addressing/README.md) | **Next:** [Subnetting & Supernetting](04-subnetting-supernetting/README.md)