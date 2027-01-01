# 10.2 Wi-Fi Evolution (802.11 a/b/g/n/ac/ax/be)

> **"Wi-Fi doesn't stand for Wireless Fidelity. It stands for 'We implemented Fleming's 802.11 and called it a brand.'"** — *Phil Belanger, Wi-Fi Alliance founding member*

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [10.1 Wireless Fundamentals](../01-wireless-fundamentals/README.md) | [Module 10: Wireless & Mobile Networks](../README.md) | [10.3 Wi-Fi Security](../03-wifi-security/README.md) |

---

## 🎯 Learning Objectives

- [ ] Trace 802.11 PHY evolution: 1997 (1-2 Mbps) → Wi-Fi 7 (46+ Gbps)
- [ ] Compare MAC enhancements: DCF → EDCA → OFDMA → MLO
- [ ] Explain key innovations per generation: MIMO, OFDMA, BSS Coloring, TWT, MLO, Preamble Puncturing
- [ ] Analyze 2.4 / 5 / 6 / 60 GHz band trade-offs
- [ ] Understand 802.11 frame structure and addressing modes
- [ ] Evaluate real-world throughput vs PHY rate

---

## 📖 Core Concepts

### Wi-Fi Generation Timeline

```mermaid
timeline
    title 802.11 Evolution: 1997 → Present
    1997 : 802.11 (Legacy)
         : 1-2 Mbps, FHSS/DSSS, 2.4 GHz
    1999 : 802.11b (Wi-Fi 1*)
         : 11 Mbps, HR-DSSS (CCK), 2.4 GHz
    1999 : 802.11a (Wi-Fi 2*)
         : 54 Mbps, OFDM, 5 GHz
    2003 : 802.11g (Wi-Fi 3*)
         : 54 Mbps, OFDM, 2.4 GHz (backward compat)
    2009 : 802.11n (Wi-Fi 4)
         : 600 Mbps, MIMO (4×4), 40 MHz, 2.4/5 GHz
    2014 : 802.11ac (Wi-Fi 5)
         : 6.9 Gbps, MU-MIMO DL, 80/160 MHz, 256-QAM, 5 GHz only
    2019 : 802.11ax (Wi-Fi 6 / 6E)
         : 9.6 Gbps, OFDMA, MU-MIMO UL/DL, BSS Coloring, TWT, 1024-QAM
         : 6E adds 6 GHz (1.2 GHz spectrum)
    2024 : 802.11be (Wi-Fi 7)
         : 46+ Gbps, 320 MHz, 4096-QAM, MLO, Preamble Puncturing, MRU
         : 6 GHz mandatory, 5/6 GHz simultaneous
    2028* : 802.11bn (Wi-Fi 8)
         : UHR (Ultra High Reliability), deterministic latency
         : Sub-7 GHz + 60 GHz, AI-native PHY/MAC
```

> *Retroactive naming by Wi-Fi Alliance (2018)

### PHY Layer Comparison

| Feature | 802.11n (Wi-Fi 4) | 802.11ac (Wi-Fi 5) | 802.11ax (Wi-Fi 6/6E) | 802.11be (Wi-Fi 7) |
|---------|-------------------|---------------------|------------------------|---------------------|
| **Max PHY Rate** | 600 Mbps | 6.93 Gbps | 9.6 Gbps | 46.1 Gbps |
| **Bands** | 2.4, 5 GHz | 5 GHz | 2.4, 5, **6 GHz** | 2.4, 5, **6 GHz** |
| **Channel Width** | 20, 40 MHz | 20, 40, 80, 160 MHz | 20, 40, 80, 160 MHz | **20, 40, 80, 160, 320 MHz** |
| **Modulation** | 64-QAM | 256-QAM | **1024-QAM** | **4096-QAM** |
| **MIMO** | SU-MIMO 4×4 | **MU-MIMO DL 8×8** | MU-MIMO UL/DL 8×8 | MU-MIMO UL/DL **16×16** |
| **Multiple Access** | OFDM | OFDM | **OFDMA** | **OFDMA + MRU** |
| **Subcarrier Spacing** | 312.5 kHz | 312.5 kHz | **78.125 kHz** | 78.125 / 156.25 / 312.5 kHz |
| **OFDM Symbol Duration** | 3.2 µs + 0.4/0.8 µs CP | Same | **12.8 µs + 0.8/1.6/3.2 µs CP** | Same + 0.4 µs CP |
| **Spatial Reuse** | NA | NA | **BSS Coloring (SRG/OBSS PD)** | **Enhanced SR, MLO** |
| **Power Saving** | WMM-PS, U-APSD | Same | **TWT (Target Wake Time)** | **Enhanced TWT, MLO TWT** |
| **Multi-Link** | No | No | No | **MLO (Multi-Link Operation)** |
| **Puncturing** | No | No | No | **Preamble Puncturing** |
| **Deterministic Latency** | No | No | No | **Wi-Fi 8 target** |

---

### Key Innovations Deep Dive

#### 1. OFDMA (Orthogonal Frequency-Division Multiple Access)

```mermaid
graph TD
    subgraph OFDM[OFDM: One User per Symbol]
        O1[User A: All Subcarriers]
        O2[Symbol 1]
        O3[User B: All Subcarriers]
        O4[Symbol 2]
    end

    subgraph OFDMA[OFDMA: Multiple Users per Symbol]
        OA[RU 26-tone] --> OB[User A]
        OC[RU 52-tone] --> OD[User B]
        OE[RU 106-tone] --> OF[User C]
        OG[RU 242-tone] --> OH[User D]
        OI[RU 484-tone] --> OJ[User E]
        OK[RU 996-tone] --> OL[User F]
        OA -.->|Same Symbol| OC
        OC -.->|Same Symbol| OE
    end

    style OFDM fill:#fce4ec
    style OFDMA fill:#e8f5e9
```

| RU Size | Subcarriers | Typical Use |
|---------|-------------|-------------|
| 26-tone | 26 | IoT, low-rate, long-range |
| 52-tone | 52 | Voice, small packets |
| 106-tone | 106 | Standard data |
| 242-tone | 242 | High throughput |
| 484-tone | 484 | Very high throughput |
| 996-tone | 996 | Maximum throughput (20 MHz) |

#### 2. BSS Coloring (Spatial Reuse)

```mermaid
graph LR
    subgraph BSS1[BSS Color = 1]
        AP1[AP 1] --> STA1[STA 1]
        AP1 --> STA2[STA 2]
    end

    subgraph BSS2[BSS Color = 2]
        AP2[AP 2] --> STA3[STA 3]
        AP2 --> STA4[STA 4]
    end

    subgraph BSS3[BSS Color = 3]
        AP3[AP 3] --> STA5[STA 5]
    end

    STA1 -.->|OBSS PD<br/>Rx Threshold| AP2
    STA3 -.->|SRG<br/>Spatial Reuse Group| AP1
    style BSS1 fill:#e3f2fd
    style BSS2 fill:#e8f5e9
    style BSS3 fill:#fff3e0
```

- **BSS Color**: 6-bit field in PHY header (63 colors)
- **OBSS PD**: Overlapping BSS Packet Detect — ignore if RSSI < threshold
- **SRG**: Spatial Reuse Group — coordinated color reuse
- **Tx Power Adjustment**: Reduce power when transmitting to own BSS during OBSS

#### 3. Target Wake Time (TWT)

```mermaid
sequenceDiagram
    participant AP
    participant STA1
    participant STA2
    participant STA3

    AP->>STA1: TWT Setup (wake interval, duration, offset)
    AP->>STA2: TWT Setup (different schedule)
    AP->>STA3: TWT Setup (different schedule)

    loop Periodic Wake
        STA1->>AP: PS-Poll / Data (at scheduled TWT)
        STA2->>AP: Data (at scheduled TWT)
        STA3->>AP: Data (at scheduled TWT)
        AP-->>STA1: ACK / Block ACK
        AP-->>STA2: ACK / Block ACK
        AP-->>STA3: ACK / Block ACK
    end
```

- **Individual TWT**: Per-STA schedule
- **Broadcast TWT**: Group schedule for multicast
- **Trigger-based TWT**: AP triggers uplink (802.11ax)
- **MLO TWT**: Coordinated across links (802.11be)

#### 4. Multi-Link Operation (MLO) — Wi-Fi 7

```mermaid
graph TD
    subgraph MLD[Multi-Link Device (MLD)]
        direction TB
        Link1[Link 1: 2.4 GHz<br/>Legacy + 802.11be]
        Link2[Link 2: 5 GHz<br/>802.11ax/be]
        Link3[Link 3: 6 GHz<br/>802.11be]
    end

    subgraph Mode[MLO Modes]
        STR[STR: Simultaneous Transmit/Receive<br/>All links active, max throughput]
        NSTR[NSTR: Non-Simultaneous Tx/Rx<br/>One link at a time, power saving]
        eMLSR[eMLSR: Enhanced Multi-Link Single Radio<br/>Fast switching, quasi-simultaneous]
    end

    MLD --> Mode
    style MLD fill:#e3f2fd
    style Mode fill:#e8f5e9
```

| MLO Mode | Radio Requirement | Latency | Throughput | Power |
|----------|-------------------|---------|------------|-------|
| **STR** | Multiple radios | Lowest | Highest | Highest |
| **NSTR** | Single radio | Higher | Lower | Lowest |
| **eMLSR** | Single radio (fast switch) | Low | High | Medium |

#### 5. Preamble Puncturing

```mermaid
graph LR
    subgraph Traditional[Traditional: Full Channel Blocked]
        T1[20 MHz] --> T2[Blocked by Radar]
        T2 --> T3[Entire 160/320 MHz Unusable]
    end

    subgraph Punctured[Preamble Puncturing: Partial Use]
        P1[320 MHz Channel] --> P2[20 MHz Punctured]
        P2 --> P3[Remaining 300 MHz Usable]
    end

    style Traditional fill:#fce4ec
    style Punctured fill:#e8f5e9
```

- Allows using **partial channel** when portion occupied (radar, interference)
- Critical for **320 MHz** channels in 6 GHz
- Punctured RUs marked in HE PHY preamble

---

### MAC Layer Evolution

```mermaid
graph TD
    DCF[DCF: CSMA/CA<br/>802.11 Legacy]
    EDCA[EDCA / WMM: 4 ACs<br/>802.11e]
    OFDMA_MAC[OFDMA Scheduling<br/>802.11ax]
    MLO_MAC[MLO MAC<br/>802.11be]

    DCF --> EDCA
    EDCA --> OFDMA_MAC
    OFDMA_MAC --> MLO_MAC

    style DCF fill:#fce4ec
    style EDCA fill:#fff3e0
    style OFDMA_MAC fill:#e3f2fd
    style MLO_MAC fill:#e8f5e9
```

| Access Category | Priority | CW_min | CW_max | AIFS | Typical Traffic |
|-----------------|----------|--------|--------|------|-----------------|
| **AC_VO** (Voice) | Highest | 3 | 7 | 2 | VoIP, real-time |
| **AC_VI** (Video) | High | 7 | 15 | 2 | Streaming video |
| **AC_BE** (Best Effort) | Normal | 15 | 1023 | 3 | Web, email |
| **AC_BK** (Background) | Lowest | 15 | 1023 | 7 | Backup, bulk |

---

### 802.11 Frame Structure

```mermaid
graph LR
    Frame[802.11 Frame] --> FC[Frame Control<br/>2 bytes]
    Frame --> DUR[Duration/ID<br/>2 bytes]
    Frame --> ADDR[Address Fields<br/>3-4 × 6 bytes]
    Frame --> SEQ[Sequence Control<br/>2 bytes]
    Frame --> BODY[Frame Body<br/>0-2312 bytes]
    Frame --> FCS[FCS<br/>4 bytes]

    FC --> PROTO[Protocol Ver: 2 bits]
    FC --> TYPE[Type: 2 bits<br/>Mgmt/Ctrl/Data]
    FC --> SUBTYPE[Subtype: 4 bits]
    FC --> FLAGS[Flags: 8 bits<br/>Retry, Pwr Mgmt, More Data, Protected, Order]

    style Frame fill:#e3f2fd
```

#### Addressing Modes (To DS / From DS)

| To DS | From DS | Addr1 | Addr2 | Addr3 | Addr4 | Scenario |
|-------|---------|-------|-------|-------|-------|----------|
| 0 | 0 | DA | SA | BSSID | — | Ad-hoc (IBSS) |
| 0 | 1 | DA | BSSID | SA | — | **AP → STA (Downlink)** |
| 1 | 0 | BSSID | SA | DA | — | **STA → AP (Uplink)** |
| 1 | 1 | RA | TA | DA | SA | **WDS / Mesh (AP → AP)** |

---

### Band Comparison

| Band | Channels (20 MHz) | Max BW | Propagation | Interference | Regulation |
|------|-------------------|--------|-------------|--------------|------------|
| **2.4 GHz** | 1-13 (11 US) | 40 MHz | Best range, wall penetration | Extreme (BT, microwave, Zigbee) | Global unlicensed |
| **5 GHz** | ~25 (UNII-1/2a/2c/3) | 160 MHz | Moderate range | Moderate (radar = DFS) | DFS/TPC required |
| **6 GHz** | 59 (UNII-5/6/7/8) | **320 MHz** | Similar to 5 GHz | **Very low (new)** | AFC (Automated Frequency Coordination) |
| **60 GHz** | 4 (802.11ad/ay) | 2.16 GHz | Very short, blocked by walls | None (oxygen absorption) | Unlicensed |

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Wireless Fundamentals** | [10.1](../01-wireless-fundamentals/README.md) | OFDM, MIMO, beamforming, propagation |
| **MAC: Random Access** | [04.5](../04-data-link-layer/05-mac-random-access/README.md) | CSMA/CA, DCF, EDCA foundation |
| **MAC: Channelization** | [04.7](../04-data-link-layer/07-mac-channelization/README.md) | OFDMA, FDMA/TDMA/CDMA context |
| **Wi-Fi Data Link** | [04.13](../04-data-link-layer/13-wifi-data-link/README.md) | 802.11 MAC deep dive |
| **Wi-Fi Security** | [10.3](../03-wifi-security/README.md) | WPA3, OWE, SAE |
| **Network Devices** | [Module 11](../11-network-devices-and-infrastructure/README.md) | AP architecture, controllers, roaming |
| **Wireless Planning** | [10.11](../11-wireless-planning-optimization/README.md) | Site survey, channel planning, capacity |
| **Emerging Wireless** | [10.12](../12-emerging-wireless/README.md) | Wi-Fi 8, 60 GHz, Li-Fi |

---

## 🧪 Hands-On: Wi-Fi Frame Analysis

```python
#!/usr/bin/env python3
"""Parse 802.11 frame from pcap using scapy"""

from scapy.all import *

def parse_dot11(pkt):
    if not pkt.haslayer(Dot11):
        return

    fc = pkt[Dot11].FCfield
    type_subtype = (pkt[Dot11].type << 4) | pkt[Dot11].subtype

    type_names = {0: "Mgmt", 1: "Ctrl", 2: "Data"}
    subtype_mgmt = {0: "AssocReq", 1: "AssocResp", 2: "ReassocReq",
                    3: "ReassocResp", 4: "ProbeReq", 5: "ProbeResp",
                    8: "Beacon", 10: "Disassoc", 11: "Auth", 12: "Deauth"}
    subtype_ctrl = {8: "BlockAck", 9: "BlockAckReq", 10: "PS-Poll",
                    11: "RTS", 12: "CTS", 13: "Ack", 14: "CF-End"}

    t = pkt[Dot11].type
    st = pkt[Dot11].subtype

    if t == 0:
        st_name = subtype_mgmt.get(st, f"Mgmt-{st}")
    elif t == 1:
        st_name = subtype_ctrl.get(st, f"Ctrl-{st}")
    else:
        st_name = f"Data-{st}"

    ds_status = "ToDS" if fc & 0x01 else "FromDS" if fc & 0x02 else "IBSS"

    print(f"Type: {type_names[t]} ({st_name}) | DS: {ds_status}")
    print(f"  Addr1: {pkt[Dot11].addr1}  Addr2: {pkt[Dot11].addr2}  Addr3: {pkt[Dot11].addr3}")
    if pkt[Dot11].addr4:
        print(f"  Addr4: {pkt[Dot11].addr4}")

# Usage: parse a capture
# pkts = rdpcap("wifi_capture.pcap")
# for p in pkts: parse_dot11(p)
```

---

## 📋 Summary Checklist

- [ ] 802.11 generations: legacy → Wi-Fi 4/5/6/6E/7/8
- [ ] PHY evolution: DSSS → OFDM → OFDMA → MLO; modulation up to 4096-QAM
- [ ] Key features per gen: MIMO, MU-MIMO, OFDMA, BSS Coloring, TWT, MLO, Puncturing
- [ ] Band trade-offs: 2.4/5/6/60 GHz — channels, bandwidth, propagation, interference
- [ ] MAC evolution: DCF → EDCA → OFDMA scheduling → MLO MAC
- [ ] Frame structure: FC, addresses (4 modes), sequence, body, FCS
- [ ] Real-world throughput ≈ 40-60% of PHY rate (overhead, contention, retransmission)

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| [IEEE 802.11-2020](https://standards.ieee.org/ieee/802.11/) | Standard | Complete PHY/MAC specification |
| [802.11ax (Wi-Fi 6) Specification](https://www.ieee802.org/11/Reports/tgax_update.htm) | Standard | HE PHY/MAC |
| [802.11be (Wi-Fi 7) Specification](https://www.ieee802.org/11/Reports/tgbe_update.htm) | Standard | EHT PHY/MAC |
| *802.11ax: Wi-Fi 6/6E* (Khorov et al., IEEE Comm Surveys 2020) | Paper | Technical deep dive |
| *Wi-Fi 7: 802.11be Tutorial* (Bellalta, IEEE Comm Surveys 2023) | Paper | MLO, puncturing, MRU |
| [Wi-Fi Alliance Certification](https://www.wi-fi.org/discover-wi-fi/wi-fi-certified) | Program | Interoperability testing |

---

> **"Wi-Fi 7 doesn't just go faster — it goes *smarter*. MLO, puncturing, and MRU mean the spectrum finally works *for* you, not against you."** — *Next: [Wi-Fi Security](../03-wifi-security/README.md)*