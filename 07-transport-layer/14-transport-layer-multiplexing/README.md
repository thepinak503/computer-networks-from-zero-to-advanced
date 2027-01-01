[Home](../../README.md)
> [Module 07: Transport Layer (TCP/UDP)](../README.md)
> Topic 14: Transport Layer Multiplexing — Ports, Sockets, 5-Tuple, Demultiplexing

[← Previous Topic](../13-dccp/README.md)
[Module Index](../README.md)
[Next Topic →](../15-middlebox-interactions/README.md)

---

# Topic 14: Transport Layer Multiplexing — Ports, Sockets, 5-Tuple, Demultiplexing

> **Module**: [07 - Transport Layer](../README.md) | **Status**: 📋 Planned | **Prerequisites**: [Topic 13: DCCP](13-dccp/README.md)

---

## 📖 Overview

Multiplexing allows multiple applications to share a single network interface. This topic covers port architecture, socket APIs, the 5-tuple connection identifier, demultiplexing algorithms, and how modern transports (TCP, UDP, SCTP, QUIC) handle concurrent connections.

---

## 🎯 Learning Objectives

- [ ] Explain port number space: well-known, registered, ephemeral
- [ ] Detail socket API: bind, listen, connect, accept
- [ ] Understand 5-tuple: the connection identifier
- [ ] Explain demultiplexing: packet → socket lookup
- [ ] Compare multiplexing in TCP, UDP, SCTP, QUIC
- [ ] Analyze port exhaustion and mitigation (SO_REUSEPORT, port ranges)

---

## 🔢 Port Number Architecture

### Port Ranges (RFC 6335)

| Range | Name | Assignment | Examples |
|-------|------|------------|----------|
| **0** | Reserved | Not usable | — |
| **1-1023** | Well-Known (System) | IANA, requires root | 22 SSH, 53 DNS, 80 HTTP, 443 HTTPS |
| **1024-49151** | Registered (User) | IANA registration | 3306 MySQL, 5432 PostgreSQL, 8080 HTTP-alt |
| **49152-65535** | Ephemeral (Dynamic) | OS auto-assign | Client source ports |

### Ephemeral Port Configuration

```bash
# Linux default range
sysctl net.ipv4.ip_local_port_range
# Default: 32768 60999

# Expand for high-concurrency servers
sysctl -w net.ipv4.ip_local_port_range="1024 65535"

# View current usage
ss -tan | awk '{print $5}' | cut -d: -f2 | sort -n | uniq -c | sort -rn
```

### Port Assignment Authorities

```
IANA (Internet Assigned Numbers Authority):
  - Well-known: IETF Review / IESG Approval
  - Registered: First Come First Served / Expert Review
  - Dynamic: Not registered
  
Common conflicts:
  - Multiple apps wanting same well-known port
  - Ephemeral range too small → port exhaustion
  - Container/VM port conflicts
```

---

## 🔌 Socket API Deep Dive

### Socket Creation

```c
// TCP
int tcp_fd = socket(AF_INET, SOCK_STREAM, IPPROTO_TCP);

// UDP
int udp_fd = socket(AF_INET, SOCK_DGRAM, IPPROTO_UDP);

// SCTP
int sctp_fd = socket(AF_INET, SOCK_STREAM, IPPROTO_SCTP);  // or SOCK_SEQPACKET

// QUIC (user-space, e.g., quic-go, lsquic)
// No kernel socket; uses UDP socket + QUIC library
```

### Bind — Assigning Local Address

```c
struct sockaddr_in addr = {
    .sin_family = AF_INET,
    .sin_port = htons(8080),      // 0 = auto-assign ephemeral
    .sin_addr.s_addr = htonl(INADDR_ANY)  // 0.0.0.0 = all interfaces
};

bind(fd, (struct sockaddr*)&addr, sizeof(addr));

// Options:
setsockopt(fd, SOL_SOCKET, SO_REUSEADDR, &(int){1}, sizeof(int));
// Allows binding to port in TIME_WAIT
// SO_REUSEPORT (Linux 3.9+): Multiple sockets bind same port (load balancing)
```

### Listen — Passive Open (TCP/SCTP)

```c
listen(fd, backlog);
// backlog: max queued connections (SYN_RECV + ESTABLISHED)
// Linux: capped at net.core.somaxconn (default 128)
// For high concurrency: increase both
sysctl -w net.core.somaxconn=4096
listen(fd, 4096);
```

### Connect — Active Open

```c
struct sockaddr_in server = {
    .sin_family = AF_INET,
    .sin_port = htons(443),
    .sin_addr.s_addr = inet_addr("1.2.3.4")
};

connect(fd, (struct sockaddr*)&server, sizeof(server));

// Non-blocking connect
fcntl(fd, F_SETFL, O_NONBLOCK);
connect(fd, ...);  // Returns EINPROGRESS
// poll/epoll for writable → connected
```

### Accept — Server Accepts Connection

```c
struct sockaddr_in client;
socklen_t len = sizeof(client);
int client_fd = accept(fd, (struct sockaddr*)&client, &len);

// accept4() flags (Linux):
// SOCK_NONBLOCK, SOCK_CLOEXEC

// SO_REUSEPORT: Multiple threads/processes call accept() on same port
// Kernel distributes connections (load balancing)
```

---

## 🎯 The 5-Tuple Connection Identifier

### Definition

```
5-Tuple = {
    Source IP,
    Destination IP,
    Source Port,
    Destination Port,
    Protocol (TCP=6, UDP=17, SCTP=132, etc.)
}
```

### Uniqueness Guarantee

```
Each 5-tuple uniquely identifies a transport connection
- Two connections cannot share the same 5-tuple
- Different protocols can share IP:port (TCP 80 vs UDP 80)
- IPv4 vs IPv6 are separate (different address families)
```

### 5-Tuple in Packet Processing

```mermaid
graph TD
    Packet[Incoming Packet] --> Parse[Parse IP Header]
    Parse --> Proto{Protocol?}
    Proto -->|TCP| TCP[TCP Demux]
    Proto -->|UDP| UDP[UDP Demux]
    Proto -->|SCTP| SCTP[SCTP Demux]
    
    TCP --> Lookup[Hash Table Lookup]
    Lookup --> Key[Key: 5-Tuple]
    Key --> Socket[Socket Struct]
    Socket --> Deliver[Deliver to Receive Buffer]
```

---

## 🔍 Demultiplexing Algorithms

### Hash Table Lookup (Linux)

```c
// Simplified kernel logic (net/ipv4/tcp_ipv4.c)
struct sock *tcp_v4_lookup(struct net *net, __be32 saddr, __be16 sport,
                           __be32 daddr, __be16 dport, int dif) {
    u32 hash = tcp_v4_hash(saddr, sport, daddr, dport);
    struct hlist_nulls_head *head = &tcp_hashinfo.ehash[hash];
    
    // Iterate bucket, match 5-tuple
    sk_nulls_for_each(sk, node, head) {
        if (sk->sk_family == AF_INET &&
            inet_sk(sk)->inet_sport == sport &&
            inet_sk(sk)->inet_dport == dport &&
            sk->sk_rcv_saddr == daddr &&
            sk->sk_daddr == saddr) {
            return sk;  // Found!
        }
    }
    return NULL;
}
```

### Hash Function

```
Hash = jhash_3words(saddr, daddr, (sport << 16) | dport, secret)
// secret: per-boot random value (prevents hash DoS)
```

### Connection Lookup Optimization

| Technique | Description |
|-----------|-------------|
| **Listener Hash** | Separate hash for listening sockets (no dport/sport) |
| **TIME_WAIT Optimization** | Dedicated TIME_WAIT hash (tw_timer) |
| **RSS/RPS** | Hardware/software receive scaling distributes to CPUs |
| **XDP/BPF** | Early demux in driver/BPF (bypass kernel stack) |

---

## 📊 Multiplexing Across Protocols

### TCP: Connection-Oriented Multiplexing

```
Each connection = unique 5-tuple
State machine per connection (11 states)
In-order byte stream per connection
Head-of-line blocking within connection
```

### UDP: Datagram Multiplexing

```
Single socket can receive from multiple peers
Application must demultiplex (recvfrom returns peer addr)
No connection state (stateless)
Common pattern: One socket per server, many clients
```

### SCTP: Association + Stream Multiplexing

```
Association = 5-tuple (like TCP connection)
Multiple streams per association (stream ID in DATA chunk)
Each stream independently ordered
No HOL blocking across streams
```

### QUIC: Connection ID + Stream Multiplexing

```
Connection ID (CID): 0-20 bytes, replaces 5-tuple for migration
Streams: Bidirectional + Unidirectional (64-bit Stream ID)
Each stream: independent flow control, ordering
No HOL blocking across streams
CID allows migration across IP/port changes
```

### Comparison Table

| Aspect | TCP | UDP | SCTP | QUIC |
|--------|-----|-----|------|------|
| **Identifier** | 5-tuple | 5-tuple (per packet) | 5-tuple (association) | Connection ID |
| **Streams** | 1 byte stream | 0 (app-managed) | Multiple (explicit) | Multiple (explicit) |
| **Ordering** | Per connection | None | Per stream | Per stream |
| **HOL Blocking** | Yes | N/A | No | No |
| **Migration** | No (breaks) | App-level | Limited | **Yes (CID)** |
| **State** | Per connection | None | Per association | Per connection |

---

## ⚡ High-Concurrency Patterns

### SO_REUSEPORT (Linux 3.9+)

```c
// Multiple processes/threads create socket
int fd = socket(AF_INET, SOCK_STREAM, 0);
setsockopt(fd, SOL_SOCKET, SO_REUSEPORT, &(int){1}, sizeof(int));
bind(fd, ...);
listen(fd, backlog);

// Each calls accept() — kernel distributes
// Benefits:
// - Lock-free accept (no single listen socket lock)
// - Better CPU locality
// - Zero-downtime restart (new process binds, old stops accepting)
```

### Connection Threading Models

```mermaid
graph TD
    subgraph Model1[Thread per Connection]
        M1[Main Thread] --> T1[Thread 1: Conn 1]
        M1 --> T2[Thread 2: Conn 2]
        M1 --> T3[Thread N: Conn N]
    end
    
    subgraph Model2[Event Loop + Thread Pool]
        M2[Event Loop\n(epoll/kqueue/IOCP)] --> W1[Worker 1]
        M2 --> W2[Worker 2]
        M2 --> W3[Worker N]
    end
    
    subgraph Model3[SO_REUSEPORT + Workers]
        L[Listener\nSO_REUSEPORT] --> W1[Worker 1\naccept()]
        L --> W2[Worker 2\naccept()]
        L --> W3[Worker N\naccept()]
    end
    
    style Model3 fill:#e8f5e9
```

### Port Exhaustion & Mitigation

| Problem | Solution |
|---------|----------|
| **Client: ephemeral port exhaustion** | Expand `ip_local_port_range`, enable `tcp_tw_reuse` |
| **Server: single port bottleneck** | `SO_REUSEPORT` + multiple listeners |
| **TIME_WAIT accumulation** | `tcp_tw_reuse=1`, reduce `tcp_fin_timeout` |
| **Container port conflicts** | User namespaces, port mapping, IPv6 |

---

## 🛠️ Advanced Socket Options

| Option | Level | Purpose |
|--------|-------|---------|
| **SO_REUSEADDR** | SOL_SOCKET | Bind to port in TIME_WAIT |
| **SO_REUSEPORT** | SOL_SOCKET | Multiple sockets bind same port |
| **SO_BINDTODEVICE** | SOL_SOCKET | Bind to specific interface |
| **SO_RECVBUF/SO_SNDBUF** | SOL_SOCKET | Buffer sizes |
| **TCP_FASTOPEN** | IPPROTO_TCP | Data in SYN (TFO) |
| **TCP_DEFER_ACCEPT** | IPPROTO_TCP | Wake app only on data (not SYN) |
| **TCP_USER_TIMEOUT** | IPPROTO_TCP | Max time for unacked data |
| **UDP_SEGMENT** | IPPROTO_UDP | GSO (Generic Segmentation Offload) |
| **UDP_GRO** | IPPROTO_UDP | GRO (Generic Receive Offload) |

---

## 🧪 Hands-On: Multiplexing Analysis

```bash
# 1. View all listeners
ss -ltn
# State: LISTEN, Local Address:Port

# 2. View established connections with 5-tuple
ss -tan '( sport = :443 or dport = :443 )'

# 3. View socket memory usage
ss -tan --extended --memory

# 4. Per-process socket mapping
ss -tanp | grep nginx

# 5. SO_REUSEPORT demo
# Terminal 1: python3 -c "import socket; s=socket.socket(); s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEPORT, 1); s.bind(('', 8080)); s.listen(5); print('PID', os.getpid()); conn, _ = s.accept(); print('Accepted')"
# Terminal 2: same command (different PID)
# Terminal 3: nc localhost 8080
# Observe which process accepts

# 6. Port usage histogram
ss -tan | awk '{print $5}' | cut -d: -f2 | sort -n | uniq -c | sort -rn | head -20

# 7. Kernel hash table stats
cat /proc/net/tcp | wc -l  # TCP connections
cat /proc/net/udp | wc -l  # UDP sockets
```

---

## 📝 Summary

- **Ports**: 16-bit space; well-known (1-1023), registered (1024-49151), ephemeral (49152-65535)
- **Socket API**: bind → listen → accept (server); connect (client); 5-tuple identifies connection
- **Demultiplexing**: Hash table lookup on 5-tuple; optimized with listener hash, RSS/RPS, XDP
- **Protocol differences**: TCP (1 stream/conn), UDP (app-managed), SCTP (multi-stream/association), QUIC (CID + multi-stream)
- **High concurrency**: SO_REUSEPORT for lock-free accept; expand ephemeral range; manage TIME_WAIT
- **Modern patterns**: Event loops + thread pools; user-space networking (DPDK, io_uring); QUIC in user-space

---

## 🔍 Check Your Understanding

<details>
<summary>Click to reveal questions</summary>

1. Why can TCP port 80 and UDP port 80 coexist on the same host?
2. What happens when two processes try to bind to the same IP:port without SO_REUSEPORT?
3. How does QUIC's Connection ID solve the migration problem that 5-tuple cannot?
4. What is the difference between SO_REUSEADDR and SO_REUSEPORT?
5. Why does the kernel use a random secret in the hash function for demultiplexing?
6. How does SCTP's stream ID interact with the 5-tuple for demultiplexing?

</details>

---

## 📚 Further Reading

- [RFC 6335](https://tools.ietf.org/html/rfc6335) — Port Number Registry
- Stevens, *Unix Network Programming Vol. 1*, Ch. 4-7 (Sockets)
- Linux kernel: `net/ipv4/tcp_ipv4.c`, `net/ipv4/udp.c`, `net/sctp/`
- `man 7 socket`, `man 7 tcp`, `man 7 udp`, `man 7 sctp`
- Wright & Stevens, *TCP/IP Illustrated Vol. 2*, Ch. 25 (Demultiplexing)
- Linux Scalability: `Documentation/networking/scaling.rst`

---

> **Previous**: [13: DCCP](13-dccp/README.md) | **Next**: [15: Middlebox Interactions](15-middlebox-interactions/README.md)

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Network Models (Module 02)](../02-network-models/README.md) | Multiplexing | Multiplexing & demultiplexing |
| [Application Layer (Module 08)](../08-application-layer/README.md) | Paradigms | Application paradigms |
| [Network Layer (Module 05)](../05-network-layer/README.md) | Functions | Network layer functions |
| [Application Layer (Module 08)](../08-application-layer/README.md) | Http2 | HTTP/2 streams |


<div align="center">
**[⬆ Back to Top](#topic-14-transport-layer-multiplexing-ports-sockets-5-tuple-demultiplexing)** | **[📖 Module Index](../README.md)** | **[← Previous](../13-dccp/README.md)** | **[Next →](../15-middlebox-interactions/README.md)**
</div>
