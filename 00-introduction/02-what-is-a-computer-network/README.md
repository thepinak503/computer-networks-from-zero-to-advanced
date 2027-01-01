[Home](../../README.md)
> [Module 00: Introduction to Computer Networks](../README.md)
> What Is A Computer Network

[← Previous Topic](../01-what-is-communication/README.md)
[Module Index](../README.md)
[Next Topic →](../03-why-do-networks-exist/README.md)

---

# What Is a Computer Network?

> **Prerequisites**: [What Is Communication?](../01-what-is-communication/README.md)  
> **Estimated Time**: 20-30 minutes  
> **Learning Objective**: Define computer network, identify its core components, and distinguish networks from standalone systems

---

## 🎯 Learning Outcomes

By the end of this topic, you will be able to:

- [ ] Define a computer network precisely
- [ ] Identify the five essential network components
- [ ] Distinguish between a network and a standalone computer
- [ ] Explain resource sharing as the fundamental purpose
- [ ] Classify networks by geographic scope (PAN, LAN, MAN, WAN)

---

## 📖 What Is a Computer Network?

A **computer network** is a collection of interconnected computing devices that can communicate with each other and share resources.

### Formal Definition

> **Computer Network**: A set of devices (hosts) connected by communication links (media) that enables data exchange and resource sharing through standardized protocols.

### The Essential Ingredients

| Requirement | Why It Matters |
|-------------|----------------|
| **Two or more devices** | Single device = no network |
| **Communication medium** | Path for signals to travel |
| **Network interfaces** | Hardware to connect to medium |
| **Protocols** | Common language for communication |
| **Shared resources** | The *purpose* of the network |

---

## 🏗️ Five Core Components

```mermaid
graph TB
    subgraph "Network Components"
        H[Hosts/End Devices] -->|connect via| I[Interfaces/NICs]
        I -->|attach to| M[Transmission Media]
        M -->|interconnected by| D[Network Devices]
        D -->|run| S[Network Software/Protocols]
    end
    
    style H fill:#e3f2fd
    style I fill:#fff3e0
    style M fill:#e8f5e9
    style D fill:#fce4ec
    style S fill:#f3e5f5
```

| Component | Examples | Function |
|-----------|----------|----------|
| **Hosts** | PCs, servers, phones, IoT devices | Originate/terminate communication |
| **Interfaces** | NICs, Wi-Fi adapters, USB-Ethernet | Connect host to medium |
| **Media** | Copper (UTP), Fiber, Wireless (RF) | Carry signals |
| **Devices** | Switches, routers, APs, firewalls | Forward, filter, direct traffic |
| **Software** | TCP/IP stack, drivers, applications | Implement protocols, provide services |

---

## 🔄 Network vs. Standalone

| Aspect | Standalone Computer | Networked Computer |
|--------|---------------------|-------------------|
| **Resources** | Local only (CPU, RAM, disk) | Local + remote (files, printers, CPU) |
| **Communication** | None (or sneaker-net) | Real-time data exchange |
| **Scalability** | Limited to one machine | Add devices as needed |
| **Fault Tolerance** | Single point of failure | Redundancy possible |
| **Management** | Individual | Centralized possible |

---

## 📏 Network Classification by Scope

```mermaid
graph LR
    PAN[PAN<br/>Personal Area Network<br/><10m] --> LAN[LAN<br/>Local Area Network<br/><1km]
    LAN --> MAN[MAN<br/>Metropolitan Area Network<br/><50km]
    MAN --> WAN[WAN<br/>Wide Area Network<br/>Unlimited]
    
    style PAN fill:#e3f2fd
    style LAN fill:#fff3e0
    style MAN fill:#e8f5e9
    style WAN fill:#fce4ec
```

| Type | Scope | Typical Use | Technologies |
|------|-------|-------------|--------------|
| **PAN** | < 10 m | Phone ↔ headset, wearables | Bluetooth, Zigbee, NFC |
| **LAN** | < 1 km | Office, home, campus | Ethernet, Wi-Fi |
| **MAN** | < 50 km | City-wide, campus interconnect | Metro Ethernet, WiMAX |
| **WAN** | Unlimited | Internet, global corporate | MPLS, Fiber, Satellite, 5G |

---

## 🎯 The Fundamental Purpose: Resource Sharing

Networks exist to share **four categories of resources**:

| Resource Category | Examples | Network Enables |
|-------------------|----------|-----------------|
| **Hardware** | Printers, scanners, storage arrays | Print from any device; centralized backup |
| **Software** | Applications, licenses, updates | SaaS, centralized license management |
| **Data** | Files, databases, media | Collaboration, shared repositories |
| **Services** | DNS, DHCP, email, web, auth | Internet access, identity management |

---

## 📝 Key Takeaways

- [ ] A network = interconnected devices sharing resources via protocols
- [ ] Five components: hosts, interfaces, media, devices, software
- [ ] Networks scale from PAN (personal) to WAN (global)
- [ ] Resource sharing is the *why*; communication is the *how*
- [ ] Standalone systems cannot share remote resources in real-time

---

## 📚 Further Reading

- [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122) — Host requirements in networks
- [Tanenbaum & Wetherall, *Computer Networks*, Ch. 1.2](https://www.pearson.com/en-us/subject-catalog/p/computer-networks/P200000003444/9780132126953)
- [IEEE 802 Standards Family](https://standards.ieee.org/standard/802-2014.html) — LAN/MAN standards

---

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Network Types (Module 01)](../01-network-types-and-architectures/README.md) | Network Types | PAN/LAN/MAN/WAN classification |
| [Network Models (Module 02)](../02-network-models/README.md) | Models | OSI/TCP/IP reference models |


<div align="center">
**[⬆ Back to Top](#what-is-a-computer-network)** | **[📖 Module Index](../README.md)** | **[← Previous](../01-what-is-communication/README.md)** | **[Next →](../03-why-do-networks-exist/README.md)**
</div>
