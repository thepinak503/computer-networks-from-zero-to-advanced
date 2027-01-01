[Home](../../README.md)
> [Module 05: Network Layer & IP](../README.md)
> IPv6 Transition Mechanisms

[← Previous Topic](../13-nat-pat/README.md)
[Module Index](../README.md)
[Next Topic →](../15-ipsec/README.md)

---

## Transition Taxonomy

```
┌─────────────────────────────────────────────────────────────┐
│                    IPv4 ←→ IPv6 Transition                   │
├──────────────────┬──────────────────────┬────────────────────┤
│   Dual Stack     │     Tunneling        │    Translation     │
│  (RFC 4213)      │  (Encapsulation)     │  (Header Convert)  │
├──────────────────┼──────────────────────┼────────────────────┤
│ Host runs both   │ IPv6 in IPv4         │ NAT64/DNS64        │
│ IPv4 & IPv6      │ IPv4 in IPv6         │ NAT46              │
│                  │                      │ 464XLAT            │
│                  │ 6to4, 6rd, ISATAP    │                    │
│                  │ GRE, IPsec, VXLAN    │ MAP-E, MAP-T       │
│                  │                      │                    │
│ ✅ Simplest      │ ✅ Islands connect   │ ✅ IPv6-only client │
│ ❌ Double state  │ ❌ MTU, frag, perf   │ ❌ Breaks some apps │
└──────────────────┴──────────────────────┴────────────────────┘
```

---

## 1. Dual Stack

**Run IPv4 and IPv6 simultaneously** on same interface.

```
Interface eth0:
  inet 192.0.2.10/24
  inet6 2001:db8::10/64
  inet6 fe80::a8bb:ccff:fedd:eeff/64
```

**Happy Eyeballs** (RFC 8305) — Connect algorithm:
1. Try IPv6 first (with 250ms head start)
2. If no success, try IPv4
3. Use first successful connection

**Deployment:**
- OS: All modern (Linux, Windows, macOS, BSD, Android, iOS)
- Routers: Enable both `ip forwarding` and `ipv6 forwarding`
- DNS: Return both A and AAAA records

---

## 2. Tunneling (IPv6 over IPv4)

### 6to4 (RFC 3056) — **Deprecated** (RFC 7526)

**Automatic tunnel** using `2002:V4ADDR::/48` prefix.

```
IPv4: 192.0.2.1 → 2002:c000:0201::/48
Relay: Anycast 192.88.99.1 (deprecated)
```

**Issues**: Relay reliability, asymmetric routing, no NAT traversal.

### 6rd (Rapid Deployment) — RFC 5969

**ISP-managed 6to4 variant** with SP-controlled relay.

```
ISP IPv4: 192.0.2.0/24
6rd Prefix: 2001:db8::/32
Delegated: 2001:db8:c000:0200::/56 (per customer)
```

**Advantages**: No anycast relay, ISP controls relay, works with NAT (if configured).

### ISATAP (Intra-Site Automatic Tunnel Addressing Protocol) — RFC 5214

**IPv6 over IPv4 within a site** (intra-domain).

```
Prefix: 2001:db8::/64 (or any /64)
Interface ID: ::0:5efe:IPv4ADDR
Example: 2001:db8::0:5efe:192.0.2.10
```

**Use case**: IPv6 islands in IPv4 corporate network. **Declining**.

### GRE / IPsec / VXLAN / GENEVE

**Generic tunnels** carrying IPv6 payload.

| Tunnel | Overhead | Use Case |
|--------|----------|----------|
| GRE | 24 bytes | Simple point-to-point |
| IPsec ESP | ~60 bytes | Encrypted tunnels |
| VXLAN | 50 bytes | Data center overlay (L2 over L3) |
| GENEVE | Variable | Extensible (OVN, Cilium) |

---

## 3. Tunneling (IPv4 over IPv6)

### DS-Lite (Dual-Stack Lite) — RFC 6333

**IPv4-as-a-Service** over IPv6-only access.

```
Customer (IPv6 only)          ISP (AFTR)
   │                              │
   ├─ IPv4 in IPv6 (tunnel) ────▶│
   │  B4 (CPE) → AFTR (ISP)       │
   │                              │
   │          Carrier-Grade NAT   │
   │                              │
   │◀────── IPv4 ─────────────────┤
```

- **B4** (Basic Bridging BroadBand) = CPE encapsulator
- **AFTR** (Address Family Transition Router) = ISP decapsulator + CGN
- **No IPv4 on access** — only IPv6 + tunnel

### MAP-E (Mapping of Address and Port - Encapsulation) — RFC 7597

**Stateless** IPv4 over IPv6 using **port-set mapping**.

```
Rule: IPv4 prefix + Port set → IPv6 prefix
Example: 192.0.2.0/24 + ports 1024-2047 → 2001:db8:1::/64
```

- **CE** (Customer Edge) encapsulates IPv4 in IPv6
- **BR** (Border Router) decapsulates
- **No state** at BR — deterministic mapping
- **Port sharing** — multiple customers share IPv4

### MAP-T (Mapping of Address and Port - Translation) — RFC 7599

**Stateless translation** (like NAT64 but for IPv4-in-IPv6).

```
IPv4 packet → Translate to IPv6 (using MAP rule) → Forward over IPv6
```

- Similar to MAP-E but **translation** not encapsulation
- Lower overhead (no tunnel header)
- Requires IPv4-transparent path

### 464XLAT (RFC 6877) — **IPv6-only Client → IPv4 Internet**

```
Client (IPv6 only)          PLAT (NAT64)          IPv4 Internet
   │                          │                      │
   ├─ IPv6 pkt ─────────────▶│                      │
   │   (dst: 64:ff9b::/96)   │                      │
   │                          ├─ IPv4 pkt ────────▶│
   │                          │   (translated)      │
   │                          │◀───────────────────┤
   │◀────────────────────────┤                      │
```

**Components:**
- **CLAT** (Client-side Translator) — On device (Android, iOS, Windows), translates IPv4→IPv6
- **PLAT** (Provider-side Translator) — ISP NAT64

**Used by**: T-Mobile, Verizon, Reliance Jio, most mobile IPv6-only networks.

---

## 4. Translation (Header Conversion)

### NAT64 / DNS64 — RFC 6146 / 6147

**IPv6-only client → IPv4-only server**

```
Client (IPv6)           DNS64              NAT64            Server (IPv4)
   │                      │                  │                │
   ├─ AAAA query ───────▶│                  │                │
   │                      ├─ A query ──────▶│                │
   │                      │◀── A: 192.0.2.1─┤                │
   │◀─ AAAA: 64:ff9b::192.0.2.1─────────────┤                │
   │                      │                  │                │
   ├─ TCP to 64:ff9b::192.0.2.1 ──────────▶│                │
   │                      │    (translate)   │                │
   │                      ├─ TCP to 192.0.2.1 ────────────▶│
```

**Well-Known Prefix**: `64:ff9b::/96` (RFC 6052)

**Limitations**: Breaks IPv4 literal addresses, IPsec AH, FTP active, SIP (needs ALG).

### NAT46 — RFC 6146 (Reverse)

**IPv4-only client → IPv6-only server**. Rare.

### SIIT (Stateless IP/ICMP Translation) — RFC 7915

**Stateless** header translation (checksum-neutral).

```
IPv4 ↔ IPv6
  TTL ↔ Hop Limit
  Header Checksum ↔ (removed)
  Fragmentation → Fragment Header
  Options → Extension Headers
```

**Use case**: Translator between IPv4-only and IPv6-only networks.

### XLAT464 — RFC 7758

**IPv4-as-a-Service** with CLAT on CPE + PLAT at ISP.

---

## Transition Mechanism Comparison

| Mechanism | Type | Client | Server | State | Overhead | Deployment |
|-----------|------|--------|--------|-------|----------|------------|
| **Dual Stack** | Native | Both | Both | — | None | Universal |
| **6to4** | Tunnel | IPv6 | IPv6 | Stateless | 20B | Deprecated |
| **6rd** | Tunnel | IPv6 | IPv6 | Stateless | 20B | ISP |
| **ISATAP** | Tunnel | IPv6 | IPv6 | Stateless | 20B | Enterprise |
| **DS-Lite** | Tunnel | IPv6 | IPv4 | **Stateful** (CGN) | 40B | ISP (IPv6 access) |
| **MAP-E** | Tunnel | IPv6 | IPv4 | Stateless | 40B | ISP |
| **MAP-T** | Translate | IPv6 | IPv4 | Stateless | ~0B | ISP |
| **464XLAT** | Translate | IPv6 | IPv4 | **Stateful** (NAT64) | Variable | Mobile ISP |
| **NAT64/DNS64** | Translate | IPv6 | IPv4 | **Stateful** | Variable | Enterprise/ISP |
| **SIIT** | Translate | Both | Both | Stateless | ~0B | Interconnect |

---

## Choosing a Strategy

```
                    ┌─ IPv6-only access? ── Yes ──▶ DS-Lite / MAP-E / 464XLAT
                    │
Internet ──────────▶│
                    │         ┌─ Need IPv4 service? ── Yes ──▶ NAT64 / 464XLAT
                    └────────▶│
                              └─ No ──▶ Native IPv6 (Dual Stack preferred)
```

**Enterprise**: Dual Stack + NAT64 for legacy apps
**ISP (fixed)**: Dual Stack → MAP-E/T
**ISP (mobile)**: 464XLAT
**Datacenter**: Dual Stack + SIIT for legacy
**IoT**: 6LoWPAN → 6Lo → IPv6 (native)

---

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Network Layer (Module 05)](../05-network-layer/README.md) | Ipv4 | IPv4 comparison |
| [Wireless & Mobile (Module 10)](../10-wireless-and-mobile-networks/README.md) | 5G | 5G IPv6 |
| [Cloud Networking (Module 14)](../14-virtualization-and-cloud-networking/README.md) | Cloud | Cloud IPv6 |
| [Transport Layer (Module 07)](../07-transport-layer/README.md) | Tcp | TCP over IPv6 |
| [Network Security (Module 09)](../09-network-security/README.md) | Firewall | IPv6 filtering |


<div align="center">
**[⬆ Back to Top](#ipv6-transition-mechanisms)** | **[📖 Module Index](../README.md)** | **[← Previous](../13-nat-pat/README.md)** | **[Next →](../15-ipsec/README.md)**
</div>
