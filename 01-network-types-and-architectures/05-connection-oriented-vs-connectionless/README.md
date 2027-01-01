# 01.5 Connection-Oriented vs Connectionless

> **Module:** [01 Network Types & Architectures](../README.md) | **Topic:** 5 of 8 | **Estimated Time:** 45 min

---

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Distinguish connection-oriented (virtual circuit) vs connectionless (datagram) service models
- [ ] Map protocols to each model: TCP/SCTP vs UDP/IP, X.25/Frame Relay/ATM vs IP
- [ ] Analyze trade-offs: state, overhead, reliability, mobility, multicast
- [ ] Understand how connectionless IP + connection-oriented TCP creates the Internet service model

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [04. Circuit vs Packet Switching](../04-circuit-vs-packet-switching/README.md) | [Module 01: Network Types & Architectures](../README.md) | [06. Service Models](../06-service-models/README.md) |

**Breadcrumb:** [Home](../../../README.md) > [Module 01](../README.md) > **01.5 Connection-Oriented vs Connectionless**

---

## 📖 Related Topics

| Module | Topic | Connection |
|--------|-------|------------|
| [04 Circuit vs Packet Switching](../04-circuit-vs-packet-switching/README.md) | Switching Modes | Virtual circuit = connection-oriented at network layer |
| [07 Transport Layer](../07-transport-layer/README.md) | TCP vs UDP | Connection-oriented (TCP) vs connectionless (UDP) at L4 |
| [06 Routing](../06-routing/README.md) | Forwarding | Connectionless forwarding (IP) vs label switching (MPLS) |
| [09 Network Security](../09-network-security/README.md) | Firewalls / State | Stateful (connection-oriented) vs stateless inspection |

---

## 🔗 Core Distinction

```mermaid
graph TB
    subgraph CO["Connection-Oriented\n(Virtual Circuit)"]
        CO1[Setup Phase] --> CO2[Data Phase]
        CO2 --> CO3[Teardown Phase]
        CO1 -.->|Signaling\nReserves State| CO2
        classDef co fill:#e3f2fd;
        class CO1,CO2,CO3 co;
    end
    
    subgraph CL["Connectionless\n(Datagram)"]
        CL1[Packet 1] --> CL2[Network]
        CL3[Packet 2] --> CL2
        CL4[Packet N] --> CL2
        CL2 -.->|No State\nPer-Packet Routing| CL2
        classDef cl fill:#e8f5e9;
        class CL1,CL2,CL3,CL4 cl;
    end
    
    style CO fill:#e3f2fd
    style CL fill:#e8f5e9
```

| Aspect | **Connection-Oriented** | **Connectionless** |
|---|---|---|
| **Setup Required** | Yes (3-way handshake, signaling) | No — send immediately |
| **Network State** | Per-connection (VCID, buffers, sequencing) | **None** — stateless forwarding |
| **Addressing** | Connection ID (VCID, label, port tuple) | Full destination address per packet |
| **Routing** | Fixed path for duration | Per-packet (can change mid-flow) |
| **Sequencing** | In-order delivery guaranteed | Not guaranteed (reordering possible) |
| **Reliability** | Often built-in (ACK, retransmit) | Best-effort (unreliable) |
| **Flow Control** | Window-based, explicit | None (or via upper layer) |
| **Multicast** | Complex (separate VC per receiver) | Natural (single packet, multiple destinations) |
| **Mobility** | Hard (path pinned) | Easy (packets follow new route) |
| **Overhead** | Setup/teardown + per-packet VCID | Per-packet full address + headers |
| **Failure Recovery** | Re-establish connection | Automatic (routing converges) |

---

## 📚 Protocol Mapping

| Layer | Connection-Oriented | Connectionless |
|---|---|---|
| **L7 Application** | gRPC (HTTP/2), WebSocket, MQTT | HTTP/1.x, DNS, CoAP, Syslog |
| **L4 Transport** | **TCP**, SCTP, QUIC (streams) | **UDP**, DCCP, UDP-Lite |
| **L3 Network** | X.25, Frame Relay, ATM, MPLS LSP, SR | **IP (v4/v6)**, IPX, CLNP |
| **L2 Data Link** | PPP, HDLC, LLC Type 2 | Ethernet, Wi-Fi, Frame Relay (DLCI) |

---

## 🔄 Connection-Oriented Deep Dive

### TCP (Transport Layer Connection-Oriented)
```mermaid
sequenceDiagram
    participant Client
    participant Server
    
    Note over Client,Server: Connection Establishment (3-Way Handshake)
    Client->>Server: SYN (seq=x)
    Server-->>Client: SYN+ACK (seq=y, ack=x+1)
    Client->>Server: ACK (ack=y+1)
    
    Note over Client,Server: Data Transfer (Reliable, Ordered)
    Client->>Server: Data (seq=x+1)
    Server-->>Client: ACK (ack=x+len+1)
    
    Note over Client,Server: Connection Termination (4-Way)
    Client->>Server: FIN (seq=u)
    Server-->>Client: ACK (ack=u+1)
    Server-->>Client: FIN (seq=v)
    Client->>Server: ACK (ack=v+1)
```

**TCP State Machine:**
```
CLOSED → SYN_SENT → SYN_RCVD → ESTABLISHED → FIN_WAIT_1 → FIN_WAIT_2 → TIME_WAIT → CLOSED
                    ↓                    ↓
              (simultaneous)        (passive close)
```

### Network-Layer Virtual Circuits

| Technology | VC Identifier | Setup Protocol | Use Case |
|---|---|---|---|
| **X.25** | LCN (Logical Channel Number) | CALL REQUEST/ACCEPT | Legacy WAN, CCITT |
| **Frame Relay** | DLCI (Data Link Connection ID) | LMI / Static | 1990s WAN (obsolete) |
| **ATM** | VPI/VCI (Virtual Path/Channel ID) | UNI Signaling (Q.2931) | 1990s-2000s backbone |
| **MPLS** | Label (20-bit) | LDP, RSVP-TE, BGP-LU, SR | Modern WAN, VPN, TE |
| **Segment Routing** | SID (Segment ID) | IGP (OSPF/IS-IS) + SR | Modern, no signaling |

---

## 📦 Connectionless Deep Dive

### IP (Network Layer Connectionless)
- **Datagram:** Self-contained, independently routed
- **No Setup:** Send to destination IP immediately
- **Best-Effort:** No delivery guarantee, no ordering, no flow control
- **Fragmentation:** IPv4 (router), IPv6 (source only, PMTUD)
- **TTL/Hop Limit:** Prevents infinite loops

```mermaid
graph LR
    Src[Source\n10.0.0.1] --> R1[Router 1]
    R1 --> R2[Router 2]
    R2 --> R3[Router 3]
    R3 --> Dst[Dest\n192.168.1.5]
    
    R1 -.->|Route Change| R4[Router 4]
    R4 --> R3
    
    style Src fill:#e8f5e9
    style Dst fill:#e8f5e9
```

### UDP (Transport Layer Connectionless)
- **Minimal Header:** 8 bytes (src/dst port, length, checksum)
- **No State:** Fire-and-forget
- **Use Cases:** DNS, DHCP, NTP, streaming, gaming, QUIC (builds reliability on top)

---

## ⚖️ The Internet's Hybrid Model

**IP (Connectionless) + TCP (Connection-Oriented) = Internet Service Model**

```mermaid
graph TB
    App[Application]
    TCP[TCP\nConnection-Oriented\nReliable, Ordered, Flow Control]
    IP[IP\nConnectionless\nBest-Effort, Stateless]
    Link[Link Layer]
    
    App --> TCP
    TCP --> IP
    IP --> Link
    
    classDef co fill:#e3f2fd;
    classDef cl fill:#e8f5e9;
    class TCP co;
    class IP cl;
```

### Why This Combination Works

| Problem | Connectionless IP Solves | Connection-Oriented TCP Solves |
|---|---|---|
| **Scalability** | Stateless routers → massive scale | Per-connection state only at endpoints |
| **Heterogeneity** | Runs over Ethernet, Wi-Fi, SONET, satellite | Uniform byte stream to application |
| **Failure Recovery** | Routing converges, packets reroute | Retransmits lost segments, recovers |
| **Mobility** | Packets follow new route (Mobile IP) | Connection survives handoff (MPTCP) |
| **Multicast** | Native IP multicast | Application-layer (or QUIC DATAGRAM) |

---

## 🎯 Design Decision Guide

<details>
<summary>📋 <strong>When to Choose Which</strong></summary>

| Requirement | Choose Connection-Oriented | Choose Connectionless |
|---|---|---|
| **Reliable ordered delivery** | ✅ TCP, SCTP, QUIC | ❌ (build on top) |
| **Ultra-low latency (no setup)** | ❌ | ✅ UDP, raw IP |
| **Multicast / Broadcast** | ❌ Complex | ✅ Native IP multicast |
| **High mobility / handoff** | ❌ (except MPTCP) | ✅ Stateless |
| **Simple implementation** | ❌ State machine | ✅ Minimal |
| **Firewall / NAT friendly** | ✅ Stateful tracking | ⚠️ Hole punching needed |
| **QoS / Reservation** | ✅ RSVP, IntServ, TSN | ⚠️ DiffServ (per-hop) |
| **Massive scale (IoT)** | ❌ State explosion | ✅ CoAP, MQTT-SN over UDP |

</details>

---

## ✅ Knowledge Check

<details>
<summary>📝 <strong>Quick Quiz</strong></summary>

1. **What happens to a TCP connection when a router on the path fails?**
   - A) Connection breaks, application must reconnect
   - B) IP routing converges; TCP retransmits lost segments; connection survives
   - C) TCP detects failure instantly via keepalive
   - D) Connection switches to UDP automatically

2. **Which protocol is connectionless at Layer 3 but often carries connection-oriented Layer 4?**
   - A) TCP
   - B) IP
   - C) MPLS
   - D) ATM

3. **Why does connectionless networking handle multicast better?**
   - A) Multicast requires per-receiver state
   - B) Single packet can be replicated by routers to multiple destinations
   - C) Connection-oriented cannot do multicast
   - D) Multicast uses TCP

4. **MPLS Label Switched Paths (LSPs) are an example of:**
   - A) Pure connectionless forwarding
   - B) Virtual circuits (connection-oriented) over packet infrastructure
   - C) Circuit switching
   - D) Message switching

<details>
<summary>✅ <strong>Answers</strong></summary>
1. **B** — IP is connectionless (reroutes); TCP is connection-oriented (recovers via retransmission)
2. **B** — IP is connectionless; TCP runs on top providing connection-oriented service
3. **B** — Connectionless: one packet → router replicates to multiple next-hops
4. **B** — MPLS LSPs are virtual circuits with label switching (connection-oriented semantics)
</details>
</details>

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| [RFC 793](https://datatracker.ietf.org/doc/html/rfc793) | RFC | TCP (connection-oriented transport) |
| [RFC 768](https://datatracker.ietf.org/doc/html/rfc768) | RFC | UDP (connectionless transport) |
| [RFC 791](https://datatracker.ietf.org/doc/html/rfc791) | RFC | IP (connectionless network) |
| [RFC 3031](https://datatracker.ietf.org/doc/html/rfc3031) | RFC | MPLS (virtual circuits over packet) |
| [RFC 8402](https://datatracker.ietf.org/doc/html/rfc8402) | RFC | Segment Routing |
| Saltzer, Reed, Clark (1984) | Paper | *End-to-End Arguments in System Design* |
| Kurose & Ross, Ch. 3 | Textbook | Transport layer (TCP/UDP) |

---

## 🏁 Topic Complete?

- [ ] Can explain the state vs stateless distinction
- [ ] Can map protocols to connection-oriented vs connectionless
- [ ] Understands why IP+TCP is the Internet's foundational combination

---

<div align="center">

**[⬆ Back to Top](#015-connection-oriented-vs-connectionless)** | **[📖 Module Index](../README.md)** | **[⬅ Previous: Circuit vs Packet Switching](../04-circuit-vs-packet-switching/README.md)** | **[➡ Next: Service Models →](../06-service-models/README.md)**

</div>