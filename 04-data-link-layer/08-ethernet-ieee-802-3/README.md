[Home](../../README.md)
> [Module 04: Data Link Layer](../README.md)
> 08. Ethernet (IEEE 802.3)

[← Previous Topic](../07-mac-channelization/README.md)
[Module Index](../README.md)
[Next Topic →](../09-vlans-ieee-802-1q/README.md)

---

# 08. Ethernet (IEEE 802.3)

> **The dominant LAN technology — from 10 Mbps coax to 400 Gbps fiber**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [07. MAC Channelization](../07-mac-channelization/README.md) | [Module 04: Data Link Layer](../README.md) | [09. VLANs IEEE 802.1Q](../09-vlans-ieee-802-1q/README.md) |

**Related Topics:**
- [Module 03: Ethernet Physical Layer](../../03-physical-layer/README.md#ethernet-physical-layer) — 10BASE-T, 100BASE-TX, 1000BASE-T, 10GBASE-R
- [05. MAC Random Access](../05-mac-random-access/README.md#csma-cd) — CSMA/CD algorithm
- [04. Flow Control](../04-flow-control/README.md#ethernet-pause-frames-8023x) — PAUSE, PFC
- [10. Spanning Tree Protocol](../10-spanning-tree-protocol/README.md) — Loop prevention
- [11. Link Aggregation](../11-link-aggregation/README.md) — LACP, multi-link
- [14. Data Center Ethernet](../14-data-center-ethernet/README.md) — 25G/50G/100G/400G, FEC, DCB

---

## 🎯 Learning Objectives

- [ ] Trace the evolution: 10 Mbps coax → 400 Gbps fiber
- [ ] Decode Ethernet II vs IEEE 802.3 frames
- [ ] Identify every field in Ethernet header, VLAN tag, FCS
- [ ] Explain CSMA/CD, minimum frame size, slot time
- [ ] Understand full-duplex switching vs classic shared Ethernet
- [ ] Decode PAUSE and PFC frames

---

## 📜 Ethernet Evolution

| Generation | Standard | Year | Medium | Access | Key Innovation |
|------------|----------|------|--------|--------|----------------|
| **10 Mbps** | 802.3 (10BASE5) | 1983 | Thick coax | CSMA/CD | Original "Ethernet" |
| | 802.3a (10BASE2) | 1985 | Thin coax | CSMA/CD | Cheaper, easier install |
| | 802.3i (10BASE-T) | 1990 | UTP Cat3 | CSMA/CD (hub) | Star topology, twisted pair |
| **100 Mbps** | 802.3u (100BASE-TX) | 1995 | UTP Cat5 | CSMA/CD (hub) | 4B/5B, MLT-3 |
| **1 Gbps** | 802.3z (1000BASE-X) | 1998 | Fiber | Full-duplex | 8b/10b, no CSMA/CD |
| | 802.3ab (1000BASE-T) | 1999 | UTP Cat5e | Full-duplex | PAM-5, 4 pairs, DSP |
| **10 Gbps** | 802.3ae (10GBASE-R) | 2002 | Fiber | Full-duplex | 64b/66b, XAUI, LAN/WAN PHY |
| | 802.3an (10GBASE-T) | 2006 | UTP Cat6a | Full-duplex | LDPC, PAM-16, Tomlinson-Harashima |
| **25/50 Gbps** | 802.3by/cd | 2016/2018 | Fiber/Copper | Full-duplex | RS-FEC, 25G lanes |
| **100 Gbps** | 802.3bm/ba/cd | 2015/2017 | Fiber | Full-duplex | 4×25G or 10×10G, CAUI |
| **200/400 Gbps** | 802.3bs/ck | 2017/2022 | Fiber | Full-duplex | 8×25G/16×25G, PAM4, FEC |

> **Key Transition**: 1 Gbps and above = **Full-duplex only**, **no CSMA/CD**, **switch-based**.

---

## 📋 Frame Formats

### Ethernet II (DIX) — Most Common
```
┌────────┬────────┬──────┬────────────────┬─────┐
│Dst MAC │Src MAC │Type  │   Payload      │ FCS │
│  6 B   │  6 B   │ 2 B  │   46-1500 B    │ 4 B │
└────────┴────────┴──────┴────────────────┴─────┘
       ←────────────── 64-1518 bytes ─────────────→
```

| Field | Size | Description |
|-------|------|-------------|
| **Dst MAC** | 6 B | Destination address (unicast/multicast/broadcast) |
| **Src MAC** | 6 B | Source address (always unicast) |
| **Type** | 2 B | **EtherType ≥ 0x0600**: Protocol ID (0x0800=IPv4, 0x86DD=IPv6, 0x0806=ARP, 0x8100=VLAN) |
| **Payload** | 46-1500 B | Upper-layer packet (padded to min 46 bytes) |
| **FCS** | 4 B | CRC-32 (IEEE 802.3 polynomial) |

### IEEE 802.3 with LLC/SNAP
```
┌────────┬────────┬─────┬─────┬─────┬─────┬─────┬────────────┬─────┐
│Dst MAC │Src MAC │Len  │DSAP │SSAP │Ctrl │OUI  │PID (EtherType)│ FCS │
│  6 B   │  6 B   │ 2 B │ 1 B │ 1 B │ 1 B │ 3 B │    2 B      │ 4 B │
└────────┴────────┴─────┴─────┴─────┴─────┴─────┴────────────┴─────┘
  Len ≤ 1500 (0x05DC)
  DSAP/SSAP = 0xAA → SNAP follows
  OUI = 0x000000 → EtherType in PID
```

### VLAN Tagging (IEEE 802.1Q)
```
┌────────┬────────┬────────────┬──────┬────────────────┬─────┐
│Dst MAC │Src MAC │   TAG      │Type  │   Payload      │ FCS │
│  6 B   │  6 B   │    4 B     │ 2 B  │   46-1500 B    │ 4 B │
└────────┴────────┴────────────┴──────┴────────────────┴─────┘
                     TAG: TPID(0x8100) + TCI
                     TCI: PCP(3) | CFI/DEI(1) | VID(12)
```

### Double Tag (QinQ, 802.1ad)
```
┌────────┬────────┬──────────┬──────────┬──────┬────────────────┬─────┐
│Dst MAC │Src MAC │  OUTER   │  INNER   │Type  │   Payload      │ FCS │
│  6 B   │  6 B   │  4 B     │  4 B     │ 2 B  │   46-1500 B    │ 4 B │
└────────┴────────┴──────────┴──────────┴──────┴────────────────┴─────┘
  OUTER: TPID=0x88A8 (S-TAG)  INNER: TPID=0x8100 (C-TAG)
```

---

## 🔧 Preamble + SFD (Physical Layer Framing)

```
┌─────────────────────────────────────────────────────────────┐
│ PREAMBLE (7 bytes)          │ SFD (1 byte)                 │
├─────────────────────────────┼──────────────────────────────┤
│ 10101010 10101010 ... (7×)  │ 10101011                     │
│ = 0x55 0x55 0x55 0x55       │ = 0xD5                       │
│ 0x55 0x55 0x55              │                              │
└─────────────────────────────┴──────────────────────────────┘
  56 bits clock recovery        8 bits frame delimiter
  (Manchester: 10/01 transitions)   (ends with 11 = coding violation)
```

**Total**: 8 bytes = 64 bits at line rate
- **Not part of frame** (stripped by PHY)
- **Not included in FCS calculation**

---

## 📍 MAC Addressing (EUI-48)

```
┌──────────────────────────────────────────────────────────────┐
│ 48 BITS                                                      │
├──────────────────────┬────────────────────────────────────────┤
│      OUI (24)        │       Extension ID (24)               │
│   (Vendor assigned)  │       (Vendor assigned)               │
├──────────────────────┼──────────────┬────────────────────────┤
│                      │  Bit 1 (I/G) │  Bit 2 (U/L)           │
│                      │  0=Individual│  0=Universal (OUI)     │
│                      │  1=Group     │  1=Local (Admin)       │
└──────────────────────┴──────────────┴────────────────────────┘
```

| Type | I/G | U/L | Example | Range |
|------|-----|-----|---------|-------|
| **Unicast** | 0 | 0 | 00:1A:2B:3C:4D:5E | Global |
| **Multicast** | 1 | 0 | 01:00:5E:xx:xx:xx (IPv4), 33:33:xx:xx:xx:xx (IPv6) | Global |
| **Broadcast** | 1 | 0 | FF:FF:FF:FF:FF:FF | All |
| **Local Unicast** | 0 | 1 | 02:00:00:xx:xx:xx | Local |
| **Local Multicast** | 1 | 1 | 03:xx:xx:xx:xx:xx | Local |

---

## ⚡ CSMA/CD Algorithm (Classic Ethernet)

### Minimum Frame Size Requirement:
```
Round-trip time (2τ) ≤ Frame transmission time
Min Frame = 2 × τ_max × Bandwidth
```

| Speed | Max Distance | τ_max | Min Frame (bits) | Min Frame (bytes) |
|-------|--------------|-------|------------------|-------------------|
| 10 Mbps | 2500 m (10BASE5) | 25.6 µs | 512 | **64** |
| 100 Mbps | 200 m (100BASE-TX) | 2.1 µs | 512 | **64** |
| 1 Gbps | 100 m (1000BASE-T) | 0.5 µs | 512 → **4096** (carrier extension) | **512** |

> **Gigabit Ethernet**: Uses **Carrier Extension** (pad to 512 bytes) + **Frame Bursting** to maintain efficiency.

### Slot Time:
- **512 bit times** = 51.2 µs @ 10 Mbps, 5.12 µs @ 100 Mbps, 0.512 µs @ 1 Gbps
- **Collision domain diameter** limited by slot time

### Binary Exponential Backoff:
```
After n collisions (n=1..10):
  k = random(0, 2^n - 1)
  Wait = k × Slot_Time

After 16 collisions → Drop frame
```

---

## 🔄 Full-Duplex Switched Ethernet

```
Modern Network:
  PC ───┐
        ├──► [SWITCH] ──► Server
  PC ───┤
        ├──► [SWITCH] ──► Router
  PC ───┘
  
Each link: Point-to-point, Full-duplex
- No collisions possible (dedicated RX/TX)
- CSMA/CD **DISABLED**
- Each port = separate collision domain (size = 0)
- Switch learns MACs → Forwarding table
```

### Switch Learning Algorithm:
```python
def on_frame_received(frame, input_port):
    # Learn
    mac_table[frame.src_mac] = (input_port, current_time)
    
    # Forward
    if frame.dst_mac in mac_table:
        out_port = mac_table[frame.dst_mac].port
        if out_port != input_port:
            forward(frame, out_port)
        # else: filter (same segment)
    else:
        flood(frame, all_ports_except_input)
```

---

## 🛑 Flow Control: PAUSE Frames (802.3x)

### PAUSE Frame:
```
Dst MAC: 01:80:C2:00:00:01 (Reserved multicast — not forwarded by bridges)
Src MAC: Sender's MAC
Type:    0x8808 (Control)
Opcode:  0x0001 (PAUSE)
Pause:   0-65535 (512-bit time units)
FCS:     CRC-32
```

| Speed | Pause Quantum | Max Pause (65535) |
|-------|---------------|-------------------|
| 100 Mbps | 51.2 µs | 3.35 s |
| 1 Gbps | 5.12 µs | 335 ms |
| 10 Gbps | 0.512 µs | 33.5 ms |

### Priority-based Flow Control (PFC, 802.1Qbb)
- **8 independent pause timers** (one per PCP 0-7)
- Opcode: 0x0101
- Used for **lossless Ethernet** (RoCE, FCoE, NVMe-oF)

---

## 📊 Ethernet Speeds & Encoding Summary

| Speed | Standard | Encoding | Line Rate | Media | Reach |
|-------|----------|----------|-----------|-------|-------|
| **10M** | 10BASE-T | Manchester | 10 MBd | Cat3 | 100 m |
| **100M** | 100BASE-TX | 4B/5B + MLT-3 | 125 MBd | Cat5 | 100 m |
| **1G** | 1000BASE-T | 8b/10b (PAM-5) | 125 MBd × 4 | Cat5e | 100 m |
| **1G** | 1000BASE-X | 8b/10b | 1.25 GBd | Fiber | 550 m - 70 km |
| **10G** | 10GBASE-R | 64b/66b | 10.3125 GBd | Fiber | 300 m - 40 km |
| **10G** | 10GBASE-T | 64b/66b + PAM-16 + LDPC | 800 MBd × 4 | Cat6a | 100 m |
| **25G** | 25GBASE-R | 64b/66b + RS-FEC | 25.78 GBd | Fiber | 100 m - 10 km |
| **100G** | 100GBASE-R4 | 64b/66b + RS-FEC | 4×25.78 GBd | Fiber | 100 m - 40 km |
| **400G** | 400GBASE-R8 | 64b/66b + RS-FEC + PAM4 | 8×26.56 GBd | Fiber | 100 m - 40 km |

---

## 🧪 Hands-On: Ethernet Frame Parser

```python
import struct

def parse_ethernet_frame(frame: bytes):
    """Parse Ethernet II / 802.1Q frame"""
    if len(frame) < 14:
        return None
    
    dst_mac = frame[0:6]
    src_mac = frame[6:12]
    ethertype = struct.unpack('>H', frame[12:14])[0]
    offset = 14
    vlans = []
    
    # Handle VLAN tags (QinQ)
    while ethertype in (0x8100, 0x88A8, 0x9100, 0x9200):
        tci = struct.unpack('>H', frame[offset:offset+2])[0]
        pcp = (tci >> 13) & 0x7
        dei = (tci >> 12) & 0x1
        vid = tci & 0xFFF
        vlans.append({'tpid': ethertype, 'pcp': pcp, 'dei': dei, 'vid': vid})
        offset += 4
        ethertype = struct.unpack('>H', frame[offset:offset+2])[0]
        offset += 2
    
    payload = frame[offset:-4] if len(frame) >= offset + 4 else frame[offset:]
    fcs = frame[-4:] if len(frame) >= 4 else b''
    
    return {
        'dst_mac': ':'.join(f'{b:02x}' for b in dst_mac),
        'src_mac': ':'.join(f'{b:02x}' for b in src_mac),
        'ethertype': ethertype,
        'vlans': vlans,
        'payload': payload,
        'fcs': fcs.hex(),
        'payload_len': len(payload)
    }

# Test with VLAN tag
frame = (
    b'\x00\x11\x22\x33\x44\x55'  # Dst MAC
    b'\x66\x77\x88\x99\xaa\xbb'  # Src MAC
    b'\x81\x00'                   # TPID (VLAN)
    b'\x10\x00'                   # TCI (PCP=2, DEI=0, VID=0)
    b'\x08\x00'                   # EtherType (IPv4)
    b'\x45\x00\x00\x28...'        # IPv4 packet
    b'\x00\x00\x00\x00'           # FCS (placeholder)
)

parsed = parse_ethernet_frame(frame)
print(parsed)
```

---

## 💡 Key Takeaways

| Concept | Insight |
|---------|---------|
| **Ethernet II vs 802.3** | Type ≥ 1536 = EtherType; ≤ 1500 = Length + LLC |
| **VLAN Tag** | 4 bytes: TPID(0x8100) + TCI(PCP,DEI,VID) |
| **QinQ** | Double tag: 0x88A8 (S-TAG) + 0x8100 (C-TAG) |
| **CSMA/CD** | Only legacy half-duplex; min frame 64B enforced by slot time |
| **Full-Duplex** | No collisions, no CSMA/CD, switch learns MACs |
| **PAUSE/PFC** | Link-level flow control; PFC = per-priority for lossless |
| **Encoding Evolution** | Manchester → 4B/5B → 8b/10b → 64b/66b + PAM4 + FEC |

---

---

## ✅ Self-Check

- [ ] Can decode Ethernet II, 802.3+LLC, 802.1Q, QinQ frames
- [ ] Know common EtherTypes: 0x0800, 0x86DD, 0x0806, 0x8100, 0x8808, 0x8847/0x8848
- [ ] Understand min frame size = 2 × τ × bandwidth
- [ ] Can explain carrier extension and frame bursting (1G)
- [ ] Know PAUSE frame format and PFC difference
- [ ] Can identify encoding for each Ethernet speed

---

| Previous | Module Index | Next |
|----------|--------------|------|
| [07. MAC Channelization](../07-mac-channelization/README.md) | [Module 04: Data Link Layer](../README.md) | [09. VLANs IEEE 802.1Q](../09-vlans-ieee-802-1q/README.md) |

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Physical Layer (Module 03)](../03-physical-layer/README.md) | Ethernet Physical | PHY evolution |
| [Network Devices (Module 11)](../11-network-devices-and-infrastructure/README.md) | Switch | Switch forwarding |


<div align="center">
**[⬆ Back to Top](#08-ethernet-ieee-8023)** | **[📖 Module Index](../README.md)** | **[← Previous](../07-mac-channelization/README.md)** | **[Next →](../09-vlans-ieee-802-1q/README.md)**
</div>
