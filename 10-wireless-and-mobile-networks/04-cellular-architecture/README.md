# 10.4 Cellular Architecture: 2G → 3G → 4G → 5G

> **"Cellular is the only network that was designed for mobility from day one. Everything else added it later."**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [10.3 Wi-Fi Security](../03-wifi-security/README.md) | [Module 10: Wireless & Mobile Networks](../README.md) | [10.5 5G Deep Dive](../05-5g-deep-dive/README.md) |

---

## 🎯 Learning Objectives

- [ ] Trace cellular evolution: 1G (analog) → 2G (digital voice) → 3G (data) → 4G (IP broadband) → 5G (service-based)
- [ ] Diagram RAN evolution: BTS/NodeB → eNodeB → gNodeB (CU/DU split)
- [ ] Explain Core Network evolution: MSC/SGSN/GGSN → MME/SGW/PGW → AMF/SMF/UPF
- [ ] Understand key interfaces: Um/Uu, Abis/Iub, A/Gb, S1, NG, X2/Xn, E1/F1
- [ ] Describe mobility management: LA/RA/TA, paging, handover (HO), SRVCC
- [ ] Compare multiple access: FDMA/TDMA (2G) → CDMA (3G) → OFDMA/SC-FDMA (4G/5G)
- [ ] Analyze spectrum: sub-1 GHz (coverage) → 1-6 GHz (capacity) → mmWave (peak)

---

## 📖 Core Concepts

### Cellular Generations Overview

```mermaid
timeline
    title Cellular Evolution: 1980s → 2020s
    1980s : 1G (Analog)
         : AMPS, NMT, TACS
         : FDMA, 30 kHz channels
         : Voice only, no security
    1991 : 2G (Digital Voice + SMS)
         : GSM (TDMA/FDMA), cdmaOne (CDMA)
         : 9.6-14.4 kbps (GPRS: 40-115 kbps)
         : SIM, authentication, encryption (A5/x)
    2001 : 3G (Mobile Data)
         : UMTS/WCDMA (FDD/TDD), CDMA2000
         : 384 kbps - 2 Mbps (HSPA+: 42 Mbps)
         : Packet-switched core, video calling
    2009 : 4G (Mobile Broadband)
         : LTE (OFDMA DL, SC-FDMA UL)
         : 100 Mbps - 1 Gbps (LTE-A: 3 Gbps)
         : All-IP core, VoLTE, carrier aggregation
    2019 : 5G (Unified Connectivity)
         : 5G NR (OFDMA, flexible numerology)
         : 10 Gbps peak, 1 ms latency, 1M devices/km²
         : Service-based architecture, network slicing
         : eMBB, URLLC, mMTC
```

### Generation Comparison

| Feature | 2G (GSM) | 3G (UMTS) | 4G (LTE) | 5G (NR) |
|---------|----------|-----------|----------|---------|
| **Multiple Access** | TDMA/FDMA | CDMA (WCDMA) | OFDMA (DL) / SC-FDMA (UL) | OFDMA (DL/UL) |
| **Channel Bandwidth** | 200 kHz | 5 MHz | 1.4 - 20 MHz (CA: 100 MHz) | 5 - 400 MHz |
| **Duplex** | FDD | FDD / TDD | FDD / TDD | **FDD / TDD (dynamic)** |
| **Peak Data Rate** | 9.6 kbps (GPRS: 115 kbps) | 2 Mbps (HSPA+: 42 Mbps) | 1 Gbps (LTE-A: 3 Gbps) | **20 Gbps DL / 10 Gbps UL** |
| **Latency** | 300-500 ms | 100-200 ms | 30-50 ms | **1-4 ms (URLLC: 0.5 ms)** |
| **Spectral Efficiency** | 0.4 bps/Hz | 1-2 bps/Hz | 5-15 bps/Hz | **30+ bps/Hz** |
| **Core Network** | Circuit + Packet (GPRS) | Circuit + Packet (PS domain) | **All-IP (EPC)** | **Service-Based (5GC)** |
| **Voice** | Circuit-switched | Circuit-switched (CS fallback) | **VoLTE (IMS)** | **VoNR (IMS)** |
| **Mobility** | Hard handover | Soft/Softer handover | **Hard handover (X2)** | **Hard + Conditional HO** |

---

### RAN Evolution

```mermaid
graph TD
    subgraph 2G[2G: GSM]
        BTS[BTS<br/>Base Transceiver Station]
        BSC[BSC<br/>Base Station Controller]
        BTS -->|Abis| BSC
        BSC -->|A| MSC
    end

    subgraph 3G[3G: UMTS]
        NodeB[Node B]
        RNC[RNC<br/>Radio Network Controller]
        NodeB -->|Iub| RNC
        RNC -->|Iu-CS| MSC
        RNC -->|Iu-PS| SGSN
    end

    subgraph 4G[4G: LTE]
        eNB[eNodeB<br/>(eNB = NodeB + RNC)]
        eNB -->|S1-MME| MME
        eNB -->|S1-U| SGW
        eNB -.->|X2| eNB2[eNodeB]
    end

    subgraph 5G[5G: NR]
        gNB[gNodeB<br/>CU + DU]
        CU[CU-CP / CU-UP<br/>Central Unit]
        DU[DU<br/>Distributed Unit]
        RU[RU<br/>Radio Unit]
        CU -->|F1-C/F1-U| DU
        DU -->|eCPRI/ORAN| RU
        CU -->|E1| CU2[CU]
        CU -->|NG-C| AMF
        CU -->|NG-U| UPF
        DU -.->|Xn| DU2[DU]
    end

    style 2G fill:#fce4ec
    style 3G fill:#fff3e0
    style 4G fill:#e3f2fd
    style 5G fill:#e8f5e9
```

| Split Option | Split Point | CU Functions | DU Functions | RU Functions | Use Case |
|--------------|-------------|--------------|--------------|--------------|----------|
| **Option 2** | No split (monolithic) | All L2/L3 | — | RF only | Legacy, simple deploy |
| **Option 7.2x** | Low PHY / High PHY | PDCP, RLC, MAC (high) | MAC (low), PHY | RF + Low PHY | **Most common (ORAN)** |
| **Option 7.3** | MAC/PHY boundary | PDCP, RLC, MAC | PHY | RF | High centralization |
| **Option 8** | RLC/PDCP | PDCP | RLC, MAC, PHY | RF | Edge cloud |

---

### Core Network Evolution

```mermaid
graph LR
    subgraph 2G_3G[2G/3G Core]
        MSC[MSC/VLR<br/>Circuit Voice]
        SGSN[SGSN<br/>Packet Data]
        GGSN[GGSN<br/>Gateway]
        HLR[HLR/AuC<br/>Subscriber DB]
        MSC -->|MAP| HLR
        SGSN -->|Gn/Gp| GGSN
    end

    subgraph 4G_EPC[4G EPC]
        MME[MME<br/>Mobility Mgmt]
        SGW[SGW<br/>User Plane Anchor]
        PGW[PGW<br/>PDN Gateway]
        HSS[HSS<br/>Subscriber DB]
        PCRF[PCRF<br/>Policy/Charging]
        MME -->|S6a| HSS
        MME -->|S11| SGW
        SGW -->|S5/S8| PGW
        PGW -->|Gx| PCRF
    end

    subgraph 5G_5GC[5G 5GC]
        AMF[AMF<br/>Access & Mobility]
        SMF[SMF<br/>Session Mgmt]
        UPF[UPF<br/>User Plane]
        AUSF[AUSF<br/>Authentication]
        UDM[UDM<br/>Unified Data Mgmt]
        PCF[PCF<br/>Policy Control]
        NSSF[NSSF<br/>Slice Selection]
        NEF[NEF<br/>Exposure]
        NRF[NRF<br/>Repository]
        AMF -->|N1/N2| gNB
        AMF -->|N8| UDM
        AMF -->|N12| AUSF
        SMF -->|N4| UPF
        SMF -->|N7| PCF
        SMF -->|N10| UDM
        PCF -->|N5| AF
    end

    style 2G_3G fill:#fce4ec
    style 4G_EPC fill:#e3f2fd
    style 5G_5GC fill:#e8f5e9
```

| 2G/3G | 4G (EPC) | 5G (5GC) | Function |
|-------|----------|----------|----------|
| MSC/VLR | MME | **AMF** | Mobility, authentication, access |
| SGSN | SGW | **UPF** | User plane anchor, forwarding |
| GGSN | PGW | **UPF** (PDU Session Anchor) | PDN gateway, IP allocation |
| HLR/HSS | HSS | **UDM** + **AUSF** | Subscriber data, authentication |
| PCRF | PCRF | **PCF** | Policy, QoS, charging |
| — | — | **SMF** | Session management, IP allocation |
| — | — | **NSSF** | Network slice selection |
| — | — | **NEF** | Northbound API exposure |
| — | — | **NRF** | Service discovery (NF registry) |

---

### Key Interfaces

```mermaid
graph TD
    UE[UE] -->|Uu (NR)| gNB[gNB]
    gNB -->|NG-C| AMF
    gNB -->|NG-U| UPF
    gNB -.->|Xn| gNB2[gNB]
    gNB -->|F1-C| CU
    gNB -->|F1-U| CU
    CU -->|E1| CU2
    DU -->|eCPRI| RU
    AMF -->|N11| SMF
    SMF -->|N4| UPF
    SMF -->|N7| PCF
    PCF -->|N5| AF[Application Function]
    AUSF -->|N12| AMF
    UDM -->|N8| AMF
    UDM -->|N10| SMF
    NRF -->|N27| All[All NFs]
```

| Interface | Connects | Protocol | Purpose |
|-----------|----------|----------|---------|
| **Uu** | UE ↔ gNB | NR RRC/PDCP/RLC/MAC/PHY | Air interface |
| **NG-C** | gNB ↔ AMF | NGAP | Control plane signaling |
| **NG-U** | gNB ↔ UPF | GTP-U | User plane tunneling |
| **Xn** | gNB ↔ gNB | XnAP | Inter-gNB handover, dual connectivity |
| **F1-C/U** | CU ↔ DU | F1AP / GTP-U | CU-DU split |
| **E1** | CU-CP ↔ CU-UP | E1AP | CU-CP/UP coordination |
| **N1** | UE ↔ AMF | NAS (5GMM/5GSM) | UE-AMF signaling |
| **N2** | gNB ↔ AMF | NGAP | RAN-AMF signaling |
| **N3** | UPF ↔ UPF / DN | GTP-U | Inter-UPF, Data Network |
| **N4** | SMF ↔ UPF | PFCP | Session control, forwarding rules |
| **N11** | AMF ↔ SMF | Nsmf | Session management |
| **N5/N6** | PCF/NEF ↔ AF | HTTP/2 | Policy, exposure |

---

### Mobility Management

```mermaid
graph TD
    subgraph 4G[4G: EPC]
        TA[Tracking Area<br/>List: TAI List]
        TAU[TAU: Tracking Area Update]
        TAU -->|Periodic| MME
        TAU -->|Movement| MME
        MME -->|Paging| eNB
        HO[Handover: X2/S1]
        HO -->|Intra-MME| X2[X2 Handover]
        HO -->|Inter-MME| S1[S1 Handover]
        SRVCC[SRVCC: LTE → 3G/2G<br/>VoLTE continuity]
    end

    subgraph 5G[5G: 5GC]
        TA5[Tracking Area<br/>TAI List + RNA]
        RU[Registration Update<br/>Periodic / Mobility / Emergency]
        RU -->|N1/N2| AMF
        AMF -->|Paging| gNB
        HO5[Handover: Xn/NG]
        HO5 -->|Intra-AMF| Xn[Xn Handover]
        HO5 -->|Inter-AMF| NG[NG Handover]
        HO5 -->|Conditional| CHO[Conditional Handover]
        DAPS[DAPS HO<br/>Dual Active Protocol Stack]
        N26[N26: 5GC ↔ EPC<br/>Interworking]
    end

    style 4G fill:#e3f2fd
    style 5G fill:#e8f5e9
```

| Procedure | 4G (LTE) | 5G (NR) |
|-----------|----------|---------|
| **Idle Mode Mobility** | Cell reselection (TA-based) | Cell reselection (TA + RNA-based) |
| **Connected Mode** | X2/S1 Handover | Xn/NG Handover, **Conditional HO**, **DAPS HO** |
| **Registration** | TAU (Tracking Area Update) | **Registration Update** (periodic, mobility, emergency) |
| **Paging** | MME → eNB (TAI list) | AMF → gNB (TAI + RNA) |
| **Inter-RAT** | SRVCC (LTE → 3G/2G voice) | **EPS Fallback** (5G → 4G voice), **RAT Fallback** |

---

### Spectrum Strategy

```mermaid
graph LR
    subgraph Low[Low Band: < 1 GHz<br/>Coverage Layer]
        L1[600/700/800/900 MHz]
        L2[Wide Area, Indoor]
        L3[10-20 MHz channels]
        L4[5G: n71, n28, n20, n8, n5]
    end

    subgraph Mid[Mid Band: 1-6 GHz<br/>Capacity Layer]
        M1[1.8/2.1/2.3/2.6/3.5 GHz]
        M2[Balance: Coverage + Capacity]
        M3[100 MHz channels]
        M4[5G: n1, n3, n41, n77, n78, n79]
    end

    subgraph High[High Band: mmWave > 24 GHz<br/>Ultra Capacity]
        H1[24/28/39/60 GHz]
        H2[Short Range, LoS, Beamforming]
        H3[400-800 MHz channels]
        H4[5G: n257, n258, n260, n261]
    end

    style Low fill:#e8f5e9
    style Mid fill:#e3f2fd
    style High fill:#fff3e0
```

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Wireless Fundamentals** | [10.1](../01-wireless-fundamentals/README.md) | Propagation, link budget, MIMO, beamforming |
| **Physical Layer** | [Module 03](../03-physical-layer/README.md) | Modulation, OFDM, channel coding |
| **Network Layer/IP** | [Module 05](../05-network-layer/README.md) | IP allocation, GTP tunneling, QoS |
| **Mobile IP & Roaming** | [10.6](../06-mobile-ip-roaming/README.md) | Home/foreign agent, GTP, PMIPv6 |
| **5G Deep Dive** | [10.5](../05-5g-deep-dive/README.md) | NR, network slicing, MEC, URLLC |
| **Internet Architecture** | [Module 15](../15-modern-internet-architecture/README.md) | Interconnect, peering, UPF ↔ DN |
| **Virtualization** | [Module 14](../14-virtualization-and-cloud-networking/README.md) | NFV, CNF, UPF on cloud |

---

## 🧪 Hands-On: 5G Core Network (Open5GS)

```bash
# Deploy Open5GS (open-source 5GC) with docker-compose
git clone https://github.com/open5gs/open5gs
cd open5gs

# Start 5GC: NRF, AMF, SMF, UPF, AUSF, UDM, PCF, NSSF, WebUI
docker-compose up -d

# Access WebUI: http://localhost:3000
# Default: admin / 1423

# Register UE (simulated with UERANSIM)
git clone https://github.com/aligungr/UERANSIM
cd UERANSIM
# Configure gNB and UE YAML files
# Run gNB: sudo ./build/nr-gnb -c config/free5gc-gnb.yaml
# Run UE:  sudo ./build/nr-ue -c config/free5gc-ue.yaml
```

---

## 📋 Summary Checklist

- [ ] **Generations**: 1G→2G→3G→4G→5G; voice→data→broadband→unified connectivity
- [ ] **RAN**: BTS/BSC → NodeB/RNC → eNodeB → gNodeB (CU/DU/RU split options)
- [ ] **Core**: MSC/SGSN/GGSN → MME/SGW/PGW → AMF/SMF/UPF + service-based (NRF, NEF, NSSF)
- [ ] **Interfaces**: Um/Uu, Abis/Iub, A/Gb, S1, X2, NG, F1, E1, N1-N27
- [ ] **Mobility**: LA/RA → TA/RNA; TAU → Registration Update; X2/S1 HO → Xn/NG HO + Conditional + DAPS
- [ ] **Spectrum**: Low (<1 GHz coverage) → Mid (1-6 GHz capacity) → High (mmWave ultra-capacity)
- [ ] **Multiple Access**: FDMA/TDMA → CDMA → OFDMA/SC-FDMA → OFDMA (flexible numerology)

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| [3GPP TS 38.300](https://www.3gpp.org/ftp/Specs/latest/Rel-18/38_series/) | Standard | NR Overall Architecture |
| [3GPP TS 23.501](https://www.3gpp.org/ftp/Specs/latest/Rel-18/23_series/) | Standard | 5G System Architecture |
| [3GPP TS 23.502](https://www.3gpp.org/ftp/Specs/latest/Rel-18/23_series/) | Standard | 5G Procedures |
| *5G NR: The Next Generation Wireless Access Technology* (Dahlman et al.) | Book | Comprehensive 5G reference |
| [ORAN Architecture](https://www.o-ran.org/specifications) | Spec | Open RAN splits, interfaces |
| [Open5GS](https://open5gs.org/) | Implementation | Open-source 4G/5G Core |

---

> **"Cellular architecture isn't just about base stations and cores — it's about *managing mobility at scale* while making the network programmable."** — *Next: [5G Deep Dive](../05-5g-deep-dive/README.md)*