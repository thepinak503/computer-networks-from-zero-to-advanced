# 03. Layer Responsibilities Mapping

> **Navigation:** [Home](../../../README.md) > [Module 02](../README.md) > **Layer Responsibilities Mapping**  
> **Previous:** [02. TCP/IP Model](../02-tcp-ip-model/README.md)  
> **Module Index:** [Module 02 Overview](../README.md)

---

## 🎯 Learning Objectives

- [ ] Compare OSI and TCP/IP layer responsibilities side-by-side
- [ ] Identify which layer handles: addressing, reliability, routing, encryption, framing
- [ ] Explain the "separation of concerns" principle in layering
- [ ] Map real protocols to their primary responsibility layer
- [ ] Recognize when a protocol spans multiple layers

---

## 📊 Side-by-Side Responsibility Comparison

| Responsibility | OSI Layer | TCP/IP Layer | Key Protocols/Mechanisms |
|----------------|-----------|--------------|--------------------------|
| **User applications, APIs** | L7: Application | L4/5: Application | HTTP, DNS, SMTP, SSH, TLS API |
| **Data representation, encryption, compression** | L6: Presentation | L4/5: Application | TLS, ASN.1, Protobuf, JPEG, GZIP |
| **Session management, dialog control** | L5: Session | L4/5: Application | SIP, RPC, NetBIOS, WebSocket |
| **End-to-end delivery, reliability, flow control** | L4: Transport | L4: Transport | **TCP**, UDP, SCTP, QUIC |
| **Routing, logical addressing, fragmentation** | L3: Network | L3: Internet | **IP**, ICMP, IPsec, OSPF, BGP |
| **Framing, MAC addressing, error detection** | L2: Data Link | L2: Network Access | **Ethernet**, Wi-Fi, PPP, ARP, NDP |
| **Bits → signals, connectors, modulation** | L1: Physical | L2: Network Access* | 802.3, 802.11, USB, Fiber, Radio |

> *TCP/IP often treats Physical as part of Network Access layer.

---

## 🔄 Responsibility Flow: Top-Down (Encapsulation)

```mermaid
flowchart TD
    A[L7 Application<br/>User Data] --> B[L6 Presentation<br/>Encrypt/Compress/Serialize]
    B --> C[L5 Session<br/>Dialog Control/Sync]
    C --> D[L4 Transport<br/>Segment + Port + Seq/Ack]
    D --> E[L3 Network<br/>Packet + IP Address + TTL]
    E --> F[L2 Data Link<br/>Frame + MAC + FCS]
    F --> G[L1 Physical<br/>Bits → Signals]
    
    style D fill:#e3f2fd
    style E fill:#e8f5e9
    style F fill:#fff3e0
```

| Step | Layer | Adds | Called |
|------|-------|------|--------|
| 1 | L7 | — | **Data / Message** |
| 2 | L6 | Header (TLS record, encoding) | **Data** |
| 3 | L5 | Header (session ID, sync points) | **Data** |
| 4 | L4 | **Transport Header** (ports, seq, flags) | **Segment** (TCP) / **Datagram** (UDP) |
| 5 | L3 | **Network Header** (IP addr, TTL, protocol) | **Packet** |
| 6 | L2 | **Frame Header + Trailer** (MAC, FCS) | **Frame** |
| 7 | L1 | Encoding, preamble, signals | **Bits / Symbols** |

---

## 🔄 Responsibility Flow: Bottom-Up (Decapsulation)

```mermaid
flowchart TD
    A[L1 Physical<br/>Signals → Bits] --> B[L2 Data Link<br/>Check FCS → Strip Frame]
    B --> C[L3 Network<br/>Check TTL/Checksum → Route]
    C --> D[L4 Transport<br/>Reassemble → Port Demux]
    D --> E[L5 Session<br/>Sync/State]
    E --> F[L6 Presentation<br/>Decrypt/Decompress/Deserialize]
    F --> G[L7 Application<br/>Deliver to App]
    
    style C fill:#e8f5e9
    style D fill:#e3f2fd
```

| Hop Type | L1 | L2 | L3 | L4 | L5-7 |
|----------|----|----|----|----|------|
| **Router** | ✅ Receive | ✅ Check FCS, strip | ✅ Route, decrement TTL | ❌ | ❌ |
| **Host (dest)** | ✅ Receive | ✅ Check FCS, strip | ✅ Verify, pass up | ✅ Reassemble, demux | ✅ Full process |

---

## 📋 Detailed Responsibility Matrix

### Addressing Responsibilities

| Layer | Address Type | Scope | Example |
|-------|--------------|-------|---------|
| **L7** | Application identifiers | Global | `user@example.com`, `https://api.service.com` |
| **L6** | Certificate names, encoding tags | Session | `CN=example.com`, `application/json` |
| **L5** | Session IDs, dialog tokens | Connection | `SIP Call-ID`, `TLS session ticket` |
| **L4** | **Port numbers** (16-bit) | Host-local | `TCP 443`, `UDP 53` |
| **L3** | **IP addresses** (32/128-bit) | Global internetwork | `192.0.2.1`, `2001:db8::1` |
| **L2** | **MAC addresses** (48/64-bit) | Local link | `aa:bb:cc:dd:ee:ff` |
| **L1** | None (physical ports) | Physical | `eth0`, `wlan0`, `SFP+ port 3` |

### Reliability Responsibilities

| Layer | Mechanism | Scope |
|-------|-----------|-------|
| **L4 (TCP)** | ACKs, retransmission, sequencing, checksums | **End-to-end** (host to host) |
| **L2 (Ethernet)** | FCS (CRC32), retransmit (802.11 only) | **Hop-by-hop** (link only) |
| **L3 (IP)** | Header checksum (IPv4 only), ICMP errors | Best-effort, no recovery |
| **L7 (App)** | Application-level retries, idempotency keys | Business logic |

> **Key Principle:** End-to-end reliability (L4) cannot be fully replaced by hop-by-hop (L2) — the "End-to-End Argument" (Saltzer, Reed, Clark 1984).

### Flow Control Responsibilities

| Layer | Mechanism | Scope |
|-------|-----------|-------|
| **L4 (TCP)** | Sliding window, receiver buffer advertisement | End-to-end |
| **L2 (Ethernet)** | PAUSE frames (802.3x), PFC (802.1Qbb) | Hop-by-hop |
| **L3** | ICMP Source Quench (obsolete), ECN marking | Network-assisted |
| **L7** | HTTP/2 flow control (WINDOW_UPDATE), gRPC | Application-level |

### Multiplexing Responsibilities

| Layer | Multiplexing Key | Demultiplexing |
|-------|------------------|----------------|
| **L4** | **Port numbers** (src/dst) | Deliver to correct socket/process |
| **L3** | **Protocol field** (IPv4) / **Next Header** (IPv6) | Deliver to TCP/UDP/ICMP/etc. |
| **L2** | **EtherType** (0x0800=IPv4, 0x86DD=IPv6) / **PPP Protocol** | Deliver to IPv4, IPv6, ARP, etc. |
| **L1** | Frequency (OFDM), wavelength (WDM), time (TDM) | Physical separation |

---

## 🎯 Protocol-to-Responsibility Mapping

| Protocol | Primary Layer | Primary Responsibility | Also Touches |
|----------|---------------|------------------------|--------------|
| **HTTP/2** | L7 | Application semantics, streams | L6 (HPACK), L5 (stream mgmt) |
| **TLS 1.3** | L6 | Encryption, authentication | L5 (session resumption), L7 (API) |
| **TCP** | L4 | Reliable byte stream, flow control | L3 (ECN), L2 (MSS) |
| **UDP** | L4 | Unreliable datagram, multiplexing | L3 (checksum), L7 (app reliability) |
| **QUIC** | L4+L6+L7 | Transport + crypto + HTTP/3 | L5 (streams = sessions) |
| **IPv4/IPv6** | L3 | Routing, addressing, fragmentation | L4 (protocol field), L2 (MTU) |
| **ICMP** | L3 | Error reporting, diagnostics | L4 (port unreachable) |
| **BGP** | L3 (runs over TCP) | Inter-domain routing | L4 (TCP 179), L7 (policy) |
| **OSPF** | L3 (runs over IP) | Intra-domain routing | L2 (multicast), L3 (auth) |
| **Ethernet** | L2 | Framing, MAC, error detection | L1 (encoding), L3 (EtherType) |
| **Wi-Fi (802.11)** | L2 | Framing, MAC, CSMA/CA, encryption | L1 (OFDM), L3 (QoS) |
| **ARP/NDP** | L2.5 | L3→L2 address resolution | L2 (broadcast), L3 (IP) |
| **MPLS** | L2.5 | Label switching, traffic engineering | L2 (encap), L3 (FEC) |

---

## ⚠️ Common Responsibility Confusions

| Confusion | Reality |
|-----------|---------|
| "TCP handles routing" | **False** — TCP is L4 end-to-end; IP (L3) handles routing |
| "IP handles reliability" | **False** — IP is best-effort; TCP (L4) adds reliability |
| "MAC addresses route packets" | **False** — MAC is L2 local delivery; IP (L3) routes across networks |
| "TLS is only encryption" | **False** — TLS also does authentication, integrity, session resumption (L5) |
| "DNS is L7 only" | **Partly true** — DNS protocol is L7, but uses UDP/TCP (L4) and IP (L3) |
| "QoS is L3 only" | **False** — DSCP at L3, but 802.1p at L2, ECN at L3+L4, app marking at L7 |

---

## 🔗 Cross-Layer Responsibility Sharing

Some responsibilities **intentionally** span layers for optimization:

| Responsibility | Layers Involved | Mechanism |
|----------------|-----------------|-----------|
| **Path MTU Discovery** | L3 (IP) + L4 (TCP) | IPv4 DF bit + ICMP fragmentation needed / IPv6 PMTUD + TCP MSS |
| **Congestion Control** | L4 (TCP) + L3 (ECN) | TCP reacts to ECN marks in IP header |
| **QoS / DiffServ** | L7 (marking) + L3 (DSCP) + L2 (802.1p) | App sets DSCP, routers queue by class, switches prioritize |
| **TCP MSS Clamping** | L4 (TCP) + L2 (MTU) | Firewall adjusts MSS to fit link MTU |
| **IPsec** | L3 (AH/ESP) + L4 (UDP encap) | Tunnel mode = L3, Transport mode = L3+L4 |
| **QUIC** | L4 + L6 + L7 | Transport + crypto + streams in one protocol |

---

## ✅ Self-Check Questions

1. **Map**: Which layer is primarily responsible for: (a) port numbers, (b) IP addresses, (c) MAC addresses, (d) session IDs, (e) TLS encryption?
2. **Compare**: How does L2 flow control (PAUSE) differ from L4 flow control (TCP window)?
3. **Analyze**: Why can't link-layer retransmission (802.11) replace TCP retransmission?
4. **Identify**: A packet has EtherType=0x0800, IP protocol=6, TCP dst port=443. Trace the demultiplexing path.
5. **Design**: You're building a new protocol for real-time gaming. Which layer(s) should handle: reliability? ordering? congestion control? encryption?

---

## 🔗 Related Topics & Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| [OSI Reference Model](../01-osi-reference-model/README.md) | 02 | OSI layer responsibilities detail |
| [TCP/IP Model](../02-tcp-ip-model/README.md) | 02 | TCP/IP layer responsibilities detail |
| [Encapsulation & Decapsulation](../04-encapsulation-decapsulation/README.md) | 02 | How responsibilities manifest in headers |
| [Data Units (PDU/SDU)](../05-data-units/README.md) | 02 | Naming of data at each layer |
| [Addressing at Each Layer](../06-addressing-at-each-layer/README.md) | 02 | Deep dive on addressing schemes |
| [Multiplexing/Demultiplexing](../07-multiplexing-demultiplexing/README.md) | 02 | How layers share media |
| [Physical Layer](../../03-physical-layer/README.md) | 03 | L1 responsibilities detail |
| [Data Link Layer](../../04-data-link-layer/README.md) | 04 | L2 responsibilities detail |
| [Network Layer (IP)](../../05-network-layer/README.md) | 05 | L3 responsibilities detail |
| [Transport Layer (TCP/UDP)](../../07-transport-layer/README.md) | 07 | L4 responsibilities detail |

---

## 📖 Key References

| Reference | Relevance |
|-----------|-----------|
| Saltzer, Reed, Clark 1984 | [End-to-End Arguments in System Design](https://web.mit.edu/Saltzer/www/publications/endtoend/endtoend.pdf) |
| RFC 1122 | Host layer requirements |
| RFC 3439 | Architectural guidelines, layering principles |
| ISO/IEC 7498-1 | OSI layer service definitions |

---

## 🧭 Navigation

| Previous | Next |
|----------|------|
| [02. TCP/IP Model](../02-tcp-ip-model/README.md) | [04. Encapsulation & Decapsulation](../04-encapsulation-decapsulation/README.md) |