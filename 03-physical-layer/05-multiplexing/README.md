# 03.5 Multiplexing: Sharing the Medium

> **"Multiplexing turns one pipe into many — without digging more trenches."**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [03.4 Bandwidth & Data Rate](../04-bandwidth-data-rate/README.md) | [Module 03: Physical Layer](../README.md) | [03.6 Spread Spectrum](../06-spread-spectrum/README.md) |

---

## 🎯 Learning Objectives

- [ ] Distinguish FDM, TDM, WDM, CDM, OFDM, OFDMA, SDM
- [ ] Explain orthogonality and why it prevents interference
- [ ] Calculate guard bands, cyclic prefix overhead
- [ ] Relate multiplexing to specific technologies (Ethernet, Wi-Fi, 5G, DOCSIS, fiber)
- [ ] Understand statistical vs deterministic multiplexing

---

## 📖 Multiplexing Taxonomy

```mermaid
graph TD
    A[Multiplexing] --> B[Frequency Domain]
    A --> C[Time Domain]
    A --> D[Code Domain]
    A --> E[Space Domain]
    
    B --> F[FDM - Frequency Division]
    B --> G[WDM - Wavelength Division]
    B --> H[OFDM - Orthogonal FDM]
    B --> I[OFDMA - OFDM + Access]
    
    C --> J[TDM - Time Division]
    C --> K[Statistical TDM]
    
    D --> L[CDM - Code Division]
    D --> M[CDMA - Spread Spectrum]
    
    E --> N[SDM - Space Division / MIMO]
    
    style A fill:#e3f2fd
    style B fill:#e8f5e9
    style C fill:#fff3e0
    style D fill:#fce4ec
    style E fill:#f3e5f5
```

---

## 📻 FDM: Frequency Division Multiplexing

**Principle**: Divide bandwidth into non-overlapping frequency bands (channels). Guard bands prevent adjacent-channel interference.

```mermaid
graph LR
    subgraph FDM[FDM Spectrum]
        G1[Guard] --- C1[Ch 1] --- G2[Guard] --- C2[Ch 2] --- G3[Guard] --- C3[Ch 3] --- G4[Guard]
        direction LR
    end
    
    style FDM fill:#e3f2fd
```

| Parameter | Typical Value |
|-----------|---------------|
| Channel spacing | Fixed (e.g., 6 MHz for TV, 4 kHz for voice) |
| Guard band | 10-25% of channel BW |
| Modulation per channel | Independent (AM, FM, QAM, etc.) |

### Applications

| Technology | Bandwidth | Channels | Notes |
|------------|-----------|----------|-------|
| **Broadcast Radio** | 88-108 MHz | 200 kHz each | FM stereo |
| **Broadcast TV** | 54-806 MHz | 6 MHz each | ATSC/QAM |
| **DOCSIS (Cable)** | 5-1218 MHz | 6/8 MHz | Downstream: 256/1024/4096-QAM |
| **DSL (ADSL/VDSL)** | Up to 35 MHz | 4.3125 kHz tones | DMT = FDM + adaptive bit loading |
| **OTN (G.709)** | Fixed | 2.5G/10G/100G | Digital wrapper |

---

## ⏱️ TDM: Time Division Multiplexing

**Principle**: Divide time into fixed slots. Each channel gets recurring slot in a frame.

```mermaid
graph LR
    subgraph TDM[TDM Frame]
        F[Frame] --> S1[Slot 1] --> S2[Slot 2] --> S3[Slot 3] --> S4[Slot 4] --> S1
        direction LR
    end
    
    style TDM fill:#fff3e0
```

### Synchronous TDM (Fixed Assignment)

| Standard | Frame Structure | Slot Rate | Payload Rate | Use Case |
|----------|-----------------|-----------|--------------|----------|
| **T1 (DS1)** | 24 × 8-bit + 1 framing = 193 bits | 8 kHz | 1.544 Mbps | North America voice |
| **E1** | 32 × 8-bit = 256 bits | 8 kHz | 2.048 Mbps | Europe voice |
| **SONET STS-1** | 9 rows × 90 bytes | 8 kHz | 51.84 Mbps | Optical transport |
| **SDH STM-1** | 9 rows × 270 bytes | 8 kHz | 155.52 Mbps | Optical transport |
| **GSM** | 8 slots/frame | 4.615 ms | 270.8 kbps | 2G cellular |

### Statistical TDM (Dynamic Assignment)

- **No fixed slots** — packets/frames queued and transmitted as bandwidth allows
- **Header** identifies destination (address/label)
- **Examples**: Ethernet, IP, MPLS, ATM, Frame Relay

---

## 🌈 WDM: Wavelength Division Multiplexing (Fiber)

**FDM for light** — multiple wavelengths (lambdas) on single fiber.

```mermaid
graph LR
    subgraph WDM[WDM on Fiber]
        W1[λ1 1550.12 nm] --- W2[λ2 1550.32 nm] --- W3[λ3 1550.52 nm] --- W4[... λ80]
        direction LR
    end
    
    style WDM fill:#e8f5e9
```

| Type | Channel Spacing | Channels | Reach | Use Case |
|------|-----------------|----------|-------|----------|
| **CWDM** | 20 nm (ITU G.694.2) | 18 (1270-1610 nm) | ≤ 80 km | Metro, access |
| **DWDM** | 50/100/200 GHz (ITU G.694.1) | 40-80+ (C-band) | 80-1000+ km | Long haul, DCI |
| **Flex-grid** | Variable (12.5 GHz granules) | Flexible | Variable | Elastic optical networks |

### DWDM ITU Grid (C-Band)

```
Reference: 193.10 THz (1552.52 nm)
Channels: f = 193.10 THz + n × 50 GHz  (n = integer)
          f = 193.10 THz + n × 100 GHz (standard)
```

| Spacing | Channels (C-band) | Symbol Rate | Modulation | Total Capacity |
|---------|-------------------|-------------|------------|----------------|
| 50 GHz | ~80 | 32 GBaud | 16-QAM | 80 × 200G = 16 Tbps |
| 75 GHz | ~60 | 64 GBaud | 64-QAM | 60 × 400G = 24 Tbps |
| 100 GHz | ~40 | 90+ GBaud | 64-QAM/256-QAM | 40 × 600G = 24 Tbps |

---

## 📐 OFDM: Orthogonal Frequency Division Multiplexing

**Key innovation**: Subcarriers are **orthogonal** — peak of one aligns with nulls of others → no ICI, no guard bands needed.

```mermaid
graph LR
    subgraph OFDM[OFDM Subcarriers]
        SC1[SC 0] --- SC2[SC 1] --- SC3[SC 2] --- SC4[SC 3] --- SC5[...]
        direction LR
    end
    
    subgraph Orth[Orthogonality]
        O1[Subcarrier spacing = 1 / T_useful]
        O2[Nulls align at neighbors' peaks]
        O3[No Inter-Carrier Interference]
    end
    
    OFDM --> Orth
    
    style OFDM fill:#fce4ec
    style Orth fill:#e8f5e9
```

### OFDM Parameters

| Parameter | Symbol | Typical Values |
|-----------|--------|----------------|
| Subcarrier spacing | Δf | 15 kHz (LTE), 312.5 kHz (Wi-Fi), 60 kHz (5G NR) |
| Useful symbol time | T_u | 1/Δf (66.7 µs, 3.2 µs, 16.7 µs) |
| Cyclic prefix | T_cp | T_u/4, T_u/8, T_u/16, T_u/32 |
| Total symbol time | T_s | T_u + T_cp |
| FFT size | N | 64, 128, 256, 512, 1024, 2048, 4096 |

### Why Cyclic Prefix?

- **Converts linear convolution → circular convolution**
- **Eliminates ISI** from multipath delay spread < T_cp
- **Overhead**: T_cp / T_s (e.g., 25% for T_cp = T_u/4)

### OFDM in Standards

| Standard | Bandwidth | Subcarriers | Δf | T_u | T_cp Options | Modulation |
|----------|-----------|-------------|-----|-----|--------------|------------|
| **802.11a/g** | 20 MHz | 64 (48 data) | 312.5 kHz | 3.2 µs | 0.8 µs (1/4) | BPSK-64-QAM |
| **802.11n/ac** | 20/40/80/160 MHz | 64-512 | 312.5 kHz | 3.2 µs | 0.4/0.8/1.6/3.2 µs | up to 256-QAM |
| **802.11ax (Wi-Fi 6)** | 20-160 MHz | 256-2048 | 78.125 kHz | 12.8 µs | 0.8/1.6/3.2 µs | up to 1024-QAM |
| **802.11be (Wi-Fi 7)** | 320 MHz | 4096 | 78.125 kHz | 12.8 µs | 0.8/1.6/3.2 µs | up to 4096-QAM |
| **LTE** | 1.4-20 MHz | 72-1200 | 15 kHz | 66.7 µs | 4.7/5.2 µs | QPSK-256-QAM |
| **5G NR** | 5-100 MHz | up to 3300 | 15/30/60/120 kHz | 66.7-33.3 µs | Variable | QPSK-256-QAM |

---

## 📡 OFDMA: OFDM + Multiple Access

**OFDMA** = OFDM + **dynamic subcarrier allocation** to multiple users.

```mermaid
graph LR
    subgraph OFDM[OFDM: One User All Subcarriers]
        U1[User A: All SCs]
    end
    
    subgraph OFDMA[OFDMA: Multiple Users Share SCs]
        U2[User A: SCs 0-10] --- U3[User B: SCs 11-20] --- U4[User C: SCs 21-30]
        direction LR
    end
    
    style OFDM fill:#fff3e0
    style OFDMA fill:#e8f5e9
```

| Feature | OFDM | OFDMA |
|---------|------|-------|
| **Allocation** | All subcarriers to one user | Subcarriers divided among users |
| **Scheduling** | Time domain only | Time + frequency domain |
| **Efficiency** | Wasted if user has little data | Fine-grained resource allocation |
| **Standards** | 802.11a/g/n/ac, LTE downlink | 802.11ax/be, 4G/5G uplink & downlink |

### Resource Unit (RU) in Wi-Fi 6/7

| RU Size | Subcarriers | Use Case |
|---------|-------------|----------|
| 26-tone | 26 | Small packets, IoT |
| 52-tone | 52 | Medium |
| 106-tone | 106 | Large |
| 242-tone | 242 | High throughput |
| 484-tone | 484 | 80 MHz single user |
| 996-tone | 996 | 160 MHz single user |
| 2×996-tone | 1992 | 320 MHz single user (Wi-Fi 7) |

---

## 🔐 CDM: Code Division Multiplexing

**Principle**: All users transmit simultaneously on same frequency. Separated by **orthogonal codes**.

```mermaid
graph LR
    subgraph CDM[CDMA Spreading]
        D1[Data: 1] --> S1[Code: 1010] --> T1[Tx: 1010]
        D2[Data: 0] --> S2[Code: 1100] --> T2[Tx: 0011]
        T1 --> SUM[Sum at Receiver: 1010 + 0011 = 1001]
        SUM --> CORR[Correlate with Code 1]
        CORR --> OUT1[Recover User 1: 1]
        SUM --> CORR2[Correlate with Code 2]
        CORR2 --> OUT2[Recover User 2: 0]
    end
    
    style CDM fill:#f3e5f5
```

### Spreading Gain

```
Processing Gain = Chip Rate / Data Rate = Bandwidth Expansion
```

| Standard | Chip Rate | Data Rate | Processing Gain | Codes |
|----------|-----------|-----------|-----------------|-------|
| **IS-95 (cdmaOne)** | 1.2288 Mcps | 9.6 kbps | 128 | Walsh (64) + PN |
| **UMTS (WCDMA)** | 3.84 Mcps | 12.2-384 kbps | 10-320 | OVSF (variable) |
| **GPS** | 1.023 Mcps | 50 bps | 20,460 | Gold codes (32) |

### Key Properties

- **Near-far problem**: Strong signal drowns weak → requires **power control**
- **Soft capacity**: More users = more noise, graceful degradation
- **Rake receiver**: Combines multipath components

---

## 📶 SDM: Space Division Multiplexing (MIMO)

**Multiple spatial streams** using multiple antennas. Each stream = independent data.

```mermaid
graph LR
    subgraph MIMO[MIMO Spatial Streams]
        TX[TX Antennas] -->|H Channel Matrix| RX[RX Antennas]
        TX -.->|Stream 1| RX
        TX -.->|Stream 2| RX
        TX -.->|Stream 3| RX
        TX -.->|Stream 4| RX
    end
    
    subgraph Types[SDM Types]
        T1[SU-MIMO: One user, multiple streams]
        T2[MU-MIMO: Multiple users, parallel streams]
        T3[Massive MIMO: 64+ antennas, many users]
    end
    
    style MIMO fill:#f3e5f5
```

| Technology | Max Streams | Configuration | Notes |
|------------|-------------|---------------|-------|
| **802.11n (Wi-Fi 4)** | 4 | 4×4 | SU-MIMO |
| **802.11ac (Wi-Fi 5)** | 8 | 8×8 | MU-MIMO (DL only) |
| **802.11ax/be (Wi-Fi 6/7)** | 8 | 8×8 | MU-MIMO (UL+DL), OFDMA |
| **4G LTE** | 8 | 8×8 | MU-MIMO |
| **5G NR** | 8 (FD) / 12 (TD) | 64×64+ | Massive MIMO |
| **10GBASE-T** | 4 | 4 pairs | PAM16 + DSP |
| **400G Ethernet (DR4)** | 4 | 4 λ × 100G | Parallel fiber (SDM) |

---

## 📊 Multiplexing Comparison

| Dimension | FDM | TDM | WDM | OFDM | CDM | SDM |
|-----------|-----|-----|-----|------|-----|-----|
| **Domain** | Frequency | Time | Wavelength | Frequency (orthogonal) | Code | Space |
| **Guard** | Guard bands | Guard times | Guard bands | Cyclic prefix | None (orthogonal) | Spatial separation |
| **Flexibility** | Fixed | Fixed (sync) / Flexible (stat) | Fixed grid / Flex-grid | Very flexible | Flexible | Flexible |
| **Complexity** | Low | Low (sync) / Medium | Medium | High (FFT/DSP) | High (correlation) | Very High (MIMO DSP) |
| **Scalability** | Limited by BW | Limited by frame | High (80+ ch) | High (1000s SC) | Limited by codes | High (antennas) |
| **Key Standard** | Radio, TV, DSL | T1/E1, SONET, GSM | DWDM, CWDM | Wi-Fi, 4G/5G, DSL | CDMA, GPS | MIMO, 802.11n+ |

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Bandwidth & Data Rate** | [03.4](../04-bandwidth-data-rate/README.md) | Multiplexing multiplies effective capacity |
| **Modulation** | [03.7](../07-modulation/README.md) | Each subcarrier/channel uses modulation |
| **Ethernet Physical** | [03.10](../10-ethernet-physical-evolution/README.md) | 10GBASE-T uses PAM16 on 4 pairs (SDM) |
| **Wi-Fi** | [Module 10](../10-wireless-and-mobile-networks/README.md) | OFDM/OFDMA/MU-MIMO core to 802.11ax/be |
| **5G NR** | [Module 10](../10-wireless-and-mobile-networks/README.md) | Flexible numerology, massive MIMO |
| **Fiber/DCI** | [Module 14](../14-virtualization-and-cloud-networking/README.md) | DWDM, flex-grid, coherent SDM |

---

## 🧪 Hands-On: OFDM Visualization

```python
import numpy as np
import matplotlib.pyplot as plt

# OFDM parameters
N = 64              # FFT size
N_data = 48         # Data subcarriers (like 802.11a)
cp_len = 16         # Cyclic prefix length

# Generate random QPSK symbols for data subcarriers
data_symbols = np.random.choice([1+1j, 1-1j, -1+1j, -1-1j], N_data) / np.sqrt(2)

# Map to subcarriers (DC and guards zero)
X = np.zeros(N, dtype=complex)
data_indices = [i for i in range(-26, 27) if i != 0]  # Skip DC
for i, idx in enumerate(data_indices):
    X[idx % N] = data_symbols[i]

# IFFT to time domain
x = np.fft.ifft(X) * np.sqrt(N)

# Add cyclic prefix
x_cp = np.concatenate([x[-cp_len:], x])

# Plot
fig, axes = plt.subplots(2, 2, figsize=(12, 8))

# Frequency domain
axes[0,0].stem(np.arange(N), np.abs(X))
axes[0,0].set_title('OFDM Subcarriers (Frequency Domain)')
axes[0,0].set_xlabel('Subcarrier Index')

# Time domain (one symbol)
t = np.arange(len(x_cp))
axes[0,1].plot(t, np.real(x_cp), label='Real')
axes[0,1].plot(t, np.imag(x_cp), label='Imag')
axes[0,1].axvline(cp_len, color='r', linestyle='--', label='CP End')
axes[0,1].set_title('OFDM Symbol with Cyclic Prefix')
axes[0,1].legend()

# Subcarrier orthogonality demo
sc_spacing = 1.0  # Normalized
t_fine = np.linspace(0, 1, 1000)
sc1 = np.exp(2j * np.pi * 0 * t_fine)
sc2 = np.exp(2j * np.pi * 1 * t_fine)
product = sc1 * np.conj(sc2)
axes[1,0].plot(t_fine, np.real(product))
axes[1,0].set_title('Orthogonality: ∫ SC₀·SC₁* dt = 0')

# Spectral efficiency
etas = [1, 2, 4, 6, 8, 10]
cp_overheads = [0.25, 0.125, 0.0625]
for cp in cp_overheads:
    eff = [eta * (1-cp) for eta in etas]
    axes[1,1].plot(etas, eff, 'o-', label=f'CP={cp*100:.0f}%')
axes[1,1].set_xlabel('Modulation (bits/symbol)')
axes[1,1].set_ylabel('Spectral Efficiency (bps/Hz)')
axes[1,1].set_title('OFDM Spectral Efficiency vs CP Overhead')
axes[1,1].legend()
axes[1,1].grid(True)

plt.tight_layout()
plt.show()
```

---

## 📋 Summary Checklist

- [ ] FDM: frequency bands + guard bands (radio, TV, DSL)
- [ ] TDM: time slots in frames (T1/E1, SONET, GSM) or statistical (Ethernet, IP)
- [ ] WDM: multiple lambdas on fiber (CWDM 20nm, DWDM 50/100GHz, flex-grid)
- [ ] OFDM: orthogonal subcarriers, cyclic prefix kills ISI, high spectral efficiency
- [ ] OFDMA: OFDM + dynamic subcarrier allocation to users (Wi-Fi 6/7, 4G/5G)
- [ ] CDM: orthogonal codes, spreading gain, near-far problem (CDMA, GPS)
- [ ] SDM/MIMO: spatial streams via multiple antennas (Wi-Fi 4+, 4G/5G, 10GBASE-T)

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| *OFDM for Wireless Communications* (Neekzad) | Book | OFDM theory & practice |
| *MIMO Wireless Communications* (Goldsmith) | Book | SDM/MIMO theory |
| ITU-T G.694.1 / G.694.2 | Standards | DWDM/CWDM grids |
| IEEE 802.11ax/be | Standards | OFDMA, MU-MIMO in Wi-Fi 6/7 |
| 3GPP TS 38.211 | Standard | 5G NR numerology, OFDM |

---

> **"Multiplexing is the art of sharing without fighting. Orthogonality is the peace treaty."** — *Next: [Spread Spectrum](../06-spread-spectrum/README.md)*