# 10.1 Wireless Fundamentals

> **"Wireless is just physics with a marketing budget. The spectrum doesn't care about your business model."**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [Module 09: Network Security](../09-network-security/README.md) | [Module 10: Wireless & Mobile Networks](../README.md) | [10.2 Wi-Fi Evolution](../02-wifi-evolution/README.md) |

---

## 🎯 Learning Objectives

- [ ] Explain electromagnetic spectrum allocation and regulation (ITU, FCC, regional bodies)
- [ ] Describe radio wave propagation: free-space path loss, reflection, diffraction, scattering
- [ ] Characterize fading: large-scale (path loss, shadowing) and small-scale (multipath, Doppler)
- [ ] Understand MIMO: spatial diversity, spatial multiplexing, beamforming principles
- [ ] Calculate link budget: EIRP, receiver sensitivity, fade margin, SNR
- [ ] Apply Shannon-Hartley to wireless channels with fading
- [ ] Compare modulation schemes for wireless: BPSK, QPSK, 16/64/256/1024-QAM
- [ ] Explain OFDM/OFDMA: subcarriers, cyclic prefix, PAPR, resource blocks

---

## 📖 Core Concepts

### Electromagnetic Spectrum & Regulation

```mermaid
graph LR
    subgraph ITU[ITU Regions]
        R1[Region 1: Europe, Africa, Middle East, N. Asia]
        R2[Region 2: Americas]
        R3[Region 3: Asia-Pacific ex. N. Asia]
    end

    subgraph Bands[Key Wireless Bands]
        VLF[VLF: 3-30 kHz]
        LF[LF: 30-300 kHz]
        MF[MF: 300 kHz-3 MHz]
        HF[HF: 3-30 MHz]
        VHF[VHF: 30-300 MHz]
        UHF[UHF: 300 MHz-3 GHz]
        SHF[SHF: 3-30 GHz]
        EHF[EHF: 30-300 GHz]
        THz[THz: 300 GHz-3 THz]
        Light[Light: 300 GHz-400 THz]
    end

    subgraph Apps[Applications]
        WiFi[Wi-Fi: 2.4/5/6/60 GHz]
        Cell[Cellular: 600 MHz-100 GHz]
        BT[Bluetooth: 2.4 GHz]
        LoRa[LoRaWAN: Sub-GHz]
        Sat[Satellite: L/S/C/Ku/Ka/V-band]
        Radar[Radar: S/C/X/Ku/K/Ka-band]
    end

    ITU --> Bands
    Bands --> Apps
    style WiFi fill:#e3f2fd
    style Cell fill:#e8f5e9
    style BT fill:#fff3e0
    style LoRa fill:#fce4ec
    style Sat fill:#f3e5f5
```

| Band | Frequency | Wavelength | Key Uses | Propagation |
|------|-----------|------------|----------|-------------|
| **VLF/LF** | 3-300 kHz | 100-1 km | Submarine, navigation | Ground wave, penetrates water |
| **MF/HF** | 300 kHz-30 MHz | 1 km-10 m | AM radio, aviation, maritime | Skywave (ionospheric) |
| **VHF** | 30-300 MHz | 10-1 m | FM radio, TV, marine, ATC | Line-of-sight, some diffraction |
| **UHF** | 300 MHz-3 GHz | 1 m-10 cm | **Cellular, Wi-Fi, Bluetooth, GPS, TV** | LoS, building penetration |
| **SHF** | 3-30 GHz | 10 cm-1 cm | **5G mmWave, Wi-Fi 6E/7, Satellite, Radar** | LoS only, rain fade |
| **EHF** | 30-300 GHz | 1 cm-1 mm | **6G, Wi-Fi 8, backhaul, imaging** | Severe atmospheric absorption |
| **THz** | 300 GHz-3 THz | 1 mm-0.1 mm | **Future 6G, spectroscopy** | Molecular absorption peaks |
| **Light** | 300 GHz-400 THz | 1 mm-750 nm | **Li-Fi, free-space optics** | Blocked by opaque objects |

---

### Radio Wave Propagation

```mermaid
graph TD
    Tx[Transmitter] -->|LoS| Rx[Receiver]
    Tx -->|Reflection| R1[Ground/Building] --> Rx
    Tx -->|Diffraction| D1[Building Edge] --> Rx
    Tx -->|Scattering| S1[Foliage/Rough Surface] --> Rx
    Tx -->|Multipath| M1[Multiple Paths] -->|Constructive/Destructive| Rx

    style Tx fill:#e3f2fd
    style Rx fill:#e8f5e9
    style M1 fill:#fff3e0
```

#### Free-Space Path Loss (FSPL)

```
FSPL(dB) = 20 log₁₀(d) + 20 log₁₀(f) + 20 log₁₀(4π/c)
         ≈ 32.44 + 20 log₁₀(f_MHz) + 20 log₁₀(d_km)
```

| Distance | 900 MHz | 2.4 GHz | 5 GHz | 28 GHz | 60 GHz |
|----------|---------|---------|-------|--------|--------|
| 10 m     | 51 dB   | 60 dB   | 66 dB | 81 dB  | 87 dB  |
| 100 m    | 71 dB   | 80 dB   | 86 dB | 101 dB | 107 dB |
| 1 km     | 91 dB   | 100 dB  | 106 dB| 121 dB | 127 dB |
| 10 km    | 111 dB  | 120 dB  | 126 dB| 141 dB | 147 dB |

#### Propagation Models

| Model | Environment | Formula | Use Case |
|-------|-------------|---------|----------|
| **Free Space** | LoS, no obstacles | FSPL formula | Satellite, microwave links |
| **Two-Ray Ground** | Flat ground reflection | 40 log₁₀(d) - 20 log₁₀(hₜhᵣ) | Rural, highway |
| **Okumura-Hata** | Urban/suburban/rural | Empirical, frequency/distance/height | Cellular planning |
| **COST-231 Hata** | Extended to 2 GHz | Urban correction factor | GSM/UMTS planning |
| **3GPP 38.901** | 5G NR (0.5-100 GHz) | Clustered Delay Line (CDL) | 5G system-level sim |
| **Winner II** | Indoor/outdoor | Scenarios A1-B4 | Wi-Fi, LTE, 5G eval |
| **Ray Tracing** | Site-specific | Geometric optics + UTD | Dense urban, mmWave |

---

### Fading: Large-Scale vs Small-Scale

```mermaid
graph LR
    subgraph Large[Large-Scale Fading ~100s m]
        PL[Path Loss<br/>Deterministic + Log-normal]
        SH[Shadowing<br/>Log-normal σ=4-12 dB]
    end

    subgraph Small[Small-Scale Fading ~λ/2]
        MP[Multipath<br/>Rayleigh/Rician/Nakagami]
        DS[Doppler Spread<br/>Time selectivity]
        DS2[Delay Spread<br/>Frequency selectivity]
    end

    subgraph Impact[Channel Impact]
        FS[Flat Fading<br/>τ_max < T_symbol]
        SF[Frequency-Selective<br/>τ_max > T_symbol]
        SS[Slow Fading<br/>T_coherence > T_symbol]
        FS2[Fast Fading<br/>T_coherence < T_symbol]
    end

    Large --> Impact
    Small --> Impact
    style Large fill:#e3f2fd
    style Small fill:#e8f5e9
    style Impact fill:#fff3e0
```

#### Fading Distributions

| Distribution | K-factor | Scenario | PDF |
|--------------|----------|----------|-----|
| **Rayleigh** | K = 0 | NLoS, rich scattering | `f(r) = (r/σ²) exp(-r²/2σ²)` |
| **Rician** | K > 0 | LoS + scattered | `f(r) = (r/σ²) exp(-(r²+A²)/2σ²) I₀(Ar/σ²)` |
| **Nakagami-m** | m ≥ 0.5 | Generalized (fits measurements) | `f(r) = (2m^m/Γ(m)Ω^m) r^(2m-1) exp(-mr²/Ω)` |
| **Log-normal** | — | Shadowing (large-scale) | `f(x) = 1/(xσ√2π) exp(-(ln x - μ)²/2σ²)` |

---

### MIMO: Multiple Input Multiple Output

```mermaid
graph TD
    subgraph SISO[SISO: 1×1]
        S1[Tx] --> S2[Rx]
    end

    subgraph SIMO[SIMO: 1×Nᵣ]
        SM1[Tx] --> SM2[Rx₁]
        SM1 --> SM3[Rx₂]
        SM1 -.-> SM4[Rxₙ]
    end

    subgraph MISO[MISO: Nₜ×1]
        MI1[Tx₁] --> MI2[Rx]
        MI3[Tx₂] --> MI2
        MI4[Txₙ] -.-> MI2
    end

    subgraph MIMO[MIMO: Nₜ×Nᵣ]
        M1[Tx₁] --> M5[Rx₁]
        M2[Tx₂] --> M5
        M3[Tx₃] -.-> M5
        M1 --> M6[Rx₂]
        M2 --> M6
        M3 -.-> M6
        M4[Txₙ] -.-> M7[Rxₘ]
    end

    style SISO fill:#fce4ec
    style SIMO fill:#e3f2fd
    style MISO fill:#e8f5e9
    style MIMO fill:#fff3e0
```

#### MIMO Gains

| Gain Type | Mechanism | Capacity Increase | Diversity Order |
|-----------|-----------|-------------------|-----------------|
| **Array Gain** | Coherent combining | SNR improvement | Nₜ or Nᵣ |
| **Diversity Gain** | Multiple independent paths | Outage reduction | Nₜ × Nᵣ |
| **Spatial Multiplexing** | Parallel data streams | **min(Nₜ, Nᵣ) ×** rate | — |
| **Beamforming Gain** | Directional transmission | SNR + interference reduction | — |

#### Channel Matrix & SVD

```
H = U Σ Vᴴ          (Singular Value Decomposition)
  = Σ √λᵢ uᵢ vᵢᴴ   (λᵢ = eigenvalues of HᴴH)

Capacity = Σ log₂(1 + (Pᵢ λᵢ) / N₀)   (Water-filling power allocation)
```

---

### Beamforming

```mermaid
graph LR
    subgraph Analog[Analog Beamforming]
        A1[Phase Shifters<br/>RF Domain] --> A2[Single Stream<br/>High Power Efficiency]
    end

    subgraph Digital[Digital Beamforming]
        D1[Baseband Precoding<br/>Per-Antenna ADC/DAC] --> D2[Multi-Stream<br/>Full Flexibility]
    end

    subgraph Hybrid[Hybrid Beamforming]
        H1[Digital Precoder] --> H2[Analog Phase Shifters] --> H3[Reduced RF Chains<br/>mmWave Practical]
    end

    style Analog fill:#e3f2fd
    style Digital fill:#e8f5e9
    style Hybrid fill:#fff3e0
```

| Architecture | RF Chains | Streams | Complexity | Best For |
|--------------|-----------|---------|------------|----------|
| **Fully Digital** | Nₜ | min(Nₜ,Nᵣ) | High (ADC/DAC per antenna) | Sub-6 GHz, massive MIMO |
| **Analog Only** | 1 | 1 | Low (phase shifters only) | mmWave, single stream |
| **Hybrid** | N_RF < Nₜ | min(N_RF,Nᵣ) | Medium | **mmWave massive MIMO** |

---

### OFDM / OFDMA

```mermaid
graph TD
    subgraph OFDM[OFDM Symbol]
        direction LR
        CP[Cyclic Prefix<br/>Guard Interval] --> S1[Subcarrier 0]
        S1 --> S2[Subcarrier 1]
        S2 --> S3[Subcarrier 2]
        S3 --> SN[Subcarrier N-1]
    end

    subgraph OFDMA[OFDMA Resource Grid]
        direction TB
        RB1[Resource Block<br/>12 SC × 14 OFDM symbols]
        RB2[RB]
        RB3[RB]
        RB1 -->|User A| RB2
        RB2 -->|User B| RB3
    end

    style OFDM fill:#e3f2fd
    style OFDMA fill:#e8f5e9
```

| Parameter | LTE (4G) | 5G NR | Wi-Fi 6 (802.11ax) | Wi-Fi 7 (802.11be) |
|-----------|----------|-------|---------------------|---------------------|
| **Subcarrier Spacing** | 15 kHz | 15/30/60/120/240/480 kHz | 78.125 kHz | 78.125 / 156.25 / 312.5 kHz |
| **FFT Size** | 128-2048 | Up to 4096 | 256/512/1024/2048 | Up to 4096 |
| **Cyclic Prefix** | Normal/Extended | Normal/Extended | 0.8/1.6/3.2 µs | Same + 0.4 µs |
| **Resource Block** | 12 SC × 7/14 sym | 12 SC × 14 sym | RU: 26/52/106/242/484/996 SC | RU + MRU (multi-RU) |
| **Max Bandwidth** | 20 MHz | 400 MHz (single carrier) | 160 MHz | 320 MHz |

---

### Link Budget Calculation

```
Received Power (dBm) = Tx Power (dBm) + Tx Ant Gain (dBi)
                     - Tx Cable Loss (dB) - FSPL (dB)
                     - Misc Losses (dB) + Rx Ant Gain (dBi)
                     - Rx Cable Loss (dB)

SNR (dB) = Received Power (dBm) - Noise Floor (dBm)
         = Received Power - (-174 + 10 log₁₀(BW_Hz) + NF_dB)

Fade Margin = SNR - Required SNR for target BER/modulation
```

#### Example: 5 GHz Wi-Fi Link (100 m, 20 MHz, 64-QAM 3/4)

| Component | Value (dB) |
|-----------|------------|
| Tx Power | +20 dBm (100 mW) |
| Tx Ant Gain | +3 dBi |
| FSPL @ 100m, 5 GHz | -86 dB |
| Rx Ant Gain | +3 dBi |
| **Received Power** | **-60 dBm** |
| Noise Floor (20 MHz, NF=6 dB) | -95 dBm |
| **SNR** | **35 dB** |
| Required SNR (64-QAM 3/4) | ~25 dB |
| **Fade Margin** | **10 dB** |

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Physical Layer Basics** | [Module 03](../03-physical-layer/README.md) | Signals, modulation, bandwidth, Shannon |
| **Transmission Media** | [03.2](../03-physical-layer/02-transmission-media/README.md) | Wireless as unguided media |
| **Spread Spectrum** | [03.6](../03-physical-layer/06-spread-spectrum/README.md) | FHSS/DSSS foundations for Wi-Fi/Bluetooth |
| **Modulation** | [03.7](../03-physical-layer/07-modulation/README.md) | ASK/FSK/PSK/QAM → wireless constellations |
| **MAC: Random Access** | [04.5](../04-data-link-layer/05-mac-random-access/README.md) | CSMA/CA foundation for Wi-Fi |
| **MAC: Channelization** | [04.7](../04-data-link-layer/07-mac-channelization/README.md) | FDMA/TDMA/CDMA/OFDMA → cellular/Wi-Fi |
| **Wi-Fi Data Link** | [04.13](../04-data-link-layer/13-wifi-data-link/README.md) | 802.11 MAC preview |
| **Wireless Physical Layer** | [03.12](../03-physical-layer/12-wireless-physical-layer/README.md) | OFDM, MIMO, beamforming preview |
| **Cellular Architecture** | [10.4](04-cellular-architecture/README.md) | RAN propagation, link budget |
| **5G NR** | [10.5](05-5g-deep-dive/README.md) | mmWave, massive MIMO, beamforming |
| **Satellite Links** | [10.7](07-satellite-networks/README.md) | FSPL, atmospheric effects, Doppler |
| **Wireless Planning** | [10.11](11-wireless-planning-optimization/README.md) | Site surveys, propagation modeling |

---

## 🧪 Hands-On: Link Budget Calculator

```python
#!/usr/bin/env python3
"""Wireless Link Budget Calculator"""

import math

def fspl_db(freq_mhz: float, dist_km: float) -> float:
    """Free-space path loss in dB"""
    return 32.44 + 20 * math.log10(freq_mhz) + 20 * math.log10(dist_km)

def noise_floor_dbm(bw_hz: float, nf_db: float = 6) -> float:
    """Thermal noise floor in dBm"""
    return -174 + 10 * math.log10(bw_hz) + nf_db

def link_budget(tx_power_dbm: float, tx_gain_dbi: float, freq_mhz: float,
                dist_km: float, rx_gain_dbi: float, bw_hz: float,
                nf_db: float = 6, misc_loss_db: float = 3) -> dict:
    fspl = fspl_db(freq_mhz, dist_km)
    rx_power = tx_power_dbm + tx_gain_dbi - fspl + rx_gain_dbi - misc_loss_db
    noise = noise_floor_dbm(bw_hz, nf_db)
    snr = rx_power - noise
    return {
        "fspl_db": round(fspl, 1),
        "rx_power_dbm": round(rx_power, 1),
        "noise_floor_dbm": round(noise, 1),
        "snr_db": round(snr, 1),
        "fade_margin_db": round(snr, 1)  # Placeholder; subtract required SNR
    }

# Example: 5 GHz Wi-Fi, 100m, 20 MHz
result = link_budget(20, 3, 5000, 0.1, 3, 20e6)
for k, v in result.items():
    print(f"{k}: {v} dB")
```

---

## 📋 Summary Checklist

- [ ] Spectrum allocation: ITU regions, licensed vs unlicensed bands
- [ ] Propagation: FSPL, reflection, diffraction, scattering, multipath
- [ ] Large-scale fading: Path loss models (Hata, 3GPP 38.901), log-normal shadowing
- [ ] Small-scale fading: Rayleigh, Rician, Nakagami-m; flat vs frequency-selective; slow vs fast
- [ ] MIMO: Spatial diversity, multiplexing, beamforming; SVD, water-filling capacity
- [ ] Beamforming: Analog, digital, hybrid architectures; codebook vs SRS-based
- [ ] OFDM/OFDMA: Subcarriers, cyclic prefix, resource blocks, numerology
- [ ] Link budget: EIRP, FSPL, gains/losses, noise floor, SNR, fade margin

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| *Fundamentals of Wireless Communication* (Tse & Viswanath) | Textbook | Mathematical foundations, MIMO, capacity |
| *Wireless Communications* (Goldsmith) | Textbook | Fading, diversity, OFDM, MIMO |
| *Wireless Communications: Principles and Practice* (Rappaport) | Textbook | Propagation models, cellular systems |
| [3GPP TR 38.901](https://www.3gpp.org/ftp/Specs/archive/38_series/38.901/) | Standard | 5G channel models (CDL, TDL) |
| [ITU-R P.525](https://www.itu.int/rec/R-REC-P.525) | Recommendation | Free-space attenuation |
| [ITU-R P.1546](https://www.itu.int/rec/R-REC-P.1546) | Recommendation | Point-to-area propagation |
| [WINNER II Channel Models](https://www.ist-winner.org/WINNER2-Deliverables/) | Report | MIMO channel models |

---

> **"In wireless, the channel is not a pipe — it's a hostile environment that fights back. Your job is to make peace with physics."** — *Next: [Wi-Fi Evolution](../02-wifi-evolution/README.md)*