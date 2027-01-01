[Home](../../README.md)
> [Module 00: Introduction to Computer Networks](../README.md)
> Security-First Preview

[← Previous Topic](../09-common-misconceptions/README.md)
[Module Index](../README.md)

---

# Security-First Preview

> **Prerequisites**: [Common Misconceptions](../09-common-misconceptions/README.md)  
> **Estimated Time**: 30-40 minutes  
> **Learning Objective**: Understand why security must be designed in from the start, not bolted on later

---

## 🎯 Learning Outcomes

By the end of this topic, you will be able to:

- [ ] Explain why "security first" is a network design principle
- [ ] Identify the CIA triad in networking context
- [ ] Recognize common network attack vectors
- [ ] Map security controls to network layers
- [ ] Apply a security mindset to protocol and architecture decisions

---

## 📖 Why Security First?

> **"Security is not a feature. It's a property of the system."**

Networks were originally designed for **trusted environments** (ARPANET: known universities, military). The Internet inherited this trust model:
- No authentication in IP, TCP, UDP, ICMP
- No encryption in DNS, BGP, NTP, DHCP
- No integrity verification in routing

**Result**: Every protocol needed retrofitting (IPsec, DNSSEC, TLS, RPKI, DoH, QUIC...).

---

## 🔐 The CIA Triad in Networking

```mermaid
graph TD
    CIA[CIA Triad]
    CIA --> C[Confidentiality<br/>Encryption, Access Control]
    CIA --> I[Integrity<br/>Checksums, Signatures, MACs]
    CIA --> A[Availability<br/>Redundancy, DDoS Protection, QoS]
    
    style C fill:#e3f2fd
    style I fill:#fff3e0
    style A fill:#e8f5e9
```

| Property | Network Meaning | Key Mechanisms |
|----------|-----------------|----------------|
| **Confidentiality** | Only authorized parties read data | TLS, IPsec, WireGuard, MACsec, WPA3 |
| **Integrity** | Data not modified in transit | TLS AEAD, IPsec AH/ESP, TCP checksum (weak) |
| **Availability** | Network services accessible when needed | Anycast, load balancing, DDoS scrubbing, redundancy |

---

## 🎯 Attack Vectors by Layer

| Layer | Attacks | Defenses |
|-------|---------|----------|
| **Physical** | Wiretapping, fiber tapping, jamming | Fiber (harder to tap), TEMPEST, spread spectrum |
| **Data Link** | MAC flooding, VLAN hopping, ARP spoofing | Port security, DAI, DHCP snooping, 802.1X |
| **Network** | IP spoofing, BGP hijack, ICMP redirect, fragmentation | uRPF, RPKI/ROA, RA guard, PMTUD security |
| **Transport** | TCP SYN flood, RST injection, port scanning | SYN cookies, TCP-AO, port knocking, firewalls |
| **Application** | DNS cache poisoning, HTTP injection, TLS downgrade | DNSSEC, DoH/DoT, HSTS, certificate pinning |

---

## 🛡️ Defense in Depth: Layered Security

```mermaid
graph TB
    subgraph "Defense in Depth"
        P[Perimeter<br/>Firewall, DDoS, WAF]
        N[Network<br/>Segmentation, Encryption, Monitoring]
        H[Host<br/>EDR, Hardening, Patch Mgmt]
        A[Application<br/>Secure Code, AuthZ, Input Val]
        D[Data<br/>Encryption, Classification, DLP]
        I[Identity<br/>Zero Trust, MFA, PAM]
    end
    
    P --> N --> H --> A --> D --> I
    
    style P fill:#ffcdd2
    style N fill:#ffe0b2
    style H fill:#fff9c4
    style A fill:#c8e6c9
    style D fill:#b2dfdb
    style I fill:#d1c4e9
```

**No single layer is sufficient.** Attackers bypass one layer; next must catch them.

---

## 🔑 Key Security Concepts for Networkers

### Zero Trust Networking
> **"Never trust, always verify"**

| Traditional | Zero Trust |
|-------------|------------|
| Trust inside perimeter | No trusted network |
| VPN = access | Identity + device + context = access |
| Network segmentation | Micro-segmentation (per workload) |
| Implicit trust | Continuous verification |

### Encryption in Transit: Where It Lives

| Protocol | Layer | Scope | Use Case |
|----------|-------|-------|----------|
| **MACsec** | Data Link | Hop-by-hop | Data center, metro Ethernet |
| **IPsec** | Network | Host-to-host / Site-to-site | VPN, overlay networks |
| **WireGuard** | Network | Host-to-host | Modern VPN, simple config |
| **TLS 1.3** | Transport | Process-to-process | HTTPS, API, gRPC, SMTP |
| **DTLS** | Transport | Datagram | VoIP, IoT, QUIC |
| **QUIC** | Transport+App | End-to-end | HTTP/3, future transport |

---

## 🚨 Common Network Security Failures

| Failure | Root Cause | Prevention |
|---------|------------|------------|
| **BGP Hijack** | No route validation | RPKI/ROA, IRR filtering, MANRS |
| **DNS Spoofing** | No validation | DNSSEC, DoT/DoH, validating resolvers |
| **TLS Stripping** | Downgrade attack | HSTS, preload lists, certificate pinning |
| **Credential Leak** | Plaintext protocols | Encrypt everything (TLS, SSH, IPsec) |
| **Lateral Movement** | Flat network | Micro-segmentation, zero trust |
| **DDoS** | No capacity/mitigation | Anycast, scrubbing, rate limiting |
| **Supply Chain** | Compromised device/software | SBOM, signed images, reproducible builds |

---

## 🧭 Security Mindset Checklist

When designing or reviewing any network system:

```mermaid
flowchart TD
    A[Design Decision] --> B{What if attacker<br/>controls this link?}
    B --> C{What if this device<br/>is compromised?}
    C --> D{What if this protocol<br/>message is forged?}
    D --> E{What if this data<br/>is intercepted?}
    E --> F{What if this service<br/>is unavailable?}
    F --> G[Add: Encryption, Auth,<br/>Validation, Redundancy,<br/>Monitoring, Limits]
```

### Questions for Every Component
- [ ] **Confidentiality**: Is data encrypted in transit? At rest?
- [ ] **Integrity**: Can tampering be detected? By whom?
- [ ] **Authentication**: Who/what is on the other end? How verified?
- [ ] **Authorization**: What is this identity allowed to do?
- [ ] **Accountability**: Can actions be traced to an identity?
- [ ] **Availability**: What happens under attack/load/failure?
- [ ] **Auditability**: Can we prove what happened?

---

## 📚 Security in This Course

Security is not a separate module—it's woven throughout:

| Module | Security Topics |
|--------|-----------------|
| **01** Network Types | Trust zones, DMZ, segmentation |
| **02** Protocols | TLS, IPsec, MACsec, WireGuard, SSH |
| **03** Routing | RPKI, BGPsec, uRPF, RA guard |
| **04** Switching | 802.1X, port security, DAI, PVLAN |
| **05** Wireless | WPA3, EAP-TLS, captive portal risks |
| **06** Transport | TLS 1.3, QUIC, TCP-AO, SYN cookies |
| **07** Application | DNSSEC, DoH, HSTS, mTLS, OAuth/OIDC |
| **08** Observability | Flow analysis, IDS/IPS, anomaly detection |
| **09** Operations | Patch management, cert rotation, incident response |
| **10** Emerging | Post-quantum, confidential computing, SBOM |

---

## 📝 Key Takeaways

- [ ] Security must be **designed in**, not bolted on
- [ ] CIA triad applies at every layer
- [ ] Defense in depth: no single control is sufficient
- [ ] Zero Trust replaces perimeter model
- [ ] Encryption everywhere (TLS 1.3, IPsec, WireGuard, MACsec)
- [ ] Networker's role: secure the *infrastructure* that carries secured payloads

---

## 🧭 Navigation

| Previous | Module Index | Next Module |
|----------|--------------|-------------|
| [Common Misconceptions ←](../09-common-misconceptions/README.md) | [Module Index](../README.md) | [Module 01: Network Types & Architectures →](../01-network-types-and-architectures/README.md) |

---

## 📚 Further Reading

- [RFC 3552](https://www.rfc-editor.org/rfc/rfc3552) — Guidelines for Writing RFC Text on Security Considerations
- [RFC 4949](https://www.rfc-editor.org/rfc/rfc4949) — Internet Security Glossary
- [NIST SP 800-207](https://csrc.nist.gov/publications/detail/sp/800-207/final) — Zero Trust Architecture
- [Saltzer & Schroeder (1975). *The Protection of Information in Computer Systems*](https://web.mit.edu/Saltzer/www/publications/protection/) — Classic principles
- [OWASP Network Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Network_Security_Cheat_Sheet.html)

---

<div align="center">

**[⬆ Back to Top](#security-first-preview)** | **[📖 Next Module: Network Types & Architectures →](../01-network-types-and-architectures/README.md)**

</div>

---

## 🏁 Module 00 Complete!

You've completed all 10 topics in Module 00:

1. ✅ [What Is Communication?](../01-what-is-communication/README.md)
2. ✅ [What Is a Computer Network?](../02-what-is-a-computer-network/README.md)
3. ✅ [Why Do Networks Exist?](../03-why-do-networks-exist/README.md)
4. ✅ [Fundamental Terminology](../04-fundamental-terminology/README.md)
5. ✅ [Packet-Level Thinking](../05-packet-level-thinking/README.md)
6. ✅ [Network vs. Internet vs. Web](../06-network-vs-internet-vs-web/README.md)
7. ✅ [Measuring Network Performance](../07-measuring-network-performance/README.md)
8. ✅ [End-to-End Principle](../08-end-to-end-principle/README.md)
9. ✅ [Common Misconceptions](../09-common-misconceptions/README.md)
10. ✅ [Security-First Preview](../10-security-first-preview/README.md)

### Next Steps
- Review the [Module 00 Completion Checklist](../README.md#-completion-checklist)
- Proceed to **[Module 01: Network Types & Architectures](../01-network-types-and-architectures/README.md)**
- Complete the [Lab Exercises](../labs/README.md) for hands-on practice
