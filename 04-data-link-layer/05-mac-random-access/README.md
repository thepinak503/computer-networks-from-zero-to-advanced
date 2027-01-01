[Home](../../README.md)
> [Module 04: Data Link Layer](../README.md)
> 05. MAC Random Access (CSMA/CD & CSMA/CA)

[← Previous Topic](../04-flow-control/README.md)
[Module Index](../README.md)
[Next Topic →](../06-mac-controlled-access/README.md)

---

# 05. MAC Random Access (CSMA/CD & CSMA/CA)

> **How do multiple devices share a single medium without central coordination?**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [04. Flow Control](../04-flow-control/README.md) | [Module 04: Data Link Layer](../README.md) | [06. MAC Controlled Access](../06-mac-controlled-access/README.md) |

**Related Topics:**
- [Module 03: Physical Layer Media](../../03-physical-layer/README.md) — Shared medium characteristics
- [06. MAC Controlled Access](../06-mac-controlled-access/README.md) — Polling, token, scheduled access
- [07. MAC Channelization](../07-mac-channelization/README.md) — FDMA, TDMA, OFDMA
- [08. Ethernet CSMA/CD](../08-ethernet-ieee-802-3/README.md#csma-cd-algorithm) — Classic Ethernet
- [13. Wi-Fi CSMA/CA](../13-wifi-data-link/README.md#csma-ca-with-rts-cts) — Wireless random access

---

## 🎯 Learning Objectives

- [ ] Explain the fundamental challenge of multiple access
- [ ] Compare ALOHA, Slotted ALOHA, CSMA, CSMA/CD, CSMA/CA
- [ ] Derive throughput formulas for each protocol
- [ ] Understand Binary Exponential Backoff (BEB)
- [ ] Explain why Wi-Fi uses CSMA/CA instead of CSMA/CD
- [ ] Analyze Hidden/Exposed Terminal problems

---

## 🤔 The Multiple Access Problem

```
Node A ──────┐
             ├──► [SHARED MEDIUM] ◄─── Collisions! Garbage! Retransmit!
Node B ──────┤
             │
Node C ──────┘
```

**Goal**: Maximize throughput, minimize collisions, ensure fairness — **without central coordinator**.

---

## 1. ALOHA (Pure ALOHA)

**Origin**: University of Hawaii, 1970 (Norman Abramson) — satellite network.

### Protocol:
- **Transmit whenever** you have data
- If collision → **Wait random time** → Retransmit

### Throughput Analysis:
- Vulnerable period = **2 × T_frame** (any frame starting within 1 frame time before or after)
- G = offered load (frames per frame time)
- S = throughput = G × e^(-2G)
- **Max throughput**: S_max = **1/(2e) ≈ 18.4%** at G = 0.5

```
Throughput vs Load:
    S
    0.2 ┤     ╭───╮
        │    ╱     ╲
    0.1 ┤   ╱       ╲
        │  ╱         ╲
    0.0 ┼─╯           ╲─── G
        0    0.5    1.0
```

---

## 2. Slotted ALOHA

**Improvement**: Divide time into **slots = frame transmission time**. Nodes transmit **only at slot boundaries**.

### Protocol:
- Synchronize to slots
- Transmit at **slot start** only
- If collision → Wait random # slots → Retransmit

### Throughput:
- Vulnerable period = **1 × T_frame** (only same slot)
- S = G × e^(-G)
- **Max throughput**: S_max = **1/e ≈ 36.8%** at G = 1

> **2× improvement** over Pure ALOHA — but requires time synchronization.

---

## 3. CSMA — Carrier Sense Multiple Access

**Key Idea**: **Listen before talk** (Carrier Sense).

### Persistence Strategies:

| Strategy | Behavior | Collision Prob | Channel Utilization |
|----------|----------|----------------|---------------------|
| **1-persistent** | Sense → If idle, transmit immediately (p=1) | High | Good at low load |
| **Non-persistent** | Sense → If idle, transmit; If busy, wait random, re-sense | Lower | Better at high load |
| **p-persistent** | Sense → If idle, transmit with prob p; else defer 1 slot | Tunable | Best overall |

### Vulnerable Period:
- **Propagation delay (τ)**: Time for signal to travel max distance
- If A starts, B might not hear it for τ → B also starts → **Collision**
- Vulnerable window = **τ** (propagation time)

---

## 4. CSMA/CD — Collision Detection

**Used in**: Classic Ethernet (10BASE5, 10BASE2, 10BASE-T half-duplex)

### Enhancement: **Detect collision while transmitting** → Abort early → Save bandwidth.

```
Timeline:
A starts ──────────────────────────►
           │
           │ τ (prop delay)
           ▼
B starts ──────►
           │
           │ Collision!
           ▼
Both detect → Send JAM (32 bits) → Backoff → Retry
```

### Requirements for CD to Work:
1. **Frame transmission time ≥ 2 × τ** (Round-trip time)
   - Otherwise sender finishes before collision returns!
2. **Minimum frame size** enforced:
   ```
   Min Frame = 2 × τ × Bandwidth
   ```
   - 10 Mbps, 2500 m coax (τ ≈ 12.5 µs) → Min = 250 bits → **64 bytes (512 bits)** with margin

### CSMA/CD Algorithm:
```
1. Carrier Sense: Listen
2. If idle → Transmit, continue listening
3. If collision detected:
   a. Send JAM signal (32 bits) — ensures all nodes detect collision
   b. Stop transmission
   c. Binary Exponential Backoff (BEB)
4. If max attempts (16) reached → Drop frame, report error
```

### Binary Exponential Backoff (BEB):
```
After n-th collision (n = 1 to 10):
  Choose k randomly from [0, 2^n - 1]
  Wait k × Slot_Time

Slot_Time = 512 bit times = 51.2 µs @ 10 Mbps
           = 5.12 µs @ 100 Mbps
           = 0.512 µs @ 1 Gbps

After 10 collisions: k ∈ [0, 1023]
After 16 collisions: Give up
```

### Throughput (Idealized):
```
S = 1 / (1 + 6.44 × a)     where a = τ / T_frame
   ≈ 1 / (1 + 5a)          (simplified)

For a → 0 (short cable, high speed): S → 1 (100%)
For a = 0.1: S ≈ 62%
For a = 1:   S ≈ 14%
```

> **CSMA/CD efficiency drops as a increases** (long cables, high speed).

---

## 5. Why CSMA/CD Doesn't Work for Wi-Fi

| Reason | Explanation |
|--------|-------------|
| **Hidden Terminal** | A hears B, B hears C, A cannot hear C → A and C transmit simultaneously at B |
| **Exposed Terminal** | B hears A, C hears B → C defers unnecessarily when A→B |
| **Can't Detect Collision** | Own transmission drowns out incoming (near-far problem); half-duplex radio |
| **Signal Strength** | Received power varies 100 dB — collision "signal" buried in own TX |

### Hidden Terminal Example:
```
     A ◄──────► B ◄──────► C
      │                │
      └────── X ──────┘  (A and C cannot hear each other)
      
A sends to B, C sends to B → Collision at B!
Neither A nor C detects it.
```

### Exposed Terminal Example:
```
     A ◄──────► B ◄──────► C
     
A sends to B. C wants to send to D (not shown).
C hears B's ACK → Thinks channel busy → Defers unnecessarily!
```

---

## 6. CSMA/CA — Collision Avoidance

**Used in**: IEEE 802.11 (Wi-Fi), 802.15.4 (Zigbee)

### Core Idea: **Avoid collisions** rather than detect them.

### Mechanisms:

| Mechanism | Purpose |
|-----------|---------|
| **Interframe Spacing (IFS)** | Priority-based wait times (SIFS < PIFS < DIFS < EIFS) |
| **Random Backoff** | Contention window (CW) — random slots before transmit |
| **RTS/CTS** | Reserve channel, solve hidden terminal |
| **ACK** | Immediate acknowledgment (SIFS after data) |
| **NAV (Virtual Carrier Sense)** | Duration field in headers → Other nodes defer |

### IFS Hierarchy:
```
SIFS (Short IFS)     = 10 µs (802.11a/g/n/ac/ax) — Highest priority (ACK, CTS, Block ACK)
PIFS (PCF IFS)       = SIFS + 1 slot — Point Coordination Function (rare)
DIFS (DCF IFS)       = SIFS + 2 slots — Normal data frames
EIFS (Extended IFS)  = Longer — After error/corrupt frame
```

### Basic Access (DCF):
```
1. Wait DIFS
2. If idle → Pick random backoff ∈ [0, CW-1]
3. Count down backoff while idle
4. If busy → Pause counter, resume after DIFS + idle
5. When counter = 0 → Transmit
6. Wait SIFS for ACK
7. If ACK received → Success, CW = CW_min
8. If no ACK → Collision assumed, CW = min(2×CW, CW_max), retry
```

### Contention Window:
```
802.11a/g: CW_min = 15, CW_max = 1023 (slots)
802.11n/ac/ax: CW_min = 15, CW_max = 1023 (per AC)
Slot time: 9 µs (802.11a/g/n/ac), 9 µs (ax OFDMA), 20 µs (802.11b)
```

---

## 7. RTS/CTS — Request to Send / Clear to Send

Solves **Hidden Terminal** (partially).

```
Sender (A)          Receiver (B)          Hidden (C)
  │                    │                    │
  ├── RTS ───────────►│                    │
  │  (Duration: X)    │                    │
  │                    │                    │
  │◄── CTS ───────────┤                    │
  │  (Duration: X)    │                    │
  │                    │                    │
  ├── DATA ──────────►│                    │
  │                    │                    │
  │◄── ACK ───────────┤                    │
  │                    │                    │
                      │                    │
  NAV at C = X        NAV at C = X         │
  (Defers for X)      (Defers for X)       │
```

**RTS/CTS Threshold**: Only for frames > threshold (default ~2347 bytes) — overhead not worth it for small frames.

---

## 📊 Random Access Protocol Comparison

| Protocol | Throughput (Max) | Vulnerable Period | Synchronization | Collision Detection | Used In |
|----------|------------------|-------------------|-----------------|---------------------|---------|
| **Pure ALOHA** | 18.4% | 2T | No | No | Early satellite |
| **Slotted ALOHA** | 36.8% | T | Yes (slots) | No | LoRa, satellite |
| **1-persistent CSMA** | ~50% | τ | No | No | — |
| **Non-persistent CSMA** | ~80% | τ | No | No | — |
| **p-persistent CSMA** | ~90% | τ | Slots | No | — |
| **CSMA/CD** | ~90% (a→0) | τ | No | **Yes** | Classic Ethernet |
| **CSMA/CA** | ~60-80% | τ + IFS | Slots (backoff) | **No (Avoid)** | Wi-Fi, Zigbee |

---

## 🧮 Hands-On: CSMA/CD Simulation

```python
import random
import math

def csma_cd_simulation(nodes=10, frame_time=51.2, prop_delay=25.6, sim_time=1000000):
    """Simulate CSMA/CD in µs"""
    slot_time = 51.2  # µs @ 10 Mbps
    jam_time = 3.2    # 32 bits @ 10 Mbps
    
    # Node states
    next_tx = [random.expovariate(1/1000) for _ in range(nodes)]  # Poisson arrivals
    backoff = [0] * nodes
    collisions = [0] * nodes
    successful = [0] * nodes
    channel_busy_until = 0
    collision_detected = False
    
    current_time = 0
    while current_time < sim_time:
        # Find next event
        next_event = min(min(next_tx), channel_busy_until)
        current_time = next_event
        
        # Check for transmission attempts
        transmitting = [i for i in range(nodes) if next_tx[i] <= current_time and backoff[i] == 0]
        
        if len(transmitting) == 1:
            # Successful start
            node = transmitting[0]
            channel_busy_until = current_time + frame_time
            next_tx[node] = current_time + random.expovariate(1/1000)
        elif len(transmitting) > 1:
            # Collision!
            collision_detected = True
            for node in transmitting:
                collisions[node] += 1
                if collisions[node] > 16:
                    collisions[node] = 0  # Drop frame
                else:
                    k = random.randint(0, min(2**collisions[node] - 1, 1023))
                    backoff[node] = k * slot_time
            channel_busy_until = current_time + 2 * prop_delay + jam_time
        
        # Handle backoff countdown
        for i in range(nodes):
            if backoff[i] > 0:
                backoff[i] = max(0, backoff[i] - (current_time - next_event))
        
        # Frame completion
        if current_time >= channel_busy_until and not collision_detected:
            # Frame completed successfully
            successful[transmitting[0] if transmitting else 0] += 1
            collision_detected = False
    
    total_success = sum(successful)
    total_collisions = sum(collisions)
    print(f"Successful: {total_success}, Collisions: {total_collisions}")
    print(f"Throughput: {total_success * frame_time / sim_time * 100:.1f}%")

csma_cd_simulation()
```

---

## 💡 Key Takeaways

| Concept | Insight |
|---------|---------|
| **ALOHA** | Simplest, but ≤ 36.8% max throughput |
| **CSMA** | Listen before talk — huge improvement |
| **CSMA/CD** | Detect collision, abort early — classic Ethernet |
| **Minimum Frame Size** | Ensures collision detected before TX ends (512 bits for 10 Mbps) |
| **BEB** | Exponential backoff reduces repeated collisions |
| **CSMA/CA** | Avoid collisions (can't detect in wireless) |
| **Hidden/Exposed Terminal** | Fundamental wireless problems → RTS/CTS, NAV |
| **Wi-Fi IFS/Backoff** | Priority + randomization = distributed coordination |

---

---

## ✅ Self-Check

- [ ] Can derive throughput for Pure ALOHA (18.4%) and Slotted ALOHA (36.8%)
- [ ] Understand why minimum frame size = 2 × propagation delay × bandwidth
- [ ] Can simulate BEB: k ∈ [0, 2^n - 1] for n-th collision
- [ ] Can explain Hidden Terminal and Exposed Terminal problems
- [ ] Know Wi-Fi IFS hierarchy: SIFS < PIFS < DIFS < EIFS
- [ ] Understand RTS/CTS and NAV (virtual carrier sense)

---

| Previous | Module Index | Next |
|----------|--------------|------|
| [04. Flow Control](../04-flow-control/README.md) | [Module 04: Data Link Layer](../README.md) | [06. MAC Controlled Access](../06-mac-controlled-access/README.md) |

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Wireless & Mobile (Module 10)](../10-wireless-and-mobile-networks/README.md) | Csma/Ca | Wi-Fi CSMA/CA |
| [Wireless & Mobile (Module 10)](../10-wireless-and-mobile-networks/README.md) | Bluetooth | Bluetooth MAC |
| [Wireless & Mobile (Module 10)](../10-wireless-and-mobile-networks/README.md) | Tdma | Cellular TDMA |
| [Advanced Networking (Module 16)](../16-advanced-networking/README.md) | Tsn | Time-sensitive networking |


<div align="center">
**[⬆ Back to Top](#05-mac-random-access-csmacd-csmaca)** | **[📖 Module Index](../README.md)** | **[← Previous](../04-flow-control/README.md)** | **[Next →](../06-mac-controlled-access/README.md)**
</div>
