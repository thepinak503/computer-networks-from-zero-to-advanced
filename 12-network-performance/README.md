# Module 12: Network Performance — Latency, Throughput & Congestion

> **"Performance is not a feature — it's the foundation. Every millisecond compounds."**

---

## 📖 Module Overview

This module covers **network performance engineering** — the science of latency, throughput, jitter, loss, and congestion. We'll explore queueing theory, bufferbloat, congestion control, measurement methodologies, and optimization techniques from the application down to the hardware.

**Estimated Study Time:** 8–12 hours

---

## 🎯 Learning Objectives

| Objective | Description |
|-----------|-------------|
| **Model performance** | Little's Law, M/M/1, M/G/1, queueing networks |
| **Measure accurately** | Active vs passive, RTT, throughput, loss, jitter, flame graphs |
| **Diagnose congestion** | Bufferbloat, head-of-line blocking, incast, retransmission storms |
| **Optimize end-to-end** | TCP tuning, BBR, pacing, QUIC, application-layer strategies |
| **Design for performance** | Capacity planning, QoS, ECN, AQM, hardware offloads |

---

## 📋 Prerequisites

| Requirement | Status |
|-------------|--------|
| **Module 03: Physical Layer** | ✅ Required (bandwidth, latency physics) |
| **Module 07: Transport Layer** | ✅ Required (TCP, QUIC congestion control) |
| **Module 11: Devices** | ✅ Helpful (ASIC, buffers, QoS) |
| **Basic probability/statistics** | ✅ Required |

> **Previous Module:** [Module 11: Network Devices & Infrastructure](../11-network-devices-and-infrastructure/README.md)  
> **Next Module:** [Module 13: Network Management & Troubleshooting](../13-network-management-and-troubleshooting/README.md)

---

## 📚 Detailed Table of Contents

### 12.1 Performance Fundamentals

#### Key Metrics
| Metric | Definition | Unit | Measurement |
|--------|------------|------|-------------|
| **Latency** (RTT) | Time for packet to go there and back | ms | Ping, traceroute, TWAMP |
| **One-way Delay** | Source → Destination | ms | OWAMP, PTP, synchronized clocks |
| **Jitter** | Variation in delay | ms | Inter-packet delay variation (IPDV) |
| **Throughput** | Goodput achieved | bps | iPerf3, ntttcp, application |
| **Bandwidth** | Link capacity | bps | Interface speed, negotiated rate |
| **Loss Rate** | Packets lost / sent | % | ICMP, TCP retransmits, counters |
| **Reordering** | Out-of-order delivery | % | Sequence analysis |
| **Goodput** | Application data / time | bps | Throughput - overhead |

#### Bandwidth-Delay Product (BDP)
```
BDP (bits) = Bandwidth (bps) × RTT (seconds)
BDP (bytes) = BDP (bits) / 8

Example: 10 Gbps × 50 ms = 500 Mb = 62.5 MB
```
**Significance**: Minimum window size to fill the pipe. TCP window must ≥ BDP for full utilization.

### 12.2 Queueing Theory

#### Kendall's Notation: A/B/c/K/N/D
- **A**: Arrival process (M=Markov/Poisson, D=Deterministic, G=General)
- **B**: Service process
- **c**: Number of servers
- **K**: System capacity (buffer + servers)
- **N**: Population size
- **D**: Discipline (FIFO, LIFO, Priority, WFQ)

#### M/M/1 Queue (Poisson arrivals, exponential service, 1 server)
```
ρ = λ / μ  (utilization, must be < 1 for stability)

Average queue length: L = ρ / (1 - ρ)
Average wait time:    W = 1 / (μ - λ)
Little's Law:         L = λ × W
```

#### M/M/1/K (Finite Buffer)
```
Packet loss probability: P_loss = (1-ρ)ρ^K / (1-ρ^(K+1))
```
**Key insight**: Loss increases dramatically as ρ → 1, even with large K.

#### Priority Queues / WFQ (Weighted Fair Queuing)
```
WFQ: Each flow gets weight w_i
Virtual finish time: F_i = max(VirtualTime, ArrivalTime) + PacketSize / w_i
Service in order of F_i
```
**Guarantees**: Min bandwidth = w_i / Σw_j, bounded delay for conforming traffic.

### 12.3 Bufferbloat — The Hidden Latency Killer

#### What is Bufferbloat?
- **Excessive buffering** in network devices (routers, switches, modems, OS)
- **Large buffers** absorb bursts but add massive queuing delay under load
- **Result**: RTT spikes from 20ms → 2000ms during upload/download

#### Visualizing Bufferbloat
```
RTT (ms)
  │
  │        ╭───────────────
  │       ╱
  │      ╱
  │     ╱
  │    ╱
  │   ╱
  │  ╱
  │ ╱
  ╱
  └────────────────── Time
     Upload starts
```

#### Active Queue Management (AQM)
| Algorithm | Mechanism | Pros | Cons |
|-----------|-----------|------|------|
| **RED** (Random Early Detection) | Random drop before full | Simple | Parameter tuning hard |
| **CoDel** (Controlled Delay) | Target sojourn time (5ms) | Parameterless, interval-based | Can be aggressive |
| **PIE** (Proportional Integral) | Drop prob ∝ delay error | Smooth | More complex |
| **FQ-CoDel** (Flow Queue + CoDel) | Per-flow queue + CoDel | Fair, isolates flows | More state |
| **CAKE** (Common AQM Keeping Everything) | FQ-CoDel + Diffserv + RTT fairness | Best all-rounder | CPU overhead |

**Linux Default**: `fq_codel` (since kernel 3.5), `cake` available (tc qdisc)

### 12.4 TCP Performance Optimization

#### TCP Tuning Parameters (Linux)
```bash
# View current
sysctl -a | grep net.ipv4.tcp

# Key tunables for high BDP paths
net.ipv4.tcp_rmem = 4096 87380 67108864    # min, default, max receive buffer
net.ipv4.tcp_wmem = 4096 65536 67108864    # min, default, max send buffer
net.ipv4.tcp_window_scaling = 1            # RFC 1323 (enable > 64KB window)
net.ipv4.tcp_timestamps = 1                # PAWS, RTT measurement
net.ipv4.tcp_sack = 1                      # Selective ACK
net.ipv4.tcp_fack = 1                      # Forward ACK (helps recovery)
net.ipv4.tcp_mtu_probing = 1               # PMTUD black hole detection
net.ipv4.tcp_congestion_control = bbr      # or cubic (default)
net.core.rmem_max = 67108864               # Socket buffer max
net.core.wmem_max = 67108864
net.core.netdev_max_backlog = 30000        # Input queue
net.core.somaxconn = 65535                 # Listen backlog
```

#### BBR (Bottleneck Bandwidth and RTT) — Deep Dive
```
BBR Model:
  BtlBw = max(DeliveryRate) over 10 RTT window
  RTprop = min(RTT) over 10 second window
  BDP = BtlBw × RTprop
  Inflight = BDP + 1-2 packets (gain)

States:
  STARTUP:   pacing_gain=2.89, cwnd_gain=2.89  (exponential probe)
  DRAIN:     pacing_gain=1/2.89                (drain queue)
  PROBE_BW:  pacing_gain=[1.25, 0.75, 1.0, 1.0] (cycle)
  PROBE_RTT: cwnd=4 packets, 200ms             (measure RTprop)
```

**When BBR wins**: High loss, shallow buffers, variable RTT (Wi-Fi, cellular)
**When CUBIC wins**: Deep buffers, low loss, stable RTT (data center)

#### TCP Pacing & TSO/LRO/GSO
| Offload | Description | Benefit |
|---------|-------------|---------|
| **TSO** (TCP Segmentation Offload) | NIC segments large buffers | CPU offload |
| **GSO** (Generic Segmentation Offload) | Kernel segments before NIC | Software fallback |
| **LRO** (Large Receive Offload) | NIC coalesces received segments | CPU offload (disable for forwarding) |
| **GRO** (Generic Receive Offload) | Kernel coalesces in software | More flexible than LRO |
| **TCP Pacing** (SO_MAX_PACING_RATE) | Kernel paces packets at rate | Smooth bursts, reduces queue |

### 12.5 Application-Layer Performance

#### HTTP/1.1 → HTTP/2 → HTTP/3 Performance
| Issue | HTTP/1.1 | HTTP/2 | HTTP/3 |
|-------|----------|--------|--------|
| **HOL Blocking** | Yes (request queue) | Yes (TCP) | No (QUIC streams) |
| **Connection Setup** | 1 RTT (TCP) + 1-2 RTT (TLS) | Same | 0-1 RTT (QUIC) |
| **Header Overhead** | Uncompressed | HPACK | QPACK |
| **Prioritization** | None | Stream weights | Extensible |
| **Server Push** | No | Yes | Yes |

#### Connection Pooling & Keep-Alive
```python
# Optimal pool sizing (Little's Law)
pool_size = throughput_rps × avg_latency_s × safety_factor

# Example: 1000 req/s × 0.05s × 1.5 = 75 connections
```

#### Caching Strategy
| Layer | Mechanism | Invalidation |
|-------|-----------|--------------|
| **Client** | Browser cache, Service Worker | Cache-Control, ETag |
| **CDN** | Edge cache (Varnish, Nginx, Cloudflare) | PURGE, Surrogate-Keys |
| **Application** | Redis, Memcached | TTL, write-through, pub/sub |
| **Database** | Query cache, materialized views | Invalidation keys |

### 12.6 Data Center Network Performance

#### Incast Problem
```
Many senders → One receiver (e.g., MapReduce shuffle, storage read)
All send at once → Switch buffer overflow → Massive loss → TCP timeout collapse

Mitigations:
- Smaller initial window (TCP_INIT_CWND=2)
- Pacing / rate limiting
- ECN + AQM (DCTCP)
- Application-level staggering
```

#### DCTCP (Data Center TCP) — RFC 8257
```
ECN marking at switch (threshold ~20-30 packets)
Receiver echoes ECN in ACK (ECE flag)
Sender: cwnd = cwnd × (1 - α/2)  where α = fraction of marked packets
```
- **Low latency** (shallow buffers), **high throughput**, **fairness**
- **Requires**: ECN-capable switches, DCTCP-enabled hosts

#### RoCEv2 (RDMA over Converged Ethernet) Performance
| Requirement | Setting |
|-------------|---------|
| **Lossless** | PFC (Priority 3 typically), ECN |
| **MTU** | Jumbo frames (9000) |
| **Flow Control** | PFC + ECN (DCQCN - DCTCP for RoCE) |
| **Congestion Control** | DCQCN (IEEE 802.1Qau) |

### 12.7 Measurement Methodologies

#### Active Measurement
| Tool | Protocol | Metrics |
|------|----------|---------|
| **ping** | ICMP Echo | RTT, loss |
| **traceroute** | UDP/TCP/ICMP TTL | Path, per-hop RTT |
| **iperf3** | TCP/UDP | Throughput, jitter, loss |
| **ntttcp** | TCP | Multi-threaded throughput |
| **TWAMP** (RFC 5357) | UDP | Two-way active measurement |
| **OWAMP** (RFC 4656) | UDP | One-way delay (needs sync) |
| **flent** | Multiple | Bufferbloat (RRUL, RUL), fairness |

#### Passive Measurement
| Tool | Source | Metrics |
|------|--------|---------|
| **NetFlow / IPFIX / sFlow** | Router/switch exports | Flow records (5-tuple, bytes, packets, timestamps) |
| **Zeek (Bro)** | SPAN/TAP | Protocol analysis, files, anomalies |
| **eBPF / bpftrace** | Kernel | Socket latency, retransmits, queue depth |
| **PCAP** | TAP/SPAN | Full packet capture |

#### Key Measurement Principles
1. **Measure what matters**: User-perceived latency (p50, p95, p99), not just averages
2. **Control variables**: Same path, same time, same load
3. **Statistical rigor**: Confidence intervals, sample size, outlier handling
4. **Continuous**: Synthetic monitoring + real-user monitoring (RUM)

### 12.8 Capacity Planning

#### Erlang B / C for Circuit-Switched / Queueing
```
Erlang B (loss system):   P_block = (A^N / N!) / Σ(A^k / k!)
Erlang C (queueing):      P_wait = (A^N / N!) / ((1-ρ) Σ(A^k/k!) + (A^N/N!))
where A = offered load (Erlangs), N = servers/circuits
```

#### Packet Network Capacity
```
Link Utilization Target: 60-70% (headroom for bursts, failures)
Peak-to-Average Ratio: 3-5x (typical enterprise), 1.5-2x (data center)
Growth Rate: 20-40% YoY (plan 3-5 years)
```

#### Queue Sizing
```
Buffer = BDP × Utilization_Factor
For 100G, 1ms RTT, 70% util: 100e9 × 0.001 × 0.7 / 8 = 8.75 MB per port
```

### 12.9 Performance Troubleshooting Checklist

| Symptom | Likely Causes | Investigation |
|---------|---------------|---------------|
| **High RTT** | Bufferbloat, congestion, path change | Traceroute, ping, MTR, AQM check |
| **Low Throughput** | Window too small, loss, duplex mismatch | iperf3, tcpdump (retransmits), ethtool |
| **Jitter** | Queueing, Wi-Fi contention, CPU scheduling | Ping flood, histogram, eBPF |
| **Retransmissions** | Loss (congestion, error), spurious RTO | Wireshark (retransmit, dupACK, SACK) |
| **Connection Stalls** | Zero window, middlebox, PMTUD black hole | tcpdump (window=0, ICMP), ss -ti |

### 12.10 Common Misconceptions
| Misconception | Reality |
|---------------|---------|
| "More buffer = better performance" | Bufferbloat — large buffers increase latency under load |
| "Bandwidth = throughput" | Throughput ≤ bandwidth; limited by loss, RTT, window, CPU |
| "TCP is always fair" | Not with different RTTs, CUBIC vs BBR, parallel connections |
| "Jumbo frames always help" | Only if MTU matched end-to-end; PMTUD failures hurt |
| "QoS fixes congestion" | QoS prioritizes; doesn't create capacity. AQM needed. |
| "p99 latency = 2×p95" | Tail latency often 10-100× median (heavy-tailed) |

---

## 📖 Key RFCs & References

| RFC | Title | Relevance |
|-----|-------|-----------|
| [RFC 3168](https://www.rfc-editor.org/rfc/rfc3168) | ECN | Explicit Congestion Notification |
| [RFC 8257](https://www.rfc-editor.org/rfc/rfc8257) | DCTCP | Data Center TCP |
| [RFC 5357](https://www.rfc-editor.org/rfc/rfc5357) | TWAMP | Two-Way Active Measurement |
| [RFC 4656](https://www.rfc-editor.org/rfc/rfc4656) | OWAMP | One-Way Active Measurement |
| [RFC 7567](https://www.rfc-editor.org/rfc/rfc7567) | AQM Recommendations | CoDel, PIE, FQ-CoDel |
| [RFC 8033](https://www.rfc-editor.org/rfc/rfc8033) | CAKE | Common AQM Keeping Everything |
| [RFC 9002](https://www.rfc-editor.org/rfc/rfc9002) | QUIC Loss Detection | QUIC congestion control |

---

## 🧪 Hands-On Exercises

### Exercise 1: Bufferbloat Test
```bash
# Install flent
pip install flent
# Run RRUL test (Realtime Response Under Load)
flent rrul -p all_scaled -l 60 -H <server> -o bufferbloat.png
# Analyze: RTT under load vs idle, fairness
```

### Exercise 2: TCP Congestion Control Comparison
```bash
# Test CUBIC vs BBR on same path
for cc in cubic bbr; do
  sysctl -w net.ipv4.tcp_congestion_control=$cc
  iperf3 -c <server> -t 30 -P 4 -J > iperf_${cc}.json
done
# Compare: throughput, retransmits, RTT variation
```

### Exercise 3: Queueing Simulation
```python
import simpy
import random
import matplotlib.pyplot as plt

def mm1_queue(env, arrival_rate, service_rate, buffer_size):
    queue = simpy.Store(env, capacity=buffer_size)
    # ... implement arrivals, service, measure delay/loss
    pass

# Vary ρ from 0.1 to 0.95, plot delay and loss
```

### Exercise 4: eBPF TCP Latency Tracing
```bash
# Using bpftrace (Linux 4.10+)
bpftrace -e '
tracepoint:tcp:tcp_retransmit_skb {
  @retrans[comm] = count();
}
tracepoint:tcp:tcp_probe {
  @rtt[comm] = avg(args->rtt_us);
}
'
# Run workload, observe retransmits and RTT by process
```

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| *Queueing Systems Vol 1: Theory* (Kleinrock) | Textbook | Queueing theory foundation |
| *Computer Networks: A Systems Approach* (Peterson & Davie) | Textbook | Performance chapter |
| *BPF Performance Tools* (Gregg) | Book | eBPF observability |
| *TCP/IP Illustrated Vol. 1* (Stevens) | Reference | TCP performance |

---

## ✅ Module Completion Checklist

- [ ] Can apply Little's Law and M/M/1 formulas
- [ ] Can explain bufferbloat and configure FQ-CoDel/CAKE
- [ ] Can tune TCP for high BDP paths (BBR, window scaling, pacing)
- [ ] Can design HTTP/2/3 optimization strategy
- [ ] Can diagnose incast, bufferbloat, retransmission storms
- [ ] Can use iperf3, flent, TWAMP, eBPF for measurement
- [ ] Can calculate capacity with Erlang/formulas
- [ ] Completed all four hands-on exercises

---

## 🔗 Navigation

| Previous | Next |
|----------|------|
| [Module 11: Network Devices & Infrastructure](../11-network-devices-and-infrastructure/README.md) | [Module 13: Network Management & Troubleshooting](../13-network-management-and-troubleshooting/README.md) |

---

## 🔗 Cross-References

| Topic | Related Modules | Connection |
|-------|----------------|------------|
| Performance Fundamentals (Latency, Throughput, Jitter, Loss) | [Module 03](../03-physical-layer/README.md#038-bit-rate), [Module 07](../07-transport-layer/README.md#0715-flow-control), [Module 11](../11-network-devices-and-infrastructure/README.md#111-switch-architecture) | Physical bandwidth → TCP flow control → Switch buffer architecture |
| Queueing Theory (M/M/1, M/G/1, Little's Law) | [Module 07](../07-transport-layer/README.md#0718-congestion-window), [Module 11](../11-network-devices-and-infrastructure/README.md#111-switch-architecture), [Module 16](../16-advanced-networking/README.md#10-in-band-network-telemetry) | TCP cwnd → Switch queues → INT telemetry |
| Bufferbloat & AQM (RED, CoDel, PIE, FQ-CoDel, CAKE) | [Module 04](../04-data-link-layer/README.md#0414-flow-control), [Module 07](../07-transport-layer/README.md#0719-congestion-control), [Module 11](../11-network-devices-and-infrastructure/README.md#111-switch-architecture) | Link-layer flow control → TCP congestion control → Switch buffer management |
| TCP Performance Optimization (BBR, CUBIC, Window Scaling, Pacing) | [Module 07](../07-transport-layer/README.md#0724-tcp-congestion-algorithms), [Module 11](../11-network-devices-and-infrastructure/README.md#114-load-balancers), [Module 15](../15-modern-internet-architecture/README.md#155-internet-resilience--measurement) | Congestion algorithms → Load balancer health → Internet measurement |
| Application-Layer Performance (HTTP/1.1/2/3, Connection Pooling, Caching) | [Module 08](../08-application-layer/README.md#082-http-evolution), [Module 15](../15-modern-internet-architecture/README.md#151-cdn-architecture), [Module 13](../13-network-management-and-troubleshooting/README.md#132-monitoring-stack-architecture) | HTTP evolution → CDN architecture → Monitoring stack |
| Data Center Network Performance (Incast, DCTCP, RoCEv2) | [Module 04](../04-data-link-layer/README.md#0437-link-aggregation), [Module 11](../11-network-devices-and-infrastructure/README.md#111-switch-architecture), [Module 14](../14-virtualization-and-cloud-networking/README.md#142-vxlan-data-plane--control-plane) | Link aggregation → Switch PFC/ECN → VXLAN/EVPN |
| Measurement Methodologies (Active/Passive, TWAMP, OWAMP, NetFlow, eBPF) | [Module 06](../06-routing/README.md#0631-convergence), [Module 11](../11-network-devices-and-infrastructure/README.md#118-network-operating-systems), [Module 13](../13-network-management-and-troubleshooting/README.md#134-flow-analysis-netflow-ipfix-sflow) | Route convergence → NOS telemetry → Flow analysis |
| Capacity Planning (Erlang B/C, Link Utilization, Queue Sizing) | [Module 05](../05-network-layer/README.md#0534-ip-forwarding), [Module 11](../11-network-devices-and-infrastructure/README.md#119-data-center-fabric-design), [Module 15](../15-modern-internet-architecture/README.md#158-designing-for-the-global-internet) | IP forwarding → DC fabric → Global Internet design |

---



> **"In networks, latency is the tax you pay for distance. Throughput is the reward you get for engineering. Measure both, optimize relentlessly."**

*Next: We explore Network Management & Troubleshooting — the operational practices, tools, and methodologies that keep networks running.*