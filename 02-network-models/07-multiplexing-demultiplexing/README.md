# 07. Multiplexing & Demultiplexing

> **Navigation:** [Home](../../../README.md) > [Module 02](../README.md) > **Multiplexing & Demultiplexing**  
> **Previous:** [06. Addressing at Each Layer](../06-addressing-at-each-layer/README.md)  
> **Module Index:** [Module 02 Overview](../README.md)

---

## 🎯 Learning Objectives

- [ ] Define multiplexing and demultiplexing in networking context
- [ ] Identify the multiplexing key at each layer (L1–L4)
- [ ] Explain how multiple applications share one network interface
- [ ] Trace the 5-tuple demultiplexing path for TCP/UDP
- [ ] Understand statistical vs deterministic multiplexing
- [ ] Recognize head-of-line blocking and how QUIC solves it

---

## 📖 Core Concepts

| Term | Definition |
|------|------------|
| **Multiplexing (Mux)** | Combining multiple data streams into one shared channel at the **sender** |
| **Demultiplexing (Demux)** | Separating a combined stream back into original streams at the **receiver** |
| **Multiplexing Key** | The field(s) used to distinguish streams at a given layer |

```mermaid
flowchart LR
    subgraph Sender[Multiplexing at Sender]
        A1[App 1: HTTP] --> Mux
        A2[App 2: DNS] --> Mux
        A3[App 3: SSH] --> Mux
        Mux --> Net[Network Interface]
    end
    
    subgraph Receiver[Demultiplexing at Receiver]
        Net --> Demux
        Demux --> B1[App 1: HTTP]
        Demux --> B2[App 2: DNS]
        Demux --> B3[App 3: SSH]
    end
```

---

## 🔑 Multiplexing Keys by Layer

| Layer | Multiplexing Key | Demultiplexing Action |
|-------|------------------|----------------------|
| **L4 (Transport)** | **Port Numbers** (Src/Dst) + Protocol (TCP/UDP) | Deliver segment to correct socket/process |
| **L3 (Network)** | **Protocol Field** (IPv4) / **Next Header** (IPv6) | Deliver packet to TCP, UDP, ICMP, IPsec, etc. |
| **L2 (Data Link)** | **EtherType** (Ethernet) / **PID** (PPP) / **LSAP** (802.2 LLC) | Deliver frame to IPv4, IPv6, ARP, PPPoE, etc. |
| **L1 (Physical)** | **Frequency** (FDM), **Time Slot** (TDM), **Wavelength** (WDM), **Code** (CDM), **Spatial Stream** (MIMO) | Separate signals on shared medium |

---

## 🔄 Layer 4: Transport Multiplexing (Ports)

### The 5-Tuple (Flow Identifier)
```
Flow = (Protocol, Src IP, Dst IP, Src Port, Dst Port)
     = (TCP,      192.0.2.10,  192.0.2.1,   54321,      443)
```

### Demultiplexing Logic (Receiver Side)
```python
def demultiplex_packet(packet):
    # L3: Check Protocol / Next Header
    if packet.ip.protocol == 6:      # TCP
        return demultiplex_tcp(packet)
    elif packet.ip.protocol == 17:   # UDP
        return demultiplex_udp(packet)
    elif packet.ip.protocol == 1:    # ICMP
        return demultiplex_icmp(packet)
    # ... other protocols

def demultiplex_tcp(tcp_segment):
    # 5-tuple lookup in connection table
    key = (tcp_segment.src_ip, tcp_segment.dst_ip,
           tcp_segment.src_port, tcp_segment.dst_port)
    socket = connection_table.lookup(key)
    if socket:
        socket.receive_queue.put(tcp_segment.payload)
    else:
        # No listener → send RST (TCP) or ICMP Port Unreachable
        send_reset_or_icmp(tcp_segment)
```

### Connection Table (Simplified)
| Protocol | Src IP | Dst IP | Src Port | Dst Port | State | Socket/PID |
|----------|--------|--------|----------|----------|-------|------------|
| TCP | 192.0.2.10 | 192.0.2.1 | 54321 | 443 | ESTABLISHED | socket#12 (nginx) |
| TCP | 192.0.2.10 | 192.0.2.1 | 54322 | 443 | ESTABLISHED | socket#13 (nginx) |
| TCP | 192.0.2.10 | 192.0.2.1 | 54323 | 22 | ESTABLISHED | socket#14 (sshd) |
| UDP | 192.0.2.10 | 192.0.2.1 | 54324 | 53 | — | socket#15 (dig) |
| UDP | 192.0.2.10 | 192.0.2.1 | 54325 | 123 | — | socket#16 (ntpd) |

**Key Insight:** Same Dst Port (443) + Different Src Port = Different Connections = Different Sockets

### TCP vs UDP Demultiplexing
| Aspect | TCP | UDP |
|--------|-----|-----|
| **Stateful** | Yes (connection table) | No (stateless) |
| **Lookup Key** | 5-tuple | 4-tuple (no connection state) |
| **No Match** | Send RST | Send ICMP Port Unreachable |
| **Wildcard Listen** | `0.0.0.0:443` (all interfaces) | Same |
| **SO_REUSEPORT** | Multiple sockets, kernel load-balances | Same |

---

## 🔄 Layer 3: Network Multiplexing (Protocol Field)

### IPv4 Protocol Field (8 bits)
| Value | Protocol | Next Header |
|-------|----------|-------------|
| **1** | ICMP | ICMPv4 |
| **6** | **TCP** | TCP Segment |
| **17** | **UDP** | UDP Datagram |
| **41** | IPv6 Encapsulation | IPv6 Packet |
| **47** | GRE | GRE Payload |
| **50** | **IPsec ESP** | Encrypted Payload |
| **51** | **IPsec AH** | Auth Header |
| **58** | **ICMPv6** | ICMPv6 |
| **132** | **SCTP** | SCTP Chunk |

### IPv6 Next Header Chain (Extension Headers)
```
IPv6 Base Header (Next Header = 58)
    │
    ├── Hop-by-Hop Options (Next Header = 60)
    │       │
    │       ├── Destination Options (Next Header = 44)
    │       │       │
    │       │       ├── Routing Header (Next Header = 43)
    │       │       │       │
    │       │       │       ├── Fragment Header (Next Header = 6)
    │       │       │       │       │
    │       │       │       │       └── TCP (Next Header = 6) → Payload
    │       │       │       │
    │       │       │       └── (no fragment) → TCP → Payload
    │       │       │
    │       │       └── (no routing) → Fragment → TCP → Payload
    │       │
    │       └── (no dest opts) → Routing → Fragment → TCP → Payload
    │
    └── (no hop-by-hop) → Dest Opts → Routing → Fragment → TCP → Payload
```

**Demultiplexing:** Parser walks Next Header chain until reaching upper-layer protocol (TCP=6, UDP=17, ICMPv6=58).

---

## 🔄 Layer 2: Data Link Multiplexing (EtherType)

### Ethernet II EtherType (16 bits)
| Value (Hex) | Protocol | Description |
|-------------|----------|-------------|
| **0x0800** | **IPv4** | Internet Protocol v4 |
| **0x86DD** | **IPv6** | Internet Protocol v6 |
| **0x0806** | **ARP** | Address Resolution Protocol |
| **0x888E** | **802.1X** | EAPOL (Authentication) |
| **0x88CC** | **LLDP** | Link Layer Discovery Protocol |
| **0x88A8** | **802.1ad** | Provider Bridges (Q-in-Q) |
| **0x8100** | **802.1Q** | VLAN Tagged Frame (inner EtherType follows) |
| **0x8847** | **MPLS Unicast** | MPLS Label Stack |
| **0x8848** | **MPLS Multicast** | MPLS Label Stack |
| **0x88B5** | **PTP** | Precision Time Protocol |
| **0x88F7** | **802.1AS** | Time Synchronization |

### 802.1Q VLAN Tag (Adds 4 Bytes)
```
Standard Frame:     [Dst MAC][Src MAC][EtherType][Payload][FCS]
VLAN Tagged Frame:  [Dst MAC][Src MAC][0x8100][TCI=PCP+DEI+VID][EtherType][Payload][FCS]
                                                             ↑
                                                   Inner EtherType (0x0800, 0x86DD, etc.)
```

### PPP Protocol Field (16 bits)
| Value | Protocol |
|-------|----------|
| 0x0021 | IPv4 |
| 0x0057 | IPv6 |
| 0xC021 | LCP (Link Control) |
| 0x8021 | IPCP (IP Control) |
| 0x8057 | IPv6CP |

### IEEE 802.2 LLC (Legacy, Rare)
| Field | Value | Meaning |
|-------|-------|---------|
| DSAP | 0xAA | SNAP (Subnetwork Access Protocol) |
| SSAP | 0xAA | SNAP |
| Control | 0x03 | UI frame |
| OUI | 00:00:00 | Ethernet |
| PID | 0x0800 | IPv4 (same as EtherType) |

---

## 🔄 Layer 1: Physical Multiplexing

| Technique | Domain | Key | Example |
|-----------|--------|-----|---------|
| **FDM** (Frequency Division) | Frequency | Carrier frequency | Radio, DSL, Cable (DOCSIS), Optical (WDM) |
| **TDM** (Time Division) | Time | Time slot | T1/E1, SONET/SDH, GSM, Bluetooth |
| **WDM** (Wavelength Division) | Wavelength | Lambda (λ) | DWDM (100GHz spacing), CWDM (20nm) |
| **CDM** (Code Division) | Code | Spreading code | CDMA, GPS, 3G (UMTS), LoRa (CSS) |
| **OFDM** (Orthogonal Frequency Division) | Subcarriers | Subcarrier index | Wi-Fi (802.11a/g/n/ac/ax), 4G LTE, 5G NR, DOCSIS 3.1 |
| **MIMO** (Multiple Input Multiple Output) | Space | Spatial stream | 802.11n/ac/ax (MU-MIMO), 4G/5G |
| **SDM** (Space Division) | Space | Physical path | Multi-core fiber, parallel fibers |

### OFDM Example (Wi-Fi 6 / 802.11ax)
```
Channel (20 MHz) = 256 subcarriers (78.125 kHz spacing)
    ├── 234 Data subcarriers
    ├── 8 Pilot subcarriers
    ├── 14 Null/Guard subcarriers
    └── Allocation: RU (Resource Units) of 26/52/106/242/484/996 subcarriers
          → Different users on different RUs = OFDMA (multi-user)
```

---

## 📊 Multiplexing Types Comparison

| Type | Sharing Method | Efficiency | Fairness | Use Case |
|------|----------------|------------|----------|----------|
| **Statistical (Packet)** | On-demand, bursty | High (idle = free) | Best-effort | IP, Ethernet, Wi-Fi |
| **Deterministic (Circuit)** | Reserved slots | Low (idle = wasted) | Guaranteed | TDM, SONET, Circuit-switched voice |
| **Hybrid** | Reserved + burst | Medium | Configurable | MPLS TE, DiffServ, 5G URLLC |

---

## ⚠️ Head-of-Line (HoL) Blocking

### Problem: TCP HoL Blocking
```
TCP Stream (single ordered byte stream):
    Segment 1: [Data A] ✓ Delivered
    Segment 2: [Data B] ✗ LOST → Retransmit
    Segment 3: [Data C] ✓ Arrived → BLOCKED (waits for B)
    Segment 4: [Data D] ✓ Arrived → BLOCKED
```
**Result:** One lost packet blocks **all subsequent data** in that TCP connection.

### HTTP/1.1 HoL Blocking (Application Layer)
```
Connection: 1 TCP connection
    Request 1: GET /large-image.jpg → Slow response
    Request 2: GET /api/data.json → BLOCKED behind Request 1
```

### HTTP/2 HoL Blocking (Transport Layer)
```
Connection: 1 TCP connection
    Stream 1: GET /large-image.jpg → Packet loss
    Stream 2: GET /api/data.json → BLOCKED (TCP HoL)
```
**Fix:** HTTP/2 has stream multiplexing but **TCP still has HoL**.

### QUIC Solution (HTTP/3)
```
Connection: 1 UDP "connection" (QUIC)
    Stream 1: GET /large-image.jpg → Packet loss → Only Stream 1 blocked
    Stream 2: GET /api/data.json → INDEPENDENT → Delivered immediately
    Stream 3: GET /style.css → INDEPENDENT → Delivered immediately
```
**Key:** QUIC implements **per-stream reliability** over UDP — no transport HoL blocking.

---

## 🔀 Advanced Multiplexing Scenarios

### Connection Multiplexing (HTTP/2, gRPC)
```
Client                                                      Server
   │                                                          │
   ├── Stream 1 (HEADERS + DATA) ──────────────────────────→ │
   │                                                          │
   ├── Stream 2 (HEADERS) ─────────────────────────────────→ │
   │                                                          │
   │ ←────────────────── Stream 1 (HEADERS + DATA) ──────────┤
   │                                                          │
   │ ←────────────────── Stream 2 (HEADERS + DATA) ──────────┤
```
- Single TCP connection, multiple logical streams
- Header compression (HPACK/QPACK) reduces overhead

### TLS Session Multiplexing
```
TLS 1.2: 1 Record Layer → 1 Application Data stream
TLS 1.3: 1 Record Layer → 1 Application Data stream (same)
```
**Note:** TLS doesn't multiplex — it secures one stream. QUIC integrates TLS + multiplexing.

### IPsec Tunnel Multiplexing
```
Inner Flows (many 5-tuples)
    │
    ├── TCP 10.1.1.1:54321 → 10.2.2.2:443
    ├── UDP 10.1.1.1:54322 → 10.2.2.2:53
    └── ICMP 10.1.1.1 → 10.2.2.2
        │
        ▼
Outer Tunnel (single 5-tuple)
    ESP: 203.0.113.10 → 198.51.100.5 (SPI=0x12345678)
```
**Demultiplexing at Decapsulator:** SPI (Security Parameter Index) → SA → Decrypt → Inner 5-tuple

### VXLAN Multiplexing (Overlay)
```
Outer: UDP Src=Random, Dst=4789, VNI=5000
Inner: Ethernet Frame (any EtherType)
```
**Demultiplexing:** VTEP receives UDP 4789 → VNI lookup → Bridge to correct L2 segment

---

## ✅ Self-Check Questions

1. **Identify**: What multiplexing key does each layer use? L1, L2 (Ethernet), L3 (IPv4), L4 (TCP).
2. **Trace**: A packet arrives with IPv4 Protocol=6, TCP Dst Port=443. Trace demultiplexing from L1 to application.
3. **Explain**: How does a server handle 10,000 concurrent HTTPS connections on port 443?
4. **Compare**: Statistical vs Deterministic multiplexing — give one example each in networking.
5. **Analyze**: Why does HTTP/2 over TCP still suffer HoL blocking? How does QUIC fix it?
6. **Design**: You're building a protocol for real-time game state + chat. Which layer should multiplex them? Why?

---

## 🔗 Related Topics & Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Addressing at Each Layer](../06-addressing-at-each-layer/README.md) | 02 | Addresses are the multiplexing keys |
| [Data Units (PDU/SDU)](../05-data-units/README.md) | 02 | PDUs carry multiplexing keys |
| [Encapsulation & Decapsulation](../04-encapsulation-decapsulation/README.md) | 02 | How headers carry demux keys |
| [Layer Responsibilities Mapping](../03-layer-responsibilities-mapping/README.md) | 02 | Multiplexing as layer responsibility |
| [Transport Layer (TCP/UDP)](../../07-transport-layer/README.md) | 07 | **Port multiplexing, sockets, 5-tuple detail** |
| [Network Layer (IP)](../../05-network-layer/README.md) | 05 | **Protocol field, Next Header chain detail** |
| [Data Link Layer](../../04-data-link-layer/README.md) | 04 | **EtherType, VLAN, LLC multiplexing detail** |
| [Physical Layer](../../03-physical-layer/README.md) | 03 | **FDM/TDM/WDM/OFDM/MIMO detail** |
| [Application Layer Protocols](../../08-application-layer/README.md) | 08 | **HTTP/2, HTTP/3, QUIC multiplexing detail** |

---

## 📖 Key References

| Reference | Relevance |
|-----------|-----------|
| RFC 793 | TCP multiplexing (ports, connections) |
| RFC 768 | UDP multiplexing (ports) |
| RFC 791 | IPv4 Protocol field |
| RFC 8200 | IPv6 Next Header chain |
| IEEE 802.3 | EtherType multiplexing |
| RFC 9000 | QUIC stream multiplexing |
| RFC 7540 | HTTP/2 stream multiplexing |
| Saltzer 1984 | End-to-end arguments (multiplexing at edges) |

---

## 🧭 Navigation

| Previous | Next |
|----------|------|
| [06. Addressing at Each Layer](../06-addressing-at-each-layer/README.md) | [08. Protocol Data Units](../08-protocol-data-units/README.md) |