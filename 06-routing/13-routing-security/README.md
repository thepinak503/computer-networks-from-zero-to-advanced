# 06.13 Routing Security

> **Module**: [06 Routing](../README.md) | **Topic**: 13 of 14 | **Estimated Time**: 45-60 min

---

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Explain routing security threats: hijacking, leaks, spoofing
- [ ] Understand RPKI/ROA for origin validation
- [ ] Understand BGPsec for path validation
- [ ] Apply prefix filtering, max-prefix, GTSM
- [ ] Explain MANRS (Mutually Agreed Norms for Routing Security)

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [12 Segment Routing](../12-segment-routing/README.md) | [Module 06: Routing](../README.md) | [14 Data Plane Programming](../14-data-plane-programming/README.md) |

**Breadcrumb**: [Home](../../README.md) > [Module 06](../README.md) > **06.13 Routing Security**

---

## 📖 Related Topics

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Path Vector (BGP)](../05-path-vector-bgp/README.md) | 06.5 | BGP security fundamentals |
| [BGP in Practice](../11-bgp-in-practice/README.md) | 06.11 | RPKI configuration, operational practices |
| [Network Security](../../09-network-security/01-security-principles-threat-models/README.md) | 09.1 | Security principles, threat models |
| [Modern Internet Architecture](../../15-modern-internet-architecture/05-internet-routing-security/README.md) | 15.5 | RPKI deployment, ROV, ASPA |
| [Advanced Networking](../../16-advanced-networking/02-advanced-bgp/README.md) | 16 | BGPsec, BMP, FlowSpec |

---

## 🔑 Key Concepts

### Routing Security Threat Model

```mermaid
graph TB
    subgraph Threats[Routing Security Threats]
        H1[Prefix Hijacking<br/>Unauthorized origin]
        H2[Route Leaks<br/>Valley-free violation]
        H3[Path Spoofing<br/>Fake AS_PATH]
        H4[Session Hijacking<br/>TCP RST, MITM]
        H5[Data Plane Attacks<br/>Blackhole, Redirect]
    end
    
    subgraph Defenses[Defense Layers]
        D1[Prefix Filtering<br/>Ingress/Egress]
        D2[RPKI/ROA<br/>Origin Validation]
        D3[BGPsec<br/>Path Validation]
        D4[Session Security<br/>GTSM, TCP-AO, MD5]
        D5[Monitoring<br/>BMP, Route Views, RPKI]
    end
    
    Threats --> Defenses
    
    style Threats fill:#ffcdd2
    style Defenses fill:#e8f5e9
```

### Attack Types

| Attack | Description | Impact | Mitigation |
|--------|-------------|--------|------------|
| **Prefix Hijack** | Attacker originates victim's prefix | Traffic diversion, MITM, DoS | RPKI/ROA, prefix filtering |
| **Sub-Prefix Hijack** | More specific prefix (e.g., /24 vs /20) | Higher priority in LPM | RPKI maxLength, filtering |
| **Route Leak** | Valley-free violation (transit leaked) | Suboptimal paths, congestion | ASPA, prefix filtering, AS_PATH policy |
| **AS_PATH Spoofing** | Prepend/forge AS_PATH | Bypass policies, hijack | BGPsec, ASPA |
| **BGP Session Attack** | TCP RST, MITM on TCP/179 | Session flap, route withdrawal | GTSM, TCP-AO, MD5 |
| **Data Plane Attack** | Forward to wrong next-hop | Blackhole, surveillance | uRPF, SAVI |

---

## 🛡️ RPKI (Resource Public Key Infrastructure)

### RPKI Architecture

```mermaid
graph TB
    TA[Trust Anchors<br/>5 RIRs: ARIN, RIPE, APNIC, LACNIC, AFRINIC] -->|Issue| CA[RPKI CA]
    CA -->|Sign| ROA[ROA: Prefix + MaxLen + Origin AS]
    ROA -->|Publish| REPO[RPKI Repository<br/>rsync / RRDP / HTTPS]
    REPO -->|Fetch| VAL[Relying Party Validator<br/>Routinator, OctoRPKI, FORT]
    VAL -->|VRP Feed| RTR[RTR Protocol<br/>RFC 8210]
    RTR -->|VRP| BGP[BGP Router]
```

### ROA (Route Origin Authorization)

| Field | Description |
|-------|-------------|
| **Prefix** | e.g., `192.168.0.0/16` |
| **MaxLength** | Max prefix length allowed (e.g., `/24`) |
| **Origin AS** | Authorized ASN (e.g., `65001`) |

### Validation Outcomes

| State | Condition | Recommended Action |
|-------|-----------|-------------------|
| **Valid** | ROA exists matching prefix + ASN, length ≤ MaxLength | **Prefer** (LP +50) |
| **Invalid** | ASN mismatch OR prefix longer than MaxLength | **Reject** or **Deprefer** (LP -50) |
| **NotFound** | No ROA covering prefix | **Accept** (default) or **Deprefer** |

### RPKI Deployment Status (2024)

| Metric | Value |
|--------|-------|
| **ROAs Published** | ~500k+ |
| **Prefixes Covered** | ~40% of IPv4, ~60% of IPv6 |
| **VRP Entries** | ~1M+ |
| **Major Validators** | Routinator, OctoRPKI, FORT, RPKI Client |
| **Route Origin Validation (ROV)** | Deployed by major Tier 1s, IXPs, CDNs |

---

## 🔐 BGPsec (BGP Security) — RFC 8205

### What is BGPsec?

> **Cryptographic path validation** — Each AS signs the path with its private key; receivers verify chain of trust

### BGPsec Capability

```mermaid
sequenceDiagram
    participant A as AS 65001
    participant B as AS 65002
    participant C as AS 65003
    
    A->>B: UPDATE + SIG(65001, NLRI, AS_PATH=65001)
    B->>C: UPDATE + SIG(65002, NLRI, AS_PATH=65002,65001) + SIG(65001)
    C->>C: Verify SIG(65001), SIG(65002) using RPKI certs
```

### BGPsec Attributes

| Attribute | Code | Purpose |
|-----------|------|---------|
| **BGPsec_Path** | 17 | Replaces AS_PATH, carries signatures |
| **Algorithm** | — | ECDSA P-256 (mandatory), Ed25519 |

### BGPsec Challenges

| Challenge | Status |
|-----------|--------|
| **Key Management** | RPKI router certificates (RFC 8209) |
| **Performance** | Sig verification per update (hardware assist needed) |
| **Deployment** | Incremental (partial deployment = partial security) |
| **Backward Compat** | Non-BGPsec peers ignore BGPsec_Path |

> **Current Status**: Limited production deployment; RPKI/ROA is primary defense today

---

## 🛡️ Operational Security Controls

### 1. Prefix Filtering (MANRS Action 1)

```cisco
! Inbound: Explicit allow list
ip prefix-list PEER_IN seq 5 permit 10.10.0.0/16 le 24
ip prefix-list PEER_IN seq 10 deny 0.0.0.0/0
ip prefix-list PEER_IN seq 15 deny 10.0.0.0/8 le 32   ! Bogons
ip prefix-list PEER_IN seq 20 deny 127.0.0.0/8 le 32
ip prefix-list PEER_IN seq 25 deny 169.254.0.0/16 le 32
ip prefix-list PEER_IN seq 30 deny 172.16.0.0/12 le 32
ip prefix-list PEER_IN seq 35 deny 192.168.0.0/16 le 32
ip prefix-list PEER_IN seq 40 deny 224.0.0.0/4 le 32  ! Multicast
ip prefix-list PEER_IN seq 45 deny 240.0.0.0/4 le 32  ! Reserved
!
route-map PEER_IN_POLICY permit 10
 match ip address prefix-list PEER_IN
!
router bgp 65001
 neighbor 192.168.1.2 route-map PEER_IN_POLICY in
```

### 2. Max-Prefix Limits (MANRS Action 2)

```cisco
neighbor 192.168.1.2 maximum-prefix 5000 80 warning-only
neighbor 192.168.1.2 maximum-prefix 10000 90 restart 30
```

### 3. GTSM (Generalized TTL Security Mechanism) — RFC 5082

```cisco
neighbor 192.168.1.2 ttl-security hops 1
! Sets TTL=255, expects TTL=254 (directly connected)
! Drops packets with TTL < 254 (spoofed from afar)
```

### 4. TCP-AO (TCP Authentication Option) — RFC 5925

```cisco
! Modern replacement for MD5
key chain BGP_KEYS
 key 1
  key-string SUPER_SECRET
  cryptographic-algorithm hmac-sha-256
  send-lifetime 00:00:00 Jan 1 2024 infinite
  accept-lifetime 00:00:00 Jan 1 2024 infinite
!
router bgp 65001
 neighbor 192.168.1.2 ao key-chain BGP_KEYS include-tcp-options
```

### 5. uRPF (Unicast Reverse Path Forwarding) — RFC 3704

```cisco
interface GigabitEthernet0/1
 ip verify unicast source reachable-via rx allow-default
! Strict mode: packet must arrive on best return path interface
! Loose mode: source must exist in RIB (any interface)
```

---

## 📜 MANRS (Mutually Agreed Norms for Routing Security)

### Four Actions

| Action | Description | Implementation |
|--------|-------------|----------------|
| **1. Filtering** | Prevent incorrect routing info | Prefix filters, max-prefix, AS_PATH filters |
| **2. Anti-Spoofing** | Prevent source IP spoofing | uRPF, SAVI, ACLs |
| **3. Coordination** | Maintain contact info | PeeringDB, IRR, RPKI, abuse@ contacts |
| **4. Global Validation** | Publish ROAs, validate | RPKI ROA creation, ROV deployment |

### MANRS Readiness Checklist

- [ ] Prefix filtering on all eBGP sessions (in/out)
- [ ] Max-prefix limits with warning/tear-down
- [ ] GTSM or TCP-AO on all eBGP sessions
- [ ] RPKI ROAs created for all originated prefixes
- [ ] ROV (Route Origin Validation) enabled on all eBGP
- [ ] Contact info in PeeringDB, IRR, RPKI
- [ ] IRR objects (route/route6) registered
- [ ] Participation in routing security community (MANRS, NANOG, RIPE)

---

## 📋 Summary Checklist

- [ ] Threats: Hijacking, leaks, spoofing, session attacks
- [ ] RPKI/ROA: Origin validation (Valid/Invalid/NotFound) — primary defense today
- [ ] BGPsec: Path validation with signatures — limited deployment
- [ ] Operational: Prefix filtering, max-prefix, GTSM/TCP-AO, uRPF
- [ ] MANRS: 4 actions (Filtering, Anti-spoofing, Coordination, Validation)
- [ ] Monitoring: BMP, Route Views, RPKI validators, IRR
- [ ] Best practice: Defense in depth (filtering + RPKI + session security + monitoring)

---

## 🧪 Quick Self-Test

<details>
<summary><b>Q1: What is the difference between prefix hijack and route leak?</b></summary>
Hijack: Unauthorized AS originates prefix. Leak: Authorized AS propagates prefix violating valley-free (e.g., transit→transit).
</details>

<details>
<summary><b>Q2: What does RPKI ROA MaxLength control?</b></summary>
Maximum prefix length allowed. Prevents sub-prefix hijacks (e.g., /20 with maxLen /24 blocks /25+).
</details>

<details>
<summary><b>Q3: Why is BGPsec not widely deployed?</b></summary>
Performance (sig verification), key management complexity, partial deployment value, hardware support needed.
</details>

<details>
<summary><b>Q4: What is GTSM and how does it protect BGP?</b></summary>
Sets TTL=255, expects TTL=254. Drops spoofed packets from >1 hop away (TTL would be lower).
</details>

<details>
<summary><b>Q5: What are the 4 MANRS actions?</b></summary>
1) Filtering, 2) Anti-spoofing, 3) Coordination, 4) Global Validation.
</details>

---

## 📚 Further Reading

- **RFC 6482** — RPKI/ROA
- **RFC 8210** — RTR Protocol
- **RFC 8205** — BGPsec
- **RFC 8209** — RPKI Router Certificates
- **RFC 5082** — GTSM
- **RFC 5925** — TCP-AO
- **RFC 3704** — uRPF
- MANRS: https://www.manrs.org/
- [Module 06.11: BGP in Practice](../11-bgp-in-practice/README.md)
- [Module 15.5: Internet Routing Security](../../15-modern-internet-architecture/05-internet-routing-security/README.md)

---

<div align="center">

**[⬆ Top](#0613-routing-security)** | **[⬅ Prev: Segment Routing](../12-segment-routing/README.md)** | **[📖 Module Index](../README.md)** | **[➡ Next: Data Plane Programming →](../14-data-plane-programming/README.md)**

</div>