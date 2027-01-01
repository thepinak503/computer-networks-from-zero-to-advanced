[Home](../../README.md) > [Module 11](../README.md) > Data Center Topologies

---

# Data Center Topologies

> **Module 11, Topic 7** | **Status**: 📋 Planned | **Estimated Effort**: 3-4 hours

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Explain the evolution from 3-tier to leaf-spine (Clos) architectures
- [ ] Analyze Clos network properties: non-blocking, ECMP, scalability
- [ ] Compare fat-tree, Jellyfish, BCube, and other topologies
- [ ] Understand oversubscription ratios and their impact
- [ ] Design leaf-spine fabrics for different scales (100 to 100k+ servers)
- [ ] Evaluate modern innovations: disaggregated, cell-based, optical circuit switching

---

## 🧠 Mental Model

```
┌─────────────────────────────────────────────────────────────────────┐
│                    DC NETWORK EVOLUTION                              │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  3-TIER (Traditional)          LEAF-SPINE (Clos)        MODERN      │
│  ┌─────────────┐               ┌─────────────┐          INNOVATIONS │
│  │    CORE     │               │   SPINE     │                        │
│  │  (2-4 sw)   │               │  (4-16+)    │  • Disaggregated     │
│  └──────┬──────┘               └──────┬──────┘  • Cell-based        │
│         │                             │         • Optical Circuit    │
│  ┌──────┴──────┐               ┌──────┴──────┐  • In-network compute│
│  │ AGGREGATION │               │    LEAF     │                        │
│  │  (4-8 sw)   │               │  (ToR, 1:1) │                        │
│  └──────┬──────┘               └──────┬──────┘                        │
│         │                             │                                │
│  ┌──────┴──────┐                    ECMP (N paths)                   │
│  │   ACCESS    │                  Equal cost, per-flow              │
│  │  (ToR, 1:N) │                  Hash: 5-tuple + entropy          │
│  └─────────────┘                                                │
│                                                                      │
│  Problems:                         Solutions:                       │
│  • Oversubscribed uplinks        • Non-blocking (with enough      │
│  • STP blocks links              • spines)                         │
│  • Limited ECMP paths            • All links active               │
│  • North-south optimized         • East-west optimized            │
│  • Chassis scaling limits        • Horizontal scale-out           │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 📚 Core Concepts

### 1. Clos Network (Leaf-Spine) Fundamentals

```
┌─────────────────────────────────────────────────────────────┐
│                    CLOS TOPOLOGY (3-STAGE)                   │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│   STAGE 1 (INGRESS)     STAGE 2 (MIDDLE)     STAGE 3 (EGRESS)│
│   ┌─────────────┐       ┌─────────────┐       ┌─────────────┐ │
│   │   LEAF 1    │       │  SPINE 1    │       │   LEAF 1    │ │
│   │  (n ports)  │───────│  (m ports)  │───────│  (n ports)  │ │
│   └─────────────┘       └─────────────┘       └─────────────┘ │
│        │                     │                     │           │
│        │                     │                     │           │
│   ┌─────────────┐       ┌─────────────┐       ┌─────────────┐ │
│   │   LEAF 2    │       │  SPINE 2    │       │   LEAF 2    │ │
│   │  (n ports)  │───────│  (m ports)  │───────│  (n ports)  │ │
│   └─────────────┘       └─────────────┘       └─────────────┘ │
│        │                     │                     │           │
│        │         ...        │         ...        │           │
│        │                     │                     │           │
│   ┌─────────────┐       ┌─────────────┐       ┌─────────────┐ │
│   │   LEAF k    │       │  SPINE m    │       │   LEAF k    │ │
│   │  (n ports)  │───────│  (m ports)  │───────│  (n ports)  │ │
│   └─────────────┘       └─────────────┘       └─────────────┘ │
│                                                              │
│   PROPERTIES:                                               │
│   • Each leaf connects to ALL spines (full mesh)           │
│   • Each spine connects to ALL leaves (full mesh)          │
│   • No direct leaf-leaf or spine-spine connections         │
│   • N = leaf ports to servers, M = spine ports to leaves   │
│   • Total servers = k × n                                   │
│   • Non-blocking if: m ≥ n (for 3-stage)                   │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Clos Design Parameters

| Parameter | Symbol | Typical Value | Description |
|-----------|--------|---------------|-------------|
| **Leaf downlinks** | n | 48, 64 | Ports to servers (25G/100G) |
| **Leaf uplinks** | m | 4-8 | Ports to spines (100G/400G) |
| **Number of leaves** | k | m | Limited by spine ports |
| **Number of spines** | s | 4, 8, 16 | Typically 2× redundancy |
| **Oversubscription** | n/m | 3:1, 1.5:1, 1:1 | Downlink:Uplink ratio |
| **Total servers** | k×n | 100-100k+ | Scale target |

#### Oversubscription Ratios
```
┌─────────────────────────────────────────────────────────────┐
│                  OVERSUBSCRIPTION EXAMPLES                   │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  3:1 OVERSUBSCRIPTION (Common)                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Leaf: 48 × 25G downlinks = 1.2 Tbps               │    │
│  │  Leaf: 4  × 100G uplinks  = 400 Gbps               │    │
│  │  Ratio: 1.2T / 400G = 3:1                          │    │
│  │  Spines needed: 4 (for redundancy)                 │    │
│  │  Total fabric: 4 spines × 48 leaves = 192 links    │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  1.5:1 OVERSUBSCRIPTION (Performance)                       │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Leaf: 48 × 25G downlinks = 1.2 Tbps               │    │
│  │  Leaf: 8  × 100G uplinks  = 800 Gbps               │    │
│  │  Ratio: 1.2T / 800G = 1.5:1                        │    │
│  │  Spines needed: 8                                   │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  1:1 NON-BLOCKING (HPC, Storage)                            │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Leaf: 32 × 100G downlinks = 3.2 Tbps              │    │
│  │  Leaf: 32 × 100G uplinks  = 3.2 Tbps               │    │
│  │  Ratio: 1:1                                         │    │
│  │  Spines needed: 32 (large chassis or multi-chassis) │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

### 2. 5-Stage Clos (Large Scale)

```
┌─────────────────────────────────────────────────────────────┐
│                    5-STAGE CLOS (FOLDING)                    │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  For scaling beyond single fabric (100k+ servers)          │
│                                                              │
│  SUPERSPINE LAYER                                           │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐   │    │
│  │  │ Pod 1   │ │ Pod 2   │ │ Pod 3   │ │ Pod N   │   │    │
│  │  │ (3-stage│ │ (3-stage│ │ (3-stage│ │ (3-stage│   │    │
│  │  │  Clos)  │ │  Clos)  │ │  Clos)  │ │  Clos)  │   │    │
│  │  └────┬────┘ └────┬────┘ └────┬────┘ └────┬────┘   │    │
│  │       │           │           │           │          │    │
│  │       └───────────┼───────────┼───────────┘          │    │
│  │                   ▼           ▼                      │    │
│  │         ┌─────────────────────────┐                  │    │
│  │         │     SUPERSPINES         │  (Interconnect   │    │
│  │         │  (4-16 switches)        │   pods)          │    │
│  │         └─────────────────────────┘                  │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  Each Pod: 3-stage Clos (k leaves, m spines)               │
│  Pod connects to ALL superspines                           │
│  Superspine connects to ALL pods                           │
│                                                              │
│  Total capacity: Pods × k × n servers                      │
│  Example: 16 pods × 32 leaves × 48 servers = 24,576 servers │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

### 3. Alternative Topologies

#### Fat-Tree (k-ary n-tree)
```
┌─────────────────────────────────────────────────────────────┐
│                    FAT-TREE (k=4, 3-level)                   │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  LEVEL 2 (CORE)         k/2 = 2 switches                    │
│  ┌─────────┐ ┌─────────┐                                     │
│  │ Core 1  │ │ Core 2  │  Each core connects to             │
│  └────┬────┘ └────┬────┘  ALL pods (k pods)                 │
│       │           │                                       │
│  LEVEL 1 (AGG)      k = 4 pods, each has                   │
│  ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐                           │
│  │ A11 │ │ A12 │ │ A21 │ │ A22 │  k/2 = 2 agg switches   │
│  └──┬──┘ └──┬──┘ └──┬──┘ └──┬──┘  Each connects to         │
│     │       │       │       │      k/2 core, k/2 edge     │
│  LEVEL 0 (EDGE)                                              │
│  ┌──┐ ┌──┐ ┌──┐ ┌──┐ ┌──┐ ┌──┐ ┌──┐ ┌──┐                  │
│  │E1│ │E2│ │E3│ │E4│ │E5│ │E6│ │E7│ │E8│  k = 8 edge      │
│  └──┘ └──┘ └──┘ └──┘ └──┘ └──┘ └──┘ └──┘  Each: k/2 down  │
│     │       │       │       │       │       │       │      │
│  SERVERS (k/2 = 2 per edge = 16 servers)                   │
│                                                              │
│  Properties:                                                │
│  • Same bisection bandwidth as Clos                        │
│  • Symmetric, recursive structure                          │
│  • k must be even                                          │
│  • Common in HPC (Cray, InfiniBand)                        │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Jellyfish (Random Regular Graph)
```
┌─────────────────────────────────────────────────────────────┐
│                    JELLYFISH TOPOLOGY                        │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  CONCEPT:                                                   │
│  • Random r-regular graph (each switch degree = r)         │
│  • Servers attach to random switches                       │
│  • No hierarchical structure                               │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                                                      │    │
│  │      ●───●───●                                      │    │
│  │     / \   / \   \                                    │    │
│  │    ●   ●─●   ●  ●──●                                 │    │
│  │     \ /   \ /      \                                 │    │
│  │      ●─────●───────●  (r=4 regular graph)           │    │
│  │     / \   / \   /  /                                 │    │
│  │    ●   ●─●   ●──●                                    │    │
│  │     \ /   \ /                                        │    │
│  │      ●─────●                                         │    │
│  │                                                      │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  Advantages:                                                │
│  • Incremental expansion (add 1 switch at a time)          │
│  • Better path diversity (many equal-length paths)         │
│  • Higher capacity for same # ports                        │
│  • Graceful degradation                                     │
│                                                              │
│  Challenges:                                                │
│  • Routing complexity (need VLB or SOURCE routing)         │
│  • Cable management (random connections)                   │
│  • Operational unfamiliarity                                │
│  • Not vendor-supported                                     │
│                                                              │
│  Use Cases: Research, very large scale (>100k)             │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### BCube (Server-Centric)
```
┌─────────────────────────────────────────────────────────────┐
│                    BCUBE TOPOLOGY                            │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  CONCEPT: Servers have multiple NICs, act as switches      │
│  • BCube_k: k levels, servers have (k+1) ports             │
│  • Level 0: n servers per mini-switch                       │
│  • Level 1: n mini-switches interconnected                 │
│  • ...                                                       │
│                                                              │
│  BCube_1 (k=1):                                             │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Servers: 8 (2 per mini-switch × 4 switches)       │    │
│  │  Each server: 2 NICs                               │    │
│  │                                                      │    │
│  │  Mini-switch 0: Server 0, 1  ←→  Mini-switch 1     │    │
│  │  Mini-switch 2: Server 2, 3  ←→  Mini-switch 3     │    │
│  │                                                      │    │
│  │  Server 0: Port 0→MS0, Port 1→MS1                  │    │
│  │  Server 1: Port 0→MS0, Port 1→MS2                  │    │
│  │  Server 2: Port 0→MS2, Port 1→MS3                  │    │
│  │  ...                                               │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  Advantages:                                                │
│  • No dedicated network switches (servers do switching)    │
│  • Graceful performance degradation                         │
│  • High aggregate bandwidth                                 │
│                                                              │
│  Challenges:                                                │
│  • Server CPU overhead for forwarding                       │
│  • Complex routing (source routing)                         │
│  • Not commodity hardware                                   │
│                                                              │
│  Use Cases: Container clusters, research                    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

### 4. Topology Comparison

| Topology | Scale | Bisection BW | Expansion | Routing | Vendor Support |
|----------|-------|--------------|-----------|---------|----------------|
| **3-Tier** | Small | Low (oversubscribed) | Chassis-limited | STP/L3 | Universal |
| **Leaf-Spine (3-stage)** | Medium-Large | High (configurable) | Add leaf/spine | ECMP | Universal |
| **5-Stage Clos** | Very Large | Very High | Add pods | ECMP + BGP | Major vendors |
| **Fat-Tree** | HPC/Large | Optimal | Symmetric only | ECMP | HPC vendors |
| **Jellyfish** | Extreme | Highest | Incremental | VLB/Valiant | Research only |
| **BCube** | Container | High | Server-centric | Source routing | Research |

---

### 5. Modern Innovations

#### Disaggregated Cell Fabric (Cisco Silicon One, Broadcom Jericho)
```
┌─────────────────────────────────────────────────────────────┐
│              DISAGGREGATED CELL FABRIC                       │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  TRADITIONAL: Fixed chassis (line cards + fabric cards)    │
│  ───────────────────────────────────────────────────────── │
│  • Fixed port density, fixed fabric capacity               │
│  • Upgrade = forklift                                       │
│  • Fabric = single chassis                                 │
│                                                              │
│  DISAGGREGATED:                                             │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  FABRIC LAYER (Cell Switches)                       │    │
│  │  • Fixed-cell switching (72-byte cells)             │    │
│  │  • No packet parsing in fabric                      │    │
│  │  • Scale to 1000+ ports, 51.2 Tbps+                 │    │
│  │  • Independent of interface speed                   │    │
│  └─────────────────────────────────────────────────────┘    │
│                          │                                    │
│                          ▼                                    │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  INTERFACE LAYER (Router/Leaf)                      │    │
│  │  • Packet processing, routing, features             │    │
│  │  • Segment into cells, send to fabric               │    │
│  │  • Mix speeds: 100G, 400G, 800G on same fabric     │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  Benefits:                                                  │
│  • Independent scaling of fabric vs interfaces             │
│  • Pay-as-you-grow                                          │
│  • Uniform latency (cell-based)                            │
│  • Simplified spare management                              │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Optical Circuit Switching (OCS)
```
┌─────────────────────────────────────────────────────────────┐
│              OPTICAL CIRCUIT SWITCHING (OCS)                 │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  CONCEPT: Switch light directly, no O-E-O conversion       │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  ELECTRICAL PACKET SWITCHING (Today)                │    │
│  │  Light → Electrical → Process → Electrical → Light  │    │
│  │  Latency: ~1-5μs per hop                           │    │
│  │  Power: High (SerDes, DSP, processing)             │    │
│  │  Cost: High (optics + ASIC)                         │    │
│  └─────────────────────────────────────────────────────┘    │
│                          │                                    │
│                          ▼                                    │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  OPTICAL CIRCUIT SWITCHING (Emerging)               │    │
│  │  Light → MEMS/WSS/Phased Array → Light             │    │
│  │  Latency: ~10-100μs (reconfiguration)              │    │
│  │  Power: 10-100x lower                               │    │
│  │  Cost: Lower (passive optical)                      │    │
│  │                                                      │    │
│  │  Use Cases:                                        │    │
│  │  • Elephant flows (ML training, backup)            │    │
│  │  • Predictable, long-lived circuits                │    │
│  │  • Hybrid: Packet for mice, Optical for elephants  │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  Technologies: MEMS, Liquid Crystal, Phased Array, SOA     │
│  Projects: Google Jupiter (OCS), Microsoft Project Sirius   │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Data Center Ethernet (PFC, ETS, DCBX)** | [Module 04](../04-data-link-layer/14-data-center-ethernet/README.md) | Lossless Ethernet for storage |
| **Routing / ECMP** | [Module 06](../06-routing/07-routing-metrics-path-selection/README.md) | ECMP hashing in leaf-spine |
| **Segment Routing** | [Module 06](../06-routing/12-segment-routing/README.md) | SR in data center fabric |
| **VXLAN/EVPN** | [Module 14](../14-virtualization-and-cloud-networking/02-vxlan-evpn/README.md) | Overlay on leaf-spine underlay |
| **Cloud Networking** | [Module 14](../14-virtualization-and-cloud-networking/07-cloud-networking/README.md) | VPC/VNet topologies |
| **Time-Sensitive Networking (TSN)** | [Module 16](../16-advanced-networking/11-time-sensitive-networking/README.md) | Deterministic DC fabrics |

---

## 🧪 Practical Exercises

### Lab 1: Leaf-Spine Design Calculator
```python
#!/usr/bin/env python3
"""
Leaf-Spine Fabric Designer
Calculates fabric parameters for given requirements
"""

def design_fabric(servers_per_rack, rack_uplinks, server_speed, uplink_speed, 
                  oversubscription_target, redundancy=2):
    """
    servers_per_rack: servers per leaf (typically 20-48)
    rack_uplinks: uplink ports per leaf (4, 6, 8)
    server_speed: 25, 100, 200, 400 (Gbps)
    uplink_speed: 100, 200, 400 (Gbps)
    oversubscription_target: 3, 1.5, 1 (ratio)
    """
    
    downlink_bw = servers_per_rack * server_speed
    uplink_bw = rack_uplinks * uplink_speed
    actual_oversub = downlink_bw / uplink_bw
    
    # Calculate required spines
    # Each leaf needs 'rack_uplinks' connections to spines
    # With redundancy, need at least redundancy spines
    min_spines = max(rack_uplinks, redundancy)
    
    # Max leaves per spine = spine_ports / rack_uplinks
    # Assuming spine has same port count as leaf uplinks * some factor
    spine_ports = 32  # Typical 32-port 400G spine
    max_leaves_per_spine = spine_ports // rack_uplinks
    
    total_leaves = min_spines * max_leaves_per_spine
    total_servers = total_leaves * servers_per_rack
    
    print(f"=== Leaf-Spine Design ===")
    print(f"Per Rack: {servers_per_rack} servers × {server_speed}G = {downlink_bw} Gbps downlink")
    print(f"Per Leaf: {rack_uplinks} uplinks × {uplink_speed}G = {uplink_bw} Gbps uplink")
    print(f"Actual Oversubscription: {actual_oversub:.1f}:1 (target: {oversubscription_target}:1)")
    print(f"Min Spines (redundancy): {min_spines}")
    print(f"Max Leaves per Spine: {max_leaves_per_spine}")
    print(f"Total Fabric Capacity: {total_leaves} leaves, {total_servers:,} servers")
    
    return {
        'leaves': total_leaves,
        'spines': min_spines,
        'servers': total_servers,
        'oversubscription': actual_oversub
    }

# Example: 48 servers/rack, 25G, 4×100G uplinks, 3:1 target
design_fabric(48, 4, 25, 100, 3)

# Example: 32 servers/rack, 100G, 8×400G uplinks, 1:1 target
design_fabric(32, 8, 100, 400, 1)
```

### Lab 2: BGP Unnumbered / IPv6 Underlay (FRR)
```bash
# FRR configuration for leaf-spine underlay
# Leaf 1
router bgp 65001
  bgp router-id 10.0.0.1
  neighbor SPINE peer-group
  neighbor SPINE remote-as external
  neighbor SPINE capability extended-nexthop
  neighbor swp1 interface peer-group SPINE
  neighbor swp2 interface peer-group SPINE
  neighbor swp3 interface peer-group SPINE
  neighbor swp4 interface peer-group SPINE
  !
  address-family ipv4 unicast
    network 10.0.0.1/32
    neighbor SPINE activate
    neighbor SPINE prefix-list LOOPBACKS in
  exit-address-family
  !
  address-family ipv6 unicast
    neighbor SPINE activate
  exit-address-family

# Spine 1
router bgp 65000
  bgp router-id 10.0.0.100
  neighbor LEAF peer-group
  neighbor LEAF remote-as external
  neighbor LEAF capability extended-nexthop
  neighbor swp1 interface peer-group LEAF
  neighbor swp2 interface peer-group LEAF
  ...
  !
  address-family ipv4 unicast
    neighbor LEAF activate
    neighbor LEAF route-reflector-client
  exit-address-family
```

### Lab 3: ECMP Hashing Verification
```bash
# Check ECMP paths
ip route get 10.0.1.1 from 10.0.0.1 iif eth0
# Multiple nexthops shown

# Test flow hashing
# Linux: flow hash uses 5-tuple + secret
# Verify per-flow consistency
for i in {1..10}; do
  ip route get 10.0.1.1 from 10.0.0.1 iif eth0 \
    sport $((20000+i)) dport 80
done | grep -c "nexthop via"

# Check hardware ECMP (vendor CLI)
# Cisco NX-OS:
show ip route 10.0.1.1/32 detail
show forwarding distribution ip 10.0.1.1

# Arista EOS:
show ip route 10.0.1.1/32
show platform fm6000 ecmp 10.0.1.1
```

### Lab 4: Cable Planning for Leaf-Spine
```bash
# Calculate fiber requirements
# 48 leaves × 4 uplinks = 192 leaf-spine links
# Each link: 2 fibers (Tx/Rx) × 2 (A/B side for redundancy) = 4 fibers
# Total fibers: 192 × 4 = 768 fibers
# MPO-12 cables: 768 / 12 = 64 cables
# MPO-24 cables: 768 / 24 = 32 cables

# Patch panel planning
# 48 leaves × 1 panel = 48 leaf panels
# 8 spines × 1 panel = 8 spine panels
# Each panel: 48 ports (MPO-12 = 4 cables per panel)

# Color coding
# Spine 1-4: Aqua (OM4) / Yellow (OS2)
# Spine 5-8: Violet (OM4) / Violet (OS2) 
# Leaf uplinks: Match spine color
```

---

## 📖 Further Reading

### Architecture Papers
- "A Scalable, Commodity Data Center Network Architecture" (Al-Fares et al., SIGCOMM 2008) - Fat-tree
- "Jellyfish: Networking Data Centers Randomly" (Singla et al., NSDI 2012)
- "BCube: A High Performance, Server-centric Network Architecture" (Guo et al., SIGCOMM 2009)
- "Cisco Silicon One Architecture" - Disaggregated cell fabric

### Vendor Design Guides
- [Arista Leaf-Spine Design Guide](https://www.arista.com/assets/data/pdf/Design-Guides/Leaf-Spine-Design-Guide.pdf)
- [Cisco Nexus 9000 Leaf-Spine](https://www.cisco.com/c/en/us/td/docs/switches/datacenter/nexus9000/sw/design_guide/b_N9K_Design_Guide.html)
- [Juniper QFX Series Fabric Design](https://www.juniper.net/documentation/us/en/software/qfx/qfx-fabric-design/topics/concept/fabric-design-overview.html)
- [NVIDIA Spectrum Ethernet Fabric](https://www.nvidia.com/en-us/networking/ethernet-switching/spectrum/)

### Tools
- [NetBox](https://netbox.dev/) - DCIM with topology visualization
- [Nautobot](https://nautobot.com/) - Network automation platform
- [GraphViz](https://graphviz.org/) - Topology diagramming
- [Draw.io](https://draw.io/) - Network diagrams

---

## 🔄 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [← Cabling & Structured Wiring](../06-cabling-structured-wiring/README.md) | [Module 11 Overview](../README.md) | [Power & Cooling →](../08-power-cooling/README.md) |

---

*Last Updated: 2024 | Module 11: Network Devices & Infrastructure*