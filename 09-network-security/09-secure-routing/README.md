# 09. Secure Routing — RPKI, BGPsec, ROA, ROV

> **Navigation:** [Home](../../../README.md) > [Module 09](../README.md) > **Secure Routing**

---

## 🎯 Learning Objectives

- [ ] Explain BGP vulnerabilities: prefix hijack, route leak, path manipulation
- [ ] Describe RPKI architecture: ROA, CA, repository, validator
- [ ] Implement Route Origin Validation (ROV) on routers
- [ ] Understand BGPsec: path validation, ASPA, deployment challenges
- [ ] Design secure routing policy: MANRS, prefix filtering, max-prefix

---

## ⚠️ BGP Security Problem

```mermaid
graph LR
    AS1[AS 100\nLegitimate Owner\n192.0.2.0/24] --> Internet
    AS2[AS 200\nHijacker] --> Internet
    AS3[AS 300\nVictim Traffic] --> Internet
    
    AS2 -.->|Announces 192.0.2.0/24\nShorter AS Path| AS3
    AS3 -.->|Traffic Diverted| AS2
    
    style AS2 fill:#ffcdd2
    style AS3 fill:#fff3e0
```

| Attack Type | Description | Impact | Example |
|-------------|-------------|--------|---------|
| **Prefix Hijack** | Unauthorized AS announces victim's prefix | Traffic interception, blackhole, impersonation | YouTube 2008 (Pakistan Telecom) |
| **Sub-Prefix Hijack** | More specific prefix (/25 vs /24) | Always preferred (longest match) | Cryptocurrency theft (2018) |
| **Route Leak** | AS propagates routes beyond policy | Suboptimal path, surveillance, DoS | Google 2017 (Vodafone/Ivory Coast) |
| **Path Manipulation** | Prepend, truncate, forge AS_PATH | Traffic steering, avoid detection | Nation-state routing attacks |
| **BGP Session Attack** | RST injection, TTL exploit | Session reset, route flap | RFC 7454 mitigations |

---

## 🔐 RPKI — Resource Public Key Infrastructure (RFC 6480/6481/6482/6810/6811)

### Architecture

```mermaid
graph TB
    IANA[IANA\nRoot Trust Anchor]
    RIR1[RIR: ARIN]
    RIR2[RIR: RIPE NCC]
    RIR3[RIR: APNIC]
    RIR4[RIR: LACNIC]
    RIR5[RIR: AFRINIC]
    
    IANA --> RIR1
    IANA --> RIR2
    IANA --> RIR3
    IANA --> RIR4
    IANA --> RIR5
    
    RIR1 --> LIR1[LIR / ISP\nCA Certificate]
    RIR2 --> LIR2[LIR / ISP]
    RIR3 --> LIR3[LIR / ISP]
    
    LIR1 --> ROA1[ROA\n192.0.2.0/24 → AS 64500\nMax Length: 24]
    LIR1 --> ROA2[ROA\n2001:db8::/32 → AS 64500\nMax Length: 48]
    LIR2 --> ROA3[ROA\n203.0.113.0/24 → AS 65000]
    
    ROA1 --> Repo[RPKI Repository\nrsync / RRDP]
    ROA2 --> Repo
    ROA3 --> Repo
    
    Repo --> Validator[Relying Party Validator\nRoutinator, OctoRPKI, FORT]
    Validator --> Cache[Validated Cache\nROA Payloads]
    Cache --> Router[Router\nRTR Protocol (RFC 8210)]
    
    style IANA fill:#e3f2fd
    style Repo fill:#fff3e0
    style Validator fill:#e8f5e9
    style Router fill:#fce4ec
```

### ROA — Route Origin Authorization

| Field | Description |
|-------|-------------|
| **Prefix** | IP prefix (e.g., 192.0.2.0/24) |
| **Max Length** | Maximum prefix length allowed (e.g., /24 means only /24, not /25) |
| **AS Number** | Authorized origin AS (e.g., AS 64500) |
| **Trust Anchor** | Root CA (RIR) that validates chain |

### ROA Validation States (RFC 6811)

| State | Condition | Action |
|-------|-----------|--------|
| **Valid** | Prefix covered by ROA, origin AS matches, length ≤ maxLength | **Prefer** (higher local pref) |
| **Invalid** | Prefix covered but origin AS mismatch OR length > maxLength | **Drop** (or low local pref) |
| **NotFound** | No ROA covering prefix | **Accept** (default) or policy-defined |

> **Best Practice**: Drop **Invalid**. For **NotFound**, accept but monitor. Never drop NotFound globally (breaks Internet).

---

## 🌐 RPKI Deployment — Route Origin Validation (ROV)

### Router Configuration (Cisco IOS-XR)

```cisco
! RPKI Validator Connection
rpki server 10.1.1.100
 transport ssh port 3323
 username rpki-user password <secret>
 preference 1
 purge-time 3600
!

! Route Policy for ROV
route-policy RPKI-OV
  if validation-state is invalid then
    drop
  elseif validation-state is valid then
    set local-preference 200
  else
    set local-preference 100  ! NotFound
  endif
end-policy
!

! Apply to BGP Neighbors
router bgp 64500
  address-family ipv4 unicast
    bgp bestpath origin-as use validity
    bgp bestpath origin-as allow invalid  ! Optional: don't drop, just deprioritize
  !
  neighbor 192.0.2.1
    address-family ipv4 unicast
      route-policy RPKI-OV in
    !
  !
!
```

### RPKI Validator Software

| Validator | Language | Features |
|-----------|----------|----------|
| **Routinator** | Rust | RRDP/rsync, RTR, HTTP API, Prometheus, TAL management |
| **OctoRPKI** | Go | RRDP/rsync, RTR, Kubernetes, high performance |
| **FORT** | C | Lightweight, OpenBSD, RTR server |
| **RPKI Client** | C | OpenBSD base, rsync only, simple |
| **StayRTR** | Rust | RTR proxy, caching, multiple backends |

---

## 🛡️ BGPsec — Path Validation (RFC 8205/8206/8207/8208/8209)

| Aspect | RPKI (Origin) | BGPsec (Path) |
|--------|---------------|---------------|
| **Validates** | Origin AS only | **Entire AS_PATH** |
| **Mechanism** | ROA (signed prefix→AS) | Digital signature per hop |
| **Key** | RPKI certificate hierarchy | Router keys (per-AS, per-router) |
| **Overhead** | Low (ROA ~1KB) | High (signature per update, ~100 bytes) |
| **Deployment** | **Widely deployed** (~50% prefixes) | **Minimal** (chicken-egg, CPU, key mgmt) |
| **Backward Compat** | Yes (new BGP attr) | No (new BGPsec_PATH attribute) |

### BGPsec Flow

```mermaid
sequenceDiagram
    participant AS1[AS 100\nOrigin]
    participant AS2[AS 200\nTransit]
    participant AS3[AS 300\nReceiver]
    
    AS1->>AS2: UPDATE + BGPsec_Path\nSig_AS100(prefix, AS100, AS200)
    AS2->>AS2: Verify Sig_AS100\nAdd Sig_AS200(prefix, AS100, AS200, AS300)
    AS2->>AS3: UPDATE + BGPsec_Path\nSig_AS100, Sig_AS200
    AS3->>AS3: Verify Both Signatures\nPath Validated!
```

> **Reality Check**: BGPsec deployment is negligible (< 1% of prefixes). **ASPA (Autonomous System Provider Authorization)** is the pragmatic alternative gaining traction.

---

## 📋 ASPA — Autonomous System Provider Authorization (RFC 9118)

| Feature | Description |
|---------|-------------|
| **Purpose** | Authorize provider-customer relationships (not full path) |
| **Object** | ASPA object in RPKI (Customer AS → Set of Provider ASes) |
| **Validation** | At receiver: check each AS hop is authorized provider of previous |
| **Deployability** | Only customer needs to publish; providers don't need keys |
| **Status** | Standardized 2022, growing adoption |

```mermaid
graph LR
    Customer[AS 100\nCustomer] --> Provider1[AS 200\nProvider 1]
    Customer --> Provider2[AS 300\nProvider 2]
    
    ASPA[ASPA Object\nCustomer: 100\nProviders: {200, 300}] --> Repo[RPKI Repo]
    Repo --> Validator
    Validator --> Router
    
    style ASPA fill:#e3f2fd
```

---

## 📏 Secure Routing Best Practices (MANRS + Beyond)

### MANRS (Mutually Agreed Norms for Routing Security)

| Action | Implementation |
|--------|----------------|
| **Filtering** | Ingress: accept only customer prefixes. Egress: announce only own/customer prefixes. |
| **Anti-Spoofing** | uRPF (strict/loose), BCP 38 ingress filtering on customer edges |
| **Coordination** | Maintain PeeringDB, IRR, RPKI, NOC contact |
| **Global Validation** | Deploy ROV, publish ROAs, monitor ASPA |

### Prefix Filtering Checklist

| Filter | Inbound (from Peer/Customer) | Outbound (to Peer/Transit) |
|--------|------------------------------|----------------------------|
| **Bogon/Martian** | Drop RFC 1918, 127/8, 0/8, 224+/4, unallocated | Never announce |
| **Max Prefix** | Limit per neighbor (e.g., 5000) | Limit per customer |
| **Prefix Length** | Reject > /24 (IPv4), > /48 (IPv6) | Enforce customer allocations |
| **RPKI ROV** | Drop Invalid, prefer Valid | Publish ROAs for all prefixes |
| **AS Path** | Reject private AS (64512-65534), length > 50 | No prepend beyond policy |
| **IRR/DB** | Cross-check with RADb/RIPE/APNIC | Register routes |

---

## 🔧 Operational Tooling

| Tool | Purpose |
|------|---------|
| **bgpq4** | Generate prefix-lists from IRR/RPKI |
| **Routinator/OctoRPKI** | RPKI validator + RTR server |
| **BGPalerter** | Real-time hijack/leak alerts (webhook, Slack, PagerDuty) |
| **RIPEstat / BGPlay** | Historical route visualization |
| **Cloudflare Radar / Cisco BGPStream** | Public BGP monitoring |
| **RPKI Monitor** | ROA publication status, validity checks |

---

## ✅ Self-Check Questions

1. **Recall**: What three validation states does ROV define? Which should be dropped?
2. **Explain**: Why does a /25 hijack beat a legitimate /24? How does MaxLength in ROA prevent this?
3. **Compare**: RPKI vs BGPsec vs ASPA. What does each validate? Which is deployed?
4. **Apply**: Configure ROV on a router: drop Invalid, prefer Valid, accept NotFound with local-pref 100.
5. **Design**: You're an ISP onboarding a new customer with 192.0.2.0/24. List all filters you apply inbound/outbound.
6. **Troubleshoot**: Your router drops a legitimate prefix as "Invalid". Debug steps?

---

## 🔗 Related Topics & Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| [DDoS Mitigation](../08-ddos-mitigation/README.md) | 09 | **Previous topic** — BGP FlowSpec for DDoS |
| [Routing (BGP)](../../06-routing/05-bgp/README.md) | 06 | **Module 06** — BGP fundamentals, attributes, policy |
| [BGP Security](../../06-routing/13-routing-security/README.md) | 06 | TTL security, GTSM, session protection |
| [RPKI in Modern Internet](../../15-modern-internet-architecture/05-internet-routing-security/README.md) | 15 | **Module 15** — RPKI deployment, ROV, ASPA, ROA |
| [Network Security Monitoring](../12-security-monitoring-siem/README.md) | 09 | BGP anomaly detection (hijack, leak alerts) |
| [Threat Intelligence](../11-threat-intelligence/README.md) | 09 | BGP threat feeds (BGPStream, RIPE RIS) |
| [Cryptography Foundations](../02-cryptography-foundations/README.md) | 09 | PKI, certificates, signatures for RPKI/BGPsec |

---

## 📖 Key References

| Reference | Link |
|-----------|------|
| RFC 6480/6481/6482 | [RPKI Architecture](https://www.rfc-editor.org/rfc/rfc6480) |
| RFC 6810/6811 | [ROA Profile / ROV](https://www.rfc-editor.org/rfc/rfc6811) |
| RFC 8210 | [RTR Protocol](https://www.rfc-editor.org/rfc/rfc8210) |
| RFC 8205-8209 | [BGPsec](https://www.rfc-editor.org/rfc/rfc8205) |
| RFC 9118 | [ASPA](https://www.rfc-editor.org/rfc/rfc9118) |
| MANRS | [Routing Security Best Practices](https://www.manrs.org/) |
| NIST SP 800-189 | [RPKI Deployment Guide](https://csrc.nist.gov/publications/detail/sp/800-189/final) |
| RIPE NCC | [RPKI Training](https://www.ripe.net/support/training/material) |

---

## 🧭 Navigation

| Previous | Next |
|----------|------|
| [08. DDoS Mitigation](../08-ddos-mitigation/README.md) | [10. Network Segmentation](../10-network-segmentation/README.md) |