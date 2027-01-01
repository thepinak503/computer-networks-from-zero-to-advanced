# 01.3 Network Topologies

> **Module:** [01 Network Types & Architectures](../README.md) | **Topic:** 3 of 8 | **Estimated Time:** 60 min

---

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Identify and diagram the 6 fundamental topologies: bus, star, ring, mesh, tree, hybrid
- [ ] Distinguish **physical topology** (cabling) from **logical topology** (signal flow)
- [ ] Analyze trade-offs: cost, scalability, fault tolerance, performance
- [ ] Select appropriate topology for LAN, CAN, data center, and WAN scenarios

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [02. Client-Server vs Peer-to-Peer](../02-client-server-vs-peer-to-peer/README.md) | [Module 01: Network Types & Architectures](../README.md) | [04. Circuit vs Packet Switching](../04-circuit-vs-packet-switching/README.md) |

**Breadcrumb:** [Home](../../../README.md) > [Module 01](../README.md) > **01.3 Network Topologies**

---

## 📖 Related Topics

| Module | Topic | Connection |
|--------|-------|------------|
| [04 Data Link Layer](../04-data-link-layer/README.md) | MAC / STP | Ring (token), Star (Ethernet), Mesh (STP loop prevention) |
| [06 Routing](../06-routing/README.md) | Topology Discovery | OSPF/IS-IS build logical topology from physical |
| [11 Network Devices](../11-network-devices-and-infrastructure/README.md) | Switch Architecture | Star topology implemented via switch fabric |
| [14 Virtualization](../14-virtualization-and-cloud-networking/README.md) | Overlay Topologies | Virtual topologies over physical underlay |

---

## 🗺️ Topology Gallery

```mermaid
graph TB
    subgraph BUS["Bus Topology"]
        B1[Node] --- BUSLINE[/Shared Medium/]
        B2[Node] --- BUSLINE
        B3[Node] --- BUSLINE
        B4[Node] --- BUSLINE
    end
    
    subgraph STAR["Star Topology"]
        S1[Node] --- SHUB[Hub/Switch]
        S2[Node] --- SHUB
        S3[Node] --- SHUB
        S4[Node] --- SHUB
        S5[Node] --- SHUB
    end
    
    subgraph RING["Ring Topology"]
        R1[Node] --> R2[Node]
        R2 --> R3[Node]
        R3 --> R4[Node]
        R4 --> R1
    end
    
    subgraph MESH["Mesh Topology"]
        M1[Node] --- M2[Node]
        M1 --- M3[Node]
        M1 --- M4[Node]
        M2 --- M3
        M2 --- M4
        M3 --- M4
    end
    
    subgraph TREE["Tree Topology"]
        T1[Root] --> T2[Branch]
        T1 --> T3[Branch]
        T2 --> T4[Leaf]
        T2 --> T5[Leaf]
        T3 --> T6[Leaf]
        T3 --> T7[Leaf]
    end
    
    subgraph HYBRID["Hybrid Topology"]
        H1[Star] --- H2[Mesh Core]
        H2 --- H3[Tree Edge]
    end
    
    style BUS fill:#ffebee
    style STAR fill:#e8f5e9
    style RING fill:#e3f2fd
    style MESH fill:#fff3e0
    style TREE fill:#fce4ec
    style HYBRID fill:#f3e5f5
```

---

## 📊 Topology Comparison

| Topology | Physical Layout | Logical Flow | Links (N nodes) | Fault Tolerance | Scalability | Cost | Typical Use |
|---|---|---|---|---|---|---|---|
| **Bus** | Single backbone cable | Broadcast (all see all) | N-1 | ❌ Single cut = total failure | Poor (collision domain) | $ Lowest | Legacy (10BASE2/5), Industrial fieldbus |
| **Star** | Point-to-point to center | Switch forwards (unicast) | N | ✅ Link failure isolates one node | Good (port density) | $$ Medium | **Dominant LAN** (Ethernet, Wi-Fi AP) |
| **Ring** | Daisy-chain loop | Token passing / unidirectional | N | ⚠️ Single break = failure (dual ring fixes) | Moderate | $$ | FDDI, SONET, Token Ring (legacy), Metro |
| **Mesh (Full)** | Every node ↔ every node | Direct paths | N(N-1)/2 | ✅ Multiple redundant paths | Poor (cabling) | $$$$ Highest | Critical cores, HPC, small clusters |
| **Mesh (Partial)** | Selected interconnections | Routing required | < N(N-1)/2 | ✅ Good with routing | Good | $$$ | **WAN, Data Center spine-leaf**, Internet |
| **Tree** | Hierarchical branches | Aggregation up, distribution down | N-1 | ⚠️ Root/branch failure = subtree loss | Excellent | $$ | **Enterprise hierarchical**, CAN, DOCSIS |
| **Hybrid** | Combination | Mixed | Varies | Designed per segment | Excellent | $$$ | **Real-world networks** |

---

## 🔍 Deep Dive: Each Topology

### Bus Topology (Legacy)
- **Mechanism:** Shared coaxial cable, **CSMA/CD** for access
- **Signal:** Propagates both directions, absorbed by terminators
- **Failure Mode:** Cable cut → entire network down
- **Max Nodes/Segment:** 30 (10BASE2) / 100 (10BASE5)
- **Obsolete for LAN** but concepts live in:
  - **CAN Bus** (automotive, industrial)
  - **Backplane** (PCIe, memory bus)
  - **Half-duplex Wi-Fi** (logical bus on shared spectrum)

```mermaid
graph LR
    Term1[Terminator] --- Cable[/Coaxial Cable/] --- Term2[Terminator]
    Node1[Node] --- Cable
    Node2[Node] --- Cable
    Node3[Node] --- Cable
```

---

### Star Topology (Dominant Today)
- **Center:** Switch (L2) or Hub (legacy, shared bandwidth)
- **Media:** Twisted pair (Cat5e–Cat8), Fiber, Wireless (AP = center)
- **Switch Fabric:** Non-blocking, full-duplex, per-port collision domain
- **Failure Isolation:** Single link cut → only that node affected
- **Management:** Centralized monitoring, port mirroring, PoE

```mermaid
graph TB
    Switch[L2/L3 Switch\nNon-blocking Fabric]
    Node1[PC] --- Switch
    Node2[Printer] --- Switch
    Node3[AP] --- Switch
    Node4[Server] --- Switch
    Node5[IoT Gateway] --- Switch
    Switch --> Uplink[Uplink to Core]
```

<details>
<summary>💡 <strong>Why Star Won</strong></summary>

| Factor | Bus | Star |
|---|---|---|
| **Fault isolation** | None | Per-port |
| **Bandwidth scaling** | Shared (collisions) | Dedicated per port |
| **Cabling** | Single cable (cheap) | Home runs (more cable) |
| **Troubleshooting** | Hard (entire segment) | Easy (per port LEDs) |
| **Speed evolution** | Stuck at 10 Mbps | 10M → 800G+ |

**Verdict:** Cable cost became negligible; switch ASICs made dedicated bandwidth cheap. Star won.
</details>

---

### Ring Topology
- **Access:** Token passing (deterministic, no collisions)
- **Direction:** Unidirectional or bidirectional (dual ring)
- **Self-Healing:** Dual ring wraps on break (FDDI, SONET/SDH)
- **Latency:** Deterministic = N × node_delay
- **Modern Use:** Metro Ethernet rings (ERPS/G.8032), Resilient Packet Ring

```mermaid
graph LR
    A[Node A] --> B[Node B]
    B --> C[Node C]
    C --> D[Node D]
    D --> A
    classDef wrap fill:#fff9c4;
    A -.->|Wrap on failure| D
```

---

### Mesh Topology
| Variant | Connections | Routing | Use Case |
|---|---|---|---|
| **Full Mesh** | Every node ↔ every node | Direct (no routing) | Small clusters, HPC, storage replication |
| **Partial Mesh** | Selected redundant links | **Required** (OSPF, IS-IS, BGP) | **WAN, Internet, Data Center spine-leaf** |

**Data Center Spine-Leaf (Partial Mesh):**
```mermaid
graph TB
    subgraph Spine["Spine Layer (4 switches)"]
        S1[Spine 1]
        S2[Spine 2]
        S3[Spine 3]
        S4[Spine 4]
    end
    
    subgraph Leaf["Leaf Layer (8 switches)"]
        L1[Leaf 1]
        L2[Leaf 2]
        L3[Leaf 3]
        L4[Leaf 4]
        L5[Leaf 5]
        L6[Leaf 6]
        L7[Leaf 7]
        L8[Leaf 8]
    end
    
    L1 --- S1 & S2 & S3 & S4
    L2 --- S1 & S2 & S3 & S4
    L3 --- S1 & S2 & S3 & S4
    L4 --- S1 & S2 & S3 & S4
    L5 --- S1 & S2 & S3 & S4
    L6 --- S1 & S2 & S3 & S4
    L7 --- S1 & S2 & S3 & S4
    L8 --- S1 & S2 & S3 & S4
    
    style Spine fill:#e3f2fd
    style Leaf fill:#e8f5e9
```

- **Equal-cost paths:** ECMP across spines
- **Scalability:** Add leaves without touching spines
- **Failure:** Single spine/leaf loss → capacity reduction, no partition

---

### Tree Topology
- **Hierarchy:** Core → Distribution → Access (3-tier) or Collapsed Core (2-tier)
- **Root:** Core switches (high bandwidth, low latency)
- **Branches:** Distribution (policy, aggregation)
- **Leaves:** Access (end-user ports, PoE)
- **Failure Domain:** Root failure = total outage (mitigated by dual-root, MLAG)

```mermaid
graph TB
    Core1[Core 1] --- Core2[Core 2]
    Core1 --> Dist1[Dist 1]
    Core1 --> Dist2[Dist 2]
    Core2 --> Dist1
    Core2 --> Dist2
    Dist1 --> Acc1[Access 1]
    Dist1 --> Acc2[Access 2]
    Dist2 --> Acc3[Access 3]
    Dist2 --> Acc4[Access 4]
```

---

### Hybrid Topology (Real World)
All production networks are **hybrid**:
- **LAN:** Star (access) + Partial Mesh (core/distribution)
- **Data Center:** Spine-Leaf (partial mesh) + Star (ToR → servers)
- **WAN:** Mesh (core) + Tree (access/aggregation) + Ring (metro)
- **Internet:** Mesh of Autonomous Systems (BGP)

---

## 🔄 Physical vs Logical Topology

| Aspect | **Physical Topology** | **Logical Topology** |
|---|---|---|
| **Definition** | Actual cable/fiber layout | Signal / data flow paths |
| **Example** | Star cabling to switch | Bus (hub), Star (switch), Ring (token) |
| **Wi-Fi** | Star (AP center) | **Logical Bus** (CSMA/CA, shared medium) |
| **Ethernet** | Star (switch) | **Star** (switched unicast) |
| **Token Ring** | Star (MAU) | **Logical Ring** (token passing) |
| **VPN/Overlay** | Physical underlay | Virtual mesh, star, tree |

```mermaid
graph LR
    subgraph Physical["Physical: Star"]
        P1[Node] --- PS[Switch]
        P2[Node] --- PS
        P3[Node] --- PS
    end
    
    subgraph Logical["Logical: Depends on Device"]
        L1[Hub] --> LB[Logical Bus]
        L2[Switch] --> LS[Logical Star]
        L3[MAU] --> LR[Logical Ring]
    end
    
    PS -.->|If Hub| L1
    PS -.->|If Switch| L2
    PS -.->|If MAU| L3
```

---

## ✅ Knowledge Check

<details>
<summary>📝 <strong>Quick Quiz</strong></summary>

1. **Which topology provides the best fault isolation for end devices?**
   - A) Bus
   - B) Star
   - C) Ring
   - D) Full Mesh

2. **A Wi-Fi network with a single Access Point has what physical and logical topology?**
   - A) Physical Star, Logical Star
   - B) Physical Star, Logical Bus
   - C) Physical Mesh, Logical Mesh
   - D) Physical Bus, Logical Ring

3. **In a spine-leaf data center with 4 spines and 32 leaves, how many links does each leaf have?**
   - A) 4 (one to each spine)
   - B) 32 (one to each leaf)
   - C) 36 (all spines + all leaves)
   - D) 2 (redundant pair)

4. **What topology does the Internet's BGP routing table represent?**
   - A) Star
   - B) Tree
   - C) Partial Mesh
   - D) Ring

<details>
<summary>✅ <strong>Answers</strong></summary>
1. **B** — Star: link failure affects only one node
2. **B** — Physical star (all associate to AP), logical bus (shared RF medium, CSMA/CA)
3. **A** — Each leaf connects to all spines (partial mesh)
4. **C** — ASes interconnect in partial mesh via BGP peering
</details>
</details>

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| [IEEE 802.3](https://standards.ieee.org/ieee/802.3/) | Standard | Ethernet star topology |
| [IEEE 802.11](https://standards.ieee.org/ieee/802.11/) | Standard | Wi-Fi (physical star, logical bus) |
| [RFC 5709](https://datatracker.ietf.org/doc/html/rfc5709) | RFC | IS-IS (link-state, builds logical topology) |
| [Cisco Enterprise Architecture](https://www.cisco.com/c/en/us/solutions/enterprise/enterprise-network-architecture.html) | Guide | Hierarchical (tree) design |
| [Leaf-Spine Architecture](https://www.cisco.com/c/en/us/solutions/data-center-virtualization/leaf-spine-architecture.html) | Guide | Data center partial mesh |
| Tanenbaum & Wetherall, Ch. 2 | Textbook | Topology theory |

---

## 🏁 Topic Complete?

- [ ] Can draw and label all 6 fundamental topologies
- [ ] Can explain physical vs logical topology with Wi-Fi/Ethernet examples
- [ ] Can justify topology choice for LAN, DC, WAN scenarios

---

<div align="center">

**[⬆ Back to Top](#013-network-topologies)** | **[📖 Module Index](../README.md)** | **[⬅ Previous: Client-Server vs P2P](../02-client-server-vs-peer-to-peer/README.md)** | **[➡ Next: Circuit vs Packet Switching →](../04-circuit-vs-packet-switching/README.md)**

</div>