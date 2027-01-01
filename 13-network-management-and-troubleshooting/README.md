# Module 13: Network Management & Troubleshooting — Observability, Automation & Operations

> **"You can't manage what you can't measure. You can't fix what you don't understand."**

---

## 📖 Module Overview

This module covers **network operations** — the practices, tools, and methodologies for managing, monitoring, and troubleshooting networks at scale. We'll explore SNMP, streaming telemetry, NetFlow, automation (Ansible, Nornir, Terraform), GitOps, and systematic troubleshooting frameworks.

**Estimated Study Time:** 8–12 hours

---

## 🎯 Learning Objectives

| Objective | Description |
|-----------|-------------|
| **Implement observability** | Metrics, logs, traces — SNMP, gNMI, NetFlow, eBPF, OpenTelemetry |
| **Automate network ops** | IaC (Terraform), Config mgmt (Ansible/Nornir), CI/CD for networks |
| **Troubleshoot systematically** | USE/RED methods, binary search, packet capture, control plane vs data plane |
| **Design for operability** | Standardized configs, golden templates, compliance, drift detection |
| **Run incidents** | Runbooks, war rooms, postmortems, blameless culture |

---

## 📋 Prerequisites

| Requirement | Status |
|-------------|--------|
| **Modules 00-12** | ✅ Required (all layers, protocols, devices) |
| **Linux CLI, scripting (Python/Go)** | ✅ Required |
| **Git, CI/CD concepts** | ✅ Helpful |

> **Previous Module:** [Module 12: Network Performance](../12-network-performance/README.md)  
> **Next Module:** [Module 14: Virtualization & Cloud Networking](../14-virtualization-and-cloud-networking/README.md)

---

## 📚 Detailed Table of Contents

### 13.1 Network Observability Pillars

#### Metrics (Time Series)
| Source | Protocol | Examples |
|--------|----------|----------|
| **SNMP** | UDP 161 | Interface counters, CPU, memory, temperature |
| **Streaming Telemetry** | gNMI (gRPC), NETCONF | Sub-second, push-based, structured (OpenConfig/YANG) |
| **NetFlow / IPFIX / sFlow** | UDP 2055/4739/6343 | Flow records (5-tuple, bytes, pkts, timestamps) |
| **Prometheus** | HTTP Pull | Application + node exporter, blackbox prober |
| **eBPF** | Kernel | Socket latency, retransmits, drops, queue depth |

#### Logs (Events)
| Source | Format | Tools |
|--------|--------|-------|
| **Syslog** | RFC 5424 (structured) | rsyslog, syslog-ng, Vector, Fluent Bit |
| **Structured (JSON)** | Application/device native | Loki, Elasticsearch, ClickHouse |
| **Audit** | Config changes, login | AAA servers, TACACS+/RADIUS logs |

#### Traces (Request Flow)
| Method | Scope | Tools |
|--------|-------|-------|
| **Distributed Tracing** | Application (OpenTelemetry) | Jaeger, Tempo, Zipkin, Grafana |
| **Network Path Tracing** | Hop-by-hop (TWAMP, Paris traceroute) | RIPE Atlas, Looking Glasses |
| **Packet Capture** | Full fidelity | Wireshark, Zeek, tcpdump, Arkime |

### 13.2 Monitoring Stack Architecture

#### Modern Stack (Prometheus + Grafana + Loki + Tempo)
```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  Targets    │────►│ Prometheus  │◄───►│  Alertmanager │
│ (Exporters) │     │  (Metrics)  │     │  (Alerts)    │
└─────────────┘     └──────┬──────┘     └─────────────┘
                           │
              ┌────────────┼────────────┐
              ▼            ▼            ▼
         ┌─────────┐ ┌──────────┐ ┌──────────┐
         │ Grafana │ │   Loki   │ │  Tempo   │
         │(Dashbrd)│ │  (Logs)  │ │ (Traces) │
         └─────────┘ └──────────┘ └──────────┘
```

#### Network-Specific Exporters
| Exporter | Target | Metrics |
|----------|--------|---------|
| **snmp_exporter** | SNMP devices | IF-MIB, ENTITY-MIB, BGP4-MIB, custom |
| **blackbox_exporter** | Probing | ICMP, TCP, HTTP, DNS, TLS expiry |
| **bgp_exporter** | BGP peers | Peer state, prefixes, updates |
| **node_exporter** | Linux hosts | CPU, mem, disk, net, netstat |
| **dcgm_exporter** | NVIDIA GPUs | GPU utilization, memory, temp |

### 13.3 Streaming Telemetry (gNMI / NETCONF)

#### gNMI (gRPC Network Management Interface)
```
Subscription Modes:
  - ONCE: Single snapshot
  - STREAM: Continuous updates (SAMPLE, ON_CHANGE, TARGET_DEFINED)
  
Paths (OpenConfig / IETF / Vendor YANG):
  /interfaces/interface[name=eth0]/state/counters
  /network-instances/network-instance[name=default]/protocols/protocol[bGP]/bgp/neighbors
```

**Advantages over SNMP**:
- Push-based (sub-second)
- Structured data (protobuf)
- Single connection for many paths
- Native encryption (TLS), authentication

#### NETCONF (RFC 6241) + YANG
```
Operations: get, get-config, edit-config, copy-config, delete-config, lock, unlock, close-session
Transport: SSH (port 830)
Data Modeling: YANG (RFC 7950)
```
**Use Cases**: Configuration management, transactional commits, validation

### 13.4 Flow Analysis (NetFlow / IPFIX / sFlow)

| Protocol | Standard | Transport | Features |
|----------|----------|-----------|----------|
| **NetFlow v5** | Cisco proprietary | UDP | Fixed template, IPv4 only |
| **NetFlow v9** | Cisco (RFC 3954) | UDP | Template-based, extensible |
| **IPFIX** | IETF (RFC 7011) | UDP/TCP/SCTP | Standardized NetFlow v9 |
| **sFlow** | InMon (RFC 3176) | UDP | Packet sampling (1:N), counters |

#### Flow Record Fields (Key)
```
IPv4 Src/Dst, IPv6 Src/Dst
L4 Src/Dst Port, Protocol
ToS/DSCP, TCP Flags
Input/Output Interface (SNMP ifIndex)
Packet Count, Byte Count
Start/End Time (sysUpTime)
BGP: Src/Dst AS, Next Hop
VLAN ID, MPLS Labels
```

#### Analysis Use Cases
- **Traffic engineering**: Top talkers, application mix, capacity planning
- **Security**: DDoS detection, C2 beaconing, data exfiltration, scanning
- **Peering**: Traffic ratios, IXP optimization, CDN placement
- **Troubleshooting**: Path verification, asymmetry, black holes

### 13.5 Network Automation

#### Configuration Management Tools
| Tool | Language | Model | Best For |
|------|----------|-------|----------|
| **Ansible** | YAML + Jinja2 | Push (SSH) | Heterogeneous, agentless, large community |
| **Nornir** | Python | Push (Python) | Programmatic, complex logic, Pythonistas |
| **SaltStack** | YAML + Jinja2 | Push/Minion | Scale, event-driven |
| **Terraform** | HCL | Declarative (API) | Infrastructure provisioning, day-0 |

#### Ansible Network Example
```yaml
# playbook.yml
- hosts: switches
  collections:
    - cisco.ios
    - arista.eos
  tasks:
    - name: Configure VLAN 100
      ios_vlan:
        vlan_id: 100
        name: "Servers"
        state: present
      register: result

    - name: Verify
      ios_command:
        commands: "show vlan id 100"
      when: result.changed
```

#### Nornir Python Example
```python
from nornir import InitNornir
from nornir_scrapli.tasks import send_configs
from nornir_utils.plugins.functions import print_result

nr = InitNornir(config_file="config.yaml")

def configure_vlan(task):
    cmds = [
        "vlan 100",
        "name Servers"
    ]
    task.run(task=send_configs, configs=cmds)

results = nr.run(task=configure_vlan)
print_result(results)
```

#### GitOps for Networking
```
Git (Source of Truth)
    │
    ├── CI Pipeline (Lint, Test, Validate)
    │       │
    │       ├── yamllint, ansible-lint, nornir dry-run
    │       ├── Batfish / pybatfish (config analysis)
    │       ├── Containerlab / clabernetes (topology test)
    │       └── Integration tests (connectivity, protocols)
    │
    └── CD Pipeline (Deploy)
            │
            ├── Canary (subset of devices)
            ├── Progressive rollout
            └── Rollback on health check failure
```

### 13.6 Configuration Compliance & Drift Detection

#### Golden Configuration Templates
```
Base Template (Jinja2):
  hostname {{ inventory_hostname }}
  !
  {% for vlan in vlans %}
  vlan {{ vlan.id }}
   name {{ vlan.name }}
  {% endfor %}
  !
  {% for intf in interfaces %}
  interface {{ intf.name }}
   description {{ intf.desc }}
   {% if intf.mode == 'access' %}
   switchport mode access
   switchport access vlan {{ intf.vlan }}
   {% else %}
   switchport mode trunk
   switchport trunk allowed vlan {{ intf.trunk_vlans }}
   {% endif %}
  {% endfor %}
```

#### Drift Detection
```bash
# Tools: NetBox, Nautobot, Slurpit, Netmiko + Diff
# Process:
1. Pull running config from device
2. Render intended config from source of truth
3. Diff (ignore dynamic: counters, timestamps, crypto keys)
4. Alert on drift (Prometheus alert, PagerDuty, Slack)
5. Auto-remediate (optional, with approval)
```

### 13.7 Systematic Troubleshooting Frameworks

#### USE Method (Utilization, Saturation, Errors) — Brendan Gregg
| Resource | Utilization | Saturation | Errors |
|----------|-------------|------------|--------|
| **CPU** | % busy | Run queue length | Error counters |
| **Memory** | % used | Swap/page faults | ECC errors |
| **Network** | % bandwidth | Queue depth, drops | CRC, collisions, buffer errors |
| **Disk** | % busy | Queue length, latency | SMART errors |

#### RED Method (Rate, Errors, Duration) — Tom Wilkie (for Services)
| Metric | Description |
|--------|-------------|
| **Rate** | Requests per second (throughput) |
| **Errors** | Failed requests per second |
| **Duration** | Latency distribution (p50, p95, p99) |

#### Binary Search Troubleshooting
```
Problem: "App is slow"
1. Is it the network? → ping/traceroute → if clean, not network
2. Is it the server? → top, iostat, netstat → if clean, not server
3. Is it the application? → logs, traces, profiles → find bottleneck
4. Is it the database? → slow queries, locks, replication lag
5. Is it the client? → browser dev tools, client logs
```

#### Control Plane vs Data Plane
| Symptom | Control Plane | Data Plane |
|---------|---------------|------------|
| **All traffic down** | Routing protocol down, RIB empty | ASIC failure, link down, ACL drop |
| **Partial outage** | Route flap, prefix withdrawn | ECMP hash, MTU, PMTUD, asymmetric |
| **High latency** | BGP churn, SPF storm | Bufferbloat, congestion, queueing |
| **Packet loss** | Route withdraw, dampening | Buffer drops, CRC, policing, shaping |

### 13.8 Packet Capture & Analysis

#### Capture Points
| Location | Pros | Cons |
|----------|------|------|
| **Host (tcpdump/Wireshark)** | Full context (process, TLS keys) | Single vantage, perturb system |
| **SPAN / Mirror Port** | Non-intrusive, multi-port | Oversubscription, no TX on some |
| **TAP (Test Access Point)** | Passive, full line rate | Cost, physical access |
| **eBPF / XDP** | In-kernel, programmable | Kernel version, complexity |

#### Wireshark Analysis Workflow
```
1. Capture filter: "host 10.0.1.5 and port 443"
2. Display filter: "tcp.analysis.retransmission or tcp.analysis.lost_segment"
3. Conversation filter: Right-click → Conversation Filter → TCP
4. Follow TCP Stream: Reconstruct application data
5. IO Graphs: Throughput, RTT, window over time
6. Expert Info: Errors, warnings, notes (Ctrl+Alt+E)
7. Export: File → Export Packet Dissections → JSON/CSV
```

#### Zeek (Bro) for Network Forensics
```bash
# Live analysis
zeek -i eth0 local

# PCAP analysis
zeek -r capture.pcap local

# Key logs:
# conn.log       - All connections (5-tuple, duration, bytes, state)
# http.log       - HTTP requests/responses
# dns.log        - DNS queries/answers
# ssl.log        - TLS handshakes (versions, ciphers, certs)
# x509.log       - Certificate details
# files.log      - Extracted files (hashes, mime)
# notice.log     - Anomalies (scanners, brute force, malware)
```

### 13.9 Incident Response & Runbooks

#### Runbook Structure
```markdown
# Runbook: BGP Peer Flapping

## Symptoms
- BGP peer state toggles Established ↔ Idle/Active
- Alert: bgp_peer_state{state!="Established"} > 0 for 2m

## Diagnosis
1. `show bgp neighbors <IP>` — check uptime, notifications
2. `show logging | include BGP` — peer reset reasons
3. Check physical: `show interfaces <intf>` — CRC, errors, flaps
4. Check MTU: ping with DF bit, large packets
5. Check TTL security: `show run | include ttl-security`

## Remediation
- If physical: Replace optic/cable, check cleaning
- If MTU: Align MTU both sides, enable PMTUD
- If TTL: Configure `ttl-security hops 2` (directly connected)
- If hold timer: Increase hold-time (default 180s)

## Verification
- Peer stays Established > 30 min
- No route flaps in RIB
- Alert clears

## Escalation
- Tier 2: Vendor TAC if hardware suspected
- Tier 3: Architecture review if design issue
```

#### Postmortem Template (Blameless)
```
# Incident: <Title>
Date: <date>
Duration: <start> - <end>
Severity: SEV-1/2/3

## Summary
<2-3 sentences: what happened, impact, resolution>

## Timeline
<Timestamp> <Action/Observation> <Person>

## Root Cause
<5 Whys analysis>

## Contributing Factors
- Factor 1
- Factor 2

## Action Items
| Item | Owner | Due | Status |
|------|-------|-----|--------|
| Fix X | @team | Date | Open |

## Lessons Learned
- What went well
- What didn't
- What to improve
```

### 13.10 Common Misconceptions
| Misconception | Reality |
|---------------|---------|
| "SNMP is dead" | Still universal; streaming telemetry complements, not replaces |
| "Automation = no humans" | Automation eliminates toil; humans handle judgment, exceptions |
| "More metrics = better observability" | High cardinality kills TSDB; focus on actionable signals |
| "Packet capture solves everything" | PCAP is high-fidelity but high-volume; use flows for breadth |
| "Runbooks are for juniors" | Runbooks reduce cognitive load for everyone during incidents |
| "Drift detection = compliance" | Drift = operational risk; compliance = audit requirement |

---

## 📖 Key RFCs & Standards

| RFC/Standard | Title | Relevance |
|--------------|-------|-----------|
| [RFC 3411-3418](https://www.rfc-editor.org/rfc/rfc3411) | SNMPv3 | SNMP framework |
| [RFC 7950](https://www.rfc-editor.org/rfc/rfc7950) | YANG | Data modeling |
| [RFC 6241](https://www.rfc-editor.org/rfc/rfc6241) | NETCONF | Configuration protocol |
| [RFC 8342](https://www.rfc-editor.org/rfc/rfc8342) | Network Mgmt Datastore | NMDA architecture |
| [RFC 7011](https://www.rfc-editor.org/rfc/rfc7011) | IPFIX | Flow export standard |
| [gNMI Spec](https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md) | gNMI | Streaming telemetry |
| [OpenConfig YANG](https://github.com/openconfig/public) | OpenConfig | Vendor-neutral models |

---

## 🧪 Hands-On Exercises

### Exercise 1: Build a Monitoring Stack
```bash
# Docker Compose: Prometheus + Grafana + Loki + Tempo + Alertmanager
# Configure: snmp_exporter for a switch, blackbox_exporter for endpoints
# Create dashboard: Interface utilization, errors, BGP peer state
# Create alert: Interface errors > 0 for 5m, BGP peer down
```

### Exercise 2: Configuration Drift Detection
```python
# Python script:
# 1. Connect to device (Netmiko/Scrapli)
# 2. Get running config
# 3. Render intended from Jinja2 template + NetBox data
# 4. Diff (difflib, ignore dynamic lines)
# 5. Push drift to Prometheus Pushgateway
# 6. Alert on drift > threshold
```

### Exercise 3: Flow Analysis with Zeek
```bash
# Capture traffic on SPAN port for 1 hour
zeek -i eth0 local
# Analyze: conn.log top talkers, http.log suspicious UAs, dns.log tunneling
# Query with: zq (Zeek query language) or import to Elasticsearch/ClickHouse
```

### Exercise 4: Incident Response Drill
```
Scenario: "Intermittent 502 errors from API gateway"
1. Reproduce: curl loop showing failures
2. Diagnose: Check LB health checks, backend logs, network path
3. Find root cause: Backend OOM killer triggered by memory leak
4. Mitigate: Restart backend, increase memory limit
5. Prevent: Add memory alert, fix leak in code
6. Write runbook + postmortem
```

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| *Network Programmability and Automation* (Kirk Byers et al.) | Book | Ansible, Nornir, Napalm, NETCONF |
| *Site Reliability Engineering* (Google) | Book | SLOs, error budgets, incident response |
| *BPF Performance Tools* (Brendan Gregg) | Book | eBPF observability |
| *Seeking SRE* (David Blank-Edelman) | Book | SRE practices |

---

## ✅ Module Completion Checklist

- [ ] Can deploy Prometheus/Grafana/Loki/Tempo stack with network exporters
- [ ] Can configure gNMI streaming telemetry on a router/switch
- [ ] Can analyze NetFlow/IPFIX/sFlow for traffic engineering
- [ ] Can write Ansible/Nornir playbooks for config management
- [ ] Can implement GitOps pipeline with Batfish validation
- [ ] Can apply USE/RED methods to troubleshoot performance
- [ ] Can use Wireshark/Zeek/eBPF for packet-level analysis
- [ ] Can write runbooks and conduct blameless postmortems
- [ ] Completed all four hands-on exercises

---

## 🔗 Navigation

| Previous | Next |
|----------|------|
| [Module 12: Network Performance](../12-network-performance/README.md) | [Module 14: Virtualization & Cloud Networking](../14-virtualization-and-cloud-networking/README.md) |

---

## 🔗 Cross-References

| Topic | Related Modules | Connection |
|-------|----------------|------------|
| Observability Pillars (Metrics, Logs, Traces) | [Module 07](../07-transport-layer/README.md#0737-multiplexing-and-demultiplexing), [Module 11](../11-network-devices-and-infrastructure/README.md#118-network-operating-systems), [Module 12](../12-network-performance/README.md#127-measurement-methodologies) | Transport multiplexing → NOS telemetry → Performance measurement |
| Monitoring Stack (Prometheus, Grafana, Loki, Tempo) | [Module 08](../08-application-layer/README.md#086-application-layer-observability), [Module 12](../12-network-performance/README.md#127-measurement-methodologies), [Module 14](../14-virtualization-and-cloud-networking/README.md#143-kubernetes-networking-cni) | App-layer observability → Performance tools → K8s monitoring |
| Streaming Telemetry (gNMI, NETCONF, YANG) | [Module 05](../05-network-layer/README.md#0534-ip-forwarding), [Module 06](../06-routing/README.md#063-router-architecture), [Module 11](../11-network-devices-and-infrastructure/README.md#118-network-operating-systems) | IP forwarding → Routing protocols → NOS gNMI support |
| Flow Analysis (NetFlow, IPFIX, sFlow) | [Module 06](../06-routing/README.md#0620-bgp), [Module 11](../11-network-devices-and-infrastructure/README.md#114-load-balancers), [Module 15](../15-modern-internet-architecture/README.md#155-internet-resilience--measurement) | BGP flow analysis → LB traffic → Internet measurement |
| Network Automation (Ansible, Nornir, Terraform, GitOps) | [Module 06](../06-routing/README.md#0625-route-redistribution), [Module 11](../11-network-devices-and-infrastructure/README.md#118-network-operating-systems), [Module 14](../14-virtualization-and-cloud-networking/README.md#144-cloud-provider-networking) | Route redistribution → NOS APIs → Cloud provider APIs |
| Configuration Compliance & Drift Detection | [Module 06](../06-routing/README.md#0625-route-redistribution), [Module 11](../11-network-devices-and-infrastructure/README.md#118-network-operating-systems), [Module 14](../14-virtualization-and-cloud-networking/README.md#144-cloud-provider-networking) | Routing config → Device config → Cloud config |
| Troubleshooting Frameworks (USE/RED, Binary Search, Control vs Data Plane) | [Module 04](../04-data-link-layer/README.md#0414-flow-control), [Module 07](../07-transport-layer/README.md#0715-flow-control), [Module 12](../12-network-performance/README.md#129-performance-troubleshooting-checklist) | Link flow control → TCP flow control → Performance troubleshooting |
| Packet Capture & Analysis (Wireshark, Zeek, eBPF) | [Module 04](../04-data-link-layer/README.md#0430-ethernet), [Module 07](../07-transport-layer/README.md#076-tcp-segment-structure), [Module 16](../16-advanced-networking/README.md#04-ebpfxdp-networking) | Ethernet frames → TCP segments → eBPF tracing |
| Incident Response & Runbooks (NIST 800-61, Blameless Postmortems) | [Module 09](../09-network-security/README.md#0913-incident-response), [Module 12](../12-network-performance/README.md#129-performance-troubleshooting-checklist), [Module 14](../14-virtualization-and-cloud-networking/README.md#143-kubernetes-networking-cni) | Security IR → Performance troubleshooting → K8s incident response |

---



> **"Observability is not a tool you buy — it's a culture you build. Automation is not a script you write — it's a platform you operate."**

*Next: We explore Virtualization & Cloud Networking — overlays, VXLAN, EVPN, Kubernetes CNI, and the network architectures powering modern clouds.*