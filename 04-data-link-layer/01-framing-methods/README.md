[Home](../../README.md)
> [Module 04: Data Link Layer](../README.md)
> 01. Framing Methods

[← Previous Topic](../README.md)
[Module Index](../README.md)
[Next Topic →](../02-error-detection-crc/README.md)

---

# 01. Framing Methods

> **How does a receiver know where one frame ends and the next begins?**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| — | [Module 04: Data Link Layer](../README.md) | [02. Error Detection & CRC](../02-error-detection-crc/README.md) |

**Related Topics:**
- [Module 02: Encapsulation](../../02-encapsulation/README.md) — How frames carry packets
- [Module 03: Physical Layer Encoding](../../03-physical-layer/README.md#physical-layer-encoding) — Line codes that enable framing
- [12. PPP/HDLC Framing](../12-ppp-hdlc/README.md) — Byte stuffing in practice

---

## 🎯 Learning Objectives

- [ ] Explain why framing is necessary at the data link layer
- [ ] Compare and contrast the five main framing methods
- [ ] Calculate overhead for byte stuffing and bit stuffing
- [ ] Identify framing method from a frame capture

---

## 🤔 The Framing Problem

The physical layer delivers a **stream of bits**. The data link layer must delineate **frames** — discrete units with boundaries. Without framing, the receiver cannot distinguish:
- Frame headers from payload
- One frame from the next
- Valid data from noise

---

## 📋 Five Framing Methods

| Method | Mechanism | Overhead | Used In |
|--------|-----------|----------|---------|
| **Character Count** | Header includes frame length | 1–2 bytes | Legacy (DDCMP, X.25) |
| **Byte Stuffing** | Flag byte (0x7E), escape (0x7D) | Variable | PPP, HDLC |
| **Bit Stuffing** | Flag (01111110), insert 0 after 5 ones | Variable | Ethernet (preamble/SFD), CAN, USB |
| **Physical Layer Coding Violations** | Invalid line codes as delimiters | 0 | 802.3 (preamble), Fibre Channel |
| **Length Field** | Explicit length in header | 2 bytes | Ethernet II (EtherType ≤ 1500 = length) |

---

## 1. Character Count (Length Field)

The frame header starts with a byte (or two) indicating the total frame length.

```
┌─────────┬─────────────────────┐
│ Length  │   Payload + FCS     │
│  1-2 B  │   (Length - header) │
└─────────┴─────────────────────┘
```

**Problem**: If the count field is corrupted, the receiver loses sync completely — cannot find the next frame.

---

## 2. Byte Stuffing (Character-Oriented)

Used in **PPP (RFC 1662)** and **HDLC**. Frames are delimited by a special **flag byte** (0x7E = `01111110`).

### Rules:
| Original Byte | Transmitted As |
|---------------|----------------|
| 0x7E (Flag) | 0x7D 0x5E (Esc + Flag ⊕ 0x20) |
| 0x7D (Escape) | 0x7D 0x5D (Esc + Esc ⊕ 0x20) |
| Any other | Unchanged |

### Example:
```
Payload:    [0x12] [0x7E] [0x34] [0x7D] [0x56]
Transmitted: 0x12  0x7D 0x5E  0x34  0x7D 0x5D  0x56
                      ↑            ↑
                   Flag→Esc     Esc→Esc
```

### Overhead Calculation:
- Worst case: Every byte is 0x7E or 0x7D → **2× overhead**
- Typical: ~1–2% overhead

---

## 3. Bit Stuffing (Bit-Oriented)

Used in **Ethernet (preamble/SFD)**, **CAN bus**, **USB**, **HDLC (bit-synchronous)**.

### Flag Pattern: `01111110` (0x7E) — six 1s with 0s on both sides

### Rule:
> After **five consecutive 1 bits** in the data, the transmitter **inserts a 0 bit**. The receiver removes it.

### Example:
```
Data:       01111110111111110000
Stuffed:    011111010111110110000
                ↑        ↑
            Insert 0  Insert 0
```

### Why 5 Ones?
- Flag = `01111110` (six 1s)
- Stuffing ensures **six 1s never appear in data** → flag is unique
- Receiver: Sees five 1s → checks next bit. If 0 → stuffed (discard). If 1 → flag (frame boundary).

### Overhead:
- Worst case: All 1s → insert 0 after every 5 bits → **20% overhead**
- Typical random data: ~0.8% overhead

---

## 4. Physical Layer Coding Violations

Some physical layer encodings reserve **invalid code groups** for framing.

### Ethernet Preamble + SFD (802.3):
```
Preamble (7 bytes):  10101010 10101010 10101010 10101010 10101010 10101010 10101010
SFD (1 byte):        10101011
                         ↑
                    This "11" violates Manchester encoding (always 10 or 01 transitions)
```

### Fibre Channel (8b/10b):
- **K-symbols** (special control characters) = comma (K28.5) = `0011111010` / `1100000101`
- Used for: Frame delimiters, idle, ordered sets

---

## 5. Length Field in Header (Ethernet II)

Ethernet II uses the **Type/Length field** dual-purpose:
- **Value ≥ 0x0600** (1536): EtherType (protocol ID) — payload length inferred from physical layer
- **Value ≤ 0x05DC** (1500): Length of payload (IEEE 802.3 with LLC)

```
┌────────┬────────┬──────┬────────────────┬─────┐
│Dst MAC │Src MAC │Type/ │   Payload      │ FCS │
│  6 B   │  6 B   │Len   │   (46-1500)    │ 4 B │
└────────┴────────┴──────┴────────────────┴─────┘
```

---

## 📊 Comparison Summary

| Criterion | Char Count | Byte Stuffing | Bit Stuffing | Coding Violation | Length Field |
|-----------|------------|---------------|--------------|------------------|--------------|
| **Sync Recovery** | Poor | Good (flag) | Good (flag) | Excellent | Poor |
| **Overhead** | Fixed (1-2B) | Variable | Variable | 0 | Fixed (2B) |
| **Transparency** | No | Yes (escape) | Yes (stuff) | Yes | No |
| **Hardware Friendly** | Yes | Software | Hardware | Hardware | Yes |
| **Modern Usage** | Rare | PPP, HDLC | CAN, USB, 802.15.4 | Ethernet, FC | Ethernet II |

---

## 🧪 Hands-On: Byte Stuffing Implementation

```python
FLAG = 0x7E
ESC = 0x7D
ESC_MASK = 0x20

def byte_stuff(data: bytes) -> bytes:
    """PPP/HDLC byte stuffing"""
    result = bytearray([FLAG])
    for b in data:
        if b == FLAG:
            result.extend([ESC, FLAG ^ ESC_MASK])
        elif b == ESC:
            result.extend([ESC, ESC ^ ESC_MASK])
        else:
            result.append(b)
    result.append(FLAG)
    return bytes(result)

def byte_unstuff(stuffed: bytes) -> bytes:
    """Remove byte stuffing, validate flags"""
    if stuffed[0] != FLAG or stuffed[-1] != FLAG:
        raise ValueError("Missing flag delimiters")
    result = bytearray()
    i = 1
    while i < len(stuffed) - 1:
        if stuffed[i] == ESC:
            result.append(stuffed[i+1] ^ ESC_MASK)
            i += 2
        else:
            result.append(stuffed[i])
            i += 1
    return bytes(result)

# Test
original = b"Hello\x7EWorld\x7D!"
stuffed = byte_stuff(original)
unstuffed = byte_unstuff(stuffed)
assert original == unstuffed
print(f"Original:  {original.hex()}")
print(f"Stuffed:   {stuffed.hex()}")
print(f"Overhead:  {len(stuffed)/len(original)*100:.1f}%")
```

---

## 🧪 Hands-On: Bit Stuffing Implementation

```python
def bit_stuff(data: bytes) -> bytes:
    """HDLC/CAN bit stuffing: insert 0 after five 1s"""
    bits = ''.join(f'{b:08b}' for b in data)
    stuffed = []
    count = 0
    for bit in bits:
        stuffed.append(bit)
        if bit == '1':
            count += 1
            if count == 5:
                stuffed.append('0')  # Stuffed zero
                count = 0
        else:
            count = 0
    # Pad to byte boundary
    while len(stuffed) % 8 != 0:
        stuffed.append('0')
    return bytes(int(''.join(stuffed[i:i+8]), 2) for i in range(0, len(stuffed), 8))

def bit_unstuff(stuffed: bytes) -> bytes:
    """Remove stuffed zeros"""
    bits = ''.join(f'{b:08b}' for b in stuffed)
    result = []
    count = 0
    i = 0
    while i < len(bits):
        result.append(bits[i])
        if bits[i] == '1':
            count += 1
            if count == 5:
                i += 1  # Skip stuffed zero
                count = 0
        else:
            count = 0
        i += 1
    # Trim padding
    while len(result) % 8 != 0:
        result.pop()
    return bytes(int(''.join(result[i:i+8]), 2) for i in range(0, len(result), 8))

# Test
original = b"\xFF\xFF\x00"  # 11111111 11111111 00000000
stuffed = bit_stuff(original)
unstuffed = bit_unstuff(stuffed)
assert original == unstuffed
print(f"Original:  {original.hex()}")
print(f"Stuffed:   {stuffed.hex()}")
```

---

## 🔍 Wireshark Analysis Exercise

1. Capture **PPP** traffic (dial-up, VPN, serial)
   - Filter: `ppp`
   - Observe: Flag 0x7E, escaped 0x7D 0x5E/0x5D

2. Capture **Ethernet** preamble (requires special hardware)
   - Normal NICs strip preamble/SFD
   - Use: `tcpdump -e -xx` to see frame without preamble

3. **CAN bus** (SocketCAN):
   ```bash
   candump can0 -l | head -20
   # Observe bit stuffing in raw frames
   ```

---

## 💡 Key Takeaways

| Concept | Insight |
|---------|---------|
| **Framing = synchronization** | Receiver must find frame boundaries reliably |
| **Byte stuffing** | Character-oriented, software-friendly, PPP/HDLC |
| **Bit stuffing** | Bit-oriented, hardware-efficient, CAN/USB/Ethernet |
| **Coding violations** | Zero overhead, requires specific PHY encoding |
| **Length field** | Simple but fragile (corruption = loss of sync) |
| **Modern Ethernet** | Uses **preamble/SFD (coding violation)** + **length/type field** |

---

---

## ✅ Self-Check

- [ ] Can explain why character count framing is fragile
- [ ] Can manually byte-stuff/unstuff a given byte sequence
- [ ] Can manually bit-stuff/unstuff a given bit sequence
- [ ] Know which framing method each protocol uses: PPP, HDLC, Ethernet, CAN, USB
- [ ] Understand the flag pattern `01111110` and why 5 consecutive 1s triggers stuffing

---

| Previous | Module Index | Next |
|----------|--------------|------|
| — | [Module 04: Data Link Layer](../README.md) | [02. Error Detection & CRC](../02-error-detection-crc/README.md) |

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Physical Layer (Module 03)](../03-physical-layer/README.md) | Encoding | Line coding |
| [Network Layer (Module 05)](../05-network-layer/README.md) | Fragmentation | MTU vs frame size |


<div align="center">
**[⬆ Back to Top](#01-framing-methods)** | **[📖 Module Index](../README.md)** | **[← Previous](../README.md)** | **[Next →](../02-error-detection-crc/README.md)**
</div>
