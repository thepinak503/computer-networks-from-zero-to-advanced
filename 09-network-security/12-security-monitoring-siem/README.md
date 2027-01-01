# 12. Security Monitoring & SIEM

> **Navigation:** [Home](../../../README.md) > [Module 09](../README.md) > **Security Monitoring & SIEM**

---

## 🎯 Learning Objectives

- [ ] Design log collection architecture: agents, forwarders, parsers, normalization
- [ ] Build detection rules: correlation, behavioral, ML, threat intel enrichment
- [ ] Implement SIEM architecture: indexers, search heads, data models, dashboards
- [ ] Define metrics: MTTD, MTTR, coverage, false positive rate
- [ ] Integrate UEBA, SOAR, and threat hunting workflows

---

## 🏗️ SIEM Architecture

```mermaid
graph TB
    subgraph "Data Sources"
        NW[Network\nFirewall, Proxy, DNS, NetFlow, PCAP]
        EP[Endpoints\nEDR, Sysmon, Auditd, Windows Events]
        Cloud[Cloud\nCloudTrail, VPC Flow, GCP Audit, Azure AD]
        App[Applications\nWAF, API Gateway, Database, Custom]
        Intel[Threat Intel\nMISP, STIX/TAXII, Feeds]
        Identity[Identity\nAD, Okta, Azure AD, RADIUS]
    end
    
    subgraph "Collection Layer"
        Agents[Agents/Forwarders\nUniversal Forwarder, Filebeat, Fluent Bit, Vector]
        Syslog[Syslog/TLS\nRFC 5424/6587]
        API[API Collectors\nREST, GraphQL, Webhooks]
    end
    
    subgraph "Processing Layer"
        Parse[Parsing\nGrok, Regex, JSON, CEF, LEEF]
        Normalize[Normalization\nCIM/ECS/OTel Schema]
        Enrich[Enrichment\nGeoIP, ASN, Threat Intel, CMDB]
        Route[Routing\nIndex, Drop, Archive]
    end
    
    subgraph "Storage & Search"
        Hot[Hot Tier\nSSD, Real-time Search\n< 7 days]
        Warm[Warm Tier\nSSD/HDD, Frequent Search\n7-90 days]
        Cold[Cold Tier\nObject Store, Rare Search\n90 days - 7 yrs]
        Frozen[Frozen/Archive\nGlacier/S3, Compliance\n7+ years]
    end
    
    subgraph "Analysis Layer"
        Correlation[Correlation Engine\nRules, Behavioral, ML]
        Dashboards[Dashboards\nKibana, Grafana, Native]
        Alerting[Alerting\nThreshold, Anomaly, Risk Score]
        Hunting[Threat Hunting\nAd-hoc Query, Notebooks]
    end
    
    NW --> Agents
    EP --> Agents
    Cloud --> API
    App --> Syslog
    App --> API
    Intel --> API
    Identity --> Syslog
    Identity --> API
    
    Agents --> Parse
    Syslog --> Parse
    API --> Parse
    
    Parse --> Normalize
    Normalize --> Enrich
    Enrich --> Route
    Route --> Hot
    Route --> Warm
    Route --> Cold
    Route --> Frozen
    
    Hot --> Correlation
    Warm --> Correlation
    Cold --> Hunting
    
    Correlation --> Alerting
    Correlation --> Dashboards
    Hunting --> Dashboards
    
    style Hot fill:#ffcdd2
    style Warm fill:#fff3e0
    style Cold fill:#e3f2fd
    style Frozen fill:#e8f5e9
```

---

## 📥 Log Collection & Normalization

### Common Log Formats

| Format | Description | Example |
|--------|-------------|---------|
| **Syslog (RFC 5424)** | Structured, facility/severity, structured data | `<165>1 2024-01-15T10:30:00Z host app - - [meta] message` |
| **CEF (Common Event Format)** | Key=value, ArcSight standard | `CEF:0|Vendor|Product|Version|Signature|Name|Severity|Extensions` |
| **LEEF (Log Event Extended Format)** | IBM/QRadar, key=value, tab-delimited | `LEEF:2.0|Vendor|Product|Version|EventID|key=value\tkey=value` |
| **JSON** | Native structured, preferred for modern | `{"timestamp": "...", "source": "firewall", "action": "deny"}` |
| **Windows Event Log** | XML/Rendered, Event ID based | Security 4624, Sysmon 1, 3, 7, 10, 11, 13 |

### Normalization Schemas

| Schema | Vendor | Focus |
|--------|--------|-------|
| **CIM (Common Information Model)** | Splunk | Tag-based, data models (Authentication, Network Traffic, Malware) |
| **ECS (Elastic Common Schema)** | Elastic | Field-based, 500+ fields, OTel aligned |
| **OTel (OpenTelemetry)** | CNCF | Vendor-neutral, traces/metrics/logs unification |
| **OSSEM** | Community | MITRE ATT&CK mapped, detection-focused |

> **Best Practice**: Normalize at ingest (ECS/CIM). Enrich with GeoIP, ASN, threat intel, CMDB (asset owner, criticality).

---

## 🎯 Detection Engineering

### Rule Types

| Type | Description | Latency | Example |
|------|-------------|---------|---------|
| **Threshold** | Count > X in time window | Near real-time | 5 failed SSH in 1 min |
| **Correlation** | Event A AND Event B within window | Near real-time | Logon + process creation (Sysmon 1) |
| **Behavioral/Anomaly** | Deviation from baseline | Minutes-hours | Impossible travel, rare process parent |
| **Threat Intel Match** | IOC lookup (IP, hash, domain) | Real-time | C2 IP in firewall logs |
| **ML-Based** | Clustering, classification, forecasting | Batch/streaming | DGA detection, beaconing |
| **Sigma** | Vendor-neutral rule format | Any backend | Convert to Splunk, Elastic, KQL, LogPoint |

### Sigma Rule Example

```yaml
title: Suspicious PowerShell Download
id: a1b2c3d4-e5f6-7890-abcd-ef1234567890
status: test
description: Detects PowerShell download cradles
author: Analyst
date: 2024/01/15
logsource:
  product: windows
  service: powershell
detection:
  selection:
    EventID: 4104  # Script Block Logging
    ScriptBlockText|contains:
      - 'Invoke-Expression'
      - 'IEX'
      - 'DownloadString'
      - 'Invoke-WebRequest'
      - 'Net.WebClient'
  condition: selection
falsepositives:
  - Legitimate admin scripts
level: high
tags:
  - attack.execution
  - attack.t1059.001
```

---

## 📊 Key Metrics & KPIs

| Metric | Definition | Target |
|--------|------------|--------|
| **MTTD** (Mean Time to Detect) | Alert creation - event occurrence | < 1 hour (critical), < 24 hours (high) |
| **MTTR** (Mean Time to Respond) | Closure - alert creation | < 4 hours (critical), < 24 hours (high) |
| **Coverage** | % of MITRE ATT&CK techniques with detection | > 80% |
| **False Positive Rate** | FP alerts / total alerts | < 10% (after tuning) |
| **Alert Volume** | Alerts per analyst per day | < 50 (manageable) |
| **Log Ingestion Latency** | Event occurrence - searchable | < 5 minutes |
| **Parser Coverage** | % of sources with working parsers | 100% critical, > 90% all |

---

## 🧠 UEBA — User & Entity Behavior Analytics

```mermaid
graph LR
    Data[Logs, Flows, Auth, File Access] --> Baseline[Baseline Learning\nPeer Groups, Seasonality]
    Baseline --> Profile[Behavioral Profile\nUser, Host, Service Account]
    Live[Live Activity] --> Profile
    Profile --> Scoring[Risk Scoring\nAnomaly Detection]
    Scoring --> Alert[High Risk Alert\nContext: Who, What, When, Why]
    
    Feedback[Analyst Feedback] --> Baseline
    
    style Baseline fill:#e3f2fd
    style Profile fill:#fff3e0
    style Scoring fill:#e8f5e9
```

| Use Case | Detection |
|----------|-----------|
| **Impossible Travel** | User logs in from NY then London in 2 hours |
| **Privilege Escalation** | Service account runs interactive commands |
| **Data Staging** | Large archive creation in unusual location |
| **Beaconing** | Regular outbound to rare domain (C2) |
| **Lateral Movement** | Admin account accesses 50+ hosts in 1 hour |
| **Insider Threat** | Off-hours bulk download by departing employee |

---

## 🤖 SOAR — Security Orchestration, Automation & Response

```mermaid
graph TD
    Alert[SIEM Alert] --> SOAR[SOAR Playbook Trigger]
    SOAR --> Enrich[Auto-Enrichment\nVT, WHOIS, Passive DNS, Threat Intel]
    Enrich --> Decision{Risk Score}
    Decision -->|High| AutoContain[Auto-Contain\nBlock IP, Disable User, Quarantine Host]
    Decision -->|Medium| Ticket[Create Ticket\nAssign to Analyst]
    Decision -->|Low| Log[Log & Monitor]
    AutoContain --> Notify[Notify Stakeholders\nSlack, Email, PagerDuty]
    Ticket --> Analyst[Analyst Investigation]
    Analyst --> Respond[Manual Response\nPlaybook Actions]
    Respond --> Close[Close + Lessons Learned]
    Close --> Feedback[Update Playbook\nTune Rules]
    
    style AutoContain fill:#ffcdd2
    style Ticket fill:#fff3e0
    style Feedback fill:#e8f5e9
```

### Common Playbooks

| Playbook | Trigger | Actions |
|----------|---------|---------|
| **Phishing Email** | User reports / email gateway | Extract IOCs, block sender/domain, search for clicks, reset creds if clicked |
| **Malware Detection** | EDR alert | Quarantine host, block hashes, collect forensic artifacts, scan network |
| **Brute Force** | SIEM correlation | Block source IP, reset targeted accounts, enable MFA |
| **Data Exfil** | DLP / UEBA | Block egress, disable account, forensic image, legal notify |
| **Vuln Exploitation** | IDS / Threat Intel | Patch verification, scan for compromise, block exploit IPs |

---

## 📈 SIEM Platform Comparison

| Platform | Architecture | Strengths | Considerations |
|----------|--------------|-----------|----------------|
| **Splunk** | Search head + indexers | Mature, CIM, MLTK, huge ecosystem | Cost (ingest volume), complexity |
| **Elastic (ELK/EFK)** | Distributed (Beats/Logstash/Fluent Bit → Elasticsearch) | Open, scalable, ECS, ML, free tier | Operational overhead, JVM tuning |
| **Microsoft Sentinel** | Cloud-native (Log Analytics + KQL) | Azure/365 native, UEBA, SOAR, pay-as-you-go | Vendor lock-in, KQL learning curve |
| **CrowdStrike Falcon LogScale** | Cloud, columnar | High compression, fast search, CrowdStrike integration | Newer ecosystem |
| **Datadog Security** | Cloud, unified | Metrics+Logs+Traces, cloud-native | Cost at scale |
| **Sumo Logic** | Cloud, multi-tenant | Partitioning, CIP, cloud-native | Query language |
| **Graylog** | Open source (MongoDB+ES) | Free, plugin ecosystem | Scale limits, no native ML |
| **Wazuh** | Open source (ELK-based) | Host-based, compliance, ruleset | Operational complexity |

---

## ✅ Self-Check Questions

1. **Recall**: What are the four tiers of SIEM storage? Which is for real-time search?
2. **Explain**: Why normalize logs to ECS/CIM at ingest rather than at search time?
3. **Compare**: Threshold rule vs behavioral anomaly vs ML detection. When to use each?
4. **Apply**: Write a Sigma rule for: "Windows Event 4624 (Logon) with LogonType=3 (Network) from non-domain IP".
5. **Design**: You have 50 TB/day of logs. Design hot/warm/cold architecture with retention and cost optimization.
6. **Critique**: "Our SIEM has 10,000 rules." Why is this a problem?

---

## 🔗 Related Topics & Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Threat Intelligence](../11-threat-intelligence/README.md) | 09 | **Previous topic** — Intel feeds enrich SIEM |
| [IDS/IPS](../05-intrusion-detection-prevention/README.md) | 09 | IDS alerts → SIEM correlation |
| [Incident Response](../13-incident-response/README.md) | 09 | SIEM alerts drive IR |
| [Network Performance](../../12-network-performance/README.md) | 12 | NetFlow/sFlow for network behavioral analytics |
| [Network Management](../../13-network-management-and-troubleshooting/README.md) | 13 | Log collection, SNMP, telemetry |
| [Compliance](../14-compliance-standards/README.md) | 09 | SIEM for audit, log retention |
| [Emerging Threats](../15-emerging-threats/README.md) | 09 | New detection requirements |

---

## 📖 Key References

| Reference | Link |
|-----------|------|
| Splunk CIM | [docs.splunk.com/CIM](https://docs.splunk.com/Documentation/CIM) |
| Elastic ECS | [ecs.elastic.co](https://www.elastic.co/guide/en/ecs/current/index.html) |
| OpenTelemetry | [opentelemetry.io](https://opentelemetry.io/) |
| Sigma Rules | [github.com/SigmaHQ/sigma](https://github.com/SigmaHQ/sigma) |
| MITRE ATT&CK | [attack.mitre.org](https://attack.mitre.org/) |
| NIST SP 800-92 | [Log Management](https://csrc.nist.gov/publications/detail/sp/800-92/final) |
| NIST SP 800-137 | [Continuous Monitoring](https://csrc.nist.gov/publications/detail/sp/800-137/final) |

---

## 🧭 Navigation

| Previous | Next |
|----------|------|
| [11. Threat Intelligence](../11-threat-intelligence/README.md) | [13. Incident Response](../13-incident-response/README.md) |