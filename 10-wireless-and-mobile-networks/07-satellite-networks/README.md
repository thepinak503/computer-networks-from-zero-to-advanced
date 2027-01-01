# 10.7 Satellite Networks: GEO / MEO / LEO

> **"Space is the ultimate high ground. Whoever controls the orbit controls the connectivity."**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [10.6 Mobile IP & Roaming](../06-mobile-ip-roaming/README.md) | [Module 10: Wireless & Mobile Networks](../README.md) | [10.8 IoT Wireless](../08-iot-wireless/README.md) |

---

## 🎯 Learning Objectives

- [ ] Compare GEO, MEO, LEO orbits: altitude, latency, coverage, constellation size
- [ ] Analyze major constellations: Starlink, OneWeb, Kuiper, Telesat, Iridium, Globalstar
- [ ] Understand satellite link budget: FSPL, atmospheric loss, antenna gain, G/T
- [ ] Describe user terminal (UT) technology: phased array, tracking, power
- [ ] Explain gateway/ground station architecture: feeder links, TT&C, gateways
- [ ] Evaluate routing: bent-pipe vs regenerative, ISL (laser/RF), store-and-forward
- [ ] Assess integration: 5G NTN (Non-Terrestrial Networks), direct-to-cell
- [ ] Compare LEO latency vs fiber, jitter, reliability challenges

---

## 📖 Core Concepts

### Orbital Regimes Comparison

```mermaid
graph TD
    subgraph GEO[GEO: Geostationary Earth Orbit]
        G1[Altitude: 35,786 km]
        G2[Period: 24 hrs (sidereal)]
        G3[Fixed position relative to Earth]
        G4[Coverage: 1/3 Earth per satellite]
        G5[Latency: ~240 ms RTT (min)]
        G6[Satellites for global: 3]
        G7[Examples: Intelsat, SES, Inmarsat, ViaSat, Hughes]
    end

    subgraph MEO[MEO: Medium Earth Orbit]
        M1[Altitude: 2,000 - 35,786 km]
        M2[Period: 2 - 24 hrs]
        M3[Moving relative to Earth]
        M4[Coverage: Regional per satellite]
        M5[Latency: ~50-150 ms RTT]
        M6[Constellation: 10-30 sats]
        M7[Examples: O3b (SES), GPS, Galileo, GLONASS, BeiDou]
    end

    subgraph LEO[LEO: Low Earth Orbit]
        L1[Altitude: 160 - 2,000 km]
        L2[Period: 90 - 120 min]
        L3[Fast moving (7.8 km/s)]
        L4[Coverage: Small spot per satellite]
        L5[Latency: ~20-50 ms RTT]
        L6[Constellation: 100s - 10,000s sats]
        L7[Examples: Starlink, OneWeb, Kuiper, Iridium, Globalstar, Telesat]
    end

    style GEO fill:#ffcdd2
    style MEO fill:#fff3e0
    style LEO fill:#c8e6c9
```

| Parameter | GEO | MEO (O3b) | LEO (Starlink) |
|-----------|-----|-----------|----------------|
| **Altitude** | 35,786 km | 8,062 km | 550 km (Gen2: 340-570 km) |
| **Round-trip Latency** | ~500-600 ms | ~150 ms | **20-40 ms** |
| **Coverage per Sat** | ~1/3 Earth | Regional | ~1,000 km diameter |
| **Sats for Global** | 3 | ~20 | **4,000-42,000** |
| **Sat Lifetime** | 15+ years | 10-15 years | **5-7 years** |
| **Launch Cost/Sat** | $100M+ | $20-50M | **<$500k (mass production)** |
| **User Terminal** | Fixed dish (60-120 cm) | Tracking dish (2.4-4.5m) | **Phased array (pizza box)** |
| **Frequency Bands** | C/Ku/Ka-band | Ka/V-band | **Ku/Ka/E-band, Optical ISL** |
| **Doppler Shift** | Negligible | Moderate | **High (±250 kHz @ Ku)** |

---

### Major LEO Constellations

```mermaid
graph TD
    subgraph Starlink[Starlink (SpaceX)]
        S1[Gen1: 4,408 sats @ 550 km, 53°]
        S2[Gen2: 29,988 sats @ 340-614 km]
        S3[Laser ISL: 100+ Gbps/sat]
        S4[Direct-to-Cell: T-Mobile, 2024+]
        S5[User: 2.4M+ (2024)]
    end

    subgraph OneWeb[OneWeb (Eutelsat)]
        O1[648 sats @ 1,200 km, 87.9°]
        O2[No ISL (bent-pipe via gateways)]
        O3[Enterprise/Gov focus]
        O4[Merger with Eutelsat 2023]
    end

    subgraph Kuiper[Project Kuiper (Amazon)]
        K1[3,236 sats @ 590-630 km]
        K2[Laser ISL planned]
        K3[Consumer + Enterprise]
        K4[Launch: 2024-2029 (Vulcan, Ariane, New Glenn)]
    end

    subgraph Telesat[Telesat Lightspeed]
        T1[298 sats @ 1,000-1,325 km]
        T2[Ka/V-band, Laser ISL]
        T3[Enterprise, Gov, Mobile backhaul]
    end

    subgraph Legacy[Legacy LEO]
        I1[Iridium: 66 sats @ 780 km, L-band, 2.4 kbps]
        I2[Globalstar: 48 sats @ 1,414 km, S-band]
        I3[Orbcomm: M2M, VHF/UHF]
    end

    style Starlink fill:#e3f2fd
    style OneWeb fill:#e8f5e9
    style Kuiper fill:#fff3e0
    style Telesat fill:#fce4ec
    style Legacy fill:#f3e5f5
```

#### Starlink Architecture Deep Dive

```mermaid
graph LR
    subgraph Space[Space Segment]
        SAT[Satellite<br/>Bus + Payload]
        SAT --> LASER[Laser ISL<br/>4-8 links, 100+ Gbps]
        SAT --> PA[Phased Array Antenna<br/>Ku/Ka/E-band]
        SAT --> D2C[Direct-to-Cell Payload<br/>eNB-in-space]
    end

    subgraph Ground[Ground Segment]
        UT[User Terminal<br/>Phased Array, Self-align]
        GW[Gateway<br/>Feeder Links (Ka/E-band)]
        TT&C[TT&C Stations<br/>Telemetry, Tracking, Command]
        POP[PoPs / Internet Exchange]
    end

    subgraph Network[Network Architecture]
        UT -->|Ku/Ka| SAT
        SAT -->|Laser ISL| SAT2[Next Satellite]
        SAT -->|Ka/E-band| GW
        GW -->|Fiber| POP
        POP --> Internet[Internet Backbone]
        D2C -->|LTE/NR Band| PHONE[Standard Smartphone]
    end

    style Space fill:#e3f2fd
    style Ground fill:#e8f5e9
    style Network fill:#fff3e0
```

---

### Satellite Link Budget

```mermaid
graph TD
    subgraph Uplink[Uplink: UT → Satellite]
        U1[UT EIRP: Pt + Gt - Lt]
        U2[FSPL: 20log(d) + 20log(f) + 92.45]
        U3[Atmospheric Loss: Rain, Gas, Scintillation]
        U4[Satellite G/T: Gr - 10log(Tsys)]
        U5[C/N0 = EIRP - FSPL - Latm + G/T - k]
    end

    subgraph Downlink[Downlink: Satellite → UT]
        D1[Sat EIRP: Pt + Gt - Lt]
        D2[FSPL: Same formula]
        D3[Atmospheric Loss]
        D4[UT G/T: Gr - 10log(Tsys)]
        D5[C/N0 = EIRP - FSPL - Latm + G/T - k]
    end

    subgraph KeyParams[Key Parameters]
        K1[k = -228.6 dBW/Hz/K (Boltzmann)]
        K2[Tsys = Tant + Trecv + Tant*(1-1/L)]
        K3[G/T = Figure of Merit (dB/K)]
        K4[Rain Fade: ITU-R P.618, up to 20 dB @ Ka]
        K5[Pointing Loss: 0.5-3 dB]
    end

    Uplink --> KeyParams
    Downlink --> KeyParams
    style Uplink fill:#e3f2fd
    style Downlink fill:#e8f5e9
```

#### Link Budget Example: Starlink Gen2 @ 550 km, Ka-band

| Parameter | Uplink (UT→Sat) | Downlink (Sat→UT) |
|-----------|-----------------|-------------------|
| **Frequency** | 27.5-30 GHz | 17.7-21.2 GHz |
| **TX Power** | 100 W (20 dBW) | 50 W (17 dBW) |
| **TX Ant Gain** | 38 dBi (phased array) | 45 dBi (sat spot beam) |
| **EIRP** | 58 dBW | 62 dBW |
| **Distance** | 550-1,100 km | 550-1,100 km |
| **FSPL** | 194-198 dB | 188-192 dB |
| **Atmospheric Loss** | 0.5-15 dB (rain) | 0.5-10 dB (rain) |
| **RX Ant Gain** | 45 dBi (sat) | 38 dBi (UT) |
| **System Noise Temp** | 500 K | 150 K |
| **G/T** | 18 dB/K | 16 dB/K |
| **C/N0** | 85-95 dB-Hz | 88-98 dB-Hz |
| **Data Rate (est.)** | 50-200 Mbps | 100-500 Mbps |

---

### Inter-Satellite Links (ISL)

```mermaid
graph TD
    subgraph RF_ISL[RF ISL]
        R1[Frequency: Ka/V/E-band (26-40/40-75/71-86 GHz)]
        R2[Range: 1,000-5,000 km]
        R3[Data Rate: 1-10 Gbps]
        R4[Antenna: Mechanical steerable or phased array]
        R5[Latency: Speed of light in vacuum]
        R6[Examples: OneWeb (none), Kuiper (planned), Telesat]
    end

    subgraph Optical_ISL[Optical ISL (Laser)]
        O1[Wavelength: 1550 nm (C-band)]
        O2[Range: 1,000-5,000+ km]
        O3[Data Rate: 100-200+ Gbps]
        O4[Terminal: Coarse + Fine pointing (µrad)]
        O5[Advantages: No spectrum license, high bandwidth, secure]
        O6[Challenges: Acquisition, vibration, sun exclusion]
        O7[Examples: Starlink (v1.5+), Telesat, SpaceX Starship]
    end

    subgraph Routing[Routing with ISL]
        RT1[Mesh Topology: Dynamic routing]
        RT2[Path: UT → Sat → ISL hops → Gateway → Internet]
        RT3[Latency: ~speed of light in fiber (2/3 c)]
        RT4[Advantage: Fewer gateways, global coverage]
        RT5[O3b/GEO: No ISL → Bent-pipe via gateway]
    end

    RF_ISL --> Routing
    Optical_ISL --> Routing
    style Optical_ISL fill:#c8e6c9
```

---

### 5G Non-Terrestrial Networks (NTN)

```mermaid
graph TD
    subgraph NTN_Arch[3GPP NTN Architecture (Rel-17/18)]
        UE[UE] -->|Uu (NR)| SAT[Satellite (NTN Payload)]
        SAT -->|N3| UPF[UPF]
        SAT -.->|ISL| SAT2[Other Sat]
        GW[Gateway] -->|N3| UPF
        SAT -->|Feeder Link| GW
    end

    subgraph NTN_Types[NTN Types]
        T1[Transparent (Bent-Pipe)<br/>Rel-17: Satellite = RF Repeater<br/>gNB on ground]
        T2[Regenerative (Onboard gNB)<br/>Rel-18: gNB on satellite<br/>Full NR processing]
        T3[IOC (Inter-Operation)<br/>Satellite + Terrestrial coordination]
    end

    subgraph Challenges[NTN Challenges]
        C1[Doppler: ±250 kHz (Ku) → Pre-compensation]
        C2[Delay: 5-30 ms (LEO) → HARQ RTT, Timing Advance]
        C3[Beam Footprint: Large cells → Interference]
        C4[Mobility: Satellite moves, UE fixed → Handover]
        C5[Link Budget: Low G/T → Coverage enhancement]
    end

    NTN_Arch --> NTN_Types
    NTN_Types --> Challenges
    style NTN_Arch fill:#e3f2fd
    style NTN_Types fill:#e8f5e9
    style Challenges fill:#fff3e0
```

#### 5G NTN Key Parameters (Rel-17)

| Parameter | Value | Impact |
|-----------|-------|--------|
| **Max Doppler Shift** | ±750 Hz (FR1), ±250 kHz (FR2) | Pre-comp at UE/sat, frequency tracking |
| **Max Propagation Delay** | 30 ms (LEO), 250 ms (GEO) | Extended TA, HARQ RTT, RACH config |
| **Cell Radius** | Up to 100 km (LEO), 500 km (GEO) | Large TA range, PRACH format |
| **Doppler Rate** | Up to 1.5 kHz/s | Continuous tracking needed |
| **Frequency Bands** | n256 (S-band), n255 (L-band), n257/258 (Ka) | Shared with terrestrial |

---

### Direct-to-Cell (DTC) / Supplemental Coverage from Space (SCS)

```mermaid
sequenceDiagram
    participant Phone as Standard Smartphone
    participant Sat as Satellite (eNB/gNB in space)
    participant Core as MNO Core (EPC/5GC)

    Note over Phone, Sat: No hardware change on phone
    Note over Phone, Sat: Uses existing LTE/NR bands (e.g., Band 25, n25)

    Phone->>Sat: RACH (Extended range, long preamble)
    Sat->>Phone: RAR (Timing Advance compensated)
    Phone->>Sat: RRC Setup / Attach
    Sat->>Core: GTP Tunnel (Feeder link)
    Core->>Sat: Authentication, Session Setup
    Sat->>Phone: Service Accept
    Phone->>Sat: Data (SMS, IoT, Voice future)
```

| Company | Partner MNO | Status | Technology |
|---------|-------------|--------|------------|
| **Starlink** | T-Mobile US, Optus, Rogers, One NZ, Salt, Entel | **2024: Text, 2025: Voice/Data** | eNB-in-space (LTE Band 25) |
| **AST SpaceMobile** | AT&T, Verizon, Vodafone, Rakuten | **2024: Demo, 2025: Commercial** | Phased array, 4G/5G |
| **Lynk Global** | 30+ MNOs | **2023: SMS operational** | "Cell tower in space" |
| **Apple/Globalstar** | Emergency SOS via Satellite | **2022: iPhone 14+** | Custom L-band, messaging only |

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Wireless Fundamentals** | [10.1](../01-wireless-fundamentals/README.md) | Link budget, FSPL, atmospheric loss, Doppler |
| **Cellular Architecture** | [10.4](../04-cellular-architecture/README.md) | 5G NTN integration, feeder links, core network |
| **5G Deep Dive** | [10.5](../05-5g-deep-dive/README.md) | NTN Rel-17/18, regenerative payload, direct-to-cell |
| **Mobile IP & Roaming** | [10.6](../06-mobile-ip-roaming/README.md) | Handover between satellite/terrestrial, GTP |
| **Internet Architecture** | [Module 15](../15-modern-internet-architecture/README.md) | Inter-satellite routing, laser mesh, global backbone |
| **Interplanetary** | [Module 17](../17-emerging-networking/README.md) | DTN, Bundle Protocol, deep space comms |

---

## 🧪 Hands-On: Satellite Link Budget Calculator

```python
#!/usr/bin/env python3
"""Satellite Link Budget Calculator"""

import math

# Constants
k = -228.6  # dBW/Hz/K (Boltzmann)
c = 299792458  # m/s

def fspl_db(freq_ghz: float, dist_km: float) -> float:
    """Free-space path loss in dB"""
    return 92.45 + 20*math.log10(freq_ghz) + 20*math.log10(dist_km)

def rain_attenuation_db(freq_ghz: float, elev_deg: float, rain_rate: float = 25) -> float:
    """Simplified ITU-R P.618 rain attenuation"""
    if elev_deg < 10:
        return 999  # Link unavailable
    # Simplified: specific attenuation * effective path length
    gamma_r = 0.0001 * freq_ghz**1.2 * rain_rate**1.0  # dB/km
    h_R = 4.5  # rain height km
    L_s = h_R / math.sin(math.radians(elev_deg))  # slant path
    L_eff = L_s * (1 - math.exp(-0.05 * L_s)) / (0.05 * L_s)  # effective
    return gamma_r * L_eff

def gas_attenuation_db(freq_ghz: float, elev_deg: float) -> float:
    """Simplified ITU-R P.676 gaseous attenuation"""
    # Oxygen + Water vapor peaks
    if 57 < freq_ghz < 64:  # O2 peak
        return 15 / math.sin(math.radians(elev_deg))
    if 180 < freq_ghz < 190:  # H2O peak
        return 10 / math.sin(math.radians(elev_deg))
    return 0.1 / math.sin(math.radians(elev_deg))

def link_budget(tx_eirp_dbw: float, freq_ghz: float, dist_km: float,
                elev_deg: float, rx_gt_dbk: float, rain_rate: float = 0,
                bw_mhz: float = 100) -> dict:
    fspl = fspl_db(freq_ghz, dist_km)
    rain = rain_attenuation_db(freq_ghz, elev_deg, rain_rate)
    gas = gas_attenuation_db(freq_ghz, elev_deg)
    pointing = 1.0  # dB

    cn0 = tx_eirp_dbw - fspl - rain - gas - pointing + rx_gt_dbk - k
    cn = cn0 - 10*math.log10(bw_mhz * 1e6)

    return {
        "fspl_db": round(fspl, 1),
        "rain_db": round(rain, 1),
        "gas_db": round(gas, 1),
        "cn0_dbhz": round(cn0, 1),
        "cn_db": round(cn, 1),
        "margin_db": round(cn, 1)  # Subtract required C/N for modulation
    }

# Starlink Gen2 example
result = link_budget(58, 20, 1100, 45, 16, 0, 240)
for k, v in result.items():
    print(f"{k}: {v} dB")
```

---

## 📋 Summary Checklist

- [ ] **Orbits**: GEO (35,786 km, 500+ ms), MEO (8,000 km, 150 ms), LEO (550 km, 20-40 ms)
- [ ] **Constellations**: Starlink (laser ISL, direct-to-cell), OneWeb (bent-pipe), Kuiper (planned), Telesat, Iridium/Globalstar (legacy)
- [ ] **Link Budget**: FSPL, rain fade (Ka/V-band critical), G/T, EIRP, C/N0
- [ ] **User Terminal**: Phased array (LEO), tracking dish (MEO/GEO), self-aligning
- [ ] **ISL**: RF (Ka/V/E-band) vs Optical (1550 nm, 100+ Gbps), mesh routing
- [ ] **5G NTN**: Transparent (Rel-17) vs Regenerative (Rel-18), Doppler/delay compensation
- [ ] **Direct-to-Cell**: Standard phone + satellite eNB/gNB, MNO partnerships

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| [3GPP TS 38.811](https://www.3gpp.org/ftp/Specs/latest/Rel-18/38_series/) | TR | NR NTN Study |
| [3GPP TS 38.821](https://www.3gpp.org/ftp/Specs/latest/Rel-18/38_series/) | TR | NTN for IoT |
| [ITU-R P.618](https://www.itu.int/rec/R-REC-P.618) | Rec | Rain attenuation |
| [ITU-R P.676](https://www.itu.int/rec/R-REC-P.676) | Rec | Gaseous attenuation |
| *Satellite Communications Systems* (Maral & Bousquet) | Book | Comprehensive satcom |
| *LEO Satellite Communications* (Kumar et al., IEEE 2023) | Paper | Modern LEO survey |
| [Starlink FCC Filings](https://fcc.report/IBFS/SpaceX) | Regulatory | Technical parameters |

---

> **"LEO constellations don't just reduce latency — they invert the economics of global connectivity. The ground segment becomes the bottleneck."** — *Next: [IoT Wireless](../08-iot-wireless/README.md)*