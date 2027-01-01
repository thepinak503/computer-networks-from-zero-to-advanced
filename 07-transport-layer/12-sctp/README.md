[Home](../../README.md)
> [Module 07: Transport Layer (TCP/UDP)](../README.md)
> Topic 12: SCTP — Stream Control Transmission Protocol

[← Previous Topic](../11-quic-http3/README.md)
[Module Index](../README.md)
[Next Topic →](../13-dccp/README.md)

---

# Topic 12: SCTP — Stream Control Transmission Protocol

> **Module**: [07 - Transport Layer](../README.md) | **Status**: 📋 Planned | **Prerequisites**: [Topic 11: QUIC/HTTP3](11-quic-http3/README.md)

---

## 📖 Overview

SCTP (RFC 4960) is a reliable, message-oriented transport protocol with multi-homing, multi-streaming, and built-in security features. Originally designed for PSTN signaling (SIGTRAN), it's used in telecommunications, WebRTC data channels, and high-availability systems.

---

## 🎯 Learning Objectives

- [ ] Explain SCTP design goals: signaling transport, reliability, multi-homing
- [ ] Detail SCTP packet structure: chunks, verification tag
- [ ] Understand 4-way handshake with cookie (anti-spoofing)
- [ ] Explain multi-streaming: ordered/unordered, stream sequence numbers
- [ ] Describe multi-homing: primary/alternate paths, failover
- [ ] Compare SCTP vs TCP vs UDP vs QUIC

---

## 🎯 SCTP Design Goals

```
Original: Transport PSTN signaling (SS7) over IP (SIGTRAN)
Requirements:
  ✅ Reliable, sequenced delivery
  ✅ Message-oriented (not byte-stream)
  ✅ Multi-homing (redundant paths)
  ✅ Multi-streaming (no HOL blocking)
  ✅ Congestion control
  ✅ Security (verification tag, cookie)
  ✅ Minimal overhead for small messages
```

---

## 📦 SCTP Packet Structure

### Common Header

```
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
| Source Port | Destination Port | Verification Tag (32-bit)    |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
| Checksum (CRC32c) | Chunk #1 | Chunk #2 | ... | Chunk #N |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

**Key Differences from TCP**:
- **Verification Tag**: 32-bit random value (replaces sequence numbers for association ID)
- **CRC32c**: Stronger checksum (Castagnoli polynomial)
- **Chunk-based**: Multiple chunks per packet (like QUIC frames)

### Chunk Format

```
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
| Chunk Type | Chunk Flags | Chunk Length | Chunk Value...    |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

### Chunk Types

| Chunk | Type | Purpose |
|-------|------|---------|
| **DATA** | 0 | User data |
| **INIT** | 1 | Initiation |
| **INIT_ACK** | 2 | Initiation ACK |
| **SACK** | 3 | Selective ACK |
| **HEARTBEAT** | 4 | Path monitoring |
| **HEARTBEAT_ACK** | 5 | Heartbeat response |
| **ABORT** | 6 | Abrupt close |
| **SHUTDOWN** | 7 | Graceful close |
| **SHUTDOWN_ACK** | 8 | Shutdown ACK |
| **ERROR** | 9 | Error notification |
| **COOKIE_ECHO** | 10 | Cookie echo |
| **COOKIE_ACK** | 11 | Cookie ACK |
| **ECN_ECNE** | 12 | ECN Echo |
| **ECN_CWR** | 13 | ECN CWR |
| **SHUTDOWN_COMPLETE** | 14 | Shutdown complete |
| **FORWARD_TSN** | 192 | Forward TSN (PR-SCTP) |

---

## 🤝 Association Establishment — 4-Way Handshake

### Handshake Flow

```mermaid
sequenceDiagram
    participant A
    participant B
    
    A->>B: INIT (Init Tag=A_Tag, COOKIE params)
    B->>A: INIT_ACK (Init Tag=B_Tag, State Cookie)
    Note over B: Cookie = MAC(secret, A's params, B's params, expiry)
    A->>B: COOKIE_ECHO (Cookie)
    B->>A: COOKIE_ACK
    Note over A,B: Association ESTABLISHED
```

### Cookie Mechanism (Anti-Spoofing)

```
Server (B) creates State Cookie:
  Cookie = HMAC-SHA1(secret_key,
    A_IP, A_port, A_Tag,
    B_IP, B_port, B_Tag,
    timestamp, lifespan)

Contains: All association parameters
Expires:  Typical 60 seconds

Client (A) echoes cookie → Server validates → No state stored at B until COOKIE_ECHO
```

### Comparison with TCP

| Aspect | TCP (3WHS) | SCTP (4WHS) |
|--------|------------|-------------|
| **Round trips** | 1.5 RTT | 2 RTT |
| **State at server** | After SYN (SYN_RECV) | After COOKIE_ECHO (ESTABLISHED) |
| **Spoofing resistance** | SYN cookies (optional) | **Mandatory cookie** |
| **Parameters** | Fixed in SYN | Negotiated in INIT/INIT_ACK |

---

## 🌊 Multi-Streaming

### Stream Concept

```
Association = 1 SCTP connection
Stream = Logical channel within association
Default streams: 10 inbound, 10 outbound (negotiable up to 65535)
```

### Stream Identification

```
Stream ID (16-bit): 0 to N-1
Stream Sequence Number (SSN): Per-stream, 16-bit (wraps)
Payload Protocol ID (PPID): Application identifier (32-bit)
```

### No Head-of-Line Blocking

```mermaid
graph LR
    subgraph TCP[TCP: Single Stream]
        T1[Seg 1] --> T2[Seg 2 LOST] --> T3[Seg 3 BLOCKED]
        T3 --> T4[Seg 4 BLOCKED]
    end
    
    subgraph SCTP[SCTP: Multi-Stream]
        S1[Stream 0: Msg 1] --> S2[Stream 0: Msg 2 LOST]
        S3[Stream 1: Msg 1] --> S4[Stream 1: Msg 2 DELIVERED]
        S5[Stream 2: Msg 1] --> S6[Stream 2: Msg 2 DELIVERED]
    end
    
    style TCP fill:#fce4ec
    style SCTP fill:#e8f5e9
```

### Ordered vs Unordered Delivery

| Mode | Flag | Use Case |
|------|------|----------|
| **Ordered** | U=0 | Default; SSN ensures order per stream |
| **Unordered** | U=1 | Deliver immediately; no SSN needed |

---

## 🏝️ Multi-Homing

### Concept

```
Endpoint = Multiple IP addresses (interfaces)
Primary Path: Preferred address pair
Alternate Paths: Backup addresses
Failover: Automatic on path failure
```

### Path Management

```mermaid
graph TD
    A[Association] --> P1[Primary: 192.0.2.1 ↔ 198.51.100.1]
    A --> P2[Alternate: 203.0.113.1 ↔ 198.51.100.1]
    A --> P3[Alternate: 192.0.2.1 ↔ 203.0.113.2]
    
    P1 -->|HEARTBEAT| H1[Path Monitoring]
    P2 -->|HEARTBEAT| H2[Path Monitoring]
    P3 -->|HEARTBEAT| H3[Path Monitoring]
    
    H1 -->|Failure| F[Failover to Alternate]
    F -->|Retransmit| P2
```

### Heartbeat Mechanism

```
Periodic: Every RTO (configurable, default 30s)
On Idle:  Send HEARTBEAT chunk
Expected: HEARTBEAT_ACK within RTO
Failure:  Increment error counter
Threshold: net.sctp.path_max_retrans (default 5)
Action:   Mark path INACTIVE, failover to ACTIVE path
```

### Address Configuration

```bash
# Linux SCTP multi-homing
# Bind to multiple addresses
sctp_bindx(fd, addrs, addrcnt, SCTP_BINDX_ADD_ADDR)

# Set primary
sctp_set_primary(fd, &addr)

# Get peer addresses
sctp_getpaddrs(fd, 0, &addrs)
```

---

## 🔄 Congestion Control & Reliability

### Congestion Control (RFC 4960)

- **Similar to TCP**: Slow Start, Congestion Avoidance, Fast Retransmit/Recovery
- **Per-path**: Each destination address has own cwnd, ssthresh
- **RTT measurement**: Per-path via HEARTBEAT/HEARTBEAT_ACK

### Partial Reliability (PR-SCTP) — RFC 3758

| Policy | Description |
|--------|-------------|
| **Timed** | Abandon after timeout (realtime) |
| **Count** | Abandon after N retransmissions |
| **Buffer** | Abandon if sender buffer full |
| **None** | Full reliability (default) |

```
FORWARD_TSN chunk: Tells receiver to skip missing TSNs
Used for: Timed/Count policies to advance receiver window
```

---

## 🛡️ Security Features

### Verification Tag

```
Every packet carries 32-bit Verification Tag
Receiver validates tag matches association
Prevents blind injection (attacker needs tag)
Tag exchanged in INIT/INIT_ACK
```

### Cookie Protection

```
INIT_ACK contains State Cookie
Cookie = HMAC(secret, association_params)
Client must echo cookie to prove reachability
Server validates cookie → No state until validated
```

### AUTH Chunks (RFC 4895)

```
Optional: HMAC-SHA1, HMAC-SHA256 per chunk
Protects: Specific chunks (e.g., ASCONF for address changes)
Key management: Pre-shared or via TLS (DTLS over SCTP)
```

---

## 📊 SCTP vs TCP vs UDP vs QUIC

| Feature | TCP | UDP | SCTP | QUIC |
|---------|-----|-----|------|------|
| **Reliability** | ✅ | ❌ | ✅ | ✅ |
| **Ordering** | ✅ | ❌ | Per-stream | Per-stream |
| **Message-oriented** | ❌ | ✅ | ✅ | ✅ (streams) |
| **Multi-streaming** | ❌ | ❌ | ✅ | ✅ |
| **Multi-homing** | ❌ | ❌ | ✅ | ❌ (migration) |
| **Congestion control** | ✅ | ❌ | ✅ | ✅ |
| **HOL Blocking** | Yes | N/A | No | No |
| **Handshake** | 3WHS | None | 4WHS + Cookie | 1-RTT (TLS) |
| **Encryption** | TLS (separate) | DTLS | DTLS / AUTH | Built-in TLS 1.3 |
| **NAT Traversal** | Good | Good | Difficult | Good |
| **Kernel Support** | Universal | Universal | Linux, BSD, Windows* | User-space |

*Windows: Limited support via WSK

---

## 🎮 SCTP in WebRTC

### Data Channels

```javascript
// WebRTC DataChannel uses SCTP over DTLS over UDP
const pc = new RTCPeerConnection();
const dc = pc.createDataChannel("game", {
  ordered: true,        // Ordered delivery (SSN)
  maxRetransmits: 3,    // Partial reliability (count)
  // maxRetransmitTime: 1000  // Or timed
});

dc.onmessage = (e) => console.log(e.data);
dc.send("Hello SCTP!");
```

### SCTP over DTLS over UDP Stack

```
Application
    ↓
SCTP (streams, reliability)
    ↓
DTLS (encryption, auth)
    ↓
UDP (transport)
    ↓
IP
```

---

## 🧪 Hands-On: SCTP Exploration

```bash
# 1. Check kernel support
lsmod | grep sctp
modprobe sctp

# 2. Install tools
apt-get install lksctp-tools

# 3. Test with sctp_test (included in lksctp-tools)
# Server
sctp_test -H 0.0.0.0 -P 5000 -l

# Client
sctp_test -H 127.0.0.1 -P 5000 -s "Hello SCTP"

# 4. Multi-homing test
# Server with two IPs
sctp_test -H 192.0.2.1 -P 5000 -H 203.0.113.1 -l

# Client connects to both
sctp_test -H 192.0.2.1 -P 5000 -H 203.0.113.1 -s "Test"

# 5. Wireshark filters
sctp
sctp.chunk.type == 0          # DATA
sctp.chunk.type == 3          # SACK
sctp.chunk.type == 4          # HEARTBEAT
sctp.verification_tag
```

### Key Metrics

| Metric | Meaning |
|--------|---------|
| **Association State** | COOKIE_WAIT, COOKIE_ECHOED, ESTABLISHED, SHUTDOWN_PENDING |
| **Path State** | ACTIVE, INACTIVE, UNCONFIRMED |
| **Stream Count** | Inbound/Outbound streams negotiated |
| **Retransmissions** | Per-path, per-stream |

---

## 📝 Summary

- **SCTP**: Message-oriented, reliable transport with multi-streaming & multi-homing
- **4-way handshake**: INIT, INIT_ACK (cookie), COOKIE_ECHO, COOKIE_ACK — anti-spoofing
- **Multi-streaming**: Independent streams, no HOL blocking; ordered/unordered per stream
- **Multi-homing**: Multiple IPs per endpoint; heartbeat monitoring; automatic failover
- **Use cases**: Telecom signaling (SIGTRAN), WebRTC data channels, HA clusters
- **NAT challenge**: Multi-homing requires NAT to preserve all addresses; less deployable than QUIC on open Internet

---

## 🔍 Check Your Understanding

<details>
<summary>Click to reveal questions</summary>

1. Why does SCTP use a 4-way handshake with cookies instead of TCP's 3-way?
2. How does multi-streaming eliminate head-of-line blocking?
3. What is the difference between SCTP's multi-homing and QUIC's connection migration?
4. How does the heartbeat mechanism detect path failure?
5. What is PR-SCTP, and when would you use timed vs count policy?
6. Why is SCTP less common on the public Internet compared to QUIC?

</details>

---

## 📚 Further Reading

- [RFC 4960](https://tools.ietf.org/html/rfc4960) — SCTP Specification
- [RFC 3758](https://tools.ietf.org/html/rfc3758) — Partial Reliability (PR-SCTP)
- [RFC 4895](https://tools.ietf.org/html/rfc4895) — SCTP AUTH
- [RFC 6083](https://tools.ietf.org/html/rfc6083) — SCTP for SIGTRAN
- [RFC 8831](https://tools.ietf.org/html/rfc8831) — WebRTC Data Channels (SCTP over DTLS)
- Stewart & Xie, *Stream Control Transmission Protocol (SCTP): A Reference Guide*
- Linux kernel: `net/sctp/`

---

> **Previous**: [11: QUIC/HTTP3](11-quic-http3/README.md) | **Next**: [13: DCCP](13-dccp/README.md)

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Application Layer (Module 08)](../08-application-layer/README.md) | Streaming | Multi-streaming |
| [Wireless & Mobile (Module 10)](../10-wireless-and-mobile-networks/README.md) | Mobile | Multi-homing |


<div align="center">
**[⬆ Back to Top](#topic-12-sctp-stream-control-transmission-protocol)** | **[📖 Module Index](../README.md)** | **[← Previous](../11-quic-http3/README.md)** | **[Next →](../13-dccp/README.md)**
</div>
