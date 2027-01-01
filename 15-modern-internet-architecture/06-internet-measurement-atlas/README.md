[Home](../../README.md)
> [Module 15: Modern Internet Architecture](../README.md)
> 06. Internet Measurement & Atlas

[← Previous Topic](../05-internet-routing-security/README.md)
[Module Index](../README.md)
[Next Topic →](../07-internet-governance/README.md)

---

# 06. Internet Measurement & Atlas

[Home](../../README.md) > [Module 15](../README.md) > Internet Measurement & Atlas

---

## Overview

Internet measurement provides the empirical foundation for understanding network behavior, performance, and evolution. From global topology mapping to per-flow latency analysis, measurement infrastructure enables evidence-based engineering, policy decisions, and troubleshooting at Internet scale.

---

## Measurement Infrastructure Landscape

### Global Measurement Platforms

```mermaid
graph TB
    subgraph "Active Measurement Platforms"
        ATLAS[RIPE Atlas<br/>12,000+ probes<br/>Global]
        PERFSONAR[perfSONAR<br/>Research/Education<br/>High-capacity]
        M-LAB[M-LAB<br/>Consumer broadband<br/>NDT, Paris Traceroute]
        CAIDA[CAIDA Ark<br/>Topology/AS mapping<br/>Global vantage]
    end

    subgraph "Passive Measurement"
        RIS[RIPE RIS<br/>BGP Data<br/>20+ collectors]
        ROUTEVIEWS[RouteViews<br/>BGP Data<br/>20+ collectors]
        IXP[IXP Flow Data<br/>sFlow/IPFIX<br/>Selective]
        PCAP[Packet Capture<br/>MAWI, CAIDA<br/>Anonymized]
    end

    subgraph "Synthetic/Commercial"
        CATCHPOINT[Catchpoint<br/>Global nodes<br/>Enterprise]
        THOUSAND[ThousandEyes<br/>Cisco<br/>Enterprise/Cloud]
        PINGDOM[Pingdom<br/>SolarWinds<br/>Web monitoring]
        CEDexis[Cedexis/Citrix<br/>RUM + Synthetic<br/>CDN/Cloud]
    end
```

### Platform Comparison

| Platform | Type | Vantage Points | Key Measurements | Access |
|----------|------|----------------|------------------|--------|
| **RIPE Atlas** | Active | 12,000+ probes (hosted) | Ping, DNS, TLS, HTTP, Traceroute, NTP | Free (credits), API |
| **perfSONAR** | Active | 2,000+ (deployable) | BW (iperf3), OWAMP, TWAMP, pscheduler | Self-hosted, open |
| **M-LAB** | Active | ~200 (ISP/IXP hosted) | NDT, Paris Traceroute, DASH | Open data, BigQuery |
| **CAIDA Ark** | Active | ~150 (global) | Topology (scamper), AS mapping | Research access |
| **RIPE RIS** | Passive | 20+ collectors | BGP updates, RIBs, ROV data | Free, RISwhois, API |
| **RouteViews** | Passive | 20+ collectors | BGP updates, RIBs, history | Free, public |
| **Catchpoint** | Synthetic | 1,000+ (global) | Web, API, DNS, Streaming, RUM | Commercial |
| **ThousandEyes** | Synthetic | 500+ (global) | Path viz, BGP, DNS, Web, Cloud | Commercial |

---

## Core Measurement Types

### 1. Reachability & Latency

```mermaid
graph LR
    PING[ICMP Echo<br/>Ping] --> RTT[RTT Measurement]
    TCP[TCP SYN<br/>Port 80/443] --> RTT
    UDP[UDP Echo<br/>Port 7] --> RTT
    DNS_QUERY[DNS Query<br/>A/AAAA] --> DNS_RTT[DNS Resolution Time]
    HTTP_GET[HTTP GET<br/>HEAD] --> TTFB[Time to First Byte]
    TLS_HS[TLS Handshake<br/>ClientHello] --> TLS_RTT[Handshake Latency]
```

| Tool | Protocol | Use Case |
|------|----------|----------|
| **ping / fping** | ICMP | Basic reachability, RTT |
| **hping3 / nping** | TCP/UDP/ICMP | Firewall traversal, specific ports |
| **RIPE Atlas ping** | ICMP | Global distributed latency |
| **smokeping** | ICMP/TCP | Latency variance, loss over time |

### 2. Path Discovery

```mermaid
graph TB
    TRACE[Traceroute] --> PARIS[Paris Traceroute<br/>Flow-ID consistency]
    TRACE --> DUBLIN[Dublin Traceroute<br/>NAT detection]
    TRACE --> SCAMPER[scamper<br/>High-speed, IPv6, DoH]
    PARIS --> TOPO[Topology Mapping]
    DUBLIN --> NAT[NAT Inference]
    SCAMPER --> ALIAS[Alias Resolution<br/>Mercator, MIDAR]
```

| Technique | Innovation |
|-----------|------------|
| **Classic Traceroute** | UDP/TCP/ICMP, incrementing TTL |
| **Paris Traceroute** | Fixed flow ID (src/dst port) for ECMP consistency |
| **Dublin Traceroute** | NAT-aware, detects middleboxes |
| **scamper** | Parallel, high-rate, IPv6, DoH/DoT support |

### 3. Bandwidth & Throughput

| Tool | Method | Metric |
|------|--------|--------|
| **iperf3** | TCP/UDP streams | Bulk throughput, loss, jitter |
| **NDT (Network Diagnostic Test)** | TCP BBR/CUBIC | Bottleneck BW, RTT, bufferbloat |
| **Speedtest CLI** | Multi-stream TCP | Consumer-facing throughput |
| **iperf3 --bidir** | Simultaneous | Asymmetric path capacity |

### 4. DNS Measurement

```mermaid
graph TB
    DNS_AUTH[Authoritative<br/>Latency, Correctness] --> RIPE_ATLAS_DNS[RIPE Atlas<br/>DNS Measurements]
    DNS_REC[Recursive<br/>Resolver Perf] --> RIPE_ATLAS_DNS
    DNS_VAL[DNSSEC<br/>Validation] --> DNSVIZ[DNSViz<br/>Validation Chain]
    DNS_HIJACK[Hijacking<br/>Detection] --> RIPE_ATLAS_DNS
    DNS_CENSOR[Censorship<br/>Detection] --> OONI[OONI Probe<br/>Global Censorship]
```

### 5. BGP Measurement

| Data Source | Data Type | Use Case |
|-------------|-----------|----------|
| **RIPE RIS / RouteViews** | BGP Updates, RIB dumps | Path changes, hijacks, leaks |
| **BGPStream (CAIDA)** | Real-time + historical | Event detection, analysis |
| **RIPEstat / BGPlay** | Visualization | Path exploration, history |
| **Isolario / BGPKIT** | Processed datasets | Research, ML training |

---

## RIPE Atlas Deep Dive

### Probe Types

| Probe | Hardware | Connectivity | Measurements |
|-------|----------|--------------|--------------|
| **v1/v2/v3** | Raspberry Pi-based | Ethernet | All built-in |
| **v4 (Anchor)** | Enterprise-grade | Ethernet + WiFi | High-reliability |
| **Software Probe** | Docker/VM | Any | Limited (no HW timestamp) |
| **Mobile App** | Android/iOS | Cellular/WiFi | Ping, DNS, HTTP |

### Measurement Types (Built-in)

| Type | Parameters | Credits |
|------|------------|---------|
| **Ping** | Target, count, interval, size | 1 per probe |
| **Traceroute** | Target, protocol (UDP/TCP/ICMP), Paris | 1 per probe |
| **DNS** | Query type, resolver, flags (DO, CD) | 1 per probe |
| **HTTP/HTTPS** | URL, method, headers, verify cert | 1 per probe |
| **NTP** | Server, version | 1 per probe |
| **SSL/TLS** | Target, port, SNI | 1 per probe |
| **WiFi** | SSID, BSSID, signal | 1 per probe |

### Atlas API Usage

```python
# Example: Measure latency to 1.1.1.1 from Germany
from ripe.atlas.cousteau import AtlasCreateRequest, Ping

ping = Ping(
    af=4,
    target="1.1.1.1",
    description="Latency to Cloudflare DNS from DE",
    probes=[
        {"type": "country", "value": "DE", "requested": 20},
        {"type": "asn", "value": "3333", "requested": 10}  # Deutsche Telekom
    ],
    is_oneoff=True
)

request = AtlasCreateRequest(
    key="YOUR_API_KEY",
    measurements=[ping]
)
```

### Credit System
- **1 credit = 1 probe × 1 measurement**
- **Earn credits**: Host a probe (~1000 credits/month)
- **Spend credits**: Run measurements
- **Anchor probes**: No credit cost for built-in measurements

---

## Measurement Methodology

### Experimental Design

```mermaid
graph TB
    QUESTION[Research Question] --> HYPOTHESIS[Hypothesis]
    HYPOTHESIS --> METRICS[Define Metrics]
    METRICS --> VANTAGE[Select Vantage Points]
    VANTAGE --> TOOLS[Choose Tools]
    TOOLS --> CONTROL[Control Variables]
    CONTROL --> RUN[Execute Measurement]
    RUN --> ANALYZE[Statistical Analysis]
    ANALYZE --> VALIDATE[Validate Results]
    VALIDATE --> PUBLISH[Document & Share]
```

### Key Principles

| Principle | Practice |
|-----------|----------|
| **Representativeness** | Diverse vantage points (ASN, geography, access type) |
| **Reproducibility** | Document methodology, share code/data |
| **Ethics** | No harm, respect ToS, anonymize PII |
| **Statistical Rigor** | Confidence intervals, significance testing |
| **Temporal Awareness** | Diurnal patterns, maintenance windows, events |

### Common Pitfalls

| Pitfall | Impact | Mitigation |
|---------|--------|------------|
| **Single vantage point** | Biased results | Use Atlas, multiple ASes |
| **Ignoring ECMP** | Incomplete paths | Paris Traceroute, multiple runs |
| **No baseline** | Can't detect anomalies | Continuous monitoring |
| **Clock sync issues** | Wrong OWAMP/TWAMP | NTP/PTP, hardware timestamping |
| **Middlebox interference** | Altered results | Multiple protocols, validation |

---

## In-Band Network Telemetry (INT/IOAM)

### Data Plane Telemetry

```mermaid
graph LR
    PKT[Packet] --> INT_HDR[INT Header<br/>Metadata Stack]
    INT_HDR --> SWITCH1[Switch 1<br/>Add: Ingress Port,<br/>Timestamp, Queue Depth]
    SWITCH1 --> SWITCH2[Switch 2<br/>Add: Egress Port,<br/>Timestamp, Utilization]
    SWITCH2 --> SWITCH3[Switch 3<br/>Add: Latency,<br/>Congestion Mark]
    SWITCH3 --> SINK[Telemetry Collector<br/>Analyze Path]
```

| Mode | Description | Overhead |
|------|-------------|----------|
| **INT-MX** | Metadata in transit, exported at sink | ~64-128 bytes/packet |
| **INT-MAS** | Metadata at source, exported by source | Lower overhead |
| **IOAM (RFC 9197)** | Standardized in-situ OAM | IPv6 Hop-by-Hop / IPv4 Option |

### Use Cases
- **Microburst detection**: Sub-RTT queue depth visibility
- **Path verification**: Confirm traffic follows intended path (SRv6)
- **Congestion analysis**: Per-hop utilization, ECN marking
- **Latency decomposition**: Per-hop latency breakdown

---

## Data Analysis Tools

### Open Source

| Tool | Purpose | Language |
|------|---------|----------|
| **scamper** | Active measurement client | C |
| **PyTricia / pyasn** | IP→ASN mapping | Python |
| **bgpkit / pybgpstream** | BGP data analysis | Python |
| **ripe.atlas.cousteau / sagan** | Atlas API + parsing | Python |
| **matplotlib / plotly / bokeh** | Visualization | Python |
| **Grafana + Prometheus** | Time-series dashboards | Go/TSDB |
| **Apache Parquet / DuckDB** | Large dataset analysis | Columnar SQL |

### Commercial
- **Kentik** — NetFlow/sFlow/INT analytics
- **Kentik Synthetic** — Active measurement + flow correlation
- **Cisco ThousandEyes** — Path visualization, alerting
- **Catchpoint** — Waterfall analysis, RUM correlation

---

## Measurement Campaign Checklist

- [ ] **Define clear research question** and success criteria
- [ ] **Select diverse vantage points** (geography, ASN, access type)
- [ ] **Choose appropriate tools** (active vs passive, protocol)
- [ ] **Establish baseline** before changes/experiments
- [ ] **Control variables**: Time, load, routing stability
- [ ] **Run sufficient repetitions** for statistical significance
- [ ] **Validate results** against ground truth (if available)
- [ ] **Document methodology** for reproducibility
- [ ] **Share data/code** (FAIR principles)
- [ ] **Ethical review**: No harm, consent, anonymization

---

## Further Reading

- **RIPE Atlas** — <https://atlas.ripe.net/> (Platform, API, docs)
- **CAIDA** — <https://caida.org/> (Topology, BGP, measurement tools)
- **M-LAB** — <https://measurementlab.net/> (Open data, BigQuery)
- **perfSONAR** — <https://perfsonar.net/> (Deployment, tools)
- **scamper** — <https://www.caida.org/projects/scamper/> (Measurement client)
- **BGPStream** — <https://bgpstream.caida.org/> (BGP data platform)
- **OONI** — <https://ooni.org/> (Censorship measurement)
- **INT/IOAM** — RFC 9197, RFC 9326, P4.org INT spec
- **Vallina-Rodriguez et al.** — "Monitoring the Internet with RIPE Atlas" (IMC 2016)
- **Luckie et al.** — "scamper: A Scalable Measurement Tool" (PAM 2019)

---

## Summary

| Category | Key Platforms | Primary Metrics |
|----------|---------------|-----------------|
| **Active (Global)** | RIPE Atlas, M-LAB, perfSONAR | Latency, loss, throughput, DNS, TLS |
| **Active (Topology)** | CAIDA Ark, scamper | AS paths, router-level topology |
| **Passive (BGP)** | RIPE RIS, RouteViews, BGPStream | Path changes, hijacks, leaks |
| **Passive (Flow)** | IXP sFlow, MAWI | Volume, applications, anomalies |
| **Synthetic (Enterprise)** | Catchpoint, ThousandEyes | SLA, user experience, CDN/Cloud |
| **In-Band (Data Plane)** | INT/IOAM, P4 | Per-hop latency, queue, utilization |

---

*Previous: [05. Internet Routing Security](../05-internet-routing-security/README.md) | Next: [07. Internet Governance](../07-internet-governance/README.md)*

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Performance (Module 12)](../12-network-performance/README.md) | Metrics | Internet metrics |
| [Management (Module 13)](../13-network-management-and-troubleshooting/README.md) | Monitoring | Observability |
| [Advanced Networking (Module 16)](../16-advanced-networking/README.md) | Int | Telemetry |


<div align="center">
**[⬆ Back to Top](#06-internet-measurement-atlas)** | **[📖 Module Index](../README.md)** | **[← Previous](../05-internet-routing-security/README.md)** | **[Next →](../07-internet-governance/README.md)**
</div>
