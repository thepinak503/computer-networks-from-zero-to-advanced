[Home](../../README.md)
> [Module 00: Introduction to Computer Networks](../README.md)
> Measuring Network Performance

[← Previous Topic](../06-network-vs-internet-vs-web/README.md)
[Module Index](../README.md)
[Next Topic →](../08-end-to-end-principle/README.md)

---

# Measuring Network Performance

> **Prerequisites**: [Network vs. Internet vs. Web](../06-network-vs-internet-vs-web/README.md)  
> **Estimated Time**: 30-40 minutes  
> **Learning Objective**: Understand key performance metrics, how to measure them, and what they mean for users and applications

---

## 🎯 Learning Outcomes

By the end of this topic, you will be able to:

- [ ] Define and distinguish: bandwidth, throughput, latency, jitter, packet loss
- [ ] Explain the bandwidth-delay product and its significance
- [ ] Select appropriate tools for each metric
- [ ] Interpret measurement results in context
- [ ] Relate metrics to user experience (QoE)

---

## 📖 The Five Key Metrics

```mermaid
graph LR
    METRICS[Network Performance Metrics]
    METRICS --> BW[Bandwidth<br/>Capacity]
    METRICS --> TP[Throughput<br/>Achieved Rate]
    METRICS --> LAT[Latency<br/>Delay]
    METRICS --> JIT[Jitter<br/>Variation]
    METRICS --> LOSS[Packet Loss<br/>Reliability]
    
    style BW fill:#e3f2fd
    style TP fill:#fff3e0
    style LAT fill:#e8f5e9
    style JIT fill:#fce4ec
    style LOSS fill:#f3e5f5
```

| Metric | Question It Answers | Unit | Typical Range |
|--------|---------------------|------|---------------|
| **Bandwidth** | How wide is the pipe? | bps (Gbps, Mbps) | 100 Mbps – 100 Gbps |
| **Throughput** | How much actually gets through? | bps | ≤ Bandwidth |
| **Latency** | How long does it take? | ms (RTT) | 1 ms (LAN) – 200 ms (intercontinental) |
| **Jitter** | How consistent is the delay? | ms | < 30 ms (good), > 50 ms (poor) |
| **Packet Loss** | How much disappears? | % | < 0.1% (good), > 1% (problematic) |

---

## 📏 Bandwidth vs. Throughput

### Bandwidth (Capacity)
- **Theoretical maximum** data rate of a link
- Determined by physical layer: modulation, encoding, spectrum
- **Analogy**: Width of a water pipe

### Throughput (Goodput)
- **Actual achieved** data rate at application layer
- Always ≤ Bandwidth (overhead, contention, loss, congestion)
- **Analogy**: Water actually flowing through the pipe

```mermaid
graph LR
    BW[Bandwidth<br/>1 Gbps] --> OH[Overhead<br/>Headers, framing]
    OH --> CONT[Contention<br/>Shared medium]
    CONT --> LOSS[Loss/Retransmit<br/>TCP recovery]
    LOSS --> CONG[Congestion<br/>Queue drops]
    CONG --> TP[Throughput<br/>~800-950 Mbps]
    
    style BW fill:#e3f2fd
    style TP fill:#c8e6c9
```

### Typical Overhead Breakdown (Ethernet + IPv4 + TCP)

| Layer | Overhead | % of 1500 MTU |
|-------|----------|---------------|
| Ethernet | 18 B (header + FCS + preamble) | 1.2% |
| IPv4 | 20 B | 1.3% |
| TCP | 20 B | 1.3% |
| **Total** | **58 B** | **3.9%** |
| **Payload** | **1442 B** | **96.1%** |

---

## ⏱️ Latency Components

Latency (one-way) or RTT (round-trip) = sum of four components:

```mermaid
graph LR
    LAT[Total Latency] --> PROP[Propagation<br/>Distance / Speed of Light]
    LAT --> TRANS[Transmission<br/>Packet Size / Bandwidth]
    LAT --> PROC[Processing<br/>Routing, ACL, NAT]
    LAT --> QUEUE[Queueing<br/>Congestion, Buffering]
    
    style PROP fill:#e3f2fd
    style TRANS fill:#fff3e0
    style PROC fill:#e8f5e9
    style QUEUE fill:#fce4ec
```

| Component | Formula | Typical Value | Controllable? |
|-----------|---------|---------------|---------------|
| **Propagation** | Distance / (2×10⁸ m/s in fiber) | 5 ms / 1000 km | ❌ Physics |
| **Transmission** | Packet Size / Bandwidth | 12 µs (1500 B @ 1 Gbps) | ✅ Larger MTU |
| **Processing** | Router CPU, TCAM lookup | 1-10 µs/hop | ✅ Hardware |
| **Queueing** | Traffic intensity, buffer size | 0-100+ ms | ✅ QoS, AQM |

---

## 📊 Bandwidth-Delay Product (BDP)

> **BDP = Bandwidth × RTT** = bits "in flight" to fill the pipe

### Why BDP Matters

| Scenario | Bandwidth | RTT | BDP | TCP Window Needed |
|----------|-----------|-----|-----|-------------------|
| LAN | 10 Gbps | 0.5 ms | 625 KB | 625 KB |
| Cross-country | 1 Gbps | 50 ms | 6.25 MB | 6.25 MB |
| Trans-pacific | 10 Gbps | 150 ms | 187.5 MB | 187.5 MB |
| Satellite | 100 Mbps | 600 ms | 7.5 MB | 7.5 MB |

**If TCP window < BDP → link underutilized** (long fat networks problem)

---

## 🌊 Jitter: The Hidden Killer

**Jitter** = variation in packet arrival time (inter-packet delay variation)

### Causes
| Cause | Mechanism |
|-------|-----------|
| **Queueing variation** | Packets wait different times in buffers |
| **Route changes** | Path length changes mid-flow |
| **Congestion bursts** | Competing traffic comes in waves |
| **Wireless variability** | Signal fading, retries, roaming |

### Impact by Application
| Application | Jitter Tolerance | Mitigation |
|-------------|------------------|------------|
| **VoIP/Video Call** | < 30 ms | Jitter buffer (20-200 ms) |
| **Gaming** | < 50 ms | Prediction, lag compensation |
| **Streaming Video** | High (buffered) | Large client buffer (5-30 s) |
| **Web Browsing** | Very high | TCP handles it |
| **File Transfer** | Very high | TCP handles it |

---

## 📉 Packet Loss: Causes and Effects

### Common Causes
| Cause | Layer | Example |
|-------|-------|---------|
| **Buffer overflow** | Network/Transport | Congestion, tail drop |
| **Bit errors** | Physical | Fiber cut, wireless interference |
| **TTL expiry** | Network | Routing loop, too many hops |
| **ACL/Firewall drop** | Network/Application | Policy, security |
| **MTU mismatch** | Data Link | Fragmentation needed, DF bit set |

### TCP vs. UDP Response to Loss
| Protocol | Response | Result |
|----------|----------|--------|
| **TCP** | Detects via ACK timeout / dupACKs → retransmit, reduce window | Self-healing, but throughput drops |
| **UDP** | No built-in detection | Application must handle (or ignore) |

---

## 🛠️ Measurement Tools

| Metric | CLI Tools | GUI/Advanced | Continuous Monitoring |
|--------|-----------|--------------|----------------------|
| **Bandwidth** | `iperf3`, `speedtest-cli` | Fast.com, Ookla | SNMP, Prometheus node_exporter |
| **Throughput** | `iperf3 -R`, `curl -w` | Wireshark IO graphs | NetFlow, sFlow, streaming telemetry |
| **Latency** | `ping`, `hping3` | SmokePing, Grafana | Prometheus blackbox_exporter |
| **Jitter** | `ping -i 0.2`, `iperf3 -J` | Wireshark RTP analysis | Prometheus, InfluxDB |
| **Packet Loss** | `ping -c 100`, `mtr` | Wireshark expert info | SNMP ifOutDiscards, NetFlow |

### Quick Reference Commands
```bash
# Bandwidth/Throughput test
iperf3 -c server.example.com -t 30 -P 4

# Latency + jitter (100 pings, 0.2s interval)
ping -c 100 -i 0.2 8.8.8.8

# Path analysis with loss per hop
mtr -r -c 100 8.8.8.8

# Continuous latency graph
smokeping --config /etc/smokeping/config
```

---

## 📝 Key Takeaways

- [ ] Bandwidth = capacity; Throughput = achieved rate (always lower)
- [ ] Latency = propagation + transmission + processing + queueing
- [ ] BDP determines required TCP window for full utilization
- [ ] Jitter kills real-time apps; TCP hides it for bulk transfer
- [ ] Packet loss triggers TCP congestion control → throughput collapse
- [ ] Measure with the right tool; continuous monitoring beats spot checks

---

## 📚 Further Reading

- [RFC 1323](https://www.rfc-editor.org/rfc/rfc1323) — TCP Extensions for High Performance (window scaling, timestamps)
- [RFC 3390](https://www.rfc-editor.org/rfc/rfc3390) — Increasing TCP's Initial Window
- [Mathis et al. (1997). *The Macroscopic Behavior of the TCP Congestion Avoidance Algorithm*](https://www.cs.princeton.edu/courses/archive/spr05/cos561/papers/mathis97.pdf) — Throughput formula
- [ITU-T G.107](https://www.itu.int/rec/T-REC-G.107) — The E-model (QoE from metrics)

---

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Network Types (Module 01)](../01-network-types-and-architectures/README.md) | Network Types | PAN/LAN/MAN/WAN classification |
| [Network Models (Module 02)](../02-network-models/README.md) | Models | OSI/TCP/IP reference models |
| [Performance (Module 12)](../12-network-performance/README.md) | Metrics | Latency, throughput, jitter measurement |


<div align="center">
**[⬆ Back to Top](#measuring-network-performance)** | **[📖 Module Index](../README.md)** | **[← Previous](../06-network-vs-internet-vs-web/README.md)** | **[Next →](../08-end-to-end-principle/README.md)**
</div>
