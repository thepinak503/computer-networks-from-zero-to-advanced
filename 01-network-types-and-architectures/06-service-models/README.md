# 01.6 Service Models

> **Module:** [01 Network Types & Architectures](../README.md) | **Topic:** 6 of 8 | **Estimated Time:** 45 min

---

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Define the dimensions of a network service model: reliability, ordering, flow control, congestion signaling
- [ ] Compare service models: reliable stream, unreliable datagram, sequenced packets, QoS-guaranteed
- [ ] Map transport protocols (TCP, UDP, SCTP, QUIC, DCCP) to service models
- [ ] Understand the end-to-end argument: where should functionality live?

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [05. Connection-Oriented vs Connectionless](../05-connection-oriented-vs-connectionless/README.md) | [Module 01: Network Types & Architectures](../README.md) | [07. Protocol Layering](../07-protocol-layering/README.md) |

**Breadcrumb:** [Home](../../../README.md) > [Module 01](../README.md) > **01.6 Service Models**

---

## 📖 Related Topics

| Module | Topic | Connection |
|--------|-------|------------|
| [05 Connection-Oriented vs Connectionless](../05-connection-oriented-vs-connectionless/README.md) | Service Orientation | Connection-oriented → reliable stream; connectionless → datagram |
| [07 Transport Layer](../07-transport-layer/README.md) | TCP/UDP/SCTP/QUIC | Protocols implementing service models |
| [09 Network Security](../09-network-security/README.md) | TLS/DTLS | Security as service model enhancement |
| [12 Network Performance](../12-network-performance/README.md) | QoS / DiffServ / IntServ | Network-layer service models |

---

## 📦 What is a Service Model?

A **service model** defines the contract between a layer and its upper layer — what guarantees the layer provides.

```mermaid
graph TB
    App[Application\nExpects: Reliable, Ordered, Flow Controlled]
    Transport[Transport Layer\nService Model: TCP = Reliable Byte Stream]
    Network[Network Layer\nService Model: IP = Best-Effort Datagram]
    Link[Link Layer\nService Model: Ethernet = Unreliable Frame]
    
    App --> Transport
    Transport --> Network
    Network --> Link
    
    classDef svc fill:#e3f2fd;
    class Transport,Network,Link svc;
```

---

## 📊 Service Model Dimensions

| Dimension | Options | Description |
|---|---|---|
| **Reliability** | Reliable / Unreliable / Partially Reliable | Lost data recovered? |
| **Ordering** | Ordered / Unordered / Partially Ordered | In-sequence delivery? |
| **Flow Control** | Yes / No / Rate-based | Sender throttled by receiver? |
| **Congestion Control** | Yes / No / Explicit (ECN) | Sender adapts to network? |
| **Boundaries** | Byte stream / Message / Record | Preserves application messages? |
| **Multicast** | Supported / Not Supported | One-to-many delivery? |
| **QoS Guarantees** | None / DiffServ / IntServ / TSN | Latency, jitter, bandwidth bounds? |
| **Security** | None / Integrity / Confidentiality / Auth | Built-in or add-on? |

---

## 🎯 Common Service Models

### 1. Reliable Byte Stream (TCP)
- **Guarantees:** Reliability ✅, Ordering ✅, Flow Control ✅, Congestion Control ✅
- **Boundaries:** None (stream) — application must frame
- **Use Case:** Web, email, file transfer, database, SSH
- **Header Overhead:** 20+ bytes, window scaling, SACK, timestamps

### 2. Unreliable Datagram (UDP)
- **Guarantees:** None (best-effort)
- **Boundaries:** Message-oriented (preserves datagram boundaries)
- **Use Case:** DNS, NTP, streaming, gaming, IoT, QUIC substrate
- **Header Overhead:** 8 bytes

### 3. Reliable Message Stream (SCTP)
- **Guarantees:** Reliability ✅, Ordering ✅ (per stream), Flow Control ✅, Congestion Control ✅
- **Boundaries:** Message-oriented ✅ (preserves record boundaries)
- **Multi-homing:** ✅ Multiple IPs per association
- **Multi-streaming:** ✅ Independent ordered streams within association
- **Use Case:** Telephony signaling (SIGTRAN), WebRTC data channels

### 4. Unreliable Stream (DCCP)
- **Guarantees:** Congestion Control ✅ (TFRC, CCID), No Reliability, No Ordering
- **Boundaries:** Message-oriented
- **Use Case:** Streaming media (congestion-controlled UDP alternative)

### 5. QUIC Streams (Reliable + Unreliable)
- **Reliable Streams:** Like TCP but over UDP, 0-RTT, multiplexed
- **Unreliable Datagrams (DATAGRAM frame):** Best-effort, message-oriented
- **Use Case:** HTTP/3, WebTransport, MASQUE

---

## 📈 Service Model Comparison Matrix

| Service Model | Reliability | Ordering | Flow Control | Congestion Control | Boundaries | Multicast | Protocols |
|---|---|---|---|---|---|---|---|
| **Reliable Byte Stream** | ✅ | ✅ | ✅ | ✅ | ❌ Stream | ❌ | TCP |
| **Reliable Message Stream** | ✅ | ✅ | ✅ | ✅ | ✅ Message | ❌ | SCTP |
| **Unreliable Datagram** | ❌ | ❌ | ❌ | ❌ | ✅ Message | ✅ | UDP, IP |
| **Unreliable Stream** | ❌ | ❌ | ❌ | ✅ | ✅ Message | ❌ | DCCP |
| **Reliable Stream (QUIC)** | ✅ | ✅ | ✅ | ✅ | ❌ Stream | ❌ | QUIC |
| **Unreliable Datagram (QUIC)** | ❌ | ❌ | ❌ | ❌ | ✅ Message | ❌ | QUIC DATAGRAM |
| **Partially Reliable** | ⚙️ Config | ⚙️ Config | ✅ | ✅ | ✅ Message | ❌ | SCTP-PR, QUIC + App |

---

## 🔧 Building Service Models: The End-to-End Argument

> **"Functions placed at low levels may be redundant or of little value when compared with the cost of providing them at that low level."** — Saltzer, Reed, Clark (1984)

### Principle
- **Lower layers** (link, network) provide **minimal, general service** (best-effort)
- **Higher layers** (transport, application) implement **specific guarantees** needed by apps
- **Exception:** Performance-critical functions (e.g., link-layer FEC for wireless, ECN)

### Example: Reliability
| Layer | Could Provide Reliability? | Should It? |
|---|---|---|
| **Link (Wi-Fi)** | Yes (802.11 ACK/retry) | ✅ Yes — hides wireless errors from TCP |
| **Network (IP)** | Yes (hop-by-hop ACK) | ❌ No — adds state, slows routers, redundant with TCP |
| **Transport (TCP)** | Yes (end-to-end ACK) | ✅ Yes — only place that knows app semantics |
| **Application** | Yes (app-level ACK) | ⚠️ Only for app-specific recovery (e.g., DB sync) |

---

## 🌐 Network-Layer Service Models

| Model | Description | Example |
|---|---|---|
| **Best-Effort (IP)** | No guarantees — maximize connectivity | Internet (IPv4/IPv6) |
| **DiffServ (Differentiated Services)** | Per-hop behavior (PHB) via DSCP marking | EF (voice), AF (data), CS (control) |
| **IntServ (Integrated Services)** | Per-flow reservation (RSVP) | Guaranteed rate, controlled load |
| **TSN (Time-Sensitive Networking)** | IEEE 802.1Qbv/Qbu/Qci — bounded latency | Industrial, automotive, AV |
| **DetNet (Deterministic Networking)** | IETF — flow identification, replication, elimination | Industrial IoT, 5G fronthaul |

```mermaid
graph LR
    BE[Best-Effort\nIP] --> DS[DiffServ\nDSCP + PHB]
    DS --> IS[IntServ\nRSVP Reservation]
    IS --> TSN[TSN / DetNet\nBounded Latency]
    
    style BE fill:#fff3e0
    style DS fill:#e8f5e9
    style IS fill:#e3f2fd
    style TSN fill:#fce4ec
```

---

## 🔐 Security as Service Model Dimension

| Layer | Security Service |
|---|---|
| **Link** | MACsec (802.1AE), Wi-Fi WPA3 |
| **Network** | IPsec (AH/ESP), WireGuard |
| **Transport** | TLS 1.3 (TCP), DTLS (UDP), QUIC (built-in) |
| **Application** | SSH, PGP, S/MIME, OAuth, mTLS |

**Key Insight:** Security can be **composed** — IPsec + TLS provides defense in depth.

---

## ✅ Knowledge Check

<details>
<summary>📝 <strong>Quick Quiz</strong></summary>

1. **What service model does TCP provide to applications?**
   - A) Unreliable datagram
   - B) Reliable byte stream
   - C) Reliable message stream
   - D) Unreliable stream with congestion control

2. **Which protocol preserves message boundaries?**
   - A) TCP
   - B) UDP
   - C) Both
   - D) Neither

3. **According to the end-to-end argument, where should reliability be implemented?**
   - A) At every layer for defense in depth
   - B) Only at the link layer
   - C) At the transport layer (endpoints)
   - D) In the network layer (routers)

4. **What does DiffServ provide that best-effort IP does not?**
   - A) Per-flow reservations
   - B) Per-hop behaviors based on DSCP marking
   - C) End-to-end reliability
   - D) Multicast support

<details>
<summary>✅ <strong>Answers</strong></summary>
1. **B** — TCP provides a reliable, ordered byte stream (no message boundaries)
2. **B** — UDP preserves datagram boundaries; TCP is a byte stream
3. **C** — End-to-end argument: reliability at endpoints (transport), not in network
4. **B** — DiffServ marks packets (DSCP); routers apply PHB (expedited forwarding, assured forwarding)
</details>
</details>

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| Saltzer, Reed, Clark (1984) | Paper | *End-to-End Arguments in System Design* |
| [RFC 793](https://datatracker.ietf.org/doc/html/rfc793) | RFC | TCP (reliable byte stream) |
| [RFC 768](https://datatracker.ietf.org/doc/html/rfc768) | RFC | UDP (unreliable datagram) |
| [RFC 4960](https://datatracker.ietf.org/doc/html/rfc4960) | RFC | SCTP (reliable message stream, multi-homing) |
| [RFC 4340](https://datatracker.ietf.org/doc/html/rfc4340) | RFC | DCCP (unreliable stream with CC) |
| [RFC 9000](https://datatracker.ietf.org/doc/html/rfc9000) | RFC | QUIC (reliable streams + unreliable datagrams) |
| [RFC 2474](https://datatracker.ietf.org/doc/html/rfc2474) | RFC | DiffServ Architecture |
| IEEE 802.1Q | Standard | TSN (Time-Sensitive Networking) |

---

## 🏁 Topic Complete?

- [ ] Can list the dimensions of a service model
- [ ] Can map protocols to service models
- [ ] Understands end-to-end argument for layer placement

---

<div align="center">

**[⬆ Back to Top](#016-service-models)** | **[📖 Module Index](../README.md)** | **[⬅ Previous: Connection-Oriented vs Connectionless](../05-connection-oriented-vs-connectionless/README.md)** | **[➡ Next: Protocol Layering →](../07-protocol-layering/README.md)**

</div>