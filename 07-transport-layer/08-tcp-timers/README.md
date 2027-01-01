# Topic 08: TCP Timers — RTO, Persist, Keepalive, TIME_WAIT

> **Module**: [07 - Transport Layer](../README.md) | **Status**: 📋 Planned | **Prerequisites**: [Topic 07: TCP Congestion Control](07-tcp-congestion-control/README.md)

---

## 📖 Overview

TCP uses multiple timers to manage connection reliability, congestion control, and resource cleanup. This topic covers the four critical timers: **RTO** (Retransmission Timeout), **Persist** (zero-window probing), **Keepalive** (idle connection detection), and **TIME_WAIT** (post-close state).

---

## 🎯 Learning Objectives

- [ ] Explain RTO calculation: SRTT, RTTVAR, Karn's algorithm
- [ ] Detail Persist timer: zero-window probing, exponential backoff
- [ ] Describe Keepalive: idle detection, configuration, trade-offs
- [ ] Understand TIME_WAIT: 2×MSL, purpose, optimization (tcp_tw_reuse)
- [ ] Analyze timer interactions with congestion control
- [ ] Configure timers via sysctl for different environments

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [07: TCP Congestion Control](07-tcp-congestion-control/README.md) | [Module 07](../README.md) | [09: TCP Optimization](09-tcp-optimization/README.md) |

**Breadcrumb**: [Home](../../README.md) > [Module 07](../README.md) > TCP Timers

---

## 🔗 Related Topics

| Topic | Module | Relationship |
|-------|--------|--------------|
| [TCP Reliability](05-tcp-reliability/README.md) | 07 | Retransmission logic uses RTO |
| [TCP Congestion Control](07-tcp-congestion-control/README.md) | 07 | RTO affects loss detection |
| [TCP State Machine](28-tcp-state-machine/README.md) | 07 | TIME_WAIT is a state |
| [Network Performance](../12-network-performance/README.md) | 12 | Timer tuning for performance |

---

## ⏱️ Key Concepts

### The Four TCP Timers

```mermaid
graph TD
    subgraph RTO[RTO Timer]
        R1[Retransmission Timeout]
        R2[RFC 6298 Algorithm]
        R3[SRTT, RTTVAR, RTO = SRTT + 4×RTTVAR]
    end
    
    subgraph Persist[Persist Timer]
        P1[Zero Window Probe]
        P2[Exponential Backoff]
        P3[5s, 10s, 20s, 40s... max 60s]
    end
    
    subgraph Keepalive[Keepalive Timer]
        K1[Idle Connection Detection]
        K2[Default: 2 hours idle]
        K3[Probe interval, count, timeout]
    end
    
    subgraph TIMEWAIT[TIME_WAIT Timer]
        T1[2 × MSL]
        T2[MSL = 60s (Linux)]
        T3[Prevents delayed segment confusion]
    end
    
    style RTO fill:#e3f2fd
    style Persist fill:#fff3e0
    style Keepalive fill:#e8f5e9
    style TIMEWAIT fill:#fce4ec
```

---

## 🔁 RTO (Retransmission Timeout) — RFC 6298

### Core Algorithm

```
Initial RTO:  1 second (RFC 6298) or 3 seconds (legacy)

On each RTT sample (R'):
    SRTT = (1 - α) × SRTT + α × R'      # α = 1/8
    RTTVAR = (1 - β) × RTTVAR + β × |SRTT - R'|  # β = 1/4
    RTO = SRTT + max(G, 4 × RTTVAR)     # G = clock granularity (1ms)

Clamped:  RTO_min ≤ RTO ≤ RTO_max
          (typically 200ms - 120s)
```

### Karn's Algorithm (Critical!)

**Problem**: Retransmitted segments create ambiguous RTT samples (is ACK for original or retransmit?)

**Solution**: 
- **Don't update RTO on retransmitted segments**
- Only measure RTT for segments sent *once*
- On retransmission: **RTO = RTO × 2** (exponential backoff)

```mermaid
sequenceDiagram
    participant Sender
    participant Receiver
    Sender->>Receiver: Seg 1 (seq=100)
    Note right of Sender: Timer starts
    Sender->>Sender: RTO expires
    Sender->>Receiver: Seg 1 RETRANS (seq=100)
    Note right of Sender: RTO *= 2 (Karn's)
    Receiver->>Sender: ACK 200
    Sender->>Sender: RTT sample for original? NO (ambiguous)
    Sender->>Receiver: Seg 2 (seq=200) NEW
    Receiver->>Sender: ACK 300
    Sender->>Sender: RTT sample VALID → Update SRTT, RTTVAR
```

### RTO Calculation Example

| Event | SRTT (ms) | RTTVAR (ms) | RTO (ms) | Notes |
|-------|-----------|-------------|----------|-------|
| Initial | — | — | 1000 | Default |
| Sample 1: RTT=100 | 100 | 25 | 200 | SRTT=100, RTTVAR=25 |
| Sample 2: RTT=120 | 102.5 | 30.6 | 225 | SRTT→102.5, RTTVAR→30.6 |
| Sample 3: RTT=90 | 100.9 | 28.7 | 216 | Converging |
| Retransmission | — | — | 432 | RTO × 2 (Karn's) |
| New sample: RTT=110 | 101.7 | 28.1 | 214 | Back to normal |

---

## 🔄 Persist Timer — Zero Window Probing

### When It Fires

```
Sender receives: rwnd = 0 (receiver buffer full)
Action: Start Persist Timer
Purpose: Probe receiver to detect window reopening
```

### Exponential Backoff Schedule

| Probe # | Interval | Cumulative |
|---------|----------|------------|
| 1 | 5 seconds | 5s |
| 2 | 10 seconds | 15s |
| 3 | 20 seconds | 35s |
| 4 | 40 seconds | 75s |
| 5+ | 60 seconds (max) | — |

### Probe Segment

```
Zero-Window Probe:
- 1 byte of data (or 0 if no data queued)
- Sequence number = next expected
- Forces receiver to send ACK with current rwnd
```

### Why Not Just Wait?

- Receiver's window update might be **lost**
- Without persist, sender would wait **forever** (deadlock)
- Persist ensures **eventual progress** when buffer frees

---

## 💓 Keepalive Timer — Idle Connection Detection

### Default Configuration (Linux)

```bash
# View current settings
sysctl net.ipv4.tcp_keepalive_time    # 7200 (seconds idle before probes)
sysctl net.ipv4.tcp_keepalive_intvl   # 75   (seconds between probes)
sysctl net.ipv4.tcp_keepalive_probes  # 9    (probes before declaring dead)

# Total detection time: 7200 + 9×75 = 7875 seconds ≈ 2.18 hours
```

### Keepalive Probe Exchange

```mermaid
sequenceDiagram
    participant A
    participant B
    Note over A,B: Connection idle for tcp_keepalive_time (2h)
    A->>B: Keepalive Probe (seq=next-1, ACK=expected)
    Note right of A: Wait tcp_keepalive_intvl (75s)
    alt B alive
        B->>A: ACK (normal)
        Note over A,B: Connection healthy, timer resets
    else B dead/crashed
        Note right of A: No response after tcp_keepalive_probes (9)
        A->>A: Drop connection (ETIMEDOUT)
    end
```

### Trade-offs

| Aspect | Keepalive ON | Keepalive OFF |
|--------|--------------|---------------|
| **Resource cleanup** | Automatic | Manual/Application |
| **False positives** | Network partition → false death | None |
| **Battery (mobile)** | Periodic wakeups | Better |
| **Firewall/NAT** | Keeps mapping alive | Mapping may expire |
| **Default** | OFF (per RFC 1122) | — |

### When to Enable

- **Long-lived connections** (databases, message queues, SSH)
- **Through NAT/firewall** (prevents silent mapping expiry)
- **Application-layer heartbeats absent** (no protocol-level ping)

---

## ⏳ TIME_WAIT Timer — 2×MSL

### Why TIME_WAIT Exists

```
Scenario:
1. Active closer sends FIN, receives ACK
2. Active closer sends final ACK for peer's FIN
3. Final ACK LOST → Peer retransmits FIN
4. If active closer CLOSED immediately:
   - No socket to respond → Peer gets RST
   - Peer thinks connection aborted!
5. TIME_WAIT holds socket to absorb delayed FIN/ACK
```

### MSL (Maximum Segment Lifetime)

| Parameter | Value | Source |
|-----------|-------|--------|
| **MSL** | 60 seconds | RFC 793 (Linux: 60s) |
| **TIME_WAIT** | 2 × MSL = 120s | Ensures all segments expire |

### TIME_WAIT State Machine

```mermaid
stateDiagram-v2
    ESTABLISHED --> FIN_WAIT_1: Active close (send FIN)
    FIN_WAIT_1 --> FIN_WAIT_2: Receive ACK
    FIN_WAIT_2 --> TIME_WAIT: Receive FIN, send ACK
    TIME_WAIT --> CLOSED: Wait 2×MSL (120s)
    
    ESTABLISHED --> CLOSE_WAIT: Passive close (recv FIN)
    CLOSE_WAIT --> LAST_ACK: Send FIN
    LAST_ACK --> CLOSED: Receive ACK
```

### TIME_WAIT Optimization

| Technique | Mechanism | Trade-off |
|-----------|-----------|-----------|
| **SO_REUSEADDR** | Allow bind to port in TIME_WAIT | Risk: old segments accepted |
| **tcp_tw_reuse** (Linux) | Reuse TIME_WAIT sockets for new outgoing connections | Safe: different 4-tuple |
| **tcp_tw_recycle** (Deprecated) | Recycle based on timestamp | **Broken with NAT** — removed in Linux 4.12 |
| **SO_LINGER (linger=0)** | Abortive close (RST), no TIME_WAIT | **Dangerous**: peer gets ECONNRESET |

### tcp_tw_reuse Safety

```mermaid
graph TD
    A[New Outgoing Connection] --> B{Same 4-tuple?}
    B -->|No| C[Safe to reuse TIME_WAIT socket]
    B -->|Yes| D[Must wait or use SO_REUSEADDR]
    
    C --> E[Timestamp check: new TS > old TS]
    E -->|PASS| F[Reuse allowed]
    E -->|FAIL| D
    
    style C fill:#e8f5e9
    style D fill:#fce4ec
```

---

## 🛠️ Timer Configuration (Linux sysctl)

### RTO Parameters

```bash
# RTO bounds (ms)
sysctl net.ipv4.tcp_rto_min     # Default: 200
sysctl net.ipv4.tcp_rto_max     # Default: 120000 (120s)

# Initial RTO (RFC 6298: 1s, legacy: 3s)
sysctl net.ipv4.tcp_rto_initial # Not directly tunable in Linux
```

### Persist Timer

```bash
# Not directly tunable in standard Linux
# Hardcoded: 5s, 10s, 20s, 40s, 60s...
```

### Keepalive Parameters

```bash
# Global defaults (can be overridden per-socket via setsockopt)
sysctl net.ipv4.tcp_keepalive_time    # 7200s (2h)
sysctl net.ipv4.tcp_keepalive_intvl   # 75s
sysctl net.ipv4.tcp_keepalive_probes  # 9

# Per-socket (C):
int keepalive = 1;
int keepidle = 60;      // Start after 60s idle
int keepintvl = 10;     // Probe every 10s
int keepcnt = 3;        // 3 probes max
setsockopt(fd, SOL_SOCKET, SO_KEEPALIVE, &keepalive, sizeof(keepalive));
setsockopt(fd, IPPROTO_TCP, TCP_KEEPIDLE, &keepidle, sizeof(keepidle));
setsockopt(fd, IPPROTO_TCP, TCP_KEEPINTVL, &keepintvl, sizeof(keepintvl));
setsockopt(fd, IPPROTO_TCP, TCP_KEEPCNT, &keepcnt, sizeof(keepcnt));
```

### TIME_WAIT Parameters

```bash
# Enable TIME_WAIT reuse for outgoing connections
sysctl net.ipv4.tcp_tw_reuse=1

# TIME_WAIT timeout (not directly tunable, fixed at 60s MSL × 2)
# SO_LINGER with linger=0 for abortive close (use carefully!)
```

---

## 📊 Timer Interaction Summary

| Timer | Trigger | Action | Interacts With |
|-------|---------|--------|----------------|
| **RTO** | No ACK received | Retransmit, backoff | Congestion control (cwnd↓), Karn's algo |
| **Persist** | rwnd=0 received | Probe with 1 byte | Flow control (rwnd updates) |
| **Keepalive** | Idle > threshold | Send probe, wait for ACK | Application heartbeats, NAT timeouts |
| **TIME_WAIT** | Active close complete | Wait 2×MSL | Port reuse, SO_REUSEADDR |

---

## 🧪 Hands-On: Timer Analysis

```bash
# 1. Monitor RTO in real-time
ss -ti | grep -E "rto|rtt|cwnd"

# 2. View timer details for a connection
ss -ti -o state established '( dport = :22 or sport = :22 )'

# 3. Wireshark filters for timer behavior
tcp.analysis.retransmission          # RTO expiration
tcp.analysis.keep_alive              # Keepalive probes
tcp.analysis.zero_window             # Zero window
tcp.analysis.zero_window_probe       # Persist probes
tcp.analysis.time_wait               # TIME_WAIT state

# 4. Test keepalive
# Server: nc -l 9999
# Client: nc localhost 9999
# Wait 2h (or reduce tcp_keepalive_time)
# sysctl -w net.ipv4.tcp_keepalive_time=10

# 5. Observe TIME_WAIT
netstat -an | grep TIME_WAIT
# Or: ss -tan state time-wait
```

---

## 📝 Summary

- **RTO**: Adaptive timeout via SRTT + 4×RTTVAR; Karn's algorithm prevents corruption from retransmission ambiguity
- **Persist**: Exponential backoff (5s→60s) probes zero-window receiver to prevent deadlock
- **Keepalive**: Optional (default OFF); detects dead peers, traverses NAT/firewalls; configurable per-socket
- **TIME_WAIT**: 2×MSL (120s) absorbs delayed segments; `tcp_tw_reuse=1` safely reuses for new outgoing connections
- **Tuning**: Datacenter → aggressive RTO, keepalive; Mobile → conservative RTO, disable keepalive; High-latency → increase RTO bounds

---

## 🔍 Check Your Understanding

<details>
<summary>Click to reveal questions</summary>

1. Why does Karn's algorithm ignore RTT samples from retransmitted segments?
2. What happens if the Persist timer didn't exist and the receiver's window update is lost?
3. Why is `tcp_tw_recycle` dangerous with NAT but `tcp_tw_reuse` is safe?
4. Calculate total keepalive detection time with defaults: 7200 + 9×75 = ?
5. How does RTO exponential backoff interact with congestion control's cwnd reduction?
6. Why is the initial RTO 1 second (RFC 6298) instead of 3 seconds (legacy)?

</details>

---

## 📚 Further Reading

- [RFC 6298](https://tools.ietf.org/html/rfc6298) — Computing TCP's Retransmission Timer
- [RFC 1122](https://tools.ietf.org/html/rfc1122) — Requirements for Internet Hosts (Keepalive)
- [RFC 793](https://tools.ietf.org/html/rfc793) — TCP Specification (MSL, TIME_WAIT)
- Linux kernel: `net/ipv4/tcp_timer.c`, `net/ipv4/tcp_output.c`
- Stevens, *TCP/IP Illustrated Vol. 2*, Ch. 21 (Timers)
- Allman & Paxson, "On Estimating End-to-End Network Path Properties" (SIGCOMM 1999)

---

> **Previous**: [07: TCP Congestion Control](07-tcp-congestion-control/README.md) | **Next**: [09: TCP Optimization](09-tcp-optimization/README.md)