# 03.12 Wireless Physical Layer

> **"Wireless: the only medium where the channel fights back — fading, interference, mobility."**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [03.11 Fiber Optics Deep Dive](../11-fiber-optics-deep-dive/README.md) | [Module 03: Physical Layer](../README.md) | [Module 04: Data Link Layer](../04-data-link-layer/README.md) |

---

## 🎯 Learning Objectives

- [ ] Understand wireless propagation: path loss, shadowing, multipath fading
- [ ] Explain OFDM/OFDMA: subcarriers, cyclic prefix, resource allocation
- [ ] Describe MIMO: spatial multiplexing, diversity, beamforming
- [ ] Compare Wi-Fi (802.11) and Cellular (4G/5G) PHY evolution
- [ ] Calculate link budget with fade margin
- [ ] Identify key impairments: Doppler, phase noise, IQ imbalance

---

## 📖 Wireless Channel Characteristics

### Propagation Mechanisms

```mermaid
graph TD
    PROP[Wireless Propagation] --> LOS[Line-of-Sight]
    PROP --> NLOS[Non-Line-of-Sight]
    
    NLOS --> REF[Reflection]
    NLOS --> DIF[Diffraction]
    NLOS --> SCA[Scattering]
    
    REF --> MULTI[Multipath]
    DIF --> MULTI
    SCA --> MULTI
    
    MULTI --> FADE[Fading: Constructive + Destructive]
    FADE --> FLAT[Flat Fading: BW < Coherence BW]
    FADE --> FREQ[Frequency-Selective: BW > Coherence BW]
    
    style PROP fill:#e3f2fd
    style MULTI fill:#fff3e0
    style FADE fill:#fce4ec
```

### Path Loss Models

| Model | Formula (dB) | Use Case |
|-------|--------------|----------|
| **Free Space (FSPL)** | 20log₁₀(d) + 20log₁₀(f) + 32.44 | LoS, satellite |
| **Two-Ray Ground** | 40log₁₀(d) - 20log₁₀(h₁h₂) | Rural, flat |
| **Log-Distance** | PL(d₀) + 10n·log₁₀(d/d₀) + Xσ | General (n=2-4) |
| **Hata/Okumura** | Empirical urban/suburban | Cellular planning |
| **3GPP 38.901** | Complex multi-scenario | 5G NR |
| **Indoor (ITU-R P.1238)** | PL = 20log₁₀(f) + N·log₁₀(d) + Lf(n) - 28 | Wi-Fi indoor |

### Fading Statistics

| Fading Type | Distribution | Cause | Coherence |
|-------------|--------------|-------|-----------|
| **Large-scale (Shadowing)** | Log-normal | Obstacles, buildings | 10-100 m |
| **Small-scale (Multipath)** | Rayleigh (NLOS) / Rician (LOS) | Multipath | λ/2 (~5-15 cm) |
| **Doppler Spread** | Jakes spectrum | Mobility | f_d = v·f/c |

---

## 📐 OFDM/OFDMA: The Wireless Workhorse

### Why OFDM for Wireless?

- **Frequency-selective fading** → flat fading per subcarrier
- **Simple equalization** → 1-tap per subcarrier
- **Cyclic prefix** → eliminates ISI from multipath
- **Flexible allocation** → OFDMA for multi-user

```mermaid
graph LR
    subgraph OFDM_W[OFDM in Wireless]
        S1[High-rate serial] --> S2[IFFT: Parallel subcarriers]
        S2 --> S3[Add Cyclic Prefix]
        S3 --> S4[P/S + DAC + RF]
        S4 --> CHANNEL[Wireless Channel]
        CHANNEL --> S5[ADC + S/P]
        S5 --> S6[Remove CP]
        S6 --> S7[FFT: Per-subcarrier equalize]
        S7 --> S8[Demap + Decode]
    end
    
    style OFDM_W fill:#e8f5e9
```

### Key Parameters Comparison

| Standard | Bandwidth | Subcarriers (N) | Δf | T_u | CP Options | Modulation |
|----------|-----------|-----------------|-----|-----|------------|------------|
| **802.11a/g** | 20 MHz | 64 (48 data) | 312.5 kHz | 3.2 µs | 0.8 µs | BPSK-64-QAM |
| **802.11n** | 20/40 MHz | 64/128 | 312.5 kHz | 3.2 µs | 0.4/0.8/1.6/3.2 µs | up to 64-QAM |
| **802.11ac** | 20-160 MHz | 64-512 | 312.5 kHz | 3.2 µs | 0.4/0.8/1.6/3.2 µs | up to 256-QAM |
| **802.11ax (Wi-Fi 6)** | 20-160 MHz | 256-2048 | 78.125 kHz | 12.8 µs | 0.8/1.6/3.2 µs | up to 1024-QAM |
| **802.11be (Wi-Fi 7)** | 320 MHz | 4096 | 78.125 kHz | 12.8 µs | 0.8/1.6/3.2 µs | up to 4096-QAM |
| **LTE** | 1.4-20 MHz | 72-1200 | 15 kHz | 66.7 µs | 4.7/5.2 µs | QPSK-256-QAM |
| **5G NR** | 5-100 MHz | up to 3300 | 15/30/60/120 kHz | 66.7-33.3 µs | Variable | QPSK-256-QAM |

### OFDMA: Resource Allocation

```mermaid
graph LR
    subgrid[Time-Frequency Grid]
        T1[Symbol 0] --- T2[Symbol 1] --- T3[Symbol 2] --- T4[...]
        F1[SC 0] --- F2[SC 1] --- F3[SC 2] --- F4[...]
    end
    
    subgraph RU[Resource Units - Wi-Fi 6/7]
        RU1[26-tone: 26 SC]
        RU2[52-tone: 52 SC]
        RU3[106-tone: 106 SC]
        RU4[242-tone: 242 SC]
        RU5[484-tone: 484 SC]
        RU6[996-tone: 996 SC]
        RU7[2×996-tone: 1992 SC]
    end
    
    subgraph RB[Resource Blocks - LTE/5G]
        RB1[1 RB = 12 SC × 1 slot (0.5 ms)]
        RB2[5G: Flexible numerology]
    end
    
    style RU fill:#e8f5e9
    style RB fill:#fff3e0
```

---

## 📶 MIMO: Multiple-Input Multiple-Output

### MIMO Modes

| Mode | Description | Gain | CSI Required |
|------|-------------|------|--------------|
| **Spatial Multiplexing** | Independent streams on same freq | Capacity × min(Nt, Nr) | Full (precoding) |
| **Diversity (STBC)** | Same data, coded across antennas | Reliability (diversity order) | None (open-loop) |
| **Beamforming** | Weighted Tx to focus energy | SNR gain, interference reduction | Partial/Full |
| **MU-MIMO** | Serve multiple users simultaneously | Multi-user capacity | Full |

### MIMO Channel Model

```
y = H·x + n

y: Nr×1 received vector
H: Nr×Nt channel matrix
x: Nt×1 transmitted vector
n: Nr×1 noise vector
```

**Singular Value Decomposition (SVD):**
```
H = U·Σ·Vᴴ
```
- **Σ**: singular values = channel gains per stream
- **V**: precoding matrix (Tx)
- **U**: combining matrix (Rx)

### MIMO in Standards

| Standard | Max Streams | Configuration | MU-MIMO |
|----------|-------------|---------------|---------|
| **802.11n** | 4 | 4×4 | No |
| **802.11ac** | 8 | 8×8 | DL only |
| **802.11ax/be** | 8 | 8×8 | UL + DL (OFDMA) |
| **LTE** | 8 | 8×8 | DL (Rel-10+) |
| **5G NR** | 8 (FDD) / 12 (TDD) | 64×64+ | DL + UL (Massive MIMO) |

### Massive MIMO (5G)

- **Base station**: 64, 128, 256 antennas
- **Users**: 8-12 per time-frequency resource
- **Channel hardening**: Law of large numbers → deterministic gain
- **Favorable propagation**: Near-orthogonal user channels
- **Pilot contamination**: Main limitation (reuse pilots → interference)

---

## 📡 Wi-Fi PHY Evolution (802.11)

| Generation | Standard | Year | Band | Bandwidth | Modulation | MIMO | Key Features |
|------------|----------|------|------|-----------|------------|------|--------------|
| **Wi-Fi 4** | 802.11n | 2009 | 2.4/5 GHz | 20/40 MHz | 64-QAM | 4×4 SU | MIMO, 40 MHz |
| **Wi-Fi 5** | 802.11ac | 2013 | 5 GHz | 20-160 MHz | 256-QAM | 8×8 DL MU | 256-QAM, MU-MIMO DL |
| **Wi-Fi 6** | 802.11ax | 2019 | 2.4/5 GHz | 20-160 MHz | 1024-QAM | 8×8 UL/DL MU | OFDMA, 1024-QAM, BSS Coloring, TWT |
| **Wi-Fi 6E** | 802.11ax | 2020 | 6 GHz | 20-160 MHz | 1024-QAM | 8×8 UL/DL MU | 1.2 GHz new spectrum |
| **Wi-Fi 7** | 802.11be | 2024 | 2.4/5/6 GHz | 320 MHz | 4096-QAM | 16×16 UL/DL MU | 320 MHz, MLO, 4096-QAM, Preamble Puncturing |

---

## 📱 Cellular PHY Evolution (3GPP)

| Generation | Standard | Duplex | Bandwidth | Modulation | MIMO | Key Features |
|------------|----------|--------|-----------|------------|------|--------------|
| **4G LTE** | Rel-8/9/10 | FDD/TDD | 1.4-20 MHz | 256-QAM (DL) | 8×8 DL | OFDMA (DL), SC-FDMA (UL) |
| **LTE-A** | Rel-10/11 | FDD/TDD | 100 MHz (CA) | 256-QAM | 8×8 | Carrier Aggregation, CoMP |
| **5G NR** | Rel-15/16/17 | FDD/TDD | 100 MHz (FR1), 400 MHz (FR2) | 256-QAM (1024-QAM opt) | 64×64+ | Flexible numerology, URLLC, mMTC, Massive MIMO |

### 5G NR Numerology

| μ | Δf (kHz) | Slot (ms) | Symbols/Slot | Use Case |
|---|----------|-----------|--------------|----------|
| 0 | 15 | 1 | 14 | Sub-6 GHz, legacy compat |
| 1 | 30 | 0.5 | 14 | Sub-6 GHz, latency |
| 2 | 60 | 0.25 | 14 | Sub-6 GHz, high throughput |
| 3 | 120 | 0.125 | 14 | mmWave (FR2) |

---

## 📊 Link Budget with Fade Margin

```
Rx Power (dBm) = Tx Power + Tx Gain - Tx Loss
                - Path Loss - Shadowing Margin
                - Fast Fade Margin
                + Rx Gain - Rx Loss

Target: Link Margin > 0 for target outage probability
```

| Component | Typical Value |
|-----------|---------------|
| **Path Loss** | Model-dependent (FSPL, log-distance) |
| **Shadowing Margin** | 6-10 dB (indoor), 8-12 dB (outdoor) |
| **Fast Fade Margin** | 10-20 dB (Rayleigh), 6-10 dB (Rician K=5-10) |
| **Total Fade Margin** | 15-30 dB typical |

### Outage Probability

```
P_out = 1 - exp(-γ_th / γ_avg)  (Rayleigh, no shadowing)
```

With log-normal shadowing: requires numerical integration or approximation.

---

## 🔧 Key RF Impairments

```mermaid
graph TD
    IMP[RF Impairments] --> PN[Phase Noise]
    IMP --> IQ[I/Q Imbalance]
    IMP --> DC[DC Offset]
    IMP --> NL[PA Nonlinearity]
    IMP --> DO[Doppler Shift]
    IMP --> FO[Frequency Offset]
    
    PN --> PN1[Constellation rotation]
    PN1 --> PN2[EVM degradation]
    
    IQ --> IQ1[Image frequency]
    IQ1 --> IQ2[EVM floor]
    
    DC --> DC1[LO leakage]
    DC1 --> DC2[Subcarrier 0 interference]
    
    NL --> NL1[AM/AM, AM/PM]
    NL1 --> NL2[Spectral regrowth]
    NL2 --> NL3[EVM, ACLR]
    
    DO --> DO1[f_d = v·f/c]
    DO1 --> DO2[ICI in OFDM]
    
    FO --> FO1[Tx/Rx LO difference]
    FO1 --> FO2[Subcarrier misalignment]
    
    style IMP fill:#fff3e0
```

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Signals** | [03.1](../01-signals-analog-vs-digital/README.md) | Wireless signals, spectrum |
| **Transmission Media** | [03.2](../02-transmission-media/README.md) | Spectrum allocation, antennas |
| **Encoding** | [03.3](../03-encoding-schemes/README.md) | FEC, scrambling in wireless |
| **Multiplexing** | [03.5](../05-multiplexing/README.md) | OFDM, OFDMA, SDM/MIMO |
| **Modulation** | [03.7](../07-modulation/README.md) | QAM up to 4096, adaptive |
| **Spread Spectrum** | [03.6](../06-spread-spectrum/README.md) | FHSS (Bluetooth), DSSS (legacy Wi-Fi) |
| **Wireless & Mobile** | [Module 10](../10-wireless-and-mobile-networks/README.md) | Full MAC, security, cellular architecture |
| **Error Detection** | [03.8](../08-error-detection-physical/README.md) | CRC, HARQ, FEC in wireless |

---

## 🧪 Hands-On: Wi-Fi Link Budget

```python
import numpy as np

def wifi_link_budget(
    tx_power_dbm,       # Transmit power (dBm)
    tx_gain_dbi,        # Tx antenna gain (dBi)
    tx_cable_loss_db,   # Tx cable/connector loss (dB)
    distance_m,         # Distance (meters)
    freq_ghz,           # Frequency (GHz)
    rx_gain_dbi,        # Rx antenna gain (dBi)
    rx_cable_loss_db,   # Rx cable/connector loss (dB)
    rx_sensitivity_dbm, # Receiver sensitivity (dBm)
    environment='indoor', # 'indoor', 'outdoor', 'free_space'
    fade_margin_db=15   # Fade margin (dB)
):
    """
    Calculate Wi-Fi link budget
    """
    # Path loss model
    if environment == 'free_space':
        # FSPL
        fspl = 20*np.log10(distance_m/1000) + 20*np.log10(freq_ghz) + 32.44
    elif environment == 'indoor':
        # Log-distance model (typical office)
        n = 3.0  # Path loss exponent
        d0 = 1.0  # Reference distance (m)
        pl_d0 = 20*np.log10(d0/1000) + 20*np.log10(freq_ghz) + 32.44
        fspl = pl_d0 + 10*n*np.log10(distance_m/d0)
    elif environment == 'outdoor':
        # Two-ray ground reflection (simplified)
        h_tx = 1.5  # Tx height (m)
        h_rx = 1.5  # Rx height (m)
        if distance_m > 4*h_tx*h_rx*freq_ghz*1e9/3e8:
            fspl = 40*np.log10(distance_m) - 20*np.log10(h_tx*h_rx)
        else:
            fspl = 20*np.log10(distance_m/1000) + 20*np.log10(freq_ghz) + 32.44
    else:
        fspl = 0
    
    rx_power = (tx_power_dbm + tx_gain_dbi - tx_cable_loss_db
                - fspl + rx_gain_dbi - rx_cable_loss_db)
    
    link_margin = rx_power - rx_sensitivity_dbm - fade_margin_db
    
    return {
        'fspl_db': fspl,
        'rx_power_dbm': rx_power,
        'link_margin_db': link_margin,
        'viable': link_margin > 0
    }

# Example: 802.11ax (Wi-Fi 6) 20 MHz, 1024-QAM 3/4, 2×2 MIMO
# Sensitivity ≈ -68 dBm (for MCS 11, 1024-QAM 3/4)
result = wifi_link_budget(
    tx_power_dbm=20,        # 100 mW (typical AP)
    tx_gain_dbi=3,          # Omni dipole
    tx_cable_loss_db=1,
    distance_m=30,          # 30 m indoor
    freq_ghz=5.5,           # 5 GHz
    rx_gain_dbi=3,          # Client antenna
    rx_cable_loss_db=1,
    rx_sensitivity_dbm=-68, # MCS 11
    environment='indoor',
    fade_margin_db=15
)

print("=== 802.11ax Link Budget (30m indoor, 5 GHz) ===")
for k, v in result.items():
    if isinstance(v, float):
        print(f"  {k}: {v:.1f}")
    else:
        print(f"  {k}: {v}")

# Max range
for env in ['indoor', 'outdoor', 'free_space']:
    r = wifi_link_budget(20, 3, 1, 50, 5.5, 3, 1, -68, env, 15)
    print(f"  {env}: margin={r['link_margin_db']:.1f} dB at 50m")
```

---

## 📋 Summary Checklist

- [ ] Wireless channel: path loss + shadowing + multipath fading
- [ ] FSPL for LoS; log-distance (n=2-4) for general; indoor models for Wi-Fi
- [ ] OFDM: converts frequency-selective fading → flat per subcarrier
- [ ] Cyclic prefix > delay spread → no ISI
- [ ] OFDMA: dynamic subcarrier allocation to users (Wi-Fi 6/7, 4G/5G)
- [ ] MIMO: spatial multiplexing (capacity), diversity (reliability), beamforming (SNR)
- [ ] Massive MIMO: 64+ antennas, channel hardening, favorable propagation
- [ ] Wi-Fi evolution: n→ac→ax→be; 64→256→1024→4096-QAM; OFDMA, MU-MIMO, BSS Coloring
- [ ] 5G NR: flexible numerology (15-120 kHz), URLLC, mMTC, massive MIMO
- [ ] Link budget: must include fade margin (15-30 dB typical)
- [ ] RF impairments: phase noise, I/Q imbalance, PA nonlinearity, Doppler, freq offset

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| *Wireless Communications* (Goldsmith) | Textbook | Fading, MIMO, OFDM, capacity |
| *Fundamentals of Wireless Communication* (Tse & Viswanath) | Textbook | MIMO, diversity, information theory |
| *802.11ax/be* | Standards | Wi-Fi 6/7 PHY |
| 3GPP TS 38.211 / 38.214 | Standards | 5G NR PHY, procedures |
| *OFDM for Wireless Communications* (Neekzad) | Book | OFDM implementation |

---

> **"Wireless is not 'Ethernet without wires' — it's a fundamentally different, hostile, shared, time-varying channel."** — *Module 03 Complete. Next: [Module 04: Data Link Layer](../04-data-link-layer/README.md)*