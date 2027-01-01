[Home](../../README.md) > [Module 12: Network Performance & Congestion](../README.md) > **06. Quality of Service (QoS)**

---

## Module Index
- [← Previous: 05. Explicit Congestion Notification →](./05-explicit-congestion-notification/README.md) | [Next: 07. Traffic Engineering & Performance →](./07-traffic-engineering-performance/README.md)

---

## Quality of Service (QoS)

QoS provides differentiated treatment for different traffic classes, ensuring critical applications meet performance requirements while best-effort traffic uses remaining capacity.

### QoS Architecture Models

| Model | Approach | Scalability | Use Case |
|-------|----------|-------------|----------|
| **Best Effort** | No differentiation | Highest | Default Internet |
| **IntServ (Integrated Services)** | Per-flow RSVP reservations | Low (state per flow) | Guaranteed services |
| **DiffServ (Differentiated Services)** | Per-class, stateless core | High | ISP/Enterprise |
| **MPLS-TE / SR-TE** | Path engineering + DiffServ | Medium | Service provider |

### DiffServ Architecture (RFC 2474, 2475)

```mermaid
graph LR
    A[Traffic] --> B[Classifier]
    B --> C[Meter]
    C --> D[Marker]
    D --> E[Shaper/Dropper]
    E --> F[Queue/Schedule]
    F --> G[Output]
    
    style B fill:#ffcccc
    style C fill:#ffffcc
    style D fill:#ccffcc
```

**Components:**
- **Classifier**: Match packets (5-tuple, DSCP, interface)
- **Meter**: Measure rate (token bucket, srTCM, trTCM)
- **Marker**: Set DSCP (remark)
- **Shaper/Dropper**: Enforce profile
- **Scheduler**: WFQ, DRR, PQ, CBQ

### DSCP (Differentiated Services Code Point)

```
IP Header ToS/Traffic Class byte:
Bits 0-5: DSCP (6 bits = 64 values)
Bits 6-7: ECN
```

| Class | DSCP | Binary | PHB | Use Case |
|-------|------|--------|-----|----------|
| **CS0** | 0 | 000000 | Default | Best effort |
| **CS1** | 8 | 001000 | Low Priority | Scavenger |
| **AF11** | 10 | 001010 | Assured Forwarding | Low drop |
| **AF12** | 12 | 001100 | AF | Medium drop |
| **AF13** | 14 | 001110 | AF | High drop |
| **AF21-33** | 18-30 | 010xxx-011110 | AF | 4 classes × 3 drop |
| **EF** | 46 | 101110 | Expedited Forwarding | Voice, real-time |
| **CS6** | 48 | 110000 | Network Control | Routing protocols |
| **CS7** | 56 | 111000 | Network Control | Critical control |

**AF Drop Precedence:** AFx1 < AFx2 < AFx3 (lower = less likely dropped)

### Per-Hop Behaviors (PHB)

| PHB | RFC | Characteristics |
|-----|-----|-----------------|
| **Default (DF)** | 2474 | Best effort, FIFO |
| **Expedited Forwarding (EF)** | 3246 | Low loss, low delay, low jitter, guaranteed rate |
| **Assured Forwarding (AF)** | 2597 | 4 classes, 3 drop precedences each |
| **Class Selector (CS)** | 2474 | Backward compat with IP Precedence |

### Scheduling Algorithms

```mermaid
graph TD
    A[Scheduler] --> B{Work Conserving?}
    B -->|Yes| C[WFQ / DRR / SFQ]
    B -->|No| D[Priority / CBQ / HTB]
```

| Algorithm | Complexity | Fairness | Latency | Implementation |
|-----------|------------|----------|---------|----------------|
| **Strict Priority (PQ)** | O(1) | None | Low for high prio | Simple |
| **WFQ** | O(log n) | Per-flow | Bounded | Complex |
| **DRR** | O(1) | Per-class/flow | Good | Linux `tc` |
| **CBQ** | O(1) | Class-based | Variable | Linux `tc` |
| **HTB** | O(1) | Class-based | Good | Linux `tc` (recommended) |
| **FQ-CoDel** | O(1) | Per-flow + AQM | Excellent | Linux default |
| **CAKE** | O(1) | Triple isolation | Excellent | Linux 4.19+ |

### Traffic Conditioning: Token Bucket

```mermaid
graph LR
    A[Tokens arrive at rate r] --> B[Bucket size b]
    B --> C{Packet size ≤ tokens?}
    C -->|Yes| D[Conform: Remove tokens, Forward]
    C -->|No| E[Exceed: Mark/Drop/Queue]
```

**Parameters:**
- **CIR** (Committed Information Rate): Token arrival rate
- **CBS** (Committed Burst Size): Bucket depth
- **EIR/PIR** (Excess/Peak IR): Second bucket for burst
- **EBS/PIR**: Excess/Peak burst size

**Meter Types:**
- **srTCM** (Single Rate Three Color Marker): 1 rate, 2 buckets
- **trTCM** (Two Rate Three Color Marker): 2 rates, 2 buckets
- **Color**: Green (conform), Yellow (exceed), Red (violate)

### QoS in Practice: Linux `tc`

```bash
# HTB with 3 classes: Voice, Video, Best Effort
tc qdisc add dev eth0 root handle 1: htb default 30
tc class add dev eth0 parent 1: classid 1:1 htb rate 1gbit
tc class add dev eth0 parent 1:1 classid 1:10 htb rate 100mbit ceil 200mbit prio 1  # Voice
tc class add dev eth0 parent 1:1 classid 1:20 htb rate 300mbit ceil 500mbit prio 2  # Video
tc class add dev eth0 parent 1:1 classid 1:30 htb rate 100mbit ceil 1gbit prio 3   # BE

# Filters (DSCP-based)
tc filter add dev eth0 protocol ip parent 1:0 prio 1 u32 match u32 0xb8000000 0xfc000000 flowid 1:10  # EF
tc filter add dev eth0 protocol ip parent 1:0 prio 2 u32 match u32 0x88000000 0xfc000000 flowid 1:20  # AF4x
tc filter add dev eth0 protocol ip parent 1:0 prio 3 u32 match u32 0x00000000 0x00000000 flowid 1:30  # Default

# FQ-CoDel on each leaf
tc qdisc add dev eth0 parent 1:10 fq_codel
tc qdisc add dev eth0 parent 1:20 fq_codel
tc qdisc add dev eth0 parent 1:30 fq_codel
```

### QoS for Specific Applications

| Application | DSCP | Requirements | Queue Config |
|-------------|------|--------------|--------------|
| **VoIP (G.711)** | EF (46) | <150ms, <30ms jitter, <1% loss | Strict PQ or EF queue |
| **Video Conference** | AF41 (34) | <400ms, <50ms jitter, <0.1% loss | High priority WFQ |
| **Streaming Video** | AF31 (26) | <2s buffer, moderate jitter | Medium priority |
| **Gaming** | EF/AF41 | <100ms, low jitter | Low latency queue |
| **Trading/Financial** | CS6 (48) | Deterministic latency | Reserved bandwidth |
| **Network Control** | CS6/CS7 | Must not drop | Highest priority |

### Wireless QoS (802.11e / WMM)

| Access Category | Priority | DSCP Mapping | TXOP |
|-----------------|----------|--------------|------|
| **Voice (AC_VO)** | Highest | EF, CS6, CS7 | 1.5ms |
| **Video (AC_VI)** | High | AF4x, AF3x | 3.0ms |
| **Best Effort (AC_BE)** | Normal | Default, AF1x, AF2x | 0ms |
| **Background (AC_BK)** | Low | CS1, AF13 | 0ms |

### Cloud & Virtualized QoS

```mermaid
graph TD
    A[VM/App] --> B[vSwitch/OVS]
    B --> C[Physical NIC]
    C --> D[ToR Switch]
    D --> E[Fabric]
    
    B -.->|Traffic Class| F[QoS Policy]
    D -.->|DSCP Trust| F
```

**Challenges:**
- Hypervisor scheduling adds jitter
- vSwitch QoS (OVS: `qos` + `queue` tables)
- SR-IOV bypasses vSwitch (hardware QoS)
- Cloud provider limits (AWS: no QoS across AZs)

---

## Related Topics

- [Module 04: MAC Layer QoS (802.11e)](../../04-mac-layer/README.md) — Wireless prioritization
- [Module 08: RTP/RTCP & Real-time Transport](../../08-rtp-rtcp/README.md) — Media QoS requirements
- [Module 11: Network Device QoS Hardware](../../11-network-devices-architecture/README.md) — ASIC implementations
- [Module 14: Cloud Networking & QoS](../../14-virtualization-and-cloud-networking/README.md) — Cloud provider QoS

---

## Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [05. Explicit Congestion Notification →](./05-explicit-congestion-notification/README.md) | [Module 12: Network Performance & Congestion](../README.md) | [07. Traffic Engineering & Performance →](./07-traffic-engineering-performance/README.md) |