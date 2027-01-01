# 08. DDoS Mitigation

> **Navigation:** [Home](../../../README.md) > [Module 09](../README.md) > **DDoS Mitigation**

---

## 🎯 Learning Objectives

- [ ] Classify DDoS attack vectors: volumetric, protocol, application layer
- [ ] Explain reflection/amplification mechanics and common vectors
- [ ] Design multi-layer DDoS defense: edge, scrubbing, application
- [ ] Configure rate limiting, SYN cookies, and challenge-response
- [ ] Integrate with CDN, cloud scrubbing, and BGP FlowSpec

---

## 🎯 DDoS Attack Taxonomy

| Layer | Attack Type | Mechanism | Example Vectors | Mitigation Focus |
|-------|-------------|-----------|-----------------|------------------|
| **L3/L4 Volumetric** | Flood | Saturate bandwidth | UDP flood, ICMP flood, IP fragment | Scrubbing, capacity, Anycast |
| **L4 Protocol** | State Exhaustion | Exhaust connection tables | SYN flood, ACK flood, RST flood, TCP connection flood | SYN cookies, connection limits, state table tuning |
| **L7 Application** | Resource Exhaustion | Exhaust app/server resources | HTTP flood, Slowloris, DNS query flood, API abuse | WAF, rate limiting, challenge-response, caching |
| **Reflection/Amplification** | Spoofed Reflection | Use third-party servers | DNS, NTP, Memcached, CLDAP, SSDP, CharGEN | Source validation (BCP 38), block open resolvers |

---

## 📊 Reflection/Amplification Vectors

```mermaid
graph LR
    Attacker[Attacker\nSpoofed Src IP = Victim] --> Reflector[Open Reflector\nDNS/NTP/Memcached/CLDAP]
    Reflector -->|Amplified Response| Victim[Victim\nOverwhelmed]
    
    style Attacker fill:#ffcdd2
    style Reflector fill:#fff3e0
    style Victim fill:#ffcdd2
```

| Protocol | Port | Amplification Factor | Typical Abuse |
|----------|------|---------------------|---------------|
| **DNS** | 53 UDP | 28x – 54x | ANY query, DNSSEC responses |
| **NTP** | 123 UDP | 556x | `monlist` (deprecated), `mode 6/7` |
| **Memcached** | 11211 UDP | **10,000x – 51,000x** | `stats`, `get` (huge values) |
| **CLDAP** | 389 UDP | 46x – 55x | Search requests |
| **SSDP** | 1900 UDP | 30x | `M-SEARCH` |
| **CharGEN** | 19 UDP | 359x | Character generation |
| **SNMP** | 161 UDP | 6x | `GetBulk` |
| **TFTP** | 69 UDP | 60x | Read request |
| **CoAP** | 5683 UDP | 30x | Confirmable GET |

> **BCP 38 / RFC 2827**: Ingress filtering (anti-spoofing) at network edge prevents reflection attacks. **Every ISP should implement.**

---

## 🛡️ Multi-Layer DDoS Defense Architecture

```mermaid
graph TB
    Internet[Internet] --> Edge[Edge Defense\nISP / Transit Provider]
    Edge --> Scrub[Cloud Scrubbing Center\nAnycast / BGP Redirect]
    Scrub --> CDN[CDN / WAF\nCloudflare, Akamai, Fastly, CloudFront]
    CDN --> LB[Load Balancer\nL4/L7, Rate Limit, SSL Offload]
    LB --> App[Application Servers\nRate Limit, Connection Pool, Cache]
    App --> DB[(Database\nConnection Limits, Query Timeout)]
    
    Monitoring[Monitoring & Alerting\nNetFlow, sFlow, Telemetry] --> All
    ThreatIntel[Threat Intel Feeds\nReputation, Signatures] --> All
    AutoMitigation[Automated Mitigation\nFlowSpec, API, Playbooks] --> All
    
    style Edge fill:#e3f2fd
    style Scrub fill:#fff3e0
    style CDN fill:#e8f5e9
    style LB fill:#fce4ec
    style App fill:#f3e5f5
```

| Layer | Technology | Latency Added | Coverage |
|-------|------------|---------------|----------|
| **ISP/Transit** | RTBH (Remotely Triggered Black Hole), FlowSpec | None | Volumetric only |
| **Cloud Scrubbing** | Anycast diversion, deep packet inspection | ~1-5ms (Anycast) | All layers |
| **CDN/WAF** | Caching, challenge (JS/CAPTCHA), rate limit | ~10-50ms | L7, volumetric (absorb) |
| **Load Balancer** | SYN cookies, connection limits, rate limit | Minimal | L4/L7 |
| **Application** | Connection pooling, request validation, caching | App-dependent | L7 logic |

---

## ⚙️ Key Mitigation Techniques

### SYN Cookies (RFC 4987)

```mermaid
graph LR
    Client[Client] -->|SYN| Server[Server]
    Server -->|SYN-ACK + Cookie| Client
    Client -->|ACK + Cookie| Server
    Server -->|Verify Cookie| Accept[Accept / Drop]
    
    Note right of Server: No state stored\nCookie = Hash(IP, Port, Time, MSS, Secret)
```

| Technique | How It Works | Trade-off |
|-----------|--------------|-----------|
| **SYN Cookies** | Encode state in SYN-ACK sequence number; verify on ACK | Lose TCP options (SACK, WS, TS) on first packet |
| **SYN Proxy** | Firewall completes 3WHS, then proxies to server | Adds latency, breaks some TCP features |
| **Connection Limits** | Per-IP, per-subnet, per-destination limits | Legitimate users may hit limits |
| **TCP Intercept** | Router/firewall acts as proxy | Stateful, resource-intensive |

### Rate Limiting & Shaping

| Algorithm | Description | Use Case |
|-----------|-------------|----------|
| **Token Bucket** | Burst allowance + sustained rate | API rate limits, user quotas |
| **Leaky Bucket** | Fixed rate, no burst | Traffic shaping, egress policing |
| **Sliding Window** | Precise rate over time window | Precise L7 rate limiting |
| **Adaptive/RED** | Probabilistic drop based on queue depth | AQM, congestion avoidance |

### L7 Challenge-Response

| Challenge | Mechanism | Effectiveness |
|-----------|-----------|---------------|
| **JavaScript Challenge** | Browser must execute JS to compute token | Blocks basic bots, bypassed by headless browsers |
| **CAPTCHA / Turnstile** | Human interaction required | High effectiveness, UX impact |
| **Cookie/Session Validation** | Validate session affinity, CSRF token | Low overhead, requires state |
| **TLS Fingerprint (JA3)** | Block known bot fingerprints | Effective against scripted attacks |
| **Behavioral Analysis** | Mouse movement, scroll, timing | Advanced bot detection |

---

## 🌐 Cloud DDoS Protection Services

| Service | Type | Key Features |
|---------|------|--------------|
| **Cloudflare** | CDN + WAF + Scrubbing | Anycast, unmetered mitigation, Turnstile, Bot Management |
| **AWS Shield Standard** | Included | Basic L3/L4, Flow Logs |
| **AWS Shield Advanced** | Paid | 24/7 DRT, Global Threat Environment, WAF integration, cost protection |
| **Google Cloud Armor** | WAF + Adaptive Protection | ML-based detection, preconfigured rules, Cloud CDN integration |
| **Azure DDoS Protection** | Standard/Network | Adaptive tuning, attack analytics, cost guarantee |
| **Akamai Prolexic** | Dedicated Scrubbing | Always-on, hybrid, high-touch |
| **Fastly** | Edge Cloud | VCL programmability, real-time logs, TLS termination |
| **Imperva / Incapsula** | Cloud WAF + DDoS | API security, bot management |

---

## 🔧 BGP FlowSpec (RFC 5575) — Automated Mitigation

```mermaid
sequenceDiagram
    participant Detector[DDoS Detector\nFlow Analyzer]
    participant Controller[FlowSpec Controller]
    participant Router[Edge Router\nBGP Speaker]
    
    Detector->>Controller: Attack Signature\n(Src/Dst IP, Port, Proto, Flags)
    Controller->>Controller: Generate FlowSpec Rule
    Controller->>Router: BGP Update (NLRI = FlowSpec)
    Router->>Router: Install in FIB/TCAM\nMatch + Action (Drop, Rate-limit, Redirect)
    Router-->>Attacker: Traffic Dropped/Rate-Limited
```

### FlowSpec Match Fields

| Field | Type | Example |
|-------|------|---------|
| **Destination Prefix** | IPv4/IPv6 | 192.0.2.0/24 |
| **Source Prefix** | IPv4/IPv6 | 203.0.113.0/24 |
| **IP Protocol** | UInt8 | 6 (TCP), 17 (UDP) |
| **Port** | UInt16 | =80, !=53, range 1000-2000 |
| **Destination Port** | UInt16 | =443 |
| **Source Port** | UInt16 | >1024 |
| **ICMP Type/Code** | UInt8/UInt8 | Type=8, Code=0 |
| **TCP Flags** | Bitmask | SYN=1, ACK=0 |
| **Packet Length** | UInt16 | >1500 |
| **DSCP** | UInt8 | EF (46) |

### FlowSpec Actions

| Action | Extended Community | Effect |
|--------|-------------------|--------|
| **Traffic Rate** | `0x8006` | Rate limit (bytes/sec) |
| **Redirect** | `0x8007` | Redirect to VRF (scrubbing) |
| **Mark** | `0x8008` | Set DSCP/EXP |
| **Drop** | `0x8009` | Discard (traffic-rate 0) |

---

## 📈 DDoS Response Playbook

```mermaid
graph TD
    Detect[Detection\nAlert: Traffic Anomaly] --> Classify[Classify\nVolumetric / Protocol / L7\nReflection? Amplification?]
    Classify --> Immediate[Immediate Actions\nEnable Scrubbing\nActivate FlowSpec\nCDN Under Attack Mode]
    Immediate --> Analyze[Analyze\nPCAP, NetFlow, Logs\nIdentify Vectors, Sources]
    Analyze --> Mitigate[Targeted Mitigation\nSpecific Rules\nGeo-block, ASN-block, Signature]
    Mitigate --> Monitor[Monitor\nEffectiveness, Collateral Damage\nLegitimate Traffic Impact]
    Monitor --> Recover[Recovery\nGradual Rule Rollback\nVerify Service Health]
    Recover --> PostMortem[Post-Mortem\nRoot Cause, Lessons\nUpdate Playbooks, Signatures]
    
    style Detect fill:#ffcdd2
    style Immediate fill:#fff3e0
    style PostMortem fill:#e8f5e9
```

---

## ✅ Self-Check Questions

1. **Recall**: What is the amplification factor of Memcached? Why is it so dangerous?
2. **Explain**: How does SYN cookie work? What TCP options are lost?
3. **Compare**: Cloudflare vs AWS Shield Advanced vs on-premise scrubbing appliance.
4. **Apply**: You see 50 Gbps UDP/11211 traffic from 10,000 sources. What attack? Immediate actions?
5. **Design**: Design a multi-layer DDoS defense for a global e-commerce site. Include ISP, cloud, CDN, app layers.
6. **Troubleshoot**: Legitimate users get blocked by WAF during attack. How do you tune without dropping protection?

---

## 🔗 Related Topics & Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Zero Trust Architecture](../07-zero-trust-architecture/README.md) | 09 | **Previous topic** — ZT reduces attack surface |
| [Secure Routing](../09-secure-routing/README.md) | 09 | BGP FlowSpec for DDoS mitigation |
| [Network Performance](../../12-network-performance/README.md) | 12 | **Module 12** — Congestion control, AQM, queue management |
| [CDN](../../15-modern-internet-architecture/03-cdns/README.md) | 15 | **Module 15** — CDN absorbs volumetric attacks |
| [Load Balancers](../../11-network-devices-and-infrastructure/03-load-balancers/README.md) | 11 | L4/L7 DDoS features (SYN cookies, rate limit) |
| [Threat Intelligence](../11-threat-intelligence/README.md) | 09 | Reputation feeds for automated blocking |
| [Security Monitoring](../12-security-monitoring-siem/README.md) | 09 | DDoS detection via telemetry |

---

## 📖 Key References

| Reference | Link |
|-----------|------|
| RFC 4732 | [DDoS Attacks Taxonomy](https://www.rfc-editor.org/rfc/rfc4732) |
| RFC 5575 | [BGP FlowSpec](https://www.rfc-editor.org/rfc/rfc5575) |
| RFC 4987 | [SYN Cookies](https://www.rfc-editor.org/rfc/rfc4987) |
| BCP 38 / RFC 2827 | [Ingress Filtering](https://www.rfc-editor.org/rfc/rfc2827) |
| RFC 6959 | [DNS Amplification Mitigation](https://www.rfc-editor.org/rfc/rfc6959) |
| NIST SP 800-61 Rev. 2 | [Incident Handling](https://csrc.nist.gov/publications/detail/sp/800-61/rev-2/final) |
| Cloudflare Learning | [DDoS Protection](https://www.cloudflare.com/learning/ddos/) |
| US-CERT | [DDoS Quick Guide](https://www.cisa.gov/uscert/ncas/alerts/aa20-085a) |

---

## 🧭 Navigation

| Previous | Next |
|----------|------|
| [07. Zero Trust Architecture](../07-zero-trust-architecture/README.md) | [09. Secure Routing](../09-secure-routing/README.md) |