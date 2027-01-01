# 01.4 Circuit vs Packet Switching

> **Module:** [01 Network Types & Architectures](../README.md) | **Topic:** 4 of 8 | **Estimated Time:** 45 min

---

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Explain the fundamental difference: reserved path vs store-and-forward
- [ ] Compare resource utilization, latency, jitter, and failure behavior
- [ ] Understand statistical multiplexing and why it enables the Internet
- [ ] Trace the evolution: circuit → packet → cell (ATM) → modern packet/MPLS/SR

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [03. Network Topologies](../03-network-topologies/README.md) | [Module 01: Network Types & Architectures](../README.md) | [05. Connection-Oriented vs Connectionless](../05-connection-oriented-vs-connectionless/README.md) |

**Breadcrumb:** [Home](../../../README.md) > [Module 01](../README.md) > **01.4 Circuit vs Packet Switching**

---

## 📖 Related Topics

| Module | Topic | Connection |
|--------|-------|------------|
| [03 Physical Layer](../03-physical-layer/README.md) | Encoding / Multiplexing | FDM/TDM (circuit) vs statistical mux (packet) |
| [06 Routing](../06-routing/README.md) | Forwarding vs Switching | Packet forwarding decisions per hop |
| [07 Transport Layer](../07-transport-layer/README.md) | TCP/UDP | Transport over packet-switched network |
| [16 Advanced Networking](../16-advanced-networking/README.md) | MPLS / Segment Routing | Label switching = virtual circuits over packet |

---

## ⚡ Core Difference

```mermaid
graph TB
    subgraph CS["Circuit Switching\n(Telephone Network)"]
        CS1[Caller] --> CS2[Switch 1]
        CS2 --> CS3[Switch 2]
        CS3 --> CS4[Callee]
        CS2 -.->|Reserved\nTimeslot/λ| CS3
        classDef circuit fill:#ffebee;
        class CS1,CS2,CS3,CS4 circuit;
    end
    
    subgraph PS["Packet Switching\n(Internet)"]
        PS1[Host A] --> PS2[Router 1]
        PS2 --> PS3[Router 2]
        PS3 --> PS4[Host B]
        PS5[Host C] --> PS2
        PS2 --> PS6[Host D]
        classDef packet fill:#e8f5e9;
        class PS1,PS2,PS3,PS4,PS5,PS6 packet;
    end
    
    style CS fill:#ffebee
    style PS fill:#e8f5e9
```

| Aspect | **Circuit Switching** | **Packet Switching** |
|---|---|---|
| **Resource Reservation** | Dedicated path (timeslot, λ, VC) **before** data | **None** — share links on demand |
| **Multiplexing** | **FDM / TDM** — fixed allocation | **Statistical** — dynamic, bursty |
| **Setup Latency** | High (signaling, reservation) | Zero (send immediately) |
| **Data Latency** | Constant, predictable (propagation only) | Variable (queuing, processing) |
| **Jitter** | Near zero | Variable (queue depth) |
| **Utilization** | Low (idle = wasted) | High (bursts fill gaps) |
| **Failure Recovery** | Call drops, re-dial | Reroute per packet/flow |
| **Billing** | Time × distance | Flat / volume-based |
| **State in Network** | Per-call state at switches | **Stateless** (per-packet forwarding) |
| **QoS** | Inherent (reserved) | DiffServ, IntServ, TSN (added) |

---

## 📞 Circuit Switching Deep Dive

### Traditional Telephony (PSTN)
1. **Call Setup:** Signaling (SS7/ISUP) reserves timeslots on each link
2. **Dedicated Path:** 64 kbps DS0 channel end-to-end
3. **Data Phase:** Transparent bit pipe — no headers, no routing
4. **Teardown:** Signaling releases resources

### Multiplexing Hierarchy (TDM)
```
DS0 (64 kbps) 
  ×24 → DS1 / T1 (1.544 Mbps)
  ×28 → DS2 (6.312 Mbps)
  ×7  → DS3 / T3 (44.736 Mbps)
  ×... → OC-N / STM-N (SONET/SDH)
```

### Optical Circuit Switching (Modern)
- **Wavelength (λ) Switching:** ROADMs switch entire wavelengths
- **Use Case:** Data center interconnect, submarine cable capacity
- **Pros:** Zero latency variation, transparent to bit rate/format
- **Cons:** Slow reconfiguration (ms–s), coarse granularity (100+ Gbps)

---

## 📦 Packet Switching Deep Dive

### Store-and-Forward
```
Packet arrives → Buffer → Process header → Forward decision → Queue → Transmit
```

### Statistical Multiplexing
- **Core Insight:** Traffic is **bursty** — not all sources active simultaneously
- **Gain:** Share 100 Mbps link among 1000 users averaging 1 Mbps each
- **Risk:** Congestion when bursts align → queues fill → loss/latency
- **Solution:** Buffer sizing, AQM (RED, CoDel), congestion control (TCP, QUIC)

```mermaid
graph LR
    subgraph Burst["Bursty Sources"]
        S1[Source 1] --> M[Statistical Multiplexer]
        S2[Source 2] --> M
        S3[Source 3] --> M
        S4[Source N] --> M
    end
    
    M --> Link[100 Mbps Link]
    Link --> Q[Queue/Buffer]
    Q --> Out[Output]
    
    style M fill:#fff3e0
    style Q fill:#ffebee
```

### Packet Header Overhead
| Protocol | Header | Payload | Efficiency (1500B MTU) |
|---|---|---|---|
| **Ethernet + IPv4 + TCP** | 14 + 20 + 20 = 54 B | 1446 B | 96.4% |
| **IPv6 + TCP** | 40 + 20 = 60 B | 1440 B | 96.0% |
| **MPLS (1 label)** | +4 B | - | -0.3% |
| **VXLAN** | +50 B | - | -3.3% |

---

## 🔄 Evolution Timeline

```mermaid
timeline
    title Switching Evolution
    
    1870s : Circuit Switching\nManual operator boards
    1960s : Packet Switching Concept\nBaran (RAND), Davies (NPL)
    1969  : ARPANET\nFirst packet-switched network (IMPs)
    1970s : X.25\nVirtual circuits over packet (VC = circuit-like)
    1980s : Frame Relay\nSimplified X.25, no per-packet ACK
    1988  : ATM (Asynchronous Transfer Mode)\n53-byte cells, virtual circuits, QoS classes
    1990s : IP over ATM\nIP runs on ATM VCs (LANE, MPOA)
    2000s : MPLS\nLabel switching, traffic engineering, L3VPN
    2010s : Segment Routing (SR-MPLS, SRv6)\nSource routing, no LDP/RSVP, SID stacks
    2020s : P4 / Programmable Data Plane\nCustom packet processing, INT, SRv6
```

---

## 📊 Why Packet Switching Won

| Factor | Circuit | Packet | Winner |
|---|---|---|---|
| **Bursty Data Traffic** | Wastes reserved bandwidth | Adapts to bursts | ✅ Packet |
| **Heterogeneous Apps** | One size (64k) fits none | Variable packet sizes | ✅ Packet |
| **Scalability** | Per-call state (O(N²)) | Stateless forwarding (O(1)) | ✅ Packet |
| **Failure Recovery** | Manual/SS7 reroute (slow) | Per-packet routing (fast) | ✅ Packet |
| **Innovation Speed** | Standards bodies (years) | IETF RFCs, software (months) | ✅ Packet |
| **Cost** | Expensive switches, dedicated plant | Commodity routers, shared fiber | ✅ Packet |

---

## 🔀 Modern Hybrid: Virtual Circuits over Packet

### MPLS (Multi-Protocol Label Switching)
- **Label Switching:** 20-bit label → forwarding decision (no IP lookup)
- **LSP (Label Switched Path):** Virtual circuit across packet network
- **Traffic Engineering:** Explicit paths, bandwidth reservation (RSVP-TE)
- **VPN:** L3VPN (RFC 4364), L2VPN (VPWS, VPLS, EVPN)

### Segment Routing (SR-MPLS / SRv6)
- **Source Routing:** Packet carries **SID stack** (segment list)
- **No Signaling:** No LDP/RSVP — IGP distributes SIDs
- **SRv6:** IPv6 Segment Routing Header (SRH) — SIDs are IPv6 addresses
- **Use Cases:** TI-LFA (fast reroute), EVPN, Network Slicing (5G)

```mermaid
sequenceDiagram
    participant Ingress
    participant Transit1
    participant Transit2
    participant Egress
    
    Note over Ingress: Push SID Stack [SID_Egress, SID_Transit2, SID_Transit1]
    Ingress->>Transit1: Packet + SRH
    Transit1->>Transit2: Pop SID_Transit1, forward
    Transit2->>Egress: Pop SID_Transit2, forward
    Egress->>Dest: Pop SID_Egress, deliver
```

---

## ✅ Knowledge Check

<details>
<summary>📝 <strong>Quick Quiz</strong></summary>

1. **What is the key enabler of statistical multiplexing?**
   - A) Fixed timeslot allocation
   - B) Traffic burstiness — sources not active simultaneously
   - C) Dedicated circuits per flow
   - D) Large packet headers

2. **In circuit switching, when does resource reservation happen?**
   - A) Per packet
   - B) During call setup (before data)
   - C) On first data packet
   - D) Never — resources are infinite

3. **Why does packet switching have variable latency?**
   - A) Speed of light varies
   - B) Queuing delay at routers (contention)
   - C) Headers add processing time
   - D) Packets take different physical paths

4. **MPLS label switching is most similar to:**
   - A) Pure packet switching
   - B) Circuit switching (virtual circuit)
   - C) Message switching
   - D) Cell switching (ATM)

<details>
<summary>✅ <strong>Answers</strong></summary>
1. **B** — Statistical multiplexing exploits the fact that not all sources transmit at once
2. **B** — Circuit switching reserves resources during setup phase
3. **B** — Queuing at output ports causes variable delay (jitter)
4. **B** — MPLS LSPs are virtual circuits (label-switched paths) over packet infrastructure
</details>
</details>

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| Baran, P. (1964) | Paper | *On Distributed Communications* (packet switching origin) |
| Davies, D. (1971) | Paper | *The Control of Congestion in Packet Switching Networks* |
| [RFC 3031](https://datatracker.ietf.org/doc/html/rfc3031) | RFC | MPLS Architecture |
| [RFC 8402](https://datatracker.ietf.org/doc/html/rfc8402) | RFC | Segment Routing Architecture |
| [ITU-T G.805](https://www.itu.int/rec/T-REC-G.805) | Standard | Generic transport network (circuit model) |
| Kurose & Ross, Ch. 1.3 | Textbook | Circuit vs packet switching |
| Tanenbaum & Wetherall, Ch. 5 | Textbook | Switching, ATM, MPLS |

---

## 🏁 Topic Complete?

- [ ] Can explain the fundamental resource allocation difference
- [ ] Understands statistical multiplexing and its trade-offs
- [ ] Can trace evolution from circuit → packet → MPLS/SR

---

<div align="center">

**[⬆ Back to Top](#014-circuit-vs-packet-switching)** | **[📖 Module Index](../README.md)** | **[⬅ Previous: Network Topologies](../03-network-topologies/README.md)** | **[➡ Next: Connection-Oriented vs Connectionless →](../05-connection-oriented-vs-connectionless/README.md)**

</div>