[Home](../../README.md) > [Module 11](../README.md) > Cabling & Structured Wiring

---

# Cabling & Structured Wiring

> **Module 11, Topic 6** | **Status**: 📋 Planned | **Estimated Effort**: 2-3 hours

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Explain TIA/EIA-568 structured cabling standards and subsystems
- [ ] Compare copper categories (Cat5e through Cat8) and their applications
- [ ] Describe fiber optic types (OM1-OM5, OS1/OS2) and connector types
- [ ] Understand data center cabling topologies (ToR, EoR, MoR)
- [ ] Apply cable management, labeling, and testing best practices
- [ ] Plan for high-density and high-speed (400G/800G) deployments

---

## 🧠 Mental Model

```
┌─────────────────────────────────────────────────────────────────────┐
│                    STRUCTURED CABLING SUBSYSTEMS                     │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  (TIA/EIA-568-D / ISO/IEC 11801)                                    │
│                                                                      │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │  CAMPUS / BACKBONE (Inter-building)                         │   │
│  │  • Entrance Facility (EF) → Equipment Room (ER)             │   │
│  │  • Fiber: OS2 (SMF) for long distance                       │   │
│  │  • High pair count copper for legacy                        │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                              │                                      │
│                              ▼                                      │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │  BUILDING BACKBONE (Intra-building, Vertical)               │   │
│  │  • ER → Telecommunications Room (TR) per floor             │   │
│  │  • Fiber: OM4/OM5 (MMF) or OS2 (SMF)                       │   │
│  │  • 10G/25G/100G uplinks                                    │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                              │                                      │
│                              ▼                                      │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │  HORIZONTAL CABLING (TR → Work Area)                        │   │
│  │  • TR → Wall Jack (WA) ≤ 90m + 10m patch cords             │   │
│  │  • Copper: Cat6A (10GBASE-T) standard                      │   │
│  │  • 4-pair UTP, max 100m channel                            │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                              │                                      │
│                              ▼                                      │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │  WORK AREA (WA)                                             │   │
│  │  • Patch cords, device cables                               │   │
│  │  • ≤ 10m total (5m patch + 5m device)                      │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 📚 Core Concepts

### 1. Copper Cabling Categories

| Category | Standard | Bandwidth | Max Data Rate | Distance | Use Case |
|----------|----------|-----------|---------------|----------|----------|
| **Cat5e** | TIA-568-C.2 | 100 MHz | 1 Gbps | 100m | Legacy, VoIP |
| **Cat6** | TIA-568-C.2 | 250 MHz | 1 Gbps (100m), 10 Gbps (55m) | 100m/55m | General purpose |
| **Cat6A** | TIA-568-C.2 | 500 MHz | 10 Gbps | 100m | **Enterprise standard** |
| **Cat7** | ISO/IEC 11801 | 600 MHz | 10 Gbps | 100m | Shielded, European |
| **Cat7A** | ISO/IEC 11801 | 1000 MHz | 40 Gbps | 50m | Data center |
| **Cat8** | TIA-568-C.2-1 | 2000 MHz | 25/40 Gbps | 30m | **DC: ToR, 25G/40G** |
| **Cat8.1** | TIA-568-C.2-1 | 2000 MHz | 25 Gbps | 30m | UTP, RJ45 |
| **Cat8.2** | ISO/IEC 11801 | 2000 MHz | 40 Gbps | 30m | Shielded, GG45/TERA |

```
┌─────────────────────────────────────────────────────────────┐
│              COPPER CABLE CONSTRUCTION                       │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  UTP (Unshielded Twisted Pair)                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Jacket (PVC/LSZH)                                  │    │
│  │  ┌─────────────────────────────────────────────┐    │    │
│  │  │  4 Twisted Pairs (Color coded)              │    │    │
│  │  │  • Blue/White-Blue                          │    │    │
│  │  │  • Orange/White-Orange                      │    │    │
│  │  │  • Green/White-Green                        │    │    │
│  │  │  • Brown/White-Brown                        │    │    │
│  │  │  • Varying twist rates (reduce crosstalk)   │    │    │
│  │  │  • Optional: Cross-filler (Cat6+)           │    │    │
│  │  └─────────────────────────────────────────────┘    │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  STP/FTP (Shielded/Foiled Twisted Pair)                     │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Overall Foil Shield (FTP)                          │    │
│  │  Individual Pair Foil + Overall Braid (S/FTP)       │    │
│  │  • Better EMI immunity                              │    │
│  │  • Required for Cat7, Cat8.2                        │    │
│  │  • Grounding required at both ends                  │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Key Performance Parameters
| Parameter | Description | Cat6A Target | Cat8 Target |
|-----------|-------------|--------------|-------------|
| **Insertion Loss** | Signal attenuation | ≤ 20.9 dB @ 500 MHz | ≤ 30 dB @ 2 GHz |
| **NEXT** | Near-End Crosstalk | ≥ 35.3 dB @ 500 MHz | ≥ 26 dB @ 2 GHz |
| **PSNEXT** | Power Sum NEXT | ≥ 32.3 dB | ≥ 23 dB |
| **ACRF** | Attenuation-to-Crosstalk | ≥ 17.4 dB | ≥ 8 dB |
| **PSACRF** | Power Sum ACRF | ≥ 14.4 dB | ≥ 5 dB |
| **Return Loss** | Impedance matching | ≥ 14 dB | ≥ 10 dB |
| **Alien Crosstalk** | Between adjacent cables | Required (Cat6A) | Critical (Cat8) |

---

### 2. Fiber Optic Cabling

#### Multimode Fiber (MMF)
| Type | Core/Cladding | Bandwidth (MHz·km) | 10G | 25G | 40G/100G | 400G | Max Distance (10G) |
|------|---------------|-------------------|-----|-----|----------|------|-------------------|
| **OM1** | 62.5/125 µm | 200/500 | 33m | - | - | - | 33m |
| **OM2** | 50/125 µm | 500/500 | 82m | - | - | - | 82m |
| **OM3** | 50/125 µm | 2000 | 300m | 100m | 100m | 70m | 300m |
| **OM4** | 50/125 µm | 4700 | 400m | 100m | 150m | 100m | 400m |
| **OM5** | 50/125 µm | 4700/2470* | 400m | 150m | 150m | 150m | 400m |

*OM5: Wideband MMF for SWDM (Short Wave Division Multiplexing) - 4 wavelengths x 25G = 100G per fiber

#### Singlemode Fiber (SMF)
| Type | Standard | Attenuation | Application |
|------|----------|-------------|-------------|
| **OS1** | ITU-T G.652.B | ≤ 1.0 dB/km (1310nm) | Indoor, campus (≤ 10km) |
| **OS2** | ITU-T G.652.D | ≤ 0.4 dB/km (1310nm) | **Outdoor, long-haul, DCI** |

```
┌─────────────────────────────────────────────────────────────┐
│              FIBER CONNECTOR TYPES                           │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  LC (Lucent Connector) - **Most Common**                    │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • 1.25mm ferrule (half SC size)                   │    │
│  │  • Push-pull latch                                  │    │
│  │  • Duplex LC = 2 fibers (Tx/Rx)                    │    │
│  │  • Standard for SFP/SFP+/QSFP transceivers         │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  SC (Subscriber Connector)                                  │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • 2.5mm ferrule                                    │    │
│  │  • Push-pull, snap-in                               │    │
│  │  • Older GBIC, some patch panels                   │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  MPO/MTP (Multi-fiber Push-On) - **High Density**          │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • 12, 16, 24, 32 fibers in single connector       │    │
│  │  • MTP = US Conec branded (higher quality)         │    │
│  │  • Keyed for polarity (Type A/B/C)                 │    │
│  │  • Standard for 40G/100G/400G (SR4, DR4, FR4)      │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  CS (Compact Small) - **Next Gen**                          │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • 1.0mm ferrule (40% smaller than LC)             │    │
│  │  • 2x density vs LC                                 │    │
│  │  • For 400G/800G transceivers (OSFP, QSFP-DD)      │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### MPO Polarity (Critical for Parallel Optics)
```
┌─────────────────────────────────────────────────────────────┐
│                    MPO POLARITY METHODS                      │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  TYPE A (Straight-through)          TYPE B (Cross-over)    │
│  ┌─────────────────────────┐        ┌────────────────────┐  │
│  │  Tx ──────────────► Rx  │        │  Tx ──────────► Tx  │  │
│  │  Rx ◄────────────── Tx  │        │  Rx ◄────────── Rx  │  │
│  │                         │        │                     │  │
│  │  Fiber 1→1, 2→2...12→12 │        │  Fiber 1→12, 2→11.. │  │
│  │  Patch: A-to-A          │        │  Patch: A-to-B      │  │
│  │  Trunk: Key Up/Key Down │        │  Trunk: Key Up/Up   │  │
│  └─────────────────────────┘        └────────────────────┘  │
│         │                                    │               │
│         │  Most common for MMF               │  Used for     │
│         │  (SR4, SR10)                       │  SMF (DR4,    │
│         │                                    │  FR4, LR4)    │
│         ▼                                    ▼               │
│  TYPE C (Pair-flipped)                                                         
│  ┌─────────────────────────┐                                                      
│  │  Fiber 1↔2, 3↔4...11↔12 │  Pair flip inside trunk                            │
│  │  Patch: A-to-A          │  Less common                                      │
│  └─────────────────────────┘                                                      
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

### 3. Data Center Cabling Topologies

#### Top-of-Rack (ToR)
```
┌─────────────────────────────────────────────────────────────┐
│                    TOP-OF-RACK (ToR)                         │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  RACK                                               │    │
│  │  ┌──────────────┐  ← 2-4 RU                        │    │
│  │  │ ToR Switch   │  (48-64 ports 10/25/100G)       │    │
│  │  │ (Leaf)       │                                 │    │
│  │  └──────┬───────┘                                 │    │
│  │         │                                         │    │
│  │  ┌──────┴────────────────────────────────────┐    │    │
│  │  │  Server 1  │  Server 2  │  ...  │ Server N │    │    │
│  │  │  (1-2 RU)  │  (1-2 RU)  │       │ (1-2 RU) │    │    │
│  │  └────────────────────────────────────────────┘    │    │
│  │         ▲              ▲              ▲            │    │
│  │         │              │              │            │    │
│  │    Short copper/fiber (≤ 5m)                       │    │
│  │    Cat6A / DAC / AOC / MMF                         │    │
│  └─────────────────────────────────────────────────────┘    │
│                    │                                         │
│                    ▼                                         │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Spine Switches (40/100/400G)                      │    │
│  │  • Uplinks: 4-8 × 100G/400G per ToR                │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  ✓ Simple, modular                                           │
│  ✓ Short cables, low cost                                    │
│  ✓ Easy expansion (add rack = add ToR)                       │
│  ✗ More switches to manage                                   │
│  ✗ Uplink oversubscription                                   │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### End-of-Row (EoR) / Middle-of-Row (MoR)
```
┌─────────────────────────────────────────────────────────────┐
│              END-OF-ROW (EoR) / MIDDLE-OF-ROW (MoR)         │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  EoR:                                                        │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  ┌─────┐  ┌─────┐  ┌─────┐  ┌─────┐  ┌─────┐      │    │
│  │  │Rack │  │Rack │  │Rack │  │Rack │  │Rack │      │    │
│  │  │  1  │  │  2  │  │  3  │  │  4  │  │  N  │      │    │
│  │  └──┬──┘  └──┬──┘  └──┬──┘  └──┬──┘  └──┬──┘      │    │
│  │     │        │        │        │        │           │    │
│  │     └────────┴────────┴────────┴────────┘           │    │
│  │                    │                                 │    │
│  │                    ▼                                 │    │
│  │         ┌─────────────────┐                          │    │
│  │         │   EoR Switch    │  (Chassis or stack)      │    │
│  │         │   (Aggregate)   │  100-400+ ports          │    │
│  │         └────────┬────────┘                          │    │
│  │                  │                                    │    │
│  │                  ▼                                    │    │
│  │         ┌─────────────────┐                          │    │
│  │         │   Core/Spine    │                          │    │
│  │         └─────────────────┘                          │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  MoR: Similar but switch in middle of row (shorter cables)  │
│                                                              │
│  ✓ Fewer switches, centralized mgmt                         │
│  ✓ Better port utilization                                  │
│  ✗ Long cables (15-30m), higher cost                        │
│  ✗ Cable management complex                                 │
│  ✗ Single point of failure (row)                            │
│  ✗ Harder to expand                                         │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Comparison
| Aspect | ToR | EoR/MoR |
|--------|-----|---------|
| **Cable Length** | 1-5m | 10-30m |
| **Cable Count** | High (per server) | Lower (aggregated) |
| **Cable Cost** | Lower (short copper) | Higher (long fiber) |
| **Switch Count** | More (1-2/rack) | Fewer (1-2/row) |
| **Port Utilization** | Lower (fixed per rack) | Higher (shared pool) |
| **Latency** | Low (1 hop) | Low (1 hop) |
| **Failure Domain** | Single rack | Entire row |
| **Scalability** | Excellent | Limited by row |

---

### 4. High-Speed Data Center Cabling (100G/400G/800G)

```
┌─────────────────────────────────────────────────────────────┐
│              400G/800G CABLING OPTIONS                       │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  400G TRANSCEIVER TYPES                                     │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  400G-SR8   │  8×50G MMF (OM4/OM5) │ 100m  │ MPO-16 │    │
│  │  400G-SR4.2 │  4×100G MMF (OM4/OM5)│ 100m  │ MPO-12 │    │
│  │  400G-DR4   │  4×100G SMF (OS2)    │ 500m  │ MPO-12 │    │
│  │  400G-FR4   │  4×100G SMF (OS2)    │ 2km   │ LC Duplex│  │
│  │  400G-LR4   │  4×100G SMF (OS2)    │ 10km  │ LC Duplex│  │
│  │  400G-2FR4  │  2×200G SMF (OS2)    │ 2km   │ CS     │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  800G TRANSCEIVER TYPES (Emerging)                          │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  800G-SR8   │  8×100G MMF (OM5)    │ 100m  │ MPO-16 │    │
│  │  800G-DR8   │  8×100G SMF (OS2)    │ 500m  │ MPO-16 │    │
│  │  800G-FR8   │  8×100G SMF (OS2)    │ 2km   │ Dual CS │    │
│  │  800G-2FR4  │  2×400G SMF (OS2)    │ 2km   │ Dual CS │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  CABLE TYPES                                                 │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  DAC (Direct Attach Copper)                        │    │
│  │  • Passive: ≤ 3m (100G), ≤ 2m (200G), ≤ 1.5m (400G)│    │
│  │  • Active: ≤ 7m (100G), ≤ 5m (200G/400G)           │    │
│  │  • Lowest cost, lowest power                        │    │
│  │                                                      │    │
│  │  AOC (Active Optical Cable)                        │    │
│  │  • 1-100m, fixed length                            │    │
│  │  • Lower power than transceivers                    │    │
│  │  • No cleaning/connector issues                     │    │
│  │                                                      │    │
│  │  Transceiver + Patch Cable (Structured)            │    │
│  │  • Flexible, reusable, standard                    │    │
│  │  • Higher cost, power, insertion loss              │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

### 5. Cable Management & Best Practices

```
┌─────────────────────────────────────────────────────────────┐
│              CABLE MANAGEMENT BEST PRACTICES                 │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  LABELING (TIA-606)                                         │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • Both ends of every cable                         │    │
│  │  • Format: [Building]-[Floor]-[Room]-[Rack]-[Port]  │    │
│  │  • Example: DC1-03-TR01-R42-P24                     │    │
│  │  • Machine-readable (QR/barcode) + human-readable   │    │
│  │  • Patch panels: Port numbering (1-48, bottom-up)  │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  ROUTING & PATHWAYS                                         │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • Separate pathways: Copper vs Fiber              │    │
│  │  • Minimum bend radius:                             │    │
│  │    - Cat6A: 4× cable diameter (≈ 25mm)             │    │
│  │    - Fiber: 10× cable diameter (≈ 30mm)            │    │
│  │  • Cable ties: Velcro only (no zip ties!)          │    │
│  │  • Fill ratio: ≤ 50% cable tray capacity           │    │
│  │  • Color coding:                                    │    │
│  │    - Blue: Data, Yellow: Voice, Red: Security      │    │
│  │    - Orange: Fiber MM, Yellow: Fiber SM            │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  TESTING & CERTIFICATION                                    │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Copper (TIA-568 / ISO 11801):                     │    │
│  │  • Wiremap, Length, Attenuation, NEXT, PSNEXT      │    │
│  │  • ACRF, PSACRF, Return Loss, Propagation Delay    │    │
│  │  • Alien crosstalk (Cat6A/Cat8)                    │    │
│  │  • Certifier: Fluke DSX, WireXpert                 │    │
│  │                                                      │    │
│  │  Fiber (TIA-568 / ISO 11801):                      │    │
│  │  • Insertion Loss (IL), Return Loss (RL)           │    │
│  │  • OTDR for length, faults, splices                │    │
│  │  • End-face inspection (400x) - critical for MPO   │    │
│  │  • Polarity verification (MPO)                     │    │
│  │  • Certifier: Fluke CertiFiber, VIAVI              │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  DOCUMENTATION                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • As-built drawings (CAD/BIM)                      │    │
│  │  • Cable schedule (source, dest, type, length)     │    │
│  │  • Test results (PDF + database)                   │    │
│  │  • Patch panel port assignments                     │    │
│  │  • Fiber splice diagrams                            │    │
│  │  • Change management log                            │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Transmission Media** | [Module 03](../03-physical-layer/02-transmission-media/README.md) | Copper/fiber physics, encoding |
| **Ethernet Physical Layer** | [Module 03](../03-physical-layer/10-ethernet-physical-layer-evolution/README.md) | 10G/25G/100G/400G PHY standards |
| **Data Center Interconnect (DCI)** | [Module 14](../14-virtualization-and-cloud-networking/10-data-center-interconnect/README.md) | Long-haul fiber, DWDM, OTN |
| **Data Center Topologies** | [Module 11](../07-data-center-topologies/README.md) | Leaf-spine cabling patterns |

---

## 🧪 Practical Exercises

### Lab 1: Cable Testing (Copper)
```bash
# Using Fluke DSX or similar certifier
# 1. Select standard: TIA-568-C.2 Cat6A
# 2. Connect main/remote adapters
# 3. Run AutoTest
# 4. Review results:
#    - Wiremap: All pairs correct
#    - Length: ≤ 90m horizontal + 10m patch
#    - Insertion Loss: Pass at all frequencies
#    - NEXT/PSNEXT: Pass margins > 3dB
#    - ACRF/PSACRF: Pass
#    - Alien Crosstalk: Pass (Cat6A requirement)

# Quick continuity test with multimeter
# Pinout T568B:
# 1: White-Orange  2: Orange
# 3: White-Green   4: Blue
# 5: White-Blue    6: Green
# 7: White-Brown   8: Brown
```

### Lab 2: Fiber Inspection & Testing
```bash
# 1. End-face inspection (400x microscope)
#    - Zone: Core (0-25µm), Cladding (25-125µm)
#    - Pass criteria: No scratches, pits, contamination
#    - Clean with lint-free wipe + 99% IPA if needed

# 2. Insertion Loss (Light Source + Power Meter)
#    - Reference: Set 0dB with launch cable
#    - Test: Measure through link
#    - Pass: IL ≤ 0.75dB (LC), ≤ 1.0dB (MPO) per connector
#            + fiber loss (3.5dB/km @ 850nm MM, 0.4dB/km @ 1310nm SM)

# 3. OTDR (for long links, troubleshooting)
#    - Launch cable + receive cable
#    - Identify events: connectors, splices, breaks
#    - Measure distance to fault

# 4. MPO Polarity Check
#    - Use polarity tester or VFL (Visual Fault Locator)
#    - Verify Tx→Rx mapping per Type A/B/C
```

### Lab 3: High-Speed DAC/AOC Validation
```bash
# Check transceiver EEPROM (via ethtool or vendor CLI)
ethtool -m eth0

# Output includes:
#   Identifier: QSFP+/QSFP28/QSFP56/QSFP-DD
#   Connector: MPO 12/16, LC, Copper pigtail
#   Specification compliance: 400G-SR8, 400G-DR4, etc.
#   Encoding: PAM4
#   Nominal bit rate: 53.125 GBd (400G), 106.25 GBd (800G)
#   Link length: OM4 100m, SMF 500m/2km/10km
#   Vendor: NVIDIA, Cisco, Arista, FS.com, etc.
#   Serial number, Date code, Temperature

# Verify link
ethtool eth0 | grep -i "speed\|link"
# Should show: Speed: 400000Mb/s or 800000Mb/s
```

### Lab 4: Cable Documentation (NetBox)
```bash
# NetBox cable modeling
# 1. Create Cable: Termination A → Termination B
#    Termination types: Interface, ConsolePort, PowerPort, 
#                       FrontPort, RearPort, CircuitTermination

# 2. Cable attributes:
#    - Type: Cat6A, OM4, OS2, DAC-400G, AOC-100G
#    - Color: Blue, Yellow, Orange, Aqua, Violet
#    - Length: 3.5m
#    - Label: DC1-03-TR01-R42-P24
#    - Status: Connected, Planned, Decommissioning

# 3. Trace path:
#    Device A [eth0] → Cable → Patch Panel [Port 24] → 
#    Cable → Patch Panel [Port 12] → Cable → Device B [eth0]

# 4. API Example:
curl -X POST http://netbox/api/dcim/cables/ \
  -H "Authorization: Token $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "termination_a_type": "dcim.interface",
    "termination_a_id": 123,
    "termination_b_type": "dcim.frontport",
    "termination_b_id": 456,
    "type": "cat6a",
    "color": "blue",
    "length": 3.5,
    "length_unit": "m",
    "label": "DC1-03-TR01-R42-P24"
  }'
```

---

## 📖 Further Reading

### Standards
- **TIA-568-D** - Commercial Building Telecommunications Cabling Standard
- **TIA-568-C.2** - Balanced Twisted-Pair Telecommunications Cabling
- **TIA-568-C.3** - Optical Fiber Cabling Components Standard
- **TIA-942** - Telecommunications Infrastructure Standard for Data Centers
- **ISO/IEC 11801** - Information technology - Generic cabling for customer premises
- **IEEE 802.3** - Ethernet PHY standards (clause 139 for 400G, clause 167 for 800G)

### Vendor Resources
- [Corning Fiber Optic Cabling](https://www.corning.com/optical-communications)
- [CommScope SYSTIMAX](https://www.commscope.com/products/systimax/)
- [Leviton Atlas-X1](https://www.leviton.com/en/products/atlas-x1)
- [Panduit](https://www.panduit.com/) - Cabinets, cable management, connectivity
- [FS.com](https://www.fs.com/) - Transceivers, DAC/AOC, patch cables

### Tools
- [Fluke Networks](https://www.flukenetworks.com/) - Certifiers (DSX, CertiFiber, OptiFiber)
- [VIAVI Solutions](https://www.viavisolutions.com/) - T-BERD, MTS, ONMSi
- [EXFO](https://www.exfo.com/) - FTB, MAX, FTBx
- [NetBox](https://netbox.dev/) - DCIM/IPAM with cable modeling

---

## 🔄 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [← Network Interface Cards](../05-network-interface-cards/README.md) | [Module 11 Overview](../README.md) | [Data Center Topologies →](../07-data-center-topologies/README.md) |

---

*Last Updated: 2024 | Module 11: Network Devices & Infrastructure*