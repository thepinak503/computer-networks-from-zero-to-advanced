[Home](../../README.md) > [Module 05](../README.md) > IP Forwarding & Longest Prefix Match

# IP Forwarding & Longest Prefix Match (LPM)

**Forwarding** is the process of moving a packet from an input interface to the correct output interface based on the destination IP address.

## Forwarding vs Routing

| Aspect | Forwarding (Data Plane) | Routing (Control Plane) |
|--------|------------------------|------------------------|
| **Function** | Move packets | Build forwarding table |
| **Timescale** | Per-packet (nanoseconds) | Seconds to minutes |
| **Mechanism** | Table lookup | Protocols (OSPF, BGP, IS-IS) |
| **Hardware** | ASIC / NPU / TCAM | CPU |

## Forwarding Table (FIB)

Derived from the **Routing Information Base (RIB)**. Optimized for fast lookup.

```
RIB (Control Plane)          FIB (Data Plane)
┌─────────────────────┐      ┌─────────────────────┐
│ 10.0.0.0/8   → A    │      │ 10.0.0.0/8   → A    │
│ 10.1.0.0/16  → B    │ ──▶  │ 10.1.0.0/16  → B    │
│ 10.1.2.0/24  → C    │      │ 10.1.2.0/24  → C    │
│ 192.168.1.0/24 → D  │      │ 192.168.1.0/24 → D  │
│ 0.0.0.0/0    → E    │      │ 0.0.0.0/0    → E    │
└─────────────────────┘      └─────────────────────┘
```

## Longest Prefix Match (LPM)

**Rule**: Among all matching prefixes, choose the **most specific** (longest prefix length).

### Example

```
Packet to: 10.1.2.50

FIB Entries:
1. 10.0.0.0/8      → Interface A
2. 10.1.0.0/16     → Interface B
3. 10.1.2.0/24     → Interface C  ← LONGEST MATCH (24 bits)
4. 0.0.0.0/0       → Interface E  (default)

Result: Forward to Interface C
```

### Binary View

```
Destination:  00001010.00000001.00000010.00110010  (10.1.2.50)

Prefixes:
10.0.0.0/8     = 00001010.********.********.********
10.1.0.0/16    = 00001010.00000001.********.********
10.1.2.0/24    = 00001010.00000001.00000010.********  ← Most specific
0.0.0.0/0      = ****************.********.********
```

## LPM Data Structures

### 1. Trie (Prefix Tree)

```
                    [Root]
                       │
           ┌───────────┴───────────┐
           0                       1
           │                       │
         [10]                    [192]
           │                       │
        [10.1]                   [192.168]
           │                       │
      [10.1.2]                  [192.168.1]
        /24                       /24
```

- Each bit = branch
- Terminal nodes = prefixes
- Lookup = traverse bits (32 steps max for IPv4)

### 2. Compressed Trie / PATRICIA

Skip nodes with single child. More memory-efficient.

### 3. TCAM (Ternary Content-Addressable Memory)

- Hardware parallel lookup
- Stores (prefix, mask, action) tuples
- Single-cycle lookup regardless of table size
- Expensive, limited capacity (~1M entries)

### 4. Multibit Trie / Tree Bitmap

- Process multiple bits per step (e.g., 8-bit strides)
- Used in software routers (DPDK, VPP, Linux kernel)

### 5. Luleå / Compressed Forwarding Tables

- Compressed bitmap representation
- Used in Linux kernel FIB (since ~2000)

## Forwarding Algorithm (Per Packet)

```python
def forward(packet, fib):
    # 1. Validate header (checksum, TTL, version)
    if not validate(packet):
        send_icmp_error(packet, "Parameter Problem")
        return
    
    # 2. Decrement TTL
    packet.ttl -= 1
    if packet.ttl == 0:
        send_icmp_time_exceeded(packet)
        return
    
    # 3. Recompute header checksum
    packet.header_checksum = compute_checksum(packet.header)
    
    # 4. LPM lookup
    dest = packet.dst_ip
    best_match = None
    best_len = -1
    
    for prefix, nh in fib:
        if dest in prefix and prefix.prefixlen > best_len:
            best_match = nh
            best_len = prefix.prefixlen
    
    if best_match is None:
        send_icmp_dest_unreachable(packet, "Network Unreachable")
        return
    
    # 5. Resolve next-hop MAC (ARP/NDP)
    mac = arp_lookup(best_match.interface, best_match.next_hop)
    if mac is None:
        queue_for_arp(packet, best_match)
        send_arp_request(best_match.interface, best_match.next_hop)
        return
    
    # 6. Encapsulate & transmit
    frame = encapsulate(packet, mac)
    transmit(best_match.interface, frame)
```

## ECMP (Equal-Cost Multi-Path)

Multiple next-hops for same prefix:

```
10.0.0.0/8 → { Interface A (nh 10.1.1.1), Interface B (nh 10.2.2.2) }
```

**Hash-based distribution** (per-flow, not per-packet):
```
hash = hash(src_ip, dst_ip, src_port, dst_port, protocol)
index = hash % num_paths
```

Preserves packet order within a flow.

## Fast Path vs Slow Path

| Path | Handles | Implementation |
|------|---------|----------------|
| **Fast Path** | Normal forwarding (TTL>1, no options, no frag) | ASIC / NPU / DPDK |
| **Slow Path** | TTL=1, options, fragmentation, ICMP generation, TTL expired, MTU exceed | CPU |

## Related Topics

- [Subnetting](04-subnetting-supernetting/README.md) — Prefix structure
- [Module 06: Routing](../06-routing-protocols/README.md) — How RIB is built
- [Module 11: Network Devices](../11-network-devices-and-infrastructure/README.md) — Router architecture, TCAM
- [Fragmentation](06-fragmentation-reassembly/README.md) — Slow path handling
- [Module 14: Cloud](../14-virtualization-and-cloud-networking/README.md) — VPC route tables, ECMP

---

**Previous:** [Subnetting & Supernetting](04-subnetting-supernetting/README.md) | **Next:** [Fragmentation & Reassembly](06-fragmentation-reassembly/README.md)