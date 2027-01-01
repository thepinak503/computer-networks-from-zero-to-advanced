# 06.3 Distance Vector Protocols (RIP, EIGRP)

> **Module**: [06 Routing](../README.md) | **Topic**: 03 of 14 | **Estimated Time**: 60-90 min

---

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Explain the Bellman-Ford algorithm and distance vector logic
- [ ] Understand RIPv2: timers, hop count limit, split horizon, poison reverse
- [ ] Explain EIGRP: DUAL algorithm, composite metric, successor/feasible successor
- [ ] Compare distance vector vs link state trade-offs
- [ ] Identify count-to-infinity problem and mitigation techniques

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [02 Static Routing](../02-static-routing/README.md) | [Module 06: Routing](../README.md) | [04 Link State Protocols](../04-link-state-protocols/README.md) |

**Breadcrumb**: [Home](../../README.md) > [Module 06](../README.md) > **06.3 Distance Vector Protocols**

---

## 📖 Related Topics

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Network Layer Basics](../../05-network-layer/01-network-layer-functions/README.md) | 05 | Prerequisite: IP addressing, forwarding |
| [Link State Protocols](../04-link-state-protocols/README.md) | 06.4 | Alternative algorithm (Dijkstra vs Bellman-Ford) |
| [Routing Loops & Prevention](../06-routing/08-route-redistribution-filtering/README.md) | 06.8 | Redistribution between DV and LS protocols |
| [Advanced Routing](../../16-advanced-networking/01-mpls/README.md) | 16 | EIGRP in MPLS VPN (PE-CE) |

---

## 🔑 Key Concepts

### Distance Vector Principle

> **"Routing by rumor"** — Each router knows only:
> - **Distance** (metric) to destinations
> - **Vector** (next-hop/interface) to reach them
> - Learns from **directly connected neighbors** only

### Bellman-Ford Algorithm

```
For each destination D:
  Distance(D) = min over neighbors N [ Cost(N) + Distance_N(D) ]
  NextHop(D) = neighbor N that achieves minimum
```

- Iterative, distributed computation
- Converges in at most **diameter** iterations
- Each router sends **entire routing table** to neighbors periodically

---

## 📊 RIPv2 (Routing Information Protocol)

| Feature | Value |
|---------|-------|
| **RFC** | 2453 (RIPv2), 2080 (RIPng for IPv6) |
| **Algorithm** | Bellman-Ford |
| **Metric** | Hop count (1-15), 16 = unreachable |
| **Update Timer** | 30 seconds (full table) |
| **Invalid Timer** | 180 seconds (mark unreachable) |
| **Flush Timer** | 240 seconds (remove from table) |
| **Holddown Timer** | 180 seconds (prevent loops) |
| **Transport** | UDP port 520 (RIPv2), 521 (RIPng) |
| **Multicast** | 224.0.0.9 (RIPv2), FF02::9 (RIPng) |
| **Authentication** | Plain text or MD5 (RIPv2) |
| **VLSM/CIDR** | Yes (RIPv2), No (RIPv1) |

### RIP Timers & Convergence

```mermaid
timeline
    title RIP Convergence Timeline (Link Failure)
    section Normal Operation
        30s   : Periodic updates
        30s   : Neighbors receive, update tables
    section Link Fails (t=0)
        0s    : Router detects link down (interface)
        180s  : Invalid timer expires → metric=16
        180s  : Holddown starts (ignore better routes)
        240s  : Flush timer expires → route removed
        30s   : Next periodic → advertise metric=16
    section Total Convergence
        ~3-4 min : Network converges (slow!)
```

### RIP Limitations

| Limitation | Impact |
|------------|--------|
| **Max 15 hops** | Cannot span large networks |
| **Slow convergence** | Minutes (timers) |
| **Periodic full updates** | Bandwidth waste, churn |
| **No hierarchy** | Flat, all routers equal |
| **Classful origins** | RIPv1 no VLSM (RIPv2 fixed) |

---

## ⚡ EIGRP (Enhanced Interior Gateway Routing Protocol)

> **Cisco proprietary** (partial openness via RFC 7868). Hybrid: distance vector + link-state features.

| Feature | Value |
|---------|-------|
| **Algorithm** | DUAL (Diffusing Update Algorithm) |
| **Metric** | Composite: Bandwidth, Delay, Reliability, Load, MTU |
| **Default Metric Weights** | K1=1, K2=0, K3=1, K4=0, K5=0 → BW + Delay |
| **Transport** | Protocol 88 (reliable multicast/unicast) |
| **Multicast** | 224.0.0.10 |
| **Hello Interval** | 5s (LAN), 60s (WAN) |
| **Hold Time** | 3x Hello (15s/180s) |
| **AD** | 90 (internal), 170 (external) |
| **VLSM/CIDR** | Yes |
| **Summarization** | Auto (classful) + manual per interface |

### EIGRP Composite Metric

```
Metric = 256 * (K1*BW_min + K2*BW_min/(256-Load) + K3*Delay_sum) * (K5/(Reliability+K4))

Default (K1=1, K3=1): Metric = 256 * (10^7 / BW_min_kbps + Delay_sum_usec/10)
```

- **Bandwidth**: Minimum along path (kbps)
- **Delay**: Cumulative (microseconds, 10s of µs units)
- **Reliability/Load**: Dynamic (rarely used, causes instability)

### DUAL Algorithm — Loop-Free Path Selection

```mermaid
stateDiagram-v2
    [*] --> Passive : Route stable
    Passive --> Active : Successor lost, no FS
    Active --> Passive : Reply received from all neighbors
    Passive --> Passive : New FS found
    
    state Passive {
        [*] --> Successor : Best path (lowest FD)
        Successor --> FeasibleSuccessor : Backup (AD < FD of successor)
    }
    
    state Active {
        [*] --> Query : Send to all neighbors
        Query --> Reply : Neighbors respond
        Reply --> Passive : All replies received
    }
```

**Key DUAL Concepts:**

| Term | Definition |
|------|------------|
| **FD (Feasible Distance)** | Best metric to destination (from this router) |
| **AD (Advertised Distance)** | Neighbor's metric to destination |
| **Successor** | Next-hop with lowest FD → **used for forwarding** |
| **Feasible Successor (FS)** | Neighbor with AD < FD of current successor → **loop-free backup** |
| **Active State** | Querying neighbors for new path (no FS available) |
| **Passive State** | Stable, has successor (+ optionally FS) |
| **Stuck in Active (SIA)** | No reply within 3 min (default) → reset neighbor |

### Feasibility Condition (Loop Prevention)

> **FC: AD(neighbor) < FD(current_successor)**

If neighbor's advertised distance is **less than** my current best metric, the path through that neighbor is **guaranteed loop-free**.

---

## 📊 Distance Vector vs Link State Comparison

| Aspect | Distance Vector (RIP, EIGRP) | Link State (OSPF, IS-IS) |
|--------|------------------------------|--------------------------|
| **Knowledge** | Neighbor's distance only | Full topology (LSDB) |
| **Algorithm** | Bellman-Ford / DUAL | Dijkstra SPF |
| **Updates** | Periodic (RIP) / Event (EIGRP) | Event-driven (LSA/LSP) |
| **Convergence** | Slow (RIP) / Fast (EIGRP) | Fast |
| **Scalability** | Limited (RIP) / Good (EIGRP) | Excellent (hierarchy) |
| **Hierarchy** | None (flat) | Areas / Levels |
| **Metric** | Hop count / Composite | Cost (bandwidth-based) |
| **Loop Prevention** | Split horizon, poison reverse, FC | SPF tree (inherently loop-free) |
| **Resource Usage** | Low CPU, low memory | Higher CPU (SPF), memory (LSDB) |

---

## 🔧 Configuration Examples

### RIPv2 (Cisco)
```cisco
router rip
 version 2
 network 10.0.0.0
 network 192.168.1.0
 no auto-summary
 passive-interface default
 no passive-interface GigabitEthernet0/1
!
interface GigabitEthernet0/1
 ip rip authentication mode md5
 ip rip authentication key-chain RIP_KEYS
```

### EIGRP (Cisco Classic)
```cisco
router eigrp 100
 network 10.0.0.0 0.255.255.255
 network 192.168.1.0 0.0.0.255
 no auto-summary
 eigrp stub connected summary  ! For spoke routers
!
interface GigabitEthernet0/1
 ip hello-interval eigrp 100 5
 ip hold-time eigrp 100 15
```

### EIGRP Named Mode (Modern IOS-XE)
```cisco
router eigrp MY_EIGRP
 address-family ipv4 unicast autonomous-system 100
  topology base
   metric weights 0 1 0 1 0 0  ! Default K values
   variance 2                  ! Unequal cost load balancing (max 2x)
  exit-af-topology
 exit-address-family
```

---

## 📋 Summary Checklist

- [ ] Distance Vector = "routing by rumor", Bellman-Ford
- [ ] RIPv2: hop count ≤15, 30s updates, slow convergence, timers (invalid/flush/holddown)
- [ ] EIGRP: DUAL algorithm, composite metric (BW+Delay), fast convergence, feasible successor
- [ ] Feasibility Condition (AD < FD) = loop-free backup
- [ ] Split horizon / poison reverse = basic DV loop prevention
- [ ] EIGRP named mode = modern configuration, address-family support

---

## 🧪 Quick Self-Test

<details>
<summary><b>Q1: Why does RIP have a max hop count of 15?</b></summary>
To prevent count-to-infinity; 16 = unreachable. Limits network diameter.
</details>

<details>
<summary><b>Q2: What is the Feasibility Condition in EIGRP?</b></summary>
AD(neighbor) < FD(current_successor). Guarantees loop-free alternate path.
</details>

<details>
<summary><b>Q3: What triggers EIGRP Active state?</b></summary>
Loss of successor AND no feasible successor available. Router sends Queries.
</details>

<details>
<summary><b>Q4: How does split horizon prevent loops?</b></summary>
Don't advertise a route back out the interface it was learned on.
</details>

<details>
<summary><b>Q5: What is "poison reverse"?</b></summary>
Advertise route back to source with metric=16 (infinite) to explicitly break loops.
</details>

---

## 📚 Further Reading

- **RFC 2453** — RIP Version 2
- **RFC 7868** — EIGRP (informational)
- **RFC 2080** — RIPng for IPv6
- Doyle, *Routing TCP/IP Vol 1* — Ch. 3 (Distance Vector), Ch. 7 (EIGRP)
- Cisco: *EIGRP Design Guide* (DUAL deep dive)
- [Lab 06.x: RIP/EIGRP Configuration](../../labs/README.md)
- [Module 06.4: Link State Protocols](../04-link-state-protocols/README.md)
- [Module 16.1: MPLS & MPLS-TE](../../16-advanced-networking/01-mpls/README.md) — EIGRP as PE-CE

---

<div align="center">

**[⬆ Top](#063-distance-vector-protocols-rip-eigrp)** | **[⬅ Prev: Static Routing](../02-static-routing/README.md)** | **[📖 Module Index](../README.md)** | **[➡ Next: Link State Protocols →](../04-link-state-protocols/README.md)**

</div>