[Home](../../README.md) > [Module 05](../README.md) > Network Layer Security

# Network Layer Security

Security mechanisms operating at **Layer 3 (Network)**: IPsec, IPv6 Extension Header filtering, BGPsec, RPKI, SAV, and control-plane hardening.

---

## Threat Model at Layer 3

| Attack Vector | Impact | Examples |
|---------------|--------|----------|
| **IP Spoofing** | Source address forgery | DDoS reflection, bypass ACLs |
| **Route Hijacking** | BGP prefix hijack | YouTube 2008, Amazon 2018 |
| **Route Leaks** | Accidental propagation | Google 2019, Cloudflare 2020 |
| **Man-in-the-Middle** | Intercept/modify traffic | BGP hijack + termination |
| **DoS/Reflection** | Amplification attacks | DNS, NTP, Memcached reflection |
| **Fragmentation Attacks** | Overlap, evasion | Teardrop, Rose, IPv6 fragment |
| **Extension Header Abuse** | Bypass inspection | IPv6 HBH, Routing, Fragment |
| **Control Plane Exhaustion** | CPU/memory exhaustion | BGP flap, ARP/NDP flood |

---

## IPsec (Primary L3 Security)

See [IPsec](15-ipsec/README.md) for full details.

| Feature | Protection |
|---------|------------|
| **AH** | Integrity, authenticity (no encryption) |
| **ESP** | Confidentiality, integrity, authenticity |
| **Transport Mode** | Host-to-host |
| **Tunnel Mode** | Gateway-to-gateway, VPN |
| **IKEv2** | Automated key management |

---

## IPv6 Extension Header Security

### Risks

| Header | Risk | Mitigation |
|--------|------|------------|
| **Hop-by-Hop** | Processed by every router → CPU exhaustion | Drop/rate-limit at edge; RFC 8200 limits |
| **Routing (Type 0)** | Source routing → traffic redirection | **Drop** (deprecated RFC 5095) |
| **Routing (Type 4/SRH)** | Segment Routing → policy bypass | Validate SID list, accept only trusted |
| **Fragment** | Overlap, evasion, reassembly DoS | Strict reassembly, limits, drop atomic fragments |
| **Destination Options** | Large headers → processing delay | Size limits, drop unknown |

### Best Practices (RFC 7045, RFC 8200)

```
Edge Router Policy:
  DROP:   Routing Header Type 0
  LIMIT:  Hop-by-Hop (rate-limit, max 1 per packet)
  LIMIT:  Fragment Header (max fragments per packet, reassembly timeout)
  VALIDATE: Routing Header Type 4 (SRH) — only from trusted domains
  DROP:   Unknown extension headers (configurable)
```

---

## BGP Security

### RPKI (Resource Public Key Infrastructure) — RFC 6480/6482/6810

**Cryptographic validation** of origin AS for prefixes.

```
ROA (Route Origin Authorization):
  Prefix: 192.0.2.0/24
  Max Length: 24
  Origin AS: 64496
  Signature: (by CA)
```

**Validation States:**
| State | Meaning | Action |
|-------|---------|--------|
| **Valid** | ROA matches prefix + origin AS | Prefer |
| **Invalid** | Prefix/AS mismatch or longer than max | **Reject** |
| **NotFound** | No ROA exists | Accept (lower preference) |

**Deployment:**
- **Validators**: Routinator, OctoRPKI, RPKI-Client
- **Routers**: RTR protocol (RFC 8210) to validator
- **Global adoption**: ~40% prefixes covered (2024)

### BGPsec (BGP Security) — RFC 8205

**Path validation** with cryptographic signatures per AS hop.

```
UPDATE: 192.0.2.0/24 → AS64496 → AS64500 → AS64501
         │              │            │
         │           SIG(AS64496)  SIG(AS64500)
         │
         └── Each AS signs (prefix, peer, next_hop)
```

**Status**: Limited deployment (CPU overhead, key management). **RPKI + ASPA** preferred.

### ASPA (Autonomous System Provider Authorization) — RFC 9234

**Lightweight path validation** — authorizes provider-customer relationships.

```
ASPA Object:
  Customer: AS64500
  Providers: [AS64496, AS64501]
  Signature: (by Customer)
```

**Validation**: Path must follow provider→customer→provider (valley-free).

### Route Filtering & Hygiene

| Practice | Implementation |
|----------|----------------|
| **Prefix Filtering** | Accept only expected prefixes (IRR, RPKI, manual) |
| **Max Prefix Limit** | `neighbor X maximum-prefix 1000` |
| **BGP TTL Security** | `neighbor X ttl-security hops 1` (GTSM) |
| **MD5 / TCP-AO** | Session authentication |
| **BFD** | Fast failure detection |
| **Route Dampening** | Suppress flapping routes |

---

## Source Address Validation (SAV)

**Prevent IP spoofing** at network edges.

### uRPF (Unicast Reverse Path Forwarding) — RFC 3704

```
Packet arrives on interface I from source S
If FIB[S] points to I → VALID
Else → DROP
```

| Mode | Behavior |
|------|----------|
| **Strict** | FIB[S] must equal incoming interface |
| **Loose** | FIB[S] exists (any interface) — allows asymmetry |
| **Feasible (VRF)** | Uses FIB + alternate paths (ECMP) |

**Limitation**: Fails with asymmetric routing (strict mode).

### SAVNET / Intra-Domain SAV (IETF SAVNET WG)

**Architecture** for scalable SAV in large networks.

```
SAV Agent (per router) ↔ SAV Controller (central)
  │
  ├─ Collects: Interface → Allowed Prefixes
  ├─ Computes: SAV Rules (per interface)
  └─ Pushes: ACL / uRPF config
```

### Egress Filtering (BCP 38 / RFC 2827)

**ISP edge**: Only allow customer's assigned prefixes.

```
Customer: 192.0.2.0/24
ACL: permit src 192.0.2.0/24
     deny   src any
```

**Ingress Filtering**: Validate at peering/transit.

---

## Control Plane Protection

### CoPP (Control Plane Policing)

**Rate-limit** traffic destined to router CPU.

```
class-map CP_ICMP
  match protocol icmp
class-map CP_BGP
  match access-group name BGP_PEERS
policy-map CP_POLICE
  class CP_ICMP
    police rate 1000 pps
  class CP_BGP
    police rate 5000 pps
  class class-default
    police rate 100 pps
control-plane
  service-policy input CP_POLICE
```

### Infrastructure ACLs (iACL)

**Permit only authorized** management/control traffic to infrastructure IPs.

```
ip access-list extended INFRA_ACL
  permit tcp host 192.0.2.1 host 198.51.100.1 eq bgp
  permit udp host 192.0.2.1 host 198.51.100.1 eq ntp
  permit icmp any any echo-reply
  deny ip any any log
interface GigabitEthernet0/0
  ip access-group INFRA_ACL in
```

### rACL (Receive ACL) / LPTS (Local Packet Transport Services)

**Hardware-enforced** policer for punted packets (Cisco, Juniper, Arista).

---

## DDoS Mitigation at L3

| Technique | Layer | Description |
|-----------|-------|-------------|
| **RTBH** (Remotely Triggered Black Hole) | L3 | BGP announce /32 to null0 (RFC 5635) |
| **FlowSpec** (BGP Flow Specification) | L3/L4 | Distribute ACLs via BGP (RFC 5575) |
| **Anycast Scrubbing** | L3 | Divert to scrubbing centers |
| **Source-Based RTBH** | L3 | Blackhole source prefix |
| **Destination-Based RTBH** | L3 | Blackhole target (last resort) |

### FlowSpec Example

```
FlowSpec Rule:
  Match: dst 203.0.113.10, proto tcp, dst-port 80, tcp-flags syn
  Action: rate-limit 100 Mbps, drop excess
  Encoded as: BGP NLRI (type 1, 2, 3, 4, 5, 6, 7, 8)
```

---

## Network Layer Security Checklist

| Area | Controls |
|------|----------|
| **IPsec** | Encrypt inter-site, remote access; use AES-GCM, IKEv2, NAT-T |
| **IPv6 EH** | Drop RH0, limit HBH, validate SRH, fragment limits |
| **BGP** | RPKI (origin validation), ASPA (path), iACL, GTSM, max-prefix |
| **SAV** | uRPF (loose/feasible), BCP 38 egress, SAVNET for large scale |
| **Control Plane** | CoPP, rACL/LPTS, MD5/TCP-AO, BFD, infrastructure ACLs |
| **DDoS** | RTBH, FlowSpec, anycast scrubbing, upstream collaboration |
| **Monitoring** | NetFlow/IPFIX, BGP monitoring (BMP, RIS, RouteViews), RPKI validation alerts |

---

## Related Topics

- [IPsec](15-ipsec/README.md) — Full IPsec detail
- [IPv6 Header](10-ipv6-header-extension-headers/README.md) — Extension header processing
- [IPv6 Transition](14-ipv6-transition-mechanisms/README.md) — NAT64, translation security
- [Module 06: Routing](../06-routing-protocols/README.md) — BGP, RPKI, BGPsec, FlowSpec
- [Module 09: Security](../09-network-security/README.md) — TLS (L4), MACsec (L2), Zero Trust
- [Module 14: Cloud](../14-virtualization-and-cloud-networking/README.md) — Security groups, NACLs, Cloud Armor, WAF
- [Module 13: Troubleshooting](../13-network-management-and-troubleshooting/README.md) — `bgpq`, `rpki-client`, `flowspec`, `tcpdump` analysis

---

**Previous:** [Anycast & Load Balancing](17-anycast-load-balancing/README.md) | **Module 05 Complete**

---

## Module 05: Quick Reference Index

| # | Topic | Key Concepts |
|---|-------|--------------|
| 01 | Network Layer Functions | Logical addressing, routing, forwarding, fragmentation, ICMP |
| 02 | IPv4 Addressing | 32-bit, CIDR, private (RFC 1918), CGNAT (RFC 6598) |
| 03 | IPv4 Header | 20-60B, ToS/DSCP/ECN, TTL, Protocol, checksum, options |
| 04 | Subnetting/Supernetting | VLSM, CIDR aggregation, /64 IPv6 rule |
| 05 | IP Forwarding & LPM | FIB, trie/TCAM, ECMP, fast/slow path |
| 06 | Fragmentation | IPv4 router frag, IPv6 source-only, PMTUD, DF bit |
| 07 | ICMPv4 | Errors (3,4,5,11,12), info (0,8,9,10,13,14,17,18), ping/traceroute |
| 08 | ARP/RARP | Request/reply, cache states, gratuitous, proxy, spoofing, DAI |
| 09 | IPv6 Addressing | 128-bit, GUA/ULA/LLA, SLAAC, EUI-64/Stable Privacy, anycast |
| 10 | IPv6 Header & EH | 40B fixed, Next Header chain, HBH/Routing/Frag/Dest/Mobility |
| 11 | ICMPv6 & NDP | RS/RA, NS/NA, DAD, NUD, SLAAC, MLD, SEND |
| 12 | DHCPv4/v6 | DORA, SARR, DUID, IA_NA/TA/PD, relay, options |
| 13 | NAT/PAT | Static/Dynamic/NAPT, cone types, CGNAT, NAT64, NPTv6 |
| 14 | IPv6 Transition | Dual stack, 6rd/DS-Lite/MAP-E/T/464XLAT, NAT64/DNS64 |
| 15 | IPsec | AH/ESP, Transport/Tunnel, SAD/SPD, IKEv2, NAT-T |
| 16 | Multicast | ASM/SSM/BIDIR, IGMPv3/MLDv2, PIM-SM/SSM/BIDIR, MSDP |
| 17 | Anycast/LB | Same IP multiple nodes, DNS/CDN/DDoS, ECMP, Maglev |
| 18 | Network Layer Security | RPKI, BGPsec, ASPA, uRPF/SAV, CoPP, FlowSpec, RTBH |