[Home](../../README.md)
> [Module 15: Modern Internet Architecture](../README.md)
> 02. Autonomous Systems & Peering

[← Previous Topic](../01-internet-architecture-evolution/README.md)
[Module Index](../README.md)
[Next Topic →](../03-content-delivery-networks/README.md)

---

# 02. Autonomous Systems & Peering

[Home](../../README.md) > [Module 15](../README.md) > Autonomous Systems & Peering

---

## Overview

Autonomous Systems (ASes) are the fundamental building blocks of Internet topology. Peering—the business and technical relationships between ASes—determines how traffic flows, who pays whom, and the resilience of global connectivity.

---

## Autonomous System Fundamentals

### What is an AS?
- **Definition**: A collection of IP networks and routers under a single administrative domain
- **Identification**: 16-bit (ASN 1–65535) or 32-bit (ASN 65536–4294967295) Autonomous System Number
- **Policy**: Single, clearly defined routing policy to the Internet

```mermaid
graph LR
    subgraph AS65001[AS 65001: Enterprise]
        R1[Router A]
        R2[Router B]
        NET1[10.0.0.0/8]
    end

    subgraph AS65002[AS 65002: ISP]
        R3[Router C]
        R4[Router D]
        NET2[192.0.2.0/24]
    end

    R1 -. BGP Session .- R3
    R2 -. BGP Session .- R4

    style AS65001 fill:#e1f5fe
    style AS65002 fill:#fff3e0
```

### AS Classification

| Type | Description | Examples | Typical Degree |
|------|-------------|----------|----------------|
| **Tier 1** | Global reach via settlement-free peering only | AT&T (7018), Lumen (3356), GTT (3257) | 50–100+ peers |
| **Tier 2** | Regional/national, buys transit from Tier 1 | Comcast (7922), DTAG (3320) | 20–100 peers |
| **Tier 3 / Access** | Last-mile, stub networks, enterprises | Universities, small ISPs, companies | 1–5 upstreams |
| **Content/Cloud** | Heavy egress, peers widely | Google (15169), Cloudflare (13335), AWS (16509) | 1000+ peers |
| **CDN/Edge** | Distributed PoPs, anycast | Fastly (54113), Akamai (20940) | 500+ peers |

---

## Peering Relationships

### 1. Settlement-Free Peering (SFP)
- **Definition**: Mutual exchange of traffic at roughly equal volume/value
- **No money changes hands** for traffic
- **Requirements**: Similar traffic ratios, geographic diversity, 24/7 NOC
- **Locations**: IXPs (primary), Private Network Interconnects (PNIs)

```mermaid
graph TB
    subgraph "Settlement-Free Peering"
        A[AS 15169: Google] <-- "~1:1 ratio<br/>No payment" --> B[AS 13335: Cloudflare]
    end

    subgraph "Paid Transit"
        C[AS 65001: Enterprise] -- "Pays $/Mbps" --> D[AS 3356: Lumen]
    end

    subgraph "Partial Transit / Paid Peering"
        E[AS 65002: Regional ISP] -- "Pays for<br/>specific routes" --> F[AS 174: Cogent]
    end
```

### 2. Paid Transit (Customer → Provider)
- **Customer** pays **Provider** for full Internet routes
- **Provider** announces customer routes to peers/upstreams
- **SLA**: Uptime, latency, support tiers

### 3. Paid Peering / Partial Transit
- **Hybrid**: Payment for specific route sets (e.g., only Tier 1 routes)
- **Common**: Content networks paying eyeball networks for direct access

---

## Peering Decision Factors

### Technical Criteria
| Factor | Threshold / Guidance |
|--------|---------------------|
| **Traffic Volume** | > 1 Gbps sustained (varies by network) |
| **Traffic Ratio** | 1:1 to 2:1 (inbound:outbound) for SFP |
| **Geographic Diversity** | ≥ 3 IXPs or PNIs in different metros |
| **NOC Availability** | 24/7, < 15 min response |
| **Route Announcements** | Clean, aggregated, no leaks |
| **Prefix Count** | Reasonable for network size |

### Business Criteria
- **Strategic value**: Access to eyeballs or content
- **Cost avoidance**: Transit savings > peering costs (ports, cross-connects, ops)
- **Competitive dynamics**: Peering with rivals vs. customers

---

## Internet Exchange Points (IXPs)

### IXP Role
- **Shared Layer 2 fabric** (typically Ethernet)
- **Route servers** for multilateral peering (MLPA)
- **Bilateral peering** (BLPA) via direct BGP sessions

### Major IXPs by Traffic (2024)
| IXP | Location | Peak Traffic | Participants |
|-----|----------|--------------|--------------|
| **DE-CIX Frankfurt** | Germany | 18+ Tbps | 1000+ |
| **AMS-IX** | Amsterdam | 12+ Tbps | 900+ |
| **LINX** | London | 6+ Tbps | 900+ |
| **Equinix IX** | Global (NY, DC, SV, etc.) | 5+ Tbps each | 500+ |
| **NYIIX** | New York | 4+ Tbps | 400+ |

### Route Server vs. Bilateral

```mermaid
graph TB
    subgraph "Multilateral Peering (Route Server)"
        RS[Route Server]
        A1[AS A] --> RS
        A2[AS B] --> RS
        A3[AS C] --> RS
        RS --> A1
        RS --> A2
        RS --> A3
    end

    subgraph "Bilateral Peering"
        B1[AS A] <-- BGP --> B2[AS B]
        B2 <-- BGP --> B3[AS C]
        B1 <-- BGP --> B3
    end
```

| Aspect | Route Server (MLPA) | Bilateral (BLPA) |
|--------|---------------------|------------------|
| **Sessions** | 1 per participant | N×(N-1)/2 |
| **Policy Control** | Limited (communities) | Full per-neighbor |
| **Scalability** | Excellent | Poor at scale |
| **Use Case** | Small/medium, open peering | Large, selective peering |

---

## Peering Policy Types

### Open Peering
- **Policy**: Peer with anyone meeting technical requirements
- **Examples**: Hurricane Electric (6939), many CDNs
- **Pros**: Maximum reach, low ops overhead
- **Cons**: Risk of congestion, route leaks

### Selective Peering
- **Policy**: Peer based on traffic volume, ratio, strategic value
- **Examples**: Tier 1s, large eyeball networks
- **Pros**: Control, quality
- **Cons**: Higher ops cost, negotiation time

### Restrictive / No Peering
- **Policy**: Only paid transit or very few peers
- **Examples**: Some Tier 1s (historically), security-sensitive networks

---

## BGP Communities for Peering

| Community | Purpose | Example |
|-----------|---------|---------|
| **65000:0** | NO_EXPORT | Don't announce to eBGP peers |
| **65001:100** | Prepend 1x to peers | Traffic engineering |
| **65001:200** | Prepend 2x to peers | De-prefer path |
| **65002:peer-as** | Announce to specific peer | Selective announcement |
| **65003:ixp-id** | IXP-specific policy | DE-CIX, AMS-IX tagging |
| **RPKI ROA** | Origin validation | `ROA: 15169 8.8.8.0/24 maxlen 24` |

---

## PeeringDB: The Directory of Record

- **peeringdb.com** — Public database of networks, IXPs, facilities
- **Key data**: ASN, policy, IXP presence, contacts, traffic ratios
- **API**: Automate peering requests, provisioning
- **Essential tool** for peering coordinators

---

## Modern Peering Challenges

<details>
<summary><strong>1. Traffic Asymmetry</strong></summary>

- Content networks (Netflix, YouTube) send 10:1 or 100:1 ratios
- Eyeball networks demand payment for "unequal" exchange
- **Solutions**: Paid peering, caching appliances (Open Connect, Google Global Cache)
</details>

<details>
<summary><strong>2. IXP Congestion</strong></summary>

- Popular IXPs hit port capacity (100G/400G)
- **Solutions**: PNIs (private interconnects), 400G/800G migration, distributed IXP fabrics
</details>

<details>
<summary><strong>3. Route Leaks & Hijacks</strong></summary>

- Accidental or malicious re-announcement of prefixes
- **Defense**: RPKI ROAs, IRR filtering, BGPsec (emerging), ASPA
</details>

<details>
<summary><strong>4. Cloud & Multi-Homing</strong></summary>

- Enterprises multi-home to AWS, Azure, GCP + traditional ISPs
- **Challenge**: Consistent policy across diverse upstreams
- **Tools**: BGP communities, flowspec, SRv6 for steering
</details>

---

## Peering Strategy Checklist

- [ ] Document peering policy (public or on PeeringDB)
- [ ] Register on PeeringDB with accurate data
- [ ] Join relevant IXPs (geographic + peer alignment)
- [ ] Configure route server + bilateral sessions
- [ ] Implement RPKI ROAs for all prefixes
- [ ] Set up IRR objects (RADB, ALTDB) for route filtering
- [ ] Monitor peering health: utilization, errors, prefix counts
- [ ] Regular peering reviews (quarterly): traffic, cost, strategic value
- [ ] Automate peering requests via PeeringDB API

---

## Further Reading

- **RFC 7454** — BGP Operations and Security
- **RFC 9234** — BGP Prefix Origin Validation (RPKI)
- **RFC 9235** — Autonomous System Provider Authorization (ASPA)
- **Griffin, Wilfong** — "An Analysis of BGP Convergence Properties" (1999)
- **Labovitz et al.** — "Internet Routing Instability" (SIGCOMM 1997)
- **PeeringDB** — <https://peeringdb.com>
- **CAIDA AS Relationships** — <https://caida.org/data/as-relationships/>
- **Euro-IX** — <https://euro-ix.net> (IXP federation)

---

## Summary

| Concept | Key Takeaway |
|---------|--------------|
| **AS** | Administrative boundary for routing policy |
| **SFP** | Mutual benefit, no payment, ~symmetric traffic |
| **Transit** | Customer pays provider for full Internet |
| **IXP** | Shared fabric for cost-effective interconnection |
| **Route Server** | Scales multilateral peering; bilateral for control |
| **Policy** | Open → Selective → Restrictive spectrum |
| **Security** | RPKI ROAs + ASPA + IRR filtering = baseline |

---

*Previous: [01. Internet Architecture Evolution](../01-internet-architecture-evolution/README.md) | Next: [03. Content Delivery Networks](../03-content-delivery-networks/README.md)*

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Routing (Module 06)](../06-routing/README.md) | Bgp | BGP peering |
| [Network Devices (Module 11)](../11-network-devices-and-infrastructure/README.md) | Ixp | IXP infrastructure |
| [Network Security (Module 09)](../09-network-security/README.md) | Secure Routing | RPKI |


<div align="center">
**[⬆ Back to Top](#02-autonomous-systems-peering)** | **[📖 Module Index](../README.md)** | **[← Previous](../01-internet-architecture-evolution/README.md)** | **[Next →](../03-content-delivery-networks/README.md)**
</div>
