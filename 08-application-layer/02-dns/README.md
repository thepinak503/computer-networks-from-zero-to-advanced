# DNS — Domain Name System

> **Module 08** | **Topic 02** | **Status**: 📋 Planned

---

## Navigation

[Home](../../README.md) > [Module 08](../README.md) > **DNS**

| Previous | Module Index | Next |
|----------|--------------|------|
| [← Application Layer Paradigms](../01-application-layer-paradigms/README.md) | [Module 08: Application Layer](../README.md) | [HTTP Versions →](../03-http-versions/README.md) |

---

## Related Topics

- [Application Layer Paradigms](../01-application-layer-paradigms/README.md) — Service discovery context
- [HTTP Versions](../03-http-versions/README.md) — HTTP uses DNS for host resolution
- [TLS/SSL](../04-tls-ssl/README.md) — Certificate validation uses DNS (DANE, CAA)
- [Module 05: Network Layer](../../05-network-layer/README.md) — IP addressing, DHCP
- [Module 09: Network Security](../../09-network-security/README.md) — DNSSEC, DoH/DoT
- [Module 15: Modern Internet Architecture](../../15-modern-internet-architecture/README.md) — DNS Infrastructure at Scale

---

## Overview

DNS is the internet's phone book — a hierarchical, distributed database that maps human-readable domain names to IP addresses and other resource records. It's critical infrastructure that every internet application depends on.

---

## Learning Objectives

- [ ] Explain DNS hierarchy: root, TLD, authoritative, recursive resolvers
- [ ] Describe the resolution process (iterative vs recursive)
- [ ] Identify common record types (A, AAAA, CNAME, MX, TXT, NS, SOA, SRV, CAA)
- [ ] Understand DNSSEC: signing, validation, chain of trust
- [ ] Compare DoH, DoT, DoQ — encrypted DNS transports
- [ ] Analyze DNS performance: caching, TTL, anycast, EDNS Client Subnet
- [ ] Troubleshoot common DNS issues (NXDOMAIN, SERVFAIL, cache poisoning)

---

## 1. DNS Hierarchy

```mermaid
graph TB
    Root[Root Zone .] --> TLD[Top-Level Domains]
    TLD --> com[.com]
    TLD --> org[.org]
    TLD --> net[.net]
    TLD --> io[.io]
    TLD --> country[.uk, .de, .jp...]
    
    com --> example[example.com]
    example --> www[www.example.com]
    example --> api[api.example.com]
    example --> mail[mail.example.com]
    
    org --> wikipedia[wikipedia.org]
    wikipedia --> en[en.wikipedia.org]
```

### Zone vs Domain

| Concept | Description |
|---------|-------------|
| **Domain** | A node in the namespace (e.g., `example.com`) |
| **Zone** | Administrative boundary — portion of namespace managed by one entity |
| **Delegation** | Parent zone points to child zone's authoritative servers (NS records) |

---

## 2. Resolution Process

### Recursive Resolution (Client → Recursive Resolver)

```mermaid
sequenceDiagram
    participant Client
    participant Recursive Resolver
    participant Root Server
    participant TLD Server
    participant Auth Server
    
    Client->>Recursive Resolver: Query www.example.com A
    Recursive Resolver->>Root Server: Query www.example.com A
    Root Server-->>Recursive Resolver: Referral to .com TLD
    Recursive Resolver->>TLD Server: Query www.example.com A
    TLD Server-->>Recursive Resolver: Referral to example.com auth
    Recursive Resolver->>Auth Server: Query www.example.com A
    Auth Server-->>Recursive Resolver: Answer: 93.184.216.34
    Recursive Resolver-->>Client: Answer: 93.184.216.34
```

### Iterative Resolution (Resolver → Authoritative)

The recursive resolver performs iterative queries to authoritative servers.

### Key Timing

| Step | Typical Time |
|------|--------------|
| Root → TLD referral | 1-5 ms (anycast) |
| TLD → Auth referral | 1-10 ms |
| Auth → Answer | 1-20 ms |
| **Total (uncached)** | **20-100 ms** |
| **Total (cached)** | **< 1 ms** |

---

## 3. Resource Record Types

| Type | Purpose | Example |
|------|---------|---------|
| **A** | IPv4 address | `www 300 IN A 93.184.216.34` |
| **AAAA** | IPv6 address | `www 300 IN AAAA 2606:2800:220:1:248:1893:25c8:1946` |
| **CNAME** | Canonical name (alias) | `www 300 IN CNAME example.com.` |
| **MX** | Mail exchanger | `@ 300 IN MX 10 mail.example.com.` |
| **TXT** | Arbitrary text (SPF, DKIM, verification) | `@ 300 IN TXT "v=spf1 include:_spf.google.com ~all"` |
| **NS** | Name server (delegation) | `example.com. 300 IN NS ns1.example.com.` |
| **SOA** | Start of Authority (zone metadata) | See below |
| **SRV** | Service location | `_http._tcp 300 IN SRV 10 5 80 www.example.com.` |
| **CAA** | Certification Authority Authorization | `@ 300 IN CAA 0 issue "letsencrypt.org"` |
| **PTR** | Reverse DNS (IP → name) | `34.216.184.93.in-addr.arpa. IN PTR www.example.com.` |
| **DS** | Delegation Signer (DNSSEC) | See DNSSEC section |

### SOA Record Fields

```
example.com. 3600 IN SOA ns1.example.com. hostmaster.example.com. (
    2024011501  ; Serial (YYYYMMDDNN)
    3600        ; Refresh (secondary checks primary)
    1800        ; Retry (on failure)
    1209600     ; Expire (secondary stops answering)
    300         ; Minimum (negative caching TTL)
)
```

---

## 4. DNS Message Format

```mermaid
graph TB
    subgraph "DNS Message (512 bytes UDP, larger with EDNS)"
        Header[Header<br/>12 bytes]
        Question[Question Section<br/>Variable]
        Answer[Answer Section<br/>Variable]
        Authority[Authority Section<br/>Variable]
        Additional[Additional Section<br/>Variable]
    end
    
    Header --> Flags[Flags: QR, Opcode, AA, TC, RD, RA, Z, RCODE]
    Header --> Counts[QDCOUNT, ANCOUNT, NSCOUNT, ARCOUNT]
```

### Header Flags

| Flag | Bits | Meaning |
|------|------|---------|
| **QR** | 1 | Query (0) / Response (1) |
| **Opcode** | 4 | 0=Standard, 1=Inverse, 2=Status |
| **AA** | 1 | Authoritative Answer |
| **TC** | 1 | Truncated (response > 512 bytes) |
| **RD** | 1 | Recursion Desired |
| **RA** | 1 | Recursion Available |
| **RCODE** | 4 | Response Code (0=NOERROR, 3=NXDOMAIN, 2=SERVFAIL) |

---

## 5. Caching and TTL

### TTL (Time To Live)

- **Positive caching**: Store answer for TTL seconds
- **Negative caching**: Store NXDOMAIN/NODATA for SOA MINIMUM TTL
- **TTL values**: Typically 300s (5 min) to 86400s (24 hrs)

### Cache Hierarchy

```
Client OS Cache (nscd, systemd-resolved)
    ↓
Local Resolver (router, ISP resolver)
    ↓
Recursive Resolver (Google 8.8.8.8, Cloudflare 1.1.1.1, Quad9)
    ↓
Authoritative Servers
```

### Cache Invalidation Challenges

- **TTL-based**: Wait for expiry (simple, stale data possible)
- **Active invalidation**: NOTIFY + IXFR/AXFR (complex, fast)
- **Cache poisoning risk**: Short TTLs reduce exposure window

---

## 6. DNSSEC — DNS Security Extensions

### Goal

Provide **origin authentication** and **data integrity** (not confidentiality).

### Key Concepts

| Concept | Description |
|---------|-------------|
| **ZSK** | Zone Signing Key — signs RRsets in zone |
| **KSK** | Key Signing Key — signs DNSKEY RRset (contains ZSK) |
| **DS Record** | Delegation Signer — hash of KSK in parent zone |
| **Chain of Trust** | Root → TLD → Domain → Subdomain |
| **RRSIG** | Signature over RRset |
| **NSEC/NSEC3** | Authenticated denial of existence |

### Validation Process

```mermaid
graph TD
    Resolver[Validating Resolver] --> Root[Root Trust Anchor]
    Resolver --> Query[Query example.com A]
    Query --> Response[Response + RRSIG]
    Response --> Verify[Verify RRSIG with DNSKEY]
    Verify --> DNSKEY[Fetch DNSKEY RRset]
    DNSKEY --> DS[Fetch DS from parent]
    DS --> Parent[Verify DS with parent DNSKEY]
    Parent --> Root[Verify root DNSKEY with Trust Anchor]
    Root --> Trust[Trust Anchor Configured]
```

### DNSSEC Record Types

| Type | Purpose |
|------|---------|
| **DNSKEY** | Public keys (ZSK, KSK) |
| **RRSIG** | Signature for an RRset |
| **DS** | Delegation Signer (in parent zone) |
| **NSEC** | Next Secure — proves non-existence |
| **NSEC3** | Hashed NSEC — prevents zone walking |
| **CDS/CDNSKEY** | Child-to-parent signaling for key rollover |

---

## 7. Encrypted DNS Transports

| Protocol | Port | Transport | Description |
|----------|------|-----------|-------------|
| **DoT** | 853 | TCP + TLS | DNS over TLS (RFC 7858) |
| **DoH** | 443 | HTTPS | DNS over HTTPS (RFC 8484) |
| **DoQ** | 853 | QUIC | DNS over QUIC (RFC 9250) |
| **DNSCrypt** | 443 | Custom | Legacy encrypted DNS |

### Comparison

| Feature | DoT | DoH | DoQ |
|---------|-----|-----|-----|
| **Port** | 853 (dedicated) | 443 (HTTPS) | 853 (QUIC) |
| **Middlebox visibility** | Visible (port 853) | Hidden (looks like HTTPS) | Visible (QUIC) |
| **HTTP semantics** | No | Yes (caching, proxies) | No |
| **Latency** | TCP+TLS handshake | TCP+TLS (+HTTP) | QUIC 0-RTT |
| **Adoption** | High (Android, iOS, resolvers) | High (browsers, Firefox, Chrome) | Emerging |

---

## 8. Advanced Topics

### EDNS Client Subnet (ECS)

- Resolver sends client subnet to authoritative server
- Enables geo-based responses (CDN steering)
- Privacy concern: exposes client network to authoritative servers

### DNS-Based Load Balancing

- **Round-robin DNS**: Multiple A records, client picks first
- **GeoDNS**: Different answers based on resolver location
- **Anycast**: Same IP at multiple locations, routing directs to nearest

### DNS over HTTPS (DoH) in Browsers

```mermaid
graph LR
    Browser[Browser] --> DoH[DoH Resolver<br/>cloudflare-dns.com<br/>dns.google]
    DoH --> Auth[Authoritative Servers]
    Browser -.-> System[System Resolver<br/>bypassed for DoH]
```

---

## 9. Troubleshooting Commands

```bash
# Basic queries
dig example.com A
dig @8.8.8.8 example.com AAAA
dig +short example.com MX

# Trace delegation path
dig +trace example.com

# DNSSEC validation
dig +dnssec +cdflag example.com
delv example.com  # DNSSEC-aware dig

# Check specific record types
dig example.com TXT
dig example.com CAA
dig _http._tcp.example.com SRV

# Reverse DNS
dig -x 93.184.216.34

# Check resolver
dig @1.1.1.1 example.com
```

---

## Summary Table

| Component | Key Points |
|-----------|------------|
| **Hierarchy** | Root → TLD → SLD → Subdomains, delegated via NS records |
| **Resolution** | Recursive (client→resolver) + Iterative (resolver→authoritative) |
| **Records** | A, AAAA, CNAME, MX, TXT, NS, SOA, SRV, CAA, PTR, DS |
| **Caching** | TTL-based, hierarchical (client → local → recursive → auth) |
| **DNSSEC** | ZSK/KSK, DS chain of trust, RRSIG, NSEC/NSEC3 |
| **Encryption** | DoT (port 853), DoH (port 443/HTTPS), DoQ (QUIC) |
| **Performance** | Anycast resolvers, ECS, low TTL for dynamic, high for static |

---

## Further Reading

- [RFC 1034/1035](https://tools.ietf.org/html/rfc1034) — Domain Names Concepts and Facilities
- [RFC 4033/4034/4035](https://tools.ietf.org/html/rfc4033) — DNSSEC
- [RFC 8484](https://tools.ietf.org/html/rfc8484) — DNS over HTTPS
- [RFC 7858](https://tools.ietf.org/html/rfc7858) — DNS over TLS
- [DNSSEC Deployment Guide](https://www.icann.org/resources/pages/dnssec-deployment-guide) — ICANN
- [How DNS Works](https://www.verisign.com/en_US/website-presence/online/how-dns-works/index.xhtml) — Verisign

---

## Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [← Application Layer Paradigms](../01-application-layer-paradigms/README.md) | [Module 08: Application Layer](../README.md) | [HTTP Versions →](../03-http-versions/README.md) |