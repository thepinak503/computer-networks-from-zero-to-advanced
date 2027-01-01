# 01. Security Principles & Threat Models

> **Navigation:** [Home](../../../README.md) > [Module 09](../README.md) > **Security Principles & Threat Models**

---

## 🎯 Learning Objectives

- [ ] Define the CIA triad and apply it to network security decisions
- [ ] Explain defense in depth and its layered application
- [ ] Classify threat actors and their capabilities (STRIDE, MITRE ATT&CK)
- [ ] Build threat models using attack trees and data flow diagrams
- [ ] Distinguish between risk, threat, vulnerability, and impact

---

## 🔐 The CIA Triad — Foundation of Network Security

| Property | Definition | Network Example | Violation Example |
|----------|------------|-----------------|-------------------|
| **Confidentiality** | Only authorized parties can access data | TLS encryption, IPsec ESP, WPA3 | Sniffing unencrypted HTTP, ARP spoofing |
| **Integrity** | Data is not altered in transit or storage | TCP checksums, TLS MAC, BGPsec, RPKI | Route hijacking, DNS cache poisoning, TCP RST injection |
| **Availability** | Systems operate when needed | Redundancy, DDoS mitigation, QoS, failover | Volumetric DDoS, SYN flood, BGP blackhole |

> **Key Insight**: The CIA triad is not a checklist — it's a **trade-off framework**. Encrypting everything (C) may hurt performance (A). Strict validation (I) may increase latency (A). Network design requires conscious prioritization.

---

## 🏰 Defense in Depth — Layered Security

```mermaid
graph TB
    subgraph "Perimeter"
        FW[Firewall / NGFW]
        IDS[IDS/IPS]
        WAF[WAF]
    end
    
    subgraph "Network"
        SEG[Segmentation / VLAN / VRF]
        NAC[NAC / 802.1X]
        ZT[Zero Trust Policy]
    end
    
    subgraph "Host"
        EDR[EDR / AV]
        HIPS[Host IPS]
        PATCH[Patch Management]
    end
    
    subgraph "Application"
        TLS[TLS / mTLS]
        AUTH[AuthZ / AuthN]
        WAF2[App-Layer WAF]
    end
    
    subgraph "Data"
        ENC[Encryption at Rest]
        DLP[DLP / Classification]
        BACKUP[Immutable Backups]
    end
    
    FW --> SEG
    IDS --> NAC
    WAF --> ZT
    SEG --> EDR
    NAC --> HIPS
    ZT --> PATCH
    EDR --> TLS
    HIPS --> AUTH
    PATCH --> WAF2
    TLS --> ENC
    AUTH --> DLP
    WAF2 --> BACKUP
    
    style FW fill:#e3f2fd
    style SEG fill:#e8f5e9
    style EDR fill:#fff3e0
    style TLS fill:#fce4ec
    style ENC fill:#f3e5f5
```

| Layer | Controls | Failure Mode If Breached |
|-------|----------|--------------------------|
| **Perimeter** | Firewall, IDS/IPS, WAF, DDoS scrubbing | Attacker reaches internal network |
| **Network** | Segmentation, NAC, Zero Trust, encryption in transit | Lateral movement, sniffing |
| **Host** | EDR, HIPS, patching, hardening | Malware execution, privilege escalation |
| **Application** | TLS, mTLS, auth, input validation, WAF | Data exfiltration, injection attacks |
| **Data** | Encryption at rest, DLP, backups, classification | Data theft, ransomware, compliance failure |

---

## 🎭 Threat Actors & Capabilities

| Actor Type | Motivation | Capability | Typical Targets | Example |
|------------|------------|------------|-----------------|---------|
| **Script Kiddie** | Notoriety, curiosity | Low (automated tools) | Unpatched services, default creds | Shodan scanner |
| **Hacktivist** | Ideology | Medium (DDoS, defacement) | High-visibility web assets | Anonymous-style ops |
| **Cybercrime** | Financial gain | Medium-High (ransomware, BEC) | Any monetizable asset | LockBit, Conti |
| **APT / Nation-State** | Espionage, sabotage | Very High (0-days, supply chain) | Critical infrastructure, IP | APT29, Lazarus |
| **Insider** | Revenge, greed, negligence | High (legitimate access) | Sensitive data, admin systems | Snowden, disgruntled admin |

---

## 📊 Threat Modeling Frameworks

### STRIDE (Microsoft)

| Category | Description | Network Example |
|----------|-------------|-----------------|
| **S**poofing | Impersonating identity | ARP spoofing, BGP hijack, DHCP rogue |
| **T**ampering | Modifying data | DNS cache poisoning, TCP injection, route injection |
| **R**epudiation | Denying actions | Log deletion, anonymous proxy, crypto without non-repudiation |
| **I**nformation Disclosure | Unauthorized data access | Sniffing, side channels, misconfigured ACLs |
| **D**enial of Service | Degrading/disrupting service | Volumetric DDoS, SYN flood, BGP blackhole |
| **E**levation of Privilege | Gaining unauthorized rights | CVE exploit, credential theft, kernel exploit |

### MITRE ATT&CK for Network (Selected Techniques)

| Tactic | Technique ID | Technique | Network Context |
|--------|--------------|-----------|-----------------|
| **Reconnaissance** | T1590 | Active Scanning | Port scans, SNMP enumeration, DNS zone transfer |
| **Initial Access** | T1190 | Exploit Public-Facing App | VPN vuln, firewall RCE, web app exploit |
| **Lateral Movement** | T1021 | Remote Services | RDP, SSH, SMB, Pass-the-Hash |
| **Credential Access** | T1557 | Adversary-in-the-Middle | ARP spoof, DHCP spoof, Rogue AP |
| **Collection** | T1005 | Data from Local System | SMB share access, config file theft |
| **Command & Control** | T1071 | Application Layer Protocol | DNS tunneling, HTTP/S C2, TLS C2 |
| **Exfiltration** | T1041 | Exfiltration Over C2 Channel | Encrypted tunnels, steganography |
| **Impact** | T1498 | Network DoS | Volumetric, reflection, amplification |

---

## 🌳 Attack Trees — Structured Threat Analysis

```mermaid
graph TD
    Root[Goal: Steal Customer Database]
    
    Root --> Path1[Path 1: Network Breach]
    Root --> Path2[Path 2: Insider]
    Root --> Path3[Path 3: Supply Chain]
    
    Path1 --> P1a[External Recon]
    Path1 --> P1b[Initial Access]
    Path1 --> P1c[Lateral Movement]
    Path1 --> P1d[Data Access]
    Path1 --> P1e[Exfiltration]
    
    P1a --> P1a1[Port Scan]
    P1a --> P1a2[DNS Enum]
    P1a --> P1a3[Certificate Transparency]
    
    P1b --> P1b1[VPN Exploit]
    P1b --> P1b2[Phishing → Creds]
    P1b --> P1b3[Supply Chain]
    
    P1c --> P1c1[Pass-the-Hash]
    P1c --> P1c2[RDP/SSH Pivot]
    P1c --> P1c3[Kerberoasting]
    
    P1d --> P1d1[DB Creds in Config]
    P1d --> P1d2[Backup Access]
    P1d --> P1d3[App SQL Injection]
    
    P1e --> P1e1[DNS Tunnel]
    P1e --> P1e2[HTTPS Upload]
    P1e --> P1e3[Physical Media]
    
    style Root fill:#ffcdd2
    style Path1 fill:#fff3e0
    style Path2 fill:#fff3e0
    style Path3 fill:#fff3e0
```

> **Practice**: Build attack trees for your crown jewels. Assign probabilities/costs to leaves. Focus mitigation on high-impact, high-probability paths.

---

## 📐 Risk = Threat × Vulnerability × Impact

```mermaid
quadrantChart
    title Risk Matrix
    x-axis Low Impact --> High Impact
    y-axis Low Likelihood --> High Likelihood
    quadrant-1 Monitor
    quadrant-2 Mitigate
    quadrant-3 Accept
    quadrant-4 Urgent Action
    "Unpatched CVE-2024-XXXX on Internet-facing VPN": [0.8, 0.9]
    "Weak Wi-Fi PSK": [0.6, 0.5]
    "Missing BGP prefix filtering": [0.7, 0.8]
    "No TLS on internal API": [0.5, 0.6]
    "Default SNMP community": [0.4, 0.3]
    "Unencrypted backup tapes": [0.3, 0.7]
```

| Risk Level | Action | Timeline |
|------------|--------|----------|
| **Critical** | Immediate mitigation, executive notification | < 24 hours |
| **High** | Planned remediation, compensating controls | < 30 days |
| **Medium** | Scheduled fix, monitoring | < 90 days |
| **Low** | Accept with documentation, periodic review | Annual |

---

## 🛡️ Security Design Principles (Saltzer & Schroeder)

| Principle | Network Application |
|-----------|---------------------|
| **Economy of Mechanism** | Simple firewall rules, minimal attack surface |
| **Fail-Safe Defaults** | Default-deny firewall, implicit deny ACLs |
| **Complete Mediation** | Every packet checked, no cached auth bypass |
| **Open Design** | Security not reliant on obscurity (Kerckhoffs) |
| **Separation of Privilege** | Multi-factor auth, dual-admin for critical changes |
| **Least Privilege** | Micro-segmentation, RBAC, just-in-time access |
| **Least Common Mechanism** | Dedicated management VRF, out-of-band network |
| **Psychological Acceptability** | Usable security (SSO, certificate automation) |

---

## ✅ Self-Check Questions

1. **Recall**: List the CIA triad. Give one network protocol/mechanism for each.
2. **Explain**: Why is "defense in depth" not just "multiple firewalls"?
3. **Apply**: Map a DNS cache poisoning attack to STRIDE categories.
4. **Analyze**: An attacker exploits a VPN vulnerability, moves laterally via Pass-the-Hash, and exfiltrates data via DNS tunneling. Identify the MITRE ATT&CK tactics and techniques.
5. **Design**: You're securing a hospital network. Prioritize CIA for: patient monitors, EHR database, guest Wi-Fi, building HVAC controls.
6. **Critique**: "We use 802.1X so we don't need network segmentation." Why is this wrong?

---

## 🔗 Related Topics & Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Cryptography Foundations](../02-cryptography-foundations/README.md) | 09 | **Next topic** — Crypto implements CIA |
| [Network Access Control](../03-network-access-control/README.md) | 09 | Implements least privilege at network edge |
| [Zero Trust Architecture](../07-zero-trust-architecture/README.md) | 09 | Modern defense-in-depth implementation |
| [TLS/SSL](../../08-application-layer/04-tls-ssl/README.md) | 08 | Confidentiality & integrity for app layer |
| [IPsec](../../05-network-layer/15-ipsec/README.md) | 05 | Network-layer CIA (AH/ESP) |
| [BGP Security](../../06-routing/13-routing-security/README.md) | 06 | Routing integrity (RPKI, BGPsec) |
| [Wi-Fi Security](../../10-wireless-and-mobile-networks/03-wi-fi-security/README.md) | 10 | Wireless NAC & encryption |
| [Cloud IAM](../../14-virtualization-and-cloud-networking/07-cloud-networking/README.md) | 14 | Identity-based access in cloud |

---

## 📖 Key References

| Reference | Link |
|-----------|------|
| NIST SP 800-53 Rev. 5 | [Security Controls](https://csrc.nist.gov/publications/detail/sp/800-53/rev-5/final) |
| NIST SP 800-160 | [Systems Security Engineering](https://csrc.nist.gov/publications/detail/sp/800-160/final) |
| MITRE ATT&CK Enterprise | [Matrix](https://attack.mitre.org/matrices/enterprise/) |
| STRIDE Threat Modeling | [Microsoft Docs](https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats) |
| Saltzer & Schroeder (1975) | [Protection Principles](https://web.mit.edu/Saltzer/www/publications/protection/) |
| RFC 4949 | [Internet Security Glossary](https://www.rfc-editor.org/rfc/rfc4949) |

---

## 🧭 Navigation

| Previous | Next |
|----------|------|
| [Module 09 Overview](../README.md) | [02. Cryptography Foundations](../02-cryptography-foundations/README.md) |