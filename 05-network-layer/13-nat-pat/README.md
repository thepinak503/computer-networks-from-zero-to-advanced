[Home](../../README.md) > [Module 05](../README.md) > NAT & PAT

# NAT & PAT (Network Address Translation / Port Address Translation)

**NAT** translates IP addresses between private and public address spaces. **PAT (NAPT)** extends this by translating ports, enabling many-to-one mapping.

---

## Why NAT?

- **IPv4 exhaustion** — Share few public IPs among many hosts
- **Private addressing** — RFC 1918 spaces not routable on Internet
- **Security** — Hide internal topology (obscurity, not security)
- **Flexibility** — Change ISP/public IP without re-numbering internal network

---

## NAT Types

| Type | Mapping | Use Case |
|------|---------|----------|
| **Static NAT** | 1:1 (Private ↔ Public) | Servers, fixed mapping |
| **Dynamic NAT** | Pool of public IPs, 1:1 per session | Limited public IPs, no overload |
| **PAT / NAPT** | Many:1 (Private + Port ↔ Public + Port) | **Most common** (home, enterprise) |
| **Twice NAT** | Both src & dst translated | Overlapping networks, VPN merge |

---

## PAT (NAPT) Operation

```
Internal Network (192.168.1.0/24)          NAT Router (203.0.113.5)
┌──────────────────────────────────────┐
│ Host A: 192.168.1.10:54321          │
│ Host B: 192.168.1.20:12345          │
└──────────────────────────────────────┘
                │
                ▼
NAT Translation Table:
┌──────────────────┬─────────────────────┬─────────────────────┬────────┐
│ Inside Local     │ Inside Global       │ Outside Global      │ Proto  │
│ (Private:Port)   │ (Public:Port)       │ (Dest:Port)         │        │
├──────────────────┼─────────────────────┼─────────────────────┼────────┤
│ 192.168.1.10:54321 │ 203.0.113.5:40000 │ 8.8.8.8:53         │ UDP    │
│ 192.168.1.20:12345 │ 203.0.113.5:40001 │ 1.1.1.1:443        │ TCP    │
└──────────────────┴─────────────────────┴─────────────────────┴────────┘
```

**Flow:**
1. **Outbound**: Rewrite src IP + src port → table lookup/create
2. **Inbound**: Match dst IP + dst port → rewrite to inside local

---

## Translation Table Entry

| Field | Description |
|-------|-------------|
| **Inside Local** | Private IP:Port (source before NAT) |
| **Inside Global** | Public IP:Port (translated source) |
| **Outside Global** | Destination IP:Port (remote) |
| **Outside Local** | Destination as seen by inside (usually same as outside global) |
| **Protocol** | TCP / UDP / ICMP |
| **Timeout** | Idle timeout (TCP: 24h, UDP: 30s–5min, ICMP: 10s) |
| **State** | TCP: SYN_SENT, ESTABLISHED, FIN_WAIT, etc. |

---

## Port Allocation Strategies

| Strategy | Description | Pros / Cons |
|----------|-------------|-------------|
| **Sequential** | Next free port | Simple, predictable |
| **Random** | Random from pool | Security (port prediction) |
| **Port Preservation** | Keep original port if free | App compatibility, fails under load |
| **Deterministic** | Hash-based (consistent) | CGNAT, logging correlation |

**Typical port ranges:**
- **Well-known**: 1–1023 (avoid)
- **Registered**: 1024–49151 (preferred)
- **Ephemeral**: 49152–65535 (OS default, NAT often uses 1024–65535)

---

## NAT Behavior Classification (RFC 4787)

| Behavior | Description |
|----------|-------------|
| **Endpoint-Independent Mapping** | Same inside:port → same outside:port for all destinations |
| **Address-Dependent Mapping** | Same inside:port → same outside:port per destination IP |
| **Address-and-Port-Dependent Mapping** | Same inside:port → different outside:port per destination IP:port |

| Filtering | Description |
|-----------|-------------|
| **Endpoint-Independent Filtering** | Any external can send to mapped outside:port |
| **Address-Dependent Filtering** | Only previously contacted destination IP can reply |
| **Address-and-Port-Dependent Filtering** | Only previously contacted destination IP:port can reply |

**Common combos:**
- **Full Cone** = Endpoint-Independent Mapping + Filtering (easiest for P2P)
- **Restricted Cone** = Address-Dependent Filtering
- **Port-Restricted Cone** = Address-and-Port-Dependent Filtering
- **Symmetric** = Address-and-Port-Dependent Mapping + Filtering (hardest for P2P)

---

## NAT Traversal Techniques

| Technique | Mechanism | Works With |
|-----------|-----------|------------|
| **STUN** (RFC 5389) | Client discovers public IP:port | Full/Restricted/Port-Restricted Cone |
| **TURN** (RFC 5766) | Relay through server | Symmetric NAT (always works) |
| **ICE** (RFC 8445) | Framework combining STUN/TURN | All (WebRTC standard) |
| **UPnP / NAT-PMP** | Client requests port mapping | Requires router support |
| **PCP** (RFC 6887) | Port Control Protocol (successor to NAT-PMP) | Carrier-grade |
| **Hole Punching** | Simultaneous connect to each other's public endpoints | Cone NATs |

---

## Carrier-Grade NAT (CGN / CGNAT / LSN) — RFC 6598

**ISP-level NAT** sharing single public IPv4 across many customers.

```
Customer A (100.64.0.0/10)          ISP CGN (203.0.113.5)          Internet
      │                                    │                          │
      ├────────────── Private ────────────▶│                          │
      │                                    ├──── Public ────────────▶│
```

**Shared Address Space**: `100.64.0.0/10` (RFC 6598) — between customer CPE and CGN.

**Implications:**
- **No inbound connectivity** (unless port forwarding / PCP)
- **Breaks**: IPsec (AH), FTP active, SIP, P2P, geo-location
- **Logging**: MAP-T / MAP-E / 464XLAT for traceability

---

## NAT64 / DNS64 (IPv6 → IPv4 Translation) — RFC 6146/6147

**IPv6-only client → IPv4-only server**

```
IPv6 Client          NAT64/DNS64           IPv4 Server
   │                      │                     │
   ├─ DNS AAAA query ───▶│                     │
   │  (example.com)      │                     │
   │                     ├─ DNS A query ──────▶│
   │                     │◀─ A: 192.0.2.1 ─────┤
   │                     │                     │
   │◀─ AAAA: 64:ff9b::192.0.2.1 ─────────────┤
   │  (synthesized)      │                     │
   │                     │                     │
   ├─ TCP to 64:ff9b::192.0.2.1 ────────────▶│
   │                     │ (translates)        │
   │                     ├─ TCP to 192.0.2.1 ─▶│
```

**Prefix**: `64:ff9b::/96` (Well-Known Prefix) or NSP-reserved `/96`.

---

## NAT & IPsec

| Protocol | NAT Traversal |
|----------|---------------|
| **ESP (IPsec)** | Works with NAT (no ports, uses SPI) — **NAT-T** (RFC 3947) encapsulates ESP in UDP/4500 |
| **AH (IPsec)** | **Breaks** — AH authenticates IP header (changed by NAT) |
| **IKEv2** | Supports NAT-Detection + NAT-T automatically |

---

## ALG (Application Layer Gateway)

**Inspects payload** to fix embedded addresses/ports.

| Protocol | Issue | ALG Action |
|----------|-------|------------|
| **FTP** | PORT command has IP:port | Rewrite PORT/EPRT |
| **SIP** | SDP has media IPs | Rewrite SDP c=, m= lines |
| **H.323** | Embedded addresses | Rewrite RAS/Q.931 |
| **RTSP** | SETUP has client_port | Rewrite Transport header |
| **PPTP** | GRE has no ports | Map by Call ID |

> **Modern practice**: Avoid ALGs (brittle, security risk). Use **NAT-T**, **ICE**, application-level solutions.

---

## IPv6: NPTv6 (Network Prefix Translation) — RFC 6296

**Stateless 1:1 prefix translation** (no port translation).

```
Internal:  fd00:1::/64  →  External: 2001:db8:1::/64
```

- **No state** — checksum-neutral, fast
- **Use cases**: Multi-homing, renumbering, ULA ↔ GUA
- **Not PAT** — preserves end-to-end transparency

---

## Related Topics

- [IPv4 Addressing](02-ipv4-addressing/README.md) — Private ranges (RFC 1918)
- [IPv6 Addressing](09-ipv6-addressing/README.md) — ULA, NPTv6, NAT64
- [Module 07: Transport](../07-transport-layer/README.md) — TCP/UDP port behavior
- [Module 14: Cloud](../14-virtualization-and-cloud-networking/README.md) — Cloud NAT, VPC egress, CGNAT
- [Module 15: Internet Architecture](../15-modern-internet-architecture/README.md) — Middlebox impact
- [Module 13: Troubleshooting](../13-network-management-and-troubleshooting/README.md) — NAT table inspection, packet captures

---

**Previous:** [DHCPv4 & DHCPv6](12-dhcpv4-dhcpv6/README.md) | **Next:** [IPv6 Transition Mechanisms](14-ipv6-transition-mechanisms/README.md)