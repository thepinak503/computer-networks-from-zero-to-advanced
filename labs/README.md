# Hands-On Labs

> **Purpose**: Practical exercises to reinforce theoretical concepts through experimentation

---

## 🎯 Lab Philosophy

- **Concept-first**: Understand theory before touching tools
- **Progressive**: Simple → Complex, guided → open-ended
- **Tool-agnostic**: Principles apply regardless of vendor
- **Reproducible**: Exact steps, expected outputs, troubleshooting

---

## 📁 Lab Categories

```
labs/
├── README.md                    # This file
├── 00-foundations/              # Module 00: Basic tools, terminology
├── 01-network-types/            # Module 01: Topology mapping, design
├── 02-models/                   # Module 02: Layer identification
├── 03-physical/                 # Module 03: Cables, signals, Wi-Fi spectrum
├── 04-data-link/                # Module 04: Ethernet, switching, VLANs, Wi-Fi
├── 05-network/                  # Module 05: IP addressing, subnetting, DHCP
├── 06-routing/                  # Module 06: Static, OSPF, BGP
├── 07-transport/                # Module 07: TCP analysis, congestion, QUIC
├── 08-application/              # Module 08: HTTP, DNS, TLS
├── 09-security/                 # Module 09: TLS, firewall, VPN
├── 10-wireless/                 # Module 10: Wi-Fi, cellular
├── 11-devices/                  # Module 11: Router/switch config
├── 12-performance/              # Module 12: iperf3, bufferbloat, QoS
├── 13-management/               # Module 13: Monitoring, automation
├── 14-virtualization/           # Module 14: VXLAN, Kubernetes, cloud
├── 15-internet/                 # Module 15: BGP, CDN, peering
├── 16-advanced/                 # Module 16: eBPF, P4, DPDK
├── 17-emerging/                 # Module 17: IoT, quantum, satellite
├── capstone/                    # Multi-module integration projects
└── tools/                       # Lab infrastructure, VMs, containers
```

---

## 🏷️ Difficulty Levels

| Level | Icon | Description | Time |
|-------|------|-------------|------|
| **Beginner** | 🟢 | Guided, step-by-step, single tool | 30-60 min |
| **Intermediate** | 🟡 | Some decisions, multiple tools | 1-2 hours |
| **Advanced** | 🔴 | Open-ended, design + implement | 2-4 hours |
| **Capstone** | 🟣 | Multi-module, real-world scenario | 4-8 hours |

---

## 📋 Lab Template

Each lab follows this structure:

```markdown
# Lab XX.Y: [Title]

## Module
[Module Number] - [Module Name]

## Difficulty
🟢 Beginner / 🟡 Intermediate / 🔴 Advanced / 🟣 Capstone

## Prerequisites
- Module XX topics: [specific topics]
- Tools: [Wireshark, tcpdump, Cisco IOS, Linux, etc.]
- Environment: [VM, container, physical, cloud]

## Learning Objectives
- [ ] Objective 1
- [ ] Objective 2

## Background
Theoretical context (1-2 paragraphs)

## Lab Environment
- Topology diagram (Mermaid)
- IP addressing scheme
- Pre-configured elements

## Part 1: Guided Exercise (Step-by-step)
1. Step with command
2. Expected output
3. **Observation questions**

## Part 2: Challenge Exercise (Open-ended)
- Scenario
- Requirements
- Success criteria

## Verification
How to confirm correct operation

## Troubleshooting
Common issues and solutions

## Cleanup
Reset commands

## Further Exploration
Extensions, variations, research questions

## References
- Module sections
- RFCs
- Vendor docs
```

---

## 🛠️ Required Tooling

### Analysis Tools
| Tool | Purpose | Install |
|------|---------|---------|
| **Wireshark** | GUI packet analysis | `apt install wireshark` / [wireshark.org](https://www.wireshark.org/) |
| **tcpdump** | CLI capture | `apt install tcpdump` |
| **tshark** | CLI Wireshark | Included with Wireshark |
| **iperf3** | Bandwidth testing | `apt install iperf3` |
| **mtr** | Network diagnostics | `apt install mtr` |

### Network Tools (Linux)
| Tool | Purpose |
|------|---------|
| `ip` | Modern replacement for ifconfig/route |
| `ss` | Socket statistics (replaces netstat) |
| `dig` / `drill` | DNS queries |
| `nmap` | Port scanning |
| `netcat` / `socat` | TCP/UDP testing |

### Simulation/Emulation
| Platform | Use Case |
|----------|----------|
| **GNS3** | Cisco/Juniper router labs |
| **EVE-NG** | Multi-vendor network emulation |
| **Containerlab** | Container-based network topologies |
| **Mininet** | SDN/OpenFlow testing |
| **Cisco Packet Tracer** | Beginner CCNA labs |

### Cloud (Free Tiers)
- AWS Free Tier / GCP Free Tier / Azure Free Account
- Oracle Cloud Always Free (4 ARM VMs!)

---

## 📦 Lab Infrastructure (tools/)

```
tools/
├── vms/
│   ├── ubuntu-router/          # FRR, bird, iperf3
│   ├── ubuntu-host/            # Client tools
│   └── kali-linux/             # Security labs
├── containers/
│   ├── Dockerfile.router       # FRR in container
│   ├── Dockerfile.host         # Client tools
│   └── docker-compose.yml      # Multi-container topologies
├── containerlab/
│   ├── clab-simple.yaml        # 2 hosts + router
│   ├── clab-ospf.yaml          # OSPF area topology
│   ├── clab-bgp.yaml           # eBGP/iBGP
│   └── clab-vxlan.yaml         # VXLAN/EVPN
├── scripts/
│   ├── setup-lab.sh            # Environment provisioning
│   ├── cleanup-lab.sh          # Teardown
│   └── verify-connectivity.sh  # Health checks
└── configs/
    ├── frr/                    # FRR configs per lab
    ├── bird/                   # BIRD configs
    ├── nginx/                  # Web server configs
    └── wireguard/              # VPN configs
```

---

## 🚀 Quick Start: Containerlab

```bash
# Install containerlab
sudo bash -c "$(curl -sL https://get.containerlab.dev)"

# Deploy a lab
containerlab deploy -t tools/containerlab/clab-simple.yaml

# Access nodes
docker exec -it clab-simple-router bash

# Destroy
containerlab destroy -t tools/containerlab/clab-simple.yaml
```

---

## 📚 Lab Progression by Module

| Module | Beginner Labs | Intermediate Labs | Advanced Labs |
|--------|---------------|-------------------|---------------|
| 00 | Tool install, ping/traceroute | Network mapping | - |
| 01 | Topology identification | Design home network | Design enterprise |
| 02 | Wireshark layer ID | Encapsulation trace | - |
| 03 | Cable tester, Wi-Fi analyzer | Signal capture | Spectrum analysis |
| 04 | Ethernet frame analysis | VLAN/STP config | Switch troubleshooting |
| 05 | Subnetting calculator | DHCP server config | NAT/PAT troubleshooting |
| 06 | Static routes | OSPF multi-area | BGP policy design |
| 07 | TCP handshake capture | Congestion graphing | QUIC decryption |
| 08 | HTTP/2 frame analysis | TLS 1.3 handshake | gRPC debugging |
| 09 | Firewall rule testing | VPN setup | Certificate management |
| 10 | Wi-Fi site survey | 5G NR analysis | - |
| 11 | Router basic config | Redundancy (VRRP/HSRP) | Load balancer config |
| 12 | iperf3 baseline | Bufferbloat test | AQM configuration |
| 13 | SNMP/NetFlow collection | Ansible network automation | GitOps pipeline |
| 14 | VXLAN manual config | Kubernetes CNI debug | Service mesh deploy |
| 15 | BGP looking glass | CDN cache analysis | Peering simulation |
| 16 | eBPF tracepoint | XDP program | DPDK packet processing |
| 17 | LoRaWAN gateway | DTN bundle protocol | Quantum key exchange sim |

---

## ✅ Lab Completion Tracking

| Lab | Module | Status | Verified |
|-----|--------|--------|----------|
| 00.1 Tool Setup | 00 | 📋 Planned | |
| 00.2 Ping/Traceroute | 00 | 📋 Planned | |
| 01.1 Topology Mapping | 01 | 📋 Planned | |
| ... | ... | ... | |

---

## 🤝 Contributing Labs

1. Follow the lab template exactly
2. Test on clean environment
3. Include expected outputs
4. Add to progression table
5. Link from module README

---

<div align="center">

**[⬆ Back to Top](#hands-on-labs)** | **[📁 Browse Labs by Module](.)** | **[🏠 Repository Root](../README.md)**

</div>