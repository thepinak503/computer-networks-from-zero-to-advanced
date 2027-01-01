# 06. Addressing at Each Layer

> **Navigation:** [Home](../../../README.md) > [Module 02](../README.md) > **Addressing at Each Layer**  
> **Previous:** [05. Data Units (PDU/SDU)](../05-data-units/README.md)  
> **Module Index:** [Module 02 Overview](../README.md)

---

## 🎯 Learning Objectives

- [ ] Identify the address type at each layer (L1–L7)
- [ ] Explain address scope: global vs link-local vs host-local
- [ ] Map address resolution: DNS → IP → MAC → PHY
- [ ] Compare IPv4 vs IPv6 addressing
- [ ] Understand port numbers, MAC addresses, and their allocation
- [ ] Recognize addressing in tunnels, VPNs, and overlays

---

## 📊 Address Hierarchy by Layer

| Layer | Address Type | Size | Scope | Example | Allocation |
|-------|--------------|------|-------|---------|------------|
| **L7** | Application ID / URI | Variable | Global | `user@example.com`, `https://api.service.com/resource` | IANA (schemes), Domain owners |
| **L6** | Certificate SNI / Encoding Tag | Variable | Session | `server_name=example.com`, `application/json` | PKI (certs), IANA (MIME) |
| **L5** | Session ID / Dialog Token | Variable | Connection | `TLS session ticket`, `SIP Call-ID`, `RPC XID` | Application-defined |
| **L4** | **Port Number** | 16-bit | **Host-local** | `TCP 443`, `UDP 53`, `54321` (ephemeral) | IANA (0-1023), IANA (1024-49151), OS (49152-65535) |
| **L3** | **IP Address** (v4/v6) | 32/128-bit | **Global internetwork** | `192.0.2.1`, `2001:db8::1` | IANA → RIRs → ISPs → Orgs |
| **L2** | **MAC Address** (EUI-48/64) | 48/64-bit | **Local link** | `aa:bb:cc:dd:ee:ff` | IEEE OUI + vendor extension |
| **L1** | Physical Port / Frequency / Wavelength | N/A | Physical | `eth0`, `wlan0`, `SFP+ port 3`, `Ch 36 (5.18 GHz)` | Hardware vendor / Spectrum regulator |

---

## 🔄 Address Resolution Chain

```mermaid
flowchart TD
    A[L7: User types "https://example.com"] --> B[L7: DNS Resolution]
    B --> C[L3: IPv4 A Record → 93.184.216.34]
    B --> D[L3: IPv6 AAAA Record → 2606:2800:220:1:248:1893:25c8:1946]
    C --> E[L3: Routing Decision → Next Hop IP]
    D --> E
    E --> F[L2.5: ARP (IPv4) / NDP (IPv6)]
    F --> G[L2: MAC Address of Next Hop]
    G --> H[L1: Physical Transmission]
    
    style B fill:#e3f2fd
    style F fill:#fff3e0
```

### Resolution Protocols

| Protocol | Layer | Resolves | Direction | Mechanism |
|----------|-------|----------|-----------|-----------|
| **DNS** | L7 | Name → IP (A/AAAA) | Global | Hierarchical, cached, UDP/TCP 53 |
| **ARP** | L2.5 | IPv4 → MAC | Local link | Broadcast request, unicast reply |
| **NDP (NS/NA)** | L2.5 | IPv6 → MAC | Local link | Multicast solicitation, unicast advertisement |
| **Inverse ARP** | L2.5 | MAC → IPv4 | Local link | Used in Frame Relay/ATM |
| **DHCP** | L7→L3 | MAC → IPv4 config | Local link | Broadcast discover/offer/request/ack |
| **DHCPv6** | L7→L3 | DUID → IPv6 config | Local link | Solicit/advertise/request/reply |
| **mDNS** | L7 | Local name → IP | Link-local | Multicast 224.0.0.251:5353 |
| **LLMNR** | L7 | Local name → IP | Link-local | Multicast 224.0.0.252:5355 |

---

## 🔌 Layer 4: Port Numbers (Transport Addressing)

### Port Ranges (RFC 6335)
| Range | Name | Assignment | Examples |
|-------|------|------------|----------|
| **0** | Reserved | — | Not usable |
| **1–1023** | **Well-Known / System** | IANA | HTTP=80, HTTPS=443, SSH=22, DNS=53, SMTP=25, NTP=123 |
| **1024–49151** | **Registered / User** | IANA | PostgreSQL=5432, MySQL=3306, Redis=6379, Kubernetes=6443 |
| **49152–65535** | **Dynamic / Ephemeral** | OS Kernel | Client-side source ports |

### Port Usage Patterns
```mermaid
flowchart LR
    subgraph Client
        C1[Ephemeral Port<br/>e.g., 54321]
    end
    subgraph Server
        S1[Well-Known Port<br/>e.g., 443]
    end
    C1 -->|Src=54321, Dst=443| S1
    S1 -->|Src=443, Dst=54321| C1
```

**Key Points:**
- **5-tuple** identifies a flow: `(Proto, Src IP, Dst IP, Src Port, Dst Port)`
- Server **listens** on well-known port; client **binds** ephemeral port
- NAT rewrites `(Src IP, Src Port)` → `(Public IP, New Port)`
- **Port exhaustion**: ~64K per IP; solved by NAT, IPv6, or connection reuse

### Common Well-Known Ports
| Port | Protocol | Service |
|------|----------|---------|
| 20/21 | TCP | FTP Data/Control |
| 22 | TCP | SSH |
| 23 | TCP | Telnet (insecure) |
| 25 | TCP | SMTP |
| 53 | UDP/TCP | DNS |
| 67/68 | UDP | DHCP Server/Client |
| 69 | UDP | TFTP |
| 80 | TCP | HTTP |
| 110 | TCP | POP3 |
| 123 | UDP | NTP |
| 143 | TCP | IMAP |
| 161/162 | UDP | SNMP Agent/Trap |
| 389 | TCP | LDAP |
| 443 | TCP | HTTPS |
| 465 | TCP | SMTPS |
| 587 | TCP | SMTP Submission |
| 636 | TCP | LDAPS |
| 993 | TCP | IMAPS |
| 995 | TCP | POP3S |
| 3306 | TCP | MySQL |
| 5432 | TCP | PostgreSQL |
| 6379 | TCP | Redis |
| 8080 | TCP | HTTP Alt / Proxy |
| 8443 | TCP | HTTPS Alt |

---

## 🌐 Layer 3: IP Addressing (IPv4 & IPv6)

### IPv4 (32-bit, ~4.3B addresses)
```
Format: 4 octets (dotted decimal)     192.0.2.1
Binary:  11000000 00000000 00000010 00000001
```

| Class | Range | Prefix | Hosts | Use |
|-------|-------|--------|-------|-----|
| **A** | 1.0.0.0 – 126.255.255.255 | /8 | 16.7M | Large orgs (exhausted) |
| **B** | 128.0.0.0 – 191.255.255.255 | /16 | 65K | Medium orgs (exhausted) |
| **C** | 192.0.0.0 – 223.255.255.255 | /24 | 254 | Small orgs (exhausted) |
| **D** | 224.0.0.0 – 239.255.255.255 | — | — | Multicast |
| **E** | 240.0.0.0 – 255.255.255.255 | — | — | Reserved/Experimental |

**CIDR (Classless Inter-Domain Routing):** `/prefix-length` notation
- `192.0.2.0/24` = 256 addresses (254 usable)
- `10.0.0.0/8` = 16.7M addresses
- `172.16.0.0/12` = 1M addresses (RFC 1918 private)

### Special IPv4 Addresses
| Address | Purpose |
|---------|---------|
| `0.0.0.0` | Default route / "any" address |
| `127.0.0.0/8` | Loopback (localhost = 127.0.0.1) |
| `169.254.0.0/16` | Link-local (APIPA) |
| `224.0.0.0/24` | Link-local multicast (OSPF, VRRP, etc.) |
| `255.255.255.255` | Limited broadcast |
| `10.0.0.0/8` | Private (RFC 1918) |
| `172.16.0.0/12` | Private (RFC 1918) |
| `192.168.0.0/16` | Private (RFC 1918) |
| `100.64.0.0/10` | CGNAT (RFC 6598) |

### IPv6 (128-bit, 3.4×10³⁸ addresses)
```
Format: 8 hextets (colon-separated)   2001:0db8:0000:0000:0000:ff00:0042:8329
Compressed:                           2001:db8::ff00:42:8329
```

| Prefix | Range | Purpose |
|--------|-------|---------|
| `::/128` | `::` | Unspecified (like 0.0.0.0) |
| `::1/128` | `::1` | Loopback |
| `fe80::/10` | `fe80::/10` | Link-local (mandatory on every interface) |
| `fc00::/7` | `fc00::/7` | Unique Local (ULA, like RFC 1918) |
| `2000::/3` | `2000::` – `3fff:ffff:...` | Global Unicast (public Internet) |
| `ff00::/8` | `ff00::/8` | Multicast |
| `2001:db8::/32` | Documentation (RFC 3849) |
| `2001:10::/28` | ORCHID (Overlay Routable Cryptographic Hash Identifiers) |
| `2001:20::/28` | ORCHIDv2 |

### IPv6 Address Types
| Type | Scope | Assignment |
|------|-------|------------|
| **Global Unicast** | Internet | ISP → Org → Subnet (/64) |
| **Link-Local** | Single link | Auto: `fe80::` + EUI-64 or random |
| **Unique Local (ULA)** | Site/Org | Random /48 prefix (`fc00::/7`) |
| **Multicast** | Group | `ff00::/8` + flags + scope + group ID |
| **Anycast** | Nearest | Assigned from unicast space |

### IPv6 Interface Identifier (64 bits)
| Method | Description | Privacy |
|--------|-------------|---------|
| **EUI-64** | MAC → insert `ff:fe` + flip U/L bit | ❌ Tracks hardware |
| **Stable Privacy (RFC 7217)** | Hash(prefix, MAC, secret, counter) | ✅ Per-network stable |
| **Temporary (RFC 4941)** | Random, rotates periodically | ✅ Best for clients |
| **Manual** | Admin configured | ✅ For servers |

---

## 🔗 Layer 2: MAC Addressing (Data Link)

### MAC Address Format (EUI-48 / MAC-48)
```
aa:bb:cc:dd:ee:ff
│   │   │
│   │   └── Extension Identifier (24 bits, vendor-assigned)
│   └─────── OUI (Organizationally Unique Identifier, 24 bits, IEEE-assigned)
└─────────── Universal/Local (U/L) bit: 0=Global, 1=Local
             Individual/Group (I/G) bit: 0=Unicast, 1=Multicast
```

### Special MAC Addresses
| Address | Purpose |
|---------|---------|
| `ff:ff:ff:ff:ff:ff` | Broadcast (all hosts on link) |
| `01:00:5e:00:00:00/01:00:5e:7f:ff:ff` | IPv4 Multicast (23 bits mapped) |
| `33:33:00:00:00:00/33:33:ff:ff:ff:ff` | IPv6 Multicast (32 bits mapped) |
| `01:80:c2:00:00:00` | STP/BPDU (802.1D) |
| `01:80:c2:00:00:0e` | LLDP |
| `01:80:c2:00:00:10` | 802.1X (EAPOL) |

### MAC Address Types
| Type | U/L Bit | I/G Bit | Use Case |
|------|---------|---------|----------|
| **Burned-In (BIA)** | 0 (Global) | 0 (Unicast) | Factory-assigned NIC address |
| **Locally Administered (LAA)** | 1 (Local) | 0 (Unicast) | Virtualization, containers, randomization |
| **Multicast** | 0/1 | 1 (Group) | Group communication |
| **Broadcast** | 1 | 1 | All hosts |

### MAC Address Randomization (Privacy)
- **Wi-Fi Probe Requests**: Random MAC per scan (iOS 14+, Android 10+, Windows 10+)
- **Wi-Fi Association**: Stable random per SSID (or per connection)
- **Ethernet**: Rarely randomized (server/desktop), but containers/VMs use LAA

---

## 🔀 Addressing in Tunnels & Overlays

```mermaid
flowchart LR
    subgraph "Inner Packet (Original)"
        I_L3[Src IP: 10.1.1.1<br/>Dst IP: 10.2.2.2]
        I_L4[TCP: 54321 → 443]
    end
    
    subgraph "Outer Packet (Tunnel)"
        O_L3[Src IP: 203.0.113.10<br/>Dst IP: 198.51.100.5]
        O_L4[UDP: 4789 (VXLAN) / 51820 (WireGuard)]
    end
    
    I_L3 -->|Encapsulated| O_L3
    I_L4 -->|Payload| O_L4
```

| Tunnel Type | Outer L3 | Outer L4 | Inner Payload | Address Mapping |
|-------------|----------|----------|---------------|-----------------|
| **IP-in-IP** | IPv4 | Proto=4 | IPv4 Packet | Static/configured |
| **GRE** | IPv4 | Proto=47 | Any L3 | Static/configured |
| **IPsec Tunnel** | IPv4 | Proto=50 (ESP) | IPv4 Packet | IKE-negotiated |
| **VXLAN** | IPv4/IPv6 | UDP 4789 | Ethernet Frame | VTEP IP ↔ VNI mapping |
| **Geneve** | IPv4/IPv6 | UDP 6081 | Ethernet Frame | VTEP IP ↔ VNI mapping |
| **WireGuard** | IPv4/IPv6 | UDP 51820 | IP Packet | Peer public key ↔ AllowedIPs |
| **MPLS** | Labels (L2.5) | — | IP Packet | LSR label swap |

**Key Insight:** Tunnels create **address domains** — inner addresses only meaningful within tunnel endpoints.

---

## 📋 Address Allocation Authorities

| Layer | Address Type | Global Authority | Regional/Local |
|-------|--------------|------------------|----------------|
| **L3 (IPv4)** | IP Address | **IANA** | **RIRs** (ARIN, RIPE, APNIC, LACNIC, AFRINIC) → ISPs → Orgs |
| **L3 (IPv6)** | IP Address | **IANA** | **RIRs** → ISPs → Orgs (/32 min allocation) |
| **L2** | MAC (OUI) | **IEEE Registration Authority** | Vendors (24-bit OUI + 24-bit extension) |
| **L4** | Port Numbers | **IANA** | OS kernels (ephemeral range) |
| **L7** | Domain Names | **ICANN** | Registrars → Domain owners |
| **L7** | URI Schemes | **IANA** | Standards bodies |
| **L7** | MIME Types | **IANA** | Standards bodies |
| **L1** | Radio Spectrum | **ITU-R** | National regulators (FCC, Ofcom, etc.) |

---

## ✅ Self-Check Questions

1. **Map**: Which layer uses: 16-bit port, 32-bit IPv4, 128-bit IPv6, 48-bit MAC, variable URI?
2. **Scope**: Classify each as Global / Link-Local / Host-Local: IPv4 public, IPv6 link-local, TCP port, MAC, fe80::/10.
3. **Resolve**: Trace `curl https://example.com` from name to MAC — list each resolution step and protocol.
4. **NAT**: How does NAT affect the 5-tuple? What does it rewrite?
5. **IPv6**: Why does every IPv6 interface have a link-local address? How is it formed?
6. **Privacy**: Compare EUI-64 vs RFC 7217 vs RFC 4941 for IPv6 IID generation.

---

## 🔗 Related Topics & Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| [OSI Reference Model](../01-osi-reference-model/README.md) | 02 | Layer addressing overview |
| [TCP/IP Model](../02-tcp-ip-model/README.md) | 02 | TCP/IP layer addressing |
| [Layer Responsibilities Mapping](../03-layer-responsibilities-mapping/README.md) | 02 | Addressing as layer responsibility |
| [Data Units (PDU/SDU)](../05-data-units/README.md) | 02 | Address fields in PDUs |
| [Multiplexing/Demultiplexing](../07-multiplexing-demultiplexing/README.md) | 02 | How addresses demultiplex |
| [Protocol Data Units](../08-protocol-data-units/README.md) | 02 | Address field structures |
| [Data Link Layer](../../04-data-link-layer/README.md) | 04 | **MAC addressing, ARP, NDP detail** |
| [Network Layer (IP)](../../05-network-layer/README.md) | 05 | **IPv4/IPv6 addressing, subnetting, CIDR detail** |
| [Transport Layer (TCP/UDP)](../../07-transport-layer/README.md) | 07 | **Port numbers, sockets, 5-tuple detail** |
| [Application Layer Protocols](../../08-application-layer/README.md) | 08 | **DNS, DHCP, URI schemes detail** |

---

## 📖 Key References

| Reference | Link |
|-----------|------|
| RFC 791 | [IPv4 Addressing](https://www.rfc-editor.org/rfc/rfc791) |
| RFC 4291 | [IPv6 Addressing Architecture](https://www.rfc-editor.org/rfc/rfc4291) |
| RFC 4861 | [IPv6 NDP](https://www.rfc-editor.org/rfc/rfc4861) |
| RFC 826 | [ARP](https://www.rfc-editor.org/rfc/rfc826) |
| RFC 6335 | [Port Number Registry](https://www.rfc-editor.org/rfc/rfc6335) |
| RFC 7042 | [IANA Port Assignments](https://www.rfc-editor.org/rfc/rfc7042) |
| IEEE 802 | [MAC Addressing (OUI)](https://standards.ieee.org/products-programs/regauth/) |
| RFC 3986 | [URI Syntax](https://www.rfc-editor.org/rfc/rfc3986) |

---

## 🧭 Navigation

| Previous | Next |
|----------|------|
| [05. Data Units (PDU/SDU)](../05-data-units/README.md) | [07. Multiplexing & Demultiplexing](../07-multiplexing-demultiplexing/README.md) |