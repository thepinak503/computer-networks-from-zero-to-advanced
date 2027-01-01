[Home](../../README.md) > [Module 12: Network Performance & Congestion](../README.md) > **03. Congestion Control Theory**

---

## Module Index
- [← Previous: 02. Queueing Theory →](./02-queueing-theory/README.md) | [Next: 04. Active Queue Management →](./04-active-queue-management/README.md)

---

## Congestion Control Theory

Congestion control is the distributed algorithm that prevents network collapse by regulating sender rates in response to network conditions. It operates at transport layer (TCP) and network layer (AQM, ECN).

### The Congestion Problem

```mermaid
graph TD
    A[Senders Increase Rate] --> B[Queue Builds]
    B --> C[Latency Increases]
    C --> D[Packets Dropped]
    D --> E[Retransmissions]
    E --> F[More Load]
    F --> G[Congestion Collapse]
    G --> H[Throughput → 0]
```

**Congestion Collapse**: Network spends all capacity on retransmissions, useful throughput approaches zero.

### Control Theory Perspective

| Concept | Network Analogy |
|---------|-----------------|
| **Plant** | Network path (queue + link) |
| **Controller** | Congestion control algorithm |
| **Sensor** | Loss, delay, ECN marks |
| **Actuator** | Sending rate / window |
| **Reference** | Target utilization / delay |
| **Disturbance** | Cross traffic, route changes |

### Control Objectives

1. **Efficiency**: High link utilization (→ 100%)
2. **Fairness**: Equitable bandwidth sharing
3. **Stability**: No oscillations, convergence
4. **Responsiveness**: Fast reaction to changes
5. **Low Delay**: Minimize queuing delay

### Additive Increase Multiplicative Decrease (AIMD)

The foundational TCP congestion control pattern:

```
On ACK:     cwnd += 1/cwnd        (Additive Increase)
On Loss:    cwnd = cwnd / 2       (Multiplicative Decrease)
```

**Properties:**
- **Converges** to fair share for homogeneous flows
- **Stable** for single bottleneck
- **Oscillates** around capacity (sawtooth)
- **RTT unfairness**: Shorter RTT → faster increase → more bandwidth

### TCP Congestion Control Evolution

| Algorithm | Year | Key Innovation | Best For |
|-----------|------|----------------|----------|
| **Tahoe** | 1988 | Slow start, AIMD, fast retransmit | Baseline |
| **Reno** | 1990 | Fast recovery | Partial ACK handling |
| **NewReno** | 1995 | Improved fast recovery | Multiple losses/window |
| **SACK** | 1996 | Selective ACK | Better loss recovery |
| **CUBIC** | 2006 | Cubic function, RTT-fair | High BDP (Linux default) |
| **BBR** | 2016 | Model-based (BDP + pacing) | Low latency, high throughput |
| **DCTCP** | 2010 | ECN-based, shallow buffers | Datacenters |
| **Vegas** | 1994 | Delay-based | Early congestion detection |

### CUBIC: The Internet Standard

```mermaid
graph LR
    A[Loss Event] --> B[W_max recorded]
    B --> C[Cubic Function]
    C --> D[Concave: Fast recovery]
    C --> E[Convex: Probing]
    D --> F[Plateau near W_max]
    E --> G[Slow growth beyond]
```

**Window function:**
```
W(t) = C × (t - K)³ + W_max
K = ∛(W_max × β / C)
```
- β = 0.7 (multiplicative decrease factor)
- C = 0.4 (scaling constant)

### BBR: Model-Based Control

Instead of loss signals, builds explicit model:
- **BtlBw**: Bottleneck bandwidth estimate
- **RTprop**: Round-trip propagation time
- **BDP = BtlBw × RTprop**
- **Pacing rate = BtlBw × pacing_gain**
- **cwnd = BDP × cwnd_gain**

**Phases:**
```
STARTUP → DRAIN → PROBE_BW → PROBE_RTT
```

### Fairness Metrics

| Metric | Formula | Ideal |
|--------|---------|-------|
| **Jain's Fairness Index** | (∑xᵢ)² / (n × ∑xᵢ²) | 1.0 |
| **Max-Min Fairness** | No flow can increase without decreasing smaller flow | Lexicographic max |
| **Proportional Fairness** | ∑log(xᵢ) maximized | Kelly's criterion |

### Stability Analysis

**Fluid Model** (Kelly, 1997):
```
dxᵢ/dt = κᵢ × (1 - ∑xⱼ/C) - xᵢ × p(∑xⱼ)
```
- Stable if: κᵢ < C × p'(C) / p(C) for all i
- Delay reduces stability margin
- Heterogeneous RTTs cause oscillations

### Multi-Bottleneck & Path Diversity

```mermaid
graph TD
    S1[Sender 1] --> B1[Bottleneck 1]
    S2[Sender 2] --> B1
    S2 --> B2[Bottleneck 2]
    S3[Sender 3] --> B2
    
    B1 --> D1[Dest 1]
    B2 --> D2[Dest 2]
```

- **Per-path congestion control** needed
- **Multipath TCP (MPTCP)**: Coupled congestion control
- **Shared bottleneck detection**: Correlate loss/delay signals

### Interaction with AQM/ECN

| Signal | TCP Reaction | AQM Role |
|--------|--------------|----------|
| **Drop** | Multiplicative decrease | Random Early Detection |
| **ECN Mark** | Same as drop (RFC 3168) | Mark instead of drop |
| **Delay Increase** | Vegas: decrease; BBR: model update | CoDel: target delay |

---

## Related Topics

- [Module 07: TCP Congestion Control](../../07-tcp-congestion-control/README.md) — Detailed TCP implementations
- [Module 09: DDoS & Attack Mitigation](../../09-ddos-mitigation/README.md) — Congestion under attack
- [Module 16: Advanced Topics - BBR, DCTCP, L4S](../../16-advanced-topics/README.md) — Modern algorithms
- [04. Active Queue Management](./04-active-queue-management/README.md) — Network-assisted congestion control

---

## Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [02. Queueing Theory →](./02-queueing-theory/README.md) | [Module 12: Network Performance & Congestion](../README.md) | [04. Active Queue Management →](./04-active-queue-management/README.md) |