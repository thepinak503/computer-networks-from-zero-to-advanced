[Home](../../README.md)
> [Module 04: Data Link Layer](../README.md)
> 10. Spanning Tree Protocol (STP/RSTP/MSTP)

[← Previous Topic](../09-vlans-ieee-802-1q/README.md)
[Module Index](../README.md)
[Next Topic →](../11-link-aggregation/README.md)

---

# 10. Spanning Tree Protocol (STP/RSTP/MSTP)

> **Preventing loops in Layer 2 networks — The algorithm that keeps Ethernet trees loop-free**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [09. VLANs IEEE 802.1Q](../09-vlans-ieee-802-1q/README.md) | [Module 04: Data Link Layer](../README.md) | [11. Link Aggregation](../11-link-aggregation/README.md) |

**Related Topics:**
- [08. Ethernet Switching](../08-ethernet-ieee-802-3/README.md#full-duplex-switched-ethernet) — Switch learning, forwarding
- [09. VLANs](../09-vlans-ieee-802-1q/README.md) — Per-VLAN spanning tree
- [11. Link Aggregation](../11-link-aggregation/README.md) — LACP bundles as single logical link
- [14. Data Center Ethernet](../14-data-center-ethernet/README.md) — TRILL, SPB, VXLAN (modern alternatives)

---

## 🎯 Learning Objectives

- [ ] Explain why loops are fatal in Layer 2 (broadcast storms, MAC table thrashing)
- [ ] Understand STP (802.1D) algorithm: Root Bridge, Root Port, Designated Port, Blocking
- [ ] Compare STP, RSTP (802.1W), MSTP (802.1S) convergence and features
- [ ] Calculate port roles and states for a given topology
- [ ] Configure STP priorities, path costs, timers
- [ ] Understand modern alternatives: TRILL, SPB, VXLAN/EVPN

---

## 🤔 The Loop Problem

```
         ┌─────────────┐
         │   SWITCH A  │
         └──────┬──────┘
                │
        ┌───────┼───────┐
        │       │       │
   ┌────▼────┐ ┌─▼────┐ ┌▼────┐
   │SWITCH B │ │SWITCH C│ │ ... │
   └────┬────┘ └──────┘ └─────┘
        │       │
        └───────┼───────┘
                │
         ┌──────▼──────┐
         │   SWITCH D  │
         └─────────────┘
```

**Without STP**:
1. **Broadcast Storm**: Broadcast frame loops infinitely → 100% CPU, link saturation
2. **MAC Table Thrashing**: Switch learns MAC on Port 1 → sees same MAC on Port 2 → flips entry → chaos
3. **Multiple Frame Copies**: Host receives same frame multiple times

---

## 🌳 STP (802.1D) — The Classic Algorithm

### Key Concepts:

| Concept | Definition |
|---------|------------|
| **Bridge ID (BID)** | Priority (16 bits) + MAC (48 bits) — Default priority 32768 |
| **Root Bridge** | Lowest BID in network — Reference point |
| **Root Port (RP)** | Port on non-root bridge with **lowest cost to Root** |
| **Designated Port (DP)** | Port on a segment with **lowest cost to Root** (forwards) |
| **Blocking Port** | Neither RP nor DP — **Blocks** traffic (receives BPDUs only) |
| **Path Cost** | Cumulative cost from bridge to Root (per port speed) |

### Path Costs (802.1D Original / 802.1D-2004):
| Speed | Original Cost | 802.1D-2004 Cost |
|-------|---------------|------------------|
| 10 Mbps | 100 | 2,000,000 |
| 100 Mbps | 19 | 200,000 |
| 1 Gbps | 4 | 20,000 |
| 10 Gbps | 2 | 2,000 |
| 40 Gbps | — | 500 |
| 100 Gbps | — | 200 |

> **Long mode (32-bit)** used in modern networks — original 16-bit insufficient for >1 Gbps.

---

### STP Algorithm Steps:

```
1. ELECT ROOT BRIDGE
   - Lowest Bridge ID wins
   - All bridges initially think they're root
   - BPDUs propagate: "I am root, my cost = 0"

2. SELECT ROOT PORTS (Non-root bridges)
   - For each bridge: Port with lowest Root Path Cost
   - Tie-breakers: Lowest Sender BID → Lowest Sender Port ID

3. SELECT DESIGNATED PORTS (Each segment)
   - Bridge with lowest Root Path Cost on segment
   - Tie-breakers: Lowest BID → Lowest Port ID

4. BLOCK REMAINING PORTS
   - Ports that are neither RP nor DP → Blocking
```

---

### BPDU (Bridge Protocol Data Unit)

```
Configuration BPDU (sent by Root, relayed by others):
┌─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
│Protocol │Version  │Msg Type │Flags    │Root ID  │Root Path│Bridge ID│
│  2 B    │ 1 B     │ 1 B     │ 1 B     │ 8 B     │Cost 4 B │ 8 B     │
├─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
│ 0x0000  │ 0x00    │ 0x00    │ TC/TCN  │Priority+MAC│Cost    │Priority+MAC│
└─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘
                                                    │
                      ┌─────────────────────────────┘
                      ▼
              ┌─────────────┬─────────┬──────────┐
              │Port ID (2B) │Msg Age  │Max Age   │
              │             │ 2 B     │ 2 B      │
              └─────────────┴─────────┴──────────┘
                           ┌──────────┐
                           │Hello Time│ 2 B
                           │Fwd Delay │ 2 B
                           └──────────┘
```

| Timer | Default | Purpose |
|-------|---------|---------|
| **Hello Time** | 2 sec | BPDU interval |
| **Max Age** | 20 sec | Max BPDU age before discard |
| **Forward Delay** | 15 sec | Listening → Learning → Forwarding |

---

### Port States (802.1D):

| State | Forwards Data? | Learns MACs? | Processes BPDUs? | Duration |
|-------|----------------|--------------|------------------|----------|
| **Blocking** | No | No | Yes | 20 sec (Max Age) |
| **Listening** | No | No | Yes | 15 sec (Fwd Delay) |
| **Learning** | No | **Yes** | Yes | 15 sec (Fwd Delay) |
| **Forwarding** | **Yes** | **Yes** | Yes | Indefinite |
| **Disabled** | No | No | No | Admin down |

**Total Convergence**: 20 + 15 + 15 = **50 seconds** (worst case)

---

## ⚡ RSTP (802.1W) — Rapid Spanning Tree

**Key Improvements**: Sub-second convergence, no timers for port transitions.

### New Port Roles:
| Role | 802.1D Equivalent | Description |
|------|-------------------|-------------|
| **Root** | Root Port | Best path to Root |
| **Designated** | Designated Port | Best path for segment |
| **Alternate** | Blocking | Backup Root Port (different bridge) |
| **Backup** | Blocking | Backup Designated Port (same bridge) |
| **Disabled** | Disabled | Admin down |

### New Port States (only 3):
| State | Combines |
|-------|----------|
| **Discarding** | Blocking + Listening + Disabled |
| **Learning** | Learning |
| **Forwarding** | Forwarding |

### Rapid Transition Mechanisms:

| Mechanism | Description |
|-----------|-------------|
| **Edge Port** (PortFast) | Connects to end host → **Immediate Forwarding** (no BPDU expected) |
| **Point-to-Point Link** | Full-duplex → **Proposal/Agreement** handshake |
| **Proposal/Agreement** | Designated proposes → Alternate agrees → Rapid transition |

```
Proposal/Agreement Handshake:
Root (Designated)                    Non-Root (Alternate)
    │                                      │
    ├── Proposal (P) ────────────────────►│
    │     (I am Designated, sync)          │
    │                                      │
    │◄── Agreement (A) ────────────────────┤
    │     (My ports synced, safe to fwd)   │
    │                                      │
    ├── Forwarding ◄───────────────────────┤ (Rapid!)
```

### RSTP BPDU Flags:
```
Flags byte:
Bit 0: TC (Topology Change)
Bit 1: Proposal
Bit 2-3: Port Role (00=Unknown, 01=Alternate/Backup, 10=Root, 11=Designated)
Bit 4: Learning
Bit 5: Forwarding
Bit 6: Agreement
Bit 7: TC Acknowledgment
```

---

## 🌈 MSTP (802.1S) — Multiple Spanning Tree

**Problem**: Single STP for all VLANs → Some links blocked for all VLANs → Wasted bandwidth.

**Solution**: **Multiple instances** → Map VLANs to instances.

```
VLAN Mapping:
Instance 0 (CIST): VLAN 1, 10, 20, 100-200
Instance 1:        VLAN 30, 40, 50
Instance 2:        VLAN 60, 70

Each instance = Independent STP topology!
```

### MSTP Components:
| Component | Description |
|-----------|-------------|
| **CIST** (Common/Internal) | Instance 0 — Connects all MST regions |
| **MST Region** | Group of switches with same: Name, Revision, VLAN→Instance map |
| **IST** (Internal Spanning Tree) | Spanning tree within region (Instance 0) |
| **MSTI** (Multiple Spanning Tree Instance) | Instances 1-63 (or 1-15 on some hardware) |

### Configuration (must match exactly in region):
```
Name: "DC-CORE"
Revision: 1
Instance 0: VLAN 1-100, 200-300
Instance 1: VLAN 101-150
Instance 2: VLAN 151-200
```

### Hop Count (replaces Max Age):
- **Max Hops** (default 20) — Decremented per hop
- **Message Age** not used between regions

---

## 📊 STP vs RSTP vs MSTP Comparison

| Feature | STP (802.1D) | RSTP (802.1W) | MSTP (802.1S) |
|---------|--------------|---------------|---------------|
| **Convergence** | 30-50 sec | < 1 sec | < 1 sec per instance |
| **Port States** | 5 | 3 | 3 |
| **Port Roles** | 3 | 5 | 5 |
| **Link Type Awareness** | No | Yes (P2P/Edge) | Yes |
| **Proposal/Agreement** | No | Yes | Yes |
| **VLAN Support** | Single (CST) | Single (CST) | **Multiple (MSTI)** |
| **Per-VLAN Load Balancing** | No (PVST+) | No (RPVST+) | **Yes (native)** |
| **Configuration** | Simple | Simple | Complex (region sync) |
| **Scalability** | Low | Medium | **High** |

> **Cisco Proprietary**: PVST+ (Per-VLAN STP), RPVST+ (Rapid PVST+) — One STP instance per VLAN. Interoperates with MSTP via boundary ports.

---

## 🧮 Hands-On: STP Topology Analysis

```python
class STPBridge:
    def __init__(self, bridge_id, priority=32768):
        self.bridge_id = bridge_id  # (priority, mac)
        self.priority = priority
        self.mac = bridge_id[1]
        self.ports = {}  # port_id -> {'cost':, 'neighbor':}
    
    def add_link(self, port_id, cost, neighbor_bridge):
        self.ports[port_id] = {'cost': cost, 'neighbor': neighbor_bridge}

def calculate_stp(bridges):
    """Simplified STP calculation"""
    # 1. Find Root Bridge (lowest Bridge ID)
    root = min(bridges.values(), key=lambda b: b.bridge_id)
    print(f"Root Bridge: {root.mac} (Priority {root.priority})")
    
    # 2. Calculate Root Path Cost for each bridge (Dijkstra-like)
    root_path_cost = {root.mac: 0}
    root_port = {}
    designated = {}  # segment -> (bridge, port)
    
    # Simplified: assume tree topology for demo
    # Real implementation uses BPDU exchange simulation
    
    for bridge in bridges.values():
        if bridge.mac == root.mac:
            continue
        # Find lowest cost path to root
        best_cost = float('inf')
        best_port = None
        for port_id, info in bridge.ports.items():
            neighbor = info['neighbor']
            if neighbor.mac in root_path_cost:
                cost = root_path_cost[neighbor.mac] + info['cost']
                if cost < best_cost:
                    best_cost = cost
                    best_port = port_id
        if best_port:
            root_path_cost[bridge.mac] = best_cost
            root_port[bridge.mac] = best_port
            print(f"Bridge {bridge.mac}: Root Port={best_port}, Cost={best_cost}")
    
    # 3. Designated Ports (per segment)
    for bridge in bridges.values():
        for port_id, info in bridge.ports.items():
            segment = tuple(sorted([bridge.mac, info['neighbor'].mac]))
            if segment not in designated:
                designated[segment] = (bridge.mac, port_id, root_path_cost.get(bridge.mac, 0))
            else:
                cur_bridge, cur_port, cur_cost = designated[segment]
                my_cost = root_path_cost.get(bridge.mac, float('inf'))
                if my_cost < cur_cost or (my_cost == cur_cost and bridge.bridge_id < bridges[cur_bridge].bridge_id):
                    designated[segment] = (bridge.mac, port_id, my_cost)
    
    print("\nDesignated Ports:")
    for seg, (b_mac, p_id, cost) in designated.items():
        print(f"  Segment {seg}: Bridge {b_mac}, Port {p_id}, Cost {cost}")
    
    # 4. Blocking Ports
    print("\nBlocking Ports:")
    for bridge in bridges.values():
        for port_id in bridge.ports:
            is_rp = root_port.get(bridge.mac) == port_id
            seg = tuple(sorted([bridge.mac, bridge.ports[port_id]['neighbor'].mac]))
            is_dp = designated.get(seg, (None, None))[1] == port_id
            if not is_rp and not is_dp:
                print(f"  Bridge {bridge.mac}, Port {port_id} → BLOCKING")

# Example Topology
bridges = {
    'AA:AA:AA:AA:AA:AA': STPBridge((32768, 'AA:AA:AA:AA:AA:AA')),  # Root
    'BB:BB:BB:BB:BB:BB': STPBridge((32768, 'BB:BB:BB:BB:BB:BB')),
    'CC:CC:CC:CC:CC:CC': STPBridge((32768, 'CC:CC:CC:CC:CC:CC')),
}
bridges['AA:AA:AA:AA:AA:AA'].add_link(1, 4, bridges['BB:BB:BB:BB:BB:BB'])  # 1G
bridges['AA:AA:AA:AA:AA:AA'].add_link(2, 4, bridges['CC:CC:CC:CC:CC:CC'])  # 1G
bridges['BB:BB:BB:BB:BB:BB'].add_link(1, 4, bridges['AA:AA:AA:AA:AA:AA'])
bridges['BB:BB:BB:BB:BB:BB'].add_link(2, 19, bridges['CC:CC:CC:CC:CC:CC'])  # 100M
bridges['CC:CC:CC:CC:CC:CC'].add_link(1, 4, bridges['AA:AA:AA:AA:AA:AA'])
bridges['CC:CC:CC:CC:CC:CC'].add_link(2, 19, bridges['BB:BB:BB:BB:BB:BB'])

calculate_stp(bridges)
```

---

## 🔄 Modern Alternatives to STP

| Protocol | Standard | Approach | Key Benefit |
|----------|----------|----------|-------------|
| **TRILL** | RFC 6325 | IS-IS + MAC-in-MAC | **All links active**, ECMP, L3-like |
| **SPB** | 802.1aq | IS-IS + Shortest Path | All links active, ECMP, multi-topology |
| **VXLAN/EVPN** | RFC 7348/7432 | Overlay L2 over L3 | **No STP needed**, scale to 16M VNIs |
| **FabricPath** | Cisco | TRILL-like | Proprietary, data center |

### Why Move Beyond STP?
| STP Limitation | Modern Solution |
|----------------|-----------------|
| **50% links blocked** | TRILL/SPB/VXLAN use all links |
| **Single tree** | Multiple trees / ECMP |
| **Slow convergence** | Sub-second / Instant |
| **No load balancing** | ECMP / Flow-based |
| **VLAN scaling** | 4094 limit → 16M (VXLAN) |

---

## 💡 Key Takeaways

| Concept | Insight |
|---------|---------|
| **Loops = Death** | Broadcast storms, MAC thrashing, duplicate frames |
| **Root Bridge** | Lowest Bridge ID (Priority + MAC) — choose deliberately! |
| **Port Roles** | Root, Designated, Alternate, Backup — know the difference |
| **STP Timers** | Hello 2s, Max Age 20s, Fwd Delay 15s → 50s convergence |
| **RSTP** | Edge ports, P2P links, Proposal/Agreement → <1s |
| **MSTP** | Multiple instances → VLAN-to-instance mapping → Load balance |
| **PVST+/RPVST+** | Cisco per-VLAN STP — interoperates with MSTP at boundaries |
| **Modern: TRILL/SPB/VXLAN** | No blocking, ECMP, massive scale |

---

---

## ✅ Self-Check

- [ ] Can identify Root Bridge, Root Ports, Designated Ports, Blocking Ports in a topology
- [ ] Understand BPDU fields: Root ID, Root Path Cost, Bridge ID, Port ID
- [ ] Know STP timers and their impact on convergence
- [ ] Can explain RSTP Proposal/Agreement handshake
- [ ] Know MSTP components: Region, CIST, IST, MSTI
- [ ] Understand why modern networks move to TRILL/SPB/VXLAN

---

| Previous | Module Index | Next |
|----------|--------------|------|
| [09. VLANs IEEE 802.1Q](../09-vlans-ieee-802-1q/README.md) | [Module 04: Data Link Layer](../README.md) | [11. Link Aggregation](../11-link-aggregation/README.md) |

<div align="center">
**[⬆ Back to Top](#10-spanning-tree-protocol-stprstpmstp)** | **[📖 Module Index](../README.md)** | **[← Previous](../09-vlans-ieee-802-1q/README.md)** | **[Next →](../11-link-aggregation/README.md)**
</div>
