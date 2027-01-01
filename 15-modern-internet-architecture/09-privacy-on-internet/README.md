[Home](../../README.md)
> [Module 15: Modern Internet Architecture](../README.md)
> 09. Privacy on the Internet

[← Previous Topic](../08-web-performance-core-web-vitals/README.md)
[Module Index](../README.md)
[Next Topic →](../10-censorship-circumvention/README.md)

---

# 09. Privacy on the Internet

[Home](../../README.md) > [Module 15](../README.md) > Privacy on the Internet

---

## Overview

Internet privacy has evolved from **optional encryption** to **encryption by default**. Modern protocols encrypt not just payload but metadata (SNI, DNS, IP headers). This topic covers the privacy threat model, encryption protocols, anonymity systems, and the tension between privacy, security, and network operability.

---

## Privacy Threat Model

### What Adversaries See

```mermaid
graph TB
    USER[User] -->|Plaintext HTTP| ISP[ISP / Network Operator]
    USER -->|Encrypted HTTPS| ISP
    USER -->|DNS Query| RESOLVER[Recursive Resolver]
    USER -->|TLS SNI| ISP
    USER -->|IP Header| INTERNET[Internet Core]

    subgraph "Visible to ISP (HTTPS)"
        V1[Destination IP]
        V2[TLS SNI (Domain)]
        V3[Traffic Volume/Timing]
        V4[Connection Metadata]
    end

    subgraph "Visible to Resolver (Do53)"
        V5[Full Domain Name]
        V6[Query Type]
        V7[Client IP/Subnet (ECS)]
    end

    subgraph "Visible to Destination"
        V8[Client IP]
        V9[TLS SNI]
        V10[Application Data (decrypted)]
    end
```

### Threat Actors

| Actor | Capabilities | Motivation |
|-------|--------------|------------|
| **Passive Network Observer** | Wiretap, mirror ports, IXP capture | Surveillance, analytics, censorship |
| **Active Network Operator** | Modify, block, redirect, inject | Censorship, monetization, compliance |
| **Recursive Resolver** | Log all queries, sell data | Analytics, advertising, security |
| **Destination Server** | Full request/response, cookies, fingerprinting | Personalization, tracking, fraud prevention |
| **Third-Party Trackers** | Cross-site cookies, fingerprinting, graphs | Advertising, analytics, data brokerage |
| **State Actors** | Legal compulsion, BGP hijack, DPI | Intelligence, control, law enforcement |

---

## Encryption Layers

### 1. Application Layer: HTTPS / TLS

```mermaid
graph TB
    TLS12[TLS 1.2<br/>2008] --> TLS13[TLS 1.3<br/>2018]
    TLS13 --> TLS13_FEATURES[
        • 1-RTT handshake (vs 2-RTT)
        • 0-RTT resumption
        • Forward secrecy mandatory
        • Encrypted extensions (OCSP, cert status)
        • Removed: RSA key exchange, CBC, RC4, SHA-1
    ]
    TLS13 --> ECH[ECH: Encrypted Client Hello<br/>RFC 9580]
    ECH --> ECH_FEATURES[
        • Encrypts SNI with server public key
        • Requires DNS HTTPS/SVCB record for key
        • Prevents SNI-based blocking/filtering
    ]
```

### 2. Transport Layer: QUIC / HTTP/3

| Privacy Feature | Description |
|-----------------|-------------|
| **Encrypted Transport Parameters** | No cleartext version, SNI, ALPN |
| **Connection IDs (CIDs)** | Rotatable, unlinkable across paths |
| **Packet Number Encryption** | Prevents correlation, traffic analysis |
| **0-RTT** | Resumption without round-trip (replay risk) |
| **No Middlebox Ossification** | UDP + encryption = freedom to evolve |

### 3. DNS Layer: DoH / DoT / DoQ

```mermaid
graph LR
    DOH[DNS over HTTPS<br/>RFC 8484<br/>Port 443] --> DOH_PROPS[
        • HTTP/2 or HTTP/3 transport
        • Firewall-friendly (looks like web)
        • Centralization concerns
        • Application-controlled resolver
    ]

    DOT[DNS over TLS<br/>RFC 7858<br/>Port 853] --> DOT_PROPS[
        • Native TLS on TCP
        • Lower latency (no HTTP framing)
        • Distinct port (blockable)
        • OS/resolver-controlled
    ]

    DOQ[DNS over QUIC<br/>RFC 9460<br/>Port 853/UDP] --> DOQ_PROPS[
        • QUIC transport (0-RTT, migration)
        • Best of DoH + DoT
        • Emerging deployment
    ]

    OBLIVIOUS[Oblivious DoH<br/>RFC 9230] --> ODOH_PROPS[
        • Proxy separates identity from query
        • Target resolver sees only query
        • Proxy sees only client IP
        • Requires trusted proxy
    ]
```

### 4. IP Layer: MASQUE / VPN / Tor

| Technology | Scope | Trust Model |
|------------|-------|-------------|
| **MASQUE (RFC 9297)** | HTTP/3 proxy for UDP/IP | Proxy sees traffic, not content (if TLS) |
| **VPN (WireGuard, IPsec)** | All IP traffic | VPN provider sees all |
| **Tor** | TCP traffic (apps) | 3-hop onion, no single point knows both ends |
| **iCloud Private Relay** | Safari HTTP/3 + DNS | Two-hop: Apple (identity) → CDN (destination) |
| **Oblivious HTTP (RFC 9458)** | HTTP requests | Proxy + gateway separation |

---

## Privacy-Enhancing Protocols

### ECH (Encrypted Client Hello)

```mermaid
sequenceDiagram
    participant Client
    participant DNS
    participant Server
    
    Client->>DNS: HTTPS/SVCB Query (ECHConfig)
    DNS-->>Client: ECH Public Key + Config
    Client->>Server: ClientHelloOuter (dummy SNI) + Encrypted CHInner (real SNI)
    Server->>Client: ServerHello (accepts ECH) + Encrypted Extensions
    Note over Client,Server: Handshake continues with real SNI hidden
```

- **Deployment**: Requires CDN/origin support + DNS HTTPS record
- **Fallback**: If ECH rejected, retry with cleartext SNI (configurable)
- **Status**: Cloudflare, Google, Firefox, Chrome enabled (2024)

### MASQUE (Multiplexed Application Substrate over QUIC Encryption)

```mermaid
graph TB
    CLIENT[Client] -->|HTTP/3 CONNECT-UDP| PROXY[MASQUE Proxy]
    PROXY -->|UDP| TARGET[Target Server]
    CLIENT -->|TLS over MASQUE| TARGET
    
    subgraph "Use Cases"
        UC1[VPN over HTTP/3]
        UC2[DoH/DoT Proxy]
        UC3[WebRTC Relay]
        UC4[IP Proxying]
    end
```

### Oblivious HTTP / DNS

```mermaid
graph LR
    CLIENT[Client] -->|Encrypted Request| PROXY[Oblivious Proxy]
    PROXY -->|Forward (no client ID)| GATEWAY[Oblivious Gateway]
    GATEWAY -->|Decrypt + Forward| TARGET[Target Server]
    TARGET --> GATEWAY
    GATEWAY -->|Encrypt| PROXY
    PROXY --> CLIENT
```
- **Key Property**: Proxy knows *who* but not *what*; Gateway knows *what* but not *who*

---

## Anonymity Systems

### Tor (The Onion Router)

```mermaid
graph TB
    CLIENT[Client] --> GUARD[Guard Node<br/>Entry]
    GUARD --> MIDDLE[Middle Node]
    MIDDLE --> EXIT[Exit Node]
    EXIT --> DEST[Destination]

    subgraph "Properties"
        P1[No single node knows<br/>both client and destination]
        P2[Circuit changes every ~10 min]
        P3[Hidden Services (.onion)<br/>end-to-end encrypted]
    end
```

| Aspect | Detail |
|--------|--------|
| **Circuit** | 3 hops (guard, middle, exit) |
| **Encryption** | Layered (onion), each hop decrypts one layer |
| **Guard Nodes** | Long-lived (2-3 months) for entry protection |
| **Bridges** | Unlisted entry points for censorship circumvention |
| **Pluggable Transports** | obfs4, Snowflake, meek (disguise Tor traffic) |

### Modern Alternatives

| System | Architecture | Use Case |
|--------|--------------|----------|
| **Nym** | Mixnet (packet reordering, cover traffic) | Strong metadata privacy |
| **HOPR** | Incentivized mixnet (blockchain) | Decentralized privacy |
| **I2P** | Garlic routing (bundled messages) | Hidden services, P2P |
| **VPN + Tor** | VPN → Tor (or Tor → VPN) | Defense in depth |

---

## Tracking & Fingerprinting

### Browser Fingerprinting Vectors

| Category | Entropy (bits) | Examples |
|----------|----------------|----------|
| **Canvas/WebGL** | 15-20 | Rendering differences, GPU |
| **Audio Context** | 5-10 | Oscillator fingerprinting |
| **Fonts** | 10-15 | Installed font enumeration |
| **Screen/Window** | 5-10 | Resolution, color depth, DPR |
| **Navigator** | 5-10 | User-Agent, hardware concurrency, languages |
| **Timing** | 5-10 | Performance.now(), shared workers |
| **Behavioral** | High | Mouse movements, scroll, typing |

### Mitigations

| Technique | Effectiveness |
|-----------|---------------|
| **Tor Browser** | Uniform fingerprint (all users same) |
| **Brave / Firefox RFP** | `privacy.resistFingerprinting` (letterboxing, timezone spoofing) |
| **Safari ITP** | 7-day cookie expiry, partitioned storage |
| **Chrome Privacy Sandbox** | Topics API, FLEDGE, Attribution Reporting (no cross-site ID) |
| **Extension: CanvasBlocker, Chameleon** | Noise injection, API spoofing |

---

## Privacy Regulations & Standards

| Regulation | Scope | Key Requirements |
|------------|-------|------------------|
| **GDPR (EU)** | Personal data of EU residents | Consent, minimization, DPIA, DPO, 72h breach notice |
| **CCPA/CPRA (CA)** | CA residents | Opt-out sale, access, deletion, non-discrimination |
| **LGPD (Brazil)** | Brazil residents | Similar to GDPR |
| **PIPL (China)** | China residents | Localization, consent, security assessment |
| **ePrivacy (EU)** | Electronic communications | Cookie consent, confidentiality, metadata protection |

### Technical Standards

| Standard | Body | Focus |
|----------|------|-------|
| **RFC 6973** | IETF | Privacy Considerations for Internet Protocols |
| **RFC 7258** | IETF | Pervasive Monitoring Is an Attack |
| **RFC 7624** | IETF | Confidentiality in the Face of Pervasive Monitoring |
| **RFC 8484** | IETF | DNS over HTTPS |
| **RFC 9580** | IETF | Encrypted Client Hello (ECH) |
| **Privacy Sandbox** | W3C/Chrome | Post-cookie advertising APIs |
| **GPC (Global Privacy Control)** | W3C | Do Not Sell/Share signal |

---

## Network Operability vs. Privacy

### The Tension

```mermaid
graph TB
    PRIVACY[Encryption by Default] -->|Breaks| MIDDLEBOX[Middlebox Functions]
    MIDDLEBOX --> FUNC1[DPI / Content Inspection]
    MIDDLEBOX --> FUNC2[QoS / Traffic Shaping]
    MIDDLEBOX --> FUNC3[Parental Controls / Filtering]
    MIDDLEBOX --> FUNC4[Malware / Threat Detection]
    MIDDLEBOX --> FUNC5[Enterprise Data Loss Prevention]

    PRIVACY -->|Enables| USER_PRIV[User Privacy]
    USER_PRIV --> UP1[Confidentiality]
    USER_PRIV --> UP2[Integrity]
    USER_PRIV --> UP3[Anonymity/Unlinkability]
```

### Resolution Approaches

| Approach | Mechanism | Example |
|----------|-----------|---------|
| **Endpoint Security** | Move inspection to device | EDR, browser isolation |
| **Split Proxy (MASQUE/Oblivious)** | Proxy sees metadata, not content | iCloud Private Relay |
| **Trusted Execution** | Attested code in enclave | Intel SGX, AMD SEV, AWS Nitro |
| **Policy-Aware Encryption** | Selective disclosure | ECH (SNI hidden, ALPN visible) |
| **Network-Assisted** | Explicit signals (ECN, Spin Bit) | QUIC Spin Bit for RTT measurement |

---

## Privacy Checklist for Network Engineers

- [ ] **TLS 1.3 Only**: Disable TLS 1.2 and below at edge
- [ ] **ECH Enabled**: Deploy HTTPS/SVCB records, configure ECH at edge
- [ ] **DoH/DoT/DoQ**: Offer encrypted DNS to users, support client choice
- [ ] **No Logging**: Minimize logs, no SNI/URL logging, short retention
- [ ] **No ECS by Default**: Disable EDNS Client Subnet unless user opts in
- [ ] **MASQUE/Oblivious**: Support for privacy proxying (if applicable)
- [ ] **Certificate Transparency**: Monitor for mis-issued certs
- [ ] **No DPI on Encrypted**: Don't attempt TLS interception (breaks trust)
- [ ] **Data Minimization**: Collect only what's needed for operations
- [ ] **Transparency**: Publish transparency reports, privacy policy

---

## Further Reading

- **RFC 6973** — Privacy Considerations for Internet Protocols
- **RFC 7258** — Pervasive Monitoring Is an Attack
- **RFC 7624** — Confidentiality in the Face of Pervasive Monitoring
- **RFC 8484** — DNS over HTTPS
- **RFC 9580** — Encrypted Client Hello (ECH)
- **RFC 9297** — MASQUE
- **RFC 9458** — Oblivious HTTP
- **Tor Project** — <https://www.torproject.org/> (Specs, metrics, research)
- **Privacy Sandbox** — <https://privacysandbox.com/> (Chrome proposals)
- **Nym** — <https://nymtech.net/> (Mixnet)
- **EFF Cover Your Tracks** — <https://coveryourtracks.eff.org/> (Fingerprinting test)
- **Mozilla Observatory** — <https://observatory.mozilla.org/> (TLS/Privacy config scan)

---

## Summary

| Layer | Protocol | Privacy Gain | Deployment |
|-------|----------|--------------|------------|
| **Application** | TLS 1.3 | Payload + handshake encryption | Universal |
| **Application** | ECH | SNI encryption | Growing (CDNs, browsers) |
| **Transport** | QUIC/HTTP/3 | Transport params, CID rotation, no ossification | Growing |
| **DNS** | DoH/DoT/DoQ | Query encryption | Mainstream (browsers, OS) |
| **DNS** | Oblivious DoH | Query + identity separation | Emerging |
| **IP** | MASQUE/Oblivious HTTP | Proxying with split trust | Emerging |
| **Network** | Tor/Nym | Anonymity, metadata privacy | Niche/High-risk users |

---

*Previous: [08. Web Performance & Core Web Vitals](../08-web-performance-core-web-vitals/README.md) | Next: [10. Censorship & Circumvention](../10-censorship-circumvention/README.md)*

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Network Security (Module 09)](../09-network-security/README.md) | Crypto | Encryption |
| [Application Layer (Module 08)](../08-application-layer/README.md) | Tls | TLS 1.3 |
| [Transport Layer (Module 07)](../07-transport-layer/README.md) | Quic | QUIC privacy |


<div align="center">
**[⬆ Back to Top](#09-privacy-on-the-internet)** | **[📖 Module Index](../README.md)** | **[← Previous](../08-web-performance-core-web-vitals/README.md)** | **[Next →](../10-censorship-circumvention/README.md)**
</div>
