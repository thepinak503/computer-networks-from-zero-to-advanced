# 06.7 Routing Metrics & Path Selection

> **Module**: [06 Routing](../README.md) | **Topic**: 07 of 14 | **Estimated Time**: 60-90 min

---

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Compare routing metrics: hop count, bandwidth, delay, cost, composite
- [ ] Explain how each protocol calculates path cost
- [ ] Understand ECMP (Equal-Cost Multi-Path) and unequal-cost load balancing
- [ ] Configure metric manipulation for traffic engineering
- [ ] Troubleshoot suboptimal path selection

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [06 Interior vs Exterior Gateway Protocols](../06-interior-vs-exterior-gateway-protocols/README.md) | [Module 06: Routing](../README.md) | [08 Route Redistribution & Filtering](../08-route-redistribution-filtering/README.md) |

**Breadcrumb**: [Home](../../README.md) > [Module 06](../README.md) > **06.7 Routing Metrics & Path Selection**

---

## 📖 Related Topics

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Distance Vector Protocols](../03-distance-vector-protocols/README.md) | 06.3 | RIP hop count, EIGRP composite metric |
| [Link State Protocols](../04-link-state-protocols/README.md) | 06.4 | OSPF cost, IS-IS metric |
| [Path Vector (BGP)](../05-path-vector-bgp/README.md) | 06.5 | BGP attributes (LOCAL_PREF, MED) |
| [Traffic Engineering](../10-traffic-engineering/README.md) | 06.10 | RSVP-TE, SR-TE, metric manipulation |
| [Advanced Networking](../../16-advanced-networking/01-mpls/README.md) | 16.1 | MPLS-TE, CBTS |

---

## 🔑 Key Concepts

### What is a Routing Metric?

> **A quantitative value** assigned to a path, used by the routing algorithm to select the "best" route. Lower = better (usually).

### Metric Types by Protocol

| Protocol | Metric | Calculation | Range |
|----------|--------|-------------|-------|
| **RIP** | Hop Count | Routers traversed | 1–15 (16=unreachable) |
| **OSPF** | Cost | `10^8 / Bandwidth(bps)` (Cisco) | 1–65,535 |
| **IS-IS** | Metric | Configurable (default 10) | Narrow: 0–63, Wide: 0–16M |
| **EIGRP** | Composite | `256*(K1*BW + K3*Delay)` default | 1–4,294,967,295 |
| **BGP** | Attributes | Policy-based (LOCAL_PREF, MED, etc.) | N/A (not a single metric) |

---

## 📊 Protocol-Specific Metric Deep Dives

### RIP: Hop Count

- **Simplest metric**: Each router = 1 hop
- **Max 15 hops** → limits network diameter
- **No bandwidth awareness** → 10Mbps = 100Gbps = 1 hop

### OSPF: Cost (Reference Bandwidth)

```
Cost = Reference_Bandwidth / Interface_Bandwidth

Cisco Default Reference: 100 Mbps (10^8 bps)
```

| Interface | Bandwidth | Cost (Ref=100M) | Cost (Ref=100G) |
|-----------|-----------|-----------------|-----------------|
| Loopback | — | 1 | 1 |
| GigabitEthernet | 1 Gbps | 1 | 100 |
| 10 GigabitEthernet | 10 Gbps | 1 | 10 |
| 100 GigabitEthernet | 100 Gbps | 1 | 1 |
| FastEthernet | 100 Mbps | 1 | 1000 |
| Serial (T1) | 1.544 Mbps | 64 | 64,000 |

> **Best Practice**: Set `auto-cost reference-bandwidth 100000` (100 Gbps) on modern networks

### IS-IS: Metric Styles

| Style | Range | Use Case |
|-------|-------|----------|
| **Narrow** (original) | 0–63 per link, 0–1023 path | Legacy, small nets |
| **Wide** (RFC 3784) | 0–16,777,215 per link | **Required for SR/TE** |
| **Transition** | Both sent | Migration |

```cisco
router isis CORE
 metric-style wide           ! Mandatory for SR, TE
 metric 100000               ! Set per-interface
```

### EIGRP: Composite Metric

```
Metric = 256 * [ K1*BW_min + (K2*BW_min)/(256-Load) + K3*Delay_sum ] * [ K5/(Reliability + K4) ]

Default K-values: K1=1, K2=0, K3=1, K4=0, K5=0
→ Metric = 256 * (10^7 / BW_min_kbps + Delay_sum_usec/10)
```

| Component | Unit | Note |
|-----------|------|------|
| **Bandwidth** | Kbps | Minimum along path (bottleneck) |
| **Delay** | Microseconds (10µs units) | Cumulative sum |
| **Reliability** | 0–255 | Dynamic (avoid!) |
| **Load** | 0–255 | Dynamic (avoid!) |
| **MTU** | Bytes | Not used in metric (K5=0) |

> **Recommendation**: Use default K-values (BW + Delay only). Dynamic components cause instability.

---

## ⚖️ ECMP (Equal-Cost Multi-Path)

### What is ECMP?

> **Multiple next-hops with IDENTICAL metric** installed in FIB for same prefix.

### Benefits
- **Load balancing** across multiple links
- **Faster failover** (backup already in FIB)
- **Higher throughput** (aggregate bandwidth)

### ECMP in Each Protocol

| Protocol | ECMP Support | Max Paths (Typical) |
|----------|--------------|---------------------|
| **Static** | Yes (multiple `ip route`) | Platform dependent |
| **RIP** | Yes (equal hop count) | 4 (Cisco), 6 (Juniper) |
| **OSPF** | Yes (equal cost) | 16–64 (platform) |
| **IS-IS** | Yes (equal metric) | 16–64 |
| **EIGRP** | Yes (equal composite metric) | 16 (Cisco), 64 (newer) |
| **BGP** | No (single best path) | Use **Add-Paths** (RFC 7911) |

### ECMP Hashing (Per-Flow)

```mermaid
graph LR
    PKT[Packet] --> HASH[Hash Function]
    HASH -->|5-tuple| NH1[Next-Hop 1]
    HASH -->|5-tuple| NH2[Next-Hop 2]
    HASH -->|5-tuple| NH3[Next-Hop 3]
    
    style HASH fill:#fff3e0
```

**Hash Inputs (typical):**
- Source IP, Destination IP
- Source Port, Destination Port (L4)
- Protocol (TCP/UDP)
- **Ingress Interface** (sometimes)

> **Caveat**: Per-packet load balancing causes OOO → **Per-flow (hash)** is standard.

---

## 📈 Unequal-Cost Load Balancing (EIGRP Variance)

> **EIGRP only**: Install routes with metric ≤ `variance * best_metric`

```cisco
router eigrp 100
 variance 2          ! Allow paths up to 2x best metric
!
! Path A: metric 1000 (best)
! Path B: metric 1800 → 1800 ≤ 2*1000 → INSTALLED
! Path C: metric 2500 → 2500 > 2*1000 → NOT installed
```

**Traffic share**: Proportional to inverse metric (lower metric = more traffic)

---

## 🔧 Metric Manipulation for Traffic Engineering

### OSPF Cost Manipulation

```cisco
interface GigabitEthernet0/1
 ip ospf cost 5000        ! Override calculated cost
! Or globally:
router ospf 1
 auto-cost reference-bandwidth 100000  ! 100 Gbps reference
```

### IS-IS Metric Manipulation

```cisco
interface GigabitEthernet0/1
 isis metric 10000 level-2
! Or wide metric with TE:
 isis metric 10000 level-2
 isis metric 5000 level-1
```

### EIGRP Offset Lists / Delay Manipulation

```cisco
! Offset list (add to metric)
router eigrp 100
 offset-list OFFSET_IN in 10000 Gi0/1
!
! Interface delay (tens of microseconds)
interface GigabitEthernet0/1
 delay 10000          ! 100,000 µs = 100 ms
```

### BGP Attribute Manipulation

```cisco
route-map PREFER_PATH_1 permit 10
 set local-preference 200    ! Higher = preferred OUTBOUND
!
route-map SET_MED permit 10
 set metric 50               ! Lower = preferred INBOUND (to neighbor)
!
route-map PREPEND permit 10
 set as-path prepend 65001 65001  ! Make path look longer
```

---

## 📋 Path Selection Decision Flow (Per Protocol)

### OSPF/IS-IS (SPF)

```mermaid
flowchart TD
    A[Multiple Paths to Prefix] --> B{Equal Cost?}
    B -->|Yes| C[Install All → ECMP]
    B -->|No| D[Install Lowest Cost Only]
    C --> E[Hash-based Forwarding]
    D --> F[Single Next-Hop]
```

### BGP (Policy-Based)

```mermaid
flowchart TD
    A[Multiple Paths for Prefix] --> B[1. Valid Next-Hop?]
    B -->|No| C[Discard]
    B -->|Yes| D[2. Highest LOCAL_PREF]
    D --> E[3. Shortest AS_PATH]
    E --> F[4. Lowest ORIGIN]
    F --> G[5. Lowest MED]
    G --> H[6. eBGP > iBGP]
    H --> I[7. Lowest IGP Cost to NEXT_HOP]
    I --> J[8. Oldest Path]
    J --> K[9. Lowest Router ID]
    K --> L[10. Lowest Neighbor IP]
    L --> M[Install SINGLE Best Path]
```

---

## 📋 Summary Checklist

- [ ] Metrics: RIP=hop count, OSPF=cost (ref BW), IS-IS=configurable, EIGRP=composite (BW+Delay), BGP=attributes
- [ ] OSPF cost = 10^8 / BW (Cisco default); set ref-BW to 100G for modern links
- [ ] IS-IS wide metrics (0-16M) required for SR/TE
- [ ] EIGRP variance enables unequal-cost load balancing
- [ ] ECMP: multiple equal-cost paths → hash-based per-flow forwarding
- [ ] BGP: single best path via decision process (LOCAL_PREF → AS_PATH → MED → ...)
- [ ] Metric manipulation: interface cost, offset-lists, delay, BGP attributes

---

## 🧪 Quick Self-Test

<details>
<summary><b>Q1: What is the default OSPF reference bandwidth on Cisco? How do you change it for 100G links?</b></summary>
Default: 100 Mbps. Change: `auto-cost reference-bandwidth 100000` (value in Mbps).
</details>

<details>
<summary><b>Q2: Why does EIGRP use composite metric instead of just bandwidth?</b></summary>
Bandwidth alone ignores latency. Delay captures path latency; composite reflects both capacity and speed.
</details>

<details>
<summary><b>Q3: Can BGP do ECMP natively?</b></summary>
No — BGP selects single best path. Use BGP Add-Paths (RFC 7911) for multiple paths.
</details>

<details>
<summary><b>Q4: What is the maximum number of ECMP paths on Cisco IOS-XE?</b></summary>
Platform dependent: typically 16–64 (check `maximum-paths` command).
</details>

<details>
<summary><b>Q5: How does IS-IS narrow metric limit network design?</b></summary>
Max path metric 1023; max link metric 63. Large networks exceed this → must use wide metrics.
</details>

---

## 📚 Further Reading

- **RFC 2328** — OSPF Cost (Appendix C)
- **RFC 3784** — IS-IS Wide Metrics
- **RFC 7868** — EIGRP Metric
- **RFC 4271** — BGP Path Selection
- **RFC 7911** — BGP Add-Paths
- Cisco: *OSPF Design Guide* (cost manipulation)
- [Module 06.10: Traffic Engineering](../10-traffic-engineering/README.md)
- [Module 16.1: MPLS-TE](../../16-advanced-networking/01-mpls/README.md)

---

<div align="center">

**[⬆ Top](#067-routing-metrics--path-selection)** | **[⬅ Prev: Interior vs Exterior Gateway Protocols](../06-interior-vs-exterior-gateway-protocols/README.md)** | **[📖 Module Index](../README.md)** | **[➡ Next: Route Redistribution & Filtering →](../08-route-redistribution-filtering/README.md)**

</div>