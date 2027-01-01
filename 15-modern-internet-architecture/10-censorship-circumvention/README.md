[Home](../../README.md)
> [Module 15: Modern Internet Architecture](../README.md)
> 10. Censorship & Circumvention

[← Previous Topic](../09-privacy-on-internet/README.md)
[Module Index](../README.md)
[Next Topic →](../11-internet-resilience/README.md)

---

# 10. Censorship & Circumvention

[Home](../../README.md) > [Module 15](../README.md) > Censorship & Circumvention

---

## Overview

Internet censorship is the **control or suppression of what can be accessed, published, or viewed online**. Circumvention technologies enable users to bypass these controls. This topic covers censorship techniques, measurement, circumvention tools, and the evolving cat-and-mouse game between censors and circumvention developers.

---

## Censorship Techniques

### Taxonomy of Censorship

```mermaid
graph TB
    subgraph "Network-Level Filtering"
        DNS[DNS Tampering<br/>NXDOMAIN, Spoofed A]
        IP[IP Blocking<br/>Null route, ACL]
        TCP[TCP Reset Injection<br/>RST on SYN/ACK]
        DPI[DPI / Keyword Filtering<br/>SNI, Host, URL, Content]
        TLS[TLS Interception<br/>MITM with CA]
        QOS[QoS Throttling<br/>Bandwidth shaping]
    end

    subgraph "Application-Level"
        APP1[Platform Takedown<br/>Legal requests]
        APP2[Account Suspension<br/>Terms of Service]
        APP3[Search Delisting<br/>Legal/algorithmic]
        APP4[Payment Blocking<br/>Financial censorship]
    end

    subgraph "Infrastructure"
        INFRA1[BGP Hijack/Leak<br/>Route manipulation]
        INFRA2[IXP/Backbone Pressure<br/>Upstream coercion]
        INFRA3[Cable Landing Control<br/>Physical layer]
        INFRA4[Shutdown/Blackout<br/>Total disconnection]
    end
```

### Common Technical Methods

| Technique | Layer | Detection | Circumvention |
|-----------|-------|-----------|---------------|
| **DNS Tampering** | L7 (DNS) | Bogus NXDOMAIN, wrong IPs, TTL=0 | DoH/DoT/DoQ, local resolver |
| **IP Blocking** | L3 | Null route, unreachable | Proxy, VPN, domain fronting |
| **TCP RST Injection** | L4 | Spurious RST packets | Encryption (TLS/QUIC), ignore RST |
| **SNI Filtering** | L7 (TLS) | Block on ClientHello SNI | ECH, domain fronting, TLS padding |
| **DPI Keyword** | L7 (Payload) | Match Host, URL, keywords | Encryption, fragmentation, obfuscation |
| **TLS Fingerprinting** | L5 | JA3/JA3S matching | uTLS, fingerprint randomization |
| **Active Probing** | L3-L7 | Scanner connects to suspected proxy | Mimic legitimate service, rate-limit |
| **Protocol Allowlist** | L4-L7 | Block unknown ports/protocols | Tunnel over allowed (HTTPS, DNS, QUIC) |

---

## Censorship Measurement

### OONI (Open Observatory of Network Interference)

```mermaid
graph TB
    PROBE[OONI Probe<br/>Client Software] --> TESTS[Test Suites]
    TESTS --> WEB[Web Connectivity<br/>HTTP/HTTPS/DNS]
    TESTS --> IM[Instant Messaging<br/>WhatsApp, Signal, Telegram]
    TESTS --> CIRC[Circumvention<br/>Tor, Psiphon, Lantern]
    TESTS --> PERF[Performance<br/>NDT, DASH]
    TESTS --> MIDDLE[Middlebox<br/>Detection]
    WEB --> COLLECT[OONI Collector]
    COLLECT --> API[OONI API<br/>Public Data]
    API --> EXPLORER[OONI Explorer<br/>Visualization]
    API --> RESEARCH[Research Analysis]
```

### Measurement Methodologies

| Method | Description | Tools |
|--------|-------------|-------|
| **Passive** | Observe existing traffic | Zeek, Arkime, PCAP analysis |
| **Active (Client-side)** | Probe from vantage point | OONI Probe, Centinel, ICLab |
| **Active (Server-side)** | Probe from outside | Censored Planet, Satellite |
| **Differential** | Compare vantage points | Multiple ASes, countries |
| **Longitudinal** | Track over time | OONI, Censored Planet historical |

### Key Measurement Platforms

| Platform | Vantage Points | Tests | Data Access |
|----------|----------------|-------|-------------|
| **OONI** | 200+ countries, ~50k probes | Web, IM, Circumvention, Middlebox | API, Explorer, BigQuery |
| **Censored Planet** | 200+ countries, remote measurement | HTTP, DNS, TLS, QUIC | API, Dashboard |
| **IODA (Internet Outage Detection)** | BGP, active probing, telescopy | Shutdowns, blackouts | Dashboard, API |
| **RIPE Atlas** | 12k+ probes | DNS, TLS, Ping, Traceroute | Credits, API |
| **Censorship Tracker (Citizen Lab)** | Targeted | Specific platforms, regions | Reports |

---

## Circumvention Technologies

### Tunneling & Proxy Protocols

```mermaid
graph TB
    subgraph "VPN Protocols"
        WG[WireGuard<br/>UDP, Noise Protocol<br/>Fast, auditable]
        IPSEC[IPsec/IKEv2<br/>ESP/UDP 500/4500<br/>Enterprise standard]
        OPENVPN[OpenVPN<br/>TLS over TCP/UDP<br/>Flexible, detectable]
    end

    subgraph "Proxy Protocols"
        SHADOWSOCKS[Shadowsocks<br/>AEAD cipher, stream<br/>Obfuscated: v2ray-plugin]
        V2RAY[V2Ray / Xray<br/>VMess, VLESS, Trojan<br/>Multiplexing, routing]
        TROJAN[Trojan<br/>TLS + HTTP mimicry<br/>Hard to distinguish]
        HYSTERIA[Hysteria<br/>QUIC + obfuscation<br/>High performance]
    end

    subgraph "TLS Mimicry"
        UTLS[uTLS<br/>Chrome/Firefox fingerprint]
        REALITY[REALITY<br/>TLS ServerHello mimic<br/>No cert needed]
        TUIC[TUIC<br/>QUIC + congestion control]
    end
```

### Domain Fronting & Collateral Freedom

```mermaid
graph LR
    CLIENT[Client] -->|HTTPS to CDN| CDN[CDN Edge<br/>cloudfront.net]
    CDN -->|Internal Routing| ORIGIN[Actual Origin<br/>blocked-site.com]
    ORIGIN --> CDN
    CDN --> CLIENT

    subgraph "Requirements"
        R1[CDN allows custom Host header]
        R2[Blocked site hosted on same CDN]
        R3[CDN doesn't validate SNI==Host]
    end
```

- **Status**: Largely blocked by major CDNs (Google, AWS, Cloudflare disabled 2018)
- **Alternatives**: Domain hiding (ESNI/ECH), collateral freedom via major platforms

### Pluggable Transports (Tor Ecosystem)

| Transport | Mechanism | Status |
|-----------|-----------|--------|
| **obfs4** | Uniform random bytes, handshake | Standard, detectable by active probing |
| **Snowflake** | WebRTC, volunteer proxies | Ephemeral, hard to enumerate |
| **meek** | Domain fronting (Azure, etc.) | Deprecated (fronting blocked) |
| **webtunnel** | HTTPS mimicry (looks like web) | Emerging, promising |
| **lyrebird** | TLS fingerprint mimicry | Research |

---

## Circumvention Architecture Patterns

### 1. Single-Hop Proxy/VPN
```
Client → [Encrypted Tunnel] → Proxy/VPN Server → Internet
```
- **Pros**: Simple, fast
- **Cons**: Single point of failure, server IP blockable
- **Examples**: Commercial VPNs, Shadowsocks, WireGuard

### 2. Multi-Hop / Cascading
```
Client → Entry → Middle → Exit → Internet
```
- **Pros**: No single party knows both ends
- **Cons**: Higher latency, complex
- **Examples**: Tor, Nym, multi-hop VPN

### 3. Decentralized / P2P
```
Client ↔ Volunteer Nodes ↔ Internet
```
- **Pros**: No central infrastructure to block
- **Cons**: Reliability, trust, performance
- **Examples**: Snowflake, Lantern (legacy), HOPR

### 4. Collateral Freedom
```
Client → [Allowed Platform] → Blocked Content
```
- **Pros**: Hard to block without collateral damage
- **Cons**: Platform cooperation needed, policy risk
- **Examples**: GitHub Pages, AWS S3, Cloudflare Workers for mirrors

---

## Censorship Resistance Design Principles

| Principle | Implementation |
|-----------|----------------|
| **Encryption by Default** | All traffic encrypted (TLS 1.3, QUIC, WireGuard) |
| **Obfuscation** | Traffic indistinguishable from allowed (HTTPS, QUIC, DNS) |
| **Agility** | Rapid protocol/endpoint rotation, auto-update |
| **Decentralization** | No single point of control/failure |
| **Disposability** | Cheap, ephemeral infrastructure (serverless, containers) |
| **Mimicry** | Match allowed traffic patterns (TLS fingerprint, packet sizes) |
| **Feedback Loops** | Real-time blocking detection, automatic failover |

---

## Notable Censorship Regimes (Technical Profile)

| Region | Techniques | Sophistication | Circumvention Difficulty |
|--------|------------|----------------|-------------------------|
| **China (GFW)** | DNS, IP, TCP RST, DPI (SNI, TLS FP), Active Probing, ML | Very High | Extreme (requires obfuscation, mimicry) |
| **Russia (TSPU/Rostelecom)** | DNS, IP, DPI (SNI, DPI), BGP manipulation, Legal pressure | High | High |
| **Iran (NTC/FARAJA)** | DNS, IP, DPI (SNI, TLS FP), Throttling, National Internet | High | High |
| **Turkey (BTK)** | DNS, IP, Court orders, SNI filtering | Medium | Medium |
| **India** | DNS, IP, Court orders, Platform takedowns | Medium | Medium |
| **UAE/Saudi** | DNS, IP, DPI (VoIP, VPN), Licensing | High | High |
| **Myanmar** | Shutdowns, DNS, IP, BGP withdrawal | Variable | Extreme during shutdowns |

---

## Circumvention Tool Evaluation Framework

| Criterion | Questions |
|-----------|-----------|
| **Threat Model** | Who is the adversary? What can they see/block? |
| **Protocol** | Encrypted? Obfuscated? Mimicry? Standard or custom? |
| **Infrastructure** | Centralized? Decentralized? Disposable? CDN-hosted? |
| **Usability** | Install friction? Auto-config? Mobile support? |
| **Performance** | Latency, throughput, reliability |
| **Auditability** | Open source? Audited? Reproducible builds? |
| **Sustainability** | Funding model? Long-term maintenance? |
| **Legal/Jurisdiction** | Entity location? Data retention laws? |

---

## Measurement & Research Ethics

### Principles (OONI, Censored Planet)

1. **Do No Harm**: Don't expose users to risk
2. **Informed Consent**: Users understand what's measured
3. **Data Minimization**: Collect only what's needed
4. **Anonymization**: No PII in published data
5. **Transparency**: Open methodology, code, data
6. **Local Partnership**: Work with local communities

### Research Resources

| Resource | Purpose |
|----------|---------|
| **OONI Data** | Longitudinal censorship evidence |
| **Censored Planet** | Global remote measurement |
| **IODA** | Internet shutdown detection |
| **GFW Report (GFWiki)** | China-specific technical analysis |
| **Censorship Bible (Citizen Lab)** | Country reports, tool assessments |
| **Measurement Lab (M-LAB)** | Performance, interconnection data |

---

## Circumvention Deployment Checklist

- [ ] **Threat Model Defined**: Adversary capabilities documented
- [ ] **Protocol Selected**: Encryption + obfuscation appropriate to threat
- [ ] **Infrastructure**: Disposable, multi-cloud, CDN-hosted where possible
- [ ] **Distribution**: Multiple channels (GitHub, CDN, P2P, offline)
- [ ] **Auto-Update**: Seamless protocol/endpoint rotation
- [ ] **Monitoring**: Real-time blocking detection, health checks
- [ ] **Fallback**: Multiple protocols, automatic failover
- [ ] **User Safety**: No logs, minimal metadata, clear risk communication
- [ ] **Audit**: Third-party security review, reproducible builds
- [ ] **Sustainability**: Funding, team, long-term roadmap

---

## Further Reading

- **OONI** — <https://ooni.org/> (Probe, data, explorer, reports)
- **Censored Planet** — <https://censoredplanet.org/> (Remote measurement)
- **IODA** — <https://ioda.caida.org/> (Internet outage detection)
- **GFWiki** — <https://gfwiki.secdev.org/> (Great Firewall technical details)
- **Citizen Lab** — <https://citizenlab.ca/> (Censorship research)
- **Tor Pluggable Transports** — <https://gitlab.torproject.org/tpo/anti-censorship/pluggable-transports>
- **Shadowsocks / V2Ray / Xray** — <https://github.com/xtls> (Modern proxy ecosystem)
- **REALITY / Hysteria / TUIC** — Next-gen obfuscation protocols
- **RFC 8404** — Effects of Pervasive Encryption on Operators
- **RFC 9325** — TLS/DTLS 1.3 Profiles for the Internet
- **Nym** — <https://nymtech.net/> (Mixnet for metadata privacy)

---

## Summary

| Censorship Layer | Primary Techniques | Circumvention Approach |
|------------------|-------------------|------------------------|
| **DNS** | Tampering, blocking | DoH/DoT/DoQ, local resolver |
| **IP** | Null route, ACL | Proxy, VPN, CDN fronting |
| **TCP** | RST injection | Encryption, ignore RST |
| **TLS** | SNI filtering, FP matching | ECH, uTLS/REALITY, mimicry |
| **DPI** | Keyword, payload analysis | Full encryption, fragmentation |
| **Routing** | BGP hijack, withdrawal | Multi-path, satellite, DTN |
| **Physical** | Shutdown, cable cut | Mesh, satellite, sneakernet |

---

*Previous: [09. Privacy on the Internet](../09-privacy-on-internet/README.md) | Next: [11. Internet Resilience](../11-internet-resilience/README.md)*

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Network Security (Module 09)](../09-network-security/README.md) | Vpns | VPN circumvention |
| [Application Layer (Module 08)](../08-application-layer/README.md) | Emerging | Tor/Snowflake |
| [Network Layer (Module 05)](../05-network-layer/README.md) | Ipsec | IPsec evasion |


<div align="center">
**[⬆ Back to Top](#10-censorship-circumvention)** | **[📖 Module Index](../README.md)** | **[← Previous](../09-privacy-on-internet/README.md)** | **[Next →](../11-internet-resilience/README.md)**
</div>
