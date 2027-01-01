# 13. Incident Response

> **Navigation:** [Home](../../../README.md) > [Module 09](../README.md) > **Incident Response**

---

## 🎯 Learning Objectives

- [ ] Implement NIST SP 800-61 Rev. 2 incident response lifecycle
- [ ] Build CSIRT structure: roles, responsibilities, communication
- [ ] Execute containment, eradication, recovery with evidence preservation
- [ ] Conduct post-incident review: root cause, lessons learned, improvement
- [ ] Integrate with SIEM, SOAR, threat intel, and legal/compliance

---

## 🔄 NIST Incident Response Lifecycle (SP 800-61 Rev. 2)

```mermaid
graph LR
    Prep[Preparation\nPolicy, Team, Tools, Training] --> Detect[Detection &\nAnalysis\nAlert, Triage, Scope]
    Detect --> Contain[Containment\nShort-term, Long-term]
    Contain --> Eradicate[Eradication\nRemove Threat, Patch Vuln]
    Eradicate --> Recover[Recovery\nRestore, Verify, Monitor]
    Recover --> Post[Post-Incident\nRoot Cause, Lessons, Improve]
    Post --> Prep
    
    style Prep fill:#e3f2fd
    style Detect fill:#fff3e0
    style Contain fill:#ffcdd2
    style Eradicate fill:#fce4ec
    style Recover fill:#e8f5e9
    style Post fill:#f3e5f5
```

---

## 📋 Phase 1: Preparation

### CSIRT Structure

| Role | Responsibilities | Skills |
|------|------------------|--------|
| **Incident Commander** | Overall authority, decisions, comms | Leadership, technical breadth |
| **Lead Analyst** | Technical lead, analysis coordination | Forensics, malware, hunting |
| **Analysts (Tier 1/2/3)** | Triage, investigation, containment | SIEM, EDR, network, host |
| **Threat Intel** | Context, attribution, IOC enrichment | TTP mapping, actor tracking |
| **Forensics** | Evidence collection, preservation | Disk, memory, network, mobile |
| **Communications** | Internal/external notifications | Legal, PR, customer, regulator |
| **IT/Infra Liaison** | System access, changes, restoration | Network, cloud, AD, virtualization |
| **Legal/Compliance** | Legal hold, notification obligations | Privacy law, contracts, regulatory |

### Essential Tooling

| Category | Tools |
|----------|-------|
| **SIEM/Log** | Splunk, Elastic, Sentinel, Falcon LogScale |
| **EDR** | CrowdStrike, SentinelOne, Defender for Endpoint, Cortex XDR |
| **Network** | Zeek, Suricata, Arkime, NetworkMiner, Wireshark |
| **Forensics** | FTK, EnCase, Autopsy, Volatility, Rekall, Hayabusa |
| **Memory** | WinPMEM, LiME, AVML, dumpit |
| **Malware** | Cuckoo, CAPE, Joe Sandbox, Hybrid Analysis, VirusTotal |
| **Collaboration** | TheHive, Jira, Slack/Teams, MISP, OpenCTI |
| **Automation** | SOAR (Cortex XSOAR, Splunk SOAR, Tines, Shuffle) |

### Playbooks (Minimum Set)

| Playbook | Trigger | Key Steps |
|----------|---------|-----------|
| **Phishing** | User report / email gateway | Extract IOCs, block, search clicks, credential reset |
| **Malware/Ransomware** | EDR alert | Isolate, collect artifacts, identify strain, decrypt/restore |
| **Web App Attack** | WAF/SIEM alert | Block IP, WAF rule, code review, credential check |
| **Insider Threat** | UEBA/DLP alert | Preserve evidence, legal hold, access review |
| **Cloud Compromise** | CloudTrail/GuardDuty | Revoke keys, snapshot volumes, rotate credentials |
| **Supply Chain** | Threat intel / vendor notice | Asset inventory, version check, patch/isolate |
| **DDoS** | Availability alert | Scrubbing, rate limit, flowspec, ISP coordination |

---

## 🔍 Phase 2: Detection & Analysis

### Triage Matrix

| Severity | Criteria | Response Time | Escalation |
|----------|----------|---------------|------------|
| **Critical (P1)** | Active breach, ransomware, data exfil, critical infra | < 15 min | CISO, Legal, Exec |
| **High (P2)** | Confirmed compromise, lateral movement, privilege escalation | < 1 hour | IR Lead, IT Management |
| **Medium (P3)** | Suspicious activity, policy violation, failed exploit | < 4 hours | SOC Lead |
| **Low (P4)** | Informational, scan, low-confidence alert | < 24 hours | Analyst queue |

### Evidence Collection Priority (Order of Volatility - RFC 3227)

1. **CPU registers, cache** (nanoseconds)
2. **Memory (RAM)** — processes, network connections, keys, malware
3. **Network state** — ARP cache, routing table, active connections
4. **Running processes** — `ps`, `lsof`, `netstat`, `ss`
5. **Disk (non-volatile)** — logs, files, registry, MFT
6. **Backups, archives** — long-term storage

> **Rule**: Collect volatile data FIRST. Document chain of custody. Use write-blockers for disk.

### Analysis Techniques

| Technique | Tools | Output |
|-----------|-------|--------|
| **Timeline Analysis** | Plaso, log2timeline, Timesketch | Super-timeline of all activity |
| **Memory Forensics** | Volatility 3, Rekall | Process tree, injected code, keys, sockets |
| **Disk Forensics** | Autopsy, FTK, EnCase | Deleted files, MFT, prefetch, link files |
| **Network Forensics** | Zeek, Wireshark, Arkime, NetworkMiner | PCAP analysis, file extraction, C2 traffic |
| **Malware Analysis** | Cuckoo, CAPE, IDA Pro, Ghidra, x64dbg | IOCs, TTPs, C2, capabilities |
| **Log Correlation** | SIEM, KQL, Splunk SPL, Elastic DSL | Attack chain reconstruction |

---

## 🛡️ Phase 3: Containment, Eradication, Recovery

### Containment Strategies

| Type | Description | Example |
|------|-------------|---------|
| **Short-term** | Immediate stopgap, may disrupt business | Block IP at firewall, disable account, isolate VLAN |
| **Long-term** | Sustainable, prepares for eradication | Rebuild VLAN with monitoring, deploy EDR, reset all creds |
| **System Backup** | Forensic image before changes | `dd` / `ewf` image of disk, memory dump |

### Containment Decision Matrix

| Scenario | Short-term | Long-term |
|----------|------------|-----------|
| **Phishing - Credential Theft** | Disable account, force MFA re-enroll | Password reset, review access, monitor |
| **Ransomware** | Isolate infected segment (VLAN/host) | Rebuild from clean backup, decrypt if possible |
| **C2 Beaconing** | Block C2 IP/domain at perimeter | Sinkhole, replace host, cert rotation |
| **Web Shell** | Take app offline, block source | Rebuild server, code review, WAF rules |
| **Insider Data Theft** | Revoke access, preserve logs | Legal hold, forensic image, access review |

### Eradication Checklist

- [ ] Remove malware/artifacts (EDR, manual)
- [ ] Patch exploited vulnerability
- [ ] Rotate ALL compromised credentials (user, service, API, SSH, certs)
- [ ] Remove unauthorized accounts/keys/backdoors
- [ ] Verify no persistence (scheduled tasks, services, WMI, registry, cron)
- [ ] Validate integrity of system files (Tripwire, AIDE, rpm -V, dpkg -V)
- [ ] Update detection rules (Sigma, YARA, SNORT, KQL)

### Recovery Validation

| Check | Method |
|-------|--------|
| **Service Functionality** | Synthetic transactions, health checks |
| **Data Integrity** | Checksums, database consistency, backup verification |
| **Security Posture** | Vulnerability scan, config audit, EDR health |
| **Monitoring** | Enhanced logging, UEBA baselines, threat intel matching |
| **User Acceptance** | Business sign-off on restored services |

---

## 📝 Phase 4: Post-Incident Activity

### Root Cause Analysis (RCA)

```mermaid
graph TD
    Incident[Incident] --> RCA[Root Cause Analysis\n5 Whys / Fishbone / Fault Tree]
    RCA --> Root[Root Cause\nTechnical + Process + Human]
    Root --> Actions[Corrective Actions\nTechnical, Process, Training]
    Actions --> Track[Tracking\nOwner, Due Date, Status]
    Track --> Verify[Verification\nEffectiveness Review]
    
    style Root fill:#ffcdd2
    style Actions fill:#e8f5e9
```

### Incident Report Template

| Section | Content |
|---------|---------|
| **Executive Summary** | What, when, impact, status (1 paragraph) |
| **Timeline** | Key events with timestamps (detection → closure) |
| **Attack Chain** | MITRE ATT&CK mapping (Initial Access → Impact) |
| **Impact Assessment** | Systems affected, data exposed, downtime, cost |
| **Root Cause** | Technical vulnerability + process gap |
| **Response Evaluation** | What worked, what didn't, gaps |
| **Recommendations** | Prioritized: Quick wins, strategic, budget |
| **Evidence Inventory** | Collected artifacts, chain of custody |
| **Appendices** | Full timeline, IOCs, forensic reports |

### Lessons Learned → Improvement

| Category | Example Actions |
|----------|-----------------|
| **Detection** | New Sigma rule, UEBA model, log source onboarded |
| **Response** | Playbook updated, automation added, runbook created |
| **Prevention** | Patch deployed, config hardened, MFA enforced |
| **Process** | Escalation path clarified, comms template updated |
| **Training** | Tabletop exercise, red team, certification |

---

## ⚖️ Legal & Compliance Considerations

| Requirement | Trigger | Action |
|-------------|---------|--------|
| **GDPR Art. 33** | Personal data breach | Notify DPA within 72 hours |
| **GDPR Art. 34** | High risk to individuals | Notify affected data subjects |
| **CCPA/CPRA** | CA resident data breach | Notify AG if > 500 affected |
| **HIPAA** | PHI breach | Notify HHS, individuals, media (if > 500) |
| **SEC** | Material cybersecurity incident | 8-K within 4 business days (public cos) |
| **PCI DSS** | Cardholder data compromise | Notify brands, forensic investigation (PFI) |
| **State Breach Laws** | Varies by state | Notify AG, individuals per state law |
| **Contractual** | Customer/partner contracts | Per contract terms (often 24-72 hours) |

> **Legal Hold**: Issue immediately on detection. Preserve all logs, images, communications.

---

## ✅ Self-Check Questions

1. **Recall**: What are the 6 phases of NIST SP 800-61 incident response lifecycle?
2. **Explain**: Why collect memory before disk? What artifacts exist only in memory?
3. **Apply**: A ransomware alert fires on a file server. Walk through first 30 minutes of response.
4. **Design**: Build a containment decision matrix for: web shell, C2 beacon, VPN credential theft, insider.
5. **Critique**: "We restored from backup so incident is closed." What's missing?
6. **Legal**: Your SIEM alerts on exfiltration of EU customer data. What notifications are required and when?

---

## 🔗 Related Topics & Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Security Monitoring & SIEM](../12-security-monitoring-siem/README.md) | 09 | **Previous topic** — SIEM alerts drive IR |
| [Threat Intelligence](../11-threat-intelligence/README.md) | 09 | Intel provides context, attribution |
| [Network Forensics](../05-intrusion-detection-prevention/README.md) | 09 | Zeek/Suricata/PCAP for evidence |
| [Compliance & Standards](../14-compliance-standards/README.md) | 09 | Regulatory notification requirements |
| [Emerging Threats](../15-emerging-threats/README.md) | 09 | New IR scenarios (supply chain, AI) |
| [Network Management](../../13-network-management-and-troubleshooting/README.md) | 13 | Troubleshooting vs IR distinction |

---

## 📖 Key References

| Reference | Link |
|-----------|------|
| NIST SP 800-61 Rev. 2 | [Incident Handling Guide](https://csrc.nist.gov/publications/detail/sp/800-61/rev-2/final) |
| NIST SP 800-86 | [Forensics Guide](https://csrc.nist.gov/publications/detail/sp/800-86/final) |
| RFC 3227 | [Order of Volatility](https://www.rfc-editor.org/rfc/rfc3227) |
| SANS IR Poster | [sans.org/posters](https://www.sans.org/posters/) |
| MITRE ATT&CK | [attack.mitre.org](https://attack.mitre.org/) |
| TheHive/Playbooks | [thehive-project.org](https://thehive-project.org/) |
| FIRST CSIRT Framework | [first.org/global/simulation](https://www.first.org/global/simulation) |

---

## 🧭 Navigation

| Previous | Next |
|----------|------|
| [12. Security Monitoring & SIEM](../12-security-monitoring-siem/README.md) | [14. Compliance & Standards](../14-compliance-standards/README.md) |