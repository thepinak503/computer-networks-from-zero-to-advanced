# 03.11 Fiber Optics Deep Dive

> **"Light carries the internet. Understanding fiber is understanding the backbone."**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [03.10 Ethernet Physical Layer Evolution](../10-ethernet-physical-evolution/README.md) | [Module 03: Physical Layer](../README.md) | [03.12 Wireless Physical Layer](../12-wireless-physical-layer/README.md) |

---

## 🎯 Learning Objectives

- [ ] Explain light propagation in fiber (Snell's law, total internal reflection)
- [ ] Distinguish SMF vs MMF: modes, dispersion, reach
- [ ] Calculate link budget: attenuation, dispersion, power margin
- [ ] Understand WDM: CWDM, DWDM, flex-grid
- [ ] Describe coherent detection and DSP functions
- [ ] Identify nonlinear effects and mitigation

---

## 📖 Fiber Physics Fundamentals

### Total Internal Reflection

```mermaid
graph LR
    subgraph FIBER[Step-Index Fiber]
        CORE[Core: n₁ ≈ 1.48]
        CLAD[Cladding: n₂ ≈ 1.46]
        CORE -.->|n₁ > n₂| CLAD
    end
    
    subgraph TIR[Total Internal Reflection]
        A[Light Ray] --> B[Angle θ > θ_c]
        B --> C[Reflected back to core]
        C --> D[Propagates]
    end
    
    subgraph CRITICAL[Critical Angle]
        θ_c = arcsin(n₂/n₁) ≈ 82°
        NA = √(n₁² - n₂²) ≈ 0.2-0.3
    end
    
    style FIBER fill:#e3f2fd
    style TIR fill:#e8f5e9
```

### Numerical Aperture (NA) & Acceptance Angle

```
NA = √(n₁² - n₂²) = sin(θ_a)
θ_a = arcsin(NA)  (max acceptance angle in air)
```

| Fiber Type | Core n₁ | Cladding n₂ | NA | θ_a |
|------------|---------|-------------|-----|-----|
| SMF (OS2) | 1.468 | 1.462 | 0.13 | ~7.5° |
| MMF (OM3/4) | 1.482 | 1.462 | 0.24 | ~14° |
| MMF (OM1) | 1.495 | 1.462 | 0.275 | ~16° |

---

## 🌊 Modes & Dispersion

### Single-Mode Fiber (SMF)

**Only LP₀₁ mode propagates** (V-number < 2.405)

```
V = (2πa/λ) × NA
```

| Parameter | SMF OS2 (G.652.D) |
|-----------|-------------------|
| Core diameter | 8.2-9 µm |
| MFD @ 1310 nm | 9.2 ± 0.4 µm |
| MFD @ 1550 nm | 10.4 ± 0.5 µm |
| Cutoff wavelength | ≤ 1260 nm |

### Multi-Mode Fiber (MMF)

**Many modes propagate** (V-number > 2.405)

| Type | Core | Bandwidth @ 850 nm | Max 10G Reach | Max 100G Reach |
|------|------|-------------------|---------------|----------------|
| OM1 | 62.5 µm | 200 MHz·km | 33 m | — |
| OM2 | 50 µm | 500 MHz·km | 82 m | — |
| OM3 | 50 µm | 2000 MHz·km | 300 m | 100 m |
| OM4 | 50 µm | 4700 MHz·km | 400 m | 150 m |
| OM5 | 50 µm | 4700 MHz·km (WBMMF) | 400 m | 150 m |

### Dispersion Types

```mermaid
graph TD
    DISP[Dispersion in Fiber] --> MODAL[Modal Dispersion MMF]
    DISP --> CHROM[Chromatic Dispersion SMF]
    DISP --> PMD[Polarization Mode Dispersion]
    
    MODAL --> MOD1[Different path lengths]
    MOD1 --> MOD2[Pulse broadening]
    MOD2 --> MOD3[Limits BW×Distance]
    
    CHROM --> CHR1[Material: n(λ)]
    CHROM --> CHR2[Waveguide: geometry]
    CHR1 --> CHR3[Different λ = different v_g]
    CHR3 --> CHR4[Pulse broadening]
    
    PMD --> PMD1[Fiber asymmetry]
    PMD1 --> PMD2[Two polarization modes]
    PMD2 --> PMD3[Random walk Δτ]
    PMD3 --> PMD4[√L scaling]
    
    style MODAL fill:#fff3e0
    style CHROM fill:#fce4ec
    style PMD fill:#f3e5f5
```

| Dispersion | Fiber | Cause | Scaling | Mitigation |
|------------|-------|-------|---------|------------|
| **Modal** | MMF | Path length differences | Linear with L | SMF, VCSEL launch, OM4/5 |
| **Chromatic (CD)** | SMF | λ-dependent group velocity | Linear with L | DCF, DSP, coherent |
| **PMD** | SMF | Birefringence | √L | DSP, coherent |

---

## 📉 Attenuation & Link Budget

### Attenuation Windows

```mermaid
graph LR
    subgraph ATT[Attenuation vs Wavelength]
        W1[850 nm] --> A1[~2.5 dB/km MMF]
        W2[1310 nm] --> A2[~0.35 dB/km SMF]
        W3[1550 nm] --> A3[~0.22 dB/km SMF - BEST]
        W4[1625 nm] --> A4[~0.25 dB/km L-band]
    end
    
    style W3 fill:#c8e6c9
```

### Link Budget Calculation

```
Rx Power (dBm) = Tx Power + Tx Gain - Connector Loss
                - Fiber Attenuation × Length
                - Splice Loss × Count
                - Margin (aging, repair)
```

| Component | Typical Loss |
|-----------|--------------|
| Connector (LC/SC) | 0.2-0.5 dB |
| Connector (MTP/MPO) | 0.3-0.75 dB |
| Splice (fusion) | 0.05-0.1 dB |
| Splice (mechanical) | 0.2-0.5 dB |
| Fiber (SMF @ 1550 nm) | 0.22 dB/km |
| Fiber (MMF @ 850 nm) | 2.5-3.5 dB/km |

### Example: 100GBASE-LR4 (10 km)

| Parameter | Value |
|-----------|-------|
| Tx Power (per lane) | -4.5 to +4.5 dBm |
| Fiber loss (10 km × 0.22) | -2.2 dB |
| Connectors (2 × 0.5) | -1.0 dB |
| Splices (2 × 0.1) | -0.2 dB |
| Margin | -3.0 dB |
| **Rx Power (min)** | **-10.9 dBm** |
| Receiver Sensitivity | -10.3 dBm (per lane) |
| **Link Margin** | **~0.6 dB** (tight!) |

---

## 🌈 WDM: Wavelength Division Multiplexing

### DWDM ITU Grid (C-Band)

```
Center: 193.10 THz (1552.52 nm)
Spacing: 50 GHz (0.4 nm) or 100 GHz (0.8 nm) or 200 GHz (1.6 nm)
Channels: ~80 (50 GHz), ~40 (100 GHz), ~20 (200 GHz)
```

| Spacing | Channels (C-band) | Symbol Rate | Typical Modulation | Capacity |
|---------|-------------------|-------------|-------------------|----------|
| 50 GHz | 80 | 32 GBaud | 16-QAM | 80 × 200G = 16 Tbps |
| 75 GHz | 60 | 64 GBaud | 64-QAM | 60 × 400G = 24 Tbps |
| 100 GHz | 40 | 90+ GBaud | 64-QAM/256-QAM | 40 × 600G = 24 Tbps |

### CWDM (Coarse WDM)

| Parameter | Value |
|-----------|-------|
| Spacing | 20 nm |
| Channels | 18 (1270-1610 nm) |
| Reach | ≤ 80 km (no amps) |
| Cost | Lower (uncooled lasers) |
| Use | Metro, access, enterprise |

### Flex-Grid (Elastic Optical Network)

- **Granularity**: 12.5 GHz (6.25 GHz in newer specs)
- **Variable bandwidth**: Allocate N × 12.5 GHz slices
- **Super-channels**: Multiple adjacent carriers for > 400G
- **Standards**: ITU-T G.694.1, OpenROADM

---

## 🎯 Coherent Detection & DSP

### Direct Detection vs Coherent

| Feature | Direct Detection | Coherent Detection |
|---------|------------------|-------------------|
| **Receiver** | Photodiode (intensity only) | 90° hybrid + 2 balanced PDs + LO |
| **Recovers** | Amplitude only | Amplitude + Phase (I & Q) |
| **Modulation** | OOK, PAM4 | QPSK, 16/64/256-QAM, PCS |
| **Dispersion Comp** | DCF (optical) | DSP (digital) |
| **Sensitivity** | ~-20 dBm | ~-30 to -40 dBm |
| **Reach** | ≤ 100 km (amplified) | 1000+ km |
| **Cost/Power** | Low | High (DSP ASIC) |

### Coherent Receiver Block Diagram

```mermaid
graph LR
    subgraph COH[Coherent Receiver]
        SIG[Signal In] --> HYB[90° Optical Hybrid]
        LO[Local Oscillator Laser] --> HYB
        HYB --> PD1[Balanced PD: I]
        HYB --> PD2[Balanced PD: Q]
        PD1 --> ADC1[ADC]
        PD2 --> ADC2[ADC]
        ADC1 --> DSP[Digital Signal Processing]
        ADC2 --> DSP
        DSP --> OUT[Decoded Bits]
    end
    
    style COH fill:#e8f5e9
```

### DSP Functions

| Function | Description | Algorithm |
|----------|-------------|-----------|
| **Chromatic Dispersion Compensation** | Undo CD in digital domain | Frequency-domain equalizer (FDE) |
| **PMD Compensation** | Track polarization rotation | CMA, RLS, or pilot-aided |
| **Carrier Phase Recovery** | Remove LO phase noise | Viterbi-Viterbi, BPS, pilot-aided |
| **Frequency Offset Est.** | Coarse + fine LO offset | FFT-based, pilot-aided |
| **Adaptive Equalization** | Residual ISI, nonlinear | LMS, RLS, Volterra, NN |
| **FEC Decoding** | Correct residual errors | SD-FEC, oFEC, LDPC, Staircase |
| **Probabilistic Constellation Shaping** | Match distribution to channel | Maxwell-Boltzmann, Huffman |

---

## ⚡ Fiber Nonlinear Effects

**Kerr effect**: n = n₀ + n₂·I (intensity-dependent refractive index)

| Effect | Cause | Impact | Mitigation |
|--------|-------|--------|------------|
| **SPM** (Self-Phase Modulation) | Own signal intensity | Spectral broadening, phase noise | Power management, larger Aeff |
| **XPM** (Cross-Phase Modulation) | Other channels in WDM | Phase noise on neighbors | Lower power, wider spacing |
| **FWM** (Four-Wave Mixing) | Multiple channels + phase match | New frequencies (crosstalk) | Uneven spacing, dispersion |
| **SRS** (Stimulated Raman Scattering) | High power → Stokes shift | Power tilt (long λ gain) | Power management, counter-pump |
| **SBS** (Stimulated Brillouin Scattering) | High power → acoustic wave | Narrowband reflection, loss | Phase modulation, broader linewidth |

```mermaid
graph LR
    subgraph NONLIN[Nonlinear Thresholds]
        P1[SPM: ~1-5 mW per channel]
        P2[XPM: ~1-5 mW per channel]
        P3[FWM: Depends on CD, spacing]
        P4[SRS: ~100 mW total (C-band)]
        P5[SBS: ~5-10 mW (narrow linewidth)]
    end
    
    style NONLIN fill:#fff3e0
```

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Transmission Media** | [03.2](../02-transmission-media/README.md) | Fiber types, connectors, transceivers |
| **Encoding/Modulation** | [03.3](../03-encoding-schemes/README.md) / [03.7](../07-modulation/README.md) | PAM4, QAM, 64b/66b on fiber |
| **Ethernet Physical** | [03.10](../10-ethernet-physical-evolution/README.md) | Ethernet over fiber specs |
| **Multiplexing** | [03.5](../05-multiplexing/README.md) | WDM, DWDM, flex-grid |
| **Network Infrastructure** | [Module 11](../11-network-devices-and-infrastructure/README.md) | Cabling, patch panels, structured wiring |
| **DCI / Long Haul** | [Module 14](../14-virtualization-and-cloud-networking/README.md) | 400ZR, OpenZR+, submarine cables |

---

## 🧪 Hands-On: Fiber Link Budget Calculator

```python
def fiber_link_budget(
    tx_power_dbm,           # Transmitter output power
    tx_connector_loss_db,   # Tx side connector loss
    fiber_type,             # 'SMF_1310', 'SMF_1550', 'MMF_850'
    length_km,              # Fiber length
    splice_count,           # Number of fusion splices
    rx_connector_loss_db,   # Rx side connector loss
    rx_sensitivity_dbm,     # Receiver sensitivity
    margin_db=3.0           # System margin
):
    """
    Calculate fiber link budget
    """
    # Attenuation coefficients (dB/km)
    attenuation = {
        'SMF_1310': 0.35,
        'SMF_1550': 0.22,
        'MMF_850': 3.0,
        'MMF_1300': 1.0,
    }
    
    alpha = attenuation.get(fiber_type, 0.22)
    fiber_loss = alpha * length_km
    splice_loss = splice_count * 0.1  # Fusion splice
    
    rx_power = (tx_power_dbm 
                - tx_connector_loss_db 
                - fiber_loss 
                - splice_loss 
                - rx_connector_loss_db)
    
    link_margin = rx_power - rx_sensitivity_dbm - margin_db
    
    return {
        'tx_power_dbm': tx_power_dbm,
        'fiber_loss_db': fiber_loss,
        'splice_loss_db': splice_loss,
        'connector_loss_db': tx_connector_loss_db + rx_connector_loss_db,
        'rx_power_dbm': rx_power,
        'rx_sensitivity_dbm': rx_sensitivity_dbm,
        'link_margin_db': link_margin,
        'viable': link_margin > 0
    }

# Example: 100GBASE-LR4 (10 km SMF @ 1550 nm)
result = fiber_link_budget(
    tx_power_dbm=0.0,           # Typical per lane
    tx_connector_loss_db=0.5,
    fiber_type='SMF_1550',
    length_km=10,
    splice_count=2,
    rx_connector_loss_db=0.5,
    rx_sensitivity_dbm=-10.3,   # 100GBASE-LR4 spec
    margin_db=3.0
)

print("=== 100GBASE-LR4 Link Budget (10 km) ===")
for k, v in result.items():
    if isinstance(v, float):
        print(f"  {k}: {v:.2f} dB")
    else:
        print(f"  {k}: {v}")

# Max reach calculator
def max_reach(tx_power, rx_sens, alpha, conn_loss, splice_loss_per_km=0.1, margin=3.0):
    """Calculate max reach for given power budget"""
    total_loss_budget = tx_power - rx_sens - margin - conn_loss
    # Loss = alpha*L + splice_loss*L
    L_max = total_loss_budget / (alpha + splice_loss_per_km)
    return L_max

print(f"\nMax reach (1550 nm, 0 dBm Tx, -10.3 dBm Rx): {max_reach(0, -10.3, 0.22, 1.0):.1f} km")
print(f"Max reach (1310 nm, 0 dBm Tx, -10.3 dBm Rx): {max_reach(0, -10.3, 0.35, 1.0):.1f} km")
print(f"Max reach (850 nm MMF, -4 dBm Tx, -6 dBm Rx): {max_reach(-4, -6, 3.0, 1.0):.3f} km ({max_reach(-4, -6, 3.0, 1.0)*1000:.0f} m)")
```

---

## 📋 Summary Checklist

- [ ] SMF: single mode (LP₀₁), 9 µm core, 1310/1550 nm, km reach
- [ ] MMF: multiple modes, 50/62.5 µm core, 850 nm, 100-400 m reach
- [ ] Modal dispersion limits MMF bandwidth-distance product
- [ ] Chromatic dispersion (CD) limits SMF; compensated by DCF or DSP
- [ ] PMD: random, √L scaling; DSP in coherent receivers
- [ ] Attenuation: 0.22 dB/km @ 1550 nm (best), 0.35 @ 1310 nm, ~3 @ 850 nm
- [ ] WDM: CWDM (20 nm, 18 ch), DWDM (50/100 GHz, 40-80 ch), flex-grid (12.5 GHz)
- [ ] Coherent detection: recovers phase + amplitude → QPSK to 256-QAM + PCS
- [ ] DSP: CD/PMD compensation, carrier recovery, adaptive equalization, FEC
- [ ] Nonlinearities: SPM, XPM, FWM, SRS, SBS; managed by power, DSP, fiber design

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| *Optical Fiber Communications* (Agrawal, 5th ed.) | Textbook | Fiber physics, nonlinearities, coherent |
| *Fiber-Optic Communication Systems* (Agrawal) | Textbook | Systems, WDM, amplifiers |
| *Coherent Optical Communications* (Kikuchi) | Book | Coherent detection, DSP |
| ITU-T G.652 / G.654 / G.657 | Standards | Fiber specifications |
| OIF-400ZR / OpenZR+ / OpenROADM | Standards | Coherent pluggables, DCI |

---

> **"Fiber is not infinite bandwidth — it's a nonlinear, dispersive channel that DSP tames."** — *Next: [Wireless Physical Layer](../12-wireless-physical-layer/README.md)*