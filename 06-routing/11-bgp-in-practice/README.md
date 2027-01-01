# 06.11 BGP in Practice

> **Module**: [06 Routing](../README.md) | **Topic**: 11 of 14 | **Estimated Time**: 60-90 min

---

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Explain BGP peering types: transit, peering, IXP, route servers
- [ ] Understand BGP communities for policy signaling
- [ ] Configure BGP route filtering and manipulation
- [ ] Explain RPKI/ROA for origin validation
- [ ] Troubleshoot common BGP issues

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [10 Traffic Engineering](../10-traffic-engineering/README.md) | [Module 06: Routing](../README.md) | [12 Segment Routing](../12-segment-routing/README.md) |

**Breadcrumb**: [Home](../../README.md) > [Module 06](../README.md) > **06.11 BGP in Practice**

---

## 📖 Related Topics

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Path Vector (BGP)](../05-path-vector-bgp/README.md) | 06.5 | BGP fundamentals, attributes, decision process |
| [Interior vs Exterior Gateway Protocols](../06-interior-vs-exterior-gateway-protocols/README.md) | 06.6 | AS numbers, IGP/EGP interaction |
| [Routing Security](../13-routing-security/README.md) | 06.13 | RPKI, BGPsec, MANRS deep dive |
| [Modern Internet Architecture](../../15-modern-internet-architecture/02-autonomous-systems-peering/README.md) | 15.2 | Tier 1/2/3, IXPs, peering economics |
| [Advanced BGP](../../16-advanced-networking/02-advanced-bgp/README.md) | 16 | BGPsec, BMP, FlowSpec, EVPN |

---

## 🔑 Key Concepts

### BGP Peering Relationships

```mermaid
graph TB
    subgraph AS1[AS 65001 - Enterprise]
        R1[Border Router]
    end
    
    subgraph AS2[AS 65002 - ISP]
        R2[PE Router]
    end
    
    subgraph AS3[AS 65003 - Cloud]
        R3[Edge Router]
    end
    
    subgraph IXP[IXP Fabric]
        RS[Route Server]
        IXP_SW[IXP Switch]
    end
    
    R1 -->|eBGP Transit| R2
    R1 -.->|eBGP Peering| R3
    R1 -->|eBGP to RS| RS
    R3 -->|eBGP to RS| RS
    RS -->|Multilateral Peering| R1
    RS -->|Multilateral Peering| R3
    
    style IXP fill:#e3f2fd
```

| Relationship | Description | Business Model |
|--------------|-------------|----------------|
| **Transit** | Customer pays provider for full Internet | $$ per Mbps / 95th percentile |
| **Peering** | Settlement-free, mutual benefit | Free (port + cross-connect cost) |
| **Paid Peering** | One pays, but not full transit | $$ for specific routes |
| **IXP Peering** | Multilateral via route server | Port fee only |
| **Private Peering** | Direct cross-connect (PNI) | Cross-connect fee |

---

## 🏷️ BGP Communities for Policy

### Standard Communities (RFC 1997)

| Community | Value | Meaning |
|-----------|-------|---------|
| **no-export** | 0xFFFF0001 | Don't advertise to eBGP peers |
| **no-advertise** | 0xFFFF0002 | Don't advertise to ANY peer |
| **no-export-subconfed** | 0xFFFF0003 | Don't advertise outside confederation |

### Well-Known Operational Communities

| Community | Value | Use Case |
|-----------|-------|----------|
| **Blackhole** | 65535:666 | Trigger RTBH (remotely triggered blackhole) |
| **Graceful Shutdown** | 0xFFFF0000 | Prefer alternate path (RFC 8326) |
| **Prepend Once** | 65000:101 | Ask upstream to prepend AS once |
| **Prepend Twice** | 65000:102 | Ask upstream to prepend AS twice |
| **Set LOCAL_PREF** | 65000:200 | Upstream sets LP=200 |

### Large Communities (RFC 8092) — 4-Byte AS Support

```
Format: <Global-AS>:<Local-Data1>:<Local-Data2>

Examples:
  65001:100:1   ! AS65001, policy 100, action 1
  65001:200:10  ! AS65001, prepend 10x
  65001:300:200 ! AS65001, set LP=200
```

---

## 🔧 BGP Filtering & Manipulation

### Prefix Filtering (Inbound/Outbound)

```cisco
! Inbound: Only accept customer prefixes
ip prefix-list CUSTOMER_IN seq 5 permit 10.10.0.0/16 le 24
ip prefix-list CUSTOMER_IN seq 10 deny 0.0.0.0/0
!
route-map INBOUND_FILTER permit 10
 match ip address prefix-list CUSTOMER_IN
!
router bgp 65001
 neighbor 192.168.1.2 route-map INBOUND_FILTER in

! Outbound: Only announce our prefixes
ip prefix-list MY_PREFIXES seq 5 permit 192.168.0.0/16
ip prefix-list MY_PREFIXES seq 10 permit 2001:db8::/32
!
route-map OUTBOUND_FILTER permit 10
 match ip address prefix-list MY_PREFIXES
 set community 65001:100
!
router bgp 65001
 neighbor 192.168.1.2 route-map OUTBOUND_FILTER out
```

### AS_PATH Filtering

```cisco
! Deny paths with private ASN
ip as-path access-list 1 deny _6[45][0-9][0-9][0-9]_
ip as-path access-list 1 permit .*
!
route-map FILTER_ASPATH permit 10
 match as-path 1
```

### Route Map for Attribute Manipulation

```cisco
route-map SET_ATTRIBUTES permit 10
 match ip address prefix-list IMPORTANT
 set local-preference 300
 set community 65001:200 additive
 set metric 50
!
route-map SET_ATTRIBUTES permit 20
 set local-preference 100
```

---

## 🛡️ RPKI / ROA (Route Origin Authorization)

### RPKI Architecture

```mermaid
graph TB
    CA[Trust Anchor<br/>RIR RPKI CA] -->|Issue| ROA[ROA: Prefix + MaxLen + ASN]
    ROA -->|Publish| REPO[RPKI Repository<br/>rsync / RRDP]
    REPO -->|Fetch| VAL[Validator<br/>Routinator, OctoRPKI]
    VAL -->|VRP Feed| RTR[RTR Protocol<br/>RFC 8210]
    RTR -->|VRP| BGP[BGP Router]
    BGP -->|Validate| DECISION[Route Decision]
```

### ROA Structure

| Field | Description |
|-------|-------------|
| **Prefix** | IP prefix (e.g., 192.168.0.0/16) |
| **MaxLength** | Maximum prefix length allowed (e.g., /24) |
| **Origin AS** | Authorized ASN (e.g., 65001) |

### Validation States

| State | Meaning | Action |
|-------|---------|--------|
| **Valid** | Prefix + ASN match ROA, length ≤ MaxLength | **Prefer** (higher LOCAL_PREF) |
| **Invalid** | ASN mismatch OR length > MaxLength | **Drop / Deprefer** (lower LP, or reject) |
| **NotFound** | No ROA exists for prefix | **Accept** (default) or **Deprefer** |

### Cisco RPKI Configuration

```cisco
! RTR session to validator
router bgp 65001
 rpki server 10.10.10.10 transport ssh port 8282
  username rpki-user password rpki-pass
!
! Validation policy
route-map RPKI_VALIDATE permit 10
 match rpki valid
 set local-preference 200
!
route-map RPKI_VALIDATE permit 20
 match rpki not-found
 set local-preference 100
!
route-map RPKI_VALIDATE deny 30
 match rpki invalid
!
! Apply to all eBGP neighbors
neighbor 192.168.1.2 route-map RPKI_VALIDATE in
!
show bgp rpki table
show bgp ipv4 unicast rpki
```

---

## 🔍 BGP Troubleshooting Checklist

| Symptom | Likely Cause | Verification |
|---------|--------------|--------------|
| **Session down** | TCP port 179 blocked, wrong ASN, MD5 mismatch | `show bgp neighbors`, `debug bgp` |
| **No routes received** | Inbound filter, max-prefix, peer not sending | `show bgp neighbor x.x.x.x received-routes` |
| **Routes not advertised** | Outbound filter, next-hop unreachable, not in RIB | `show bgp neighbor x.x.x.x advertised-routes` |
| **Flapping** | Unstable IGP next-hop, BFD/hello issues | `show bgp flap-statistics` |
| **Suboptimal path** | Wrong LOCAL_PREF, MED, AS_PATH prepend | `show bgp x.x.x.x` (decision process) |
| **RPKI Invalid** | ROA mismatch (wrong ASN, too specific) | `show bgp rpki table`, check ROA in validator |

### Useful Show Commands

```cisco
show bgp summary                    ! Session states, prefix counts
show bgp ipv4 unicast              ! Full table
show bgp ipv4 unicast 10.10.10.0/24 ! Specific prefix details
show bgp neighbors 192.168.1.2      ! Neighbor details
show bgp neighbors 192.168.1.2 routes ! Received/accepted/sent
show bgp community 65001:100        ! Routes with community
show bgp regexp _65002_             ! AS_PATH regex
show bgp flap-statistics            ! Flapping routes
show bgp rpki table                 ! ROA cache
```

---

## 📋 BGP Operational Best Practices

### 1. **Prefix Filtering (MANRS)**
- **Inbound**: Accept only expected prefixes (customer, peer)
- **Outbound**: Announce only your own prefixes
- **Max-Prefix**: Limit with warning/tear-down

```cisco
neighbor 192.168.1.2 maximum-prefix 1000 80 warning-only
neighbor 192.168.1.2 maximum-prefix 10000 90 restart 30
```

### 2. **TTL Security (GTSM)** — RFC 5082
```cisco
neighbor 192.168.1.2 ttl-security hops 1
```

### 3. **Graceful Restart** — RFC 4724
```cisco
router bgp 65001
 bgp graceful-restart
 bgp graceful-restart restart-time 120
 bgp graceful-restart stalepath-time 360
```

### 4. **Add-Paths** — RFC 7911 (Multiple paths for PIC/RR)
```cisco
router bgp 65001
 neighbor 192.168.1.2 additional-paths send receive
```

### 5. **BMP (BGP Monitoring Protocol)** — RFC 7854
```cisco
router bgp 65001
 bmp server 1
  address 10.10.10.10 port 8000
  initial-delay 30
!
neighbor 192.168.1.2 bmp-activate server 1
```

---

## 📋 Summary Checklist

- [ ] BGP peering: Transit (paid), Peering (settlement-free), IXP (multilateral), PNI (private)
- [ ] Communities: Standard (no-export), Large (4-byte AS), Operational (blackhole, prepend, LP)
- [ ] Filtering: Prefix-lists (in/out), AS_PATH filters, max-prefix limits
- [ ] RPKI/ROA: Origin validation — Valid/Invalid/NotFound → policy action
- [ ] Best practices: GTSM, Graceful Restart, Add-Paths, BMP monitoring
- [ ] Troubleshooting: Session state, received/advertised routes, flap stats, RPKI table

---

## 🧪 Quick Self-Test

<details>
<summary><b>Q1: What is the difference between transit and peering?</b></summary>
Transit: Customer pays for full Internet routes. Peering: Settlement-free exchange of own/customer routes only.
</details>

<details>
<summary><b>Q2: What does the BGP community 65535:666 do?</b></summary>
Triggers Remotely Triggered Blackhole (RTBH) — upstream drops traffic to that prefix.
</details>

<details>
<summary><b>Q3: What are the three RPKI validation states?</b></summary>
Valid (match), Invalid (mismatch), NotFound (no ROA).
</details>

<details>
<summary><b>Q4: How does max-prefix protect against route leaks?</b></summary>
Limits accepted prefixes; warns at threshold, tears down session at limit (or restarts after timeout).
</details>

<details>
<summary><b>Q5: What is BMP and why use it?</b></summary>
BGP Monitoring Protocol — streams BGP updates to collector for real-time visibility, debugging, analytics.
</details>

---

## 📚 Further Reading

- **RFC 4271** — BGP-4
- **RFC 1997** — BGP Communities
- **RFC 8092** — BGP Large Communities
- **RFC 6482** — RPKI/ROA
- **RFC 8210** — RTR Protocol
- **RFC 8326** — Graceful BGP Shutdown
- **RFC 7854** — BMP
- MANRS: *Mutually Agreed Norms for Routing Security* (routingmanifesto.org)
- [Lab 06.3: BGP Basics](../../labs/06-bgp-basics/README.md)
- [Module 06.13: Routing Security](../13-routing-security/README.md)
- [Module 15.2: AS & Peering](../../15-modern-internet-architecture/02-autonomous-systems-peering/README.md)

---

<div align="center">

**[⬆ Top](#0611-bgp-in-practice)** | **[⬅ Prev: Traffic Engineering](../10-traffic-engineering/README.md)** | **[📖 Module Index](../README.md)** | **[➡ Next: Segment Routing →](../12-segment-routing/README.md)**

</div>