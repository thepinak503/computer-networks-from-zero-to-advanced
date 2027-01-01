# 03.9 Synchronization & Clock Recovery

> **"The transmitter and receiver must dance to the same beat — without a shared conductor."**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [03.8 Error Detection at Physical Layer](../08-error-detection-physical/README.md) | [Module 03: Physical Layer](../README.md) | [03.10 Ethernet Physical Layer Evolution](../10-ethernet-physical-evolution/README.md) |

---

## 🎯 Learning Objectives

- [ ] Explain why clock recovery is needed (no shared clock)
- [ ] Compare transition-based vs PLL-based vs DSP-based recovery
- [ ] Understand Manchester, 8b/10b, 64b/66b sync mechanisms
- [ ] Describe CDR (Clock Data Recovery) architectures
- [ ] Relate jitter, wander, and BER to sync performance

---

## 📖 The Synchronization Problem

```mermaid
graph LR
    subgraph TX[Transmitter]
        TX_CLK[Local Clock] --> TX_ENC[Encoder]
        TX_ENC --> CHANNEL[Channel]
    end
    
    subgraph RX[Receiver]
        CHANNEL --> RX_FRONT[Front End]
        RX_FRONT --> CDR[Clock Data Recovery]
        CDR --> RX_CLK[Recovered Clock]
        CDR --> RX_DATA[Recovered Data]
        RX_CLK --> RX_DEC[Decoder]
    end
    
    TX_CLK -.->|Unknown offset, drift| RX_CLK
    
    style TX fill:#e3f2fd
    style RX fill:#e8f5e9
    style CDR fill:#fff3e0
```

### Why No Shared Clock?

| Reason | Impact |
|--------|--------|
| **Separate oscillators** | ±100 ppm typical (crystal) |
| **Temperature drift** | Frequency changes over time |
| **Aging** | Long-term frequency shift |
| **No physical connection** | Wireless, fiber — no wire for clock |
| **Cost** | Distributing clock = extra pins, complexity |

### Synchronization Types

| Type | Scope | Mechanism |
|------|-------|-----------|
| **Bit synchronization** | Symbol timing | CDR, transitions |
| **Block/Word synchronization** | Code word boundaries | Sync patterns (comma, sync bits) |
| **Frame synchronization** | Frame boundaries | Preamble, SFD, flag |
| **Network synchronization** | Node clocks | PTP (IEEE 1588), SyncE, NTP |

---

## 🎯 Clock Recovery Methods

### 1. Transition-Based (Manchester, NRZ-I)

**Every transition = clock edge opportunity**

```mermaid
graph LR
    subgraph MAN[Manchester: Transition Every Bit]
        D[Data: 1 0 1 1 0 0]
        S[Signal: ↑↓ ↓↑ ↑↓ ↑↓ ↓↑ ↓↑]
        CLK[Clock: ↑ at every edge]
    end
    
    subgraph NRZI[NRZ-I: Transition on 1]
        D2[Data: 1 0 1 1 0 0]
        S2[Signal: ↑ _ ↓↓ _ _]
        CLK2[Clock: edges at 1s only]
        PROB[Problem: long 0s = no edges]
    end
    
    style MAN fill:#e8f5e9
    style NRZI fill:#fff3e0
```

### 2. PLL-Based CDR (Classic)

**Phase-Locked Loop** locks to incoming transitions.

```mermaid
graph LR
    subgraph PLL[PLL-Based CDR]
        IN[Input Signal] --> PD[Phase Detector]
        PD --> LF[Loop Filter]
        LF --> VCO[VCO / NCO]
        VCO --> OUT[Recovered Clock]
        OUT --> FB[Feedback to PD]
        OUT --> SLICER[Data Slicer]
        IN --> SLICER
    end
    
    style PLL fill:#fff3e0
```

**Loop Filter Parameters:**
- **Bandwidth**: Jitter tracking vs noise rejection trade-off
- **Damping**: Stability (typically ζ = 0.707)
- **Type**: 2nd order (most common), 3rd order (better wander rejection)

### 3. Oversampling + Digital CDR (Modern)

**Sample at multiple × symbol rate, interpolate.**

```mermaid
graph LR
    subgraph DIG[Digital CDR]
        ADC[ADC: 2-4× oversample] --> EQ[Equalizer]
        EQ --> INTERP[Interpolator / Mueller-Muller]
        INTERP --> TED[Timing Error Detector]
        TED --> LOOP[Digital Loop Filter]
        LOOP --> NCO[NCO]
        NCO --> INTERP
        INTERP --> SLICE[Symbol Decision]
    end
    
    style DIG fill:#e8f5e9
```

---

## 🔧 CDR Architectures

### Analog CDR (Legacy, < 10 Gbps)

| Component | Implementation |
|-----------|----------------|
| Phase Detector | Hogge (Alexander), Bang-Bang, Linear |
| Loop Filter | Passive RC / Active op-amp |
| VCO | LC tank, Ring oscillator |
| Pros | Low latency, simple |
| Cons | PVT sensitivity, limited bandwidth |

### Digital CDR (Modern, > 10 Gbps)

| Component | Implementation |
|-----------|----------------|
| Timing Error Detector | Mueller-Muller, Gardner, Zero-Crossing |
| Loop Filter | Digital IIR (biquad) |
| NCO | Phase accumulator + LUT |
| Interpolation | Farrow, Polyphase, Lagrange |
| Pros | PVT invariant, programmable, integrable |
| Cons | Latency (few cycles), quantization |

### Mueller-Muller TED (Decision-Directed)

```
e[n] = y[n]·x[n-1] - y[n-1]·x[n]

Where:
- x[n] = sampled signal (before decision)
- y[n] = decided symbol (±1 for NRZ, ±1/±3 for PAM4)
- e[n] = timing error (early/late)
```

---

## 📊 Synchronization in Standards

### Ethernet

| Speed | Sync Mechanism | Details |
|-------|----------------|---------|
| **10BASE-T** | Manchester | Transition every bit → self-clocking |
| **100BASE-TX** | 4B/5B + MLT-3 | 4B/5B ensures transitions; MLT-3 not self-clocking |
| **1000BASE-T** | 8b/10b (4D) | 8b/10b guarantees transitions; 4D PAM5 |
| **10GBASE-R** | 64b/66b + Scrambler | Sync bits `10`/`01` every 66b; scrambler ensures density |
| **25G-400G** | 64b/66b + Scrambler | Same + FEC provides additional sync |

### PCIe

| Gen | Sync Mechanism |
|-----|----------------|
| 1.0/2.0 | 8b/10b (comma K-symbols: K28.5 = 0011111010) |
| 3.0/4.0 | 128b/130b (sync bits `10`/`01`) |
| 5.0/6.0 | 128b/130b + FEC (CRC) |

### Fibre Channel

| Speed | Sync Mechanism |
|-------|----------------|
| 1-8 GFC | 8b/10b (comma) |
| 16-32 GFC | 64b/66b |
| 64+ GFC | 256b/257b |

### Optical (Coherent)

| Mechanism | Description |
|-----------|-------------|
| **Pilot tones** | Known symbols inserted periodically |
| **Frame sync** | OTN/OTU frame alignment (FAS) |
| **Carrier recovery** | DSP: Viterbi-Viterbi, blind phase search |

---

## 📐 Jitter, Wander, and Sync Performance

### Jitter Types

| Type | Frequency Range | Cause | Effect on CDR |
|------|-----------------|-------|---------------|
| **Random Jitter (RJ)** | Broadband | Thermal noise | Gaussian, unbounded |
| **Deterministic Jitter (DJ)** | Specific freq | ISI, crosstalk, duty cycle | Bounded, pattern-dependent |
| **Periodic Jitter (PJ)** | Single tone | Power supply, clock feedthrough | Sinusoidal |
| **Total Jitter (TJ)** | — | RJ + DJ | TJ = DJ + n·RJ (n=14 for BER 10⁻¹²) |

### Wander

- **Low-frequency** (< 10 Hz) phase variation
- **Sources**: Temperature, aging, power supply drift
- **Impact**: Buffer over/underflow in elastic buffers
- **Metrics**: MTIE (Max Time Interval Error), TDEV (Time Deviation)

### Eye Diagram & Sync Margin

```mermaid
graph LR
    subgraph EYE[Eye Diagram]
        E1[Eye Opening = Voltage Margin]
        E2[Eye Width = Timing Margin]
        E3[Jitter = Eye Closure at Crossing]
        E4[Optimal Sampling = Eye Center]
    end
    
    subgraph MARGIN[Sync Margin]
        M1[Setup Time: data stable before clock]
        M2[Hold Time: data stable after clock]
        M3[Sampling Point: center of eye]
    end
    
    style EYE fill:#fce4ec
    style MARGIN fill:#e8f5e9
```

---

## 🎯 Scrambling: Ensuring Transition Density

**Problem**: Long runs of 0s/1s → no transitions → CDR loses lock

**Solution**: Scramble data with pseudorandom sequence

```mermaid
graph LR
    subgraph SCR[Scrambler (Self-Synchronizing)]
        D[Data] --> XOR[XOR]
        LFSR[LFSR: x^58 + x^39 + 1] --> XOR
        XOR --> SCR_OUT[Scrambled Data]
        
        SCR_OUT --> DESCR[Descrambler]
        DESCR --> LFSR2[Same LFSR]
        LFSR2 --> XOR2[XOR]
        XOR2 --> DATA_OUT[Original Data]
    end
    
    style SCR fill:#e8f5e9
```

| Standard | Scrambler Polynomial | Sync Bits |
|----------|---------------------|-----------|
| **64b/66b (10GbE+)** | x⁵⁸ + x³⁹ + 1 | `10`/`01` per 66b |
| **128b/130b (PCIe 3.0+)** | x²³ + x²¹ + x¹⁶ + x⁸ + x⁵ + x² + 1 | `10`/`01` per 130b |
| **256b/257b (FC 64G)** | x⁵⁸ + x³⁹ + 1 | `1`/`0` per 257b |
| **OTN (G.709)** | x⁵⁸ + x³⁹ + 1 | Frame alignment |

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Encoding Schemes** | [03.3](../03-encoding-schemes/README.md) | Manchester, 8b/10b, 64b/66b provide sync |
| **Error Detection** | [03.8](../08-error-detection-physical/README.md) | Sync loss = burst errors |
| **Modulation** | [03.7](../07-modulation/README.md) | Constellation rotation = phase error |
| **Ethernet Physical** | [03.10](../10-ethernet-physical-evolution/README.md) | Each speed has CDR spec |
| **SerDes** | [Module 11](../11-network-devices-and-infrastructure/README.md) | CDR is core SerDes block |
| **Coherent Optical** | [03.11](../11-fiber-optics-deep-dive/README.md) | DSP-based carrier + timing recovery |

---

## 🧪 Hands-On: Mueller-Muller TED Simulation

```python
import numpy as np
import matplotlib.pyplot as plt

def mueller_muller_ted(samples, decisions):
    """
    Mueller-Muller Timing Error Detector
    e[n] = y[n]*x[n-1] - y[n-1]*x[n]
    """
    errors = []
    for n in range(1, len(samples)):
        e = decisions[n] * samples[n-1] - decisions[n-1] * samples[n]
        errors.append(e)
    return np.array(errors)

# Simulate NRZ signal with timing offset
symbol_rate = 10e9  # 10 Gbaud
oversample = 4
fs = symbol_rate * oversample

# Generate random PAM4 symbols
n_symbols = 1000
symbols = np.random.choice([-3, -1, 1, 3], n_symbols)  # PAM4

# Pulse shaping (raised cosine)
from scipy.signal import upfirdn
beta = 0.2  # rolloff
span = 10
t = np.arange(-span/2, span/2 + 1/oversample, 1/oversample)
rc_filter = np.sinc(t) * np.cos(np.pi * beta * t) / (1 - (2*beta*t)**2)
rc_filter = rc_filter / np.sum(rc_filter)

# Upsample and filter
tx_signal = upfirdn(rc_filter, symbols, oversample)

# Add timing offset (0.25 UI early)
offset = int(0.25 * oversample)
rx_samples = np.roll(tx_signal, -offset)

# Sample at nominal rate (1 sample/symbol)
rx_symbols = rx_samples[offset::oversample]

# Decisions (slicer)
decisions = np.round(rx_symbols / 2) * 2  # Quantize to -3,-1,1,3
decisions = np.clip(decisions, -3, 3)

# TED
errors = mueller_muller_ted(rx_symbols, decisions)

# Plot
fig, axes = plt.subplots(3, 1, figsize=(12, 8))
axes[0].plot(rx_symbols[:100], 'b.-', label='Received')
axes[0].plot(decisions[:100], 'ro', label='Decisions')
axes[0].set_title('Received Symbols vs Decisions')
axes[0].legend()
axes[0].grid(True)

axes[1].plot(errors[:100], 'g.-')
axes[1].axhline(0, color='k')
axes[1].set_title('Mueller-Muller Timing Error')
axes[1].set_ylabel('Error')
axes[1].grid(True)

# Eye diagram
eye_len = oversample * 2
eye_data = []
for i in range(0, len(tx_signal) - eye_len, oversample):
    eye_data.append(tx_signal[i:i+eye_len])
eye_data = np.array(eye_data)

for trace in eye_data[:200]:
    axes[2].plot(trace, 'b-', alpha=0.1)
axes[2].set_title('Eye Diagram (2 UI)')
axes[2].grid(True)

plt.tight_layout()
plt.show()

print(f"Mean timing error: {np.mean(errors):.4f}")
print(f"Expected: negative (sampling early)")
```

---

## 📋 Summary Checklist

- [ ] Clock recovery extracts timing from data transitions
- [ ] Manchester: self-clocking (transition every bit)
- [ ] 8b/10b: guaranteed transitions + running disparity
- [ ] 64b/66b: sync bits (`10`/`01`) + scrambler for density
- [ ] CDR architectures: analog PLL → digital (oversampling + TED + NCO)
- [ ] Mueller-Muller TED: decision-directed, widely used
- [ ] Scrambler (x⁵⁸+x³⁹+1) ensures transition density in 64b/66b
- [ ] Jitter: RJ (random) + DJ (deterministic); TJ at BER 10⁻¹²
- [ ] Wander: low-freq phase drift; causes buffer issues

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| *Phase-Locked Loops* (Best) | Book | PLL theory, design |
| *Clock Recovery in Serial Links* (Lee et al.) | Paper | CDR architectures |
| IEEE 802.3 Clause 72 (10GBASE-R CDR), 109 (25G/50G CDR) | Standard | Ethernet CDR specs |
| *High-Speed Serial I/O Made Simple* (Xilinx/AMD) | App Note | FPGA CDR implementation |

---

> **"Synchronization is the invisible handshake that makes every bit count."** — *Next: [Ethernet Physical Layer Evolution](../10-ethernet-physical-evolution/README.md)*