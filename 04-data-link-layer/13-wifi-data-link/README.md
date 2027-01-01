[Home](../../README.md)
> [Module 04: Data Link Layer](../README.md)
> 13. Wi-Fi Data Link (IEEE 802.11 MAC)

[← Previous Topic](../12-ppp-hdlc/README.md)
[Module Index](../README.md)
[Next Topic →](../14-data-center-ethernet/README.md)

---

# 13. Wi-Fi Data Link (IEEE 802.11 MAC)

> **Wireless MAC — CSMA/CA, RTS/CTS, Block ACK, AMPDU, QoS, and Modern 802.11ax/be Features**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [12. PPP/HDLC](../12-ppp-hdlc/README.md) | [Module 04: Data Link Layer](../README.md) | [14. Data Center Ethernet](../14-data-center-ethernet/README.md) |

**Related Topics:**
- [Module 03: Wireless Physical Layer](../../03-physical-layer/README.md#wireless-physical-layer) — OFDM, OFDMA, MIMO
- [Module 10: Wireless Physical Layer](../../10-wireless-physical-layer/README.md) — 802.11ax/be PHY
- [05. MAC Random Access](../05-mac-random-access/README.md#csma-ca-collision-avoidance) — CSMA/CA fundamentals
- [14. Data Center Ethernet](../14-data-center-ethernet/README.md) — QoS, low latency parallels

---

## 🎯 Learning Objectives

- [ ] Explain why Wi-Fi uses CSMA/CA instead of CSMA/CD
- [ ] Decode 802.11 data frame: 4 addresses, Sequence Control, QoS, HT/VHT/HE
- [ ] Understand RTS/CTS, CTS-to-Self, NAV (Virtual Carrier Sense)
- [ ] Describe Block ACK, AMPDU/AMSDU aggregation
- [ ] Understand QoS: WMM/EDCA (4 Access Categories), TXOP
- [ ] Explain 802.11ax (HE) features: OFDMA, MU-MIMO, BSS Coloring, TWT
- [ ] Describe 802.11be (EHT) features: MLO, 320 MHz, 4K-QAM

---

## 🤔 Why Not CSMA/CD?

| Reason | Explanation |
|--------|-------------|
| **Half-Duplex Radio** | Cannot transmit and listen simultaneously (own signal drowns out others) |
| **Hidden Node** | A hears B, B hears C, A cannot hear C → A and C collide at B |
| **Exposed Node** | B hears A, C hears B → C defers unnecessarily when A→B |
| **Variable Range** | Signal strength varies 100+ dB — collision "signal" buried |
| **No Collision Detection** | Fundamental physical limitation |

**Solution**: **CSMA/CA** — Avoid collisions instead of detecting them.

---

## 📋 802.11 MAC Frame (Data Frame)

```
┌────────┬─────┬─────┬──────┬──────┬──────┬──────┬────────────┬─────┐
│Frame Ct│Dur/ │Addr1│Addr2 │Addr3 │Seq Ct│Addr4 │   Payload  │ FCS │
│  2 B   │ ID  │ 6 B │ 6 B  │ 6 B  │ 2 B  │ 6 B  │  0-2312 B  │ 4 B │
└────────┴─────┴─────┴──────┴──────┴──────┴──────┴────────────┴─────┘
```

### Frame Control (2 bytes):
```
Bits:  15-14  13-12  11-8   7     6      5      4      3       2      1       0
      ┌──────┬──────┬──────┬─────┬──────┬──────┬──────┬───────┬──────┬───────┐
      │Protocol│ Type │ Subtype│To DS│From DS│More Frag│Retry │Pwr Mgmt│More Data│Protected│Order
      │  00   │ 00/01│        │     │      │       │       │       │        │         │
      └──────┴──────┴──────┴─────┴──────┴──────┴──────┴───────┴──────┴───────┘
        Version    Type/Subtype        Flags
```

| Type | Value | Subtypes (Data) |
|------|-------|-----------------|
| **Management** | 00 | Beacon, Probe Req/Resp, Auth, Assoc, Action |
| **Control** | 01 | RTS, CTS, ACK, BlockAckReq/Resp, PS-Poll |
| **Data** | 10 | Data, Null, QoS Data, QoS Null |
| **Extension** | 11 | DMG, VHT, HE, EHT variants |

### Address Fields (To DS / From DS):

| To DS | From DS | Addr1 (RA) | Addr2 (TA) | Addr3 | Addr4 | Scenario |
|-------|---------|------------|------------|-------|-------|----------|
| 0 | 0 | **DA** | **SA** | BSSID | — | **IBSS (Ad-hoc)** |
| 0 | 1 | **DA** | **BSSID** | **SA** | — | **AP → Station** |
| 1 | 0 | **BSSID** | **SA** | **DA** | — | **Station → AP** |
| 1 | 1 | **RA** | **TA** | **DA** | **SA** | **WDS / Mesh** |

> **DA** = Destination Address, **SA** = Source Address, **RA** = Receiver Address, **TA** = Transmitter Address, **BSSID** = AP MAC

### Sequence Control (2 bytes):
```
┌────────────────────┬───────────┐
│ Fragment Number(4) │ Sequence  │
│                    │ Number(12)│
└────────────────────┴───────────┘
```
- **Sequence Number**: Increments per MSDU (not fragment) — Detects duplicates
- **Fragment Number**: 0 to 15 — For fragmented MSDUs

### QoS Control (2 bytes) — Present in QoS Data frames:
```
┌───────────────┬──────────────┬────────────┐
│ TID (4)       │ EOSP (1)     │ Ack Policy │
│ Access Cat.   │ End of SP    │ (2 bits)   │
└───────────────┴──────────────┴────────────┘
```
- **TID** (Traffic ID) 0-7 → Maps to Access Category
- **Ack Policy**: 0=Normal ACK, 1=No ACK, 2=No Explicit ACK (BlockAck), 3=Reserved

---

## 🔄 CSMA/CA with DCF (Distributed Coordination Function)

### Interframe Spaces (IFS):
| IFS | Duration (µs) | Priority | Usage |
|-----|---------------|----------|-------|
| **SIFS** | 10 (a/g/n/ac/ax) | Highest | ACK, CTS, BlockAck, MPDU in AMPDU |
| **PIFS** | SIFS + 1 slot | High | PCF (rare) |
| **DIFS** | SIFS + 2 slots | Normal | Data, Management |
| **EIFS** | Longer | Lowest | After error/corrupt frame |
| **AIFS** | SIFS + AIFSN×slot | Per AC | EDCA (802.11e) |

### Backoff Procedure (DCF):
```
1. Wait DIFS (or AIFS for EDCA)
2. If medium idle → Choose random backoff ∈ [0, CW-1]
3. Decrement backoff counter each idle slot time
4. If busy → Pause counter, wait DIFS + idle, resume
5. When counter = 0 → Transmit
6. Wait SIFS for ACK
7. ACK received → Success, CW = CW_min
8. No ACK → Collision assumed, CW = min(2×CW, CW_max), Retry (up to 7/4)
```

### Contention Window (CW):
| PHY | CW_min | CW_max | Slot Time |
|-----|--------|--------|-----------|
| 802.11b | 31 | 1023 | 20 µs |
| 802.11a/g/n/ac | 15 | 1023 | 9 µs |
| 802.11ax (HE) | 15 | 1023 | 9 µs (or 9/18/36 for OFDMA) |

---

## 🛡️ RTS/CTS & CTS-to-Self

### RTS/CTS (Request to Send / Clear to Send):
```
Sender (A)              Receiver (B)              Hidden (C)
  │                        │                        │
  ├── RTS ───────────────►│                        │
  │  (Duration: X µs)     │                        │
  │                        │                        │
  │◄── CTS ───────────────┤                        │
  │  (Duration: X µs)     │                        │
  │                        │                        │
  ├── DATA ──────────────►│                        │
  │                        │                        │
  │◄── ACK ───────────────┤                        │
  │                        │                        │
  NAV at C = X µs         NAV at C = X µs          │
  (Defers for X)          (Defers for X)           │
```

### CTS-to-Self (Protection):
- **Sender transmits CTS to itself** — Sets NAV for others
- Used in **802.11g/n protection** (ERP-OFDM vs DSSS)
- **No RTS overhead** — Just CTS frame

### RTS/CTS Threshold:
- Only for frames **> threshold** (default ~2347 bytes)
- Small frames: overhead not worth it

---

## 📦 Frame Aggregation

### A-MSDU (Aggregated MSDU) — 802.11n:
- **Multiple MSDUs** → Single MPDU
- Single PHY header, single FCS
- **Max 7935 bytes** (802.11n), **8191 bytes** (802.11ac/ax)
- **Same RA/TA** — All to same destination
- **Efficient for small frames** (VoIP, IoT)

```
A-MSDU:
┌────────────────────────────────────────────────────────────────┐
│ MAC Header │ MSDU1 │ Pad │ MSDU2 │ Pad │ ... │ MSDUn │ FCS   │
└────────────────────────────────────────────────────────────────┘
  Single FCS for all
```

### A-MPDU (Aggregated MPDU) — 802.11n/ac/ax:
- **Multiple MPDUs** → Single PPDU
- Each MPDU has own MAC header, FCS
- **Max 65,535 bytes** (802.11n), **1,048,575 bytes** (802.11ac/ax)
- **Block ACK** acknowledges multiple MPDUs
- **Different RA/TA possible** (per MPDU)

```
A-MPDU:
┌────────────┬────────────┬────────────┬────────────┐
│ MPDU 1     │ MPDU 2     │ MPDU 3     │ ...        │
│ (MAC+FCS)  │ (MAC+FCS)  │ (MAC+FCS)  │            │
└────────────┴────────────┴────────────┴────────────┘
  Each MPDU: Delimiter (4B) + MPDU + Pad (to 4B)
```

### Comparison:
| Feature | A-MSDU | A-MPDU |
|---------|--------|--------|
| **Aggregation Level** | MSDU (above MAC) | MPDU (at MAC) |
| **FCS** | Single | Per MPDU |
| **Destinations** | Same RA/TA | Different per MPDU |
| **Max Size** | ~8 KB | ~1 MB |
| **Retransmission** | Whole A-MSDU | Individual MPDU |
| **Block ACK** | Not used | Required |
| **Overhead** | Lower (1 header) | Higher (per-MPDU header) |

---

## 🎯 Block Acknowledgment (Block ACK)

**Acknowledge multiple MPDUs with single frame** — 802.11e/802.11n.

### Setup:
```
Sender                  Receiver
  │                        │
  ├── ADDBA Request ────►│  (BA Policy, TID, Buffer Size, Timeout)
  │                        │
  │◄── ADDBA Response ────┤  (Status, Buffer Size, Timeout)
  │                        │
  │ (Data MPDUs...)       │
  │                        │
  ├── BlockAckReq ───────►│  (Starting Seq, Bitmap)
  │                        │
  │◄── BlockAck ──────────┤  (Bitmap of received MPDUs)
```

### Block ACK Bitmap:
- **Compressed Bitmap** (802.11n): 64 bits = 64 MPDUs
- **Multi-TID** (802.11ac): Multiple TIDs in one BlockAck
- **Immediate** vs **Delayed** BlockAck

---

## 🎮 QoS: WMM / EDCA (802.11e)

### 4 Access Categories (AC):
| AC | Priority | TID | CW_min | CW_max | AIFSN | TXOP Limit | Traffic |
|----|----------|-----|--------|--------|-------|------------|---------|
| **BK** (Background) | Low | 1, 2 | 15 | 1023 | 7 | 0 | Bulk, download |
| **BE** (Best Effort) | Normal | 0, 3 | 15 | 1023 | 3 | 0 | Default |
| **VI** (Video) | High | 4, 5 | 7 | 15 | 2 | 3.0 ms | Video streaming |
| **VO** (Voice) | Highest | 6, 7 | 3 | 7 | 2 | 1.5 ms | VoIP |

### EDCA Operation:
```
Each AC has independent:
  - CW (Contention Window)
  - AIFS (Arbitration IFS)
  - TXOP (Transmission Opportunity)

Higher priority (VO):
  - Smaller CW → Faster access
  - Shorter AIFS → Earlier start
  - TXOP → Burst multiple frames
```

### TXOP (Transmission Opportunity):
- **Burst multiple frames** after winning contention
- **Duration limit** per AC (VO=1.5ms, VI=3ms, BE/BK=0)
- **SIFS** between frames in TXOP
- **HT/VHT/HE PPDU** can fill TXOP

---

## 🚀 802.11ax (Wi-Fi 6 / HE — High Efficiency)

| Feature | Description |
|---------|-------------|
| **OFDMA** | Divide channel into **RUs** (Resource Units) — Multiple users simultaneously |
| **MU-MIMO** | DL MU-MIMO (802.11ac) + **UL MU-MIMO** (ax) — Up to 8 users |
| **BSS Coloring** | **Color bit** in PHY header — Spatial reuse (ignore OBSS if color different) |
| **TWT** (Target Wake Time) | Scheduled wake for IoT — Massive power savings |
| **1024-QAM** | 10 bits/symbol (vs 8 for 256-QAM) — 25% throughput boost |
| **Long OFDM Symbol** | 12.8 µs + 0.8/1.6/3.2 µs CP — Better outdoor |
| **Trigger-Based Random Access** | AP schedules UL OFDMA — Contention-free |
| **HE SIG-B** | Common + User fields — MU signaling |

### OFDMA RU Sizes (20 MHz):
| RU Size | Subcarriers | Users (Max) |
|---------|-------------|-------------|
| 26-tone | 26 | 9 |
| 52-tone | 52 | 4 |
| 106-tone | 106 | 2 |
| 242-tone | 242 | 1 |
| 484-tone | 484 | 1 (40 MHz) |
| 996-tone | 996 | 1 (80 MHz) |
| 2x996-tone | 1992 | 1 (160 MHz) |

---

## ⚡ 802.11be (Wi-Fi 7 / EHT — Extremely High Throughput)

| Feature | Description |
|---------|-------------|
| **320 MHz Channel** | 2×160 MHz (contiguous or non-contiguous) |
| **4096-QAM (4K-QAM)** | 12 bits/symbol — 20% over 1024-QAM |
| **MLO** (Multi-Link Operation) | **Simultaneous** multi-band (2.4/5/6 GHz) — Aggregation at MAC |
| **MRU** (Multiple RU) | Single device uses multiple RUs in one PPDU |
| **Preamble Puncturing** | Puncture interference — Use rest of channel |
| **Multi-AP Coordination** | C-OFDMA, CSR, Joint TX — Coordinated multi-AP |
| **Deterministic Latency** | Restricted TWT, TID-to-Link mapping |

### MLO (Multi-Link Operation):
```
Device with 2 radios:
Radio 1 (5 GHz) ──────┐
                       ├── Single MAC, Multiple PHYs
Radio 2 (6 GHz) ──────┘
   │
   ├── STR (Simultaneous Transmit/Receive) — True multi-band
   ├── eMLSR (Enhanced Multi-Link Single Radio) — Fast switching
   └── TID-to-Link Mapping — QoS per link
```

---

## 🔒 Wi-Fi Security at MAC Layer

| Protocol | Standard | Encryption | Integrity | Key Management |
|----------|----------|------------|-----------|----------------|
| **WEP** | 802.11 | RC4 | CRC-32 | Static (broken) |
| **WPA** | 802.11i (draft) | TKIP/RC4 | Michael | PSK / 802.1X |
| **WPA2** | 802.11i | CCMP/AES | CCMP | PSK / 802.1X |
| **WPA3** | 802.11-2020 | GCMP/AES-256 | GCMP | SAE (Simultaneous Auth of Equals) |

### WPA3-SAE (Dragonfly):
- **Offline dictionary attack resistant**
- **Forward secrecy**
- **No 4-way handshake** — Commit/Confirm exchange

---

## 💡 Key Takeaways

| Concept | Insight |
|---------|---------|
| **CSMA/CA** | Avoid collisions (can't detect) — IFS, Backoff, NAV |
| **4 Addresses** | ToDS/FromDS determine meaning — WDS needs Addr4 |
| **RTS/CTS** | Solves hidden node — Overhead, threshold-based |
| **A-MSDU vs A-MPDU** | MSDU agg (single FCS) vs MPDU agg (BlockAck, per-MPDU FCS) |
| **Block ACK** | Acknowledge many MPDUs at once — Critical for throughput |
| **WMM/EDCA** | 4 ACs (VO, VI, BE, BK) — CW, AIFS, TXOP differentiation |
| **802.11ax** | OFDMA, UL/DL MU-MIMO, BSS Color, TWT, 1024-QAM |
| **802.11be** | 320 MHz, 4K-QAM, MLO, Puncturing, Multi-AP |
| **WPA3-SAE** | Dragonfly — Dictionary resistant, forward secrecy |

---

---

## ✅ Self-Check

- [ ] Can decode 802.11 data frame: Frame Control, 4 Addresses, Seq Ctrl, QoS
- [ ] Explain Hidden/Exposed Node and how RTS/CTS/NAV mitigate
- [ ] Know IFS hierarchy: SIFS < PIFS < DIFS < EIFS / AIFS
- [ ] Differentiate A-MSDU vs A-MPDU and when each is used
- [ ] Understand Block ACK setup (ADDBA) and bitmap
- [ ] Know 4 Access Categories and their CW/AIFS/TXOP
- [ ] Can list 802.11ax and 802.11be key features

---

| Previous | Module Index | Next |
|----------|--------------|------|
| [12. PPP/HDLC](../12-ppp-hdlc/README.md) | [Module 04: Data Link Layer](../README.md) | [14. Data Center Ethernet](../14-data-center-ethernet/README.md) |

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Wireless & Mobile (Module 10)](../10-wireless-and-mobile-networks/README.md) | Wifi Evolution | 802.11 MAC |
| [Wireless & Mobile (Module 10)](../10-wireless-and-mobile-networks/README.md) | Wifi Security | WPA3 |
| [Cloud Networking (Module 14)](../14-virtualization-and-cloud-networking/README.md) | Vxlan | VXLAN/EVPN |
| [Advanced Networking (Module 16)](../16-advanced-networking/README.md) | P4 | Programmable data plane |


<div align="center">
**[⬆ Back to Top](#13-wi-fi-data-link-ieee-80211-mac)** | **[📖 Module Index](../README.md)** | **[← Previous](../12-ppp-hdlc/README.md)** | **[Next →](../14-data-center-ethernet/README.md)**
</div>
