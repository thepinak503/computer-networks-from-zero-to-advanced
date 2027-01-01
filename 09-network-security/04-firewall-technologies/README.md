# 04. Firewall Technologies

> **Navigation:** [Home](../../../README.md) > [Module 09](../README.md) > **Firewall Technologies**

---

## 🎯 Learning Objectives

- [ ] Classify firewall generations: packet filter → stateful → proxy → NGFW → cloud-native
- [ ] Explain stateful inspection, connection tracking, and the state table
- [ ] Design rule sets with default-deny, least privilege, and logging
- [ ] Compare hardware, virtual, cloud, and eBPF/XDP-based firewalls
- [ ] Implement firewall high availability and rule management lifecycle

---

## 🏷️ Firewall Generations & Evolution

| Generation | Era | Technology | Inspection Depth | Example |
|------------|-----|------------|------------------|---------|
| **1st** | Late 1980s | **Stateless Packet Filter** | L3/L4 headers only | Cisco ACL, `iptables` (stateless) |
| **2nd** | Early 1990s | **Stateful Inspection** | L3/L4 + connection state | Checkpoint FW-1, `iptables` conntrack, ASA |
| **3rd** | Late 1990s | **Application Proxy** | L7 (full protocol) | Gauntlet, FWTK, Microsoft ISA |
| **4th** | 2000s | **Unified Threat Management (UTM)** | L3–L7 + AV/IPS/URL | FortiGate, Sophos, WatchGuard |
| **5th** | 2010s | **Next-Gen Firewall (NGFW)** | L3–L7 + App-ID + SSL Inspect + Threat Intel | Palo Alto, FortiGate, Check Point R80 |
| **6th** | 2020s | **Cloud-Native / Distributed** | Micro-segmentation, eBPF/XDP, Kubernetes NetworkPolicy | Cilium, Calico, AWS Network Firewall, GCP Firewall |

---

## 🔍 Stateful Inspection — The Core Innovation

```mermaid
graph LR
    subgraph "State Table Entry"
        Proto[Protocol: TCP]
        SrcIP[Src IP: 10.1.1.5]
        SrcPort[Src Port: 54321]
        DstIP[Dst IP: 192.0.2.10]
        DstPort[Dst Port: 443]
        State[State: ESTABLISHED]
        Timeout[Timeout: 3600s]
        Dir[Direction: Outbound-initiated]
    end
    
    Pkt[Incoming Packet\nDst: 10.1.1.5:54321\nSrc: 192.0.2.10:443\nFlags: ACK] --> Lookup[State Table Lookup]
    Lookup --> Match{Match Found?}
    Match -->|Yes| Allow[Allow - Update Timer]
    Match -->|No| Policy[Check Policy Rules]
    Policy -->|Allow| NewEntry[Create State Entry]
    Policy -->|Deny| Drop[Drop + Log]
```

### TCP State Machine (Simplified)

| State | Description | Typical Timeout |
|-------|-------------|-----------------|
| **NONE** | No connection | — |
| **SYN_SENT** | SYN sent, awaiting SYN-ACK | 30s |
| **SYN_RECV** | SYN-ACK sent, awaiting ACK | 30s |
| **ESTABLISHED** | 3-way handshake complete | 3600s (1 hour) |
| **FIN_WAIT** | FIN sent, awaiting ACK | 60s |
| **CLOSE_WAIT** | FIN received, awaiting local FIN | 60s |
| **LAST_ACK** | FIN sent, awaiting final ACK | 30s |
| **TIME_WAIT** | Connection closed, waiting 2*MSL | 120s |
| **CLOSED** | Fully closed | — |

> **UDP/ICMP "State"**: Pseudo-state based on (src/dst IP/port) tuples with short timeouts (30-60s). No true handshake.

---

## 📝 Rule Design Principles

### Default-Deny Policy

```mermaid
graph TD
    Pkt[Packet Arrives]
    Pkt --> Rule1{Rule 1: Allow<br/>Mgmt SSH from 10.0.0.0/8}
    Rule1 -->|Match| Allow1[Allow + Log]
    Rule1 -->|No Match| Rule2{Rule 2: Allow<br/>Web to DMZ 192.0.2.0/24}
    Rule2 -->|Match| Allow2[Allow + Log]
    Rule2 -->|No Match| Rule3{Rule 3: Allow<br/>DNS from Internal to DNS Servers}
    Rule3 -->|Match| Allow3[Allow + Log]
    Rule3 -->|No Match| Default[Default Rule:<br/>DENY ALL + LOG]
    Default --> Drop[Drop + Alert]
    
    style Default fill:#ffcdd2
    style Drop fill:#ffcdd2
```

### Rule Ordering Matters

| Order | Rule | Action | Why |
|-------|------|--------|-----|
| 1 | Allow management from trusted subnet | Allow | Specific, high-priority |
| 2 | Allow established/related | Allow | Performance (most traffic) |
| 3 | Allow web to DMZ | Allow | Business need |
| 4 | Block known bad (threat intel) | Deny | Early drop |
| 5 | Allow internal → Internet (proxy) | Allow | Controlled egress |
| 6 | **Default Deny All** | Deny | Catch-all |

> **Golden Rule**: Specific allows before broad allows. Deny rules for threat intel early. Default deny last.

---

## 🛡️ NGFW Capabilities (App-ID, SSL Inspection, Threat Prevention)

| Capability | Description | Implementation |
|------------|-------------|----------------|
| **App-ID** | Identify apps regardless of port (e.g., Facebook on 443, SSH on 80) | Signature + behavioral analysis, SaaS app database |
| **SSL/TLS Inspection** | Decrypt, inspect, re-encrypt HTTPS | Forward proxy (outbound), Reverse proxy (inbound), requires CA trust |
| **IPS/IDS** | Signature + anomaly-based intrusion prevention | Integrated engine, shared threat intel |
| **URL Filtering** | Category-based web filtering | Cloud lookups, local cache |
| **File Blocking/Sandboxing** | Detect malicious files (PE, PDF, APK) | Static analysis + cloud sandbox (WildFire, FortiSandbox) |
| **DNS Security** | Block malicious domains, DGA detection | RPZ, sinkholing |
| **Credential Phishing Prevention** | Detect form submission to unknown sites | Heuristics + URL reputation |
| **IoT/OT Protocol Awareness** | Modbus, DNP3, S7, BACnet, OPC-UA | Specialized parsers |

### SSL Inspection Architecture

```mermaid
graph LR
    Client[Client] -->|TLS 1.3| FW[Firewall\nForward Proxy]
    FW -->|TLS 1.3| Server[Internet Server]
    
    subgraph "Firewall Internals"
        FW --> Decrypt[Decrypt with\nServer Cert Validation]
        Decrypt --> Inspect[App-ID, IPS, AV,\nURL Filter, DLP]
        Inspect --> Reencrypt[Re-encrypt with\nFirewall CA Cert]
    end
    
    Client -.->|Trusts| FW_CA[Firewall Root CA\nDeployed via GPO/MDM]
    
    style FW fill:#fff3e0
    style FW_CA fill:#e3f2fd
```

> **Legal/Privacy**: SSL inspection may violate regulations (GDPR, HIPAA, wiretap laws). Exempt financial, health, personal categories. Log decryption decisions.

---

## ☁️ Cloud-Native & Distributed Firewalls

| Platform | Type | Integration | Use Case |
|----------|------|-------------|----------|
| **AWS Network Firewall** | Managed stateful | VPC, Transit Gateway, Firewall Manager | Centralized egress/inspection |
| **AWS Security Groups** | Stateless (instance-level) | EC2, RDS, Lambda ENI | Micro-segmentation, allow-lists |
| **AWS NACLs** | Stateless (subnet-level) | Subnet | Broad subnet filtering |
| **GCP Cloud Firewall** | Global, stateful | VPC, Network Tags, Service Accounts | Identity-aware, hierarchical |
| **Azure Firewall** | Managed NGFW | VNet, Firewall Manager, Policy | Hub-spoke, threat intel |
| **Azure NSG** | Stateless (subnet/NIC) | Subnet, NIC | Basic filtering |
| **Cilium (eBPF/XDP)** | Kernel-level, L3-L7 | Kubernetes (CNI) | Pod-to-pod, NetworkPolicy, L7 visibility |
| **Calico (eBPF/iptables)** | Kernel-level | Kubernetes, OpenStack, bare metal | NetworkPolicy, BGP peering |
| **Istio/Envoy** | L7 proxy (sidecar) | Kubernetes Service Mesh | mTLS, authZ, rate limiting |

### eBPF/XDP Firewall Advantages

| Feature | Benefit |
|---------|---------|
| **Kernel-native** | No context switch, line-rate performance |
| **Programmable** | Custom logic (Rust/C via libbpf, bpftrace) |
| **Safe** | Verifier prevents crashes, bounded loops |
| **Observable** | BPF maps, perf events, tracepoints |
| **Dynamic** | Load/unload without restart, per-pod policy |

```mermaid
graph TB
    subgraph "Kernel Space (eBPF/XDP)"
        XDP[XDP Program\nEarliest hook\nDrop/Redirect/Modify]
        TC[TC Classifier\nIngress/Egress\nFull socket access]
        Sock[Socket Ops\nTCP ESTABLISHED\nConnection tracking]
    end
    
    subgraph "User Space"
        Ctrl[Control Plane\nPolicy Config\nGo/Rust/Python]
        Maps[BPF Maps\nRules, State, Stats\nShared with kernel]
    end
    
    Ctrl --> Maps
    Maps --> XDP
    Maps --> TC
    Maps --> Sock
    
    Pkt[Packet] --> XDP
    XDP -->|Pass| TC
    TC -->|Pass| Sock
    Sock --> App[Application]
    
    style XDP fill:#e8f5e9
    style TC fill:#e8f5e9
    style Sock fill:#e8f5e9
```

---

## 🔄 High Availability & Rule Management

### HA Modes

| Mode | Description | Failover Time | State Sync |
|------|-------------|---------------|------------|
| **Active/Passive** | One active, one standby | < 1s (VRRP) / < 5s (config) | Full session sync |
| **Active/Active** | Both active, different contexts | Sub-second | Session sync per context |
| **Cluster (N+1)** | Multiple nodes, load sharing | Sub-second | Distributed state table |

### Rule Management Lifecycle

```mermaid
graph LR
    Request[Change Request] --> Design[Design Rules\nSource, Dest, Port, App, Action]
    Design --> Test[Test in Lab/Staging\nPacket Tracer, Simulation]
    Test --> Review[Peer Review\nSecurity + Ops]
    Review --> Approve[Approval\nChange Advisory Board]
    Approve --> Stage[Stage to Firewall\nPre-commit Validation]
    Stage --> Commit[Commit + Monitor\nRollback Plan Ready]
    Commit --> Audit[Audit Trail\nWho, What, When, Why]
    Audit --> Review2[Periodic Review\nUnused Rules, Shadowed Rules]
    Review2 --> Cleanup[Cleanup\nDisable/Delete Stale Rules]
```

### Common Rule Issues

| Issue | Detection | Remediation |
|-------|-----------|-------------|
| **Shadowed Rule** | Never hit (earlier rule matches) | Remove or reorder |
| **Redundant Rule** | Same action, subset of earlier rule | Remove |
| **Orphaned Rule** | No traffic matches (misconfigured) | Fix or remove |
| **Overly Broad** | `Any-Any-Allow` without justification | Narrow scope |
| **Missing Logging** | No visibility on allowed/denied | Enable log on all rules |
| **Stale Rule** | No hits in 90 days | Disable, review, delete |

---

## ✅ Self-Check Questions

1. **Recall**: What is the key difference between a stateless packet filter and a stateful firewall?
2. **Explain**: Why does a stateful firewall need a "state table"? What happens when it fills up?
3. **Apply**: Write a rule set (in order) for: allow SSH from mgmt subnet, allow HTTPS to web servers, block known C2 IPs, allow internal DNS, default deny.
4. **Compare**: AWS Security Group vs NACL vs Network Firewall — when to use each?
5. **Design**: You need to inspect HTTPS traffic for malware. Describe the SSL inspection deployment, certificate management, and privacy exemptions.
6. **Troubleshoot**: A TCP connection works initially but drops after 1 hour. What firewall setting might cause this?

---

## 🔗 Related Topics & Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Network Access Control](../03-network-access-control/README.md) | 09 | **Previous topic** — NAC enforces at port, firewall at perimeter |
| [IDS/IPS](../05-intrusion-detection-prevention/README.md) | 09 | Deep inspection complement to firewall |
| [Security Appliances](../../11-network-devices-and-infrastructure/04-firewalls-security-appliances/README.md) | 11 | Hardware/virtual appliance architectures |
| [Cloud Security Groups](../../14-virtualization-and-cloud-networking/07-cloud-networking/README.md) | 14 | Cloud-native firewall equivalents |
| [Zero Trust](../07-zero-trust-architecture/README.md) | 09 | Micro-segmentation replaces traditional perimeter |
| [Load Balancers](../../11-network-devices-and-infrastructure/03-load-balancers/README.md) | 11 | Often paired with firewall (WAF, DDoS) |
| [eBPF/XDP](../../16-advanced-networking/04-ebpf-xdp/README.md) | 16 | Kernel-level programmable filtering |

---

## 📖 Key References

| Reference | Link |
|-----------|------|
| RFC 4949 | [Internet Security Glossary](https://www.rfc-editor.org/rfc/rfc4949) |
| NIST SP 800-41 Rev. 1 | [Firewall Guidelines](https://csrc.nist.gov/publications/detail/sp/800-41/rev-1/final) |
| NIST SP 800-115 | [Technical Guide to Security Testing](https://csrc.nist.gov/publications/detail/sp/800-115/final) |
| Palo Alto Networks | [App-ID Technology](https://www.paloaltonetworks.com/technologies/app-id) |
| Cilium | [eBPF Datapath](https://docs.cilium.io/en/stable/architecture/datapath/) |
| AWS | [Network Firewall Developer Guide](https://docs.aws.amazon.com/network-firewall/latest/developerguide/) |

---

## 🧭 Navigation

| Previous | Next |
|----------|------|
| [03. Network Access Control](../03-network-access-control/README.md) | [05. Intrusion Detection/Prevention](../05-intrusion-detection-prevention/README.md) |