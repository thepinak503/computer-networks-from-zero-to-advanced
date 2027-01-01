[Home](../../README.md)
> [Module 07: Transport Layer (TCP/UDP)](../README.md)
> Topic 11: QUIC & HTTP/3 — UDP-Based Transport, TLS 1.3, Streams

[← Previous Topic](../10-tcp-security/README.md)
[Module Index](../README.md)
[Next Topic →](../12-sctp/README.md)

---

# Topic 11: QUIC & HTTP/3 — UDP-Based Transport, TLS 1.3, Streams

> **Module**: [07 - Transport Layer](../README.md) | **Status**: 📋 Planned | **Prerequisites**: [Topic 10: TCP Security](10-tcp-security/README.md)

---

## 📖 Overview

QUIC (RFC 9000) is a modern transport protocol built on UDP, integrating TLS 1.3, multiplexed streams, and connection migration. HTTP/3 (RFC 9114) runs over QUIC, eliminating head-of-line blocking and reducing latency.

---

## 🎯 Learning Objectives

- [ ] Explain QUIC design goals: latency, multiplexing, evolution
- [ ] Detail QUIC packet structure: long/short headers, frames
- [ ] Understand QUIC-TLS 1.3 integration: 0-RTT, 1-RTT handshake
- [ ] Explain stream multiplexing: bidirectional, unidirectional, priorities
- [ ] Describe connection migration: connection IDs, path validation
- [ ] Compare QUIC vs TCP+TLS: head-of-line blocking, middlebox interaction

---

## 🎯 Why QUIC? — The Problem with TCP

### TCP + TLS 1.3 Limitations

```mermaid
graph TD
    subgraph TCP_TLS[TCP + TLS 1.3]
        A[TCP 3WHS: 1 RTT] --> B[TLS 1.3: 1 RTT]
        B --> C[Total: 2 RTT before data]
        C --> D[Head-of-Line Blocking]
        D --> E[Single stream: loss blocks all]
        E --> F[Middlebox Ossification]
        F --> G[Hard to deploy new features]
    end
    
    style TCP_TLS fill:#fce4ec
```

### QUIC Advantages

| Feature | TCP + TLS | QUIC |
|---------|-----------|------|
| **Handshake** | 2 RTT (TCP + TLS) | **1 RTT (0-RTT possible)** |
| **Multiplexing** | None (single stream) | **Native streams** |
| **HOL Blocking** | Yes (TCP segment loss) | **No (per-stream loss)** |
| **Connection Migration** | No (4-tuple bound) | **Yes (Connection ID)** |
| **Encryption** | Payload only | **All headers + payload** |
| **Deployment** | Kernel (slow) | **User-space (fast iteration)** |

---

## 📦 QUIC Packet Structure

### Packet Types

```mermaid
graph TD
    subgraph Long[Long Header Packets]
        Initial[Initial\nFirst flight, crypto]
        Retry[Retry\nServer redirects]
        Handshake[Handshake\nAuth, params]
        ZeroRTT[0-RTT\nEarly data]
    end
    
    subgraph Short[Short Header Packets]
        OneRTT[1-RTT\nProtected data]
    end
    
    style Long fill:#e3f2fd
    style Short fill:#e8f5e9
```

### Long Header (Initial)

```
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|1| Unused | Type |P|K|P| DCID Len | DCID... | SCID Len | SCID... |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
| Token Length | Token... | Length | Packet Number | Payload... |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
| Packet Number (8-32 bits) | Protected Payload | Auth Tag... |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

### Short Header (1-RTT)

```
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|0|K|P| Spin | DCID... | Packet Number | Payload... | Auth Tag |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

### Frame Types (Inside Payload)

| Frame | Type | Purpose |
|-------|------|---------|
| **PADDING** | 0x00 | Padding |
| **PING** | 0x01 | Liveness |
| **ACK** | 0x02-0x03 | Acknowledgment |
| **RESET_STREAM** | 0x04 | Abort stream |
| **STOP_SENDING** | 0x05 | Request stream stop |
| **CRYPTO** | 0x06 | TLS handshake data |
| **NEW_TOKEN** | 0x07 | Address validation token |
| **STREAM** | 0x08-0x0F | Stream data |
| **MAX_DATA** | 0x10 | Flow control |
| **MAX_STREAM_DATA** | 0x11 | Per-stream flow control |
| **MAX_STREAMS** | 0x12-0x13 | Stream limits |
| **DATA_BLOCKED** | 0x14 | Flow control blocked |
| **STREAM_DATA_BLOCKED** | 0x15 | Per-stream blocked |
| **NEW_CONNECTION_ID** | 0x18 | Migration support |
| **RETIRE_CONNECTION_ID** | 0x19 | Migration support |
| **PATH_CHALLENGE** | 0x1A | Path validation |
| **PATH_RESPONSE** | 0x1B | Path validation response |
| **CONNECTION_CLOSE** | 0x1C-0x1D | Close connection |
| **HANDSHAKE_DONE** | 0x1E | Handshake complete |

---

## 🔐 QUIC + TLS 1.3 Integration

### Handshake Flow

```mermaid
sequenceDiagram
    participant Client
    participant Server
    
    Note over Client,Server: 1-RTT Handshake
    Client->>Server: Initial[CRYPTO: ClientHello]
    Server->>Client: Initial[CRYPTO: ServerHello, Cert, Finished]
    Server->>Client: Handshake[CRYPTO: Finished]
    Client->>Server: Handshake[CRYPTO: Finished]
    Client->>Server: 1-RTT[STREAM: HTTP request]
    
    Note over Client,Server: 0-RTT (Resumption)
    Client->>Server: Initial[CRYPTO: ClientHello + 0-RTT data]
    Server->>Client: Initial[CRYPTO: ServerHello]
    Server->>Client: 1-RTT[STREAM: Response to 0-RTT data]
```

### Key Derivation

```
Initial Keys:  Derived from DCID (no secret)
Handshake Keys: Derived from Initial secrets
0-RTT Keys:    Derived from PSK (resumption)
1-RTT Keys:    Derived from Handshake secrets
```

### 0-RTT Trade-offs

| Benefit | Risk |
|---------|------|
| **Zero RTT data** | **Replay attacks** (idempotent only!) |
| Lower latency | No forward secrecy for 0-RTT data |
| Better UX | Anti-replay: single-use tokens, timestamps |

---

## 🌊 Stream Multiplexing

### Stream Types

```mermaid
graph TD
    subgraph Bidi[Bidirectional Streams]
        B1[Client-initiated: 0, 4, 8...]
        B2[Server-initiated: 1, 5, 9...]
    end
    
    subgraph Uni[Unidirectional Streams]
        U1[Client: 2, 6, 10...]
        U2[Server: 3, 7, 11...]
    end
    
    subgraph Special[Special Streams]
        S1[0: Client control]
        S2[1: Server control]
        S3[2: QPACK encoder]
        S4[3: QPACK decoder]
    end
    
    style Bidi fill:#e3f2fd
    style Uni fill:#e8f5e9
    style Special fill:#fff3e0
```

### Stream State Machine

```mermaid
stateDiagram-v2
    [*] --> Ready: Send STREAM
    Ready --> Send: STREAM frame
    Send --> DataSent: STREAM with FIN
    DataSent --> [*]: Peer ACK
    
    Ready --> Recv: Peer STREAM
    Recv --> DataRecvd: STREAM with FIN
    DataRecvd --> [*]: Send ACK
    
    Send --> ResetSent: RESET_STREAM
    Recv --> ResetRecvd: RESET_STREAM
    ResetSent --> [*]
    ResetRecvd --> [*]
```

### Flow Control

```
Connection-level: MAX_DATA (total bytes)
Stream-level:     MAX_STREAM_DATA (per stream)
Stream count:     MAX_STREAMS (bidi/uni limits)
```

### HTTP/3 Stream Mapping

| HTTP/3 | QUIC Stream |
|--------|-------------|
| **Control** | Stream 0 (client), 1 (server) |
| **QPACK Encoder** | Stream 2 (client), 3 (server) |
| **Request/Response** | Bidirectional streams (4, 8, 12...) |
| **Server Push** | Unidirectional server streams (3, 7, 11...) |

---

## 🔄 Connection Migration

### Connection ID (CID)

```
Purpose: Identify connection independent of 4-tuple
Length: 0-20 bytes (negotiated)
Rotation: NEW_CONNECTION_ID frame
Retirement: RETIRE_CONNECTION_ID frame
```

### Migration Flow

```mermaid
sequenceDiagram
    participant Client
    participant Server
    participant NewPath
    
    Client->>Server: 1-RTT[PATH_CHALLENGE, data] via Old Path
    Server->>Client: 1-RTT[PATH_RESPONSE] via Old Path
    
    Note over Client: Network change (WiFi→Cellular)
    
    Client->>Server: 1-RTT[PATH_CHALLENGE] via New Path
    Server->>Client: 1-RTT[PATH_RESPONSE] via New Path
    
    Note over Client,Server: Path validated, migrate traffic
```

### NAT Rebinding vs Migration

| Scenario | Mechanism |
|----------|-----------|
| **NAT Rebinding** | Same CID, new 4-tuple; path validation |
| **Intentional Migration** | New CID (NEW_CONNECTION_ID); explicit |
| **Server Migration** | Server issues NEW_CONNECTION_ID with zero-length Retire Prior To |

---

## 🚫 Middlebox Interaction

### Ossification Problem

```
Middleboxes (firewalls, NATs, proxies) assume:
- TCP on port 80/443
- Known header structures
- Specific behavior patterns

QUIC breaks assumptions:
- UDP on 443
- Encrypted headers
- Variable packet format
```

### QUIC Defense Strategies

| Strategy | Mechanism |
|----------|-----------|
| **UDP 443** | Same port as HTTPS, hard to block |
| **Version Negotiation** | Client sends multiple versions |
| **Retry Packet** | Server validates client IP (anti-amplification) |
| **Spin Bit** | Explicit RTT signal for middleboxes (optional) |
| **Greasing** | Random reserved bits to prevent ossification |

### Spin Bit (Latency Signal)

```
Short header bit 6 (K bit) = Spin Bit
- Server reflects client's spin bit
- Client flips spin bit per RTT
- Middlebox observes: 0→1→0 transitions = RTT
- **Privacy**: Optional, can be disabled
```

---

## 📊 QUIC Congestion Control

### Pluggable Architecture

```
QUIC separates:
- Transport (streams, frames, crypto)
- Congestion Control (pluggable: CUBIC, BBR, etc.)
- Loss Detection (RFC 9002)

Default: NewReno (RFC 9002)
Recommended: BBR, CUBIC
```

### Loss Detection Differences from TCP

| Aspect | TCP | QUIC |
|--------|-----|------|
| **ACK frequency** | Delayed ACK (2 segments) | Immediate ACK (every packet) |
| **RTO** | Per-connection | Per-packet-space (Initial, Handshake, 1-RTT) |
| **Tail Loss Probe** | TLP | Built into loss detection |
| **Reordering** | Limited | Explicit reordering threshold |

---

## 🌐 HTTP/3 (RFC 9114)

### HTTP/3 vs HTTP/2

| Feature | HTTP/2 | HTTP/3 |
|---------|--------|--------|
| **Transport** | TCP | QUIC |
| **Multiplexing** | Streams over TCP | Native QUIC streams |
| **HOL Blocking** | Yes (TCP loss) | No (per-stream) |
| **Header Compression** | HPACK | **QPACK** (stream-based) |
| **Server Push** | Yes | Yes (different mechanism) |
| **Priorities** | Dependency tree | Extensible priorities |

### QPACK — Header Compression for QUIC

```mermaid
graph LR
    subgraph Encoder[QPACK Encoder Stream]
        E1[Insert Header]
        E2[Dynamic Table Update]
    end
    
    subgraph Decoder[QPACK Decoder Stream]
        D1[Header ACK]
        D2[Stream Cancellation]
    end
    
    E1 -->|Header Block| R[Request Stream]
    R -->|References| D1
    E2 -->|Updates| D1
```

**Key Difference from HPACK**: QPACK uses unidirectional streams for table synchronization, avoiding HOL blocking on header compression.

### HTTP/3 Frame Types

| Frame | Type | Purpose |
|-------|------|---------|
| **DATA** | 0x00 | Body data |
| **HEADERS** | 0x01 | Headers (compressed) |
| **CANCEL_PUSH** | 0x03 | Cancel server push |
| **SETTINGS** | 0x04 | Connection settings |
| **PUSH_PROMISE** | 0x05 | Server push promise |
| **GOAWAY** | 0x07 | Graceful shutdown |
| **MAX_PUSH_ID** | 0x0D | Push ID limit |

---

## 🧪 Hands-On: QUIC Analysis

```bash
# 1. Capture QUIC with tcpdump
tcpdump -i eth0 -w quic.pcap udp port 443

# 2. Wireshark filters
quic                    # All QUIC
quic.long.packet_type   # Initial, Handshake, 0-RTT, Retry
quic.short.packet_number
quic.frame_type         # STREAM, ACK, CRYPTO, etc.
quic.stream_id
http3                   # HTTP/3 frames

# 3. Test with curl (HTTP/3)
curl --http3 https://cloudflare-quic.com/
curl --http3 -v https://example.com  # Verbose handshake

# 4. Test with nghttp3 (client)
nghttp3 https://example.com

# 5. Server: nginx with QUIC
# nginx 1.25+ has experimental QUIC support
# Or: quiche, msquic, lsquic, quic-go

# 6. Analyze 0-RTT
# Wireshark: quic.long.packet_type == 0 && quic.frame_type == 0x08 (STREAM in 0-RTT)
```

### Key Metrics to Observe

| Metric | Wireshark Field | Good Value |
|--------|-----------------|------------|
| **Handshake RTT** | `quic.handshake.rtt` | 1 RTT |
| **0-RTT Success** | `quic.long.packet_type == 0 && frame_type==STREAM` | Present for resumption |
| **Stream Count** | `quic.stream_id` | Multiple concurrent |
| **Migration** | `quic.frame_type == PATH_CHALLENGE` | On network change |
| **Retransmission** | `quic.ack` with gaps | Low rate |

---

## 📝 Summary

- **QUIC = UDP + TLS 1.3 + Multiplexing + Migration** — solves TCP ossification
- **1-RTT handshake** (0-RTT for resumption) vs TCP+TLS 2-RTT
- **Stream multiplexing**: No HOL blocking; bidirectional + unidirectional streams
- **Connection IDs**: Enable migration across network changes (WiFi↔Cellular)
- **Encrypted headers**: Prevent middlebox interference; spin bit for optional RTT visibility
- **HTTP/3**: Runs over QUIC; uses QPACK for header compression
- **Congestion control**: Pluggable (NewReno default, BBR/CUBIC recommended)

---

## 🔍 Check Your Understanding

<details>
<summary>Click to reveal questions</summary>

1. How does QUIC achieve 1-RTT handshake when TCP+TLS needs 2 RTT?
2. Why does QUIC use streams instead of a single byte stream like TCP?
3. What prevents a middlebox from blocking QUIC on UDP 443?
4. How does connection migration work without breaking NAT bindings?
5. What is the replay risk with 0-RTT, and how is it mitigated?
6. How does QPACK avoid the HOL blocking that HPACK has over HTTP/2?

</details>

---

## 📚 Further Reading

- [RFC 9000](https://tools.ietf.org/html/rfc9000) — QUIC Transport
- [RFC 9001](https://tools.ietf.org/html/rfc9001) — QUIC-TLS Mapping
- [RFC 9002](https://tools.ietf.org/html/rfc9002) — QUIC Loss Detection & Congestion Control
- [RFC 9114](https://tools.ietf.org/html/rfc9114) — HTTP/3
- [RFC 9204](https://tools.ietf.org/html/rfc9204) — QPACK
- IETF QUIC WG: https://quicwg.org/
- QUIC implementations: quiche (Cloudflare), msquic (Microsoft), lsquic (LiteSpeed), quic-go

---

> **Previous**: [10: TCP Security](10-tcp-security/README.md) | **Next**: [12: SCTP](12-sctp/README.md)

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Application Layer (Module 08)](../08-application-layer/README.md) | Http3 | HTTP/3 |
| [Wireless & Mobile (Module 10)](../10-wireless-and-mobile-networks/README.md) | Mobile | Connection migration |
| [Network Layer (Module 05)](../05-network-layer/README.md) | Udp | UDP-based transport |


<div align="center">
**[⬆ Back to Top](#topic-11-quic-http3-udp-based-transport-tls-13-streams)** | **[📖 Module Index](../README.md)** | **[← Previous](../10-tcp-security/README.md)** | **[Next →](../12-sctp/README.md)**
</div>
