[Home](../../README.md) > [Module 05](../README.md) > IPv6 Header & Extension Headers

# IPv6 Header & Extension Headers

IPv6 **fixed base header** (40 bytes) + **optional extension headers** (daisy-chained). Simpler than IPv4, designed for hardware forwarding.

## IPv6 Base Header (40 bytes)

```
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|Version| Traffic Class |           Flow Label                  |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|         Payload Length        |  Next Header  |   Hop Limit   |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                                                               |
|                       Source Address (128 bits)               |
|                                                               |
|                                                               |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                                                               |
|                    Destination Address (128 bits)             |
|                                                               |
|                                                               |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

## Field Details

| Field | Size | Description |
|-------|------|-------------|
| **Version** | 4 bits | Always `6` |
| **Traffic Class** | 8 bits | DSCP (6 bits) + ECN (2 bits) — like IPv4 ToS |
| **Flow Label** | 20 bits | Identifies flow for QoS/load balancing (RFC 6437) |
| **Payload Length** | 16 bits | Length of payload **including extension headers** (max 65,535) |
| **Next Header** | 8 bits | Type of first extension header or upper-layer protocol |
| **Hop Limit** | 8 bits | Decremented at each hop (replaces TTL) |
| **Source Address** | 128 bits | Sender IPv6 address |
| **Destination Address** | 128 bits | Receiver IPv6 address |

## Key Differences from IPv4

| IPv4 | IPv6 |
|------|------|
| Variable header (20–60B) | Fixed 40B base header |
| Header checksum | **No header checksum** (L2/L4 handle integrity) |
| Fragmentation fields in base header | Moved to **Fragment Extension Header** |
| Options in base header | **Extension Headers** |
| TTL | Hop Limit |
| Protocol | Next Header |
| Options (rare) | Extension Headers (chain) |

> **No header checksum** = faster forwarding. Integrity: L2 (Ethernet CRC) + L4 (TCP/UDP checksum).

## Next Header Values

| Value | Protocol / Header | Description |
|-------|-------------------|-------------|
| 0 | **Hop-by-Hop Options** | Processed by every router |
| 6 | TCP | Upper layer |
| 17 | UDP | Upper layer |
| 41 | IPv6 Encapsulation | IPv6 in IPv6 |
| 43 | **Routing Header** | Source routing (RH0 deprecated) |
| 44 | **Fragment Header** | Fragmentation |
| 50 | ESP | IPsec ESP |
| 51 | AH | IPsec AH |
| 58 | **ICMPv6** | Control messages |
| 59 | **No Next Header** | End of chain |
| 60 | **Destination Options** | Processed by destination |
| 135 | **Mobility Header** | Mobile IPv6 |

## Extension Header Chain

```
IPv6 Base Header
    │
    ├── Next Header = 0  ──▶ Hop-by-Hop Options Header
    │                           │
    │                           └── Next Header = 43 ──▶ Routing Header
    │                                                       │
    │                                                       └── Next Header = 6 ──▶ TCP Header
    │
    └── Next Header = 6  ──▶ TCP Header (no extensions)
```

**Ordering (RFC 8200):**
1. Hop-by-Hop Options (if present) — **must be first**
2. Destination Options (for intermediate hops, via Routing header)
3. Routing Header
4. Fragment Header
5. AH (IPsec)
6. ESP (IPsec)
7. Destination Options (for final destination)
8. Upper-layer header (TCP, UDP, ICMPv6, etc.)

## Extension Header Formats

### Hop-by-Hop Options (Type 0)

**Processed by every router** on path.

```
┌─────────────┬─────────────┬─────────────────────┐
│ Next Header │ Hdr Ext Len │ Options (variable)  │
│ (8 bits)    │ (8 bits)    │                     │
└─────────────┴─────────────┴─────────────────────┘
```

**Hdr Ext Len** = length in 8-octet units, not including first 8 octets.

**Options** (TLV format):
| Option Type | Name | Description |
|-------------|------|-------------|
| 0x00 | Pad1 | 1-byte alignment |
| 0x01 | PadN | N-byte alignment |
| 0xC2 | Router Alert | "Examine me" (RSVP, MLDP) |
| 0x05 | Jumbo Payload | Payload > 65,535 bytes |

> **Performance**: Many routers **drop or rate-limit** packets with Hop-by-Hop headers (slow path).

### Routing Header (Type 43)

**Source routing** — list of intermediate nodes.

```
┌─────────────┬─────────────┬─────────┬────────────┬────────────────┐
│ Next Header │ Hdr Ext Len │ Routing │ Segments   │ Address[1..n]  │
│             │             │ Type    │ Left       │ (128 bits each)│
└─────────────┴─────────────┴─────────┴────────────┴────────────────┘
```

**Routing Types:**
- **Type 0 (RH0)** — Deprecated (RFC 5095), security risk
- **Type 2 (RPL)** — RFC 6554, for LLNs
- **Type 4 (SRH)** — **Segment Routing Header** (RFC 8754), used in SRv6

### Fragment Header (Type 44)

**Only source fragments** (routers never fragment in IPv6).

```
┌─────────────┬─────────┬─────────────┬──────────────────┐
│ Next Header │ Reserved│ Frag Offset │ Res  │ M │ Identif.│
│             │         │ (13 bits)   │ 2b   │ 1b│ (32 bits)│
└─────────────┴─────────┴─────────────┴──────────────────┘
```

| Field | Same as IPv4? |
|-------|---------------|
| Fragment Offset | Yes (13 bits, 8-byte units) |
| M (More Fragments) | Yes |
| Identification | **32 bits** (vs IPv4 16 bits) |

**Minimum MTU = 1280 bytes** — if path < 1280, source must fragment.

### Destination Options (Type 60)

Processed **only by final destination** (or intermediate if Routing header).

```
Same format as Hop-by-Hop Options
```

**Common options:**
- **Pad1 / PadN** — Alignment
- **Home Address** (Mobile IPv6)
- **RFC 8200** — Experimental options

### Mobility Header (Type 135)

Mobile IPv6 signaling (Binding Updates, etc.). See RFC 6275.

## Payload Length vs Jumbo Payload

| Scenario | Payload Length | Jumbo Payload Option |
|----------|----------------|---------------------|
| ≤ 65,535 bytes | Actual length | Not used |
| > 65,535 bytes | 0 | 32-bit length in Hop-by-Hop option |

**Jumboframes** (e.g., 9000 bytes) fit in standard Payload Length.

## Header Processing Rules

1. **Base header only** — Fast path (ASIC/NPU)
2. **Hop-by-Hop present** — Slow path (CPU)
3. **Routing header** — Slow path (CPU)
4. **Fragment header** — Reassembly at destination (slow path if fragmented)
5. **Extension headers > 8** — Many implementations limit chain length

## Comparison: IPv4 vs IPv6 Header

| Aspect | IPv4 | IPv6 |
|--------|------|------|
| Base header size | 20–60 bytes | 40 bytes fixed |
| Checksum | Yes (header only) | No |
| Fragmentation | Base header fields | Fragment Extension Header |
| Options | In base header | Extension Headers |
| TTL | 8 bits | Hop Limit (8 bits) |
| Protocol | 8 bits | Next Header (8 bits) |
| Address size | 32 bits | 128 bits |
| Flow identification | No | Flow Label (20 bits) |

## Related Topics

- [IPv6 Addressing](09-ipv6-addressing/README.md) — Address formats
- [Fragmentation](06-fragmentation-reassembly/README.md) — IPv6 fragment header
- [ICMPv6 & NDP](11-icmpv6-ndp/README.md) — Next Header = 58
- [IPsec](15-ipsec/README.md) — AH/ESP extension headers
- [Module 14: Cloud](../14-virtualization-and-cloud-networking/README.md) — SRv6 (Routing Header Type 4)
- [Module 07: Transport](../07-transport-layer/README.md) — TCP/UDP over IPv6

---

**Previous:** [IPv6 Addressing](09-ipv6-addressing/README.md) | **Next:** [ICMPv6 & NDP](11-icmpv6-ndp/README.md)