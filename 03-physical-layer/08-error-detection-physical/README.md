# 03.8 Error Detection at Physical Layer

> **"The physical layer detects errors it cannot correct — it passes suspects up."**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [03.7 Modulation](../07-modulation/README.md) | [Module 03: Physical Layer](../README.md) | [03.9 Synchronization & Clock Recovery](../09-synchronization-clock-recovery/README.md) |

---

## 🎯 Learning Objectives

- [ ] Distinguish physical-layer vs data-link-layer error detection
- [ ] Understand line coding violations as error detection
- [ ] Explain running disparity, invalid codes, sync loss
- [ ] Describe FEC at physical layer (Reed-Solomon, LDPC, KP4)
- [ ] Relate physical errors to BER, FER, and higher-layer recovery

---

## 📖 Physical vs Data Link Layer Error Detection

```mermaid
graph TD
    A[Error Detection Layers] --> B[Physical Layer (L1)]
    A --> C[Data Link Layer (L2)]
    
    B --> B1[Line coding violations]
    B --> B2[Invalid code words]
    B --> B3[Running disparity errors]
    B --> B4[Loss of sync / alignment]
    B --> B5[FEC decoding failures]
    
    C --> C1[CRC (Frame Check Sequence)]
    C --> C2[Checksum (IP, TCP, UDP)]
    C --> C3[LRC (Longitudinal Redundancy)]
    
    style A fill:#e3f2fd
    style B fill:#fff3e0
    style C fill:#e8f5e9
```

| Aspect | Physical Layer (L1) | Data Link Layer (L2) |
|--------|---------------------|----------------------|
| **Scope** | Per symbol / code word | Per frame |
| **Mechanism** | Coding constraints, FEC | CRC, checksum |
| **Action** | Flag, request retransmit (rare), pass up | Discard, request retransmit (ARQ) |
| **Latency** | Nanoseconds | Microseconds-milliseconds |
| **Overhead** | Built into encoding | Explicit trailer (FCS) |

---

## 🔍 Line Coding Violations

### NRZ Violations
- **No inherent detection** — long runs look valid
- **Relies on higher layers** or **scrambling** for transition density

### Manchester Violations
- **Every bit has transition** at center
- **Missing transition** = error (or idle)
- **Transition at wrong time** = error

### 4B/5B Violations (100BASE-TX)

| Valid Data Codes | 16 (4-bit data → 5-bit code) |
| Valid Control Codes | Idle (I), Start (J/K), End (T/R) |
| **Invalid 5-bit patterns** | 32 - 16 - 4 = 12 patterns = **ERROR** |

```mermaid
graph LR
    subgraph FOURB5B[4B/5B Error Detection]
        V[Valid 5b Codes] --> V1[16 Data + 4 Control = 20]
        I[Invalid 5b Codes] --> I1[12 patterns]
        R[Receiver] --> R1[See invalid 5b?]
        R1 --> R2[Set Error Flag]
        R2 --> R3[Pass to PCS/MAC]
    end
    
    style FOURB5B fill:#e8f5e9
```

### 8b/10b Violations (GbE, PCIe, SATA, USB 3.0)

| Category | Count |
|----------|-------|
| Valid data codes (D.x.y) | 256 |
| Valid control codes (K.x.y) | 12 |
| **Total valid** | **268** |
| **Invalid 10b patterns** | **1024 - 268 = 756** |

**Running Disparity (RD) Errors:**
- Tracks difference between 1s and 0s transmitted
- **RD violation** = code word doesn't match required disparity
- Detected **per code word** (not just per bit)

```mermaid
graph LR
    subgraph EIGHTB10B[8b/10b Error Detection]
        RD[Running Disparity] --> RD1[+1: more 1s sent]
        RD --> RD2[-1: more 0s sent]
        CODE[10b Code Word] --> CODE1[Has disparity +1 or -1 or 0]
        CHECK[Receiver] --> CHECK1[Decode 10b → 8b]
        CHECK1 --> CHECK2[Check RD matches expected]
        CHECK2 -->|Mismatch| ERR[RD Error Flag]
    end
    
    style EIGHTB10B fill:#e8f5e9
```

### 64b/66b Violations (10GbE+, PCIe 3.0+)

- **Sync bits**: `10` (data) or `01` (control) every 66 bits
- **Invalid sync bits** = `00` or `11` → **block sync loss**
- **No per-code-word validation** — statistical
- **Scrambler** ensures transition density
- **Errors detected at higher layer** (CRC) or by **FEC**

```mermaid
graph LR
    subgraph SIXTYFOUR[64b/66b Sync Detection]
        BLOCK[66-bit Block] --> S1[Sync Bits: 10 or 01]
        S1 --> S2[Valid: 10 (data) or 01 (ctrl)]
        S1 --> S3[Invalid: 00 or 11]
        S3 --> S4[Block Sync Error]
        S4 --> S5[Re-sync State Machine]
    end
    
    style SIXTYFOUR fill:#fff3e0
```

---

## 📊 PAM4 Error Detection (50G/100G/200G/400G Ethernet)

| Level | Mechanism |
|-------|-----------|
| **Symbol errors** | Slicer decisions at 3 thresholds |
| **FEC** | RS-FEC (544,514) or KP4 (RS(544,514) + Fire Code) |
| **FEC decoding failure** | Uncorrectable → flag to PCS |
| **BER monitoring** | Pre-FEC BER, post-FEC BER counters |

### FEC in High-Speed Ethernet

| FEC Type | Code | Overhead | Correction | Standard |
|----------|------|----------|------------|----------|
| **Fire Code** | FC(2112,2080) | ~1.5% | Single burst ≤ 11 bits | 10GBASE-R (optional) |
| **RS-FEC** | RS(544,514) | ~5.8% | 15 symbols (10b each) | 25G/50G/100G/200G |
| **KP4 FEC** | RS(544,514) + Fire | ~7% | 15 symbols + burst | 100G/200G/400G (Clause 91/119) |
| **RS(528,514)** | RS(528,514) | ~2.7% | 7 symbols | 400GBASE-R (Clause 134) |
| **Concatenated** | RS + LDPC | Variable | High | Coherent optical (OpenZR+) |

---

## 📈 Physical Layer Error Metrics

| Metric | Symbol | Typical Target | Meaning |
|--------|--------|----------------|---------|
| **Bit Error Rate** | BER | 10⁻¹² (pre-FEC) | Raw bit errors |
| **Symbol Error Rate** | SER | 10⁻⁴ - 10⁻⁶ | For multi-level (PAM4) |
| **Frame Error Rate** | FER | 10⁻⁶ - 10⁻⁹ | Frames with ≥1 error |
| **Block Error Rate** | BLER | 10⁻² - 10⁻⁵ | FEC blocks uncorrectable |
| **Pre-FEC BER** | — | < 10⁻⁴ (KP4) | Before FEC correction |
| **Post-FEC BER** | — | < 10⁻¹⁵ | After FEC (effectively error-free) |

---

## 🔗 Error Propagation to Higher Layers

```mermaid
graph TD
    PHY[Physical Layer] --> PCS[PCS: Physical Coding Sublayer]
    PCS --> MAC[MAC: Media Access Control]
    MAC --> LLC[LLC / Upper Layers]
    
    PHY --> PHY1[Invalid code / RD error / FEC fail]
    PHY1 --> PCS2[PCS: Set error flag in frame]
    PCS2 --> MAC3[MAC: Receive frame with error flag]
    MAC3 --> MAC4[MAC: Drop frame (no FCS check needed)]
    MAC4 --> MAC5[Stats: CRC errors, alignment errors]
    
    PHY --> PHY6[No error detected]
    PHY6 --> PCS7[PCS: Normal frame]
    PCS7 --> MAC8[MAC: FCS check]
    MAC8 -->|FCS OK| MAC9[Pass up]
    MAC8 -->|FCS Bad| MAC10[Drop + stats]
    
    style PHY fill:#fff3e0
    style PCS fill:#fce4ec
    style MAC fill:#e8f5e9
```

---

## 🔧 Physical Layer Error Handling by Standard

### Ethernet (IEEE 802.3)

| Speed | PCS | Error Detection | FEC |
|-------|-----|-----------------|-----|
| 10BASE-T | Manchester | Transition violation | None |
| 100BASE-TX | 4B/5B | Invalid 5b, RD (in 8b/10b variant) | None |
| 1000BASE-T | 8b/10b (4D) | Invalid 10b, RD violation | None |
| 10GBASE-R | 64b/66b | Sync bits, scrambler | Optional Fire Code |
| 25G/50G/100G/200G | 64b/66b | Sync bits | RS-FEC (mandatory) |
| 400G | 64b/66b | Sync bits | RS-FEC / KP4 (mandatory) |

### PCIe

| Gen | Encoding | Error Detection |
|-----|----------|-----------------|
| 1.0/2.0 | 8b/10b | Invalid 10b, RD error |
| 3.0/4.0 | 128b/130b | Sync bits, scrambler |
| 5.0/6.0 | 128b/130b + FEC | Sync bits, FEC (CRC) |

### Fibre Channel

| Speed | Encoding | Error Detection |
|-------|----------|-----------------|
| 1/2/4/8 GFC | 8b/10b | Invalid 10b, RD error |
| 16/32 GFC | 64b/66b | Sync bits |
| 64/128 GFC | 256b/257b | Sync bits, FEC |

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Encoding Schemes** | [03.3](../03-encoding-schemes/README.md) | Line codes define violation rules |
| **Modulation** | [03.7](../07-modulation/README.md) | Symbol errors from modulation impairments |
| **Synchronization** | [03.9](../09-synchronization-clock-recovery/README.md) | Sync loss = burst errors |
| **Data Link Layer** | [Module 04](../04-data-link-layer/README.md) | CRC, ARQ handle what PHY misses |
| **Ethernet Physical** | [03.10](../10-ethernet-physical-evolution/README.md) | Each speed has specific error detection |
| **Fiber/Coherent** | [03.11](../11-fiber-optics-deep-dive/README.md) | High overhead FEC, BER monitoring |

---

## 🧪 Hands-On: 8b/10b Running Disparity Check

```python
# 8b/10b running disparity simulation
# Simplified: just track disparity of 10b codes

# 8b/10b code table (subset)
# D.x.y codes: data
# K.x.y codes: control
# Each has two versions: RD+ and RD-

# Simplified disparity calculation for a 10b code
def disparity_10b(code_10b):
    """Return +1, -1, or 0 for 10-bit code"""
    ones = bin(code_10b).count('1')
    zeros = 10 - ones
    if ones > zeros:
        return 1
    elif zeros > ones:
        return -1
    return 0

# Simulate transmitter
running_disparity = -1  # Start negative

def transmit_8b10b(data_8b, control=False):
    global running_disparity
    # In real implementation: lookup table for D.x.y or K.x.y
    # with two variants per code (RD+ and RD-)
    # Here: simplified - just use data as lower 8 bits, add 2 parity bits
    code_10b = (data_8b << 2) | 0b10  # dummy
    
    d = disparity_10b(code_10b)
    # Choose variant that balances RD
    if running_disparity > 0 and d > 0:
        # Would increase positive disparity - use negative variant
        code_10b = code_10b ^ 0x3FF  # invert (simplified)
        d = -d
    elif running_disparity < 0 and d < 0:
        code_10b = code_10b ^ 0x3FF
        d = -d
    
    running_disparity += d
    return code_10b, running_disparity

# Receiver checks RD
def receive_8b10b(code_10b, expected_rd):
    d = disparity_10b(code_10b)
    rd_error = (d != expected_rd)
    return rd_error, d

# Test
print("8b/10b Running Disparity Simulation")
test_data = [0x00, 0xFF, 0x55, 0xAA, 0x78, 0xBC] * 10
for d in test_data:
    code, rd = transmit_8b10b(d)
    err, _ = receive_8b10b(code, rd)
    if err:
        print(f"RD ERROR at data {d:02x}!")

print(f"Final running disparity: {rd}")
```

---

## 📋 Summary Checklist

- [ ] Physical layer detects: invalid codes, RD errors, sync loss, FEC failures
- [ ] 4B/5B: 12 invalid 5b patterns detectable
- [ ] 8b/10b: 756 invalid 10b patterns + RD checking per code word
- [ ] 64b/66b: sync bit errors (`00`, `11`), statistical, relies on FEC/CRC
- [ ] PAM4: relies on FEC (RS-FEC, KP4); pre-FEC BER monitored
- [ ] Errors flagged to PCS → MAC drops frame or higher layer handles
- [ ] Physical layer **does not correct** (except FEC); detects and passes up
- [ ] Pre-FEC BER < 10⁻⁴ target for KP4; post-FEC BER < 10⁻¹⁵

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| IEEE 802.3 Clause 36 (8b/10b), 49 (64b/66b), 91 (RS-FEC), 119 (KP4) | Standard | Ethernet error detection |
| *Digital Communications* (Proakis) | Textbook | Coding theory, error detection |
| PCIe Spec 3.0/4.0/5.0/6.0 | Standard | 128b/130b, FEC |
| OIF-400ZR | Standard | Coherent FEC, BER monitoring |

---

> **"Physical layer errors are the canary in the coal mine — they reveal channel health before frames start dying."** — *Next: [Synchronization & Clock Recovery](../09-synchronization-clock-recovery/README.md)*