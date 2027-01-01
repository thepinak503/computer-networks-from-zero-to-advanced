# 06.9 Convergence & Fast Reroute

> **Module**: [06 Routing](../README.md) | **Topic**: 09 of 14 | **Estimated Time**: 60-90 min

---

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Define convergence and measure its components
- [ ] Explain Fast Reroute (FRR): LFA, rLFA, TI-LFA
- [ ] Understand BGP PIC (Prefix Independent Convergence)
- [ ] Configure FRR for OSPF/IS-IS/BGP
- [ ] Compare convergence mechanisms across protocols

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [08 Route Redistribution & Filtering](../08-route-redistribution-filtering/README.md) | [Module 06: Routing](../README.md) | [10 Traffic Engineering](../10-traffic-engineering/README.md) |

**Breadcrumb**: [Home](../../README.md) > [Module 06](../README.md) > **06.9 Convergence & Fast Reroute**

---

## 📖 Related Topics

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Link State Protocols](../04-link-state-protocols/README.md) | 06.4 | OSPF/IS-IS SPF, LFA computation |
| [Path Vector (BGP)](../05-path-vector-bgp/README.md) | 06.5 | BGP PIC, add-paths |
| [Routing Metrics](../07-routing-metrics-path-selection/README.md) | 06.7 | ECMP, backup path selection |
| [Segment Routing](../12-segment-routing/README.md) | 06.12 | TI-LFA, SR-TE FRR |
| [Advanced Networking](../../16-advanced-networking/02-segment-routing/README.md) | 16.2 | TI-LFA deep dive, microloops |

---

## 🔑 Key Concepts

### What is Convergence?

> **Time from topology change to all routers having consistent, loop-free forwarding state**

```mermaid
timeline
    title Convergence Timeline Components
    section Failure Detection
        0ms     : Link/Protocol down (LOS, BFD, Hello timeout)
    section Event Propagation
        1-50ms  : LSA/LSP flood (link-state) / Update (DV)
    section Computation
        10-500ms : SPF run (OSPF/IS-IS) / DUAL (EIGRP) / Decision (BGP)
    section FIB Update
        1-100ms  : RIB → FIB download (hardware programming)
    section Total
        50ms-2s  : Typical convergence (sub-50ms with FRR)
```

### Convergence Components

| Phase | Mechanism | Typical Time | Optimization |
|-------|-----------|--------------|--------------|
| **Detection** | Link loss, BFD, Hello timeout | 1ms (BFD) – 30s (Hello) | BFD, Fast Hello |
| **Propagation** | Flooding (LSA/LSP) / Periodic updates | 10–100ms | Throttle, pacing |
| **Computation** | SPF / DUAL / BGP Decision | 10–500ms | Incremental SPF, PRC |
| **FIB Update** | RIB→FIB download, ASIC programming | 1–100ms | Bulk download, priority |

---

## ⚡ Fast Reroute (FRR) — Pre-computed Backup

> **FRR = Pre-install backup next-hop in FIB** → Sub-50ms failover WITHOUT waiting for control plane

### FRR Concept

```mermaid
graph TB
    subgraph Normal[Normal Operation]
        A[Router A] -->|Primary| B[Router B]
        B -->|Primary| C[Router C]
    end
    
    subgraph Failure[Link A-B Fails]
        A -.->|FRR Backup| D[Router D]
        D -->|Primary| C
    end
    
    style Normal fill:#e8f5e9
    style Failure fill:#fff3e0
```

### FRR Protection Types

| Protection | Scope | Coverage |
|------------|-------|----------|
| **Link Protection** | Single link failure | ~80-90% topologies |
| **Node Protection** | Entire neighbor failure | ~60-80% topologies |
| **SRLG Protection** | Shared Risk Link Group | Requires topology awareness |

---

## 🔧 Loop-Free Alternate (LFA)

### LFA Condition (Per-Prefix)

> **Backup neighbor N satisfies: Distance(N, Destination) < Distance(N, A) + Distance(A, Destination)**
> 
> Simplified: **D(N, D) < D(N, A) + D(A, D)**
> 
> Meaning: Path via N doesn't loop back through A

```mermaid
graph LR
    A[Router A] -->|Cost 10| B[Router B]
    A -->|Cost 10| N[Router N]
    B -->|Cost 10| D[Dest D]
    N -->|Cost 10| D
    
    A -.->|LFA Check| N
    Note1[D(N,D)=10 < D(N,A)+D(A,D)=10+20=30 ✓] -.-> N
```

### LFA Coverage Limitations

| Topology | Link Protection | Node Protection |
|----------|-----------------|-----------------|
| **Full Mesh** | 100% | 100% |
| **Ring** | 100% | 0% (no alternate) |
| **Hub-Spoke** | Spoke→Hub: 0% | 0% |
| **Typical SP** | 80-95% | 50-80% |

---

## 🌐 Remote LFA (rLFA) — RFC 7490

> **Uses a PQ-node (tunnel endpoint) to reach backup** — extends coverage via tunnel

```mermaid
graph TB
    A[Router A] -->|Cost 10| B[Router B]
    A -->|Cost 10| P[PQ-Node P]
    B -->|Cost 10| D[Dest D]
    P -.->|Tunnel| Q[Q-Node Q]
    Q -->|Cost 10| D
    
    A -.->|rLFA Backup| P
    Note1[P tunnels to Q, Q reaches D] -.-> P
```

### rLFA Requirements
- **P-node**: Neighbor of A that can reach D without going through A
- **Q-node**: Neighbor of P on path to D
- **Tunnel**: MPLS LDP/RSVP or SR tunnel from P to Q
- **Coverage**: ~95-99% link protection

---

## 🎯 Topology-Independent LFA (TI-LFA) — RFC 8667

> **SR-based FRR: Uses segment list to enforce explicit backup path** — **100% coverage**

### TI-LFA Mechanism

```mermaid
graph TB
    A[Router A] -->|Primary| B[Router B]
    A -->|TI-LFA Backup| S[Segment List: Adj-SID(P) + Node-SID(Q) + Adj-SID(D)]
    P[P] --> Q[Q]
    Q --> D[Dest D]
    
    style A fill:#e3f2fd
    style S fill:#fff3e0
```

### TI-LFA Advantages

| Feature | LFA | rLFA | TI-LFA |
|---------|-----|------|--------|
| **Coverage** | ~80% | ~95% | **100%** |
| **Node Protection** | Limited | Good | **Full** |
| **SRLG Protection** | No | Limited | **Yes** |
| **Microloop Prevention** | No | No | **Yes (with SPF delay)** |
| **Requirement** | None | MPLS Tunnel | **Segment Routing** |

### TI-LFA Configuration (Cisco IOS-XE)

```cisco
router isis CORE
 fast-reroute per-prefix level-1 all
 fast-reroute per-prefix level-2 all
 fast-reroute ti-lfa level-1
 fast-reroute ti-lfa level-2
!
! For OSPF:
router ospf 1
 fast-reroute per-prefix enable prefix-priority low
 fast-reroute ti-lfa
```

---

## 🌍 BGP PIC (Prefix Independent Convergence)

### Problem: BGP Scale Convergence

- 900k+ prefixes → withdraw takes seconds/minutes
- Each prefix processed serially

### PIC Solution: **Hierarchical FIB**

```mermaid
graph TB
    subgraph Traditional[Traditional FIB - Flat]
        P1[Prefix 1.1.1.0/24] --> NH1[Next-Hop A]
        P2[Prefix 1.1.2.0/24] --> NH1
        P3[Prefix 1.1.3.0/24] --> NH1
        P900k[Prefix 900k] --> NH1
    end
    
    subgraph PIC[PIC FIB - Hierarchical]
        NH1[Next-Hop A] --> IF1[Interface Gi0/1]
        NH2[Next-Hop B] --> IF2[Interface Gi0/2]
        P1[Prefix 1.1.1.0/24] --> NH1
        P2[Prefix 1.1.2.0/24] --> NH1
        P3[Prefix 1.1.3.0/24] --> NH1
        P900k[Prefix 900k] --> NH1
        
        IF1 -.->|Link Fails| IF2
        Note1[Single FIB update: NH1→NH2] -.-> NH1
        Note2[All 900k prefixes fixed instantly] -.-> P900k
    end
```

### PIC Requirements
- **Recursive next-hop resolution** (BGP next-hop → IGP route)
- **Multiple IGP paths** to BGP next-hop (ECMP or FRR)
- **Supported**: Cisco (BGP PIC), Juniper (BGP PIC Edge/Core), Arista

---

## 📊 Convergence Comparison

| Protocol | Detection | Computation | FRR | Typical Convergence |
|----------|-----------|-------------|-----|---------------------|
| **OSPF** | Hello (10s) / BFD (50ms) | SPF (incremental) | LFA/rLFA/TI-LFA | 50ms (FRR) – 1s |
| **IS-IS** | Hello (3s) / BFD (50ms) | SPF / PRC | LFA/rLFA/TI-LFA | 50ms (FRR) – 500ms |
| **EIGRP** | Hello (5s) / BFD | DUAL (feasible successor) | Native (FS) | <100ms (if FS exists) |
| **BGP** | TCP/Keepalive / BFD | Decision process | PIC / Add-Paths | 1–30s (PIC: <200ms) |
| **Static** | BFD / Tracking | None | Manual / Tracking | Depends on detection |

---

## 🔧 Configuration Examples

### OSPF FRR + BFD (Cisco)
```cisco
! BFD for fast detection
interface Gi0/1
 bfd interval 50 min_rx 50 multiplier 3
 ip ospf bfd
!
router ospf 1
 fast-reroute per-prefix enable prefix-priority low
 fast-reroute ti-lfa
!
! Verify
show ip ospf fast-reroute
show bfd neighbors
```

### IS-IS TI-LFA (Cisco)
```cisco
router isis CORE
 metric-style wide
 fast-reroute per-prefix level-1 all
 fast-reroute per-prefix level-2 all
 fast-reroute ti-lfa level-1
 fast-reroute ti-lfa level-2
!
interface Gi0/1
 isis bfd
!
show isis fast-reroute
```

### BGP PIC (Cisco)
```cisco
router bgp 65001
 address-family ipv4 unicast
  bgp additional-paths install  ! PIC: install backup in FIB
  bgp pic enable
  neighbor 10.1.1.2 remote-as 65002
  neighbor 10.1.1.2 fall-over bfd
  neighbor 10.1.1.2 activate
 exit-address-family
!
show ip bgp neighbor 10.1.1.2
show ip cef 1.1.1.0 detail
```

### BFD for Static Routes
```cisco
ip route 10.10.10.0 255.255.255.0 192.168.1.2
!
interface Gi0/1
 bfd interval 50 min_rx 50 multiplier 3
!
! BFD session auto-created for static next-hop
show bfd neighbors
```

---

## 📋 Summary Checklist

- [ ] Convergence = Detection + Propagation + Computation + FIB Update
- [ ] FRR = Pre-computed backup in FIB → sub-50ms failover
- [ ] LFA: Local backup, ~80% coverage, loop-free condition
- [ ] rLFA: Remote PQ-node via tunnel, ~95% coverage
- [ ] TI-LFA: SR segment list, **100% coverage**, prevents microloops
- [ ] BGP PIC: Hierarchical FIB, single next-hop update fixes all prefixes
- [ ] BFD: Sub-50ms detection for ALL protocols (static, OSPF, IS-IS, BGP)
- [ ] Best practice: BFD + FRR (TI-LFA for SR, PIC for BGP)

---

## 🧪 Quick Self-Test

<details>
<summary><b>Q1: What is the LFA loop-free condition?</b></summary>
D(N, D) < D(N, A) + D(A, D) — backup neighbor's path to dest doesn't loop through computing router.
</details>

<details>
<summary><b>Q2: Why does TI-LFA require Segment Routing?</b></summary>
TI-LFA uses segment list (SID stack) to enforce explicit backup path — needs SR programmable data plane.
</details>

<details>
<summary><b>Q3: How does BGP PIC achieve sub-200ms convergence for 900k prefixes?</b></summary>
Hierarchical FIB: prefixes point to next-hop object; single next-hop update (primary→backup) fixes all prefixes instantly.
</details>

<details>
<summary><b>Q4: What is the difference between link protection and node protection in FRR?</b></summary>
Link protection: backup avoids failed link. Node protection: backup avoids failed NEIGHBOR (entire node).
</details>

<details>
<summary><b>Q5: Can EIGRP use FRR?</b></summary>
EIGRP has native feasible successor (FS) = pre-computed loop-free backup. If FS exists, failover is immediate (no FRR config needed).
</details>

---

## 📚 Further Reading

- **RFC 5286** — Basic LFA
- **RFC 7490** — Remote LFA (rLFA)
- **RFC 8667** — TI-LFA
- **RFC 7911** — BGP Add-Paths (related to PIC)
- Cisco: *High Availability Design Guide* (FRR, PIC)
- Juniper: *IS-IS/OSPF FRR Configuration*
- [Module 06.12: Segment Routing](../12-segment-routing/README.md)
- [Module 16.2: Advanced Segment Routing](../../16-advanced-networking/02-segment-routing/README.md)

---

<div align="center">

**[⬆ Top](#069-convergence--fast-reroute)** | **[⬅ Prev: Route Redistribution & Filtering](../08-route-redistribution-filtering/README.md)** | **[📖 Module Index](../README.md)** | **[➡ Next: Traffic Engineering →](../10-traffic-engineering/README.md)**

</div>