# 03.10 Ethernet Physical Layer Evolution

> **"Ethernet: from thick yellow cable to 400 Gbps over fiber — same frame, new physics."**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [03.9 Synchronization & Clock Recovery](../09-synchronization-clock-recovery/README.md) | [Module 03: Physical Layer](../README.md) | [03.11 Fiber Optics Deep Dive](../11-fiber-optics-deep-dive/README.md) |

---

## 🎯 Learning Objectives

- [ ] Trace Ethernet PHY evolution from 10 Mbps to 400+ Gbps
- [ ] Understand encoding, media, and reach per generation
- [ ] Explain auto-negotiation and link training
- [ ] Identify transceiver form factors per speed
- [ ] Relate physical layer to MAC (reconciliation sublayer)

---

## 📖 Ethernet PHY Generations

```mermaid
graph LR
    subgraph GEN1[Generation 1: 10 Mbps]
        E1[10BASE-5 Thicknet]
        E2[10BASE-2 Thinnet]
        E3[10BASE-T UTP]
        E4[10BASE-FL Fiber]
    end
    
    subgraph GEN2[Generation 2: 100 Mbps]
        F1[100BASE-TX UTP]
        F2[100BASE-FX Fiber]
        F3[100BASE-T4 4-pair Cat3]
    end
    
    subgraph GEN3[Generation 3: 1 Gbps]
        G1[1000BASE-T 4-pair Cat5e]
        G2[1000BASE-SX/LX Fiber]
        G3[1000BASE-CX Copper]
    end
    
    subgraph GEN4[Generation 4: 10 Gbps]
        H1[10GBASE-T Cat6a]
        H2[10GBASE-SR/LR/ER Fiber]
        H3[10GBASE-CX4 Copper]
    end
    
    subgraph GEN5[Generation 5: 25/50/100 Gbps]
        I1[25GBASE-SR/LR]
        I2[50GBASE-SR/FR/LR]
        I3[100GBASE-SR4/LR4/ER4/DR4/FR4]
    end
    
    subgraph GEN6[Generation 6: 200/400/800 Gbps]
        J1[200GBASE-SR4/FR4/LR4]
        J2[400GBASE-SR8/DR4/FR4/LR4]
        J3[800GBASE-SR8/DR8/FR8/LR8]
    end
    
    GEN1 --> GEN2 --> GEN3 --> GEN4 --> GEN5 --> GEN6
    style GEN1 fill:#e3f2fd
    style GEN6 fill:#f3e5f5
```

---

## 📊 Detailed Comparison Table

| Standard | Year | Media | Encoding | Reach | Connector | Form Factor |
|----------|------|-------|----------|-------|-----------|-------------|
| **10BASE-5** | 1983 | Thick coax (RG-8) | Manchester | 500 m | N (tap) | — |
| **10BASE-2** | 1985 | Thin coax (RG-58) | Manchester | 185 m | BNC | — |
| **10BASE-T** | 1990 | Cat3 UTP (2 pair) | Manchester | 100 m | RJ45 | — |
| **100BASE-TX** | 1995 | Cat5 UTP (2 pair) | 4B/5B + MLT-3 | 100 m | RJ45 | — |
| **100BASE-FX** | 1995 | MMF 62.5/125 | 4B/5B + NRZI | 2 km | SC/ST | — |
| **1000BASE-T** | 1999 | Cat5e UTP (4 pair) | 8b/10b (4D PAM5) | 100 m | RJ45 | — |
| **1000BASE-SX** | 1998 | MMF 50/62.5 | 8b/10b | 220-550 m | LC | SFP |
| **1000BASE-LX** | 1998 | SMF 9/125 | 8b/10b | 5-10 km | LC | SFP |
| **10GBASE-T** | 2006 | Cat6a UTP (4 pair) | 64b/66b + PAM16 | 100 m | RJ45 | — |
| **10GBASE-SR** | 2002 | MMF OM3/OM4 | 64b/66b | 300-400 m | LC | SFP+ |
| **10GBASE-LR** | 2002 | SMF OS2 | 64b/66b | 10 km | LC | SFP+ |
| **25GBASE-SR** | 2016 | MMF OM4 | 64b/66b + RS-FEC | 100 m | LC | SFP28 |
| **25GBASE-LR** | 2016 | SMF OS2 | 64b/66b + RS-FEC | 10 km | LC | SFP28 |
| **100GBASE-SR4** | 2010 | MMF OM4 (4×25G) | 64b/66b + RS-FEC | 100 m | MPO-12 | QSFP28 |
| **100GBASE-LR4** | 2010 | SMF OS2 (4×25G λ) | 64b/66b + RS-FEC | 10 km | LC | QSFP28 |
| **100GBASE-DR4** | 2017 | SMF OS2 (4×25G) | 64b/66b + RS-FEC | 500 m | MPO-12 | QSFP28 |
| **400GBASE-SR8** | 2017 | MMF OM4 (8×50G) | 64b/66b + KP4 | 100 m | MPO-24 | QSFP-DD/OSFP |
| **400GBASE-DR4** | 2017 | SMF OS2 (4×100G) | 64b/66b + KP4 | 500 m | MPO-12 | QSFP-DD/OSFP |
| **400GBASE-FR4** | 2018 | SMF OS2 (4×100G λ) | 64b/66b + KP4 | 2 km | LC | QSFP-DD/OSFP |
| **400GBASE-LR4** | 2018 | SMF OS2 (4×100G λ) | 64b/66b + KP4 | 10 km | LC | QSFP-DD/OSFP |
| **800GBASE-SR8** | 2023 | MMF OM4/OM5 (8×100G) | 64b/66b + KP4 | 100 m | MPO-24 | OSFP |
| **800GBASE-DR8** | 2023 | SMF OS2 (8×100G) | 64b/66b + KP4 | 500 m | MPO-24 | OSFP |

---

## 🔧 Key Technologies per Generation

### 10 Mbps: Manchester + Coax/UTP
- **Self-clocking** (transition every bit)
- **Collision detection** (CSMA/CD) on shared medium
- **Preamble**: 64 bits (7 bytes 0x55 + 1 byte SFD)

### 100 Mbps: 4B/5B + MLT-3
- **4B/5B**: DC balance, transition density
- **MLT-3**: 3-level, reduces spectral content (FCC Class B)
- **Scrambler** not needed (4B/5B guarantees transitions)

### 1 Gbps: 8b/10b + PAM5 (4D)
- **8b/10b**: Running disparity, error detection
- **PAM5 (4D)**: 5 levels on 4 pairs = 8 bits/baud
- **DSP**: Echo cancellation, NEXT/FEXT cancellation
- **Auto-negotiation** mandatory

### 10 Gbps: 64b/66b + Scrambler
- **64b/66b**: 3.125% overhead vs 25% for 8b/10b
- **Scrambler**: x⁵⁸+x³⁹+1, self-synchronizing
- **FEC optional** (Fire Code) for 10GBASE-R

### 25-100 Gbps: 64b/66b + RS-FEC (Mandatory)
- **RS-FEC (544,514)**: ~5.8% overhead, corrects 15 symbols
- **Lane-based**: 4×25G, 10×10G, etc.
- **PAM4** for electrical (100GBASE-CR4, 200GBASE-CR4)

### 200-400 Gbps: PAM4 + KP4 FEC
- **PAM4**: 2 bits/symbol, 3 eyes
- **KP4 FEC**: RS(544,514) + Fire Code concatenated
- **Pre-FEC BER target**: ~10⁻⁴ (KP4 can correct)
- **Coherent** for long reach (400ZR/ZR+)

---

## ⚙️ Auto-Negotiation & Link Training

### Auto-Negotiation (Clause 28/73/98)

```mermaid
graph LR
    subgraph AN[Auto-Negotiation Flow]
        L1[Link Up] --> L2[FLP / Fast Link Pulses]
        L2 --> L3[Exchange Abilities]
        L3 --> L4[Resolve Common Mode]
        L4 -->|Success| L5[Link Up at Highest Common]
        L4 -->|Fail| L6[Parallel Detection / Legacy]
    end
    
    style AN fill:#e8f5e9
```

| Generation | Method | Details |
|------------|--------|---------|
| **10/100/1000BASE-T** | NLP / FLP (Clause 28) | 100 Mbps FLP burst |
| **10GBASE-T** | Clause 73 | Extended next page, LDPC training |
| **25G+ (backplane)** | Clause 73 | KR training, coefficient exchange |
| **25G+ (optical)** | Clause 73 + Mgmt | No training; management channel |

### Link Training (10GBASE-T, 25G/50G/100G KR)

**Purpose**: Optimize TX FIR taps (pre/main/post cursor) for channel.

```mermaid
graph LR
    subgraph LT[Link Training (10GBASE-T)]
        T1[Initialize: Preset coefficients] --> T2[Transmit Training Pattern]
        T2 --> T3[Receiver Measures SNR]
        T3 --> T4[Request Coefficient Update]
        T4 --> T5[Transmitter Adjusts Taps]
        T5 --> T2
        T2 -->|Converged| T6[Normal Operation]
    end
    
    style LT fill:#fff3e0
```

---

## 🔌 Transceiver Evolution

| Form Factor | Introduced | Max Speed | Lanes | Power | Reach Types |
|-------------|------------|-----------|-------|-------|-------------|
| **GBIC** | 1995 | 1 Gbps | 1 | ~3W | SX, LX, ZX |
| **SFP** | 2001 | 4.25 Gbps | 1 | ~1W | SR, LR, ER, ZR |
| **XENPAK** | 2001 | 10 Gbps | 4 | ~10W | SR, LR, ER |
| **X2** | 2003 | 10 Gbps | 4 | ~4W | SR, LR, ER |
| **XFP** | 2002 | 10 Gbps | 1 | ~2.5W | SR, LR, ER |
| **SFP+** | 2006 | 16 Gbps | 1 | ~1.5W | SR, LR, ER |
| **QSFP+** | 2009 | 40 Gbps | 4 | ~3.5W | SR4, LR4 |
| **SFP28** | 2014 | 25 Gbps | 1 | ~1.5W | SR, LR |
| **QSFP28** | 2014 | 100 Gbps | 4 | ~4.5W | SR4, LR4, DR4, FR4 |
| **QSFP56** | 2017 | 200 Gbps | 4 | ~6W | SR4, FR4, LR4 |
| **QSFP-DD** | 2017 | 400 Gbps | 8 | ~12W | SR8, DR4, FR4, LR4 |
| **OSFP** | 2018 | 800 Gbps | 8 | ~15W | SR8, DR8, FR8, LR8 |

---

## 📐 Reconciliation Sublayer (RS) & PCS

```mermaid
graph LR
    subgraph MAC[MAC Layer]
        MAC_TX[Tx] --> RS[Reconciliation Sublayer]
        RS --> PCS[Physical Coding Sublayer]
        PCS --> PMA[Physical Medium Attachment]
        PMA --> PMD[Physical Medium Dependent]
        PMD --> MEDIA[Media]
        
        MEDIA --> PMD_RX[PMD Rx]
        PMD_RX --> PMA_RX[PMA Rx]
        PMA_RX --> PCS_RX[PCS Rx]
        PCS_RX --> RS_RX[RS Rx]
        RS_RX --> MAC_RX[MAC Rx]
    end
    
    style MAC fill:#e3f2fd
    style RS fill:#fff3e0
    style PCS fill:#e8f5e9
    style PMA fill:#fce4ec
    style PMD fill:#f3e5f5
```

| Sublayer | Function | Key Standards |
|----------|----------|---------------|
| **RS** | MII/GMII/XGMII/25GMII/100GMII/400GMII | Clause 22/35/46/109/134 |
| **PCS** | Encoding (8b/10b, 64b/66b), scrambling, FEC | Clause 36/49/82/91/119/134 |
| **PMA** | Serialization, CDR, PRBS test | Clause 51/72/109/119/134 |
| **PMD** | Optics/electrical, Tx/Rx, safety | Clause 38/52/59/95/111/122/138/140 |

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Encoding Schemes** | [03.3](../03-encoding-schemes/README.md) | Each Ethernet gen uses specific encoding |
| **Transmission Media** | [03.2](../02-transmission-media/README.md) | Media defines reach and encoding choice |
| **Synchronization** | [03.9](../09-synchronization-clock-recovery/README.md) | CDR specs per generation |
| **Error Detection** | [03.8](../08-error-detection-physical/README.md) | PCS error detection per speed |
| **Data Link Layer** | [Module 04](../04-data-link-layer/README.md) | MAC frame unchanged since 10 Mbps |
| **Network Devices** | [Module 11](../11-network-devices-and-infrastructure/README.md) | Switch ASICs implement PCS/PMA |
| **DCI / Coherent** | [Module 14](../14-virtualization-and-cloud-networking/README.md) | 400ZR/ZR+ for > 100 km |

---

## 🧪 Hands-On: Ethernet PHY Identification

```python
# Parse IEEE 802.3 standard naming convention
# Format: [speed]BASE-[media][reach][lanes]

import re

def parse_ethernet_standard(name):
    """Parse Ethernet PHY standard name"""
    # Pattern: speed BASE media reach lanes
    # e.g., 100GBASE-SR4, 400GBASE-DR4, 10GBASE-T
    
    pattern = r'(\d+(?:\.\d+)?)G?BASE-([A-Z]+)(\d*)'
    match = re.match(pattern, name.upper())
    
    if not match:
        return None
    
    speed_str, media, lanes_str = match.groups()
    speed = float(speed_str)
    lanes = int(lanes_str) if lanes_str else 1
    
    # Media type mapping
    media_map = {
        'T': 'Twisted Pair',
        'CX': 'Twinax Copper',
        'KX': 'Backplane',
        'KR': 'Backplane (with training)',
        'SR': 'Short Reach (MMF, 850nm)',
        'LR': 'Long Reach (SMF, 1310nm)',
        'ER': 'Extended Reach (SMF, 1550nm)',
        'ZR': 'Ultra Long Reach (SMF, 1550nm, ~80km)',
        'FR': 'Medium Reach (SMF, 1310nm, 2km)',
        'DR': 'Medium Reach (SMF, 1310nm, 500m, parallel)',
        'LR4': '4×LR (WDM)',
        'LR8': '8×LR (WDM)',
    }
    
    media_type = media_map.get(media, media)
    per_lane = speed / lanes
    
    return {
        'standard': name,
        'aggregate_speed_gbps': speed,
        'lanes': lanes,
        'per_lane_gbps': per_lane,
        'media': media_type,
        'encoding': '64b/66b' if speed >= 10 else ('8b/10b' if speed >= 1 else '4B/5B')
    }

# Test
standards = [
    '10BASE-T', '100BASE-TX', '1000BASE-T', '1000BASE-SX',
    '10GBASE-SR', '10GBASE-LR', '10GBASE-T',
    '25GBASE-SR', '25GBASE-LR',
    '100GBASE-SR4', '100GBASE-LR4', '100GBASE-DR4',
    '400GBASE-SR8', '400GBASE-DR4', '400GBASE-FR4', '400GBASE-LR4',
    '800GBASE-SR8', '800GBASE-DR8'
]

for std in standards:
    info = parse_ethernet_standard(std)
    print(f"{std:20s} → {info['aggregate_speed_gbps']:.0f}G = {info['lanes']}×{info['per_lane_gbps']:.0f}G {info['media']} ({info['encoding']})")
```

---

## 📋 Summary Checklist

- [ ] 10M: Manchester, coax/UTP, shared medium, CSMA/CD
- [ ] 100M: 4B/5B + MLT-3, Cat5, switched
- [ ] 1G: 8b/10b + 4D PAM5 (copper) or 8b/10b (fiber)
- [ ] 10G: 64b/66b + scrambler, optional FEC
- [ ] 25-100G: 64b/66b + **mandatory RS-FEC**, PAM4 electrical
- [ ] 200-400G: PAM4 + **KP4 FEC**, parallel lanes (4/8)
- [ ] 800G: PAM4 + KP4, 8 lanes, OSFP form factor
- [ ] Auto-negotiation: FLP (copper), Clause 73 (backplane), management (optical)
- [ ] Link training: TX FIR coefficient optimization (10GBASE-T, KR)
- [ ] Form factors: SFP → SFP+ → SFP28 → QSFP+ → QSFP28 → QSFP56 → QSFP-DD/OSFP

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| IEEE 802.3 (all clauses) | Standard | Complete PHY specs |
| *Ethernet: The Definitive Guide* (Spurgeon) | Book | Practical Ethernet |
| *High-Speed Ethernet* (Trawick) | Book | 10G-400G PHY details |
| OIF-400ZR / OpenZR+ | Standard | Coherent pluggables |
| Ethernet Alliance Roadmap | Whitepaper | Future speeds (1.6T, 3.2T) |

---

> **"Ethernet's genius: the frame format never changed. Only the physics got faster."** — *Next: [Fiber Optics Deep Dive](../11-fiber-optics-deep-dive/README.md)*