# Topic 13: DCCP — Datagram Congestion Control Protocol

> **Module**: [07 - Transport Layer](../README.md) | **Status**: 📋 Planned | **Prerequisites**: [Topic 12: SCTP](12-sctp/README.md)

---

## 📖 Overview

DCCP (RFC 4340) provides congestion-controlled, unreliable datagram transport. It's designed for applications that need timeliness over reliability — streaming media, VoIP, online gaming — where TCP's retransmissions cause unacceptable latency.

---

## 🎯 Learning Objectives

- [ ] Explain DCCP's niche: congestion control without reliability
- [ ] Detail DCCP packet structure: generic header, CCID-specific options
- [ ] Understand CCID (Congestion Control ID): CCID-2 (TCP-like), CCID-3 (TFRC)
- [ ] Explain handshake: 3-way with feature negotiation
- [ ] Describe use cases: streaming, gaming, real-time
- [ ] Compare DCCP vs UDP vs TCP vs QUIC

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [12: SCTP](12-sctp/README.md) | [Module 07](../README.md) | [14: Transport Layer Multiplexing](14-transport-layer-multiplexing/README.md) |

**Breadcrumb**: [Home](../../README.md) > [Module 07](../README.md) > DCCP

---

## 🔗 Related Topics

| Topic | Module | Relationship |
|-------|--------|--------------|
| [TCP Congestion Control](07-tcp-congestion-control/README.md) | 07 | CCID-2 mimics TCP |
| [QUIC](11-quic-http3/README.md) | 07 | QUIC also has unreliable extension |
| [RTP/RTCP](../08-application-layer/README.md) | 08 | DCCP as RTP transport |
| [WebRTC](../08-application-layer/README.md) | 08 | Alternative to SCTP data channels |

---

## 🎯 Why DCCP? — The Gap Between TCP and UDP

```
TCP: Reliable, ordered, congestion-controlled → Retransmissions add latency
UDP: Unreliable, no congestion control → Can cause congestion collapse

DCCP: Unreliable + Congestion Control = Best of both for real-time
```

### Target Applications

| Application | Why DCCP |
|-------------|----------|
| **Streaming Media** | Loss acceptable, need rate adaptation |
| **VoIP** | Late packets useless, need congestion signal |
| **Online Gaming** | State updates superseded, need low latency |
| **IoT Telemetry** | Latest reading matters, congestion control needed |

---

## 📦 DCCP Packet Structure

### Generic Header

```
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
| Source Port | Dest Port | Data Offset | CCVal | CsCov | Checksum |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
| X | Sequence Number (48-bit) | ...                           |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
| Options (variable) | Application Data...                    |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

**Key Fields**:
- **Data Offset**: Header length in 32-bit words (like TCP)
- **CCVal**: Congestion Control Value (CCID-specific)
- **CsCov**: Checksum Coverage (partial checksum for media)
- **X**: Extended sequence number (48-bit vs 24-bit)
- **Sequence Number**: Per-packet (not per-byte like TCP)

### Packet Types

| Type | Value | Purpose |
|------|-------|---------|
| **DCCP-Request** | 0 | Client initiates (like SYN) |
| **DCCP-Response** | 1 | Server responds (like SYN-ACK) |
| **DCCP-Data** | 2 | Data packet |
| **DCCP-Ack** | 3 | Acknowledgment |
| **DCCP-DataAck** | 4 | Data + Ack combined |
| **DCCP-CloseReq** | 5 | Close request |
| **DCCP-Close** | 6 | Close |
| **DCCP-Reset** | 7 | Abort |
| **DCCP-Sync** | 8 | Synchronize (recovery) |
| **DCCP-SyncAck** | 9 | Sync acknowledgment |

---

## 🤝 Handshake & Feature Negotiation

### 3-Way Handshake

```mermaid
sequenceDiagram
    participant Client
    participant Server
    
    Client->>Server: DCCP-Request (Service Code, Features)
    Note right of Client: Feature: CCID=2,3 pref\nSeq Window=100\nInit Cookie
    Server->>Client: DCCP-Response (Features, Cookie)
    Note right of Server: Confirms CCID, sends cookie
    Client->>Server: DCCP-Ack (Cookie Echo)
    Note over Client,Server: Open
```

### Feature Negotiation (RFC 5595)

```
Negotiable Features:
  - CCID (Congestion Control ID): 2, 3, 4...
  - Sequence Window (acknowledgment window)
  - ECN (Explicit Congestion Notification)
  - Data Checksum (partial/full)
  - Minimum Checksum Coverage
  - Init Cookie (anti-spoofing)
```

### Service Codes

```
Well-known Service Codes (RFC 4340):
  0: No service code
  2: HTTP over DCCP
  33: DNS over DCCP
  34: TFTP over DCCP
  35: NTP over DCCP
  36: Syslog over DCCP
  1000-49151: Assigned by IANA
```

---

## 🎛️ Congestion Control IDs (CCIDs)

### CCID-2: TCP-like (RFC 4341)

```mermaid
graph TD
    A[CCID-2] --> B[Slow Start]
    B --> C[Congestion Avoidance]
    C --> D[Fast Retransmit/Recovery]
    D --> C
    
    B -->|Loss| E[cwnd = 1]
    D -->|Loss| F[cwnd = cwnd/2]
```

**Characteristics**:
- **Additive Increase**: cwnd += MSS/cwnd per RTT
- **Multiplicative Decrease**: cwnd = cwnd/2 on loss
- **RTO-based**: Retransmission timeout (but no retransmission!)
- **Use case**: Applications tolerating rate oscillation

### CCID-3: TFRC (TCP-Friendly Rate Control) — RFC 5348

```mermaid
graph LR
    A[TFRC Equation] --> B[X = s / (R * sqrt(2p/3) + t_RTO * 3*sqrt(3p/8) * p*(1+32p^2))]
    
    subgraph Variables
        X[Send Rate X]
        s[Packet Size]
        R[RTT]
        p[Loss Event Rate]
        t_RTO[RTO]
    end
```

**Characteristics**:
- **Equation-based**: Smooth rate, not window-based
- **TCP-friendly**: Long-term throughput ≈ TCP under same conditions
- **No slow start**: Starts at 1 packet/RTT, ramps up
- **Use case**: Streaming media (smooth rate preferred)

### CCID Comparison

| Aspect | CCID-2 (TCP-like) | CCID-3 (TFRC) |
|--------|-------------------|---------------|
| **Rate behavior** | Oscillates (sawtooth) | Smooth |
| **Responsiveness** | Fast (per-RTT) | Slower (equation) |
| **Fairness** | Per-RTT | Long-term |
| **Best for** | Elastic traffic | Streaming media |
| **Implementation** | Simpler | Complex (loss rate estimation) |

---

## 📊 DCCP vs Alternatives

| Feature | TCP | UDP | DCCP | QUIC |
|---------|-----|-----|------|------|
| **Reliability** | ✅ | ❌ | ❌ | ✅ (streams) |
| **Ordering** | ✅ | ❌ | ❌ | Per-stream |
| **Congestion Control** | ✅ | ❌ | ✅ (pluggable) | ✅ |
| **Retransmission** | Yes | No | **No** | Yes |
| **Handshake** | 3WHS | None | 3WHS + features | 1-RTT |
| **NAT Traversal** | Good | Good | Moderate | Good |
| **Kernel Support** | Universal | Universal | Linux, BSD | User-space |
| **Header Overhead** | 20+ bytes | 8 bytes | 12-16 bytes | ~10 bytes |

---

## 🔧 DCCP Socket API (Linux)

```c
// Create DCCP socket
int fd = socket(AF_INET, SOCK_DCCP, IPPROTO_DCCP);

// Set CCID (before connect/bind)
int ccid = 3; // TFRC
setsockopt(fd, IPPROTO_DCCP, DCCP_SOCKOPT_CCID, &ccid, sizeof(ccid));

// Set service code
int service = 0;
setsockopt(fd, IPPROTO_DCCP, DCCP_SOCKOPT_SERVICE, &service, sizeof(service));

// Enable ECN
int ecn = 1;
setsockopt(fd, IPPROTO_DCCP, DCCP_SOCKOPT_ECN, &ecn, sizeof(ecn));

// Get CCID info
struct dccp_ccid_info info;
socklen_t len = sizeof(info);
getsockopt(fd, IPPROTO_DCCP, DCCP_SOCKOPT_CCID_INFO, &info, &len);

// Send/Recv (unreliable!)
sendto(fd, data, len, 0, (struct sockaddr*)&addr, sizeof(addr));
recvfrom(fd, buf, sizeof(buf), 0, NULL, NULL);
```

### Key Differences from TCP API

| TCP | DCCP |
|-----|------|
| `SOCK_STREAM` | `SOCK_DCCP` |
| `send()` blocks until sent | `sendto()` returns immediately |
| Data is byte stream | Data is message (datagram) |
| `recv()` returns bytes | `recvfrom()` returns whole message |
| `listen()`/`accept()` | Same, but with feature negotiation |

---

## 🎮 Use Case: Real-Time Gaming

### Why DCCP for Gaming?

```
Game State Updates:
  - Position, velocity at 60Hz
  - Packet n+1 supersedes packet n
  - Retransmitting n is WASTEFUL
  - But: Need congestion control to not kill network
```

### DCCP Profile for Gaming

```c
// CCID-3 (TFRC) for smooth rate
setsockopt(fd, IPPROTO_DCCP, DCCP_SOCKOPT_CCID, &(int){3}, sizeof(int));

// Small packets, high frequency
// Partial checksum for speed
setsockopt(fd, IPPROTO_DCCP, DCCP_SOCKOPT_CSCOV, &(int){12}, sizeof(int)); // 12 bytes covered

// Sequence window for loss detection
setsockopt(fd, IPPROTO_DCCP, DCCP_SOCKOPT_SEQ_WINDOW, &(int){100}, sizeof(int));
```

---

## 📡 DCCP for RTP Transport

### RTP over DCCP (RFC 5762)

```
Application: RTP (media)
Transport: DCCP (congestion control)
Network: UDP/IP

Benefits:
  - Single port for RTP+RTCP (multiplexed)
  - Congestion control for media rate adaptation
  - NAT traversal via single UDP port
```

```mermaid
graph TD
    RTP[RTP Packets] --> DCCP[DCCP Data Packets]
    RTCP[RTCP Reports] --> DCCP
    DCCP --> UDP[UDP Encapsulation]
    UDP --> IP[IP Network]
```

---

## 🧪 Hands-On: DCCP Exploration

```bash
# 1. Check kernel support
lsmod | grep dccp
modprobe dccp
modprobe dccp_ipv4

# 2. Install tools
apt-get install dccp-tools  # May need to compile

# 3. Test with dccp-test (if available)
# Server
dccp_server -p 5000

# Client
dccp_client -h 127.0.0.1 -p 5000 -c 3  # CCID-3

# 4. Wireshark filters
dccp
dccp.type == 0          # Request
dccp.type == 2          # Data
dccp.type == 3          # Ack
dccp.ccval              # CCID-specific value
dccp.sequence_number

# 5. Netcat-like test (with socat)
socat -u STDIN DCCP-LISTEN:5000,reuseaddr
socat -u DCCP:127.0.0.1:5000 STDOUT
```

### Monitoring CCID Behavior

```bash
# Get CCID info from kernel
cat /proc/net/dccp

# Or via ss
ss -d -i state established '( dport = :5000 or sport = :5000 )'
# Shows: ccid, cwnd, rtt, loss rate
```

---

## 📝 Summary

- **DCCP**: Unreliable datagrams + congestion control = real-time transport
- **CCIDs**: Pluggable congestion control (CCID-2 TCP-like, CCID-3 TFRC)
- **Handshake**: 3-way with feature negotiation (CCID, ECN, checksum coverage)
- **No retransmission**: Lost packets stay lost; application handles recovery
- **Use cases**: Streaming, VoIP, gaming, RTP transport
- **Deployment challenge**: Limited middlebox support, less common than QUIC
- **QUIC alternative**: QUIC DATAGRAM frames (RFC 9221) provide similar unreliable+congestion-controlled service

---

## 🔍 Check Your Understanding

<details>
<summary>Click to reveal questions</summary>

1. Why does DCCP use a 48-bit sequence number instead of 32-bit like TCP?
2. How does CCID-3 (TFRC) achieve smoother rate than CCID-2?
3. What is the purpose of the "Service Code" in DCCP?
4. Why doesn't DCCP retransmit lost packets?
5. How does DCCP's checksum coverage (CsCov) help media applications?
6. What would be needed to run DCCP over the public Internet today?

</details>

---

## 📚 Further Reading

- [RFC 4340](https://tools.ietf.org/html/rfc4340) — DCCP Specification
- [RFC 4341](https://tools.ietf.org/html/rfc4341) — CCID-2 (TCP-like)
- [RFC 5348](https://tools.ietf.org/html/rfc5348) — CCID-3 (TFRC)
- [RFC 5595](https://tools.ietf.org/html/rfc5595) — DCCP Feature Negotiation
- [RFC 5762](https://tools.ietf.org/html/rfc5762) — RTP over DCCP
- [RFC 9221](https://tools.ietf.org/html/rfc9221) — QUIC DATAGRAM frames
- Kohler et al., "The Datagram Congestion Control Protocol" (2006)
- Linux kernel: `net/dccp/`

---

> **Previous**: [12: SCTP](12-sctp/README.md) | **Next**: [14: Transport Layer Multiplexing](14-transport-layer-multiplexing/README.md)