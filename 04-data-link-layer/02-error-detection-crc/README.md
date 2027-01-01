[Home](../../README.md)
> [Module 04: Data Link Layer](../README.md)
> 02. Error Detection & CRC

[← Previous Topic](../01-framing-methods/README.md)
[Module Index](../README.md)
[Next Topic →](../03-error-correction/README.md)

---

# 02. Error Detection & CRC

> **How do we know if bits flipped during transmission?**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [01. Framing Methods](../01-framing-methods/README.md) | [Module 04: Data Link Layer](../README.md) | [03. Error Correction](../03-error-correction/README.md) |

**Related Topics:**
- [Module 03: Physical Layer Error Detection](../../03-physical-layer/README.md#error-detection-at-physical-layer) — Line coding, signal integrity
- [Module 05: IP/UDP/TCP Checksums](../../05-network-layer/README.md#header-checksums) — Higher-layer checksums
- [03. Error Correction](../03-error-correction/README.md) — When detection isn't enough

---

## 🎯 Learning Objectives

- [ ] Explain the difference between error detection and correction
- [ ] Compute parity, checksum, and CRC by hand for small examples
- [ ] Compare detection capabilities of different methods
- [ ] Implement CRC-32 (Ethernet) in code
- [ ] Understand polynomial representation in GF(2)

---

## 🤔 Why Error Detection?

The physical layer delivers bits with a **non-zero Bit Error Rate (BER)**:
- Copper: ~10⁻⁹ to 10⁻¹²
- Wireless: ~10⁻⁶ to 10⁻⁹ (before FEC)
- Optical: ~10⁻¹² to 10⁻¹⁵

At 10 Gbps with BER 10⁻¹² → **1 error per 100 seconds** raw. We need to **detect** corrupted frames so they can be discarded (and retransmitted by higher layers).

---

## 📋 Error Detection Methods Comparison

| Method | Overhead | Detects All | Detects Burst | Complexity | Used In |
|--------|----------|-------------|---------------|------------|---------|
| **Parity (1 bit)** | 1 bit | 1-bit errors | Odd-length only | Trivial | RAM, UART, PCIe |
| **Two-D Parity** | Row+Col | 1, 2, 3-bit | Up to rows×cols | Low | RAID, memory |
| **Internet Checksum** | 16 bits | 1-bit, many 2-bit | ≤ 16 bits | Low | IP, UDP, TCP |
| **CRC-8** | 8 bits | 1, 2-bit, all odd | ≤ 8 bits | Medium | Bluetooth, CAN |
| **CRC-16 (CCITT)** | 16 bits | 1, 2, 3-bit, all odd | ≤ 16 bits | Medium | X.25, HDLC, USB |
| **CRC-32 (Ethernet)** | 32 bits | 1–5-bit, all odd | ≤ 32 bits | High | Ethernet, ZIP, PNG |
| **CRC-32C (Castagnoli)** | 32 bits | Better 3-5 bit | ≤ 32 bits | High | iSCSI, SCTP, Btrfs |

---

## 1. Parity Bit

### Even Parity
> Total number of 1s (data + parity) is **even**

### Odd Parity
> Total number of 1s (data + parity) is **odd**

```
Data:     1011001  (4 ones)
Even P:   1011001 0  (parity = 0, total 4 = even)
Odd P:    1011001 1  (parity = 1, total 5 = odd)
```

| Error Type | Detected? |
|------------|-----------|
| 1-bit flip | ✅ Yes |
| 2-bit flip | ❌ No (parity unchanged) |
| Any odd # bits | ✅ Yes |
| Any even # bits | ❌ No |

**Limitation**: Cannot identify **which** bit is wrong, cannot correct.

---

## 2. Two-Dimensional Parity

Arrange data in a matrix, add parity for each row and column.

```
Data (4×4):
1 0 1 1
0 1 0 1
1 1 0 0
0 0 1 1

Row parity (even):
1 0 1 1 | 1
0 1 0 1 | 0
1 1 0 0 | 0
0 0 1 1 | 0
---------
Col parity: 0 0 0 1 | 1
```

**Capabilities**:
- Detects all 1, 2, 3-bit errors
- Detects most 4-bit errors
- Can **correct single-bit errors** (intersection of bad row + col)

---

## 3. Internet Checksum (One's Complement Sum)

Used in **IP, UDP, TCP headers**.

### Algorithm:
1. Treat header as sequence of **16-bit words** (pad if odd length)
2. Sum using **one's complement arithmetic** (end-around carry)
3. Take **one's complement** of sum → Checksum
4. Verification: Sum all words + checksum = **0xFFFF** (all ones)

### One's Complement Addition:
```
  0xFFFF + 0x0001 = 0x10000 → wrap carry → 0x0001
  (Normal: 0x10000, One's complement: 0x0000 + 1 = 0x0001)
```

### Example:
```
Header words:  0x4500  0x0028  0x0000  0x4000  0x4006  0x0000  0xC0A8  0x0101  0xC0A8  0x0102
Sum:           0x2F8E2
Wrap carries:  0xF8E2 + 0x2 = 0xF8E4
Checksum:      ~0xF8E4 = 0x071B
```

### Weaknesses:
| Weakness | Example |
|----------|---------|
| **Transposed bytes** | `AB CD` vs `CD AB` → same sum |
| **Zero insertion** | `00 00` added anywhere → no change |
| **16-bit wrap** | Errors that add to multiple of 0xFFFF missed |

---

## 4. CRC — Cyclic Redundancy Check

### Core Idea: Polynomial Division in GF(2)

**GF(2) Arithmetic**: Coefficients are 0/1, addition = XOR, subtraction = XOR, multiplication = AND.

```
Message:     11010011101100  (M(x) = x¹³ + x¹² + x¹⁰ + x⁷ + x⁶ + x⁵ + x³ + x²)
Generator:   1011            (G(x) = x³ + x + 1)

Append r=3 zeros: 11010011101100 000
Divide by G(x):
                 1011 ) 11010011101100000
                       1011
                       ----
                        1100
                        1011
                        ----
                         1111
                         1011
                         ----
                          1001
                          1011
                          ----
                           0100  ← Remainder = FCS (3 bits)
```

**Transmitted**: `11010011101100` + `010` = `11010011101100010`

**Receiver**: Divides received by G(x) → Remainder = 0? **OK** : **ERROR**

---

### Polynomial Properties

| Property | Requirement on G(x) |
|----------|---------------------|
| Detect all 1-bit errors | G(x) has ≥ 2 terms |
| Detect all 2-bit errors | G(x) has factor (x+1) — i.e., G(1)=0 |
| Detect all odd # bits | G(x) has factor (x+1) |
| Detect burst ≤ r bits | Degree of G(x) = r |
| Detect burst = r+1 bits | Probability 1 - 2⁻ʳ |
| Detect burst > r+1 bits | Probability 1 - 2⁻⁽ʳ⁻¹⁾ |

---

### Standard CRC Polynomials

| Name | Polynomial (Normal) | Polynomial (Reflected) | Degree | Hex (Normal) | Hex (Reflected) |
|------|---------------------|------------------------|--------|--------------|-----------------|
| **CRC-8** | x⁸ + x² + x + 1 | x⁸ + x⁷ + x⁶ + x⁴ + x² + 1 | 8 | 0x07 | 0xE0 |
| **CRC-16 (CCITT)** | x¹⁶ + x¹² + x⁵ + 1 | x¹⁶ + x¹¹ + x⁴ + 1 | 16 | 0x1021 | 0x8408 |
| **CRC-32 (Ethernet)** | x³² + x²⁶ + x²³ + x²² + x¹⁶ + x¹² + x¹¹ + x¹⁰ + x⁸ + x⁷ + x⁵ + x⁴ + x² + x + 1 | (reflected) | 32 | 0x04C11DB7 | **0xEDB88320** |
| **CRC-32C (Castagnoli)** | x³² + x²⁸ + x²⁷ + x²⁶ + x²⁵ + x²³ + x²² + x²⁰ + x¹⁹ + x¹⁸ + x¹⁴ + x¹³ + x¹¹ + x¹⁰ + x⁹ + x⁸ + x⁶ + 1 | (reflected) | 32 | 0x1EDC6F41 | **0x82F63B78** |

> **Ethernet uses REFLECTED algorithm** (LSB first) with initial value 0xFFFFFFFF and final XOR 0xFFFFFFFF.

---

## 🧮 CRC-32 Ethernet Implementation

```python
# Precomputed table for speed (256 entries)
def generate_crc32_table():
    poly = 0xEDB88320  # Reflected polynomial
    table = []
    for i in range(256):
        crc = i
        for _ in range(8):
            if crc & 1:
                crc = (crc >> 1) ^ poly
            else:
                crc >>= 1
        table.append(crc)
    return table

CRC32_TABLE = generate_crc32_table()

def crc32_ethernet(data: bytes) -> int:
    """IEEE 802.3 CRC-32 (reflected)"""
    crc = 0xFFFFFFFF
    for byte in data:
        crc = (crc >> 8) ^ CRC32_TABLE[(crc ^ byte) & 0xFF]
    return crc ^ 0xFFFFFFFF

# Test vector: b"123456789" → 0xCBF43926
test = b"123456789"
result = crc32_ethernet(test)
print(f"CRC-32 of '123456789': {result:08X}")  # Should be CBF43926
assert result == 0xCBF43926
```

---

## 🔬 Hardware CRC: Shift Register

```
                    ┌──────────────┐
     Data In ──────►│  XOR (MSB)   │────► Next stage
                    └──────┬───────┘
                           │
                    ┌──────▼──────┐
                    │   D-FF      │──► Feedback taps (per polynomial)
                    └─────────────┘
```

**For CRC-32 (Ethernet polynomial)**:
- 32 flip-flops
- Feedback taps at positions: 32, 26, 23, 22, 16, 12, 11, 10, 8, 7, 5, 4, 2, 1, 0
- Processes **1 bit per clock cycle** (serial)
- **Parallel CRC** processes 8/32/64 bits per cycle (used in high-speed NICs)

---

## 📊 Detection Capability Summary

| Error Pattern | Parity | Checksum | CRC-16 | CRC-32 |
|---------------|--------|----------|--------|--------|
| Single bit | ✅ | ✅ | ✅ | ✅ |
| Two bits | ❌ | Most | ✅ | ✅ |
| Three bits | ✅ | Many | Most | ✅ |
| Any odd count | ✅ | Most | ✅* | ✅* |
| Burst ≤ 8 | ❌ | ✅ | ✅ | ✅ |
| Burst ≤ 16 | ❌ | Most | ✅ | ✅ |
| Burst ≤ 32 | ❌ | Some | Most | ✅ |
| Burst = 33 | ❌ | ~50% | ~50% | ~50% |
| Burst > 33 | ❌ | ~0 | ~0 | 2⁻³² |

*If polynomial has (x+1) factor (all standard CRCs do)

---

## 🧪 Hands-On Exercises

### Exercise 1: Compute CRC by Hand
```
Message: 1011001
G(x) = x³ + x + 1 (1011)
Compute FCS and verify.
```

### Exercise 2: Checksum vs CRC
```python
def internet_checksum(data: bytes) -> int:
    """RFC 1071 Internet Checksum"""
    if len(data) % 2:
        data += b'\x00'
    s = sum(int.from_bytes(data[i:i+2], 'big') for i in range(0, len(data), 2))
    while s > 0xFFFF:
        s = (s & 0xFFFF) + (s >> 16)
    return ~s & 0xFFFF

# Find two different 4-byte sequences with same checksum
# Hint: Swap two 16-bit words
```

### Exercise 3: Wireshark CRC Analysis
1. Capture Ethernet traffic
2. Filter: `frame.checksum_bad == 1`
3. Observe: FCS errors, runt frames, giant frames
4. Note: Most NICs **strip FCS** before giving to OS — enable "FCS validation" in capture options

---

## 💡 Key Takeaways

| Concept | Insight |
|---------|---------|
| **Detection ≠ Correction** | CRC tells you "bad frame" not "which bits" |
| **Polynomial math in GF(2)** | XOR = addition/subtraction, no carries |
| **Standard polynomials** | Chosen for maximal detection properties |
| **Reflected vs Normal** | Bit order matters! Ethernet = reflected |
| **Initial/Final XOR** | 0xFFFFFFFF for Ethernet — detects leading/trailing zeros |
| **Hardware implementation** | Shift register with feedback taps = fast, deterministic |

---

---

## ✅ Self-Check

- [ ] Can compute even/odd parity for a byte
- [ ] Can compute Internet checksum for a header
- [ ] Understand GF(2) arithmetic: XOR = add/sub, AND = multiply
- [ ] Can perform polynomial long division for CRC (small example)
- [ ] Know why Ethernet CRC-32 uses reflected algorithm with 0xFFFFFFFF init/XOR
- [ ] Can explain what "burst error of length ≤ r" means for degree-r CRC

---

| Previous | Module Index | Next |
|----------|--------------|------|
| [01. Framing Methods](../01-framing-methods/README.md) | [Module 04: Data Link Layer](../README.md) | [03. Error Correction](../03-error-correction/README.md) |

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Physical Layer (Module 03)](../03-physical-layer/README.md) | Error | Physical error detection |
| [Transport Layer (Module 07)](../07-transport-layer/README.md) | Checksum | Transport checksums |


<div align="center">
**[⬆ Back to Top](#02-error-detection-crc)** | **[📖 Module Index](../README.md)** | **[← Previous](../01-framing-methods/README.md)** | **[Next →](../03-error-correction/README.md)**
</div>
