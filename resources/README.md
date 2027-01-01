# Additional Resources

> **Purpose**: Curated, categorized references for deeper study

---

## 📚 Resource Categories

```
resources/
├── README.md                    # This file
├── rfcs/                        # Core RFC collections by topic
├── standards/                   # IEEE, ITU-T, IETF standards
├── books/                       # Textbook recommendations
├── courses/                     # Online courses, certifications
├── tools/                       # Software, hardware, platforms
├── websites/                    # Blogs, documentation, communities
├── videos/                      # Lectures, conferences, tutorials
├── papers/                      # Academic papers, seminal works
└── cheatsheets/                 # Quick reference cards
```

---

## 📖 RFC Collections (rfcs/)

| File | Description | Protocols Covered |
|------|-------------|-------------------|
| `rfcs/foundational.md` | Absolute must-read RFCs | IP, TCP, UDP, DNS, HTTP |
| `rfcs/routing.md` | Routing protocol RFCs | OSPF, IS-IS, BGP, RIP |
| `rfcs/security.md` | Security protocol RFCs | TLS, IPsec, SSH, DNSSEC |
| `rfcs/wireless.md` | Wireless/mobile RFCs | 802.11, 4G/5G, IoT |
| `rfcs/modern.md` | Modern protocol RFCs | QUIC, HTTP/2, HTTP/3, TLS 1.3 |
| `rfcs/obsolete.md` | Historical/obsolete RFCs | For context only |

### Foundational RFCs (Start Here)
| RFC | Title | Why Essential |
|-----|-------|---------------|
| [RFC 791](https://www.rfc-editor.org/rfc/rfc791) | IPv4 | Internet foundation |
| [RFC 792](https://www.rfc-editor.org/rfc/rfc792) | ICMP | Error reporting |
| [RFC 768](https://www.rfc-editor.org/rfc/rfc768) | UDP | Simple transport |
| [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293) | TCP | Reliable transport |
| [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200) | IPv6 | Next-gen IP |
| [RFC 1034/1035](https://www.rfc-editor.org/rfc/rfc1034) | DNS | Naming system |
| [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110) | HTTP Semantics | Web foundation |
| [RFC 8446](https://www.rfc-editor.org/rfc/rfc8446) | TLS 1.3 | Modern security |

---

## 📐 Standards Bodies (standards/)

| Body | Scope | Key Standards |
|------|-------|---------------|
| **IETF** | Internet protocols | RFCs, BCP, FYI |
| **IEEE 802** | LAN/MAN | 802.3 (Eth), 802.11 (Wi-Fi), 802.1Q (VLAN) |
| **ITU-T** | Telecom | G.652 (Fiber), G.984 (GPON), X.25 |
| **IAB/IRTF** | Architecture/Research | RFC 1122, 1123, Architecture docs |
| **IANA** | Registries | Ports, protocols, numbers, addresses |
| **ISO** | OSI, General | ISO 7498 (OSI), ISO 8802 (IEEE adopt) |
| **ETSI** | European telecom | NFV, MEC, 5G specs |
| **3GPP** | Mobile | 4G LTE, 5G NR, IMS |
| **Wi-Fi Alliance** | Wi-Fi certification | WPA3, Wi-Fi 6/6E/7 certification |

### Access Links
- **IETF Datatracker**: https://datatracker.ietf.org/
- **IEEE 802 GET** (free): https://standards.ieee.org/ieee/802/
- **ITU-T**: https://www.itu.int/rec/T-REC/en (some free)
- **IANA**: https://www.iana.org/
- **3GPP**: https://www.3gpp.org/specifications

---

## 📖 Books (books/)

### Core Textbooks (Own at least one)
| Book | Level | Focus | Modules |
|------|-------|-------|---------|
| **Kurose & Ross: Computer Networking (8th ed.)** | Undergrad | Top-down, application-first | All |
| **Tanenbaum & Wetherall: Computer Networks (6th ed.)** | Undergrad/Grad | Bottom-up, principled | All |
| **Peterson & Davie: Computer Networks (5th ed.)** | Grad | Systems approach | All |
| **Stevens & Fall: TCP/IP Illustrated Vol 1** | Pro | Packet-level detail | 05, 07 |
| **Stevens & Wright: TCP/IP Illustrated Vol 2** | Pro | Implementation | 07 |

### Specialized
| Book | Focus | Modules |
|------|-------|---------|
| **Doyle: Routing TCP/IP Vol 1 & 2** | Cisco routing deep dive | 06 |
| **Halabi: Internet Routing Architectures** | BGP/Inter-domain | 06, 15 |
| **Perlman: Interconnections (2nd ed.)** | Bridging, STP, Link State | 04, 06 |
| **Grigorik: High Performance Browser Networking** | Web performance | 08, 12 |
| **Kleppmann: Designing Data-Intensive Applications** | Distributed systems | 15, 16 |
| **Behringer et al.: Network Programmability** | Automation, SDN | 13, 14 |
| **Huston: ISP Survival Guide** | ISP operations | 15 |

---

## 🎓 Courses & Certifications (courses/)

### Free Courses
| Course | Platform | Level | Modules Covered |
|--------|----------|-------|-----------------|
| **Computer Networking (Stanford CS144)** | YouTube/Stanford | Grad | 00-08 |
| **Computer Networks (USTC)** | Bilibili/YouTube | Undergrad | 00-08 |
| **Networking Fundamentals (Cisco NetAcad)** | NetAcad | Beginner | 00-04 |
| **Google IT Support: Networking** | Coursera | Beginner | 00-05 |
| **Introduction to Computer Networks (NYU)** | edX | Undergrad | 00-06 |

### Certifications (Vendor-Neutral)
| Cert | Vendor | Level | Value |
|------|--------|-------|-------|
| **Network+** | CompTIA | Entry | Foundation knowledge |
| **CCNA** | Cisco | Associate | Routing/switching |
| **CCNP Enterprise** | Cisco | Professional | Advanced routing |
| **CCIE** | Cisco | Expert | Elite |
| **JNCIA/JNCIP/JNCIE** | Juniper | All levels | Alternative to Cisco |
| **Linux Foundation: LFN** | LF | Entry | Linux networking |

### Specialized Training
- **eBPF**: https://ebpf.io/learning/
- **P4**: https://p4.org/education/
- **Kubernetes Networking**: CNCF certifications (CKA/CKS)
- **Cloud Networking**: AWS/GCP/Azure networking specialties

---

## 🛠️ Tools (tools/)

### Packet Analysis
| Tool | Type | Best For |
|------|------|----------|
| **Wireshark** | GUI | Deep packet inspection |
| **tcpdump** | CLI | Remote capture, scripting |
| **tshark** | CLI | Automated analysis |
| **Packetbeat** | Agent | Elastic stack integration |
| **Zeek (Bro)** | IDS/Analysis | Network security monitoring |

### Traffic Generation/Testing
| Tool | Type | Best For |
|------|------|----------|
| **iperf3** | CLI | Bandwidth, jitter, loss |
| **nuttcp** | CLI | Alternative to iperf |
| **flent** | CLI | Bufferbloat, RRUL |
| **Ostinato** | GUI | Packet crafting |
| **Scapy** | Python | Programmable packets |
| **TRex** | CLI | High-performance (Cisco) |

### Network Simulation
| Tool | Type | Best For |
|------|------|----------|
| **GNS3** | GUI | Cisco/Juniper emulation |
| **EVE-NG** | Web | Multi-vendor, team |
| **Containerlab** | CLI | Container topologies |
| **Mininet** | CLI | SDN research |
| **ns-3** | C++/Python | Academic simulation |
| **Cisco Packet Tracer** | GUI | CCNA learning |

### Automation
| Tool | Type | Best For |
|------|------|----------|
| **Ansible** | CLI/YAML | Config management |
| **Nornir** | Python | Programmatic automation |
| **Terraform** | HCL | Infrastructure as code |
| **NetBox** | Web | IPAM, DCIM |
| **Nautobot** | Web | NetBox fork, extensible |

### Monitoring/Observability
| Tool | Type | Best For |
|------|------|----------|
| **Prometheus + Grafana** | Stack | Metrics, dashboards |
| **Telegraf** | Agent | Metric collection |
| **SNMP Exporter** | Exporter | SNMP → Prometheus |
| **Blackbox Exporter** | Exporter | Probing (ping, HTTP, DNS) |
| **LibreNMS** | Web | Auto-discovery monitoring |
| **ElastiFlow** | Stack | NetFlow/sFlow analysis |

---

## 🌐 Websites & Communities (websites/)

### Documentation
| Site | Focus |
|------|-------|
| [Cloudflare Learning](https://www.cloudflare.com/learning/) | Accessible protocol explanations |
| [Wireshark Wiki](https://wiki.wireshark.org/) | Protocol analysis guides |
| [Linux Kernel Networking](https://docs.kernel.org/networking/) | Linux internals |
| [Cisco Documentation](https://www.cisco.com/c/en/us/support/docs/) | Vendor config guides |
| [Juniper TechLibrary](https://www.juniper.net/documentation/) | Juniper config guides |

### Blogs (Technical)
| Blog | Focus |
|------|-------|
| [APNIC Blog](https://blog.apnic.net/) | Internet operations, routing |
| [RIPE Labs](https://labs.ripe.net/) | Internet measurement |
| [Cloudflare Blog](https://blog.cloudflare.com/) | Protocol, performance, security |
| [Fastly Blog](https://www.fastly.com/blog) | CDN, edge, HTTP/3 |
| [Netflix Tech Blog](https://netflixtechblog.com/) | Scale, performance |
| [Facebook Engineering](https://engineering.fb.com/networking-traffic/) | Data center, BGP |
| [Google Cloud Blog](https://cloud.google.com/blog/topics/networking) | Cloud networking |

### Communities
| Community | Platform | Focus |
|-----------|----------|-------|
| **r/networking** | Reddit | General networking |
| **r/ccna / r/ccnp** | Reddit | Cisco certs |
| **Network Engineering** | Stack Exchange | Q&A |
| **Server Fault** | Stack Exchange | Sysadmin networking |
| **NANOG** | Mailing list/Meetings | ISP operations |
| **IETF Mailing Lists** | Email | Protocol development |

---

## 🎬 Videos (videos/)

### Lecture Series
| Series | Platform | Modules |
|--------|----------|---------|
| **Stanford CS144** | YouTube | 00-08 |
| **USTC Computer Networks** | Bilibili/YouTube | 00-08 |
| **Georgia Tech CN** | Udacity/YouTube | 00-08 |
| **Computerphile** | YouTube | Conceptual |

### Conferences
| Conference | Focus | Recordings |
|------------|-------|------------|
| **SIGCOMM** | Research | YouTube/ACM |
| **NSDI** | Systems | YouTube/USENIX |
| **CoNEXT** | Research | YouTube/ACM |
| **NANOG** | Operations | YouTube/NANOG |
| **RIPE Meetings** | Operations | YouTube/RIPE |
| **IETF** | Standards | YouTube/IETF |

### Channels
- **Practical Networking** — Clear protocol explanations
- **NetworkChuck** — Beginner-friendly, cert-focused
- **Jeremy's IT Lab** — Free CCNA course
- **David Bombal** — Interviews, labs, certs
- **Nile** — Modern networking

---

## 📄 Seminal Papers (papers/)

| Paper | Year | Topic | Link |
|-------|------|-------|------|
| **A Protocol for Packet Network Intercommunication** (Cerf & Kahn) | 1974 | TCP/IP origin | [IEEE](https://ieeexplore.ieee.org/document/1457678) |
| **End-to-End Arguments in System Design** (Saltzer, Reed, Clark) | 1984 | Architecture principle | [ACM](https://dl.acm.org/doi/10.1145/357401.357402) |
| **Congestion Avoidance and Control** (Jacobson) | 1988 | TCP congestion | [ACM](https://dl.acm.org/doi/10.1145/52325.52326) |
| **The Design Philosophy of the DARPA Internet Protocols** (Clark) | 1988 | Internet architecture | [ACM](https://dl.acm.org/doi/10.1145/52324.52325) |
| **Scalable TCP/IP Routing** (Varadhan et al.) | 1997 | BGP scaling | [USENIX](https://www.usenix.org/legacy/publications/library/proceedings/nsdi97/varadhan.html) |
| **The CUBIC Congestion Control Algorithm** (Ha et al.) | 2008 | CUBIC | [Linux](https://www.kernel.org/doc/ols/2008/ols2008v1-pages-13-22.pdf) |
| **BBR: Congestion-Based Congestion Control** (Cardwell et al.) | 2016 | BBR | [ACM](https://dl.acm.org/doi/10.1145/2987443.2987483) |
| **In Search of an Understandable Consensus Algorithm** (Ongaro & Ousterhout) | 2014 | Raft | [USENIX](https://raft.github.io/raft.pdf) |

---

## 📋 Cheatsheets (cheatsheets/)

| Cheatsheet | Format | Source |
|------------|--------|--------|
| **TCP/IP Model** | PDF/PNG | [Link](cheatsheets/tcpip-model.pdf) |
| **OSI Model** | PDF/PNG | [Link](cheatsheets/osi-model.pdf) |
| **Subnetting** | PDF/PNG | [Link](cheatsheets/subnetting.pdf) |
| **TCP Header** | PDF/PNG | [Link](cheatsheets/tcp-header.pdf) |
| **TLS 1.3 Handshake** | PDF/PNG | [Link](cheatsheets/tls13-handshake.pdf) |
| **BGP Path Selection** | PDF/PNG | [Link](cheatsheets/bgp-selection.pdf) |
| **Wireshark Filters** | PDF/PNG | [Link](cheatsheets/wireshark-filters.pdf) |
| **Linux ip/ss Commands** | PDF/PNG | [Link](cheatsheets/linux-network-commands.pdf) |

---

## 🔄 Keeping Resources Current

### Monthly Tasks
- [ ] Check for new RFC editions/obsoletes
- [ ] Verify course links still work
- [ ] Update tool versions
- [ ] Add new blog posts/papers

### Automation
```bash
# Check RFC status via Datatracker API
curl "https://datatracker.ietf.org/doc/rfcXXXX/doc.json"
```

---

<div align="center">

**[⬆ Back to Top](#additional-resources)** | **[📁 Browse Resources](.)** | **[🏠 Repository Root](../README.md)**

</div>