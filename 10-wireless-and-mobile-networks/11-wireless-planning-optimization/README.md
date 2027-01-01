# 10.11 Wireless Network Planning & Optimization

> **"A wireless network is only as good as its weakest link. Planning turns hope into engineering."**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [10.10 Vehicular Networks](../10-vehicular-networks/README.md) | [Module 10: Wireless & Mobile Networks](../README.md) | [10.12 Emerging Wireless](../12-emerging-wireless/README.md) |

---

## 🎯 Learning Objectives

- [ ] Conduct wireless site surveys: passive, active, predictive (RF planning tools)
- [ ] Design channel plans: 2.4/5/6 GHz, DFS, channel width, co-channel/adjacent interference
- [ ] Calculate capacity: airtime utilization, client density, PHY rate vs throughput
- [ ] Optimize roaming: 802.11r/k/v, OKC, BSS transition, roam triggers, sticky client mitigation
- [ ] Implement RRM: DCA, TPC, coverage hole detection, load balancing, band steering
- [ ] Plan cellular: site acquisition, azimuth/tilt, PCI planning, neighbor lists, SON
- [ ] Design 5G NR: beam management, CSI-RS, SSB, PRACH, CORESET, BWP
- [ ] Validate with measurements: drive tests, walk tests, KPIs (RSRP, SINR, throughput, latency)
- [ ] Troubleshoot: interference hunting, co-channel, non-Wi-Fi, spectrum analysis

---

## 📖 Core Concepts

### Site Survey Types

```mermaid
graph TD
    subgraph Passive[Passive Survey (Listen Only)]
        P1[AP Discovery: SSID, BSSID, Channel, RSSI]
        P2[Signal Coverage Heatmap]
        P3[Noise Floor, Interference Sources]
        P4[Channel Utilization (Airtime)]
        P5[SNR Distribution]
        P6[No Association - Safe, Fast]
    end

    subgraph Active[Active Survey (Associate + Test)]
        A1[Throughput Test: iPerf, Speedtest]
        A2[Latency, Jitter, Packet Loss]
        A3[Roaming Behavior: Handoff Time, Success Rate]
        A4[Application Testing: VoIP, Video, RDP]
        A5[Real Client Perspective]
    end

    subgraph Predictive[Predictive / Planning (Simulation)]
        PR1[Floor Plan + Wall Attenuation]
        PR2[AP Placement, Power, Antenna]
        PR3[Ray Tracing / Multi-Wall Model]
        PR4[Coverage, Capacity, Interference Prediction]
        PR5["What-If" Scenarios]
        PR6[Tools: Ekahau, AirMagnet, NetSpot, iBwave, Ranplan]
    end

    Passive --> Active
    Active --> Predictive
    style Passive fill:#e3f2fd
    style Active fill:#e8f5e9
    style Predictive fill:#fff3e0
```

#### Survey Metrics & Targets

| Metric | Excellent | Good | Marginal | Poor | Measurement |
|--------|-----------|------|----------|------|-------------|
| **Signal (RSSI)** | > -65 dBm | -65 to -75 | -75 to -85 | < -85 dBm | Passive/Active |
| **SNR** | > 25 dB | 20-25 dB | 15-20 dB | < 15 dB | Passive |
| **Noise Floor** | < -95 dBm | -95 to -90 | -90 to -85 | > -85 dBm | Passive |
| **Co-Channel Interference** | < -85 dBm | -85 to -80 | -80 to -75 | > -75 dBm | Passive |
| **Channel Utilization** | < 50% | 50-70% | 70-85% | > 85% | Passive |
| **Throughput** | > 80% PHY | 50-80% | 30-50% | < 30% | Active |
| **Latency** | < 10 ms | 10-30 ms | 30-50 ms | > 50 ms | Active |
| **Jitter** | < 5 ms | 5-15 ms | 15-30 ms | > 30 ms | Active |
| **Roam Time** | < 20 ms | 20-50 ms | 50-100 ms | > 100 ms | Active |

---

### Wi-Fi Channel Planning

```mermaid
graph TD
    subgraph Band_2G[2.4 GHz: 3 Non-Overlapping Channels]
        C1[Channel 1: 2412 MHz]
        C2[Channel 6: 2437 MHz]
        C3[Channel 11: 2462 MHz]
        Note2G[Channels 2-5, 7-10 overlap!<br/>Only 1, 6, 11 are clean]
    end

    subgraph Band_5G[5 GHz: 25 Non-Overlapping (20 MHz)]
        U1[UNII-1: 36, 40, 44, 48 (5.18-5.24 GHz)]
        U2[UNII-2a: 52, 56, 60, 64 (5.26-5.32 GHz) - DFS]
        U3[UNII-2c: 100, 104, 108, 112, 116, 120, 124, 128, 132, 136, 140, 144 (5.5-5.72 GHz) - DFS]
        U4[UNII-3: 149, 153, 157, 161, 165 (5.745-5.825 GHz)]
        Note5G[DFS: Radar detection → Channel switch<br/>TPC: Transmit Power Control]
    end

    subgraph Band_6G[6 GHz: 59 Channels (20 MHz) - Wi-Fi 6E/7]
        U5[UNII-5: 1-93 (5.925-6.425 GHz) - AFC Required]
        U6[UNII-6: 97-117 (6.425-6.525 GHz) - VLP Only]
        U7[UNII-7: 121-185 (6.525-6.875 GHz) - AFC Required]
        U8[UNII-8: 189-233 (6.875-7.125 GHz) - AFC Required]
        Note6G[No DFS, No legacy, AFC for Standard Power]
    end

    subgraph Width[Channel Width Trade-offs]
        W1[20 MHz: Max channels, lowest throughput]
        W2[40 MHz: 2× throughput, ½ channels]
        W3[80 MHz: 4× throughput, ¼ channels]
        W4[160 MHz: 8× throughput, ⅛ channels]
        W5[320 MHz: 16× throughput (Wi-Fi 7), 1-2 channels]
    end

    Band_2G --> Band_5G
    Band_5G --> Band_6G
    Band_6G --> Width
    style Band_2G fill:#ffcdd2
    style Band_5G fill:#fff3e0
    style Band_6G fill:#c8e6c9
    style Width fill:#e3f2fd
```

#### Channel Planning Guidelines

| Scenario | 2.4 GHz | 5 GHz | 6 GHz |
|----------|---------|-------|-------|
| **High Density (Office)** | Disable or 20 MHz only | 20/40 MHz, avoid DFS if possible | 20/40/80 MHz, AFC managed |
| **Warehouse / Open** | 20 MHz, Ch 1/6/11 | 40/80 MHz, DFS OK | 80/160 MHz |
| **Stadium / Lecture Hall** | Disable | 20 MHz, high AP density | 20/40 MHz |
| **Home** | 20 MHz, Ch 1/6/11 | 80 MHz (or 160 if clean) | 160/320 MHz |
| **Mesh Backhaul** | Avoid | 80/160 MHz dedicated | 160/320 MHz dedicated |

---

### Capacity Planning

```mermaid
graph TD
    subgraph Airtime[Airtime Utilization Model]
        A1[Total Airtime = 100%]
        A2[Management Overhead: Beacons, Probes, ACKs]
        A3[Contention Overhead: Backoff, Collisions]
        A4[Retry Overhead: Retransmissions]
        A5[Data Airtime = Payload / PHY Rate]
        A6[Utilization = (Data + Overhead) / Total]
    end

    subgraph Capacity[Capacity Calculation]
        C1[Per-Client Throughput = PHY Rate × Efficiency]
        C2[Efficiency ≈ 0.4-0.6 (typical)]
        C3[AP Capacity = Σ Client Throughputs]
        C4[Max Clients = AP Capacity / Per-Client Min]
        C5[Oversubscription Factor: 20:1 to 50:1]
    end

    subgraph High_Density[High Density Design]
        H1[Small Cells: Low Power, 20 MHz]
        H2[Disable Low Rates: 1, 2, 5.5, 11 Mbps]
        H3[Enable 802.11r/k/v, BSS Coloring]
        H4[Band Steering: 5/6 GHz preferred]
        H5[Load Balancing: AP steering]
        H6[Airtime Fairness: Per-client airtime]
    end

    Airtime --> Capacity
    Capacity --> High_Density
    style Airtime fill:#e3f2fd
    style Capacity fill:#e8f5e9
    style High_Density fill:#fff3e0
```

#### Airtime Efficiency Example

| PHY Rate | Frame Size | Data Time | Overhead (est.) | Efficiency | Throughput |
|----------|------------|-----------|-----------------|------------|------------|
| **54 Mbps** (802.11a) | 1500 B | 222 μs | 100 μs | ~69% | ~37 Mbps |
| **650 Mbps** (Wi-Fi 5, 3×3, 80 MHz) | 1500 B | 18.5 μs | 50 μs | ~27% | ~175 Mbps |
| **1.2 Gbps** (Wi-Fi 6, 4×4, 160 MHz) | 1500 B | 10 μs | 40 μs | ~20% | ~240 Mbps |
| **2.4 Gbps** (Wi-Fi 7, 4×4, 320 MHz) | 1500 B | 5 μs | 40 μs | ~11% | ~264 Mbps |

> **Key insight**: Higher PHY rates spend more time in overhead. Aggregate throughput scales sub-linearly.

---

### Roaming Optimization

```mermaid
graph TD
    subgraph Roam_Process[Roaming Process]
        R1[Trigger: RSSI < Threshold, SNR < Threshold, Load, Beacon Loss]
        R2[Scan: Passive (listen) / Active (probe)]
        R3[Candidate Selection: RSSI, SNR, Load, Band, Channel]
        R4[Authentication: Open / 802.1X / FT]
        R5[Reassociation: FT / OKC / Full 4-Way]
        R6[DHCP: Renew / Fast Transition]
        R7[Resume Traffic]
    end

    subgraph Fast_Roam[Fast Roaming Standards]
        FR1[802.11r (FT): PMK-R0/R1, Over-Air/Over-DS]
        FR2[OKC: Opportunistic Key Caching (Cisco)]
        FR3[802.11k: Neighbor Report, Beacon Request]
        FR4[802.11v: BSS Transition Management]
        FR5[802.11ai (FILS): Fast Initial Link Setup]
    end

    subgraph Sticky[Sticky Client Mitigation]
        S1[RSSI-Based Disassociation: Kick if < threshold]
        S2[Load-Based Disassociation: Kick if AP overloaded]
        S3[Band Steering: Prefer 5/6 GHz]
        S4[BSS Transition: 802.11v directed roam]
        S5[Minimum RSSI: Per-AP/SSID policy]
    end

    Roam_Process --> Fast_Roam
    Fast_Roam --> Sticky
    style Roam_Process fill:#e3f2fd
    style Fast_Roam fill:#e8f5e9
    style Sticky fill:#fff3e0
```

#### Roam Trigger Thresholds (Typical)

| Parameter | Conservative | Balanced | Aggressive |
|-----------|--------------|----------|------------|
| **Min RSSI** | -80 dBm | -75 dBm | -70 dBm |
| **Min SNR** | 15 dB | 20 dB | 25 dB |
| **Scan Trigger** | RSSI < -75 | RSSI < -70 | RSSI < -65 |
| **Roam Hysteresis** | 10 dB | 6 dB | 3 dB |
| **Scan Dwell** | 20 ms | 10 ms | 5 ms |

---

### Cellular Planning (4G/5G)

```mermaid
graph TD
    subgraph Site[Site Design]
        S1[Site Acquisition: Location, Height, Lease]
        S2[Antenna: Azimuth, Tilt (Mechanical/Electrical)]
        S3[Sectorization: 3-sector (120°), 6-sector]
        S4[Height: 30-50m (macro), 10-20m (small cell)]
        S5[Mount: Rooftop, Tower, Pole, Strand]
    end

    subgraph RF[RF Planning]
        R1[PCI Planning: Mod 3 (PCI % 3), Mod 6, Mod 30]
        R2[Frequency Reuse: 1 (LTE/5G), CA bands]
        R3[Neighbor Lists: Intra/Inter-freq, IRAT]
        R4[Power: Max TX, Reference Signal Power]
        R5[PRACH: Root Sequence, Zero Correlation Zone]
    end

    subgraph SON[Self-Organizing Networks (SON)]
        SO1[ANR: Automatic Neighbor Relations]
        SO2[MLB: Mobility Load Balancing]
        SO3[MRO: Mobility Robustness Optimization]
        SO4[CCO: Coverage & Capacity Optimization]
        SO5[PCI Conflict/Confusion Detection]
    end

    subgraph NR_Specific[5G NR Specific]
        N1[SSB: Beam Sweeping, Periodicity (5/10/20/40/80/160 ms)]
        N2[CSI-RS: Beam Measurement, Reporting]
        N3[BWP: Initial, Dedicated, Switching]
        N4[CORESET: PDCCH Monitoring, Search Spaces]
        N5[PRACH: Format A1/B1/B4/C0/C2, Msg1 Frequency]
    end

    Site --> RF
    RF --> SON
    SON --> NR_Specific
    style Site fill:#e3f2fd
    style RF fill:#e8f5e9
    style SON fill:#fff3e0
    style NR_Specific fill:#fce4ec
```

#### PCI Planning Rules

| Rule | Description | Example |
|------|-------------|---------|
| **PCI Mod 3** | PCI % 3 unique per site | Site: 10, 11, 12 (10%3=1, 11%3=2, 12%3=0) |
| **PCI Mod 6** | PCI % 6 unique for co-site | Avoid same Mod 6 on adjacent sectors |
| **PCI Mod 30** | PCI % 30 unique in larger area | Prevents confusion in dense deployments |
| **Physical Cell ID** | 0-503 (504 total) | N_ID_2 (0-2) + 3 × N_ID_1 (0-167) |

---

### Validation & KPIs

```mermaid
graph TD
    subgraph Drive_Test[Drive Test / Walk Test]
        DT1[Tools: TEMS, Nemo, G-NetTrack, Qualcomm QXDM]
        DT2[Metrics: RSRP, RSRQ, SINR, RSSI, PCI]
        DT3[Throughput: DL/UL TCP/UDP]
        DT4[Latency: Ping, RTT]
        DT5[Handover: Success Rate, Duration, Ping-pong]
        DT6[Call/Session: Setup Time, Drop Rate]
    end

    subgraph KPIs[Key Performance Indicators]
        K1[Coverage: % area > RSRP threshold]
        K2[Quality: % samples > SINR threshold]
        K3[Throughput: P50, P95, Peak]
        K4[Latency: P50, P95, P99]
        K5[Availability: % time connected]
        K6[Handover: Success > 99%, Duration < 50 ms]
        K7[Retainability: Drop rate < 0.5%]
    end

    subgraph Troubleshooting[Troubleshooting Workflow]
        T1[Symptom: Low throughput, drops, high latency]
        T2[Layer 1: Spectrum Analyzer - Interference?]
        T3[Layer 2: PCAP - Retries, Roams, Auth failures?]
        T4[Layer 3: Ping/Traceroute - Routing, MTU, Firewall?]
        T5[Layer 7: App logs - Server, DNS, TLS?]
        T6[Root Cause → Fix → Verify]
    end

    Drive_Test --> KPIs
    KPIs --> Troubleshooting
    style Drive_Test fill:#e3f2fd
    style KPIs fill:#e8f5e9
    style Troubleshooting fill:#fff3e0
```

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Wireless Fundamentals** | [10.1](../01-wireless-fundamentals/README.md) | Propagation models, link budget, interference |
| **Wi-Fi Evolution** | [10.2](../02-wifi-evolution/README.md) | 802.11r/k/v/ai, BSS Coloring, OFDMA, MLO |
| **Wi-Fi Security** | [10.3](../03-wifi-security/README.md) | WPA3, SAE, OWE, PMF in roaming |
| **Cellular Architecture** | [10.4](../04-cellular-architecture/README.md) | RAN planning, PCI, SON, neighbor lists |
| **5G Deep Dive** | [10.5](../05-5g-deep-dive/README.md) | NR beam management, BWP, CORESET, SSB |
| **Mobile IP & Roaming** | [10.6](../06-mobile-ip-roaming/README.md) | Handover optimization, conditional HO, DAPS |
| **Performance** | [Module 12](../12-network-performance/README.md) | QoS, AQM, capacity planning, benchmarking |

---

## 🧪 Hands-On: Wi-Fi Survey with Ekahau / NetSpot

```bash
# Ekahau Sidekick (hardware) + Ekahau Survey (mobile app)
# 1. Import floor plan (CAD, PDF, image)
# 2. Set wall types (attenuation: drywall 3dB, concrete 12dB, glass 6dB)
# 3. Place AP locations, configure power/antenna
# 4. Run predictive simulation → Heatmaps
# 5. Walk survey: Passive + Active (iPerf to local server)
# 6. Compare predictive vs measured → Tune model
# 7. Generate report: Coverage, Capacity, Interference, Roaming

# NetSpot (Mac/Windows) - simpler alternative
# 1. Load map
# 2. Start survey (walk)
# 3. Visualize: Signal, SNR, Noise, Channel overlap
# 4. Plan: Add virtual APs, see predicted coverage

# Free CLI: wifite, airodump-ng, iwlist scan
sudo iwlist wlan0 scan | grep -E "Cell|Channel|Signal|ESSID"
```

---

## 📋 Summary Checklist

- [ ] **Site Surveys**: Passive (coverage, interference), Active (throughput, latency), Predictive (simulation)
- [ ] **Channel Planning**: 2.4 GHz (1/6/11), 5 GHz (DFS/TPC), 6 GHz (AFC), width vs capacity trade-off
- [ ] **Capacity**: Airtime model, PHY rate vs throughput, high-density small cells, rate limiting
- [ ] **Roaming**: 802.11r/k/v/ai, triggers, sticky client mitigation, BSS Transition
- [ ] **RRM**: DCA, TPC, coverage hole detection, load balancing, band steering
- [ ] **Cellular**: Site design, azimuth/tilt, PCI planning (Mod 3/6/30), SON (ANR, MLB, MRO)
- [ ] **5G NR**: SSB/CSI-RS/PRACH/CORESET/BWP planning, beam management
- [ ] **Validation**: Drive/walk tests, KPIs (RSRP, SINR, throughput, latency, HO success)
- [ ] **Troubleshooting**: Spectrum analysis → PCAP → ping/traceroute → app logs

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| [CWNP CWDP Study Guide](https://www.cwnp.com/certifications/cwdp) | Cert | Wireless Design Professional |
| [CWNP CWAP Study Guide](https://www.cwnp.com/certifications/cwap) | Cert | Wireless Analysis Professional |
| [Ekahau Best Practices](https://www.ekahau.com/resources/) | Guide | Site survey, planning |
| [3GPP TS 38.901](https://www.3gpp.org/ftp/Specs/latest/Rel-18/38_series/) | TR | 5G Channel Models |
| [3GPP TS 36.314](https://www.3gpp.org/ftp/Specs/latest/Rel-18/36_series/) | Spec | LTE SON (ANR, MLB, MRO) |
| *802.11 Wireless Networks: The Definitive Guide* (Gast) | Book | Deep 802.11 analysis |

---

> **"Planning without measurement is guessing. Measurement without planning is wandering. Together, they're engineering."** — *Next: [Emerging Wireless](../12-emerging-wireless/README.md)*