# 03.7 Modulation: ASK, FSK, PSK, QAM

> **"Modulation puts bits on a carrier. The constellation tells the story."**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [03.6 Spread Spectrum](../06-spread-spectrum/README.md) | [Module 03: Physical Layer](../README.md) | [03.8 Error Detection at Physical Layer](../08-error-detection-physical/README.md) |

---

## 🎯 Learning Objectives

- [ ] Distinguish analog vs digital modulation
- [ ] Explain ASK, FSK, PSK principles and constellations
- [ ] Understand QAM as combined amplitude + phase modulation
- [ ] Calculate bits/symbol, spectral efficiency, SNR requirements
- [ ] Read constellation diagrams and identify impairments
- [ ] Relate modulation to standards (Wi-Fi, cellular, cable, fiber)

---

## 📖 Modulation Taxonomy

```mermaid
graph TD
    A[Modulation] --> B[Analog Modulation]
    A --> C[Digital Modulation]
    
    B --> B1[AM - Amplitude Modulation]
    B --> B2[FM - Frequency Modulation]
    B --> B3[PM - Phase Modulation]
    
    C --> C1[ASK - Amplitude Shift Keying]
    C --> C2[FSK - Frequency Shift Keying]
    C --> C3[PSK - Phase Shift Keying]
    C --> C4[QAM - Quadrature Amplitude Modulation]
    C --> C5[APSK - Amplitude Phase Shift Keying]
    C --> C6[OFDM - Multi-carrier]
    
    style A fill:#e3f2fd
    style B fill:#fff3e0
    style C fill:#e8f5e9
```

---

## 📻 Analog Modulation (Brief)

| Type | Equation | Bandwidth | Use Case |
|------|----------|-----------|----------|
| **AM** | (A + m(t))·cos(ω_c t) | 2·B_m | AM radio, aviation |
| **FM** | A·cos(ω_c t + k_f∫m(t)dt) | ~2(Δf + B_m) | FM radio, TV audio |
| **PM** | A·cos(ω_c t + k_p·m(t)) | ~2(Δf + B_m) | Indirect FM, digital mod foundation |

---

## 🔢 Digital Modulation: Base Concepts

### I/Q Plane (Constellation)

Any passband signal can be represented as:
```
s(t) = I(t)·cos(ω_c t) - Q(t)·sin(ω_c t)
```

- **I** = In-phase component (cosine)
- **Q** = Quadrature component (sine)
- **Constellation** = plot of (I, Q) points

```mermaid
graph LR
    subgraph IQ[I/Q Modulator]
        B[Bits] --> MAP[Mapper]
        MAP --> I[I(t)]
        MAP --> Q[Q(t)]
        I --> MIX1[× cos]
        Q --> MIX2[× -sin]
        MIX1 --> SUM[Σ]
        MIX2 --> SUM
        SUM --> RF[RF Out]
    end
    
    subgraph Constellation[Constellation Diagram]
        C1[Q] 
        C2[I]
    end
    
    style IQ fill:#e3f2fd
```

---

## 🔘 ASK: Amplitude Shift Keying

**Vary amplitude** of carrier. Phase constant.

| Variant | Levels | Bits/Symbol | Constellation | Use Case |
|---------|--------|-------------|---------------|----------|
| **OOK** (On-Off Keying) | 2 | 1 | 2 points on real axis | Optical (IM/DD), RFID, simple radio |
| **2-ASK** | 2 | 1 | ±A | Same as OOK with bipolar |
| **4-ASK** | 4 | 2 | 4 points on real axis | Rare (PAM used instead) |

```mermaid
graph LR
    subgraph OOK[OOK Constellation]
        O1[● 1] --- O2[○ 0]
        direction LR
    end
    
    subgraph ASK4[4-ASK Constellation]
        A1[●] --- A2[●] --- A3[●] --- A4[●]
        direction LR
    end
    
    style OOK fill:#fff3e0
    style ASK4 fill:#fff3e0
```

**Pros**: Simple, low cost
**Cons**: Susceptible to amplitude noise/fading, poor spectral efficiency

---

## 🔄 FSK: Frequency Shift Keying

**Vary frequency** of carrier. Amplitude constant.

| Variant | Description | Constellation | Use Case |
|---------|-------------|---------------|----------|
| **2-FSK** | Two frequencies (f₁, f₂) | 2 circles | Pager, simple telemetry |
| **4-FSK** | Four frequencies | 4 circles | Bluetooth (GFSK variant) |
| **M-FSK** | M frequencies | M circles | LoRa (CSS), military |
| **CPM/GFSK** | Continuous phase | Smooth transitions | Bluetooth, GSM |

```mermaid
graph LR
    subgraph FSK2[2-FSK]
        F1[f₁ = 0] --- F2[f₂ = 1]
        direction LR
    end
    
    subgraph GFSK[Gaussian FSK]
        G1[Gaussian filter → smooth phase]
        G2[Constant envelope]
        G3[Narrower spectrum]
    end
    
    style FSK2 fill:#fce4ec
    style GFSK fill:#e8f5e9
```

### Key Parameters

- **Frequency deviation**: Δf = |f₁ - f₂|/2
- **Modulation index**: h = 2Δf / R_b
- **Coherent detection**: h = 0.5 (minimum shift keying - MSK)
- **Non-coherent**: h ≥ 1 for easy detection

---

## 🎯 PSK: Phase Shift Keying

**Vary phase** of carrier. Amplitude constant.

### BPSK (Binary PSK)

| Property | Value |
|----------|-------|
| Bits/symbol | 1 |
| Constellation | 2 points at 180° (π) |
| Phase values | 0, π |
| BER (AWGN) | Q(√(2E_b/N₀)) |

```mermaid
graph LR
    subgraph BPSK[BPSK Constellation]
        B1[● 0] --- B2[● 1]
        direction LR
    end
    style BPSK fill:#e8f5e9
```

### QPSK (Quadrature PSK) / 4-PSK

| Property | Value |
|----------|-------|
| Bits/symbol | 2 |
| Constellation | 4 points at 90° |
| Phase values | π/4, 3π/4, 5π/4, 7π/4 |
| Gray coded | Adjacent symbols differ by 1 bit |

```mermaid
graph LR
    subgraph QPSK[QPSK Constellation]
        Q1[● 00] --- Q2[● 01]
        Q3[● 11] --- Q4[● 10]
        direction LR
    end
    style QPSK fill:#e8f5e9
```

### Higher-Order PSK

| Modulation | Bits/Symbol | Phase Spacing | Use Case |
|------------|-------------|---------------|----------|
| 8-PSK | 3 | 45° | DVB-S2, some satellite |
| 16-PSK | 4 | 22.5° | Rare (QAM better) |

**Problem**: Constant amplitude but **phase noise sensitive**, **poor BER** at high order.

---

## 🎨 QAM: Quadrature Amplitude Modulation

**Combines ASK + PSK** — vary both amplitude and phase.

### Constellation Geometry

```
QAM = Square grid (typically) of I×Q points
16-QAM = 4×4 grid
64-QAM = 8×8 grid
256-QAM = 16×16 grid
```

```mermaid
graph LR
    subgraph QAM16[16-QAM]
        Q1[●] --- Q2[●] --- Q3[●] --- Q4[●]
        Q5[●] --- Q6[●] --- Q7[●] --- Q8[●]
        Q9[●] --- Q10[●] --- Q11[●] --- Q12[●]
        Q13[●] --- Q14[●] --- Q15[●] --- Q16[●]
        direction LR
    end
    
    subgraph QAM64[64-QAM]
        R1[8×8 Grid]
        R2[Inner points: more neighbors]
        R3[Outer points: more power]
    end
    
    style QAM16 fill:#f3e5f5
    style QAM64 fill:#f3e5f5
```

### Gray Coding Essential

- Adjacent symbols differ by **1 bit only**
- Minimizes bit errors when symbol error occurs

### SNR Requirements (BER = 10⁻⁶, AWGN)

| Modulation | Bits/Symbol | E_b/N₀ (dB) | E_s/N₀ (dB) | Spectral Eff. (bps/Hz) |
|------------|-------------|-------------|-------------|------------------------|
| BPSK | 1 | 10.5 | 10.5 | 1 |
| QPSK | 2 | 10.5 | 13.5 | 2 |
| 8-PSK | 3 | 14.0 | 18.8 | 3 |
| 16-QAM | 4 | 14.5 | 20.5 | 4 |
| 32-QAM | 5 | 16.5 | 23.5 | 5 |
| 64-QAM | 6 | 18.5 | 26.3 | 6 |
| 128-QAM | 7 | 20.5 | 29.0 | 7 |
| 256-QAM | 8 | 22.5 | 31.5 | 8 |
| 1024-QAM | 10 | 26.5 | 36.5 | 10 |
| 4096-QAM | 12 | 30.5 | 41.5 | 12 |

**Rule**: +1 bit/symbol ≈ +3 dB SNR (for QAM)

---

## 📐 Constellation Impairments

```mermaid
graph TD
    C[Ideal Constellation] --> I1[Phase Noise: Rotation]
    C --> I2[Amplitude Noise: Radial Spread]
    C --> I3[I/Q Imbalance: Elliptical]
    C --> I4[DC Offset: Shifted Origin]
    C --> I5[Nonlinearity: Warped Grid]
    C --> I6[ISI: Smeared Points]
    
    style C fill:#e8f5e9
    style I1 fill:#ffcdd2
    style I2 fill:#ffcdd2
    style I3 fill:#ffcdd2
    style I4 fill:#ffcdd2
    style I5 fill:#ffcdd2
    style I6 fill:#ffcdd2
```

| Impairment | Visual | Cause | Fix |
|------------|--------|-------|-----|
| **Phase Noise** | Rotation blur | LO instability | Better LO, pilot tones, tracking |
| **Amplitude Noise** | Radial spread | Thermal noise, amp noise | Higher power, FEC |
| **I/Q Imbalance** | Elliptical | Gain/phase mismatch | Calibration, DSP |
| **DC Offset** | Shifted | LO leakage | DC cancellation |
| **AM/AM, AM/PM** | Warped grid | PA nonlinearity | Predistortion, backoff |
| **ISI** | Smeared | Bandwidth limit, multipath | Equalization, OFDM |

---

## 📡 Modulation in Standards

| Standard | Modulation | Max Order | Notes |
|----------|------------|-----------|-------|
| **802.11b** | DSSS/CCK | — | Legacy |
| **802.11a/g** | OFDM | 64-QAM | 54 Mbps |
| **802.11n** | OFDM | 64-QAM | 600 Mbps (4×4) |
| **802.11ac** | OFDM | 256-QAM | 6.9 Gbps (8×8) |
| **802.11ax (Wi-Fi 6)** | OFDMA | 1024-QAM | 9.6 Gbps |
| **802.11be (Wi-Fi 7)** | OFDMA | 4096-QAM | 46 Gbps |
| **LTE** | OFDM | 256-QAM (DL) | 64-QAM (UL) |
| **5G NR** | OFDM | 256-QAM (DL/UL) | 1024-QAM optional |
| **DOCSIS 3.1** | OFDM | 4096-QAM | 1.2 GHz spectrum |
| **Coherent Optical** | QPSK/16/64/256-QAM | 256-QAM+ | Probabilistic shaping |

---

## 🎯 APSK: Amplitude Phase Shift Keying

**Optimized for nonlinear channels** (satellite, fiber).

| Feature | QAM | APSK |
|---------|-----|------|
| **Geometry** | Square grid | Concentric rings |
| **PAPR** | High | Lower |
| **Nonlinear tolerance** | Poor | Better |
| **Use Case** | Terrestrial, fiber | Satellite (DVB-S2X), fiber |

```mermaid
graph LR
    subgraph QAM_G[16-QAM Grid]
        G1[● ● ● ●]
        G2[● ● ● ●]
        G3[● ● ● ●]
        G4[● ● ● ●]
    end
    
    subgraph APSK_G[16-APSK Rings]
        R1[4 outer] --- R2[12 inner]
        direction LR
    end
    
    style QAM_G fill:#f3e5f5
    style APSK_G fill:#e8f5e9
```

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Encoding Schemes** | [03.3](../03-encoding-schemes/README.md) | Baseband encoding vs passband modulation |
| **Bandwidth & Data Rate** | [03.4](../04-bandwidth-data-rate/README.md) | Modulation order determines bits/symbol |
| **Multiplexing** | [03.5](../05-multiplexing/README.md) | OFDM subcarriers each modulated |
| **Wi-Fi** | [Module 10](../10-wireless-and-mobile-networks/README.md) | Wi-Fi modulation evolution BPSK→4096-QAM |
| **Cellular** | [Module 10](../10-wireless-and-mobile-networks/README.md) | LTE/5G modulation, adaptive modulation |
| **Fiber Optics** | [03.11](../11-fiber-optics-deep-dive/README.md) | Coherent QAM, probabilistic constellation shaping |

---

## 🧪 Hands-On: Constellation Plotter

```python
import numpy as np
import matplotlib.pyplot as plt

def qam_constellation(M):
    """Generate square QAM constellation points (Gray coded approx)"""
    m = int(np.sqrt(M))
    # Generate I/Q levels
    levels = np.arange(-(m-1), m, 2)  # e.g., 16-QAM: -3, -1, 1, 3
    I, Q = np.meshgrid(levels, levels)
    points = I.flatten() + 1j * Q.flatten()
    # Normalize to unit average power
    points = points / np.sqrt(np.mean(np.abs(points)**2))
    return points

def plot_constellations():
    mods = [('BPSK', 2), ('QPSK', 4), ('16-QAM', 16), ('64-QAM', 64), ('256-QAM', 256)]
    
    fig, axes = plt.subplots(1, 5, figsize=(20, 4))
    for ax, (name, M) in zip(axes, mods):
        pts = qam_constellation(M)
        ax.scatter(np.real(pts), np.imag(pts), s=30, alpha=0.7)
        ax.set_title(f'{name} ({int(np.log2(M))} bits/sym)')
        ax.set_aspect('equal')
        ax.grid(True, alpha=0.3)
        ax.axhline(0, color='k', alpha=0.2)
        ax.axvline(0, color='k', alpha=0.2)
        lim = 1.5 if M <= 16 else 2.5
        ax.set_xlim(-lim, lim)
        ax.set_ylim(-lim, lim)
    
    plt.suptitle('QAM Constellations (Normalized to Unit Power)')
    plt.tight_layout()
    plt.show()

def add_impairments(pts, phase_noise_deg=5, amp_noise=0.1, iq_imbalance=0.1):
    """Simulate impairments"""
    # Phase noise
    phase = np.random.randn(len(pts)) * np.deg2rad(phase_noise_deg)
    pts = pts * np.exp(1j * phase)
    
    # Amplitude noise
    pts = pts + (np.random.randn(len(pts)) + 1j*np.random.randn(len(pts))) * amp_noise
    
    # I/Q imbalance (gain + phase)
    I = np.real(pts)
    Q = np.imag(pts)
    I = I * (1 + iq_imbalance)
    Q = Q * (1 - iq_imbalance)  # Simplified
    pts = I + 1j * Q
    
    return pts

# Demo
pts_64 = qam_constellation(64)
pts_impaired = add_impairments(pts_64, phase_noise_deg=3, amp_noise=0.05)

fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].scatter(np.real(pts_64), np.imag(pts_64), s=20, alpha=0.7)
axes[0].set_title('Ideal 64-QAM')
axes[0].set_aspect('equal')
axes[0].grid(True, alpha=0.3)

axes[1].scatter(np.real(pts_impaired), np.imag(pts_impaired), s=20, alpha=0.7, c='red')
axes[1].set_title('With Impairments (3° phase noise, 5% amp noise)')
axes[1].set_aspect('equal')
axes[1].grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
```

---

## 📋 Summary Checklist

- [ ] ASK: amplitude only (OOK for optical, simple radio)
- [ ] FSK: frequency only (GFSK for Bluetooth, GSM)
- [ ] PSK: phase only (BPSK, QPSK, 8-PSK); constant envelope
- [ ] QAM: amplitude + phase (square grid); best spectral efficiency
- [ ] Gray coding: adjacent symbols differ by 1 bit
- [ ] Each +1 bit/symbol ≈ +3 dB SNR for QAM
- [ ] Constellation impairments: phase noise, amp noise, I/Q imbalance, nonlinearity
- [ ] Wi-Fi: BPSK → 4096-QAM over generations
- [ ] Coherent optical: QPSK → 256-QAM+ with probabilistic shaping

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| *Digital Communications* (Proakis) | Textbook | Modulation theory, BER analysis |
| *Wireless Communications* (Goldsmith) | Textbook | Fading, adaptive modulation |
| IEEE 802.11 / 3GPP 38.211 | Standards | Modulation specs |
| *Coherent Optical Communications* (Kikuchi) | Book | Optical QAM, DSP |

---

> **"The constellation is the fingerprint of a modulation scheme — read it, and you know the channel's health."** — *Next: [Error Detection at Physical Layer](../08-error-detection-physical/README.md)*