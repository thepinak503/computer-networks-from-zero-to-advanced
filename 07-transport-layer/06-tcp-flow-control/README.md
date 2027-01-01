[Home](../../README.md)
> [Module 07: Transport Layer (TCP/UDP)](../README.md)
> Topic 06: TCP Flow Control — Sliding Window, Window Scaling & Zero Window

[← Previous Topic](../05-tcp-reliability/README.md)
[Module Index](../README.md)
[Next Topic →](../07-tcp-congestion-control/README.md)

---

# Topic 06: TCP Flow Control — Sliding Window, Window Scaling & Zero Window

> **Module**: [07 - Transport Layer](../README.md) | **Status**: 📋 Planned | **Prerequisites**: [Topic 04: TCP Segment Structure](04-tcp-segment-structure/README.md), [Topic 05: TCP Reliability](05-tcp-reliability/README.md)

---

## 📖 Overview

TCP **flow control** prevents the sender from overwhelming the receiver's buffer. It uses a **sliding window** mechanism where the receiver advertises its available buffer space (`rwnd`) in the Window field of every segment. This topic covers the sliding window algorithm, window scaling for high-bandwidth paths, zero-window handling, and the persist timer.

---

## 🎯 Learning Objectives

- [ ] Explain the sliding window mechanism and window advancement
- [ ] Calculate effective window: `min(cwnd, rwnd)`
- [ ] Describe Window Scale option and shift count calculation
- [ ] Analyze zero-window condition and persist timer behavior
- [ ] Understand `SO_RCVBUF` auto-tuning and buffer sizing
- [ ] Explain the relationship between flow control and congestion control

---

## 📚 Key Concepts

### Sliding Window Principle

```
Sender's View:
┌─────────────────────────────────────────────────────────────┐
│                    Sequence Number Space                    │
├─────────────────────────────────────────────────────────────┤
│  Sent & ACKed  │   Sent, Not ACKed   │  Not Sent, Can Send  │
│  (Window Closed)│    (In Flight)      │   (Usable Window)    │
└─────────────────────────────────────────────────────────────┘
       ↑                      ↑                       ↑
    SND.UNA                SND.NXT                 SND.UNA + min(cwnd, rwnd)
```

**Key Variables** (Sender):
| Variable | Meaning |
|----------|---------|
| `SND.UNA` | Oldest unacknowledged sequence (window left edge) |
| `SND.NXT` | Next sequence to send (window right edge) |
| `SND.WND` | Current send window = `min(cwnd, rwnd)` |

**Key Variables** (Receiver):
| Variable | Meaning |
|----------|---------|
| `RCV.NXT` | Next expected sequence (ACK value) |
| `RCV.WND` | Receive window advertised to sender |
| `RCV.BUF` | Total receive buffer size |

### Window Advancement

```mermaid
sequenceDiagram
    participant Sender
    participant Receiver
    
    Note over Sender: Window: [1000, 5000)  rwnd=4000
    Sender->>Receiver: SEQ=1000, LEN=1000
    Sender->>Receiver: SEQ=2000, LEN=1000
    Sender->>Receiver: SEQ=3000, LEN=1000
    Note over Sender: In-flight: 3000 bytes, Usable: 1000
    
    Receiver->>Sender: ACK=2000, WIN=3000
    Note over Sender: Window slides: [2000, 5000)  In-flight: 2000, Usable: 2000
    
    Sender->>Receiver: SEQ=4000, LEN=1000
    Receiver->>Sender: ACK=4000, WIN=4000
    Note over Sender: Window: [4000, 8000)
```

**Receiver Window Calculation**:
```
RCV.WND = RCV.BUF - (RCV.NXT - RCV.USER)   # Bytes not yet read by application
```
- Advertised in **every segment** (including pure ACKs)
- Updated as application reads data

---

## 📏 Window Scaling (RFC 1323 / RFC 7323)

### Problem
- 16-bit Window field → max 65,535 bytes
- **Bandwidth-Delay Product (BDP)** often exceeds this:
  - 10 Gbps × 100 ms RTT = 1.25 GB BDP
  - 1 Gbps × 50 ms RTT = 6.25 MB BDP

### Solution: Window Scale Option
```
Kind=3 | Len=3 | Shift.Count (0-14)
```
- **Sent only in SYN** (both directions independent)
- **True Window** = Window Field × 2<sup>Shift.Count</sup>
- Max shift = 14 → max window = 65,535 × 16,384 = **1,073,725,440 bytes (~1 GB)**

### Shift Count Selection
```
Required Window = BDP = Bandwidth × RTT
Shift.Count = ceil(log2(Required Window / 65535))

Examples:
  1 Gbps, 50ms RTT  → BDP = 6.25 MB  → Shift = 7 (×128 = 8.3 MB)
  10 Gbps, 100ms    → BDP = 125 MB   → Shift = 11 (×2048 = 134 MB)
  100 Gbps, 10ms    → BDP = 125 MB   → Shift = 11
```

### Negotiation
```
Client SYN:     WS=7  (supports up to 8.3 MB)
Server SYN-ACK: WS=6  (supports up to 4.1 MB)
Result: Client uses shift 7, Server uses shift 6 (independent)
```

---

## 🚫 Zero Window & Persist Timer

### Zero Window Condition
```
Receiver buffer full → RCV.WND = 0 → Advertises WIN=0
Sender stops transmitting (except 1-byte probes)
```

**Causes**:
- Application not reading (slow consumer)
- Buffer too small for BDP
- Receive buffer pressure (memory pressure)

### Persist Timer (Zero Window Probe)

**Purpose**: Avoid deadlock if WIN=0 segment lost

```mermaid
stateDiagram-v2
    [*] --> NORMAL
    NORMAL --> ZERO_WINDOW: recv WIN=0
    ZERO_WINDOW --> PROBING: start persist timer
    PROBING --> PROBING: send 1-byte probe
    PROBING --> NORMAL: recv WIN>0
    PROBING --> ZERO_WINDOW: recv WIN=0 (restart timer)
```

**Timer Behavior** (RFC 1122, Linux implementation):
- **Initial**: 1 second (or RTO)
- **Exponential backoff**: ×2 each probe (max 60s or `tcp_probe_interval`)
- **Probe segment**: 1 byte of data (or 0 bytes if `tcp_probe_interval`=0)
- **Probe sequence number**: `SND.UNA` (retransmits oldest unacked) or `SND.NXT-1`

**Linux Tuning**:
```bash
sysctl net.ipv4.tcp_probe_interval=5    # Initial probe interval (seconds)
sysctl net.ipv4.tcp_probe_threshold=8   # Max probes before giving up
```

---

## 📊 Flow Control vs Congestion Control

| Aspect | Flow Control (rwnd) | Congestion Control (cwnd) |
|--------|---------------------|---------------------------|
| **Purpose** | Protect receiver buffer | Protect network |
| **Controlled By** | Receiver | Sender |
| **Signal** | Window field in ACK | Loss, ECN, delay |
| **Window** | `rwnd` | `cwnd` |
| **Effective Window** | `min(cwnd, rwnd)` | `min(cwnd, rwnd)` |
| **Typical Limit** | Buffer size | Network capacity |

### Sender's Actual Window
```
Effective Window = min(cwnd, rwnd)
Usable Window = Effective Window - (SND.NXT - SND.UNA)
```

---

## 🔧 Receive Buffer Auto-Tuning (Linux)

**Dynamic Buffer Sizing** (since Linux 2.6.7):
```
net.ipv4.tcp_rmem = min  default  max
                   4KB    87KB    6MB   (example values)
```

**Algorithm**:
- Start at `default`
- Monitor throughput, RTT, buffer utilization
- Grow toward `max` if BDP > current buffer
- Shrink toward `min` if underutilized

**Application Control**:
```c
// Set explicit buffer (disables auto-tuning for this socket)
setsockopt(sock, SOL_SOCKET, SO_RCVBUF, &size, sizeof(size));

// Query current
getsockopt(sock, SOL_SOCKET, SO_RCVBUF, &size, &len);
```

**Best Practice**: Let kernel auto-tune; set `net.ipv4.tcp_rmem` max for high-BDP paths.

---

## 🧪 Hands-On: Flow Control Analysis

```bash
# View window scaling in handshake
tcpdump -i eth0 -n 'tcp[tcpflags] & tcp-syn != 0' -v

# Watch window updates
tcpdump -i eth0 -n 'tcp[13] & 0x10 != 0' | awk '{print $1, $NF}'

# Wireshark filters
tcp.window_size == 0              # Zero window
tcp.window_size > 65535           # Scaled window
tcp.analysis.zero_window          # Zero window detected
tcp.analysis.window_update        # Window update (pure ACK with new WIN)

# Check buffer sizes
sysctl net.ipv4.tcp_rmem net.ipv4.tcp_wmem
sysctl net.core.rmem_max net.core.wmem_max

# Socket buffer stats
ss -ti | grep -E 'rto|rwnd|rcvbuf'

# Simulate slow receiver
# iperf3 -s -w 64K   # Limit server window
# iperf3 -c server -w 64K
```

---

## 📝 Summary

- **Sliding Window**: Sender tracks `SND.UNA`, `SND.NXT`; receiver advertises `rwnd`
- **Effective Window**: `min(cwnd, rwnd)` — both must allow sending
- **Window Scale**: Shift count (0-14) in SYN; enables windows up to ~1 GB
- **Zero Window**: Receiver buffer full → sender probes with persist timer
- **Persist Timer**: Exponential backoff probes (1s, 2s, 4s...) to detect window reopening
- **Auto-Tuning**: Linux dynamically adjusts `SO_RCVBUF` based on BDP

---

## 🔍 Check Your Understanding

<details>
<summary>Click to reveal questions</summary>

1. Why is the effective window `min(cwnd, rwnd)` and not `cwnd + rwnd`?
2. What happens if the Window Scale option is sent by only one side?
3. How does the persist timer prevent deadlock from a lost WIN=0 segment?
4. Why does the probe use `SND.UNA` (oldest unacked) rather than new data?
5. What is the relationship between `SO_RCVBUF` and the advertised window?
6. How does buffer auto-tuning interact with explicit `setsockopt`?
7. In what scenarios would flow control limit throughput before congestion control?

</details>

---

## 📚 Further Reading

- [RFC 793](https://tools.ietf.org/html/rfc793) — TCP Flow Control
- [RFC 1323](https://tools.ietf.org/html/rfc1323) — Window Scale Option
- [RFC 7323](https://tools.ietf.org/html/rfc7323) — TCP Extensions (obsoletes 1323)
- [RFC 1122](https://tools.ietf.org/html/rfc1122) — Host Requirements (Persist Timer)
- Stevens, "TCP/IP Illustrated Vol. 1", Chapter 20: Flow Control
- Linux kernel: `net/ipv4/tcp_input.c` (persist timer), `tcp_output.c` (window calculation)

---

> **Previous**: [05: TCP Reliability](05-tcp-reliability/README.md) | **Next**: [07: TCP Congestion Control](07-tcp-congestion-control/README.md)

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Data Link Layer (Module 04)](../04-data-link-layer/README.md) | Flow Control | Sliding window |
| [Performance (Module 12)](../12-network-performance/README.md) | Aqm | Buffer sizing |


<div align="center">
**[⬆ Back to Top](#topic-06-tcp-flow-control-sliding-window-window-scaling-zero-window)** | **[📖 Module Index](../README.md)** | **[← Previous](../05-tcp-reliability/README.md)** | **[Next →](../07-tcp-congestion-control/README.md)**
</div>
