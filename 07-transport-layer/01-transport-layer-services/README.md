[Home](../../README.md)
> [Module 07: Transport Layer (TCP/UDP)](../README.md)
> Topic 01: Transport Layer Services

[← Previous Topic](../README.md)
[Module Index](../README.md)
[Next Topic →](../02-udp/README.md)

---

# Topic 01: Transport Layer Services

> **Module**: [07 - Transport Layer](../README.md) | **Status**: 📋 Planned | **Prerequisites**: [Module 02](../02-network-models/README.md) (Multiplexing, Port Addressing)

---

## 📖 Overview

The transport layer provides logical communication between processes running on different hosts. Unlike the network layer which provides host-to-host communication, the transport layer provides **process-to-process** delivery using **port numbers**. This topic covers the fundamental services, primitives, and the socket API that applications use to access transport services.

---

## 🎯 Learning Objectives

- [ ] Distinguish between transport layer and network layer responsibilities
- [ ] Explain port addressing and the 16-bit port space (well-known, registered, ephemeral)
- [ ] Describe multiplexing and demultiplexing at the transport layer
- [ ] Compare connection-oriented vs connectionless transport services
- [ ] Understand transport service primitives (LISTEN, CONNECT, SEND, RECEIVE, DISCONNECT)
- [ ] Use the socket API: socket(), bind(), listen(), accept(), connect(), send(), recv(), close()
- [ ] Explain the relationship between sockets and transport protocols

---

## 📚 Key Concepts

### Transport Layer vs Network Layer

```mermaid
graph TD
    A[Application Layer] --> B[Transport Layer]
    B --> C[Network Layer]
    C --> D[Data Link Layer]
    D --> E[Physical Layer]
    
    B1[Process-to-Process<br/>Port Numbers] --> B
    C1[Host-to-Host<br/>IP Addresses] --> C
    
    style B fill:#e1f5fe
    style C fill:#fff3e0
```

| Aspect | Network Layer (IP) | Transport Layer (TCP/UDP) |
|--------|-------------------|---------------------------|
| **Scope** | Host-to-host | Process-to-process |
| **Addressing** | IP addresses (32/128-bit) | Port numbers (16-bit) |
| **Reliability** | Best-effort (unreliable) | Optional (TCP: reliable, UDP: unreliable) |
| **Flow Control** | None | Yes (TCP) |
| **Congestion Control** | None | Yes (TCP) |
| **Ordering** | Not guaranteed | Guaranteed (TCP) |

### Port Addressing

```
┌─────────────────────────────────────────────────────────────┐
│                    16-bit Port Space (0–65535)              │
├─────────────────┬──────────────────────┬────────────────────┤
│  Well-Known     │  Registered          │  Ephemeral/Dynamic │
│  Ports (0–1023) │  Ports (1024–49151)  │  Ports (49152–65535)│
├─────────────────┼──────────────────────┼────────────────────┤
│  HTTP: 80       │  MySQL: 3306         │  Client-side       │
│  HTTPS: 443     │  PostgreSQL: 5432    │  auto-assigned     │
│  SSH: 22        │  Redis: 6379         │  per connection    │
│  DNS: 53        │  gRPC: 50051         │                    │
│  SMTP: 25       │  Docker: 2375        │  IANA recommends   │
│  NTP: 123       │  Kubernetes: 6443    │  49152–65535       │
└─────────────────┴──────────────────────┴────────────────────┘
```

**Key Points**:
- **Well-known ports** (0–1023): Require root/admin privileges to bind; assigned by IANA
- **Registered ports** (1024–49151): Assigned by IANA on request; used by standard services
- **Ephemeral ports** (49152–65535): Automatically assigned to client connections; OS-managed

### Multiplexing & Demultiplexing

```mermaid
sequenceDiagram
    participant App1 as Application 1 (Port 5000)
    participant App2 as Application 2 (Port 5001)
    participant Transport as Transport Layer
    participant Network as Network Layer (IP)
    
    App1->>Transport: send(data, port=5000)
    App2->>Transport: send(data, port=5001)
    Transport->>Transport: Multiplex: Add src/dst ports
    Transport->>Network: Send segments
    Network->>Network: Route packets
    Network->>Transport: Deliver segments
    Transport->>Transport: Demultiplex: Check dst port
    Transport->>App1: deliver(data) if port=5000
    Transport->>App2: deliver(data) if port=5001
```

**Demultiplexing Keys**:
- **UDP**: Destination port only (connectionless)
- **TCP**: 4-tuple (src IP, src port, dst IP, dst port) — connection-oriented

### Service Primitives

| Primitive | Direction | Description |
|-----------|-----------|-------------|
| **LISTEN** | App → Transport | Block waiting for incoming connection (TCP) |
| **CONNECT** | App → Transport | Actively initiate connection (TCP) |
| **SEND** | App → Transport | Transmit data |
| **RECEIVE** | App → Transport | Block waiting for data |
| **DISCONNECT** | App → Transport | Terminate connection (TCP) |

### Socket API (Berkeley Sockets)

```c
// Socket creation
int sockfd = socket(AF_INET, SOCK_STREAM, 0);  // TCP
int sockfd = socket(AF_INET, SOCK_DGRAM, 0);   // UDP

// Binding to local address/port
struct sockaddr_in addr = {
    .sin_family = AF_INET,
    .sin_port = htons(8080),
    .sin_addr.s_addr = INADDR_ANY
};
bind(sockfd, (struct sockaddr*)&addr, sizeof(addr));

// TCP Server
listen(sockfd, SOMAXCONN);           // Mark as passive
int connfd = accept(sockfd, NULL, NULL); // Accept connection

// TCP Client
connect(sockfd, (struct sockaddr*)&server_addr, sizeof(server_addr));

// Data transfer
send(sockfd, buffer, len, 0);        // TCP
sendto(sockfd, buffer, len, 0, (struct sockaddr*)&dest, sizeof(dest)); // UDP
recv(sockfd, buffer, len, 0);        // TCP
recvfrom(sockfd, buffer, len, 0, (struct sockaddr*)&src, &addrlen);    // UDP

// Cleanup
close(sockfd);
```

---

## 📊 Comparison: Connection-Oriented vs Connectionless

| Feature | Connection-Oriented (TCP) | Connectionless (UDP) |
|---------|---------------------------|----------------------|
| **Setup** | 3-way handshake required | None |
| **State** | Maintains connection state | Stateless |
| **Reliability** | Guaranteed delivery, ordering | Best-effort |
| **Flow Control** | Sliding window | None |
| **Congestion Control** | Yes (multiple algorithms) | None (application-level) |
| **Overhead** | Higher (headers, state) | Lower (8-byte header) |
| **Use Cases** | Web, email, file transfer | DNS, streaming, gaming, QUIC |

---

## 🧪 Hands-On: Exploring Ports

```bash
# View listening ports
ss -tuln                    # Linux (socket statistics)
netstat -tuln               # Legacy
lsof -i -P -n               # List open files (ports)

# View ephemeral port range
cat /proc/sys/net/ipv4/ip_local_port_range
# Typical output: 32768   60999

# Test with netcat
nc -l 8080                  # Listen on port 8080 (TCP)
nc -u -l 53                 # Listen on port 53 (UDP)
nc hostname 8080            # Connect to TCP port
nc -u hostname 53           # Connect to UDP port
```

---

## 📝 Summary

- The transport layer bridges the gap between **host-to-host** (network layer) and **process-to-process** communication
- **Port numbers** (16-bit) identify endpoints within a host
- **Multiplexing** combines multiple application streams; **demultiplexing** delivers to correct process
- Two service models: **connection-oriented** (TCP) and **connectionless** (UDP)
- The **socket API** is the standard programming interface for transport services

---

## 🔍 Check Your Understanding

<details>
<summary>Click to reveal questions</summary>

1. What is the key difference between network layer addressing and transport layer addressing?
2. Why does TCP need a 4-tuple for demultiplexing while UDP only needs destination port?
3. What are the three port ranges and which requires root privileges?
4. Describe the sequence of socket calls for a TCP server vs TCP client.
5. When would you choose UDP over TCP? Give three specific examples.

</details>

---

## 📚 Further Reading

- [RFC 793](https://tools.ietf.org/html/rfc793) — TCP Specification (Service Model)
- [RFC 768](https://tools.ietf.org/html/rfc768) — UDP Specification
- [RFC 1122](https://tools.ietf.org/html/rfc1122) — Host Requirements (Transport Layer)
- Stevens, "TCP/IP Illustrated Vol. 1", Chapter 1: Introduction
- Tanenbaum, "Computer Networks", Chapter 5.1–5.2

---

> **Next**: [Topic 02: UDP](02-udp/README.md) →

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Network Models (Module 02)](../02-network-models/README.md) | Multiplexing | Multiplexing & demultiplexing |
| [Application Layer (Module 08)](../08-application-layer/README.md) | Paradigms | Application paradigms |
| [Network Layer (Module 05)](../05-network-layer/README.md) | Functions | Network layer functions |
| [Network Models (Module 02)](../02-network-models/README.md) | Transport | Layer services |
| [Network Layer (Module 05)](../05-network-layer/README.md) | Network | Network services |


<div align="center">
**[⬆ Back to Top](#topic-01-transport-layer-services)** | **[📖 Module Index](../README.md)** | **[← Previous](../README.md)** | **[Next →](../02-udp/README.md)**
</div>
