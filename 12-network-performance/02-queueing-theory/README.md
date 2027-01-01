[Home](../../README.md)
> [Module 12: Network Performance & Congestion](../README.md)
> Queueing Theory

[← Previous Topic](../01-performance-metrics-measurement/README.md)
[Module Index](../README.md)
[Next Topic →](../03-congestion-control-theory/README.md)

---

## Module Index
- [← Previous: 01. Performance Metrics & Measurement →](./01-performance-metrics-measurement/README.md) | [Next: 03. Congestion Control Theory →](./03-congestion-control-theory/README.md)

---

## Queueing Theory

Queueing theory provides the mathematical foundation for understanding buffer behavior, congestion formation, and performance trade-offs in network devices. It models how packets arrive, wait, and are serviced.

### Fundamental Concepts

#### Kendall's Notation
```
A/S/c/K/N/D
```
| Symbol | Meaning | Common Values |
|--------|---------|---------------|
| **A** | Arrival process | M (Markov/Poisson), D (Deterministic), G (General) |
| **S** | Service time distribution | M, D, G |
| **c** | Number of servers | 1, 2, ∞ |
| **K** | System capacity (buffer + servers) | ∞, finite |
| **N** | Population size | ∞, finite |
| **D** | Queue discipline | FIFO, LIFO, Priority, RR |

**Common Models:**
- **M/M/1**: Poisson arrivals, exponential service, 1 server, infinite buffer
- **M/M/1/K**: Finite buffer (packet loss when full)
- **M/G/1**: General service time (more realistic)
- **G/G/1**: General arrivals and service (most general, no closed form)

### Little's Law
```
L = λ × W
```
| Symbol | Meaning |
|--------|---------|
| **L** | Average number of packets in system |
| **λ** | Arrival rate (packets/sec) |
| **W** | Average time in system (sec) |

**Also applies to queue only:**
```
Lq = λ × Wq
```

### M/M/1 Queue Analysis

```mermaid
graph LR
    A[Arrival λ] --> B[Queue]
    B --> C[Server μ]
    C --> D[Departure]
    B -.->|ρ = λ/μ| E[Utilization]
```

**Key Formulas:**
| Metric | Formula | Condition |
|--------|---------|-----------|
| Utilization (ρ) | λ / μ | ρ < 1 (stable) |
| Avg packets in system (L) | ρ / (1 - ρ) | - |
| Avg packets in queue (Lq) | ρ² / (1 - ρ) | - |
| Avg time in system (W) | 1 / (μ - λ) | - |
| Avg time in queue (Wq) | ρ / (μ - λ) | - |
| Prob(n packets) | (1-ρ) × ρⁿ | n = 0,1,2... |

### Finite Buffer: M/M/1/K

When buffer size = K (including packet in service):
- **Blocking Probability**: P(block) = P_K = (1-ρ)ρᴷ / (1-ρᴷ⁺¹)
- **Throughput**: λ × (1 - P_K)
- **Effective utilization**: ρ × (1 - P_K)

### Traffic Models in Networking

| Model | Characteristics | Use Case |
|-------|-----------------|----------|
| **Poisson (M)** | Memoryless, exponential inter-arrival | Aggregate traffic, web requests |
| **Pareto/Heavy-tailed** | Bursty, self-similar | Real Internet traffic, video |
| **Markov-Modulated (MMPP)** | State-dependent rates | Correlated bursts, ON/OFF sources |
| **Deterministic (D)** | Fixed intervals | CBR traffic, clock synchronization |

### Self-Similarity & Long-Range Dependence

Real network traffic exhibits **Hurst parameter H > 0.5**:
- Burstiness at all time scales
- Traditional Poisson models underestimate queue sizes
- Buffer sizing must account for heavy tails

```mermaid
graph TD
    A[Microseconds] -->|Burst| B[Milliseconds]
    B -->|Burst| C[Seconds]
    C -->|Burst| D[Minutes]
    D -->|Burst| E[Hours]
    style A fill:#ffcccc
    style E fill:#ccffcc
```

### Queueing Discipline Impact

| Discipline | Delay Fairness | Implementation | Use Case |
|------------|----------------|----------------|----------|
| **FIFO** | None (FCFS) | Simple | Default, best-effort |
| **Priority** | Class-based | Multiple queues | Voice/video priority |
| **WFQ** | Flow fairness | Per-flow state | Fair bandwidth sharing |
| **DRR** | Weighted fairness | O(1) complexity | High-speed routers |
| **FQ-CoDel** | Flow isolation + AQM | Linux default | Modern AQM |

### Network Calculus (Deterministic Bounds)

For hard guarantees (VoIP, industrial control):
- **Arrival curve** α(t): Maximum data in any interval t
- **Service curve** β(t): Minimum service in any interval t
- **Backlog bound**: sup{α(t) - β(t)}
- **Delay bound**: inf{d ≥ 0: α(t) ≤ β(t+d)}

### Buffer Sizing Guidelines

| Approach | Formula | Trade-off |
|----------|---------|-----------|
| **Rule of thumb** | BDP = Bandwidth × RTT | Simple, often oversized |
| **Queueing theory** | Based on loss target (e.g., 10⁻⁶) | Requires traffic model |
| **Dynamic/Adaptive** | BDP × f(utilization) | Complex, responsive |
| **Shallow buffers** | < BDP (with AQM) | Low latency, needs AQM |

### Practical Implications

1. **High utilization → exponential delay growth** (ρ/(1-ρ))
2. **Burstiness requires larger buffers** than Poisson predicts
3. **FIFO + large buffers = bufferbloat** (high latency under load)
4. **AQM + shallow buffers = low latency** (modern approach)
5. **Per-flow queuing (FQ) prevents** head-of-line blocking

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Transport Layer (Module 07)](../07-transport-layer/README.md) | Congestion | TCP queueing |
| [Data Link Layer (Module 04)](../04-data-link-layer/README.md) | Flow | Link queueing |
| [Advanced Networking (Module 16)](../16-advanced-networking/README.md) | Int | Queue telemetry |
| [Routing (Module 06)](../06-routing/README.md) | Te | Congestion-aware TE |
| [Advanced Networking (Module 16)](../16-advanced-networking/README.md) | Ecn | ECN marking |


<div align="center">
**[⬆ Back to Top](#queueing-theory)** | **[📖 Module Index](../README.md)** | **[← Previous](../01-performance-metrics-measurement/README.md)** | **[Next →](../03-congestion-control-theory/README.md)**
</div>
