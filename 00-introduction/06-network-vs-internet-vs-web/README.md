[Home](../../README.md)
> [Module 00: Introduction to Computer Networks](../README.md)
> Network Vs Internet Vs Web

[← Previous Topic](../05-packet-level-thinking/README.md)
[Module Index](../README.md)
[Next Topic →](../07-measuring-network-performance/README.md)

---

# Network vs. Internet vs. Web

> **Prerequisites**: [Packet-Level Thinking](../05-packet-level-thinking/README.md)  
> **Estimated Time**: 20-30 minutes  
> **Learning Objective**: Distinguish between three commonly confused concepts

---

## 🎯 Learning Outcomes

By the end of this topic, you will be able to:

- [ ] Define network, internet, and World Wide Web precisely
- [ ] Explain the hierarchical relationship between them
- [ ] Identify which layer each operates at
- [ ] Avoid the common conflation in conversation and documentation
- [ ] Map common services to the correct concept

---

## 📖 The Three Concepts

```mermaid
graph TD
    NET[Network<br/>Infrastructure Layer] --> INT[Internet<br/>Interconnected Networks]
    INT --> WEB[World Wide Web<br/>Application Layer]
    
    style NET fill:#e3f2fd
    style INT fill:#fff3e0
    style WEB fill:#e8f5e9
```

| Concept | What It Is | Layer | Scope |
|---------|------------|-------|-------|
| **Network** | Interconnected devices sharing resources | Physical → Transport | Single organization, home, campus |
| **Internet** | Global network of networks using IP | Network → Transport | Worldwide, public |
| **Web** | Information space accessed via HTTP/HTTPS | Application | Subset of Internet services |

---

## 🏗️ Network: The Foundation

A **network** is any interconnected set of devices (see [Topic 02](../02-what-is-a-computer-network/README.md)).

### Key Characteristics
- **Owned/controlled** by single entity (usually)
- **Private** addressing (RFC 1918: 10.x, 172.16-31.x, 192.168.x)
- **Managed** by internal IT team
- **Examples**: Home Wi-Fi, corporate LAN, data center fabric, university campus

### Network Types by Scope
| Type | Example | Typical Size |
|------|---------|--------------|
| **PAN** | Phone + watch | 1 person |
| **LAN** | Office Wi-Fi | 1 building |
| **CAN** | University campus | Multiple buildings |
| **MAN** | City fiber ring | Metropolitan |
| **WAN** | Corporate MPLS | Multi-site |

---

## 🌐 Internet: The Network of Networks

The **Internet** (capital I) is the global system of interconnected computer networks that use the **Internet Protocol Suite (TCP/IP)**.

### Defining Characteristics
| Property | Description |
|----------|-------------|
| **Protocol** | IP (IPv4/IPv6) + BGP for routing |
| **Addressing** | Globally unique public IPs (IANA allocated) |
| **Governance** | Decentralized (ISPs, RIRs, IETF, ICANN) |
| **Interconnection** | Peering (settlement-free) + Transit (paid) |
| **Services** | Carries *all* IP traffic: Web, email, DNS, gaming, IoT, VPN... |

### Internet ≠ World Wide Web
> The Internet is the **roads**; the Web is the **destinations** you drive to.

```mermaid
graph LR
    subgraph "Internet Carries..."
        WEB[Web: HTTP/HTTPS]
        MAIL[Email: SMTP/IMAP/POP3]
        DNS[DNS: UDP/TCP 53]
        SSH[Remote Access: SSH]
        GAME[Gaming: UDP custom]
        IOT[IoT: MQTT, CoAP]
        VPN[VPN: IPsec, WireGuard]
        VOIP[VoIP: SIP/RTP]
    end
```

---

## 🕸️ World Wide Web: An Application on the Internet

The **Web** (WWW, W3) is an **information system** where documents and resources are identified by URLs, interlinked by hyperlinks, and accessed via HTTP/HTTPS.

### Core Components
| Component | Role | Protocol/Port |
|-----------|------|---------------|
| **URL** | Uniform Resource Locator | `https://example.com/path?query=1` |
| **HTTP/HTTPS** | Transfer protocol | TCP 80 / 443 |
| **HTML** | Document format | `text/html` |
| **Browser** | Client (user agent) | Renders HTML, executes JS |
| **Server** | Hosts resources | Apache, Nginx, IIS, cloud |

### Web ≠ Internet Services
| Service | Uses Internet? | Uses Web? |
|---------|----------------|-----------|
| Email (Gmail web UI) | ✅ | ✅ (webmail) |
| Email (Outlook/Thunderbird) | ✅ | ❌ (IMAP/SMTP) |
| SSH to server | ✅ | ❌ |
| Netflix app | ✅ | ❌ (proprietary API) |
| Zoom call | ✅ | ❌ (UDP/RTP) |
| `curl api.github.com` | ✅ | ❌ (REST API, not browser) |

---

## 📊 Comparison Matrix

| Dimension | Network | Internet | Web |
|-----------|---------|----------|-----|
| **Layer** | 1-4 (Physical-Transport) | 3-4 (Network-Transport) | 7 (Application) |
| **Protocol** | Ethernet, Wi-Fi, TCP/IP | IP, BGP, TCP, UDP | HTTP/HTTPS, HTML |
| **Addressing** | MAC, Private IP | Public IP (globally unique) | URL (human-readable) |
| **Ownership** | Single org | Distributed (no single owner) | Distributed (anyone can host) |
| **Governance** | Internal policy | IETF, ICANN, RIRs, ISPs | W3C, WHATWG, browser vendors |
| **Scope** | Local to org | Global | Global (subset of Internet) |
| **Created** | 1960s+ | 1983 (TCP/IP flag day) | 1991 (Berners-Lee) |

---

## 🔄 The Stack Relationship

```
┌─────────────────────────────────────┐
│        WORLD WIDE WEB               │  ← Application (HTTP, HTML, URLs)
├─────────────────────────────────────┤
│          INTERNET                   │  ← Network/Transport (IP, TCP, BGP)
├─────────────────────────────────────┤
│        YOUR NETWORK                 │  ← Physical-Transport (Ethernet, Wi-Fi)
└─────────────────────────────────────┘
```

---

## 💬 Common Conflation Examples

| Incorrect Statement | Correction |
|---------------------|------------|
| "The Internet is down" | "My *network* connection is down" or "My *ISP* has an outage" |
| "I'm browsing the Internet" | "I'm browsing the *Web* (via the Internet)" |
| "Web server IP" | "Server's *public IP* (on the Internet)" |
| "Network application" | "Application running *over the network*" |

---

## 📝 Key Takeaways

- [ ] **Network** = your local infrastructure (Layer 1-4)
- [ ] **Internet** = global IP-based interconnection (Layer 3-4)
- [ ] **Web** = HTTP/HTML application on the Internet (Layer 7)
- [ ] The Web is *one* of many Internet services
- [ ] Precise language prevents confusion in troubleshooting and design

---

## 📚 Further Reading

- [Berners-Lee, T. (1989). *Information Management: A Proposal*](https://www.w3.org/History/1989/proposal.html) — Web origin
- [Leiner et al. *A Brief History of the Internet*](https://www.internetsociety.org/internet/history/brief-history-internet/)
- [W3C Architecture of the World Wide Web](https://www.w3.org/TR/webarch/)
- [RFC 1122/1123](https://www.rfc-editor.org/rfc/rfc1122) — Host requirements on the Internet

---

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Network Types (Module 01)](../01-network-types-and-architectures/README.md) | Network Types | PAN/LAN/MAN/WAN classification |
| [Network Models (Module 02)](../02-network-models/README.md) | Models | OSI/TCP/IP reference models |


<div align="center">
**[⬆ Back to Top](#network-vs-internet-vs-web)** | **[📖 Module Index](../README.md)** | **[← Previous](../05-packet-level-thinking/README.md)** | **[Next →](../07-measuring-network-performance/README.md)**
</div>
