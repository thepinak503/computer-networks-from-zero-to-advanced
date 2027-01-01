[Home](../../README.md) > [Module 14](../README.md) > VXLAN & EVPN

# VXLAN & EVPN

**VXLAN** (Virtual Extensible LAN, RFC 7348) provides L2 overlay over L3 underlay. **EVPN** (Ethernet VPN, RFC 7432/8365) adds a BGP-based control plane for MAC/IP advertisement, multihoming, and integrated routing/bridging (IRB).

---

## VXLAN Packet Format

```
┌─────────────────────────────────────────────────────────────────┐
│                    Outer Ethernet Header                        │
├─────────────────────────────────────────────────────────────────┤
│                    Outer IPv4/IPv6 Header                       │
├─────────────────────────────────────────────────────────────────┤
│                         UDP Header                              │
│                    Src Port: Dynamic                            │
│                    Dst Port: 4789 (IANA)                        │
├─────────────────────────────────────────────────────────────────┤
│                         VXLAN Header (8 bytes)                  │
│  ┌─────┬─────┬─────┬─────┬─────┬─────┬─────┬─────┐             │
│  │R R R R│R R R I│         Reserved (24 bits)         │  (Flags)│
│  ├─────┴─────┴─────┴─────┴─────┴─────┴─────┴─────┤             │
│  │              VXLAN Network Identifier (VNI) 24-bit        │  │
│  ├──────────────────────────────────────────────────────────┤  │
│  │                      Reserved (8 bits)                   │  │
│  └──────────────────────────────────────────────────────────┘  │
├─────────────────────────────────────────────────────────────────┤
│                    Inner Ethernet Frame                         │
│  Inner MAC Src | Inner MAC Dst | EtherType | Payload | FCS     │
└─────────────────────────────────────────────────────────────────┘
```

- **VNI**: 24-bit identifier (16M segments) — separates tenants/segments
- **UDP Src Port**: Hash of inner packet (entropy for ECMP)
- **Flags**: `I` bit = 1 (VNI valid), others reserved

---

## EVPN Route Types (RFC 7432, 8365, 9135)

| Route Type | Name | Purpose | Key Fields |
|------------|------|---------|------------|
| **Type 1** | Ethernet Auto-Discovery (EAD) | ES discovery, aliasing, multihoming | ESI, EVI, MPLS Label |
| **Type 2** | MAC/IP Advertisement | Host reachability (MAC + optional IP) | MAC, IP, VNI, ESI, MPLS Label |
| **Type 3** | Inclusive Multicast Ethernet Tag (IMET) | BUM forwarding, VTEP discovery | VNI, IP (VTEP), PMSI Tunnel |
| **Type 4** | Ethernet Segment (ES) | DF election, split-horizon | ESI, IP (VTEP) |
| **Type 5** | IP Prefix Route | L3 routing (inter-subnet, external) | IP Prefix, GW IP, VNI, RT |
| **Type 6** | L2 EVPN Route (RFC 9135) | ARP/ND suppression | MAC, IP, VNI |

```mermaid
sequenceDiagram
    participant Host1
    participant VTEP1
    participant BGP
    participant VTEP2
    participant Host2

    Host1->>VTEP1: ARP/ND for Host2
    VTEP1->>BGP: Type 2 Route (MAC1, IP1, VNI, ESI)
    BGP->>VTEP2: Type 2 Route (MAC1, IP1, VNI, ESI)
    VTEP2->>Host2: Learn MAC1/IP1 in local table

    Note over VTEP1,VTEP2: Type 3 (IMET) for BUM<br/>Type 5 for L3 routing<br/>Type 1/4 for Multihoming
```

---

## VXLAN VTEP Operations

| Operation | Mechanism |
|-----------|-----------|
| **MAC Learning** | Data-plane (flood-and-learn) or Control-plane (EVPN Type 2) |
| **BUM Handling** | Ingress replication (head-end) or EVPN IMET (Type 3) + PIM |
| **ARP/ND Suppression** | EVPN Type 2 carries IP → proxy ARP/ND at VTEP |
| **ECMP Load Balancing** | UDP source port = hash(inner 5-tuple) |
| **VTEP Discovery** | EVPN Type 3 (IMET) advertises VTEP IP per VNI |

---

## EVPN Multihoming

```mermaid
graph TB
    subgraph DC1["Data Center 1"]
        ES1[Ethernet Segment<br/>ESI: 00:11:22:33:44:55:66:77:88:99]
        VTEP1[VTEP-1<br/>Leaf-1]
        VTEP2[VTEP-2<br/>Leaf-2]
    end

    Host[Host/Server] --- ES1
    ES1 --- VTEP1
    ES1 --- VTEP2

    VTEP1 -.->|Type 1 EAD/ES| BGP[BGP EVPN]
    VTEP2 -.->|Type 1 EAD/ES| BGP

    classDef es fill:#fce4ec,stroke:#c2185b;
    class ES1 es;
```

| Mode | Description | Use Case |
|------|-------------|----------|
| **Active-Active** | Both VTEPs forward; split-horizon + DF election | High availability, bandwidth |
| **Active-Standby** | One VTEP active, other backup | Simpler, legacy LAG replacement |
| **Single-Homed** | ESI = 0, no multihoming | End-host, no redundancy needed |

- **ESI** (Ethernet Segment Identifier): 10-byte unique ID per segment
- **DF Election** (Designated Forwarder): Per-EVI, based on ESI hash (Type 4 route)
- **Split Horizon**: Prevents loops — routes learned from ES not re-advertised to same ES

---

## Integrated Routing & Bridging (IRB) — RFC 9135

| Mode | Description | Gateway Placement |
|------|-------------|-------------------|
| **Asymmetric IRB** | Ingress VTEP routes, egress VTEP bridges | GW on ingress VTEP |
| **Symmetric IRB** | Both VTEPs route; L3 VNI for inter-subnet | GW on every VTEP (distributed) |

```mermaid
graph LR
    subgraph Symmetric["Symmetric IRB (Recommended)"]
        VTEP1[VTEP-1<br/>L2 VNI 100<br/>L3 VNI 1000]
        VTEP2[VTEP-2<br/>L2 VNI 200<br/>L3 VNI 1000]
        VTEP1 -->|L3 VNI 1000| VTEP2
    end

    subgraph Asymmetric["Asymmetric IRB (Legacy)"]
        VTEP3[VTEP-3<br/>L2 VNI 100]
        VTEP4[VTEP-4<br/>L2 VNI 200]
        VTEP3 -.->|Ingress routes| VTEP4
    end
```

---

## EVPN Route Targets (RT) & Route Distinguishers (RD)

| Attribute | Format | Purpose |
|-----------|--------|---------|
| **RD** | `ASN:NN` or `IP:NN` | Makes routes unique per EVI/VRF |
| **RT (Import)** | `ASN:NN` | Controls which routes are imported |
| **RT (Export)** | `ASN:NN` | Tags routes when advertised |

```text
Example EVI Configuration:
  EVI 100 (VNI 10100):
    RD: 65000:100
    RT Import: 65000:100
    RT Export: 65000:100
    RT Import (Shared): 65000:999  (for common services)
```

---

## EVPN vs Traditional L2VPN (VPLS)

| Feature | VPLS (LDP/BGP) | EVPN (BGP) |
|---------|----------------|------------|
| **Control Plane** | LDP (mesh) or BGP-AD | BGP only (single protocol) |
| **Multihoming** | Complex (H-VPLS, BGP-AD) | Native (Type 1/4, ESI) |
| **MAC Learning** | Data-plane (flood) | Control-plane (Type 2) |
| **ARP/ND Suppression** | No | Yes (Type 2 carries IP) |
| **L3 Integration** | Separate (L3VPN) | Native (Type 5, IRB) |
| **Scalability** | Limited by mesh | Route reflectors, hierarchical |

---

## Linux VXLAN Configuration

```bash
# Create VXLAN interface
ip link add vxlan100 type vxlan id 100 dstport 4789 \
    local 10.0.1.10 nolearning

# Add to bridge
ip link set vxlan100 master br100
ip link set vxlan100 up

# FDB entries (manual or via EVPN)
bridge fdb add 00:11:22:33:44:55 dev vxlan100 dst 10.0.2.20 self permanent
```

---

## Related Topics

- [Network Virtualization Concepts](01-network-virtualization-concepts/README.md) — Overlay/underlay fundamentals
- [Module 04: VLANs](../04-data-link-layer/09-vlans/README.md) — L2 segmentation (VLAN vs VXLAN)
- [Module 06: BGP EVPN](../06-routing/11-bgp-in-practice/README.md) — BGP extensions for EVPN
- [Module 11: Data Center Topologies](../11-network-devices-and-infrastructure/07-data-center-topologies/README.md) — Leaf-spine for VXLAN fabric
- [Module 16: SRv6](../16-advanced-networking/02-segment-routing-srv6/README.md) — SRv6 as EVPN successor
- [Linux Network Namespaces](03-linux-network-namespaces/README.md) — VXLAN in netns

---

## Summary

| Component | Key Point |
|-----------|-----------|
| **VXLAN** | UDP/4789, 24-bit VNI, +50B overhead |
| **EVPN Type 2** | MAC+IP advertisement (control-plane learning) |
| **EVPN Type 3** | IMET for BUM, VTEP discovery |
| **EVPN Type 5** | IP Prefix routes (L3, inter-subnet) |
| **Multihoming** | ESI + Type 1/4, Active-Active with DF election |
| **IRB** | Symmetric (distributed GW) preferred |
| **RT/RD** | Route Target (policy), Route Distinguisher (uniqueness) |

---

**Previous:** [Network Virtualization Concepts](01-network-virtualization-concepts/README.md) | **Next:** [Linux Network Namespaces](03-linux-network-namespaces/README.md)