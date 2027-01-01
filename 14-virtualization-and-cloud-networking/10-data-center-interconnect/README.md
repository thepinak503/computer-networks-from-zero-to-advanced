[Home](../../README.md) > [Module 14](../README.md) > Data Center Interconnect (DCI)

# Data Center Interconnect (DCI)

**DCI** connects two or more data centers for **disaster recovery**, **workload mobility**, **active-active applications**, and **capacity expansion**. It spans **Layer 1 (optical)**, **Layer 2 (Ethernet/OTN)**, and **Layer 3 (IP/MPLS/SR)**.

---

## DCI Layered Architecture

```mermaid
graph TB
    subgraph DCI["DCI Stack"]
        L3[Layer 3: IP/MPLS/SR<br/>Routing, VPN, EVPN, SR-TE]
        L2[Layer 2: Ethernet/OTN<br/>VLAN, EVPN, OTN Tributary Slots]
        L1[Layer 1: Optical/DWDM<br/>Lambda, Amplifiers, ROADM]
    end

    L3 --> L2
    L2 --> L1

    classDef l3 fill:#e3f2fd,stroke:#1565c0;
    classDef l2 fill:#fff3e0,stroke:#ef6c00;
    classDef l1 fill:#fce4ec,stroke:#c2185b;
    class L3 l3;
    class L2 l2;
    class L1 l1;
```

| Layer | Technology | Reach | Capacity | Use Case |
|-------|------------|-------|----------|----------|
| **L1 Optical** | DWDM, CWDM, ROADM | 80km - 3000km+ | 100G-800G/λ | Highest capacity, lowest latency |
| **L2 OTN** | OTU4 (100G), OTUCn (400G+) | Same as L1 | Sub-lambda granularity | Multiplexing, FEC, OAM |
| **L2 Ethernet** | 100G/400G/800G Ethernet | <100km (direct) | Line rate | Simple, cost-effective for metro |
| **L3 IP/MPLS** | IP/MPLS, SR-MPLS, SRv6 | Unlimited | Packet-switched | Scalable, multi-service, TE |

---

## Optical Layer (DWDM)

```mermaid
graph LR
    TX[Transponder<br/>Client: 400G ZR/ZR+] -->|Lambda| MUX[MUX/DeMUX]
    MUX -->|Composite| Fiber[Fiber Pair<br/>SMF: G.652.D / G.654.E]
    Fiber -->|Amplified| EDFA[EDFA / Raman<br/>Booster/In-line/Pre]
    EDFA -->|Long Haul| ROADM[ROADM<br/>WSS + Directional]
    ROADM -->|Add/Drop| DEMUX[DeMUX]
    DEMUX --> RX[Transponder<br/>Client: 400G ZR/ZR+]
```

| Parameter | Typical Value |
|-----------|---------------|
| **Channel Spacing** | 50 GHz (standard), 75/100 GHz (legacy), 37.5 GHz (high density) |
| **Modulation** | DP-QPSK (100G), DP-16QAM (200G), DP-64QAM (400G), Probabilistic Shaping |
| **FEC** | Open FEC (CFEC), SD-FEC (25% OH), OpenZR+ FEC |
| **Reach** | ZR: 80-120km, ZR+: 500km+, Coherent: 1000km+ |
| **Amplification** | EDFA (C+L band), Raman (extended reach) |

### Coherent Pluggables (ZR/ZR+/OpenZR+)

| Standard | Reach | Client Interface | Line Rate | FEC |
|----------|-------|------------------|-----------|-----|
| **400G ZR (OIF)** | 80-120km | 400GBASE-R / 400GbE | 400G | CFEC |
| **400G ZR+ (OpenZR+)** | 500km+ | 400GbE, OTU4, FlexE | 400G | oFEC / SD-FEC |
| **800G ZR** | 80-120km | 800GbE | 800G | SD-FEC |

**Advantage**: Router/QSFP-DD port = DWDM transponder — no separate transponder shelf.

---

## OTN Layer (G.709)

```mermaid
graph TB
    subgraph OTN["OTN Frame Structure (OTU4 Example)"]
        OPU[OPU4 Payload<br/>Client Signal Mapping]
        ODU[ODU4<br/>Tributary Slots (TS): 80 × 1.25G]
        OTU[OTU4<br/>FEC + OH]
    end

    OPU --> ODU
    ODU --> OTU

    subgraph Mapping["Client Mapping into ODUflex"]
        ETH100G[100GbE] -->|CB | ODU4[ODU4: 80 TS]
        ETH400G[400GbE] -->|CB | ODUflex[ODUflex: 320 TS]
        OTU4[OTU4] -->|Transparent| ODU4
    end
```

| Feature | Benefit |
|---------|---------|
| **Tributary Slots (TS)** | 1.25G granularity — efficient bandwidth use |
| **ODUflex (G.709.1)** | Arbitrary bit rate mapping |
| **FEC** | Standardized (Reed-Solomon), 25% overhead |
| **OAM** | TCM (Tandem Connection Monitoring), APS |
| **Protection** | SNCP (Subnetwork Connection Protection), MS-SPRing |

---

## IP/MPLS Layer for DCI

```mermaid
graph TB
    subgraph DC1["Data Center 1"]
        PE1[PE Router<br/>SR-MPLS / SRv6]
        Leaf1[Leaf Switches]
    end

    subgraph DC2["Data Center 2"]
        PE2[PE Router<br/>SR-MPLS / SRv6]
        Leaf2[Leaf Switches]
    end

    PE1 <--SR-TE Policy / L3VPN / EVPN--> PE2
    Leaf1 --> PE1
    Leaf2 --> PE2
```

### DCI Service Models

| Model | Layer | Control Plane | Use Case |
|-------|-------|---------------|----------|
| **L2VPN (VPLS/EVPN-VPWS)** | L2 | BGP (VPLS: LDP/BGP; EVPN: BGP) | Stretch L2, VM mobility |
| **L3VPN (MPLS L3VPN / SRv6 L3VPN)** | L3 | BGP (MPLS: LDP/RSVP/SR; SRv6: BGP) | Inter-DC routing, multi-tenancy |
| **EVPN (VXLAN/EVPN over MPLS)** | L2+L3 | BGP EVPN | Unified L2/L3, IRB, multihoming |
| **SR-TE (Segment Routing TE)** | L3 | PCEP / BGP-LS / SR-Policy | Traffic engineering, latency/bandwidth optimization |
| **IPsec over Internet** | L3 | IKEv2 | Backup, low-cost, cloud-to-cloud |

---

## DCI Topologies

### 1. Point-to-Point (P2P)

```mermaid
graph LR
    DC1[DC 1] ===|Dedicated Lambda / Fiber| DC2[DC 2]
```
- Simplest, lowest latency
- No redundancy (add 2nd path for protection)

### 2. Ring / Mesh (Metro)

```mermaid
graph TB
    DC1[DC 1] --- DC2[DC 2]
    DC2 --- DC3[DC 3]
    DC3 --- DC4[DC 4]
    DC4 --- DC1
    DC1 --- DC3
    DC2 --- DC4
```
- ROADM-based optical ring
- 50ms protection (OTN/MS-SPRing, MPLS FRR)

### 3. Hub-and-Spoke (Core + Edge)

```mermaid
graph TB
    Core[Core DC<br/>Hub] --> Edge1[Edge DC 1]
    Core --> Edge2[Edge DC 2]
    Core --> Edge3[Edge DC 3]
    Edge1 -.->|Backup| Edge2
```
- Centralized services at core
- Edge DCs for latency-sensitive workloads

---

## DCI Use Cases & Requirements

| Use Case | Latency Budget | Bandwidth | Redundancy | Technology |
|----------|----------------|-----------|------------|------------|
| **Synchronous Replication** | <5ms (metro) | 10-100 Gbps | Active-Active, Zero RPO | Dark Fiber, CWDM, OTN |
| **Asynchronous Replication** | <50ms (regional) | 1-10 Gbps | Active-Passive | MPLS L3VPN, IPsec |
| **Active-Active Database** | <2ms | 100+ Gbps | Synchronous + Witness | DWDM, OTN, SR-TE |
| **VM/Container Mobility** | <100ms | 10-100 Gbps | EVPN Multihoming | VXLAN/EVPN over MPLS/SR |
| **Backup/Archive** | Minutes-hours | 10-100 Gbps | Scheduled | IPsec, MPLS L3VPN |
| **Cloud Bursting** | <50ms | Elastic | Hybrid | Cloud Interconnect + MPLS |

---

## Protection & Restoration

| Mechanism | Layer | Switch Time | Scope |
|-----------|-------|-------------|-------|
| **OTN APS (1+1, 1:1)** | L1/L2 | <50ms | Optical path |
| **MPLS FRR (RSVP-TE / SR-TE)** | L3 | <50ms | Link/Node/SRLG |
| **BGP PIC (Core/Edge)** | L3 | Sub-second | PE/Link failure |
| **EVPN Multihoming (Active-Active)** | L2 | Sub-second | VTEP/Link failure |
| **IPsec Failover (DPD/IKEv2)** | L3 | Seconds | Tunnel failure |

---

## Modern DCI: SR-DCI (Segment Routing for DCI)

```mermaid
graph TB
    subgraph SRDCI["SR-DCI Architecture"]
        PCE[PCE Controller<br/>Path Computation]
        SRPolicy[SR Policy<br/>Candidate Paths]
        BGPLS[BGP-LS<br/>Topology Distribution]
    end

    DC1[DC 1 PE] -->|SR Policy| DC2[DC 2 PE]
    PCE -->|PCEP| DC1
    PCE -->|PCEP| DC2
    DC1 -->|BGP-LS| PCE
    DC2 -->|BGP-LS| PCE

    classDef srdci fill:#e8f5e9,stroke:#2e7d32;
    class PCE,SRPolicy,BGPLS srdci;
```

| Feature | Benefit |
|---------|---------|
| **SR Policy** | Express path constraints (latency, bandwidth, disjointness) |
| **PCEP** | Dynamic path computation, delegation |
| **BGP-LS** | Multi-domain topology visibility |
| **FlexAlgo** | Custom IGP algorithms for DCI (low latency, diverse) |
| **TI-LFA** | Topology-independent loop-free alternate (50ms) |

---

## DCI Capacity Planning

| Factor | Consideration |
|--------|---------------|
| **Growth Rate** | 30-50% YoY typical; plan 3-5 years |
| **Protection Overhead** | 1+1 = 2x capacity; 1:1 = 1x + spare |
| **FEC Overhead** | 7-25% depending on modulation |
| **Service Mix** | Sync replication (dedicated), Async (shared) |
| **Encryption** | MACsec (L2), IPsec (L3) — adds latency, overhead |

---

## Related Topics

- [Module 03: Fiber Optics](../03-physical-layer/11-fiber-optics-deep-dive/README.md) — SMF, DWDM, coherent optics
- [Module 11: Data Center Topologies](../11-network-devices-and-infrastructure/07-data-center-topologies/README.md) — Leaf-spine, Clos, DCI integration
- [Module 16: OTN](../16-advanced-networking/README.md) — OTN, FlexE, deterministic networking
- [Module 16: DetNet](../16-advanced-networking/12-deterministic-networking-detnet/README.md) — Bounded latency for DCI
- [VXLAN & EVPN](02-vxlan-evpn/README.md) — EVPN for DCI (Type 5, multihoming)
- [Cloud Networking](07-cloud-networking/README.md) — Cloud interconnect (DX, Interconnect, ExpressRoute)

---

## Quick Reference: DCI Technology Selection

| Distance | Capacity | Latency Sensitivity | Recommended |
|----------|----------|---------------------|-------------|
| < 10km (Campus) | 100-800G | Ultra-low | Direct attach (DAC/AOC), 400G/800G SR |
| 10-80km (Metro) | 100-400G | Low | Coherent ZR/ZR+, OTN, EVPN/MPLS |
| 80-500km (Regional) | 100-400G | Low-Medium | ZR+, Open ROADM, SR-TE |
| 500-3000km (Long-haul) | 400-800G/λ | Medium | DWDM + ROADM, Coherent, OTN |
| Trans-oceanic | 100-400G/λ | High | Submarine cable, SDM, PCS |

---

## Summary

| Layer | Key Technologies | Modern Trend |
|-------|------------------|--------------|
| **L1 Optical** | DWDM, ROADM, Coherent Pluggables (ZR/ZR+) | Router-integrated coherent optics |
| **L2 OTN** | OTU4/OTUCn, ODUflex, APS | OTN over DWDM, FlexE |
| **L2 Ethernet** | 400G/800G, EVPN, MACsec | EVPN-VPWS, EVPN multihoming |
| **L3 IP/MPLS** | SR-MPLS, SRv6, SR-TE, FlexAlgo, TI-LFA | SR-DCI, PCE-controlled, intent-based |

---

**Previous:** [Serverless & Edge Networking](09-serverless-edge-networking/README.md) | **Module Index:** [Module 14](../README.md) | **Next Module:** [Module 15: Modern Internet Architecture](../15-modern-internet-architecture/README.md)