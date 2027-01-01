# 06.6 Interior vs Exterior Gateway Protocols

> **Module**: [06 Routing](../README.md) | **Topic**: 06 of 14 | **Estimated Time**: 45-60 min

---

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Distinguish IGP (OSPF, IS-IS, RIP, EIGRP) vs EGP (BGP)
- [ ] Understand Autonomous Systems (AS) and AS numbers
- [ ] Explain Administrative Distance and route preference
- [ ] Describe when to use IGP vs EGP
- [ ] Configure basic IGP/EGP interaction

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [05 Path Vector (BGP)](../05-path-vector-bgp/README.md) | [Module 06: Routing](../README.md) | [07 Routing Metrics & Path Selection](../07-routing-metrics-path-selection/README.md) |

**Breadcrumb**: [Home](../../README.md) > [Module 06](../README.md) > **06.6 Interior vs Exterior Gateway Protocols**

---

## 📖 Related Topics

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Distance Vector Protocols](../03-distance-vector-protocols/README.md) | 06.3 | RIP, EIGRP as IGPs |
| [Link State Protocols](../04-link-state-protocols/README.md) | 06.4 | OSPF, IS-IS as IGPs |
| [Path Vector (BGP)](../05-path-vector-bgp/README.md) | 06.5 | BGP as EGP |
| [Modern Internet Architecture](../../15-modern-internet-architecture/02-autonomous-systems-peering/README.md) | 15.2 | AS relationships, peering |
| [Routing Security](../13-routing-security/README.md) | 06.13 | RPKI, BGPsec, MANRS |

---

## 🔑 Key Concepts

### Interior Gateway Protocol (IGP)

> **Routes WITHIN a single Autonomous System (AS)**

| Protocol | Type | Standard | Best For |
|----------|------|----------|----------|
| **OSPF** | Link State | RFC 2328 / 5340 | Enterprise, DC, SP (hierarchy) |
| **IS-IS** | Link State | ISO 10589 | Large SP, DC, SR/TE (TLV extensibility) |
| **RIPv2** | Distance Vector | RFC 2453 | Small networks, lab, legacy |
| **EIGRP** | Hybrid (DV+LS) | Cisco (RFC 7868) | Cisco shops, fast convergence |
| **Static** | Manual | — | Stub, edge, backup |

**IGP Characteristics:**
- **Scope**: Single administrative domain
- **Goal**: Fast convergence, optimal internal paths
- **Metric**: Technical (bandwidth, delay, cost, hops)
- **Trust**: High (all routers under same admin)
- **Hierarchy**: Areas (OSPF), Levels (IS-IS) for scale

### Exterior Gateway Protocol (EGP)

> **Routes BETWEEN Autonomous Systems**

| Protocol | Type | Status |
|----------|------|--------|
| **BGP-4** | Path Vector | **Only EGP in use today** |
| EGP (historic) | Distance Vector | Obsolete (RFC 904) |

**EGP Characteristics:**
- **Scope**: Inter-domain (AS-to-AS)
- **Goal**: Policy control, reachability, stability
- **Metric**: Policy attributes (LOCAL_PREF, MED, COMMUNITY)
- **Trust**: Low (peers may be competitors)
- **Hierarchy**: Flat (AS_PATH provides loop prevention)

---

## 🏷️ Autonomous Systems (AS)

### AS Number (ASN)

| Format | Range | Use |
|--------|-------|-----|
| **16-bit (2-byte)** | 1 – 65,535 | Legacy, mostly exhausted |
| **32-bit (4-byte)** | 65,536 – 4,294,967,295 | Current standard (RFC 6793) |

### ASN Allocation

| Range | Purpose |
|-------|---------|
| 0 | Reserved |
| 1 – 64,495 | Public (RIR allocated) |
| 64,496 – 65,534 | **Private** (RFC 6996) — internal use only |
| 65,535 | Reserved |
| 65,536 – 4,294,967,294 | Public 32-bit |
| 4,294,967,295 | Reserved |

### Private ASN Usage
- Used internally (e.g., customer MPLS VPN, lab)
- **Must be stripped** before advertising to Internet
- BGP `remove-private-as` command

---

## 🎯 Administrative Distance (AD) / Route Preference

> **Trustworthiness of route source** — Lower = more preferred

| Route Source | Cisco AD | Juniper Preference | Notes |
|--------------|----------|-------------------|-------|
| Connected | 0 | 0 | Directly attached |
| Static | 1 | 5 | Manual |
| EIGRP Summary | 5 | — | Auto-summary |
| External BGP | 20 | 170 | eBGP |
| Internal EIGRP | 90 | 100 | Internal routes |
| IGRP | 100 | — | Obsolete |
| **OSPF** | **110** | **10** | Internal |
| **IS-IS** | **115** | **15** | Level 1/2 |
| RIP | 120 | 100 | |
| EIGRP External | 170 | 150 | Redistributed |
| **Internal BGP** | **200** | **170** | iBGP |
| Unknown | 255 | 255 | Unusable |

> **Key Insight**: OSPF/IS-IS preferred over RIP; eBGP preferred over IGP; iBGP least preferred (relies on IGP for next-hop reachability)

### Why AD Matters

```mermaid
graph LR
    A[Multiple Protocols<br/>Learn Same Prefix] --> B{Compare AD}
    B -->|Lowest AD| C[Install in RIB]
    B -->|Higher AD| D[Backup / Not Installed]
    
    style C fill:#e8f5e9
    style D fill:#fff3e0
```

**Example**: Router learns `10.10.10.0/24` via:
- OSPF (AD 110) → **Installed**
- RIP (AD 120) → Backup
- Static (AD 1) → **Installed** (overrides OSPF!)

---

## 🔄 IGP + EGP Interaction

### Typical Enterprise / SP Design

```mermaid
graph TB
    subgraph AS65001[AS 65001 - Enterprise]
        CORE[Core: OSPF/IS-IS]
        EDGE1[Edge Router 1]
        EDGE2[Edge Router 2]
        LAN[LAN Switches]
    end
    
    subgraph AS65002[AS 65002 - ISP]
        ISP[ISP Core]
    end
    
    subgraph AS65003[AS 65003 - Cloud]
        CLOUD[Cloud Provider]
    end
    
    CORE --- EDGE1
    CORE --- EDGE2
    EDGE1 ---|eBGP| ISP
    EDGE2 ---|eBGP| CLOUD
    EDGE1 ---|iBGP| EDGE2
    LAN --- CORE
```

### Route Flow

| Direction | Protocol | Purpose |
|-----------|----------|---------|
| **Internal** | IGP (OSPF/IS-IS) | Infrastructure reachability (loopbacks, links) |
| **Internal** | iBGP | Carry Internet/external routes across AS |
| **External** | eBGP | Exchange routes with ISPs, peers, customers |
| **Redistribution** | IGP ↔ BGP | Edge: redistribute connected/static into BGP; BGP → IGP (rare, dangerous) |

### Critical Rule: **Next-Hop Reachability**

> **iBGP preserves NEXT_HOP** → IGP **must** carry route to eBGP next-hop

```cisco
! Edge router learns 1.2.3.0/24 via eBGP from ISP (next-hop 100.1.1.2)
! iBGP advertises to core with NEXT_HOP = 100.1.1.2
! Core MUST have route to 100.1.1.2 via IGP (or next-hop-self)
```

---

## 🔧 Configuration Examples

### Cisco: OSPF + BGP Integration
```cisco
! IGP for infrastructure
router ospf 1
 router-id 1.1.1.1
 network 10.0.0.0 0.255.255.255 area 0
 passive-interface default
 no passive-interface Gi0/1
!
! BGP for external
router bgp 65001
 bgp router-id 1.1.1.1
 bgp log-neighbor-changes
 no bgp default ipv4-unicast
!
 address-family ipv4 unicast
  ! Redistribute loopbacks for iBGP next-hop reachability
  redistribute ospf 1 route-map LOOPBACKS_ONLY
  neighbor 100.1.1.2 remote-as 65002  ! eBGP to ISP
  neighbor 100.1.1.2 activate
  neighbor 10.10.10.2 remote-as 65001 ! iBGP to other edge
  neighbor 10.10.10.2 update-source Loopback0
  neighbor 10.10.10.2 activate
  neighbor 10.10.10.2 next-hop-self   ! Critical!
 exit-address-family
!
route-map LOOPBACKS_ONLY permit 10
 match interface Loopback0
```

### Juniper: IS-IS + BGP
```juniper
protocols {
    isis {
        level 1 disable;           ! Level-2 only backbone
        interface ge-0/0/0.0;      ! Core links
        interface lo0.0 { passive; }
    }
    bgp {
        group ISP {
            type external;
            peer-as 65002;
            local-as 65001;
            neighbor 100.1.1.2;
        }
        group IBGP {
            type internal;
            local-address 192.168.1.1;  ! Loopback
            neighbor 192.168.1.2 {
                next-hop-self;
            }
        }
    }
}
policy-options {
    policy-statement LOOPBACKS {
        from {
            protocol direct;
            route-filter 192.168.1.1/32 exact;
        }
        then accept;
    }
}
routing-options {
    autonomous-system 65001;
    router-id 192.168.1.1;
}
```

---

## 📋 Summary Checklist

- [ ] IGP = within AS (OSPF, IS-IS, RIP, EIGRP, static)
- [ ] EGP = between AS (BGP-4 only)
- [ ] ASN: 16-bit (legacy) or 32-bit (current); private 64512-65534
- [ ] Administrative Distance: Connected(0) < Static(1) < eBGP(20) < EIGRP(90) < OSPF(110) < IS-IS(115) < RIP(120) < iBGP(200)
- [ ] iBGP preserves NEXT_HOP → IGP must provide reachability
- [ ] Edge routers: run IGP + iBGP + eBGP; redistribute loopbacks into IGP
- [ ] Never redistribute full BGP table into IGP (scale, stability)

---

## 🧪 Quick Self-Test

<details>
<summary><b>Q1: What is the AD of OSPF on Cisco? On Juniper?</b></summary>
Cisco: 110. Juniper: 10 (preference, lower = better).
</details>

<details>
<summary><b>Q2: Why is iBGP AD higher than IGP?</b></summary>
iBGP routes depend on IGP for next-hop reachability. IGP must be preferred for infrastructure.
</details>

<details>
<summary><b>Q3: What happens if you redistribute full BGP table into OSPF?</b></summary>
Disaster: OSPF LSDB explodes (900k+ LSAs), SPF thrashes, memory/CPU exhaustion, network meltdown.
</details>

<details>
<summary><b>Q4: What is a private ASN and when is it used?</b></summary>
64512-65534 (16-bit) or 4200000000-4294967294 (32-bit). Used internally (MPLS VPN, labs), stripped before Internet.
</details>

<details>
<summary><b>Q5: How does an edge router make iBGP next-hops reachable?</b></summary>
`next-hop-self` on iBGP sessions, or redistribute connected loopbacks into IGP.
</details>

---

## 📚 Further Reading

- **RFC 4271** — BGP-4 (EGP)
- **RFC 2328 / 5340** — OSPFv2/v3 (IGP)
- **RFC 1195 / ISO 10589** — IS-IS (IGP)
- **RFC 6793** — 32-bit ASN
- **RFC 6996** — Private ASN
- [Module 06.5: Path Vector (BGP)](../05-path-vector-bgp/README.md)
- [Module 06.3: Distance Vector Protocols](../03-distance-vector-protocols/README.md)
- [Module 06.4: Link State Protocols](../04-link-state-protocols/README.md)
- [Module 15.2: AS & Peering](../../15-modern-internet-architecture/02-autonomous-systems-peering/README.md)

---

<div align="center">

**[⬆ Top](#066-interior-vs-exterior-gateway-protocols)** | **[⬅ Prev: Path Vector (BGP)](../05-path-vector-bgp/README.md)** | **[📖 Module Index](../README.md)** | **[➡ Next: Routing Metrics & Path Selection →](../07-routing-metrics-path-selection/README.md)**

</div>