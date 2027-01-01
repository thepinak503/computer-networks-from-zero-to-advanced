[Home](../../README.md) > [Module 12: Network Performance & Congestion](../README.md) > **10. Capacity Planning**

---

## Module Index
- [← Previous: 09. Performance Troubleshooting →](./09-performance-troubleshooting/README.md) | [Next: Module 13: Network Monitoring →](../README.md)

---

## Capacity Planning

Capacity planning ensures network resources meet current and future demand while optimizing cost. It combines traffic analysis, growth forecasting, and risk modeling to make informed investment decisions.

### Capacity Planning Lifecycle

```mermaid
graph LR
    A[Measure Current] --> B[Analyze Trends]
    B --> C[Forecast Demand]
    C --> D[Model Scenarios]
    D --> E[Design Architecture]
    E --> F[Financial Plan]
    F --> G[Procure & Deploy]
    G --> H[Validate & Monitor]
    H --> A
```

### Current State Measurement

| Dimension | Metrics | Tools |
|-----------|---------|-------|
| **Link Utilization** | p50, p95, p99, max | NetFlow, SNMP, gNMI, streaming telemetry |
| **Device Resources** | CPU, memory, TCAM, buffers | SNMP, NETCONF, vendor APIs |
| **Traffic Profile** | Top talkers, protocols, DSCP | NetFlow/IPFIX, sFlow, packet capture |
| **Latency/Jitter** | Per-path, per-class | TWAMP, OWAMP, synthetic probes |
| **Error Rates** | CRC, drops, retransmits | Interface counters, dropwatch |

### Traffic Growth Modeling

#### Historical Analysis
```python
# Simple linear projection
import numpy as np

# Monthly peak utilization (%)
history = [45, 48, 52, 55, 58, 62, 65, 68, 71, 74, 77, 80]
months = np.arange(len(history))

# Linear fit
coeff = np.polyfit(months, history, 1)
monthly_growth = coeff[0]  # %/month

# Project 12 months
future = [coeff[0]*m + coeff[1] for m in range(12, 24)]
print(f"Growth: {monthly_growth:.1f}%/month")
print(f"12mo projection: {future[-1]:.1f}%")
```

#### Growth Models

| Model | Formula | Best For |
|-------|---------|----------|
| **Linear** | y = a + bt | Stable, predictable |
| **Exponential** | y = a × e^(bt) | Viral, cloud adoption |
| **Logistic/S-curve** | y = K / (1 + e^(-r(t-t₀))) | Market saturation |
| **Seasonal + Trend** | y = trend + seasonal + noise | Cyclical workloads |

#### Compound Growth Rate (CAGR)
```
CAGR = (End_Value / Start_Value)^(1/years) - 1
```

**Typical Industry Growth:**
- Enterprise WAN: 20-30%/year
- Data Center East-West: 40-60%/year
- Internet Transit: 25-35%/year
- Mobile Backhaul: 30-50%/year

### Demand Forecasting Inputs

```mermaid
graph TD
    A[Business Plans] --> B[New Applications]
    B --> C[User Growth]
    C --> D[Traffic per User]
    D --> E[Total Demand]
    
    F[Technology Shifts] --> G[Video Quality]
    G --> H[Cloud Migration]
    H --> I[IoT/Edge]
    I --> E
    
    J[External] --> K[Peering Changes]
    K --> L[CDN Shifts]
    L --> M[DDoS/Attacks]
    M --> E
```

**Key Inputs:**
- Business: User growth, new offices, M&A
- Application: Video resolution, SaaS adoption, backup windows
- Technology: 4K→8K, VR/AR, AI training traffic
- Network: Peering, CDN on-ramp, cloud regions

### Link Capacity Planning

#### Utilization Targets

| Link Type | Target p95 | Max p99 | Rationale |
|-----------|------------|---------|-----------|
| **Core/Backbone** | 40-50% | 70% | Multiple failures, fast reroute |
| **Metro/Aggregation** | 50-60% | 80% | Fewer alternate paths |
| **Access/Edge** | 60-70% | 85% | Cost-sensitive, oversubscribed |
| **Data Center Fabric** | 30-40% | 60% | Burst tolerance, elephant flows |
| **Internet Peering** | 50-60% | 75% | Unpredictable, asymmetric |

#### Headroom Calculation
```
Required_Capacity = Peak_Demand / Target_Utilization
Headroom = Required_Capacity - Current_Capacity
```

**Example:**
- Current peak: 80 Gbps
- Target p95: 50%
- Required: 80 / 0.5 = 160 Gbps
- Current: 100 Gbps → Need 60 Gbps (or 100G + 100G)

### Failure Domain Planning

```mermaid
graph TD
    A[Single Link Failure] --> B[ECMP/FRR: <50ms]
    C[Single Node Failure] --> D[FRR/TI-LFA: <50ms]
    E[SRLG Failure] --> F[Diverse Paths: <50ms]
    G[Site/PoP Failure] --> H[Multi-homing: Seconds]
    I[Regional Outage] --> J[Geo-redundancy: Minutes]
```

**Capacity for N+1:**
- **Links**: Size for N-1 (largest link failure)
- **Nodes**: Size for busiest node failure
- **SRLG**: Identify shared fate (conduit, fiber, geography)

### Cost Optimization

#### Cost per Gbps by Technology

| Technology | CapEx $/Gbps | OpEx $/Gbps/yr | Reach | Typical Use |
|------------|--------------|----------------|-------|-------------|
| **DWDM (Coherent)** | $50-100 | $5-10 | 80-1000km | Backbone |
| **100G/400G ZR/ZR+** | $30-60 | $3-8 | 80-120km | Metro/DC interconnect |
| **100G/400G LR4/FR4** | $20-40 | $2-5 | 2-10km | Data center |
| **10G/25G/50G SR** | $5-15 | $1-3 | 100m | Rack/Row |
| **MPLS/IP Transit** | $0 | $50-500/Mbps/mo | Global | Internet |
| **Peering (IXP)** | $1-5K/port | $0-500/mo | Metro | CDN, peers |
| **Cloud Interconnect** | $0 | $20-200/Mbps/mo | Metro | Cloud |

#### Break-Even Analysis

```
Monthly_Cost_Owned = (CapEx / Lifespan_months) + Monthly_OpEx
Monthly_Cost_Leased = Circuit_Price + Port_Fees

Break_Even_Months = CapEx / (Monthly_Cost_Leased - Monthly_OpEx)
```

**Typical**: 18-36 months for owned optics vs. leased waves

### Traffic Engineering for Capacity

```mermaid
graph LR
    A[Demand Matrix] --> B[Current Utilization]
    B --> C{Optimize?}
    C -->|Yes| D[Re-route Flows]
    D --> E[SR-TE / RSVP-TE]
    E --> F[Balanced Utilization]
    C -->|No| G[Add Capacity]
    G --> H[Procurement]
    H --> I[Deploy]
    I --> F
```

**Techniques:**
- **Load balancing**: Shift from congested to underutilized paths
- **Traffic steering**: Move bulk to cheaper paths (peering vs. transit)
- **Hierarchical TE**: Optimize at each layer (optical → IP → service)

### Cloud & Hybrid Capacity

```mermaid
graph TD
    A[On-Prem DC] -->|Direct Connect| B[AWS/GCP/Azure]
    A -->|IPsec/Transit| C[Internet]
    B -->|Peering| D[CDN/SaaS]
    C --> D
    
    E[Cloud Egress Costs] --> F[Optimization]
    F --> G[Regional Deployment]
    F --> H[Cache/Edge]
    F --> I[Data Gravity]
```

**Key Considerations:**
- **Egress costs**: $0.02-0.09/GB (major factor)
- **Direct Connect**: 1-100 Gbps, dedicated, lower $/Gbps
- **Transit Gateway**: Hub-spoke, centralized egress
- **Multi-cloud**: Avoid double egress (A→cloud→B)

### Capacity Planning Tools

| Category | Tools |
|----------|-------|
| **Data Collection** | NetFlow/IPFIX (nProbe, ntopng), gNMI (gnmic), SNMP (Telegraf), Streaming Telemetry |
| **Storage/Query** | InfluxDB, TimescaleDB, VictoriaMetrics, ClickHouse, Prometheus |
| **Visualization** | Grafana, Kibana, custom dashboards |
| **Modeling** | Python (pandas, scipy), R, Cariden MATE, WANDL, NetComplete |
| **Simulation** | ns-3, OMNeT++, Mininet, GNS3/EVE-NG |
| **Automation** | Ansible, Terraform, Nornir, custom CI/CD |

### Capacity Review Cadence

| Frequency | Activity | Output |
|-----------|----------|--------|
| **Daily** | Automated threshold alerts | PagerDuty/Slack |
| **Weekly** | Utilization trends review | Top 10 congested links |
| **Monthly** | Growth report, forecast update | Capacity dashboard |
| **Quarterly** | Business alignment review | CapEx request, architecture changes |
| **Annually** | Strategic plan, budget lock | 3-year capacity roadmap |

### Documentation Template

```markdown
# Capacity Plan: [Link/Cluster/Region] - Q[1-4] 202X

## Current State
- **Peak Utilization (p95)**: X%
- **Max Utilization (p99.9)**: Y%
- **Available Headroom**: Z Gbps
- **Growth Rate (12mo)**: A%/month

## Forecast
| Horizon | Projected Peak | Required Capacity | Gap |
|---------|----------------|-------------------|-----|
| 3 months | X Gbps | Y Gbps | Z Gbps |
| 6 months | ... | ... | ... |
| 12 months | ... | ... | ... |

## Risk Scenarios
| Scenario | Probability | Impact | Mitigation |
|----------|-------------|--------|------------|
| Link failure | High | Congestion | FRR, diverse path |
| Traffic surge | Medium | SLA breach | Cloud burst, QoS |
| Peering loss | Low | Cost increase | Backup transit |

## Recommendations
1. [ ] Upgrade [link] to [speed] by [date] - $X
2. [ ] Add [technology] path for [traffic class]
3. [ ] Optimize TE policies to shift [X] Gbps
4. [ ] Negotiate peering with [network]

## Financial
- **CapEx Request**: $X
- **OpEx Impact**: $Y/month
- **ROI / Payback**: Z months
```

---

## Related Topics

- [Module 14: Cloud Networking & Scaling](../../14-virtualization-and-cloud-networking/README.md) — Cloud capacity patterns
- [Module 15: Internet Architecture & Peering](../../15-modern-internet-architecture/README.md) — Peering, transit economics
- [Module 16: Advanced Capacity Topics](../../16-advanced-topics/README.md) — AI/ML forecasting, digital twins
- [07. Traffic Engineering](./07-traffic-engineering-performance/README.md) — TE for capacity optimization

---

## Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [09. Performance Troubleshooting →](./09-performance-troubleshooting/README.md) | [Module 12: Network Performance & Congestion](../README.md) | [Module 13: Network Monitoring & Observability →](../../13-network-monitoring/README.md) |