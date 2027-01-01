# 10.10 Vehicular Networks (V2X)

> **"Cars are becoming data centers on wheels. V2X is the nervous system connecting them to everything."**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [10.9 Bluetooth & BLE](../09-bluetooth-ble/README.md) | [Module 10: Wireless & Mobile Networks](../README.md) | [10.11 Wireless Planning & Optimization](../11-wireless-planning-optimization/README.md) |

---

## 🎯 Learning Objectives

- [ ] Define V2X: V2V, V2I, V2P, V2N — use cases, requirements, message types
- [ ] Compare DSRC (802.11p/WAVE) vs C-V2X (LTE-V2X/NR-V2X): PHY, MAC, security
- [ ] Detail 802.11p/WAVE stack: WSMP, WSA, WSM, 1609.x, 802.11p PHY/MAC
- [ ] Explain C-V2X: PC5 (sidelink), Uu (network), Mode 3/4, resource allocation
- [ ] Analyze NR-V2X (Rel-16/17/18): enhanced sidelink, platooning, sensors, XR
- [ ] Understand security: PKI, certificates, pseudonyms, SCMS, misbehavior detection
- [ ] Evaluate applications: safety (BSM/CAM/DENM), efficiency, infotainment, platooning
- [ ] Compare regional mandates: US (DSRC→C-V2X), EU (C-V2X/ITS-G5), China (C-V2X)

---

## 📖 Core Concepts

### V2X Communication Types

```mermaid
graph TD
    subgraph V2V[V2V: Vehicle-to-Vehicle]
        V1[Cooperative Awareness: BSM/CAM]
        V2[Emergency Brake: DENM]
        V3[Platooning: PCF, CPM]
        V4[Sensor Sharing: CPM, SPAT/MAP]
        V5[Requirements: <10 ms, 99.99%, 300m]
    end

    subgraph V2I[V2I: Vehicle-to-Infrastructure]
        I1[Signal Phase & Timing: SPAT]
        I2[Map Data: MAP (intersection geometry)]
        I3[Road Works Warning: DENM]
        I4[Green Light Optimal Speed: GLOSA]
        I5[Parking, Tolling, Charging]
    end

    subgraph V2P[V2P: Vehicle-to-Pedestrian]
        P1[Vulnerable Road User (VRU) Awareness]
        P2[Smartphone / Wearable based]
        P3[BLE / C-V2X PC5 / Wi-Fi Aware]
        P4[Crosswalk Safety, School Zones]
    end

    subgraph V2N[V2N: Vehicle-to-Network]
        N1[Cloud Services: HD Maps, Traffic, Weather]
        N2[OEM Backend: Diagnostics, OTA, Fleet]
        N3[Edge Computing: MEC for perception]
        N4[5G: URLLC, Network Slicing, MEC]
    end

    style V2V fill:#e3f2fd
    style V2I fill:#e8f5e9
    style V2P fill:#fff3e0
    style V2N fill:#fce4ec
```

---

### DSRC / WAVE (IEEE 802.11p / 1609.x)

```mermaid
graph TD
    subgraph WAVE_Stack[WAVE Protocol Stack (IEEE 1609)]
        APP[Applications: BSM, CAM, DENM, SPAT, MAP, etc.]
        WSMP[WSMP: WAVE Short Message Protocol<br/>Lightweight, no IP, 32-bit PSID]
        WSA[WSA: WAVE Service Advertisement<br/>Channel announcement]
        IEEE1609_3[1609.3: Networking Services<br/>WSMP, IPv6/UDP, WSA]
        IEEE1609_4[1609.4: Multi-Channel Operation<br/>CCH/SCH, 50 ms sync interval]
        IEEE1609_2[1609.2: Security Services<br/>ECDSA, Certificates, Pseudonyms]
        IEEE802_11p[802.11p: PHY/MAC<br/>OCB (Outside Context BSS)]
    end

    subgraph PHY_MAC[802.11p PHY/MAC]
        PHY1[Band: 5.85-5.925 GHz (75 MHz)]
        PHY2[Channels: 1 CCH (178) + 6 SCH]
        PHY3[Modulation: OFDM (BPSK, QPSK, 16/64-QAM)]
        PHY4[Data Rates: 3-27 Mbps]
        PHY5[MAC: CSMA/CA (OCB), No Association]
        PHY6[Priority: EDCA (AC_VO, VI, BE, BK)]
    end

    WAVE_Stack --> PHY_MAC
    style WAVE_Stack fill:#e3f2fd
    style PHY_MAC fill:#e8f5e9
```

#### WAVE Channel Plan (US 5.9 GHz Band)

| Channel | Frequency | Bandwidth | Use | Priority |
|---------|-----------|-----------|-----|----------|
| **178 (CCH)** | 5.895 GHz | 10 MHz | **Control Channel** (BSM, WSA, safety) | Highest (AC_VO) |
| **172 (SCH)** | 5.865 GHz | 10 MHz | Service Channel | AC_VI |
| **174 (SCH)** | 5.875 GHz | 10 MHz | Service Channel | AC_VI |
| **176 (SCH)** | 5.885 GHz | 10 MHz | Service Channel | AC_BE |
| **180 (SCH)** | 5.905 GHz | 10 MHz | Service Channel | AC_BE |
| **182 (SCH)** | 5.915 GHz | 10 MHz | Service Channel | AC_BK |
| **184 (SCH)** | 5.925 GHz | 10 MHz | Service Channel | AC_BK |

#### 1609.4 Multi-Channel Operation

```
Sync Interval = 100 ms (two 50 ms intervals)
┌─────────────────────────────────────────────────────────────┐
│ 50 ms: CCH (Channel 178)  |  50 ms: SCH (172/174/176/180/182/184) │
│  - BSM, CAM, DENM         |  - IP data, infotainment, WSA        │
│  - WSA (announces SCH)    |  - Service-specific                  │
│  - Channel coordination   |                                        │
└─────────────────────────────────────────────────────────────┘
```

---

### C-V2X: Cellular V2X (3GPP Rel-14/15/16/17/18)

```mermaid
graph TD
    subgraph CV2X_Arch[C-V2X Architecture]
        CV1[PC5: Sidelink (Direct V2V/V2I/V2P)<br/>No network coverage needed]
        CV2[Uu: Cellular Link (V2N)<br/>Network coverage required]
        CV3[Mode 3: Scheduled by eNB/gNB<br/>Network-controlled resources]
        CV4[Mode 4: Autonomous (UE selects)<br/>Sensing-based, no network]
    end

    subgraph LTE_V2X[LTE-V2X (Rel-14/15)]
        LV1[PC5 Sidelink: PSCCH + PSSCH]
        LV2[Resource Pool: Time-Frequency]
        LV3[Mode 3: RRC → eNB schedules]
        LV4[Mode 4: Sensing → UE selects (SPS)]
        LV5[Modulation: QPSK/16QAM/64QAM]
        LV6[TTI: 1 ms (subframe)]
    end

    subgraph NR_V2X[NR-V2X (Rel-16/17/18)]
        NV1[Enhanced Sidelink: PSCCH/PSSCH redesign]
        NV2[Flexible Numerology: 15/30/60 kHz SCS]
        NV3[Mini-slots: Low latency]
        NV4[Multi-Cast/Broadcast: Group communication]
        NV5[Platooning: High reliability, low latency]
        NV6[Sensor Sharing: CPM (Collective Perception)]
        NV7[Extended Range: 1 km+]
        NV8[V2X over Uu: MEC, Network slicing]
    end

    CV2X_Arch --> LTE_V2X
    CV2X_Arch --> NR_V2X
    style CV2X_Arch fill:#e3f2fd
    style LTE_V2X fill:#e8f5e9
    style NR_V2X fill:#fff3e0
```

#### PC5 Sidelink Resource Pool (Mode 4)

```mermaid
graph LR
    subgraph Sensing[Sensing Window (1 s)]
        S1[UE measures RSSI on all RBs]
        S2[Exclude RBs above threshold]
        S3[Build candidate resource set]
    end

    subgraph Selection[Resource Selection]
        SE1[Random from candidate set]
        SE2[Semi-Persistent Scheduling (SPS)]
        SE3[Reserve for multiple packets]
        SE4[Re-evaluate after reselection timer]
    end

    subgraph Structure[Resource Pool Structure]
        ST1[Subchannels: 10/20/50/100 RBs]
        ST2[Time: Slot/Subframe pattern]
        ST3[Priority: 8 levels (PPPP)]
    end

    Sensing --> Selection
    Selection --> Structure
    style Sensing fill:#e3f2fd
    style Selection fill:#e8f5e9
    style Structure fill:#fff3e0
```

---

### Key V2X Message Types

```mermaid
graph TD
    subgraph DSRC_Msgs[DSRC/WAVE Messages (SAE J2735 / ETSI ITS-G5)]
        D1[BSM: Basic Safety Message (10 Hz)<br/>Position, speed, heading, accel, size]
        D2[CAM: Cooperative Awareness Message (ETSI)<br/>Similar to BSM, 1-10 Hz]
        D3[DENM: Decentralized Environmental Notification<br/>Events: crash, hazard, weather]
        D4[SPAT: Signal Phase and Timing<br/>Intersection signal state, timing]
        D5[MAP: Map Data<br/>Intersection geometry, lanes, crosswalks]
        D6[WSA: WAVE Service Advertisement<br/>Service info on SCH]
    end

    subgraph CV2X_Msgs[C-V2X Messages (SAE J2735 / ETSI TS 103 301)]
        C1[BSM/CAM: Same payload, PC5 transport]
        C2[DENM: Same payload, PC5 transport]
        C3[SPAT/MAP: Same payload, PC5 transport]
        C4[CPM: Collective Perception Message<br/>Sensor data: objects, tracks, confidence]
        C5[VAM: VRU Awareness Message<br/>Pedestrian/cyclist position, intent]
        C6[MCM: Maneuver Coordination Message<br/>Platooning, lane change, merge]
        C7[PCM: Platooning Control Message]
    end

    style DSRC_Msgs fill:#e3f2fd
    style CV2X_Msgs fill:#e8f5e9
```

| Message | Rate | Size | Priority | Content |
|---------|------|------|----------|---------|
| **BSM (SAE)** | 10 Hz | ~200-400 B | High (AC_VO) | Position, speed, heading, accel, brake, size, path history |
| **CAM (ETSI)** | 1-10 Hz | ~200-500 B | High | Similar + station type, vehicle role |
| **DENM** | Event | ~300-800 B | High | Event type, position, relevance, trajectory |
| **SPAT** | 1-10 Hz | ~500 B | High | Intersection ID, movements, signal states, timing |
| **MAP** | Low | ~1-2 KB | Medium | Static geometry: lanes, stops, crosswalks |
| **CPM** | 1-10 Hz | ~1-2 KB | High | Perceived objects: ID, class, kinematics, confidence |
| **VAM** | 1-10 Hz | ~200 B | High | VRU position, speed, orientation, intent |
| **MCM/PCM** | 10-100 Hz | ~200 B | High | Platooning: gap, trajectory, control |

---

### V2X Security (IEEE 1609.2 / ETSI TS 103 097)

```mermaid
graph TD
    subgraph PKI[PKI Architecture]
        P1[Root CA: Offline, highly secure]
        P2[Intermediate CA: Regional/OEM]
        P3[Enrollment Certificate: Long-term ID (EC cert)]
        P4[Authorization Tickets: Short-term pseudonym certs]
        P5[Pseudonym Rotation: Privacy (unlinkability)]
        P6[CRL/OCSP: Revocation checking]
    end

    subgraph Message_Security[Message Security]
        M1[ECDSA Sign: Sender signs with private key]
        M2[ECDSA Verify: Receiver verifies with public key]
        M3[Certificate Chain: Cert → Intermediate → Root]
        M4[Timestamp: Freshness, replay protection]
        M5[Encryption: Optional (confidentiality)]
    end

    subgraph SCMS[Security Credential Management System (US)]
        S1[SCMS Manager: Policy, governance]
        S2[RA: Registration Authority]
        S3[ECA: Enrollment CA]
        S4[PCA: Pseudonym CA]
        S5[DCM: Device Configuration Manager]
        S6[LA: Linkage Authority (lawful intercept)]
        S7[CRL: Certificate Revocation List]
    end

    PKI --> Message_Security
    Message_Security --> SCMS
    style PKI fill:#e3f2fd
    style Message_Security fill:#e8f5e9
    style SCMS fill:#fff3e0
```

#### Certificate Lifecycle

```
1. Device Manufacturing
   → Generate key pair (ECDSA P-256)
   → Request Enrollment Cert (EC) from ECA
   → EC: Long-term identity (years), stored in HSM

2. Operational (Periodic, e.g., weekly)
   → Request Authorization Tickets (ATs) from PCA
   → AT: Pseudonym cert, short validity (hours/days)
   → Different AT for each region/context
   → Private key never leaves HSM

3. Revocation
   → Misbehavior detected → Report to SCMS
   → SCMS adds to CRL
   → Vehicles check CRL (delta CRL via V2N)
   → Compromised device: EC revoked, no new ATs
```

---

### Regional Comparison

| Region | Technology | Mandate | Spectrum | Key Standard |
|--------|------------|---------|----------|--------------|
| **USA** | DSRC → **C-V2X** | NPRM 2024: C-V2X mandate | 5.895-5.925 GHz (30 MHz C-V2X) | FCC, SAE J2735, IEEE 1609 |
| **EU** | **C-V2X / ITS-G5** | C-ITS Delegated Act | 5.875-5.925 GHz (ITS-G5) + C-V2X | ETSI TS 102 687, TS 103 301 |
| **China** | **C-V2X** | Mandatory for new cars (2024+) | 5.905-5.925 GHz (20 MHz) | GB/T, CAIC, 3GPP |
| **Japan** | **ITS-G5 (760 MHz)** | 700 MHz band | 760 MHz (9 MHz) | ARIB STD-T109 |
| **Korea** | **C-V2X / WAVE** | Pilot → Commercial | 5.9 GHz | TTA, 3GPP |

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Wireless Fundamentals** | [10.1](../01-wireless-fundamentals/README.md) | 5.9 GHz propagation, Doppler, link budget |
| **Wi-Fi Evolution** | [10.2](../02-wifi-evolution/README.md) | 802.11p derived from 802.11a, OFDM, CSMA/CA |
| **Cellular Architecture** | [10.4](../04-cellular-architecture/README.md) | C-V2X PC5/Uu, Mode 3/4, NR sidelink |
| **5G Deep Dive** | [10.5](../05-5g-deep-dive/README.md) | NR-V2X, URLLC slicing, MEC for perception |
| **Mobile IP & Roaming** | [10.6](../06-mobile-ip-roaming/README.md) | V2N handover, session continuity |
| **Security** | [Module 09](../09-network-security/README.md) | PKI, ECDSA, pseudonyms, misbehavior detection |
| **Performance** | [Module 12](../12-network-performance/README.md) | Latency, reliability, congestion in V2X |
| **6G** | [Module 17](../17-emerging-networking/README.md) | Integrated sensing & communication (ISAC) |

---

## 🧪 Hands-On: C-V2X Simulation (ns-3 / veins)

```bash
# ns-3 with LTE-V2X / NR-V2X module
git clone https://gitlab.com/nsnam/ns-3-dev.git
cd ns-3-dev
./waf configure --enable-examples --enable-tests --with-lte --with-nr
./waf build

# Run C-V2X example
./waf --run lte-v2x-example

# Veins (OMNeT++ + SUMO) for V2X simulation
# https://veins.car2x.org/
# Supports: 802.11p, LTE-V2X, NR-V2X
# Scenario: Highway, urban, platooning
```

```python
#!/usr/bin/env python3
"""Parse BSM (Basic Safety Message) from pcap"""

from scapy.all import *
import struct

def parse_bsm(data: bytes):
    """Parse SAE J2735 BSM (simplified)"""
    if len(data) < 40:
        return

    # BSM structure (UPER encoded, simplified fixed layout)
    # msgId (1) = 0x00 for BSM
    # blob1: 34 bytes (core data)
    # blob2: variable (path history, etc.)

    msg_id = data[0]
    if msg_id != 0x00:
        return

    # Core data (approximate offsets in UPER)
    # This is a simplified parser - real UPER needs ASN.1 compiler
    print(f"BSM detected, length: {len(data)} bytes")
    print(f"  Raw: {data[:50].hex()}...")

# Usage with scapy
pkts = rdpcap("v2x_capture.pcap")
for p in pkts:
    if p.haslayer(Raw):
        parse_bsm(bytes(p[Raw].load))
```

---

## 📋 Summary Checklist

- [ ] **V2X Types**: V2V (safety), V2I (efficiency), V2P (VRU), V2N (cloud/edge)
- [ ] **DSRC/WAVE**: 802.11p (OFDM, 10 MHz), 1609.x stack, CCH/SCH, WSMP/WSA, OCB
- [ ] **C-V2X**: PC5 (sidelink direct), Uu (network), Mode 3 (scheduled), Mode 4 (autonomous)
- [ ] **NR-V2X**: Rel-16/17/18, enhanced sidelink, platooning, sensor sharing, CPM/VAM/MCM
- [ ] **Messages**: BSM/CAM (10 Hz), DENM (event), SPAT/MAP (infrastructure), CPM (perception)
- [ ] **Security**: PKI, ECDSA, pseudonym certificates, SCMS, CRL, misbehavior detection
- [ ] **Regional**: US (C-V2X mandate), EU (C-V2X/ITS-G5), China (C-V2X), Japan (700 MHz)

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| [SAE J2735](https://www.sae.org/standards/content/j2735_202007/) | Standard | V2X Message Set Dictionary |
| [SAE J2945/1](https://www.sae.org/standards/content/j2945_1_202003/) | Standard | DSRC Minimum Performance |
| [ETSI TS 103 301](https://www.etsi.org/deliver/etsi_ts/103300_103399/103301/) | Spec | C-V2X PC5 Layer 2-3 |
| [3GPP TS 37.355](https://www.3gpp.org/ftp/Specs/latest/Rel-18/37_series/) | Standard | LTE/NR V2X Sidelink |
| [3GPP TS 23.285](https://www.3gpp.org/ftp/Specs/latest/Rel-18/23_series/) | Standard | V2X Architecture |
| [IEEE 1609.2](https://standards.ieee.org/ieee/1609.2/) | Standard | WAVE Security Services |
| [SCMS Design](https://www.campaignforv2x.com/scms/) | Spec | US Security Credential Management |

---

> **"V2X is the only wireless technology where a dropped packet can mean a lost life. Reliability isn't a metric — it's a moral obligation."** — *Next: [Wireless Planning & Optimization](../11-wireless-planning-optimization/README.md)*