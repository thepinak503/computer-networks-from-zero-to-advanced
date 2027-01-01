# 05. Intrusion Detection & Prevention (IDS/IPS)

> **Navigation:** [Home](../../../README.md) > [Module 09](../README.md) > **Intrusion Detection & Prevention**

---

## 🎯 Learning Objectives

- [ ] Distinguish IDS (detection) vs IPS (prevention) and deployment modes
- [ ] Compare signature-based, anomaly-based, and hybrid detection
- [ ] Write and tune Suricata/Zeek rules for custom threats
- [ ] Design sensor placement for network visibility (SPAN, TAP, cloud)
- [ ] Integrate IDS/IPS with SIEM, SOAR, and threat intelligence

---

## 🎯 IDS vs IPS — Detection vs Prevention

| Aspect | IDS (Intrusion Detection System) | IPS (Intrusion Prevention System) |
|--------|----------------------------------|-----------------------------------|
| **Position** | Out-of-band (SPAN/TAP) | Inline (traffic flows through) |
| **Action** | Alert, log, notify | Drop, reset, block, rate-limit |
| **Risk** | Zero impact on traffic | False positive = service outage |
| **Latency** | None added | Microseconds to milliseconds |
| **Deployment** | Easier (no inline risk) | Requires HA, bypass, careful tuning |
| **Use Case** | Visibility, forensics, compliance | Active blocking, automated response |

> **Best Practice**: Start with IDS, tune rules, then promote to IPS. Never deploy IPS inline without thorough testing.

---

## 🔍 Detection Methodologies

### Signature-Based (Misuse Detection)

```mermaid
graph LR
    Traffic[Network Traffic] --> Engine[Detection Engine]
    SigDB[(Signature Database\nSnort/Suricata Rules)] --> Engine
    Engine --> Match{Pattern Match?}
    Match -->|Yes| Alert[Generate Alert]
    Match -->|No| Pass[Pass Traffic]
    
    style SigDB fill:#e3f2fd
```

| Characteristic | Detail |
|----------------|--------|
| **Accuracy** | High for known threats (low FP) |
| **Coverage** | Only known signatures |
| **Maintenance** | Daily/weekly rule updates (ET Pro, Talos, Emerging Threats) |
| **Evasion** | Fragmentation, encoding, polymorphism, encryption |
| **Performance** | Fast (Aho-Corasick, Hyperscan) |

#### Example Suricata Rule

```suricata
alert tcp $EXTERNAL_NET any -> $HOME_NET 22 \
    (msg:"ET SCAN SSH Brute Force Attempt"; \
     flow:to_server,established; \
     content:"SSH-"; offset:0; depth:4; \
     detection_filter:track by_src, count 10, seconds 60; \
     threshold:type both, track by_src, count 5, seconds 60; \
     classtype:attempted-recon; sid:2024001; rev:1; \
     metadata:created_at 2024_01_15;)
```

### Anomaly-Based (Behavioral Detection)

```mermaid
graph LR
    Baseline[Baseline Learning\n(Weeks of Clean Traffic)] --> Profile[Behavioral Profile\nStats, ML Model]
    Live[Live Traffic] --> Profile
    Profile --> Anomaly{Deviation > Threshold?}
    Anomaly -->|Yes| Alert[Alert: Anomalous Behavior]
    Anomaly -->|No| Pass[Pass Traffic]
    
    Feedback[Analyst Feedback] --> Profile
    
    style Baseline fill:#e8f5e9
    style Profile fill:#fff3e0
```

| Approach | Technique | Example |
|----------|-----------|---------|
| **Statistical** | Mean/stddev, thresholds | Bytes/sec > 3σ, new port > threshold |
| **Machine Learning** | Isolation Forest, LSTM, Autoencoder | Encrypted traffic classification, DGA detection |
| **Protocol Analysis** | State machine violations | TCP flag combos, HTTP method anomalies |
| **Peer Group** | Compare to similar hosts | Server suddenly scanning |

> **Challenge**: Higher false positives. Requires baselining, tuning, and analyst feedback loop.

### Hybrid Detection (Modern Standard)

| Layer | Technique | Tools |
|-------|-----------|-------|
| **L3/L4** | Signature (port scans, exploits) | Suricata, Snort |
| **L7** | Protocol parsing + signatures | Suricata (HTTP, TLS, DNS, SMB), Zeek |
| **Behavioral** | ML on flow metadata (NetFlow/IPFIX) | Zeek, Arkime, custom ML |
| **Threat Intel** | IOC matching (IP, domain, hash) | MISP, OpenCTI, STIX/TAXII feeds |
| **File Analysis** | Static + sandbox | Suricata file extraction + CAPE/Joe Sandbox |

---

## 📡 Sensor Placement & Visibility

```mermaid
graph TB
    Internet[Internet]
    EdgeFW[Edge Firewall]
    DMZ[DMZ]
    CoreSW[Core Switch]
    AccessSW[Access Switches]
    Servers[Server VLAN]
    Users[User VLANs]
    Cloud[Cloud/VPC]
    
    Internet --> EdgeFW
    EdgeFW --> DMZ
    EdgeFW --> CoreSW
    CoreSW --> AccessSW
    AccessSW --> Users
    CoreSW --> Servers
    CoreSW --> Cloud
    
    Sensor1[SPAN/TAP\nNorth-South] -.-> EdgeFW
    Sensor2[SPAN/TAP\nEast-West] -.-> CoreSW
    Sensor3[SPAN/TAP\nServer] -.-> Servers
    Sensor4[Cloud Mirror\nVPC Traffic Mirror] -.-> Cloud
    Sensor5[Host Agent\nEDR/Zeek] -.-> Servers
    Sensor6[Host Agent\nEDR] -.-> Users
    
    style Sensor1 fill:#e3f2fd
    style Sensor2 fill:#e8f5e9
    style Sensor3 fill:#fff3e0
    style Sensor4 fill:#fce4ec
    style Sensor5 fill:#f3e5f5
    style Sensor6 fill:#f3e5f5
```

| Placement | Visibility | Pros | Cons |
|-----------|------------|------|------|
| **Internet Edge (SPAN/TAP)** | North-South | Internet threats, C2, exfil | Misses east-west, encrypted |
| **Core Switch (SPAN)** | East-West | Lateral movement, internal recon | High volume, oversubscription |
| **Server VLAN (TAP)** | Critical assets | Database attacks, ransomware | Limited to segment |
| **Cloud VPC Mirror** | Cloud workloads | Cloud-native visibility | Cost, egress limits |
| **Host Agent (Zeek/EDR)** | Process-level | Encrypted payload, host context | Deployment overhead |

> **Encrypted Traffic**: Use TLS inspection (firewall/proxy) or host agents (eBPF, EDR) for payload visibility. JA3/JA3S fingerprinting for TLS client/server identification without decryption.

---

## ⚙️ Suricata — Modern IDS/IPS Engine

### Architecture

```mermaid
graph TB
    Input[Packet Input\nAF_PACKET, PF_RING, NETMAP, DPDK] --> Decode[Decode\nEthernet, VLAN, MPLS, PPPoE]
    Decode -> Stream[Stream Reassembly\nTCP, UDP, ICMP]
    Stream -> Detect[Detection Engine\nSignature + Lua + Rust]
    Detect -> Alert[Alert Output\nEVE JSON, Syslog, Unix Socket]
    Detect -> File[File Extraction\nStore to Disk]
    File -> Sandbox[Sandbox Submission\nCAPE, Joe, Hybrid Analysis]
    
    Config[suricata.yaml] --> All
    Rules[Rules\n.rules, .yaml] --> Detect
    ThreatIntel[Threat Intel\nIP/Domain/Hash Sets] --> Detect
    
    style Detect fill:#fff3e0
```

### Key Suricata Features

| Feature | Description |
|---------|-------------|
| **Multi-threaded** | Scale to 100Gbps+ with RSS/flow hashing |
| **Protocol Parsers** | HTTP, TLS, DNS, SSH, SMB, NFS, KRB5, MQTT, Modbus, DNP3 |
| **File Extraction** | Reassemble and extract files (magic, hash, store) |
| **EVE JSON** | Structured event output (Elastic, Splunk, Kafka) |
| **Lua/Rust Scripting** | Custom detection logic |
| **Hyperscan** | High-performance regex matching |
| **IPS Modes** | NFQUEUE (Linux), IPFW (BSD), WinDivert (Windows) |

### Rule Performance Tuning

| Technique | Impact |
|-----------|--------|
| **Fast Pattern** | Use `fast_pattern` on rare content |
| **Flowbits** | Track state across packets efficiently |
| **Thresholding** | `detection_filter`, `threshold` reduce alert volume |
| **Rule Profiling** | `suricata --rule-profiling` identify expensive rules |
| **Offload** | XDP/eBPF pre-filter, AF_XDP zero-copy |

---

## 🦫 Zeek (formerly Bro) — Network Security Monitor

| Aspect | Zeek Approach |
|--------|---------------|
| **Philosophy** | "Logs, not alerts" — high-fidelity structured logs |
| **Language** | Domain-specific (Zeek scripting), event-driven |
| **Output** | 50+ log types (conn, http, dns, ssl, files, x509, ssh, smb, rdp, kerberos, ...) |
| **Extensibility** | Packages (zkg), custom scripts, Kafka/Elastic writers |
| **Performance** | Single-threaded per worker, cluster via PF_RING/AF_PACKET |

### Key Log Types

| Log | Description | Use Case |
|-----|-------------|----------|
| **conn.log** | Every connection (5-tuple, duration, bytes, state) | Traffic analysis, baselining |
| **http.log** | HTTP requests/responses (URL, UA, status, headers) | Web attacks, C2, data exfil |
| **dns.log** | DNS queries/responses (query, answer, TTL, RCODE) | DGA, tunneling, hijacking |
| **ssl.log** | TLS handshakes (JA3, cert, cipher, version, SNI) | Cert validation, JA3 hunting |
| **files.log** | Extracted files (MIME, hash, size, source) | Malware delivery, exfil |
| **x509.log** | Certificate details | Cert transparency, pinning check |
| **ssh.log** | SSH sessions (client/server, auth, algorithms) | Brute force, weak crypto |
| **smb.log** | SMB file/pipe operations | Lateral movement, ransomware |
| **weird.log** | Protocol anomalies | Evasion, malformed packets |

---

## 🎯 Threat Intelligence Integration

```mermaid
graph LR
    Feeds[Threat Intel Feeds\nMISP, OpenCTI, AlienVault OTX,\nAbuse.ch, Custom STIX/TAXII] --> Processor[Enrichment Processor\nNormalize, Deduplicate, Score]
    Processor --> Sets[IP Sets\nDomain Sets\nHash Sets\nJA3 Sets]
    Sets --> Suricata[Suricata\nIP Reputation, Hostile Lists]
    Sets --> Zeek[Zeek\nIntel Framework]
    Sets --> SIEM[SIEM\nCorrelation Rules]
    Sets --> Firewall[Firewall\nDynamic Block Lists]
    
    Feedback[Analyst Feedback\nTrue/False Positive] --> Processor
    
    style Feeds fill:#e3f2fd
    style Sets fill:#e8f5e9
```

### STIX/TAXII Standards

| Standard | Purpose |
|----------|---------|
| **STIX 2.1** | Structured threat info (indicators, malware, campaigns, threat actors) |
| **TAXII 2.1** | Transport protocol for STIX (HTTPS, discovery, collections, polling) |
| **OpenIOC** | Legacy indicator format (being replaced by STIX) |
| **MISP Format** | JSON-based, widely used in sharing communities |

---

## 📊 Alert Triage & Response Workflow

```mermaid
graph TD
    Alert[Alert Generated\nSuricata/Zeek/SIEM] --> Enrich[Enrichment\nIP Reputation, GeoIP, ASN,\nPassive DNS, WHOIS, VT]
    Enrich --> Triage{Triage}
    Triage -->|False Positive| Tune[Tune Rule\nThreshold, Exception]
    Triage -->|Low Severity| Log[Log & Monitor\nTrend Analysis]
    Triage -->|High Severity| Investigate[Investigate\nPCAP, Host Logs, EDR]
    Investigate --> Confirm{Confirmed?}
    Confirm -->|No| Tune
    Confirm -->|Yes| Contain[Contain\nBlock IP, Quarantine Host,\nReset Session]
    Contain --> Eradicate[Eradicate\nMalware Removal, Patch]
    Eradicate --> Recover[Recover\nRestore, Verify]
    Recover --> Lessons[Lessons Learned\nUpdate Rules, Intel, Playbooks]
    
    style Tune fill:#fff3e0
    style Contain fill:#ffcdd2
    style Lessons fill:#e8f5e9
```

---

## ✅ Self-Check Questions

1. **Recall**: What is the fundamental difference between IDS and IPS deployment?
2. **Explain**: Why does signature-based detection fail against encrypted C2 channels?
3. **Apply**: Write a Suricata rule to detect: TCP connections to port 4444 with "METASPLOIT" in first 100 bytes.
4. **Compare**: When would you use Zeek vs Suricata? Can they complement each other?
5. **Design**: You need to monitor east-west traffic in a 100 Gbps data center. Describe sensor placement, hardware, and tooling.
6. **Tune**: Your IDS generates 50,000 alerts/day. Describe a systematic tuning process.

---

## 🔗 Related Topics & Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Firewall Technologies](../04-firewall-technologies/README.md) | 09 | **Previous topic** — Firewall blocks, IDS detects what passes |
| [SIEM & Security Monitoring](../12-security-monitoring-siem/README.md) | 09 | Centralized alert correlation, log aggregation |
| [Threat Intelligence](../11-threat-intelligence/README.md) | 09 | Feeds for IDS/IPS signature enrichment |
| [Security Appliances](../../11-network-devices-and-infrastructure/04-firewalls-security-appliances/README.md) | 11 | Hardware IPS/IDS appliances |
| [Network Performance](../../12-network-performance/README.md) | 12 | IDS impact on latency/throughput |
| [eBPF/XDP](../../16-advanced-networking/04-ebpf-xdp/README.md) | 16 | Kernel-level packet capture for IDS |
| [Malware Analysis](../../17-emerging-networking/README.md) | 17 | File extraction → sandbox analysis |

---

## 📖 Key References

| Reference | Link |
|-----------|------|
| Suricata User Guide | [suricata.readthedocs.io](https://suricata.readthedocs.io/) |
| Zeek Documentation | [docs.zeek.org](https://docs.zeek.org/) |
| Emerging Threats Rules | [rules.emergingthreats.net](https://rules.emergingthreats.net/) |
| Snort Rule Writing | [snort.org/documents](https://www.snort.org/documents) |
| STIX/TAXII 2.1 | [oasis-open.org](https://oasis-open.github.io/cti-documentation/) |
| MISP Project | [misp-project.org](https://www.misp-project.org/) |
| NIST SP 800-94 | [Intrusion Detection Systems](https://csrc.nist.gov/publications/detail/sp/800-94/final) |

---

## 🧭 Navigation

| Previous | Next |
|----------|------|
| [04. Firewall Technologies](../04-firewall-technologies/README.md) | [06. VPNs](../06-vpns/README.md) |