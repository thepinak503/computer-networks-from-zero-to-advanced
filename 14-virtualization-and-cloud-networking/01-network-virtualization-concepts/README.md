[Home](../../README.md) > [Module 14](../README.md) > Network Virtualization Concepts

# Network Virtualization Concepts

Network virtualization decouples **network services** from the **underlying physical infrastructure**. It enables multiple virtual networks to coexist on a shared physical substrate, each with its own topology, addressing, and policies.

---

## Overlay vs Underlay

| Aspect | **Underlay** | **Overlay** |
|--------|--------------|-------------|
| **Definition** | Physical network: switches, routers, links, fiber | Virtual network built on top of underlay |
| **Addressing** | Physical IPs, MACs, VLANs | Virtual IPs, MACs, VNIs |
| **Control Plane** | Distributed (OSPF, IS-IS, BGP) | Centralized (SDN controller) or distributed (EVPN) |
| **Encapsulation** | None (native) | VXLAN, GRE, Geneve, NVGRE |
| **Scalability** | Limited by VLAN (4094), MAC table size | 16M+ VNIs, decoupled from physical topology |
| **Multi-tenancy** | VLAN, VRF | Network slices, micro-segmentation |

```mermaid
graph TB
    subgraph Overlay["Overlay Network (Virtual)"]
        direction TB
        VM1[VM/Tenant A] --- VTEP1[VTEP]
        VM2[VM/Tenant B] --- VTEP2[VTEP]
        VM3[VM/Tenant A] --- VTEP3[VTEP]
    end

    subgraph Underlay["Underlay Network (Physical)"]
        direction TB
        Leaf1[Leaf Switch] --- Spine1[Spine Switch]
        Leaf2[Leaf Switch] --- Spine1
        Leaf3[Leaf Switch] --- Spine1
    end

    VTEP1 -.->|VXLAN/UDP| Leaf1
    VTEP2 -.->|VXLAN/UDP| Leaf2
    VTEP3 -.->|VXLAN/UDP| Leaf3

    classDef overlay fill:#e3f2fd,stroke:#1565c0;
    classDef underlay fill:#fff3e0,stroke:#ef6c00;
    class Overlay overlay;
    class Underlay underlay;
```

---

## Encapsulation Protocols

<details>
<summary>VXLAN (RFC 7348) — Most Common</summary>

- **Header**: 8 bytes (Flags + 24-bit VNI + Reserved)
- **Transport**: UDP port 4789
- **MTU Impact**: +50 bytes → requires underlay MTU ≥ 1550 (jumbo frames recommended)
- **Control Plane**: None (flood-and-learn) or BGP EVPN
- **VNI Space**: 24-bit = 16,777,216 networks
</details>

<details>
<summary>Geneve (RFC 8926) — Extensible</summary>

- **Header**: Variable (options via TLV)
- **Transport**: UDP port 6081
- **Use Case**: AWS GWLB, OpenShift, OVN
- **Advantage**: Metadata/carries OAM, telemetry
</details>

<details>
<summary>GRE (RFC 2784) — Legacy</summary>

- **Header**: 4+ bytes (protocol type, key, checksum, sequence)
- **Transport**: IP protocol 47
- **Limitation**: No entropy for ECMP hashing
</details>

<details>
<summary>NVGRE (RFC 7637) — Microsoft</summary>

- **Header**: 8 bytes (TNI 24-bit, flow ID)
- **Transport**: IP protocol 47 (GRE)
- **Use Case**: Hyper-V Network Virtualization
</details>

---

## Control Plane Models

| Model | Description | Examples |
|-------|-------------|----------|
| **Flood & Learn** | Data-plane learning (like traditional L2) | VXLAN without EVPN |
| **Centralized Controller** | SDN controller programs all VTEPs | VMware NSX, OpenDaylight |
| **Distributed (BGP EVPN)** | BGP distributes MAC/IP routes | VXLAN/EVPN (standard) |
| **Hybrid** | Controller for policy, BGP for reachability | Cisco ACI, Juniper Contrail |

---

## Virtual Network Constructs

| Construct | Scope | Isolation Mechanism |
|-----------|-------|---------------------|
| **VLAN** | L2 segment (single broadcast domain) | 802.1Q tag (12-bit = 4094) |
| **VRF** | L3 routing instance | Separate RIB/FIB per tenant |
| **VXLAN/VNI** | L2 segment over L3 | 24-bit VNI, UDP encapsulation |
| **EVPN Instance** | L2/L3 VPN service | RT/RD (Route Target/Route Distinguisher) |
| **Network Policy** | Micro-segmentation | Labels, selectors, L3/L4/L7 rules |

---

## Use Cases

<details>
<summary>Data Center Multi-Tenancy</summary>

- Each tenant gets isolated L2/L3 domain
- Overlapping IP addresses allowed (per-tenant VRF)
- Policy enforcement at VTEP or distributed firewall
</details>

<details>
<summary>Workload Mobility (vMotion)</summary>

- VM moves across hosts, keeps same IP/MAC
- VTEP updates EVPN route (Type 2) → traffic follows
- Underlay unchanged (IP fabric)
</details>

<details>
<summary>Disaster Recovery / Stretch L2</summary>

- Same VNI across geographically separated DCs
- EVPN multihoming (active-active or active-standby)
- Requires low-latency, high-bandwidth DCI
</details>

<details>
<summary>Container/Cloud Networking</summary>

- Each pod/container gets virtual interface
- CNI plugins create per-pod network stack
- Overlay (Flannel VXLAN, Calico IP-in-IP) or routing (Calico BGP, Cilium eBPF)
</details>

---

## Key Challenges

| Challenge | Mitigation |
|-----------|------------|
| **MTU Fragmentation** | Jumbo frames (9000), PMTUD, DF bit handling |
| **ECMP Hashing** | UDP source port entropy (flow-based) |
| **Broadcast/Unknown Unicast** | EVPN suppresses flood via MAC/IP advertisement |
| **Scalability** | Hierarchical design, route aggregation, ARP/ND suppression |
| **Security** | Encryption (IPsec, WireGuard), micro-segmentation, zero trust |

---

## Related Topics

- [Module 04: VLANs (802.1Q)](../04-data-link-layer/09-vlans/README.md) — L2 segmentation foundation
- [Module 05: IPsec (AH, ESP, IKE)](../05-network-layer/15-ipsec/README.md) — Encryption for overlays
- [Module 11: Data Center Topologies](../11-network-devices-and-infrastructure/07-data-center-topologies/README.md) — Leaf-spine, Clos for underlay
- [VXLAN & EVPN](02-vxlan-evpn/README.md) — Industry-standard overlay implementation
- [Module 16: SRv6](../16-advanced-networking/02-segment-routing-srv6/README.md) — Next-gen overlay with SRv6

---

## Summary

| Concept | Key Takeaway |
|---------|--------------|
| **Overlay** | Virtual network decoupled from physical topology |
| **VXLAN** | Dominant encapsulation: 24-bit VNI, UDP/4789 |
| **EVPN** | BGP-based control plane: MAC/IP learning, multihoming |
| **Control Plane** | Flood-and-learn (simple) → Centralized (SDN) → Distributed BGP EVPN (scale) |
| **MTU** | Plan for +50 bytes overhead; enable jumbo frames |

---

**Next:** [VXLAN & EVPN](02-vxlan-evpn/README.md)