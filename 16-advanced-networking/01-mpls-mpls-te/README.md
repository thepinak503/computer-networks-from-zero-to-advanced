[Home](../../README.md)
> [Module 16: Advanced Networking Concepts](../README.md)
> MPLS & MPLS Traffic Engineering

[← Previous Topic](../README.md)
[Module Index](../README.md)
[Next Topic →](../02-segment-routing/README.md)

---

# MPLS & MPLS Traffic Engineering

**Multi-Protocol Label Switching (MPLS)** transforms packet forwarding by using labels instead of IP lookups. **MPLS-TE** extends this with constraint-based path computation for traffic optimization.

## Learning Objectives

- [ ] Understand MPLS label structure and forwarding operations
- [ ] Configure LDP and RSVP-TE for label distribution
- [ ] Implement MPLS-TE with CSPF path computation
- [ ] Design FRR (Fast Reroute) protection schemes
- [ ] Analyze MPLS OAM for fault detection

---

## MPLS Label Structure

```mermaid
graph LR
    A[20-bit Label] --> B[3-bit TC/Exp]
    B --> C[1-bit S/BoS]
    C --> D[8-bit TTL]
```

| Field | Bits | Description |
|-------|------|-------------|
| Label | 20 | Forwarding equivalence class |
| TC/Exp | 3 | Traffic Class (QoS) |
| S/BoS | 1 | Bottom of Stack |
| TTL | 8 | Time to Live |

---

## Label Operations

| Operation | Description | Use Case |
|-----------|-------------|----------|
| **Push** | Add label(s) | Ingress LER, label stacking |
| **Swap** | Replace top label | Transit LSR |
| **Pop** | Remove top label | Penultimate Hop Popping (PHP), Egress LER |

---

## LDP vs RSVP-TE Comparison

| Aspect | LDP | RSVP-TE |
|--------|-----|---------|
| **Path Control** | Hop-by-hop (IGP) | Explicit path |
| **State** | Soft state | Hard state (refresh) |
| **TE Support** | Limited | Full CSPF |
| **FRR** | LFA/RLFA | Path/Node/Link protection |
| **Scalability** | High | Moderate |

---

## MPLS-TE Key Concepts

<details>
<summary><strong>Constraint-Based Path Computation (CSPF)</strong></summary>

- Uses **TE Database** (extensions to OSPF-TE/ISIS-TE)
- Constraints: bandwidth, affinity, SRLG, latency
- Computes explicit path avoiding constraints violations
- Re-optimizes on network changes (make-before-break)
</details>

<details>
<summary><strong>Fast Reroute (FRR)</strong></summary>

| Protection Type | Scope | Recovery Time |
|----------------|-------|---------------|
| Link Protection | Single link | < 50ms |
| Node Protection | Bypass node | < 50ms |
| SRLG Protection | Shared risk group | < 50ms |
| Path Protection | End-to-end backup | < 50ms |

</details>

<details>
<summary><strong>DiffServ-Aware TE (DS-TE)</strong></summary>

- **Class Types (CT)**: 0-7 mapping to bandwidth pools
- **Bandwidth Constraints**: MAM (Maximum Allocation) vs RDM (Russian Dolls)
- **Preemption**: Priority-based (setup/hold priorities 0-7)
</details>

---

## MPLS OAM Toolset

```mermaid
graph TD
    A[MPLS OAM] --> B[Connectivity Verification]
    A --> C[Fault Management]
    A --> D[Performance Monitoring]
    
    B --> B1[LSP Ping]
    B --> B2[LSP Traceroute]
    B --> B3[BFD for MPLS]
    
    C --> C1[AIS/RDI]
    C --> C2[Continuity Check]
    
    D --> D1[DM/LM]
    D --> D2[SLM/SLR]
```

---

## Cross-References

| Module | Topic | Relationship |
|--------|-------|--------------|
| [Module 05](../../05-forwarding-plane/README.md) | Forwarding Plane | Label switching vs IP lookup |
| [Module 06](../../06-routing-control-plane/README.md) | Traffic Engineering | RSVP-TE extensions to IGP |
| [Module 14](../../14-service-provider-mpls/README.md) | L3VPN/L2VPN | MPLS as VPN transport |
| [Module 15](../../15-carrier-networks/README.md) | Carrier Networks | Seamless MPLS, Unified MPLS |

---

## Hands-On Lab

```bash
# Enable MPLS on Linux
sysctl -w net.mpls.conf.eth0.input=1
sysctl -w net.mpls.platform_labels=1048575

# Configure LDP (FRR)
ldpd -d -f ldpd.conf

# RSVP-TE with CSPF
rsvp-te --cspf --te-db ospf-te
```

---

## Further Reading

- [RFC 3031](https://tools.ietf.org/html/rfc3031) - MPLS Architecture
- [RFC 3209](https://tools.ietf.org/html/rfc3209) - RSVP-TE
- [RFC 5036](https://tools.ietf.org/html/rfc5036) - LDP
- [RFC 4090](https://tools.ietf.org/html/rfc4090) - MPLS FRR
- [MPLS Fundamentals](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/mpls/configuration/xe-3s/mp-xe-3s-book.html)

---

[<< Module 16 Index](../README.md) | [Next: Segment Routing >>](../02-segment-routing/README.md)

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Network Layer (Module 05)](../05-network-layer/README.md) | Forwarding | Label switching |
| [Routing (Module 06)](../06-routing/README.md) | Te | MPLS-TE |
| [Cloud Networking (Module 14)](../14-virtualization-and-cloud-networking/README.md) | Vxlan | MPLS vs VXLAN |


<div align="center">
**[⬆ Back to Top](#mpls-mpls-traffic-engineering)** | **[📖 Module Index](../README.md)** | **[← Previous](../README.md)** | **[Next →](../02-segment-routing/README.md)**
</div>
