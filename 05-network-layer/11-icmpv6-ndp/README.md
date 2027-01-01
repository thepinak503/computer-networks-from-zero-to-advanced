[Home](../../README.md) > [Module 05](../README.md) > ICMPv6 & NDP

# ICMPv6 & Neighbor Discovery Protocol (NDP)

ICMPv6 (Protocol 58) is **mandatory** for IPv6 operation. It subsumes IPv4's ICMP, ARP, IGMP, and Router Discovery. **NDP** (RFC 4861) is the core suite.

## ICMPv6 Message Structure

```
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|     Type      |     Code      |          Checksum             |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                         Message Body                          |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

**Checksum**: Covers ICMPv6 header + body + **pseudo-header** (src/dst IP, length, next header=58).

## ICMPv6 Message Types

### Error Messages (Types 0–127)

| Type | Code | Description | IPv4 Equivalent |
|------|------|-------------|-----------------|
| **1** | 0 | **Destination Unreachable** | ICMPv4 Type 3 |
|  | 1 | No route to destination | Net Unreachable |
|  | 2 | Communication administratively prohibited | Admin Prohibited |
|  | 3 | Beyond scope of source address | — |
|  | 4 | Address unreachable | Host Unreachable |
|  | 5 | Port unreachable | Port Unreachable |
|  | 6 | Source address failed ingress/egress policy | — |
|  | 7 | Reject route to destination | — |
| **2** | 0 | **Packet Too Big** | ICMPv4 Type 3 Code 4 |
|  | — | MTU field included | — |
| **3** | 0 | **Time Exceeded** — Hop limit exceeded | ICMPv4 Type 11 Code 0 |
|  | 1 | Fragment reassembly time exceeded | ICMPv4 Type 11 Code 1 |
| **4** | 0 | **Parameter Problem** — Erroneous header field | ICMPv4 Type 12 |
|  | 1 | Unrecognized Next Header type | — |
|  | 2 | Unrecognized IPv6 option | — |

### Informational Messages (Types 128–255)

| Type | Code | Description | IPv4 Equivalent |
|------|------|-------------|-----------------|
| **128** | 0 | **Echo Request** | ICMPv4 Type 8 |
| **129** | 0 | **Echo Reply** | ICMPv4 Type 0 |
| **130** | 0 | **Multicast Listener Query** (MLD) | IGMP Query |
| **131** | 0 | **Multicast Listener Report** (MLD) | IGMP Report |
| **132** | 0 | **Multicast Listener Done** (MLD) | IGMP Leave |
| **133** | 0 | **Router Solicitation (RS)** | — |
| **134** | 0 | **Router Advertisement (RA)** | ICMPv4 Type 9 |
| **135** | 0 | **Neighbor Solicitation (NS)** | ARP Request |
| **136** | 0 | **Neighbor Advertisement (NA)** | ARP Reply |
| **137** | 0 | **Redirect** | ICMPv4 Type 5 |
| **141** | 0 | **Inverse Neighbor Discovery Solicitation** | — |
| **142** | 0 | **Inverse Neighbor Discovery Advertisement** | — |
| **143** | 0 | **Multicast Listener Discovery v2 (MLDv2)** | IGMPv3 |

---

## Neighbor Discovery Protocol (NDP) — RFC 4861

NDP replaces **ARP + ICMP Router Discovery + ICMP Redirect**.

### Five NDP Functions

| Function | Messages | Purpose |
|----------|----------|---------|
| **Router Discovery** | RS, RA | Find routers, prefixes, parameters |
| **Prefix Discovery** | RA | Learn on-link prefixes |
| **Parameter Discovery** | RA | Hop limit, MTU, reachable time, etc. |
| **Address Autoconfiguration** | RA, NS/NA | SLAAC (stateless) |
| **Address Resolution** | NS, NA | IPv6 → Link-layer address (replaces ARP) |
| **Next-Hop Determination** | RA, Redirect | Find next-hop for destination |
| **Neighbor Unreachability Detection (NUD)** | NS/NA | Detect dead neighbors |
| **Duplicate Address Detection (DAD)** | NS/NA | Verify address uniqueness |
| **Redirect** | Redirect | Better next-hop |

---

## NDP Message Details

### Router Solicitation (RS) — Type 133

**Host → Routers (ff02::2)**: "Send RA now"

```
┌─────────────┬─────────┬────────────┬─────────────────────┐
│ Type=133    │ Code=0  │ Checksum   │ Reserved (32 bits)  │
├─────────────┴─────────┴────────────┴─────────────────────┤
│                    Options                                │
│  • Source Link-Layer Address (optional)                   │
└───────────────────────────────────────────────────────────┘
```

- Sent at startup, after link-up
- Source = `::` if no address yet (DAD), else link-local

### Router Advertisement (RA) — Type 134

**Router → All-nodes (ff02::1)**: Periodic (200–600s) + solicited

```
┌─────────────┬─────────┬────────────┬─────────────────────┐
│ Type=134    │ Code=0  │ Checksum   │ Cur Hop Limit (8)   │
├─────────────┴─────────┴────────────┼─────────────────────┤
│ M│O│       Reserved (6 bits)       │ Router Lifetime (16)│
├────────────────────────────────────┼─────────────────────┤
│         Reachable Time (32)        │                       │
├────────────────────────────────────┼─────────────────────┤
│         Retrans Timer (32)         │                       │
├────────────────────────────────────┴─────────────────────┤
│                    Options                                │
│  • Source Link-Layer Address                              │
│  • MTU                                                    │
│  • Prefix Information (one per on-link prefix)            │
│  • Route Information (RFC 4191)                           │
│  • RDNSS (DNS servers)                                    │
│  • DNSSL (DNS search list)                                │
└───────────────────────────────────────────────────────────┘
```

**Flags:**
- **M (Managed)**: Use DHCPv6 for addresses (stateful)
- **O (Other Config)**: Use DHCPv6 for other info (DNS, etc.)

**Prefix Information Option:**
```
┌────────────────────────────────────────────────────────────┐
│ Type=3 | Length=4 | Prefix Len | L│A│ Reserved1 │ Valid  │
│                            │   │   │ Lifetime    │        │
├────────────────────────────────────────────────────────────┤
│              Preferred Lifetime                           │
├────────────────────────────────────────────────────────────┤
│              Reserved2                                    │
├────────────────────────────────────────────────────────────┤
│              Prefix (128 bits)                            │
└────────────────────────────────────────────────────────────┘
```

| Flag | Meaning |
|------|---------|
| **L (On-link)** | Prefix is on-link (no router needed) |
| **A (Autonomous)** | Use for SLAAC (RFC 4862) |

### Neighbor Solicitation (NS) — Type 135

**Multicast (solicited-node)** or **Unicast** (NUD, DAD)

```
┌─────────────┬─────────┬────────────┬─────────────────────┐
│ Type=135    │ Code=0  │ Checksum   │ Reserved (32 bits)  │
├─────────────┴─────────┴────────────┴─────────────────────┤
│              Target Address (128 bits)                    │
├───────────────────────────────────────────────────────────┤
│                    Options                                │
│  • Source Link-Layer Address (if not DAD)                 │
└───────────────────────────────────────────────────────────┘
```

**Use cases:**
1. **Address Resolution** → Multicast to solicited-node (`ff02::1:ffxx:xxxx`)
2. **NUD** → Unicast to neighbor's known link-layer address
3. **DAD** → Source = `::`, no SLLA option, Target = tentative address

### Neighbor Advertisement (NA) — Type 136

**Response to NS** or **Unsolicited** (override)

```
┌─────────────┬─────────┬────────────┬─────────────────────┐
│ Type=136    │ Code=0  │ Checksum   │ R│S│O│ Reserved (29)│
├─────────────┴─────────┴────────────┴─────────────────────┤
│              Target Address (128 bits)                    │
├───────────────────────────────────────────────────────────┤
│                    Options                                │
│  • Target Link-Layer Address                              │
└───────────────────────────────────────────────────────────┘
```

**Flags:**
- **R (Router)**: Sender is a router
- **S (Solicited)**: Response to NS (vs unsolicited)
- **O (Override)**: Should override existing cache entry

### Redirect — Type 137

**Router → Host**: "Better next-hop is X"

```
┌─────────────┬─────────┬────────────┬─────────────────────┐
│ Type=137    │ Code=0  │ Checksum   │ Reserved (32 bits)  │
├─────────────┴─────────┴────────────┴─────────────────────┤
│              Target Address (128 bits)                    │
├───────────────────────────────────────────────────────────┤
│              Destination Address (128 bits)               │
├───────────────────────────────────────────────────────────┤
│                    Options                                │
│  • Target Link-Layer Address                              │
│  • Redirected Header (original packet)                    │
└───────────────────────────────────────────────────────────┘
```

---

## SLAAC (Stateless Address Autoconfiguration) — RFC 4862

```
Host boots / interface up
        │
        ▼
Generate Link-Local Address (fe80::/64)
        │
        ▼
DAD on Link-Local (NS with :: source)
        │
        ▼
Send RS (Router Solicitation)
        │
        ▼
Receive RA with Prefix Information (A=1)
        │
        ▼
For each prefix with A=1:
  Generate Global Address = Prefix + IID
  DAD on Global Address
  If unique → Assign to interface
```

**IID Generation** (RFC 7217 stable privacy):
```
IID = Hash(prefix + MAC + secret + counter) mod 2^64
```

---

## Duplicate Address Detection (DAD)

```
Tentative Address → NS (src=::, target=tentative, no SLLA)
        │
        ├── No NA received → Address unique ✓
        │
        └── NA received → DUPLICATE! Disable address
```

**DAD Transactions**: Typically 1 (configurable `dad_transmits`)

---

## Neighbor Unreachability Detection (NUD)

```
Neighbor Cache Entry States:
INCOMPLETE → REACHABLE → STALE → DELAY → PROBE → (REACHABLE | FAILED)
```

| State | Description |
|-------|-------------|
| **INCOMPLETE** | NS sent, awaiting NA |
| **REACHABLE** | Recently confirmed (positive confirmation) |
| **STALE** | Expired, no recent traffic |
| **DELAY** | First packet sent, waiting before probe |
| **PROBE** | Actively sending NS (unicast) |
| **FAILED** | No response after max probes |

**Reachability confirmation:**
- Upper-layer ACK (TCP ACK)
- Solicited NA response
- Unsolicited NA with O=1

---

## Solicited-Node Multicast Address

**Replaces ARP broadcast.** Only nodes with matching low-order 24 bits listen.

```
Target: 2001:db8::a8bb:ccff:fedd:eeff
Solicited-Node: ff02::1:ffdd:eeff
                └──────┬──────┘
                       └── Last 24 bits of target
```

**Efficiency**: ~1/16M of hosts receive each NS vs all-hosts broadcast.

---

## MLD (Multicast Listener Discovery) — RFC 3810/4604

**IPv6 equivalent of IGMP.** Uses ICMPv6 Types 130, 131, 132, 143.

| MLDv1 | MLDv2 (RFC 4604) |
|-------|------------------|
| Query (130) | Query (130) |
| Report (131) | Report (143) — supports source filtering |
| Done (132) | — |

---

## Security: SEND (SEcure Neighbor Discovery) — RFC 3971

**Cryptographic NDP** using CGA (Cryptographically Generated Addresses).

| Threat | SEND Mitigation |
|--------|-----------------|
| NS/NA spoofing | RSA signature on messages |
| Router impersonation | Router Authorization Certificate |
| Redirect attacks | Signed Redirect |
| DAD spoofing | CGA proves address ownership |

**Deployment**: Rare (complexity, PKI). Most networks use **RA Guard**, **ND Inspection** on switches.

---

## Related Topics

- [IPv6 Addressing](09-ipv6-addressing/README.md) — Link-local, SLAAC, IID
- [IPv6 Header](10-ipv6-header-extension-headers/README.md) — Next Header = 58
- [ICMPv4](07-icmpv4/README.md) — IPv4 equivalent functions
- [ARP](08-arp-rarp/README.md) — Replaced by NS/NA
- [DHCPv6](12-dhcpv4-dhcpv6/README.md) — Stateful alternative to SLAAC
- [Module 13: Troubleshooting](../13-network-management-and-troubleshooting/README.md) — `ping6`, `traceroute6`, `ndisc6`, `radvd`
- [Module 14: Cloud](../14-virtualization-and-cloud-networking/README.md) — VPC IPv6, RA configuration

---

**Previous:** [IPv6 Header & Extension Headers](10-ipv6-header-extension-headers/README.md) | **Next:** [DHCPv4 & DHCPv6](12-dhcpv4-dhcpv6/README.md)