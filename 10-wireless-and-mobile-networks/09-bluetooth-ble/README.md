# 10.9 Bluetooth & BLE

> **"Bluetooth was invented to replace RS-232 cables. It ended up connecting the world."** — *Jaap Haartsen, Bluetooth inventor*

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [10.8 IoT Wireless](../08-iot-wireless/README.md) | [Module 10: Wireless & Mobile Networks](../README.md) | [10.10 Vehicular Networks](../10-vehicular-networks/README.md) |

---

## 🎯 Learning Objectives

- [ ] Distinguish Bluetooth Classic (BR/EDR) vs BLE: architecture, use cases, coexistence
- [ ] Detail BLE protocol stack: PHY, LL, HCI, L2CAP, ATT, GATT, SMP, GAP
- [ ] Explain advertising: AD types, channels 37/38/39, extended advertising, periodic advertising
- [ ] Describe connection: connection events, connection parameters, PHY update, channel map update
- [ ] Understand GATT: services, characteristics, descriptors, notifications, indications
- [ ] Analyze BLE Mesh: managed flood, models, publication/subscription, provisioning
- [ ] Evaluate Direction Finding: AoA/AoD, CTE, antenna arrays, centimeter accuracy
- [ ] Compare audio: Classic (SCO/eSCO) vs LE Audio (LC3, Isochronous Channels, Broadcast Audio)

---

## 📖 Core Concepts

### Bluetooth Classic vs BLE

```mermaid
graph TD
    subgraph Classic[Bluetooth Classic (BR/EDR)]
        C1[IEEE 802.15.1]
        C2[79 channels × 1 MHz (FHSS)]
        C3[Basic Rate: 1 Mbps (GFSK)]
        C4[Enhanced Data Rate: 2/3 Mbps (π/4-DQPSK/8DPSK)]
        C5[SCO/eSCO: Synchronous audio]
        C6[ACL: Asynchronous data]
        C7[Profiles: A2DP, HFP, HSP, SPP, PAN, HID]
        C8[Power: Higher, continuous]
    end

    subgraph BLE[Bluetooth Low Energy (LE)]
        B1[IEEE 802.15.1 (separate PHY)]
        B2[40 channels × 2 MHz (3 Adv, 37 Data)]
        B3[1M PHY: 1 Mbps (GFSK, Δf=250 kHz)]
        B4[2M PHY: 2 Mbps (GFSK, Δf=500 kHz)]
        B5[Coded PHY: 125/500 kbps (S=2/8, FEC)]
        B6[Connectionless: Advertising]
        B7[Connection: Connection Events]
        B8[GATT: Attribute-based]
        B9[Power: Ultra-low, duty-cycled]
    end

    subgraph Dual[Dual Mode (BR/EDR + LE)]
        D1[Single Controller, Dual PHY]
        D2[Shared Antenna, Coexistence]
        D3[Smartphone, Laptop, Headset]
    end

    Classic --> Dual
    BLE --> Dual
    style Classic fill:#ffcdd2
    style BLE fill:#c8e6c9
    style Dual fill:#e3f2fd
```

| Feature | Bluetooth Classic (BR/EDR) | BLE |
|---------|---------------------------|-----|
| **Max Data Rate** | 3 Mbps (EDR) | 2 Mbps (2M PHY) |
| **Range** | ~100m (Class 1) | ~100-400m (Coded PHY) |
| **Latency** | ~10 ms | ~3-6 ms (connection) |
| **Topology** | Piconet (1 master, 7 slaves) | Star, Mesh, Broadcast |
| **Audio** | SCO/eSCO (CVSD, mSBC) | **LE Audio (LC3, Isochronous)** |
| **Profiles** | Fixed (A2DP, HFP, etc.) | **Flexible (GATT-based)** |
| **Power** | High (continuous) | **Ultra-low (duty cycle < 1%)** |
| **Pairing** | Legacy / SSP | **LE Secure Connections (ECDH)** |

---

### BLE Protocol Stack

```mermaid
graph TD
    subgraph Host[Host Stack]
        APP[Application]
        GAP[GAP: Generic Access Profile<br/>Roles, Procedures, Security]
        GATT[GATT: Generic Attribute Profile<br/>Services, Characteristics]
        ATT[ATT: Attribute Protocol<br/>Read/Write/Notify/Indicate]
        SMP[SMP: Security Manager Protocol<br/>Pairing, Key Distribution]
        L2CAP[L2CAP: Logical Link Control<br/>Channels, Segmentation, Flow Control]
    end

    subgraph Controller[Controller Stack]
        HCI[HCI: Host Controller Interface<br/>Commands, Events, ACL Data]
        LL[Link Layer<br/>State Machine, Packets, Encryption]
        PHY[PHY: Physical Layer<br/>1M/2M/Coded, Modulation]
    end

    APP --> GAP
    APP --> GATT
    GAP --> ATT
    GATT --> ATT
    SMP --> ATT
    ATT --> L2CAP
    L2CAP --> HCI
    HCI --> LL
    LL --> PHY

    style Host fill:#e3f2fd
    style Controller fill:#e8f5e9
```

#### Link Layer State Machine

```mermaid
stateDiagram-v2
    [*] --> Standby
    Standby --> Advertising: Advertise
    Standby --> Scanning: Scan
    Standby --> Initiating: Initiate
    Advertising --> Connection: CONNECT_IND received
    Scanning --> Initiating: SCAN_RSP / Decide
    Initiating --> Connection: CONNECT_IND sent
    Connection --> Standby: Disconnect / Timeout
    Connection --> Connection: Connection Event (periodic)
    Connection --> Connection: PHY Update / Channel Map Update
```

---

### Advertising & Discovery

```mermaid
graph TD
    subgraph Adv_Channels[Advertising Channels]
        CH37[Channel 37: 2402 MHz]
        CH38[Channel 38: 2426 MHz]
        CH39[Channel 39: 2480 MHz]
        NoteC[Chosen to avoid Wi-Fi 1, 6, 11]
    end

    subgraph Adv_Types[Advertising Event Types (Legacy)]
        ADV_IND[ADV_IND: Connectable, Scannable]
        ADV_DIRECT_IND[ADV_DIRECT_IND: Directed, Connectable]
        ADV_NONCONN_IND[ADV_NONCONN_IND: Non-connectable, Non-scannable]
        ADV_SCAN_IND[ADV_SCAN_IND: Scannable, Non-connectable]
        SCAN_RSP[SCAN_RSP: Scan Response]
    end

    subgraph Ext_Adv[Extended Advertising (5.0)]
        EA1[Primary: Ch 37/38/39 (ADV_EXT_IND)]
        EA2[Secondary: Any data channel (AUX_ADV_IND)]
        EA3[Longer payloads (up to 1650 bytes)]
        EA4[Multiple ADV sets (parallel)]
        EA5[Periodic Advertising (SYNC)]
    end

    subgraph Adv_Data[Advertising Data (AD)]
        AD1[Flags: LE Limited/General Discoverable, BR/EDR]
        AD2[Service UUIDs: 16/32/128-bit]
        AD3[Local Name: Shortened/Complete]
        AD4[TX Power Level]
        AD5[Manufacturer Specific Data]
        AD6[Service Data]
        AD7[Appearance]
        AD8[LE Bluetooth Device Address]
        AD9[LE Role]
        AD10[Periodic Advertising Sync Info]
    end

    Adv_Channels --> Adv_Types
    Adv_Types --> Ext_Adv
    Ext_Adv --> Adv_Data
    style Adv_Channels fill:#e3f2fd
    style Adv_Types fill:#e8f5e9
    style Ext_Adv fill:#fff3e0
    style Adv_Data fill:#fce4ec
```

#### Advertising Packet Format

```
Advertising Channel PDU (Legacy):
| Preamble (1) | Access Address (4) | PDU Header (2) | Adv Data (0-31) | CRC (3) |

Extended Advertising PDU:
| Preamble (1) | Access Address (4) | PDU Header (2) | Adv Header (1) | Adv Data (0-254) | CRC (3) |

Adv Data = Sequence of AD Structures:
| Length (1) | AD Type (1) | AD Data (Length-1) |
```

---

### Connection & Connection Events

```mermaid
graph TD
    subgraph Conn_Params[Connection Parameters]
        CI[Connection Interval: 7.5 ms - 4 s (1.25 ms units)]
        SL[Slave Latency: Skip N events]
        ST[Supervision Timeout: 100 ms - 32 s]
        CE[Connection Event Length: Min/Max]
    end

    subgraph Conn_Event[Connection Event]
        CE1[Master transmits]
        CE1 --> CE2[Slave responds (if data/ACK)]
        CE2 --> CE3[Alternate until done]
        CE3 --> CE4[Empty PDU → Close Event]
    end

    subgraph Features[Connection Features]
        F1[Data Length Extension (DLE): 251 bytes]
        F2[LE Ping: Authenticated ping]
        F3[Channel Map Update: Adaptive freq hop]
        F4[PHY Update: 1M ↔ 2M ↔ Coded]
        F5[Power Control: RSSI-based TX power]
        F6[Subrating: Dynamic CI change (5.2)]
    end

    Conn_Params --> Conn_Event
    Conn_Event --> Features
    style Conn_Params fill:#e3f2fd
    style Conn_Event fill:#e8f5e9
    style Features fill:#fff3e0
```

#### Connection Parameters Guidelines

| Use Case | Interval | Latency | Timeout | Notes |
|----------|----------|---------|---------|-------|
| **High throughput** | 7.5-15 ms | Low | 500 ms | DLE, 2M PHY |
| **Balanced** | 15-30 ms | Medium | 1-2 s | Most apps |
| **Low power** | 100-500 ms | High | 4-6 s | Slave latency > 0 |
| **Very low power** | 1-2 s | Very High | 6-10 s | eDRX-like, sensors |

---

### GATT: Generic Attribute Profile

```mermaid
graph TD
    subgraph GATT_Hierarchy[GATT Hierarchy]
        PROFILE[Profile<br/>e.g., Heart Rate, Battery]
        PROFILE --> SERVICE[Service<br/>UUID: 16-bit (adopted) or 128-bit]
        SERVICE --> CHAR[Characteristic<br/>UUID, Properties, Value]
        CHAR --> DESC[Descriptor<br/>CCCD, SCCD, CUD, Cpf, etc.]
    end

    subgraph Char_Props[Characteristic Properties]
        P1[Broadcast: Server → Client (no ACK)]
        P2[Read: Client → Server]
        P3[Write Without Response: Client → Server]
        P4[Write: Client → Server (with ACK)]
        P5[Notify: Server → Client (no ACK)]
        P6[Indicate: Server → Client (with ACK)]
        P7[Authenticated Signed Writes]
        P8[Extended Properties]
        P9[Reliable Write / Writable Auxiliaries]
    end

    subgraph Key_Descriptors[Key Descriptors]
        D1[CCCD: Client Characteristic Config (0x2902)<br/>Enable Notify/Indicate]
        D2[SCCD: Server Characteristic Config (0x2903)<br/>Enable Broadcast]
        D3[CUD: Characteristic User Description (0x2901)<br/>Human-readable string]
        D4[CPF: Characteristic Presentation Format (0x2904)<br/>Unit, exponent, namespace]
        D5[CAF: Characteristic Aggregate Format (0x2905)]
    end

    GATT_Hierarchy --> Char_Props
    Char_Props --> Key_Descriptors
    style GATT_Hierarchy fill:#e3f2fd
    style Char_Props fill:#e8f5e9
    style Key_Descriptors fill:#fff3e0
```

#### Common GATT Services (Adopted 16-bit UUIDs)

| UUID | Service | Key Characteristics |
|------|---------|---------------------|
| 0x1800 | Generic Access | Device Name, Appearance, Peripheral Preferred Connection Parameters |
| 0x1801 | Generic Attribute | Service Changed (CCCD) |
| 0x180A | Device Information | Model, Serial, FW/HW/SW Revision, Manufacturer, PnP ID |
| 0x180F | Battery Service | Battery Level (Notify), Power State |
| 0x180D | Heart Rate | Heart Rate Measurement, Body Sensor Location, Heart Rate CP |
| 0x1819 | Location and Navigation | Location/Speed, Navigation, Position Quality, LN CP |
| 0x181A | Environmental Sensing | Temperature, Humidity, Pressure, CO2, VOC, etc. |
| 0x181B | Blood Pressure | Blood Pressure Measurement, Intermediate Cuff Pressure |
| 0x181C | Glucose | Glucose Measurement, Context, Feature, RACP |
| 0x181E | Cycling Speed & Cadence | CSC Measurement, SC CP, Sensor Location |
| 0x1826 | Fitness Machine | Indoor Bike Data, Cross Trainer, Step Climber, etc. |

---

### BLE Mesh (Mesh Profile 1.0)

```mermaid
graph TD
    subgraph Mesh_Arch[BLE Mesh Architecture]
        M1[Managed Flooding: No routing tables]
        M2[TTL: Time To Live (max hops)]
        M3[Friendship: Low Power Nodes (LPN) ↔ Friend]
        M4[Proxy: GATT Proxy for non-mesh devices]
        M5[Relay: Retransmit mesh packets]
    end

    subgraph Models[Models (Standardized)]
        MDL1[Generic OnOff / Level / Power OnOff]
        MDL2[Light Lightness / CTL / HSL / xyL]
        MDL3[Sensor / Time / Scene / Scheduler]
        MDL4[Configuration / Health]
        MDL5[Vendor Models]
    end

    subgraph Provisioning[Provisioning]
        P1[PB-ADV: Provisioning over Advertising]
        P2[PB-GATT: Provisioning over GATT]
        P3[ECDH: Key Exchange (P-256)]
        P4[Device Key → NetKey → AppKey]
        P5[Composition Data: Elements, Models]
    end

    Mesh_Arch --> Models
    Models --> Provisioning
    style Mesh_Arch fill:#e3f2fd
    style Models fill:#e8f5e9
    style Provisioning fill:#fff3e0
```

#### Mesh Addressing

| Address Type | Format | Purpose |
|--------------|--------|---------|
| **Unicast** | 16-bit | Single element (assigned during provisioning) |
| **Group** | 16-bit (MSB=1) | Multiple elements (subscription) |
| **Virtual** | 16-bit (derived from 128-bit UUID) | Logical grouping (label) |
| **Unassigned** | 0x0000 | Not yet provisioned |

---

### Direction Finding (Bluetooth 5.1+)

```mermaid
graph TD
    subgraph AoA[Angle of Arrival (AoA)]
        A1[Transmitter: Single antenna]
        A2[Receiver: Antenna array (2+ antennas)]
        A3[CTE: Constant Tone Extension]
        A4[I/Q Samples per antenna]
        A5[Phase difference → Angle]
        A6[Accuracy: ~1-3° → cm-level at 1m]
    end

    subgraph AoD[Angle of Departure (AoD)]
        D1[Transmitter: Antenna array]
        D2[Receiver: Single antenna]
        D3[CTE: Transmitter switches antennas]
        D4[I/Q Samples per antenna switch]
        D5[Phase difference → Angle]
        D6[Use case: Indoor positioning, asset tracking]
    end

    subgraph CTE[Constant Tone Extension]
        C1[Appended to packet (no whitening)]
        C2[Length: 16-160 μs (2-20 μs steps)]
        C3[Unmodulated carrier (tone)]
        C4[Enables I/Q sampling]
    end

    AoA --> CTE
    AoD --> CTE
    style AoA fill:#e3f2fd
    style AoD fill:#e8f5e9
    style CTE fill:#fff3e0
```

---

### LE Audio (Bluetooth 5.2+)

```mermaid
graph TD
    subgraph LE_Audio[LE Audio Architecture]
        LA1[LC3 Codec: 16-320 kbps, 10 ms frames<br/>Better quality at lower bitrate vs SBC]
        LA2[Isochronous Channels (CIS/BIS)<br/>CIS: Connected Isochronous Stream (unicast)<br/>BIS: Broadcast Isochronous Stream (broadcast)]
        LA3[Multi-Stream Audio: L/R sync, multiple sinks]
        LA4[Broadcast Audio: Auracast™<br/>One-to-many, public/private]
        LA5[Hearing Aid Support: Prescription, Low Latency]
    end

    subgraph Comparison[Classic Audio vs LE Audio]
        COMP1[Classic: SCO/eSCO, CVSD/mSBC, 64 kbps]
        COMP2[LE Audio: CIS/BIS, LC3, 16-320 kbps]
        COMP3[LE Audio: Lower latency (20-30 ms vs 100+ ms)]
        COMP4[LE Audio: Broadcast (Auracast), Multi-stream]
        COMP5[LE Audio: Better power efficiency]
    end

    LE_Audio --> Comparison
    style LE_Audio fill:#e3f2fd
    style Comparison fill:#e8f5e9
```

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Wireless Fundamentals** | [10.1](../01-wireless-fundamentals/README.md) | FHSS, GFSK, 2.4 GHz coexistence, link budget |
| **IoT Wireless** | [10.8](../08-iot-wireless/README.md) | BLE for Matter commissioning, beacons, mesh |
| **Wi-Fi Evolution** | [10.2](../02-wifi-evolution/README.md) | 2.4 GHz coexistence, AFH, channel selection |
| **Vehicular Networks** | [10.10](../10-vehicular-networks/README.md) | Bluetooth in vehicle (phone key, hands-free) |
| **Security** | [Module 09](../09-network-security/README.md) | LE Secure Connections, ECDH, privacy (RPA) |

---

## 🧪 Hands-On: BLE Python (Bleak)

```python
#!/usr/bin/env python3
"""BLE GATT Client with Bleak"""

import asyncio
from bleak import BleakClient, BleakScanner
from bleak.backends.characteristic import BleakGATTCharacteristic

# Standard UUIDs
HEART_RATE_SERVICE = "0000180d-0000-1000-8000-00805f9b34fb"
HEART_RATE_MEAS = "00002a37-0000-1000-8000-00805f9b34fb"
BATTERY_SERVICE = "0000180f-0000-1000-8000-00805f9b34fb"
BATTERY_LEVEL = "00002a19-0000-1000-8000-00805f9b34fb"
DEVICE_INFO = "0000180a-0000-1000-8000-00805f9b34fb"

async def scan_devices():
    print("Scanning for BLE devices...")
    devices = await BleakScanner.discover(timeout=10)
    for d in devices:
        print(f"  {d.address}: {d.name or 'Unknown'} RSSI={d.rssi} dBm")
    return devices

async def connect_and_read(address: str):
    async with BleakClient(address) as client:
        print(f"Connected to {address}")

        # Read Device Info
        for uuid in ["2a24", "2a25", "2a26", "2a27", "2a28", "2a29"]:
            try:
                val = await client.read_gatt_char(f"0000{uuid}-0000-1000-8000-00805f9b34fb")
                print(f"  {uuid}: {val.decode()}")
            except:
                pass

        # Read Battery Level
        try:
            batt = await client.read_gatt_char(BATTERY_LEVEL)
            print(f"Battery: {batt[0]}%")
        except:
            pass

        # Subscribe to Heart Rate Notifications
        def hr_handler(char: BleakGATTCharacteristic, data: bytearray):
            flags = data[0]
            hr = data[1] if (flags & 0x01) == 0 else int.from_bytes(data[1:3], 'little')
            print(f"Heart Rate: {hr} bpm")

        await client.start_notify(HEART_RATE_MEAS, hr_handler)
        print("Notifications started. Press Ctrl+C to stop.")
        await asyncio.sleep(30)
        await client.stop_notify(HEART_RATE_MEAS)

if __name__ == "__main__":
    asyncio.run(scan_devices())
    # asyncio.run(connect_and_read("XX:XX:XX:XX:XX:XX"))
```

---

## 📋 Summary Checklist

- [ ] **Classic vs BLE**: BR/EDR (audio, legacy) vs LE (IoT, audio via LE Audio)
- [ ] **Stack**: Host (GAP, GATT, ATT, SMP, L2CAP) + Controller (HCI, LL, PHY)
- [ ] **Advertising**: 3 channels, legacy/extended/periodic, AD structures
- [ ] **Connection**: Connection events, parameters (interval, latency, timeout), DLE, PHY update
- [ ] **GATT**: Services → Characteristics → Descriptors (CCCD for notify/indicate)
- [ ] **Mesh**: Managed flooding, Friend/LPN, Proxy, Models, Provisioning (PB-ADV/PB-GATT)
- [ ] **Direction Finding**: AoA (receiver array) / AoD (transmitter array), CTE, cm accuracy
- [ ] **LE Audio**: LC3 codec, Isochronous Channels (CIS/BIS), Auracast broadcast

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| [Bluetooth Core Spec 5.4](https://www.bluetooth.com/specifications/specs/core-specification/) | Spec | Complete PHY/LL/HCI/Host |
| [Bluetooth Mesh Profile 1.0](https://www.bluetooth.com/specifications/specs/mesh-profile/) | Spec | Mesh networking |
| [Bluetooth LE Audio Spec](https://www.bluetooth.com/specifications/specs/le-audio/) | Spec | LC3, CIS/BIS, Broadcast |
| [Core Spec Supplement: Direction Finding](https://www.bluetooth.com/specifications/specs/core-specification-supplements/) | Spec | AoA/AoD, CTE |
| *Bluetooth Low Energy: The Developer's Handbook* (Townsend et al.) | Book | Practical BLE development |
| [Bluetooth SIG - Developer Resources](https://www.bluetooth.com/develop/) | Portal | Tools, testing, qualification |

---

> **"BLE didn't just make Bluetooth low power — it made it *programmable*. GATT turned every device into a web server."** — *Next: [Vehicular Networks](../10-vehicular-networks/README.md)*