# 6G & Beyond

> **Module 17: Emerging & Specialized Networking** → **Topic 6 of 8**

---

## Navigation

| Previous | Module Index | Next |
|:--------:|:------------:|:----:|
| [05 Neuromorphic & BCI](../05-neuromorphic-brain-computer-interfaces/README.md) | [Module 17 Overview](../README.md) | [07 Network Coding & ICN](../07-network-coding-information-centric/README.md) |

**Breadcrumb:** [Home](../../README.md) > [Module 17](../README.md) > 6G & Beyond

---

## Related Topics

| Module | Topic | Connection |
|--------|-------|------------|
| [Module 10](../../10-wireless-and-mobile-networks/README.md) | 5G/NR | 6G evolution from 5G NR, same framework |
| [Module 16](../../16-deterministic-networking/README.md) | AI/ML for Networking | 6G = AI-native air interface, network AI |
| [Module 17](../05-neuromorphic-brain-computer-interfaces/README.md) | Neuromorphic | Neuromorphic receivers, event-driven processing |
| [Module 15](../../15-advanced-topics/README.md) | Future Internet | 6G as enabler for holographic, digital twin |

---

## Overview

6G (target ~2030) moves beyond **"faster 5G"** to a **fundamentally new architecture**: **AI-native**, **THz spectrum**, **integrated sensing & communication (ISAC)**, **holographic MIMO**, **non-terrestrial networks (NTN)** as native, and **extreme URLLC** for cyber-physical systems. It targets **1 Tbps peak**, **100 Gbps experienced**, **<0.1 ms latency**, **10⁻⁹ reliability**, and **10⁷ devices/km²**.

```mermaid
graph TB
    subgraph Vision[6G Vision - ITU-R IMT-2030]
        V1[Immersive Experience\nXR, Holographic, Digital Twin]
        V2[Massive Twin\nDigital Twin, Industrial Metaverse]
        V3[Ubiquitous Connectivity\nNTN, NTN, IoE]
        V4[AI-Native\nAir Interface, Network, Management]
        V5[Sustainability\nEnergy Efficiency, Green]
        V6[Security & Trust\nQuantum-Safe, Native]
    end

    subgraph Tech[Key Technologies]
        T1[THz: 100 GHz - 3 THz]
        T2[Holographic MIMO\nNear-Field, XL-MIMO]
        T3[ISAC: Sensing + Comm]
        T4[AI-Native Air Interface]
        T5[NTN Integrated\nLEO/GEO/HAPS]
        T6[Reconfigurable Intelligent Surfaces]
        T7[Extreme URLLC\nDeterministic, TSN]
    end

    Vision --> Tech
```

---

## 6G vs 5G: Key Differences

| Aspect | 5G (IMT-2020) | 6G (IMT-2030) | Evolution |
|--------|---------------|---------------|-----------|
| **Peak Data Rate** | 20 Gbps | 1 Tbps | 50× |
| **Experienced Rate** | 100 Mbps | 100 Gbps | 1000× |
| **Latency (URLLC)** | 1 ms | 0.1 ms | 10× |
| **Reliability** | 99.999% | 99.9999999% (10⁻⁹) | 1000× |
| **Connection Density** | 10⁶/km² | 10⁷/km² | 10× |
| **Mobility** | 500 km/h | 1000 km/h | 2× |
| **Spectrum** | <100 GHz | 100 GHz - 3 THz | New bands |
| **AI/ML** | Bolt-on (NWDAF) | **Native** (air interface, control) | Architectural |
| **Sensing** | Separate (radar) | **ISAC** (joint waveform) | Convergence |
| **Non-Terrestrial** | Add-on (NTN Rel-17) | **Native** (3D coverage) | Integration |

---

## THz Communications (100 GHz – 3 THz)

### Spectrum Allocation

| Band | Frequency | Bandwidth | Propagation | Use Case |
|------|-----------|-----------|-------------|----------|
| **W-band** | 75-110 GHz | ~35 GHz | Moderate oxygen loss | Backhaul, fixed |
| **D-band** | 110-170 GHz | ~60 GHz | Good window | High-rate access |
| **G-band** | 140-220 GHz | ~80 GHz | Oxygen peak @ 183 GHz | Short-range, high-capacity |
| **H/J-bands** | 220-330 GHz | ~110 GHz | Multiple windows | Chip-to-chip, kiosk |
| **>300 GHz** | 300-3000 GHz | THz | Strong molecular absorption | Ultra-short, secure |

```mermaid
graph LR
    subgraph THz_Window[THz Atmospheric Windows]
        W1[35 GHz Window\n94 GHz peak loss]
        W2[94 GHz Window\n140 GHz peak loss]
        W3[140 GHz Window\n183 GHz H₂O peak]
        W4[220 GHz Window\n325 GHz H₂O peak]
        W5[350+ GHz\nMany molecular lines]
    end
```

### Channel Characteristics

| Parameter | mmWave (28 GHz) | THz (140 GHz) | THz (300 GHz) |
|-----------|-----------------|---------------|---------------|
| **Path Loss (1m)** | 68 dB | 88 dB | 97 dB |
| **O₂ Absorption** | Negligible | ~0.1 dB/m | ~1-10 dB/m |
| **H₂O Absorption** | Variable | Peak @ 183 GHz | Strong lines |
| **Beamwidth (64 ant)** | ~3° | ~0.6° | ~0.3° |
| **Blockage Sensitivity** | High | **Extreme** | **Extreme** |
| **Hardware Maturity** | Commercial | Research/Prototype | Early Research |

---

## Holographic MIMO / XL-MIMO

### From Far-Field to Near-Field

```mermaid
graph TB
    subgraph FarField[Far-Field (Fraunhofer)]
        F1[Planar Wavefront]
        F2[Phase ∝ sin(θ)]
        F3[Beamforming = Phase Shift]
        F4[Rayleigh Distance: 2D²/λ]
    end

    subgraph NearField[Near-Field (Fresnel)]
        N1[Spherical Wavefront]
        N2[Phase ∝ √(r² + x²)]
        N3[Beamforming = Phase + Amplitude]
        N4[Focus at Specific Distance]
    end

    F4 -->|D > 2D²/λ| N4
```

**Rayleigh Distance**: $Z_R = \frac{2D^2}{\lambda}$

| Array Size | 28 GHz (λ=10.7mm) | 140 GHz (λ=2.1mm) |
|------------|-------------------|-------------------|
| **64 elements (8×8, D=0.1m)** | 1.9 m | 9.5 m |
| **256 elements (16×16, D=0.2m)** | 7.5 m | 38 m |
| **1024 elements (32×32, D=0.4m)** | 30 m | 152 m |

**Implications**: At THz, **most practical links are near-field** → enables **distance-aware beamfocusing**, **spatial multiplexing in depth**, **holographic beamforming**.

### Holographic MIMO Benefits

| Capability | Description |
|------------|-------------|
| **3D Beamfocusing** | Focus energy at (θ, φ, r) not just (θ, φ) |
| **Depth Multiplexing** | Separate users at same angle, different distances |
| **Near-Field Sensing** | Range + angle estimation from phase curvature |
| **Reduced Interference** | Nulls in 3D space, not just angular |

---

## Integrated Sensing and Communication (ISAC)

### Joint Waveform Design

```mermaid
graph LR
    subgraph ISAC[ISAC Waveform]
        I1[OFDM + Radar\nPreamble/Pilots]
        I2[Chirp-OFDM\nDual-Function]
        I3[Index Modulation\nSensing Bits]
        I4[Preamble-Aided\nSensing]
    end

    subgraph Metrics[Performance Metrics]
        M1[Comm: Rate, Latency, Reliability]
        M2[Sensing: Range/Doppler/Angle\nResolution, Accuracy]
        M3[Trade-off:\nPareto Frontier]
    end

    ISAC --> Metrics
```

### ISAC Use Cases

| Use Case | Sensing Target | Comm Role | Requirements |
|----------|----------------|-----------|--------------|
| **V2X** | Vehicles, pedestrians | Safety messages, infotainment | 10 cm range, 1 m/s velocity |
| **Industrial** | Robot pose, human presence | Control, telemetry | mm accuracy, <1 ms |
| **Smart Home** | Gesture, presence, vital signs | Home network | cm accuracy, privacy |
| **Digital Twin** | Object tracking, environment mapping | Twin synchronization | Real-time, 3D |

---

## AI-Native Air Interface

### AI in 6G Protocol Stack

```mermaid
graph TB
    subgraph L1[Physical Layer]
        P1[Channel Estimation:\nCNN, Transformer]
        P2[Beam Management:\nRL, Supervised]
        P3[Modulation/Demod:\nAutoencoder, GNN]
        P4[MIMO Precoding:\nUnsupervised, RL]
    end

    subgraph L2[MAC/RLC]
        M1[Scheduling:\nMulti-agent RL]
        M2[HARQ Optimization:\nPredictive]
        M3[Grant-Free Access:\nCollision Resolution]
    end

    subgraph L3[Network Layer]
        N1[Routing:\nGNN, Graph RL]
        N2[Resource Allocation:\nMARL, DRL]
        N3[Mobility Management:\nPrediction]
    end

    subgraph Mgmt[Management/Orchestration]
        O1[Network Slicing:\nIntent-Based, AI]
        O2[Energy Optimization:\nPredictive Sleep]
        O3[Anomaly Detection:\nSelf-Healing]
    end
```

### AI-Native Design Principles

| Principle | 5G Approach | 6G AI-Native Approach |
|-----------|-------------|----------------------|
| **Channel Estimation** | Pilot-based, LS/LMMSE | Pilot-reduced, learned priors |
| **Beam Management** | Exhaustive sweep | Predictive, context-aware |
| **Modulation** | Fixed constellations | Learned constellations (GEO) |
| **Scheduling** | Rule-based (PF, RR) | RL-based, multi-objective |
| **Standardization** | Fixed specs | **Minimum viable specs + AI models** |

---

## Non-Terrestrial Networks (NTN) Native Integration

### 6G NTN Architecture

```mermaid
graph TB
    subgraph Space[Space Segment]
        S1[LEO Constellation\n(100s-1000s sats)]
        S2[GEO Satellites\n(Few, high capacity)]
        S3[HAPS\n(20 km, quasi-stationary)]
    end

    subgraph Ground[Ground Segment]
        G1[Gateways / Feeder Links]
        G2[User Terminals\n(Direct-to-cell)]
        G3[Terrestrial gNBs]
    end

    subgraph Integration[Native Integration]
        I1[Unified RAN:\nSat + Terrestrial = One Network]
        I2[Seamless Handover:\nSat ↔ Terrestrial]
        I3[Joint Scheduling:\nCross-layer Optimization]
        I4[3D Coverage:\nAir, Sea, Remote, Space]
    end

    Space <--> Ground
    Ground --> Integration
    Space --> Integration
```

---

## Reconfigurable Intelligent Surfaces (RIS)

### RIS-Assisted Communication

```mermaid
graph LR
    TX[Tx] -->|Channel H₁| RIS[RIS\nN Elements\nPhase Shifts Θ]
    RIS -->|Channel H₂| RX[Rx]
    
    subgraph RIS_Model[RIS Model]
        M1[Passive: No Power Amp]
        M2[Phase Shifts: θₙ ∈ [0, 2π)]
        M3[Amplitude: Usually 1]
        M4[Channel: H = H₂ Θ H₁]
        M5[Optimization: max |H₂ Θ H₁|²]
    end
```

| RIS Type | Elements | Control | Power | Use Case |
|----------|----------|---------|-------|----------|
| **Passive** | 64-1024 | PIN diodes, varactors | μW | Coverage extension |
| **Active** | 16-64 | Amplifiers + phase | mW | Overcome double path loss |
| **Hybrid** | Mixed | Mixed | mW | Balance |
| **Simultaneous** | Transmit + Reflect | Full control | mW | Full-duplex, STAR |

---

## Extreme URLLC & Deterministic Networking

| Requirement | 5G URLLC | 6G Extreme URLLC |
|-------------|----------|------------------|
| **Latency** | 1 ms (user plane) | 0.1 ms (user plane) |
| **Reliability** | 10⁻⁵ | 10⁻⁹ |
| **Jitter** | <100 μs | <1 μs |
| **Availability** | 99.999% | 99.9999999% |
| **Techniques** | Mini-slots, grants, redundancy | **Grant-free, semi-persistent, TSN integration, in-band telemetry** |

---

## 6G Timeline & Standardization

| Phase | Timeline | Key Activities |
|-------|----------|----------------|
| **Vision/Requirements** | 2020-2023 | ITU-R IMT-2030, 3GPP TR 38.913 |
| **Pre-Standardization** | 2023-2025 | 3GPP Release 19/20 (6G-enabling) |
| **Standardization** | 2025-2028 | 3GPP Release 21 (first 6G spec) |
| **Pre-Commercial** | 2028-2030 | Trials, testbeds, device development |
| **Commercial Deployment** | 2030+ | Initial deployments in advanced markets |

**Key 3GPP Work Items**: NR-THz, NR-ISAC, NR-AI, NR-NTN-native, NR-XL-MIMO

---

## Mathematical Models

### THz Path Loss with Molecular Absorption

<details>
<summary><strong>Total Path Loss Model</strong></summary>

$$PL(d, f) = PL_{fs}(d, f) + PL_{abs}(d, f) + PL_{spread}(d)$$

**Free-space**: $PL_{fs} = 20\log_{10}\left(\frac{4\pi d f}{c}\right)$

**Molecular absorption** (simplified):
$$PL_{abs}(d, f) = k_{abs}(f) \cdot d$$
Where $k_{abs}(f)$ from HITRAN database (peaks at O₂ 60/118 GHz, H₂O 183/325 GHz)

**Molecular noise temperature**:
$$T_{mol}(f) = T_0 (1 - e^{-k_{abs}(f) d})$$

**SNR at receiver**:
$$\text{SNR} = \frac{P_t G_t G_r \lambda^2}{(4\pi d)^2 k_B B (T_{ant} + T_{mol})} e^{-k_{abs} d}$$
</details>

### Near-Field Channel Model

**Spherical wavefront** for element at position $\mathbf{r}_n$:
$$h_n = \frac{\lambda}{4\pi \|\mathbf{r} - \mathbf{r}_n\|} e^{-j\frac{2\pi}{\lambda}\|\mathbf{r} - \mathbf{r}_n\|}$$

**Beamfocusing vector** for focus point $\mathbf{r}_f$:
$$\mathbf{w} = \frac{1}{\sqrt{N}} \left[ e^{j\frac{2\pi}{\lambda}(\|\mathbf{r}_f - \mathbf{r}_1\| - \|\mathbf{r}_f\|)}, \dots \right]$$

---

## Practical Exercise

### Simulate THz Link Budget

```python
import numpy as np

# Molecular absorption coefficients (dB/km) - simplified peaks
# Real data from HITRAN/HAPI
absorption_peaks = {
    'O2_60': (60e9, 15),      # 60 GHz O2 band
    'O2_118': (118e9, 1.5),   # 118 GHz O2 line
    'H2O_183': (183e9, 30),   # 183 GHz H2O
    'H2O_325': (325e9, 40),   # 325 GHz H2O
    'H2O_380': (380e9, 20),   # 380 GHz H2O
}

def molecular_absorption(f_hz):
    """Interpolate absorption (dB/km) at frequency"""
    # Simplified: sum of Lorentzian lines
    total = 0.1  # Baseline continuum
    for name, (f0, peak) in absorption_peaks.items():
        # Lorentzian width ~1-5 GHz
        width = 3e9
        total += peak * (width**2) / ((f_hz - f0)**2 + width**2)
    return total  # dB/km

def thz_link_budget(f_ghz, d_m, pt_dbm=20, gt_dbi=30, gr_dbi=30, 
                    nf_db=5, bw_ghz=2, temp=290):
    """Calculate SNR for THz link"""
    f = f_ghz * 1e9
    d_km = d_m / 1000
    
    # Free-space path loss
    pl_fs = 20 * np.log10(4 * np.pi * d_m * f / 3e8)
    
    # Molecular absorption
    k_abs = molecular_absorption(f)  # dB/km
    pl_abs = k_abs * d_km
    
    # Total path loss
    pl_total = pl_fs + pl_abs
    
    # Received power
    pr_dbm = pt_dbm + gt_dbi + gr_dbi - pl_total
    
    # Noise
    # Molecular noise temperature
    t_mol = temp * (1 - 10**(-pl_abs/10))
    t_sys = temp + t_mol + 290 * (10**(nf_db/10) - 1)
    
    noise_dbm = 10 * np.log10(1.38e-23 * t_sys * bw_ghz * 1e9 * 1000)
    
    snr_db = pr_dbm - noise_dbm
    
    return {
        'frequency_GHz': f_ghz,
        'distance_m': d_m,
        'PL_fs_dB': pl_fs,
        'PL_abs_dB': pl_abs,
        'PL_total_dB': pl_total,
        'Pr_dBm': pr_dbm,
        'Noise_dBm': noise_dbm,
        'SNR_dB': snr_db,
        'Molecular_noise_K': t_mol
    }

# Scan D-band (110-170 GHz) at 10 m
print("D-band (110-170 GHz) @ 10 m:")
for f in np.arange(110, 175, 10):
    r = thz_link_budget(f, 10)
    print(f"  {f} GHz: PL={r['PL_total_dB']:.1f} dB, SNR={r['SNR_dB']:.1f} dB, T_mol={r['Molecular_noise_K']:.0f} K")
```

---

## Summary Checklist

- [ ] Compare 6G vs 5G KPIs (rate, latency, reliability, density)
- [ ] Explain THz atmospheric windows and molecular absorption
- [ ] Derive Rayleigh distance; contrast far-field vs near-field beamforming
- [ ] Describe holographic MIMO capabilities (3D focus, depth multiplexing)
- [ ] Explain ISAC waveform designs and use cases
- [ ] Contrast AI-native vs bolt-on AI in protocol stack
- [ ] Describe native NTN integration (LEO/GEO/HAPS unified)
- [ ] Analyze RIS types (passive/active/hybrid) and double path loss
- [ ] Calculate THz link budget with molecular absorption

---

*Next: [Network Coding & Information-Centric Networking](../07-network-coding-information-centric/README.md) — Coding for reliability and named-data networking.*