[Home](../../README.md) > [Module 05](../README.md) > Multicast

# IP Multicast

**Multicast** delivers packets from **one source to multiple receivers** (one-to-many) using group addresses. Receivers **join groups** dynamically.

---

## Multicast Addressing

### IPv4: 224.0.0.0/4 (Class D)

| Range | Scope | Use |
|-------|-------|-----|
| 224.0.0.0/24 | Link-Local | Routing protocols, local apps |
| 224.0.1.0/24 | Internetwork | NTP, etc. (globally scoped) |
| 224.0.2.0–224.0.255.255 | AD-HOC | — |
| 232.0.0.0/8 | **SSM** (Source-Specific) | Modern apps (IPTV, etc.) |
| 233.0.0.0/8 | GLOP | AS-based (RFC 3180) |
| 239.0.0.0/8 | **Admin Scoped** | Private multicast domains |

**Well-known IPv4 groups:**
| Address | Protocol |
|---------|----------|
| 224.0.0.1 | All hosts |
| 224.0.0.2 | All routers |
| 224.0.0.5 | OSPF AllSPF |
| 224.0.0.6 | OSPF DR |
| 224.0.0.9 | RIPv2 |
| 224.0.0.13 | PIM |
| 224.0.0.18 | VRRP |
| 224.0.0.22 | IGMPv3 |
| 224.0.0.254 | MLDv2 (IPv6) |

### IPv6: ff00::/8

```
ff00::/8
│
├─ ff01::/16  Interface-Local
├─ ff02::/16  Link-Local
├─ ff03::/16  Subnet-Local
├─ ff04::/16  Admin-Local
├─ ff05::/16  Site-Local
├─ ff08::/16  Organization-Local
└─ ff0e::/16  Global
```

**Well-known IPv6 groups:**
| Address | Scope | Purpose |
|---------|-------|---------|
| ff02::1 | Link | All nodes |
| ff02::2 | Link | All routers |
| ff02::5 | Link | OSPFv3 AllSPF |
| ff02::6 | Link | OSPFv3 DR |
| ff02::9 | Link | RIPng |
| ff02::d | Link | PIM |
| ff02::1:ffxx:xxxx | Link | Solicited-node (NDP) |
| ff02::fb | Link | mDNS |
| ff05::1:3 | Site | All DHCP servers |

---

## Service Models

| Model | Notation | Description |
|-------|----------|-------------|
| **ASM** (Any-Source Multicast) | (*, G) | Any sender to group G; RP tree |
| **SSM** (Source-Specific Multicast) | (S, G) | Specific sender S to group G; shortest-path tree |
| **BIDIR** (Bidirectional) | (*, G) | Shared tree, no RP encapsulation |

**SSM Range:**
- IPv4: 232.0.0.0/8
- IPv6: ff3x::/32 (where x = scope)

---

## IGMP / MLD (Group Membership)

### IGMPv3 (IPv4) — RFC 3376

**Host → Router**: "I want to receive (S, G)"

| Message | Purpose |
|---------|---------|
| **Membership Query** | Router asks "who's listening?" |
| **Membership Report** | Host reports desired (S, G) |
| **Leave Group** | Host stops listening |

**Query Types:**
- **General Query**: "Any listeners?" → dst 224.0.0.1
- **Group-Specific Query**: "Listeners for G?" → dst G
- **Group-and-Source-Specific**: "Listeners for (S, G)?"

**Report Modes:**
- **INCLUDE**: "I want traffic from these sources"
- **EXCLUDE**: "I want traffic from all EXCEPT these"

### MLDv2 (IPv6) — RFC 3810/4604

Same as IGMPv3, uses ICMPv6 Types 130, 131, 143.

---

## Multicast Routing

### PIM (Protocol Independent Multicast) — RFC 7761

**Uses unicast routing table** (protocol independent).

#### PIM-SM (Sparse Mode) — Most Common

**Rendezvous Point (RP)** — Root of shared tree (*, G).

```
Source S                    RP                    Receivers
   │                         │                       │
   ├─ Register ─────────────▶│                       │
   │   (unicast, encapsulated)                       │
   │                         │                       │
   │◀─ Register-Stop ────────┤                       │
   │                         │                       │
   │       (S,G) SPT ────────┼──────────────────────▶│
   │                         │                       │
   │       (*,G) RPT ────────┼──────────────────────▶│
   │                         │                       │
```

**Steps:**
1. **Receiver joins** → (*, G) Join toward RP (RPT - Shared Tree)
2. **Source starts** → DR encapsulates in Register → RP
3. **RP joins SPT** → (S, G) Join toward Source
4. **Traffic flows** down SPT to RP, then RPT to receivers
5. **Last-hop switches** → (S, G) Join toward Source (SPT switchover)
6. **RP sends Register-Stop**

#### PIM-SSM (Source-Specific)

**No RP**. Receivers join (S, G) directly → **SPT only**.

```
Source S ──────────────────────────────▶ Receivers
   │      (S,G) Join upstream (SPT)
   ▼
```

**Simpler, no RP failure, no Register encapsulation.**

#### PIM-BIDIR (Bidirectional) — RFC 5015

**Shared tree only**, no SPT switchover. Traffic goes **up and down** same tree.

```
Receivers ◀─── (*,G) RPT ───▶ RP ◀─── (*,G) RPT ───▶ Source
                    │                       │
                    └────── Single Tree ────┘
```

**Use case**: Many-to-many (conferencing, financial data).

### MSDP (Multicast Source Discovery Protocol) — RFC 3618

**Connects RPs across domains** (inter-domain multicast).

```
Domain A (RP1) ◀─── MSDP (SA messages) ───▶ Domain B (RP2)
```

- **SA (Source Active)** messages advertise active sources
- **Mesh groups** for RP peering
- **Anycast RP** for redundancy

---

## Multicast Forwarding State

| Notation | Meaning |
|----------|---------|
| **(*, G)** | Shared tree (RPT) — any source to G |
| **(S, G)** | Source tree (SPT) — specific source S to G |

**RPF (Reverse Path Forwarding) Check:**
```
Packet arrives on interface I from source S
If unicast route to S uses interface I → FORWARD
Else → DROP (prevent loops)
```

---

## Multicast in Data Centers / Cloud

| Technology | Approach |
|------------|----------|
| **PIM-SM/SSM** | Traditional L3 multicast |
| **BIER** (Bit Index Explicit Replication) | RFC 8279 — No per-flow state, uses bitstring in header |
| **P2MP MPLS** | RSVP-TE / mLDP for MPLS multicast |
| **EVPN BUM** | BGP EVPN Type 3/4 routes for BUM (Broadcast, Unknown-unicast, Multicast) |
| **VXLAN/GENEVE** | L2 multicast via L3 underlay (head-end replication or PIM) |

---

## Practical Considerations

| Issue | Mitigation |
|-------|------------|
| **IGMP Snooping** | Switch learns ports per group, forwards only to interested |
| **Multicast VLAN Registration (MVR)** | Single VLAN for multicast across access ports |
| **TTL Scoping** | TTL threshold per interface (e.g., TTL=1 link-local only) |
| **Admin Scoping** | 239.0.0.0/8 boundaries, TTL threshold |
| **QoS** | Mark multicast (DSCP), prioritize |
| **Security** | RP filtering, Source filtering, PIM authentication |

---

## Related Topics

- [IPv4 Addressing](02-ipv4-addressing/README.md) — Class D addresses
- [IPv6 Addressing](09-ipv6-addressing/README.md) — ff00::/8 structure
- [Module 06: Routing](../06-routing-protocols/README.md) — PIM, MSDP, BGP MVPN
- [Module 14: Cloud](../14-virtualization-and-cloud-networking/README.md) — EVPN BUM, VXLAN multicast
- [Module 16: Advanced](../16-advanced-topics/README.md) — BIER, P2MP, multicast VPN
- [Module 13: Troubleshooting](../13-network-management-and-troubleshooting/README.md) — `igmp`, `mld`, `pim`, `mrinfo`, `mtrace`

---

**Previous:** [IPsec](15-ipsec/README.md) | **Next:** [Anycast & Load Balancing](17-anycast-load-balancing/README.md)