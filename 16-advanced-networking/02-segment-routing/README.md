[Home](../../README.md)
> [Module 16: Advanced Networking Concepts](../README.md)
> Segment Routing (SR)

[← Previous Topic](../01-mpls-mpls-te/README.md)
[Module Index](../README.md)
[Next Topic →](../03-data-plane-programming-p4/README.md)

---

# Segment Routing (SR)

**Segment Routing** simplifies traffic engineering by encoding paths as ordered lists of segments (SIDs) in the packet header, eliminating per-flow state in the network.

## Learning Objectives

- [ ] Understand Segment Routing architecture and SID types
- [ ] Configure SR-MPLS and SRv6 deployments
- [ ] Implement SR-TE with PCEP/SR-PCE
- [ ] Design TI-LFA for ultra-fast convergence
- [ ] Analyze SR Policy for intent-based networking

---

## Segment Routing Architecture

```mermaid
graph LR
    A[Ingress Node] --> B[Segment List: SID1, SID2, SID3]
    B --> C[Transit Nodes]
    C --> D[Egress Node]
    
    style A fill:#e1f5fe
    style D fill:#e8f5e9
```

### SID Types

| SID Type | SR-MPLS | SRv6 | Description |
|----------|---------|------|-------------|
| **Prefix SID** | Label | IPv6 Prefix | Node/prefix identifier |
| **Adjacency SID** | Label | IPv6 Prefix | Link-specific |
| **Node SID** | Label (global) | — | Globally unique node ID |
| **Binding SID** | Label | IPv6 Prefix | Policy binding |
| **Service SID** | — | IPv6 Prefix | L3VPN/EVPN service |

---

## SR-MPLS vs SRv6 Comparison

| Aspect | SR-MPLS | SRv6 |
|--------|---------|------|
| **Data Plane** | MPLS labels | IPv6 extension headers |
| **Header Overhead** | 4 bytes/label | 16 bytes base + 16/SRH |
| **SID Space** | 20-bit label | 128-bit IPv6 |
| **Interop** | Existing MPLS | Native IPv6 |
| **Programmability** | Limited | High (uSID, G-SID) |
| **HW Support** | Universal | Growing (ASIC/FPGA) |

---

## SR-TE with PCEP

```mermaid
sequenceDiagram
    participant PCC as PCC (Headend)
    participant PCE as SR-PCE
    participant Net as Network
    
    PCC->>PCE: PCReq (constraints: BW, latency, SRLG)
    PCE->>Net: Path computation (CSPF/TE-DB)
    PCE->>PCC: PCRep (SR Policy: <color, endpoint, candidate-paths>)
    PCC->>Net: Forward traffic per SR Policy
```

### SR Policy Structure

```yaml
sr-policy:
  name: "policy-to-dc2"
  color: 100
  endpoint: 2001:db8::2
  candidate-paths:
    - preference: 100
      type: explicit
      segment-list:
        - weight: 1
          segments:
            - sid: 16001  # Node SID
            - sid: 24002  # Adj SID
    - preference: 200
      type: dynamic
      constraints:
        bandwidth: 10G
        affinity: include-any 0x1
```

---

## Topology-Independent LFA (TI-LFA)

| Feature | LFA/RLFA | TI-LFA |
|---------|----------|--------|
| **Coverage** | ~60-80% | 100% (with SR) |
| **Protection** | Link/Node | Link/Node/SRLG |
| **Path** | Post-convergence | Post-convergence optimal |
| **Label Stack** | 1-2 labels | Variable (SR stack) |
| **Microloops** | Possible | Eliminated |

---

## SRv6 Programming

```mermaid
graph TD
    A[SRH - Segment Routing Header] --> B[Next Header]
    A --> C[Hdr Ext Len]
    A --> D[Routing Type = 4]
    A --> E[Segments Left]
    A --> F[Last Entry]
    A --> G[Flags]
    A --> H[Tag]
    A --> I[Segment List[N]]
    
    I --> I1[SID[0] - Active]
    I --> I2[SID[1] - Next]
    I --> I3[...]
```

### uSID (Micro-SID) Carrying

- Compresses multiple SIDs into single IPv6 address
- Format: `BBBB:BBBB:FUNC:ARG:0:0:0:0`
- Enables >30 SIDs in single SRH

---

## Cross-References

| Module | Topic | Relationship |
|--------|-------|--------------|
| [Module 06](../../06-routing-control-plane/README.md) | Routing Control Plane | SR as IGP extension |
| [Module 14](../../14-service-provider-mpls/README.md) | SRv6 Services | L3VPN, EVPN, VPNv6 over SRv6 |
| [Module 15](../../15-carrier-networks/README.md) | Internet Architecture | SR for 5G transport, peering |
| [Module 16](../08-software-defined-networking/README.md) | SDN | SR-PCE as SDN controller |

---

## Hands-On Lab

```bash
# Enable SR-MPLS on Linux
sysctl -w net.mpls.conf.eth0.input=1
ip route add 192.0.2.0/24 encap mpls 16001 via 10.0.0.2

# SRv6 configuration
ip -6 route add 2001:db8:2::/64 encap seg6 mode encap \
  segs 2001:db8:1::100,2001:db8:2::200 dev eth0

# SR-PCE (OpenSource: GoBGP, FRR)
gobgp global rib add -afi ipv6 -safi sr-policy \
  color 100 end-point 2001:db8::2 \
  candidate-path preference 100 \
  segment-list 16001,24002
```

---

## Further Reading

- [RFC 8402](https://tools.ietf.org/html/rfc8402) - Segment Routing Architecture
- [RFC 8660](https://tools.ietf.org/html/rfc8660) - SR-MPLS
- [RFC 8754](https://tools.ietf.org/html/rfc8754) - SRv6 Network Programming
- [RFC 8663](https://tools.ietf.org/html/rfc8663) - SRv6 L3VPN/EVPN
- [RFC 9256](https://tools.ietf.org/html/rfc9256) - SR Policy
- [TI-LFA](https://tools.ietf.org/html/draft-ietf-rtgwg-segment-routing-ti-lfa)

---

[<< Previous: MPLS & MPLS-TE](../01-mpls-mpls-te/README.md) | [Module 16 Index](../README.md) | [Next: P4 Data Plane Programming >>](../03-data-plane-programming-p4/README.md)

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Routing (Module 06)](../06-routing/README.md) | Sr | SR-MPLS/SRv6 |
| [Cloud Networking (Module 14)](../14-virtualization-and-cloud-networking/README.md) | Evpn | SR-EVPN |
| [Performance (Module 12)](../12-network-performance/README.md) | Te | SR-TE |


<div align="center">
**[⬆ Back to Top](#segment-routing-sr)** | **[📖 Module Index](../README.md)** | **[← Previous](../01-mpls-mpls-te/README.md)** | **[Next →](../03-data-plane-programming-p4/README.md)**
</div>
