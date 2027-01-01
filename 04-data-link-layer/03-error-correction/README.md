[Home](../../README.md)
> [Module 04: Data Link Layer](../README.md)
> 03. Error Correction (FEC)

[← Previous Topic](../02-error-detection-crc/README.md)
[Module Index](../README.md)
[Next Topic →](../04-flow-control/README.md)

---

# 03. Error Correction (FEC)

> **Can we fix errors without retransmission?**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [02. Error Detection & CRC](../02-error-detection-crc/README.md) | [Module 04: Data Link Layer](../README.md) | [04. Flow Control](../04-flow-control/README.md) |

**Related Topics:**
- [Module 03: Physical Layer FEC](../../03-physical-layer/README.md#forward-error-correction-fec) — PHY-level FEC (RS, LDPC)
- [Module 10: Wi-Fi Physical Layer](../../10-wireless-physical-layer/README.md) — LDPC in 802.11n/ac/ax
- [14. Data Center Ethernet](../14-data-center-ethernet/README.md) — RS-FEC, KR-FEC at 25G+

---

## 🎯 Learning Objectives

- [ ] Distinguish ARQ (retransmission) from FEC (forward correction)
- [ ] Explain Hamming distance and its relationship to correction capability
- [ ] Describe Reed-Solomon, LDPC, Turbo, and Polar codes
- [ ] Understand code rate, overhead, and coding gain
- [ ] Identify which FEC is used in Ethernet, Wi-Fi, 5G, optical

---

## 🤔 Two Approaches to Reliability

| Approach | Mechanism | Latency | Overhead | Used When |
|----------|-----------|---------|----------|-----------|
| **ARQ** (Automatic Repeat Request) | Detect → Request retransmit | Variable (RTT) | Low (only on error) | Wired, low BER |
| **FEC** (Forward Error Correction) | Add redundancy → Correct on receive | Fixed (decode time) | Always present | Wireless, optical, high BER, real-time |

**Hybrid ARQ (HARQ)**: Send FEC + request retransmit if decode fails → Best of both (LTE, 5G, Wi-Fi)

---

## 📏 Hamming Distance & Correction Capability

**Hamming Distance d(c₁, c₂)**: Number of bit positions where codewords differ.

**Minimum Distance dₘᵢₙ**: Smallest distance between any two valid codewords.

| Capability | Required dₘᵢₙ |
|------------|---------------|
| Detect e errors | dₘᵢₙ ≥ e + 1 |
| Correct t errors | dₘᵢₙ ≥ 2t + 1 |
| Detect e, correct t (simultaneous) | dₘᵢₙ ≥ e + t + 1 |

> **Example**: To correct 2-bit errors → need dₘᵢₙ ≥ 5

---

## 1. Hamming Codes (Single-Bit Correction)

**Hamming(7,4)**: 4 data bits + 3 parity bits = 7-bit codeword. Corrects **1-bit errors**.

### Parity Bit Positions (powers of 2):
```
Position:  1  2  3  4  5  6  7
           P1 P2 D1 P3 D2 D3 D4
```
- P1 covers positions with bit 1 set: 1,3,5,7
- P2 covers positions with bit 2 set: 2,3,6,7
- P3 covers positions with bit 4 set: 4,5,6,7

### Encoding:
```
Data: 1011
D1=1, D2=0, D3=1, D4=1

P1 = D1 ⊕ D2 ⊕ D4 = 1 ⊕ 0 ⊕ 1 = 0
P2 = D1 ⊕ D3 ⊕ D4 = 1 ⊕ 1 ⊕ 1 = 1
P3 = D2 ⊕ D3 ⊕ D4 = 0 ⊕ 1 ⊕ 1 = 0

Codeword: 0 1 1 0 0 1 1
          P1 P2 D1 P3 D2 D3 D4
```

### Syndrome Decoding:
Received: `0110111` (bit 5 flipped)
- Check P1 (1,3,5,7): 0⊕1⊕1⊕1 = 1 → error
- Check P2 (2,3,6,7): 1⊕1⊕1⊕1 = 0 → ok
- Check P3 (4,5,6,7): 0⊕1⊕1⊕1 = 1 → error
- Syndrome = 101₂ = 5 → **Position 5 is wrong** → Flip it

---

## 2. Reed-Solomon (RS) Codes — Burst Error Kings

**RS(n, k)** over GF(2ᵐ): n = 2ᵐ - 1, k = data symbols, n-k = parity symbols.

| Property | Value |
|----------|-------|
| **Symbol size** | m bits (typically 8) |
| **Corrects** | t = (n-k)/2 symbol errors |
| **Burst correction** | Up to (n-k) × m bits if contiguous |
| **Code rate** | k/n |

### Common Variants:
| Standard | RS Parameters | Overhead | Used In |
|----------|---------------|----------|---------|
| **RS(255,239)** | 239 data + 16 parity | ~6.7% | QR codes, CDs, DVB, 10GBASE-R |
| **RS(528,514)** | 514 data + 14 parity | ~2.7% | 10GBASE-KR (backplane) |
| **RS(544,514)** | 514 data + 30 parity | ~5.8% | 400GBASE-R (RS-FEC) |
| **RS(255,223)** | 223 data + 32 parity | ~14% | Deep space, cable modems |

### Why RS for Bursts?
- Operates on **symbols (bytes)**, not bits
- A burst of ≤ m bits affects **at most 1 symbol**
- 16 parity bytes → correct 8 symbol errors → **128-bit burst correction**

---

## 3. LDPC — Low-Density Parity-Check

**Invented by Gallager (1962), rediscovered by MacKay (1996).**

### Structure:
- **Sparse parity-check matrix H** (mostly zeros)
- Represented as **bipartite graph**: Variable nodes ↔ Check nodes
- Decoded by **Belief Propagation** (message passing)

```
Variable Nodes (data bits)     Check Nodes (parity equations)
    o─────o─────o                   o
    │ \   │   / │                   │
    │  \  │  /  │                   │
    o───o──o───o          ⇄         o
    │   │  │    │                   │
    o───o──o───o                   o
```

### Properties:
| Property | Value |
|----------|-------|
| **Performance** | Within 0.04 dB of Shannon limit |
| **Parallelism** | Highly parallel decoding |
| **Complexity** | Iterative (10-50 iterations) |
| **Standardization** | Structured (QC-LDPC) for hardware |

### Used In:
| Standard | LDPC Variant |
|----------|--------------|
| **10GBASE-T** | (2048, 1723) — 13.5% overhead |
| **802.11n/ac/ax** | Multiple rates (1/2, 2/3, 3/4, 5/6) |
| **5G NR** | QC-LDPC, multiple block lengths |
| **DVB-S2** | LDPC + BCH (concatenated) |
| **100G/400G Ethernet** | CL91 RS-FEC + CL74 LDPC (concatenated) |

---

## 4. Turbo Codes — Parallel Concatenated

**Invented by Berrou, Glavieux, Thitimajshima (1993).**

### Structure:
```
Input ──► Interleaver ──► Encoder 1 ──► Parity 1
  │                                    │
  └────────────────────────────────────┼──► Encoder 2 ──► Parity 2
       (Systematic bits)               │
                                        ▼
                              Interleaver (same)
```

- Two **Recursive Systematic Convolutional (RSC)** encoders
- **Interleaver** scrambles bits between encoders
- **Iterative decoder** (BCJR algorithm) passes "extrinsic information"

### Used In:
- **3G (UMTS)**, **4G (LTE)** — HARQ with Turbo
- **Satellite** (DVB-RCS)
- **Deep space** (NASA)

---

## 5. Polar Codes — Capacity-Achieving

**Invented by Erdal Arıkan (2009). First provably capacity-achieving code.**

### Key Idea: Channel Polarization
- Take N identical channels → Transform → Some become **perfect**, some **useless**
- Send data on perfect channels, freeze useless ones

### Used In:
- **5G NR Control Channel** (PBCH, PDCCH, PUCCH)
- **5G NR Data Channel** (PDSCH, PUSCH) — LDPC for data, Polar for control

---

## 📊 FEC Comparison Table

| Code | Type | Overhead | Corrects | Latency | Complexity | Best For |
|------|------|----------|----------|---------|------------|----------|
| **Hamming** | Block | 3/7 ≈ 43% | 1 bit | 1 cycle | Very Low | Memory (ECC RAM) |
| **RS(255,239)** | Block | 6.7% | 8 bytes | 1 cycle | Medium | Optical, storage, 10G |
| **RS(544,514)** | Block | 5.8% | 15 bytes | 1 cycle | Medium | 400G Ethernet |
| **LDPC** | Block | 10-20% | Near Shannon | 10-50 iter | High | 10GBASE-T, Wi-Fi, 5G, 400G |
| **Turbo** | Convolutional | 1/3 rate | Near Shannon | Iterative | High | 3G/4G, satellite |
| **Polar** | Block | Variable | Capacity | Successive | Medium | 5G Control |

---

## 🔗 Concatenated Codes

**Inner + Outer codes** for ultimate performance:

```
Data → [Outer: RS/BCH] → [Inner: LDPC/Convolutional] → Channel
          ↑                    ↑
    Corrects residual    Corrects bulk
    burst errors         random errors
```

| Standard | Concatenation |
|----------|---------------|
| **DVB-S2** | BCH (outer) + LDPC (inner) |
| **400GBASE-R** | RS(544,514) + LDPC (CL74) |
| **Optical (G.709)** | RS(255,239) + LDPC |
| **5G NR** | CRC (outer) + LDPC/Polar (inner) |

---

## 🧮 Hands-On: Hamming(7,4) Encoder/Decoder

```python
def hamming74_encode(data: int) -> int:
    """Encode 4 data bits → 7-bit Hamming codeword"""
    d1, d2, d3, d4 = (data >> 3) & 1, (data >> 2) & 1, (data >> 1) & 1, data & 1
    p1 = d1 ^ d2 ^ d4
    p2 = d1 ^ d3 ^ d4
    p3 = d2 ^ d3 ^ d4
    return (p1 << 6) | (p2 << 5) | (d1 << 4) | (p3 << 3) | (d2 << 2) | (d3 << 1) | d4

def hamming74_decode(codeword: int) -> int:
    """Decode 7-bit codeword → 4 data bits, correct 1-bit error"""
    # Extract bits
    bits = [(codeword >> i) & 1 for i in range(6, -1, -1)]  # p1,p2,d1,p3,d2,d3,d4
    p1, p2, d1, p3, d2, d3, d4 = bits
    
    # Syndrome
    s1 = p1 ^ d1 ^ d2 ^ d4
    s2 = p2 ^ d1 ^ d3 ^ d4
    s3 = p3 ^ d2 ^ d3 ^ d4
    syndrome = (s1 << 2) | (s2 << 1) | s3
    
    # Correct if needed
    if syndrome != 0:
        # Position: 1=p1, 2=p2, 3=d1, 4=p3, 5=d2, 6=d3, 7=d4
        # Flip the bit at syndrome position (1-indexed from left)
        pos = 7 - syndrome  # 0-indexed from LSB
        codeword ^= (1 << pos)
        # Re-extract
        bits = [(codeword >> i) & 1 for i in range(6, -1, -1)]
        _, _, d1, _, d2, d3, d4 = bits
    
    return (d1 << 3) | (d2 << 2) | (d3 << 1) | d4

# Test
for data in range(16):
    cw = hamming74_encode(data)
    # Introduce single-bit error
    for pos in range(7):
        corrupted = cw ^ (1 << pos)
        decoded = hamming74_decode(corrupted)
        assert decoded == data, f"Failed: data={data}, pos={pos}"
print("All Hamming(7,4) single-error corrections passed!")
```

---

## 🔬 FEC in Modern Ethernet

| Speed | Standard | FEC Type | Overhead | Note |
|-------|----------|----------|----------|------|
| **10GBASE-KR** | 802.3ap | RS(528,514) | 2.7% | Backplane |
| **25GBASE-R** | 802.3by | RS(528,514) | 2.7% | Required |
| **50GBASE-R** | 802.3cd | RS(544,514) | 5.8% | Required |
| **100GBASE-R** | 802.3cd | RS(544,514) | 5.8% | Required |
| **200G/400GBASE-R** | 802.3bs | RS(544,514) + LDPC | ~7% | Concatenated |
| **10GBASE-T** | 802.3an | LDPC (2048,1723) | 13.5% | Required |
| **2.5G/5GBASE-T** | 802.3bz | LDPC | ~10% | Required |

> **FEC is mandatory** for 25G+ Ethernet — link won't come up without it.

---

## 💡 Key Takeaways

| Concept | Insight |
|---------|---------|
| **ARQ vs FEC** | Retransmit vs. correct in place; HARQ combines both |
| **Hamming distance** | dₘᵢₙ ≥ 2t+1 to correct t errors |
| **Reed-Solomon** | Byte-oriented → king of burst correction (optical, storage) |
| **LDPC** | Sparse graph + belief propagation → near Shannon limit (Wi-Fi, 5G, 10GBASE-T, 400G) |
| **Turbo** | Parallel concatenated convolutional → 3G/4G |
| **Polar** | Channel polarization → 5G control channel |
| **Concatenated** | Inner + outer = best of both (400G, DVB-S2, optical) |

---

---

## ✅ Self-Check

- [ ] Can explain difference between ARQ and FEC
- [ ] Can compute Hamming(7,4) codeword and correct single-bit error
- [ ] Understand why RS codes are good for burst errors
- [ ] Know which FEC is used in: 10GBASE-T, 25G Ethernet, Wi-Fi 6, 5G NR, 400G Ethernet
- [ ] Can explain concatenated coding (inner + outer)

---

| Previous | Module Index | Next |
|----------|--------------|------|
| [02. Error Detection & CRC](../02-error-detection-crc/README.md) | [Module 04: Data Link Layer](../README.md) | [04. Flow Control](../04-flow-control/README.md) |

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Transport Layer (Module 07)](../07-transport-layer/README.md) | Reliability | TCP retransmission |
| [Wireless & Mobile (Module 10)](../10-wireless-and-mobile-networks/README.md) | Fec | Wireless FEC |


<div align="center">
**[⬆ Back to Top](#03-error-correction-fec)** | **[📖 Module Index](../README.md)** | **[← Previous](../02-error-detection-crc/README.md)** | **[Next →](../04-flow-control/README.md)**
</div>
