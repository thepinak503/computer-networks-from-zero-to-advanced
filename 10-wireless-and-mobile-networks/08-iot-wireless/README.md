# 10.8 IoT Wireless: LoRaWAN, Zigbee, Thread, Matter

> **"IoT doesn't need the fastest network. It needs the *right* network: range, battery life, cost, and interoperability."**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [10.7 Satellite Networks](../07-satellite-networks/README.md) | [Module 10: Wireless & Mobile Networks](../README.md) | [10.9 Bluetooth & BLE](../09-bluetooth-ble/README.md) |

---

## 🎯 Learning Objectives

- [ ] Classify IoT wireless: WPAN, LPWAN, Cellular IoT — range, rate, power, topology
- [ ] Detail LoRaWAN: chirp spread spectrum, classes A/B/C, ADR, gateway architecture
- [ ] Explain Zigbee: 802.15.4, mesh routing (AODVjr), clusters, endpoints, Green Power
- [ ] Describe Thread: 6LoWPAN, IPv6, mesh, border router, commissioning, Matter over Thread
- [ ] Understand Matter: unified application layer, Bluetooth commissioning, Wi-Fi/Thread/Ethernet transports
- [ ] Compare cellular IoT: NB-IoT, LTE-M, NR RedCap — coverage, mobility, VoLTE, IP
- [ ] Analyze protocol stacks: PHY/MAC → Network → Transport → Application
- [ ] Evaluate security: device identity, encryption, key management, OTA updates

---

## 📖 Core Concepts

### IoT Wireless Landscape

```mermaid
graph TD
    subgraph WPAN[WPAN: Short Range < 100m]
        BT[Bluetooth/BLE<br/>2 Mbps, 10-100m<br/>Personal, Audio, Beacons]
        ZB[Zigbee<br/>250 kbps, 10-100m<br/>Home Automation, Mesh]
        TH[Thread<br/>250 kbps, 10-100m<br/>IP Mesh, Matter]
        MW[Matter over Wi-Fi<br/>High BW, AC Power]
    end

    subgraph LPWAN[LPWAN: Long Range 1-50 km]
        LW[LoRaWAN<br/>0.3-50 kbps, 2-15 km<br/>Private/Public, Star]
        SI[Sigfox<br/>100 bps, 10-50 km<br/>Ultra-narrowband]
        MI[MIOTY<br/>Telegram splitting, 512 bps]
        WI[Weightless<br/>Narrowband, TVWS]
    end

    subgraph CellIoT[Cellular IoT: Licensed, Ubiquitous]
        NB[NB-IoT<br/>200 kbps, 15+ km<br/>Static, Deep Coverage]
        LM[LTE-M<br/>1 Mbps, 10+ km<br/>Mobility, VoLTE]
        RC[NR RedCap<br/>150 Mbps, 5+ km<br/>Wearables, Industrial]
    end

    style WPAN fill:#e3f2fd
    style LPWAN fill:#e8f5e9
    style CellIoT fill:#fff3e0
```

| Technology | Range | Data Rate | Topology | Power | Spectrum | Best For |
|------------|-------|-----------|----------|-------|----------|----------|
| **BLE** | 10-100m | 1-2 Mbps | Star/Mesh | Very Low | 2.4 GHz | Beacons, wearables, phones |
| **Zigbee** | 10-100m | 250 kbps | Mesh | Low | 2.4/915/868 MHz | Home automation, sensors |
| **Thread** | 10-100m | 250 kbps | IP Mesh | Low | 2.4 GHz | Matter, home/building |
| **Matter/Wi-Fi** | 50m | >100 Mbps | Star | High (AC) | 2.4/5/6 GHz | Cameras, appliances |
| **LoRaWAN** | 2-15 km | 0.3-50 kbps | Star | Very Low | Sub-GHz (unlicensed) | City-wide sensors, agriculture |
| **Sigfox** | 10-50 km | 100 bps | Star | Ultra Low | Sub-GHz | Ultra-low rate, infrequent |
| **NB-IoT** | 15+ km | 200 kbps | Star | Low | Licensed (LTE guard band) | Meters, static sensors |
| **LTE-M** | 10+ km | 1 Mbps | Star | Low | Licensed (LTE) | Trackers, voice, mobility |
| **NR RedCap** | 5+ km | 150 Mbps | Star | Medium | Licensed (5G) | Wearables, video, industrial |

---

### LoRaWAN

```mermaid
graph TD
    subgraph PHY[LoRa PHY: Chirp Spread Spectrum (CSS)]
        P1[Chirp: Frequency increases/decreases over time]
        P2[Spreading Factor (SF7-SF12): Chips/symbol = 2^SF]
        P3[Bandwidth: 125/250/500 kHz]
        P4[Data Rate: SF7=5.5 kbps → SF12=0.3 kbps]
        P5[Processing Gain: ~SF × 3 dB]
        P6[Orthogonal SFs: Simultaneous demodulation]
    end

    subgraph MAC[LoRaWAN MAC (LoRa Alliance)]
        M1[Class A: Bidirectional, Lowest Power<br/>RX windows after TX (1s, 2s)]
        M2[Class B: Scheduled RX Slots<br/>Beacon sync, Multicast]
        M3[Class C: Continuous RX<br/>Lowest Latency, High Power]
        M4[ADR: Adaptive Data Rate<br/>Server controls SF/BW/Power]
        M5[Channel Plan: Region-specific (EU868, US915, AS923, etc.)]
    end

    subgraph Arch[Network Architecture]
        A1[End Device] -->|LoRa| A2[Gateway (Concentrator)]
        A2 -->|IP Backhaul| A3[Network Server]
        A3 --> A4[Application Server]
        A3 --> A5[Join Server]
    end

    PHY --> MAC
    MAC --> Arch
    style PHY fill:#e3f2fd
    style MAC fill:#e8f5e9
    style Arch fill:#fff3e0
```

#### LoRaWAN Classes

| Class | Downlink Availability | Power Consumption | Use Case |
|-------|----------------------|-------------------|----------|
| **Class A** | 2 short windows after uplink | **Lowest** | Sensors, meters (90% of devices) |
| **Class B** | Scheduled ping slots (beacon) | Medium | Actuators, firmware updates |
| **Class C** | Continuous (except TX) | Highest | Controllers, streetlights (mains) |

#### LoRaWAN Security

```
AppKey (128-bit, root) → Join Procedure → AppSKey + NwkSKey

Join Procedure (OTAA):
1. Device → Join Server: Join Request (DevEUI, AppEUI, DevNonce, MIC)
2. Join Server → NS/AS: Join Accept (AppNonce, NetID, CFList, MIC)
3. Device derives: NwkSKey, AppSKey from AppKey + nonces

Session Keys:
- NwkSKey: Network layer (MIC, encryption for MAC commands)
- AppSKey: Application layer (end-to-end payload encryption)
```

---

### Zigbee (IEEE 802.15.4 + Zigbee Alliance)

```mermaid
graph TD
    subgraph Zigbee_Stack[Zigbee Protocol Stack]
        APP[Application Layer<br/>ZCL: Clusters, Attributes, Commands]
        APS[APS: Application Support<br/>Binding, Addressing, Security]
        NWK[NWK: Network Layer<br/>Mesh Routing (AODVjr), Addressing]
        MAC[MAC: IEEE 802.15.4<br/>CSMA/CA, ACK, GTS]
        PHY[PHY: IEEE 802.15.4<br/>O-QPSK, 250 kbps @ 2.4 GHz]
    end

    subgraph Device_Types[Device Types]
        COORD[Coordinator<br/>Forms network, Trust Center]
        ROUTER[Router<br/>Relays packets, Mains powered]
        END[End Device<br/>Sleepy, Battery powered]
    end

    subgraph Security[Zigbee Security]
        S1[Network Key: Broadcast encryption]
        S2[Link Key: Unicast (Trust Center or Install Code)]
        S3[Frame Counter: Replay protection]
        S4[Green Power: Battery-less switches]
    end

    Zigbee_Stack --> Device_Types
    Device_Types --> Security
    style Zigbee_Stack fill:#e3f2fd
    style Device_Types fill:#e8f5e9
    style Security fill:#fff3e0
```

#### Zigbee Cluster Library (ZCL)

| Cluster ID | Cluster Name | Purpose |
|------------|--------------|---------|
| 0x0000 | Basic | Device info, reset |
| 0x0001 | Power Configuration | Battery, mains |
| 0x0003 | Identify | Blink LED, commissioning |
| 0x0004 | Groups | Group messaging |
| 0x0005 | Scenes | Scene storage/recall |
| 0x0006 | On/Off | Switch control |
| 0x0008 | Level Control | Dimmer |
| 0x0101 | Door Lock | Smart lock |
| 0x0201 | Thermostat | HVAC control |
| 0x0400 | IAS Zone | Security sensors |
| 0x0402 | IAS ACE | Ancillary control |
| 0x0403 | IAS WD | Warning device |
| 0x0405 | IAS BAC | BACnet gateway |
| 0x0702 | Metering | Utility metering |

---

### Thread (Google/Nest → Thread Group)

```mermaid
graph TD
    subgraph Thread_Stack[Thread Protocol Stack]
        APP[Application Layer<br/>Matter, Dotdot, Custom]
        COAP[CoAP + DTLS<br/>Constrained Application Protocol]
        UDP[UDP / 6LoWPAN<br/>Header Compression (IPHC)]
        IPV6[IPv6<br/>Mesh Addressing (RLOC, ML-EID)]
        MLE[MLE: Mesh Link Establishment<br/>Link Metrics, Parent Selection]
        WPAN[6LoWPAN: IEEE 802.15.4<br/>Fragmentation, Mesh Header]
        MAC[MAC: IEEE 802.15.4]
        PHY[PHY: IEEE 802.15.4]
    end

    subgraph Key_Concepts[Key Thread Concepts]
        KC1[RLOC: Routing Locator (mesh-local)]
        KC2[ML-EID: Mesh-Local EID (stable)]
        KC3[Leader: Partition management, router IDs]
        KC4[Border Router: Thread ↔ IP Network]
        KC5[Commissioning: PSKc, DTLS, Thread Network Data]
        KC6[Anycast: Service discovery (SRP/DNS-SD)]
    end

    subgraph Thread_vs_Zigbee[Thread vs Zigbee]
        TVS1[IPv6 Native vs Proprietary NWK]
        TVS2[No Coordinator vs Coordinator Required]
        TVS3[Border Router vs Gateway]
        TVS4[Standard CoAP/DTLS vs ZCL/APS]
        TVS5[Matter Native vs Bridge Required]
    end

    Thread_Stack --> Key_Concepts
    Key_Concepts --> Thread_vs_Zigbee
    style Thread_Stack fill:#e3f2fd
    style Key_Concepts fill:#e8f5e9
    style Thread_vs_Zigbee fill:#fff3e0
```

#### Thread Network Data

```
Network Data (distributed via MLE):
- Network ID (8 bytes)
- Extended PAN ID (8 bytes)
- Mesh Prefix (FD00::/8 + 40-bit random)
- Channel (11-26)
- PAN ID (16-bit)
- Active Timestamp
- Pending Timestamp
- Router ID Assignments
- Border Router Info (PREF, Route)
- Service Data (SRP)
```

---

### Matter (formerly CHIP) — Connected Home over IP

```mermaid
graph TD
    subgraph Matter_Arch[Matter Architecture]
        APP[Application Layer<br/>Device Types, Clusters, Attributes, Commands]
        INT[Interaction Model<br/>Read/Write/Invoke, Subscribe, Events]
        SEC[Security: PASE/CASE/Group Keys<br/>PASE: Commissioning, CASE: Operational]
        MSG[Message Layer<br/>Reliable/Unreliable, Sessions]
        TRANS[Transport Layer]
        TRANS --> WIFI[Wi-Fi (TCP/UDP)]
        TRANS --> THREAD[Thread (CoAP/UDP)]
        TRANS --> ETH[Ethernet (TCP/UDP)]
        TRANS --> BLE[BLE (Commissioning only)]
    end

    subgraph Matter_Device_Types[Device Types (Examples)]
        DT1[On/Off Light]
        DT2[Dimmable Light]
        DT3[Color Temperature Light]
        DT4[Extended Color Light]
        DT5[On/Off Plug-in Unit]
        DT6[Door Lock]
        DT7[Thermostat]
        DT8[Window Covering]
        DT9[Temperature Sensor]
        DT10[Humidity Sensor]
        DT11[Occupancy Sensor]
        DT12[TV, Bridge, Controller, OTA Provider]
    end

    subgraph Commissioning[Matter Commissioning]
        C1[BLE: Device Discovery + PASE Session]
        C2[User: Scan QR / Manual Code]
        C3[Controller: Generate Operational Cert]
        C4[Thread: Thread Credentials + CASE]
        C5[Wi-Fi: Wi-Fi Credentials + CASE]
        C6[Result: Device on IP Network, Matter Ready]
    end

    Matter_Arch --> Matter_Device_Types
    Matter_Device_Types --> Commissioning
    style Matter_Arch fill:#e3f2fd
    style Matter_Device_Types fill:#e8f5e9
    style Commissioning fill:#fff3e0
```

#### Matter Security Model

```
1. PASE (Password-Authenticated Session Establishment)
   - Commissioning: QR code / Manual pairing code (128-bit entropy)
   - Derives session keys for commissioning

2. CASE (Certificate-Authenticated Session Establishment)
   - Operational: Device Attestation Cert (DAC) + PAI + Root
   - Mutual authentication, session keys for operational traffic

3. Group Keys
   - Group messaging (multicast)
   - Derived from Group Key Set (GKS)

4. Device Attestation
   - DAC: Per-device cert (manufacturer)
   - PAI: Product Attestation Intermediate
   - Root: Matter Root CA (DCL - Distributed Compliance Ledger)
```

---

### Cellular IoT: NB-IoT, LTE-M, NR RedCap

```mermaid
graph TD
    subgraph NB_IoT[NB-IoT (Cat-NB1/NB2)]
        N1[Bandwidth: 180 kHz (1 PRB)]
        N2[Duplex: Half-duplex (HD-FDD)]
        N3[Modulation: BPSK/QPSK (DL), BPSK (UL)]
        N4[Peak Rate: 26 kbps DL / 66 kbps UL (NB1)<br/>127 kbps DL / 158 kbps UL (NB2)]
        N5[Coverage: +20 dB vs LTE (repetition)]
        N6[Mobility: Cell reselection only (no HO)]
        N7[Latency: 1.6-10 s]
        N8[Power: PSM, eDRX (PTW up to 40 min)]
        N9[Deployment: In-band, Guard-band, Standalone]
    end

    subgraph LTE_M[LTE-M (Cat-M1/M2)]
        M1[Bandwidth: 1.4 MHz (6 PRB)]
        M2[Duplex: Full-duplex (FD-FDD) / HD-FDD]
        M3[Modulation: QPSK/16QAM (DL), BPSK/QPSK (UL)]
        M4[Peak Rate: 1 Mbps DL/UL (M1)<br/>4 Mbps DL / 7 Mbps UL (M2)]
        M5[Coverage: +15 dB vs LTE]
        M6[Mobility: Full HO, Connected mode]
        M7[Voice: VoLTE supported]
        M8[Latency: 10-50 ms]
        M9[Power: PSM, eDRX]
    end

    subgraph NR_RedCap[NR RedCap (Rel-17/18)]
        R1[Bandwidth: 20 MHz (max), 1-2 Tx Ant]
        R2[Modulation: 64/256 QAM DL, 16/64 QAM UL]
        R3[Peak Rate: 150 Mbps DL / 50 Mbps UL]
        R4[Coverage: Similar to LTE-M]
        R5[Mobility: Full NR HO, CA, MIMO (limited)]
        R6[Voice: VoNR supported]
        R7[Latency: < 10 ms]
        R8[Power: eDRX, WUS, BWP adaptation]
        R9[Use Cases: Wearables, Industrial Sensors, Video]
    end

    style NB_IoT fill:#e3f2fd
    style LTE_M fill:#e8f5e9
    style NR_RedCap fill:#fff3e0
```

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Wireless Fundamentals** | [10.1](../01-wireless-fundamentals/README.md) | Sub-GHz propagation, link budget, CSS |
| **Application Layer** | [Module 08](../08-application-layer/README.md) | MQTT, CoAP, HTTP over IoT transports |
| **Bluetooth & BLE** | [10.9](../09-bluetooth-ble/README.md) | BLE commissioning for Matter, beacons |
| **Cellular Architecture** | [10.4](../04-cellular-architecture/README.md) | NB-IoT/LTE-M/RedCap in 4G/5G RAN/Core |
| **5G Deep Dive** | [10.5](../05-5g-deep-dive/README.md) | NR RedCap, mMTC, URLLC for industrial |
| **Nanoscale** | [Module 17](../17-emerging-networking/README.md) | Molecular comm, future IoT |

---

## 🧪 Hands-On: LoRaWAN with ChirpStack

```bash
# Deploy ChirpStack (open-source LoRaWAN Network Server)
git clone https://github.com/chirpstack/chirpstack-docker
cd chirpstack-docker
docker-compose up -d

# Access WebUI: http://localhost:8080 (admin/admin)
# Configure: Gateway Bridge → Network Server → Application Server

# Register Gateway (e.g., RAK2245, Kerlink, custom SX1301/02/03)
# Gateway Bridge: MQTT or UDP packet forwarder

# Register Device (OTAA)
# DevEUI, AppEUI, AppKey → Join → Get DevAddr, NwkSKey, AppSKey

# Send Uplink (Python)
import paho.mqtt.client as mqtt
import json, base64

client = mqtt.Client()
client.connect("localhost", 1883)
payload = {"bytes": base64.b64encode(b"Hello LoRaWAN").decode()}
client.publish("application/1/device/0000000000000001/event/up", json.dumps(payload))
```

---

## 📋 Summary Checklist

- [ ] **Categories**: WPAN (BLE, Zigbee, Thread), LPWAN (LoRaWAN, Sigfox), Cellular IoT (NB-IoT, LTE-M, RedCap)
- [ ] **LoRaWAN**: CSS PHY, SF7-12, Classes A/B/C, ADR, OTAA/ABP, AppSKey/NwkSKey
- [ ] **Zigbee**: 802.15.4, mesh (AODVjr), ZCL clusters, Coordinator/Router/End Device
- [ ] **Thread**: IPv6/6LoWPAN, MLE, Border Router, SRP/DNS-SD, Matter native
- [ ] **Matter**: Unified app layer, Wi-Fi/Thread/Ethernet transports, BLE commissioning, PASE/CASE
- [ ] **Cellular IoT**: NB-IoT (static, deep coverage), LTE-M (mobility, VoLTE), RedCap (5G, mid-tier)
- [ ] **Security**: Device identity (DAC), encryption, key rotation, OTA, DCL

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| [LoRaWAN Spec 1.0.4/1.1](https://lora-alliance.org/resource-hub/lorawan-specification/) | Spec | PHY, MAC, Regional Parameters |
| [Zigbee Spec](https://zigbeealliance.org/solution/zigbee/) | Spec | 802.15.4, NWK, APS, ZCL |
| [Thread Spec 1.3](https://threadgroup.org/specification/) | Spec | 6LoWPAN, MLE, Commissioning |
| [Matter Spec 1.2](https://csa-iot.org/all-solutions/matter/specification/) | Spec | Data Model, Interaction, Security |
| [3GPP TS 36.331](https://www.3gpp.org/ftp/Specs/latest/Rel-18/36_series/) | Spec | LTE RRC (NB-IoT, LTE-M) |
| [3GPP TS 38.331](https://www.3gpp.org/ftp/Specs/latest/Rel-18/38_series/) | Spec | NR RRC (RedCap) |

---

> **"Matter finally solves the 'which hub?' problem. Thread gives it the mesh. Wi-Fi gives it bandwidth. BLE gives it the front door."** — *Next: [Bluetooth & BLE](../09-bluetooth-ble/README.md)*