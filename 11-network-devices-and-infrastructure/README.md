# Module 11: Network Devices & Infrastructure — Switches, Routers, Firewalls & Cables

> **"The network is not the protocols — it's the boxes, cables, and silicon that run them."**

---

## 📖 Module Overview

This module covers the **physical and logical devices** that build networks: switches, routers, firewalls, load balancers, proxies, and the cabling/optics that connect them. We'll explore ASIC architectures, packet processing pipelines, management planes, and data center fabric design.

**Estimated Study Time:** 8–12 hours

---

## 🎯 Learning Objectives

| Objective | Description |
|-----------|-------------|
| **Understand switch architecture** | ASIC, TCAM, buffer, pipeline, latency, throughput |
| **Analyze router internals** | Control plane vs data plane, RIB/FIB, forwarding ASICs |
| **Design firewall policies** | Stateful inspection, ALG, NGFW, zero trust enforcement |
| **Configure load balancers** | L4 vs L7, algorithms, health checks, TLS termination |
| **Select optics & cabling** | Form factors, reach, power budget, structured cabling |

---

## 📋 Prerequisites

| Requirement | Status |
|-------------|--------|
| **Module 03: Physical Layer** | ✅ Required (optics, encoding) |
| **Module 04: Data Link Layer** | ✅ Required (switching, VLANs) |
| **Module 05: Network Layer** | ✅ Required (routing, IP) |
| **Module 06: Routing** | ✅ Helpful (BGP, OSPF on devices) |

> **Previous Module:** [Module 10: Wireless & Mobile Networks](../10-wireless-and-mobile-networks/README.md)  
> **Next Module:** [Module 12: Network Performance](../12-network-performance/README.md)

---

## 📚 Detailed Table of Contents

### 11.1 Switch Architecture

#### Switching ASIC Pipeline
```
Ingress Port → Parser → Lookup (L2/L3/ACL) → Modify → Queue/Scheduler → Egress Port
                    │                          │
                    └── TCAM / SRAM Tables     └── Rewrite (VLAN, TTL, MAC)
```
- **Parser**: Extract headers (Ethernet, VLAN, MPLS, IP, TCP/UDP)
- **Lookup**: Exact match (MAC, IP), Longest Prefix Match (LPM), ACL (ternary)
- **Modify**: TTL decrement, VLAN push/pop, MAC rewrite, tunnel encap/decap
- **Queue/Scheduler**: VOQ (Virtual Output Queue), WRR/DRR, PFC, ECN marking

#### Key ASIC Specs (Examples)
| Vendor | ASIC | Throughput | Latency | Tables | Features |
|--------|------|------------|---------|--------|----------|
| **Broadcom** | Tomahawk 5 | 51.2 Tbps | < 500 ns | 256K LPM, 1M ACL | VXLAN, SRv6, INT, PAC |
| **Broadcom** | Trident 4 | 12.8 Tbps | < 400 ns | 1M LPM, 2M ACL | Flexible parsing |
| **Intel** | Tofino 2 | 12.8 Tbps | < 1 μs | Programmable (P4) | In-band telemetry |
| **Marvell** | Teralynx 10 | 51.2 Tbps | < 400 ns | 2M LPM | Cloud-optimized |
| **Cisco** | Silicon One | 25.6/51.2 Tbps | < 500 ns | Unified | Routing + Switching |

#### Buffer Architecture
| Type | Description | Pros | Cons |
|------|-------------|------|------|
| **Shared Buffer** | Common pool for all ports | Efficient for bursty traffic | Head-of-line blocking |
| **VOQ** (Virtual Output Queue) | Per-egress queues at ingress | No HOL blocking, fair | More memory |
| **Cell-based** | Fixed-size cells (e.g., 80-256 bytes) | Predictable latency | Overhead for small packets |

**Buffer Sizing**: 
- **Rule of thumb**: BDP = Bandwidth × RTT
- **Data center**: 10-100 ms × line rate (e.g., 100G × 10ms = 125 MB per port)
- **Shallow buffers** (few MB) + PFC/ECN for lossless (RoCEv2, NVMe-oF)

#### Switch Features
| Feature | Standard | Purpose |
|---------|----------|---------|
| **MLAG / vPC / VLT** | Vendor | Multi-chassis LAG (active-active) |
| **EVPN/VXLAN** | RFC 7432/7348 | L2/L3 overlay, multi-tenancy |
| **Telemetry** | INT (In-band Network Telemetry) | Per-packet path/latency data |
| **PFC** (Priority Flow Control) | 802.1Qbb | Pause per priority (lossless) |
| **ECN** (Explicit Congestion Notification) | RFC 3168 | Congestion marking |
| **RoCEv2** | RFC 5040 | RDMA over Converged Ethernet |

### 11.2 Router Architecture

#### Control Plane vs Data Plane
```
Control Plane (CPU, x86/ARM)          Data Plane (ASIC / NPU / FPGA)
┌─────────────────────────┐           ┌─────────────────────────┐
│ Routing Protocols       │  ──RIB──► │ FIB (Forwarding Info)   │
│  OSPF, IS-IS, BGP       │           │  LPM, Adjacency         │
│ RIB (Routing Table)     │           │ ACL, QoS, NAT, Encap    │
│ ARP/NDP                 │           │ Tunnel (GRE, VXLAN, MPLS)│
│ Management (SSH, gNMI)  │           │ Counters, Sampling      │
└─────────────────────────┘           └─────────────────────────┘
```

#### Router Types
| Type | Use Case | Example |
|------|----------|---------|
| **Edge Router** | PE, Internet gateway | Cisco ASR 9000, Juniper MX, Nokia 7750 |
| **Core Router** | High-capacity transit | Cisco NCS 5500, Juniper PTX, Huawei NE9000 |
| **Data Center Router** | Spine/Leaf, VXLAN/EVPN | Arista 7800, Cisco Nexus 9000, SONiC |
| **Branch Router** | SD-WAN, LTE backup | Cisco ISR, FortiGate, Meraki MX |
| **Virtual Router** | Cloud, NFV | FRR, VPP, Cisco CSR, Juniper vMX |

#### Forwarding ASIC vs Network Processor
| Aspect | Fixed-Function ASIC | Network Processor (NPU) | Programmable (P4/Tofino) |
|--------|---------------------|------------------------|-------------------------|
| **Performance** | Highest (Tbps) | High (100s Gbps) | High (Tbps) |
| **Flexibility** | Fixed features | Microcode programmable | Fully programmable |
| **Latency** | Lowest (~100ns) | Low (~μs) | Low (~100ns) |
| **Power** | Lowest | Higher | Moderate |
| **Time to Market** | 2-3 years | 1-2 years | Fast (software) |

### 11.3 Firewalls & Security Appliances

#### Firewall Generations
| Generation | Technology | Inspection |
|------------|------------|------------|
| **1st** | Packet Filter (Stateless) | L3/L4 headers only |
| **2nd** | Stateful Inspection | Connection state (5-tuple) |
| **3rd** | Application Layer (ALG) | L7 protocol awareness (FTP, SIP) |
| **4th** | NGFW (Next-Gen) | App-ID, User-ID, IPS, SSL decrypt, Sandboxing |
| **5th** | Cloud-Native / Zero Trust | Distributed, identity-based, API-driven |

#### NGFW Capabilities
| Feature | Description |
|---------|-------------|
| **App-ID** | Identify apps regardless of port (Facebook, SSH, BitTorrent) |
| **User-ID** | Map IP → User (AD, LDAP, SAML, RADIUS) |
| **Content-ID** | IPS, Anti-virus, File blocking, Data filtering |
| **SSL Decryption** | Forward proxy (outbound) / Reverse proxy (inbound) |
| **WildFire / Sandbox** | Dynamic analysis of unknown files |
| **DNS Security** | Block malicious domains (C2, phishing) |
| **IoT Security** | Device profiling, behavioral anomaly |

#### Firewall Deployment Modes
| Mode | Description |
|------|-------------|
| **Routed (Layer 3)** | Firewall is a hop (NAT, routing) |
| **Transparent (Layer 2)** | Bump in the wire (no IP change) |
| **Virtual Wire** | Pair of interfaces, no switching |
| **Tap / Span** | Passive monitoring only |

#### Distributed Firewall / Micro-segmentation
```
Host Agent (vFilter, eBPF) ←→ Central Manager
     │
     └── Enforces policy at vNIC / host level
         East-West traffic, zero trust
```
- **Examples**: VMware NSX, Cisco ACI, Illumio, Guardicore, Calico (eBPF)

### 11.4 Load Balancers (ADC — Application Delivery Controller)

#### L4 vs L7 Load Balancing
| Aspect | L4 (Transport) | L7 (Application) |
|--------|----------------|------------------|
| **Visibility** | IP, Port, Protocol | Full HTTP, gRPC, TLS |
| **Decisions** | 5-tuple hash, least conn | URL, Header, Cookie, Payload |
| **Termination** | Pass-through (NAT) | TLS termination, HTTP routing |
| **Latency** | Lower | Higher (but smarter) |
| **Features** | DSR, SYN proxy | WAF, caching, compression, A/B test |

#### Load Balancing Algorithms
| Algorithm | Description | Use Case |
|-----------|-------------|----------|
| **Round Robin** | Sequential | Homogeneous backends |
| **Weighted RR** | Weight per server | Heterogeneous capacity |
| **Least Connections** | Fewest active | Variable request cost |
| **Least Response Time** | Latency + connections | Latency-sensitive |
| **IP Hash / Consistent Hash** | Sticky by client IP | Session affinity (no cookie) |
| **Cookie Affinity** | Insert/read cookie | Application session |
| **Maglev** (Google) | Consistent hashing + connection tracking | High-scale, minimal disruption |

#### Health Checks
| Type | Method | Frequency |
|------|--------|-----------|
| **L3** | ICMP Ping | Low overhead |
| **L4** | TCP SYN / Connect | Standard |
| **L7** | HTTP GET /api/health | Application-aware |
| **Custom** | Script, gRPC health check | Deep validation |

**Passive Health Checks**: Monitor live traffic for errors (5xx, RST, timeout) — faster detection

#### TLS Termination
```
Client → LB (TLS Terminate) → Backend (HTTP)
              │
              ├── Cert management (ACM, Let's Encrypt, cert-manager)
              ├── Cipher selection (TLS 1.2/1.3, no weak ciphers)
              ├── OCSP Stapling, Certificate Transparency
              └── mTLS for backend (spiffe, cert-manager)
```

### 11.5 Proxies & API Gateways

| Type | Purpose | Examples |
|------|---------|----------|
| **Forward Proxy** | Client → Internet (filter, cache, auth) | Squid, Zscaler, Cloudflare Gateway |
| **Reverse Proxy** | Internet → Server (LB, TLS, cache, WAF) | Nginx, HAProxy, Envoy, Traefik |
| **Sidecar Proxy** | Per-pod (service mesh) | Envoy (Istio, Linkerd), MOSN |
| **API Gateway** | North-South API management | Kong, Apigee, AWS API Gateway, Traefik |
| **Egress Gateway** | Control outbound traffic | Calico, Cilium, Istio EgressGateway |

#### Service Mesh Data Plane (Envoy)
```
Listener → Filter Chain → Network Filters (TCP Proxy, TLS Inspector)
                     → HTTP Filters (Router, Auth, Rate Limit, Retry, Timeout)
                     → Cluster (Upstream) → Load Balancer → Endpoints
```

### 11.6 Optics & Transceivers

#### Form Factor Evolution
| Form Factor | Max Speed | Power | Size | Reach Options |
|-------------|-----------|-------|------|---------------|
| **SFP** | 1G/2.5G/5G | ~1W | Small | SR/LR/ER/ZR |
| **SFP+** | 10G/16G/25G | ~1.5W | Small | SR/LR/ER |
| **SFP28** | 25G | ~1.5W | Small | SR/LR |
| **QSFP+** | 40G | ~3.5W | Quad | SR4/LR4 |
| **QSFP28** | 100G | ~4.5W | Quad | SR4/LR4/ER4/DR4/FR4 |
| **QSFP56** | 200G | ~6W | Quad | SR4/FR4/LR4 |
| **QSFP-DD** | 400G | ~12W | Double Quad | SR8/DR4/FR4/LR4 |
| **OSFP** | 400G/800G | ~15W | Octal | SR8/DR8/FR8/LR8 |
| **SFP-DD** | 100G/200G | ~5W | Double SFP | DR/FR/LR |

#### Reach & Power Budget
| Suffix | Reach | Fiber | Typical Power Budget | Use Case |
|--------|-------|-------|---------------------|----------|
| **SR** | 100m (OM4) | MMF | ~2-3 dB | Data center rack |
| **DR** | 500m | SMF | ~4-5 dB | Data center row |
| **FR** | 2km | SMF | ~7-8 dB | Campus |
| **LR** | 10km | SMF | ~10-12 dB | Metro |
| **ER** | 40km | SMF | ~15-18 dB | Metro/Long haul |
| **ZR** | 80-120km | SMF | ~24-26 dB | Coherent (DCI) |
| **ZR+** | 500km+ | SMF | ~28-30 dB | Coherent (DCI+) |

#### Coherent Optics (400ZR / OpenZR+)
- **Modulation**: DP-16QAM / DP-64QAM / Probabilistic Constellation Shaping
- **DSP**: Chromatic dispersion comp, PMD comp, nonlinear comp, FEC (oFEC/SD-FEC)
- **Form**: QSFP-DD, OSFP, CFP2-DCO
- **Standards**: OIF-400ZR, OpenZR+, OpenROADM

### 11.7 Structured Cabling

| Standard | Scope | Key Specs |
|----------|-------|-----------|
| **TIA-568** | Commercial building | Cat5e/6/6A/8, fiber, topology |
| **ISO/IEC 11801** | International | Classes D/E/EA/F/FA (equivalent) |
| **TIA-942** | Data centers | Redundancy, pathways, spaces |

#### Data Center Cabling Topology
```
Meet-Me-Room (MMR) / Entrance Facility
       │
       ├── MDA (Main Distribution Area) — Core switches
       │       │
       │       ├── HDA (Horizontal Distribution Area) — Aggregation
       │       │       │
       │       │       └── EDA (Equipment Distribution Area) — ToR switches
       │       │
       │       └── ZDA (Zone Distribution Area) — Optional consolidation
```

#### Fiber Polarity (MPO/MTP)
| Method | Description | Use Case |
|--------|-------------|----------|
| **Method A** (Straight) | Key-up to Key-down, fiber 1→1 | Simple patching |
| **Method B** (Reversed) | Key-up to Key-up, fiber 1→12 | SR4/SR8 (TX↔RX flip) |
| **Method C** (Pair-flipped) | Key-up to Key-down, pairs flipped | Legacy, some vendor |

### 11.8 Network Operating Systems (NOS)

| NOS | Base | Model | Programmability | Ecosystem |
|-----|------|-------|-----------------|-----------|
| **Cisco IOS-XE/IOS-XR** | Proprietary | Monolithic/Modular | NETCONF/YANG, gNMI, EEM | Large |
| **Juniper JunOS** | FreeBSD | Modular | NETCONF/YANG, JSNAPy, SLAX | Large |
| **Arista EOS** | Linux (Fedora) | Modular, stateful | Python, eAPI, CloudVision | Growing |
| **SONiC** (Software for Open Networking in the Cloud) | Linux | Containerized, SAI | gNMI, REST, P4 | Hyperscale |
| **Cumulus Linux** (NVIDIA) | Linux (Debian) | Traditional Linux | ifupdown2, NCLU, NVUE | Data center |
| **FRR** (Free Range Routing) | Linux | Routing suite | vtysh, JSON, gRPC | Software routers |
| **VPP** (Vector Packet Processing) | Userspace/DPDK | High-perf | Go/Python/C APIs | NFV, Cloud |

### 11.9 Data Center Fabric Design

#### Spine-Leaf (Clos) — Standard
```
Spines (L3) ←→ Leafs (L3) ←→ Servers
   ECMP           ECMP
```
- **Non-blocking**: All leaf→leaf paths equal cost (2 hops)
- **Scale**: Add spines for bandwidth, leaves for ports

#### L3 Fabric with VXLAN/EVPN Overlay
```
Underlay: IP Fabric (IS-IS/OSPF/BGP) — Loopback reachability
Overlay: VXLAN (VNI) + BGP EVPN — L2/L3 services, multi-tenancy
```

#### Disaggregated / Open Networking
```
Hardware (White box: Edgecore, Delta, Accton, UfiSpace)
    │
    ├── SAI (Switch Abstraction Interface)
    │
    ├── SONiC / Cumulus / Enterprise SONiC (Dell, HPE, etc.)
    │
    └── P4 Programmable (Tofino) — Custom pipelines
```

### 11.10 Common Misconceptions
| Misconception | Reality |
|---------------|---------|
| "Switches are just fast bridges" | Modern switches = programmable pipelines, deep buffers, telemetry |
| "Routers are slow, switches are fast" | Routers = L3 forwarding in ASIC at line rate (same silicon often) |
| "Firewall throughput = datasheet number" | Datasheet = ideal (large packets, no inspection); real = 10-30% with SSL decrypt |
| "Load balancer = round robin" | Modern LB = L7 routing, WAF, observability, canary, chaos |
| "White box = unsupported" | SONiC has 24/7 support from Microsoft, Dell, HPE, NVIDIA |
| "400G optics are plug-and-play" | Coherent optics need host DSP, FEC config, thermal management |

---

## 📖 Key Standards & Specifications

| Standard | Title | Relevance |
|----------|-------|-----------|
| [IEEE 802.1Q](https://standards.ieee.org/ieee/802.1Q/) | VLAN, QinQ, PFC, ETS | Switch features |
| [IEEE 802.3](https://standards.ieee.org/ieee/802.3/) | Ethernet PHY/MAC | Optics, speeds |
| [OIF-400ZR](https://www.oiforum.com/) | 400G Coherent | Coherent pluggables |
| [SAI](https://github.com/opencomputeproject/SAI) | Switch Abstraction Interface | NOS portability |
| [SONiC](https://github.com/sonic-net/SONiC) | Open NOS | Disaggregated networking |
| [P4](https://p4.org/) | Programming Protocol-independent Packet Processors | Programmable data plane |

---

## 🧪 Hands-On Exercises

### Exercise 1: Switch Pipeline Analysis
```bash
# On SONiC switch:
show platform fwm info
show platform tcam utilization
show interfaces counters errors
# Identify: TCAM regions (L2, L3, ACL, QoS), utilization, errors
```

### Exercise 2: Firewall Policy Design
```
Scenario: 3-tier app (Web → App → DB)
Requirements:
- Web: Internet → 80/443
- App: Web → 8080 (only from Web tier)
- DB: App → 3306 (only from App tier)
- Mgmt: Jump host → 22/443 (all tiers)
Design: Zone-based policy, tag-based rules, logging
```

### Exercise 3: Load Balancer Configuration
```yaml
# HAProxy example
frontend https_in
  bind *:443 ssl crt /etc/haproxy/certs/ alpn h2,http/1.1
  mode http
  option httpchk GET /health
  default_backend app_servers

backend app_servers
  balance roundrobin
  option httpchk GET /health
  server s1 10.0.1.10:80 check inter 5s fall 2 rise 3
  server s2 10.0.1.11:80 check inter 5s fall 2 rise 3
  http-reuse always
```

### Exercise 4: Optics Power Budget Calculation
```
Given: 100G LR4 (10km), SMF OS2
Tx Power: -4.3 to +4.5 dBm (per lane)
Rx Sensitivity: -10.6 dBm (per lane)
Fiber Loss: 0.35 dB/km × 10km = 3.5 dB
Connector Loss: 2 × 0.5 dB = 1 dB
Margin: 3 dB
Budget = Tx - Rx - Fiber - Connector - Margin
       = (-4.3) - (-10.6) - 3.5 - 1 - 3 = -1.2 dB ⚠️ (tight)
Better: Use ER4 or check actual Tx power
```

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| *The Art of Network Architecture* (Russ White) | Book | Design principles |
| *Data Center Networking* (Dally & Towles) | Book | Clos, routing, congestion |
| *Network Programmability and Automation* (Kirk Byers et al.) | Book | NETCONF, gNMI, Ansible, Python |
| *High Performance Browser Networking* (Grigorik) | Book | LB, proxy, TLS optimization |

---

## ✅ Module Completion Checklist

- [ ] Can diagram a switch packet processing pipeline
- [ ] Can explain VOQ, PFC, ECN, RoCEv2
- [ ] Can contrast control plane vs data plane in routers
- [ ] Can design NGFW policy with App-ID, User-ID, SSL decrypt
- [ ] Can configure L4/L7 load balancing with health checks
- [ ] Can calculate optics power budget for SR/DR/FR/LR/ER/ZR
- [ ] Can explain MPO polarity methods A/B/C
- [ ] Can describe spine-leaf with VXLAN/EVPN overlay
- [ ] Completed all four hands-on exercises

---

## 🔗 Navigation

| Previous | Next |
|----------|------|
| [Module 10: Wireless & Mobile Networks](../10-wireless-and-mobile-networks/README.md) | [Module 12: Network Performance](../12-network-performance/README.md) |

---

## 🔗 Cross-References

| Topic | Related Modules | Connection |
|-------|----------------|------------|
| Switch Architecture (ASIC, TCAM, Buffer, Pipeline) | [Module 04](../04-data-link-layer/README.md#0433-mac-learning), [Module 05](../05-network-layer/README.md#0534-ip-forwarding), [Module 14](../14-virtualization-and-cloud-networking/README.md#142-vxlan-data-plane--control-plane) | MAC learning → IP forwarding → VXLAN/EVPN overlay |
| Router Architecture (Control Plane vs Data Plane) | [Module 05](../05-network-layer/README.md#0534-ip-forwarding), [Module 06](../06-routing/README.md#063-router-architecture), [Module 15](../15-modern-internet-architecture/README.md#153-bgp-in-the-global-internet) | IP forwarding → Routing protocols → Internet BGP |
| Firewall Generations & NGFW | [Module 09](../09-network-security/README.md#094-firewall-technologies), [Module 13](../13-network-management-and-troubleshooting/README.md#138-packet-capture--analysis) | Security principles → Traffic analysis |
| Load Balancers (L4/L7, Algorithms, Health Checks) | [Module 07](../07-transport-layer/README.md#0731-udp-datagram-structure), [Module 08](../08-application-layer/README.md#082-http-evolution), [Module 12](../12-network-performance/README.md#125-application-layer-performance) | Transport protocols → HTTP performance → App-layer optimization |
| Optics & Transceivers (SR/DR/FR/LR/ER/ZR) | [Module 03](../03-physical-layer/README.md#0341-fiber-optic-cable), [Module 16](../16-advanced-networking/README.md#03-p4-data-plane-programming) | Fiber PHY → Programmable data plane |
| Structured Cabling (TIA-568, ISO/IEC 11801) | [Module 03](../03-physical-layer/README.md#0338-transmission-media), [Module 11](../11-network-devices-and-infrastructure/README.md#119-data-center-fabric-design) | Media standards → Data center topology |
| Network Operating Systems (IOS-XE, JunOS, EOS, SONiC) | [Module 06](../06-routing/README.md#0617-ospf), [Module 13](../13-network-management-and-troubleshooting/README.md#134-configuration-management--iac), [Module 14](../14-virtualization-and-cloud-networking/README.md#147-emerging-standards) | Routing protocols → Automation → Gateway API |
| Data Center Fabric (Spine-Leaf, VXLAN/EVPN) | [Module 04](../04-data-link-layer/README.md#0435-vlan-fundamentals), [Module 14](../14-virtualization-and-cloud-networking/README.md#142-vxlan-data-plane--control-plane), [Module 15](../15-modern-internet-architecture/README.md#154-internet-exchange-points-ixps) | VLANs → Overlay networking → IXP interconnection |

---



> **"Protocols are the score; devices are the orchestra. The music only happens when the silicon, optics, and software play together."**

*Next: We explore Network Performance — latency, throughput, congestion, queueing theory, and the tools to measure and optimize them.*