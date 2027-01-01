[Home](../../README.md)
> [Module 03: Physical Layer](../README.md)
> Spread Spectrum: FHSS & DSSS

[← Previous Topic](../05-multiplexing/README.md)
[Module Index](../README.md)
[Next Topic →](../07-modulation/README.md)

---

# 03.6 Spread Spectrum: FHSS & DSSS
**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [03.5 Multiplexing](../05-multiplexing/README.md) | [Module 03: Physical Layer](../README.md) | [03.7 Modulation](../07-modulation/README.md) |

---

## 🎯 Learning Objectives

- [ ] Explain the core idea: spread bandwidth → processing gain
- [ ] Distinguish FHSS (frequency hopping) vs DSSS (direct sequence)
- [ ] Calculate processing gain and jamming margin
- [ ] Understand Bluetooth (FHSS) and Wi-Fi legacy (DSSS) implementations
- [ ] Relate to CDMA and modern OFDM (not spread spectrum but related)

---

## 📖 Core Concept: Spreading

**Spread Spectrum** deliberately expands signal bandwidth far beyond minimum required.

```mermaid
graph LR
    A[Original Signal] -->|Bandwidth B| B[Narrowband]
    A -->|Spread by Code| C[Wideband: Bandwidth W ≫ B]
    
    C --> D[Processing Gain PG = W/B]
    D --> E[Jamming Resistance]
    D --> F[Multipath Resistance]
    D --> G[Multiple Access (CDMA)]
    D --> H[Low Probability of Intercept]
    
    style A fill:#e3f2fd
    style C fill:#fff3e0
    style D fill:#e8f5e9
```

### Key Metrics

| Metric | Formula | Meaning |
|--------|---------|---------|
| **Processing Gain (PG)** | PG = W / R_b = Chip Rate / Data Rate | Bandwidth expansion factor |
| **PG (dB)** | 10·log₁₀(PG) | dB improvement in SNR |
| **Jamming Margin** | JM = PG - (SNR_required + System_Losses) | Max jammer power tolerated |

---

## 🎵 FHSS: Frequency Hopping Spread Spectrum

**Transmitter hops** among many frequency channels according to pseudorandom sequence.

```mermaid
graph LR
    subgraph FHSS[FHSS Operation]
        T1[Data] --> T2[Modulate]
        H1[Hopping Sequence] --> T3[Frequency Synthesizer]
        T2 --> MIX[Mixer]
        T3 --> MIX
        MIX --> T4[RF Output: Hopping]
    end
    
    subgraph Params[Key Parameters]
        P1[Hop Rate: hops/second]
        P2[Dwell Time: time per frequency]
        P3[Channel Count: N frequencies]
        P4[Bandwidth per hop: B_hop]
    end
    
    style FHSS fill:#e3f2fd
    style Params fill:#fff3e0
```

### Types

| Type | Hop Rate vs Symbol Rate | Description |
|------|------------------------|-------------|
| **Slow FHSS** | Multiple symbols per hop | Simpler, used in Bluetooth |
| **Fast FHSS** | Multiple hops per symbol | More robust, complex |

### Bluetooth (Classic) FHSS

| Parameter | Value |
|-----------|-------|
| Band | 2.402–2.480 GHz (79 channels) |
| Channel spacing | 1 MHz |
| Hop rate | 1600 hops/second |
| Dwell time | 625 µs |
| Modulation | GFSK (BT=0.5) |
| Data rates | 1 Mbps (Basic Rate), 2/3 Mbps (EDR) |
| Processing gain | ~10·log₁₀(79) ≈ 19 dB |

```mermaid
graph LR
    subgraph BT[Bluetooth FHSS]
        B1[79 Channels × 1 MHz]
        B2[Pseudorandom Hop Sequence]
        B3[Master Clock Drives Sequence]
        B4[Adaptive Frequency Hopping AFH]
    end
    
    B1 --> B5[Avoid busy channels]
    B3 --> B5
    B4 --> B5
    
    style BT fill:#e8f5e9
```

### Military FHSS (JTRS, HAVE QUICK)

- **Thousands of hops/second**
- **Cryptographic hop sequences**
- **Anti-jam, LPI (Low Probability of Intercept)**

---

## 📊 DSSS: Direct Sequence Spread Spectrum

**Multiply data by high-rate pseudorandom code (chips)** → spreads spectrum.

```mermaid
graph LR
    subgraph DSSS[DSSS Transmitter]
        D1[Data: 1 bit] --> SP[Spreader]
        PN[PN Code: N chips] --> SP
        SP --> MOD[Modulator BPSK/QPSK]
        MOD --> TX[Wideband RF]
    end
    
    subgraph Receiver[DSSS Receiver]
        RX[RF Input] --> DEMOD[Demodulator]
        DEMOD --> DESP[Despreader]
        PN2[Same PN Code] --> DESP
        DESP --> INT[Integrate & Dump]
        INT --> DEC[Decision]
    end
    
    style DSSS fill:#fce4ec
    style Receiver fill:#e8f5e9
```

### Spreading Process

```
Data bit (1 symbol) × PN Code (N chips) = N chips transmitted

Example: Data = 1, PN = [1, -1, 1, 1, -1]
         Spread = [1, -1, 1, 1, -1]  (same as PN)
         
         Data = 0 (mapped to -1), PN = [1, -1, 1, 1, -1]
         Spread = [-1, 1, -1, -1, 1] (inverted PN)
```

### Despreading (Correlation)

```
Received × Local PN Code → Integrate → Decision

If aligned:  N (high correlation)
If misaligned: ~0 (noise-like)
If different code: ~0 (orthogonal)
```

### Processing Gain

```
PG = Chip Rate / Data Rate = T_bit / T_chip

Example: 11 Mbps data, 11 Mchip/s → PG = 1 (no spreading!)
         1 Mbps data, 11 Mchip/s → PG = 11 (10.4 dB)
```

---

## 📡 Wi-Fi Legacy DSSS (802.11b)

| Parameter | Value |
|-----------|-------|
| Standard | IEEE 802.11b (1999) |
| Band | 2.4 GHz |
| Chip rate | 11 Mchip/s (Barker-11 code) |
| Data rates | 1, 2, 5.5, 11 Mbps |
| Modulation | DBPSK (1M), DQPSK (2M), CCK (5.5/11M) |
| Processing gain | ~10·log₁₀(11) ≈ 10.4 dB |

### Barker-11 Code

```
+1, -1, +1, +1, -1, +1, +1, +1, -1, -1, -1
```

- **Autocorrelation peak**: 11 (aligned)
- **Sidelobes**: ≤ 1 (misaligned) → good for synchronization

### CCK (Complementary Code Keying)

- **8-chip codes** for 5.5/11 Mbps
- **4 bits per symbol** (5.5M) or **8 bits per symbol** (11M)
- Better spectral efficiency than Barker

---

## 📶 CDMA: Code Division Multiple Access

**DSSS + multiple users** with different orthogonal codes.

```mermaid
graph LR
    subgraph CDMA[CDMA Uplink]
        U1[User 1: Code A] --> SUM
        U2[User 2: Code B] --> SUM
        U3[User 3: Code C] --> SUM
        SUM --> CH[Channel]
        CH --> BS[Base Station]
        BS --> DESP[Despread with Code A]
        DESP --> U1R[User 1 Data]
        BS --> DESP2[Despread with Code B]
        DESP2 --> U2R[User 2 Data]
    end
    
    style CDMA fill:#f3e5f5
```

### Code Types

| Code Family | Length | Orthogonality | Use Case |
|-------------|--------|---------------|----------|
| **Walsh-Hadamard** | 2ⁿ | Perfect (synchronous) | IS-95 forward, WCDMA OVSF |
| **Gold Codes** | 2ⁿ-1 | Near-orthogonal (async) | GPS, CDMA reverse |
| **Kasami Codes** | 2ⁿ-1 | Better cross-correlation | Some military |
| **OVSF (WCDMA)** | Variable (4-256) | Perfect (sync) | UMTS channelization |

### Near-Far Problem

```mermaid
graph LR
    NF[Near-Far Problem] --> NF1[Strong nearby user drowns weak distant user]
    NF1 --> NF2[Solution: Tight Power Control]
    NF2 --> NF3[All users arrive at BS at same power]
    NF3 --> NF4[~1 dB accuracy, 1500 Hz update (IS-95)]
    
    style NF fill:#ffcdd2
    style NF4 fill:#c8e6c9
```

---

## 📊 Spread Spectrum Comparison

| Feature | FHSS | DSSS | CDMA |
|---------|------|------|------|
| **Spreading Mechanism** | Frequency hopping | Chip code multiplication | DSSS + multi-user codes |
| **Bandwidth** | N channels × B_hop | Chip rate | Chip rate |
| **Processing Gain** | 10·log₁₀(N_channels) | Chip rate / Data rate | Same as DSSS |
| **Jamming Resistance** | Good (hop away) | Good (spread) | Good |
| **Multipath Resistance** | Moderate | Excellent (rake receiver) | Excellent |
| **Multiple Access** | Possible (different hop patterns) | Not inherently | Native (different codes) |
| **Synchronization** | Coarse (frequency) | Fine (chip-level) | Fine (chip-level) |
| **Near-Far Problem** | No | No (single user) | **Yes** (requires power control) |
| **Key Standards** | Bluetooth, Military | 802.11b, GPS | IS-95, UMTS, GPS |

---

---

## 🧪 Hands-On: DSSS Simulation

```python
import numpy as np
import matplotlib.pyplot as plt

# Parameters
data_rate = 1e6       # 1 Mbps
chip_rate = 11e6      # 11 Mchip/s (802.11b)
pg = chip_rate / data_rate  # 11

# Barker-11 code
barker11 = np.array([1, -1, 1, 1, -1, 1, 1, 1, -1, -1, -1])

# Generate random data
n_bits = 100
data = np.random.randint(0, 2, n_bits) * 2 - 1  # ±1

# Spreading
spread = np.repeat(data, 11) * np.tile(barker11, n_bits)

# Add noise (simulate channel)
snr_db = 0
noise_power = 1 / (10**(snr_db/10))
noise = np.random.randn(len(spread)) * np.sqrt(noise_power)
received = spread + noise

# Despreading (correlation with known code)
# Reshape to symbols
rx_symbols = received.reshape(n_bits, 11)
correlation = np.sum(rx_symbols * barker11, axis=1)
decisions = (correlation > 0).astype(int) * 2 - 1

# BER
ber = np.mean(decisions != data)
print(f"Processing Gain: {pg:.1f} ({10*np.log10(pg):.1f} dB)")
print(f"SNR: {snr_db} dB")
print(f"BER: {ber:.4f}")

# Plot
fig, axes = plt.subplots(3, 1, figsize=(12, 8))
axes[0].stem(range(22), spread[:22])
axes[0].set_title('Spread Signal (first 2 bits)')
axes[1].plot(received[:22])
axes[1].set_title('Received + Noise')
axes[2].stem(range(10), correlation[:10])
axes[2].axhline(0, color='k')
axes[2].set_title('Correlation Output (despread)')
plt.tight_layout()
plt.show()
```

---

## 📋 Summary Checklist

- [ ] Spread spectrum trades bandwidth for robustness (processing gain)
- [ ] FHSS: hops frequencies; Bluetooth uses slow FHSS (1600 hops/s, 79 channels)
- [ ] DSSS: multiplies by PN code; 802.11b uses Barker-11 + CCK
- [ ] Processing gain PG = Chip Rate / Data Rate (linear) = 10·log₁₀(PG) dB
- [ ] CDMA = DSSS + multiple users with orthogonal/near-orthogonal codes
- [ ] Near-far problem in CDMA requires tight power control
- [ ] Modern Wi-Fi (802.11a/g/n/ac/ax/be) uses OFDM, **not** spread spectrum
- [ ] GPS uses DSSS with Gold codes, PG ≈ 43 dB

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| *Spread Spectrum Communications* (Simon et al.) | Textbook | Classic reference |
| *CDMA: Principles of Spread Spectrum Communication* (Viterbi) | Book | CDMA theory |
| IEEE 802.11b | Standard | DSSS PHY |
| Bluetooth Core Spec v5.4 | Standard | FHSS, LE (no FHSS) |
| IS-95 / 3GPP TS 25.213 | Standards | CDMA/WCDMA spreading |

---
** — *Next: [Modulation](../07-modulation/README.md)*

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Wireless & Mobile (Module 10)](../10-wireless-and-mobile-networks/README.md) | Wifi | DSSS/FHSS in Wi-Fi |
| [Wireless & Mobile (Module 10)](../10-wireless-and-mobile-networks/README.md) | Bluetooth | Bluetooth FHSS |


<div align="center">
**[⬆ Back to Top](#spread-spectrum-fhss-dsss)** | **[📖 Module Index](../README.md)** | **[← Previous](../05-multiplexing/README.md)** | **[Next →](../07-modulation/README.md)**
</div>
