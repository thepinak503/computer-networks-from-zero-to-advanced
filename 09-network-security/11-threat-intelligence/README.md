# 11. Threat Intelligence & Hunting

> **Navigation:** [Home](../../../README.md) > [Module 09](../README.md) > **Threat Intelligence & Hunting**

---

## 🎯 Learning Objectives

- [ ] Define threat intelligence types: strategic, operational, tactical, technical
- [ ] Implement intel lifecycle: collection, processing, analysis, dissemination, feedback
- [ ] Integrate feeds into SIEM, IDS/IPS, firewall, SOAR via STIX/TAXII
- [ ] Conduct threat hunting using MITRE ATT&CK and hypothesis-driven approach
- [ ] Build and share intelligence via MISP, OpenCTI, and ISACs

---

## 📊 Threat Intelligence Types

| Type | Audience | Time Horizon | Content | Example |
|------|----------|--------------|---------|---------|
| **Strategic** | Executives, Board | Long-term (months-years) | Trends, risk posture, geopolitics, ROI | Annual threat landscape report |
| **Operational** | SOC Managers, IR Leads | Medium-term (weeks-months) | Campaigns, TTPs, actor profiles, targeting | APT29 campaign analysis |
| **Tactical** | Analysts, SOC, Hunters | Short-term (days-weeks) | TTP details, malware behavior, tooling | MITRE ATT&CK mapping, YARA rules |
| **Technical (IOCs)** | Automated Systems | Immediate (hours-days) | IPs, domains, hashes, URLs, JA3, certs | Blocklist feed, SIEM correlation |

> **Pyramid of Pain**: Hash values (easy) → IP addresses → Domain names → Network artifacts → Host artifacts → Tools → TTPs (hardest). **Focus detection on TTPs, not just IOCs.**

---

## 🔄 Intelligence Lifecycle (F3EAD / Traditional)

```mermaid
graph LR
    Plan[Plan &\nDirect\nRequirements] --> Collect[Collect\nSources]
    Collect --> Process[Process\nNormalize, Enrich]
    Process --> Analyze[Analyze\nContext, Relevance]
    Analyze --> Disseminate[Disseminate\nActionable Output]
    Disseminate --> Feedback[Feedback\nEffectiveness, Gaps]
    Feedback --> Plan
    
    style Plan fill:#e3f2fd
    style Collect fill:#e8f5e9
    style Process fill:#fff3e0
    style Analyze fill:#fce4ec
    style Disseminate fill:#f3e5f5
    style Feedback fill:#e8f5e9
```

### Collection Sources

| Category | Examples | Access Method |
|----------|----------|---------------|
| **Open Source (OSINT)** | AlienVault OTX, Abuse.ch, URLhaus, MISP communities, GitHub, blogs | API, RSS, TAXII, scraping |
| **Commercial Feeds** | CrowdStrike, Mandiant, Recorded Future, Anomali, IBM X-Force | API, TAXII, platform |
| **ISAC/ISAO** | FS-ISAC, Health-ISAC, MS-ISAC, AUTO-ISAC | Member portal, TAXII |
| **Government** | CISA KEV, US-CERT, NCSC, CERT-EU | Email, API, portal |
| **Internal** | SOC tickets, malware sandbox, honeypots, DNS logs, NetFlow | SIEM, data lake |
| **Dark Web/Telegram** | Credential dumps, exploit sales, actor chatter | Specialized access |

---

## 📦 Standards & Formats

### STIX 2.1 (Structured Threat Information Expression)

| Object Type | Purpose |
|-------------|---------|
| **Indicator** | Pattern observable (IP, hash, domain, regex) |
| **Malware** | Malware family, variants, capabilities |
| **Attack-Pattern** | MITRE ATT&CK technique (TTP) |
| **Campaign** | Group of activities over time |
| **Intrusion-Set** | Threat actor/group (APT29, FIN7) |
| **Threat-Actor** | Individual or group attribution |
| **Tool** | Software used (Cobalt Strike, Mimikatz) |
| **Vulnerability** | CVE, exploitability |
| **Course-of-Action** | Mitigation, detection, response |
| **Relationship** | Links between objects (uses, targets, indicates) |

### TAXII 2.1 (Trusted Automated Exchange of Indicator Information)

| Component | Description |
|-----------|-------------|
| **Discovery** | `/taxii/` — API root, capabilities |
| **Collections** | `/collections/` — Logical grouping of STIX objects |
| **Manifest** | `/collections/{id}/manifest` — List of objects with versions |
| **Objects** | `/collections/{id}/objects/` — Get/add STIX objects |
| **Polling** | Client pulls; server supports `added_after` for incremental |

---

## 🛠️ Platforms

| Platform | Type | Key Features |
|----------|------|--------------|
| **MISP** | Open source | Threat sharing, STIX/TAXII, correlations, Galaxy (ATT&CK), PyMISP API |
| **OpenCTI** | Open source | Graph-based, STIX 2.1 native, connectors, enrichment, MITRE ATT&CK navigator |
| **TheHive** | Open source | Case management, analyzers, responders, MISP integration |
| **Cortex** | Open source | Analyzer/responder engine (100+ analyzers) |
| **EclecticIQ** | Commercial | Enterprise TIP, STIX/TAXII, enrichment, workflow |
| **ThreatQuotient** | Commercial | TIP, scoring, integration fabric |
| **Anomali ThreatStream** | Commercial | TIP, match, investigate, collaborate |

---

## 🔍 Threat Hunting — Hypothesis-Driven

```mermaid
graph TD
    Hypothesis[Hypothesis\n"APT29 uses WMI for lateral movement"] --> Scope[Scope\nData Sources, Time Range]
    Scope --> Data[Data Collection\nLogs, EDR, NetFlow, PCAP]
    Data --> Analytics[Analytics\nQueries, Stacking, ML, Visualization]
    Analytics --> Findings{Findings?}
    Findings -->|Yes| Investigate[Investigate\nTriage, Enrich, Validate]
    Findings -->|No| Refine[Refine Hypothesis\nNew Angle, More Data]
    Investigate --> Document[Document\nDetection Rule, IOC, Report]
    Investigate --> Feedback[Feedback\nUpdate Intel, Close Gaps]
    Document --> Detect[Deploy Detection\nSigma, YARA, SNORT, KQL]
    Refine --> Hypothesis
    
    style Hypothesis fill:#e3f2fd
    style Document fill:#e8f5e9
    style Detect fill:#fff3e0
```

### Hunting Methodologies

| Method | Description | Example |
|--------|-------------|---------|
| **Hypothesis-Driven** | Start with threat intel → hunt for TTP | "FIN7 uses Cobalt Strike → hunt for beacon patterns" |
| **Analytics-Driven** | Anomaly detection → investigate outliers | "Unusual PowerShell → investigate" |
| **Intel-Driven** | New IOC/report → retro-hunt | "New CVE exploited → scan logs for exploitation" |
| **Situational Awareness** | Environmental changes → hunt | "New admin account created → hunt for misuse" |

### MITRE ATT&CK for Hunting

| Tactic | Technique | Hunt Query Idea (KQL/Splunk) |
|--------|-----------|------------------------------|
| **Execution** | T1059.001 PowerShell | `EventCode=4104` + suspicious commands (IEX, DownloadString, Invoke-Expression) |
| **Persistence** | T1547.001 Registry Run Keys | Registry modifications under `HKLM\Software\Microsoft\Windows\CurrentVersion\Run` |
| **Privilege Escalation** | T1068 Exploitation for Privilege Escalation | CVE-2021-34527 (PrintNightmare) exploitation patterns |
| **Defense Evasion** | T1070.004 File Deletion | `EventCode=4663` + Delete + sensitive paths |
| **Credential Access** | T1003.001 LSASS Memory | `lsass.exe` access by non-system processes (ProcMon, Sysmon 10) |
| **Discovery** | T1018 Remote System Discovery | `nltest /domain_trusts`, `net view`, LDAP queries |
| **Lateral Movement** | T1021.004 Pass the Hash | NTLM authentication with no preceding logon (Event 4624 type 3) |
| **Collection** | T1005 Data from Local System | Large file reads from user directories |
| **Command & Control** | T1071.001 Web Protocols | Beaconing: regular intervals, same user-agent, low entropy |
| **Exfiltration** | T1041 Exfiltration Over C2 Channel | Large outbound to rare domains, DNS tunneling (high entropy subdomains) |

---

## 📈 Intelligence Operationalization

```mermaid
graph LR
    Feeds[Threat Feeds\nSTIX/TAXII, CSV, JSON] --> TIP[TIP\nMISP/OpenCTI]
    Internal[Internal Telemetry\nSIEM, EDR, DNS, NetFlow] --> TIP
    TIP --> Enrich[Enrichment\nContext, Scoring, Tagging]
    Enrich --> Action[Actionable Output]
    
    Action --> SIEM[SIEM\nCorrelation Rules, Lookups]
    Action --> IDS[IDS/IPS\nSuricata Rules, IP Reputation]
    Action --> FW[Firewall\nDynamic Block Lists]
    Action --> SOAR[SOAR\nPlaybooks, Auto-Block]
    Action --> Hunt[Hunting\nHypothesis, Queries]
    Action --> Vuln[Vuln Mgmt\nCVE Prioritization (KEV)]
    
    Feedback[Feedback\nHit/Miss, False Positives] --> TIP
    
    style TIP fill:#e3f2fd
    style Action fill:#fff3e0
```

### Scoring & Prioritization

| Factor | Weight | Example |
|--------|--------|---------|
| **Confidence** | High | Source reliability, corroboration |
| **Relevance** | High | Matches our sector, tech stack, geography |
| **Timeliness** | Medium | Age of indicator (hours vs months) |
| **Severity** | Medium | CVSS, actor capability, impact |
| **Actionability** | High | Can we block/detect/respond? |

> **KEV (Known Exploited Vulnerabilities)**: CISA catalog — **patch immediately** regardless of CVSS.

---

## 🤝 Sharing Communities

| Community | Sector | Access |
|-----------|--------|--------|
| **FS-ISAC** | Financial Services | Member |
| **Health-ISAC** | Healthcare | Member |
| **MS-ISAC** | US State/Local Gov | Free (gov) |
| **AUTO-ISAC** | Automotive | Member |
| **ONGC-ISAC** | Oil & Gas | Member |
| **MISP Communities** | Various (malware, botnet, phishing) | Open/Invite |
| **AlienVault OTX** | General | Free tier |
| **Abuse.ch** | Malware/botnet tracking | Free |
| **URLhaus** | Malware URLs | Free |

---

## ✅ Self-Check Questions

1. **Recall**: What are the four types of threat intelligence? Which is used for automated blocking?
2. **Explain**: What is the "Pyramid of Pain"? Why should detection focus on TTPs?
3. **Compare**: MISP vs OpenCTI — which is graph-based? Which has better STIX 2.1 support?
4. **Apply**: You receive a report on APT29 using T1021.004 (Pass the Hash). Design a hunt hypothesis and KQL query.
5. **Design**: Build an intel pipeline: OTX → MISP → Suricata/Zeek → SIEM → SOAR block. What formats at each step?
6. **Critique**: "We block all IPs from threat feeds." Why is this problematic?

---

## 🔗 Related Topics & Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Network Segmentation](../10-network-segmentation/README.md) | 09 | **Previous topic** — Segmentation limits blast radius |
| [IDS/IPS](../05-intrusion-detection-prevention/README.md) | 09 | Consumes threat intel for signatures |
| [SIEM & Security Monitoring](../12-security-monitoring-siem/README.md) | 09 | Central correlation platform |
| [Security Appliances](../../11-network-devices-and-infrastructure/04-firewalls-security-appliances/README.md) | 11 | Firewall dynamic block lists |
| [Incident Response](../13-incident-response/README.md) | 09 | Intel drives IR scope and attribution |
| [Compliance](../14-compliance-standards/README.md) | 09 | Intel for risk assessment, due diligence |
| [Emerging Threats](../15-emerging-threats/README.md) | 09 | Future threat landscape |

---

## 📖 Key References

| Reference | Link |
|-----------|------|
| MITRE ATT&CK | [attack.mitre.org](https://attack.mitre.org/) |
| STIX 2.1 Specification | [oasis-open.github.io/cti-documentation](https://oasis-open.github.io/cti-documentation/) |
| TAXII 2.1 Specification | [oasis-open.github.io/taxii-documentation](https://oasis-open.github.io/taxii-documentation/) |
| MISP Project | [misp-project.org](https://www.misp-project.org/) |
| OpenCTI | [opencti.io](https://www.opencti.io/) |
| CISA KEV | [cisa.gov/known-exploited-vulnerabilities-catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) |
| SANS Threat Hunting | [sans.org/posters](https://www.sans.org/posters/) |
| Diamond Model | [alturl.com/diamond](http://www.alturl.com/diamond) |

---

## 🧭 Navigation

| Previous | Next |
|----------|------|
| [10. Network Segmentation](../10-network-segmentation/README.md) | [12. Security Monitoring & SIEM](../12-security-monitoring-siem/README.md) |