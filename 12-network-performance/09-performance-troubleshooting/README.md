[Home](../../README.md)
> [Module 12: Network Performance & Congestion](../README.md)
> Performance Troubleshooting

[← Previous Topic](../08-network-benchmarking-tools/README.md)
[Module Index](../README.md)
[Next Topic →](../10-capacity-planning/README.md)

---

## Module Index
- [← Previous: 08. Network Benchmarking Tools →](./08-network-benchmarking-tools/README.md) | [Next: 10. Capacity Planning →](./10-capacity-planning/README.md)

---

## Performance Troubleshooting

Systematic diagnosis of network performance problems using structured methodologies, tooling, and evidence-based analysis.

### Troubleshooting Methodology

```mermaid
graph TD
    A[Problem Report] --> B[Define Symptom]
    B --> C[Gather Evidence]
    C --> D[Form Hypothesis]
    D --> E[Test Hypothesis]
    E --> F{Root Cause?}
    F -->|No| D
    F -->|Yes| G[Implement Fix]
    G --> H[Verify Fix]
    H --> I[Document & Prevent]
```

**Key Principles:**
- **Reproduce first**: Never fix what you can't reproduce
- **Change one thing**: Isolate variables
- **Measure, don't guess**: Data > intuition
- **Bottom-up + Top-down**: Layered approach
- **Time correlation**: Align events across systems

### Symptom Classification

| Symptom | Likely Layer | First Tools |
|---------|--------------|-------------|
| **High latency** | L1-L4 | ping, traceroute, mtr, twamp |
| **Low throughput** | L2-L4 | iperf3, ethtool, ss, nstat |
| **Packet loss** | L1-L3 | ping -f, mtr, dropwatch, tc -s |
| **Jitter/Variable latency** | L2-L4 | ping -i 0.1, smokeping, twamp |
| **Connection stalls** | L4-L7 | ss -ti, tcpdump, Wireshark |
| **Retransmissions** | L4 | netstat -s, ss -ti, tcpretrans |
| **Out-of-order** | L3 | tcpdump -n, Wireshark OOO analysis |

### Layer-by-Layer Diagnosis

#### Layer 1: Physical
```bash
# Interface errors
ethtool -S eth0 | grep -i error
ethtool -S eth0 | grep -i crc

# Optical diagnostics (SFP/QSFP)
ethtool -m eth0  # EEPROM
ethtool --module-info eth0

# Cable test (if supported)
ethtool --cable-test eth0

# Physical counters
watch -n 1 'ethtool -S eth0 | grep -E "(crc|error|drop|collision)"'
```

**Common Issues:**
- Dirty/damaged fiber → CRC errors
- Bad DAC/cable → Link flaps, errors
- Speed/duplex mismatch → Collisions, errors
- FEC mode mismatch → Uncorrectable errors

#### Layer 2: Data Link
```bash
# Bridge/Switch MAC table
bridge fdb show dev eth0

# VLAN issues
bridge vlan show

# LACP status
cat /proc/net/bonding/bond0

# LLDP/CDP neighbors
lldpctl
# or: tcpdump -nn -v -i eth0 -s 1500 -c 1 'ether[20:2] == 0x88cc'
```

**Common Issues:**
- MAC flapping → Loops, misconfig
- VLAN mismatch → Silent drops
- LACP mismatch → Link down
- MTU mismatch → Silent drops (large packets)

#### Layer 3: Network
```bash
# Routing table
ip route show table all
ip route get 8.8.8.8

# Path MTU
tracepath -n 8.8.8.8
ping -M do -s 1472 8.8.8.8  # IPv4
ping -M do -s 1452 8.8.8.8  # IPv6

# ICMP redirects
sysctl net.ipv4.conf.all.send_redirects

# BGP/OSPF state
vtysh -c "show ip bgp summary"
vtysh -c "show ip ospf neighbor"
```

**Common Issues:**
- Asymmetric routing → Firewalls drop return
- MTU blackhole → Large packets fail
- Route flapping → BFD needed
- ECMP hash collision → Flow polarization

#### Layer 4: Transport (TCP/UDP)
```bash
# Connection state
ss -ti state established '( dport = :443 or sport = :443 )'

# TCP stats
nstat -s Tcp
netstat -s | grep -i tcp

# Retransmissions
watch -n 1 'nstat -s TcpRetransSegs'

# Congestion control
ss -ti | grep -o 'cubic\|bbr\|reno'

# Buffer sizes
sysctl net.ipv4.tcp_rmem net.ipv4.tcp_wmem
```

**TCP Analysis with ss -ti:**
```
cubic wscale:7,7 rto:204 rtt:1.234/0.123 ato:40 cwnd:10 ssthresh:15 send 5.2Mbps rcv_rtt:1.2 rcv_space:28960
```
| Field | Meaning | Healthy |
|-------|---------|---------|
| **rtt** | Smoothed RTT / variation | Stable, low var |
| **cwnd** | Congestion window | Growing, not stuck |
| **ssthresh** | Slow start threshold | > cwnd after loss |
| **rto** | Retrans timeout | ~3×RTT |
| **retrans** | Retransmissions | Low, not climbing |

#### Layer 7: Application
```bash
# HTTP timing
curl -w "@curl-format.txt" -o /dev/null -s https://example.com

# DNS
dig +time=2 +tries=1 example.com
drill -T example.com

# TLS
openssl s_time -connect example.com:443 -new

# Application logs
journalctl -u nginx -f
grep -i "timeout\|slow\|latency" /var/log/app.log
```

### Essential Diagnostic Tools

| Tool | Purpose | Best For |
|------|---------|----------|
| **mtr** | Path + per-hop stats | Continuous path monitoring |
| **tcpdump/Wireshark** | Packet capture | Deep protocol analysis |
| **ss** | Socket statistics | TCP state, congestion, buffers |
| **nstat/netstat** | Protocol counters | Retrans, errors, resets |
| **dropwatch** | Kernel drop points | Where packets die |
| **perf/bpftrace** | Kernel tracing | Function latency, lock contention |
| **tc -s qdisc** | Queue stats | Bufferbloat, AQM behavior |
| **ethtool -S** | NIC counters | Physical errors, queues |
| **bcc/bpftrace** | eBPF tools | Custom kernel analysis |

### eBPF for Performance Analysis

```bash
# TCP retransmissions (bpftrace)
bpftrace -e 'kprobe:tcp_retransmit_skb { @[comm] = count(); }'

# TCP congestion events
bpftrace -e 'tracepoint:tcp:tcp_cong_state_set { printf("%s %s->%s\n", comm, args->old_state, args->new_state); }'

# Socket latency
bpftrace -e 'kprobe:tcp_sendmsg { @start[tid] = nsecs; } kretprobe:tcp_sendmsg { @lat[comm] = hist(nsecs - @start[tid]); delete(@start[tid]); }'

# Queue discipline drops
bpftrace -e 'kprobe:qdisc_drop { @[comm] = count(); }'
```

### Common Performance Patterns

#### Pattern: High Latency, Low Loss
```mermaid
graph TD
    A[Symptom: High RTT, <1% loss] --> B{Queue Depth?}
    B -->|High| C[Bufferbloat]
    B -->|Low| D[Propagation/Processing]
    C --> E[Enable AQM: FQ-CoDel/CAKE]
    C --> F[Reduce Buffer Size]
    D --> G[Check CPU, Interrupts]
    D --> H[Check Distance/Path]
```

#### Pattern: Low Throughput, High Retrans
```mermaid
graph TD
    A[Symptom: Low TP, High Retrans] --> B{Loss Pattern?}
    B -->|Random| C[Wireless/Physical Errors]
    B -->|Burst| D[Congestion]
    B -->|Tail| E[Buffer Exhaustion]
    C --> F[Check CRC, Signal]
    D --> G[Enable ECN, AQM]
    D --> H[Check Competing Flows]
    E --> I[Increase Buffer or AQM]
```

#### Pattern: Connection Stalls
```mermaid
graph TD
    A[Symptom: Stalls, Zero Window] --> B{Receiver Buffer?}
    B -->|Full| C[App Not Reading]
    B -->|Empty| D[Sender Blocked]
    C --> E[App Performance]
    C --> F[Flow Control]
    D --> G[Congestion Window]
    D --> H[Pacing/Token Bucket]
```

### Troubleshooting Checklists

#### Pre-Flight (Before Escalation)
- [ ] Reproduce consistently
- [ ] Capture baseline (known good)
- [ ] Document topology (draw it)
- [ ] Identify all hops (traceroute)
- [ ] Check all interface counters
- [ ] Verify MTU end-to-end
- [ ] Check for asymmetric routing
- [ ] Review recent changes

#### During Investigation
- [ ] Correlate timestamps (NTP sync!)
- [ ] Capture at multiple points
- [ ] Use correlation IDs (trace IDs)
- [ ] Check control plane (BGP, OSPF)
- [ ] Check neighbor tables (ARP, NDP)
- [ ] Verify QoS/DSCP preservation
- [ ] Test with/without encryption

#### Post-Fix
- [ ] Verify fix under load
- [ ] Run regression tests
- [ ] Update runbooks
- [ ] Add monitoring/alerting
- [ ] Share learnings

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Routing (Module 06)](../06-routing/README.md) | Te | RSVP-TE/SR-TE |
| [Advanced Networking (Module 16)](../16-advanced-networking/README.md) | Sr Te | SR-TE |
| [Cloud Networking (Module 14)](../14-virtualization-and-cloud-networking/README.md) | Dci | DCI performance |
| [Management (Module 13)](../13-network-management-and-troubleshooting/README.md) | Troubleshooting | Methodologies |
| [Transport Layer (Module 07)](../07-transport-layer/README.md) | Timers | TCP timer analysis |


<div align="center">
**[⬆ Back to Top](#performance-troubleshooting)** | **[📖 Module Index](../README.md)** | **[← Previous](../08-network-benchmarking-tools/README.md)** | **[Next →](../10-capacity-planning/README.md)**
</div>
