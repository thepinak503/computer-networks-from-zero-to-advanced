# Module 08: Application Layer — Protocols & Architectures

> **"The application layer is where network engineering meets product engineering."**

---

## 📖 Module Overview

This module covers **Layer 7** — the protocols and architectures that applications use to communicate. We'll explore DNS, HTTP/1.1 through HTTP/3, TLS, gRPC, WebSockets, email protocols, and modern API patterns. We'll also cover application-layer security, observability, and design principles.

**Estimated Study Time:** 8–12 hours

---

## 🎯 Learning Objectives

| Objective | Description |
|-----------|-------------|
| **Master DNS** | Resolution, record types, DNSSEC, DoH/DoT, performance |
| **Understand HTTP evolution** | 0.9 → 1.0 → 1.1 → 2 → 3 — Head-of-line blocking solutions |
| **Implement TLS 1.3** | Handshake, 0-RTT, key schedule, certificate validation |
| **Design APIs** | REST, GraphQL, gRPC, WebSocket — trade-offs, patterns |
| **Apply observability** | Structured logging, tracing, metrics at application layer |

---

## 📋 Prerequisites

| Requirement | Status |
|-------------|--------|
| **Module 07: Transport Layer** | ✅ Required |
| **Basic cryptography concepts** | ✅ Helpful |
| **JSON, Protocol Buffers** | ✅ Helpful |

> **Previous Module:** [Module 07: Transport Layer](../07-transport-layer/README.md)  
> **Next Module:** [Module 09: Network Security](../09-network-security/README.md)

---

## 📚 Detailed Table of Contents

### 08.1 DNS (Domain Name System) — RFC 1034, 1035

#### DNS Hierarchy
```
Root (.) 
  ├── com (TLD)
  │   ├── example.com (SLD)
  │   │   ├── www.example.com
  │   │   ├── mail.example.com
  │   │   └── api.example.com
  │   └── google.com
  ├── org
  ├── net
  ├── io
  └── ccTLDs (us, uk, jp, etc.)
```

#### Record Types
| Type | Purpose | Example |
|------|---------|---------|
| **A** | IPv4 address | `example.com. 300 IN A 93.184.216.34` |
| **AAAA** | IPv6 address | `example.com. 300 IN AAAA 2606:2800:220:1:248:1893:25c8:1946` |
| **CNAME** | Canonical name (alias) | `www.example.com. 300 IN CNAME example.com.` |
| **MX** | Mail exchange | `example.com. 300 IN MX 10 mail.example.com.` |
| **TXT** | Text (SPF, DKIM, verification) | `example.com. 300 IN TXT "v=spf1 include:_spf.google.com ~all"` |
| **NS** | Name server | `example.com. 300 IN NS ns1.example.com.` |
| **SOA** | Start of Authority | Zone metadata (serial, refresh, retry, expire, minimum) |
| **PTR** | Reverse DNS | `34.216.184.93.in-addr.arpa. 300 IN PTR example.com.` |
| **SRV** | Service location | `_http._tcp.example.com. 300 IN SRV 10 5 80 www.example.com.` |
| **CAA** | Certification Authority Authorization | `example.com. 300 IN CAA 0 issue "letsencrypt.org"` |
| **TLSA** | TLS Association (DANE) | `_443._tcp.example.com. 300 IN TLSA 3 1 1 <hash>` |
| **HTTPS/SVCB** | Service binding (HTTPS RR) | `example.com. 300 IN HTTPS 1 . alpn="h3,h2" ipv4hint=93.184.216.34` |

#### Resolution Process
```
Client → Recursive Resolver (ISP, 8.8.8.8, 1.1.1.1)
    │
    ├── Check cache
    │
    ├── Query Root (.) → .com TLD servers
    │
    ├── Query .com TLD → example.com authoritative NS
    │
    ├── Query authoritative NS → A/AAAA record
    │
    └── Return to client (cache at each step)
```

#### DNS Security & Privacy
| Mechanism | Protocol | Purpose |
|-----------|----------|---------|
| **DNSSEC** | RFC 4033/4034/4035 | Cryptographic signing of records (KSK/ZSK, DS, NSEC/NSEC3) |
| **DoT** (DNS over TLS) | RFC 7858 | DNS over TCP 853 + TLS |
| **DoH** (DNS over HTTPS) | RFC 8484 | DNS over HTTPS (port 443) |
| **DoQ** (DNS over QUIC) | RFC 9250 | DNS over QUIC (port 853) |
| **DNSCrypt** | — | Encrypted DNS (non-standard, legacy) |
| **Oblivious DoH** (ODoH) | RFC 9230 | Proxy hides client IP from resolver |

#### DNS Performance
- **TTL tuning**: Balance cache freshness vs query load
- **Prefetching**: Resolver pre-fetches before TTL expiry
- **Anycast**: Multiple servers same IP (root, TLD, major resolvers)
- **EDNS0** (RFC 6891): Larger UDP payloads, DNSSEC, client subnet (ECS)

### 08.2 HTTP Evolution

#### HTTP/0.9 (1991)
```
GET /index.html
<HTML>...</HTML>
```
- Single line request, no headers, no status codes, connection per request

#### HTTP/1.0 (RFC 1945, 1996)
```
GET /index.html HTTP/1.0
Host: example.com
User-Agent: Mozilla/1.0

HTTP/1.0 200 OK
Content-Type: text/html
Content-Length: 1234
<HTML>...</HTML>
```
- Headers, status codes, Content-Length, but still one request per connection

#### HTTP/1.1 (RFC 2616 → RFC 7230-7235, 1997/2014)
```
GET /index.html HTTP/1.1
Host: example.com
Connection: keep-alive
```
**Key Features**:
- **Persistent connections** (keep-alive default)
- **Pipelining** (send multiple requests without waiting — failed in practice)
- **Chunked transfer encoding** (streaming without Content-Length)
- **Host header** (virtual hosting)
- **Cache-Control, ETag, Conditional requests**
- **Range requests** (resume, video seeking)
- **Upgrade header** (WebSocket, HTTP/2)

#### HTTP/2 (RFC 7540, 2015)
```
Binary framing layer over TCP (or TLS)
```
**Key Features**:
- **Multiplexing**: Multiple streams over one connection (no HOL blocking at HTTP layer)
- **Header compression** (HPACK — RFC 7541)
- **Server Push** (proactive resource send)
- **Stream prioritization** (dependency tree + weights)
- **Flow control** (per-stream, connection-level WINDOW_UPDATE)
- **Binary framing** (HEADERS, DATA, SETTINGS, PING, GOAWAY)

**HTTP/2 Frame Types**:
| Type | Name | Purpose |
|------|------|---------|
| **0x0** | DATA | Payload |
| **0x1** | HEADERS | Header block (compressed) |
| **0x2** | PRIORITY | Stream priority |
| **0x3** | RST_STREAM | Cancel stream |
| **0x4** | SETTINGS | Connection parameters |
| **0x5** | PUSH_PROMISE | Server push |
| **0x6** | PING | Keepalive, RTT |
| **0x7** | GOAWAY | Graceful shutdown |
| **0x8** | WINDOW_UPDATE | Flow control |
| **0x9** | CONTINUATION | Header block continuation |

#### HTTP/3 (RFC 9114, 2022)
```
HTTP semantics over QUIC
```
**Key Differences from HTTP/2**:
- **Transport**: QUIC (UDP) instead of TCP
- **No HOL blocking**: QUIC streams independent
- **0-RTT**: Resumption with early data
- **Connection Migration**: Survive IP change
- **QPACK** (RFC 9204): Header compression for QUIC (no HOL on header decode)
- **Frame types**: Similar but adapted (HEADERS on stream, no HPACK)

### 08.3 TLS (Transport Layer Security) — RFC 8446 (TLS 1.3)

#### TLS 1.2 vs 1.3 Handshake
```
TLS 1.2 (2 RTT):
ClientHello → ServerHello + Certificate + ServerHelloDone
ClientKeyExchange + ChangeCipherSpec + Finished
NewSessionTicket

TLS 1.3 (1 RTT, 0-RTT capable):
ClientHello (key_share, signature_algorithms, supported_groups)
ServerHello (key_share) + EncryptedExtensions + Certificate + CertificateVerify + Finished
Finished
Application Data
```

#### TLS 1.3 Key Features
| Feature | Description |
|---------|-------------|
| **Removed** | RSA key exchange, static DH, CBC ciphers, SHA-1, compression, renegotiation |
| **Mandatory** | AEAD ciphers (AES-GCM, ChaCha20-Poly1305), (EC)DHE |
| **Key Schedule** | HKDF-Extract/Expand with labeled key derivation |
| **0-RTT** | PSK from previous session → early data (replay risk) |
| **Encrypted Extensions** | Server parameters encrypted after ServerHello |
| **Certificate Transparency** | SCTs (Signed Certificate Timestamps) required |

#### Cipher Suites (TLS 1.3)
| Cipher Suite | AEAD | Key Exchange | Use Case |
|--------------|------|--------------|----------|
| TLS_AES_256_GCM_SHA384 | AES-256-GCM | (EC)DHE | Default strong |
| TLS_CHACHA20_POLY1305_SHA256 | ChaCha20-Poly1305 | (EC)DHE | Mobile, no AES-NI |
| TLS_AES_128_GCM_SHA256 | AES-128-GCM | (EC)DHE | Lower overhead |
| TLS_AES_128_CCM_SHA256 | AES-128-CCM | (EC)DHE | Constrained devices |

#### Certificate Validation
```
1. Verify signature chain → trusted root
2. Check validity period (notBefore, notAfter)
3. Check revocation (CRL, OCSP, OCSP Stapling)
4. Verify hostname (SAN, CN fallback deprecated)
5. Check key usage, extended key usage
6. Certificate Transparency (SCTs)
```

### 08.4 Modern API Patterns

#### REST (Representational State Transfer)
```
Resources: GET /users/123, POST /users, PUT /users/123, DELETE /users/123
Stateless, cacheable, uniform interface, HATEOAS (hypermedia)
```
**Best Practices**:
- Nouns not verbs: `/users` not `/getUsers`
- HTTP methods: GET, POST, PUT, PATCH, DELETE
- Status codes: 2xx success, 4xx client error, 5xx server error
- Versioning: URL (`/v1/`) or Header (`Accept: application/vnd.example.v1+json`)

#### GraphQL
```
Query:
{
  user(id: "123") {
    name
    posts { title }
  }
}

Response:
{
  "data": { "user": { "name": "Alice", "posts": [{ "title": "Hello" }] }}
}
```
- **Single endpoint** (POST /graphql)
- **Client specifies exact data** (no over/under-fetching)
- **Schema** (SDL) defines types, queries, mutations, subscriptions
- **N+1 problem**: DataLoader pattern for batching

#### gRPC (gRPC Remote Procedure Calls)
```
protobuf definition:
service UserService {
  rpc GetUser(GetUserRequest) returns (User);
  rpc StreamUsers(StreamRequest) returns (stream User);
}

HTTP/2 transport, Protocol Buffers serialization
```
**Features**:
- **Unary, Server Streaming, Client Streaming, Bidirectional Streaming**
- **Deadlines/Timeouts**, Cancellation
- **Interceptors** (auth, logging, metrics)
- **Reflection** (schema discovery)
- **gRPC-Web** (browser via Envoy proxy)

#### WebSocket (RFC 6455)
```
HTTP Upgrade → Persistent bidirectional binary/text frames
```
**Use Cases**: Real-time chat, gaming, live dashboards, collaborative editing
**Frames**: OPCODE (text=1, binary=2, close=8, ping=9, pong=10)
**Masking**: Client→Server frames masked (anti-cache poisoning)

#### Server-Sent Events (SSE)
```
HTTP GET → text/event-stream → Server pushes events
```
- **Unidirectional** (server → client)
- **Auto-reconnect**, event IDs for resume
- **Simpler than WebSocket** for server→client only

### 08.5 Email Protocols

| Protocol | Port | Purpose | Key Features |
|----------|------|---------|--------------|
| **SMTP** | 25, 465, 587 | Send mail | Commands: HELO/EHLO, MAIL FROM, RCPT TO, DATA, QUIT |
| **ESMTP** | 587 | Extended SMTP | AUTH, STARTTLS, SIZE, PIPELINING, 8BITMIME |
| **POP3** | 110, 995 | Retrieve mail | Download & delete (stateless) |
| **IMAP** | 143, 993 | Access mail | Server-side folders, search, flags, IDLE push |
| **JMAP** | HTTPS | Modern mail API | JSON, efficient sync, web-friendly |

#### Email Security
| Mechanism | Purpose |
|-----------|---------|
| **SPF** (Sender Policy Framework) | DNS TXT: authorized sending IPs |
| **DKIM** (DomainKeys Identified Mail) | Cryptographic signature on headers/body |
| **DMARC** | Policy for SPF/DKIM failures (reject/quarantine/none) + reporting |
| **DANE** (DNS-based Authentication of Named Entities) | TLSA records bind cert to domain |
| **MTA-STS** | HTTPS policy for SMTP TLS enforcement |
| **ARC** (Authenticated Received Chain) | Preserve auth across forwarders |

### 08.6 Application-Layer Observability

#### Structured Logging
```json
{
  "timestamp": "2024-01-15T10:30:45.123Z",
  "level": "INFO",
  "service": "api-gateway",
  "trace_id": "abc123def456",
  "span_id": "span789",
  "message": "Request processed",
  "http_method": "GET",
  "http_path": "/api/users/123",
  "http_status": 200,
  "duration_ms": 42,
  "user_id": "user_456"
}
```

#### Distributed Tracing (W3C TraceContext)
```
traceparent: 00-0af7651916cd43dd8448eb211c80319c-b7ad6b7169203331-01
  version=00, trace-id, parent-id, flags=01 (sampled)
```

#### Metrics (RED Method)
| Metric | Description |
|--------|-------------|
| **Rate** | Requests per second |
| **Errors** | Failed requests per second |
| **Duration** | Latency distribution (p50, p95, p99) |

### 08.7 Common Misconceptions
| Misconception | Reality |
|---------------|---------|
| "HTTP/2 is always faster" | Only with multiplexing benefit; HOL blocking on TCP hurts |
| "TLS 1.3 0-RTT is safe" | Replay attacks possible; only for idempotent GETs |
| "REST requires JSON" | REST is architectural style; any representation works |
| "gRPC requires HTTP/2" | gRPC can run over HTTP/1.1 (with limitations) or QUIC |
| "DNS is fast" | Uncached resolution = 100-500ms; DNSSEC adds latency |
| "WebSocket is always better than polling" | Overhead for simple cases; SSE or long-polling often sufficient |

---

## 📖 Key RFCs & Standards

| RFC | Title | Relevance |
|-----|-------|-----------|
| [RFC 1034/1035](https://www.rfc-editor.org/rfc/rfc1035) | DNS | Core DNS protocol |
| [RFC 4033/4034/4035](https://www.rfc-editor.org/rfc/rfc4033) | DNSSEC | DNS security |
| [RFC 7858](https://www.rfc-editor.org/rfc/rfc7858) | DoT | DNS over TLS |
| [RFC 8484](https://www.rfc-editor.org/rfc/rfc8484) | DoH | DNS over HTTPS |
| [RFC 7230-7235](https://www.rfc-editor.org/rfc/rfc7230) | HTTP/1.1 | HTTP semantics |
| [RFC 7540](https://www.rfc-editor.org/rfc/rfc7540) | HTTP/2 | HTTP/2 framing |
| [RFC 7541](https://www.rfc-editor.org/rfc/rfc7541) | HPACK | HTTP/2 header compression |
| [RFC 9114](https://www.rfc-editor.org/rfc/rfc9114) | HTTP/3 | HTTP/3 over QUIC |
| [RFC 9204](https://www.rfc-editor.org/rfc/rfc9204) | QPACK | HTTP/3 header compression |
| [RFC 8446](https://www.rfc-editor.org/rfc/rfc8446) | TLS 1.3 | Modern TLS |
| [RFC 6455](https://www.rfc-editor.org/rfc/rfc6455) | WebSocket | Bidirectional frames |
| [RFC 8441](https://www.rfc-editor.org/rfc/rfc8441) | gRPC | gRPC over HTTP/2 |

---

## 🧪 Hands-On Exercises

### Exercise 1: DNS Deep Dive
```bash
# Trace resolution
dig +trace example.com
dig @8.8.8.8 example.com +dnssec +multi
# Check DNSSEC validation
delv @1.1.1.1 example.com
# DoH query
curl -H "accept: application/dns-json" "https://dns.google/resolve?name=example.com&type=A"
```

### Exercise 2: HTTP/2 vs HTTP/3 Comparison
```bash
# HTTP/2
curl -v --http2 https://http2.golang.org/
# HTTP/3
curl -v --http3 https://cloudflare-quic.com/
# Wireshark: filter http2 or quic
# Compare: streams, headers, prioritization, push
```

### Exercise 3: TLS 1.3 Handshake Analysis
```bash
# Capture with Wireshark or:
openssl s_client -connect example.com:443 -tls1_3 -msg
# Identify: ClientHello extensions (key_share, supported_versions)
# ServerHello: key_share, cipher suite
# EncryptedExtensions, Certificate, CertificateVerify, Finished
```

### Exercise 4: API Design Workshop
```
Design a REST API for a blog platform:
- Posts (CRUD, list with pagination, filtering)
- Comments (nested under posts)
- Tags (many-to-many)
- Users (auth, profiles)

Consider: Versioning, error format, rate limiting, caching headers
```

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| *High Performance Browser Networking* (Grigorik) | Book | Web performance, HTTP/2, HTTP/3 |
| *HTTP: The Definitive Guide* (Gourley & Totty) | Book | HTTP deep dive |
| *TLS 1.3 Specification* (RFC 8446) | RFC | TLS internals |
| *Designing Web APIs* (Bruno et al.) | Book | API design patterns |

---

## ✅ Module Completion Checklist

- [ ] Can trace a DNS query from root to authoritative
- [ ] Can explain HTTP/1.1 vs HTTP/2 vs HTTP/3 trade-offs
- [ ] Can identify TLS 1.3 handshake messages and key derivation
- [ ] Can design a REST API with proper status codes, caching, versioning
- [ ] Can explain when to use GraphQL vs REST vs gRPC
- [ ] Can configure SPF/DKIM/DMARC for a domain
- [ ] Can implement structured logging with trace context
- [ ] Completed all four hands-on exercises

---

## 🔗 Navigation

| Previous | Next |
|----------|------|
| [Module 07: Transport Layer](../07-transport-layer/README.md) | [Module 09: Network Security](../09-network-security/README.md) |

---

## 🔗 Cross-References

| Topic | Related Modules | Connection |
|-------|----------------|------------|
| DNS | [Module 05](../05-network-layer/README.md#0534-ip-forwarding), [Module 09](../09-network-security/README.md#0914-compliance--standards), [Module 15](../15-modern-internet-architecture/README.md#152-dns-at-internet-scale) | IP routing for DNS → DNSSEC → Internet-scale DNS |
| HTTP/1.1, HTTP/2, HTTP/3 | [Module 07](../07-transport-layer/README.md#0735-quic), [Module 09](../09-network-security/README.md#094-firewall-technologies), [Module 12](../12-network-performance/README.md#125-application-layer-performance) | TCP/QUIC transport → WAF/L7 inspection → HTTP performance |
| TLS/SSL | [Module 07](../07-transport-layer/README.md#0735-quic), [Module 09](../09-network-security/README.md#092-cryptography-foundations), [Module 14](../14-virtualization-and-cloud-networking/README.md#145-service-mesh) | TLS over TCP/QUIC → Crypto foundations → Service mesh mTLS |
| API Patterns (REST, GraphQL, gRPC) | [Module 07](../07-transport-layer/README.md#0734-sctp-overview), [Module 13](../13-network-management-and-troubleshooting/README.md#135-network-automation), [Module 14](../14-virtualization-and-cloud-networking/README.md#143-kubernetes-networking-cni) | Transport for APIs → Automation APIs → Kubernetes APIs |
| Email Protocols (SMTP, IMAP, POP3) | [Module 09](../09-network-security/README.md#094-firewall-technologies), [Module 15](../15-modern-internet-architecture/README.md#157-modern-internet-challenges) | Email security → Spam/phishing challenges |
| Observability (Logging, Tracing, Metrics) | [Module 12](../12-network-performance/README.md#127-measurement-methodologies), [Module 13](../13-network-management-and-troubleshooting/README.md#132-monitoring-stack-architecture) | Performance measurement → Full observability stack |

---



> **"The application layer is where the network becomes useful — or where it breaks the user's experience."**

*Next: We explore Network Security — securing every layer from physical to application, with cryptography, authentication, and threat modeling.*