[Home](../../README.md) > [Module 05](../README.md) > Fragmentation & Reassembly

# Fragmentation & Reassembly

When a packet exceeds the **MTU** (Maximum Transmission Unit) of an outbound link, IPv4 routers may **fragment** it. Reassembly occurs **only at the destination host**.

## Why Fragmentation?

```
Sender (MTU 1500) ──▶ Router ──▶ Link (MTU 1400) ──▶ Receiver
     1500 bytes                    1400 bytes
           │                           │
           ▼                           ▼
    ┌──────────┐                ┌─────────────┐
    │ IP Packet│  FRAGMENTS     │  2 Fragments│
    │ 1500 B   │ ─────────────▶ │  1400 + 120 │
    └──────────┘                └─────────────┘
```

## IPv4 Fragmentation Fields

| Field | Role |
|-------|------|
| **Identification** | Same for all fragments of original packet |
| **Flags** | DF (bit 1): Don't Fragment; MF (bit 2): More Fragments |
| **Fragment Offset** | Offset in 8-byte units from original payload start |

### Fragment Example

```
Original: 4000 bytes payload, IP ID = 0x1234, DF=0
MTU:      1500 bytes (IP header 20B → max payload 1480B)

Fragment 1:  Offset 0,     Length 1480, MF=1, ID=0x1234
Fragment 2:  Offset 185,   Length 1480, MF=1, ID=0x1234  (185 × 8 = 1480)
Fragment 3:  Offset 370,   Length 1040, MF=0, ID=0x1234  (370 × 8 = 2960)
```

## Don't Fragment (DF) Bit & PMTUD

If **DF=1** and packet > MTU:
1. Router **drops** packet
2. Sends **ICMP Type 3 Code 4** (Fragmentation Needed / Don't Fragment)
3. Includes **next-hop MTU** in ICMP payload

This enables **Path MTU Discovery (PMTUD)** (RFC 1191):

```
Sender ──▶ [MTU 1500] ──▶ [MTU 1400] ──▶ Receiver
  │                                        │
  │ 1500 bytes, DF=1                       │
  ├────────────────────────────────────────▶│
  │                                        │ Drop + ICMP (MTU=1400)
  │◀────────────────────────────────────────┤
  │                                        │
  │ 1400 bytes, DF=1                       │
  ├────────────────────────────────────────▶│
  │                                        │ Success
```

> **Problem**: ICMP blocking breaks PMTUD ("black hole").
> **Fix**: TCP MSS clamping, PLPMTUD (RFC 8899).

## Reassembly at Destination

**Algorithm** (per RFC 791):

```python
def reassemble(fragments, buffer_timeout=60):
    """Reassemble fragments by ID + src + dst + protocol"""
    key = (frag.id, frag.src, frag.dst, frag.protocol)
    bucket = reassembly_buffer[key]
    
    bucket.add(frag)
    
    if bucket.is_complete():
        packet = bucket.assemble()
        del reassembly_buffer[key]
        return packet
    
    if bucket.timeout():
        send_icmp_time_exceeded(bucket.first_frag, "Reassembly Timeout")
        del reassembly_buffer[key]
    return None
```

### Reassembly Buffer Entry

| Component | Purpose |
|-----------|---------|
| **Hole list** | Tracks missing offset ranges |
| **Timer** | 60–120 seconds (configurable) |
| **Max fragments** | Limit per packet (DoS prevention) |

## Fragmentation Attacks & Defenses

| Attack | Mechanism | Defense |
|--------|-----------|---------|
| **Overlapping fragments** | Offset overlaps, different data | Strict reassembly (drop overlaps) |
| **Tiny fragments** | Force TCP header into 2nd fragment | Minimum fragment size (e.g., 8 bytes) |
| **Fragment bomb** | Many incomplete fragments | Per-host buffer limits, timeouts |
| **Teardrop** | Offset manipulation crashes OS | Patch OS, validate offsets |

## IPv6: No Router Fragmentation

IPv6 **eliminates router fragmentation**:
- **Minimum MTU = 1280 bytes** (guaranteed)
- **DF bit effectively always set**
- Only **source fragments** (using Fragment Extension Header)
- Routers drop oversized packets + send ICMPv6 Packet Too Big

```
IPv4: Router fragments → Destination reassembles
IPv6: Sender fragments → Destination reassembles
```

## MTU Values by Link Type

| Link Layer | MTU (bytes) |
|------------|-------------|
| Ethernet (standard) | 1500 |
| Ethernet (jumbo) | 9000 |
| Wi-Fi (802.11) | 2304 |
| PPPoE | 1492 |
| IPv6 minimum | 1280 |
| Loopback | 65536 |

## TCP MSS (Maximum Segment Size)

```
MSS = MTU - IP header (20) - TCP header (20)
    = 1500 - 40 = 1460 (typical Ethernet)
```

Set in SYN packet. Prevents IP fragmentation for TCP.

## Related Topics

- [IPv4 Header](03-ipv4-header-structure/README.md) — Fragmentation fields
- [IP Forwarding](05-ip-forwarding-longest-prefix-match/README.md) — Slow path for fragmentation
- [ICMPv4](07-icmpv4/README.md) — ICMP Fragmentation Needed, Time Exceeded
- [IPv6 Header](10-ipv6-header-extension-headers/README.md) — Fragment Extension Header
- [Module 13: Troubleshooting](../13-network-management-and-troubleshooting/README.md) — PMTUD black holes, fragment analysis

---

**Previous:** [IP Forwarding & LPM](05-ip-forwarding-longest-prefix-match/README.md) | **Next:** [ICMPv4](07-icmpv4/README.md)