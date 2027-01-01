# Module 15: Modern Internet Architecture — CDNs, IXPs, BGP & Global Scale

> **"The Internet is a network of networks, held together by trust, economics, and BGP."**

---

## 📖 Module Overview

This module explores the **architecture of the global Internet** — the systems, protocols, and economics that connect billions of devices. We'll cover CDNs, DNS at scale, anycast, Internet Exchange Points (IXPs), BGP communities, RPKI, peering vs transit, and the infrastructure that makes the modern web fast and resilient.

**Estimated Study Time:** 8–12 hours

---

## 🎯 Learning Objectives

| Objective | Description |
|-----------|-------------|
| **Understand CDN architecture** | Edge caching, request routing, purge, shielding, video delivery |
| **Master DNS at scale** | Anycast, GeoDNS, EDNS Client Subnet, DNSSEC, DoH/DoT |
| **Analyze BGP in the wild** | Peering, transit, communities, route servers, RPKI/ROA |
| **Navigate IXP ecosystems** | Public vs private peering, route servers, MANRS |
| **Design for resilience** | Multi-CDN, multi-cloud, failure domains, capacity planning |

---

## 📋 Prerequisites

| Requirement | Status |
|-------------|--------|
| **Module 05: Network Layer** | ✅ Required (IP, BGP basics) |
| **Module 06: Routing** | ✅ Required (BGP deep dive) |
| **Module 08: Application Layer** | ✅ Required (HTTP, DNS, TLS) |
| **Module 14: Cloud Networking** | ✅ Helpful (cloud provider networks) |

> **Previous Module:** [Module 14: Virtualization & Cloud Networking](../14-virtualization-and-cloud-networking/README.md)  
> **Next Module:** [Module 16: Advanced Networking](../16-advanced-networking/README.md)

---

## 📚 Detailed Table of Contents

### 15.1 CDN (Content Delivery Network) Architecture

#### CDN Components
```
Origin (Source of Truth)
    │
    ├── Shield POPs (Mid-tier cache, reduces origin load)
    │
    └── Edge POPs (Global, last-mile cache)
          │
          ├── Cache (SSD/NVMe, RAM for hot objects)
          ├── Request Router (DNS, Anycast, HTTP redirect)
          ├── TLS Termination (Certificates, OCSP Stapling)
          ├── WAF / DDoS Protection
          └── Edge Compute (Workers, Lambda@Edge, Cloudflare Workers)
```

#### Request Routing Methods
| Method | Mechanism | Pros | Cons |
|--------|-----------|------|------|
| **DNS-based (GeoDNS)** | DNS returns nearest edge IP | Simple, client-transparent | TTL caching, coarse granularity |
| **Anycast** | Same IP announced from multiple POPs | Automatic failover, optimal path | Hard to debug, asymmetric paths |
| **HTTP Redirect** | 302 to optimal edge | Fine-grained, real-time | Extra RTT, breaks caching |
| **Client-side (SDK)** | Client measures, selects | Most accurate | Requires app integration |

#### Cache Hierarchy & Invalidation
```
Tier 1: Edge Cache (TTL: seconds-minutes)
  │
  ├── Tier 2: Regional/Shield Cache (TTL: minutes-hours)
  │     │
  │     └── Tier 3: Origin (Authoritative)
  │
Invalidation:
  - Purge API (instant, per URL, tag, prefix)
  - TTL expiration (passive)
  - Stale-while-revalidate (RFC 5861) — serve stale while fetching fresh
  - Cache-Tag / Surrogate-Key — bulk invalidation by content ID
```

#### Video Delivery
| Technology | Description |
|------------|-------------|
| **HLS** (HTTP Live Streaming) | Apple, .m3u8 playlists, .ts segments |
| **DASH** (Dynamic Adaptive Streaming over HTTP) | ISO standard, .mpd manifest, segmented |
| **CMAF** (Common Media Application Format) | Unified HLS+DASH, fMP4 segments |
| **Low-Latency HLS/DASH** | Chunked transfer, shorter segments (1-2s) |
| **WebRTC** | Sub-second, P2P or SFU, for interactive |

### 15.2 DNS at Internet Scale

#### Root Zone & TLDs
```
Root (.) → 13 logical root server clusters (A-M)
    │
    ├── gTLDs (.com, .net, .org, .io, .dev, .app, etc.) — ICANN contracted
    ├── ccTLDs (.us, .uk, .de, .jp, .cn, etc.) — National registries
    └── New gTLDs (2012+ round: .xyz, .online, .shop, etc.)
```

#### Anycast DNS
```
Authoritative NS (e.g., ns1.example.com) → Multiple IPs announced via BGP from multiple POPs
Client query → Nearest POP (BGP path selection)
POP answers from local cache or queries upstream
```
**Challenges**: 
- Asymmetric paths (query to POP A, response from POP B)
- State synchronization (zone transfers, NOTIFY)
- DDoS resilience (anycast distributes attack)

#### EDNS Client Subnet (ECS) — RFC 7871
```
Client Resolver → Authoritative:
  EDNS0 Option: Client Subnet (e.g., 192.0.2.0/24)
  
Authoritative Response:
  Scope: /24 (IPv4) or /56 (IPv6) — cacheable for that prefix
  ECS Option in response (echoes client subnet)
```
**Privacy**: Reveals client /24 to authoritative; DoH/DoT hides from network but not resolver.

#### DNSSEC (RFC 4033/4034/4035)
```
Chain of Trust:
  Root KSK (Key Signing Key) → Root ZSK (Zone Signing Key)
    → .com KSK → .com ZSK
      → example.com KSK → example.com ZSK
        → A/AAAA/MX/TXT records (signed with ZSK)

Record Types:
  DNSKEY: Public key
  DS: Delegation Signer (hash of child KSK) — in parent zone
  RRSIG: Signature over RRset
  NSEC/NSEC3: Authenticated denial of existence
```

### 15.3 BGP in the Global Internet

#### Peering vs Transit
| Relationship | Description | Payment |
|--------------|-------------|---------|
| **Transit** (Customer → Provider) | Provider carries customer's routes to Internet | Customer pays provider |
| **Peering** (Peer ↔ Peer) | Exchange only each other's customer routes | Settlement-free (usually) |
| **Paid Peering** | Peering with payment | One pays other |

#### BGP Communities (Standard + Large + Extended)
| Community | Value | Meaning |
|-----------|-------|---------|
| **NO_EXPORT** | 0xFFFFFF01 | Don't advertise to eBGP peers |
| **NO_ADVERTISE** | 0xFFFFFF02 | Don't advertise to any peer |
| **NO_EXPORT_SUBCONFED** | 0xFFFFFF03 | Don't advertise outside confederation |
| **BLACKHOLE** | 65535:666 | Trigger RTBH (Remote Triggered Black Hole) |
| **Large Communities** | AS:func:param | 96-bit (RFC 8092) — flexible |

**Typical Peering Policy Communities**:
```
Customer → Provider: 64500:100 (Customer route)
Peer → Provider:     64500:200 (Peer route)
Transit → Provider:  64500:300 (Transit route)
Prepend 1x:          64500:1001
Prepend 2x:          64500:1002
Blackhole:           64500:666
```

#### Route Servers (IXP)
```
IXP Route Server (BGP speaker, non-forwarding)
    │
    ├── Peer A ←→ RS (multihop BGP)
    ├── Peer B ←→ RS
    ├── Peer C ←→ RS
    └── Peer N ←→ RS
    
Benefits: 
  - Reduces mesh (N peers → N sessions vs N×(N-1)/2)
  - Policy enforcement (IRRDB, RPKI, max-prefix)
  - Optional: RS does NOT forward traffic (only control plane)
```

#### RPKI (Resource PKI) — RFC 6480, 6482, 6811
```
Trust Anchor (RIR: ARIN, RIPE, APNIC, LACNIC, AFRINIC)
    │
    ├── CA Certificate (per RIR)
    │
    └── ROA (Route Origin Authorization)
          Prefix: 192.0.2.0/24
          Max Length: /24
          Origin AS: 64500
          
Validation States:
  VALID:     ROA matches prefix + origin AS
  INVALID:   Prefix hijack (wrong AS) or more specific than max-length
  NOTFOUND:  No ROA (default: accept, but can drop)
```

**ROV (Route Origin Validation)**:
```
Router (RPKI Validator client) → RPKI Cache (RTR protocol, RFC 8210)
    → Import ROAs → Validate BGP updates → Reject INVALID
```

### 15.4 Internet Exchange Points (IXPs)

#### IXP Architecture
```
Physical: Ethernet switch fabric (often multiple for redundancy)
Logical:  Route Servers (optional), Bilateral BGP sessions

Member Connection:
  - 1G/10G/100G/400G ports
  - MACsec (optional, growing)
  - Port fees + membership dues
```

#### Major IXPs (by Peak Traffic)
| IXP | Location | Peak Traffic | Members |
|-----|----------|--------------|---------|
| **DE-CIX Frankfurt** | Germany | 15+ Tbps | 1000+ |
| **AMS-IX** | Amsterdam | 10+ Tbps | 900+ |
| **LINX** | London | 5+ Tbps | 900+ |
| **Equinix IX** | Global (NY, DC, SV, LA, etc.) | 10+ Tbps total | 2000+ |
| **NYIIX** | New York | 3+ Tbps | 500+ |
| **JPNAP** | Tokyo | 2+ Tbps | 200+ |

#### MANRS (Mutually Agreed Norms for Routing Security)
```
Four Actions:
1. Filtering: Prevent incorrect routing info (prefix, AS path)
2. Anti-spoofing: uRPF, ACLs (BCP 38 / RFC 2827)
3. Coordination: Maintain contact info (PeeringDB, IRR)
4. Global Validation: RPKI/ROV deployment
```

### 15.5 Internet Resilience & Measurement

#### Anycast Services (Beyond DNS)
| Service | Examples | Benefit |
|---------|----------|---------|
| **DNS** | Root, TLD, major resolvers (8.8.8.8, 1.1.1.1) | Latency, DDoS resilience |
| **CDN** | Cloudflare, Fastly, CloudFront | Automatic nearest edge |
| **NTP** | pool.ntp.org, Google NTP | Time sync resilience |
| **RPKI Validators** | Multiple instances | Validation availability |
| **Certificate Transparency** | Log servers | Log availability |

#### Internet Measurement Platforms
| Platform | What It Measures | Access |
|----------|------------------|--------|
| **RIPE Atlas** | Ping, traceroute, DNS, TLS, NTP from 10k+ probes | API, credits |
| **CAIDA Ark** | Topology (traceroute), AS relationships | Data access |
| **M-Lab** | Throughput (NDT), latency, traceroute | BigQuery, API |
| **Cloudflare Radar** | BGP, DNS, traffic, attacks | Dashboard, API |
| **Kentik / ThousandEyes** | Synthetic + real-user (commercial) | SaaS |

#### BGP Monitoring
```
Tools:
  - BGPStream (CAIDA) — Real-time + historical BGP data
  - RIPE RIS — RIS raw data (MRT dumps)
  - RouteViews — Oregon, Lincoln, etc. collectors
  - BGPalerter — Alert on hijacks, leaks, RPKI invalid
  - Cloudflare Radar / BGPView — Visualization
```

### 15.6 Peering Strategy & Economics

#### Peering Decision Framework
```
Peer if:
  - Traffic volume > threshold (e.g., 1 Gbps sustained)
  - Mutual benefit (balanced traffic ratios)
  - Geographic proximity (same IXP, metro)
  - Complementary networks (eyeball ↔ content)

Don't peer if:
  - Traffic highly asymmetric (content → eyeball only)
  - Competitive conflict
  - Operational risk (unstable, no NOC)
```

#### PeeringDB (peeringdb.com)
```
Entry includes:
  - ASN, Network Name, Website
  - Peering Policy (Open, Selective, Restrictive)
  - IXP Presence (Facility, Port Speed, IPv4/IPv6)
  - Contact (NOC, Peering, Abuse)
  - Traffic Profile (Ratios, Geographic scope)
```

### 15.7 Modern Internet Challenges

#### BGP Security Gaps
| Issue | Current State | Mitigation |
|-------|---------------|------------|
| **Route Leaks** | Accidental re-announcement | RFC 9234 (BGP Roles), ASPA |
| **Hijacks** | Malicious origin | RPKI ROV (adoption ~50% of prefixes) |
| **Path Validation** | Not deployed | BGPsec (RFC 8205) — minimal adoption |
| **ASPA** (Autonomous System Provider Authorization) | RFC 9234 | Validates provider-customer relationships |

#### DNS Centralization
```
Risk: Few resolvers (Google, Cloudflare, Quad9, ISPs) see most queries
Mitigation: DoH/DoT (encryption), Oblivious DoH (ODoH), local resolvers
```

#### IPv6 Adoption
```
Current: ~40-50% of Google users (varies by country)
Barriers: Legacy equipment, NAT comfort, dual-stack complexity
Drivers: IPv4 exhaustion, mobile (464XLAT), cloud, IoT
```

#### Concentration Risk
```
CDN: Top 4 (Cloudflare, Akamai, Fastly, CloudFront) = majority of traffic
DNS: Top 4 resolvers = majority of queries
Cloud: Top 3 (AWS, Azure, GCP) = majority of new workloads
Risk: Single point of failure, policy control, regulatory capture
```

### 15.8 Designing for the Global Internet

#### Multi-CDN Strategy
```
DNS → Cedexis / NS1 / Akamai Edge DNS → Weighted by:
  - Real-user performance (RUM)
  - Synthetic monitoring
  - Cost optimization
  - Geographic failover
```

#### Multi-Homing & Traffic Engineering
```
Announce prefixes:
  - To Transit: Full routes + communities for TE
  - To Peers: Customer routes only + selective communities
  - To IXP RS: Same as peers
  
Inbound TE:
  - AS_PATH prepend (less preferred path)
  - MED (if same upstream)
  - Community signaling (provider-specific)
  
Outbound TE:
  - Local Preference
  - BGP Communities → Provider actions
  - No-export / no-peer communities
```

#### Disaster Recovery
```
- Multiple transit providers (diverse POPs)
- Multiple IXPs (different metros)
- RPKI ROAs for all prefixes
- IRRDB registration (RADB, ALTDB)
- PeeringDB entry current
- Runbooks for: hijack, leak, DDoS, transit failure
```

### 15.9 Common Misconceptions
| Misconception | Reality |
|---------------|---------|
| "BGP finds the shortest path" | BGP finds *policy-compliant* path; AS_PATH length is one factor |
| "Anycast = load balancing" | Anycast = nearest (by BGP); load balancing is a side effect |
| "CDN = just caching" | CDN = TLS termination, WAF, DDoS, edge compute, video packaging |
| "RPKI solves all BGP security" | RPKI = origin validation only; path validation (BGPsec) not deployed |
| "Peering is free" | Peering = settlement-free; but ports, colocation, engineering cost money |
| "The Internet is decentralized" | Increasingly concentrated at CDN, DNS, Cloud, Transit layers |

---

## 📖 Key RFCs & References

| RFC | Title | Relevance |
|-----|-------|-----------|
| [RFC 7871](https://www.rfc-editor.org/rfc/rfc7871) | EDNS Client Subnet | DNS geolocation |
| [RFC 4033/4034/4035](https://www.rfc-editor.org/rfc/rfc4033) | DNSSEC | DNS security |
| [RFC 6480](https://www.rfc-editor.org/rfc/rfc6480) | RPKI | Resource PKI |
| [RFC 6811](https://www.rfc-editor.org/rfc/rfc6811) | RPKI ROV | Route Origin Validation |
| [RFC 8210](https://www.rfc-editor.org/rfc/rfc8210) | RTR Protocol | RPKI to router |
| [RFC 8092](https://www.rfc-editor.org/rfc/rfc8092) | Large Communities | BGP policy signaling |
| [RFC 9234](https://www.rfc-editor.org/rfc/rfc9234) | BGP Roles / ASPA | Provider-customer validation |
| [RFC 5861](https://www.rfc-editor.org/rfc/rfc5861) | Stale-While-Revalidate | Cache extension |

---

## 🧪 Hands-On Exercises

### Exercise 1: BGP Route Analysis
```bash
# RIPE RIS / RouteViews data
bgpstream --project ris --collector rrc00 --start-time "2024-01-01 00:00" --end-time "2024-01-01 01:00" --filter "prefix 192.0.2.0/24"
# Or use: bgpalerter for real-time alerts
docker run -d --name bgpalerter -v $(pwd)/config.yml:/config.yml ntnoob/bgpalerter
```

### Exercise 2: DNS Anycast Measurement
```bash
# RIPE Atlas: Measure DNS resolver from 100 probes
# API: https://atlas.ripe.net/api/v2/measurements/
# Query: dig @1.1.1.1 example.com +subnet=192.0.2.0/24
# Compare: Response IP, latency, ECS scope from different vantage points
```

### Exercise 3: CDN Performance Comparison
```bash
# Test multiple CDNs for same content
for cdn in cloudflare fastly cloudfront akamai; do
  curl -w "@curl-format.txt" -o /dev/null -s "https://${cdn}.example.com/video.m3u8"
done
# curl-format.txt: time_namelookup, time_connect, time_appconnect, time_starttransfer, time_total
```

### Exercise 4: RPKI Validation Check
```bash
# Check ROA for your prefix
whois -h whois.rpki.net "192.0.2.0/24"
# Or: RPKI Validator (Routinator, OctoRPKI)
routinator vrps -f csv > vrps.csv
# Validate BGP feed against VRPs
bgpq4 -l my-peer -A -R vrps.csv
```

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| *The Internet Peering Playbook* (William Norton) | Book | Peering strategy, economics |
| *BGP Design and Implementation* (Zhang et al.) | Book | BGP in practice |
| *Content Delivery Networks* (Kaufman et al.) | Book | CDN architecture |
| *DNS and BIND* (Liu & Albitz) | Book | DNS operations |

---

## ✅ Module Completion Checklist

- [ ] Can design CDN architecture with shield/edge tiers, purge, video delivery
- [ ] Can explain DNS anycast, ECS, DNSSEC validation chain
- [ ] Can apply BGP communities for peering/transit policy
- [ ] Can configure RPKI ROV on a router
- [ ] Can analyze IXP peering strategy using PeeringDB
- [ ] Can design multi-CDN, multi-homed Internet connectivity
- [ ] Can use RIPE Atlas / BGPStream for Internet measurement
- [ ] Completed all four hands-on exercises

---

## 🔗 Navigation

| Previous | Next |
|----------|------|
| [Module 14: Virtualization & Cloud Networking](../14-virtualization-and-cloud-networking/README.md) | [Module 16: Advanced Networking](../16-advanced-networking/README.md) |

---

## 🔗 Cross-References

| Topic | Related Modules | Connection |
|-------|----------------|------------|
| CDN Architecture (Edge, Shield, Origin, Video) | [Module 08](../08-application-layer/README.md#106-http-evolution), [Module 12](../12-network-performance/README.md#125-application-layer-performance), [Module 14](../14-virtualization-and-cloud-networking/README.md#144-cloud-provider-networking) | HTTP/2/3 → HTTP performance → Cloud CDN |
| DNS at Scale (Anycast, ECS, DNSSEC) | [Module 05](../05-network-layer/README.md#0534-ip-forwarding), [Module 08](../08-application-layer/README.md#081-dns-domain-name-system), [Module 12](../12-network-performance/README.md#127-measurement-methodologies) | IP anycast → DNS deep dive → DNS measurement |
| BGP in the Global Internet (Peering, Communities, RPKI) | [Module 06](../06-routing/README.md#0620-bgp), [Module 09](../09-network-security/README.md#099-secure-routing), [Module 14](../14-virtualization-and-cloud-networking/README.md#144-cloud-provider-networking) | BGP deep dive → Secure routing → Cloud BGP |
| Internet Exchange Points (IXPs, MANRS) | [Module 06](../06-routing/README.md#0621-autonomous-systems), [Module 09](../09-network-security/README.md#099-secure-routing), [Module 11](../11-network-devices-and-infrastructure/README.md#119-data-center-fabric-design) | AS concepts → RPKI → DC fabric |
| Internet Resilience & Measurement (RIPE Atlas, BGPStream) | [Module 12](../12-network-performance/README.md#127-measurement-methodologies), [Module 13](../13-network-management-and-troubleshooting/README.md#132-monitoring-stack-architecture), [Module 16](../16-advanced-networking/README.md#10-in-band-network-telemetry) | Performance measurement → Monitoring → INT |
| Peering Strategy & Economics (PeeringDB, Transit) | [Module 06](../06-routing/README.md#0622-interior-gateway-protocols-igp), [Module 11](../11-network-devices-and-infrastructure/README.md#119-data-center-fabric-design), [Module 14](../14-virtualization-and-cloud-networking/README.md#144-cloud-provider-networking) | IGP/EGP → DC fabric → Cloud transit |
| Modern Internet Challenges (BGP Security, IPv6, Concentration) | [Module 09](../09-network-security/README.md#0915-emerging-threats), [Module 05](../05-network-layer/README.md#0530-ipv4-vs-ipv6), [Module 17](../17-emerging-networking/README.md#176-6g--beyond) | Emerging threats → IPv6 → 6G |

---



> **"The Internet works because networks agree to connect. The protocols are just the language of that agreement."**

*Next: We explore Advanced Networking — MPLS, Segment Routing, P4, eBPF, DPDK, Linux kernel networking, and the cutting edge of packet processing.*