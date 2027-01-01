# Module 07: Transport Layer

> **Prerequisites**: [Module 05: Network Layer](../05-network-layer/README.md), [Module 06: Routing](../06-routing/README.md)  
> **Estimated Time**: 8-10 hours  
> **Next Module**: [08-application-layer](../08-application-layer/README.md)

---

## 🎯 Learning Objectives

By the end of this module, you will be able to:

- [ ] Explain transport layer responsibilities: process-to-process communication, ports, sockets
- [ ] Master TCP: segment structure, 3-way handshake, connection termination, state machine
- [ ] Understand TCP reliability: sequence numbers, ACKs, retransmissions, timers
- [ ] Master TCP flow control: sliding window, receiver window
- [ ] Master TCP congestion control: slow start, congestion avoidance, fast retransmit/recovery
- [ ] Compare TCP vs UDP vs SCTP vs QUIC
- [ ] Understand UDP: datagram structure, checksum, use cases

---

## 📚 Table of Contents

| # | Topic | Status | Key Concepts |
|---|-------|--------|--------------|
| 07.1 | [Transport Layer Responsibilities](tl-responsibilities/README.md) | 📋 Planned | Process-to-process, multiplexing, reliability |
| 07.2 | [Process-to-Process Communication](process-to-process/README.md) | 📋 Planned | Ports, sockets, demultiplexing |
| 07.3 | [Port Numbers](port-numbers/README.md) | 📋 Planned | Well-known, registered, ephemeral, RFC 6335 |
| 07.4 | [Socket Fundamentals](socket-fundamentals/README.md) | 📋 Planned | IP:port tuple, bind, listen, connect |
| 07.5 | [TCP Overview](tcp-overview/README.md) | 📋 Planned | RFC 9293, reliable, ordered, connection-oriented |
| 07.6 | [TCP Segment Structure](tcp-segment-structure/README.md) | 📋 Planned | Header fields: ports, seq, ack, flags, window |
| 07.7 | [TCP Connection Establishment](tcp-connection-establishment/README.md) | 📋 Planned | **3-way handshake, SYN, SYN-ACK, ACK** |
| 07.8 | [Three-Way Handshake](three-way-handshake/README.md) | 📋 Planned | **Detailed: ISN, simultaneous open, collision** |
| 07.9 | [TCP Connection Termination](tcp-connection-termination/README.md) | 📋 Planned | 4-way FIN, TIME_WAIT, RST |
| 07.10 | [Sequence Numbers](sequence-numbers/README.md) | 📋 Planned | Byte stream, ISN, wraparound, PAWS |
| 07.11 | [Acknowledgments](acknowledgments/README.md) | 📋 Planned | Cumulative ACK, delayed ACK, SACK |
| 07.12 | [TCP Reliability](tcp-reliability/README.md) | 📋 Planned | Retransmission, checksum, ordering |
| 07.13 | [Retransmissions](retransmissions/README.md) | 📋 Planned | RTO, RTO calculation, Karn's algorithm |
| 07.14 | [Timers](timers/README.md) | 📋 Planned | RTO, persist, keepalive, TIME_WAIT |
| 07.15 | [Flow Control](flow-control-tcp/README.md) | 📋 Planned | Sliding window, receiver window, zero window |
| 07.16 | [Sliding Window (TCP)](sliding-window-tcp/README.md) | 📋 Planned | Send window = min(cwnd, rwnd) |
| 07.17 | [Receiver Window](receiver-window/README.md) | 📋 Planned | Buffer management, window scaling |
| 07.18 | [Congestion Window](congestion-window/README.md) | 📋 Planned | cwnd, sender-side congestion estimate |
| 07.19 | [Congestion Control](congestion-control/README.md) | 📋 Planned | **RFC 5681, network protection** |
| 07.20 | [Slow Start](slow-start/README.md) | 📋 Planned | Exponential growth, ssthresh |
| 07.21 | [Congestion Avoidance](congestion-avoidance/README.md) | 📋 Planned | Additive increase, AIMD |
| 07.22 | [Fast Retransmit](fast-retransmit/README.md) | 📋 Planned | 3 dupACKs, RFC 5681 |
| 07.23 | [Fast Recovery](fast-recovery/README.md) | 📋 Planned | Rate halving, RFC 5681, NewReno |
| 07.24 | [TCP Congestion Algorithms](tcp-congestion-algorithms/README.md) | 📋 Planned | Tahoe, Reno, NewReno, CUBIC, BBR |
| 07.25 | [Delayed ACK](delayed-ack/README.md) | 📋 Planned | 200-500ms, piggybacking, RFC 1122 |
| 07.26 | [Nagle's Algorithm](nagles-algorithm/README.md) | 📋 Planned | Small packet coalescing, RFC 896 |
| 07.27 | [TCP Options](tcp-options/README.md) | 📋 Planned | MSS, window scale, SACK, timestamps |
| 07.28 | [TCP State Machine](tcp-state-machine/README.md) | 📋 Planned | 11 states, transitions, diagram |
| 07.29 | [TIME_WAIT](time-wait/README.md) | 📋 Planned | 2×MSL, purpose, optimization |
| 07.30 | [TCP Resets](tcp-resets/README.md) | 📋 Planned | RST flag, abortive close, attack vector |
| 07.31 | [UDP Datagram Structure](udp-datagram-structure/README.md) | 📋 Planned | 8-byte header, ports, length, checksum |
| 07.32 | [UDP Checksum](udp-checksum/README.md) | 📋 Planned | Pseudo-header, optional in IPv4 |
| 07.33 | [TCP vs UDP](tcp-vs-udp/README.md) | 📋 Planned | Comparison table, use cases |
| 07.34 | [SCTP Overview](sctp-overview/README.md) | 📋 Planned | RFC 4960, multi-homing, multi-streaming |
| 07.35 | [QUIC](quic/README.md) | 📋 Planned | RFC 9000, UDP-based, TLS 1.3, streams |
| 07.36 | [Port Ranges](port-ranges/README.md) | 📋 Planned | 0-1023, 1024-49151, 49152-65535 |
| 07.37 | [Multiplexing and Demultiplexing](multiplexing-demultiplexing/README.md) | 📋 Planned | 5-tuple, socket lookup |

---

## 🔑 Key Terms Introduced

| Term | Definition | Module Reference |
|------|------------|------------------|
| **Port** | 16-bit process identifier | 07.3 |
| **Socket** | IP:port tuple identifying endpoint | 07.4 |
| **TCP Segment** | Layer 4 PDU for TCP | 07.6 |
| **ISN** | Initial Sequence Number | 07.10 |
| **3-Way Handshake** | SYN, SYN-ACK, ACK | 07.8 |
| **Congestion Window (cwnd)** | Sender's congestion estimate | 07.18 |
| **Receiver Window (rwnd)** | Receiver's buffer advertisement | 07.17 |
| **Slow Start** | Exponential cwnd growth | 07.20 |
| **Congestion Avoidance** | Linear cwnd growth | 07.21 |
| **Fast Retransmit** | 3 dupACKs → retransmit | 07.22 |
| **TIME_WAIT** | 2×MSL wait after close | 07.29 |
| **QUIC** | UDP-based transport with TLS | 07.35 |

---

## 📐 Mermaid Diagrams

| Diagram | Description | File |
|---------|-------------|------|
| TCP Segment Header | Field-by-field breakdown | `diagrams/tcp-header.mmd` |
| 3-Way Handshake | Sequence diagram with ISNs | `diagrams/tcp-handshake.mmd` |
| 4-Way Termination | FIN/ACK exchange | `diagrams/tcp-termination.mmd` |
| TCP State Machine | 11 states, all transitions | `diagrams/tcp-state-machine.mmd` |
| Sliding Window | Send/receiver window visualization | `diagrams/tcp-sliding-window.mmd` |
| Congestion Control | Slow start → CA → FR → FR | `diagrams/congestion-control.mmd` |
| CUBIC vs BBR | Algorithm behavior comparison | `diagrams/cubic-vs-bbr.mmd` |
| UDP Header | 8-byte structure | `diagrams/udp-header.mmd` |
| QUIC Handshake | 0-RTT, 1-RTT flows | `diagrams/quic-handshake.mmd` |

---

## 🧪 Lab Exercises

| Lab | Description | Skills Practiced |
|-----|-------------|------------------|
| [Lab 07.1: TCP Handshake Analysis](../labs/07-tcp-handshake/README.md) | Wireshark: SYN, SYN-ACK, ACK, options | Handshake analysis |
| [Lab 07.2: Congestion Control](../labs/07-congestion-control/README.md) | iperf3 + Wireshark: cwnd graphing | Congestion visualization |
| [Lab 07.3: QUIC Analysis](../labs/07-quic-analysis/README.md) | Wireshark: QUIC packets, decryption | QUIC analysis |
| [Lab 07.4: TCP Tuning](../labs/07-tcp-tuning/README.md) | Buffer sizes, window scaling, BBR | Performance tuning |

---

## 📖 Further Reading

### RFCs (Primary Sources)
- [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293) — TCP (Consolidated)
- [RFC 768](https://www.rfc-editor.org/rfc/rfc768) — UDP
- [RFC 5681](https://www.rfc-editor.org/rfc/rfc5681) — TCP Congestion Control
- [RFC 3168](https://www.rfc-editor.org/rfc/rfc3168) — ECN
- [RFC 2018](https://www.rfc-editor.org/rfc/rfc2018) — SACK
- [RFC 1323](https://www.rfc-editor.org/rfc/rfc1323) — Window Scale, Timestamps
- [RFC 4960](https://www.rfc-editor.org/rfc/rfc4960) — SCTP
- [RFC 9000](https://www.rfc-editor.org/rfc/rfc9000) — QUIC
- [RFC 8982](https://www.rfc-editor.org/rfc/rfc8982) — BBR

### Textbooks
- Kurose & Ross, Ch. 3 (Transport Layer)
- *TCP/IP Illustrated Vol 1*, Ch. 17-24 (TCP deep dive)
- *TCP/IP Illustrated Vol 2*, Ch. 21-29 (Implementation)
- Cardwell et al., *BBR: Congestion-Based Congestion Control* (2016)

---

## ✅ Completion Checklist

- [ ] All 37 topics written with 16-section structure
- [ ] TCP state machine diagram complete with all 11 states
- [ ] Congestion control algorithms compared (Tahoe→BBR)
- [ ] All Mermaid diagrams created and validated
- [ ] Cross-references to Modules 05, 06, 08, 09 working
- [ ] Glossary terms added to [GLOSSARY.md](../GLOSSARY.md)
- [ ] RFC references added to [REFERENCES.md](../REFERENCES.md)
- [ ] Lab exercises created and tested
- [ ] Peer review completed

---

## 🔗 Cross-References

| Topic | Related Modules | Connection |
|-------|----------------|------------|
| Ports, Sockets, Multiplexing | [Module 05](../05-network-layer/README.md#052-logical-addressing), [Module 08](../08-application-layer/README.md#082-http-evolution), [Module 13](../13-network-management-and-troubleshooting/README.md#138-packet-capture--analysis) | IP:Port tuples → HTTP connections → Flow analysis |
| TCP 3-Way Handshake & State Machine | [Module 08](../08-application-layer/README.md#083-tls-transport-layer-security), [Module 09](../09-network-security/README.md#096-vpns), [Module 16](../16-advanced-networking/README.md#04-ebpfxdp-networking) | TCP → TLS handshake → VPN transports → eBPF socket tracing |
| TCP Reliability & Retransmission | [Module 05](../05-network-layer/README.md#0520-ipv4-fragmentation), [Module 12](../12-network-performance/README.md#124-tcp-performance-optimization), [Module 13](../13-network-management-and-troubleshooting/README.md#137-systematic-troubleshooting-frameworks) | IP fragmentation → TCP tuning → Troubleshooting retransmits |
| TCP Flow & Congestion Control | [Module 06](../06-routing/README.md#0631-convergence), [Module 12](../12-network-performance/README.md#123-bufferbloat--the-hidden-latency-killer), [Module 15](../15-modern-internet-architecture/README.md#155-internet-resilience--measurement) | Route convergence → Bufferbloat → Internet measurement |
| TCP Congestion Algorithms (CUBIC, BBR) | [Module 12](../12-network-performance/README.md#124-tcp-performance-optimization), [Module 16](../16-advanced-networking/README.md#04-ebpfxdp-networking) | Algorithm comparison → eBPF congestion control |
| UDP, QUIC, SCTP | [Module 08](../08-application-layer/README.md#082-http-evolution), [Module 09](../09-network-security/README.md#092-cryptography-foundations), [Module 16](../16-advanced-networking/README.md#04-ebpfxdp-networking) | HTTP/3 over QUIC → DTLS/QUIC security → XDP QUIC processing |

---



<div align="center">

**[⬆ Back to Top](#module-07-transport-layer)** | **[📖 Previous Module](../06-routing/README.md)** | **[📖 Next Module →](../08-application-layer/README.md)** | **[🏠 Repository Root](../README.md)**

</div>