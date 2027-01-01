# Module 09: Network Security

> **Prerequisites**: [Module 05: Network Layer & IP](../05-network-layer/README.md), [Module 07: Transport Layer](../07-transport-layer/README.md), [Module 08: Application Layer](../08-application-layer/README.md)  
> **Estimated Time**: 20-25 hours  
> **Next Module**: [10: Wireless & Mobile Networks](../10-wireless-and-mobile-networks/README.md)

---

## 🎯 Learning Objectives

By the end of this module, you will be able to:

- [ ] Apply the CIA triad and defense-in-depth to network security design
- [ ] Implement cryptographic primitives: symmetric, asymmetric, hash, MAC, KDF, PKI
- [ ] Deploy Network Access Control with 802.1X, EAP, RADIUS, and posture assessment
- [ ] Configure firewall technologies: packet filter → stateful → NGFW → cloud-native/eBPF
- [ ] Operate IDS/IPS: signature, anomaly, hybrid detection with Suricata and Zeek
- [ ] Design and troubleshoot VPNs: IPsec (IKEv2), SSL/TLS, WireGuard
- [ ] Architect Zero Trust: never trust, always verify, micro-segmentation, ZTNA
- [ ] Mitigate DDoS: volumetric, protocol, application layer, reflection/amplification
- [ ] Secure routing: RPKI/ROA/ROV, BGPsec, ASPA, MANRS practices
- [ ] Implement segmentation: VLAN, VRF, VXLAN/EVPN, host-based, identity-based
- [ ] Operationalize threat intelligence: STIX/TAXII, MISP/OpenCTI, hunting with MITRE ATT&CK
- [ ] Build security monitoring: SIEM architecture, detection engineering, UEBA, SOAR
- [ ] Execute incident response: NIST 800-61 lifecycle, forensics, legal/compliance
- [ ] Map compliance: NIST CSF, ISO 27001, PCI DSS, SOC 2, CIS Controls to technical controls
- [ ] Prepare for emerging threats: supply chain, AI-powered, quantum (PQC), IoT/OT

---

## 📚 Table of Contents

| # | Topic | Status | Key Concepts |
|---|-------|--------|--------------|
| 09.1 | [Security Principles & Threat Models](01-security-principles-threat-models/README.md) | 📋 Planned | CIA triad, defense in depth, STRIDE, MITRE ATT&CK, attack trees, risk |
| 09.2 | [Cryptography Foundations](02-cryptography-foundations/README.md) | 📋 Planned | Symmetric/asymmetric, AEAD, KDF, PKI, certificates, common mistakes |
| 09.3 | [Network Access Control](03-network-access-control/README.md) | 📋 Planned | 802.1X, EAP methods, RADIUS, posture, guest/BYOD, cloud IdP integration |
| 09.4 | [Firewall Technologies](04-firewall-technologies/README.md) | 📋 Planned | Generations, stateful inspection, NGFW, cloud-native, eBPF/XDP, HA |
| 09.5 | [Intrusion Detection/Prevention](05-intrusion-detection-prevention/README.md) | 📋 Planned | IDS vs IPS, signature/anomaly/hybrid, Suricata, Zeek, threat intel |
| 09.6 | [VPNs](06-vpns/README.md) | 📋 Planned | IPsec/IKEv2, SSL/TLS VPN, WireGuard, topologies, troubleshooting |
| 09.7 | [Zero Trust Architecture](07-zero-trust-architecture/README.md) | 📋 Planned | ZTA components, trust algorithm, ZTNA, micro-segmentation, SPIFFE |
| 09.8 | [DDoS Mitigation](08-ddos-mitigation/README.md) | 📋 Planned | Attack taxonomy, reflection/amplification, scrubbing, FlowSpec, playbook |
| 09.9 | [Secure Routing](09-secure-routing/README.md) | 📋 Planned | BGP vulnerabilities, RPKI/ROA/ROV, BGPsec, ASPA, MANRS |
| 09.10 | [Network Segmentation](10-network-segmentation/README.md) | 📋 Planned | VLAN/VRF/VXLAN, micro-segmentation (Cilium/Calico/Istio), Zero Trust |
| 09.11 | [Threat Intelligence](11-threat-intelligence/README.md) | 📋 Planned | Intel types, lifecycle, STIX/TAXII, MISP/OpenCTI, hunting, ATT&CK |
| 09.12 | [Security Monitoring & SIEM](12-security-monitoring-siem/README.md) | 📋 Planned | SIEM architecture, normalization, detection, UEBA, SOAR, metrics |
| 09.13 | [Incident Response](13-incident-response/README.md) | 📋 Planned | NIST 800-61, CSIRT, containment/eradication/recovery, forensics, legal |
| 09.14 | [Compliance & Standards](14-compliance-standards/README.md) | 📋 Planned | NIST CSF, ISO 27001, PCI DSS, SOC 2, CIS, automation, audit prep |
| 09.15 | [Emerging Threats](15-emerging-threats/README.md) | 📋 Planned | Supply chain, AI threats, PQC/migration, IoT/OT, future defense |

---

## 🔑 Key Terms Introduced

| Term | Definition | Topic Reference |
|------|------------|-----------------|
| **CIA Triad** | Confidentiality, Integrity, Availability — core security properties | 09.1 |
| **Defense in Depth** | Layered security controls across perimeter, network, host, app, data | 09.1 |
| **AEAD** | Authenticated Encryption with Associated Data (AES-GCM, ChaCha20-Poly1305) | 09.2 |
| **802.1X** | Port-based Network Access Control (Supplicant, Authenticator, Auth Server) | 09.3 |
| **NGFW** | Next-Gen Firewall: App-ID, SSL inspection, IPS, threat prevention | 09.4 |
| **ZTNA** | Zero Trust Network Access — identity-based, app-level, no implicit trust | 09.7 |
| **RPKI** | Resource PKI — cryptographic validation of BGP route origins (ROA, ROV) | 09.9 |
| **Micro-segmentation** | Workload-level segmentation using identity, not IP (Cilium, Istio, Calico) | 09.10 |
| **STIX/TAXII** | Structured Threat Information Expression / Trusted Automated Exchange | 09.11 |
| **UEBA** | User & Entity Behavior Analytics — behavioral baselines, anomaly detection | 09.12 |
| **MTTD/MTTR** | Mean Time to Detect / Respond — key SOC metrics | 09.12 |
| **PQC** | Post-Quantum Cryptography — ML-KEM, ML-DSA, SLH-DSA (FIPS 203/204/205) | 09.15 |

---

## 📐 Mermaid Diagrams

| Diagram | Description | Topic |
|---------|-------------|-------|
| Defense in Depth Layers | Perimeter → Network → Host → App → Data | 09.1 |
| Attack Tree | Structured threat modeling | 09.1 |
| Crypto Modes | ECB vs CBC vs CTR vs GCM vs ChaCha20-Poly1305 | 09.2 |
| TLS 1.3 Handshake | ECDHE + AEAD | 09.2 |
| 802.1X/EAP Flow | Supplicant ↔ Authenticator ↔ RADIUS | 09.3 |
| Stateful Inspection | TCP state machine, connection table | 09.4 |
| SSL Inspection | Forward proxy decrypt/inspect/re-encrypt | 09.4 |
| eBPF/XDP Firewall | Kernel-space programmable filtering | 09.4 |
| Suricata Architecture | Multi-threaded detection, EVE JSON | 09.5 |
| IPsec Tunnel/Transport | AH/ESP, modes, NAT-T | 09.6 |
| WireGuard Packet Flow | Noise_IK handshake, roaming | 09.6 |
| ZTA Logical Architecture | PE, PA, PEP (NIST 800-207) | 09.7 |
| Trust Algorithm | AuthN → AuthZ → Posture → Context → Risk → Decision | 09.7 |
| DDoS Defense Layers | ISP → Scrubbing → CDN → LB → App | 09.8 |
| RPKI/ROA/ROV | IANA → RIR → LIR → ROA → Validator → Router | 09.9 |
| VXLAN/EVPN Overlay | VTEP, VNI, BGP EVPN route types | 09.10 |
| Cilium Policy | Identity-based L3/L4/L7 policy | 09.10 |
| Intel Lifecycle | Plan → Collect → Process → Analyze → Disseminate → Feedback | 09.11 |
| SIEM Architecture | Sources → Collection → Processing → Storage → Analysis | 09.12 |
| NIST IR Lifecycle | Prep → Detect → Contain → Eradicate → Recover → Post | 09.13 |
| Crypto Agility | Inventory → Abstraction → Policy → Runtime → Monitoring | 09.15 |

---

## 🧪 Lab Exercises

| Lab | Description | Skills Practiced |
|-----|-------------|------------------|
| [Lab 09.1: Threat Modeling](../labs/09-threat-modeling/README.md) | Build attack tree for web app | STRIDE, risk assessment |
| [Lab 09.2: Crypto Lab](../labs/09-crypto-lab/README.md) | AES-GCM, ChaCha20-Poly1305, HKDF, TLS 1.3 | AEAD, KDF, cert validation |
| [Lab 09.3: 802.1X Lab](../labs/09-8021x-lab/README.md) | FreeRADIUS + supplicant + switch | EAP-TLS, PEAP, RADIUS attrs |
| [Lab 09.4: Firewall Lab](../labs/09-firewall-lab/README.md) | nftables + Suricata IPS mode | Rule design, stateful, IPS |
| [Lab 09.5: IDS/IPS Lab](../labs/09-ids-ips-lab/README.md) | Suricata + Zeek + PCAP analysis | Rule writing, log analysis |
| [Lab 09.6: VPN Lab](../labs/09-vpn-lab/README.md) | strongSwan IPsec + WireGuard mesh | IKEv2, NAT-T, roaming |
| [Lab 09.7: Zero Trust Lab](../labs/09-zero-trust-lab/README.md) | OPA + Envoy + SPIRE | Policy engine, mTLS, ZTNA |
| [Lab 09.8: DDoS Lab](../labs/09-ddos-lab/README.md) | FlowSpec + rate limiting + honeypot | Volumetric, protocol, L7 |
| [Lab 09.9: RPKI Lab](../labs/09-rpki-lab/README.md) | Routinator + router ROV config | ROA creation, validation states |
| [Lab 09.10: Segmentation Lab](../labs/09-segmentation-lab/README.md) | Cilium NetworkPolicy in K8s | Identity-based micro-seg |
| [Lab 09.11: Threat Hunt Lab](../labs/09-threat-hunt-lab/README.md) | KQL/Splunk queries + MITRE ATT&CK | Hypothesis-driven hunting |
| [Lab 09.12: SIEM Lab](../labs/09-siem-lab/README.md) | Elastic/Splunk: ingest, parse, detect | Normalization, rules, dashboards |
| [Lab 09.13: IR Tabletop](../labs/09-ir-tabletop/README.md) | Ransomware scenario walkthrough | NIST 800-61, comms, forensics |
| [Lab 09.14: Compliance Automation](../labs/09-compliance-auto/README.md) | OPA + Terraform + CSPM | Policy-as-code, drift detection |
| [Lab 09.15: PQC Lab](../labs/09-pqc-lab/README.md) | OpenSSL 3.2+ hybrid TLS, SSH | ML-KEM, ML-DSA, migration |

---

## 🔗 Cross-Reference Navigation

This module connects heavily with other modules:

### Prerequisites (Foundation)
| Module | Connection |
|--------|------------|
| [05: Network Layer & IP](../05-network-layer/README.md) | IPsec, IP addressing, routing, fragmentation |
| [06: Routing](../06-routing/README.md) | BGP, RPKI, BGPsec, route leaks, hijacks |
| [07: Transport Layer](../07-transport-layer/README.md) | TLS/DTLS, QUIC, TCP security, ports |
| [08: Application Layer](../08-application-layer/README.md) | TLS 1.3, HTTPS, DNSSEC, SSH, certificates |

### Dependent Modules (Applied Security)
| Module | Connection |
|--------|------------|
| [10: Wireless & Mobile](../10-wireless-and-mobile-networks/README.md) | 802.1X over Wi-Fi (WPA3-Enterprise), 5G AKA |
| [11: Network Devices](../11-network-devices-and-infrastructure/README.md) | Firewall appliances, load balancers, smart NICs |
| [12: Network Performance](../12-network-performance/README.md) | DDoS impact, congestion, AQM, queue management |
| [13: Network Management](../13-network-management-and-troubleshooting/README.md) | Monitoring, telemetry, config compliance |
| [14: Virtualization & Cloud](../14-virtualization-and-cloud-networking/README.md) | VXLAN/EVPN, micro-segmentation, cloud security groups, ZTNA |
| [15: Modern Internet](../15-modern-internet-architecture/README.md) | RPKI deployment, CDN DDoS, ECH, MASQUE, SCION |
| [16: Advanced Networking](../16-advanced-networking/README.md) | eBPF/XDP, P4, DPDK for security data plane |
| [17: Emerging Networking](../17-emerging-networking/README.md) | Quantum networking, AI/ML for security, 6G |

---

## 📖 Further Reading

### Standards & RFCs
- **NIST SP 800-53 Rev. 5** — [Security Controls](https://csrc.nist.gov/publications/detail/sp/800-53/rev-5/final)
- **NIST SP 800-207** — [Zero Trust Architecture](https://csrc.nist.gov/publications/detail/sp/800-207/final)
- **NIST SP 800-61 Rev. 2** — [Incident Handling](https://csrc.nist.gov/publications/detail/sp/800-61/rev-2/final)
- **RFC 8446** — [TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446)
- **RFC 7296** — [IKEv2](https://www.rfc-editor.org/rfc/rfc7296)
- **RFC 8446** — [WireGuard](https://www.wireguard.com/protocol/)
- **RFC 6811** — [BGP ROV](https://www.rfc-editor.org/rfc/rfc6811)
- **RFC 9118** — [ASPA](https://www.rfc-editor.org/rfc/rfc9118)

### Frameworks
- **MITRE ATT&CK** — [attack.mitre.org](https://attack.mitre.org/)
- **CIS Controls v8** — [cisecurity.org/controls](https://www.cisecurity.org/controls)
- **PCI DSS v4.0** — [pcisecuritystandards.org](https://www.pcisecuritystandards.org/)
- **SLSA** — [slsa.dev](https://slsa.dev/)

### Tools
- **Suricata** — [suricata.io](https://suricata.io/)
- **Zeek** — [zeek.org](https://zeek.org/)
- **Cilium** — [cilium.io](https://cilium.io/)
- **MISP** — [misp-project.org](https://www.misp-project.org/)
- **OpenCTI** — [opencti.io](https://www.opencti.io/)
- **Routinator** — [routinator.org](https://routinator.org/)
- **OPA** — [openpolicyagent.org](https://www.openpolicyagent.org/)

---

## ✅ Completion Checklist

- [ ] All 15 topics written with 16-section structure
- [ ] All Mermaid diagrams created and validated
- [ ] Cross-references to Modules 05, 06, 07, 08, 10-17 working
- [ ] Glossary terms added to [GLOSSARY.md](../GLOSSARY.md)
- [ ] RFC/standard references added to [REFERENCES.md](../REFERENCES.md)
- [ ] Lab exercises created and tested
- [ ] Peer review completed

---

## 🧭 Navigation

| Previous | Next |
|----------|------|
| [Module 08: Application Layer](../08-application-layer/README.md) | [Module 10: Wireless & Mobile Networks →](../10-wireless-and-mobile-networks/README.md) |