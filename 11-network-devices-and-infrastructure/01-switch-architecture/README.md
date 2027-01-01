[Home](../../README.md) > [Module 11](../README.md) > Switch Architecture

---

# Switch Architecture

> **Module 11, Topic 1** | **Status**: 📋 Planned | **Estimated Effort**: 3-4 hours

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Explain the internal architecture of modern network switches
- [ ] Describe ASIC types and their role in forwarding decisions
- [ ] Understand TCAM structure and lookup mechanisms
- [ ] Analyze buffer management strategies and congestion handling
- [ ] Compare store-and-forward vs cut-through switching
- [ ] Evaluate switch fabric designs (crossbar, shared memory, bus)

---

## 🧠 Mental Model

```
┌─────────────────────────────────────────────────────────────────┐
│                      SWITCH ARCHITECTURE                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│   ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐  │
│   │  Port 1  │    │  Port 2  │ ... │  Port N  │    │  Port M  │  │
│   │ (PHY)    │    │ (PHY)    │     │ (PHY)    │    │ (PHY)    │  │
│   └────┬─────┘    └────┬─────┘     └────┬─────┘    └────┬─────┘  │
│        │               │                │               │         │
│        └───────────────┼────────────────┼───────────────┘         │
│                        ▼                ▼                          │
│              ┌──────────────────────────────────┐                 │
│              │      INGRESS PROCESSING          │                 │
│              │  ┌─────────┐  ┌───────────────┐ │                 │
│              │  │ Parser  │  │  TCAM Lookup  │ │  MAC, VLAN,     │
│              │  │ /Edit   │  │  (L2/L3/L4)   │ │  ACL, QoS       │
│              │  └────┬────┘  └───────┬───────┘ │                 │
│              └───────┼────────────────┼────────┘                 │
│                      │                │                            │
│                      ▼                ▼                            │
│              ┌──────────────────────────────────┐                 │
│              │      SWITCH FABRIC               │                 │
│              │  ┌────────────────────────────┐  │                 │
│              │  │  Crossbar / Shared Memory  │  │  Non-blocking   │
│              │  │  or Bus-based Fabric       │  │  Switching      │
│              │  └────────────────────────────┘  │                 │
│              └────────────────┬────────────────┘                 │
│                               │                                 │
│                               ▼                                 │
│              ┌──────────────────────────────────┐                 │
│              │      EGRESS PROCESSING           │                 │
│              │  ┌─────────┐  ┌───────────────┐ │                 │
│              │  │  Queue  │  │  Scheduler    │ │  QoS, Shaping   │
│              │  │ Manager │  │  (WFQ, SP)    │ │  Prioritization │
│              │  └────┬────┘  └───────┬───────┘ │                 │
│              └───────┼────────────────┼────────┘                 │
│                      │                │                            │
│        ┌─────────────┼────────────────┼─────────────┐             │
│        ▼             ▼                ▼             ▼             │
│   ┌──────────┐ ┌──────────┐     ┌──────────┐ ┌──────────┐       │
│   │  Port 1  │ │  Port 2  │ ... │  Port N  │ │  Port M  │       │
│   └──────────┘ └──────────┘     └──────────┘ └──────────┘       │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📚 Core Concepts

### 1. Switch ASIC Architecture

| Component | Function | Key Characteristics |
|-----------|----------|---------------------|
| **Parser/Editor** | Header parsing, VLAN tag add/remove, MPLS push/pop | Fixed-function or programmable (P4) |
| **TCAM** | Exact match & LPM lookups (MAC, IP, ACL) | High power, limited capacity, O(1) lookup |
| **SRAM/Buffer** | Packet buffering, queue management | On-chip (fast, small) vs off-chip (large, slower) |
| **Traffic Manager** | Queue scheduling, congestion control, shaping | VOQ, WFQ, SP, DWRR, PFC support |
| **Fabric Interface** | Cell segmentation, fabric queuing | Credit-based flow control |

#### ASIC Evolution

| Generation | Era | Key Innovation | Example Chips |
|------------|-----|----------------|---------------|
| **1st Gen** | 1990s | Shared bus, store-and-forward | Early Catalyst |
| **2nd Gen** | 2000s | Crossbar fabric, cut-through | Broadcom StrataXGS |
| **3rd Gen** | 2010s | Deep buffers, virtual output queues | Trident, Tomahawk |
| **4th Gen** | 2020s | Programmable (P4), telemetry, AI/ML | Tofino, Jericho, Qumran |

---

### 2. TCAM (Ternary Content Addressable Memory)

```
┌─────────────────────────────────────────────────────────────┐
│                    TCAM LOOKUP FLOW                          │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│   Packet Header ──► Key Extraction ──► TCAM Search          │
│                                              │               │
│                                              ▼               │
│                                    ┌───────────────┐        │
│                                    │  Entry Match? │        │
│                                    └───────┬───────┘        │
│                                             │                │
│                                    ┌────────┴────────┐       │
│                                    ▼                 ▼       │
│                              ┌─────────┐        ┌─────────┐   │
│                              │  HIT    │        │  MISS   │   │
│                              │ Action  │        │ Default │   │
│                              │ (Forward│        │ Action  │   │
│                              │  Drop,  │        │ (Flood/ │   │
│                              │  Trap)  │        │  Drop)  │   │
│                              └─────────┘        └─────────┘   │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

**TCAM Entry Format (Example):**
```
| Valid | Priority |  Key (Mask/Value)   |  Action  |  Counters  |
|-------|----------|---------------------|----------|------------|
|   1   |    100   | MAC=00:11:22:33:44:55 | Forward |  Pkts/Bytes|
|   1   |    200   | IP=192.168.1.0/24  | Drop     |  Pkts/Bytes|
|   1   |    50    | VLAN=100           | Trap CPU |  Pkts/Bytes|
```

**Key Properties:**
- **Ternary**: Each bit = 0, 1, or X (don't care) → enables prefix matching
- **Priority-based**: Highest priority match wins
- **Parallel search**: All entries searched simultaneously → deterministic latency
- **Power-hungry**: ~10-20x SRAM power per bit

---

### 3. Buffer Architecture

#### On-Chip vs Off-Chip Buffers

| Aspect | On-Chip (SRAM) | Off-Chip (DRAM/HBM) |
|--------|----------------|---------------------|
| **Capacity** | 10-100 MB | 1-16 GB |
| **Latency** | 1-2 ns | 50-100 ns |
| **Bandwidth** | 10+ Tbps | 400-800 Gbps |
| **Cost** | High per bit | Low per bit |
| **Use Case** | Headroom, shallow queues | Deep buffering, absorption |

#### Buffer Management Strategies

```
┌─────────────────────────────────────────────────────────────┐
│              BUFFER MANAGEMENT POLICIES                      │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  1. STATIC PARTITIONING                                     │
│     ┌─────────────────────────────────────┐                 │
│     │ Port 1: 10MB  Port 2: 10MB  ...     │  Simple, wasteful│
│     └─────────────────────────────────────┘                 │
│                                                              │
│  2. DYNAMIC SHARING (Threshold-based)                       │
│     ┌─────────────────────────────────────┐                 │
│     │ Shared Pool: 100MB                  │                 │
│     │ ├─ Reserved per port: 2MB (guaranteed)               │
│     │ └─ Dynamic: up to 50MB per port (alpha=8)           │
│     └─────────────────────────────────────┘  Flexible       │
│                                                              │
│  3. PRIORITY-AWARE (PG/QoS-based)                           │
│     ┌─────────────────────────────────────┐                 │
│     │ PG0 (Network Control): 10% reserved │  No starvation  │
│     │ PG1 (High Priority): 30%            │                 │
│     │ PG2 (Best Effort): 60%              │                 │
│     └─────────────────────────────────────┘                 │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

**Key Algorithms:**
- **Tail Drop**: Simple, causes global synchronization
- **RED/WRED**: Random Early Detection, probabilistic drop
- **ECN**: Explicit Congestion Notification (mark vs drop)
- **PFC**: Priority Flow Control (per-class pause)

---

### 4. Switching Methods

| Method | Latency | Error Handling | Use Case |
|--------|---------|----------------|----------|
| **Store-and-Forward** | High (full packet) | Full CRC check | General purpose, error detection |
| **Cut-Through** | Low (header only) | No CRC, propagates errors | Low-latency, HPC, storage |
| **Fragment-Free** | Medium (64 bytes) | Checks collision window | Compromise |

```
Store-and-Forward:    [PREAMBLE][HEADER][PAYLOAD][FCS] → Verify FCS → Forward
                         ▲                                    │
                         └──────── Wait for full packet ───────┘

Cut-Through:          [PREAMBLE][HEADER] → Forward immediately
                         ▲
                         └──── Start after header (6-64 bytes) ──┘
```

---

### 5. Switch Fabric Designs

#### Crossbar Fabric
```
┌─────────────────────────────────────────────────────────────┐
│                    CROSSBAR FABRIC (N×N)                     │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│    Ingress Ports                    Egress Ports            │
│    ┌──┐ ┌──┐ ┌──┐ ┌──┐            ┌──┐ ┌──┐ ┌──┐ ┌──┐       │
│    │P1│ │P2│ │P3│ │P4│            │P1│ │P2│ │P3│ │P4│       │
│    └┬─┘ └┬─┘ └┬─┘ └┬─┘            └┬─┘ └┬─┘ └┬─┘ └┬─┘       │
│     │    │    │    │               │    │    │    │          │
│     ▼    ▼    ▼    ▼               ▼    ▼    ▼    ▼          │
│  ┌─────────────────────────────────────────────────────┐     │
│  │                  CROSSBAR MATRIX                     │     │
│  │  ┌──┬──┬──┬──┐                                       │     │
│  │  │██│  │  │  │  P1→P3                                 │     │
│  │  ├──┼──┼──┼──┤                                       │     │
│  │  │  │██│  │  │  P2→P2                                 │     │
│  │  ├──┼──┼──┼──┤                                       │     │
│  │  │  │  │██│  │  P3→P1                                 │     │
│  │  ├──┼──┼──┼──┤                                       │     │
│  │  │  │  │  │██│  P4→P4                                 │     │
│  │  └──┴──┴──┴──┘                                       │     │
│  └─────────────────────────────────────────────────────┘     │
│                                                              │
│  ✓ Non-blocking (with speedup)                              │
│  ✓ Scalable to 100s of ports                                │
│  ✗ Complex arbitration                                      │
│  ✗ O(N²) crosspoints                                        │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Fabric Comparison

| Fabric Type | Scalability | Blocking | Complexity | Examples |
|-------------|-------------|----------|------------|----------|
| **Bus** | Low (<32 ports) | Yes | Low | Legacy |
| **Crossbar** | High | No (with speedup) | Medium | Most modern |
| **Shared Memory** | Medium | No | High | Cisco Nexus 9000 |
| **Clos/Multi-stage** | Very High | No | High | Hyperscale (Juniper PTX, Arista 7800) |

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Spanning Tree Protocol (STP)** | [Module 04](../04-data-link-layer/10-spanning-tree-protocol/README.md) | Loop prevention in L2 switched networks |
| **VLANs (802.1Q)** | [Module 04](../04-data-link-layer/09-vlans/README.md) | Switch forwarding domain segmentation |
| **Ethernet Frame Format** | [Module 04](../04-data-link-layer/08-ethernet/README.md) | What switches parse and forward |
| **IP Forwarding / LPM** | [Module 05](../05-network-layer/05-ip-forwarding-longest-prefix-match/README.md) | L3 switching uses same LPM concept |
| **Linux Bridge** | [Module 14](../14-virtualization-and-cloud-networking/03-network-namespaces-linux-bridge/README.md) | Software switch implementation |

---

## 🧪 Practical Exercises

### Lab 1: Switch ASIC Exploration (Vendor CLI)
```bash
# Cisco Nexus
show hardware internal tah capacity
show hardware internal tah table utilization

# Arista EOS
show platform trident counters
show platform sand mmu

# Juniper QFX
show chassis fabric summary
show pfe statistics traffic
```

### Lab 2: Buffer Utilization Monitoring
```bash
# Monitor buffer usage over time
watch -n 1 'show hardware internal buffer-utilization'

# Check for drops
show interface counters errors | include "drop|buffer"
```

### Lab 3: TCAM Utilization
```bash
# Check TCAM usage for ACL, LPM, MAC
show platform hardware capacity tcam
show platform software fed switch active tcam utilization
```

---

## 📖 Further Reading

### Vendor Documentation
- [Broadcom StrataXGS Architecture](https://www.broadcom.com/products/ethernet-connectivity/switching/strataxgs)
- [Cisco Silicon One Architecture](https://www.cisco.com/c/en/us/products/routers/network-convergence-system-5500/silicon-one.html)
- [Arista 7800R3 Architecture](https://www.arista.com/assets/data/pdf/Whitepapers/Arista-7800R3-Architecture.pdf)
- [Juniper ExpressPlus/Penta Architecture](https://www.juniper.net/documentation/us/en/software/qfx/qfx-getting-started/topics/concept/qfx-series-packet-forwarding-engine-architecture.html)

### Academic Papers
- "The Design and Implementation of a High-Performance Switch" (McKeown et al.)
- "Buffer Sizing in High-Speed Networks" (Appenzeller et al.)
- "PIFO: Programmable Packet Scheduling" (Sivaraman et al., SIGCOMM 2016)

### Standards
- IEEE 802.1Q (VLAN bridging)
- IEEE 802.3 (Ethernet)
- IEEE 802.1Qbb (Priority-based Flow Control)

---

## 🔄 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| — | [Module 11 Overview](../README.md) | [Router Architecture →](../02-router-architecture/README.md) |

---

*Last Updated: 2024 | Module 11: Network Devices & Infrastructure*