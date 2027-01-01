# 10.5 5G Deep Dive: NR, mmWave, Slicing, MEC, URLLC, mMTC

> **"5G isn't a faster 4G. It's a platform for *programmable networks* where every vertical gets its own slice."**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [10.4 Cellular Architecture](../04-cellular-architecture/README.md) | [Module 10: Wireless & Mobile Networks](../README.md) | [10.6 Mobile IP & Roaming](../06-mobile-ip-roaming/README.md) |

---

## 🎯 Learning Objectives

- [ ] Detail 5G NR PHY: flexible numerology, frame structure, BWP, CORESET, search space
- [ ] Explain mmWave challenges: blockage, beam management, beamforming, hybrid beamforming
- [ ] Design network slices: eMBB, URLLC, mMTC — isolation, SLA, resource allocation
- [ ] Understand MEC: UPF placement, AF-NEF-SMF interaction, traffic steering
- [ ] Analyze URLLC: mini-slots, grant-free, HARQ-ACK, redundancy, reliability 99.9999%
- [ ] Describe mMTC: RA optimization, coverage enhancement, power saving (eDRX, WUS)
- [ ] Compare NSA vs SA deployment, migration paths, interworking (EN-DC, NE-DC)

---

## 📖 Core Concepts

### 5G NR Numerology & Frame Structure

```mermaid
graph TD
    subgraph Num[Numerology (μ)]
        Mu0[μ=0: 15 kHz SCS<br/>Normal CP: 14 slots/frame]
        Mu1[μ=1: 30 kHz SCS<br/>Normal CP: 28 slots/frame]
        Mu2[μ=2: 60 kHz SCS<br/>Normal CP: 56 slots/frame]
        Mu3[μ=3: 120 kHz SCS<br/>Normal CP: 112 slots/frame]
        Mu4[μ=4: 240 kHz SCS<br/>Normal CP: 224 slots/frame]
        Mu5[μ=5: 480 kHz SCS<br/>Extended CP: 448 slots/frame]
        Mu6[μ=6: 960 kHz SCS<br/>Extended CP: 896 slots/frame]
    end

    subgraph Frame[Frame Structure (10 ms)]
        F1[Frame = 10 Subframes (1 ms each)]
        F2[Subframe = 2^μ Slots]
        F3[Slot = 14 OFDM Symbols (Normal CP)]
        F4[Mini-Slot: 2/4/7 symbols (URLLC)]
    end

    subgraph BWP[Bandwidth Part (BWP)]
        B1[UE-specific active BWP]
        B2[Max 4 BWPs configured, 1 active]
        B3[DL BWP ≠ UL BWP possible]
        B4[Dynamic switching via DCI/RRC]
    end

    style Num fill:#e3f2fd
    style Frame fill:#e8f5e9
    style BWP fill:#fff3e0
```

| Numerology (μ) | Subcarrier Spacing | Slot Duration | Symbols/Slot | Use Case |
|----------------|--------------------|---------------|--------------|----------|
| **μ=0** | 15 kHz | 1 ms | 14 | Low band, coverage, LTE coexistence |
| **μ=1** | 30 kHz | 0.5 ms | 14 | Mid band (n78), balanced |
| **μ=2** | 60 kHz | 0.25 ms | 14 | Mid/high band, URLLC |
| **μ=3** | 120 kHz | 0.125 ms | 14 | mmWave, high throughput |
| **μ=4** | 240 kHz | 0.0625 ms | 14 | mmWave, extreme low latency |
| **μ=5** | 480 kHz | 0.03125 ms | 12 (Ext CP) | Industrial, TSN |
| **μ=6** | 960 kHz | 0.015625 ms | 12 (Ext CP) | Future, THz |

#### Frame & Slot Structure

```
10 ms Frame
├── Subframe 0 (1 ms) ──► 2^μ Slots
├── Subframe 1
├── ...
└── Subframe 9

Each Slot (Normal CP):
├── Symbol 0:  CP (4.69/2.34/1.17/0.59/0.29 μs) + Data (66.67/33.33/16.67/8.33/4.17 μs)
├── Symbol 1-12: Same
└── Symbol 13: Same

Mini-Slot (URLLC):
├── 2, 4, or 7 symbols
├── No slot boundary alignment required
└── Immediate transmission
```

---

### mmWave & Beam Management

```mermaid
graph TD
    subgraph Challenges[mmWave Challenges]
        C1[High Path Loss<br/>FSPL ∝ f²]
        C2[Blockage: Body, Rain, Foliage]
        C3[Limited Diffraction]
        C4[Phase Noise, PA Efficiency]
        C5[High Doppler @ Mobility]
    end

    subgraph Solutions[Solutions]
        S1[Massive MIMO<br/>64-256 Antennas]
        S2[Hybrid Beamforming<br/>Analog + Digital]
        S3[Beam Management<br/>Sweeping, Measurement, Reporting]
        S4[Beam Tracking<br/>RSRP/RSRQ, Beam Failure Recovery]
        S5[Multi-TRP<br/>Coordinated Transmission]
    end

    Challenges --> Solutions
    style Challenges fill:#ffcdd2
    style Solutions fill:#c8e6c9
```

#### Beam Management Procedures (4 Steps)

```mermaid
sequenceDiagram
    participant UE
    participant gNB

    Note over UE, gNB: Step 1: Beam Sweeping (gNB → UE)
    gNB->>UE: SS/PBCH Block (SSB) per beam<br/>(DL: SSB, CSI-RS)
    UE->>UE: Measure RSRP/RSRQ per beam
    UE->>gNB: Report best beam(s) (PUCCH/PUSCH)

    Note over UE, gNB: Step 2: Beam Measurement (UE → gNB)
    UE->>gNB: Sounding Reference Signal (SRS) per beam<br/>(UL: SRS)
    gNB->>gNB: Measure UL beam quality

    Note over UE, gNB: Step 3: Beam Determination
    gNB->>gNB: Select best DL/UL beam pair
    gNB->>UE: RRC Reconfig / MAC CE: Beam config

    Note over UE, gNB: Step 4: Beam Failure Recovery
    UE->>UE: Detect BFR (beam failure)
    UE->>gNB: BFR Request (PRACH / PUCCH / SRS)
    gNB->>UE: New beam config (RRC / MAC CE)
```

#### Hybrid Beamforming Architecture

```mermaid
graph LR
    subgraph HBF[Hybrid Beamforming]
        BB[Baseband<br/>Digital Precoder<br/>N_RF streams] --> RF[RF Chains<br/>N_RF chains]
        RF --> PS[Phase Shifters<br/>Analog Beamforming<br/>N_ant elements]
        PS --> ANT[Antenna Array]
    end

    subgraph Tradeoffs[Trade-offs]
        T1[Fully Digital: N_RF = N_ant<br/>Max flexibility, High cost/power]
        T2[Analog Only: N_RF = 1<br/>Single beam, Low cost]
        T3[Hybrid: 1 < N_RF < N_ant<br/>Multi-beam, Practical]
    end

    HBF --> Tradeoffs
    style HBF fill:#e3f2fd
```

---

### Network Slicing

```mermaid
graph TD
    subgraph SliceTypes[Slice Types (3GPP TS 23.501)]
        eMBB[SST=1: eMBB<br/>Enhanced Mobile Broadband<br/>High throughput, mobility]
        URLLC[SST=2: URLLC<br/>Ultra-Reliable Low-Latency<br/>1ms, 99.9999% reliability]
        mMTC[SST=3: mMTC<br/>Massive Machine-Type<br/>1M devices/km², low cost]
        V2X[SST=4: V2X<br/>Vehicle-to-Everything]
        Custom[SST=128-255: Operator-specific]
    end

    subgraph SliceArch[Slice Architecture]
        NSI[Network Slice Instance (NSI)]
        NSI --> NSSAI[NSSAI: SST + SD<br/>Slice Differentiator]
        NSI --> NRP[Network Resource Partition<br/>Dedicated/Shared Resources]
        NSI --> SLA[SLA: Latency, Throughput, Availability, Isolation]
    end

    subgraph Isolation[Isolation Levels]
        I1[Logical: VLAN, QoS, Policy]
        I2[Resource: Dedicated PRB, UPF, CPU]
        I3[Physical: Separate RAN, Transport, Core]
        I4[Security: Separate Keys, PKI, AAA]
    end

    SliceTypes --> SliceArch
    SliceArch --> Isolation
    style SliceTypes fill:#e3f2fd
    style SliceArch fill:#e8f5e9
    style Isolation fill:#fff3e0
```

#### Slice Mapping Example

| Slice | SST | SD (Example) | NRP Resources | Typical SLA |
|-------|-----|--------------|---------------|-------------|
| **Consumer eMBB** | 1 | 0xFFFFFF (default) | Shared RAN, Shared UPF | 100 Mbps, 50 ms, 99.9% |
| **Enterprise eMBB** | 1 | 0x000001 | Dedicated PRB, Dedicated UPF | 1 Gbps, 10 ms, 99.99% |
| **Industrial URLLC** | 2 | 0x000010 | Dedicated RAN, MEC UPF, TSN | 10 Mbps, **1 ms, 99.9999%** |
| **Public Safety** | 2 | 0x000020 | Priority preemption, Dedicated UPF | 50 Mbps, 5 ms, 99.999% |
| **Smart Meter mMTC** | 3 | 0x000100 | Shared RAN (NB-IoT), Shared UPF | 1 kbps, 10 s, 99% |
| **Automotive V2X** | 4 | 0x000200 | PC5 + Uu, MEC UPF | 10 Mbps, 3 ms, 99.99% |

---

### Multi-Access Edge Computing (MEC)

```mermaid
graph TD
    subgraph MEC_Arch[MEC Architecture (ETSI MEC / 3GPP)]
        UE[UE] -->|Uu| gNB[gNB]
        gNB -->|N6| UPF[UPF]
        UPF -->|N6| DN[Data Network]

        subgraph Edge[Edge Cloud]
            MEC[MEC Platform<br/>MEC Orchestrator]
            APP[MEC Applications<br/>AR/VR, CDN, V2X, Analytics]
            MEC --> APP
        end

        UPF -.->|Traffic Steering| Edge
        AF[Application Function] -->|N5| PCF[PCF]
        PCF -->|N7| SMF[SMF]
        SMF -->|N4| UPF
        NEF[NEF] -->|N33| AF
        MEC -->|LCM| MEC_O[MEC Orchestrator]
    end

    style MEC_Arch fill:#e8f5e9
```

| MEC Deployment | UPF Location | Latency | Use Case |
|----------------|--------------|---------|----------|
| **Centralized** | Regional DC | 10-20 ms | CDN, analytics |
| **Distributed** | Aggregation site | 5-10 ms | Enterprise, V2X |
| **On-premises** | Customer site | 1-5 ms | Industrial, private 5G |
| **Far Edge** | Base station / gNB | < 1 ms | URLLC, AR/VR, tactile |

#### Traffic Steering (AF → NEF → PCF → SMF → UPF)

```mermaid
sequenceDiagram
    participant AF
    participant NEF
    participant PCF
    participant SMF
    participant UPF

    AF->>NEF: Nnef_TrafficInfluenceSubscribe<br/>(App ID, Traffic Filter, DN, DNN)
    NEF->>PCF: Npcf_PolicyAuthorization_Create<br/>(App Session Context, Traffic Control)
    PCF->>SMF: Nsmf_PolicyControl_Create<br/>(Policy Decision: QFI, Precedence, Redirect)
    SMF->>UPF: N4 PFCP Session Modification<br/>(FAR: Forward to MEC IP, QER: QoS)
    UPF->>UPF: Install FAR/QER/PDR
    UPF->>MEC: Forward matched traffic
```

---

### URLLC: Ultra-Reliable Low-Latency Communication

```mermaid
graph TD
    subgraph URLLC_Features[URLLC Key Features]
        MS[Mini-Slots<br/>2/4/7 symbols, immediate]
        GF[Grant-Free / Configured Grant<br/>No scheduling delay]
        HARQ[HARQ Enhancements<br/>CBG, Type II, Repetition]
        RED[Redundancy<br/>Multi-TRP, PDCP Duplication]
        RLM[RLM/Beam Failure Recovery<br/>Fast recovery]
        PREEMPT[Preemption<br/>URLLC preempts eMBB]
    end

    subgraph Reliability[Reliability Targets]
        R1[99.9%: Standard]
        R2[99.99%: High]
        R3[99.999%: Very High]
        R4[99.9999%: URLLC Target]
        R5[Latency: 0.5-1 ms E2E]
    end

    URLLC_Features --> Reliability
    style URLLC_Features fill:#e3f2fd
    style Reliability fill:#ffcdd2
```

| Feature | 4G LTE | 5G NR URLLC |
|---------|--------|-------------|
| **Minimum Scheduling Unit** | 1 ms (subframe) | **0.125 ms (mini-slot, μ=3)** |
| **Grant-Free** | Limited (SPS) | **Configured Grant Type 1/2** |
| **HARQ** | Sync, 8 processes | **Async, 16 processes, CBG, Repetition** |
| **Duplication** | No | **PDCP Duplication (Multi-TRP)** |
| **Preemption** | No | **DL/UL Preemption Indication** |
| **Reliability** | ~99.9% | **99.9999% (10⁻⁶)** |

---

### mMTC: Massive Machine-Type Communication

```mermaid
graph TD
    subgraph mMTC_Features[mMTC Optimizations]
        RA[Random Access Optimization<br/>Preamble grouping, Contention resolution]
        CE[Coverage Enhancement<br/>Repetition (MCS 20/21), NPRACH]
        PS[Power Saving<br/>eDRX (PTW up to 40 min), WUS, TWT]
        SP[Small Packets<br/>SCHC Header Compression]
        NB[Narrowband: NB-IoT / LTE-M<br/>180 kHz / 1.4 MHz]
    end

    subgraph Comparison[mMTC Technologies]
        NB_IoT[NB-IoT (Cat-NB1/NB2)<br/>180 kHz, Half-duplex<br/>26/127 kbps DL/UL<br/>Deep coverage: +20 dB]
        LTE_M[LTE-M (Cat-M1/M2)<br/>1.4 MHz, Full-duplex<br/>1/7 Mbps DL/UL<br/>VoLTE, Mobility]
        NR_Redcap[NR RedCap (Rel-17)<br/>20 MHz BW, 1-2 Tx<br/>150/50 Mbps<br/>Wearables, Sensors]
    end

    mMTC_Features --> Comparison
    style mMTC_Features fill:#e8f5e9
    style Comparison fill:#fff3e0
```

---

### Deployment Modes: NSA vs SA

```mermaid
graph TD
    subgraph NSA[Non-Standalone (NSA)<br/>Option 3/3a/3x]
        UE -->|LTE + NR| eNB_gNB[eNB (MCG) + gNB (SCG)]
        eNB_gNB -->|S1| EPC[EPC]
        eNB_gNB -.->|X2| eNB_gNB
        Note1[LTE Anchor<br/>NR for Capacity]
    end

    subgraph SA[Standalone (SA)<br/>Option 2/4/5/7]
        UE -->|NR Only| gNB_SA[gNB]
        gNB_SA -->|NG| FGC[5GC]
        gNB_SA -.->|Xn| gNB_SA
        Note2[Pure 5G<br/>Full Features]
    end

    subgraph Interworking[Interworking Options]
        EN_DC[EN-DC: E-UTRA NR Dual Connectivity<br/>Option 3x: MCG=LTE, SCG=NR]
        NE_DC[NE-DC: NR-E-UTRA Dual Connectivity<br/>Option 4: MCG=NR, SCG=LTE]
        MR_DC[MR-DC: Multi-RAT Dual Connectivity<br/>NR-NR, LTE-LTE]
        HO[HO: NR ↔ LTE (N26)]
    end

    NSA --> Interworking
    SA --> Interworking
    style NSA fill:#fff3e0
    style SA fill:#c8e6c9
    style Interworking fill:#e3f2fd
```

| Mode | Anchor | Core | NR Features | Migration |
|------|--------|------|-------------|-----------|
| **NSA Option 3** | LTE (MCG) | EPC | Limited (no URLLC, no slicing) | Fast, early deploy |
| **NSA Option 3x** | LTE (MCG) | EPC | Split bearer (NR data) | Most common NSA |
| **SA Option 2** | NR | 5GC | **Full: Slicing, URLLC, MEC, MLO** | Long-term target |
| **SA Option 4** | NR | 5GC + EPC | LTE as secondary | Transition |

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Cellular Architecture** | [10.4](../04-cellular-architecture/README.md) | RAN/Core evolution, interfaces |
| **Wireless Fundamentals** | [10.1](../01-wireless-fundamentals/README.md) | mmWave propagation, beamforming, MIMO |
| **Virtualization & Cloud** | [Module 14](../14-virtualization-and-cloud-networking/README.md) | NFV, CNF, UPF on K8s, MEC on edge |
| **Network Slicing** | [Module 16](../16-advanced-networking/README.md) | Advanced slicing, intent-based, assurance |
| **Mobile IP & Roaming** | [10.6](../06-mobile-ip-roaming/README.md) | GTP-U, PDU sessions, inter-PLMN |
| **Performance** | [Module 12](../12-network-performance/README.md) | QoS, AQM, URLLC latency budgets |

---

## 🧪 Hands-On: 5G NR Simulation (ns-3 / OpenAirInterface)

```bash
# ns-3 5G NR module (nr-mmwave)
git clone https://gitlab.com/nsnam/ns-3-dev.git
cd ns-3-dev
./waf configure --enable-examples --enable-tests --with-nr
./waf build

# Run example: 5G NR mmWave with beamforming
./waf --run nr-mmwave-example

# OpenAirInterface (OAI) - Real-time 5G NR stack
git clone https://gitlab.eurecom.fr/oai/openairinterface5g.git
cd openairinterface5g
# Build gNB + UE + 5GC (requires specific HW: USRP, bladeRF, or SIM)
```

```python
#!/usr/bin/env python3
"""5G NR Link Budget Calculator (mmWave)"""

import math

def fspl_db(freq_ghz: float, dist_m: float) -> float:
    return 32.44 + 20*math.log10(freq_ghz*1000) + 20*math.log10(dist_m/1000)

def rain_attenuation_db(freq_ghz: float, dist_km: float, rate_mmh: float = 25) -> float:
    """ITU-R P.838 rain attenuation (simplified)"""
    k = 0.0001 * freq_ghz**1.2  # Approximate
    alpha = 1.0 + 0.01 * freq_ghz
    return k * (rate_mmh**alpha) * dist_km

def o2_attenuation_db(freq_ghz: float, dist_km: float) -> float:
    """Oxygen absorption peak at 60 GHz"""
    if 57 < freq_ghz < 64:
        return 15 * dist_km  # ~15 dB/km at 60 GHz
    return 0

def nr_link_budget(tx_pwr_dbm: int, tx_gain_dbi: int, freq_ghz: float,
                    dist_m: int, rx_gain_dbi: int, bw_mhz: int,
                    nf_db: int = 7, body_loss_db: int = 20,
                    rain_rate_mmh: int = 0) -> dict:
    fspl = fspl_db(freq_ghz, dist_m)
    rain = rain_attenuation_db(freq_ghz, dist_m/1000, rain_rate_mmh)
    o2 = o2_attenuation_db(freq_ghz, dist_m/1000)

    rx_pwr = tx_pwr_dbm + tx_gain_dbi + rx_gain_dbi - fspl - body_loss_db - rain - o2
    noise = -174 + 10*math.log10(bw_mhz*1e6) + nf_db
    snr = rx_pwr - noise

    return {
        "fspl_db": round(fspl, 1),
        "rain_db": round(rain, 1),
        "o2_db": round(o2, 1),
        "body_loss_db": body_loss_db,
        "rx_power_dbm": round(rx_pwr, 1),
        "noise_dbm": round(noise, 1),
        "snr_db": round(snr, 1)
    }

# Example: 28 GHz, 200m, 400 MHz BW, 64-QAM
result = nr_link_budget(30, 25, 28, 200, 10, 400)
for k, v in result.items():
    print(f"{k}: {v} dB")
```

---

## 📋 Summary Checklist

- [ ] **NR Numerology**: μ=0..6, SCS 15-960 kHz, slot/mini-slot, BWP
- [ ] **mmWave**: High path loss, blockage, hybrid beamforming, beam management (4 steps)
- [ ] **Network Slicing**: SST/SD, NSSAI, NRP, isolation levels, SLA per slice type
- [ ] **MEC**: UPF placement (central → far edge), traffic steering (AF-NEF-PCF-SMF-UPF)
- [ ] **URLLC**: Mini-slots, grant-free, HARQ enhancements, PDCP duplication, preemption
- [ ] **mMTC**: NB-IoT/LTE-M/NR RedCap, RA optimization, coverage enhancement, eDRX/WUS
- [ ] **Deployment**: NSA (Option 3x) vs SA (Option 2), EN-DC/NE-DC, migration path

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| [3GPP TS 38.211](https://www.3gpp.org/ftp/Specs/latest/Rel-18/38_series/) | Standard | NR Physical Channels & Modulation |
| [3GPP TS 38.214](https://www.3gpp.org/ftp/Specs/latest/Rel-18/38_series/) | Standard | NR Physical Layer Procedures |
| [3GPP TS 38.300](https://www.3gpp.org/ftp/Specs/latest/Rel-18/38_series/) | Standard | NR Overall Description |
| [3GPP TS 23.501](https://www.3gpp.org/ftp/Specs/latest/Rel-18/23_series/) | Standard | 5G System Architecture (Slicing, MEC) |
| [3GPP TS 37.340](https://www.3gpp.org/ftp/Specs/latest/Rel-18/37_series/) | Standard | Multi-Connectivity (EN-DC, NE-DC) |
| *5G NR: Architecture, Technology, Implementation* (Sesia et al.) | Book | Comprehensive 5G NR |
| [ETSI MEC Specs](https://www.etsi.org/technologies/multi-access-edge-computing) | Spec | MEC architecture, APIs |

---

> **"5G NR's flexible numerology means the waveform *adapts to the service*, not the other way around. That's the paradigm shift."** — *Next: [Mobile IP & Roaming](../06-mobile-ip-roaming/README.md)*