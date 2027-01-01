[Home](../../README.md)
> [Module 12: Network Performance & Congestion](../README.md)
> Traffic Engineering Performance

[← Previous Topic](../06-quality-of-service/README.md)
[Module Index](../README.md)
[Next Topic →](../08-network-benchmarking-tools/README.md)

---

## Module Index
- [← Previous: 06. Quality of Service →](./06-quality-of-service/README.md) | [Next: 08. Network Benchmarking Tools →](./08-network-benchmarking-tools/README.md)

---

## Traffic Engineering & Performance

Traffic Engineering (TE) optimizes network resource utilization by controlling traffic paths, balancing load, and ensuring performance objectives. It operates at L2/L3 and integrates with QoS for end-to-end guarantees.

### TE Objectives

| Objective | Metric | Technique |
|-----------|--------|-----------|
| **Load Balancing** | Link utilization variance | ECMP, UCMP, flow-based |
| **Congestion Avoidance** | Max link utilization < threshold | Path optimization, admission control |
| **Fast Reroute** | Failure recovery < 50ms | FRR, TI-LFA, IPFRR |
| **SLA Compliance** | Latency, jitter, loss per class | Constrained path, QoS binding |
| **Cost Optimization** | $/Gbps, transit vs. peering | BGP policy, path selection |

### Traditional TE: MPLS-TE (RSVP-TE)

```mermaid
graph LR
    A[Headend] -->|Path Message| B[LSP]
    B -->|Resv Message| C[Tailend]
    C -->|Label Swap| D[Transit]
    D -->|Bandwidth Reservation| E[Admission Control]
```

**Components:**
- **LSP (Label Switched Path)**: Explicit path through network
- **RSVP-TE**: Signaling for bandwidth reservation
- **CSPF (Constrained SPF)**: Path computation with constraints
- **FRR (Fast Reroute)**: Backup LSPs (link/node/SRLG protection)

**Limitations:**
- Stateful (per-LSP state at transit)
- RSVP-TE scaling issues
- Limited ECMP support
- Vendor proprietary extensions

### Modern TE: Segment Routing (SR-TE)

```mermaid
graph TD
    A[Controller/PCE] -->|Path Computation| B[SID List]
    B --> C[Headend: Push SID Stack]
    C --> D[Transit: Swap/Next SID]
    D --> E[Tailend: Pop]
    
    style A fill:#ccffcc
    style B fill:#ffffcc
```

**Key Concepts:**
- **SID (Segment Identifier)**: MPLS label or IPv6 SID
- **Node SID**: Prefix-SID (globally unique)
- **Adjacency SID**: Local link identifier
- **SID List**: Ordered segments = explicit path
- **SR-MPLS / SRv6**: Two data planes

**SR-TE Advantages:**
- Stateless transit (no LSP state)
- Native ECMP (anycast SIDs)
- Controller-friendly (PCEP, BGP-LS)
- TI-LFA (Topology Independent LFA) for <50ms FRR

### Path Computation

| Method | Description | Use Case |
|--------|-------------|----------|
| **CSPF (Local)** | Headend computes with TED | Small networks |
| **PCE (Centralized)** | Path Computation Element | Large, multi-domain |
| **PCEP** | PCE Protocol (RFC 5440) | Stateful, delegated |
| **BGP-LS** | Link-State distribution to PCE | Multi-area, multi-AS |
| **Flex-Algo** | Distributed constrained SPF | No controller needed |

**Constraints:**
- Bandwidth (available/reservable)
- Latency (cumulative)
- SRLG (Shared Risk Link Group)
- Affinity/Color (admin groups)
- Disjointness (path diversity)

### Traffic Engineering with BGP

```mermaid
graph LR
    A[BGP Policy] --> B[Community/Ext-Community]
    B --> C[Path Selection]
    C --> D[Local Pref, MED, AS_PATH]
    D --> E[Next-hop Resolution]
    E --> F[Underlay TE]
```

**Techniques:**
- **BGP PIC** (Prefix Independent Convergence): Fast failover
- **BGP-LU** (Labeled Unicast): Inter-AS MPLS
- **EPE** (Egress Peer Engineering): Control exit point
- **FlowSpec** (RFC 5575): DDoS mitigation via BGP
- **SR-Policy** via BGP (RFC 9256): Distribute SID lists

### Performance-Aware Routing

```mermaid
graph TD
    A[Telemetry] --> B[Link Metrics]
    B --> C{TE Engine}
    C -->|Latency| D[Min-delay Path]
    C -->|Utilization| E[Load Balancing]
    C -->|Loss| F[Avoid Congested]
    C -->|Cost| G[Cheapest Path]
    D --> H[Path Update]
    E --> H
    F --> H
    G --> H
```

**Data Sources:**
- **Telemetry**: gNMI, NETCONF, SNMP, IPFIX
- **Probing**: TWAMP, OWAMP, BFD
- **BGP-LS**: Topology + link attributes
- **ALTO** (RFC 7285): Application Layer Traffic Optimization

### Load Balancing Techniques

| Technique | Granularity | State | Performance |
|-----------|-------------|-------|-------------|
| **ECMP** | Per-flow (5-tuple hash) | None | Good, but polarization |
| **UCMP** | Weighted per-flow | None | Better utilization |
| **Flowlet** | Burst-aware | Flowlet state | Handles elephant flows |
| **Adaptive** | Per-packet/flowlet | Telemetry | Optimal, complex |
| **SR-TE** | Per-SR-policy | Headend only | Controller-driven |

### Capacity-Aware TE

```
Objective: Minimize max_link_utilization
Subject to: demand_matrix, topology, constraints
```

**Approaches:**
- **Offline**: Periodic optimization (hourly/daily)
- **Online**: Real-time adjustment (minutes)
- **Hybrid**: Offline plan + online adaptation

**Tools:**
- **Cariden/MATE**: WAN design & optimization
- **WANDL**: IP/MPLS planning
- **Open Source**: TopoNET, NetComplete, PyTE

### Data Center TE

```mermaid
graph TD
    A[Leaf] -->|ECMP| B[Spine]
    B -->|ECMP| C[Leaf]
    
    D[Congestion] --> E[Local Detection]
    E --> F[ECN/DCTCP]
    F --> G[Spray/Adaptive]
    
    H[Centralized] --> I[Google B4/SWAN]
    I --> J[SDN Controller]
    J --> K[Global Optimization]
```

**Approaches:**
- **Hedera** (Facebook): Flow scheduling
- **B4** (Google): Centralized TE + OpenFlow
- **SWAN** (Google WAN): Predictive + centralized
- **Jupiter** (Google DC): Clos + congestion-aware

### TE + QoS Integration

```mermaid
graph LR
    A[Traffic Class] --> B[DSCP]
    B --> C[TE Policy]
    C --> D{SR-Policy per Class}
    D -->|EF| E[Low Latency Path]
    D -->|AF4x| F[Reserved BW Path]
    D -->|BE| G[Best Effort Path]
    E --> H[Queue/Scheduler]
    F --> H
    G --> H
```

**Binding:**
- **Color/Community**: Map DSCP → SR-Policy color
- **Flex-Algo**: Per-class topology (red=voice, blue=video)
- **On-demand SR-Policy**: PCC initiates per-flow/class

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Routing (Module 06)](../06-routing/README.md) | Te | RSVP-TE/SR-TE |
| [Advanced Networking (Module 16)](../16-advanced-networking/README.md) | Sr Te | SR-TE |
| [Cloud Networking (Module 14)](../14-virtualization-and-cloud-networking/README.md) | Dci | DCI performance |


<div align="center">
**[⬆ Back to Top](#traffic-engineering-performance)** | **[📖 Module Index](../README.md)** | **[← Previous](../06-quality-of-service/README.md)** | **[Next →](../08-network-benchmarking-tools/README.md)**
</div>
