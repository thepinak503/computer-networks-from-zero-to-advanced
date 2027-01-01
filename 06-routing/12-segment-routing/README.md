# 06.12 Segment Routing (SR-MPLS, SRv6)

> **Module**: [06 Routing](../README.md) | **Topic**: 12 of 14 | **Estimated Time**: 60-90 min

---

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Explain Segment Routing architecture: SIDs, label stacks, SID types
- [ ] Compare SR-MPLS vs SRv6
- [ ] Understand SR-TE, TI-LFA, and EVPN integration
- [ ] Configure basic SR-MPLS and SRv6
- [ ] Explain SRH (Segment Routing Header) in SRv6

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [11 BGP in Practice](../11-bgp-in-practice/README.md) | [Module 06: Routing](../README.md) | [13 Routing Security](../13-routing-security/README.md) |

**Breadcrumb**: [Home](../../README.md) > [Module 06](../README.md) > **06.12 Segment Routing**

---

## 📖 Related Topics

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Link State Protocols](../04-link-state-protocols/README.md) | 06.4 | IS-IS/OSPF extensions for SR |
| [Traffic Engineering](../10-traffic-engineering/README.md) | 06.10 | SR-TE, FlexAlgo |
| [Convergence & FRR](../09-convergence-fast-reroute/README.md) | 06.9 | TI-LFA deep dive |
| [Cloud Networking](../../14-virtualization-and-cloud-networking/02-vxlan-evpn/README.md) | 14.2 | SRv6 + EVPN |
| [Advanced Networking](../../16-advanced-networking/02-segment-routing/README.md) | 16.2 | SR-MPLS/SRv6 advanced, uSID, compression |

---

## 🔑 Key Concepts

### What is Segment Routing?

> **Source routing with segments** — Ingress node pushes ordered list of SIDs (Segment Identifiers); transit nodes execute instructions

```mermaid
graph LR
    ING[Ingress] -->|Push [SID1, SID2, SID3]| TR1[Transit 1]
    TR1 -->|Pop SID1, Swap SID2| TR2[Transit 2]
    TR2 -->|Pop SID2, Swap SID3| TR3[Transit 3]
    TR3 -->|Pop SID3| EGR[Egress]
    
    style ING fill:#e3f2fd
    style EGR fill:#e8f5e9
```

### Core Principle: **Stateless Core**

| Traditional MPLS (RSVP/LDP) | Segment Routing |
|----------------------------|-----------------|
| Core maintains per-LSP state | **No per-flow state in core** |
| Signaling (RSVP) / Label dist (LDP) | **IGP distributes SIDs** |
| LSP = Tunnel | **SID List = Explicit Path** |
| FRR = Backup LSP | **TI-LFA = Local repair** |

---

## 🏷️ Segment Identifiers (SIDs)

### SID Types (SR-MPLS)

| SID Type | Value Range | Purpose | Example |
|----------|-------------|---------|---------|
| **Node-SID (Prefix-SID)** | 16000–23999 (SRGB) | Identify node (loopback) | 16001 = Node A |
| **Adj-SID** | 24000– (dynamic) | Identify specific link | 24001 = A→B link |
| **Prefix-SID (Anycast)** | 16000–23999 | Anycast address (multiple nodes) | 16100 = Anycast GW |
| **Binding SID** | 24000– | Represent policy/LSP | 24005 = SR Policy |

### SRGB (Segment Routing Global Block)

```
Default SRGB: 16000–23999 (8000 labels)
Configurable per-node (must be consistent for Node-SID)
```

```cisco
router isis CORE
 segment-routing global-block 16000 23999
!
interface Loopback0
 isis prefix-sid index 1   ! Node-SID = 16000 + 1 = 16001
```

---

## 🔵 SR-MPLS (SR over MPLS Data Plane)

### Packet Format

```
+----------+----------+----------+----------+
|  L2 Hdr  |  Label 1 |  Label 2 |  Label 3 |  ... | Payload
|          | (SID 1)  | (SID 2)  | (SID 3)  |      |
+----------+----------+----------+----------+
           ↑ Bottom of Stack (S=1) on last label
```

### SR-MPLS Configuration (Cisco IOS-XE)

```cisco
! Global SR
segment-routing mpls
 connected-prefix-sid-map
  address-family ipv4
   1.1.1.1/32 index 1 range 1
!
! IS-IS SR
router isis CORE
 net 49.0001.0000.0000.0001.00
 metric-style wide
 segment-routing mpls
 segment-routing prefix-sid-map advertise-local
!
! Verify
show mpls forwarding-table
show isis segment-routing prefix-sid
show isis segment-routing adj-sid
```

### SR-MPLS Label Operations

| Operation | Action | When |
|-----------|--------|------|
| **Push** | Add label(s) to top | Ingress, or PHP not used |
| **Pop** | Remove top label | Penultimate Hop Popping (PHP), or SID done |
| **Swap** | Replace top label | Transit node, next SID different |
| **Swap+Push** | Replace + add | Traffic engineering, binding SID |

---

## 🟣 SRv6 (Segment Routing over IPv6 Data Plane)

### SRv6 SID Structure (RFC 8986)

```
128 bits:  | Locator (64 bits) | Function (16 bits) | Args (16 bits) | Pad |
           |    Block (48b)    |   Node (16b)       |   Func  | Arg  |
           
Example: 2001:db8:1::/48 = Locator Block
         2001:db8:1:100::/64 = Node-SID (Func=End)
         2001:db8:1:100:1::/80 = Adj-SID (Func=End.X)
```

### SRv6 SID Behaviors (Common Functions)

| Function | Code | Description |
|----------|------|-------------|
| **End** | 0x00 | Decapsulate, forward via IP lookup |
| **End.X** | 0x01 | Decapsulate, forward to specific L3 adjacency |
| **End.T** | 0x02 | Decapsulate, forward to specific L2 adjacency |
| **End.DX2** | 0x04 | Decapsulate, cross-connect to L2 interface |
| **End.DT4/6/46** | 0x05-0x07 | Decapsulate, specific IPv4/6 table lookup |
| **End.B6.Encaps** | 0x28 | Bound End, encapsulate in new SRv6 policy |
| **End.B6.Encaps.Red** | 0x29 | Bound End, encaps with reduced SID list |
| **End.DT46** | 0x07 | Decapsulate, IPv4/IPv6 table lookup |

### SRH (Segment Routing Header) — RFC 8754

```
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
| Next Header   |  Hdr Ext Len  | Routing Type  | Segments Left |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
| Last Entry    |    Flags      |    Tag        |  Reserved     |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
| Segment List [0] (128 bits)                                     |
| ...                                                             |
| Segment List [Last Entry] (128 bits)                            |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

- **Segments Left**: Index of current segment (decremented at each hop)
- **Segment List[0]**: First SID (active), **Segment List[Last]**: Last SID

### SRv6 Configuration (Cisco IOS-XE)

```cisco
! Global SRv6
segment-routing srv6
 locators
  locator LOC1
   prefix 2001:db8:1::/48
   behavior end
!
! IS-IS SRv6
router isis CORE
 net 49.0001.0000.0000.0001.00
 segment-routing srv6
  locator LOC1
!
! Interface SID
interface GigabitEthernet0/1
 ipv6 address 2001:db8:1:100::1/64
 isis srv6 locator LOC1
 isis srv6 adj-sid end-x
!
! Verify
show segment-routing srv6 locator
show segment-routing srv6 sid
show ipv6 route
```

---

## 🔄 SR + EVPN Integration

### EVPN over SR (RFC 9252)

```mermaid
graph TB
    subgraph DC1[Data Center 1]
        PE1[PE1] -->|SR-TE Policy| PE2[PE2]
    end
    
    subgraph Core[SR Core]
        PE1 -.->|SID List| P1[P1]
        P1 -.->|SID List| P2[P2]
        P2 -.->|SID List| PE2
    end
    
    subgraph DC2[Data Center 2]
        PE2 -->|VXLAN| LEAF2[Leaf 2]
    end
    
    PE1 -->|BGP EVPN| PE2
    Note1[EVPN Routes carry SRv6 SID / SR-MPLS Label] -.-> PE1
    Note2[Tunnel = SR Policy (color)] -.-> PE1
```

### EVPN Route Types with SR

| Route Type | Payload | SR Encapsulation |
|------------|---------|------------------|
| **Type 2 (MAC/IP)** | Host route | SRv6 SID (End.DT46) or SR-MPLS Label |
| **Type 5 (IP Prefix)** | Subnet | SR Policy (color) |
| **Type 1 (EAD)** | ESI | SR Policy for multi-homing |

---

## 📋 SR-MPLS vs SRv6 Comparison

| Aspect | SR-MPLS | SRv6 |
|--------|---------|------|
| **Data Plane** | MPLS labels | IPv6 + SRH |
| **SID Size** | 20 bits (label) | 128 bits (IPv6) |
| **Header Overhead** | 4 bytes/label | 8 bytes base + 16 bytes/SID |
| **Hardware Support** | Universal (all MPLS) | Growing (newer ASICs) |
| **IPv4 Support** | Native (label swap) | End.DT4 (encaps) |
| **Encryption** | MACsec / IPsec | IPsec (native IPv6) |
| **Network Programming** | Limited (binding SID) | **Rich (µSID, G-SID, args)** |
| **Migration** | Easy (MPLS exists) | Requires IPv6, SRH support |

---

## 📋 Summary Checklist

- [ ] SR = Source routing with SID lists; stateless core
- [ ] SR-MPLS: MPLS labels as SIDs (Node-SID, Adj-SID, Binding SID)
- [ ] SRv6: 128-bit SIDs in IPv6 + SRH; rich function codes
- [ ] SRGB: 16000-23999 default; Node-SID = SRGB + index
- [ ] SR-TE: Controller computes SID list, headend pushes stack
- [ ] TI-LFA: SR-based FRR, 100% coverage, microloop prevention
- [ ] EVPN + SR: Type 2/5 routes carry SR encapsulation; DCI use case
- [ ] Migration: SR-MPLS easier (MPLS deployed); SRv6 for IPv6-native, programmability

---

## 🧪 Quick Self-Test

<details>
<summary><b>Q1: What is the difference between Node-SID and Adj-SID?</b></summary>
Node-SID identifies a node (loopback), globally unique within SRGB. Adj-SID identifies a specific link/adjacency, local to node.
</details>

<details>
<summary><b>Q2: What is the SRH in SRv6 and what does 'Segments Left' mean?</b></summary>
Segment Routing Header carries SID list. Segments Left = index of current segment to process (decremented at each hop).
</details>

<details>
<summary><b>Q3: How does TI-LFA achieve 100% coverage?</b></summary>
Uses SR segment list to enforce explicit backup path (not just neighbor-based like LFA).
</details>

<details>
<summary><b>Q4: What is a Binding SID?</b></summary>
SID that represents an SR Policy (or LSP) — allows hierarchical stitching of policies.
</details>

<details>
<summary><b>Q5: Can SR-MPLS and SRv6 interwork?</b></summary>
Yes — SRv6 End.B6.Encaps can encapsulate SR-MPLS, or Mapping Server translates between domains.
</details>

---

## 📚 Further Reading

- **RFC 8402** — Segment Routing Architecture
- **RFC 8660** — Segment Routing with MPLS
- **RFC 8986** — SRv6 Network Programming
- **RFC 8754** — SRH (Segment Routing Header)
- **RFC 9252** — EVPN over SR
- **RFC 8667** — IS-IS Extensions for SR
- **RFC 8666** — OSPF Extensions for SR
- Cisco: *Segment Routing Configuration Guide*
- [Module 06.10: Traffic Engineering](../10-traffic-engineering/README.md)
- [Module 14.2: VXLAN & EVPN](../../14-virtualization-and-cloud-networking/02-vxlan-evpn/README.md)
- [Module 16.2: Advanced Segment Routing](../../16-advanced-networking/02-segment-routing/README.md)

---

<div align="center">

**[⬆ Top](#0612-segment-routing-sr-mpls-srv6)** | **[⬅ Prev: BGP in Practice](../11-bgp-in-practice/README.md)** | **[📖 Module Index](../README.md)** | **[➡ Next: Routing Security →](../13-routing-security/README.md)**

</div>