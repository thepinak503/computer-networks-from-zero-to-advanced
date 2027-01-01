# 03.1 Signals: Analog vs Digital

> **"Everything is analog at the physics layer. Digital is just an abstraction we impose."**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [Module 02: Network Models](../02-network-models/README.md) | [Module 03: Physical Layer](../README.md) | [03.2 Transmission Media](../02-transmission-media/README.md) |

---

## 🎯 Learning Objectives

- [ ] Distinguish analog (continuous) vs digital (discrete) signals
- [ ] Understand periodic vs aperiodic signals
- [ ] Explain time domain vs frequency domain representation
- [ ] Calculate bandwidth, period, frequency, phase
- [ ] Apply Fourier analysis conceptually
- [ ] Relate signal properties to transmission media constraints

---

## 📖 Core Concepts

### Analog Signals

**Continuous in both time and amplitude** — can take any value within a range.

| Property | Description |
|----------|-------------|
| **Continuous time** | Defined for every instant `t ∈ ℝ` |
| **Continuous amplitude** | Infinite possible voltage/current levels |
| **Natural phenomena** | Sound, light, temperature, radio waves |

```mermaid
graph LR
    A[Analog Signal] --> B[Time Domain: Voltage vs Time]
    A --> C[Frequency Domain: Spectrum]
    B --> D[Sine Wave: A·sin(2πft + φ)]
    C --> E[Single Frequency = Single Spike]
    style A fill:#e3f2fd
```

**Key Parameters:**
- **Amplitude (A)**: Peak voltage/current
- **Frequency (f)**: Cycles per second (Hz)
- **Period (T)**: Time per cycle (T = 1/f)
- **Phase (φ)**: Offset in radians or degrees

### Digital Signals

**Discrete in both time and amplitude** — only specific values at specific times.

| Property | Description |
|----------|-------------|
| **Discrete time** | Sampled at intervals (clock edges) |
| **Discrete amplitude** | Finite set of levels (typically 2: 0/1) |
| **Engineered abstraction** | Not found in nature; we create it |

```mermaid
graph LR
    A[Digital Signal] --> B[Time Domain: Voltage Levels]
    A --> C[Frequency Domain: Broad Spectrum]
    B --> D[Two Levels: Logic 0, Logic 1]
    C --> E[Infinite Harmonics = Square Wave]
    style A fill:#fff3e0
```

---

## 🔄 Time Domain ↔ Frequency Domain

### Fourier Series (Periodic Signals)

Any periodic signal decomposes into **sum of sinusoids**:

```
x(t) = a₀ + Σ[aₙcos(nω₀t) + bₙsin(nω₀t)]
```

| Component | Frequency | Significance |
|-----------|-----------|--------------|
| **DC (a₀)** | 0 Hz | Average value |
| **Fundamental** | f₀ = 1/T | Base repetition rate |
| **Harmonics** | n·f₀ (n=2,3,4...) | Shape detail |

### Fourier Transform (Aperiodic Signals)

```
X(f) = ∫ x(t) e^(-j2πft) dt  (continuous spectrum)
```

---

## 📊 Bandwidth Definitions

| Context | Definition | Unit |
|---------|------------|------|
| **Signal bandwidth** | Range of frequencies containing significant energy | Hz |
| **Channel bandwidth** | Range of frequencies a medium can pass | Hz |
| **3 dB bandwidth** | Frequencies where power ≥ half of peak | Hz |
| **Absolute bandwidth** | f_max - f_min where signal has non-zero energy | Hz |
| **Effective bandwidth** | Contains 99% of signal power | Hz |

```mermaid
graph LR
    subgraph Signal[Signal Spectrum]
        S1[Low Freq] --- S2[High Freq]
        direction LR
    end
    
    subgraph Channel[Channel Passband]
        C1[Cutoff Low] --- C2[Cutoff High]
        direction LR
    end
    
    Signal -->|Must fit within| Channel
    style Signal fill:#e8f5e9
    style Channel fill:#fff3e0
```

---

## 📐 Signal Characteristics Comparison

| Characteristic | Analog Signal | Digital Signal |
|----------------|---------------|----------------|
| **Representation** | Continuous waveform | Discrete levels (pulses) |
| **Noise immunity** | Poor — degrades gradually | Excellent — regeneratable |
| **Bandwidth** | Narrow (single freq for sine) | Wide (infinite for ideal square) |
| **Processing** | Analog circuits (filters, amps) | Digital logic (gates, DSP) |
| **Storage** | Tape, vinyl (degrades) | Digital memory (perfect copies) |
| **Transmission** | Amplifiers (add noise) | Repeaters (regenerate clean) |
| **Examples** | Radio, vinyl, thermocouple | Ethernet, USB, HDMI, PCIe |

---

## 🎭 Periodic vs Aperiodic

### Periodic Signals
- Repeat every **T seconds**: `x(t) = x(t + T)`
- **Line spectrum** (discrete frequencies)
- Examples: Clock signals, carrier waves, AC power

```mermaid
graph LR
    P[Periodic] --> P1[Sine Wave]
    P --> P2[Square Wave]
    P --> P3[Triangle Wave]
    P1 --> P1a[Single Frequency]
    P2 --> P2a[Odd Harmonics: 1, 3, 5...]
    P3 --> P3a[Odd Harmonics: 1/n²]
```

### Aperiodic Signals
- **No repetition** (or period → ∞)
- **Continuous spectrum**
- Examples: Data packets, noise, speech

```mermaid
graph LR
    A[Aperiodic] --> A1[Single Pulse]
    A --> A2[Random Data]
    A --> A3[Noise]
    A1 --> A1a[Sinc(f) Spectrum]
    A2 --> A2a[Continuous Spectrum]
    A3 --> A3a[Flat/Pink/White]
```

---

## 📏 Measuring Signal Quality

### Signal-to-Noise Ratio (SNR)

```
SNR = P_signal / P_noise     (linear)
SNR_dB = 10 × log₁₀(SNR)     (decibels)
```

| SNR (dB) | Quality | Typical Use |
|----------|---------|-------------|
| > 40 dB | Excellent | Fiber, wired LAN |
| 20–40 dB | Good | Wi-Fi (close), cable |
| 10–20 dB | Marginal | Wi-Fi (far), cellular edge |
| < 10 dB | Poor | Unreliable without FEC |

### Total Harmonic Distortion (THD)

```
THD = √(V₂² + V₃² + V₄² + ...) / V₁
```

Measures how much harmonics distort the fundamental.

### Eye Diagram

Visualizes **inter-symbol interference (ISI)** and noise margin:

```mermaid
graph LR
    E[Eye Diagram] --> E1[Eye Opening = Noise Margin]
    E --> E2[Eye Width = Timing Margin]
    E --> E3[Jitter = Eye Closure]
    E --> E4[ISI = Sloped Edges]
    style E fill:#fce4ec
```

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Network Models** | [Module 02](../02-network-models/README.md) | Physical layer = Layer 1 in OSI/TCP/IP |
| **Transmission Media** | [03.2](../02-transmission-media/README.md) | Media constrains signal types (copper/fiber/wireless) |
| **Encoding Schemes** | [03.3](../03-encoding-schemes/README.md) | How digital bits map to analog waveforms |
| **Wireless Fundamentals** | [Module 10](../10-wireless-and-mobile-networks/README.md) | RF signals, modulation, spectrum |
| **Signal Integrity** | [Module 11](../11-network-devices-and-infrastructure/README.md) | PCB design, high-speed signaling |

---

## 🧪 Hands-On: Signal Analysis

### Python: Generate and Plot Signals

```python
import numpy as np
import matplotlib.pyplot as plt

# Parameters
fs = 10000        # Sampling frequency (Hz)
duration = 0.02   # 20 ms
t = np.arange(0, duration, 1/fs)

# Analog: Sum of sinusoids
f1, f2, f3 = 50, 150, 250  # Hz
analog = np.sin(2*np.pi*f1*t) + 0.5*np.sin(2*np.pi*f2*t) + 0.3*np.sin(2*np.pi*f3*t)

# Digital: Square wave (50 Hz)
digital = np.sign(np.sin(2*np.pi*50*t))

# Frequency domain
from scipy.fft import fft, fftfreq
N = len(t)
freqs = fftfreq(N, 1/fs)[:N//2]
analog_fft = np.abs(fft(analog)[:N//2]) * 2/N
digital_fft = np.abs(fft(digital)[:N//2]) * 2/N

# Plot
fig, axes = plt.subplots(2, 2, figsize=(12, 8))
axes[0,0].plot(t[:1000], analog[:1000])
axes[0,0].set_title('Analog Signal (Time Domain)')
axes[0,1].plot(freqs[:200], analog_fft[:200])
axes[0,1].set_title('Analog Spectrum')
axes[1,0].plot(t[:1000], digital[:1000])
axes[1,0].set_title('Digital Signal (Time Domain)')
axes[1,1].plot(freqs[:200], digital_fft[:200])
axes[1,1].set_title('Digital Spectrum (Harmonics)')
plt.tight_layout()
plt.show()
```

### Key Observations
- Analog signal: 3 clear peaks at 50, 150, 250 Hz
- Digital signal: Harmonics at 50, 150, 250, 350... Hz (odd multiples)
- Digital requires **infinite bandwidth** for perfect square wave

---

## 📋 Summary Checklist

- [ ] Analog = continuous time & amplitude; Digital = discrete time & amplitude
- [ ] Periodic signals → line spectrum; Aperiodic → continuous spectrum
- [ ] Fourier: any signal = sum of sinusoids
- [ ] Bandwidth = frequency range carrying signal energy
- [ ] SNR (dB) = 10 log₁₀(P_signal/P_noise)
- [ ] Digital signals need more bandwidth but resist noise better
- [ ] Eye diagram visualizes ISI and timing margin

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| *Signals and Systems* (Oppenheim & Willsky) | Textbook | Mathematical foundations |
| *The Scientist and Engineer's Guide to DSP* (Smith) | Book (free online) | Practical DSP, Fourier |
| *High-Speed Digital Design* (Johnson & Graham) | Book | Signal integrity, eye diagrams |
| [IEEE 802.3 Clause 1](https://standards.ieee.org/ieee/802.3/) | Standard | Physical layer specifications |

---

> **"The physical layer doesn't transmit bits — it transmits symbols. The mapping between bits and symbols is the encoding scheme."** — *Next: [Transmission Media](../02-transmission-media/README.md)*