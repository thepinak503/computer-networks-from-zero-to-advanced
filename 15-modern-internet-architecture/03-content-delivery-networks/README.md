# 03. Content Delivery Networks (CDNs)

[Home](../../README.md) > [Module 15](../README.md) > Content Delivery Networks

---

## Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [02. Autonomous Systems & Peering](../02-autonomous-systems-peering/README.md) | [Module 15: Modern Internet Architecture](../README.md) | [04. DNS Infrastructure at Scale](../04-dns-infrastructure-scale/README.md) |

## Related Topics

- [Module 05: Anycast & Load Balancing](../../05-anycast-load-balancing/README.md) — Anycast routing, ECMP, L4/L7 load balancers
- [Module 08: HTTP & Caching](../../08-http-web-protocols/04-http-caching/README.md) — Cache-Control, ETags, stale-while-revalidate
- [Module 11: Data Center & IXP Infrastructure — Load Balancers](../../11-data-center-ixp-infrastructure/03-load-balancers/README.md) — L4/L7 LB architecture, consistent hashing
- [Module 12: Network Performance & Optimization](../../12-network-performance-optimization/README.md) — Latency optimization, throughput, Core Web Vitals

---

## Overview

Content Delivery Networks (CDNs) are the backbone of modern Internet performance. By caching content at geographically distributed Points of Presence (PoPs), CDNs reduce latency, offload origin traffic, and absorb DDoS attacks. Today, **>80% of Internet traffic** traverses a CDN.

---

## CDN Architecture

### Core Components

```mermaid
graph TB
    subgraph "Client Request Flow"
        USER[👤 User] --> DNS[DNS Resolution]
        DNS --> POPIP[PoP Anycast IP]
        POPIP --> EDGE[Edge Server]
        EDGE -->|Cache HIT| CACHE[(Cache Storage)]
        EDGE -->|Cache MISS| ORIGIN[Origin Shield]
        ORIGIN --> ORIGIN_SRV[Origin Server]
    end

    subgraph "Control Plane"
        CTRL[Control Plane] --> CONFIG[Config Push]
        CTRL --> PURGE[Purge/Invalidation]
        CTRL --> ANALYTICS[Analytics/Logs]
        CONFIG --> EDGE
        PURGE --> EDGE
    end

    subgraph "PoP Internals"
        EDGE --> TLS[TLS Termination]
        EDGE --> WAF[WAF/Bot Mitigation]
        EDGE --> COMPRESS[Compression<br/>Brotli, Zstd, gzip]
        EDGE --> IMG_OPT[Image Optimization<br/>WebP, AVIF, Resize]
    end
```

### Request Flow (Cache HIT vs MISS)

| Step | Cache HIT | Cache MISS |
|------|-----------|------------|
| 1 | DNS → Anycast PoP IP | DNS → Anycast PoP IP |
| 2 | TLS handshake at edge | TLS handshake at edge |
| 3 | **Cache lookup: HIT** | **Cache lookup: MISS** |
| 4 | Serve from RAM/SSD | Request → Origin Shield |
| 5 | Response to client | Origin Shield → Origin |
| 6 | | Origin → Origin Shield → Edge → Client |
| **Latency** | **~5–20 ms** | **~50–300 ms** |

---

## CDN Topologies

### 1. Traditional Push/Pull CDN
- **Pull (Origin Pull)**: Edge fetches on demand (most common)
- **Push**: Customer uploads to CDN (rare, for static sites)

### 2. Origin Shield / Mid-Tier
```mermaid
graph LR
    EDGE1[Edge PoP 1] --> SHIELD[Origin Shield<br/>(Regional)]
    EDGE2[Edge PoP 2] --> SHIELD
    EDGE3[Edge PoP 3] --> SHIELD
    SHIELD --> ORIGIN[Origin Server]
```
- **Purpose**: Collapse multiple edge requests into single origin request
- **Reduces**: Origin load, connection churn, TLS handshakes
- **Placement**: Near origin (same region) or major IXP

### 3. Multi-CDN Architecture
```mermaid
graph TB
    DNS[Multi-CDN DNS<br/>or Client-Side] --> CDN_A[CDN A: Cloudflare]
    DNS --> CDN_B[CDN B: Fastly]
    DNS --> CDN_C[CDN C: AWS CloudFront]
    CDN_A --> ORIGIN
    CDN_B --> ORIGIN
    CDN_C --> ORIGIN
```
- **Strategies**: DNS-based (Geo, latency), Client-side (RUM), Hybrid
- **Benefits**: Resilience, cost optimization, feature coverage

---

## Caching Mechanics

### Cache Key Construction
```
Cache Key = Host + Path + Query Params (normalized) + Headers (Vary)
```

### Standard Cache Headers

| Header | Purpose | Example |
|--------|---------|---------|
| `Cache-Control` | Primary caching directive | `public, max-age=3600, stale-while-revalidate=86400` |
| `ETag` | Validator for conditional requests | `"abc123-deadbeef"` |
| `Last-Modified` | Timestamp validator | `Wed, 01 Jan 2027 12:00:00 GMT` |
| `Vary` | Secondary cache keys | `Accept-Encoding, Accept` |
| `Age` | Time in cache (seconds) | `Age: 1800` |
| `X-Cache` | Debug: HIT/MISS/EXPIRED | `X-Cache: HIT` |

### Cache-Control Directives

```mermaid
graph TB
    subgraph "Response Directives"
        PUB[public] --> SHARED[Shared caches<br/>CDN, proxies]
        PRI[private] --> USER_ONLY[User agent only<br/>No CDN caching]
        MAX[max-age=N] --> TTL[Fresh for N seconds]
        SWR[stale-while-revalidate=N] --> SERVE_STALE[Serve stale while<br/>revalidating async]
        SWC[stale-if-error=N] --> SERVE_ERR[Serve stale on<br/>origin error]
        NOC[no-cache] --> VALIDATE[Must revalidate<br/>before use]
        NOS[no-store] --> NO_CACHE[Must not store<br/>anywhere]
    end

    subgraph "Request Directives"
        NC[no-cache] --> FORCE_VAL[Force revalidation]
        NS[no-store] --> FORCE_NOSTORE[Force no-store]
        MAX_A[max-age=0] --> FORCE_REFRESH[Force refresh]
        MIN_F[min-fresh=N] --> REQUIRE_FRESH[Require N sec freshness]
    end
```

---

## Modern CDN Capabilities

### Edge Compute / Serverless
| Platform | Runtime | Use Cases |
|----------|---------|-----------|
| **Cloudflare Workers** | V8 Isolates (JS/WASM) | Auth, A/B testing, redirects, aggregation |
| **Fastly Compute@Edge** | WASM (Rust, JS, Go) | Image processing, auth, logging |
| **AWS CloudFront Functions** | JS (restricted) | Header manipulation, auth |
| **Akamai EdgeWorkers** | JS | Personalization, API orchestration |

### Image & Media Optimization
- **Automatic format selection**: WebP, AVIF, JPEG-XL based on `Accept`
- **On-the-fly resizing**: `/image.jpg?width=800&quality=80&format=auto`
- **Video**: Segmented streaming (HLS/DASH), thumbnail generation

### Security Features
| Feature | Description |
|---------|-------------|
| **WAF** | OWASP Top 10 rules, custom rulesets, rate limiting |
| **Bot Management** | Behavioral analysis, challenge pages, ML classification |
| **DDoS Mitigation** | L3/L4 volumetric absorption, L7 challenge |
| **TLS/SSL** | Automated certs (Let's Encrypt), custom certs, HTTP/3 |

### Observability
- **Real User Monitoring (RUM)**: Core Web Vitals from actual visitors
- **Synthetic Monitoring**: Global checkpoint testing
- **Logs**: Structured JSON, streaming to SIEM (Splunk, Datadog, Elastic)
- **Metrics**: Cache hit ratio, latency percentiles, error rates, bandwidth

---

## CDN Performance Metrics

| Metric | Target | Measurement |
|--------|--------|-------------|
| **Cache Hit Ratio** | > 90% (static), > 70% (dynamic) | `(hits / (hits + misses)) × 100` |
| **Time to First Byte (TTFB)** | < 100 ms (edge), < 50 ms (cache hit) | From client request to first byte |
| **Edge Latency (P99)** | < 50 ms | PoP to client RTT |
| **Origin Offload** | > 95% | `(1 - origin_requests / edge_requests)` |
| **Purge Latency** | < 5 sec (global) | Time to invalidate globally |
| **Availability** | 99.99%+ | SLA-backed |

---

## Major CDN Providers Comparison (2024)

| Provider | PoPs | TLS/HTTP/3 | Edge Compute | Strengths |
|----------|------|------------|--------------|-----------|
| **Cloudflare** | 300+ | ✅ Full | Workers (V8) | Free tier, security, developer experience |
| **Fastly** | 70+ | ✅ Full | Compute@Edge (WASM) | Real-time purge, VCL control, observability |
| **Akamai** | 4000+ | ✅ Full | EdgeWorkers | Enterprise scale, media delivery, China |
| **AWS CloudFront** | 500+ | ✅ Full | Functions / Lambda@Edge | AWS integration, pricing model |
| **Google Cloud CDN** | 100+ | ✅ Full | Cloud Run (sidecar) | GCP integration, Anycast premium tier |
| **Azure CDN** | 100+ | ✅ Full | Functions | Microsoft ecosystem |
| **Bunny.net** | 100+ | ✅ Full | Edge Rules | Cost-effective, simple API |

---

## CDN Implementation Checklist

- [ ] **Origin Configuration**: Proper `Cache-Control`, `ETag`, `Vary` headers
- [ ] **Cache Hierarchy**: Origin Shield deployed for high-traffic origins
- [ ] **Cache Keys**: Normalize query params, handle `Vary` correctly
- [ ] **TLS**: HTTP/2 + HTTP/3 enabled, modern cipher suites
- [ ] **Compression**: Brotli + Zstd + gzip, automatic negotiation
- [ ] **Image Optimization**: On-the-fly resize, format conversion
- [ ] **Purge Strategy**: Instant purge API, tag-based invalidation
- [ ] **Security**: WAF rules, rate limiting, bot management
- [ ] **Observability**: RUM + synthetic monitoring, log streaming
- [ ] **Multi-CDN**: DNS or client-side failover for critical paths
- [ ] **Cost Monitoring**: Bandwidth + request costs, origin egress savings

---

## Common Pitfalls

| Pitfall | Impact | Fix |
|---------|--------|-----|
| **No `Cache-Control`** | Everything uncacheable | Set explicit headers at origin |
| **`Vary: *` or `User-Agent`** | Cache fragmentation | Use `Vary: Accept-Encoding` only |
| **Missing Origin Shield** | Origin overload on cache miss | Deploy regional shield PoP |
| **Long TTL without purge** | Stale content served | Implement tag-based instant purge |
| **Cookie on static assets** | Prevents caching | Strip cookies for static paths |
| **No HTTP/3** | Higher latency on lossy networks | Enable QUIC/HTTP/3 at edge |

---

## Further Reading

- **RFC 9111** — HTTP Caching (obsoletes RFC 7234)
- **RFC 5861** — `stale-while-revalidate`, `stale-if-error`
- **RFC 9217** — HTTP Cache Groups (cache-tag invalidation)
- **Nygren et al.** — "The Akamai Network: A Platform for High-Performance Internet Applications" (2010)
- **CDN Planet** — <https://cdnplanet.com> (CDN comparison, guides)
- **WebPageTest** — <https://webpagetest.org> (CDN performance testing)

---

## Summary

| Concept | Key Takeaway |
|---------|--------------|
| **Anycast** | Single IP, routes to nearest PoP |
| **Cache Hit** | Sub-20ms latency, serves from RAM/SSD |
| **Origin Shield** | Collapses edge→origin traffic, protects origin |
| **Edge Compute** | Run code at PoP (Workers, WASM, Lambda@Edge) |
| **Purge/Invalidation** | Tag-based, <5s global propagation |
| **Multi-CDN** | Resilience + performance optimization |
| **Metrics** | Hit ratio >90%, TTFB <100ms, 99.99% availability |

---

*Previous: [02. Autonomous Systems & Peering](../02-autonomous-systems-peering/README.md) | Next: [04. DNS Infrastructure at Scale](../04-dns-infrastructure-scale/README.md)*