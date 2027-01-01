[Home](../../README.md)
> [Module 07: Transport Layer (TCP/UDP)](../README.md)
> Topic 07: TCP Congestion Control — Slow Start, Congestion Avoidance, Fast Retransmit/Recovery

[← Previous Topic](../06-tcp-flow-control/README.md)
[Module Index](../README.md)
[Next Topic →](../08-tcp-timers/README.md)

---

# Topic 07: TCP Congestion Control — Slow Start, Congestion Avoidance, Fast Retransmit/Recovery

> **Module**: [07 - Transport Layer](../README.md) | **Status**: 📋 Planned | **Prerequisites**: [Topic 06: TCP Flow Control](06-tcp-flow-control/README.md)

---

## 📖 Overview

TCP congestion control prevents **network collapse** by dynamically adjusting the sending rate based on inferred network conditions. This topic covers the core algorithms: Slow Start, Congestion Avoidance, Fast Retransmit, Fast Recovery, and modern variants (CUBIC, BBR).

---

## 🎯 Learning Objectives

- [ ] Explain the congestion control problem and TCP's role
- [ ] Detail Slow Start: exponential growth, ssthresh
- [ ] Detail Congestion Avoidance: additive increase (AIMD)
- [ ] Explain Fast Retransmit (3 DUPACKs) and Fast Recovery
- [ ] Compare Tahoe, Reno, NewReno, CUBIC, BBR
- [ ] Understand ECN (Explicit Congestion Notification)
- [ ] Analyze congestion control in datacenter vs WAN

---

## 📚 Key Concepts

### The Congestion Control Problem

```
Network: Shared resource (buffers, bandwidth)
Problem: Senders don't know available capacity
Solution: Probe network, back off on loss signals
```

**Signals of Congestion**:
- **Packet Loss** (timeout, DUPACKs) — implicit signal
- **ECN Marks** (CE bit) — explicit signal
- **Delay Increase** (RTT growth) — delay-based signal

### TCP's Dual Windows

```
Effective Window = min(cwnd, rwnd)

cwnd (Congestion Window):  Sender-side estimate of network capacity
rwnd (Receiver Window):    Receiver's advertised buffer space
```

---

## 🚀 Slow Start (RFC 5681)

### Algorithm

```
Initial: cwnd = 10 * MSS (RFC 6928) or 1-4 MSS (legacy)
ssthresh = infinite (or 65535)

On each ACK received:
    cwnd += MSS        # Exponential growth: 1, 2, 4, 8, 16...
    
Until: cwnd >= ssthresh → Enter Congestion Avoidance
```

### Visualization

```mermaid
graph TD
    A[Start: cwnd = 10 MSS] --> B{cwnd < ssthresh?}
    B -->|Yes| C[Slow Start: cwnd += MSS per ACK]
    C --> B
    B -->|No| D[Congestion Avoidance: cwnd += MSS²/cwnd per ACK]
    D --> E{Loss Event?}
    E -->|Timeout| F[ssthresh = cwnd/2, cwnd = 1 MSS]
    E -->|3 DUPACKs| G[ssthresh = cwnd/2, cwnd = ssthresh + 3 MSS]
    F --> A
    G --> H[Fast Recovery]
    H --> D
    
    style A fill:#e3f2fd
    style C fill:#e8f5e9
    style D fill:#fff3e0
    style F fill:#fce4ec
    style G fill:#fce4ec
```

### Example: Slow Start Growth

| RTT | cwnd (MSS) | Segments Sent |
|-----|------------|---------------|
| 1   | 10         | 10            |
| 2   | 20         | 20            |
| 3   | 40         | 40            |
| 4   | 80         | 80            |
| 5   | 160        | 160           |
| ... | ...        | ...           |

---

## 📈 Congestion Avoidance (AIMD)

### Algorithm (RFC 5681)

```
In Congestion Avoidance (cwnd >= ssthresh):

On each ACK received:
    cwnd += MSS * (MSS / cwnd)   # Additive increase: ~1 MSS per RTT

On Loss (Timeout):
    ssthresh = max(cwnd/2, 2*MSS)
    cwnd = 1 MSS                  # Enter Slow Start

On Loss (3 DUPACKs - Fast Retransmit):
    ssthresh = max(cwnd/2, 2*MSS)
    cwnd = ssthresh + 3*MSS       # Fast Recovery
```

### AIMD Properties

| Property | Value |
|----------|-------|
| **Increase** | Additive: +1 MSS per RTT |
| **Decrease** | Multiplicative: ×0.5 on loss |
| **Convergence** | Fair share allocation over time |
| **Efficiency** | Oscillates around capacity |

---

## ⚡ Fast Retransmit & Fast Recovery (RFC 5681, RFC 3708)

### Fast Retransmit

**Trigger**: 3 Duplicate ACKs (DUPACKs)

```
Sender:          [1] [2] [3] [4] [5]
                 ↑   ↑   ↑   ↑   ↑
Receiver ACKs:  2   2   2   2   2   (Segment 2 lost)
                 ↑   ↑   ↑
                 3 DUPACKs → Retransmit Segment 2 immediately
```

### Fast Recovery

```
Fast Retransmit:
  ssthresh = cwnd / 2
  cwnd = ssthresh + 3*MSS      # Inflate for 3 segments "in flight"

For each additional DUPACK:
  cwnd += MSS                   # Allow new segments

When new ACK arrives (not DUPACK):
  cwnd = ssthresh               # Deflate, enter Congestion Avoidance
```

---

## 🔄 TCP Congestion Control Variants

### Evolution Timeline

```mermaid
timeline
    title TCP Congestion Control Evolution
    1988 : Tahoe (Van Jacobson) - Slow Start, CA, Fast Retransmit
    1990 : Reno - Fast Recovery added
    1995 : NewReno - Partial ACK handling in Fast Recovery
    1999 : SACK - Selective Acknowledgment (RFC 2018)
    2003 : CUBIC - Cubic function (Linux default since 2.6.19)
    2010 : BBR - Model-based (bandwidth/RTT), Google
    2016 : BBRv2 - ECN support, fairness improvements
    2020 : BBRv3 - Better loss handling, startup fairness
```

### Comparison Table

| Algorithm | Loss Reaction | Signal Type | Best For | Linux Since |
|-----------|---------------|-------------|----------|-------------|
| **Tahoe** | cwnd=1, SS | Loss only | Historical | — |
| **Reno** | cwnd/2, FR | Loss only | General | 2.0 |
| **NewReno** | Better FR | Loss + Partial ACK | General | 2.4 |
| **CUBIC** | cwnd×0.7 | Loss + function | High BW×delay | 2.6.19 (default) |
| **BBRv1** | Model-based | BW/RTT model | Bufferbloat, WAN | 4.9 |
| **BBRv2** | Model + ECN | BW/RTT + ECN | Datacenter + WAN | 5.2 |
| **BBRv3** | Enhanced | BW/RTT + loss | Universal | 6.6 |

---

## 📦 CUBIC (RFC 8312) — Linux Default

### Core Idea

```
cwnd(t) = C × (t - K)³ + W_max

Where:
  C = 0.4 (scaling constant)
  K = cubic_root(W_max × β / C)   # β = 0.7 (multiplicative decrease)
  W_max = cwnd before last loss
  t = time since last loss
```

### Behavior

- **Concave** (t < K): Rapid growth after loss
- **Convex** (t > K): Slow growth, probing for bandwidth
- **TCP-friendly**: Matches Reno at low BW×delay

### CUBIC vs Reno

```mermaid
graph TD
    subgraph Reno[Reno: Linear]
        R1[cwnd] -->|+1 MSS/RTT| R2[cwnd+1]
    end
    
    subgraph CUBIC[CUBIC: Cubic Function]
        C1[cwnd] -->|Fast| C2[Concave: Post-loss recovery]
        C2 -->|Slow| C3[Convex: Probing]
        C3 -->|Fast| C4[Concave: Next cycle]
    end
    
    style Reno fill:#e3f2fd
    style CUBIC fill:#e8f5e9
```

---

## 🧠 BBR (Bottleneck Bandwidth and RTT) — Model-Based

### Core Idea

**Don't react to loss — measure the pipe!**

```
BtlBw = Max bandwidth delivered (windowed max)
RTprop = Minimum RTT observed (windowed min)
```

### BBR State Machine

```mermaid
stateDiagram-v2
    [*] --> STARTUP
    STARTUP --> DRAIN: BtlBw filled (full pipe)
    DRAIN --> PROBE_BW: Queue drained
    PROBE_BW --> PROBE_RTT: Periodic (10s)
    PROBE_RTT --> PROBE_BW: RTprop updated
    PROBE_BW --> STARTUP: Significant BtlBw increase
```

### BBR Pacing Gain Cycles (PROBE_BW)

| Cycle | Pacing Gain | cwnd Gain | Purpose |
|-------|-------------|-----------|---------|
| 0 | 1.25 | 1.0 | Probe for more bandwidth |
| 1 | 0.75 | 1.0 | Drain queue |
| 2 | 1.0 | 1.0 | Steady state |
| 3 | 1.0 | 1.0 | Steady state |
| 4 | 1.0 | 1.0 | Steady state |
| 5 | 1.0 | 1.0 | Steady state |
| 6 | 1.0 | 1.0 | Steady state |
| 7 | 1.0 | 1.0 | Steady state |

---

## 🔔 ECN (Explicit Congestion Notification) — RFC 3168

### How It Works

```
Router:     [Packet] → Queue Full? → Mark CE bit (ECT=1) → Forward
Receiver:   Receives CE → Sets ECE flag in ACK → Sender
Sender:     Sees ECE → Reacts like loss (cwnd × 0.5)
```

### ECN Codepoints (IP Header TOS/DS Field)

| Codepoint | Binary | Meaning |
|-----------|--------|---------|
| **Not-ECT** | 00 | Non-ECN transport |
| **ECT(0)** | 10 | ECN-capable transport |
| **ECT(1)** | 11 | ECN-capable transport (alternate) |
| **CE** | 01 | Congestion Experienced |

### TCP ECN Flags (TCP Header)

| Flag | Bit | Purpose |
|------|-----|---------|
| **ECE** | 6 | ECN-Echo (receiver → sender: congestion seen) |
| **CWR** | 7 | Congestion Window Reduced (sender → receiver: reacted) |

---

## 🏗️ Congestion Control in Different Environments

### Datacenter (Low RTT, Shallow Buffers)

| Challenge | Solution |
|-----------|----------|
| **Microbursts** | DCTCP (Data Center TCP): ECN marking at shallow threshold |
| **Incast** | Multiple senders → one receiver | Delay-based, ECN |
| **Low RTT** | Standard RTO too coarse | Fine-grained timers |

### DCTCP (RFC 8257)

```
Marking: Switch marks CE at queue threshold (e.g., 20-30 packets)
Reaction: cwnd = cwnd × (1 - α/2)  where α = fraction of marked packets
Result: Near-zero queue, high utilization, low latency
```

### WAN / Internet (High RTT, Deep Buffers)

| Challenge | Solution |
|-----------|----------|
| **Bufferbloat** | BBR, FQ-CoDel AQM |
| **Loss-based oscillations** | CUBIC, BBR |
| **High BW×delay product** | Window scaling, BDP-aware algorithms |

### Wireless (Variable Loss)

| Challenge | Solution |
|-----------|----------|
| **Non-congestion loss** | Westwood (bandwidth estimation), BBR |
| **Handover loss** | Fast recovery, multipath TCP |
| **Correlated loss** | SACK, FACK |

---

## 🧪 Hands-On: Congestion Control Analysis

```bash
# 1. View current congestion control algorithm
sysctl net.ipv4.tcp_congestion_control
# Change: sysctl -w net.ipv4.tcp_congestion_control=cubic|bbr|reno

# 2. Monitor cwnd in real-time (Linux)
ss -ti | grep -E "cwnd|rtt|bbr"

# 3. Wireshark filters for congestion analysis
tcp.analysis.bytes_in_flight
tcp.analysis.cwnd
tcp.analysis.ssthresh

# 4. iperf3 with congestion control comparison
iperf3 -c server -C cubic -t 60
iperf3 -c server -C bbr -t 60

# 5. Plot cwnd over time (requires ss + plotting)
watch -n 0.1 'ss -ti | grep cwnd'
```

### Key Metrics to Observe

| Metric | Meaning | Good Value |
|--------|---------|------------|
| **cwnd** | Congestion window | Grows to BDP |
| **ssthresh** | Slow start threshold | Stabilizes |
| **Retransmissions** | Loss rate | < 1% |
| **RTT variance** | Queue delay | Low |
| **Pacing rate** (BBR) | Sending rate | Matches BtlBw |

---

## 📝 Summary

- **Slow Start**: Exponential probe (cwnd += MSS/ACK) until ssthresh
- **Congestion Avoidance**: Additive increase (AIMD: +1 MSS/RTT, ×0.5 on loss)
- **Fast Retransmit**: 3 DUPACKs → immediate retransmit
- **Fast Recovery**: cwnd = ssthresh + 3 MSS, then deflate on new ACK
- **CUBIC**: Cubic function, Linux default, good for high BW×delay
- **BBR**: Model-based (BtlBw, RTprop), no loss reaction, pacing
- **ECN**: Explicit marking, avoids loss, requires AQM (FQ-CoDel)
- **Environment matters**: Datacenter (DCTCP), WAN (CUBIC/BBR), Wireless (Westwood)

---

## 🔍 Check Your Understanding

<details>
<summary>Click to reveal questions</summary>

1. Why does Slow Start use exponential growth instead of linear?
2. What is the difference between Tahoe and Reno on 3 DUPACKs?
3. How does CUBIC's cubic function provide RTT-fairness?
4. Why doesn't BBR react to packet loss?
5. What is the role of pacing in BBR?
6. How does ECN avoid the "loss = congestion" assumption?
7. Why is DCTCP better than CUBIC for datacenters?

</details>

---

## 📚 Further Reading

- [RFC 5681](https://tools.ietf.org/html/rfc5681) — TCP Congestion Control
- [RFC 8312](https://tools.ietf.org/html/rfc8312) — CUBIC
- [RFC 8982](https://tools.ietf.org/html/rfc8982) — BBR v1
- [RFC 9145](https://tools.ietf.org/html/rfc9145) — BBR v2
- [RFC 3168](https://tools.ietf.org/html/rfc3168) — ECN
- [RFC 8257](https://tools.ietf.org/html/rfc8257) — DCTCP
- Cardwell et al., "BBR: Congestion-Based Congestion Control" (ACM Queue 2016)
- Ha et al., "CUBIC: A New TCP-Friendly High-Speed TCP Variant" (2008)
- Stevens, "TCP/IP Illustrated Vol. 1", Ch. 23-24

---

> **Previous**: [06: TCP Flow Control](06-tcp-flow-control/README.md) | **Next**: [08: TCP Timers](08-tcp-timers/README.md)

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Performance (Module 12)](../12-network-performance/README.md) | Congestion Theory | AIMD, CUBIC, BBR |
| [Routing (Module 06)](../06-routing/README.md) | Te | Congestion-aware routing |
| [Advanced Networking (Module 16)](../16-advanced-networking/README.md) | Int | In-band telemetry |


<div align="center">
**[⬆ Back to Top](#topic-07-tcp-congestion-control-slow-start-congestion-avoidance-fast-retransmitrecovery)** | **[📖 Module Index](../README.md)** | **[← Previous](../06-tcp-flow-control/README.md)** | **[Next →](../08-tcp-timers/README.md)**
</div>
