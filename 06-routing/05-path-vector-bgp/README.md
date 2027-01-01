# 06.5 Path Vector (BGP)

> **Module**: [06 Routing](../README.md) | **Topic**: 05 of 14 | **Estimated Time**: 90-120 min

---

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Explain the Path Vector algorithm and how it prevents loops
- [ ] Understand BGP-4: sessions (eBGP/iBGP), attributes, decision process
- [ ] Differentiate eBGP vs iBGP: TTL, next-hop, split horizon
- [ ] Configure basic BGP peering and policy
- [ ] Explain route reflectors and confederations for iBGP scaling

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [04 Link State Protocols](../04-link-state-protocols/README.md) | [Module 06: Routing](../README.md) | [06 Interior vs Exterior Gateway Protocols](../06-interior-vs-exterior-gateway-protocols/README.md) |

**Breadcrumb**: [Home](../../README.md) > [Module 06](../README.md) > **06.5 Path Vector (BGP)**

---

## 📖 Related Topics

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Autonomous Systems](../06-interior-vs-exterior-gateway-protocols/README.md#autonomous-systems) | 06.6 | AS numbers, IGP vs EGP |
| [BGP in Practice](../11-bgp-in-practice/README.md) | 06.11 | Peering, IXP, RPKI, route servers |
| [Modern Internet Architecture](../../15-modern-internet-architecture/02-autonomous-systems-peering/README.md) | 15.2 | Tier 1/2/3, settlement-free peering |
| [Advanced BGP](../../16-advanced-networking/02-advanced-bgp/README.md) | 16 | BGPsec, BMP, FlowSpec, EVPN |

---

## 🔑 Key Concepts

### Path Vector Principle

> **"Path vector = Distance vector + full AS path"** — Each router:
> - Receives **AS_PATH** (sequence of ASes) from neighbor
> - **Loop detection**: If my AS in AS_PATH → reject
> - **Path selection**: Policy-based (not just shortest)
> - **No periodic updates**: Event-driven, incremental

### BGP-4 Overview (RFC 4271)

| Feature | Value |
|---------|-------|
| **Protocol** | TCP port 179 (reliable, ordered) |
| **Algorithm** | Path Vector |
| **Loop Prevention** | AS_PATH check |
| **Metric** | None (policy-driven attributes) |
| **Updates** | Incremental, event-driven |
| **Peering** | Manual (explicit neighbor config) |
| **Scalability** | Internet core (900k+ prefixes) |

---

## 🤝 eBGP vs iBGP

| Aspect | eBGP (External BGP) | iBGP (Internal BGP) |
|--------|---------------------|---------------------|
| **Peer AS** | Different AS | Same AS |
| **TTL** | 1 (default) | 255 (default) |
| **Next-Hop** | Changed to local IP | **Preserved** (from eBGP) |
| **AS_PATH** | Prepend local AS | **Not modified** |
| **Split Horizon** | No | **Yes** (don't reflect iBGP to iBGP) |
| **Multihop** | `ebgp-multihop` | Not needed (IGP reachability) |
| **Use Case** | Inter-AS, peering, transit | Intra-AS, carry external routes |

### iBGP Split Horizon Rule

> **iBGP learned routes are NOT advertised to other iBGP peers.**

**Solutions for full mesh avoidance:**
1. **Route Reflectors (RR)** — Hierarchical, RFC 4456
2. **Confederations** — Sub-AS, RFC 5065
3. **BGP Add-Paths** — Multiple paths per prefix, RFC 7911

---

## 🏷️ BGP Path Attributes

| Attribute | Code | Type | Description |
|-----------|------|------|-------------|
| **ORIGIN** | 1 | Well-known Mandatory | IGP (i), EGP (e), Incomplete (?) |
| **AS_PATH** | 2 | Well-known Mandatory | Sequence of ASes (loop prevention) |
| **NEXT_HOP** | 3 | Well-known Mandatory | Next-hop IP for route |
| **MULTI_EXIT_DISC (MED)** | 4 | Optional Non-transitive | Hint to upstream (lower preferred) |
| **LOCAL_PREF** | 5 | Well-known Discretionary | **Highest wins** (outbound policy) |
| **ATOMIC_AGGREGATE** | 6 | Well-known Discretionary | Aggregation occurred |
| **AGGREGATOR** | 7 | Optional Transitive | AS + Router ID of aggregator |
| **COMMUNITY** | 8 | Optional Transitive | Policy tags (no-export, no-advertise, etc.) |
| **ORIGINATOR_ID** | 9 | Optional Non-transitive | RR: originator RID |
| **CLUSTER_LIST** | 10 | Optional Non-transitive | RR: cluster path (loop prevention) |
| **EXTENDED_COMMUNITY** | 16 | Optional Transitive | RT, SOO, LB (VPN, FlowSpec) |
| **LARGE_COMMUNITY** | 32 | Optional Transitive | 4-byte AS support (RFC 8092) |
| **AS_PATH_LIMIT** | — | — | Local config: max AS_PATH length |

### Well-Known Communities

| Community | Value | Meaning |
|-----------|-------|---------|
| **no-export** | 0xFFFFFF01 | Don't advertise to eBGP peers |
| **no-advertise** | 0xFFFFFF02 | Don't advertise to any peer |
| **no-export-subconfed** | 0xFFFFFF03 | Don't advertise outside confederation |
| **graceful-shutdown** | 0xFFFF0000 | Prefer alternate paths (RFC 8326) |

---

## 🧠 BGP Decision Process (Path Selection)

```mermaid
flowchart TD
    A[Receive Paths for Same Prefix] --> B{Valid Next-Hop?}
    B -->|No| C[Discard]
    B -->|Yes| D[1. Highest LOCAL_PREF]
    D --> E[2. Shortest AS_PATH]
    E --> F[3. Lowest ORIGIN (i < e < ?)]
    F --> G[4. Lowest MED]
    G --> H[5. eBGP > iBGP]
    H --> I[6. Lowest IGP Cost to NEXT_HOP]
    I --> J[7. Oldest eBGP Path]
    J --> K[8. Lowest Router ID]
    K --> L[9. Lowest Cluster ID (RR)]
    L --> M[10. Lowest Neighbor IP]
    M --> N[Install Best Path]
```

**Cisco Order (show ip bgp):**
1. **Weight** (Cisco proprietary, local only) — Highest
2. **Local Preference** — Highest
3. **Locally originated** (network, redistribute, aggregate)
4. **AS_PATH length** — Shortest
5. **ORIGIN** — IGP < EGP < Incomplete
6. **MED** — Lowest
7. **eBGP > iBGP**
8. **IGP cost to NEXT_HOP** — Lowest
9. **Oldest path** (stability)
10. **Router ID** — Lowest
11. **Cluster ID** (RR) — Lowest
12. **Neighbor IP** — Lowest

---

## 🔄 Route Reflectors (RR)

```mermaid
graph TB
    subgraph Cluster1[Cluster 1]
        RR1[Route Reflector 1.1.1.1]
        C1[Client 10.1.1.1]
        C2[Client 10.1.1.2]
        N1[Non-Client 10.1.1.3]
    end
    
    subgraph Cluster2[Cluster 2]
        RR2[Route Reflector 2.2.2.2]
        C3[Client 10.2.1.1]
    end
    
    RR1 --- RR2
    
    C1 -->|iBGP| RR1
    C2 -->|iBGP| RR1
    N1 -->|iBGP| RR1
    RR1 -->|Reflect| C1
    RR1 -->|Reflect| C2
    RR1 -.->|No reflect| N1
    RR1 -->|iBGP| RR2
```

| Peer Type | Receives Reflected Routes? |
|-----------|----------------------------|
| **Client** | ✅ Yes (from all) |
| **Non-Client** | ✅ Yes (from clients only) |
| **Other RR** | ✅ Yes (from clients + non-clients) |

**RR Loop Prevention:**
- **ORIGINATOR_ID** — Original router's RID
- **CLUSTER_LIST** — Cluster IDs traversed (reject if own cluster-id seen)

---

## 🔧 Configuration Examples

### Cisco Basic BGP
```cisco
router bgp 65001
 bgp router-id 1.1.1.1
 bgp log-neighbor-changes
 no bgp default ipv4-unicast
!
 address-family ipv4 unicast
  network 192.168.1.0 mask 255.255.255.0
  neighbor 10.1.1.2 remote-as 65002
  neighbor 10.1.1.2 description eBGP-to-AS65002
  neighbor 10.1.1.2 activate
  neighbor 10.1.1.2 soft-reconfiguration inbound
  neighbor 10.1.1.2 route-map INBOUND in
  neighbor 10.1.1.2 route-map OUTBOUND out
 exit-address-family
!
! iBGP peer
 address-family ipv4 unicast
  neighbor 10.10.10.2 remote-as 65001
  neighbor 10.10.10.2 update-source Loopback0
  neighbor 10.10.10.2 activate
  neighbor 10.10.10.2 next-hop-self
 exit-address-family
!
route-map INBOUND permit 10
 match ip address prefix-list ALLOWED
 set local-preference 200
!
route-map OUTBOUND permit 10
 match ip address prefix-list MY_PREFIXES
 set community 65001:100
```

### Juniper BGP
```juniper
protocols {
    bgp {
        group eBGP-PEERS {
            type external;
            peer-as 65002;
            local-as 65001;
            neighbor 10.1.1.2 {
                import INBOUND;
                export OUTBOUND;
            }
        }
        group iBGP-PEERS {
            type internal;
            local-address 10.10.10.1;
            neighbor 10.10.10.2 {
                next-hop-self;
            }
        }
    }
}
policy-options {
    policy-statement INBOUND {
        term ALLOW {
            from prefix-list ALLOWED;
            then { local-preference 200; accept; }
        }
    }
    policy-statement OUTBOUND {
        term MY_PREFIXES {
            from prefix-list MY_PREFIXES;
            then { community add MY_COMM; accept; }
        }
    }
    community MY_COMM members 65001:100;
}
```

### BGP Route Reflector (Cisco)
```cisco
router bgp 65001
 address-family ipv4 unicast
  neighbor 10.10.10.2 remote-as 65001
  neighbor 10.10.10.2 update-source Loopback0
  neighbor 10.10.10.2 route-reflector-client
  neighbor 10.10.10.3 remote-as 65001
  neighbor 10.10.10.3 update-source Loopback0
  neighbor 10.10.10.3 route-reflector-client
  bgp cluster-id 1.1.1.1
 exit-address-family
```

---

## 📋 Summary Checklist

- [ ] BGP = Path Vector, TCP/179, AS_PATH loop prevention
- [ ] eBGP: TTL=1, next-hop changed, AS prepended
- [ ] iBGP: TTL=255, next-hop preserved, split horizon (no iBGP→iBGP)
- [ ] Attributes: LOCAL_PREF (outbound), MED (inbound hint), COMMUNITY (policy)
- [ ] Decision process: Weight → LOCAL_PREF → AS_PATH → ORIGIN → MED → eBGP>iBGP → IGP cost → RID
- [ ] iBGP scaling: Route Reflectors (hierarchical) or Confederations (sub-AS)
- [ ] RR reflects: Client→All, Non-Client→Clients only, RR→All

---

## 🧪 Quick Self-Test

<details>
<summary><b>Q1: Why does iBGP not modify AS_PATH?</b></summary>
AS_PATH carries the inter-AS path. Inside an AS, the path doesn't change — iBGP only distributes externally learned paths.
</details>

<details>
<summary><b>Q2: What is the iBGP split horizon rule?</b></summary>
Routes learned from an iBGP peer are NOT advertised to other iBGP peers.
</details>

<details>
<summary><b>Q3: How does a Route Reflector prevent loops?</b></summary>
CLUSTER_LIST (tracks cluster IDs) and ORIGINATOR_ID (original RID). Rejects if own cluster-id seen.
</details>

<details>
<summary><b>Q4: What attribute controls OUTBOUND traffic preference?</b></summary>
LOCAL_PREF (highest wins). Set locally, sent to iBGP peers.
</details>

<details>
<summary><b>Q5: What attribute hints to UPSTREAM which path to prefer?</b></summary>
MED (Multi-Exit Discriminator). Lower preferred. Non-transitive (not passed beyond adjacent AS).
</details>

---

## 📚 Further Reading

- **RFC 4271** — BGP-4
- **RFC 4456** — BGP Route Reflection
- **RFC 5065** — BGP Confederations
- **RFC 7911** — BGP Add-Paths
- **RFC 8092** — BGP Large Communities
- **RFC 8326** — Graceful BGP Session Shutdown
- Halabi, *Internet Routing Architectures* (BGP bible)
- [Lab 06.3: BGP Basics](../../labs/06-bgp-basics/README.md)
- [Module 06.11: BGP in Practice](../11-bgp-in-practice/README.md)
- [Module 15.2: AS & Peering](../../15-modern-internet-architecture/02-autonomous-systems-peering/README.md)

---

<div align="center">

**[⬆ Top](#065-path-vector-bgp)** | **[⬅ Prev: Link State Protocols](../04-link-state-protocols/README.md)** | **[📖 Module Index](../README.md)** | **[➡ Next: Interior vs Exterior Gateway Protocols →](../06-interior-vs-exterior-gateway-protocols/README.md)**

</div>