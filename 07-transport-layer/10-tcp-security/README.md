# Topic 10: TCP Security — Attacks, Defenses, TCP-AO, Hardening

> **Module**: [07 - Transport Layer](../README.md) | **Status**: 📋 Planned | **Prerequisites**: [Topic 09: TCP Optimization](09-tcp-optimization/README.md)

---

## 📖 Overview

TCP was designed for reliability, not security. This topic covers classic and modern TCP attacks (RST injection, sequence prediction, SYN flood), defenses (SYN cookies, TCP-AO, MD5 signature option), and hardening strategies.

---

## 🎯 Learning Objectives

- [ ] Explain TCP threat model: on-path vs off-path attackers
- [ ] Detail sequence number prediction and blind spoofing
- [ ] Analyze RST/FIN injection attacks and mitigation
- [ ] Understand SYN flood and SYN cookie defense
- [ ] Compare TCP MD5 Signature Option (RFC 2385) vs TCP-AO (RFC 5925)
- [ ] Implement TCP hardening via sysctl and application design

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [09: TCP Optimization](09-tcp-optimization/README.md) | [Module 07](../README.md) | [11: QUIC/HTTP3](11-quic-http3/README.md) |

**Breadcrumb**: [Home](../../README.md) > [Module 07](../README.md) > TCP Security

---

## 🔗 Related Topics

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Network Security](../09-network-security/README.md) | 09 | Transport layer security context |
| [TLS/SSL](../08-application-layer/08-tls-ssl/README.md) | 08 | Application-layer encryption |
| [BGP Security](../09-network-security/09-secure-routing/README.md) | 09 | TCP-AO for BGP |
| [Firewall Technologies](../09-network-security/04-firewall-technologies/README.md) | 09 | TCP state inspection |

---

## 🎯 TCP Threat Model

### Attacker Capabilities

| Attacker Type | Position | Capabilities | Difficulty |
|---------------|----------|--------------|------------|
| **On-path** | Between endpoints | Read, modify, inject, drop packets | High (BGP hijack, compromise router) |
| **Off-path** | Not on path | Inject packets with guessed parameters | Medium (sequence prediction) |
| **Blind** | No visibility | Inject without seeing responses | High (needs prediction) |

### TCP's Trust Assumptions (Exploited)

```
1. Sequence numbers are hard to guess → False (predictable ISN)
2. Only endpoints know connection state → False (state can be inferred)
3. RST/FIN are legitimate → False (can be forged)
4. 3WHS proves identity → False (SYN flood, spoofing)
```

---

## 🔢 Sequence Number Attacks

### ISN Generation Evolution

| Algorithm | Description | Predictability |
|-----------|-------------|----------------|
| **RFC 793** | 64-bit counter, +1 per 4µs | **Trivial** (linear) |
| **RFC 1948** | ISN = M + F(local IP, local port, remote IP, remote port, secret) | **Hard** (cryptographic) |
| **Linux (per-CPU)** | Per-CPU counter + hash | **Hard** (if secret unknown) |

### Blind Spoofing Attack

```mermaid
sequenceDiagram
    participant Attacker
    participant Victim
    participant Server
    
    Note over Attacker: 1. Learn server IP/port
    Note over Attacker: 2. Guess ISN (or use timing side-channel)
    Attacker->>Server: SYN (spoofed src=Victim)
    Server->>Victim: SYN-ACK (ISN_server)
    Note over Attacker: 3. Predict ISN_server + 1
    Attacker->>Server: ACK (spoofed, predicted ISN)
    Server->>Server: Connection ESTABLISHED
    Attacker->>Server: Data injection (e.g., "rm -rf /")
```

### Mitigation: RFC 1948 ISN

```c
// Linux ISN generation (simplified)
static u32 tcp_v4_init_sequence(const struct sock *sk) {
    u32 hash = secure_tcp_sequence_number(
        inet_sk(sk)->inet_saddr,
        inet_sk(sk)->inet_daddr,
        inet_sk(sk)->inet_sport,
        inet_sk(sk)->inet_dport
    );
    return hash + current_time_increment();
}

// secure_tcp_sequence_number uses MD5/SHA1 with secret key
// Key rotated periodically
```

---

## 💥 RST/FIN Injection Attacks

### Attack Mechanics

```mermaid
sequenceDiagram
    participant Client
    participant Server
    participant Attacker
    
    Client->>Server: ESTABLISHED connection
    Note over Attacker: Sniff seq/ack (or predict)
    Attacker->>Server: RST (seq=expected_ack, spoofed src=Client)
    Server->>Server: Connection RESET
    Client->>Client: Connection RESET (unexpected)
```

### Vulnerable Window

```
Acceptable RST sequence range:
  rcv_nxt - window ≤ seq ≤ rcv_nxt + window

Larger window = easier attack
```

### Real-World Impact

| Target | Impact | Example |
|--------|--------|---------|
| **BGP** | Session reset → route flap | BGP hijack via RST injection |
| **SSH/TLS** | Connection drop → reauth | Downgrade attacks |
| **Database** | Transaction abort | Data inconsistency |

---

## 🛡️ RST/FIN Injection Defenses

### 1. Strict Sequence Validation (RFC 5961)

```bash
# Linux: RFC 5961 hardening (enabled by default in 4.5+)
sysctl net.ipv4.tcp_rfc5961=1

# Validates:
# - RST must be in-window (not just acceptable)
# - Challenge ACK for out-of-window RST
# - Rate-limit challenge ACKs
```

### 2. TCP-AO (TCP Authentication Option) — RFC 5925

```mermaid
graph LR
    subgraph TCP_AO[TCP-AO Header]
        Kind[Kind=254]
        Len[Length]
        KeyID[Key ID]
        MAC[MAC (16-32 bytes)]
        Next[Next Header]
    end
```

**Key Features**:
- **Per-connection keys** (derived from master key + connection ID)
- **Algorithm agility**: AES-CMAC, HMAC-SHA-1, HMAC-SHA-256
- **Replay protection**: Sequence number in MAC
- **Key rotation**: Automatic via Key ID

```bash
# Linux TCP-AO support (kernel 5.10+)
# Configure via iproute2 or setsockopt

# Example: BGP with TCP-AO
# ip tcp_auth add keyid 1 algo hmac-sha256 key "secret" \
#   src 192.0.2.1 dst 192.0.2.2 port 179
```

### 3. TCP MD5 Signature Option — RFC 2385 (Legacy)

```mermaid
graph LR
    subgraph TCP_MD5[TCP MD5 Option]
        Kind[Kind=19]
        Len[Length=18]
        Digest[MD5 Digest (16 bytes)]
    end
```

**Limitations**:
- Single shared secret per connection
- No algorithm agility (MD5 only)
- No key rotation
- Vulnerable to collision attacks

**Still used**: BGP (many implementations), some OSPF

---

## 🌊 SYN Flood Attacks & Defenses

### SYN Flood Mechanics

```mermaid
sequenceDiagram
    participant Attacker
    participant Server
    
    loop Many times (spoofed IPs)
        Attacker->>Server: SYN
        Server->>Server: Allocate TCB (SYN_RECV)
        Server->>Attacker: SYN-ACK
        Note over Attacker: No ACK sent (spoofed)
    end
    
    Note over Server: SYN queue exhausted
    Note over Server: Legitimate SYN dropped
```

### SYN Queue Structure

```
SYN Queue (incomplete connections):
  max = net.ipv4.tcp_max_syn_backlog (default 128)

Accept Queue (completed connections):
  max = listen() backlog parameter
```

### Defenses

| Defense | Mechanism | Trade-off |
|---------|-----------|-----------|
| **SYN Cookies** | Encode state in SYN-ACK seq#; verify on ACK | Lose TCP options on first packet |
| **SYN Proxy** | Firewall completes 3WHS, forwards to server | Adds latency, stateful |
| **Increase Backlog** | Larger SYN queue | Memory usage |
| **Rate Limiting** | Per-IP SYN rate limit | May block legitimate bursts |
| **TCP Fast Open** | Data in SYN, reduces round trips | Replay risk (mitigated by cookie) |

### SYN Cookies (RFC 4987)

```bash
# Enable (default ON in modern Linux)
sysctl net.ipv4.tcp_syncookies=1

# Cookie encodes:
# - MSS, Window Scale, SACK, Timestamp
# - Timestamp counter (time-based)
# - Hash of (src/dst IP, src/dst port, secret)
```

```mermaid
graph TD
    A[SYN Received] --> B{SYN Queue Full?}
    B -->|No| C[Normal: Allocate TCB, SYN-ACK]
    B -->|Yes| D[SYN Cookie Mode]
    D --> E[Encode State in SYN-ACK Seq]
    E --> F[Send SYN-ACK, No State Stored]
    F --> G[Client ACKs]
    G --> H[Verify Cookie]
    H -->|Valid| I[Recreate TCB, ESTABLISHED]
    H -->|Invalid| J[Drop]
```

### SYN Cookie Limitations

- **Lost TCP options**: SACK, Window Scale, Timestamps on first packet
- **No ECN negotiation** in SYN
- **Mitigation**: Client re-sends options in first data packet

---

## 🔒 TCP Hardening Checklist

### Kernel Parameters (sysctl)

```bash
# /etc/sysctl.d/99-tcp-hardening.conf

# SYN flood protection
net.ipv4.tcp_syncookies = 1
net.ipv4.tcp_max_syn_backlog = 4096
net.ipv4.tcp_synack_retries = 2    # Default 5, reduce for faster fail
net.ipv4.tcp_syn_retries = 3       # Default 6

# RFC 5961 - Improved robustness
net.ipv4.tcp_rfc5961 = 1
net.ipv4.tcp_challenge_ack_limit = 1000  # Rate limit challenge ACKs

# Invalid packet handling
net.ipv4.tcp_rfc1337 = 1           # TIME_WAIT assassination protection
net.ipv4.tcp_tw_reuse = 1          # Safe reuse (not recycle!)

# ICMP handling (prevent MTU blackhole)
net.ipv4.icmp_ignore_bogus_error_responses = 1
net.ipv4.icmp_errors_use_inbound_ifaddr = 1

# Source validation (anti-spoofing)
net.ipv4.conf.all.rp_filter = 1
net.ipv4.conf.default.rp_filter = 1
net.ipv4.conf.all.accept_source_route = 0
net.ipv4.conf.default.accept_source_route = 0

# Logging
net.ipv4.tcp_abort_on_overflow = 0  # Don't abort, drop silently
```

### Application-Level Hardening

```c
// 1. Disable Nagle for interactive (reduces latency, not security)
int flag = 1;
setsockopt(fd, IPPROTO_TCP, TCP_NODELAY, &flag, sizeof(flag));

// 2. Set keepalive for dead peer detection
int keepalive = 1;
int keepidle = 60;
int keepintvl = 10;
int keepcnt = 3;
setsockopt(fd, SOL_SOCKET, SO_KEEPALIVE, &keepalive, sizeof(keepalive));
setsockopt(fd, IPPROTO_TCP, TCP_KEEPIDLE, &keepidle, sizeof(keepidle));
setsockopt(fd, IPPROTO_TCP, TCP_KEEPINTVL, &keepintvl, sizeof(keepintvl));
setsockopt(fd, IPPROTO_TCP, TCP_KEEPCNT, &keepcnt, sizeof(keepcnt));

// 3. Use TCP-AO for critical connections (BGP, LDP)
// Requires kernel 5.10+ and iproute2
// setsockopt(fd, IPPROTO_TCP, TCP_AUTHOPT_KEY, ...)

// 4. Validate peer certificate (if using TLS over TCP)
// Not TCP-level, but essential

// 5. Limit connection rate per IP (application layer)
// Token bucket per client IP
```

### Network-Level Defenses

```bash
# iptables/nftables: Limit SYN rate per IP
nft add rule inet filter input tcp flags syn \
  limit rate 100/second burst 50 packets accept

# Drop invalid state packets
nft add rule inet filter input ct state invalid drop

# BGP: TCP-AO or MD5 via FRR/BIRD
# FRR config:
# neighbor 192.0.2.2 remote-as 65001
# neighbor 192.0.2.2 password tcp-ao keychain MYKEYS
```

---

## 🔬 Attack Detection & Monitoring

### NetFlow/sFlow Indicators

| Metric | Normal | Attack Indicator |
|--------|--------|------------------|
| **SYN/ACK ratio** | ~1:1 | High SYN, low ACK |
| **Connection rate** | Steady | Sudden spike |
| **Half-open connections** | Low | High (SYN_RECV) |
| **RST rate** | Low | Spike (injection) |

### eBPF TCP Monitoring

```bash
# Trace RST injection attempts
bpftrace -e '
tracepoint:tcp:tcp_receive_reset {
    printf("RST from %s:%d to %s:%d\n",
           ntop(args->saddr), args->sport,
           ntop(args->daddr), args->dport);
}'

# Monitor SYN queue overflow
bpftrace -e '
tracepoint:tcp:tcp_listen_overflow {
    printf("SYN queue overflow on port %d\n", args->port);
}'
```

### Wireshark Filters

```bash
# Suspicious RST
tcp.flags.reset && tcp.seq < tcp.ack

# SYN flood
tcp.flags.syn == 1 && tcp.flags.ack == 0

# Sequence prediction attempt
tcp.analysis.ack_rtt > 1000  # Unusually high RTT for ACK
```

---

## 📝 Summary

- **Sequence prediction**: Mitigated by RFC 1948 cryptographic ISN generation
- **RST/FIN injection**: Defended by RFC 5961 strict validation, TCP-AO authentication
- **SYN flood**: Mitigated by SYN cookies (default ON), backlog tuning, rate limiting
- **TCP-AO (RFC 5925)**: Modern replacement for TCP MD5; algorithm agility, key rotation
- **Hardening**: Enable `tcp_rfc5961`, `tcp_syncookies`, `rp_filter`; use keepalive; application-level rate limiting
- **Monitoring**: NetFlow for anomalies, eBPF for kernel-level visibility, Wireshark for deep inspection

---

## 🔍 Check Your Understanding

<details>
<summary>Click to reveal questions</summary>

1. Why is RFC 1948 ISN generation resistant to prediction?
2. What is the "acceptable window" for RST packets, and why does a larger window increase attack surface?
3. How does SYN cookie encode TCP options without storing state?
4. What is the key difference between TCP MD5 and TCP-AO regarding key management?
5. Why does `tcp_tw_recycle` break with NAT but `tcp_tw_reuse` is safe?
6. How can an application detect if its connection was reset by an injection attack vs legitimate peer?

</details>

---

## 📚 Further Reading

- [RFC 5925](https://tools.ietf.org/html/rfc5925) — TCP Authentication Option (TCP-AO)
- [RFC 5961](https://tools.ietf.org/html/rfc5961) — Improving TCP's Robustness
- [RFC 4987](https://tools.ietf.org/html/rfc4987) — TCP SYN Cookies
- [RFC 2385](https://tools.ietf.org/html/rfc2385) — TCP MD5 Signature Option (Historic)
- [RFC 1948](https://tools.ietf.org/html/rfc1948) — Defending Against Sequence Number Attacks
- Linux kernel: `net/ipv4/tcp_ipv4.c`, `net/ipv4/tcp_authopt.c`
- Bellovin, "Security Problems in the TCP/IP Protocol Suite" (1989)
- CPNI, "TCP Security" (UK gov technical report)

---

> **Previous**: [09: TCP Optimization](09-tcp-optimization/README.md) | **Next**: [11: QUIC/HTTP3](11-quic-http3/README.md)