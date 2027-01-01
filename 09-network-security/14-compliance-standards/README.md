# 14. Compliance & Standards

> **Navigation:** [Home](../../../README.md) > [Module 09](../README.md) > **Compliance & Standards**

---

## 🎯 Learning Objectives

- [ ] Map major frameworks: NIST CSF, ISO 27001, PCI DSS, SOC 2, CIS Controls
- [ ] Translate compliance requirements into technical controls
- [ ] Implement continuous compliance monitoring (automation, evidence collection)
- [ ] Prepare for audits: evidence packages, control mapping, gap analysis
- [ ] Align network security architecture with regulatory requirements

---

## 📚 Major Compliance Frameworks

| Framework | Scope | Mandatory? | Key Focus for Network Security |
|-----------|-------|------------|--------------------------------|
| **NIST CSF** (Cybersecurity Framework) | All sectors | Voluntary (often contractual) | Identify, Protect, Detect, Respond, Recover |
| **NIST SP 800-53 Rev. 5** | US Federal + Contractors | Mandatory (FedRAMP, CMMC) | 1000+ controls, AC, SC, SI, AU families |
| **ISO/IEC 27001:2022** | Global, any org | Voluntary (certifiable) | ISMS, Annex A controls (A.8-A.14 network-relevant) |
| **PCI DSS v4.0** | Payment card handlers | Mandatory (card brands) | Network segmentation, encryption, monitoring, access |
| **SOC 2 Type II** | Service organizations | Contractual | Trust Services Criteria: Security, Availability, Confidentiality |
| **CIS Controls v8** | All orgs | Voluntary (best practice) | 18 prioritized controls, Implementation Groups (IG1/2/3) |
| **CMMC 2.0** | Defense Industrial Base | Mandatory (DoD contracts) | Levels 1-3, NIST 800-171 + practices |
| **HIPAA Security Rule** | Healthcare (PHI) | Mandatory (US Law) | ePHI protection, encryption, audit, access |
| **GDPR** | EU Personal Data | Mandatory (EU Law) | Data protection by design, breach notification |
| **NERC CIP** | Bulk Electric System | Mandatory (FERC) | Critical infrastructure, ESP, PSP, monitoring |

---

## 🗺️ Control Mapping — Network Security Focus

### NIST CSF → Technical Controls

| CSF Function | Category | Network Security Controls |
|--------------|----------|---------------------------|
| **Identify (ID)** | Asset Management (ID.AM) | Network device inventory, CMDB, network mapping |
| | Risk Assessment (ID.RA) | Vuln scanning, threat modeling, pen testing |
| **Protect (PR)** | Access Control (PR.AC) | 802.1X, ZTNA, PAM, least privilege, MFA |
| | Data Security (PR.DS) | TLS 1.3, IPsec, encryption at rest/in transit, DLP |
| | Protective Technology (PR.PT) | Firewall, IDS/IPS, DNS filtering, email security |
| **Detect (DE)** | Anomalies & Events (DE.AE) | SIEM, UEBA, NetFlow, DNS monitoring, threat intel |
| | Continuous Monitoring (DE.CM) | FIM, config drift, cert transparency, BGP monitoring |
| **Respond (RS)** | Response Planning (RS.RP) | IR playbooks, containment procedures, comms plan |
| | Analysis (RS.AN) | Forensics, root cause, MITRE ATT&CK mapping |
| **Recover (RC)** | Recovery Planning (RC.RP) | Backup/restore, DR testing, lessons learned |

### PCI DSS v4.0 — Network-Relevant Requirements

| Requirement | Description | Network Implementation |
|-------------|-------------|------------------------|
| **Req 1** | Firewall configuration | Documented rules, review qtrly, default deny, DMZ |
| **Req 2** | Default passwords | Change all defaults, hardening standards |
| **Req 3** | Protect stored cardholder data | Encryption, key management, tokenization |
| **Req 4** | Encrypt transmission | TLS 1.2+ everywhere, no SSL/early TLS, cert management |
| **Req 7** | Need-to-know access | Role-based, least privilege, network segmentation |
| **Req 8** | Identify/authenticate | MFA for all CDE access, unique IDs, PAM |
| **Req 9** | Physical access | Network device physical security |
| **Req 10** | Logging & monitoring | SIEM, audit trails, 1yr retention, 3mo available |
| **Req 11** | Testing | ASV scans qtrly, pen test annually, IDS/IPS |
| **Req 12** | Policy & risk | Annual risk assessment, incident response |

> **PCI DSS Segmentation**: Isolate Cardholder Data Environment (CDE) — reduces scope. Use firewalls, VLANs, VRFs, cloud security groups.

---

## 🤖 Continuous Compliance Automation

```mermaid
graph LR
    Config[Infrastructure as Code\nTerraform, Ansible, CloudFormation] --> Policy[Policy as Code\nOPA/Rego, Sentinel, Kyverno]
    Policy --> CI[CI/CD Pipeline\nPlan, Test, Validate]
    CI --> Deploy[Deploy\nEnforced at Deploy]
    Deploy --> Runtime[Runtime Monitoring\nCSPM, CWPP, CSPM]
    Runtime --> Drift[Drift Detection\nConfig vs Desired State]
    Drift --> Alert[Alert & Auto-Remediate\nSOAR, Lambda, Runbook]
    Alert --> Evidence[Evidence Collection\nAutomated for Audit]
    Evidence --> Audit[Audit Readiness\nContinuous, Not Point-in-Time]
    
    style Config fill:#e3f2fd
    style Policy fill:#fff3e0
    style Runtime fill:#e8f5e9
    style Audit fill:#f3e5f5
```

### Compliance Automation Tools

| Category | Tools | Purpose |
|----------|-------|---------|
| **Policy as Code** | OPA/Gatekeeper, Kyverno, Sentinel, Cloud Custodian | Enforce config policies at deploy/runtime |
| **CSPM** (Cloud Security Posture) | Wiz, Orca, Prisma Cloud, Defender for Cloud, Prowler | Cloud config benchmarks (CIS, NIST, PCI) |
| **CWPP** (Cloud Workload Protection) | Falco, Sysdig, Aqua, Prisma, Defender | Runtime threat detection, compliance |
| **Infrastructure Scanning** | Checkov, Terrascan, tfsec, kics | IaC static analysis |
| **Container Scanning** | Trivy, Grype, Syft, Anchore | Image vulns, secrets, config |
| **Compliance Platforms** | Vanta, Drata, Secureframe, Sprinto, AuditBoard | Evidence collection, audit readiness |

---

## 📋 Audit Preparation

### Evidence Package Structure

```
audit-evidence/
├── policies/
│   ├── network-security-policy.pdf
│   ├── access-control-policy.pdf
│   └── incident-response-plan.pdf
├── network-diagrams/
│   ├── logical-topology.drawio
│   ├── segmentation.drawio
│   └── data-flows.drawio
├── configurations/
│   ├── firewall-rules-export.csv
│   ├── switch-configs/
│   ├── router-configs/
│   └── cloud-sg-nacl-export.json
├── monitoring/
│   ├── siem-dashboard-screenshots/
│   ├── alert-rules-export.json
│   ├── log-retention-policy.pdf
│   └── sample-alerts-with-response.pdf
├── vulnerability/
│   ├── scan-reports-latest/
│   ├── pen-test-report.pdf
│   ├── remediation-tracking.xlsx
│   └── exception-register.pdf
├── access-control/
│   ├── user-access-review.pdf
│   ├── privileged-access-log.csv
│   ├── mfa-enforcement-report.pdf
│   └── service-account-inventory.csv
├── encryption/
│   ├── tls-certificate-inventory.csv
│   ├── ipsec-vpn-config.pdf
│   ├── encryption-at-rest-verification.pdf
│   └── key-management-procedure.pdf
├── incident-response/
│   ├── ir-plan.pdf
│   ├── tabletop-exercise-results.pdf
│   ├── incident-log-last-12mo.csv
│   └── lessons-learned-register.pdf
└── training/
    ├── security-awareness-completion.csv
    ├── role-based-training-records.pdf
    └── phishing-simulation-results.pdf
```

### Common Audit Findings & Remediation

| Finding | Framework | Remediation |
|---------|-----------|-------------|
| **Incomplete network diagram** | All | Automate diagram generation (NetBox, Nautobot, CloudMapper) |
| **Firewall rules not reviewed quarterly** | PCI DSS 1.1.7 | Automate rule review (Tufin, FireMon, custom script) |
| **No MFA for admin access** | PCI 8.3, NIST AC-2, CIS 6.3 | Deploy MFA (Duo, Okta, Azure MFA), enforce via PAM |
| **Logging gaps (missing sources)** | PCI 10, NIST AU-2, ISO A.12.4 | Onboard all critical sources, validate parser coverage |
| **No encryption for data in transit** | PCI 4, NIST SC-8, ISO A.10.1 | Enforce TLS 1.2+, IPsec, mTLS, cert automation |
| **Default credentials on devices** | PCI 2.1, CIS 4.1 | Automated credential rotation, vault integration |
| **No network segmentation** | PCI 1.2, NIST SC-7, CIS 12.1 | Implement VLAN/VRF/VXLAN, zero trust micro-segmentation |
| **Vulnerability scans not monthly** | PCI 11.2, CIS 7.1 | Schedule automated scans, integrate with ticketing |

---

## 🌐 Cloud Compliance Specifics

### AWS Compliance Mapping

| Service | Compliance Use |
|---------|----------------|
| **Config** | Continuous config assessment (CIS, PCI, NIST rules) |
| **Security Hub** | Centralized findings, standards (CIS AWS Foundations, PCI DSS) |
| **CloudTrail** | API audit trail (immutable, multi-region) |
| **GuardDuty** | Threat detection (PCI 10.6, 11.4) |
| **Inspector** | Vulnerability scanning (EC2, ECR, Lambda) |
| **Macie** | Data classification (PCI 3, GDPR) |
| **KMS/CloudHSM** | Key management (FIPS 140-2/3) |
| **Artifact** | Audit artifacts (SOC, ISO, PCI reports) |

### Shared Responsibility Model

| Layer | Cloud Provider | Customer |
|-------|----------------|----------|
| **Physical** | ✅ | ❌ |
| **Network (Global)** | ✅ | ❌ |
| **VPC/Subnet/SG/NACL** | ❌ | ✅ |
| **Guest OS (EC2)** | ❌ | ✅ |
| **Managed Services (RDS, EKS)** | ✅ (Control plane) | ✅ (Data, config) |
| **Application** | ❌ | ✅ |
| **Data/Encryption Keys** | ❌ (or shared) | ✅ |

---

## ✅ Self-Check Questions

1. **Recall**: Which framework has 18 prioritized controls in Implementation Groups? Which is certifiable?
2. **Explain**: How does PCI DSS network segmentation reduce scope? What defines the CDE boundary?
3. **Map**: NIST CSF Protect function → list 5 specific network security controls.
4. **Apply**: You're preparing for a SOC 2 Type II audit. List the evidence needed for CC6.1 (logical access).
5. **Design**: Build a continuous compliance pipeline: IaC → Policy → CI/CD → Runtime → Evidence.
6. **Critique**: "We're compliant because we passed the audit last year." Why is this wrong?

---

## 🔗 Related Topics & Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Incident Response](../13-incident-response/README.md) | 09 | **Previous topic** — IR required by all frameworks |
| [Security Monitoring](../12-security-monitoring-siem/README.md) | 09 | SIEM for audit logging, monitoring |
| [Network Segmentation](../10-network-segmentation/README.md) | 09 | Segmentation for PCI, NIST SC-7 |
| [Cryptography Foundations](../02-cryptography-foundations/README.md) | 09 | Encryption standards (FIPS, TLS versions) |
| [Cloud Networking](../../14-virtualization-and-cloud-networking/07-cloud-networking/README.md) | 14 | Cloud compliance (CSPM, shared responsibility) |
| [Zero Trust](../07-zero-trust-architecture/README.md) | 09 | ZT aligns with modern frameworks (NIST, CIS) |
| [Emerging Threats](../15-emerging-threats/README.md) | 09 | New compliance areas (AI, supply chain) |

---

## 📖 Key References

| Reference | Link |
|-----------|------|
| NIST CSF 2.0 | [nist.gov/cyberframework](https://www.nist.gov/cyberframework) |
| NIST SP 800-53 Rev. 5 | [csrc.nist.gov/800-53](https://csrc.nist.gov/publications/detail/sp/800-53/rev-5/final) |
| ISO 27001:2022 | [iso.org/27001](https://www.iso.org/standard/27001) |
| PCI DSS v4.0 | [pcisecuritystandards.org](https://www.pcisecuritystandards.org/document_library) |
| CIS Controls v8 | [cisecurity.org/controls](https://www.cisecurity.org/controls) |
| CMMC 2.0 | [acq.osd.mil/cmmc](https://www.acq.osd.mil/cmmc) |
| FedRAMP | [fedramp.gov](https://www.fedramp.gov) |
| STIGs | [public.cyber.mil/stigs](https://public.cyber.mil/stigs) |

---

## 🧭 Navigation

| Previous | Next |
|----------|------|
| [13. Incident Response](../13-incident-response/README.md) | [15. Emerging Threats](../15-emerging-threats/README.md) |