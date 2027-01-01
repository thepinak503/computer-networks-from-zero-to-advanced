# 06. VPNs — IPsec, SSL/TLS, WireGuard

> **Navigation:** [Home](../../../README.md) > [Module 09](../README.md) > **VPNs**

---

## 🎯 Learning Objectives

- [ ] Compare IPsec (site-to-site), SSL/TLS VPN (remote access), and WireGuard (modern)
- [ ] Explain IPsec architecture: AH, ESP, IKEv2, SA, SPD/PAD
- [ ] Configure WireGuard with roaming, split tunneling, and high availability
- [ ] Design VPN topologies: hub-spoke, full mesh, cloud transit
- [ ] Troubleshoot MTU, NAT traversal, and routing over VPN

---

## 🔐 VPN Classification

| Type | Layer | Protocol | Use Case | Examples |
|------|-------|----------|----------|----------|
| **Site-to-Site** | L3 (Network) | IPsec | Connect offices, cloud VPCs | Cisco, FortiGate, AWS VPN, Azure VPN Gateway |
| **Remote Access** | L3/L4 | SSL/TLS (OpenVPN, AnyConnect, GlobalProtect) | User-to-network | Corporate laptops, contractors |
| **Modern** | L3 | WireGuard (Noise protocol) | Both site-to-site & remote access | Tailscale, Netmaker, WireGuard native |
| **Overlay** | L2 | L2TP/IPsec, VXLAN/IPsec | Legacy, broadcast needed | Legacy migrations |
| **Cloud-Native** | L3/L7 | Cloud provider managed | VPC-to-VPC, hybrid | AWS Transit Gateway, GCP HA VPN, Azure Virtual WAN |

---

## 🏗️ IPsec Architecture (RFC 4301/4303/4306/7296)

### Protocols

| Protocol | IP Protocol | Purpose | Authentication | Encryption |
|----------|-------------|---------|----------------|------------|
| **AH** (Authentication Header) | 51 | Integrity + anti-replay | HMAC-SHA256/384/512 | ❌ None |
| **ESP** (Encapsulating Security Payload) | 50 | Confidentiality + integrity + anti-replay | HMAC-SHA256/384/512 (or AEAD) | AES-GCM, ChaCha20-Poly1305, AES-CBC+HMAC |

> **Modern IPsec**: Use **ESP with AEAD** (AES-GCM / ChaCha20-Poly1305). AH is deprecated (no encryption, NAT issues).

### Modes

| Mode | Header Placement | Use Case |
|------|------------------|----------|
| **Transport** | Between IP header and payload | Host-to-host, end-to-end |
| **Tunnel** | New outer IP header encapsulates original | Gateway-to-gateway (site-to-site) |

```mermaid
graph LR
    subgraph "Transport Mode"
        IP1[Original IP Header]
        ESP[ESP Header]
        Payload[Payload]
        ESPT[ESP Trailer + Auth]
        IP1 --> ESP --> Payload --> ESPT
    end
    
    subgraph "Tunnel Mode"
        OIP[Outer IP Header\nSrc: GW1, Dst: GW2]
        ESP[ESP Header]
        IP2[Original IP Header\nSrc: Host1, Dst: Host2]
        Payload[Payload]
        ESPT[ESP Trailer + Auth]
        OIP --> ESP --> IP2 --> Payload --> ESPT
    end
    
    style ESP fill:#e3f2fd
    style OIP fill:#fff3e0
```

### Security Associations (SA) & Databases

| Database | Purpose | Contents |
|----------|---------|----------|
| **SPD** (Security Policy Database) | What traffic to protect | Selector: (src/dst IP, port, protocol), Action: PROTECT/BYPASS/DISCARD |
| **PAD** (Peer Authorization Database) | IKE parameters per peer | Auth method, ID, cert, PSK, algorithms |
| **SAD** (Security Association Database) | Active SAs for packet processing | SPI, keys, algorithms, sequence numbers, lifetime |

### IKEv2 (RFC 7296) — Key Exchange

```mermaid
sequenceDiagram
    participant I as Initiator
    participant R as Responder
    
    Note over I,R: IKE_SA_INIT (DH, Nonce, Algo Proposal)
    I->>R: HDR, SAi1, KEi, Ni
    R->>I: HDR, SAr1, KEr, Nr, [CERTREQ]
    
    Note over I,R: IKE_AUTH (Auth, ID, Cert, Child SA)
    I->>R: HDR, SK {IDi, CERT, AUTH, SAi2, TSi, TSr}
    R->>I: HDR, SK {IDr, CERT, AUTH, SAr2, TSi, TSr}
    
    Note over I,R: CREATE_CHILD_SA (Rekey, New Child SA)
    I->>R: HDR, SK {SA, Ni, TSi, TSr}
    R->>I: HDR, SK {SA, Nr, TSi, TSr}
    
    Note right of I: IKE_SA = Control Plane (bidirectional)
    Note right of I: CHILD_SA = Data Plane (unidirectional, pair for bidirectional)
```

| Exchange | Purpose | Messages |
|----------|---------|----------|
| **IKE_SA_INIT** | DH key exchange, algorithm negotiation | 2 |
| **IKE_AUTH** | Mutual authentication, first Child SA | 2 |
| **CREATE_CHILD_SA** | Rekey, additional Child SAs | 2 |
| **INFORMATIONAL** | Delete, notify, configuration | Variable |

### NAT Traversal (RFC 3947/4306)

- **Problem**: ESP (protocol 50) has no ports → NAT can't map multiple hosts
- **Solution**: Encapsulate ESP in UDP/4500 (NAT-T)
- **Detection**: NAT-D payloads in IKE_SA_INIT
- **Keepalives**: UDP/4500 every 10-20s to keep NAT mapping alive

---

## 🔒 SSL/TLS VPN (Remote Access)

| Solution | Protocol | Client | Features |
|----------|----------|--------|----------|
| **OpenVPN** | Custom TLS over UDP/TCP | OpenVPN Connect | Mature, flexible, TAP/TUN, username+cert |
| **Cisco AnyConnect** | DTLS (UDP) + TLS (TCP) | AnyConnect | Posture, split tunnel, auto-reconnect |
| **Palo Alto GlobalProtect** | TLS/SSL | GlobalProtect | HIP, SAML, always-on |
| **FortiClient** | SSL/TLS | FortiClient | EMS integration, ZTNA |
| **Pritunl / Access Server** | OpenVPN-based | OpenVPN Connect | Self-hosted, SSO, MFA |

### SSL VPN Flow (Simplified)

```mermaid
sequenceDiagram
    participant User
    participant Portal[VPN Portal\nWeb Auth]
    participant GW[VPN Gateway]
    participant IdP[Identity Provider\nSAML/OIDC]
    
    User->>Portal: HTTPS Login
    Portal->>IdP: SAML/OIDC Redirect
    IdP->>Portal: Assertion / Token
    Portal->>User: Signed JWT / Session Cookie
    User->>GW: TLS/DTLS Tunnel (cert or token auth)
    GW->>GW: Posture Check (HIP)
    GW->>User: Virtual IP, Routes, DNS, Split Tunnel Config
    User->>Corporate: Tunneled Traffic
```

### Split Tunneling

| Mode | Description | Security | Performance |
|------|-------------|----------|-------------|
| **Full Tunnel** | All traffic via VPN | ✅ High | ❌ Latency, bandwidth |
| **Split Tunnel** | Only corporate routes via VPN | ⚠️ Leak risk | ✅ Direct Internet |
| **Inverse Split** | All except excluded via VPN | ✅ High | ⚠️ Maintenance |

> **Best Practice**: Default full tunnel. Split tunnel only with strict egress controls (cloud proxy, DNS filtering) on endpoint.

---

## ⚡ WireGuard — Modern VPN (RFC 8446, Noise_IK)

### Why WireGuard?

| Feature | Benefit |
|---------|---------|
| **~4,000 lines of code** | Auditable, minimal attack surface |
| **Noise_IK handshake** | 1-RTT, forward secrecy, identity hiding |
| **ChaCha20-Poly1305** | Fast, constant-time, no AES-NI needed |
| **Curve25519** | ECDH key agreement, 128-bit security |
| **BLAKE2s** | Hashing, keyed for MAC |
| **HKDF** | Key derivation |
| **Roaming built-in** | Seamless IP change (mobile) |
| **No connection state** | Stateless, resistant to DoS |

### WireGuard Packet Flow

```mermaid
graph LR
    subgraph "WireGuard Interface (wg0)"
        Key[Static Key Pair\nPrivate + Public]
        Peer[Peer Config\nPublic Key, AllowedIPs, Endpoint, Keepalive]
    end
    
    Out[Outgoing Packet] --> Lookup{Match AllowedIPs?}
    Lookup -->|Yes| Encrypt[Encrypt with Peer Public Key\nChaCha20-Poly1305]
    Encrypt --> Send[Send UDP to Peer Endpoint]
    Lookup -->|No| Route[Normal Routing]
    
    Recv[Incoming UDP Packet] --> Verify[Verify MAC\nDecrypt with Private Key]
    Verify -->|Valid| Decapsulate[Decapsulate Inner Packet]
    Decapsulate --> Route2[Route via AllowedIPs]
    Verify -->|Invalid| Drop[Silent Drop]
    
    style Encrypt fill:#e3f2fd
    style Verify fill:#e8f5e9
```

### WireGuard Configuration Example

```ini
# Server (wg0.conf)
[Interface]
PrivateKey = SERVER_PRIVATE_KEY
Address = 10.10.0.1/24, fd00:10:10::1/64
ListenPort = 51820
PostUp = iptables -A FORWARD -i wg0 -j ACCEPT; iptables -t nat -A POSTROUTING -o eth0 -j MASQUERADE
PostDown = iptables -D FORWARD -i wg0 -j ACCEPT; iptables -t nat -D POSTROUTING -o eth0 -j MASQUERADE

# Client 1
[Peer]
PublicKey = CLIENT1_PUBLIC_KEY
AllowedIPs = 10.10.0.2/32, fd00:10:10::2/128
PersistentKeepalive = 25

# Client 2
[Peer]
PublicKey = CLIENT2_PUBLIC_KEY
AllowedIPs = 10.10.0.3/32, fd00:10:10::3/128
PersistentKeepalive = 25
```

### Key Concepts

| Concept | Description |
|---------|-------------|
| **AllowedIPs** | Routing table + ACL combined. Traffic to these IPs enters tunnel. Source IP must match for inbound. |
| **PersistentKeepalive** | Send keepalive every N seconds (NAT traversal for mobile clients) |
| **Endpoint** | Peer's current UDP IP:port. Updated automatically on receive (roaming). |
| **Pre-shared Key (PSK)** | Optional post-quantum resistance (BLAKE2s keyed) |

---

## 🌐 VPN Topologies

| Topology | Description | Scaling | Use Case |
|----------|-------------|---------|----------|
| **Hub-Spoke** | All spokes connect to hub | Hub bottleneck | Simple, central inspection |
| **Full Mesh** | Every site connects to every other | O(n²) tunnels | Low latency, direct paths |
| **Partial Mesh** | Hub + selective spoke-to-spoke | Balanced | Critical paths direct |
| **Cloud Transit** | Cloud gateway (TGW, Virtual WAN) as hub | Scales to 1000s | Hybrid cloud, SD-WAN |
| **WireGuard Mesh** | Dynamic mesh (Tailscale, Netmaker, Nebula) | Automatic | Modern, zero-config |

### Cloud Transit Gateway Example (AWS)

```mermaid
graph TB
    OnPrem1[On-Prem Site 1] --> TGW[AWS Transit Gateway]
    OnPrem2[On-Prem Site 2] --> TGW
    VPC1[VPC A\n10.1.0.0/16] --> TGW
    VPC2[VPC B\n10.2.0.0/16] --> TGW
    VPC3[VPC C\n10.3.0.0/16] --> TGW
    DGW[Direct Connect Gateway] --> TGW
    TGW --> RouteTable[TGW Route Tables\nSegmentation]
    
    style TGW fill:#fff3e0
    style RouteTable fill:#e3f2fd
```

---

## 🛠️ Troubleshooting Common Issues

| Issue | Cause | Fix |
|-------|-------|-----|
| **MTU Blackhole** | ESP overhead (60-80 bytes) + DF bit | Set MTU 1300-1400 on tunnel, enable MSS clamping |
| **NAT Traversal Fail** | UDP/4500 blocked, no keepalive | Open UDP 500/4500, enable PersistentKeepalive (WG) / NAT-T (IPsec) |
| **Route Overlap** | Same subnet on both sides | Renumber, or use NAT (1:1, source NAT) |
| **Asymmetric Routing** | Return path different | Ensure SPD/PAD symmetric, policy-based routing |
| **Rekey Storm** | Short lifetimes, many SAs | Increase lifetime (8h/24h), stagger rekeys |
| **DPD/Keepalive Timeout** | Firewall drops idle UDP | Increase DPD interval, enable keepalives |

---

## ✅ Self-Check Questions

1. **Recall**: What are the two IPsec protocols? Which provides encryption?
2. **Explain**: Why does IPsec ESP have issues with NAT? How does NAT-T solve it?
3. **Compare**: IPsec vs WireGuard for site-to-site VPN. Consider performance, auditability, NAT traversal.
4. **Apply**: Configure WireGuard for a road-warrior laptop that roams between Wi-Fi and cellular. What settings are critical?
5. **Design**: Connect 3 on-prem sites and 5 AWS VPCs. Sketch the topology (hub-spoke vs full mesh vs Transit Gateway).
6. **Troubleshoot**: IPsec tunnel comes up but no traffic passes. What SPD/PAD/SAD entries would you check?

---

## 🔗 Related Topics & Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| [IDS/IPS](../05-intrusion-detection-prevention/README.md) | 09 | **Previous topic** — Inspect VPN traffic after decryption |
| [Zero Trust Architecture](../07-zero-trust-architecture/README.md) | 09 | VPN as legacy remote access; ZTNA replaces |
| [IPsec Deep Dive](../../05-network-layer/15-ipsec/README.md) | 05 | **Module 05** — Protocol details, AH/ESP headers |
| [WireGuard in Cloud](../../14-virtualization-and-cloud-networking/07-cloud-networking/README.md) | 14 | Cloud-managed WireGuard (Tailscale, Netmaker) |
| [Transport Layer Security](../../07-transport-layer/README.md) | 07 | DTLS for SSL VPN (AnyConnect, OpenVPN) |
| [Cryptography Foundations](../02-cryptography-foundations/README.md) | 09 | Algorithms: ChaCha20-Poly1305, Curve25519, HKDF |
| [SD-WAN](../../16-advanced-networking/README.md) | 16 | VPN as underlay for SD-WAN overlay |

---

## 📖 Key References

| Reference | Link |
|-----------|------|
| RFC 4301 | [IPsec Architecture](https://www.rfc-editor.org/rfc/rfc4301) |
| RFC 4303 | [ESP](https://www.rfc-editor.org/rfc/rfc4303) |
| RFC 7296 | [IKEv2](https://www.rfc-editor.org/rfc/rfc7296) |
| RFC 3947 | [NAT-T](https://www.rfc-editor.org/rfc/rfc3947) |
| RFC 8446 | [WireGuard Protocol](https://www.rfc-editor.org/rfc/rfc8446) (WireGuard whitepaper) |
| WireGuard.com | [Official Site](https://www.wireguard.com/) |
| NIST SP 800-77 Rev. 1 | [IPsec VPN Guide](https://csrc.nist.gov/publications/detail/sp/800-77/rev-1/final) |
| NIST SP 800-113 | [SSL VPN Guide](https://csrc.nist.gov/publications/detail/sp/800-113/final) |

---

## 🧭 Navigation

| Previous | Next |
|----------|------|
| [05. Intrusion Detection/Prevention](../05-intrusion-detection-prevention/README.md) | [07. Zero Trust Architecture](../07-zero-trust-architecture/README.md) |