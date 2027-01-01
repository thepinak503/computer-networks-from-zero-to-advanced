[Home](../../README.md)
> [Module 07: Transport Layer (TCP/UDP)](../README.md)
> Topic 05: TCP Reliability — Sequence Numbers, Acknowledgments & Retransmission

[← Previous Topic](../04-tcp-segment-structure/README.md)
[Module Index](../README.md)
[Next Topic →](../06-tcp-flow-control/README.md)

---

# Topic 05: TCP Reliability — Sequence Numbers, Acknowledgments & Retransmission

> **Module**: [07 - Transport Layer](../README.md) | **Status**: 📋 Planned | **Prerequisites**: [Topic 04: TCP Segment Structure](04-tcp-segment-structure/README.md)

---

## 📖 Overview

TCP provides **reliable, ordered byte-stream delivery** over an unreliable network. This topic covers the core reliability mechanisms: sequence numbers for byte-level tracking, cumulative acknowledgments, retransmission strategies (timeout-based, fast retransmit), and RTO calculation with Karn's algorithm.

---

## 🎯 Learning Objectives

- [ ] Explain byte-level sequence numbering and its wrap-around
- [ ] Describe cumulative ACKs and their limitations
- [ ] Detail retransmission mechanisms: RTO timeout, Fast Retransmit, Fast Recovery
- [ ] Calculate RTO using Jacobson/Karels algorithm
- [ ] Explain Karn's algorithm for RTO measurement
- [ ] Understand Selective Acknowledgment (SACK) and its benefits
- [ ] Analyze Forward Acknowledgment (FACK) and loss recovery

---

## 📚 Key Concepts

### Byte-Level Sequence Numbers

TCP treats data as a **continuous byte stream**. Every byte has a sequence number.

```
Sequence Space: 0 .. 2^32-1 (wraps around)
```

| Concept | Description |
|---------|-------------|
| **ISN** | Initial Sequence Number (randomized per RFC 6528) |
| **SYN/FIN** | Consume 1 sequence number each |
| **Data bytes** | Each byte increments sequence number |
| **ACK value** | Next expected sequence number (cumulative) |

**Example Flow**:
```
Sender:                    Receiver:
SEQ=1000, 100 bytes  --->  ACK=1100
SEQ=1100, 50 bytes   --->  ACK=1150
SEQ=1150, 200 bytes  --->  ACK=1350
```

### Cumulative Acknowledgments

**Rule**: ACK = *next expected sequence number* (all bytes up to ACK-1 received)

```
Receiver Buffer: [1000-1099] [1100-1149] [1300-1399]  (gap at 1150-1299)
                   ↑          ↑           ↑
                Received   Received    Received
                ACK=1100   ACK=1150    ACK=1150 (still!)
```

**Limitation**: Cannot distinguish "gap" from "reordering" → triggers unnecessary retransmits

---

## ⏱️ Retransmission Mechanisms

### 1. RTO Timeout (Retransmission Timeout)

```mermaid
stateDiagram-v2
    [*] --> SEND
    SEND --> WAIT_ACK: Start Timer
    WAIT_ACK --> SEND: Timeout (RTO)
    WAIT_ACK --> SEND: Fast Retransmit (3 DUPACKs)
    SEND --> [*]: ACK Received
```

**Behavior**:
- Timer started when segment sent (or retransmitted)
- If ACK not received before timer expires → **retransmit**
- **Exponential backoff**: RTO ← RTO × 2 (max 64× or 240s)
- After successful ACK: RTO recalculated

### 2. Fast Retransmit (RFC 2581)

**Trigger**: 3 Duplicate ACKs (DUPACKs) for same sequence number

```
Sender sends:    [1000-1099] [1100-1199] [1200-1299] [1300-1399]
                 ↑           ↑           ↑           ↑
                 |           |           |           |
                 +--- lost --+           |           |
                             
Receiver sends:  ACK=1100  ACK=1100  ACK=1100  ACK=1100
                 ↑         ↑         ↑         ↑
                 |         |         |         |
                 +--- 3 DUPACKs trigger Fast Retransmit of 1100-1199
```

**Why 3?** Balance between early detection and avoiding spurious retransmits from reordering

### 3. Fast Recovery (RFC 2581, RFC 3708)

After Fast Retransmit, enter **Fast Recovery** instead of Slow Start:

```
Fast Retransmit:
  cwnd = cwnd/2          (multiplicative decrease)
  ssthresh = cwnd        (save for Slow Start exit)
  cwnd = ssthresh + 3*MSS  (inflate for 3 segments "in flight")

For each additional DUPACK:
  cwnd += MSS            (allow new segments)

When new ACK arrives (not DUPACK):
  cwnd = ssthresh        (deflate, enter Congestion Avoidance)
```

---

## 📐 RTO Calculation (Jacobson/Karels Algorithm — RFC 6298)

### Variables
| Variable | Description | Initial |
|----------|-------------|---------|
| **SRTT** | Smoothed RTT | 0 |
| **RTTVAR** | RTT Variation | 0 |
| **RTO** | Retransmission Timeout | 1 second (per RFC 6298) |

### Algorithm
```
On first RTT sample (R):
  SRTT = R
  RTTVAR = R/2
  RTO = SRTT + max(G, 4*RTTVAR)    # G = clock granularity (1ms typical)

On subsequent samples (R'):
  RTTVAR = (1 - β) * RTTVAR + β * |SRTT - R'|
  SRTT = (1 - α) * SRTT + α * R'
  RTO = SRTT + max(G, 4 * RTTVAR)

Constants: α = 1/8, β = 1/4
```

**Bounds** (RFC 6298):
- RTO ≥ 1 second (RTO_MIN)
- RTO ≤ 60 seconds (RTO_MAX) — Linux uses `tcp_retries2` for max retries

### Karn's Algorithm (Critical!)

**Problem**: Retransmitted segment's ACK — which transmission does it acknowledge?

**Solution**: **Do not update RTO on retransmitted segments**
- Only measure RTT for segments sent **once**
- When retransmitting: **back off RTO** (RTO ← RTO × 2)
- Resume RTT measurement after successful ACK for new data

```mermaid
flowchart TD
    A[Send Segment] --> B{First Transmission?}
    B -->|Yes| C[Start Timer]
    B -->|No (Retransmit)| D[RTO = RTO * 2]
    C --> E[Receive ACK]
    D --> E
    E --> F{ACK for New Data?}
    F -->|Yes| G[Measure RTT Sample]
    F -->|No (Retransmit ACK)| H[Discard Sample]
    G --> I[Update SRTT, RTTVAR, RTO]
    H --> I
```

---

## 🎯 Selective Acknowledgment (SACK) — RFC 2018

### Problem with Cumulative ACKs
```
Lost: Segment 2
Sender: [1] [2] [3] [4] [5]
Receiver ACKs: ACK=2 (for 1), ACK=2 (for 3), ACK=2 (for 4), ACK=2 (for 5)
Sender sees: 4 DUPACKs → Fast Retransmit [2], but [3][4][5] also retransmitted unnecessarily
```

### SACK Solution
```
Receiver sends: ACK=2, SACK=[3-4], SACK=[3-5]...
Sender knows:   [1] received, [2] lost, [3][4][5] received
Sender retransmits: ONLY [2]
```

### SACK Option Format
```
Kind=5 | Length=2+8n | Block1_Left | Block1_Right | ... | BlockN_Left | BlockN_Right
```
- Each block: 2 × 32-bit = 8 bytes
- Max blocks: 3 (26 bytes) or 4 (34 bytes) within 40-byte option limit
- Blocks ordered: most recent first

### SACK Processing (Sender Side)
```
On receiving ACK with SACK blocks:
  For each SACK block [L, R):
    Mark bytes L..R-1 as "SACKed"
    
  pipe = segments_in_flight - SACKed_bytes
  
  If pipe < cwnd:
    Send new data or retransmit lowest unsacked hole
```

---

## 🔍 Forward Acknowledgment (FACK) — RFC 2582 (Historical)

**Concept**: Track **most forward acknowledged sequence** (snd.fack) instead of cumulative ACK.

```
snd.fack = max(snd.fack, SACK_block_right_edge)
```

**Advantages**:
- More accurate `pipe` estimation
- Better handling of multiple losses
- Basis for Linux TCP's loss recovery (before SACK-based RFC 3517)

**Status**: Superseded by **SACK-based Loss Recovery** (RFC 6675) in modern implementations.

---

## 📊 Retransmission Scenarios

| Scenario | Trigger | Action |
|----------|---------|--------|
| **Single loss, no reordering** | 3 DUPACKs | Fast Retransmit + Fast Recovery |
| **Multiple losses** | Partial ACKs during Fast Recovery | RFC 6675: limit retransmits |
| **Tail loss** (last segment) | RTO timeout | RTO backoff, retransmit |
| **Spurious timeout** | ACK arrives after timeout | Eifel (RFC 3522): detect via timestamps, undo cwnd reduction |
| **Window full** | Zero window | Persist Timer (see Topic 06) |

---

## 🧪 Hands-On: Reliability Analysis

```bash
# Capture retransmissions
tcpdump -i eth0 -n 'tcp[13] & 0x10 != 0'  # ACK flag set
tcpdump -i eth0 -n 'tcp.analysis.retransmission'

# Wireshark filters
tcp.analysis.retransmission
tcp.analysis.fast_retransmission
tcp.analysis.spurious_retransmission
tcp.analysis.lost_segment

# View RTO values (Linux)
ss -ti | grep rto

# Simulate loss and observe
# tc qdisc add dev eth0 root netem loss 10%
# iperf3 -c server
```

### Key Metrics to Observe
| Metric | Meaning |
|--------|---------|
| **Retransmission Rate** | % of segments retransmitted |
| **RTO Count** | Timeout-based retransmits (expensive) |
| **Fast Retransmit Count** | DUPACK-based (cheaper) |
| **SACK Blocks** | How many holes reported |
| **Spurious Retransmits** | Unnecessary (Eifel detects) |

---

## 📝 Summary

- **Sequence Numbers**: Byte-level, 32-bit, wrap at 2³²; SYN/FIN consume 1 each
- **Cumulative ACKs**: ACK = next expected byte; cannot express gaps
- **Retransmission**: RTO timeout (exponential backoff) + Fast Retransmit (3 DUPACKs)
- **RTO Calculation**: Jacobson/Karels (SRTT + 4×RTTVAR); Karn's algorithm ignores retransmit samples
- **SACK**: Reports non-contiguous blocks; enables precise retransmission
- **Fast Recovery**: cwnd halved, then inflated for pipe estimation; exits on new ACK

---

## 🔍 Check Your Understanding

<details>
<summary>Click to reveal questions</summary>

1. Why does TCP use byte-level sequence numbers instead of segment-level?
2. What happens when sequence numbers wrap around? How is ambiguity avoided?
3. Why are 3 DUPACKs required for Fast Retransmit (not 1 or 2)?
4. Explain Karn's algorithm and why it's necessary.
5. How does SACK improve upon cumulative ACKs for multiple losses?
6. What is the difference between Fast Recovery and Slow Start after loss?
7. How does the Eifel algorithm detect spurious retransmissions?

</details>

---

## 📚 Further Reading

- [RFC 793](https://tools.ietf.org/html/rfc793) — TCP Reliability Basics
- [RFC 2581](https://tools.ietf.org/html/rfc2581) — TCP Congestion Control (Fast Retransmit/Recovery)
- [RFC 6298](https://tools.ietf.org/html/rfc6298) — RTO Calculation
- [RFC 2018](https://tools.ietf.org/html/rfc2018) — TCP SACK
- [RFC 6675](https://tools.ietf.org/html/rfc6675) — TCP SACK-Based Loss Recovery
- [RFC 3522](https://tools.ietf.org/html/rfc3522) — Eifel Detection
- Stevens, "TCP/IP Illustrated Vol. 1", Chapters 21-22: Retransmission, Timeout
- Allman & Paxson, "TCP Congestion Control" (RFC 2581)

---

> **Previous**: [04: TCP Segment Structure](04-tcp-segment-structure/README.md) | **Next**: [06: TCP Flow Control](06-tcp-flow-control/README.md)

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Data Link Layer (Module 04)](../04-data-link-layer/README.md) | Error Correction | FEC vs ARQ |
| [Application Layer (Module 08)](../08-application-layer/README.md) | Quic | QUIC reliability |


<div align="center">
**[⬆ Back to Top](#topic-05-tcp-reliability-sequence-numbers-acknowledgments-retransmission)** | **[📖 Module Index](../README.md)** | **[← Previous](../04-tcp-segment-structure/README.md)** | **[Next →](../06-tcp-flow-control/README.md)**
</div>
