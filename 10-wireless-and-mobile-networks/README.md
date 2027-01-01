# Module 10: Wireless & Mobile Networks — Spectrum, Mobility & 5G

> **"Wireless is not 'wired without wires' — it's a fundamentally different physics problem."**

---

## 📖 Module Overview

This module covers **wireless and mobile networking** — from Wi-Fi and Bluetooth to cellular (4G/5G/6G), satellite, and IoT protocols. We'll explore the physics of radio propagation, spectrum management, mobility management, and the protocol stacks that make wireless work.

**Estimated Study Time:** 8–12 hours

---

## 🎯 Learning Objectives

| Objective | Description |
|-----------|-------------|
| **Understand RF physics** | Propagation, fading, MIMO, beamforming, Shannon in wireless |
| **Master Wi-Fi (802.11)** | PHY/MAC evolution, OFDMA, MLO, 6 GHz, mesh |
| **Analyze cellular architecture** | 4G LTE, 5G NR, core network, RAN, network slicing |
| **Compare IoT protocols** | LoRaWAN, NB-IoT, LTE-M, Zigbee, Thread, Matter |
| **Design wireless networks** | Site surveys, capacity planning, roaming, coexistence |

---

## 📋 Prerequisites

| Requirement | Status |
|-------------|--------|
| **Module 03: Physical Layer** | ✅ Required (modulation, encoding) |
| **Module 04: Data Link Layer** | ✅ Required (CSMA/CA, MAC) |
| **Module 07: Transport Layer** | ✅ Helpful (QUIC, mobility) |

> **Previous Module:** [Module 09: Network Security](../09-network-security/README.md)  
> **Next Module:** [Module 11: Network Devices & Infrastructure](../11-network-devices-and-infrastructure/README.md)

---

## 📚 Detailed Table of Contents

### 10.1 Wireless Physics Fundamentals

#### Radio Wave Propagation
| Phenomenon | Cause | Effect | Mitigation |
|------------|-------|--------|------------|
| **Free Space Path Loss** | Spreading | 20 dB/decade distance | Link budget margin |
| **Multipath Fading** | Reflections | Constructive/destructive interference | Diversity, OFDM, MIMO |
| **Shadowing** | Obstacles | Log-normal signal variation | Site diversity, higher power |
| **Doppler Shift** | Mobility | Frequency shift | Pilot tracking, robust modulation |
| **Interference** | Co-channel, adjacent | SINR degradation | Channel planning, CSMA/CA, licensing |

#### Key Metrics
| Metric | Formula | Meaning |
|--------|---------|---------|
| **Path Loss (dB)** | `PL = 20 log10(d) + 20 log10(f) + 32.44` | Free space (d=km, f=MHz) |
| **SINR** | `Signal / (Interference + Noise)` | Quality metric for modulation |
| **Coherence Bandwidth** | `≈ 1 / RMS delay spread` | Flat vs frequency-selective fading |
| **Coherence Time** | `≈ 0.423 / f_doppler` | Slow vs fast fading |

#### MIMO (Multiple Input Multiple Output)
| Configuration | Description | Gain |
|---------------|-------------|------|
| **SISO** | 1×1 | Baseline |
| **SIMO** | 1×N | Receive diversity |
| **MISO** | N×1 | Transmit diversity (STBC) |
| **MIMO** | M×N | Spatial multiplexing (min(M,N) streams) |
| **Massive MIMO** | 64×64+ | Multi-user MIMO, beamforming |

**Beamforming**: Phase-shift signals across antennas → constructive interference at target

### 10.2 Wi-Fi Evolution (IEEE 802.11)

#### PHY Evolution
| Standard | Year | Modulation | Bandwidth | Spatial Streams | Max Rate | Key Features |
|----------|------|------------|-----------|-----------------|----------|--------------|
| **802.11b** | 1999 | DSSS/CCK | 22 MHz | 1 | 11 Mbps | 2.4 GHz |
| **802.11a/g** | 1999/2003 | OFDM (BPSK-QAM64) | 20 MHz | 1 | 54 Mbps | 5/2.4 GHz |
| **802.11n** (Wi-Fi 4) | 2009 | OFDM + MIMO | 20/40 MHz | 4 | 600 Mbps | MIMO, 40 MHz, block ACK |
| **802.11ac** (Wi-Fi 5) | 2013 | OFDM + MU-MIMO | 20/40/80/160 MHz | 8 | 6.9 Gbps | 5 GHz, 256-QAM, MU-MIMO DL |
| **802.11ax** (Wi-Fi 6/6E) | 2019/2020 | OFDMA + MU-MIMO | 20/40/80/160 MHz | 8 | 9.6 Gbps | 2.4/5/6 GHz, OFDMA, BSS Coloring, TWT |
| **802.11be** (Wi-Fi 7) | 2024 | OFDMA + MLO | 320 MHz | 16 | 46 Gbps | MLO, 4K-QAM, Preamble Puncturing |

#### 802.11ax (Wi-Fi 6/6E) Key Innovations
| Feature | Description |
|---------|-------------|
| **OFDMA** | Subcarrier allocation to multiple users simultaneously (RU sizes: 26, 52, 106, 242, 484, 996) |
| **MU-MIMO** | UL + DL (802.11ac: DL only), up to 8 users |
| **BSS Coloring** | Spatial reuse — ignore OBSS frames with different color |
| **TWT** (Target Wake Time) | Scheduled wake for IoT/low power |
| **1024-QAM** | 10 bits/symbol (25% more than 256-QAM) |
| **Long OFDM Symbol** | 12.8 μs + 0.8/1.6/3.2 μs GI (better outdoor) |

#### 802.11be (Wi-Fi 7) Key Innovations
| Feature | Description |
|---------|-------------|
| **MLO** (Multi-Link Operation) | Simultaneous TX/RX across 2.4/5/6 GHz (STR, eMLSR) |
| **320 MHz Channel** | Contiguous or 160+160 (non-contiguous) |
| **4K-QAM** | 12 bits/symbol (20% more than 1024-QAM) |
| **Preamble Puncturing** | Avoid interference by puncturing subchannels |
| **MRU** (Multiple RUs) | Single user gets multiple RUs in OFDMA |

#### Wi-Fi MAC (CSMA/CA Enhancements)
```
DCF (Distributed Coordination Function):
  DIFS → Backoff → TX → SIFS → ACK

EDCA (Enhanced DCF) — 4 Access Categories:
  AC_VO (Voice):    AIFS=2, CWmin=3,  CWmax=7,  TXOP=1.5ms
  AC_VI (Video):    AIFS=2, CWmin=7,  CWmax=15, TXOP=3.0ms
  AC_BE (Best Effort): AIFS=3, CWmin=15, CWmax=63, TXOP=0
  AC_BK (Background): AIFS=7, CWmin=15, CWmax=1023, TXOP=0
```

### 10.3 Cellular Networks — 4G LTE to 5G NR

#### 4G LTE Architecture (Release 8+)
```
UE ←→ eNodeB ←→ MME ←→ HSS
     │           │
     └── S1-MME  └── S6a
     
SGW ←→ PGW ←→ Internet
  S11      S5/S8
  
PCRF (Policy) ←→ PGW (Gx)
```

**Key Protocols**: GTP-U (user plane), GTP-C/S11 (control), S1AP, Diameter (S6a, Gx)

#### 5G NR (New Radio) — 3GPP Release 15+
```
UE ←→ gNodeB (gNB) ←→ AMF ←→ AUSF/UDM
     │             │
     └── NG-C (NGAP)   N1/N2
     
UPF ←→ DN (Data Network)
  N3       N6
  
SMF (Session) ←→ UPF (N4)
PCF (Policy) ←→ SMF (N5)
NRF (Repository) ←→ All (N10/N20)
```

**Service-Based Architecture (SBA)**: HTTP/2 + JSON, NRF for service discovery

#### 5G Key Innovations
| Feature | Description |
|---------|-------------|
| **NR (New Radio)** | Flexible numerology (μ=0..4), scalable OFDM |
| **Flexible Slot** | 14 symbols, variable length (mini-slots for URLLC) |
| **Bandwidth Parts (BWP)** | UE monitors subset of carrier bandwidth |
| **Network Slicing** | Logical networks on shared infrastructure (SST + SD) |
| **URLLC** | Ultra-reliable low latency (1ms, 99.9999%) |
| **mMTC** | Massive IoT (1M devices/km²) |
| **eMBB** | Enhanced mobile broadband (20 Gbps peak) |

#### 5G Spectrum & Numerology
| μ (Numerology) | Subcarrier Spacing | Slot Duration | Symbols/Slot | Use Case |
|----------------|-------------------|---------------|--------------|----------|
| **0** | 15 kHz | 1 ms | 14 | Sub-6 GHz (FR1), legacy compatible |
| **1** | 30 kHz | 0.5 ms | 14 | Sub-6 GHz, TDD |
| **2** | 60 kHz | 0.25 ms | 14 | Sub-6 GHz, TDD, URLLC |
| **3** | 120 kHz | 0.125 ms | 14 | mmWave (FR2) |
| **4** | 240 kHz | 0.0625 ms | 14 | mmWave, extreme URLLC |

**FR1**: 450 MHz – 7.125 GHz (Sub-6)  
**FR2**: 24.25 GHz – 52.6 GHz (mmWave)

### 10.4 5G Core Network Functions

| Function | Role | Interfaces |
|----------|------|------------|
| **AMF** (Access & Mobility Mgmt) | Registration, mobility, connection mgmt | N1 (UE), N2 (gNB), N8 (UDSF) |
| **SMF** (Session Mgmt) | PDU session, IP allocation, QoS | N4 (UPF), N7 (PCF), N10 (NRF) |
| **UPF** (User Plane Function) | Packet forwarding, inspection, QoS | N3 (gNB), N4 (SMF), N6 (DN) |
| **PCF** (Policy Control) | QoS policies, charging, traffic steering | N5 (SMF), N7 (AMF), N15 (AF) |
| **AUSF** (Authentication Server) | 5G AKA, EAP-AKA' | N12 (UDM) |
| **UDM** (Unified Data Mgmt) | Subscription, authentication data | N8 (AUSF), N10 (NRF) |
| **NRF** (NF Repository) | Service discovery, registration | N10 (all), N20 (NRF-NRF) |
| **NEF** (Network Exposure) | Northbound APIs for 3rd party | N33 (AF) |

#### 5G QoS (5QI — 5G QoS Identifier)
| 5QI | Resource Type | Priority | Delay Budget | Error Rate | Use Case |
|-----|---------------|----------|--------------|------------|----------|
| **1** | GBR | 20 | 100 ms | 10⁻² | Conversational Voice |
| **2** | GBR | 40 | 150 ms | 10⁻³ | Conversational Video |
| **3** | GBR | 30 | 50 ms | 10⁻³ | Gaming, AR/VR |
| **4** | GBR | 50 | 300 ms | 10⁻⁶ | Industrial control |
| **5** | Non-GBR | 10 | 100 ms | 10⁻⁶ | IMS Signaling |
| **6** | Non-GBR | 60 | 300 ms | 10⁻⁶ | Video streaming (buffered) |
| **7** | Non-GBR | 70 | 100 ms | 10⁻³ | Voice, gaming |
| **8** | Non-GBR | 80 | 300 ms | 10⁻⁶ | Default bearer |
| **9** | Non-GBR | 90 | 300 ms | 10⁻⁶ | Best effort |

### 10.5 IoT & Low-Power Wide-Area Networks (LPWAN)

| Protocol | Spectrum | Range | Data Rate | Battery Life | Topology | Standard |
|----------|----------|-------|-----------|--------------|----------|----------|
| **LoRaWAN** | ISM (868/915 MHz) | 2-15 km | 0.3-50 kbps | 10+ years | Star | LoRa Alliance |
| **Sigfox** | ISM (868/915 MHz) | 10-50 km | 100 bps | 10+ years | Star | Proprietary |
| **NB-IoT** | Licensed (LTE guard bands) | Cell | <250 kbps | 10+ years | Star | 3GPP Rel 13 |
| **LTE-M** (Cat-M1) | Licensed (LTE) | Cell | ~1 Mbps | 5-10 years | Star | 3GPP Rel 13 |
| **5G NR-RedCap** | Licensed (5G) | Cell | ~100 Mbps | 5+ years | Star | 3GPP Rel 17 |

#### Short-Range IoT
| Protocol | Standard | Range | Data Rate | Topology | Use Case |
|----------|----------|-------|-----------|----------|----------|
| **Zigbee** | 802.15.4 | 10-100m | 250 kbps | Mesh | Home automation |
| **Thread** | 802.15.4 | 10-100m | 250 kbps | Mesh | Matter, home |
| **Bluetooth LE** | 802.15.1 | 10-100m | 1-2 Mbps | Star/Mesh | Wearables, beacons |
| **Matter** | IP-based | 10-100m | — | Mesh (Thread) | Unified smart home |
| **Wi-Fi HaLow** | 802.11ah | 1 km | 150 kbps-40 Mbps | Star | IoT, sensors |

### 10.6 Satellite Networks

| Orbit | Altitude | Latency | Coverage | Constellations |
|-------|----------|---------|----------|----------------|
| **GEO** | 35,786 km | ~500 ms | 1/3 Earth per sat | Inmarsat, Intelsat, ViaSat |
| **MEO** | 8,000-20,000 km | ~100-150 ms | Regional | O3b (SES), GPS, Galileo |
| **LEO** | 300-2,000 km | **20-50 ms** | Global (constellation) | Starlink, OneWeb, Kuiper, Telesat |

**LEO Advantages**: Low latency, high throughput, global coverage
**Challenges**: Handover (satellite-to-satellite, satellite-to-ground), Doppler, link budget, debris

**Starlink Architecture**:
- **User Terminal** (phased array) ↔ **Satellite** (laser inter-satellite links) ↔ **Ground Station** (PoP) ↔ Internet
- **ISL** (Inter-Satellite Links): Optical (laser) mesh in space

### 10.7 Mobility Management

#### Wi-Fi Roaming
| Method | Description | Speed |
|--------|-------------|-------|
| **Standard** | Scan → Auth → Assoc | 100-500 ms |
| **802.11r** (FT) | Fast BSS Transition (pre-auth) | 20-50 ms |
| **802.11k** | Radio Resource Measurement (neighbor report) | Scan assist |
| **802.11v** | BSS Transition Management (network-assisted) | Load balancing |

#### Cellular Handover
| Type | 4G | 5G |
|------|-----|-----|
| **Intra-eNB/gNB** | X2 (eNB-eNB) | Xn (gNB-gNB) |
| **Inter-eNB/gNB** | S1 (via MME) | N2 (via AMF) |
| **Inter-RAT** | LTE↔3G, LTE↔Wi-Fi | 5G↔LTE, 5G↔Wi-Fi |
| **Make-before-break** | Yes (typically) | Yes (DU/CU split enables) |

**5G DU/CU Split**: Centralized Unit (CU) + Distributed Unit (DU) → flexible handover

### 10.8 Wireless Network Design

#### Site Survey Process
```
1. Requirements gathering (coverage, capacity, applications)
2. Predictive modeling (Ekahau, iBwave, AirMagnet)
3. AP placement (height, orientation, channel plan)
4. Validation survey (post-install)
5. Ongoing monitoring (WLAN controller, RRM)
```

#### Capacity Planning
```
Total Throughput = Σ (Client Count × Per-Client Throughput)
Per-Client Throughput ≈ PHY Rate × 0.5 (MAC overhead) × Airtime Fairness
Airtime = Frame Size / PHY Rate + Overhead (DIFS, SIFS, ACK, Backoff)
```

#### Channel Planning (2.4 GHz)
```
Channels 1, 6, 11 (non-overlapping 20 MHz)
Avoid: 40 MHz in 2.4 GHz (only 2 non-overlapping)
```

#### Channel Planning (5/6 GHz)
```
5 GHz: 25 non-overlapping 20 MHz channels (UNII-1,2a,2c,3,4)
6 GHz: 59 non-overlapping 20 MHz channels (U-NII-5 to 8)
DFS channels: Radar detection required (UNII-2a, 2c)
```

### 10.9 Coexistence & Interference Management

| Scenario | Challenge | Solution |
|----------|-----------|----------|
| **Wi-Fi + Bluetooth** | 2.4 GHz overlap | AFH (Bluetooth), Coexistence signaling |
| **Wi-Fi + Zigbee/Thread** | 2.4 GHz overlap | Channel separation (Ch 15-26 for Zigbee) |
| **Wi-Fi + LTE-U/LAA/License-Exempt 5G** | 5 GHz unlicensed | Listen-Before-Talk (LBT), duty cycle |
| **5G mmWave + Weather** | Rain fade (oxygen @ 60 GHz) | Link budget margin, lower MCS |
| **Satellite + Terrestrial** | Spectrum sharing | ITU coordination, dynamic spectrum |

### 10.10 Common Misconceptions
| Misconception | Reality |
|---------------|---------|
| "5G is just faster 4G" | New core (SBA), new radio (NR), slicing, URLLC, mMTC |
| "mmWave 5G works indoors" | Poor penetration; needs indoor small cells / repeaters |
| "Wi-Fi 6E = Wi-Fi 6 + 6 GHz" | Also requires WPA3, TWT, HE PHY — not just spectrum |
| "LoRaWAN is good for firmware updates" | 50 kbps max, duty cycle limited — use for telemetry |
| "More APs = better Wi-Fi" | Co-channel interference, client stickiness — need design |
| "Beamforming = magic range extension" | Improves SNR, not physics; limited by EIRP regulations |

---

## 📖 Key Standards & Specifications

| Standard | Title | Relevance |
|----------|-------|-----------|
| [IEEE 802.11](https://standards.ieee.org/ieee/802.11/) | Wi-Fi | PHY/MAC all generations |
| [3GPP TS 38.211](https://www.3gpp.org/) | NR Physical Channels | 5G NR PHY |
| [3GPP TS 38.300](https://www.3gpp.org/) | NR Overall Description | 5G architecture |
| [3GPP TS 23.501](https://www.3gpp.org/) | 5G System Architecture | Core network, SBA |
| [3GPP TS 36.300](https://www.3gpp.org/) | LTE Architecture | 4G reference |
| [LoRaWAN Spec](https://lora-alliance.org/) | LoRaWAN 1.0.4 | LPWAN |
| [Matter Spec](https://csa-iot.org/) | Matter 1.2+ | Unified IoT |

---

## 🧪 Hands-On Exercises

### Exercise 1: Wi-Fi Site Survey Analysis
```bash
# Linux: iwlist, nmcli, wavemon
sudo iwlist wlan0 scan | grep -E "(Cell|Channel|Frequency|Signal|Quality|ESSID)"
# Use: Wireshark (802.11 radiotap), Ekahau, NetSpot for visualization
# Identify: Co-channel interference, channel overlap, signal strength
```

### Exercise 2: 5G NR Numerology Calculator
```python
def nr_slot_duration(mu):
    """Slot duration in ms for numerology mu"""
    return 1 / (2 ** mu)

def nr_symbols_per_slot():
    return 14  # Normal CP

def nr_subcarrier_spacing(mu):
    return 15 * (2 ** mu)  # kHz

for mu in range(5):
    print(f"μ={mu}: SCS={nr_subcarrier_spacing(mu)} kHz, Slot={nr_slot_duration(mu)} ms")
```

### Exercise 3: Cellular Handover Trace
```bash
# Android: *#*#4636#*#* → Phone Information → Cell Info
# Or: Network Cell Info Lite app
# Capture: Serving cell, neighbors, RSRP/RSRQ, handover events
# Analyze: Handover trigger (A3 event), latency, success/failure
```

### Exercise 4: Link Budget for LoRaWAN
```
Tx Power: +14 dBm (EU) / +20 dBm (US)
Tx Antenna: +2 dBi
Path Loss: 128 dB (5 km, 868 MHz, suburban)
Rx Antenna: +2 dBi
Cable Loss: -2 dB
Rx Sensitivity: -137 dBm (SF12, 125 kHz)
Margin = 14 + 2 - 128 + 2 - 2 - (-137) = 25 dB ✓
```

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| *802.11ax: Wi-Fi 6* (Khorov et al.) | Paper | OFDMA, BSS coloring |
| *5G NR: The Next Generation Wireless Access Technology* (Dahlman et al.) | Book | 5G comprehensive |
| *Fundamentals of Wireless Communication* (Tse & Viswanath) | Textbook | Wireless physics, MIMO, capacity |
| *LoRaWAN Academy* | Course | LoRaWAN deep dive |

---

## ✅ Module Completion Checklist

- [ ] Can calculate link budget for Wi-Fi, cellular, LoRaWAN
- [ ] Can explain OFDMA, MU-MIMO, MLO in Wi-Fi 6/7
- [ ] Can describe 5G NR numerology, BWP, flexible slots
- [ ] Can map 5G core functions (AMF, SMF, UPF, PCF, NRF)
- [ ] Can compare LoRaWAN, NB-IoT, LTE-M, RedCap for IoT use case
- [ ] Can design Wi-Fi channel plan for 2.4/5/6 GHz
- [ ] Can explain LEO vs GEO satellite trade-offs
- [ ] Completed all four hands-on exercises

---

## 🔗 Navigation

| Previous | Next |
|----------|------|
| [Module 09: Network Security](../09-network-security/README.md) | [Module 11: Network Devices & Infrastructure](../11-network-devices-and-infrastructure/README.md) |

---

## 🔗 Cross-References

| Topic | Related Modules | Connection |
|-------|----------------|------------|
| Wireless Fundamentals (Propagation, MIMO, Beamforming) | [Module 03](../03-physical-layer/README.md#0342-radio-waves), [Module 04](../04-data-link-layer/README.md#0429-channelization), [Module 16](../16-advanced-networking/README.md#11-time-sensitive-networking) | RF physics → MAC channelization → TSN wireless |
| Wi-Fi Evolution (802.11 a/b/g/n/ac/ax/be) | [Module 04](../04-data-link-layer/README.md#0440-wi-fi-mac-fundamentals), [Module 09](../09-network-security/README.md#093-network-access-control) | MAC fundamentals → WPA3-Enterprise/802.1X |
| Wi-Fi Security (WEP/WPA/WPA2/WPA3) | [Module 09](../09-network-security/README.md#092-cryptography-foundations), [Module 04](../04-data-link-layer/README.md#0427-csmaca) | Crypto foundations → CSMA/CA with encryption |
| Cellular Architecture (2G→5G) | [Module 05](../05-network-layer/README.md#0512-apipa), [Module 06](../06-routing/README.md#0620-bgp), [Module 14](../14-virtualization-and-cloud-networking/README.md#144-cloud-provider-networking) | Mobile IP → BGP in mobile core → Cloud 5G |
| 5G Deep Dive (Network Slicing, MEC, URLLC) | [Module 16](../16-advanced-networking/README.md#11-time-sensitive-networking), [Module 14](../14-virtualization-and-cloud-networking/README.md#145-service-mesh) | TSN/DetNet for URLLC → Service mesh at edge |
| Mobile IP & Roaming | [Module 05](../05-network-layer/README.md#0534-ip-forwarding), [Module 07](../07-transport-layer/README.md#0735-quic) | IP forwarding → QUIC connection migration |
| Satellite Networks (GEO/MEO/LEO) | [Module 03](../03-physical-layer/README.md#0345-satellite-communication), [Module 17](../17-emerging-networking/README.md#172-interplanetary-networking) | Satellite PHY → Interplanetary DTN |
| IoT Wireless (LoRaWAN, Zigbee, Thread, Matter) | [Module 04](../04-data-link-layer/README.md#0429-channelization), [Module 09](../09-network-security/README.md#097-zero-trust-architecture) | LPWAN MAC → Zero Trust for IoT |
| Bluetooth & BLE | [Module 04](../04-data-link-layer/README.md#0429-channelization), [Module 17](../17-emerging-networking/README.md#175-neuromorphic--brain-computer-interfaces) | Short-range MAC → Neural interfaces |
| Vehicular Networks (V2X) | [Module 16](../16-advanced-networking/README.md#11-time-sensitive-networking), [Module 12](../12-network-performance/README.md#126-data-center-network-performance) | TSN for V2X → Low-latency performance |

---



> **"Wireless is the only network where the medium is shared by default, the physics is unforgiving, and the users are mobile. Master it, and you master the hardest layer."**

*Next: We explore Network Devices & Infrastructure — the switches, routers, firewalls, load balancers, and cables that physically realize the network.*