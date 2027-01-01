[Home](../../README.md)
> [Module 04: Data Link Layer](../README.md)
> 04. Flow Control

[← Previous Topic](../03-error-correction/README.md)
[Module Index](../README.md)
[Next Topic →](../05-mac-random-access/README.md)

---

# 04. Flow Control

> **How does a fast sender avoid overwhelming a slow receiver?**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [03. Error Correction](../03-error-correction/README.md) | [Module 04: Data Link Layer](../README.md) | [05. MAC Random Access](../05-mac-random-access/README.md) |

**Related Topics:**
- [Module 05: Transport Layer Flow Control](../../05-network-layer/README.md#transport-layer) — TCP sliding window, congestion control
- [08. Ethernet PAUSE Frames](../08-ethernet-ieee-802-3/README.md#pause-frames-8023x) — Link-level flow control
- [13. Wi-Fi Data Link](../13-wifi-data-link/README.md#block-ack) — Block ACK as flow control

---

## 🎯 Learning Objectives

- [ ] Explain why flow control is needed at the data link layer
- [ ] Compare Stop-and-Wait, Sliding Window (Go-Back-N, Selective Repeat)
- [ ] Calculate link utilization for each protocol
- [ ] Understand PAUSE frames and PFC (Priority-based Flow Control)
- [ ] Identify head-of-line blocking and solutions

---

## 🤔 The Flow Control Problem

```
Sender (10 Gbps) ──────────► [Link] ──────────► Receiver (1 Gbps NIC)
                                  │
                                  ▼
                            Buffer overflow!
                            Frames dropped!
                            Retransmissions!
                            Throughput collapse!
```

**Flow control** = Feedback mechanism to match sender rate to receiver capacity.

---

## 1. Stop-and-Wait

Simplest protocol: Send one frame, wait for ACK, send next.

```
Sender          Receiver
  │                │
  ├── Frame 1 ───►│
  │                │
  │◄─── ACK 1 ────┤
  │                │
  ├── Frame 2 ───►│
  │                │
  │◄─── ACK 2 ────┤
```

### Utilization:
```
U = T_frame / (T_frame + 2 × T_prop + T_ack)
  ≈ T_frame / (T_frame + 2 × T_prop)    (if T_ack negligible)
```

**Example**: 1500-byte frame @ 1 Gbps, 10 km fiber (50 µs RTT)
- T_frame = 12 µs
- U = 12 / (12 + 100) = **10.7%** — Terrible!

---

## 2. Sliding Window Protocols

Sender can have **W unacknowledged frames** "in flight".

```
Window: [Frame 1] [Frame 2] [Frame 3] [Frame 4] [Frame 5]
         ▲                              ▲
      SND.UNA                        SND.NXT
```

### Key Variables:
| Variable | Meaning |
|----------|---------|
| **SND.UNA** | Oldest unacknowledged (window left edge) |
| **SND.NXT** | Next sequence to send (window right edge) |
| **RCV.NXT** | Next expected sequence (receiver) |
| **W** | Window size (in frames or bytes) |

---

### 2a. Go-Back-N (GBN)

**Receiver**: Only accepts **in-order** frames. Discards out-of-order. Sends cumulative ACK.

```
Sender sends:    1  2  3  4  5  (W=4)
                  │     │
                  ▼     ▼
               (lost)  3 arrives → Discard! Send ACK 2
Sender times out:  Resend 3, 4, 5
```

**GBN Rules**:
- Sender: On timeout → Resend **all** unacknowledged frames
- Receiver: On out-of-order → Discard, resend last ACK

**Problem**: Wasted retransmissions when only one frame lost.

---

### 2b. Selective Repeat (SR)

**Receiver**: Buffers out-of-order frames. Sends **selective ACK** (or individual ACKs).

```
Sender sends:    1  2  3  4  5  (W=4)
                  │     │
                  ▼     ▼
               (lost)  3,4,5 arrive → Buffer! Send ACK 3, ACK 4, ACK 5
Sender:          Retransmit only 2
```

**SR Rules**:
- Sender: On timeout/NAK → Resend **only** missing frame
- Receiver: Buffer out-of-order, deliver in-order to upper layer

**Requirement**: Window size ≤ **½ sequence space** to avoid ambiguity
```
W ≤ 2^(k-1)  for k-bit sequence numbers
```

---

## 📊 Comparison: GBN vs SR

| Aspect | Go-Back-N | Selective Repeat |
|--------|-----------|------------------|
| **Receiver Buffer** | 1 frame | W frames |
| **Retransmission** | All unacked | Only missing |
| **ACK Type** | Cumulative | Selective/Individual |
| **Throughput** | Lower (wasted BW) | Higher |
| **Complexity** | Lower | Higher |
| **Sequence Space** | W < 2^k | W ≤ 2^(k-1) |
| **Used In** | Simple links, legacy | TCP, modern protocols |

---

## 3. Link Utilization with Sliding Window

```
Ideal:  Window ≥ Bandwidth-Delay Product (BDP)

BDP = Bandwidth × RTT
     = (bits/sec) × (seconds)
     = bits (or bytes)

Frames_in_flight = BDP / Frame_size
W_optimal = ceil(BDP / Frame_size)
```

### Example: 10 Gbps, 100 km fiber (1 ms RTT), 1500-byte frames
```
BDP = 10×10⁹ × 0.001 = 10⁷ bits = 1.25 MB
Frames in flight = 1.25 MB / 1500 B ≈ 833 frames
W_optimal = 833 → Need sequence space ≥ 1666 → 11 bits minimum
```

---

## 4. Data Link Layer Flow Control Mechanisms

### 4.1 Ethernet PAUSE Frames (802.3x)

**Full-duplex only**. Receiver sends PAUSE frame to halt sender.

```
PAUSE Frame:
┌────────┬────────┬─────────┬──────────┬─────┐
│Dst MAC │Src MAC │Opcode   │Pause Time│ FCS │
│01:80:C2:00:00:01│ 0x0001 │  0-65535 │ 4 B │
└────────┴────────┴─────────┴──────────┴─────┘
```

- **Dst MAC**: 01:80:C2:00:00:01 (reserved multicast, not forwarded by bridges)
- **Pause Time**: 512-bit time units (quantum)
  - 100 Mbps: 51.2 µs per unit
  - 1 Gbps: 5.12 µs per unit
  - 10 Gbps: 0.512 µs per unit
- **Pause Time = 0**: Resume transmission immediately

**Limitation**: **Head-of-Line (HoL) Blocking** — One congested port blocks ALL traffic on the link.

---

### 4.2 Priority-based Flow Control (PFC, 802.1Qbb)

**Per-priority PAUSE** — 8 priority classes (PCP 0-7).

```
PFC Frame:
┌────────┬────────┬─────────┬──────────┬────────────┬─────┐
│Dst MAC │Src MAC │Opcode   │Pause[0]  │Pause[1]... │ FCS │
│01:80:C2:00:00:01│ 0x0101 │ 2 bytes  │  2 bytes   │ 4 B │
└────────┴────────┴─────────┴──────────┴────────────┴─────┘
```

- Each priority has independent 2-byte pause time
- **No-drop classes** (e.g., FCoE, RoCE) use PFC
- **Best-effort classes** use standard PAUSE or nothing

**PFC Storm Risk**: Pause propagates backward → Congestion spreads → Deadlock possible.

---

### 4.3 Credit-Based Flow Control (802.1Qau / 802.3br)

Used in **Interlaken**, **PCIe**, **RapidIO**, **802.1Qcr (Asynchronous Traffic Shaping)**.

```
Receiver: "I have N credits (buffers) available"
Sender:   Decrements credit per frame sent
          Stops when credits = 0
Receiver: Returns credits as buffers freed
```

**Advantages**:
- No pause frames → Lower latency
- Per-flow / per-class granularity
- Natural backpressure propagation

---

## 5. Head-of-Line (HoL) Blocking

```
Input Port 1: [Frame A] [Frame B] [Frame C]  → Output Port X (congested)
                                                     │
Input Port 2: [Frame D] [Frame E] [Frame F]  ──────┘ Blocked behind A!
                  ↑
            Wants Port Y (free)
```

**Solutions**:
| Solution | Mechanism | Used In |
|----------|-----------|---------|
| **Virtual Output Queues (VOQ)** | One queue per output per input | High-end switches |
| **PFC** | Pause only congested priority | Data center (lossless) |
| **Credit-Based** | Per-flow credits | Interlaken, PCIe |
| **Packet Spraying** | Distribute across paths | ECMP, VXLAN |

---

## 🧮 Hands-On: Sliding Window Simulation

```python
class SlidingWindow:
    def __init__(self, window_size, seq_bits):
        self.W = window_size
        self.seq_max = 1 << seq_bits
        self.snd_una = 0
        self.snd_nxt = 0
        self.rcv_nxt = 0
        self.buffer = {}  # For SR: out-of-order storage
        
    def send_window(self):
        """Return list of sequence numbers that can be sent"""
        window = []
        for _ in range(self.W):
            if (self.snd_nxt - self.snd_una) % self.seq_max < self.W:
                window.append(self.snd_nxt)
                self.snd_nxt = (self.snd_nxt + 1) % self.seq_max
            else:
                break
        return window
    
    def receive(self, seq, is_gbn=False):
        """Process received frame"""
        if is_gbn:
            # GBN: Only accept in-order
            if seq == self.rcv_nxt:
                self.rcv_nxt = (self.rcv_nxt + 1) % self.seq_max
                return self.rcv_nxt  # Cumulative ACK
            else:
                return self.rcv_nxt  # Resend last ACK
        else:
            # SR: Buffer out-of-order, deliver in-order
            self.buffer[seq] = True
            delivered = []
            while self.rcv_nxt in self.buffer:
                delivered.append(self.rcv_nxt)
                del self.buffer[self.rcv_nxt]
                self.rcv_nxt = (self.rcv_nxt + 1) % self.seq_max
            return delivered  # Selective ACKs
    
    def ack_received(self, ack, is_gbn=False):
        """Process ACK"""
        if is_gbn:
            # GBN: Cumulative ACK
            while self.snd_una != ack:
                self.snd_una = (self.snd_una + 1) % self.seq_max
        else:
            # SR: Selective ACK (simplified)
            if self.snd_una == ack:
                self.snd_una = (self.snd_una + 1) % self.seq_max

# Test
sw = SlidingWindow(4, 3)  # W=4, 3-bit seq (0-7)
print("Send window:", sw.send_window())  # [0,1,2,3]
sw.ack_received(1, is_gbn=True)
print("After ACK 1:", sw.send_window())  # [4]
```

---

## 💡 Key Takeaways

| Concept | Insight |
|---------|---------|
| **Stop-and-Wait** | Only viable for very short links or low bandwidth |
| **Sliding Window** | Essential for high BDP links — keeps pipe full |
| **GBN vs SR** | SR better throughput, GBN simpler; SR needs larger sequence space |
| **BDP = Bandwidth × RTT** | Window must ≥ BDP for 100% utilization |
| **PAUSE Frames** | Link-level, but causes HoL blocking |
| **PFC** | Per-priority pause for lossless Ethernet (RoCE, FCoE) |
| **Credit-Based** | Modern alternative — no pause frames, per-flow |

---

---

## ✅ Self-Check

- [ ] Can calculate link utilization for Stop-and-Wait given bandwidth, RTT, frame size
- [ ] Can explain GBN vs SR receiver behavior on out-of-order frame
- [ ] Know the sequence space requirement: GBN (W < 2ᵏ), SR (W ≤ 2ᵏ⁻¹)
- [ ] Can compute BDP and optimal window size
- [ ] Understand PAUSE frame format and HoL blocking problem
- [ ] Know what PFC is and when it's used (lossless Ethernet)

---

| Previous | Module Index | Next |
|----------|--------------|------|
| [03. Error Correction](../03-error-correction/README.md) | [Module 04: Data Link Layer](../README.md) | [05. MAC Random Access](../05-mac-random-access/README.md) |

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Transport Layer (Module 07)](../07-transport-layer/README.md) | Flow Control | TCP sliding window |
| [Performance (Module 12)](../12-network-performance/README.md) | Aqm | Active queue management |


<div align="center">
**[⬆ Back to Top](#04-flow-control)** | **[📖 Module Index](../README.md)** | **[← Previous](../03-error-correction/README.md)** | **[Next →](../05-mac-random-access/README.md)**
</div>
