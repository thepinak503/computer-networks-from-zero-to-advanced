# 06.8 Route Redistribution & Filtering

> **Module**: [06 Routing](../README.md) | **Topic**: 08 of 14 | **Estimated Time**: 60-90 min

---

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Explain why and when to redistribute routes between protocols
- [ ] Configure route redistribution with seed metrics
- [ ] Understand redistribution loops and prevention (route tags, AD)
- [ ] Apply filtering: prefix-lists, route-maps, distribute-lists
- [ ] Design safe redistribution topologies

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [07 Routing Metrics & Path Selection](../07-routing-metrics-path-selection/README.md) | [Module 06: Routing](../README.md) | [09 Convergence & Fast Reroute](../09-convergence-fast-reroute/README.md) |

**Breadcrumb**: [Home](../../README.md) > [Module 06](../README.md) > **06.8 Route Redistribution & Filtering**

---

## 📖 Related Topics

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Static Routing](../02-static-routing/README.md) | 06.2 | Redistribute static into dynamic |
| [Distance Vector Protocols](../03-distance-vector-protocols/README.md) | 06.3 | RIP/EIGRP redistribution |
| [Link State Protocols](../04-link-state-protocols/README.md) | 06.4 | OSPF/IS-IS redistribution |
| [Path Vector (BGP)](../05-path-vector-bgp/README.md) | 06.5 | BGP ↔ IGP redistribution |
| [Traffic Engineering](../10-traffic-engineering/README.md) | 06.10 | TE policy via redistribution filtering |

---

## 🔑 Key Concepts

### What is Route Redistribution?

> **Injecting routes from one routing protocol (source) into another (destination)**

```mermaid
graph LR
    SRC[Source Protocol<br/>OSPF, Static, BGP, Connected] -->|Redistribute| DST[Destination Protocol<br/>EIGRP, OSPF, IS-IS, BGP]
    
    style SRC fill:#e3f2fd
    style DST fill:#fff3e0
```

### Common Redistribution Scenarios

| Scenario | Source → Destination | Purpose |
|----------|---------------------|---------|
| **Edge to Core** | Static/Connected → OSPF/IS-IS | Advertise stub networks, loopbacks |
| **MPLS PE-CE** | BGP → OSPF/IS-IS/EIGRP | Carry customer routes across MPLS |
| **Multi-vendor** | EIGRP ↔ OSPF | Migration, merger |
| **DC Interconnect** | BGP (EVPN) → IS-IS | VXLAN/EVPN underlay |
| **Internet Edge** | BGP → IGP (DEFAULT ONLY!) | Default route, NOT full table |

---

## ⚠️ Redistribution Risks

### 1. Routing Loops (Protocol A → B → A)

```mermaid
graph TB
    A[OSPF Domain] -->|Redist| B[EIGRP Domain]
    B -->|Redist| A
    
    style A fill:#ffcdd2
    style B fill:#ffcdd2
```

**Result**: Route oscillates, metric increases, potential black hole.

### 2. Suboptimal Routing

- Metric translation loss (e.g., OSPF cost → EIGRP composite)
- Path selection based on wrong information

### 3. Scale Explosion

- Redistributing full BGP table (900k+) into IGP → **NETWORK MELTDOWN**
- Never do this. Only redistribute **default** or **specific prefixes**.

---

## 🛡️ Loop Prevention Mechanisms

### 1. Administrative Distance (Natural Barrier)

| Redistribution | AD Check |
|----------------|----------|
| OSPF (110) → RIP (120) | RIP prefers OSPF route (lower AD) → **NO LOOP** |
| RIP (120) → OSPF (110) | OSPF prefers native OSPF over RIP → **LOOP POSSIBLE** |

> **Rule**: Redistribute from **higher AD → lower AD** is safer

### 2. Route Tags (Explicit Tracking)

```cisco
! Tag routes when redistributing INTO OSPF
router ospf 1
 redistribute eigrp 100 subnets route-map TAG_EIGRP
!
route-map TAG_EIGRP permit 10
 set tag 100
!
! Prevent redistributing BACK from OSPF to EIGRP
router eigrp 100
 redistribute ospf 1 route-map DENY_TAGGED
!
route-map DENY_TAGGED deny 10
 match tag 100
!
route-map DENY_TAGGED permit 20
```

### 3. Route Maps / Prefix Lists (Filtering)

```cisco
! Only redistribute specific prefixes
router ospf 1
 redistribute bgp 65001 subnets route-map BGP_TO_OSPF
!
route-map BGP_TO_OSPF permit 10
 match ip address prefix-list CUSTOMER_PREFIXES
 set metric 1000
 set metric-type type-1
!
ip prefix-list CUSTOMER_PREFIXES seq 5 permit 10.10.0.0/16 le 24
```

### 4. Distribute Lists (Legacy, Protocol-Specific)

```cisco
! OSPF: filter incoming LSAs (area-specific)
router ospf 1
 distribute-list prefix FILTER_IN in Gi0/1
!
! RIP/EIGRP: filter incoming/outgoing updates
router rip
 distribute-list prefix FILTER_OUT out
```

---

## 📝 Seed Metrics (Required for Redistribution)

| Destination Protocol | Required Seed Metric | Default if Missing |
|----------------------|---------------------|-------------------|
| **RIP** | Hop count (1–15) | **Unreachable (16)** — route not advertised! |
| **EIGRP** | Bandwidth, Delay, Reliability, Load, MTU | **Unreachable** — route not advertised! |
| **OSPF** | Cost (1–16M) | **20** (Type 2 external) |
| **IS-IS** | Metric (0–63 narrow, 0–16M wide) | **0** (internal) / **10** (external) |
| **BGP** | MED (optional) | **Not required** (uses IGP cost to next-hop) |

### EIGRP Seed Metric Example

```cisco
router eigrp 100
 redistribute ospf 1 metric 10000 100 255 1 1500
!            BW(kbps)  Delay(10us) Rel  Load MTU
!
! Or use default-metric:
 default-metric 10000 100 255 1 1500
 redistribute ospf 1
```

### OSPF Seed Metric Example

```cisco
router ospf 1
 redistribute eigrp 100 subnets metric 1000 metric-type type-1
!                                    ^cost  ^type-1 (E1) or type-2 (E2 default)
```

---

## 🔄 Redistribution Design Patterns

### Pattern 1: One-Way Redistribution (Safest)

```mermaid
graph LR
    A[Static/Connected] -->|Redistribute| B[IGP Core]
    B -.->|NOT redistributed| A
```

### Pattern 2: Two-Way with Tags (Controlled)

```mermaid
graph LR
    A[OSPF] -->|Redist + Tag 100| B[EIGRP]
    B -->|Redist + Tag 200| A
    
    style A fill:#e8f5e9
    style B fill:#e8f5e9
```

### Pattern 3: Core + Edge (Enterprise)

```mermaid
graph TB
    subgraph CORE[OSPF/IS-IS Core]
        CR1[Core Router]
        CR2[Core Router]
    end
    
    subgraph EDGE[Edge Routers]
        ED1[Edge 1]
        ED2[Edge 2]
    end
    
    subgraph WAN[BGP WAN]
        BR1[Border 1]
        BR2[Border 2]
    end
    
    CR1 --- CR2
    CR1 --- ED1
    CR2 --- ED2
    ED1 ---|iBGP| BR1
    ED2 ---|iBGP| BR2
    BR1 ---|eBGP| ISP1[ISP]
    BR2 ---|eBGP| ISP2[ISP]
    
    ED1 -.->|Redist: Static/Default → OSPF| CR1
    ED2 -.->|Redist: Static/Default → OSPF| CR2
    BR1 -.->|Redist: BGP Default → OSPF| ED1
    BR2 -.->|Redist: BGP Default → OSPF| ED2
```

### Pattern 4: MPLS PE-CE (VRF-Aware)

```cisco
! PE Router - VRF CUSTOMER
router ospf 10 vrf CUSTOMER
 redistribute bgp 65001 subnets metric 100
!
router bgp 65001
 address-family ipv4 vrf CUSTOMER
  redistribute ospf 10 match internal external
 exit-address-family
```

---

## 🔧 Filtering Tools Comparison

| Tool | Protocols | Direction | Granularity | Performance |
|------|-----------|-----------|-------------|-------------|
| **Prefix List** | All | In/Out/Redist | Prefix + length (le/ge) | High (TCAM) |
| **Route Map** | All | In/Out/Redist | Match/set: prefix, tag, metric, community, AS_PATH | High |
| **Distribute List** | RIP, EIGRP, OSPF (in) | In/Out | ACL / Prefix List | Medium |
| **Filter List (BGP)** | BGP | In/Out | AS_PATH regex | High |
| **Community List (BGP)** | BGP | In/Out | Community match | High |

### Prefix List Syntax

```cisco
! Permit 10.0.0.0/8 and longer up to /24
ip prefix-list ALLOW_10 seq 5 permit 10.0.0.0/8 le 24

! Deny default route
ip prefix-list NO_DEFAULT seq 5 deny 0.0.0.0/0
ip prefix-list NO_DEFAULT seq 10 permit 0.0.0.0/0 le 32

! Exact match
ip prefix-list EXACT_192 seq 5 permit 192.168.1.0/24
```

### Route Map with Prefix List

```cisco
route-map FILTER_BGP permit 10
 match ip address prefix-list ALLOW_10
 set local-preference 200
!
route-map FILTER_BGP deny 20
 match ip address prefix-list NO_DEFAULT
!
route-map FILTER_BGP permit 30
! Implicit deny all else
```

---

## 📋 Summary Checklist

- [ ] Redistribution = injecting routes between protocols
- [ ] **Always use seed metrics** (RIP/EIGRP: mandatory; OSPF/IS-IS: default exists)
- [ ] **Prevent loops**: Tags, AD awareness, one-way redistribution
- [ ] **Filter aggressively**: prefix-lists + route-maps on every redistribution
- [ ] **NEVER** redistribute full BGP table into IGP
- [ ] Common patterns: Static→IGP, BGP(default)→IGP, IGP↔IGP (with tags)
- [ ] MPLS PE-CE: VRF-aware redistribution (OSPF/EIGRP ↔ BGP)

---

## 🧪 Quick Self-Test

<details>
<summary><b>Q1: What happens if you redistribute into RIP without a seed metric?</b></summary>
Route gets metric 16 (unreachable) and is NOT advertised.
</details>

<details>
<summary><b>Q2: How do route tags prevent redistribution loops?</b></summary>
Tag routes when redistributing A→B. When redistributing B→A, deny routes with A's tag.
</details>

<details>
<summary><b>Q3: What is the default OSPF external metric type? Difference between E1 and E2?</b></summary>
Default: Type 2 (E2). E1 = internal cost + external cost; E2 = external cost only (internal ignored).
</details>

<details>
<summary><b>Q4: Why is redistributing full BGP table into OSPF catastrophic?</b></summary>
900k+ LSAs flood OSPF domain → LSDB overflow, SPF thrashing, memory/CPU exhaustion, total outage.
</details>

<details>
<summary><b>Q5: Which is better for filtering: distribute-list or route-map?</b></summary>
Route-map: more powerful (match/set), supports tags, metrics, communities. Distribute-list: legacy, limited.
</details>

---

## 📚 Further Reading

- **RFC 1745** — OSPF/RIP Interaction (historic)
- Cisco: *Redistribution Design Guide*
- Doyle, *Routing TCP/IP Vol 1* — Ch. 11 (Redistribution)
- [Lab 06.4: Route Redistribution](../../labs/06-redistribution/README.md)
- [Module 06.7: Routing Metrics](../07-routing-metrics-path-selection/README.md)
- [Module 06.5: Path Vector (BGP)](../05-path-vector-bgp/README.md)

---

<div align="center">

**[⬆ Top](#068-route-redistribution--filtering)** | **[⬅ Prev: Routing Metrics & Path Selection](../07-routing-metrics-path-selection/README.md)** | **[📖 Module Index](../README.md)** | **[➡ Next: Convergence & Fast Reroute →](../09-convergence-fast-reroute/README.md)**

</div>