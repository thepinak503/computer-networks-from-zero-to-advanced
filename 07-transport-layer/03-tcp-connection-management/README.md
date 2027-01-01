# Topic 03: TCP Connection Management

> **Module**: [07 - Transport Layer](../README.md) | **Status**: 📋 Planned | **Prerequisites**: [Topic 01: Transport Layer Services](01-transport-layer-services/README.md), [Topic 02: UDP](02-udp/README.md)

---

## 📖 Overview

TCP is a connection-oriented protocol requiring explicit connection establishment and termination. This topic covers the **3-way handshake** for connection setup, the **4-way teardown** for graceful closure, the TCP state machine, and edge cases like simultaneous open/close.

---

## 🎯 Learning Objectives

- [ ] Explain the 3-way handshake: SYN, SYN-ACK, ACK
- [ ] Detail the 4-way teardown: FIN, ACK, FIN, ACK
- [ ] Draw and interpret the TCP state machine
- [ ] Analyze simultaneous open and simultaneous close scenarios
- [ ] Understand TIME_WAIT state purpose and duration
- [ ] Explain SYN flood attacks and mitigations (SYN cookies)
- [ ] Calculate Initial Sequence Number (ISN) generation

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [02: UDP](02-udp/README.md) | [Module 07](../README.md) | [04: TCP Segment Structure](04-tcp-segment-structure/README.md) |

**Breadcrumb**: [Home](../../README.md) > [Module 07](../README.md) > TCP Connection Management

---

## 🔗 Related Topics

| Topic | Module | Relationship |
|-------|--------|--------------|
| [HTTP](../08-application-layer/08.3-http/README.md) | 08 | Uses TCP connections |
| [SYN Floods](../09-network-security/09.8-ddos-mitigation/README.md) | 09 | Security attack on handshake |
| [Firewalls](../09-network-security/09.4-firewall-technologies/README.md) | 09 | Connection tracking |
| [NAT](../05-network-layer/05.13-nat-pat/README.md) | 05 | Connection state in middleboxes |

---

## 📚 Key Concepts

### 3-Way Handshake (Connection Establishment)

```mermaid
sequenceDiagram
    participant Client
    participant Server
    
    Note over Client: CLOSED
    Note over Server: LISTEN
    
    Client->>Server: SYN (seq=x, MSS, WS, SACK-perm, TS)
    Note over Client: SYN_SENT
    Note over Server: SYN_RCVD
    
    Server->>Client: SYN-ACK (seq=y, ack=x+1, MSS, WS, SACK-perm, TS)
    Note over Server: SYN_RCVD
    
    Client->>Server: ACK (seq=x+1, ack=y+1)
    Note over Client: ESTABLISHED
    Note over Server: ESTABLISHED
    
    Note right of Client: Connection Established
```

**Step-by-Step**:

| Step | Packet | Flags | Sequence | Acknowledgment | Purpose |
|------|--------|-------|----------|----------------|---------|
| 1 | Client → Server | SYN | ISN<sub>c</sub> = x | — | Initiate, send options |
| 2 | Server → Client | SYN, ACK | ISN<sub>s</sub> = y | x + 1 | Acknowledge, send options |
| 3 | Client → Server | ACK | x + 1 | y + 1 | Confirm, may carry data |

**Key Points**:
- **ISN (Initial Sequence Number)**: Randomized per RFC 6528 to prevent spoofing
- **SYN consumes 1 sequence number** → ACK = ISN + 1
- **Options negotiated**: MSS, Window Scale, SACK-permitted, Timestamps
- **Data on 3rd packet**: Allowed (TCP Fast Open — RFC 7413)

### 4-Way Teardown (Connection Termination)

```mermaid
sequenceDiagram
    participant Client
    participant Server
    
    Note over Client,Server: ESTABLISHED
    
    Client->>Server: FIN (seq=u, ack=v)
    Note over Client: FIN_WAIT_1
    
    Server->>Client: ACK (seq=v, ack=u+1)
    Note over Client: FIN_WAIT_2
    Note over Server: CLOSE_WAIT
    
    Server->>Client: FIN (seq=w, ack=u+1)
    Note over Server: LAST_ACK
    
    Client->>Server: ACK (seq=u+1, ack=w+1)
    Note over Client: TIME_WAIT (2*MSL)
    Note over Server: CLOSED
    
    Note over Client: CLOSED (after 2*MSL)
```

**Step-by-Step**:

| Step | Packet | Flags | State Transition |
|------|--------|-------|------------------|
| 1 | Active closer → Passive | FIN | ESTABLISHED → FIN_WAIT_1 |
| 2 | Passive → Active | ACK | FIN_WAIT_1 → FIN_WAIT_2 / CLOSE_WAIT |
| 3 | Passive → Active | FIN | CLOSE_WAIT → LAST_ACK |
| 4 | Active → Passive | ACK | FIN_WAIT_2 → TIME_WAIT / LAST_ACK → CLOSED |

**FIN consumes 1 sequence number** (like SYN)

### TCP State Machine

```mermaid
stateDiagram-v2
    [*] --> CLOSED
    CLOSED --> LISTEN : passive open (listen)
    CLOSED --> SYN_SENT : active open (connect)
    
    LISTEN --> SYN_RCVD : recv SYN, send SYN+ACK
    LISTEN --> CLOSED : close
    
    SYN_SENT --> SYN_RCVD : recv SYN, send SYN+ACK
    SYN_SENT --> ESTABLISHED : recv SYN+ACK, send ACK
    SYN_SENT --> CLOSED : close / timeout
    
    SYN_RCVD --> ESTABLISHED : recv ACK
    SYN_RCVD --> FIN_WAIT_1 : close (active)
    SYN_RCVD --> LISTEN : recv RST
    SYN_RCVD --> CLOSED : timeout
    
    ESTABLISHED --> FIN_WAIT_1 : close (active)
    ESTABLISHED --> CLOSE_WAIT : recv FIN
    
    FIN_WAIT_1 --> FIN_WAIT_2 : recv ACK
    FIN_WAIT_1 --> CLOSING : recv FIN
    FIN_WAIT_1 --> TIME_WAIT : recv FIN+ACK
    
    FIN_WAIT_2 --> TIME_WAIT : recv FIN
    
    CLOSE_WAIT --> LAST_ACK : close (passive)
    
    CLOSING --> TIME_WAIT : recv ACK
    
    LAST_ACK --> CLOSED : recv ACK
    
    TIME_WAIT --> CLOSED : timeout (2*MSL)
```

### Simultaneous Open & Close

**Simultaneous Open** (both sides send SYN):
```mermaid
sequenceDiagram
    participant A
    participant B
    A->>B: SYN (seq=x)
    B->>A: SYN (seq=y)
    A->>B: SYN-ACK (seq=x, ack=y+1)
    B->>A: SYN-ACK (seq=y, ack=x+1)
    A->>B: ACK (ack=y+1)
    B->>A: ACK (ack=x+1)
    Note over A,B: Single connection established
```
- Both transition: CLOSED → SYN_SENT → SYN_RCVD → ESTABLISHED
- Results in **one** connection (not two)

**Simultaneous Close** (both send FIN):
```mermaid
sequenceDiagram
    participant A
    participant B
    A->>B: FIN
    B->>A: FIN
    A->>B: ACK
    B->>A: ACK
    Note over A,B: Both go FIN_WAIT_1 → CLOSING → TIME_WAIT → CLOSED
```

---

## ⏱️ TIME_WAIT State

**Purpose**:
1. **Ensure final ACK delivered** — if lost, peer retransmits FIN
2. **Prevent old duplicates** — wait 2×MSL so delayed segments expire

**Duration**: 2 × MSL (Maximum Segment Lifetime)
- **MSL** = 60 seconds (RFC 793) → **TIME_WAIT = 120 seconds**
- Linux: `tcp_fin_timeout` (default 60s) controls FIN_WAIT_2, not TIME_WAIT
- TIME_WAIT fixed at 60s in Linux (TCP_TIMEWAIT_LEN)

**Implications**:
- Port unavailable for 2×MSL after close
- `SO_REUSEADDR` allows reuse in TIME_WAIT (with caveats)
- High connection churn → port exhaustion

---

## 🛡️ SYN Flood Attacks & Mitigations

**Attack**: Attacker sends many SYN, never completes handshake → server SYN queue fills → legitimate connections dropped.

```mermaid
graph LR
    A[Attacker] -->|SYN x1000| B[Server]
    B -->|SYN-ACK| A
    A -.->|No ACK| B
    B -->|SYN Queue Full| C[Legitimate Client]
    C -.->|SYN Dropped| B
```

**Mitigations**:

| Technique | Description |
|-----------|-------------|
| **SYN Cookies** (RFC 4987) | Encode state in ISN; no queue entry until ACK received |
| **SYN Cache** | Compressed state storage (FreeBSD) |
| **SYN Proxy** | Firewall completes handshake, forwards to server |
| **Increase Backlog** | `somaxconn`, `tcp_max_syn_backlog` |
| **Reduce SYN-ACK Retries** | `tcp_synack_retries` (default 5) |
| **TCP Fast Open** | Cookie-based, allows data in SYN |

**SYN Cookie Algorithm**:
```
ISN = hash(src_ip, src_port, dst_ip, dst_port, secret) + time_counter
```
- On ACK: verify cookie, reconstruct state if valid

---

## 🔢 ISN Generation (RFC 6528)

**Requirements**:
- Unpredictable (prevent spoofing)
- Monotonically increasing (prevent overlap)
- Per-connection uniqueness

**Algorithm**:
```
ISN = MD5(secret, src_ip, dst_ip, src_port, dst_port) + 4μs_timer
```
- `secret`: Per-boot random value
- `4μs_timer`: Increments every 4 microseconds (~6.8 hours to wrap)

---

## 🧪 Hands-On: Connection Analysis

```bash
# Capture handshake
tcpdump -i eth0 -n 'tcp[tcpflags] & (tcp-syn|tcp-fin) != 0'

# View connection states
ss -tan state all
netstat -tan

# Watch state transitions
watch -n1 'ss -tan state time-wait | wc -l'

# SYN cookie status
sysctl net.ipv4.tcp_syncookies
# 1 = enabled

# Tune SYN backlog
sysctl net.ipv4.tcp_max_syn_backlog=2048
sysctl net.core.somaxconn=1024

# TIME_WAIT tuning (caution!)
sysctl net.ipv4.tcp_tw_reuse=1    # Reuse for outgoing (safe with timestamps)
# sysctl net.ipv4.tcp_tw_recycle=1  # DEPRECATED - breaks NAT
```

### Wireshark Filters
```
tcp.flags.syn == 1 && tcp.flags.ack == 0    # SYN only
tcp.flags.syn == 1 && tcp.flags.ack == 1    # SYN-ACK
tcp.flags.fin == 1                          # FIN
tcp.flags.reset == 1                        # RST
tcp.analysis.flags                          # Retransmissions, OOO, etc.
```

---

## 📝 Summary

- **3-way handshake**: SYN → SYN-ACK → ACK (negotiates options, ISN)
- **4-way teardown**: FIN → ACK → FIN → ACK (half-close possible)
- **State machine**: 11 states, transitions driven by segments/timeouts
- **Simultaneous open/close**: Single connection, both sides active
- **TIME_WAIT**: 2×MSL (120s) to ensure reliable termination
- **SYN floods**: Exploit SYN_RCVD queue; mitigated by SYN cookies
- **ISN**: Cryptographically generated per RFC 6528

---

## 🔍 Check Your Understanding

<details>
<summary>Click to reveal questions</summary>

1. Why does SYN consume a sequence number? What about ACK?
2. Can data be sent with the first SYN? With the third ACK?
3. What is the difference between FIN_WAIT_1 and FIN_WAIT_2?
4. Why does TIME_WAIT last 2×MSL instead of just MSL?
5. How does simultaneous open avoid creating two connections?
6. What happens if the final ACK in teardown is lost?
7. Explain how SYN cookies work without storing per-connection state.

</details>

---

## 📚 Further Reading

- [RFC 793](https://tools.ietf.org/html/rfc793) — TCP Specification (Connection Management)
- [RFC 1122](https://tools.ietf.org/html/rfc1122) — Host Requirements (TCP)
- [RFC 6528](https://tools.ietf.org/html/rfc6528) — Defending Against Sequence Number Attacks
- [RFC 4987](https://tools.ietf.org/html/rfc4987) — TCP SYN Flooding Attacks and Common Mitigations
- [RFC 7413](https://tools.ietf.org/html/rfc7413) — TCP Fast Open
- Stevens, "TCP/IP Illustrated Vol. 1", Chapter 18: TCP Connection Establishment/Termination

---

> **Previous**: [02: UDP](02-udp/README.md) | **Next**: [04: TCP Segment Structure](04-tcp-segment-structure/README.md)