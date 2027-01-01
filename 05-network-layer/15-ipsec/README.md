[Home](../../README.md) > [Module 05](../README.md) > IPsec

# IPsec (Internet Protocol Security)

**IPsec** provides **authentication, integrity, confidentiality** at the network layer (L3). Operates **below transport**, securing all upper-layer protocols transparently.

---

## IPsec Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Application                               │
├─────────────────────────────────────────────────────────────┤
│                    Transport (TCP/UDP)                       │
├─────────────────────────────────────────────────────────────┤
│                         IPsec                                │
│  ┌──────────────────┐  ┌─────────────────────────────────┐  │
│  │      AH          │  │            ESP                  │  │
│  │ (Authentication) │  │ (Encryption + Auth)             │  │
│  └──────────────────┘  └─────────────────────────────────┘  │
├─────────────────────────────────────────────────────────────┤
│                         IP (v4/v6)                           │
└─────────────────────────────────────────────────────────────┘
```

---

## Two Protocols

### AH (Authentication Header) — Protocol 51

**Authenticity + Integrity** (no encryption).

```
IPv4:  [IP Hdr] [AH] [TCP/UDP] [Data]
IPv6:  [IPv6 Hdr] [Ext Hdrs] [AH] [Upper Layer]
```

**AH protects**: Immutable IP fields + AH header + Upper-layer data
**AH does NOT protect**: Mutable IP fields (TTL, TOS, Checksum, Flags, Fragment Offset)

### ESP (Encapsulating Security Payload) — Protocol 50

**Confidentiality + Integrity + Authenticity** (encryption + auth).

```
Transport Mode:  [IP Hdr] [ESP Hdr] [TCP/UDP] [Data] [ESP Trlr] [ESP Auth]
Tunnel Mode:     [New IP Hdr] [ESP Hdr] [Orig IP Hdr] [TCP/UDP] [Data] [ESP Trlr] [ESP Auth]
```

**ESP protects**: ESP Header + Payload + ESP Trailer
**ESP does NOT protect**: Outer IP header (in tunnel mode)

---

## Modes

| Mode | Scope | Use Case | Overhead |
|------|-------|----------|----------|
| **Transport** | End-to-end (host-to-host) | Protect upper-layer payload | ~36-56 bytes |
| **Tunnel** | Gateway-to-gateway, host-to-gateway | Site-to-site VPN, remote access | +20 (IPv4) / +40 (IPv6) bytes |

### Transport Mode

```
Original:        [IP] [TCP] [Data]
Transport Mode:  [IP] [ESP] [TCP] [Data] [Pad] [PadLen] [NextHdr] [Auth]
```

- Original IP header **preserved** (src/dst = actual hosts)
- ESP inserted **after** IP header (before transport)
- **Hosts must support IPsec**

### Tunnel Mode

```
Original:        [IP] [TCP] [Data]
Tunnel Mode:     [New IP] [ESP] [Orig IP] [TCP] [Data] [Pad] [PadLen] [NextHdr] [Auth]
```

- Entire original packet **encapsulated**
- New IP header: src/dst = **gateways**
- **Gateways do IPsec**, hosts unaware
- Used for **site-to-site VPN**, **remote access**

---

## Security Associations (SA)

**Unidirectional** logical connection defining security parameters.

```
SA = (SPI, Destination IP, Security Protocol)
```

| Parameter | Description |
|-----------|-------------|
| **SPI** (Security Parameter Index) | 32-bit ID, distinguishes SAs to same peer |
| **Destination IP** | Endpoint of SA |
| **Protocol** | AH (51) or ESP (50) |
| **Encryption Algorithm** | AES-GCM, AES-CBC, ChaCha20-Poly1305, NULL |
| **Integrity Algorithm** | HMAC-SHA256, HMAC-SHA384, AES-GMAC, NULL |
| **Keys** | Encryption key, Integrity key (or combined for AEAD) |
| **Lifetime** | Time (seconds) or byte count |
| **Mode** | Transport / Tunnel |
| **Replay Window** | Anti-replay (default 64 packets) |

**Bidirectional traffic = 2 SAs** (one each direction).

---

## SA Database (SAD) & Policy Database (SPD)

### SAD (Security Association Database)
```
SPI    │ Dst IP     │ Proto │ Algos          │ Keys        │ Lifetime
0x1a2b │ 203.0.113.5│ ESP   │ AES-GCM-256    │ k_enc, k_auth│ 3600s
```

### SPD (Security Policy Database)
```
Selector                    │ Action
src=10.0.0.0/8, dst=192.168.0.0/16, any │ PROTECT (SA: 0x1a2b)
src=10.0.0.0/8, dst=any, any            │ BYPASS (local traffic)
any, any, any                           │ DISCARD (default deny)
```

**Packet flow:**
1. Match SPD (selector: src/dst IP, protocol, ports)
2. If PROTECT → Lookup SAD by SPI
3. Apply AH/ESP
4. If BYPASS → Forward without IPsec
5. If DISCARD → Drop

---

## IKEv2 (Internet Key Exchange v2) — RFC 7296

**Automated SA negotiation & key management.**

### Phase 1: IKE_SA (ISAKMP SA)
```
Initiator                          Responder
   │                                  │
   ├─ IKE_SA_INIT (DH, nonces) ─────▶│
   │  SA, KE, Ni                      │
   │                                  │
   │◀─ IKE_SA_INIT ──────────────────┤
   │  SA, KE, Nr, [CERTREQ]           │
   │                                  │
   ├─ IKE_AUTH (auth, identities) ──▶│
   │  IDi, AUTH, SA, TSi, TSr, [CERT]│
   │                                  │
   │◀─ IKE_AUTH ─────────────────────┤
   │  IDr, AUTH, SA, TSi, TSr, [CERT]│
   │                                  │
   ▼         IKE_SA ESTABLISHED        ▼
```

### Phase 2: CHILD_SA (IPsec SA)
```
   ├─ CREATE_CHILD_SA ──────────────▶│
   │  SA, Ni, TSi, TSr                │
   │                                  │
   │◀─ CREATE_CHILD_SA ──────────────┤
   │  SA, Nr, TSi, TSr                │
   │                                  │
   ▼         IPsec SAs ESTABLISHED    ▼
```

**TSi / TSr** = Traffic Selectors (what traffic this SA protects)

---

## Cryptographic Algorithms (Modern Recommendations)

### Encryption (ESP)
| Algorithm | Key Size | Mode | Status |
|-----------|----------|------|--------|
| **AES-GCM** | 128/192/256 | AEAD | **Preferred** |
| **ChaCha20-Poly1305** | 256 | AEAD | Preferred (ARM, no AES-NI) |
| AES-CBC | 128/192/256 | CBC + HMAC | Legacy |
| NULL | — | — | Auth only (AH-like) |

### Integrity / Authentication
| Algorithm | Use With | Status |
|-----------|----------|--------|
| **AES-GMAC** | AES-CBC | AEAD alternative |
| **HMAC-SHA-256/384/512** | AES-CBC | Standard |
| **AES-CCM** | — | AEAD (constrained) |
| **NULL** | AES-GCM/CCM | Built-in |

### Key Exchange (IKEv2)
| Algorithm | Group | Status |
|-----------|-------|--------|
| **ECDH** | P-256 (19), P-384 (20), P-521 (21) | **Preferred** |
| **DH** | Group 14 (2048), 15 (3072), 16 (4096) | Acceptable |
| **Curve25519** | 31 | Modern |

---

## Anti-Replay Protection

**Sliding window** (default 64 packets):

```
Receiver window: [Base] ──────────────── [Base+63]
                    │
          Received: │  ✓  ✓  ✗  ✓  ✓  ✓  ✗  ✓
                    ▼
          Packets with sequence < Base → DROP
          Packets > Base+63 → Accept, slide window
          Packets in window, not seen → Accept, mark
          Packets in window, already seen → DROP (replay)
```

---

## NAT Traversal (NAT-T) — RFC 3947

**ESP has no ports** → NAT can't map multiple ESP flows.

**Solution**: Encapsulate ESP in **UDP/4500**.

```
Original ESP:    [IP] [ESP] [Data]
NAT-T:           [IP] [UDP:4500] [ESP] [Data]
```

**Detection**: IKEv2 exchanges NAT-D payloads (hash of IP:port). If mismatch → NAT detected → switch to UDP/4500.

**Keepalives**: UDP keepalive (every 10-30s) to keep NAT mapping alive.

---

## IPsec & IPv6

| Aspect | IPv4 | IPv6 |
|--------|------|------|
| AH | Protocol 51 | Next Header 51 |
| ESP | Protocol 50 | Next Header 50 |
| Tunnel Mode | New IPv4 header | New IPv6 header |
| NAT-T | UDP/4500 | Rarely needed (no NAT) |
| Header Placement | After IP, before transport | After hop-by-hop, routing, fragment; before dest options |

**IPv6 advantage**: No NAT → no NAT-T needed. Flow Label can identify SA.

---

## Common Deployment Scenarios

| Scenario | Mode | Topology |
|----------|------|----------|
| **Site-to-Site VPN** | Tunnel | Gateway ↔ Gateway |
| **Remote Access** | Tunnel | Client ↔ Gateway |
| **Host-to-Host** | Transport | Server ↔ Server |
| **Overlay (VXLAN+IPsec)** | Tunnel | VTEP ↔ VTEP |
| **Mobile IP** | Tunnel | HA ↔ FA |

---

## Related Topics

- [IPv6 Header](10-ipv6-header-extension-headers/README.md) — AH/ESP as extension headers
- [IPv6 Transition](14-ipv6-transition-mechanisms/README.md) — IPsec in translation
- [NAT & PAT](13-nat-pat/README.md) — NAT-T, UDP encapsulation
- [Module 09: Security](../09-network-security/README.md) — TLS (L4), MACsec (L2), WireGuard (L3 alternative)
- [Module 14: Cloud](../14-virtualization-and-cloud-networking/README.md) — Cloud VPN (AWS Site-to-Site, Azure VPN, GCP Cloud VPN)
- [Module 13: Troubleshooting](../13-network-management-and-troubleshooting/README.md) — `strongswan`, `libreswan`, `ip xfrm`, `tcpdump -n esp`

---

**Previous:** [IPv6 Transition Mechanisms](14-ipv6-transition-mechanisms/README.md) | **Next:** [Multicast](16-multicast/README.md)