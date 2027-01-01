# 06.4 Link State Protocols (OSPF, IS-IS)

> **Module**: [06 Routing](../README.md) | **Topic**: 04 of 14 | **Estimated Time**: 90-120 min

---

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Explain the Link State paradigm: LSDB, flooding, Dijkstra SPF
- [ ] Understand OSPFv2/v3: areas, LSA types, DR/BDR, SPF calculation
- [ ] Understand IS-IS: Level 1/2, TLV encoding, NET/NSAP addressing
- [ ] Compare OSPF vs IS-IS design trade-offs
- [ ] Configure basic OSPF and IS-IS

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [03 Distance Vector Protocols](../03-distance-vector-protocols/README.md) | [Module 06: Routing](../README.md) | [05 Path Vector (BGP)](../05-path-vector-bgp/README.md) |

**Breadcrumb**: [Home](../../README.md) > [Module 06](../README.md) > **06.4 Link State Protocols**

---

## 📖 Related Topics

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Network Layer & IP](../../05-network-layer/01-network-layer-functions/README.md) | 05 | Prerequisite: IP addressing, subnetting |
| [Segment Routing](../12-segment-routing/README.md) | 06.12 | SR builds on IS-IS/OSPF extensions |
| [Cloud Networking](../../14-virtualization-and-cloud-networking/02-vxlan-evpn/README.md) | 14.2 | OSPF/IS-IS as underlay for EVPN |
| [Advanced Networking](../../16-advanced-networking/02-segment-routing/README.md) | 16.2 | SR-MPLS/SRv6 deep dive |

---

## 🔑 Key Concepts

### Link State Principle

> **"Map the entire network"** — Each router:
> - Builds **complete topology map** (LSDB)
> - Runs **Dijkstra SPF** independently
> - Computes **shortest path tree** rooted at self
> - **Floods** link-state advertisements (LSAs/LSPs) to all routers

### Link State vs Distance Vector

| Aspect | Link State (OSPF, IS-IS) | Distance Vector (RIP, EIGRP) |
|--------|--------------------------|------------------------------|
| **Topology Knowledge** | Full (LSDB) | Neighbor distances only |
| **Algorithm** | Dijkstra SPF | Bellman-Ford / DUAL |
| **Convergence** | Fast (event-driven) | Variable |
| **Hierarchy** | Areas / Levels | Flat (mostly) |
| **Loop Prevention** | Inherent (SPF tree) | Split horizon, FC |
| **Scalability** | Excellent (with hierarchy) | Limited |

---

## 🦋 OSPF (Open Shortest Path First)

### OSPF Versions
| Version | RFC | Address Family |
|---------|-----|----------------|
| OSPFv2 | 2328 | IPv4 |
| OSPFv3 | 5340 | IPv6 (and IPv4 via AF) |

### OSPF Packet Types
| Type | Name | Purpose |
|------|------|---------|
| 1 | Hello | Neighbor discovery, keepalive |
| 2 | Database Description (DD) | LSDB summary for sync |
| 3 | Link State Request (LSR) | Request missing LSAs |
| 4 | Link State Update (LSU) | Flood LSAs |
| 5 | Link State Acknowledgment (LSAck) | Reliable flooding |

### OSPF Neighbor States

```mermaid
stateDiagram-v2
    [*] --> Down
    Down --> Init : Hello received
    Init --> TwoWay : My RID in neighbor's hello
    TwoWay --> ExStart : DR/BDR election (if needed)
    ExStart --> Exchange : Master/Slave, DD exchange
    Exchange --> Loading : LSR/LSU for missing LSAs
    Loading --> Full : LSDB synchronized
    Full --> Down : Dead timer expired
```

### OSPF Area Types

```mermaid
graph TB
    subgraph Area0[Area 0 - Backbone]
        ABR1[ABR]
        ABR2[ABR]
        R1[Internal Router]
    end
    
    subgraph Area1[Area 1 - Normal]
        ABR1
        R2[Internal]
        R3[Internal]
    end
    
    subgraph Area2[Area 2 - Stub]
        ABR2
        R4[Internal]
        R5[Internal]
    end
    
    subgraph Area3[Area 3 - NSSA]
        ABR3[ABR]
        R6[Internal]
        ASBR[ASBR]
    end
    
    ABR1 --- ABR2
    ABR2 --- ABR3
    ASBR -.->|Redistribute| ABR3
    
    style Area0 fill:#e8f5e9
    style Area2 fill:#fff3e0
    style Area3 fill:#fce4ec
```

| Area Type | External Routes (Type 5) | Default Route | Use Case |
|-----------|-------------------------|---------------|----------|
| **Normal** | ✅ Allowed | ❌ | General |
| **Stub** | ❌ Blocked | ✅ Injected by ABR | Edge, no external needed |
| **Totally Stubby** | ❌ Blocked | ✅ Only default | Cisco proprietary, minimal LSDB |
| **NSSA** | ✅ Type 7 (ASBR) → Type 5 (ABR) | ✅ Optional | Connect to external AS (e.g., BGP) |
| **Totally NSSA** | Type 7 only | ✅ Only default | Cisco proprietary |

### OSPF LSA Types (v2)

| Type | Name | Originator | Scope | Description |
|------|------|------------|-------|-------------|
| 1 | Router LSA | Every router | Area | Links, interfaces, costs |
| 2 | Network LSA | DR | Area | Multi-access network, attached routers |
| 3 | Summary LSA | ABR | Inter-area | Inter-area prefixes (Type 3) |
| 4 | ASBR Summary | ABR | Inter-area | Path to ASBR |
| 5 | AS External | ASBR | AS (not stub) | Redistributed routes |
| 6 | Group Membership | — | — | MOSPF (deprecated) |
| 7 | NSSA External | ASBR | NSSA | External in NSSA |
| 8 | Link-Local Opaque | — | Link | Traffic engineering, etc. |
| 9 | Area-Local Opaque | — | Area | TE, graceful restart |
| 10 | AS-Local Opaque | — | AS | TE, etc. |
| 11 | Router LSA (v3) | Every router | Area | IPv6 links |
| 12 | Network LSA (v3) | DR | Area | IPv6 multi-access |

### DR/BDR Election (Multi-access Networks)

- **Purpose**: Reduce adjacencies from O(N²) to O(N)
- **Election**: Highest priority (default 1) → highest Router ID
- **Non-DR**: Form adjacency only with DR/BDR (2-way with others)

---

## ⚙️ IS-IS (Intermediate System to Intermediate System)

### Key Differences from OSPF

| Aspect | OSPF | IS-IS |
|--------|------|-------|
| **Standard** | IETF (RFC 2328) | ISO (ISO 10589), IETF (RFC 1195) |
| **Layer** | Runs over IP (Protocol 89) | Runs directly over L2 (CLNP) |
| **Addressing** | Router ID (IPv4) + IP prefixes | NET (NSAP) + TLV prefixes |
| **Hierarchy** | Areas (backbone = Area 0) | Level 1 / Level 2 (no backbone area) |
| **Flooding** | Per-area | Per-level |
| **Metric** | Cost (1-65535) | Narrow (0-63) / Wide (0-16M) |
| **Designated Router** | DR/BDR | DIS (no backup) |
| **TLV Extensibility** | Opaque LSAs | Native TLV (easier) |

### IS-IS Levels

```mermaid
graph TB
    subgraph L2[Level 2 - Backbone]
        L2R1[L2 Router]
        L2R2[L2 Router]
        L1L2R1[L1/L2 Router]
    end
    
    subgraph L1A[Level 1 Area A]
        L1L2R1
        L1R1[L1 Router]
        L1R2[L1 Router]
    end
    
    subgraph L1B[Level 1 Area B]
        L1L2R2[L1/L2 Router]
        L1R3[L1 Router]
    end
    
    L2R1 --- L2R2
    L2R2 --- L1L2R2
    L1L2R1 --- L1L2R2
```

- **Level 1 (L1)**: Intra-area routing (like OSPF intra-area)
- **Level 2 (L2)**: Inter-area/backbone routing (like OSPF Area 0)
- **L1/L2 Router**: Participates in both, connects L1 area to L2 backbone
- **No "Area 0"**: L2 *is* the backbone

### IS-IS NET Address Format

```
49.0001.1921.6800.1001.00
|   |    |      |      |
|   |    |      |      +-- NSEL (00 = router)
|   |    |      +---------- System ID (6 bytes, e.g., MAC or IP)
|   |    +----------------- Area ID (variable, 1-13 bytes)
|   +---------------------- AFI (49 = private)
+-------------------------- Authority and Format Identifier
```

Example: `49.0001.1921.6800.1001.00` = Area 49.0001, System ID 1921.6800.1001

### IS-IS TLV Structure (Type-Length-Value)

| TLV | Code | Description |
|-----|------|-------------|
| 1 | Area Addresses | Area IDs this router belongs to |
| 2 | IS Neighbors | Adjacencies (L1 or L2) |
| 3 | ES Neighbors | End systems (hosts) |
| 4 | Partition Designated L2 IS | (Legacy) |
| 5 | Prefix Neighbors | Reachable prefixes |
| 6 | IS Neighbor (Extended) | Wide metric support |
| 8 | Padding | Hello padding |
| 9 | LSP Entries | LSP fragments in database |
| 10 | Authentication | Password/MD5/SHA |
| 128 | IP Interface Address | IPv4 addresses |
| 130 | TE Router ID | MPLS-TE |
| 132 | IP Reachability | IPv4 prefixes (with metric) |
| 135 | Extended IP Reachability | Wide metric, sub-TLVs |
| 229 | MT IS Neighbors | Multi-topology |
| 232 | IPv6 Interface Address | IPv6 addresses |
| 235 | IPv6 Reachability | IPv6 prefixes |
| 236 | MT IPv6 Reachability | Multi-topology IPv6 |
| 237 | Dynamic Hostname | Name mapping |
| 240 | MPLS Label | SR/MPLS labels |

---

## 📊 OSPF vs IS-IS Comparison

| Factor | OSPF | IS-IS |
|--------|------|-------|
| **Maturity** | Very high | Very high |
| **IP Integration** | Native (IP protocol) | Over CLNP (no IP needed) |
| **Area Design** | Area 0 mandatory | Flexible L1/L2 |
| **Extensibility** | Opaque LSAs | Native TLV (better) |
| **MPLS-TE/SR** | Good (Opaque LSA) | Excellent (native TLV) |
| **DC/Cloud Adoption** | High | Growing (SR, EVPN) |
| **Vendor Support** | Universal | Universal |
| **Troubleshooting** | `show ip ospf ...` | `show isis ...` (less verbose) |

---

## 🔧 Configuration Examples

### OSPFv2 (Cisco)
```cisco
router ospf 1
 router-id 1.1.1.1
 network 10.1.1.0 0.0.0.255 area 0
 network 192.168.1.0 0.0.0.255 area 1
 area 1 stub no-summary        ! Totally stubby
 area 2 nssa                   ! NSSA
 passive-interface default
 no passive-interface Gi0/1
!
interface Gi0/1
 ip ospf network point-to-point
 ip ospf hello-interval 1
 ip ospf dead-interval 4
```

### OSPFv3 (Cisco)
```cisco
ipv6 router ospf 1
 router-id 1.1.1.1
 area 0 normal
 area 1 stub
!
interface Gi0/1
 ipv6 ospf 1 area 0
 ipv6 ospf network point-to-point
```

### IS-IS (Cisco)
```cisco
router isis CORE
 net 49.0001.1921.6800.1001.00
 is-type level-2-only        ! or level-1, level-1-2
 metric-style wide           ! Wide metrics (required for SR)
 log-adjacency-changes
!
interface Gi0/1
 ip router isis CORE
 isis network point-to-point
 isis circuit-type level-2-only
 isis hello-interval 1 level-2
 isis hello-multiplier 3 level-2
```

### IS-IS (Juniper)
```juniper
protocols {
    isis {
        level 1 disable;        ! Level-2 only
        interface ge-0/0/1.0 {
            level 2 {
                hello-interval 1;
                hold-time 3;
            }
        }
        interface lo0.0 {
            passive;
        }
    }
}
routing-options {
    router-id 1.1.1.1;
}
```

---

## 📋 Summary Checklist

- [ ] Link State = full topology (LSDB), Dijkstra SPF, event-driven flooding
- [ ] OSPF: Areas (backbone Area 0), LSA types 1-5,7, DR/BDR, stub/NSSA
- [ ] IS-IS: Level 1/2 (no Area 0), TLV-based, NET addressing, DIS (no BDR)
- [ ] OSPF runs over IP; IS-IS runs over L2 (CLNP) — more flexible for non-IP
- [ ] IS-IS TLV extensibility makes it preferred for SR, TE, EVPN
- [ ] Both support fast convergence: OSPF SPF throttle, IS-IS PRC (Partial Route Calculation)

---

## 🧪 Quick Self-Test

<details>
<summary><b>Q1: What is the OSPF backbone area?</b></summary>
Area 0. All inter-area traffic must transit Area 0 (or virtual-link).
</details>

<details>
<summary><b>Q2: What LSA type carries external routes in OSPF?</b></summary>
Type 5 (AS External) — originated by ASBR, flooded throughout AS (except stub/NSSA).
</details>

<details>
<summary><b>Q3: How does IS-IS differ from OSPF in hierarchy?</b></summary>
IS-IS has Level 1 (intra-area) and Level 2 (inter-area/backbone). No mandatory "Area 0" — L2 *is* the backbone. L1/L2 routers connect areas to backbone.
</details>

<details>
<summary><b>Q4: What is a DIS in IS-IS? Is there a backup?</b></summary>
Designated Intermediate System (like DR). **No backup DIS** (unlike OSPF BDR).
</details>

<details>
<summary><b>Q5: Why is IS-IS preferred for Segment Routing?</b></summary>
Native TLV extensibility (no opaque LSA complexity), easier to add SR sub-TLVs (TLV 22/23/149/150).
</details>

---

## 📚 Further Reading

- **RFC 2328** — OSPFv2
- **RFC 5340** — OSPFv3
- **RFC 1195** — IS-IS for IP (dual IS-IS)
- **ISO 10589** — IS-IS base standard
- **RFC 5302** — IS-IS Wide Metrics
- **RFC 8667** — IS-IS Extensions for Segment Routing
- Doyle, *Routing TCP/IP Vol 1* — Ch. 5 (OSPF), Ch. 6 (IS-IS)
- [Lab 06.2: OSPF Configuration](../../labs/06-ospf-config/README.md)
- [Module 06.12: Segment Routing](../12-segment-routing/README.md)
- [Module 14.2: VXLAN & EVPN](../../14-virtualization-and-cloud-networking/02-vxlan-evpn/README.md)

---

<div align="center">

**[⬆ Top](#064-link-state-protocols-ospf-isis)** | **[⬅ Prev: Distance Vector Protocols](../03-distance-vector-protocols/README.md)** | **[📖 Module Index](../README.md)** | **[➡ Next: Path Vector (BGP) →](../05-path-vector-bgp/README.md)**

</div>