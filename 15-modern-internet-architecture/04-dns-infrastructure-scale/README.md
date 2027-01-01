[Home](../../README.md)
> [Module 15: Modern Internet Architecture](../README.md)
> 04. DNS Infrastructure at Scale

[← Previous Topic](../03-content-delivery-networks/README.md)
[Module Index](../README.md)
[Next Topic →](../05-internet-routing-security/README.md)

---

# 04. DNS Infrastructure at Scale

[Home](../../README.md) > [Module 15](../README.md) > DNS Infrastructure at Scale

---

## Overview

The Domain Name System (DNS) is the Internet's directory service. At scale, it handles **trillions of queries per day** with sub-millisecond latency. This topic covers the architecture, operations, and modern evolution of global DNS infrastructure.

---

## DNS Architecture at Scale

### Hierarchy & Delegation

```mermaid
graph TB
    ROOT[Root Zone<br/>.]
    ROOT --> COM[.com<br/>Verisign]
    ROOT --> ORG[.org<br/>PIR]
    ROOT --> NET[.net<br/>Verisign]
    ROOT --> ARPA[.arpa<br/>IETF]
    ROOT --> CC[ccTLDs<br/>.de, .uk, .jp...]

    COM --> EXAMPLE[example.com<br/>Customer Zone]
    EXAMPLE --> WWW[www.example.com]
    EXAMPLE --> API[api.example.com]
    EXAMPLE --> CDN[cdn.example.com]

    style ROOT fill:#ffebee
    style COM fill:#e3f2fd
    style EXAMPLE fill:#fff3e0
```

### Root Server System
- **13 logical root identities** (A–M)
- **1700+ anycast instances** globally
- **Operators**: Verisign, NASA, ICANN, RIPE, etc.
- **RSSAC** (Root Server System Advisory Committee) governs operations

---

## Authoritative DNS at Scale

### Anycast Authoritative Networks

| Provider | Anycast Sites | Capacity | Notable Features |
|----------|---------------|----------|------------------|
| **Cloudflare** | 300+ | 100+ Tbps | DNSSEC, DoH/DoT, API, Workers |
| **Google Cloud DNS** | 100+ | 50+ Tbps | Low latency, DNSSEC, peering |
| **AWS Route 53** | 100+ | 50+ Tbps | Alias records, health checks, geo |
| **NS1 (IBM)** | 30+ | 10+ Tbps | Data-driven DNS, Filter Chain |
| **Dyn (Oracle)** | 20+ | 10+ Tbps | Legacy enterprise, traffic mgmt |
| **Akamai Edge DNS** | 4000+ | Massive | Media/enterprise focus |
| **Quad9 / CleanBrowsing** | 100+ | Public resolver | Security filtering |

### Zone Architecture Patterns

```mermaid
graph TB
    subgraph "Single Zone (Simple)"
        Z1[example.com] --> NS1[ns1.provider.net]
        Z1 --> NS2[ns2.provider.net]
    end

    subgraph "Multi-Provider (Resilience)"
        Z2[example.com] --> NS1A[ns1.providerA.net]
        Z2 --> NS2A[ns2.providerA.net]
        Z2 --> NS1B[ns1.providerB.net]
        Z2 --> NS2B[ns2.providerB.net]
    end

    subgraph "Split-Horizon / GeoDNS"
        Z3[example.com] --> NS_US[ns-us.provider.net]
        Z3 --> NS_EU[ns-eu.provider.net]
        Z3 --> NS_AP[ns-ap.provider.net]
        NS_US --> IP_US[US IPs]
        NS_EU --> IP_EU[EU IPs]
        NS_AP --> IP_AP[APAC IPs]
    end
```

---

## Recursive Resolvers at Scale

### Public Recursive Resolvers

| Resolver | Anycast Sites | Privacy | Security | DoH/DoT |
|----------|---------------|---------|----------|---------|
| **1.1.1.1 (Cloudflare)** | 300+ | No logs, 24h purge | DNSSEC, malware block | ✅ |
| **8.8.8.8 (Google)** | 100+ | Anonymized logs | DNSSEC, SafeSearch | ✅ |
| **9.9.9.9 (Quad9)** | 100+ | No logs | Threat intel blocklists | ✅ |
| **OpenDNS (Cisco)** | 30+ | Optional logs | Phishing/malware block | ✅ |
| **Unbound / PowerDNS Recursor** | Self-hosted | Full control | Configurable | ✅ |

### Recursive Architecture

```mermaid
graph TB
    CLIENT[Client] --> LOCAL[Local Resolver<br/>stub/Unbound]
    LOCAL -->|Cache MISS| AUTH[Authoritative Chain]
    AUTH --> ROOT[Root]
    ROOT --> TLD[TLD .com]
    TLD --> AUTH_NS[example.com NS]
    AUTH_NS --> ANSWER[Answer + NS Records]
    ANSWER --> LOCAL
    LOCAL -->|Cache| CLIENT
```

### Recursive Scaling Techniques

| Technique | Description |
|-----------|-------------|
| **Anycast** | Single IP, routes to nearest resolver |
| **Cache Sharding** | Consistent hashing across resolver cluster |
| **Prefetching** | Proactive refresh of hot records before TTL expiry |
| **Negative Caching** | Cache NXDOMAIN/NODATA (SOA MINIMUM) |
| **QNAME Minimization** | Send only necessary labels to authoritative (RFC 7816) |
| **EDNS Client Subnet (ECS)** | Pass client /24 for geo-answers (RFC 7871) |

---

## Modern DNS Protocols

### Encryption & Privacy

```mermaid
graph LR
    PLAIN[DNS over UDP/TCP<br/>Port 53<br/>Plaintext] --> DOT[DNS over TLS<br/>Port 853<br/>Encrypted]
    PLAIN --> DOH[DNS over HTTPS<br/>Port 443<br/>HTTP/2 or HTTP/3]
    PLAIN --> DOQ[DNS over QUIC<br/>Port 853/UDP<br/>QUIC Encrypted]

    DOT --> VAL[Validated by<br/>Certificate]
    DOH --> VAL
    DOQ --> VAL
```

| Protocol | Port | Transport | Pros | Cons |
|----------|------|-----------|------|------|
| **Do53 (Classic)** | 53 | UDP/TCP | Universal, fast | No privacy, tampering |
| **DoT** | 853 | TLS/TCP | Standard, low latency | Port blocking, TLS overhead |
| **DoH** | 443 | HTTPS/HTTP2/3 | Firewall-friendly, HTTP semantics | Higher latency, centralization |
| **DoQ** | 853 | QUIC | 0-RTT, multiplexing | Newer, less deployed |

### DNSSEC (Security Extensions)

```mermaid
graph TB
    ZONE[Zone: example.com] --> KSK[KSK: Key Signing Key]
    ZONE --> ZSK[ZSK: Zone Signing Key]
    KSK --> DS[DS Record<br/>in Parent Zone]
    ZSK --> RRSET[Signed RRsets<br/>RRSIG Records]
    DS --> TRUST[Trust Anchor<br/>Root KSK]
```

| Record | Purpose |
|--------|---------|
| **DNSKEY** | Public keys (KSK + ZSK) |
| **RRSIG** | Signature for RRset |
| **DS** | Delegation Signer (hash of KSK) in parent |
| **NSEC/NSEC3** | Authenticated denial of existence |
| **CDS/CDNSKEY** | Child-to-parent signaling for key rollover |

### Key Rollovers
- **ZSK Rollover**: Frequent (30–90 days), pre-publish or double-signature
- **KSK Rollover**: Rare (1–2 years), requires parent DS update
- **Algorithm Rollover**: ECDSA P-256 (Algorithm 13) replacing RSASHA256

---

## DNS Performance at Scale

### Latency Targets

| Metric | Target | Measurement |
|--------|--------|-------------|
| **Authoritative P50** | < 5 ms | Anycast PoP to resolver |
| **Authoritative P99** | < 50 ms | Global anycast distribution |
| **Recursive P50** | < 10 ms | Local resolver cache hit |
| **Recursive P99** | < 100 ms | Cache miss → full resolution |
| **DoH/DoT Overhead** | +5–20 ms | TLS handshake (resumable) |

### Optimization Techniques

```mermaid
graph TB
    subgraph "Authoritative Optimizations"
        ANYCAST[Anycast Deployment]
        PREFETCH[Prefetch Hot Records]
        MIN_TTL[Minimum TTL: 30-60s]
        EDNS[EDNS0 Buffer Size: 4096+]
    end

    subgraph "Recursive Optimizations"
        CACHE[Large RAM Cache]
        PREFETCH_R[Proactive Refresh]
        QMIN[QNAME Minimization]
        PARALLEL[Parallel Queries]
    end

    subgraph "Client Optimizations"
        STUB[Local Stub Resolver]
        DOH[DoH/DoT Connection Reuse]
        PRECONNECT[DNS Prefetch in HTML]
    end
```

---

## Operational Best Practices

### Zone Management

| Practice | Recommendation |
|----------|----------------|
| **SOA Serial** | YYYYMMDDNN format (date + counter) |
| **TTL Strategy** | NS: 1–2 days; A/AAAA: 30–300s; TXT: 300s |
| **NS Records** | ≥ 3 nameservers, diverse anycast providers |
| **Glue Records** | Required for in-bailiwick nameservers |
| **DNSSEC** | Sign all zones; automate KSK/ZSK rollover |
| **CAA Records** | Restrict certificate issuance |

### Monitoring & Alerting

| Check | Tool | Alert Threshold |
|-------|------|-----------------|
| **Resolution Success** | RIPE Atlas, DNSViz, catchpoint | < 99.9% |
| **Latency (P99)** | RIPE Atlas, Pingdom | > 100 ms |
| **DNSSEC Validation** | DNSViz, Verisign Labs | Validation failures |
| **Zone Consistency** | ZoneCheck, DNSCheck | SOA/NS mismatch |
| **DDoS / Query Flood** | Rate limiting, anycast absorb | > 10× baseline |

### Disaster Recovery

- **Secondary DNS**: Different provider, different anycast fabric
- **Zone Transfer**: AXFR/IXFR over TSIG or TLS (RFC 8945)
- **Backup/Restore**: Automated zone exports, GitOps for DNS records
- **Runbook**: Documented failover procedures, contact escalation

---

## Emerging DNS Standards

| RFC/Draft | Feature | Status |
|-----------|---------|--------|
| **RFC 9460** | DNS over QUIC (DoQ) | Proposed Standard |
| **RFC 9461** | DNS over HTTPS (DoH) Profile | Proposed Standard |
| **RFC 9462** | DNS over TLS (DoT) Profile | Proposed Standard |
| **RFC 9103** | DNS Zone Transfer over TLS (XFR-over-TLS) | Proposed Standard |
| **RFC 9164** | Compact Denial of Existence (NSEC3 replacement) | Proposed Standard |
| **draft-ietf-dnsop-dns-error-reporting** | Extended DNS Errors | Active |
| **draft-ietf-dnsop-svcb-https** | SVCB/HTTPS Records (replaces SRV) | Active |
| **Oblivious DNS (ODNS)** | Client privacy from resolver | Research |

---

## DNS Infrastructure Checklist

- [ ] **Authoritative**: ≥ 3 anycast NS providers, diverse networks
- [ ] **DNSSEC**: Signed, automated rollovers, DS in parent
- [ ] **Recursive**: Local caching resolver (Unbound/PowerDNS) + public fallback
- [ ] **Encryption**: DoH/DoT/DoQ enabled on all resolvers
- [ ] **Monitoring**: RIPE Atlas probes, synthetic checks, DNSSEC validation
- [ ] **CAA Records**: Deployed for all public domains
- [ ] **SVCB/HTTPS Records**: For service discovery, HTTP/3 alt-svc
- [ ] **Rate Limiting**: Authoritative + recursive protection
- [ ] **Documentation**: Zone data in GitOps, runbooks for failover
- [ ] **Testing**: Regular DNSViz, ZoneCheck, RIPE Atlas measurements

---

## Further Reading

- **RFC 1034/1035** — Domain Names Concepts and Facilities
- **RFC 4033/4034/4035** — DNSSEC
- **RFC 7816** — QNAME Minimization
- **RFC 7871** — EDNS Client Subnet (ECS)
- **RFC 8484** — DNS over HTTPS (DoH)
- **RFC 7858** — DNS over TLS (DoT)
- **RFC 9460** — DNS over QUIC (DoQ)
- **Verisign DNSSEC Analyzer** — <https://dnssec-analyzer.verisignlabs.com/>
- **DNSViz** — <https://dnsviz.net/> (DNSSEC visualization)
- **RIPE Atlas** — <https://atlas.ripe.net/> (Global DNS measurements)

---

## Summary

| Layer | Key Scaling Mechanism |
|-------|----------------------|
| **Root** | 13 logical → 1700+ anycast instances |
| **TLD** | Anycast, high-capacity, DNSSEC signed |
| **Authoritative** | Multi-provider anycast, low TTL, DNSSEC |
| **Recursive** | Anycast, large cache, prefetch, QNAME min |
| **Transport** | Do53 → DoT/DoH/DoQ for privacy |
| **Security** | DNSSEC + CAA + SVCB records |

---

*Previous: [03. Content Delivery Networks](../03-content-delivery-networks/README.md) | Next: [05. Internet Routing Security](../05-internet-routing-security/README.md)*

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Application Layer (Module 08)](../08-application-layer/README.md) | Dns | DNS basics |
| [Network Security (Module 09)](../09-network-security/README.md) | Dnssec | DNSSEC |
| [Network Devices (Module 11)](../11-network-devices-and-infrastructure/README.md) | Router | Anycast DNS |


<div align="center">
**[⬆ Back to Top](#04-dns-infrastructure-at-scale)** | **[📖 Module Index](../README.md)** | **[← Previous](../03-content-delivery-networks/README.md)** | **[Next →](../05-internet-routing-security/README.md)**
</div>
