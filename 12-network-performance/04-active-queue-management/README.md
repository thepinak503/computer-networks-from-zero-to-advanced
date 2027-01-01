[Home](../../README.md) > [Module 12: Network Performance & Congestion](../README.md) > **04. Active Queue Management (AQM)**

---

## Module Index
- [← Previous: 03. Congestion Control Theory →](./03-congestion-control-theory/README.md) | [Next: 05. Explicit Congestion Notification →](./05-explicit-congestion-notification/README.md)

---

## Active Queue Management (AQM)

AQM proactively manages router queues to control latency, prevent bufferbloat, and signal congestion *before* buffers fill completely. It replaces simple tail-drop with intelligent packet marking/dropping.

### Why AQM? The Bufferbloat Problem

```mermaid
graph LR
    A[Large Buffers] --> B[Full Queue = High Latency]
    B --> C[TCP Sees Loss Late]
    C --> D[Oscillations]
    D --> E[Persistent High Latency]
    
    F[Small Buffers + AQM] --> G[Early Signal]
    G --> H[TCP Reacts Early]
    H --> I[Low Latency]
    I --> J[High Throughput]
```

**Bufferbloat**: Excessive buffering causes seconds of latency under load, destroying interactive performance.

### AQM Objectives

| Goal | Mechanism |
|------|-----------|
| **Low Latency** | Keep queues short |
| **High Utilization** | Absorb bursts, avoid idle links |
| **Fairness** | Per-flow queuing (FQ) |
| **TCP Friendliness** | Signal matches TCP response |
| **Simplicity** | Low state, O(1) operations |

### Classic AQM Algorithms

#### RED (Random Early Detection) - RFC 2309
```mermaid
graph TD
    A[Avg Queue Length] --> B{Compare Thresholds}
    B -->|< min_th| C[No Drop]
    B -->|min_th to max_th| D[Probabilistic Drop]
    B -->|> max_th| E[Drop All]
    D --> F[P = max_p × (avg - min_th)/(max_th - min_th)]
```

**Parameters:**
- `min_th`, `max_th`: Queue thresholds (packets/bytes)
- `max_p`: Maximum drop probability (typically 0.02-0.1)
- `w_q`: EWMA weight for avg queue (typically 0.002)

**Limitations:** Parameter sensitivity, no delay target, oscillation prone.

#### BLUE
- Adjusts drop probability based on link utilization
- Increases p when queue > threshold, decreases when empty
- Self-tuning, no explicit min/max thresholds

#### PI Controller
- Proportional-Integral control of drop probability
- `p(k) = p(k-1) + Kp × (q(k) - q_ref) + Ki × ∑(q - q_ref)`
- Better stability than RED

### Modern AQM: Delay-Based

#### CoDel (Controlled Delay) - RFC 8289
```mermaid
graph TD
    A[Packet Arrives] --> B{Min Delay in Interval > Target?}
    B -->|Yes| C[Enter Dropping State]
    B -->|No| D[Normal Forward]
    C --> E[Drop at sqrt intervals]
    E --> F[Exit when delay < Target]
```

**Key Insight:** Control *sojourn time* (queue delay), not queue length
- **Target**: 5ms (configurable)
- **Interval**: 100ms (typical RTT)
- **No knobs** to tune (mostly)

#### PIE (Proportional Integral controller Enhanced) - RFC 8033
- Drop probability based on current queue delay + trend
- `p = p + α × (delay - target) + β × (delay - prev_delay)`
- Burst tolerance via hysteresis

### Flow Queuing + AQM (FQ-AQM)

Per-flow isolation prevents "TCP vs UDP" and "long vs short flow" unfairness.

```mermaid
graph LR
    A[Incoming Packets] --> B[Hash to Flow Queue]
    B --> C[Deficit Round Robin]
    C --> D[AQM per Queue]
    D --> E[Output]
```

| Algorithm | AQM Component | Queuing | Linux Since |
|-----------|---------------|---------|-------------|
| **FQ-CoDel** | CoDel per flow | DRR + hash | 3.5+ (default) |
| **CAKE** | CoDel + bandwidth shaping | DRR + sparse flow hash | 4.19+ |
| **FQ-PIE** | PIE per flow | DRR | 4.13+ |

### CAKE (Common Applications Kept Enhanced)

```mermaid
graph TD
    A[Packet] --> B[Sparse Flow Hash]
    B --> C[Tin: Priority/Best Effort/Bulk]
    C --> D[Per-Tin DRR]
    D --> E[CoDel AQM]
    E --> F[Bandwidth Shaper]
    F --> G[Output]
```

**Features:**
- Triple-isolation: priority, flows, hosts
- Built-in bandwidth shaping (ingress/egress)
- Automatic RTT estimation for CoDel interval
- NAT/VPN awareness (internal IP hashing)
- DOCSIS/PON overhead compensation

### AQM Comparison

| Feature | RED | CoDel | PIE | FQ-CoDel | CAKE |
|---------|-----|-------|-----|----------|------|
| **Delay Target** | No | Yes (5ms) | Yes | Yes (5ms) | Yes (5ms) |
| **Auto-tuning** | No | Yes | Partial | Yes | Yes |
| **Flow Fairness** | No | No | No | Yes | Yes |
| **Burst Tolerance** | Poor | Good | Good | Excellent | Excellent |
| **Parameters** | 4+ | 1 (target) | 2-3 | 1 | 1-2 |
| **Complexity** | Low | Low | Medium | Medium | High |

### Deployment Guidelines

| Scenario | Recommendation |
|----------|----------------|
| **Home/Office Router** | CAKE (if Linux) or FQ-CoDel |
| **Data Center Leaf** | FQ-CoDel or DCTCP + shallow buffers |
| **ISP Edge** | CAKE with shaping |
| **WiFi AP** | FQ-CoDel (airtime fairness) |
| **High-Speed Core** | PIE or FQ-PIE (lower CPU) |
| **Legacy Hardware** | RED (tuned) or tail-drop + small buffers |

### Configuring Linux AQM

```bash
# FQ-CoDel (default on modern Linux)
tc qdisc add dev eth0 root fq_codel

# CAKE with 100Mbps shaping
tc qdisc add dev eth0 root cake bandwidth 100Mbit

# PIE
tc qdisc add dev eth0 root pie target 15ms

# Verify
tc -s qdisc show dev eth0
```

### AQM & ECN Synergy

```mermaid
graph LR
    A[Queue] --> B{ECN Capable?}
    B -->|Yes| C[Mark CE]
    B -->|No| D[Drop]
    C --> E[TCP Reduces cwnd]
    D --> E
    E --> F[Less Queue Pressure]
```

- **ECN marking** avoids retransmission delay
- **L4S (Low Latency Low Loss Scalable)**: ECN + scalable CC (Prague, BBRv3)
- **Dual-queue**: L4S traffic separate from Classic

---

## Related Topics

- [Module 07: TCP Response to AQM](../../07-tcp-congestion-control/README.md) — TCP reaction to marks/drops
- [Module 11: Switch Buffer Architecture](../../11-network-devices-architecture/README.md) — Hardware queue implementation
- [Module 16: Advanced AQM (CAKE, FQ-CoDel, L4S)](../../16-advanced-topics/README.md) — Deep dive
- [05. Explicit Congestion Notification](./05-explicit-congestion-notification/README.md) — ECN marking instead of dropping

---

## Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [03. Congestion Control Theory →](./03-congestion-control-theory/README.md) | [Module 12: Network Performance & Congestion](../README.md) | [05. Explicit Congestion Notification →](./05-explicit-congestion-notification/README.md) |