[Home](../../README.md) > [Module 13](../README.md) > Troubleshooting Methodologies

---

# Troubleshooting Methodologies

Systematic approaches to network troubleshooting — from structured methodologies to practical workflows for rapid root cause isolation.

## Learning Objectives

By the end of this topic, you will be able to:

- [ ] Apply structured troubleshooting methodologies (OSI, divide-and-conquer, scientific method)
- [ ] Build troubleshooting runbooks for common scenarios
- [ ] Use systematic data collection and hypothesis testing
- [ ] Distinguish symptoms from root causes
- [ ] Implement escalation and communication protocols
- [ ] Document findings for knowledge base improvement

---

## Structured Troubleshooting Methodologies

### 1. OSI Model Bottom-Up

```mermaid
graph TB
    L1[Layer 1: Physical\nCables, Optics, Power] --> L2[Layer 2: Data Link\nMAC, VLAN, STP, LACP]
    L2 --> L3[Layer 3: Network\nIP, Routing, ARP]
    L3 --> L4[Layer 4: Transport\nTCP, UDP, Ports]
    L4 --> L5[Layer 5: Session\nRPC, API Sessions]
    L5 --> L6[Layer 6: Presentation\nTLS, Compression]
    L6 --> L7[Layer 7: Application\nHTTP, DNS, DHCP]
    
    style L1 fill:#ffcccc,stroke:#333
    style L2 fill:#ffe6cc,stroke:#333
    style L3 fill:#ffffcc,stroke:#333
    style L4 fill:#e6ffcc,stroke:#333
    style L5 fill:#ccffe6,stroke:#333
    style L6 fill:#cce6ff,stroke:#333
    style L7 fill:#e6ccff,stroke:#333
```

**When to use:** Unknown scope, physical issues suspected, systematic verification needed

**Process:**
1. Verify physical connectivity (link lights, optics, cabling)
2. Verify L2 (VLANs, STP, MAC tables, LACP)
3. Verify L3 (IP addressing, routing tables, reachability)
4. Verify L4 (port connectivity, firewalls, load balancers)
5. Verify L7 (application health, DNS, certificates)

---

### 2. Divide and Conquer (Binary Search)

```mermaid
flowchart TD
    Start[Problem Reported] --> Define[Define Problem\nClearly & Scope]
    Define --> Mid{Can you test\nmidpoint?}
    Mid -->|Yes| TestMid[Test Midpoint\nPing/Traceroute]
    Mid -->|No| TestEdge[Test Edge\nCloser to Source]
    TestMid --> Result{Midpoint\nWorks?}
    Result -->|Yes| Half2[Problem in\nSecond Half]
    Result -->|No| Half1[Problem in\nFirst Half]
    Half2 --> Recurse[Recurse on\nRelevant Half]
    Half1 --> Recurse
    TestEdge --> Recurse
    Recurse --> Isolate[Root Cause\nIsolated]
```

**When to use:** Connectivity issues, clear path between source/destination, binary state (works/doesn't work)

**Example:** User can't reach server → Test midpoint router → Works → Problem in second half → Test next hop...

---

### 3. Scientific Method (Hypothesis-Driven)

```mermaid
graph LR
    Observe[Observe\nSymptoms & Data] --> Hypothesize[Hypothesize\nPossible Causes]
    Hypothesize --> Prioritize[Prioritize\nby Probability & Impact]
    Prioritize --> Test[Test\nHypothesis]
    Test --> Result{Confirmed?}
    Result -->|Yes| Fix[Implement Fix\n& Verify]
    Result -->|No| Next[Next Hypothesis]
    Next --> Prioritize
    Fix --> Document[Document\nRoot Cause]
    Document --> Prevent[Prevent\nRecurrence]
```

**When to use:** Complex/intermittent issues, multiple possible causes, need evidence-based approach

**Hypothesis Template:**
```
Hypothesis: [Specific cause]
Evidence Needed: [What data would confirm/deny]
Test Method: [How to collect evidence]
Expected Result if True: [Observable outcome]
Expected Result if False: [Observable outcome]
Risk if Wrong: [Impact of incorrect assumption]
```

---

### 4. Top-Down (Application-Centric)

```mermaid
graph TB
    App[Application Symptoms\nErrors, Timeouts, Slowness] --> L7[L7: App Logs, Traces\nHTTP 5xx, Timeouts]
    L7 --> L4[L4: Transport\nTCP Retransmits, RST, Zero Window]
    L4 --> L3[L3: Network\nRouting, MTU, Fragmentation]
    L3 --> L2[L2: Data Link\nErrors, Drops, STP]
    L2 --> L1[L1: Physical\nOptics, Cables, Power]
```

**When to use:** Application team reports issues, symptoms visible at L7, need to correlate down

---

## Practical Troubleshooting Workflows

### Connectivity Troubleshooting Flow

```mermaid
flowchart TD
    A[User Reports\nConnectivity Issue] --> B{Can User Ping\nGateway?}
    B -->|No| C[Check Local Config\nIP, Mask, Gateway, VLAN]
    B -->|Yes| D{Can Gateway Ping\nDestination?}
    C --> E{Issue\nResolved?}
    E -->|No| F[Check L1/L2\nPort, Cable, VLAN, STP]
    E -->|Yes| Done[Document & Close]
    F --> G{Issue\nResolved?}
    G -->|No| H[Check L3\nRouting, ACL, NAT]
    G -->|Yes| Done
    D -->|No| I[Check Path\nTraceroute, Routing Tables]
    D -->|Yes| J{Application\nWorks?}
    I --> K{Issue\nResolved?}
    K -->|No| L[Check Firewall/NAT\nPolicy, State Table]
    K -->|Yes| Done
    L --> M{Issue\nResolved?}
    M -->|No| N[Engage Vendor/\nAdvanced Debug]
    M -->|Yes| Done
    J -->|No| O[Check L4/L7\nPorts, TLS, App Logs]
    J -->|Yes| Done
    O --> P{Issue\nResolved?}
    P -->|No| N
    P -->|Yes| Done
```

### Performance Troubleshooting Flow

```mermaid
flowchart TD
    A[Performance Complaint\nSlowness, Latency] --> B[Define Baseline\n& Current Metrics]
    B --> C{Is Latency\nElevated?}
    C -->|Yes| D[Measure Path RTT\nTWAMP, Ping, Trace]
    C -->|No| E{Is Throughput\nLow?}
    D --> F{RTT Normal\nat Each Hop?}
    F -->|No| G[Identify Hop\nwith High RTT]
    F -->|Yes| H[Check End Host\nTCP, App, CPU]
    G --> I[Check Link\nUtilization, Errors]
    I --> J{Link\nSaturated?}
    J -->|Yes| K[QoS, Capacity,\nTraffic Analysis]
    J -->|No| L[Check Device\nCPU, Memory, TCAM]
    E -->|Yes| M[Check Window\nSize, Retransmits]
    E -->|No| N[Check App\nLogic, DB, Locks]
    M --> O[Check Packet\nLoss, Reordering]
    O --> P{Loss\nDetected?}
    P -->|Yes| Q[Trace Loss\nLocation]
    P -->|No| R[Check Buffer\nBloat, Congestion]
```

---

## Data Collection Checklists

### Pre-Troubleshooting Data Collection

| Category | Commands/Data | Purpose |
|----------|---------------|---------|
| **Topology** | Network diagrams, CDP/LLDP neighbors, VLAN maps | Understand path |
| **Config** | Running config, relevant feature configs | Baseline |
| **Logs** | Syslog (last 24h), console logs, crash files | Recent events |
| **Counters** | Interface counters, error counters, drops | Health baseline |
| **Routing** | Routing tables, neighbor states, RIB/FIB | Path verification |
| **Neighbors** | ARP/NDP tables, MAC tables, BGP/OSPF neighbors | Adjacency state |
| **Resources** | CPU, memory, TCAM, buffer utilization | Capacity check |
| **Time** | NTP status, timezone, log timestamps | Correlation |

### Cisco IOS/XE Collection Script

```bash
#!/bin/bash
# collect_troubleshoot_data.sh
HOST=$1
OUTDIR="troubleshoot_${HOST}_$(date +%Y%m%d_%H%M%S)"
mkdir -p $OUTDIR

ssh $HOST << 'EOF' > $OUTDIR/output.txt
term len 0
show version
show running-config
show logging
show interfaces
show interfaces counters
show interfaces counters errors
show ip route
show ip arp
show ip cef
show cdp neighbors detail
show lldp neighbors detail
show spanning-tree
show etherchannel summary
show processes cpu sorted
show processes memory sorted
show platform tcam utilization
show buffers
show logging onboard slot all
show tech-support
EOF
```

---

## Runbook Templates

### Standard Runbook Format

```markdown
# Runbook: [Issue Name]

## Metadata
- **ID**: RB-NET-XXX
- **Severity**: Critical/High/Medium/Low
- **Owner**: Team/Role
- **Last Updated**: YYYY-MM-DD
- **Review Cycle**: Quarterly

## Symptoms
- [Observable symptom 1]
- [Observable symptom 2]
- [User impact description]

## Prerequisites
- [ ] Access to monitoring (Grafana, Prometheus)
- [ ] Network device access (SSH/Console)
- [ ] Packet capture capability
- [ ] Vendor documentation links

## Diagnostic Steps

### Step 1: Verify Scope
```bash
# Check monitoring for alerts
# Query: up{instance="device"} == 0
```
**Expected:** Single device or multiple?
**If multiple:** Escalate to [parent runbook]

### Step 2: Check Physical/L1
```bash
show interfaces status
show interfaces <int> transceiver detail
```
**Pass Criteria:** Link up, light levels in range
**Fail Action:** Replace optics/cable, escalate to DC ops

### Step 3: Check L2
```bash
show spanning-tree interface <int> detail
show mac address-table interface <int>
```
**Pass Criteria:** Forwarding state, MAC learned
**Fail Action:** Check STP, VLAN config

### Step 4: Check L3
```bash
show ip route <prefix>
show ip cef <prefix> detail
ping <dest> source <src-int>
traceroute <dest>
```
**Pass Criteria:** Route exists, ping succeeds
**Fail Action:** Check routing protocol, ACLs

## Escalation
| Level | Trigger | Contact | SLA |
|-------|---------|---------|-----|
| L1 | Initial triage | NOC | 15 min |
| L2 | Not resolved in 30 min | Network Engineering | 1 hour |
| L3 | Vendor bug suspected | Vendor TAC | 4 hours |
| L4 | Business impact | Management | Immediate |

## Resolution Verification
- [ ] Monitoring alerts cleared
- [ ] Synthetic tests passing
- [ ] User confirms resolution
- [ ] Post-change validation complete

## Post-Incident
- [ ] Root cause analysis completed
- [ ] Documentation updated
- [ ] Prevention measures implemented
- [ ] Knowledge base updated
```

---

## Common Troubleshooting Scenarios

### Scenario Matrix

| Symptom | Likely Layer | First Commands | Key Checks |
|---------|-------------|----------------|------------|
| **No connectivity** | L1-L3 | `ping`, `show int status`, `show ip route` | Link, IP, routing, ACL |
| **Intermittent connectivity** | L1-L2 | `show int counters errors`, `show logging` | CRC, flaps, STP, duplex |
| **Slow throughput** | L1-L4 | `show int counters`, `iperf`, `tcpretrans` | Utilization, errors, window, loss |
| **High latency** | L1-L3 | `traceroute`, `ping`, `twamp` | Queue depth, congestion, path |
| **App timeouts** | L4-L7 | `netstat`, `ss`, app logs, packet capture | Firewall, LB, TCP state, TLS |
| **BGP flapping** | L3 | `show bgp neighbors`, `show logging` | Hold timer, MTU, route-map |
| **STP loops** | L2 | `show spanning-tree`, `show mac address-table` | TC count, port roles, BPDU guard |

---

## Communication During Incidents

### Incident Communication Template

```
**INCIDENT #[NUMBER] - [SEVERITY] - [TITLE]**

**Status:** Investigating / Identified / Monitoring / Resolved
**Start Time:** YYYY-MM-DD HH:MM UTC
**Impact:** [User-facing impact description]
**Affected:** [Services, sites, users]

**Current State:**
- What we know: [Facts]
- What we're doing: [Actions in progress]
- Next update: [Time]

**Timeline:**
- HH:MM - Issue detected via [source]
- HH:MM - [Action taken]
- HH:MM - [Finding]

**Contacts:**
- Incident Commander: [Name]
- Technical Lead: [Name]
- Communications: [Name]
```

---

## Root Cause Analysis (RCA)

### 5 Whys Template

```markdown
# RCA: [Incident ID]

## Problem Statement
[Clear, concise description of what happened]

## Timeline
| Time (UTC) | Event |
|------------|-------|
| HH:MM | [Event] |

## 5 Whys Analysis
1. **Why did the outage occur?**
   - Answer: [Direct cause]
2. **Why did [cause 1] happen?**
   - Answer: [Deeper cause]
3. **Why did [cause 2] happen?**
   - Answer: [Systemic cause]
4. **Why did [cause 3] happen?**
   - Answer: [Process/design gap]
5. **Why did [cause 4] happen?**
   - Answer: [Root cause]

## Root Cause
[Final root cause statement]

## Contributing Factors
- [Factor 1]
- [Factor 2]

## Corrective Actions
| Action | Owner | Due Date | Status |
|--------|-------|----------|--------|
| [Action 1] | [Owner] | [Date] | [Status] |

## Preventive Actions
| Action | Owner | Due Date | Status |
|--------|-------|----------|--------|
| [Action 1] | [Owner] | [Date] | [Status] |
```

---

## Related Topics

| Topic | Module | Relationship |
|-------|--------|--------------|
| [ICMP Troubleshooting](../05-network-layer/03-icmp/README.md) | 05 | ICMP for reachability testing |
| [TCP Analysis](../07-transport-layer/03-tcp-analysis/README.md) | 07 | Transport-layer troubleshooting |
| [Performance Troubleshooting](../12-network-performance/04-troubleshooting/README.md) | 12 | Performance-specific methodologies |
| [Packet Analysis](../07-packet-analysis-wireshark/README.md) | 13 | Deep packet inspection techniques |
| [Common Failure Scenarios](../08-common-failure-scenarios/README.md) | 13 | Pattern recognition for known failures |

---

## Navigation

👈 **Previous:** [Monitoring & Observability](../05-monitoring-observability/README.md)

👉 **Next:** [Packet Analysis with Wireshark](../07-packet-analysis-wireshark/README.md)

📚 **Module Index:** [Module 13: Network Management & Troubleshooting](../README.md)