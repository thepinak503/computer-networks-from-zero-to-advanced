[Home](../../README.md)
> [Module 12: Network Performance & Congestion](../README.md)
> Explicit Congestion Notification

[← Previous Topic](../04-active-queue-management/README.md)
[Module Index](../README.md)
[Next Topic →](../06-quality-of-service/README.md)

---

## Module Index
- [← Previous: 04. Active Queue Management →](./04-active-queue-management/README.md) | [Next: 06. Quality of Service →](./06-quality-of-service/README.md)

---

## Explicit Congestion Notification (ECN)

ECN allows network devices to signal congestion by *marking* packets instead of *dropping* them. This avoids retransmission delay and improves throughput, especially for latency-sensitive applications.

### ECN Field Definitions

#### IP Header (IPv4: TOS byte, IPv6: Traffic Class)
```
Bits 6-7 (ECN field):
00 = Not-ECT (Not ECN-Capable Transport)
01 = ECT(1) (ECN-Capable Transport)
10 = ECT(0) (ECN-Capable Transport)
11 = CE (Congestion Experienced)
```

#### TCP Header (Flags byte, bits 6-7)
```
Bit 6: ECE (ECN-Echo) - Receiver tells sender "CE received"
Bit 7: CWR (Congestion Window Reduced) - Sender acknowledges reaction
```

### ECN Negotiation & Operation

```mermaid
sequenceDiagram
    participant S as Sender
    participant N as Network
    participant R as Receiver
    
    S->>N: SYN (ECT=1, CWR=0, ECE=0)
    N->>R: SYN (ECT=1)
    R->>N: SYN-ACK (ECT=1, ECE=0, CWR=0)
    N->>S: SYN-ACK (ECT=1)
    
    Note over S,R: ECN Negotiated
    
    S->>N: Data (ECT=1)
    N->>N: Queue builds
    N->>R: Data (CE=11)  <-- Marked!
    R->>N: ACK (ECE=1)
    N->>S: ACK (ECE=1)
    S->>N: Data (CWR=1)  <-- Reacted!
```

### ECN State Machine (TCP Sender)

```
                    ┌─────────────────┐
                    │   Normal        │
                    │   (no ECN)      │
                    └────────┬────────┘
                             │ SYN with ECT
                             ▼
                    ┌─────────────────┐
                    │   ECN Capable   │
                    └────────┬────────┘
                             │ Receive CE
                             ▼
              ┌─────────────────────────────┐
              │ Reduce cwnd (like loss)     │
              │ Set CWR on next packet      │
              └──────────────┬──────────────┘
                             │ Receive ACK with ECE=0
                             ▼
                    ┌─────────────────┐
                    │   Normal        │
                    └─────────────────┘
```

### ECN Variants & Extensions

| RFC | Name | Key Feature |
|-----|------|-------------|
| **3168** | ECN | Original TCP ECN |
| **8311** | Relaxing Restrictions | Allow ECN on retransmissions |
| **8511** | ECN for RTP/UDP | ECN with RTP/RTCP |
| **9331** | More Accurate ECN | AccECN: precise byte counting |
| **9332** | L4S ECN | Dual queue, scalable CC |
| **8879** | ECN for MPTCP | Per-subflow ECN |

### AccECN (Accurate ECN) - RFC 9331

Traditional ECN: 1 bit per ACK (ECE) → ambiguity with delayed ACKs
AccECN: 3 TCP options + 1-bit flags → exact CE byte count

```
Option Kind=0xDE (AccECN):
  - ACE: Accumulated CE counter (24 bits)
  - ECN flags: ECE, CWR, ECEB
```

**Benefits:**
- Precise congestion signal for modern CC (BBR, DCTCP)
- Works with delayed ACKs, SACK, loss recovery
- Enables byte-accounting congestion control

### L4S (Low Latency, Low Loss, Scalable Throughput)

```mermaid
graph LR
    A[Traffic] --> B{Classifier}
    B -->|Classic| C[Classic Queue + AQM]
    B -->|L4S| D[L4S Queue + AQM]
    C --> E[Coupled AQM]
    D --> E
    E --> F[Link]
```

**Architecture:**
- **Dual Queue Coupled AQM**: Separate queues for Classic and L4S
- **Coupling**: L4S queue controls Classic queue drop probability
- **Scalable CC**: Prague (TCP), BBRv3, SCReAM (RTP) — react to *marking rate*, not just binary signal

**L4S Codepoints:**
- ECT(1) = L4S capable
- CE = congestion (same)
- Classic uses ECT(0)

### ECN Benefits & Challenges

| Benefit | Challenge |
|---------|-----------|
| No retransmission delay | Middlebox interference (clear ECN bits) |
| Better throughput | Incorrect implementation causes collapse |
| Lower latency | Requires end-to-end support |
| Accurate signal (AccECN) | Fairness with non-ECN flows |

### Middlebox Issues

```mermaid
graph TD
    A[Sender: ECT=1] --> B[Middlebox]
    B -->|Strips ECN| C[Receiver: Not-ECT]
    C --> D[ECN Fails Silently]
    
    A --> E[Firewall]
    E -->|Drops ECT packets| F[Connection Fails]
    
    A --> G[Load Balancer]
    G -->|Resets CE| H[Wrong Signal]
```

**Mitigations:**
- ECN fallback (RFC 3168: retry without ECN)
- `net.ipv4.tcp_ecn_fallback = 1` (Linux)
- Path MTU discovery style probing

### Deployment Status

| Component | Support |
|-----------|---------|
| **Linux Kernel** | Full (since 2.4), AccECN (5.12+), L4S (5.18+) |
| **Windows** | ECN (Vista+), AccECN (10 20H1+), L4S (11 22H2+) |
| **BSD/macOS** | ECN, AccECN (FreeBSD 14+) |
| **QUIC/HTTP/3** | Native ECN support |
| **Data Center** | DCTCP requires ECN |
| **Internet** | ~80% paths support ECN (2024) |

### Enabling ECN

```bash
# Linux sysctl
net.ipv4.tcp_ecn = 1          # 0=off, 1=on (request), 2=fallback only
net.ipv4.tcp_ecn_fallback = 1 # Retry without ECN if needed

# Verify
sysctl net.ipv4.tcp_ecn
# Check connection
ss -ti | grep ecn
```

### ECN with AQM

| AQM | ECN Behavior |
|-----|--------------|
| **RED** | Mark when avg queue > min_th, drop when > max_th |
| **CoDel** | Mark when sojourn > target, drop if not ECT |
| **PIE** | Mark based on drop probability |
| **FQ-CoDel/CAKE** | Per-flow marking, preserves flow isolation |
| **DualQ (L4S)** | L4S queue marks, Classic queue drops |

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Transport Layer (Module 07)](../07-transport-layer/README.md) | Congestion | TCP algorithms |
| [Routing (Module 06)](../06-routing/README.md) | Te | Congestion-aware TE |
| [Advanced Networking (Module 16)](../16-advanced-networking/README.md) | Ecn | ECN marking |


<div align="center">
**[⬆ Back to Top](#explicit-congestion-notification)** | **[📖 Module Index](../README.md)** | **[← Previous](../04-active-queue-management/README.md)** | **[Next →](../06-quality-of-service/README.md)**
</div>
