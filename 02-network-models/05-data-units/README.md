# 05. Data Units: PDU, SDU, PCI

> **Navigation:** [Home](../../../README.md) > [Module 02](../README.md) > **Data Units (PDU/SDU)**  
> **Previous:** [04. Encapsulation & Decapsulation](../04-encapsulation-decapsulation/README.md)  
> **Module Index:** [Module 02 Overview](../README.md)

---

## 🎯 Learning Objectives

- [ ] Define SDU, PCI, PDU and their relationship
- [ ] Name the PDU at each OSI/TCP/IP layer
- [ ] Explain how SDU becomes PDU at each layer
- [ ] Calculate overhead percentages for common protocols
- [ ] Distinguish between segment, datagram, packet, frame, cell

---

## 📖 Core Definitions

```mermaid
flowchart LR
    SDU[SDU<br/>Service Data Unit<br/>"Payload from above"] --> PCI[PCI<br/>Protocol Control Information<br/>Header + Trailer]
    PCI --> PDU[PDU<br/>Protocol Data Unit<br/>"Complete unit at this layer"]
    
    style SDU fill:#e3f2fd
    style PCI fill:#fff3e0
    style PDU fill:#e8f5e9
```

| Term | Full Name | Role | Analogy |
|------|-----------|------|---------|
| **SDU** | Service Data Unit | Data passed **down** from layer N+1 to layer N | The **letter** you put in an envelope |
| **PCI** | Protocol Control Information | Header/trailer added **by** layer N | The **envelope** with address, stamp, tracking |
| **PDU** | Protocol Data Unit | SDU + PCI = complete unit **at** layer N | The **mailed envelope** |

**Relationship:** `PDU_N = PCI_N + SDU_N` where `SDU_N = PDU_{N+1}`

---

## 📦 PDU Names by Layer (OSI & TCP/IP)

| OSI Layer | Layer Name | PDU Name | TCP/IP Layer | PDU Name |
|-----------|------------|----------|--------------|----------|
| **L7** | Application | **APDU** / Data / Message | L4/5 Application | **Data / Message** |
| **L6** | Presentation | **PPDU** / Data | (merged) | — |
| **L5** | Session | **SPDU** / Data | (merged) | — |
| **L4** | Transport | **TPDU** / **Segment** (TCP) / **Datagram** (UDP) | L4 Transport | **Segment** (TCP) / **Datagram** (UDP) |
| **L3** | Network | **NPDU** / **Packet** / Datagram | L3 Internet | **Packet** / **Datagram** |
| **L2** | Data Link | **DPDU** / **Frame** / **Cell** (ATM) | L2 Net Access | **Frame** |
| **L1** | Physical | **Bits** / **Symbols** / **Codewords** | L1 Physical* | **Bits** / **Symbols** |

> **Key Distinctions:**
> - **Segment**: Connection-oriented transport (TCP) — sequenced, reliable
> - **Datagram**: Connectionless transport (UDP) or network layer (IP) — independent units
> - **Packet**: Generic network-layer unit (sometimes = datagram)
> - **Frame**: Data-link unit with header + trailer (FCS)
> - **Cell**: Fixed-size frame (ATM = 53 bytes: 5B header + 48B payload)

---

## 🔄 SDU→PDU Transformation at Each Layer

### Layer 4: Transport
```
SDU (from L5/6/7):  Application Data (e.g., 10 KB HTTP response)
PCI (TCP Header):   20-60 bytes (ports, seq, ack, flags, window, options)
PDU (TCP Segment):  Header + Data → MSS-limited chunks (e.g., 1460B each)
```

| Protocol | PDU Name | Max Payload (typical) | Sequencing |
|----------|----------|----------------------|------------|
| **TCP** | Segment | MSS (typically 1460B) | Byte stream (sequence numbers) |
| **UDP** | Datagram | 65,507B (theoretical) / MTU-limited | None (independent) |
| **SCTP** | Chunk (in packet) | MTU-limited | Stream sequence numbers |
| **QUIC** | Packet (contains frames) | MTU-limited | Packet number + stream offsets |

### Layer 3: Network
```
SDU (from L4):      TCP Segment (e.g., 1460B)
PCI (IPv4 Header):  20-60 bytes (addresses, TTL, protocol, flags, frag offset)
PDU (IPv4 Packet):  Header + Segment → may fragment if > MTU
```

| Protocol | PDU Name | Addressing | Fragmentation |
|----------|----------|------------|---------------|
| **IPv4** | Packet / Datagram | 32-bit IP | Router + host |
| **IPv6** | Packet | 128-bit IP | Host only (no router frag) |
| **ICMP** | Message (in IP packet) | IP addresses | Inherits IP |
| **IPsec ESP** | Packet | IP addresses | After encryption |

### Layer 2: Data Link
```
SDU (from L3):       IPv4 Packet (e.g., 1500B)
PCI (Ethernet):      14B Header (MACs, EtherType) + 4B FCS Trailer
PDU (Ethernet Frame): 64-1518 bytes (min 64B including FCS)
```

| Technology | PDU Name | Header | Trailer | Min/Max Size |
|------------|----------|--------|---------|--------------|
| **Ethernet (802.3)** | Frame | 14B (Dst/Src MAC, Type) | 4B FCS | 64B / 1518B (1522B with VLAN) |
| **Wi-Fi (802.11)** | Frame | 24-30B (FC, Addrs, Seq, QoS) | 4B FCS | Variable |
| **PPP** | Frame | 2-4B (Flag, Addr, Ctrl, Protocol) | 2-4B FCS + Flag | Variable |
| **ATM** | **Cell** | 5B (VPI/VCI, PT, CLP, HEC) | None | **Fixed 53B** |
| **MPLS** | Labeled Packet | 4B per label (Label, Exp, S, TTL) | None | Added to L2 frame |

### Layer 1: Physical
```
SDU (from L2):     Ethernet Frame bits
PCI (Physical):    Preamble, SFD, Line Coding, Modulation
PDU (Physical):    Symbols on medium (electrical, optical, radio)
```

| Medium | PDU Name | Encoding | Synchronization |
|--------|----------|----------|-----------------|
| **Ethernet (Cu)** | Symbols | 4B/5B (100M), 8B/10B (1G), 64B/66B (10G+) | Preamble + SFD |
| **Ethernet (Fiber)** | Light Pulses | 64B/66B, 256B/257B | Training patterns |
| **Wi-Fi** | OFDM Symbols | BPSK/QPSK/QAM + OFDM | PLCP Preamble |
| **5G NR** | Resource Elements | OFDM + LDPC | DMRS, SSB |
| **SONET/SDH** | Frames (STS-N/STM-N) | Scrambled NRZ | A1/A2 framing bytes |

---

## 📊 Overhead Analysis: HTTP over Ethernet

```
Application Data:     1,460 bytes (1 MSS)
    │
    ├── TCP Header:      20 bytes (no options)
    │    └── TCP Segment: 1,480 bytes
    │
    ├── IPv4 Header:     20 bytes
    │    └── IPv4 Packet: 1,500 bytes
    │
    ├── Ethernet Header: 14 bytes
    ├── Ethernet FCS:     4 bytes
    │    └── Ethernet Frame: 1,518 bytes
    │
    ├── Preamble:         7 bytes
    ├── SFD:              1 byte
    ├── IFG:             12 bytes (96 bit times)
    │    └── Wire Bytes: 1,538 bytes
```

| Layer | Payload | Overhead | Overhead % | Cumulative Overhead |
|-------|---------|----------|------------|---------------------|
| L7 (App) | 1,460 | — | — | — |
| L4 (TCP) | 1,460 | 20 | **1.35%** | 1.35% |
| L3 (IPv4) | 1,480 | 20 | **1.33%** | 2.65% |
| L2 (Eth) | 1,500 | 18 | **1.19%** | 3.80% |
| L1 (Wire) | 1,518 | 20 | **1.30%** | **5.03%** |

**With TCP Options (Timestamps + SACK + WS):**
- TCP Header: 32-40 bytes → **+0.8-1.3%** more overhead

**With IPv6 (40B base header):**
- IPv6 Header: 40 bytes → **+1.3%** vs IPv4

**With VLAN Tag (802.1Q):**
- +4 bytes in L2 header → **+0.26%**

**With IPsec ESP (Tunnel Mode):**
- ESP Header: 8B, IV: 8-16B, Trailer: 2B, Auth: 12-16B → **~36-42B** added

---

## 📏 MTU vs MSS vs Payload Sizes

| Parameter | Definition | Typical Value | Calculation |
|-----------|------------|---------------|-------------|
| **MTU** | Maximum Transmission Unit (L2 payload) | 1,500B (Ethernet) | Link layer property |
| **MSS** | Maximum Segment Size (L4 payload) | 1,460B | MTU - IP header - TCP header = 1500 - 20 - 20 |
| **Path MTU** | Min MTU along path | Variable | PMTUD discovers it |
| **Jumbo Frames** | MTU > 1500B | 9,000B | MTU - 40 = 8,960B MSS |

### Common MTU Values
| Link Type | MTU | MSS (TCP/IPv4) | MSS (TCP/IPv6) |
|-----------|-----|----------------|----------------|
| Ethernet (std) | 1,500 | 1,460 | 1,440 |
| Ethernet (jumbo) | 9,000 | 8,960 | 8,940 |
| Wi-Fi (802.11) | 2,304 | 2,264 | 2,244 |
| PPPoE | 1,492 | 1,452 | 1,432 |
| IPsec VPN | ~1,400 | 1,360 | 1,340 |
| IPv6 Minimum | 1,280 | N/A | 1,240 |

---

## 🔀 Special PDU Types

### Control PDUs (No Upper-Layer Payload)
| Layer | Control PDU | Purpose |
|-------|-------------|---------|
| **L4** | TCP SYN, SYN-ACK, ACK, FIN, RST | Connection management |
| **L4** | UDP — none (all carry payload) | — |
| **L3** | ICMP Echo Request/Reply, Destination Unreachable, Time Exceeded | Errors, diagnostics |
| **L3** | OSPF Hello, LSA, BGP Open/Keepalive/Update | Routing protocol |
| **L2** | Ethernet PAUSE, LLDP, STP BPDU | Flow control, discovery, topology |
| **L1** | Ethernet Idle (/I/ ordered sets), Wi-Fi Beacon | Link maintenance |

### Fragmentation PDUs
| Layer | Fragment PDU | Reassembly |
|-------|--------------|------------|
| **L3 (IPv4)** | Fragmented IP Packets (MF=1, Offset>0) | Destination host only |
| **L3 (IPv6)** | Fragment Header + Fragmented Payload | Destination host only |
| **L2** | Not standard (but 802.11 A-MSDU aggregates frames) | Receiver |

---

## ✅ Self-Check Questions

1. **Define**: What is the difference between SDU, PCI, and PDU?
2. **Name**: What is the PDU called at each layer: L4 (TCP), L4 (UDP), L3 (IP), L2 (Ethernet), L1?
3. **Calculate**: 10 KB application data → how many TCP segments (MSS=1460)? Total wire bytes with Ethernet/IPv4/TCP headers?
3. **Distinguish**: Segment vs Datagram vs Packet vs Frame vs Cell — give one example each.
4. **Analyze**: Why does ATM use fixed 53-byte cells? What problem does it solve?
5. **Overhead**: For a 64-byte TCP segment (tiny), what % is overhead on the wire?

---

## 🔗 Related Topics & Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Encapsulation & Decapsulation](../04-encapsulation-decapsulation/README.md) | 02 | How SDU/PCI/PDU work in practice |
| [Protocol Data Units](../08-protocol-data-units/README.md) | 02 | Detailed header structures per protocol |
| [Addressing at Each Layer](../06-addressing-at-each-layer/README.md) | 02 | Address fields in each PDU |
| [Physical Layer](../../03-physical-layer/README.md) | 03 | **L1 symbols, encoding, line codes** |
| [Data Link Layer](../../04-data-link-layer/README.md) | 04 | **L2 framing, frame formats, FCS** |
| [Network Layer (IP)](../../05-network-layer/README.md) | 05 | **L3 packet structure, fragmentation** |
| [Transport Layer (TCP/UDP)](../../07-transport-layer/README.md) | 07 | **L4 segment/datagram structure, MSS** |

---

## 📖 Key References

| Reference | Relevance |
|-----------|-----------|
| ISO/IEC 7498-1 | OSI PDU/SDU definitions |
| RFC 791 | IPv4 packet format |
| RFC 793 | TCP segment format |
| RFC 8200 | IPv6 packet format |
| RFC 894 | IP over Ethernet framing |
| IEEE 802.3 | Ethernet frame format |
| ITU-T I.361 | ATM cell format |

---

## 🧭 Navigation

| Previous | Next |
|----------|------|
| [04. Encapsulation & Decapsulation](../04-encapsulation-decapsulation/README.md) | [06. Addressing at Each Layer](../06-addressing-at-each-layer/README.md) |