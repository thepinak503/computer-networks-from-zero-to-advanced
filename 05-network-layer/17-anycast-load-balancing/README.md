[Home](../../README.md) > [Module 05](../README.md) > Anycast & Load Balancing

# Anycast & Load Balancing at Network Layer

**Anycast**: Same IP address assigned to **multiple nodes**. Routing delivers to **nearest** (topologically closest). **One-to-one-of-many**.

---

## Anycast Fundamentals

```
                    Internet
                       │
        ┌──────────────┼──────────────┐
        │              │              │
   ┌────▼────┐    ┌────▼────┐    ┌────▼────┐
   │ Node A  │    │ Node B  │    │ Node C  │
   │ 1.2.3.4 │    │ 1.2.3.4 │    │ 1.2.3.4 │  ← SAME IP
   └────┬────┘    └────┬────┘    └────┬────┘
        │              │              │
        ▼              ▼              ▼
   Client in          Client in      Client in
   Region 1           Region 2       Region 3
```

**Routing decides** which node receives the packet based on **shortest path** (IGP cost, BGP AS-path).

---

## Anycast vs Unicast vs Multicast

| Type | Addressing | Delivery | Use Case |
|------|------------|----------|----------|
| **Unicast** | Unique per node | One-to-one | Normal traffic |
| **Anycast** | Shared by multiple | One-to-nearest | DNS, CDN, DDoS mitigation |
| **Multicast** | Group address | One-to-many | Streaming, routing protocols |

---

## Anycast Applications

### 1. DNS Root Servers & Authoritative DNS

```
Root Server IP: 198.41.0.4 (A.ROOT-SERVERS.NET)
  ├─ Instance 1: Virginia, USA
  ├─ Instance 2: Tokyo, Japan
  ├─ Instance 3: Amsterdam, NL
  └─ ... 13 logical roots, 1000+ physical instances
```

**Benefit**: Client queries nearest root automatically.

### 2. CDN / Content Delivery

```
cdn.example.com → 151.101.0.0/16 (anycast)
  ├─ PoP: San Jose
  ├─ PoP: London
  ├─ PoP: Singapore
  └─ PoP: Sydney
```

**Benefit**: Low latency, automatic failover.

### 3. DDoS Mitigation (Anycast Scrubbing)

```
Attack traffic → Anycast IP (scrubbing centers)
  ├─ Scrubbing Center 1: Absorbs 500 Gbps
  ├─ Scrubbing Center 2: Absorbs 300 Gbps
  └─ Legitimate traffic → Forwarded to origin
```

**Benefit**: Distributes attack surface globally.

### 4. NTP / Time Services

```
pool.ntp.org → Anycast IPs worldwide
```

### 5. Anycast RP (PIM)

```
RP Address: 10.0.0.1 (anycast)
  ├─ RP Instance 1: DC1
  └─ RP Instance 2: DC2
```

**Benefit**: RP redundancy, load sharing.

### 6. Load Balancer VIP (Anycast)

```
VIP: 203.0.113.10
  ├─ LB Node 1: Active
  ├─ LB Node 2: Active
  └─ LB Node 3: Active
```

**Health check**: Withdraw route on failure (BGP communities, BFD).

---

## Anycast Implementation

### Routing Protocols

| Protocol | Anycast Support |
|----------|-----------------|
| **OSPF / IS-IS** | Advertise /32 (IPv4) or /128 (IPv6) loopback from multiple nodes |
| **BGP** | Advertise same prefix from multiple locations; use MED/AS-path for preference |
| **Static** | Multiple routes to same prefix (ECMP) |

### Configuration Example (BGP)

```
router bgp 65001
  network 203.0.113.10/32
  neighbor 192.0.2.1 remote-as 65002
  neighbor 192.0.2.1 route-map SET_MED out
!
route-map SET_MED permit 10
  set metric 100
```

### Health Checking & Failover

```
┌─────────────────────────────────────────────────────────────┐
│                   Anycast Node                               │
├─────────────────────────────────────────────────────────────┤
│  Service (DNS, HTTP, etc.)                                  │
│       │                                                      │
│       ▼                                                      │
│  Health Check Agent ───▶ BGP Session                         │
│       │                  │                                   │
│       │   Healthy        │   Advertise /32                    │
│       │                  │                                   │
│       ▼                  ▼                                   │
│  Unhealthy           Withdraw /32                            │
│       │                  │                                   │
│       ▼                  ▼                                   │
│  Traffic stops       Re-routed                               │
└─────────────────────────────────────────────────────────────┘
```

**Mechanisms:**
- **BGP Community** → `no-export`, `no-advertise` on failure
- **BFD** (Bidirectional Forwarding Detection) → Sub-second failover
- **Route withdrawal** → BGP UPDATE with withdrawal
- **Conditional advertisement** → Only advertise if IGP route exists

---

## Anycast Challenges

| Challenge | Impact | Mitigation |
|-----------|--------|------------|
| **Session affinity** | TCP/stateful breaks if route changes | Stateless apps (DNS, HTTP/3), consistent hashing, SYN cookies |
| **Asymmetric routing** | Reply path ≠ forward path | Works for UDP; TCP needs state sync or same path |
| **Source IP visibility** | Server sees client IP directly | Works (unlike proxy) |
| **Troubleshooting** | Which node got the packet? | Logging, `traceroute` from multiple vantage points |
| **Route flapping** | Instability | BGP damping, health check hysteresis |

---

## Network-Layer Load Balancing (Non-Anycast)

### ECMP (Equal-Cost Multi-Path)

**Router-level**: Multiple next-hops for same prefix.

```
FIB: 10.0.0.0/8 → { nh: 10.1.1.1 (iface A), nh: 10.2.2.2 (iface B) }

Hash(src_ip, dst_ip, src_port, dst_port, proto) → select next-hop
```

**Properties:**
- Per-flow (not per-packet) → preserves order
- 5-tuple hash (or 3-tuple for fragmentation safety)
- Requires symmetric routing for stateful

### L4 Load Balancer (Network Layer)

**DSR (Direct Server Return)**:
```
Client → LB (VIP) → Server (real IP)
Server → Client (direct, bypass LB)
```
- LB only on forward path
- Server must have VIP on loopback (arp_ignore/announce)

**Full NAT (Proxy)**:
```
Client → LB (VIP) → LB (SNAT) → Server
Server → LB → Client
```
- LB on both paths
- Connection tracking required

### Consistent Hashing (Maglev, Katran, Cilium)

**Maglev (Google)** — Consistent hashing with connection tracking:
- Per-connection consistent mapping
- Minimal disruption on backend changes
- Implemented in eBPF/XDP (Katran, Cilium, Meta's Katran)

```
Backend Set: [A, B, C, D]
Hash Ring:   A(0) → B(100) → C(200) → D(300) → A(400)...

Flow Hash 150 → Backend C
Backend C removed → Flow 150 → Backend D (only affected flows move)
```

---

## Anycast + Load Balancing Combination

```
Internet
    │
    ▼
Anycast VIP (203.0.113.10)  ← Advertised from 4 regions
    │
    ├──────────────────┬──────────────────┐
    ▼                  ▼                  ▼
Region 1            Region 2            Region 3
  │                   │                   │
  ▼                   ▼                   ▼
LB Cluster          LB Cluster          LB Cluster
(ECMP + Maglev)     (ECMP + Maglev)     (ECMP + Maglev)
  │                   │                   │
  ▼                   ▼                   ▼
Backend Pool        Backend Pool        Backend Pool
```

**Flow:**
1. BGP anycast → nearest region
2. Region LB (ECMP) → LB node
3. LB node (consistent hash) → backend server

---

## Related Topics

- [IP Forwarding & LPM](05-ip-forwarding-longest-prefix-match/README.md) — ECMP, FIB
- [Module 06: Routing](../06-routing-protocols/README.md) — BGP anycast, OSPF anycast
- [IPv6 Addressing](09-ipv6-addressing/README.md) — Anycast from unicast space
- [Module 14: Cloud](../14-virtualization-and-cloud-networking/README.md) — Cloud LB (AWS ALB/NLB, GCP Cloud Load Balancing, Azure Front Door)
- [Module 15: Internet Architecture](../15-modern-internet-architecture/README.md) — DNS anycast, root servers
- [Module 13: Troubleshooting](../13-network-management-and-troubleshooting/README.md) — `traceroute`, `bgpq`, `mtr`, anycast debugging

---

**Previous:** [Multicast](16-multicast/README.md) | **Next:** [Network Layer Security](18-network-layer-security/README.md)