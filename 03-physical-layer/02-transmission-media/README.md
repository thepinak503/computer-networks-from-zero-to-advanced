# 03.2 Transmission Media

> **"The medium is the message — and the constraint."** — *Marshall McLuhan, adapted for networking*

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [03.1 Signals: Analog vs Digital](../01-signals-analog-vs-digital/README.md) | [Module 03: Physical Layer](../README.md) | [03.3 Encoding Schemes](../03-encoding-schemes/README.md) |

---

## 🎯 Learning Objectives

- [ ] Compare guided vs unguided media
- [ ] Select copper category for given speed/distance
- [ ] Choose fiber type (SMF vs MMF) for reach/bandwidth
- [ ] Calculate link budget for wireless
- [ ] Understand impairment mechanisms per media type
- [ ] Identify connector and transceiver form factors

---

## 📖 Media Classification

```mermaid
graph TD
    A[Transmission Media] --> B[Guided (Wired)]
    A --> C[Unguided (Wireless)]
    
    B --> D[Copper]
    B --> E[Fiber Optics]
    
    D --> F[Twisted Pair UTP/STP]
    D --> G[Coaxial]
    
    E --> H[Single-Mode SMF]
    E --> I[Multi-Mode MMF]
    
    C --> J[Radio Waves]
    C --> K[Microwave]
    C --> L[Infrared]
    C --> M[Visible Light]
    C --> N[Satellite]
    
    style A fill:#e3f2fd
    style B fill:#e8f5e9
    style C fill:#fff3e0
```

---

## 🔌 Copper Media

### Twisted Pair (UTP/STP)

**Physics**: Twisting cancels common-mode noise (crosstalk, EMI). Each twist length differs to prevent resonance.

| Category | Bandwidth | Max Rate | Max Distance | Shielding | Typical Use |
|----------|-----------|----------|--------------|-----------|-------------|
| Cat 3 | 16 MHz | 10 Mbps | 100 m | UTP | Legacy 10BASE-T, phone |
| Cat 5 | 100 MHz | 100 Mbps | 100 m | UTP | 100BASE-TX |
| Cat 5e | 100 MHz | 1 Gbps | 100 m | UTP | 1000BASE-T |
| Cat 6 | 250 MHz | 1 Gbps (10G ≤55m) | 100 m | UTP/STP | 1000BASE-T, 10GBASE-T (short) |
| Cat 6a | 500 MHz | 10 Gbps | 100 m | STP/FTP | 10GBASE-T |
| Cat 7 | 600 MHz | 10/40 Gbps | 100 m | S/FTP | Data center, shielded |
| Cat 7a | 1000 MHz | 40 Gbps | 100 m | S/FTP | High-performance DC |
| Cat 8 | 2000 MHz | 25/40 Gbps | 30 m | S/FTP | Switch-to-switch (DC) |

```mermaid
graph LR
    subgraph UTP[UTP - Unshielded]
        U1[No foil/braid]
        U2[Lower cost]
        U3[More flexible]
        U4[Susceptible to EMI]
    end
    
    subgraph STP[STP/FTP - Shielded]
        S1[Foil around pairs (FTP)]
        S2[Braid overall (STP)]
        S3[Better EMI rejection]
        S4[Requires grounding]
        S5[Thicker, less flexible]
    end
    
    style UTP fill:#e3f2fd
    style STP fill:#fff3e0
```

#### Key Impairments

| Impairment | Cause | Mitigation |
|------------|-------|------------|
| **Attenuation** | Conductor resistance, dielectric loss | Larger gauge (23 AWG), better dielectric |
| **NEXT** (Near-End Crosstalk) | Capacitive/inductive coupling | Twist rate variation, pair separation |
| **FEXT** (Far-End Crosstalk) | Coupling along length | Same as NEXT + DSP cancellation |
| **Return Loss** | Impedance mismatch | Precision manufacturing, proper termination |
| **Alien Crosstalk** | Adjacent cables (Cat6a+) | Shielding, cable spacing |

### Coaxial Cable

**Structure**: Center conductor → dielectric → braid/foil shield → jacket

| Type | Impedance | Loss @ 1 GHz | Use Case |
|------|-----------|--------------|----------|
| RG-6 | 75 Ω | ~6 dB/100ft | Cable TV, DOCSIS, Satellite |
| RG-58 | 50 Ω | ~20 dB/100ft | Legacy 10BASE2 (Thinnet) |
| RG-59 | 75 Ω | ~12 dB/100ft | Video, CCTV |
| RG-11 | 75 Ω | ~3 dB/100ft | Long drops, backbone |
| LMR-400 | 50 Ω | ~4 dB/100ft | Wi-Fi antennas, RF |
| LMR-600 | 50 Ω | ~2.5 dB/100ft | Long RF runs |

---

## 💡 Fiber Optics

### Light Propagation Physics

```mermaid
graph LR
    subgraph SMF[Single-Mode Fiber SMF OS2]
        SM1[Core: 8-10 µm]
        SM2[Cladding: 125 µm]
        SM3[One mode: LP₀₁]
        SM4[No modal dispersion]
        SM5[Reach: 10-100+ km]
        SM6[Laser source: 1310/1550 nm]
    end
    
    subgraph MMF[Multi-Mode Fiber]
        MM1[Core: 50 or 62.5 µm]
        MM2[Cladding: 125 µm]
        MM3[Many modes]
        MM4[Modal dispersion limits BW×dist]
        MM5[Reach: 100-500 m @ 10G+]
        MM6[VCSEL source: 850 nm]
    end
    
    style SMF fill:#e8f5e9
    style MMF fill:#fff3e0
```

### Fiber Types & Performance

| Standard | Core/Cladding | Type | Bandwidth-Distance | Wavelength | Max Reach (10G) | Max Reach (100G) |
|----------|---------------|------|-------------------|------------|-----------------|------------------|
| OM1 | 62.5/125 µm | MMF | 200 MHz·km | 850/1300 nm | 33 m | — |
| OM2 | 50/125 µm | MMF | 500 MHz·km | 850/1300 nm | 82 m | — |
| OM3 | 50/125 µm | MMF | 2000 MHz·km | 850 nm | 300 m | 100 m (SR4) |
| OM4 | 50/125 µm | MMF | 4700 MHz·km | 850 nm | 400 m | 150 m (SR4) |
| OM5 | 50/125 µm | MMF | 4700 MHz·km | 850-953 nm | 400 m | 150 m (SWDM) |
| **OS2** | **9/125 µm** | **SMF** | **~Unlimited** | **1310/1550 nm** | **40 km (LR)** | **10 km (DR4/FR4)** |

### Fiber Impairments

| Impairment | Cause | Effect | Mitigation |
|------------|-------|--------|------------|
| **Attenuation** | Absorption, scattering | Power loss | EDFA, Raman amps, lower loss fiber |
| **Modal Dispersion** | Different path lengths (MMF) | Pulse broadening | SMF, OM4/OM5, VCSEL launch |
| **Chromatic Dispersion** | λ-dependent velocity (SMF) | Pulse broadening | DCF, DSP compensation, coherent |
| **PMD** (Polarization Mode Dispersion) | Fiber asymmetry | Random pulse spreading | DSP, coherent detection |
| **Nonlinear Effects** | High power (Kerr effect) | SPM, XPM, FWM, SRS, SBS | Power management, larger Aeff, DSP |

### Attenuation Windows

```mermaid
graph LR
    W1[850 nm] --> W1a[~2.5 dB/km MMF]
    W2[1310 nm] --> W2a[~0.35 dB/km SMF]
    W3[1550 nm] --> W3a[~0.22 dB/km SMF - BEST]
    W4[1625 nm] --> W4a[~0.25 dB/km L-band]
    
    style W3 fill:#c8e6c9
```

---

## 📡 Wireless Media (Unguided)

### Spectrum Allocation

| Band | Frequency | Wavelength | Propagation | Applications |
|------|-----------|------------|-------------|--------------|
| **VLF/LF/MF** | 3–3000 kHz | 100–1 km | Ground wave, water penetration | Submarine, navigation |
| **HF** | 3–30 MHz | 100–10 m | Ionospheric skip (global) | Amateur, aviation, military |
| **VHF** | 30–300 MHz | 10–1 m | Line-of-sight, diffraction | FM radio, TV, marine, ATC |
| **UHF** | 300–3000 MHz | 1 m–10 cm | LoS, building penetration | Cellular (450-960), GPS, Wi-Fi 2.4G |
| **SHF** | 3–30 GHz | 10 cm–1 cm | LoS, rain fade | Wi-Fi 5/6 GHz, 5G mmWave, SATCOM |
| **EHF** | 30–300 GHz | 1 cm–1 mm | High attenuation, huge BW | 5G/6G mmWave, Wi-Fi 7 (60 GHz) |

### Unlicensed ISM Bands

| Band | Frequency Range | Bandwidth | Channels | Technologies |
|------|-----------------|-----------|----------|--------------|
| **2.4 GHz** | 2.400–2.4835 GHz | 83.5 MHz | 11 (3 non-overlap) | Wi-Fi 4/5/6, BT, Zigbee, Microwave |
| **5 GHz** | 5.150–5.850 GHz | ~500 MHz | 25+ (20/40/80/160 MHz) | Wi-Fi 5/6/6E, 5G NR-U |
| **6 GHz** | 5.925–7.125 GHz | 1.2 GHz | 59+ (20/40/80/160/320 MHz) | Wi-Fi 6E/7, 5G NR-U |
| **60 GHz** | 57–71 GHz | 14 GHz | 4 (2.16 GHz each) | WiGig (802.11ad/ay), backhaul |

### Wireless Link Budget

```
Rx Power (dBm) = Tx Power + Tx Gain - Tx Cable Loss
                - Path Loss + Rx Gain - Rx Cable Loss

Link Margin = Rx Power - Rx Sensitivity
Target: > 10-20 dB margin
```

#### Path Loss Models

| Model | Formula | Use Case |
|-------|---------|----------|
| **Free Space (FSPL)** | 20log₁₀(d) + 20log₁₀(f) + 32.44 (dB) | LoS, satellite |
| **Two-Ray Ground** | 40log₁₀(d) - 20log₁₀(h₁h₂) | Rural, flat terrain |
| **Log-Distance** | PL(d₀) + 10n·log₁₀(d/d₀) + Xσ | General (n=2-4) |
| **Okumura-Hata** | Empirical urban/suburban | Cellular planning |
| **3GPP TR 38.901** | Complex multi-scenario | 5G NR |

---

## 🔗 Connectors & Transceivers

### Copper Connectors

| Standard | Connector | Pairs | Pinout (T568B) |
|----------|-----------|-------|----------------|
| 10/100BASE-T | RJ45 | 2 (1-2, 3-6) | 1:TX+, 2:TX-, 3:RX+, 6:RX- |
| 1000BASE-T | RJ45 | 4 (all) | All 8 pins bidirectional |
| 10GBASE-T | RJ45 | 4 (all) | All 8 pins, Cat6a+ |

### Fiber Connectors

| Connector | Ferrule | Polish | Density | Use Case |
|-----------|---------|--------|---------|----------|
| **LC** | 1.25 mm | UPC/APC | High | SFP/QSFP, data center |
| **SC** | 2.5 mm | UPC/APC | Medium | Patch panels, older gear |
| **MTP/MPO** | 12/24 fiber | APC | Very High | 400G/800G, parallel optics |
| **CS** | 1.0 mm | APC | Ultra High | 800G/1.6T (SN/CS) |
| **MDC** | 1.25 mm | APC | Very High | 400G QSFP-DD (dual LC) |

### Transceiver Form Factors

| Form Factor | Max Speed | Power | Reach Options | Use Case |
|-------------|-----------|-------|---------------|----------|
| **SFP** | 1G/2.5G/5G | ~1W | SR/LR/ER/ZR | Access, enterprise |
| **SFP+** | 10G/16G/25G | ~1.5W | SR/LR/ER | Data center, metro |
| **SFP28** | 25G | ~1.5W | SR/LR | 25G Eth, 5G fronthaul |
| **QSFP+** | 40G | ~3.5W | SR4/LR4 | 40G aggregation |
| **QSFP28** | 100G | ~4.5W | SR4/LR4/ER4/DR4/FR4 | 100G backbone |
| **QSFP56** | 200G | ~6W | SR4/FR4/LR4 | 200G data center |
| **QSFP-DD** | 400G | ~12W | SR8/DR4/FR4/LR4 | 400G core |
| **OSFP** | 400G/800G | ~15W | SR8/DR8/FR8/LR8 | 400G/800G, better thermal |

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Signals** | [03.1](../01-signals-analog-vs-digital/README.md) | Media constrains signal types and bandwidth |
| **Encoding Schemes** | [03.3](../03-encoding-schemes/README.md) | Media determines encoding (e.g., PAM4 for high-speed copper) |
| **Ethernet Physical** | [03.10](../10-ethernet-physical-evolution/README.md) | Ethernet standards define media specs per speed |
| **Data Center Infrastructure** | [Module 11](../11-network-devices-and-infrastructure/README.md) | Cabling, patch panels, structured wiring |
| **Wireless & Mobile** | [Module 10](../10-wireless-and-mobile-networks/README.md) | RF propagation, antenna theory, spectrum |
| **DCI / Long Haul** | [Module 14](../14-virtualization-and-cloud-networking/README.md) | Coherent optics, DWDM, submarine cables |

---

## 🧪 Hands-On: Link Budget Calculator

```python
def link_budget(tx_power_dbm, tx_gain_dbi, tx_loss_db,
                distance_km, freq_ghz, rx_gain_dbi, rx_loss_db,
                rx_sensitivity_dbm, margin_db=0):
    """
    Calculate wireless link budget using Free Space Path Loss
    """
    # FSPL = 20*log10(d) + 20*log10(f) + 32.44
    fspl = 20 * np.log10(distance_km) + 20 * np.log10(freq_ghz) + 32.44
    
    rx_power = tx_power_dbm + tx_gain_dbi - tx_loss_db - fspl + rx_gain_dbi - rx_loss_db
    link_margin = rx_power - rx_sensitivity_dbm - margin_db
    
    return {
        'fspl_db': fspl,
        'rx_power_dbm': rx_power,
        'link_margin_db': link_margin,
        'viable': link_margin > 0
    }

# Example: 2.4 GHz Wi-Fi, 100m, 20 dBm Tx, 5 dBi antennas, -82 dBm sensitivity
result = link_budget(20, 5, 1, 0.1, 2.4, 5, 1, -82)
print(f"FSPL: {result['fspl_db']:.1f} dB")
print(f"Rx Power: {result['rx_power_dbm']:.1f} dBm")
print(f"Margin: {result['link_margin_db']:.1f} dB")
print(f"Viable: {result['viable']}")
```

---

## 📋 Summary Checklist

- [ ] Guided media: copper (twisted pair, coax), fiber (SMF, MMF)
- [ ] Unguided media: radio, microwave, IR, visible light, satellite
- [ ] Cat 6a = 10GBASE-T to 100m; Cat 8 = 25/40G to 30m
- [ ] SMF (OS2) = long reach (km); MMF (OM3/OM4/OM5) = short reach (100-400m)
- [ ] Fiber windows: 850nm (MMF), 1310nm/1550nm (SMF, lowest loss)
- [ ] Wireless: FSPL for LoS; log-distance for general; margin > 10 dB
- [ ] Transceiver form factors scale with speed: SFP → SFP+ → QSFP28 → QSFP-DD → OSFP

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| *Optical Fiber Communications* (Agrawal) | Textbook | Fiber physics, impairments |
| *Wireless Communications* (Goldsmith) | Textbook | Wireless propagation, link budget |
| TIA-568 / ISO/IEC 11801 | Standards | Structured cabling |
| IEEE 802.3 Clause 80+ | Standard | Ethernet PHY media specs |

---

> **"Choose your media wisely — it determines your reach, speed, and budget."** — *Next: [Encoding Schemes](../03-encoding-schemes/README.md)*