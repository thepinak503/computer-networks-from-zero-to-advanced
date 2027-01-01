[Home](../../README.md)
> [Module 12: Network Performance & Congestion](../README.md)
> Network Benchmarking Tools

[← Previous Topic](../07-traffic-engineering-performance/README.md)
[Module Index](../README.md)
[Next Topic →](../09-performance-troubleshooting/README.md)

---

## Module Index
- [← Previous: 07. Traffic Engineering & Performance →](./07-traffic-engineering-performance/README.md) | [Next: 09. Performance Troubleshooting →](./09-performance-troubleshooting/README.md)

---

## Network Benchmarking Tools

Standardized benchmarking validates performance, compares implementations, regressions tests changes, and provides evidence for capacity planning. This topic covers tools, methodologies, and automation.

### Benchmarking Categories

| Category | Purpose | Typical Tools |
|----------|---------|---------------|
| **Throughput** | Max sustainable rate | iperf3, nuttcp, netperf |
| **Latency/Jitter** | Delay distribution | ping, hping3, twamp, owamp |
| **Packet Loss** | Loss under load | iperf3 -u, pktgen, MoonGen |
| **Concurrency** | Connection scaling | wrk, hey, vegeta, locust |
| **Protocol Compliance** | RFC conformance | testpmd, pktgen, IXIA |
| **Stress/Soak** | Long-term stability | custom, CI pipelines |

### Throughput Tools

#### iperf3 (Standard)
```bash
# Server
iperf3 -s -p 5201

# Client - TCP
iperf3 -c server -t 60 -P 4 -i 1 -J > results.json

# Client - UDP (with target bandwidth)
iperf3 -c server -u -b 1G -t 30

# Bidirectional
iperf3 -c server --bidir

# Reverse (server sends)
iperf3 -c server -R
```

**Key Options:**
- `-P`: Parallel streams (bypass single-flow limits)
- `-w`: Window size (critical for high BDP)
- `-Z`: Zero-copy (Linux `MSG_ZEROCOPY`)
- `--get-server-output`: Server-side stats
- `-J`: JSON output for automation

#### nuttcp / netperf
| Tool | Strength | Weakness |
|------|----------|----------|
| **nuttcp** | Rate control, histogram, TOS | Less maintained |
| **netperf** | Request/response, many tests | Older, single-threaded |

#### High-Performance: DPDK pktgen / MoonGen / TRex
```bash
# MoonGen (Lua scriptable)
MoonGen examples/load-latency.lua 0 1 -r 1000

# TRex (Cisco) - Stateful traffic
./t-rex-64 -f cap2/http_simple.yaml -c 4 -m 1000 -d 100
```

### Latency & Jitter Tools

| Tool | Type | Features |
|------|------|----------|
| **ping** | ICMP | Basic, ubiquitous |
| **hping3** | TCP/UDP/ICMP | Scriptable, TOS, fragmentation |
| **twamp** (RFC 5357) | Two-way active | Auth, unauth modes, reflector |
| **owamp** (RFC 4656) | One-way active | Requires clock sync (PTP/GPS) |
| **smokeping** | Continuous | RRDtool graphs, alerting |
| **flent** | Bufferbloat test | RRUL, RTT under load |

#### TWAMP Example
```bash
# Server (reflector)
twampd -p 862

# Client (controller + session-sender)
twampc -s server -c 1000 -i 0.01 -p 862
```

### Packet Generators (Line Rate)

| Tool | Platform | Max Rate | Programming |
|------|----------|----------|-------------|
| **pktgen-DPDK** | Linux/DPDK | 100Gbps+ | Lua/CLI |
| **MoonGen** | Linux/DPDK | 100Gbps+ | Lua |
| **TRex** | Linux/DPDK | 100Gbps+ | Python/YAML |
| **Ostinato** | Cross-platform | ~10Gbps | GUI/Python |
| **Scapy** | Python | ~1Gbps | Python (flexible) |

#### MoonGen Latency Test
```lua
-- load-latency.lua
local dpdk = require "dpdk"
local memory = require "memory"
local device = require "device"
local stats = require "stats"
local log = require "log"

function master(txPort, rxPort, rate)
    local txDev = device.config{port=txPort, txQueues=1}
    local rxDev = device.config{port=rxPort, rxQueues=1}
    device.waitForLinks()
    
    local queue = txDev:getTxQueue(0)
    local mem = memory.createMemPool(4096)
    local bufs = mem:bufArray(64)
    
    local counter = stats:newDevTxCounter(txDev, "plain")
    local rateLimiter = timer:new(rate)
    
    while dpdk.running() do
        bufs:alloc(60)
        for i, buf in ipairs(bufs) do
            buf:getUdpPacket():fill{
                ethSrc=txDev, ethDst="00:11:22:33:44:55",
                ip4Src="10.0.0.1", ip4Dst="10.0.0.2",
                udpSrc=1234, udpDst=5678
            }
            buf:setTimestamp()
        end
        queue:send(bufs)
        rateLimiter:wait()
        counter:update()
    end
end
```

### Application-Layer Benchmarking

| Tool | Protocol | Use Case |
|------|----------|----------|
| **wrk** | HTTP/1.1 | High-concurrency load |
| **hey** | HTTP/1.1, HTTP/2 | Simple, Go-based |
| **vegeta** | HTTP | Constant rate, plotting |
| **locust** | HTTP/WebSocket | Python, distributed |
| **k6** | HTTP/gRPC/WS | JS scripting, CI/CD |
| **ghz** | gRPC | Unary/streaming |
| **redis-benchmark** | Redis | In-memory store |
| **memtier_benchmark** | Memcached/Redis | NoSQL |

### Benchmarking Methodology

```mermaid
graph TD
    A[Define Objective] --> B[Select Metrics]
    B --> C[Design Test Matrix]
    C --> D[Prepare Environment]
    D --> E[Warm-up Runs]
    E --> F[Measurement Runs]
    F --> G[Statistical Analysis]
    G --> H[Report & Archive]
```

**Test Matrix Dimensions:**
| Dimension | Values |
|-----------|--------|
| **Packet Size** | 64, 128, 256, 512, 1024, 1518, 9000 (jumbo) |
| **Parallel Streams** | 1, 4, 8, 16, 32, 64 |
| **Direction** | Unidirectional, Bidirectional, Reverse |
| **Protocol** | TCP, UDP, QUIC, HTTP/2, gRPC |
| **QoS/DSCP** | BE, AF, EF, CS |
| **Encryption** | None, TLS, IPsec, WireGuard |
| **Duration** | 10s, 30s, 60s, 300s (soak) |

### Statistical Rigor

```mermaid
graph LR
    A[Raw Samples] --> B[Warmup Discard]
    B --> C[Outlier Detection]
    C --> D[Percentiles]
    D --> E[p50, p90, p95, p99, p99.9]
    E --> F[Confidence Intervals]
    F --> G[Comparison Test]
    G --> H[t-test, Mann-Whitney]
```

**Requirements:**
- Minimum 30 runs (CLT), preferably 100+
- Discard first 10% (warmup)
- Report median + percentiles, not mean
- Use non-parametric tests (data rarely normal)
- Effect size > statistical significance

### Automation & CI/CD

```yaml
# .github/workflows/network-benchmark.yml
name: Network Benchmark
on:
  schedule:
    - cron: '0 2 * * *'  # Daily 2AM
  workflow_dispatch:

jobs:
  benchmark:
    runs-on: [self-hosted, nic-100g]
    steps:
      - uses: actions/checkout@v4
      - name: Run iperf3 mesh
        run: |
          python bench/mesh_iperf.py --config bench/topology.yml \
            --duration 60 --streams 8 --output results/
      - name: Analyze & Compare
        run: |
          python bench/compare.py --baseline main --current HEAD \
            --threshold 0.05 --metrics throughput,p99_latency
      - name: Publish Results
        uses: actions/upload-artifact@v4
        with:
          name: benchmark-${{ github.sha }}
          path: results/
```

### Result Visualization

```python
# bench/plot_results.py
import pandas as pd
import plotly.express as px

df = pd.read_json('results/iperf3.json')
fig = px.box(df, x='packet_size', y='throughput_gbps', 
             color='parallel_streams', 
             title='Throughput vs Packet Size & Streams')
fig.write_html('results/throughput_box.html')

# Percentile latency
fig2 = px.line(df, x='time', y=['p50', 'p90', 'p95', 'p99'],
               title='Latency Percentiles Over Time')
fig2.write_html('results/latency_trends.html')
```

### Common Pitfalls

| Pitfall | Impact | Fix |
|---------|--------|-----|
| **CPU bottleneck** | Sender/receiver limits | Use multiple cores, check `top` |
| **NIC offload** | TSO/LRO hides packets | Disable: `ethtool -K eth0 tso off lro off` |
| **Single flow** | Hash to one queue | Use `-P` parallel streams |
| **Window too small** | BDP limit | Set `-w 2M` or `sysctl net.ipv4.tcp_rmem` |
| **Thermal throttle** | Sustained load drops | Monitor temps, allow cooldown |
| **Background traffic** | Noise | Isolate test VLAN, `tc qdisc` shape |
| **Clock sync** | OWAMP invalid | PTP/NTP stratum 1 |

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Network Devices (Module 11)](../11-network-devices-and-infrastructure/README.md) | Nic | NIC benchmarking |
| [Transport Layer (Module 07)](../07-transport-layer/README.md) | Tcp | TCP benchmarking |
| [Management (Module 13)](../13-network-management-and-troubleshooting/README.md) | Packet Analysis | Wireshark analysis |


<div align="center">
**[⬆ Back to Top](#network-benchmarking-tools)** | **[📖 Module Index](../README.md)** | **[← Previous](../07-traffic-engineering-performance/README.md)** | **[Next →](../09-performance-troubleshooting/README.md)**
</div>
