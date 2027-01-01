# 01.1 PAN / LAN / MAN / WAN

> **Module:** [01 Network Types & Architectures](../README.md) | **Topic:** 1 of 8 | **Estimated Time:** 45 min

---

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Define and distinguish PAN, LAN, MAN, WAN by geographic scope
- [ ] Identify typical technologies, ownership models, and use cases for each
- [ ] Explain how network scope affects design decisions (latency, bandwidth, cost)
- [ ] Classify a given network scenario into the correct category

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| — | [Module 01: Network Types & Architectures](../README.md) | [02. Client-Server vs Peer-to-Peer](../02-client-server-vs-peer-to-peer/README.md) |

**Breadcrumb:** [Home](../../../README.md) > [Module 01](../README.md) > **01.1 PAN / LAN / MAN / WAN**

---

## 📖 Related Topics

| Module | Topic | Connection |
|--------|-------|------------|
| [03 Physical Layer](../03-physical-layer/README.md) | Transmission Media | Physical media choices per scope (copper, fiber, wireless) |
| [04 Data Link Layer](../04-data-link-layer/README.md) | Ethernet / Wi-Fi | LAN/WLAN data link technologies |
| [11 Network Devices](../11-network-devices-and-infrastructure/README.md) | Switch/Router Architecture | Devices that interconnect scopes |
| [15 Modern Internet Architecture](../15-modern-internet-architecture/README.md) | Autonomous Systems | WAN as interconnected ASes |

---

## 🌐 Network Scope Classification

Networks are commonly classified by their **geographic scope** — the physical area they cover. This classification drives technology choices, ownership models, and design constraints.

```mermaid
graph LR
    subgraph PAN["PAN (~1-10 m)"]
        P1[Bluetooth] 
        P2[Zigbee]
        P3[NFC]
        P4[USB/Thunderbolt]
    end
    
    subgraph LAN["LAN (~100 m - 1 km)"]
        L1[Ethernet]
        L2[Wi-Fi 802.11]
        L3[Fiber]
    end
    
    subgraph CAN["CAN (~1-10 km)"]
        C1[Campus Fiber]
        C2[Metro Ethernet]
    end
    
    subgraph MAN["MAN (~10-100 km)"]
        M1[Metro Ethernet]
        M2[Dark Fiber]
        M3[Cable/DSL]
    end
    
    subgraph WAN["WAN (100 km - Global)"]
        W1[MPLS]
        W2[Internet/VPN]
        W3[Satellite]
        W4[Subsea Cable]
    end
    
    PAN --> LAN
    LAN --> CAN
    CAN --> MAN
    MAN --> WAN
    
    style PAN fill:#e8f5e9
    style LAN fill:#e3f2fd
    style CAN fill:#fff3e0
    style MAN fill:#fce4ec
    style WAN fill:#f3e5f5
```

---

## 📊 Comparison Table

| Characteristic | **PAN** | **LAN** | **CAN** | **MAN** | **WAN** |
|---|---|---|---|---|---|
| **Typical Range** | 1–10 m | 100 m – 1 km | 1–10 km | 10–100 km | 100 km – Global |
| **Ownership** | Personal | Organization | Organization / Campus | Telco / Municipality | Telco / Consortium |
| **Primary Media** | Wireless (BT, Zigbee), USB | Twisted pair, Fiber, Wi-Fi | Fiber (single/multi-mode) | Fiber, Coax, Microwave | Fiber, Satellite, Microwave |
| **Typical Bandwidth** | 1 Mbps – 10 Gbps | 100 Mbps – 100 Gbps | 1–100 Gbps | 1–400 Gbps | 10 Mbps – 100+ Gbps |
| **Latency** | <1 ms | <1 ms | 1–5 ms | 5–20 ms | 10–500+ ms |
| **Administration** | Single user | IT department | Campus IT | Service provider | Multiple providers |
| **Key Standards** | IEEE 802.15, Bluetooth SIG | IEEE 802.3, 802.11 | IEEE 802.3, Proprietary | Metro Ethernet Forum | ITU-T, IETF, MEF |
| **Example Use Cases** | Wearables, peripherals, phone-to-car | Office, home, data center | University, corporate campus | City government, ISP metro | Internet, global enterprise, cloud |

---

## 🔍 Deep Dive: Each Scope

### Personal Area Network (PAN)
- **Range:** ~1–10 meters (body-centric)
- **Topology:** Star (master-slave) or mesh (Bluetooth LE)
- **Key Technologies:**
  - **Bluetooth / BLE** (IEEE 802.15.1) — audio, IoT, proximity
  - **Zigbee / Thread** (IEEE 802.15.4) — home automation, mesh
  - **NFC / RFID** — contactless payment, pairing
  - **UWB** (IEEE 802.15.4z) — precise ranging, AirTag
- **Body Area Network (BAN):** Medical sensors, fitness trackers

<details>
<summary>💡 <strong>Design Consideration</strong>: Why PANs use low-power PHYs</summary>

PAN devices are often battery-operated (earbuds, sensors). The PHY layer optimizes for:
- **Duty cycling** — radio sleeps 99%+ of time
- **Low peak current** — coin cell compatible
- **Short packets** — minimal airtime
- **Adaptive frequency hopping** — coexistence with Wi-Fi
</details>

---

### Local Area Network (LAN)
- **Range:** Single building or campus (up to ~1 km with fiber)
- **Topology:** Star (switched Ethernet), Tree (hierarchical), Mesh (Wi-Fi)
- **Broadcast Domain:** Single L2 domain (unless VLANs)
- **Key Technologies:**
  - **Ethernet** (IEEE 802.3) — 10 Mbps → 800 Gbps
  - **Wi-Fi** (IEEE 802.11 a/b/g/n/ac/ax/be) — wireless LAN
  - **Fiber Channel** — storage LAN (SAN)
- **Ownership:** Private, organization-controlled

<details>
<summary>💡 <strong>Design Consideration</strong>: Collision domain vs Broadcast domain</summary>

- **Collision domain:** Segment where CSMA/CD applies (obsolete in full-duplex switched Ethernet)
- **Broadcast domain:** Segment where broadcast frames propagate — bounded by routers/L3 switches
- **Modern LAN:** Each switch port = separate collision domain; VLANs segment broadcast domains
</details>

---

### Campus Area Network (CAN)
- **Range:** Multi-building (1–10 km)
- **Architecture:** Hierarchical (Core → Distribution → Access)
- **Backbone:** High-speed fiber (10–400 Gbps)
- **Use Cases:** Universities, corporate parks, hospital complexes
- **Key Difference from LAN:** Inter-building links, hierarchical design, dedicated backbone

---

### Metropolitan Area Network (MAN)
- **Range:** City-wide (10–100 km)
- **Ownership:** Typically service provider (telco, cable, municipal)
- **Key Technologies:**
  - **Metro Ethernet** (MEF standards) — E-Line, E-LAN, E-Tree, E-Access
  - **Dark Fiber** — customer-lit wavelengths
  - **Cable (DOCSIS)** / **DSL** / **PON** — residential access
  - **Microwave / mmWave** — rapid deployment, backup
- **Role:** Aggregation layer between LAN/CAN and WAN

---

### Wide Area Network (WAN)
- **Range:** Regional to global (100+ km)
- **Ownership:** Multiple providers (Tier 1/2/3 ISPs, IXPs, cloud providers)
- **Key Technologies:**
  - **MPLS** — label-switched paths, traffic engineering, L3VPN/L2VPN
  - **Internet / IPsec VPN** — overlay on public infrastructure
  - **SD-WAN** — application-aware overlay, multi-link aggregation
  - **Subsea cables** — intercontinental (100+ Tbps per cable)
  - **Satellite (GEO/MEO/LEO)** — remote/mobile, Starlink/OneWeb
- **Architecture:** Interconnected Autonomous Systems (ASes) via BGP

<details>
<summary>💡 <strong>Design Consideration</strong>: WAN latency fundamentals</summary>

Speed of light in fiber ≈ 200,000 km/s → **5 µs/km** one-way

| Path | Distance | Min RTT (physics) | Typical RTT |
|------|----------|-------------------|-------------|
| NY–London (subsea) | ~5,500 km | 55 ms | 70–85 ms |
| NY–San Francisco | ~4,100 km | 41 ms | 60–75 ms |
| London–Singapore | ~10,800 km | 108 ms | 150–200 ms |
| LEO Satellite (550 km) | 1,100 km up/down | 11 ms | 25–50 ms |

**Implication:** WAN design must account for latency — affects TCP throughput, application chattiness, consensus protocols.
</details>

---

## 🏷️ Additional Network Types

| Type | Scope | Description |
|------|-------|-------------|
| **SAN** (Storage Area Network) | Data center | Block-level storage (Fibre Channel, iSCSI, NVMe-oF) |
| **WLAN** (Wireless LAN) | Building | 802.11 wireless extension of LAN |
| **VLAN** (Virtual LAN) | Logical | Logical segmentation within physical LAN |
| **VPN** (Virtual Private Network) | Overlay | Encrypted tunnel over public WAN |
| **SDN** (Software-Defined Network) | Architectural | Control-plane separation, programmable |
| **PON** (Passive Optical Network) | Access | Fiber to home (GPON, XGS-PON, NG-PON2) |

---

## ✅ Knowledge Check

<details>
<summary>📝 <strong>Quick Quiz</strong> (Click to expand)</summary>

1. **Which network type typically uses Bluetooth and Zigbee?**
   - A) LAN
   - B) PAN
   - C) MAN
   - D) WAN

2. **What is the primary difference between a CAN and a MAN?**
   - A) CAN uses fiber; MAN uses copper
   - B) CAN is privately owned; MAN is typically provider-owned
   - C) CAN is wireless; MAN is wired
   - D) No difference — synonymous terms

3. **A company connects its headquarters in New York to a branch office in London using an MPLS circuit from a telco. This is an example of:**
   - A) LAN
   - B) MAN
   - C) WAN
   - D) PAN

4. **Why does a WAN have higher latency than a LAN?**
   - A) WAN uses slower protocols
   - B) Physics — speed of light over longer distances
   - C) WAN devices have slower CPUs
   - D) WAN uses more encryption

<details>
<summary>✅ <strong>Answers</strong></summary>
1. **B** — PAN covers personal space (1-10m), uses Bluetooth/Zigbee
2. **B** — CAN = campus (private); MAN = metro (provider)
3. **C** — Inter-city/global = WAN
4. **B** — Latency fundamentally limited by speed of light in fiber (~5 µs/km)
</details>
</details>

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| [IEEE 802.3](https://standards.ieee.org/ieee/802.3/) | Standard | Ethernet (LAN) |
| [IEEE 802.11](https://standards.ieee.org/ieee/802.11/) | Standard | Wi-Fi (WLAN) |
| [IEEE 802.15](https://standards.ieee.org/ieee/802.15/) | Standard | WPAN (Bluetooth, Zigbee) |
| [MEF Specifications](https://www.mef.net/) | Standard | Carrier Ethernet (MAN) |
| Kurose & Ross, Ch. 1.3 | Textbook | Network categories |
| Tanenbaum & Wetherall, Ch. 2 | Textbook | Network types, topologies |

---

## 🏁 Topic Complete?

- [ ] Can classify any network scenario into PAN/LAN/CAN/MAN/WAN
- [ ] Understands ownership, technology, and latency implications per scope
- [ ] Can explain why WAN latency is fundamentally bounded by physics

---

<div align="center">

**[⬆ Back to Top](#011-pan--lan--man--wan)** | **[📖 Module Index](../README.md)** | **[➡ Next Topic: Client-Server vs Peer-to-Peer →](../02-client-server-vs-peer-to-peer/README.md)**

</div>