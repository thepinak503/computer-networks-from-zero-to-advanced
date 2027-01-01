[Home](../../README.md)
> [Module 04: Data Link Layer](../README.md)
> 14. Data Center Ethernet

[← Previous Topic](../13-wifi-data-link/README.md)
[Module Index](../README.md)
[Next Topic →](../15-link-layer-discovery-protocol/README.md)

---

# 14. Data Center Ethernet

> **High-speed, low-latency, lossless Ethernet for modern data centers — 25G/50G/100G/400G, FEC, DCB, RDMA**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [13. Wi-Fi Data Link](../13-wifi-data-link/README.md) | [Module 04: Data Link Layer](../README.md) | [15. Link Layer Discovery Protocol](../15-link-layer-discovery-protocol/README.md) |

**Related Topics:**
- [08. Ethernet IEEE 802.3](../08-ethernet-ieee-802-3/README.md) — Base Ethernet framing, speeds
- [09. VLANs](../09-vlans-ieee-802-1q/README.md) — VLANs, QinQ in DC
- [10. STP](../10-spanning-tree-protocol/README.md) — TRILL, SPB, VXLAN alternatives
- [11. Link Aggregation](../11-link-aggregation/README.md) — LACP, MLAG/vPC
- [Module 11: Switch Architecture](../../11-switching/README.md) — Switch internals, buffers
- [Module 14: Overlay Networks](../../14-overlay-networks/README.md) — VXLAN, EVPN

---

## 🎯 Learning Objectives

- [ ] Understand data center requirements: High BW, Low latency, Lossless, Scale
- [ ] Explain 25G/50G/100G/200G/400G Ethernet: Lanes, PAM4, FEC
- [ ] Understand FEC types: RS-FEC, FC-FEC, KR-FEC, CL74/CL91/CL134
- [ ] Describe DCB (Data Center Bridging): PFC, ETS, QCN, DCBX
- [ ] Explain RDMA transports: RoCEv2, iWARP, RoCEv1
- [ ] Understand Congestion Control: DCQCN, TIMELY, ECN
- [ ] Describe modern fabrics: VXLAN/EVPN, CLOS, BGP-EVPN

---

## 🤔 Data Center vs Enterprise Ethernet

| Requirement | Enterprise | Data Center |
|-------------|------------|-------------|
| **Bandwidth** | 1G/10G | 25G/50G/100G/400G/800G |
| **Latency** | ~ms | **Sub-µs to µs** |
| **Loss Tolerance** | TCP handles | **Zero loss** (RDMA, Storage) |
| **Topology** | Tree (Core/Agg/Access) | **CLOS / Spine-Leaf** |
| **Scale** | 100s ports | **10,000s ports** |
| **Automation** | Manual/CLI | **API/Controller** |

---

## ⚡ High-Speed Ethernet Generations

| Speed | Standard | Year | Lanes × Rate | Modulation | FEC | Reach (SMF) |
|-------|----------|------|--------------|------------|-----|-------------|
| **25G** | 802.3by | 2016 | 1 × 25.78 GBd | NRZ | RS-FEC (CL91) | 10 km |
| **50G** | 802.3cd | 2018 | 1 × 26.56 GBd / 2 × 25.78 | PAM4 / NRZ | RS-FEC (CL91) | 10 km |
| **100G** | 802.3bm | 2015 | 4 × 25.78 GBd | NRZ | RS-FEC (CL91) | 10 km (SR4), 40 km (LR4) |
| **100G** | 802.3cd | 2018 | 2 × 26.56 GBd | PAM4 | RS-FEC (CL91) | 10 km |
| **200G** | 802.3bs | 2017 | 8 × 25.78 / 4 × 26.56 | NRZ / PAM4 | RS-FEC (CL91) | 10 km |
| **400G** | 802.3bs | 2017 | 8 × 26.56 GBd | PAM4 | RS-FEC (CL91) + LDPC (CL134) | 10 km (SR8), 40 km (FR8) |
| **800G** | 802.3df | 2024 | 8 × 53.12 GBd | PAM4 | RS-FEC + LDPC | TBD |

### Key Technologies:

| Technology | Description |
|------------|-------------|
| **PAM4** | 4-level Pulse Amplitude Modulation — 2 bits/symbol (vs NRZ 1 bit) |
| **RS-FEC (CL91)** | Reed-Solomon RS(544,514) — 5.8% overhead, corrects 15 symbols |
| **LDPC (CL134)** | Low-Density Parity Check — Near Shannon limit, for 400G/800G |
| **KR-FEC (CL74)** | For backplane (10GBASE-KR, 25GBASE-KR) — RS(528,514) |
| **FC-FEC** | Firecode FEC — 10GBASE-R (optional) |

---

## 📊 Forward Error Correction (FEC) in Data Center

### Why FEC?
- **PAM4** has 3× worse SNR than NRZ → Higher BER (~10⁻⁶ raw)
- **FEC corrects errors** → Effective BER < 10⁻¹⁵
- **Mandatory** for 25G+ Ethernet

### FEC Types Comparison:

| FEC | Standard | Code | Overhead | Latency | Corrects | Used In |
|-----|----------|------|----------|---------|----------|---------|
| **KR-FEC** | 802.3ap (CL74) | RS(528,514) | 2.7% | ~100 ns | 7 symbols | 10GBASE-KR, 25GBASE-KR |
| **RS-FEC** | 802.3by (CL91) | RS(544,514) | 5.8% | ~200 ns | 15 symbols | **25G/50G/100G/200G/400G** |
| **FC-FEC** | 802.3ae (CL74) | Firecode | ~1% | Low | Limited | 10GBASE-R (optional) |
| **CL134 LDPC** | 802.3bs (CL134) | LDPC | ~7% | ~500 ns | Near Shannon | **400G/800G** (with RS-FEC) |

### FEC Configuration (Auto-negotiation):
```
CL72 Auto-negotiation advertises:
  - FEC ability: None / BASE-R (CL74) / RS (CL91) / RS+LDPC (CL134)
  - FEC request: What we want peer to enable

Link partners negotiate common FEC.
```

---

## 🔧 DCB — Data Center Bridging (Lossless Ethernet)

**Suite of standards for converged fabric** (LAN + SAN + HPC on one Ethernet).

| Protocol | Standard | Purpose |
|----------|----------|---------|
| **PFC** (Priority Flow Control) | 802.1Qbb | **Per-priority pause** — No-drop classes |
| **ETS** (Enhanced Transmission Selection) | 802.1Qaz | **Bandwidth allocation** per traffic class |
| **QCN** (Quantized Congestion Notification) | 802.1Qau | **End-to-end congestion control** |
| **DCBX** (DCB Exchange) | 802.1Qaz | **Auto-configuration** via LLDP |

---

### PFC — Priority-based Flow Control (802.1Qbb)

**Per-priority PAUSE** — 8 independent pause timers (PCP 0-7).

```
PFC Frame:
┌────────┬────────┬─────────┬──────────────────────────────┬─────┐
│Dst MAC │Src MAC │Opcode   │ Pause Timer[0..7] (2B each)  │ FCS │
│01:80:C2:00:00:01│ 0x0101 │ 16 × 2 bytes                  │ 4 B │
└────────┴────────┴─────────┴──────────────────────────────┴─────┘
```

**No-Drop Classes** (typically):
| PCP | Traffic Class | Application |
|-----|---------------|-------------|
| 3 | **FCoE** | Fibre Channel over Ethernet |
| 4 | **RoCEv2** | RDMA over Converged Ethernet v2 |
| 5 | **iSCSI** | Block storage |
| 0-2, 6-7 | Best Effort | LAN traffic |

### ETS — Enhanced Transmission Selection (802.1Qaz)

**Hierarchical scheduler** — Guarantees bandwidth per Traffic Class Group (TCG).

```
ETS Scheduler:
┌─────────────────────────────────────────────────────────┐
│                    Strict Priority (SP)                 │  ← PFC classes (no-drop)
│                     (if configured)                     │
├─────────────────────────────────────────────────────────┤
│  ETS Groups (Weighted Round Robin / Deficit WRR)       │
│  Group A (TC 0,1): 30%  ← Best Effort                   │
│  Group B (TC 2):   20%  ← Network Control               │
│  Group C (TC 3):   50%  ← Storage (FCoE/iSCSI)         │
└─────────────────────────────────────────────────────────┘
```

### DCBX — DCB Exchange Protocol

**Auto-discovers peer capabilities** via LLDP (Type 127).

```
DCBX TLVs:
  - Control TLV (Version, Sequence, ACK)
  - PFC TLB (Will/Can, MBC, PFC Enable bitmap)
  - ETS TLV (Will/Can, TSA, TCG bandwidth %)
  - App Priority TLV (FCoE=3, iSCSI=4, RoCE=5)
  - QCN TLV
```

---

## 🧠 RDMA over Ethernet — RoCE

**Remote Direct Memory Access** — Zero-copy, kernel-bypass, CPU-offload.

### RoCE Versions:

| Version | Transport | Routable | Congestion Control | Standard |
|---------|-----------|----------|-------------------|----------|
| **RoCEv1** | Layer 2 (EtherType 0x8915) | No (L2 only) | PFC only | IBTA |
| **RoCEv2** | UDP/IP (Port 4791) | **Yes (L3)** | **DCQCN / ECN** | IBTA / IETF |
| **iWARP** | TCP | Yes | TCP congestion | IETF (RFC 5040) |

### RoCEv2 Packet:
```
Ethernet │ IPv4/IPv6 │ UDP │ RoCE Header │ Payload │ ICV │ FCS
         │ (DSCP=ECN) │4791 │  (BTH, etc.)│ (Data)  │(opt)│
```

### RoCEv2 Requirements:
| Requirement | Setting |
|-------------|---------|
| **PFC** | Enable on RoCE priority (typically PCP 4) |
| **ECN** | Enable on all switches/endpoints |
| **DCQCN** | Run on NICs (Rate-based CC) |
| **MTU** | Jumbo frames (9000+) recommended |
| **Flow Control** | End-to-end (no drop) |

---

## 🌡️ Congestion Control for RoCEv2

### DCQCN (Data Center Quantized Congestion Notification) — IEEE 802.1Qau / RoCEv2
```
Switch (ECN marking)                              NIC (Rate control)
     │                                                 │
     ├── Mark ECN=11 (CE) ───────────────────────────►│
     │              (when queue > Kmin)                │
     │                                                 │
     │◄── CNP (Congestion Notification Packet) ────────┤
     │              (L4 sport/dport, Qindex)           │
     │                                                 │
```
- **Rate-based** (not window-based like TCP)
- **RP (Reaction Point)** = Sender NIC
- **CP (Congestion Point)** = Switch queue
- **CNP** sent by switch to sender → Sender reduces rate

### TIMELY (RTT-based) — Alternative to DCQCN
- **Measures RTT** → Infers congestion from RTT increase
- **No switch support needed** — End-to-end only
- Used in **Google**, **Microsoft** data centers

### ECN (Explicit Congestion Notification) — RFC 3168
```
IP Header:  DSCP (6 bits) + ECN (2 bits)
ECN bits:   00 = Non-ECT, 01 = ECT(1), 10 = ECT(0), 11 = CE (Congestion Experienced)
```

---

## 🏗️ Modern Data Center Fabric

### CLOS / Spine-Leaf Topology:
```
                    ┌─────────┐
                    │ Spine 1 │
                    └────┬────┘
                         │
         ┌───────────────┼───────────────┐
         │               │               │
    ┌────▼────┐    ┌─────▼────┐    ┌─────▼────┐
    │ Leaf 1  │    │ Leaf 2   │    │ Leaf 3   │
    └────┬────┘    └────┬─────┘    └────┬─────┘
         │              │               │
    ┌────▼────┐    ┌─────▼────┐    ┌─────▼────┐
    │ Server  │    │ Server   │    │ Server   │
    └─────────┘    └──────────┘    └──────────┘
```
- **Equal cost multipath (ECMP)** — All paths active
- **No STP** — All links used, no blocking
- **Scale-out** — Add spines/leafs

### VXLAN / EVPN (Overlay):
```
Underlay (IP Fabric):        Overlay (VXLAN):
  Spine/Leaf (BGP, ECMP)         │
                                 ├── VNI 10001 (Tenant A)
                                 ├── VNI 10002 (Tenant B)
                                 └── VNI 10003 (Tenant C)
                                    │
                              EVPN (BGP) for:
                              - MAC/IP advertisement
                              - VTEP discovery
                              - Multi-homing (ESI)
```

---

## 📊 Data Center Ethernet Checklist

| Feature | Configuration |
|---------|---------------|
| **Speed** | 25G/50G/100G/400G (PAM4 + RS-FEC) |
| **FEC** | RS-FEC (CL91) mandatory for 25G+ |
| **MTU** | 9216 (Jumbo) for RoCE/Storage |
| **PFC** | Enable on no-drop classes (3,4,5) |
| **ETS** | Guarantee BW for storage/RDMA |
| **ECN** | Enable end-to-end for RoCEv2 |
| **DCQCN** | Enable on RNICs |
| **LLDP/DCBX** | Enable for auto-config |
| **ECMP** | Per-packet or per-flow hash |
| **BGP-EVPN** | For VXLAN overlay control plane |

---

## 💡 Key Takeaways

| Concept | Insight |
|---------|---------|
| **PAM4 + FEC** | Enables 50G/100G/400G per lane — RS-FEC (CL91) mandatory |
| **Lossless Ethernet** | PFC (per-priority pause) + ETS (BW guarantee) = DCB |
| **RoCEv2** | RDMA over UDP/IP — Routable, needs PFC+ECN+DCQCN |
| **Congestion Control** | DCQCN (rate-based, switch-assisted) vs TIMELY (RTT-based) |
| **CLOS Fabric** | Spine-Leaf, ECMP, no STP, all links active |
| **VXLAN/EVPN** | Overlay L2 over L3 — Scale to 16M VNIs, multi-tenancy |
| **Auto-negotiation** | CL72 negotiates FEC, speed, AN/LT |

---

---

## ✅ Self-Check

- [ ] Know lane configurations for 25G/50G/100G/400G (NRZ vs PAM4)
- [ ] Understand RS-FEC (CL91) vs KR-FEC (CL74) vs LDPC (CL134)
- [ ] Can explain PFC, ETS, QCN, DCBX and their roles in DCB
- [ ] Differentiate RoCEv1 vs RoCEv2 vs iWARP
- [ ] Understand DCQCN (CNP, RP, CP) and ECN marking
- [ ] Know CLOS fabric principles and why no STP
- [ ] Understand VXLAN/EVPN overlay role

---

| Previous | Module Index | Next |
|----------|--------------|------|
| [13. Wi-Fi Data Link](../13-wifi-data-link/README.md) | [Module 04: Data Link Layer](../README.md) | [15. Link Layer Discovery Protocol](../15-link-layer-discovery-protocol/README.md) |

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Physical Layer (Module 03)](../03-physical-layer/README.md) | Ethernet Physical | PHY evolution |
| [Network Devices (Module 11)](../11-network-devices-and-infrastructure/README.md) | Switch | Switch forwarding |
| [Cloud Networking (Module 14)](../14-virtualization-and-cloud-networking/README.md) | Vxlan | VXLAN/EVPN |
| [Advanced Networking (Module 16)](../16-advanced-networking/README.md) | P4 | Programmable data plane |


<div align="center">
**[⬆ Back to Top](#14-data-center-ethernet)** | **[📖 Module Index](../README.md)** | **[← Previous](../13-wifi-data-link/README.md)** | **[Next →](../15-link-layer-discovery-protocol/README.md)**
</div>
