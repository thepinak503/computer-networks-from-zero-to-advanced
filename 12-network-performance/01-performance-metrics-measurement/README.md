[Home](../../README.md)
> [Module 12: Network Performance & Congestion](../README.md)
> Performance Metrics Measurement

[← Previous Topic](../README.md)
[Module Index](../README.md)
[Next Topic →](../02-queueing-theory/README.md)

---

## Module Index
- [← Previous: Module 11 - Network Devices & Architecture](../README.md) | [Next: 02. Queueing Theory →](./02-queueing-theory/README.md)

---

## Performance Metrics & Measurement

Network performance measurement is the foundation of understanding, optimizing, and troubleshooting network behavior. Without accurate metrics, you cannot diagnose problems, plan capacity, or verify improvements.

### Key Performance Metrics

| Metric | Definition | Unit | Typical Target |
|--------|------------|------|----------------|
| **Latency** | Time for a packet to travel source→destination | ms | < 50ms (LAN), < 150ms (WAN) |
| **Jitter** | Variation in packet arrival times | ms | < 30ms (voice), < 10ms (video) |
| **Throughput** | Actual data transfer rate achieved | bps/Gbps | Depends on link capacity |
| **Packet Loss** | Percentage of packets not delivered | % | < 0.1% (critical apps) |
| **Availability** | Percentage of time network is operational | % | 99.9% - 99.999% |
| **Utilization** | Percentage of link capacity in use | % | 40-70% (optimal), < 80% (avoid congestion) |

### Latency Components

```mermaid
graph LR
    A[Propagation Delay] -->|Speed of light in medium| B[Transmission Delay]
    B -->|Packet size / Bandwidth| C[Queuing Delay]
    C -->|Buffer wait time| D[Processing Delay]
    D -->|Header processing, routing lookup| E[Total Latency]
```

- **Propagation Delay**: Distance / Speed of light in medium (~5 µs/km in fiber)
- **Transmission Delay**: Packet size / Link bandwidth
- **Queuing Delay**: Time waiting in router/switch buffers (variable)
- **Processing Delay**: CPU time for forwarding decisions

### Measurement Methodologies

#### Active Measurement
- **Ping/ICMP**: Basic reachability and RTT
- **Traceroute**: Path discovery + per-hop latency
- **iperf3 / nuttcp**: Throughput testing (TCP/UDP)
- **OWAMP / TWAMP**: One-way delay measurement (RFC 4656/5357)

#### Passive Measurement
- **NetFlow / IPFIX**: Flow-level statistics
- **sFlow**: Sampled packet headers
- **Packet Capture (pcap)**: Full packet analysis
- **Telemetry (gNMI, NETCONF)**: Structured device metrics

#### Hybrid Approaches
- **Two-Way Active Measurement Protocol (TWAMP)**: Active with precise timestamps
- **PMIP (Performance Monitoring IP)**: In-band measurement

### Tools Comparison

| Tool | Type | Best For | Limitations |
|------|------|----------|-------------|
| `ping` | Active | Basic RTT, reachability | No path info, ICMP may be deprioritized |
| `traceroute` | Active | Path discovery, per-hop RTT | Asymmetric paths, load balancing confusion |
| `iperf3` | Active | Throughput, bandwidth | Requires server, single flow |
| `mtr` | Active | Continuous path monitoring | Combines ping + traceroute |
| `smokeping` | Active | Long-term latency graphs | ICMP only |
| `NetFlow/sFlow` | Passive | Traffic analysis, anomalies | Sampled, no payload |
| `Wireshark` | Passive | Deep packet analysis | Storage intensive |
| `Prometheus + node_exporter` | Passive | Time-series metrics | Requires instrumentation |

### Statistical Considerations

```mermaid
graph TD
    A[Raw Measurements] --> B[Outlier Detection]
    B --> C[Percentile Calculation]
    C --> D[p50, p90, p95, p99, p99.9]
    D --> E[SLA Compliance]
    E --> F[Alerting Thresholds]
```

- **Mean**: Sensitive to outliers
- **Median (p50)**: Typical experience
- **p95/p99**: Tail latency (user-perceived "slowness")
- **Standard Deviation**: Jitter indicator
- **Sample Size**: Minimum 1000 samples for statistical significance

### SLA/SLO/SLI Framework

| Concept | Definition | Example |
|---------|------------|---------|
| **SLI** (Service Level Indicator) | Quantifiable measure | "99th percentile latency < 200ms" |
| **SLO** (Service Level Objective) | Target for SLI | "99.9% of requests < 200ms" |
| **SLA** (Service Level Agreement) | Contract with consequences | "99.9% uptime or 10% credit" |

### Error Budget Concept

```
Error Budget = (1 - SLO) × Time Period
```

- 99.9% SLO over 30 days = 43.2 minutes error budget
- Spend budget on: deployments, experiments, risk-taking
- Exhaust budget = freeze changes, focus on reliability

### Best Practices

- [ ] Measure at multiple vantage points (client, edge, core, server)
- [ ] Use consistent methodology (same tool, same interval)
- [ ] Separate control plane vs. data plane metrics
- [ ] Correlate with application-level metrics (apdex, error rates)
- [ ] Automate collection; manual measurement doesn't scale
- [ ] Store raw data for retrospective analysis
- [ ] Define SLIs before building dashboards

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Transport Layer (Module 07)](../07-transport-layer/README.md) | Tcp | TCP metrics |
| [Management (Module 13)](../13-network-management-and-troubleshooting/README.md) | Monitoring | Observability metrics |
| [Network Devices (Module 11)](../11-network-devices-and-infrastructure/README.md) | Benchmarking | Device benchmarking |
| [Routing (Module 06)](../06-routing/README.md) | Te | RSVP-TE/SR-TE |
| [Advanced Networking (Module 16)](../16-advanced-networking/README.md) | Sr Te | SR-TE |


<div align="center">
**[⬆ Back to Top](#performance-metrics-measurement)** | **[📖 Module Index](../README.md)** | **[← Previous](../README.md)** | **[Next →](../02-queueing-theory/README.md)**
</div>
