# 06.1 Routing vs Forwarding

> **Module**: [06 Routing](../README.md) | **Topic**: 01 of 14 | **Estimated Time**: 30-45 min

---

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Distinguish between **routing** (control plane) and **forwarding** (data plane)
- [ ] Explain the router architecture: RIB vs FIB
- [ ] Understand how routing protocols populate the RIB and how the FIB is derived
- [ ] Identify where routing decisions happen vs where packets are moved

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| — | [Module 06: Routing](../README.md) | [02 Static Routing](../02-static-routing/README.md) |

**Breadcrumb**: [Home](../../README.md) > [Module 06](../README.md) > **06.1 Routing vs Forwarding**

---

## 📖 Related Topics

| Topic | Module | Relationship |
|-------|--------|--------------|
| [IP Forwarding & Longest Prefix Match](../../05-network-layer/05-ip-forwarding-longest-prefix-match/README.md) | 05 | Foundation: Data plane forwarding mechanics |
| [Router Architecture](../../11-network-devices-and-infrastructure/02-router-architecture/README.md) | 11 | Deep dive: Control plane vs data plane hardware |
| [Network Layer Functions](../../05-network-layer/01-network-layer-functions/README.md) | 05 | Prerequisite: Forwarding vs routing at Layer 3 |

---

## 🔑 Key Concepts

### Routing (Control Plane)
- **What**: The process of *discovering* and *selecting* paths through the network
- **Where**: Runs on the router's CPU (control plane)
- **Protocols**: OSPF, IS-IS, BGP, RIP, EIGRP, static routes
- **Output**: **RIB** (Routing Information Base) — all known routes with metrics
- **Timescale**: Seconds to minutes (convergence)

### Forwarding (Data Plane)
- **What**: The process of *moving* packets from ingress to egress interface
- **Where**: Runs on specialized ASICs/NPUs (data plane) or fast-path software
- **Mechanism**: Longest Prefix Match (LPM) on **FIB** (Forwarding Information Base)
- **Output**: Packet transmitted out correct interface with updated L2 header
- **Timescale**: Nanoseconds to microseconds (line rate)

---

## 🏗️ Router Architecture: Control Plane vs Data Plane

```mermaid
graph TB
    subgraph CP[Control Plane - CPU]
        RP[Routing Protocols<br/>OSPF, BGP, IS-IS, Static]
        RIB[(RIB<br/>Routing Information Base)]
        RP -->|Install best routes| RIB
    end
    
    subgraph DP[Data Plane - ASIC/NPU]
        FIB[(FIB<br/>Forwarding Information Base)]
        PKT[Incoming Packet]
        LPM[Longest Prefix Match]
        OUT[Egress Interface]
        PKT --> LPM --> FIB --> OUT
    end
    
    RIB -.->|RIB → FIB<br/>Download / Sync| FIB
    
    style CP fill:#e3f2fd
    style DP fill:#fff3e0
```

### Key Separation Benefits

| Aspect | Control Plane | Data Plane |
|--------|---------------|------------|
| **Hardware** | General-purpose CPU | ASIC, NPU, FPGA, SmartNIC |
| **Software** | Routing daemons (FRR, BIRD, Quagga) | P4, eBPF/XDP, DPDK, vendor SDK |
| **Failure Impact** | New routes not learned | **Packets stop forwarding** |
| **Scalability** | Limited by CPU/RAM | Limited by TCAM/SRAM |
| **Programmability** | High (any protocol) | Limited by pipeline stages |

---

## 📊 RIB vs FIB

| Characteristic | RIB (Routing Information Base) | FIB (Forwarding Information Base) |
|----------------|--------------------------------|-----------------------------------|
| **Purpose** | Route selection, policy, debugging | High-speed packet forwarding |
| **Contents** | All routes from all sources + metrics | Only *best* routes (active forwarding) |
| **Lookup** | Not used for packet forwarding | Optimized for LPM (trie, hash, TCAM) |
| **Update Rate** | Control-plane speed (ms-s) | Must be fast (sub-ms for convergence) |
| **Size** | Large (full routing table + alternates) | Compact (only active prefixes) |
| **Example** | `show ip route` (Cisco) | `show ip cef` (Cisco CEF) |

### RIB → FIB Flow

```mermaid
sequenceDiagram
    participant Proto as Routing Protocol
    participant RIB as RIB
    participant FIB as FIB
    participant ASIC as Data Plane ASIC
    
    Proto->>RIB: Advertise routes (prefix, metric, next-hop)
    RIB->>RIB: Best path selection (AD, metric, tie-breakers)
    RIB->>FIB: Download winning routes (prefix → next-hop/interface)
    FIB->>ASIC: Program TCAM/SRAM entries
    ASIC->>ASIC: Forward packets at line rate
```

---

## 🔄 Control Plane vs Data Plane in Modern Architectures

### Traditional Router
- **Control Plane**: Route processor (RP) runs routing protocols
- **Data Plane**: Line cards with ASICs do forwarding
- **Communication**: Internal bus (PCIe, fabric) for RIB→FIB sync

### SDN / Disaggregated Router
- **Control Plane**: External controller (ONOS, OpenDaylight, custom)
- **Data Plane**: White-box switches (OpenFlow, P4Runtime, gNMI)
- **Separation**: Physical — control and data on different devices

### Programmable Data Plane (P4, eBPF)
- **Control Plane**: Still manages routing protocols
- **Data Plane**: User-defined packet processing logic
- **See**: [Module 14: Data Plane Programming](../14-data-plane-programming/README.md) and [Module 16](../../16-advanced-networking/03-data-plane-programming/README.md)

---

## 📋 Summary Checklist

- [ ] Routing = path **discovery/selection** (control plane, CPU, RIB)
- [ ] Forwarding = packet **movement** (data plane, ASIC, FIB, LPM)
- [ ] RIB contains all candidate routes; FIB contains only best forwarding entries
- [ ] RIB→FIB download must be fast for convergence
- [ ] Modern architectures (SDN, P4) further separate or programmably merge these planes

---

## 🧪 Quick Self-Test

<details>
<summary><b>Q1: Where does OSPF run?</b></summary>
Control plane (CPU). OSPF builds the LSDB, runs SPF, and installs routes into the RIB.
</details>

<details>
<summary><b>Q2: What happens when a packet arrives at an interface?</b></summary>
Data plane performs LPM on FIB, finds egress interface/next-hop, rewrites L2 header, transmits.
</details>

<details>
<summary><b>Q3: Why separate RIB and FIB?</b></summary>
RIB optimized for route selection (complex policies, multiple sources); FIB optimized for fast LPM lookup at line rate.
</details>

<details>
<summary><b>Q4: What is "control plane policing" (CoPP)?</b></summary>
Rate-limiting control-plane traffic (routing protocol hellos, ARP, ICMP) to protect CPU from DoS.
</details>

---

## 📚 Further Reading

- **RFC 1812** — Requirements for IP Version 4 Routers (Section 3.3: Forwarding)
- **RFC 4271** — BGP-4 (Control plane protocol)
- **Cisco CEF Whitepaper** — CEF: FIB/Adjacency Table architecture
- **P4 Language Spec** — Programmable data planes
- [Module 05: IP Forwarding & LPM](../../05-network-layer/05-ip-forwarding-longest-prefix-match/README.md)
- [Module 11: Router Architecture](../../11-network-devices-and-infrastructure/02-router-architecture/README.md)
- [Module 16: Advanced - P4/eBPF](../../16-advanced-networking/03-data-plane-programming/README.md)

---

<div align="center">

**[⬆ Top](#061-routing-vs-forwarding)** | **[📖 Module Index](../README.md)** | **[➡ Next: Static Routing →](../02-static-routing/README.md)**

</div>