# 08. Web Performance & Core Web Vitals

[Home](../../README.md) > [Module 15](../README.md) > Web Performance & Core Web Vitals

---

## Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [07. Internet Governance](../07-internet-governance/README.md) | [Module 15: Modern Internet Architecture](../README.md) | [09. Privacy on the Internet](../09-privacy-on-internet/README.md) |

## Related Topics

- [Module 07: QUIC & HTTP/3](../../07-quic-http3/README.md) — Transport protocols, 0-RTT, connection migration
- [Module 08: HTTP & Web Protocols — HTTP Caching](../../08-http-web-protocols/04-http-caching/README.md) — Cache-Control, stale-while-revalidate
- [Module 11: Data Center & IXP Infrastructure — Load Balancers](../../11-data-center-ixp-infrastructure/03-load-balancers/README.md) — L7 optimization, TLS termination
- [Module 12: Network Performance & Optimization](../../12-network-performance-optimization/README.md) — Latency, throughput, benchmarking methodology

---

## Overview

Web performance is the discipline of making web applications fast, reliable, and delightful. **Core Web Vitals** (CWV) are Google's standardized metrics for user experience, now a ranking signal and industry standard. This topic covers the metrics, measurement, optimization techniques, and the network-layer foundations that enable fast web experiences.

---

## Core Web Vitals (2024)

### The Three Pillars

```mermaid
graph TB
    subgraph "LCP: Largest Contentful Paint"
        LCP_DEF[Loading Performance]
        LCP_METRIC[Time to render<br/>largest content element]
        LCP_GOOD[Good: ≤ 2.5s]
        LCP_NEEDS[Needs Improvement: ≤ 4.0s]
        LCP_POOR[Poor: > 4.0s]
    end

    subgraph "INP: Interaction to Next Paint"
        INP_DEF[Interactivity / Responsiveness]
        INP_METRIC[Latency of all<br/>click/tap/key interactions]
        INP_GOOD[Good: ≤ 200ms]
        INP_NEEDS[Needs Improvement: ≤ 500ms]
        INP_POOR[Poor: > 500ms]
    end

    subgraph "CLS: Cumulative Layout Shift"
        CLS_DEF[Visual Stability]
        CLS_METRIC[Sum of unexpected<br/>layout shift scores]
        CLS_GOOD[Good: ≤ 0.1]
        CLS_NEEDS[Needs Improvement: ≤ 0.25]
        CLS_POOR[Poor: > 0.25]
    end
```

### Thresholds Summary

| Metric | Good | Needs Improvement | Poor | Percentile |
|--------|------|-------------------|------|------------|
| **LCP** | ≤ 2.5 s | ≤ 4.0 s | > 4.0 s | 75th (p75) |
| **INP** | ≤ 200 ms | ≤ 500 ms | > 500 ms | 75th (p75) |
| **CLS** | ≤ 0.1 | ≤ 0.25 | > 0.25 | 75th (p75) |

> **Note**: INP replaced FID (First Input Delay) in March 2024. INP measures *all* interactions, not just the first.

---

## Network-Layer Contributors to CWV

### LCP: Network Critical Path

```mermaid
graph LR
    DNS[DNS Lookup] --> TCP[TCP Connect]
    TCP --> TLS[TLS Handshake]
    TLS --> TTFB[TTFB<br/>Server Response]
    TTFB --> HTML[HTML Download]
    HTML --> CRITICAL[Critical CSS/JS<br/>Blocking Resources]
    CRITICAL --> LCP_ELEM[LCP Element<br/>Image, Text, Video]
    LCP_ELEM --> LCP_RENDER[LCP Render]
```

| Network Factor | Impact on LCP | Optimization |
|----------------|---------------|--------------|
| **DNS Latency** | Adds to TTFB | DoH/DoT, prefetch, local resolver |
| **TCP/TLS Round-trips** | 1-3 RTTs before request | HTTP/3 (0-RTT), TLS 1.3, connection pooling |
| **TTFB** | Direct delay | Edge compute, caching, origin shield |
| **Resource Size** | Download time | Compression (Brotli/Zstd), minification |
| **Render-blocking** | Delays LCP element | Critical CSS inline, async/defer JS |

### INP: Interaction Latency

| Network Factor | Impact | Optimization |
|----------------|--------|--------------|
| **RTT to API** | Each fetch = 1 RTT min | Edge functions, prefetch, speculative load |
| **Connection Reuse** | New connection = TLS handshake | Keep-alive, HTTP/2/3 multiplexing |
| **Server Processing** | Blocking main thread | Streaming responses, Web Workers |
| **Priority** | Low-priority blocks high | `fetchpriority`, `Priority Hints` |

### CLS: Network-Induced Shifts

| Cause | Network Relation | Fix |
|-------|------------------|-----|
| **Late font load** | Font download blocks text | `font-display: optional`, preload |
| **Image without dimensions** | Layout shift on load | `width`/`height` or `aspect-ratio` |
| **Dynamic ads/embeds** | Async insert shifts content | Reserve space, `min-height` |
| **Skeleton → Content** | Slow API response | Stream HTML, prioritize above-fold |

---

## Modern Protocol Stack for Performance

```mermaid
graph TB
    APP[Application<br/>HTML, JS, CSS, Images] --> H3[HTTP/3<br/>QUIC]
    APP --> H2[HTTP/2<br/>Multiplexing, Push]
    APP --> H1[HTTP/1.1<br/>Pipelining (broken)]

    H3 --> QUIC[QUIC<br/>UDP, 0-RTT, Migration]
    H2 --> TLS12[TLS 1.2/1.3<br/>TCP]
    H1 --> TLS12

    QUIC --> UDP[UDP<br/>Kernel Bypass: XDP/AF_XDP]
    TLS12 --> TCP[TCP<br/>BBR, Cubic]
```

### Protocol Comparison for Web

| Feature | HTTP/1.1 | HTTP/2 | HTTP/3 |
|---------|----------|--------|--------|
| **Multiplexing** | ❌ (pipelining broken) | ✅ Single TCP | ✅ Native (streams) |
| **Head-of-Line Blocking** | Request-level | Connection-level | ❌ Eliminated |
| **0-RTT** | ❌ | ❌ | ✅ (QUIC) |
| **Connection Migration** | ❌ | ❌ | ✅ (CID) |
| **Header Compression** | ❌ | HPACK | QPACK |
| **Server Push** | ❌ | ✅ (deprecated) | ❌ (use 103 Early Hints) |
| **Prioritization** | ❌ | Dependency tree | Extensible (RFC 9218) |

---

## Optimization Techniques by Layer

### 1. Transport / Network Layer

| Technique | Protocol | Benefit |
|-----------|----------|---------|
| **HTTP/3 + QUIC** | QUIC | 0-RTT, no HOL blocking, migration |
| **TLS 1.3** | TLS | 1-RTT handshake, 0-RTT resumption |
| **TCP BBR** | TCP | Higher throughput, lower RTT under loss |
| **ECN** | TCP/QUIC | Congestion signaling without loss |
| **Anycast DNS/Edge** | DNS/HTTP | Nearest PoP, <10ms DNS, <50ms TTFB |
| **Early Hints (103)** | HTTP/2/3 | Preload critical resources before HTML |

### 2. Application Layer (HTML/CSS/JS)

```mermaid
graph TB
    HTML[HTML Response] --> STREAM[Streaming Render<br/>Transfer-Encoding: chunked]
    HTML --> HINTS[103 Early Hints<br/>Link: rel=preload]
    HTML --> CRITICAL[Critical CSS Inlined]
    HTML --> DEFER[Non-critical JS: defer/async]
    HTML --> PRIORITY[fetchpriority=high<br/>on LCP image]
    HTML --> PRELOAD[Preload Hero Image/Font]
```

| Technique | CWV Impact |
|-----------|------------|
| **Streaming SSR** | TTFB → LCP pipeline, no full HTML wait |
| **103 Early Hints** | Preconnect/preload before HTML arrives |
| **Critical CSS Inline** | Removes render-blocking CSS request |
| **`fetchpriority`** | Browser prioritizes LCP image |
| **`preload` + `as=image`** | Early discovery of LCP asset |
| **Font `display: optional`** | No layout swap, instant fallback |

### 3. Resource Optimization

| Asset | Optimization | Tools |
|-------|--------------|-------|
| **Images** | WebP/AVIF, responsive `srcset`, lazy-load | Sharp, ImageMagick, Cloudinary |
| **Fonts** | WOFF2, subset, `preload`, `display: optional` | FontTools, glyphhanger |
| **JS** | Code-split, tree-shake, minify, compress | esbuild, Rollup, terser |
| **CSS** | Critical inline, purge unused, minify | PostCSS, PurgeCSS, lightningcss |
| **Third-party** | Facade pattern, lazy-load, sandbox | Partytown, lazy-loading |

---

## Measurement & Monitoring

### Lab vs. Field Data

| Dimension | Lab (Synthetic) | Field (RUM) |
|-----------|-----------------|-------------|
| **Environment** | Controlled (device, network) | Real users, diverse conditions |
| **Tools** | Lighthouse, WebPageTest, Chrome DevTools | web-vitals.js, GA4, CrUX |
| **Use Case** | CI/CD regression, debugging | True user experience, ranking |
| **Metrics** | All CWV + diagnostics | CWV (p75), distributions |

### Key Tools

| Tool | Type | Strength |
|------|------|----------|
| **Lighthouse** | Lab | CI integration, comprehensive audits |
| **WebPageTest** | Lab | Global locations, connection simulation, video |
| **Chrome DevTools** | Lab | Detailed waterfall, performance panel |
| **CrUX (Chrome UX Report)** | Field | 75th percentile, origin/URL level, BigQuery |
| **web-vitals.js** | Field | Lightweight, sends to any endpoint |
| **PageSpeed Insights** | Hybrid | CrUX + Lighthouse, public API |

### Continuous Measurement Pipeline

```mermaid
graph LR
    CI[CI/CD Pipeline] --> LIGHTHOUSE[Lighthouse CI<br/>Budget Enforcement]
    CI --> WPT[WebPageTest<br/>Regression Detection]
    PROD[Production] --> RUM[web-vitals.js<br/>→ Analytics/BI]
    PROD --> CRUX[CrUX API<br/>Monthly Trends]
    LIGHTHOUSE --> ALERT[Alert on Regression]
    WPT --> ALERT
    RUM --> DASH[Dashboard:<br/>p75 Trends, Segments]
    CRUX --> DASH
```

---

## Performance Budgets

### Example Budget (E-commerce)

| Metric | Budget | Enforcement |
|--------|--------|-------------|
| **LCP** | ≤ 2.5 s (p75) | Lighthouse CI fail |
| **INP** | ≤ 200 ms (p75) | RUM alert |
| **CLS** | ≤ 0.1 (p75) | RUM alert |
| **Total JS** | ≤ 170 KB gzipped | Bundle analyzer |
| **Total CSS** | ≤ 50 KB gzipped | CI check |
| **Images** | ≤ 500 KB total | CI check |
| **Third-party** | ≤ 50 KB, ≤ 5 domains | Lighthouse audit |
| **TTFB** | ≤ 600 ms | Synthetic monitor |

---

## Advanced Topics

### Speculation Rules API (Navigation AI)
```html
<script type="speculationrules">
{
  "prefetch": [{
    "source": "document",
    "where": {"and": [
      {"href_matches": "/product/*"},
      {"not": {"href_matches": "*/cart*"}}
    ]}
  }]
}
</script>
```
- **Prefetch**: Fetch HTML in background (low priority)
- **Prerender**: Full render in background (high confidence)
- **Impact**: Near-instant navigation for predicted pages

### Priority Hints & Fetch Priority
```html
<!-- High priority: LCP image -->
<img src="hero.jpg" fetchpriority="high">

<!-- Low priority: Below-fold images -->
<img src="gallery.jpg" fetchpriority="low" loading="lazy">

<!-- Preload with priority -->
<link rel="preload" href="hero.jpg" as="image" fetchpriority="high">
```

### 103 Early Hints
```
HTTP/2 103 Early Hints
Link: </styles.css>; rel=preload; as=style
Link: </hero.jpg>; rel=preload; as=image
Link: </api/data>; rel=prefetch
```
- Sent *before* final response headers
- Enables preload/prefetch during server think-time

---

## Web Performance Checklist

- [ ] **Protocol**: HTTP/3 + QUIC enabled at edge/CDN
- [ ] **TLS**: TLS 1.3 with 0-RTT, session resumption
- [ ] **Compression**: Brotli + Zstd + gzip for all text
- [ ] **DNS**: DoH/DoT resolver, prefetch critical origins
- [ ] **Edge**: CDN with origin shield, edge compute for dynamic
- [ ] **HTML**: Streaming SSR, 103 Early Hints for critical assets
- [ ] **LCP**: Hero image preload, `fetchpriority=high`, explicit dimensions
- [ ] **Fonts**: WOFF2, subset, `font-display: optional`, preload
- [ ] **JS**: Code-split, defer non-critical, minimize main-thread work
- [ ] **CSS**: Critical inline, purge unused, avoid `@import`
- [ ] **Images**: WebP/AVIF, responsive `srcset`, lazy-load below fold
- [ ] **Third-party**: Audit, facade pattern, lazy-load, sandbox
- [ ] **Measurement**: Lighthouse CI, WebPageTest, RUM (web-vitals.js)
- [ ] **Budgets**: Defined, enforced in CI, alerted in production
- [ ] **CrUX**: Monitor monthly, segment by device/geo/connection

---

## Further Reading

- **Core Web Vitals** — <https://web.dev/vitals/> (Official Google docs)
- **web-vitals.js** — <https://github.com/GoogleChrome/web-vitals> (RUM library)
- **CrUX Dashboard** — <https://crux-dashboard.web.app/> (CrUX visualization)
- **Lighthouse CI** — <https://github.com/GoogleChrome/lighthouse-ci>
- **WebPageTest** — <https://www.webpagetest.org/> (Global synthetic testing)
- **HTTP/3 Explained** — <https://http3-explained.haxx.se/> (Daniel Stenberg)
- **RFC 9114** — HTTP/3
- **RFC 9218** — Extensible Prioritization Scheme for HTTP
- **W3C Navigation Timing Level 2** — Performance APIs
- **Speculation Rules API** — <https://github.com/WICG/navigation-api>

---

## Summary

| CWV | Network Levers | Application Levers |
|-----|----------------|-------------------|
| **LCP** | DNS, TCP/TLS RTT, TTFB, Edge caching | Preload, streaming SSR, critical CSS, fetchpriority |
| **INP** | RTT to APIs, connection reuse, priority | Web Workers, streaming, speculative loading |
| **CLS** | Font/image load timing | Dimensions, font-display, space reservation |

---

*Previous: [07. Internet Governance](../07-internet-governance/README.md) | Next: [09. Privacy on the Internet](../09-privacy-on-internet/README.md)*