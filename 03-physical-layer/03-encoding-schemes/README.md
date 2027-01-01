# 03.3 Encoding Schemes

> **"Encoding is the art of mapping bits to symbols that survive the channel."**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [03.2 Transmission Media](../02-transmission-media/README.md) | [Module 03: Physical Layer](../README.md) | [03.4 Bandwidth & Data Rate](../04-bandwidth-data-rate/README.md) |

---

## 🎯 Learning Objectives

- [ ] Distinguish baseband vs passband encoding
- [ ] Compare NRZ, Manchester, 4B/5B, 8b/10b, 64b/66b trade-offs
- [ ] Explain DC balance, clock recovery, run-length limits
- [ ] Understand PAM4 multi-level signaling
- [ ] Relate encoding to specific standards (Ethernet, PCIe, USB)
- [ ] Calculate overhead and spectral efficiency

---

## 📖 Encoding Taxonomy

```mermaid
graph TD
    A[Encoding Schemes] --> B[Baseband (Digital)]
    A --> C[Passband (Modulated)]
    
    B --> D[Unipolar / Polar]
    B --> E[Bipolar / AMI]
    B --> F[Self-Clocking]
    B --> G[Block Codes]
    B --> H[Multi-Level]
    
    D --> D1[NRZ-L, NRZ-I]
    E --> E1[AMI, MLT-3]
    F --> F1[Manchester, Diff Manchester]
    G --> G1[4B/5B, 8b/10b, 64b/66b]
    H --> H1[PAM4, PAM8, PAM16]
    
    C --> I[ASK, FSK, PSK, QAM]
    C --> J[OFDM Subcarrier Modulation]
    
    style A fill:#e3f2fd
    style B fill:#e8f5e9
    style C fill:#fff3e0
```

---

## 🔵 Baseband Encoding (Digital)

### NRZ (Non-Return-to-Zero)

| Variant | Encoding Rule | Pros | Cons | Used In |
|---------|---------------|------|------|---------|
| **NRZ-L** (Level) | 0 = Low, 1 = High | Simple, 1 bit/baud | No clock recovery, DC wander, baseline wander | RS-232, GPIO, simple logic |
| **NRZ-I** (Invert) | 0 = No change, 1 = Invert | Better for long 0s | Long 1s still problematic | USB (with bit stuffing), HDLC |

```mermaid
graph LR
    subgraph NRZL[NRZ-L]
        D1[Data: 1 0 1 1 0 0]
        S1[Signal: High Low High High Low Low]
    end
    
    subgraph NRZI[NRZ-I]
        D2[Data: 1 0 1 1 0 0]
        S2[Signal: ↑ _ ↓↓ _ _]
    end
    
    style NRZL fill:#fff3e0
    style NRZI fill:#fff3e0
```

### Manchester / Differential Manchester

| Scheme | Encoding Rule | Clock Recovery | DC Balance | Efficiency | Used In |
|--------|---------------|----------------|------------|------------|---------|
| **Manchester** | 0 = Low→High, 1 = High→Low | Excellent (transition/bit) | Perfect | 0.5 bit/baud | 10BASE-T, 802.3 |
| **Diff Manchester** | Transition at start = 0, Middle = 1 | Excellent | Perfect | 0.5 bit/baud | Token Ring (802.5) |

```mermaid
graph LR
    subgraph MAN[Manchester]
        D[Data: 1 0 1 1 0 0]
        S[Signal: ↑↓ ↓↑ ↑↓ ↑↓ ↓↑ ↓↑]
    end
    
    subgraph DMAN[Diff Manchester]
        D2[Data: 1 0 1 1 0 0]
        S2[Signal: ↓↑ ↑↓ ↓↑ ↓↑ ↑↓ ↓↑]
    end
    
    style MAN fill:#e8f5e9
    style DMAN fill:#e8f5e9
```

### Block Codes: Trading Bandwidth for Properties

| Code | Data→Code | Overhead | Max Run Length | DC Balance | Clock Recovery | Used In |
|------|-----------|----------|----------------|------------|----------------|---------|
| **4B/5B** | 4→5 bits | 25% | 3 zeros | Bounded | Good | 100BASE-TX (FDDI) |
| **8b/10b** | 8→10 bits | 25% | 5 zeros | Excellent | Excellent | PCIe, SATA, USB 3.0, GbE |
| **64b/66b** | 64→66 bits | 3.125% | Statistical | Statistical | Statistical | 10GbE+, PCIe 3.0+, USB 3.1 |

#### 4B/5B Mapping (Simplified)

| Data (4b) | Code (5b) | Symbol |
|-----------|-----------|--------|
| 0000 | 11110 | 0 |
| 0001 | 01001 | 1 |
| ... | ... | ... |
| 1111 | 11101 | F |
| **Control** | **Code** | **Symbol** |
| Idle | 11111 | I |
| Start | 11000 | J |
| End | 11001 | K |

#### 8b/10b Running Disparity

Tracks **running disparity (RD)** — difference between 1s and 0s transmitted:
- **Positive RD**: More 1s sent → choose code with more 0s
- **Negative RD**: More 0s sent → choose code with more 1s
- Ensures **long-term DC balance**

#### 64b/66b Scrambling

- **No fixed mapping** — uses scrambler (x⁵⁸ + x³⁹ + 1)
- **Sync bits**: `10` (data) or `01` (control) prepended to 64-bit block
- **Statistical** properties — no guaranteed run-length limit
- **Self-synchronizing** via sync bits

```mermaid
graph LR
    A[64-bit Data] --> B[Scrambler]
    B --> C[66-bit Block: 10 + 64b]
    C --> D[Transmit]
    D --> E[Receiver: Descrambler]
    E --> F[Sync Detection: 10/01]
    F --> G[64-bit Data Out]
    
    style A fill:#e3f2fd
    style G fill:#e8f5e9
```

### Multi-Level Signaling: PAM4

**Pulse Amplitude Modulation with 4 Levels** — 2 bits per symbol

| Symbol | Bits | Voltage Level |
|--------|------|---------------|
| 0 | 00 | -3 (lowest) |
| 1 | 01 | -1 |
| 2 | 11 | +1 |
| 3 | 10 | +3 (highest) |

```mermaid
graph LR
    subgraph PAM4[PAM4 Eye Diagram]
        E1[3 Eyes Stacked]
        E2[Inner Eyes Smaller]
        E3[Requires FEC]
        E4[~9.5 dB SNR Penalty vs NRZ]
    end
    
    subgraph NRZ[NRZ Eye Diagram]
        N1[1 Large Eye]
        N2[Better Margin]
    end
    
    style PAM4 fill:#fff3e0
    style NRZ fill:#e8f5e9
```

**Trade-offs:**
- ✅ 2× bandwidth efficiency vs NRZ
- ✅ Enables 50G/100G/200G/400G over existing media
- ❌ 3× smaller eye openings → requires **FEC** (RS-FEC, KP4)
- ❌ ~9.5 dB SNR penalty vs NRZ
- ❌ More sensitive to ISI, noise, crosstalk

---

## 📊 Encoding Comparison Table

| Scheme | Type | Bits/Baud | Clock Recovery | DC Balance | Overhead | Complexity | Key Standard |
|--------|------|-----------|----------------|------------|----------|------------|--------------|
| NRZ-L | Polar | 1 | Poor | None | 0% | Low | RS-232 |
| NRZ-I | Polar | 1 | Poor (0s) | None | 0% | Low | USB (w/ stuffing) |
| Manchester | Biphase | 0.5 | Excellent | Perfect | 100% | Low | 10BASE-T |
| Diff Manchester | Biphase | 0.5 | Excellent | Perfect | 100% | Low | Token Ring |
| 4B/5B | Block | 0.8 | Good | Bounded | 25% | Medium | 100BASE-TX |
| 8b/10b | Block | 0.8 | Excellent | Excellent | 25% | Medium | PCIe, SATA, GbE |
| 64b/66b | Scrambled | ~0.97 | Statistical | Statistical | 3.125% | High | 10GbE+, PCIe 3.0 |
| PAM4 | Multi-level | 2 | Requires FEC | N/A | 0% (FEC adds) | Very High | 50G/100G/200G/400G |

---

## 🎯 Design Principles

### Why Not Just NRZ Everywhere?

| Problem | Solution |
|---------|----------|
| **Long runs of 0s/1s** → no transitions → clock drift | Manchester, 4B/5B, 8b/10b, scrambling |
| **DC component** → transformer coupling fails, baseline wander | Manchester, 8b/10b (disparity), scrambling |
| **Bandwidth efficiency** → need more bits/baud | PAM4, 64b/66b (low overhead) |
| **Error detection** → need to detect corruption | 8b/10b (invalid codes), 64b/66b (sync bits) |

### Choosing an Encoding

```mermaid
graph TD
    A[Choose Encoding] --> B{Speed ≤ 100 Mbps?}
    B -->|Yes| C{Distance ≤ 100m Copper?}
    C -->|Yes| D[4B/5B or 8b/10b]
    C -->|No| E[8b/10b or 64b/66b]
    B -->|No| F{Speed ≤ 25 Gbps/lane?}
    F -->|Yes| G[64b/66b + NRZ]
    F -->|No| H[PAM4 + 64b/66b + FEC]
    
    style D fill:#e8f5e9
    style E fill:#e8f5e9
    style G fill:#fff3e0
    style H fill:#ffcdd2
```

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Signals** | [03.1](../01-signals-analog-vs-digital/README.md) | Encoding maps bits to signal waveforms |
| **Transmission Media** | [03.2](../02-transmission-media/README.md) | Media bandwidth constrains encoding choice |
| **Ethernet Physical** | [03.10](../10-ethernet-physical-evolution/README.md) | Each Ethernet speed uses specific encoding |
| **PCIe / USB / SATA** | [Module 11](../11-network-devices-and-infrastructure/README.md) | 8b/10b, 64b/66b, 128b/130b in interconnects |
| **Wi-Fi OFDM** | [Module 10](../10-wireless-and-mobile-networks/README.md) | Subcarrier modulation (BPSK → 4096-QAM) |

---

## 🧪 Hands-On: Encoding Visualization

```python
import numpy as np
import matplotlib.pyplot as plt

def nrz_l(bits):
    """NRZ-L: 0=low, 1=high"""
    return np.repeat(bits, 10)  # 10 samples per bit

def nrz_i(bits):
    """NRZ-I: 0=no change, 1=invert"""
    signal = []
    level = 0
    for b in bits:
        if b == 1:
            level = 1 - level
        signal.extend([level] * 10)
    return np.array(signal)

def manchester(bits):
    """Manchester: 0=low→high, 1=high→low"""
    signal = []
    for b in bits:
        if b == 0:
            signal.extend([0]*5 + [1]*5)
        else:
            signal.extend([1]*5 + [0]*5)
    return np.array(signal)

def pam4(bits):
    """PAM4: 2 bits per symbol"""
    symbols = []
    for i in range(0, len(bits), 2):
        b1, b2 = bits[i], bits[i+1] if i+1 < len(bits) else 0
        val = (b1 << 1) | b2  # 00=0, 01=1, 11=2, 10=3 (Gray code)
        level = {0: -3, 1: -1, 2: 1, 3: 3}[val]
        symbols.extend([level] * 10)
    return np.array(symbols)

# Test with pattern
test_bits = [1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 0]

fig, axes = plt.subplots(4, 1, figsize=(12, 10), sharex=True)
schemes = [
    ('NRZ-L', nrz_l(test_bits)),
    ('NRZ-I', nrz_i(test_bits)),
    ('Manchester', manchester(test_bits)),
    ('PAM4 (2 bits/sym)', pam4(test_bits))
]

for ax, (name, sig) in zip(axes, schemes):
    ax.step(range(len(sig)), sig, where='post')
    ax.set_ylabel(name)
    ax.grid(True, alpha=0.3)
    ax.set_ylim(-4, 4)

axes[-1].set_xlabel('Sample Index')
plt.suptitle('Encoding Schemes Comparison')
plt.tight_layout()
plt.show()
```

---

## 📋 Summary Checklist

- [ ] NRZ: simple but no clock recovery, DC wander
- [ ] Manchester: self-clocking, DC balanced, 50% efficiency
- [ ] 4B/5B: 80% efficiency, bounded run-length, used in 100BASE-TX
- [ ] 8b/10b: 80% efficiency, excellent DC balance (running disparity), used in PCIe/SATA/GbE
- [ ] 64b/66b: ~97% efficiency, statistical properties, used in 10GbE+/PCIe 3.0+
- [ ] PAM4: 2 bits/symbol, 3 eyes, requires FEC, used in 50G+ Ethernet
- [ ] Encoding choice trades off: overhead, clock recovery, DC balance, complexity, SNR requirement

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| IEEE 802.3 Clause 24 (4B/5B), Clause 36 (8b/10b), Clause 49 (64b/66b) | Standard | Ethernet encoding specs |
| *Digital Communications* (Proakis) | Textbook | Line coding theory |
| PCIe Spec 3.0/4.0/5.0/6.0 | Standard | 8b/10b → 64b/66b → 128b/130b → PAM4 |
| OIF-CEI-56G / CEI-112G | Standard | PAM4, FEC for high-speed SerDes |

---

> **"Good encoding makes the channel look better than it is. Bad encoding makes a good channel fail."** — *Next: [Bandwidth & Data Rate](../04-bandwidth-data-rate/README.md)*