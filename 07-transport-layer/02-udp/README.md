[Home](../../README.md)
> [Module 07: Transport Layer (TCP/UDP)](../README.md)
> Topic 02: UDP (User Datagram Protocol)

[← Previous Topic](../01-transport-layer-services/README.md)
[Module Index](../README.md)
[Next Topic →](../03-tcp-connection-management/README.md)

---

# Topic 02: UDP (User Datagram Protocol)

> **Module**: [07 - Transport Layer](../README.md) | **Status**: 📋 Planned | **Prerequisites**: [Topic 01: Transport Layer Services](01-transport-layer-services/README.md)

---

## 📖 Overview

UDP is a minimal, connectionless transport protocol that provides **datagram** delivery with no guarantees of reliability, ordering, or flow control. It adds only port addressing, optional checksum, and multiplexing on top of IP. This topic covers the UDP header, checksum calculation, use cases, and UDP-Lite for partial checksums.

---

## 🎯 Learning Objectives

- [ ] Diagram and explain the UDP header fields
- [ ] Calculate the UDP checksum (including pseudo-header)
- [ ] Identify when UDP is the appropriate transport choice
- [ ] Explain UDP-Lite and its use cases
- [ ] Compare UDP vs TCP trade-offs
- [ ] Understand how applications implement reliability on top of UDP

---

## 📚 Key Concepts

### UDP Header Structure

```
 0      7 8     15 16    23 24    31
+--------+--------+--------+--------+
|     Source Port      | Destination Port |
+--------+--------+--------+--------+
|     Length           |    Checksum      |
+--------+--------+--------+--------+
|                                   |
|          Data (Optional)          |
|                                   |
+-----------------------------------+
```

| Field | Size | Description |
|-------|------|-------------|
| **Source Port** | 16 bits | Sending process port (0 if not needed) |
| **Destination Port** | 16 bits | Receiving process port |
| **Length** | 16 bits | UDP header + data in bytes (min 8) |
| **Checksum** | 16 bits | Optional error detection (0 = disabled) |
| **Data** | Variable | Application payload |

**Header Size**: 8 bytes fixed (minimal overhead)

### UDP Checksum Calculation

The UDP checksum covers:
1. **Pseudo-header** (from IP layer)
2. **UDP header**
3. **Data** (padded to even bytes)

```mermaid
graph TD
    A[IP Source Address] --> P[Pseudo-Header]
    B[IP Destination Address] --> P
    C[Zero Byte] --> P
    D[Protocol (17)] --> P
    E[UDP Length] --> P
    F[UDP Header] --> Ck[Checksum]
    G[UDP Data] --> Ck
    P --> Ck
    Ck --> H[One's Complement Sum]
    H --> I[Final Checksum]
```

**Pseudo-Header Structure**:
```
 0      7 8     15 16    23 24    31
+--------+--------+--------+--------+
|         Source IP Address          |
+--------+--------+--------+--------+
|       Destination IP Address       |
+--------+--------+--------+--------+
|  Zero  |Protocol|   UDP Length     |
+--------+--------+--------+--------+
```

**Algorithm** (RFC 768):
1. Treat data as 16-bit words (pad last byte with 0 if odd)
2. Compute one's complement sum of all words
3. Take one's complement of the sum
4. Result = 0 → transmit as 0xFFFF (all 1s)

**IPv6 Changes** (RFC 2460):
- Pseudo-header uses IPv6 addresses (128-bit each)
- Next Header field = 17 (UDP)
- Upper-layer packet length = UDP length

### When to Use UDP

| Application Category | Examples | Why UDP? |
|---------------------|----------|----------|
| **Request-Response** | DNS, SNMP, NTP | Low latency, small packets, app handles retry |
| **Real-time Streaming** | VoIP (RTP), Video conferencing, Live streaming | Timeliness > reliability; no head-of-line blocking |
| **Gaming** | Multiplayer games | Low latency, predictable jitter |
| **Multicast/Broadcast** | IPTV, Service discovery | UDP supports multicast; TCP doesn't |
| **Tunneling/VPN** | WireGuard, OpenVPN (UDP mode) | Encapsulation, avoid TCP-over-TCP meltdown |
| **Bootstrapping** | DHCP, TFTP | No connection state needed |
| **Modern Transports** | QUIC, HTTP/3 | Build custom reliability on UDP |

### UDP-Lite (RFC 3828)

**Problem**: Standard UDP checksum covers entire payload — problematic for error-tolerant media (voice/video) where partial corruption is acceptable.

**Solution**: UDP-Lite allows **partial checksum** covering only header + first *N* bytes of payload.

```
UDP-Lite Header (same as UDP, but Checksum field = Checksum Coverage)
 0      7 8     15 16    23 24    31
+--------+--------+--------+--------+
|     Source Port      | Destination Port |
+--------+--------+--------+--------+
|    Checksum Coverage |    Checksum      |
+--------+--------+--------+--------+
|                                   |
|          Data                     |
|                                   |
+-----------------------------------+
```

| Checksum Coverage | Meaning |
|-------------------|---------|
| 0 | Full payload (standard UDP behavior) |
| 8–65535 | Cover header + first N bytes of data |
| < 8 | Invalid (must cover at least header) |

**Use Cases**: VoIP (AMR, EVRC codecs), video streaming (H.264), multimedia over wireless

---

## 📊 UDP vs TCP Comparison

| Feature | UDP | TCP |
|---------|-----|-----|
| **Connection** | No (datagram) | Yes (stream) |
| **Header Size** | 8 bytes | 20–60 bytes |
| **Reliability** | None | Full (ACK, retransmit) |
| **Ordering** | Not guaranteed | Guaranteed |
| **Flow Control** | None | Sliding window |
| **Congestion Control** | None (app responsibility) | Multiple algorithms |
| **Head-of-Line Blocking** | No | Yes |
| **Multicast/Broadcast** | Yes | No |
| **NAT Traversal** | Easier (stateless) | Harder (stateful) |
| **Typical Latency** | Lower (no handshake) | Higher (3-way handshake) |

---

## 🧪 Hands-On: UDP Analysis

```bash
# Capture UDP traffic
tcpdump -i eth0 -n udp port 53          # DNS
tcpdump -i eth0 -n udp port 123         # NTP
tcpdump -i eth0 -n udp -w udp.pcap      # Save to file

# Verify checksum (Wireshark)
# Frame → UDP → Checksum: 0xXXXX [correct/incorrect]

# Send UDP packet (netcat)
echo "test" | nc -u -w1 192.168.1.100 5000

# UDP server (socat)
socat -u UDP-RECV:5000,fork STDOUT

# Check UDP buffer sizes
sysctl net.core.rmem_max net.core.wmem_max
sysctl net.ipv4.udp_mem net.ipv4.udp_rmem_min
```

### Wireshark Display Filters
```
udp                    # All UDP
udp.port == 53         # DNS
udp.checksum == 0      # Checksum disabled
udp.length > 100       # Large datagrams
```

---

## 📝 Summary

- **UDP** = minimal transport: ports + optional checksum + multiplexing
- **8-byte header**: Source Port, Destination Port, Length, Checksum
- **Checksum** includes pseudo-header (IP addresses, protocol, length)
- **No reliability, ordering, flow control, congestion control** — application responsibility
- **Ideal for**: DNS, NTP, streaming, gaming, multicast, tunneling, QUIC
- **UDP-Lite** enables partial checksums for error-tolerant media

---

## 🔍 Check Your Understanding

<details>
<summary>Click to reveal questions</summary>

1. Why does UDP include a pseudo-header in its checksum calculation?
2. What happens when a UDP datagram exceeds the path MTU?
3. How does an application implement reliability on top of UDP?
4. Why is UDP preferred for real-time streaming over TCP?
5. What is the significance of checksum value 0xFFFF?
6. How does UDP-Lite differ from standard UDP in checksum coverage?

</details>

---

## 📚 Further Reading

- [RFC 768](https://tools.ietf.org/html/rfc768) — User Datagram Protocol
- [RFC 2460](https://tools.ietf.org/html/rfc2460) — IPv6 (UDP pseudo-header changes)
- [RFC 3828](https://tools.ietf.org/html/rfc3828) — UDP-Lite
- [RFC 8085](https://tools.ietf.org/html/rfc8085) — UDP Usage Guidelines
- Stevens, "TCP/IP Illustrated Vol. 1", Chapter 11: UDP
- Kurose & Ross, "Computer Networking", Section 3.3

---

> **Previous**: [01: Transport Layer Services](01-transport-layer-services/README.md) | **Next**: [03: TCP Connection Management](03-tcp-connection-management/README.md)

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Application Layer (Module 08)](../08-application-layer/README.md) | Dns | DNS over UDP |
| [Application Layer (Module 08)](../08-application-layer/README.md) | Streaming | RTP over UDP |
| [Wireless & Mobile (Module 10)](../10-wireless-and-mobile-networks/README.md) | Quic | QUIC over UDP |


<div align="center">
**[⬆ Back to Top](#topic-02-udp-user-datagram-protocol)** | **[📖 Module Index](../README.md)** | **[← Previous](../01-transport-layer-services/README.md)** | **[Next →](../03-tcp-connection-management/README.md)**
</div>
