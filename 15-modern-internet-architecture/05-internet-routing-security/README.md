[Home](../../README.md)
> [Module 15: Modern Internet Architecture](../README.md)
> 05. Internet Routing Security

[← Previous Topic](../04-dns-infrastructure-scale/README.md)
[Module Index](../README.md)
[Next Topic →](../06-internet-measurement-atlas/README.md)

---

# 05. Internet Routing Security

[Home](../../README.md) > [Module 15](../README.md) > Internet Routing Security

---

## Overview

Internet routing security addresses the fundamental trust problem in BGP: **any AS can announce any prefix, and any AS can claim any path**. This topic covers the threat landscape, the RPKI framework, emerging standards (ASPA, BGPsec), and operational practices for securing the global routing table.

---

## Threat Landscape

### Routing Incident Types

```mermaid
graph TB
    subgraph "Route Hijacking"
        H1[Prefix Hijack<br/>Malicious origin AS]
        H2[Subprefix Hijack<br/>More specific announcement]
        H3[Exact Prefix Hijack<br/>Same prefix, different origin]
    end

    subgraph "Route Leaks"
        L1[Type 1: Customer→Peer/Provider]
        L2[Type 2: Peer→Peer]
        L3[Type 3: Provider→Provider]
        L4[Type 4: Transit-Free→Transit-Free]
    end

    subgraph "Path Manipulation"
        P1[AS Path Prepending Abuse]
        P2[AS Path Forgery]
        P3[Next-Hop Manipulation]
    end

    subgraph "Impact"
        I1[Traffic Interception]
        I2[Traffic Blackholing]
        I3[Latency Increase]
        I4[Reputation Damage]
    end

    H1 --> I1
    H2 --> I2
    L1 --> I3
    P2 --> I1
```

### Notable Incidents

| Year | Incident | Type | Impact |
|------|----------|------|--------|
| 2008 | Pakistan Telecom / YouTube | Prefix Hijack | Global YouTube outage |
| 2010 | China Telecom | Route Leak | 15% Internet traffic misrouted |
| 2013 | Syrian Telecom | Hijack | Monitoring/blocking |
| 2017 | Russian Telecom (AS39523) | Hijack | Financial services (Visa, Mastercard) |
| 2018 | BGP Optimizer / MainOne | Leak | Google, Cloudflare traffic |
| 2019 | SafeHost / China Telecom | Leak | European traffic to China |
| 2020 | Vodafone Idea / Jio | Leak | Indian traffic misrouting |
| 2022 | RTComm (Russia) / Twitter | Hijack | Twitter traffic to Russia |

---

## RPKI: Resource Public Key Infrastructure

### Architecture

```mermaid
graph TB
    subgraph "Trust Anchors"
        TA1[ARIN TAL]
        TA2[RIPE NCC TAL]
        TA3[APNIC TAL]
        TA4[LACNIC TAL]
        TA5[AFRINIC TAL]
    end

    subgraph "CA Hierarchy"
        TA1 --> RIR_CA[RIR CA]
        TA2 --> RIR_CA
        TA3 --> RIR_CA
        TA4 --> RIR_CA
        TA5 --> RIR_CA
        RIR_CA --> NIR_CA[NIR/LIR CA]
        NIR_CA --> ENTITY_CA[Entity CA]
    end

    subgraph "Objects"
        ENTITY_CA --> ROA[ROA: Route Origin Authorization]
        ENTITY_CA --> CERT[Resource Certificate]
        ENTITY_CA --> MANIFEST[Manifest]
        ENTITY_CA --> CRL[CRL]
    end

    ROA --> VALIDATOR[Relying Party<br/>Validator/RPKI Cache]
    VALIDATOR --> ROUTER[Border Router<br/>BGP Decision]
```

### ROA (Route Origin Authorization)

| Field | Description |
|-------|-------------|
| **Prefix** | IP prefix (e.g., `192.0.2.0/24`) |
| **Max Length** | Maximum prefix length allowed (e.g., `/24`) |
| **Origin AS** | Authorized ASN (e.g., `65001`) |
| **Signature** | Signed by entity's private key |

```
ROA Example:
  Prefix: 192.0.2.0/24
  MaxLength: 24
  OriginAS: 65001
  → Authorizes AS65001 to originate 192.0.2.0/24 only (no /25+)
```

### RPKI Validation States

| State | Meaning | BGP Action |
|-------|---------|------------|
| **Valid** | ROA matches prefix + origin AS | Prefer (higher local-pref) |
| **Invalid** | Prefix announced by unauthorized AS, or more specific than maxLength | **Reject** (do not install) |
| **NotFound** | No ROA exists for prefix | Accept (but lower preference than Valid) |

---

## RPKI Deployment

### Publishing (Resource Holders)

```mermaid
graph LR
    OWNER[Resource Holder] --> HOSTED[Hosted RPKI<br/>(RIR Portal)]
    OWNER --> DELEGATED[Delegated RPKI<br/>(Own CA: Krill, OctoRPKI)]
    HOSTED --> ROA_CREATE[Create ROAs<br/>per Prefix]
    DELEGATED --> ROA_CREATE
    ROA_CREATE --> PUBLICATION[Publication Point<br/>rsync/rrdp]
```

| Model | Pros | Cons |
|-------|------|------|
| **Hosted (RIR)** | Easy, no infra, free | Limited automation, RIR dependency |
| **Delegated (Own CA)** | Full automation, API, multi-RIR | Operational complexity, cert lifecycle |

### Validation (Network Operators)

```mermaid
graph TB
    RPKI_DATA[RPKI Repository<br/>rsync + RRDP] --> VALIDATOR[Validator<br/>Routinator, OctoRPKI, FORT, rpki-client]
    VALIDATOR --> CACHE[Validated Cache<br/>VRPs: Prefix, MaxLen, OriginAS]
    CACHE --> RTR[RTR Protocol<br/>RFC 8210]
    RTR --> ROUTER[BGP Router<br/>Cisco, Juniper, Arista, FRR, BIRD]
    ROUTER --> DECISION[BGP Best Path<br/>Validation State]
```

### Popular Validators

| Validator | Language | Features |
|-----------|----------|----------|
| **Routinator** | Rust | RRDP/rsync, RTR, HTTP API, Prometheus |
| **OctoRPKI** | Go | RRDP/rsync, RTR, Kubernetes native |
| **FORT** | C | High performance, minimal deps |
| **rpki-client** | C (OpenBSD) | Portable, privilege separation |
| **RPKI Validator (RIPE)** | Java | Legacy, GUI, being retired |

---

## Beyond ROAs: Path Validation

### ASPA (Autonomous System Provider Authorization)

```mermaid
graph TB
    subgraph "ASPA Records"
        ASPA1[AS 65001<br/>Providers: 65002, 65003]
        ASPA2[AS 65002<br/>Providers: 3356, 174]
        ASPA3[AS 65003<br/>Providers: 6939]
    end

    subgraph "Validation Logic"
        PATH[Received Path: 65001 65002 3356]
        CHECK{Check each<br/>adjacent pair}
        CHECK -->|65001→65002| PROV1[65002 in<br/>65001 providers? YES]
        CHECK -->|65002→3356| PROV2[3356 in<br/>65002 providers? YES]
        PROV1 --> VALID[Path VALID]
        PROV2 --> VALID
    end
```

| Aspect | ROA | ASPA |
|--------|-----|------|
| **Scope** | Origin validation only | Full AS path validation |
| **Protection** | Hijacks, origin leaks | Leaks, path forgery |
| **Deployment** | Mature (50%+ prefixes) | Early (growing rapidly) |
| **RFC** | RFC 6482 | RFC 9235 |

### BGPsec (BGP Security)

- **Path signatures**: Each AS signs the path segment it adds
- **Cryptographic**: ECDSA P-256, per-update signatures
- **Challenge**: CPU overhead, partial deployment, key management
- **Status**: Standardized (RFC 8205), limited production deployment
- **Alternative**: ASPA + ROV provides 90%+ protection with lower cost

---

## Route Filtering Best Practices

### Inbound Filtering (What You Accept)

```mermaid
graph TB
    PEER[Peer/Transit Session] --> MAXPREF[Max-Prefix Limit]
    MAXPREF --> BOGON[Bogon Filter<br/>RFC 1918, 6598, Unallocated]
    BOGON --> RPKI[RPKI ROV<br/>Reject Invalid]
    RPKI --> ASPA[ASPA Validation<br/>Reject Invalid Paths]
    ASPA --> IRR[IRR Filtering<br/>RADB, ALTDB, PeeringDB]
    IRR --> CUSTOM[Custom Policy<br/>Communities, AS-Path]
    CUSTOM --> ACCEPT[Accept into RIB]
```

### Outbound Filtering (What You Announce)

| Filter | Purpose |
|--------|---------|
| **Only Own Prefixes** | Never announce unallocated space |
| **No Leaks** | Customer routes → peers/providers only (not peer→peer) |
| **Aggregation** | Announce aggregate, suppress more specifics |
| **Community Tagging** | `NO_EXPORT`, `NO_ADVERTISE`, prepending |

### IRR (Internet Routing Registry) Objects

| Object | Purpose |
|--------|---------|
| **route/route6** | Prefix + Origin AS + Source |
| **aut-num** | AS policy: import/export, peers |
| **as-set** | Group of ASNs (customers, peers) |
| **mntner** | Maintainer authentication |

---

## Operational Security Practices

### Prefix Management

- [ ] **RPKI ROAs** for all prefixes (including aggregates)
- [ ] **MaxLength** set appropriately (usually = prefix length)
- [ ] **ROA for aggregates** + **ROAs for more specifics** if announced
- [ ] **Monitor ROA expiration** (certificates expire annually)

### BGP Session Hardening

- [ ] **TTL Security** (GTSM): `ttl-security hops 1` / `ebgp-multihop 2`
- [ ] **MD5 / TCP-AO**: Session authentication
- [ ] **Max-Prefix**: Limit with warning + restart
- [ ] **BGP Graceful Restart**: Preserve forwarding during restart

### Monitoring & Alerting

| Check | Tool | Frequency |
|-------|------|-----------|
| **RPKI Invalid Count** | Routinator metrics, BGPmon | Real-time |
| **Route Leak Detection** | bgpstream, CAIDA, RIPE RIS | Continuous |
| **Hijack Alerts** | BGPmon, Cloudflare Radar, RIPE NCC | Real-time |
| **Prefix Visibility** | RIPE RIS, RouteViews, Isolario | Daily |
| **AS Path Anomalies** | Custom analytics | Continuous |

### Incident Response

```mermaid
graph TB
    DETECT[Detect: Monitoring Alert] --> CLASSIFY{Classify}
    CLASSIFY -->|Hijack| HIJACK[Contact Upstream/IXP<br/>Origin AS<br/>Law Enforcement]
    CLASSIFY -->|Leak| LEAK[Contact Leaking AS<br/>Upstream Providers]
    CLASSIFY -->|Misconfig| CONFIG[Fix Local Config<br/>Re-announce Correct]
    HIJACK --> DOCUMENT[Document: Timeline,<br/>Impact, Root Cause]
    LEAK --> DOCUMENT
    CONFIG --> DOCUMENT
    DOCUMENT --> PREVENT[Implement Prevention:<br/>Better Filtering,<br/>RPKI, ASPA]
```

---

## Routing Security Adoption Metrics (2024)

| Metric | Global | Tier 1 | Content/CDN | Enterprise |
|--------|--------|--------|-------------|------------|
| **ROA Coverage** | ~50% prefixes | >90% | >95% | ~30% |
| **ROV Deployment** | ~35% ASes | >80% | >90% | ~20% |
| **ASPA Deployment** | ~15% ASes | Growing | Growing | Low |
| **BGPsec Deployment** | <1% | Minimal | Minimal | None |

---

## Checklist: Routing Security Baseline

- [ ] **RPKI**: ROAs created for all announced prefixes
- [ ] **ROV**: Validators deployed, RTR sessions to border routers
- [ ] **ROV Policy**: Reject Invalid, prefer Valid over NotFound
- [ ] **ASPA**: Published for your AS (if provider/customer relationships)
- [ ] **IRR**: route/route6 and aut-num objects current
- [ ] **Filtering**: Inbound bogon, max-prefix, RPKI, IRR
- [ ] **Filtering**: Outbound leak prevention (customer→peer only)
- [ ] **Session Security**: TCP-AO/MD5, TTL security, GR
- [ ] **Monitoring**: Real-time hijack/leak alerts configured
- [ ] **Runbook**: Documented incident response procedures

---

## Further Reading

- **RFC 6480/6481/6482** — RPKI Architecture, ROAs
- **RFC 8210** — RTR Protocol (RPKI to Router)
- **RFC 8205** — BGPsec Protocol
- **RFC 9234** — BGP Prefix Origin Validation (ROV)
- **RFC 9235** — ASPA
- **RFC 7454** — BGP Operations and Security
- **MANRS** — <https://manrs.org> (Mutually Agreed Norms for Routing Security)
- **RPKI Deploy360** — <https://deploy360.ripe.net/rpki/>
- **Cloudflare Radar** — <https://radar.cloudflare.com/> (Routing security dashboard)
- **BGPStream** — <https://bgpstream.caida.org/> (Real-time BGP analysis)

---

## Summary

| Layer | Mechanism | Protection |
|-------|-----------|------------|
| **Origin** | RPKI ROA + ROV | Hijacks, unauthorized origins |
| **Path** | ASPA | Leaks, path forgery |
| **Path (Strong)** | BGPsec | Cryptographic path validation |
| **Policy** | IRR + Communities | Leak prevention, intent signaling |
| **Session** | TCP-AO, TTL Sec, GR | Session hijack, DoS, flaps |
| **Operations** | Monitoring, Runbooks | Rapid detection/response |

---

*Previous: [04. DNS Infrastructure at Scale](../04-dns-infrastructure-scale/README.md) | Next: [06. Internet Measurement & Atlas](../06-internet-measurement-atlas/README.md)*

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Routing (Module 06)](../06-routing/README.md) | Bgp Security | RPKI/BGPsec |
| [Network Security (Module 09)](../09-network-security/README.md) | Secure Routing | ROV/ASPA |
| [Network Layer (Module 05)](../05-network-layer/README.md) | Ipv6 | IPv6 security |


<div align="center">
**[⬆ Back to Top](#05-internet-routing-security)** | **[📖 Module Index](../README.md)** | **[← Previous](../04-dns-infrastructure-scale/README.md)** | **[Next →](../06-internet-measurement-atlas/README.md)**
</div>
