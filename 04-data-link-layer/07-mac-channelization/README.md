[Home](../../README.md)
> [Module 04: Data Link Layer](../README.md)
> 07. MAC Channelization (FDMA, TDMA, CDMA, OFDMA)

[← Previous Topic](../06-mac-controlled-access/README.md)
[Module Index](../README.md)
[Next Topic →](../08-ethernet-ieee-802-3/README.md)

---

# 07. MAC Channelization (FDMA, TDMA, CDMA, OFDMA)

> **How do we divide a shared medium into multiple logical channels?**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [06. MAC Controlled Access](../06-mac-controlled-access/README.md) | [Module 04: Data Link Layer](../README.md) | [08. Ethernet IEEE 802.3](../08-ethernet-ieee-802-3/README.md) |

**Related Topics:**
- [05. MAC Random Access](../05-mac-random-access/README.md) — CSMA (no channelization)
- [06. MAC Controlled Access](../06-mac-controlled-access/README.md) — Polling, token (time-division)
- [Module 03: Physical Layer](../../03-physical-layer/README.md) — Modulation, multiplexing
- [Module 10: Wireless Physical Layer](../../10-wireless-physical-layer/README.md) — OFDM, OFDMA in Wi-Fi/5G
- [13. Wi-Fi Data Link](../13-wifi-data-link/README.md#ofdma) — 802.11ax OFDMA

---

## 🎯 Learning Objectives

- [ ] Explain the four dimensions of channelization: Frequency, Time, Code, Space
- [ ] Compare FDMA, TDMA, CDMA, OFDMA, SDMA
- [ ] Calculate capacity, overhead, and efficiency for each
- [ ] Understand guard bands, guard times, orthogonal codes
- [ ] Identify which channelization each technology uses (GSM, LTE, 5G, Wi-Fi, Cable, Satellite)

---

## 🤔 The Channelization Problem

```
Single Medium (Bandwidth B)
        │
        ├──► Channel 1
        ├──► Channel 2
        ├──► Channel 3
        │
        ▼
Multiple Users Share Without Interference
```

**Four Dimensions:**
| Dimension | Technique | Domain |
|-----------|-----------|--------|
| **Frequency** | FDMA / OFDMA | Frequency |
| **Time** | TDMA | Time |
| **Code** | CDMA | Code (spread spectrum) |
| **Space** | SDMA / MIMO | Spatial (beamforming) |

---

## 1. FDMA — Frequency Division Multiple Access

**Divide bandwidth into non-overlapping frequency bands.**

```
Frequency
    │
B   ├──┬───┬───┬───┬───┬───┐
    │ C1│ C2│ C3│ C4│ C5│
    └──┴───┴───┴───┴───┴───┘
        ↑   ↑   ↑   ↑   ↑
      Guard Bands (unused)
```

### Parameters:
| Parameter | Typical Value |
|-----------|---------------|
| **Channel bandwidth** | 25 kHz (voice), 200 kHz (GSM), 1.25 MHz (IS-95), 20 MHz (Wi-Fi) |
| **Guard band** | 10-25% of channel BW (prevents adjacent channel interference) |
| **Duplex** | FDD (paired) or TDD (unpaired) |

### Pros/Cons:
| Pros | Cons |
|------|------|
| Simple, mature | Guard bands waste spectrum |
| No synchronization needed | Inflexible — fixed allocation |
| Constant envelope (good for power amps) | Not efficient for bursty traffic |
| Analog & digital compatible | Near-far problem (strong signal blocks weak) |

### Used In:
- **1G Analog** (AMPS, NMT, TACS)
- **GSM** (200 kHz channels + TDMA inside)
- **Cable TV** (DOCSIS upstream: FDMA/TDMA)
- **Satellite** (Transponders = FDMA channels)
- **Wi-Fi** (Channels 1, 6, 11 = FDMA — 20/40/80/160 MHz)

---

## 2. TDMA — Time Division Multiple Access

**Divide time into frames → slots. Each user gets dedicated slot(s).**

```
Time ──────────────────────────────────────────────────►
       Frame 1          Frame 2          Frame 3
    ┌─────┬─────┬─────┐ ┌─────┬─────┬─────┐ ┌─────┬─────┬─────┐
    │ A   │ B   │ C   │ │ A   │ B   │ C   │ │ A   │ B   │ C   │
    └─────┴─────┴─────┘ └─────┴─────┴─────┘ └─────┴─────┴─────┘
          ↑                    ↑                    ↑
       Guard Time          Guard Time          Guard Time
```

### Parameters:
| Parameter | Typical Value |
|-----------|---------------|
| **Frame duration** | 4.615 ms (GSM), 10 ms (LTE), 20 ms (DECT) |
| **Slots per frame** | 8 (GSM), variable (LTE) |
| **Guard time** | 30-50 µs (propagation delay margin) |
| **Slot structure** | Preamble + Data + Guard + Tail |

### Pros/Cons:
| Pros | Cons |
|------|------|
| No guard bands (spectrally efficient) | Requires **precise synchronization** |
| Flexible slot allocation | Guard time overhead |
| Natural for digital | Slot = fixed rate (inefficient for variable bit rate) |
| Easy to add encryption per slot | Handover complexity |

### Used In:
- **2G GSM** (8 slots/frame, 200 kHz carrier)
- **DECT** (cordless phone)
- **Satellite** (VSAT, Inmarsat)
- **WiMAX** (802.16) — TDD/TDMA
- **LTE/5G** — Combined with FDMA (OFDMA)

---

## 3. CDMA — Code Division Multiple Access

**All users transmit simultaneously on same frequency. Separated by orthogonal codes.**

### Principle: Spread Spectrum
```
Data (1 bit) × Spreading Code (N chips) = Spread Signal (N chips)
Bandwidth expands by factor N (Processing Gain)
```

### Orthogonal Codes (Walsh-Hadamard):
```
W₁ = [1]                    W₂ = [1  1]
                                      [1 -1]
W₄ = [1  1  1  1]           W₈ = [1  1  1  1  1  1  1  1]
     [1 -1  1 -1]                  [1 -1  1 -1  1 -1  1 -1]
     [1  1 -1 -1]                  [1  1 -1 -1  1  1 -1 -1]
     [1 -1 -1  1]                  [1 -1 -1  1  1 -1 -1  1]
                                       [1  1  1  1 -1 -1 -1 -1]
                                       [1 -1  1 -1 -1  1 -1  1]
                                       [1  1 -1 -1 -1 -1  1  1]
                                       [1 -1 -1  1 -1  1  1 -1]
```

### Operation:
| User | Code | Transmitted | Received × Code = Data |
|------|------|-------------|------------------------|
| A    | C₁   | D₁ × C₁     | (D₁×C₁ + D₂×C₂) × C₁ = D₁ + 0 |
| B    | C₂   | D₂ × C₂     | (D₁×C₁ + D₂×C₂) × C₂ = 0 + D₂ |

### Pros/Cons:
| Pros | Cons |
|------|------|
| **Universal frequency reuse** (Factor = 1) | **Near-far problem** — requires tight power control |
| Soft capacity (graceful degradation) | Complex receivers (RAKE, multi-user detection) |
| Inherent security (code = key) | Self-interference (non-ideal orthogonality) |
| Handover: soft/softer (make-before-break) | Processing gain limits capacity |
| Good for multipath (RAKE receiver) | |

### Used In:
- **IS-95 / cdmaOne** (2G)
- **CDMA2000 / 1xRTT / EV-DO** (3G)
- **WCDMA / UMTS** (3G — 5 MHz, OVSF codes)
- **GPS** (CDMA with Gold codes)
- **Wi-Fi** (DSSS in 802.11b — 11-chip Barker code)

---

## 4. OFDMA — Orthogonal Frequency Division Multiple Access

**FDMA + TDMA on orthogonal subcarriers. Dynamic allocation per symbol.**

```
Frequency
    │
    ├──► Subcarrier 0  ──┐
    ├──► Subcarrier 1  ──┤
    ├──► Subcarrier 2  ──┤   OFDM Symbol (useful + CP)
    │       ...        ──┤   Each subcarrier → different user
    ├──► Subcarrier N  ──┘
    │
Time ─────────────────────────────────►
        Symbol 0    Symbol 1    Symbol 2
    ┌─────────┬─────────┬─────────┐
    │ User A  │ User B  │ User A  │  ← Subcarriers allocated per symbol
    │ User C  │ User A  │ User D  │
    └─────────┴─────────┴─────────┘
```

### Key Parameters:
| Parameter | 802.11a/g/n | 802.11ac/ax | LTE/5G |
|-----------|-------------|-------------|--------|
| **Subcarrier spacing** | 312.5 kHz | 78.125 kHz (ax) | 15 kHz (LTE), 15/30/60/120 kHz (5G) |
| **FFT size** | 64 | 64/128/256/512/1024/2048 | 128-4096 |
| **Cyclic Prefix (CP)** | 0.8 µs / 0.4 µs | 0.8/1.6/3.2 µs | 4.7/5.2 µs (normal/extended) |
| **Resource Unit (RU)** | — | 26/52/106/242/484/996 tones | 12 subcarriers × 1 slot = RB |

### OFDMA Advantages:
| Feature | Benefit |
|---------|---------|
| **Orthogonal subcarriers** | No guard bands between users |
| **Dynamic allocation** | Schedule per symbol (frequency + time) |
| **Adaptive modulation** | Per-subcarrier MCS (SNR-based) |
| **Multi-user diversity** | Assign good subcarriers to each user |
| **Robust to frequency-selective fading** | Only affected subcarriers lose data |

---

## 5. SDMA — Space Division Multiple Access / MIMO

**Spatial separation via beamforming.**

```
Base Station (Multiple Antennas)
        │
        ├──► Beam 1 → User A
        ├──► Beam 2 → User B
        ├──► Beam 3 → User C
        │
        └── Same frequency, same time, different space
```

### Techniques:
| Technique | Description |
|-----------|-------------|
| **Beamforming** | Steer energy toward user, nulls toward others |
| **MU-MIMO** (Multi-User MIMO) | Simultaneous streams to multiple users |
| **Massive MIMO** | 64-256 antennas → narrow beams, high spatial multiplexing |
| **Hybrid Beamforming** | Analog + digital (mmWave) |

### Used In:
- **5G NR** (Massive MIMO, MU-MIMO)
- **Wi-Fi 6/7** (802.11ax/be) — MU-MIMO uplink/downlink
- **Satellite** (Spot beams)
- **mmWave** (802.11ad/ay, 5G FR2) — Analog/hybrid beamforming

---

## 📊 Channelization Comparison

| Technique | Domain | Orthogonality | Flexibility | Sync Required | Near-Far | Used In |
|-----------|--------|---------------|-------------|---------------|----------|---------|
| **FDMA** | Frequency | Guard bands | Low (fixed) | No | Yes | 1G, GSM carrier, Cable, Satellite |
| **TDMA** | Time | Guard time | Medium | **Yes (tight)** | No | GSM slots, DECT, Satellite |
| **CDMA** | Code | Code correlation | High | Yes (chip) | **Critical** | IS-95, CDMA2000, WCDMA, GPS |
| **OFDMA** | Freq + Time | Subcarrier orthogonality | **Very High** | Yes (symbol) | No | LTE, 5G, Wi-Fi 6/7, WiMAX |
| **SDMA** | Space | Spatial separation | High | CSI/Beam training | No | 5G, Wi-Fi 6/7, mmWave |

---

## 🧮 Hands-On: OFDMA Resource Allocation

```python
class OFDMAAllocator:
    def __init__(self, fft_size=256, subcarrier_spacing=78125):  # 802.11ax
        self.N = fft_size
        self.df = subcarrier_spacing
        self.data_subcarriers = {
            26:  [i for i in range(26)],      # 2 MHz RU
            52:  [i for i in range(52)],      # 4 MHz RU
            106: [i for i in range(106)],     # 8 MHz RU
            242: [i for i in range(242)],     # 20 MHz RU
            484: [i for i in range(484)],     # 40 MHz RU
            996: [i for i in range(996)],     # 80 MHz RU
        }
        self.allocations = {}  # symbol -> {user: RU}
    
    def allocate(self, symbol, requests):
        """
        requests: {user_id: (min_ru_size, preferred_ru_size)}
        Greedy: largest RU first, best-fit
        """
        available = set(range(self.N))  # Simplified: all data subcarriers
        allocations = {}
        
        # Sort by requested size descending
        for user, (min_ru, pref_ru) in sorted(requests.items(), key=lambda x: -x[1][1]):
            # Find best RU that fits
            for ru_size in sorted(self.data_subcarriers.keys(), reverse=True):
                if ru_size >= min_ru and ru_size <= pref_ru:
                    # Check if contiguous block available (simplified)
                    if len(available) >= ru_size:
                        # Allocate first available block
                        allocated = list(available)[:ru_size]
                        for sc in allocated:
                            available.remove(sc)
                        allocations[user] = {'ru': ru_size, 'subcarriers': allocated}
                        break
        
        self.allocations[symbol] = allocations
        return allocations
    
    def print_allocation(self, symbol):
        alloc = self.allocations.get(symbol, {})
        print(f"Symbol {symbol}:")
        for user, info in alloc.items():
            print(f"  User {user}: RU-{info['ru']} ({len(info['subcarriers'])} subcarriers)")

# Test
ofdma = OFDMAAllocator()
requests = {
    'A': (26, 242),   # Needs at least 26, prefers up to 242
    'B': (52, 106),
    'C': (26, 52),
    'D': (106, 484),
}
ofdma.allocate(0, requests)
ofdma.print_allocation(0)
```

---

## 💡 Key Takeaways

| Concept | Insight |
|---------|---------|
| **FDMA** | Fixed frequency slices, guard bands waste spectrum |
| **TDMA** | Fixed time slices, needs tight sync, guard time overhead |
| **CDMA** | Code separation, universal reuse, needs power control |
| **OFDMA** | **Modern standard** — dynamic freq+time, adaptive, no guard bands |
| **SDMA** | Spatial separation — beamforming, massive MIMO |
| **Hybrid** | Real systems combine: LTE/5G = OFDMA + TDMA + SDMA; Wi-Fi = OFDMA + CSMA/CA + SDMA |

---

---

## ✅ Self-Check

- [ ] Can draw FDMA/TDMA/CDMA/OFDMA diagrams
- [ ] Know guard band (FDMA) vs guard time (TDMA) purpose
- [ ] Understand Walsh-Hadamard codes and orthogonality
- [ ] Can explain OFDMA Resource Unit (RU) sizes in 802.11ax
- [ ] Know which channelization each tech uses: GSM, LTE, 5G, Wi-Fi 5/6/7, GPS, Satellite

---

| Previous | Module Index | Next |
|----------|--------------|------|
| [06. MAC Controlled Access](../06-mac-controlled-access/README.md) | [Module 04: Data Link Layer](../README.md) | [08. Ethernet IEEE 802.3](../08-ethernet-ieee-802-3/README.md) |

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Wireless & Mobile (Module 10)](../10-wireless-and-mobile-networks/README.md) | Csma/Ca | Wi-Fi CSMA/CA |
| [Wireless & Mobile (Module 10)](../10-wireless-and-mobile-networks/README.md) | Bluetooth | Bluetooth MAC |
| [Wireless & Mobile (Module 10)](../10-wireless-and-mobile-networks/README.md) | Tdma | Cellular TDMA |
| [Advanced Networking (Module 16)](../16-advanced-networking/README.md) | Tsn | Time-sensitive networking |
| [Wireless & Mobile (Module 10)](../10-wireless-and-mobile-networks/README.md) | Ofdma | OFDMA in Wi-Fi 6/5G |


<div align="center">
**[⬆ Back to Top](#07-mac-channelization-fdma-tdma-cdma-ofdma)** | **[📖 Module Index](../README.md)** | **[← Previous](../06-mac-controlled-access/README.md)** | **[Next →](../08-ethernet-ieee-802-3/README.md)**
</div>
