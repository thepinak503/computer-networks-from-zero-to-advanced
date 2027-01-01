[Home](../../README.md) > [Module 05](../README.md) > IPv6 Addressing

# IPv6 Addressing

IPv6 uses **128-bit addresses** (vs IPv4's 32-bit), providing 3.4×10³⁸ addresses. Written as **8 groups of 4 hex digits** separated by colons.

## Address Format

```
Full:     2001:0db8:0000:0000:0000:ff00:0042:8329
Compressed: 2001:db8::ff00:42:8329
```

### Compression Rules

1. **Leading zeros** in each hextet omitted: `0db8` → `db8`
2. **One ::** replaces longest run of all-zero hextets:
   - `2001:0db8:0000:0000:0000:ff00:0042:8329` → `2001:db8::ff00:42:8329`
   - Only **one ::** allowed per address

### Structure

```
128 bits
┌──────────────────────────────────────────────────────────────────┐
│                    Global Routing Prefix (48 bits)               │
│  ┌──────────────────┬──────────────────┐                         │
│  │  ISP Prefix      │  Site Prefix     │   Subnet ID (16 bits)   │
│  │  (typically /32) │  (typically /48) │                         │
│  └──────────────────┴──────────────────┘                         │
└──────────────────────────────────────────────────────────────────┘
Interface Identifier (64 bits) — Typically EUI-64 or random
```

## Address Types

| Type | Prefix | Binary Prefix | Scope | Purpose |
|------|--------|---------------|-------|---------|
| **Unicast** | | | | One-to-one |
| Global Unicast | `2000::/3` | `001` | Global | Public Internet |
| Unique Local (ULA) | `fc00::/7` | `1111 110` | Site | Private (RFC 4193) |
| Link-Local | `fe80::/10` | `1111 1110 10` | Link | Auto-config, NDP |
| Loopback | `::1/128` | `0...01` | Host | Localhost |
| Unspecified | `::/128` | `0...0` | — | Source before assigned |
| IPv4-mapped | `::ffff:0:0/96` | — | — | Dual-stack sockets |
| **Multicast** | `ff00::/8` | `1111 1111` | Variable | One-to-many |
| **Anycast** | From unicast | — | Global | One-to-nearest |

## Global Unicast Address (GUA)

```
2001:0db8:85a3:0000:0000:8a2e:0370:7334
│    │    │    │
│    │    │    └── Subnet ID (16 bits) — 65,536 subnets per site
│    │    │
│    │    └─────── Site prefix (typically /48 from RIR)
│    │
│    └──────────── ISP prefix (typically /32 from RIR)
│
└──────────────── Registry (2000::/3)
```

**Typical allocation:**
- **RIR → ISP**: /32
- **ISP → Customer**: /48 (enterprise), /56 (small business), /64 (residential)
- **Customer subnet**: /64 (always!)

> **Rule**: Every IPv6 subnet is **/64**. No exceptions for ptp links (unlike IPv4 /31).

## Unique Local Addresses (ULA) — RFC 4193

**IPv6 equivalent of RFC 1918 private addresses.**

```
fc00::/7 = fc00::/8 + fd00::/8
┌────────────────────────────────────────┐
│ fd  │  Global ID (40 bits, random)     │  Subnet (16) │ Interface ID (64) │
│     │  (pseudo-random, not registered) │              │                   │
└────────────────────────────────────────┘
```

**Format**: `fdxx:xxxx:xxxx::/48` (where `xx:xxxx:xxxx` is random Global ID)

- **Not routable on Internet**
- **Globally unique** (with high probability) — no collisions when merging networks
- Use for internal-only networks

## Link-Local Addresses (LLA) — fe80::/10

**Mandatory on every IPv6 interface.** Auto-generated.

```
fe80::/10 (fe80::/64 in practice)
┌────────────────────────────────────────┐
│ fe80::  (54 zeros)  │  Interface ID    │
│  (10 bits + 54 zeros)│   (64 bits)      │
└────────────────────────────────────────┘
```

**Interface ID generation:**
- **EUI-64** (from MAC): `ff:fe` inserted, U/L bit flipped
- **Stable Privacy** (RFC 7217): Hash(prefix + MAC + secret) — default on Windows/macOS/Linux
- **Temporary/Random** (RFC 4941): Rotating for privacy

```
MAC: aa:bb:cc:dd:ee:ff
EUI-64: a8:bb:cc:ff:fe:dd:ee:ff  (U/L bit flipped: aa → a8)
LLA: fe80::a8bb:ccff:fedd:eeff
```

## Interface Identifier (IID) — 64 bits

| Method | Description | Use Case |
|--------|-------------|----------|
| **EUI-64** | MAC-based, `ff:fe` inserted | Legacy, IoT |
| **Stable Privacy** (RFC 7217) | Hash-based, stable per network | Default on modern OS |
| **Temporary** (RFC 4941) | Random, rotates | Privacy (outbound) |
| **Manual** | Admin assigned | Servers, DNS |
| **DHCPv6** | Assigned by server | Managed networks |

## Special Addresses

| Address | Purpose |
|---------|---------|
| `::1` | Loopback (like 127.0.0.1) |
| `::` | Unspecified (source before DAD) |
| `::ffff:192.0.2.1` | IPv4-mapped (dual-stack sockets) |
| `2001:db8::/32` | Documentation (RFC 3849) |
| `ff02::1` | All-nodes multicast (link-local) |
| `ff02::2` | All-routers multicast (link-local) |

## Multicast Address Structure

```
ff00::/8
┌──┬──┬──────────────────┬──────────────────────────────────┐
│ff│flgs│  scope (4 bits)  │     Group ID (112 bits)          │
└──┴──┴──────────────────┴──────────────────────────────────┘
```

| Scope | Value | Meaning |
|-------|-------|---------|
| Interface-Local | 1 | Single interface |
| Link-Local | 2 | Same link (fe80:: equivalent) |
| Admin-Local | 4 | Admin boundary |
| Site-Local | 5 | Site (deprecated, use ULA) |
| Organization | 8 | Org boundary |
| Global | E (14) | Internet |

**Well-known groups:**
- `ff02::1` — All nodes
- `ff02::2` — All routers
- `ff02::1:ffxx:xxxx` — Solicited-node (NDP)

## Anycast

**One-to-nearest**: Same address on multiple nodes, routing delivers to closest.

- Assigned from **unicast space** (no dedicated prefix)
- Used for: DNS root servers, 6to4 relays, CDN PoPs
- Router treats as normal unicast

## Subnetting IPv6

```
Site: 2001:db8:1234::/48
       │
       ├─ Subnet 1: 2001:db8:1234:0001::/64
       ├─ Subnet 2: 2001:db8:1234:0002::/64
       │
       └─ Subnet 65535: 2001:db8:1234:ffff::/64
```

- **Always /64 per subnet** (required for SLAAC, NDP)
- 16 bits subnet ID = 65,536 subnets per /48
- No VLSM needed — fixed boundary

## Address Planning Best Practices

| Principle | Recommendation |
|-----------|----------------|
| **Hierarchical** | Align with topology (building/floor/VLAN) |
| **Sparse allocation** | Leave gaps for growth |
| **Use nibble boundaries** | Subnet on hex digit boundaries (/52, /56, /60, /64) |
| **Document** | Maintain IPAM (NetBox, IPPlan, phpIPAM) |
| **ULA for internal** | `fd00::/8` with random Global ID |

## Related Topics

- [IPv4 Addressing](02-ipv4-addressing/README.md) — Contrast 32 vs 128 bit
- [IPv6 Header](10-ipv6-header-extension-headers/README.md) — Address fields in header
- [ICMPv6 & NDP](11-icmpv6-ndp/README.md) — SLAAC, DAD, NDP use addresses
- [DHCPv6](12-dhcpv4-dhcpv6/README.md) — Stateful address assignment
- [IPv6 Transition](14-ipv6-transition-mechanisms/README.md) — IPv4-mapped, 6to4, NAT64
- [Module 14: Cloud](../14-virtualization-and-cloud-networking/README.md) — VPC IPv6, /56 allocations

---

**Previous:** [ARP & RARP](08-arp-rarp/README.md) | **Next:** [IPv6 Header & Extension Headers](10-ipv6-header-extension-headers/README.md)