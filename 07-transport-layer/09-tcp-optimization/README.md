[Home](../../README.md)
> [Module 07: Transport Layer (TCP/UDP)](../README.md)
> Topic 09: TCP Optimization — Buffer Tuning, Window Scaling, BBR, Performance

[← Previous Topic](../08-tcp-timers/README.md)
[Module Index](../README.md)
[Next Topic →](../10-tcp-security/README.md)

---

# Topic 09: TCP Optimization — Buffer Tuning, Window Scaling, BBR, Performance

> **Module**: [07 - Transport Layer](../README.md) | **Status**: 📋 Planned | **Prerequisites**: [Topic 08: TCP Timers](08-tcp-timers/README.md)

---

## 📖 Overview

TCP performance optimization spans buffer sizing, window scaling, congestion control selection, and kernel parameter tuning. This topic covers practical optimization for datacenter, WAN, and high-latency environments.

---

## 🎯 Learning Objectives

- [ ] Calculate optimal buffer sizes using Bandwidth-Delay Product (BDP)
- [ ] Configure Window Scaling (RFC 1323) for high BDP paths
- [ ] Select and tune congestion control: CUBIC vs BBR vs DCTCP
- [ ] Optimize TCP for datacenter (low RTT, shallow buffers) vs WAN (high RTT, bufferbloat)
- [ ] Use `ss`, `iperf3`, `Wireshark` for performance analysis
- [ ] Apply sysctl tuning for specific workloads

---

## 📐 Bandwidth-Delay Product (BDP) — The Foundation

### BDP Calculation

```
BDP (bits) = Bandwidth (bps) × RTT (seconds)
BDP (bytes) = Bandwidth (Bps) × RTT (seconds)
```

### BDP Examples

| Link | Bandwidth | RTT | BDP | Window Scale Needed |
|------|-----------|-----|-----|---------------------|
| LAN | 10 Gbps | 0.5 ms | 625 KB | 10 (×1024) |
| Datacenter | 25 Gbps | 0.1 ms | 312 KB | 9 (×512) |
| Metro | 10 Gbps | 2 ms | 2.5 MB | 12 (×4096) |
| Cross-country | 10 Gbps | 50 ms | 62.5 MB | 16 (×65536) |
| Transatlantic | 100 Gbps | 100 ms | 1.25 GB | 18 (×262144) |
| Satellite (LEO) | 1 Gbps | 40 ms | 5 MB | 13 (×8192) |

### Window Scaling (RFC 1323)

```
Effective Window = rwnd × 2^shift_count
Max shift_count = 14 (Linux) → 65535 × 16384 = 1 GB
```

```bash
# Enable window scaling (default ON in modern Linux)
sysctl net.ipv4.tcp_window_scaling=1

# Check current scaling
ss -ti | grep wscale
# Output: wscale:7,7  (send scale 7, recv scale 7)
```

---

## 🎛️ Socket Buffer Tuning

### Buffer Sizing Rules

```
Optimal Buffer ≥ BDP
But: 
  - Too small → throughput limited by window
  - Too large → bufferbloat, memory pressure
  - Rule: 2×BDP for safety margin
```

### Linux Buffer Sysctls

```bash
# Read buffers (per socket)
sysctl net.ipv4.tcp_rmem
# Default: 4096  131072  6291456  (min, default, max)

sysctl net.ipv4.tcp_wmem
# Default: 4096  16384  4194304  (min, default, max)

# Global memory limits (all TCP sockets combined)
sysctl net.ipv4.tcp_mem
# Default: pages (min, pressure, max)
```

### Autotuning (Default ON)

```bash
# Enable autotuning (dynamic buffer adjustment)
sysctl net.ipv4.tcp_moderate_rcvbuf=1  # Receiver buffer
sysctl net.ipv4.tcp_adv_win_scale=1    # Buffer accounting

# Autotuning grows buffer up to tcp_rmem/wmem max
# based on measured BDP and rwnd
```

### Manual Tuning for Known BDP

```bash
# Example: 10 Gbps, 50 ms RTT → BDP = 62.5 MB
# Set max to 2×BDP = 125 MB

sysctl -w net.ipv4.tcp_rmem='4096 131072 131072000'
sysctl -w net.ipv4.tcp_wmem='4096 16384 131072000'

# Increase global memory
sysctl -w net.ipv4.tcp_mem='10000000 20000000 40000000'  # pages (4KB each)

# Persist in /etc/sysctl.d/99-tcp-tuning.conf
```

### Per-Socket Buffer Override (Application)

```c
// Set per-socket buffers (bypasses autotuning max)
int rcvbuf = 125 * 1024 * 1024;  // 125 MB
int sndbuf = 125 * 1024 * 1024;
setsockopt(fd, SOL_SOCKET, SO_RCVBUF, &rcvbuf, sizeof(rcvbuf));
setsockopt(fd, SOL_SOCKET, SO_SNDBUF, &sndbuf, sizeof(sndbuf));
// Note: Linux doubles the value internally
```

---

## 🚀 Congestion Control Selection

### Algorithm Comparison for Environments

| Environment | Recommended | Why |
|-------------|-------------|-----|
| **Datacenter (low RTT, ECN)** | **DCTCP** / **BBRv2** | ECN marking, shallow buffers, low latency |
| **General Internet (WAN)** | **BBRv2** / **CUBIC** | Bufferbloat resilience, fairness |
| **High loss (wireless, satellite)** | **BBRv3** / **Westwood** | Loss ≠ congestion |
| **High BW×delay (long fat networks)** | **BBR** / **CUBIC** | Large window handling |
| **Legacy compatibility** | **CUBIC** | Linux default, widely deployed |

### Switching Algorithms

```bash
# View available
sysctl net.ipv4.tcp_available_congestion_control
# cubic bbr reno ...

# View current
sysctl net.ipv4.tcp_congestion_control
# cubic

# Change (requires root)
sysctl -w net.ipv4.tcp_congestion_control=bbr

# Per-connection (application)
setsockopt(fd, IPPROTO_TCP, TCP_CONGESTION, "bbr", 3);
```

### BBR Tuning

```bash
# BBRv2/v3 enable ECN
sysctl -w net.ipv4.tcp_ecn=1  # 1=enable, 2=aggressive

# Pacing (BBR requires fq qdisc)
tc qdisc add dev eth0 root fq pace

# Verify pacing
ss -ti | grep bbr
# Shows: pacing_rate, delivery_rate
```

### Datacenter: DCTCP (RFC 8257)

```bash
# Requires ECN-capable switches (shallow threshold ~20-30 packets)
sysctl -w net.ipv4.tcp_congestion_control=dctcp
sysctl -w net.ipv4.tcp_ecn=1

# DCTCP alpha (smoothing factor) - not directly tunable in Linux
# cwnd = cwnd × (1 - α/2) where α = ECT fraction
```

---

## 🏗️ Environment-Specific Tuning Profiles

### Datacenter Profile (Low RTT, High BW, ECN)

```bash
# /etc/sysctl.d/99-datacenter-tcp.conf

# Buffer sizes for 25Gbps @ 0.1ms RTT (BDP ~312KB)
net.ipv4.tcp_rmem = 4096 262144 4194304
net.ipv4.tcp_wmem = 4096 262144 4194304
net.ipv4.tcp_mem = 65536 131072 262144

# Congestion control
net.ipv4.tcp_congestion_control = dctcp
net.ipv4.tcp_ecn = 1

# Fast recovery
net.ipv4.tcp_frto = 2          # F-RTO for spurious RTO
net.ipv4.tcp_thin_linear_timeouts = 1  # Thin streams

# Reduce TIME_WAIT pressure
net.ipv4.tcp_tw_reuse = 1
net.ipv4.tcp_fin_timeout = 15  # Default 60s

# Disable slow start after idle (RFC 5681)
net.ipv4.tcp_slow_start_after_idle = 0

# Metrics
net.ipv4.tcp_no_metrics_save = 0  # Save metrics for reuse
```

### WAN / Cloud Profile (High RTT, Bufferbloat Risk)

```bash
# /etc/sysctl.d/99-wan-tcp.conf

# Larger buffers for 10Gbps @ 50ms (BDP ~62MB)
net.ipv4.tcp_rmem = 4096 1048576 134217728
net.ipv4.tcp_wmem = 4096 1048576 134217728
net.ipv4.tcp_mem = 1048576 2097152 4194304

# BBR for bufferbloat resilience
net.ipv4.tcp_congestion_control = bbr
net.ipv4.tcp_ecn = 1

# Window scaling
net.ipv4.tcp_window_scaling = 1
net.ipv4.tcp_adv_win_scale = 1

# Keepalive for NAT traversal
net.ipv4.tcp_keepalive_time = 300
net.ipv4.tcp_keepalive_intvl = 30
net.ipv4.tcp_keepalive_probes = 5

# F-RTO and tail loss probe
net.ipv4.tcp_frto = 2
net.ipv4.tcp_early_retrans = 3

# MTU probing
net.ipv4.tcp_mtu_probing = 1
```

### High-Loss Wireless Profile

```bash
# /etc/sysctl.d/99-wireless-tcp.conf

net.ipv4.tcp_congestion_control = bbr  # or westwood if available
net.ipv4.tcp_ecn = 1

# More aggressive loss recovery
net.ipv4.tcp_retrans_collapse = 0
net.ipv4.tcp_retries2 = 15  # Default 15, increase for very lossy

# SACK essential
net.ipv4.tcp_sack = 1
net.ipv4.tcp_fack = 1

# Disable timestamps if overhead matters (rare)
# net.ipv4.tcp_timestamps = 0
```

---

## 📊 Performance Measurement

### iperf3 Testing

```bash
# Server
iperf3 -s -p 5201

# Client - basic
iperf3 -c server -t 30 -P 4

# Client - with specific congestion control
iperf3 -c server -C bbr -t 60 -P 8

# Client - reverse (server sends)
iperf3 -c server -R -t 30

# Client - UDP for loss testing
iperf3 -c server -u -b 10G -t 30
```

### ss (Socket Statistics) — Real-time cwnd

```bash
# All TCP connections with cwnd, rtt, rwnd
ss -ti

# Filter for specific port
ss -ti '( dport = :443 or sport = :443 )'

# Continuous monitoring
watch -n 0.5 'ss -ti | grep -E "cwnd|rtt|rto|bbr"'

# Key fields:
# cwnd: congestion window (segments)
# rtt: smoothed RTT (us)
# rto: retransmission timeout (us)
# rwnd: receiver window
# pacing_rate: BBR pacing (bps)
# delivery_rate: BBR delivery rate (bps)
```

### Wireshark Analysis

```bash
# Capture
tcpdump -i eth0 -w capture.pcap -s 0 port 5201

# Wireshark filters:
tcp.analysis.bytes_in_flight         # Flight size
tcp.analysis.cwnd                    # Congestion window (calculated)
tcp.analysis.ssthresh                # Slow start threshold
tcp.analysis.retransmission          # Retransmissions
tcp.analysis.fast_retransmission     # Fast retransmit
tcp.analysis.spurious_retransmission # Spurious RTO
tcp.completeness                     # Missing segments
```

### Plotting cwnd Over Time

```python
# Python script to plot cwnd from ss output
import subprocess, time, matplotlib.pyplot as plt

cwnd_data = []
times = []

for i in range(200):
    out = subprocess.check_output(['ss', '-ti', 'state', 'established']).decode()
    for line in out.split('\n'):
        if 'cwnd:' in line:
            cwnd = int(line.split('cwnd:')[1].split()[0])
            cwnd_data.append(cwnd)
            times.append(i * 0.1)
    time.sleep(0.1)

plt.plot(times, cwnd_data)
plt.xlabel('Time (s)')
plt.ylabel('cwnd (segments)')
plt.title('TCP Congestion Window')
plt.show()
```

---

## ⚡ Advanced Optimizations

### TCP Fast Open (TFO) — RFC 7413

```bash
# Enable TFO (client=1, server=2, both=3)
sysctl -w net.ipv4.tcp_fastopen=3

# Requires kernel 3.7+, application support
# Client: send data in SYN
# Server: accept data in SYN, reply in SYN-ACK
```

### TLP (Tail Loss Probe) & RACK

```bash
# Linux 4.5+ enables by default
# TLP: Probe after RTO/2 instead of full RTO
# RACK: Reordering-aware loss detection

sysctl net.ipv4.tcp_early_retrans=3  # 3 = TLP + RACK (default)
```

### MTU Probing

```bash
# Discover path MTU, avoid fragmentation
sysctl -w net.ipv4.tcp_mtu_probing=1

# Base MSS
sysctl net.ipv4.tcp_base_mss  # Default 512 (IPv6) / 536 (IPv4)
```

### Busy Polling (Low Latency)

```bash
# For ultra-low latency (busy-wait instead of interrupt)
# Application: setsockopt(fd, SOL_SOCKET, SO_BUSY_POLL, &value, ...)
# Global:
sysctl -w net.core.busy_read=50
sysctl -w net.core.busy_poll=50
```

---

## 🧪 Hands-On: Optimization Lab

```bash
# 1. Baseline measurement
iperf3 -c server -t 30 -C cubic

# 2. Enable BBR
sysctl -w net.ipv4.tcp_congestion_control=bbr
tc qdisc add dev eth0 root fq
iperf3 -c server -t 30 -C bbr

# 3. Increase buffers for high BDP
sysctl -w net.ipv4.tcp_rmem='4096 1048576 67108864'
sysctl -w net.ipv4.tcp_wmem='4096 1048576 67108864'
iperf3 -c server -t 30

# 4. Test with TFO
sysctl -w net.ipv4.tcp_fastopen=3
# Use iperf3 with -Z (TFO) if supported

# 5. Analyze with Wireshark
# Look for: cwnd growth, retransmissions, RTT stability, throughput

# 6. Compare algorithms
for algo in cubic bbr reno; do
  sysctl -w net.ipv4.tcp_congestion_control=$algo
  iperf3 -c server -t 20 -J > ${algo}.json
done
# Parse JSON for throughput comparison
```

---

## 📝 Summary

- **BDP = Bandwidth × RTT** — size buffers to ≥ BDP (2× for margin)
- **Window Scaling (RFC 1323)** — essential for BDP > 64KB; shift_count up to 14
- **Autotuning** — Linux default; grows buffers dynamically up to `tcp_rmem/wmem` max
- **Congestion Control**: BBR for WAN/bufferbloat, DCTCP for datacenter, CUBIC for general
- **BBR** requires `fq` qdisc for pacing; enable ECN for best results
- **Tuning Profiles**: Datacenter (small buffers, DCTCP, low TIME_WAIT), WAN (large buffers, BBR, keepalive)
- **Measure**: `ss -ti` for real-time cwnd/RTT; `iperf3` for throughput; Wireshark for deep analysis

---

## 🔍 Check Your Understanding

<details>
<summary>Click to reveal questions</summary>

1. What is the BDP for a 100 Gbps link with 10 ms RTT? What window scale is needed?
2. Why does Linux double the value set via SO_RCVBUF/SO_SNDBUF?
3. Why does BBR require the `fq` qdisc?
4. What is the difference between `tcp_tw_reuse` and `SO_REUSEADDR`?
5. When would you disable `tcp_slow_start_after_idle`?
6. How does DCTCP's reaction to ECN differ from CUBIC's reaction to loss?

</details>

---

## 📚 Further Reading

- [RFC 1323](https://tools.ietf.org/html/rfc1323) — Window Scale, Timestamps, PAWS
- [RFC 7413](https://tools.ietf.org/html/rfc7413) — TCP Fast Open
- [RFC 8982](https://tools.ietf.org/html/rfc8982) — BBR v1
- [RFC 9145](https://tools.ietf.org/html/rfc9145) — BBR v2
- [RFC 8257](https://tools.ietf.org/html/rfc8257) — DCTCP
- Linux kernel: `Documentation/networking/ip-sysctl.txt`
- Cardwell et al., "BBR: Congestion-Based Congestion Control" (2016)
- Alizadeh et al., "DCTCP: Efficient Packet Transport for Datacenter" (SIGCOMM 2010)

---

> **Previous**: [08: TCP Timers](08-tcp-timers/README.md) | **Next**: [10: TCP Security](10-tcp-security/README.md)

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Application Layer (Module 08)](../08-application-layer/README.md) | Http | HTTP/2, HTTP/3 |
| [Performance (Module 12)](../12-network-performance/README.md) | Benchmarking | Performance tuning |


<div align="center">
**[⬆ Back to Top](#topic-09-tcp-optimization-buffer-tuning-window-scaling-bbr-performance)** | **[📖 Module Index](../README.md)** | **[← Previous](../08-tcp-timers/README.md)** | **[Next →](../10-tcp-security/README.md)**
</div>
