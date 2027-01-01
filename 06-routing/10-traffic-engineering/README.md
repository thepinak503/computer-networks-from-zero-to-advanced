# 06.10 Traffic Engineering

> **Module**: [06 Routing](../README.md) | **Topic**: 10 of 14 | **Estimated Time**: 60-90 min

---

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Explain Traffic Engineering (TE) goals: optimize utilization, avoid congestion
- [ ] Compare RSVP-TE vs SR-TE architectures
- [ ] Understand PCEP (Path Computation Element Protocol)
- [ ] Configure basic RSVP-TE and SR-TE
- [ ] Explain FlexAlgo (Flexible Algorithm) for constraint-based routing

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [09 Convergence & Fast Reroute](../09-convergence-fast-reroute/README.md) | [Module 06: Routing](../README.md) | [11 BGP in Practice](../11-bgp-in-practice/README.md) |

**Breadcrumb**: [Home](../../README.md) > [Module 06](../README.md) > **06.10 Traffic Engineering**

---

## 📖 Related Topics

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Link State Protocols](../04-link-state-protocols/README.md) | 06.4 | OSPF/IS-IS TE extensions (Opaque LSAs / TLVs) |
| [Convergence & FRR](../09-convergence-fast-reroute/README.md) | 06.9 | FRR for TE tunnels (LFA, TI-LFA) |
| [Segment Routing](../12-segment-routing/README.md) | 06.12 | SR-TE = TE on SR |
| [Cloud Networking](../../14-virtualization-and-cloud-networking/10-dci/README.md) | 14.10 | DCI with SR-TE |
| [Advanced Networking](../../16-advanced-networking/01-mpls/README.md) | 16.1 | MPLS-TE deep dive, RSVP-TE |

---

## 🔑 Key Concepts

### What is Traffic Engineering?

> **Control traffic paths to optimize network performance** — not just shortest path

**Goals:**
- **Load balancing** across multiple paths (avoid hotspots)
- **Congestion avoidance** — steer traffic away from congested links
- **SLA compliance** — latency, jitter, bandwidth guarantees
- **Failure resilience** — fast reroute, disjoint paths
- **Cost optimization** — use cheaper links (off-peak, settlement-free)

### TE vs Traditional Routing

| Aspect | Traditional IGP (OSPF/IS-IS) | Traffic Engineering |
|--------|------------------------------|---------------------|
| **Metric** | Static (cost based on BW) | Dynamic (TE metric, constraints) |
| **Path Selection** | Shortest path only | Constrained shortest path |
| **Load Balancing** | ECMP (equal cost only) | Unequal, policy-based |
| **Reservations** | None | Bandwidth reservation (RSVP-TE) |
| **Visibility** | Local topology | End-to-end path computation |
| **Control** | Distributed | Centralized (PCE) or Distributed |

---

## 🏷️ RSVP-TE (Resource Reservation Protocol - TE)

### Architecture

```mermaid
graph TB
    subgraph Headend[Headend / Ingress LER]
        PCE[PCE Client] -->|Path Request| PCEP[PCEP Session]
        PCEP -->|Explicit Path| RSVP[RSVP-TE Signaling]
    end
    
    subgraph Core[Transit LSRs]
        RSVP -->|PATH Msg| LSR1[LSR 1]
        LSR1 -->|PATH Msg| LSR2[LSR 2]
        LSR2 -->|RESV Msg| LSR1
        LSR1 -->|RESV Msg| Headend
    end
    
    subgraph Tailend[Tailend / Egress LER]
        LSR2 -->|PATH Msg| Tailend
        Tailend -->|RESV Confirm| LSR2
    end
```

### RSVP-TE Key Concepts

| Concept | Description |
|---------|-------------|
| **LSP** | Label Switched Path — unidirectional tunnel |
| **PATH Message** | Downstream: reserves resources, carries ERO (Explicit Route Object) |
| **RESV Message** | Upstream: confirms reservation, carries label |
| **ERO** | Explicit Route Object — strict/loose hops |
| **RRO** | Record Route Object — actual path taken |
| **SESSION** | Identified by: Tunnel ID, LSP ID, Sender (Headend), Receiver (Tailend) |
| **Soft Preemption** | Graceful make-before-break for higher priority LSP |

### RSVP-TE Configuration (Cisco)

```cisco
! Enable MPLS TE globally
mpls traffic-eng tunnels
mpls traffic-eng router-id Loopback0
!
! OSPF TE extensions
router ospf 1
 mpls traffic-eng router-id Loopback0
 mpls traffic-eng area 0
!
! Interface TE config
interface Gi0/1
 mpls traffic-eng tunnels
 ip rsvp bandwidth 1000000 100000  ! Reserve 1Gbps, max single flow 100Mbps
!
! Explicit path
ip explicit-path name PATH_VIA_CORE
 next-address loose 10.2.2.2   ! Loose hop (ABR)
 next-address strict 10.3.3.3  ! Strict hop (transit)
!
! Tunnel
interface Tunnel100
 ip unnumbered Loopback0
 tunnel mode mpls traffic-eng
 tunnel destination 10.5.5.5
 tunnel mpls traffic-eng path-option 1 explicit name PATH_VIA_CORE
 tunnel mpls traffic-eng bandwidth 500000  ! 500 Mbps
 tunnel mpls traffic-eng priority 7 7      ! Setup/Hold priority
 tunnel mpls traffic-eng fast-reroute      ! FRR protection
!
! Auto-tunnel backup (for FRR)
mpls traffic-eng auto-tunnel backup
```

### RSVP-TE Limitations

| Limitation | Impact |
|------------|--------|
| **Stateful** | Core maintains per-LSP state (scalability) |
| **Signaling Overhead** | PATH/RESV per LSP |
| **No ECMP for LSP** | Single path per tunnel |
| **Complexity** | RSVP, CSPF, admission control |
| **Migration** | Hard to migrate from RSVP-TE to SR-TE |

---

## 🎯 SR-TE (Segment Routing Traffic Engineering)

> **TE without signaling** — Controller computes path, encodes as SID list, headend pushes stack

### SR-TE Architecture

```mermaid
graph TB
    subgraph Controller[SDN Controller / PCE]
        PCE[PCE] -->|Compute Path| SIDL[SID List: Adj-SID + Node-SID + Adj-SID]
        SIDL -->|PCEP / BGP-LS / NETCONF| Headend[Headend]
    end
    
    subgraph Network[SR Domain]
        Headend -->|Push SID Stack| LSR1[LSR 1]
        LSR1 -->|Pop/Swap| LSR2[LSR 2]
        LSR2 -->|Pop| Tailend[Tailend]
    end
    
    style Controller fill:#e3f2fd
    style Network fill:#e8f5e9
```

### SR-TE Policy

```mermaid
graph LR
    POL[SR-TE Policy] --> CP[Candidate Path 1: Preference 100]
    POL --> CP2[Candidate Path 2: Preference 200]
    CP --> SL1[Segment List: 16001, 16002, 16003]
    CP --> SL2[Segment List: 16004, 16005]
    CP2 --> SL3[Segment List: 16006, 16007]
    
    style POL fill:#fff3e0
```

| Component | Description |
|-----------|-------------|
| **Policy** | Named TE policy (color + endpoint) |
| **Candidate Path** | One path option with preference |
| **Segment List** | Ordered SID list (Node-SID, Adj-SID, Adj-SID) |
| **Color** | 32-bit community value (maps service to policy) |
| **Endpoint** | Destination node (tailend) |

### SR-TE Configuration (Cisco IOS-XE)

```cisco
! Global SR-TE
segment-routing traffic-eng
!
! OSPF SR-TE
router ospf 1
 mpls traffic-eng router-id Loopback0
 mpls traffic-eng area 0
 segment-routing mpls
 segment-routing prefix-sid-map advertise-local
!
! SR-TE Policy (static)
segment-routing traffic-eng
  policy POLICY_100
   color 100 end-point 10.5.5.5
   candidate-paths
    preference 100 explicit segment-list SEG_LIST_1
   !
   constraint
    maximum-bandwidth 500000
    affinity exclude-any 0x1
!
  segment-list SEG_LIST_1
   index 10 mpls label 16001  ! Node-SID R2
   index 20 mpls label 16002  ! Node-SID R3
   index 30 mpls label 16003  ! Node-SID R5
!
! Dynamic (PCEP)
segment-routing traffic-eng
  pcep
   peer 10.10.10.10 source 10.1.1.1
   stateful
  !
  policy POLICY_200
   color 200 end-point 10.5.5.5
   candidate-paths
    preference 100 dynamic
      pcep
```

### SR-TE Advantages over RSVP-TE

| Feature | RSVP-TE | SR-TE |
|---------|---------|-------|
| **Core State** | Per-LSP | None (stateless) |
| **Signaling** | RSVP PATH/RESV | None (controller pushes) |
| **Scalability** | Limited (~1000 LSPs) | **Excellent** (millions of policies) |
| **ECMP** | No | Yes (multiple segment lists) |
| **Fast Reroute** | Detour/Backup LSP | **TI-LFA (native)** |
| **Controller Integration** | PCEP (complex) | **Native (PCEP/BGP-LS)** |
| **Migration** | — | **Seamless (SR coexists with RSVP)** |

---

## 🧮 PCEP (Path Computation Element Protocol) — RFC 5440

### PCE Architecture

```mermaid
graph TB
    PCC1[PCC: Headend 1] -->|PCEP Session| PCE[PCE Server]
    PCC2[PCC: Headend 2] -->|PCEP Session| PCE
    PCC3[PCC: Headend 3] -->|PCEP Session| PCE
    
    PCE -->|BGP-LS / IGP Passive| TOPO[Network Topology DB]
    TOPO -->|TE DB| PCE
    
    PCE -->|Path Computation| PCC1
    PCE -->|LSP State Report| PCC1
    PCE -->|LSP Delegation| PCC1
```

### PCEP Key Features

| Feature | Description |
|---------|-------------|
| **Stateful PCE** | PCE maintains LSP state, can delegate control |
| **PCE-Initiated** | PCE creates LSPs (not just computes) |
| **BGP-LS** | IGP topology + TE attributes → BGP → PCE |
| **Path Computation** | CSPF with constraints (BW, latency, SRLG, affinity) |
| **Redundancy** | Active/Standby PCE, PCE groups |

---

## 🔀 FlexAlgo (Flexible Algorithm) — RFC 9350

> **Multiple SPF planes with custom metrics/constraints** — Run parallel topologies in same IGP

### FlexAlgo Concept

```mermaid
graph TB
    subgraph Default[Default Algorithm (Algo 0)]
        D1[Standard IGP Metric] --> D2[SPF Tree 0]
    end
    
    subgraph Flex1[FlexAlgo 128 - Low Latency]
        F1[Metric: Delay] --> F2[Constraint: Max Delay 10ms]
        F2 --> F3[SPF Tree 128]
    end
    
    subgraph Flex2[FlexAlgo 129 - High BW]
        G1[Metric: Inverse BW] --> G2[Constraint: Min BW 10G]
        G2 --> G3[SPF Tree 129]
    end
    
    D2 -.->|SR-TE Policy| SR1[Color 100 → Algo 0]
    F3 -.->|SR-TE Policy| SR2[Color 200 → Algo 128]
    G3 -.->|SR-TE Policy| SR3[Color 300 → Algo 129]
```

### FlexAlgo Definition (IS-IS)

```cisco
router isis CORE
 flex-algo 128
  metric-type delay
  priority 100
  affinity exclude-any 0x1
  microloop avoidance
  !
  advertisement
   prefix 10.1.1.1/32  ! Loopback for this algo
!
! Advertise delay metric
interface Gi0/1
 isis flex-algo 128 delay 1000  ! 1000 µs
```

---

## 📋 Summary Checklist

- [ ] TE = optimize traffic paths beyond shortest-path IGP
- [ ] RSVP-TE: Stateful, signaled LSPs, bandwidth reservation, limited scale
- [ ] SR-TE: Stateless, controller-computed SID lists, excellent scale, native TI-LFA
- [ ] PCEP: Protocol for PCE ↔ PCC communication (stateful, BGP-LS)
- [ ] FlexAlgo: Multiple custom SPF planes (delay, BW, etc.) in single IGP
- [ ] Migration: RSVP-TE → SR-TE via mapping server, interworking
- [ ] Best practice: SR-TE for new deployments; RSVP-TE for brownfield

---

## 🧪 Quick Self-Test

<details>
<summary><b>Q1: What is the fundamental difference between RSVP-TE and SR-TE?</b></summary>
RSVP-TE uses signaling (PATH/RESV) and maintains per-LSP state in core. SR-TE is stateless — controller computes SID list, headend pushes stack, core just forwards.
</details>

<details>
<summary><b>Q2: What is a Segment List in SR-TE?</b></summary>
Ordered list of SIDs (Node-SID, Adj-SID) that defines the explicit path through the network.
</details>

<details>
<summary><b>Q3: How does FlexAlgo enable constraint-based routing without RSVP?</b></summary>
Runs parallel SPF with custom metric (delay, inverse BW) and constraints. SR-TE policies can reference specific FlexAlgo.
</details>

<details>
<summary><b>Q4: What is BGP-LS used for in TE?</b></summary>
Carries IGP topology + TE attributes (link BW, delay, affinity) to PCE via BGP.
</details>

<details>
<summary><b>Q5: Can SR-TE and RSVP-TE coexist?</b></summary>
Yes — Mapping Server translates SR SIDs to RSVP LSPs, or vice versa. Migration is incremental.
</details>

---

## 📚 Further Reading

- **RFC 3209** — RSVP-TE
- **RFC 5440** — PCEP
- **RFC 8667** — IS-IS SR-TE
- **RFC 8727** — OSPF SR-TE
- **RFC 9350** — FlexAlgo
- **RFC 9256** — BGP-LS
- Cisco: *Segment Routing Traffic Engineering Design Guide*
- [Module 06.12: Segment Routing](../12-segment-routing/README.md)
- [Module 14.10: DCI](../../14-virtualization-and-cloud-networking/10-dci/README.md)
- [Module 16.1: MPLS-TE](../../16-advanced-networking/01-mpls/README.md)

---

<div align="center">

**[⬆ Top](#0610-traffic-engineering)** | **[⬅ Prev: Convergence & Fast Reroute](../09-convergence-fast-reroute/README.md)** | **[📖 Module Index](../README.md)** | **[➡ Next: BGP in Practice →](../11-bgp-in-practice/README.md)**

</div>