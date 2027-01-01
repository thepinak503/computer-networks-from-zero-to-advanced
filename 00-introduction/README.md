# Module 00: Introduction to Computer Networks

> **Prerequisites**: None — This is the starting point  
> **Estimated Time**: 3-5 hours  
> **Previous Module**: *None (Starting Module)*  
> **Next Module**: [01-network-types-and-architectures](../01-network-types-and-architectures/README.md)  
> **Home**: [🏠 Repository Root](../README.md)

---

## 📖 Module Introduction

Welcome to the Computer Networks learning journey! This module establishes the foundational vocabulary and mental models you'll use throughout the entire curriculum. We start from absolute zero — no prior networking knowledge required — and build up the concepts that make the rest of the course meaningful.

---

## 🎯 Learning Objectives

By the end of this module, you will be able to:

- [ ] Define communication, data communication, and computer networks
- [ ] Explain why networks exist and their historical evolution
- [ ] Identify network components: hosts, interfaces, media, software, hardware
- [ ] Understand key performance metrics: bandwidth, throughput, latency, jitter, packet loss
- [ ] Use basic networking terminology correctly

---

## 📚 Table of Contents

| # | Topic | Status | Key Concepts |
|---|-------|--------|--------------|
| 00.1 | [What is Communication?](what-is-communication/README.md) | 📋 Planned | Information exchange, sender/receiver/medium |
| 00.2 | [What is Data Communication?](what-is-data-communication/README.md) | 📋 Planned | Digital vs analog, protocols, standards |
| 00.3 | [What is a Computer Network?](what-is-a-computer-network/README.md) | 📋 Planned | Interconnected devices, resource sharing |
| 00.4 | [Why Networks Exist](why-networks-exist/README.md) | 📋 Planned | Resource sharing, communication, scalability |
| 00.5 | [Evolution of Computer Networks](evolution-of-computer-networks/README.md) | 📋 Planned | Telegraph → ARPANET → Internet |
| 00.6 | [History of the Internet](history-of-the-internet/README.md) | 📋 Planned | 1960s-present, key milestones |
| 00.7 | [ARPANET](arpanet/README.md) | 📋 Planned | First packet-switched network, IMPs |
| 00.8 | [Packet Switching History](packet-switching-history/README.md) | 📋 Planned | Baran, Davies, Kleinrock |
| 00.9 | [Network Components](network-components/README.md) | 📋 Planned | Hardware, software, media taxonomy |
| 00.10 | [Hosts and End Devices](hosts-and-end-devices/README.md) | 📋 Planned | Clients, servers, IoT, mobile |
| 00.11 | [Network Interfaces](network-interfaces/README.md) | 📋 Planned | NICs, MAC addresses, drivers |
| 00.12 | [Transmission Media](transmission-media/README.md) | 📋 Planned | Guided vs unguided, characteristics |
| 00.13 | [Network Software](network-software/README.md) | 📋 Planned | Protocol stacks, OS networking |
| 00.14 | [Network Hardware](network-hardware/README.md) | 📋 Planned | Switches, routers, APs, firewalls |
| 00.15 | [Network Services](network-services/README.md) | 📋 Planned | DNS, DHCP, NTP, directory services |
| 00.16 | [Network Performance](network-performance/README.md) | 📋 Planned | Metrics taxonomy |
| 00.17 | [Bandwidth](bandwidth/README.md) | 📋 Planned | Theoretical maximum, units |
| 00.18 | [Throughput](throughput/README.md) | 📋 Planned | Actual achieved rate |
| 00.19 | [Latency](latency/README.md) | 📋 Planned | Propagation, transmission, processing, queueing |
| 00.20 | [Jitter](jitter/README.md) | 📋 Planned | Latency variation |
| 00.21 | [Packet Loss](packet-loss/README.md) | 📋 Planned | Causes, effects, measurement |
| 00.22 | [Reliability](reliability/README.md) | 📋 Planned | Availability, MTBF, MTTR |
| 00.23 | [Scalability](scalability/README.md) | 📋 Planned | Horizontal vs vertical |
| 00.24 | [Network Availability](network-availability/README.md) | 📋 Planned | Nines, SLA, downtime cost |
| 00.25 | [Basic Networking Terminology](basic-networking-terminology/README.md) | 📋 Planned | Glossary foundation |

---

## 🔑 Key Terms Introduced

| Term | Definition | Module Reference |
|------|------------|------------------|
| **Communication** | Exchange of information between entities | 00.1 |
| **Data Communication** | Digital information exchange via transmission media | 00.2 |
| **Computer Network** | Interconnected devices sharing resources | 00.3 |
| **Packet Switching** | Data divided into packets, routed independently | 00.8 |
| **Bandwidth** | Maximum theoretical data rate (bits/sec) | 00.17 |
| **Throughput** | Actual data rate achieved | 00.18 |
| **Latency** | Time for packet to travel source→destination | 00.19 |
| **Jitter** | Variation in packet arrival time | 00.20 |
| **Packet Loss** | Packets failing to reach destination | 00.21 |

---

## 📐 Mermaid Diagrams

| Diagram | Description | File |
|---------|-------------|------|
| Communication Model | Sender → Medium → Receiver | `diagrams/communication-model.mmd` |
| Network Components | Hosts, Media, Devices, Software | `diagrams/network-components.mmd` |
| ARPANET Topology | 4-node IMP network (1969) | `diagrams/arpanet-1969.mmd` |
| Performance Metrics | Bandwidth vs Throughput vs Latency | `diagrams/performance-metrics.mmd` |

---

## 🧪 Lab Exercises

| Lab | Description | Skills Practiced |
|-----|-------------|------------------|
| [Lab 00.1: Network Terminology](../labs/00-network-terminology/README.md) | Identify components in home network | Component identification |
| [Lab 00.2: Measuring Latency](../labs/00-measuring-latency/README.md) | Ping, traceroute basics | Tool usage, measurement |
| [Lab 00.3: Bandwidth Test](../labs/00-bandwidth-test/README.md) | iperf3, speedtest-cli | Throughput measurement |

---

## 📖 Further Reading

### Primary Sources
- [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122) — Host Requirements (Historical context)
- [RFC 1123](https://www.rfc-editor.org/rfc/rfc1123) — Host Requirements Update

### Historical Papers
- Baran, P. (1964). *On Distributed Communications* — Packet switching concept
- Davies, D. (1966). *Proposal for a Digital Communication Network*
- Kleinrock, L. (1961). *Information Flow in Large Communication Nets*

### Textbooks
- Kurose & Ross, *Computer Networking: A Top-Down Approach*, Ch. 1
- Tanenbaum & Wetherall, *Computer Networks*, Ch. 1

### Online Resources
- [Internet Society - Internet History](https://www.internetsociety.org/internet/history/)
- [Computer History Museum - Networking](https://www.computerhistory.org/networking/)
- [Cloudflare Learning - What is a Network?](https://www.cloudflare.com/learning/network-layer/what-is-a-network/)

---

## ✅ Completion Checklist

- [ ] All 25 topics written with 16-section structure
- [ ] All Mermaid diagrams created and validated
- [ ] Cross-references to Modules 01-02 working
- [ ] Glossary terms added to [GLOSSARY.md](../GLOSSARY.md)
- [ ] RFC references added to [REFERENCES.md](../REFERENCES.md)
- [ ] Lab exercises created and tested
- [ ] Peer review completed

---
 
## 🔗 Cross-References
 
| Topic | Related Modules | Connection |
|-------|----------------|------------|
| Network Fundamentals | [Module 01](../01-network-types-and-architectures/README.md), [Module 02](../02-network-models/README.md) | Foundation for network types, architectures, and models |
| Packet Switching | [Module 01](../01-network-types-and-architectures/README.md#014-circuit-vs-packet-switching), [Module 05](../05-network-layer/README.md) | Historical context → modern IP forwarding |
| Performance Metrics | [Module 03](../03-physical-layer/README.md), [Module 12](../12-network-performance/README.md) | Physical layer bandwidth/latency → performance engineering |
| Network Components | [Module 04](../04-data-link-layer/README.md), [Module 11](../11-network-devices-and-infrastructure/README.md) | Basic components → detailed device architecture |
 
---
 
## 🧭 Navigation
 
| Previous | Module Index | Next |
|----------|--------------|------|
| *Start Here* | [Module 00 Index](./README.md) | [00.2 What is Data Communication? →](what-is-data-communication/README.md) |
 
---
 
<div align="center">
 
**[⬆ Back to Top](#module-00-introduction-to-computer-networks)** | **[📖 Next Module →](../01-network-types-and-architectures/README.md)** | **[🏠 Repository Root](../README.md)**
 
</div>