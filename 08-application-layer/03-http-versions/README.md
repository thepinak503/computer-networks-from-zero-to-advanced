# HTTP Versions — HTTP/1.1, HTTP/2, HTTP/3

> **Module 08** | **Topic 03** | **Status**: 📋 Planned

---

## Navigation

[Home](../../README.md) > [Module 08](../README.md) > **HTTP Versions**

| Previous | Module Index | Next |
|----------|--------------|------|
| [← DNS](../02-dns/README.md) | [Module 08: Application Layer](../README.md) | [TLS/SSL →](../04-tls-ssl/README.md) |

---

## Related Topics

- [DNS](../02-dns/README.md) — Host resolution for HTTP
- [TLS/SSL](../04-tls-ssl/README.md) — HTTPS = HTTP over TLS
- [Module 07: Transport Layer](../../07-transport-layer/README.md) — TCP, QUIC foundations
- [Module 09: Network Security](../../09-network-security/README.md) — TLS details
- [Module 15: Modern Internet Architecture](../../15-modern-internet-architecture/README.md) — Web Performance, CDNs

---

## Overview

HTTP (HyperText Transfer Protocol) is the foundation of the World Wide Web. This topic covers the evolution from HTTP/1.1 through HTTP/2 to HTTP/3, focusing on how each version addresses performance, latency, and scalability challenges.

---

## Learning Objectives

- [ ] Compare HTTP/1.1, HTTP/2, and HTTP/3 architectures
- [ ] Explain head-of-line blocking and how each version addresses it
- [ ] Understand HTTP/2 framing, multiplexing, prioritization, server push
- [ ] Describe HTTP/3's QUIC transport and 0-RTT
- [ ] Analyze header compression (HPACK vs QPACK)
- [ ] Identify when to use each version and migration considerations

---

## 1. Evolution Timeline

```mermaid
timeline
    title HTTP Evolution
    1991 : HTTP/0.9 -- Single-line request, no headers
    1996 : HTTP/1.0 -- Headers, status codes, keep-alive optional
    1997 : HTTP/1.1 -- Persistent connections, pipelining, chunked, host header
    2015 : HTTP/2 -- Binary framing, multiplexing, HPACK, server push
    2022 : HTTP/3 -- QUIC transport, UDP, 0-RTT, QPACK
```

---

## 2. HTTP/1.1 — The Workhorse

### Key Features

| Feature | Description |
|---------|-------------|
| **Persistent Connections** | `Connection: keep-alive` default, reuse TCP connection |
| **Pipelining** | Send multiple requests without waiting (rarely used, broken by intermediaries) |
| **Chunked Transfer** | `Transfer-Encoding: chunked` for unknown-length responses |
| **Host Header** | Virtual hosting — multiple domains on one IP |
| **Cache Control** | `Cache-Control`, `ETag`, `If-Modified-Since` |
| **Content Negotiation** | `Accept`, `Accept-Language`, `Accept-Encoding` |

### Limitations

```mermaid
graph LR
    subgraph "HTTP/1.1 Head-of-Line Blocking"
        Req1[Request 1] --> Resp1[Response 1]
        Req2[Request 2] -.->|Waits| Resp1
        Req3[Request 3] -.->|Waits| Resp2
    end
    
    subgraph "TCP Head-of-Line Blocking"
        Seg1[Segment 1 lost] --> Retrans[Retransmission]
        Seg2[Segment 2] -.->|Blocked| Retrans
        Seg3[Segment 3] -.->|Blocked| Retrans
    end
```

- **Application-level HOL blocking**: Pipelining doesn't work reliably
- **TCP-level HOL blocking**: Lost packet blocks all subsequent data
- **Connection limits**: Browsers open 6-8 connections per hostname (domain sharding)
- **Header overhead**: Repetitive headers (Cookie, User-Agent) on every request

---

## 3. HTTP/2 — Binary Framing Layer

### Architecture

```mermaid
graph TB
    subgraph "HTTP/2 Connection (Single TCP)"
        Stream1[Stream 1] --> Frame1[HEADERS]
        Stream1 --> Frame2[DATA]
        Stream1 --> Frame3[DATA]
        
        Stream2[Stream 2] --> Frame4[HEADERS]
        Stream2 --> Frame5[DATA]
        
        Stream3[Stream 3] --> Frame6[HEADERS]
        Stream3 --> Frame7[DATA]
        Stream3 --> Frame8[DATA]
        
        Frame1 -.->|Interleaved| Frame4
        Frame2 -.->|Interleaved| Frame5
        Frame3 -.->|Interleaved| Frame6
    end
```

### Key Features

| Feature | Description |
|---------|-------------|
| **Binary Framing** | Frames instead of text lines (smaller, parseable, extensible) |
| **Multiplexing** | Multiple streams over one TCP connection, interleaved frames |
| **Stream Prioritization** | Dependency tree + weights for resource loading order |
| **Header Compression (HPACK)** | Static + dynamic dictionary, Huffman encoding |
| **Server Push** | `PUSH_PROMISE` — server proactively sends resources |
| **Flow Control** | Per-stream and connection-level `WINDOW_UPDATE` frames |

### Frame Types

| Type | Purpose |
|------|---------|
| **DATA** | Payload (body) |
| **HEADERS** | Header block (can be split with CONTINUATION) |
| **PRIORITY** | Stream dependency/weight |
| **RST_STREAM** | Cancel stream |
| **SETTINGS** | Connection parameters |
| **PUSH_PROMISE** | Server push announcement |
| **PING** | RTT measurement, keep-alive |
| **GOAWAY** | Graceful shutdown |
| **WINDOW_UPDATE** | Flow control credit |
| **CONTINUATION** | Continuation of header block |

### HPACK Header Compression

- **Static table**: 61 common headers (`:method: GET`, `:path: /`, etc.)
- **Dynamic table**: Per-connection, built during session
- **Huffman encoding**: For literal header values
- **Result**: ~85% header size reduction typical

---

## 4. HTTP/3 — QUIC Transport

### Why QUIC?

```mermaid
graph TB
    subgraph "HTTP/2 over TCP + TLS"
        H2[HTTP/2] --> TLS[TLS 1.2/1.3]
        TLS --> TCP[TCP]
        TCP --> IP[IP]
    end
    
    subgraph "HTTP/3 over QUIC"
        H3[HTTP/3] --> QUIC[QUIC]
        QUIC --> UDP[UDP]
        UDP --> IP[IP]
    end
    
    style TCP fill:#ffcccc
    style QUIC fill:#ccffcc
```

| Problem | TCP+TLS Solution | QUIC Solution |
|---------|------------------|---------------|
| **TCP HOL blocking** | None (single stream) | Multiple streams, independent loss recovery |
| **TLS handshake latency** | 1-RTT (TLS 1.2), 1-RTT (TLS 1.3) | 0-RTT (resumption), 1-RTT (full) |
| **Connection migration** | Breaks on IP change | Connection ID survives IP/port change |
| **Middlebox ossification** | Hard to deploy new TCP features | Encrypted, extensible, runs over UDP |
| **Head-of-line blocking** | Both TCP and HTTP/2 layers | Only at QUIC stream level |

### QUIC Key Concepts

| Concept | Description |
|---------|-------------|
| **Connection ID** | Opaque identifier, survives network changes |
| **Streams** | Bidirectional (request/response) or unidirectional (push) |
| **Packet Numbers** | Monotonically increasing, never reused (prevents replay) |
| **Frame Types** | STREAM, ACK, CRYPTO, NEW_CONNECTION_ID, PATH_CHALLENGE, etc. |
| **Loss Recovery** | Packet-level ACKs, FACK/RACK-style, no RTO ambiguity |
| **Congestion Control** | NewReno, CUBIC, BBR — pluggable |

### 0-RTT (Zero Round Trip Time)

```mermaid
sequenceDiagram
    participant Client
    participant Server
    
    Note over Client, Server: First Connection (1-RTT)
    Client->>Server: Client Hello (QUIC + TLS)
    Server-->>Client: Server Hello + Certificate
    Client->>Server: Finished + 0-RTT Request
    Server-->>Client: Response
    
    Note over Client, Server: Resumed Connection (0-RTT)
    Client->>Server: Client Hello + 0-RTT Data (encrypted with PSK)
    Server-->>Client: Response (after validating 0-RTT)
```

**Caveat**: 0-RTT data is replayable — only idempotent requests (GET, HEAD) should use it.

### QPACK Header Compression

- **Problem**: HPACK assumes in-order delivery (broken by QUIC stream independence)
- **Solution**: QPACK uses unidirectional encoder/decoder streams + blocked signals
- **Dynamic table**: Updates via encoder stream, acknowledged via decoder stream

---

## 5. Comparison Summary

| Feature | HTTP/1.1 | HTTP/2 | HTTP/3 |
|---------|----------|--------|--------|
| **Transport** | TCP | TCP | QUIC (UDP) |
| **TLS** | Optional (HTTPS) | Required (h2) / Optional (h2c) | Mandatory (integrated) |
| **Multiplexing** | No (pipelining broken) | Yes (streams) | Yes (streams, no HOL) |
| **Header Compression** | None | HPACK | QPACK |
| **Server Push** | No | Yes | Yes |
| **Prioritization** | No | Yes (tree) | Yes (extensible) |
| **Connection Migration** | No | No | Yes (Connection ID) |
| **0-RTT** | No | No | Yes |
| **Typical Latency** | Baseline | -20% to -50% | -30% to -60% |
| **Browser Support** | Universal | Universal (2015+) | Chrome 87+, Firefox 88+, Safari 14+ |

---

## 6. Migration Considerations

### Server-Side

| Consideration | HTTP/2 | HTTP/3 |
|---------------|--------|--------|
| **TLS Certificates** | Standard | Standard (same certs) |
| **ALPN** | `h2`, `http/1.1` | `h3`, `h3-29`, `h3-27` |
| **Load Balancers** | Layer 7 (L7) | Layer 4 (L4) or QUIC-aware L7 |
| **Firewalls** | Standard | Allow UDP 443 |
| **CDN Support** | Universal | Most major CDNs |

### Client-Side (Browsers)

- **Alt-Svc header**: `alt-svc: h3=":443"; ma=86400` — advertises HTTP/3 endpoint
- **Happy Eyeballs v2**: Parallel IPv4/IPv6 + HTTP/2/HTTP/3 connection attempts
- **Fallback**: Automatic fallback to HTTP/2 if QUIC fails

### Application Changes

| Change | Required? |
|--------|-----------|
| **Code changes** | Minimal — same HTTP semantics |
| **Header handling** | Same — pseudo-headers (`:method`, `:path`, etc.) |
| **Server Push** | Optional — `Link: </style.css>; rel=preload; as=style` |
| **Prioritization** | Optional — `Priority` header (HTTP/3) or `Weight` (HTTP/2) |

---

## 7. Performance Optimization Checklist

### HTTP/1.1
- [ ] Enable keep-alive
- [ ] Use domain sharding (6-8 connections per domain)
- [ ] Combine resources (CSS/JS bundles)
- [ ] Sprite images
- [ ] Inline critical CSS
- [ ] Set aggressive caching headers

### HTTP/2
- [ ] **Don't** domain shard (single connection is better)
- [ ] **Don't** bundle aggressively (multiplexing handles parallelism)
- [ ] **Don't** sprite (individual resources cache better)
- [ ] Enable server push for critical resources
- [ ] Configure stream priorities
- [ ] Use `preload` links instead of push (more control)

### HTTP/3
- [ ] Enable QUIC/UDP 443 on load balancers
- [ ] Configure `Alt-Svc` header
- [ ] Test 0-RTT for idempotent APIs
- [ ] Monitor connection migration (mobile users)

---

## 8. Debugging Tools

```bash
# curl with HTTP version control
curl --http1.1 https://example.com
curl --http2 https://example.com
curl --http3 https://example.com

# View ALPN negotiation
curl -v --http2 https://example.com 2>&1 | grep ALPN

# h2load (HTTP/2 benchmark)
h2load -n 1000 -c 100 -m 10 https://example.com

# qlog for QUIC debugging
# Wireshark with QUIC dissection
# Chrome: chrome://net-internals/#http2
# Firefox: about:networking#http2
```

---

## Summary

| Version | Innovation | Best For |
|---------|------------|----------|
| **HTTP/1.1** | Persistent connections, virtual hosting | Legacy systems, simple APIs |
| **HTTP/2** | Binary framing, multiplexing, HPACK, push | Most modern web apps |
| **HTTP/3** | QUIC transport, 0-RTT, no HOL blocking | Mobile, high-latency, lossy networks |

**Recommendation**: Deploy HTTP/2 universally; add HTTP/3 for mobile/global audiences. Both use same TLS certificates and application logic.

---

## Further Reading

- [RFC 7230-7235](https://tools.ietf.org/html/rfc7230) — HTTP/1.1
- [RFC 7540](https://tools.ietf.org/html/rfc7540) — HTTP/2
- [RFC 9114](https://tools.ietf.org/html/rfc9114) — HTTP/3
- [RFC 9000](https://tools.ietf.org/html/rfc9000) — QUIC Transport
- [RFC 9204](https://tools.ietf.org/html/rfc9204) — QPACK
- [High Performance Browser Networking](https://hpbn.co/) — Ilya Grigorik
- [HTTP/3 Explained](https://http3-explained.haxx.se/) — Daniel Stenberg

---

## Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [← DNS](../02-dns/README.md) | [Module 08: Application Layer](../README.md) | [TLS/SSL →](../04-tls-ssl/README.md) |