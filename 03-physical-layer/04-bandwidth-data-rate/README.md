# 03.4 Bandwidth & Data Rate

> **"Bandwidth is the canvas. Data rate is the painting."**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [03.3 Encoding Schemes](../03-encoding-schemes/README.md) | [Module 03: Physical Layer](../README.md) | [03.5 Multiplexing](../05-multiplexing/README.md) |

---

## 🎯 Learning Objectives

- [ ] Distinguish analog bandwidth vs digital data rate
- [ ] Apply Nyquist theorem (noiseless channel limit)
- [ ] Apply Shannon-Hartley theorem (noisy channel limit)
- [ ] Calculate SNR in dB and linear scale
- [ ] Understand spectral efficiency (bits/sec/Hz)
- [ ] Relate bandwidth, modulation, and coding to achievable rates

---

## 📖 Core Definitions

| Term | Symbol | Unit | Definition |
|------|--------|------|------------|
| **Analog Bandwidth** | B | Hz | Range of frequencies a channel passes (f_max - f_min) |
| **Symbol Rate (Baud)** | Rₛ | baud | Symbols transmitted per second |
| **Data Rate (Bit Rate)** | R_b | bps | Information bits per second |
| **Bits per Symbol** | m | bits/sym | log₂(M) where M = modulation levels |
| **Spectral Efficiency** | η | bps/Hz | R_b / B |
| **Signal-to-Noise Ratio** | SNR | linear / dB | P_signal / P_noise |

---

## 📐 Nyquist Theorem (Noiseless Channel)

**Maximum symbol rate for a given bandwidth without ISI:**

```
Rₛ_max = 2 × B    (symbols/second)
```

**Maximum data rate with M signal levels:**

```
R_b_max = 2 × B × log₂(M)    (bits/second)
```

### Key Insight

- **Baud** ≠ **bps** unless binary (M=2)
- Higher M = more bits/symbol = higher rate for same bandwidth
- But higher M = smaller decision regions = more errors

```mermaid
graph LR
    subgraph Nyquist[Nyquist Limit]
        B[Bandwidth B Hz] --> R[Max Symbol Rate 2B baud]
        R --> M{Modulation Levels M}
        M -->|M=2 NRZ| R1[1 bit/sym = 2B bps]
        M -->|M=4 PAM4| R2[2 bits/sym = 4B bps]
        M -->|M=16 16-QAM| R3[4 bits/sym = 8B bps]
    end
    
    style B fill:#e3f2fd
    style R fill:#fff3e0
```

### Example Calculations

| Bandwidth | Modulation | Levels (M) | Bits/Symbol | Max Data Rate |
|-----------|------------|------------|-------------|---------------|
| 4 MHz | NRZ | 2 | 1 | 8 Mbps |
| 4 MHz | PAM4 | 4 | 2 | 16 Mbps |
| 4 MHz | 16-QAM | 16 | 4 | 32 Mbps |
| 20 MHz (Wi-Fi) | 64-QAM | 64 | 6 | 240 Mbps |
| 20 MHz (Wi-Fi) | 256-QAM | 256 | 8 | 320 Mbps |

---

## 📐 Shannon-Hartley Theorem (Noisy Channel)

**Ultimate channel capacity:**

```
C = B × log₂(1 + SNR)    (bits/second)
```

Where:
- **B** = channel bandwidth (Hz)
- **SNR** = signal-to-noise ratio (linear, not dB)
- **C** = theoretical maximum error-free data rate

### SNR Conversion

```
SNR_linear = 10^(SNR_dB / 10)
SNR_dB = 10 × log₁₀(SNR_linear)
```

### Practical Examples

| Channel | Bandwidth | SNR (dB) | SNR (linear) | Shannon Capacity |
|---------|-----------|----------|--------------|------------------|
| Telephone line | 3.4 kHz | 30 dB | 1000 | 34 kbps |
| V.90 modem (downstream) | 3.4 kHz | ~40 dB* | 10000* | 56 kbps* |
| Wi-Fi 2.4 GHz (20 MHz) | 20 MHz | 25 dB | 316 | 168 Mbps |
| Wi-Fi 5 GHz (80 MHz) | 80 MHz | 30 dB | 1000 | 800 Mbps |
| Fiber (coherent, 50 GHz) | 50 GHz | 20 dB | 100 | 332 Gbps |
| 10GBASE-T (Cat6a) | 500 MHz | ~20 dB | 100 | 3.3 Gbps** |

*Uses digital trunk for downstream asymmetry
**Uses 4 lanes × PAM4 (2 bits/sym) with DSP, not pure Shannon

```mermaid
graph LR
    A[Shannon Capacity C = B·log₂(1+SNR)] --> B{Actual Rate R}
    B -->|R < C| C1[Reliable Communication Possible]
    B -->|R = C| C2[Limit - Requires Infinite Complexity]
    B -->|R > C| C3[Errors Unavoidable]
    
    C1 --> D[Channel Coding<br/>Approaches Limit]
    C2 --> E[Impractical]
    C3 --> F[Impossible]
    
    style C1 fill:#c8e6c9
    style C2 fill:#fff3e0
    style C3 fill:#ffcdd2
```

---

## 📊 Spectral Efficiency Comparison

| Technology | Bandwidth | Modulation | Coding | Data Rate | Spectral Eff. (bps/Hz) |
|------------|-----------|------------|--------|-----------|------------------------|
| **Nyquist (ideal, M=2)** | B | NRZ | — | 2B | 2.0 |
| **Nyquist (ideal, M=4)** | B | PAM4 | — | 4B | 4.0 |
| **Shannon (SNR=10 dB)** | B | — | — | 3.46B | 3.46 |
| **Shannon (SNR=20 dB)** | B | — | — | 6.66B | 6.66 |
| **1000BASE-T** | 100 MHz | PAM5 (4D) | TCM | 1 Gbps | 10.0 |
| **10GBASE-T** | 500 MHz | PAM16 (DSQ128) | LDPC | 10 Gbps | 20.0 |
| **Wi-Fi 6 (802.11ax)** | 20 MHz | 1024-QAM | LDPC | 1201 Mbps* | 60.0* |
| **Wi-Fi 7 (802.11be)** | 320 MHz | 4096-QAM | LDPC | 5.8 Gbps* | 18.1* |
| **400G Ethernet (coherent)** | 75 GHz | 16-QAM/64-QAM | SD-FEC | 400 Gbps | 5.3-6.7 |

*Per spatial stream, with OFDM overhead

---

## ⚖️ Nyquist vs Shannon: When to Use Which

| Scenario | Use | Why |
|----------|-----|-----|
| **Noiseless / very high SNR** | Nyquist | Noise not limiting; ISI is |
| **Real-world channels** | Shannon | Noise + distortion always present |
| **Designing symbol rate** | Nyquist | Rₛ ≤ 2B for zero ISI |
| **Designing modulation/coding** | Shannon | Sets ultimate limit on bits/Hz |
| **Fiber (coherent)** | Shannon | SNR-limited, not bandwidth-limited |
| **Copper (short reach)** | Nyquist | Bandwidth-limited, high SNR |

---

## 📈 SNR Requirements by Modulation

| Modulation | Bits/Symbol | Min SNR (dB) for BER 10⁻³ | Min SNR (dB) for BER 10⁻⁹ | Typical FEC Gain |
|------------|-------------|---------------------------|---------------------------|------------------|
| BPSK | 1 | 7 dB | 10.5 dB | 3-5 dB |
| QPSK | 2 | 10 dB | 13.5 dB | 3-5 dB |
| 16-QAM | 4 | 16 dB | 20 dB | 4-6 dB |
| 64-QAM | 6 | 22 dB | 27 dB | 5-7 dB |
| 256-QAM | 8 | 28 dB | 34 dB | 5-8 dB |
| 1024-QAM | 10 | 34 dB | 41 dB | 6-9 dB |
| 4096-QAM | 12 | 40 dB | 48 dB | 7-10 dB |
| PAM4 | 2 | ~14 dB* | ~19 dB* | 6-8 dB (RS-FEC) |

*With DSP equalization

**Rule of thumb**: Each additional bit/symbol ≈ +3 dB SNR required

---

## 🎯 Practical Design Workflow

```mermaid
graph TD
    A[Required Data Rate R_b] --> B[Available Bandwidth B]
    B --> C{Calculate Required<br/>Spectral Efficiency η = R_b/B}
    C --> D{η ≤ 2?}
    D -->|Yes| E[NRZ / PAM4 feasible<br/>Check SNR margin]
    D -->|No| F[Need higher-order QAM<br/>or more bandwidth]
    F --> G[Check Shannon: η ≤ log₂(1+SNR)?]
    G -->|Yes| H[Select modulation + FEC<br/>to achieve η with margin]
    G -->|No| I[Impossible - need more BW or better SNR]
    
    style E fill:#c8e6c9
    style H fill:#fff3e0
    style I fill:#ffcdd2
```

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Signals** | [03.1](../01-signals-analog-vs-digital/README.md) | Bandwidth defined in frequency domain |
| **Encoding Schemes** | [03.3](../03-encoding-schemes/README.md) | Encoding determines bits/symbol (M) |
| **Modulation** | [03.7](../07-modulation/README.md) | Passband modulation achieves bits/symbol |
| **Multiplexing** | [03.5](../05-multiplexing/README.md) | OFDM/WDM multiply capacity by subdividing B |
| **Ethernet Physical** | [03.10](../10-ethernet-physical-evolution/README.md) | Each speed targets specific spectral efficiency |
| **Wireless** | [Module 10](../10-wireless-and-mobile-networks/README.md) | SNR varies with distance, fading, interference |
| **Fiber Optics** | [03.11](../11-fiber-optics-deep-dive/README.md) | Coherent detection approaches Shannon limit |

---

## 🧪 Hands-On: Capacity Calculator

```python
import math

def shannon_capacity(bandwidth_hz, snr_db):
    """Shannon-Hartley capacity in bps"""
    snr_linear = 10 ** (snr_db / 10)
    return bandwidth_hz * math.log2(1 + snr_linear)

def nyquist_rate(bandwidth_hz, modulation_levels):
    """Nyquist max data rate in bps"""
    return 2 * bandwidth_hz * math.log2(modulation_levels)

def required_snr_for_rate(bandwidth_hz, target_rate_bps):
    """Minimum SNR (dB) needed for target rate"""
    eta = target_rate_bps / bandwidth_hz
    snr_linear = 2**eta - 1
    return 10 * math.log10(snr_linear)

# Examples
print("=== Shannon Capacity ===")
for name, bw, snr in [
    ("Phone line", 3400, 30),
    ("Wi-Fi 20MHz", 20e6, 25),
    ("Wi-Fi 80MHz", 80e6, 30),
    ("Fiber 50GHz", 50e9, 20),
]:
    c = shannon_capacity(bw, snr)
    print(f"{name}: {c/1e6:.1f} Mbps" if c < 1e9 else f"{name}: {c/1e9:.1f} Gbps")

print("\n=== Nyquist Rates ===")
for name, bw, M in [
    ("100BASE-TX (4B/5B)", 100e6, 4),   # MLT-3 ≈ 3 levels
    ("1000BASE-T (PAM5)", 100e6, 5),
    ("10GBASE-T (PAM16)", 500e6, 16),
    ("PAM4", 25e9, 4),
]:
    r = nyquist_rate(bw, M)
    print(f"{name}: {r/1e9:.2f} Gbps")

print("\n=== Required SNR ===")
for name, bw, rate in [
    ("1 Gbps over 100 MHz", 100e6, 1e9),
    ("10 Gbps over 500 MHz", 500e6, 10e9),
    ("400 Gbps over 75 GHz", 75e9, 400e9),
]:
    snr = required_snr_for_rate(bw, rate)
    print(f"{name}: {snr:.1f} dB")
```

---

## 📋 Summary Checklist

- [ ] Analog bandwidth (Hz) ≠ digital data rate (bps)
- [ ] Nyquist: R_b ≤ 2B·log₂(M) for noiseless channel (ISI limit)
- [ ] Shannon: C = B·log₂(1+SNR) for noisy channel (ultimate limit)
- [ ] SNR_dB = 10·log₁₀(SNR_linear)
- [ ] Spectral efficiency η = R_b/B (bps/Hz)
- [ ] Each bit/symbol costs ~3 dB SNR
- [ ] Real systems operate at 50-80% of Shannon limit
- [ ] FEC gains 3-10 dB depending on code

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| Shannon, "A Mathematical Theory of Communication" (1948) | Paper | Foundational |
| *Elements of Information Theory* (Cover & Thomas) | Textbook | Information theory |
| *Digital Communications* (Proakis) | Textbook | Modulation, capacity |
| IEEE 802.3 / 802.11 standards | Standards | Real-world spectral efficiency |

---

> **"Nyquist says how fast you *can* signal. Shannon says how fast you *can communicate*."** — *Next: [Multiplexing](../05-multiplexing/README.md)*