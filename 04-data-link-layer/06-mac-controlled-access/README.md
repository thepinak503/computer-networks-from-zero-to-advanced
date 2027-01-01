[Home](../../README.md)
> [Module 04: Data Link Layer](../README.md)
> 06. MAC Controlled Access

[← Previous Topic](../05-mac-random-access/README.md)
[Module Index](../README.md)
[Next Topic →](../07-mac-channelization/README.md)

---

# 06. MAC Controlled Access

> **How do we share a medium with guaranteed access and no collisions?**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [05. MAC Random Access](../05-mac-random-access/README.md) | [Module 04: Data Link Layer](../README.md) | [07. MAC Channelization](../07-mac-channelization/README.md) |

**Related Topics:**
- [05. MAC Random Access](../05-mac-random-access/README.md) — CSMA/CD, CSMA/CA
- [07. MAC Channelization](../07-mac-channelization/README.md) — FDMA, TDMA, OFDMA
- [13. Wi-Fi Data Link](../13-wifi-data-link/README.md#pcf-hcf) — PCF (polling), HCF/EDCA (controlled)
- [14. Data Center Ethernet](../14-data-center-ethernet/README.md) — DCB, PFC, ETS (controlled)

---

## 🎯 Learning Objectives

- [ ] Distinguish random access from controlled access
- [ ] Explain Polling, Token Passing, and Reservation protocols
- [ ] Analyze throughput, delay, and fairness of each
- [ ] Understand IEEE 802.5 Token Ring and 802.4 Token Bus
- [ ] Identify modern controlled access (PCF, HCF, DCB, TSN)

---

## 🤔 Why Controlled Access?

**Random access (CSMA)** problems:
- **Collisions** waste bandwidth
- **Unbounded delay** — no guarantee when you'll transmit
- **Unfairness** — aggressive nodes win
- **Inefficient at high load** — throughput drops

**Controlled access** provides:
- ✅ **No collisions** (deterministic)
- ✅ **Bounded latency** (max wait = known)
- ✅ **Fairness** (every node gets turn)
- ✅ **High utilization** at heavy load

---

## 1. Polling (Centralized)

**Central controller (master)** polls each secondary in turn.

```
Controller          Secondary 1    Secondary 2    Secondary 3
  │                    │              │              │
  ├── Poll ───────────►│              │              │
  │                    │              │              │
  │◄── Data ───────────┤              │              │
  │                    │              │              │
  ├── Poll ──────────────────────────►│              │
  │                    │              │              │
  │◄── Data ──────────────────────────┤              │
  │                    │              │              │
  ├── Poll ────────────────────────────────────────►│
  │                    │              │              │
  │◄── No Data ─────────────────────────────────────┤
```

### Variants:
| Variant | Description |
|---------|-------------|
| **Roll-call polling** | Fixed order, every node polled each cycle |
| **Hub polling** | Controller polls hub, hub polls its nodes (hierarchical) |
| **Adaptive polling** | Skip idle nodes, poll active ones more often |

### Performance:
| Metric | Formula |
|--------|---------|
| **Poll overhead** | N × T_poll per cycle |
| **Max throughput** | (T_data) / (T_poll + T_data + T_prop) |
| **Max delay** | N × (T_poll + T_data) — if all have data |

### Used In:
- **Bluetooth** (Master polls slaves)
- **IEEE 802.11 PCF** (Point Coordination Function — rarely used)
- **DOCSIS** (Cable modem — CMTS polls modems)
- **Industrial** (Modbus, PROFIBUS master-slave)

---

## 2. Token Passing (Distributed)

**Token** = Special frame granting transmission right. Passed in logical ring.

```
Logical Ring:
  ┌─────────┐     ┌─────────┐     ┌─────────┐
  │ Node A  │────►│ Node B  │────►│ Node C  │
  └─────────┘     └─────────┘     └─────────┘
       ▲                                    │
       └────────────────────────────────────┘
              Token circulates
```

### Token Frame:
```
┌─────────┬─────────┬─────────┬─────────┐
│ Start   │ Access  │ End     │ FCS     │
│ Delim   │ Control │ Delim   │         │
│ 1 byte  │ 1 byte  │ 1 byte  │ 4 bytes │
└─────────┴─────────┴─────────┴─────────┘
Access Control: P(riority) | T(oken) | M(onitor) | Reserved
```

### Operation:
1. **Idle**: Token circulates
2. **Node has data**: Seizes token → Changes T bit → Sends data frames
3. **After data**: Releases new token
4. **No data**: Passes token immediately

### Token Holding Time (THT):
- Max time a node can hold token
- Ensures **bounded latency** for others
- THT = (Ring latency) / N (fair share)

### Used In:
| Standard | Name | Speed | Topology |
|----------|------|-------|----------|
| **IEEE 802.5** | Token Ring | 4/16 Mbps | Physical star, logical ring |
| **IEEE 802.4** | Token Bus | 1/5/10 Mbps | Physical bus, logical ring |
| **FDDI** | Fiber Distributed Data Interface | 100 Mbps | Dual ring (counter-rotating) |
| **RPR/IEEE 802.17** | Resilient Packet Ring | Up to 10 Gbps | Dual ring, spatial reuse |

---

## 3. IEEE 802.5 Token Ring

### Frame Format:
```
┌────────┬────────┬────────┬────────────┬─────┬─────┐
│ SD     │ AC     │ FC     │ Dest/Src   │ Info│ FCS │
│ 1 byte │ 1 byte │ 1 byte │ 6+6 bytes  │ var │ 4 B │
└────────┴────────┴────────┴────────────┴─────┴─────┘
  SD = Start Delimiter (J K 0 J K 0 0 0) — coding violation
  AC = Access Control (PPP T M RRR)
  FC = Frame Control (type: MAC/LLC)
```

### Priority Mechanism:
- **8 priority levels (0-7)** in AC field
- Node can reserve priority → Next token at that priority
- **Stack mechanism** restores previous priority

### Ring Maintenance:
| Function | Mechanism |
|----------|-----------|
| **Monitor** | One node (highest MAC) detects lost token, orphan frames |
| **Beaconing** | Fault isolation — nodes send beacon if upstream fails |
| **Insertion** | New node waits for token, claims monitor if needed |

---

## 4. Reservation Protocols

**Reservation frame** precedes data — reserve slots in a cycle.

```
Cycle:
┌──────────────┬──────────────────────────────────────┐
│ Reservation  │              Data Slots              │
│   Interval   │  Slot 1 │ Slot 2 │ ... │ Slot N      │
├──────────────┼─────────┼────────┼─────┼────────────┤
│ Minislots    │  Node A │  Node B│ ... │  Node N     │
└──────────────┴─────────┴────────┴─────┴────────────┘
```

### Types:
| Protocol | Reservation Method |
|----------|-------------------|
| **PRMA** (Packet Reservation MA) | Contention minislots, then reserved |
| **DQRUMA** (Distributed Queueing) | Implicit reservation via queue position |
| **BRAM** (Broadcast Recognition) | Collision on minislot = reservation request |

### Used In:
- **Satellite** (DAMA — Demand Assigned Multiple Access)
- **Cellular** (GSM reservation for signaling)
- **WiMAX** (802.16) — reservation-based uplink

---

## 5. Modern Controlled Access

### 5.1 IEEE 802.11 PCF / HCF
| Mode | Mechanism | Status |
|------|-----------|--------|
| **PCF** (Point Coordination) | AP polls stations (poll list) | Mandatory, rarely implemented |
| **HCF** (Hybrid Coordination) | HCF Controlled Channel Access (HCCA) — AP schedules TXOPs | 802.11e (WMM), used in voice/video |
| **EDCA** (Enhanced DCF) | Not fully controlled — prioritized random access | 802.11e, widely used |

### 5.2 Data Center Bridging (DCB) / TSN
| Protocol | Standard | Purpose |
|----------|----------|---------|
| **PFC** (Priority Flow Control) | 802.1Qbb | Per-priority pause — lossless |
| **ETS** (Enhanced Transmission Selection) | 802.1Qaz | Bandwidth allocation per traffic class |
| **Qcn** (Quantized Congestion Notification) | 802.1Qau | End-to-end congestion control |
| **TSN** (Time-Sensitive Networking) | 802.1AS, 802.1Qbv, etc. | Deterministic latency, scheduled traffic |

### 5.3 Time-Aware Shaper (802.1Qbv / TSN)
```
Time Cycle (e.g., 1 ms):
┌─────────┬─────────┬─────────┬─────────┬─────────┐
│ Gate 7  │ Gate 6  │ Gate 5  │ Gate 4  │ Gate 3  │  ← Scheduled (closed/open)
│ Open    │ Closed  │ Open    │ Closed  │ Open    │
├─────────┼─────────┼─────────┼─────────┼─────────┤
│ Best Effort (Gate 0) — fills remaining              │
└─────────────────────────────────────────────────────┘
```
- **Gate Control List (GCL)** defines schedule
- **Synchronized clocks** (802.1AS / gPTP) required

---

## 📊 Controlled Access Comparison

| Protocol | Control | Collisions | Latency Bound | Fairness | Complexity | Overhead |
|----------|---------|------------|---------------|----------|------------|----------|
| **Polling** | Central | None | Yes (N×cycle) | Good | Low | Poll frames |
| **Token Ring** | Distributed | None | Yes (N×THT) | Excellent | Medium | Token passing |
| **Token Bus** | Distributed | None | Yes | Good | Medium | Token + bus arbitration |
| **Reservation** | Distributed | Minimal (minislots) | Yes | Good | High | Reservation interval |
| **TSN (802.1Qbv)** | Central (schedule) | None | **Hard real-time** | Configurable | High | Gate control list |

---

## 🧮 Hands-On: Token Ring Simulation

```python
class TokenRing:
    def __init__(self, n_nodes, token_hold_time, frame_time, ring_latency):
        self.n = n_nodes
        self.THT = token_hold_time
        self.frame_time = frame_time
        self.latency = ring_latency
        self.queue = [[] for _ in range(n_nodes)]
        self.token_pos = 0
        self.time = 0
        self.stats = {i: {'sent': 0, 'waited': 0} for i in range(n_nodes)}
    
    def arrive(self, node, frame_size):
        self.queue[node].append(frame_size)
    
    def step(self):
        # Token at current node
        node = self.token_pos
        hold_start = self.time
        
        # Transmit while queue not empty and time < THT
        while self.queue[node] and (self.time - hold_start) < self.THT:
            frame = self.queue[node].pop(0)
            tx_time = frame * self.frame_time
            self.time += tx_time
            self.stats[node]['sent'] += 1
        
        # Pass token (ring latency)
        self.time += self.latency
        self.token_pos = (self.token_pos + 1) % self.n
        
        # Record wait time for nodes with data
        for i in range(self.n):
            if self.queue[i]:
                self.stats[i]['waited'] += self.latency
    
    def simulate(self, steps):
        for _ in range(steps):
            self.step()
        
        # Print stats
        for i in range(self.n):
            print(f"Node {i}: sent={self.stats[i]['sent']}, avg_wait={self.stats[i]['waited']/max(1,self.stats[i]['sent']):.1f}µs")

# Test: 4 nodes, THT=1000µs, frame=100µs, latency=50µs
ring = TokenRing(4, 1000, 100, 50)
# Node 0 has 10 frames, Node 2 has 5 frames
for _ in range(10): ring.arrive(0, 1)
for _ in range(5): ring.arrive(2, 1)
ring.simulate(20)
```

---

## 💡 Key Takeaways

| Concept | Insight |
|---------|---------|
| **Controlled vs Random** | Deterministic vs probabilistic; bounded vs unbounded delay |
| **Polling** | Simple, central point of failure, overhead scales with N |
| **Token Passing** | Distributed, robust, fair; token loss = recovery protocol needed |
| **Reservation** | Good for variable-size packets, satellite; minislot overhead |
| **Modern: TSN/DCQ** | Scheduled, time-aware, hard real-time for industrial/auto |

---

---

## ✅ Self-Check

- [ ] Can explain polling vs token passing trade-offs
- [ ] Know IEEE 802.5 frame format (SD, AC, FC)
- [ ] Understand Token Holding Time and its role in latency bounds
- [ ] Can describe reservation protocol cycle structure
- [ ] Know modern controlled access: PCF/HCCA, DCB (PFC/ETS), TSN (802.1Qbv)

---

| Previous | Module Index | Next |
|----------|--------------|------|
| [05. MAC Random Access](../05-mac-random-access/README.md) | [Module 04: Data Link Layer](../README.md) | [07. MAC Channelization](../07-mac-channelization/README.md) |

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Wireless & Mobile (Module 10)](../10-wireless-and-mobile-networks/README.md) | Csma/Ca | Wi-Fi CSMA/CA |
| [Wireless & Mobile (Module 10)](../10-wireless-and-mobile-networks/README.md) | Bluetooth | Bluetooth MAC |
| [Wireless & Mobile (Module 10)](../10-wireless-and-mobile-networks/README.md) | Tdma | Cellular TDMA |
| [Advanced Networking (Module 16)](../16-advanced-networking/README.md) | Tsn | Time-sensitive networking |


<div align="center">
**[⬆ Back to Top](#06-mac-controlled-access)** | **[📖 Module Index](../README.md)** | **[← Previous](../05-mac-random-access/README.md)** | **[Next →](../07-mac-channelization/README.md)**
</div>
