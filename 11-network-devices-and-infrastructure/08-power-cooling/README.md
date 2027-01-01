[Home](../../README.md) > [Module 11](../README.md) > Power & Cooling

---

# Power & Cooling

> **Module 11, Topic 8** | **Status**: 📋 Planned | **Estimated Effort**: 2-3 hours

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Explain data center power architecture: utility → UPS → PDU → equipment
- [ ] Calculate power requirements, PUE, and capacity planning
- [ ] Describe cooling methods: air, liquid, immersion, and hybrid
- [ ] Understand hot/cold aisle containment and airflow management
- [ ] Analyze redundancy models (N, N+1, 2N, 2N+1)
- [ ] Plan for high-density deployments (AI/ML, HPC > 50kW/rack)

---

## 🧠 Mental Model

```
┌─────────────────────────────────────────────────────────────────────┐
│                    DATA CENTER POWER CHAIN                           │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  UTILITY GRID                                                        │
│       │                                                              │
│       ▼                                                              │
│  ┌─────────────────┐                                                 │
│  │  TRANSFORMER    │  Medium Voltage → 480V/415V                   │
│  │  (Utility Owned)│                                                 │
│  └────────┬────────┘                                                 │
│           │                                                          │
│           ▼                                                          │
│  ┌─────────────────┐                                                 │
│  │  MAIN SWITCHGEAR│  Circuit breakers, metering, protection        │
│  └────────┬────────┘                                                 │
│           │                                                          │
│           ▼                                                          │
│  ┌─────────────────┐                                                 │
│  │  UPS (Uninterruptible Power Supply)                              │
│  │  • Rectifier: AC → DC (charge batteries)                         │
│  │  • Batteries: Runtime (5-30 min typical)                         │
│  │  • Inverter: DC → AC (clean power)                               │
│  │  • Bypass: Utility direct (maintenance)                          │
│  └────────┬────────┘                                                 │
│           │                                                          │
│           ▼                                                          │
│  ┌─────────────────┐                                                 │
│  │  PDU (Power Distribution Unit)                                   │
│  │  • Floor PDU / Row PDU / Rack PDU                                │
│  │  • Transformers: 480V → 208V/240V                                │
│  │  • Branch circuits, monitoring                                   │
│  └────────┬────────┘                                                 │
│           │                                                          │
│           ▼                                                          │
│  ┌─────────────────┐                                                 │
│  │  RACK PDU (rPDU)                                                  │
│  │  • Basic: Power strip                                            │
│  │  • Metered: Input monitoring                                     │
│  │  • Switched: Outlet control                                      │
│  │  • Metered+Switched: Per-outlet monitoring + control             │
│  └────────┬────────┘                                                 │
│           │                                                          │
│           ▼                                                          │
│  IT EQUIPMENT (Servers, Switches, Storage)                          │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 📚 Core Concepts

### 1. Power Architecture & Redundancy

#### Redundancy Models
| Model | Description | Availability | Cost | Use Case |
|-------|-------------|--------------|------|----------|
| **N** | No redundancy | ~99.9% | 1× | Dev/Test |
| **N+1** | One spare component | ~99.99% | 1.2-1.5× | Standard production |
| **2N** | Two independent systems | ~99.999% | 2× | Mission critical |
| **2N+1** | 2N plus one spare | >99.999% | 2.2× | Highest availability |

```
┌─────────────────────────────────────────────────────────────┐
│              REDUNDANCY TOPOLOGIES                           │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  N (No Redundancy)                                          │
│  ┌─────────┐                                                 │
│  │ Utility │──► UPS ──► PDU ──► Rack                        │
│  └─────────┘                                                 │
│                                                              │
│  N+1 (Component Redundancy)                                 │
│  ┌─────────┐                                                 │
│  │ Utility │──► [UPS1][UPS2][UPS3] (3+1) ──► PDU ──► Rack  │
│  └─────────┘  One UPS can fail                              │
│                                                              │
│  2N (System Redundancy - A/B Paths)                         │
│  ┌─────────┐     ┌─────────────────┐                        │
│  │Utility A│────►│ UPS-A → PDU-A → │──► Rack (Dual-cord)   │
│  └─────────┘     └─────────────────┘                        │
│  ┌─────────┐     ┌─────────────────┐                        │
│  │Utility B│────►│ UPS-B → PDU-B → │──► Rack (Dual-cord)   │
│  └─────────┘     └─────────────────┘                        │
│                                                              │
│  2N+1 (System + Component)                                  │
│  Same as 2N but each path has N+1 components               │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Dual-Corded Equipment
```
┌─────────────────────────────────────────────────────────────┐
│              DUAL-CORDED SERVER POWER                        │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Server with Dual PSUs                                       │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  PSU A ◄──────── PDU A (UPS A path)                │    │
│  │  PSU B ◄──────── PDU B (UPS B path)                │    │
│  │                                                      │    │
│  │  Normal: 50/50 load share                           │    │
│  │  Failure: 100% on surviving PSU                     │    │
│  │  Hot-swap: Replace PSU without downtime             │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  Power Distribution:                                         │
│  • Rack A-side outlets → PDU A                              │
│  • Rack B-side outlets → PDU B                              │
│  • Color coding: A=Red, B=Blue (or Black/White)            │
│  • Phase balancing across racks                             │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

### 2. Power Calculations & Capacity Planning

#### Key Formulas
```
┌─────────────────────────────────────────────────────────────┐
│                    POWER FORMULAS                            │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  SINGLE PHASE:                                              │
│  Watts = Volts × Amps × Power Factor                        │
│  VA = Volts × Amps (Apparent Power)                         │
│                                                              │
│  THREE PHASE (Wye):                                         │
│  Watts = √3 × V_L-L × Amps × Power Factor                   │
│  VA = √3 × V_L-L × Amps                                     │
│  V_L-N = V_L-L / √3                                         │
│                                                              │
│  THREE PHASE (Delta):                                       │
│  Watts = √3 × V_L-L × Amps × Power Factor                   │
│  VA = √3 × V_L-L × Amps                                     │
│                                                              │
│  COMMON VOLTAGES:                                           │
│  • North America: 120V/208V (L-N/L-L), 277V/480V           │
│  • International: 230V/400V, 240V/415V                      │
│  • High Voltage: 480V, 600V (distribution)                 │
│                                                              │
│  POWER FACTOR (PF):                                         │
│  • Modern PSUs: 0.95-0.99 (active PFC)                     │
│  • Legacy: 0.7-0.85                                         │
│  • Always size for real power (Watts), not VA              │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Rack Power Density Examples
```
┌─────────────────────────────────────────────────────────────┐
│                    RACK POWER DENSITY                        │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  TRADITIONAL (2010-2015): 3-7 kW/rack                       │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  42U rack, 20 servers × 250W = 5 kW                │    │
│  │  2× 20A/208V circuits (4.2 kW each) = 8.4 kW       │    │
│  │  Utilization: ~60%                                 │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  MODERN CLOUD (2015-2020): 10-20 kW/rack                   │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  42U rack, dense servers, GPUs                      │    │
│  │  2× 30A/208V or 60A/208V circuits                   │    │
│  │  30A: 8.6 kW derated (80%) = 6.9 kW per circuit    │    │
│  │  60A: 17.3 kW derated = 13.8 kW per circuit        │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  HIGH DENSITY AI/ML (2020+): 30-100+ kW/rack               │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  NVIDIA DGX: 6.5 kW per 4U system                  │    │
│  │  8× DGX in rack = 52 kW                             │    │
│  │  Requires: 3-phase 60A/415V (34 kW) or 100A/415V   │    │
│  │  Liquid cooling mandatory                            │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### PUE (Power Usage Effectiveness)
```
┌─────────────────────────────────────────────────────────────┐
│                    PUE CALCULATION                           │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  PUE = Total Facility Power / IT Equipment Power            │
│                                                              │
│  Total Facility Power = IT + Cooling + Lighting + UPS Loss  │
│                            + PDU Loss + Misc                │
│                                                              │
│  TYPICAL PUE VALUES:                                        │
│  ┌──────────────┬──────────────┬─────────────────────────┐  │
│  │ PUE Range    │ Category     │ Characteristics         │  │
│  ├──────────────┼──────────────┼─────────────────────────┤  │
│  │ 1.0 - 1.1    │ Ideal        │ Theoretical minimum     │  │
│  │ 1.1 - 1.2    │ Excellent    │ Hyperscale, free cooling│  │
│  │ 1.2 - 1.4    │ Good         │ Modern, containment     │  │
│  │ 1.4 - 1.7    │ Average      │ Legacy, partial contain │  │
│  │ 1.7 - 2.0    │ Poor         │ No containment, old HVAC│  │
│  │ > 2.0        │ Very Poor    │ Major inefficiencies    │  │
│  └──────────────┴──────────────┴─────────────────────────┘  │
│                                                              │
│  IMPROVEMENT STRATEGIES:                                    │
│  • Hot/cold aisle containment (↓ 10-20% cooling)           │
│  • Raise cold aisle temp (ASHRAE A1: 18-27°C / 64-81°F)   │
│  • Variable speed fans (VFD on CRAC/CRAH)                  │
│  • Free cooling (economizers: air/water)                   │
│  • Liquid cooling (direct to chip, immersion)              │
│  • High voltage distribution (480V/415V to rack)           │
│  • Efficient UPS (modular, >96% efficiency)                │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

### 3. Cooling Methods

#### Air Cooling (Traditional)
```
┌─────────────────────────────────────────────────────────────┐
│                    AIR COOLING ARCHITECTURE                  │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  RAISED FLOOR (Classic)                                     │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  CRAC/CRAH (Computer Room Air Conditioner/Handler) │    │
│  │       │                                              │    │
│  │       ▼ Cold air forced under raised floor          │    │
│  │  ┌─────────────────────────────────────────────┐   │    │
│  │  │  Perforated tiles in cold aisle             │   │    │
│  │  │  Servers intake from cold aisle             │   │    │
│  │  │  Exhaust to hot aisle                       │   │    │
│  │  │  Hot air returns to CRAC (ceiling plenum)   │   │    │
│  │  └─────────────────────────────────────────────┘   │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  HOT/COLD AISLE CONTAINMENT                                 │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  ┌─────────┐  COLD AISLE  ┌─────────┐               │    │
│  │  │  Rack   │◄─────────────│  Rack   │  Cold air     │    │
│  │  │         │  Contained   │         │  supplied     │    │
│  │  └────┬────┘              └────┬────┘               │    │
│  │       │                        │                     │    │
│  │       ▼ Server intake          ▼ Server exhaust     │    │
│  │       │                        │                     │    │
│  │  ┌────┴────┐  HOT AISLE  ┌────┴────┐               │    │
│  │  │  Rack   │────────────►│  Rack   │  Hot air      │    │
│  │  │         │  Contained  │         │  returned     │    │
│  │  └─────────┘              └─────────┘               │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  Benefits:                                                  │
│  • Prevents hot/cold air mixing                            │
│  • Allows higher supply temps (↑ efficiency)               │
│  • Reduces fan energy (↓ static pressure)                  │
│  • Supports higher densities                               │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Liquid Cooling
```
┌─────────────────────────────────────────────────────────────┐
│                    LIQUID COOLING TYPES                      │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  1. REAR DOOR HEAT EXCHANGER (RDHx)                         │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • Passive/Active coil on rack rear door            │    │
│  │  • Chilled water loop, no refrigerant in rack       │    │
│  │  • Neutralizes hot exhaust → room temp              │    │
│  │  • Capacity: 20-50 kW/rack                          │    │
│  │  • Retrofit friendly                                │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  2. DIRECT TO CHIP (DTC) / COLD PLATE                       │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • Cold plate on CPU/GPU die                        │    │
│  │  • Single-phase (water/glycol) or two-phase         │    │
│  │  • Removes 70-90% of heat via liquid                │    │
│  │  • Remaining 10-30% via air (DIMMs, VRMs, NICs)    │    │
│  │  • Capacity: 50-150+ kW/rack                        │    │
│  │  • Requires plumbing, leak detection                │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  3. IMMERSION COOLING                                       │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • Servers submerged in dielectric fluid            │    │
│  │  • Single-phase: fluid stays liquid (mineral oil,   │    │
│  │    engineered fluids like 3M Novec, Green Revolution)│   │
│  │  • Two-phase: fluid boils, condenses (very high HTC)│    │
│  │  • 100% heat removal via liquid                     │    │
│  │  • No fans needed (silent, dense)                   │    │
│  │  • Capacity: 100-200+ kW/rack                       │    │
│  │  • Maintenance challenges (draining, weight)        │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  COMPARISON:                                                │
│  ┌──────────────┬──────────┬──────────┬──────────┬────────┐  │
│  │ Method       │ Heat Rm  │ Density  │ Complex  │ Cost   │  │
│  ├──────────────┼──────────┼──────────┼──────────┼────────┤  │
│  │ Air + Contain│ 30-50%   │ 15-25 kW │ Low      │ Low    │  │
│  │ RDHx         │ 50-70%   │ 25-50 kW │ Med      │ Med    │  │
│  │ Direct Chip  │ 70-90%   │ 50-150 kW│ High     │ High   │  │
│  │ Immersion    │ 95-100%  │ 100-200kW│ Very High│ Very H │  │
│  └──────────────┴──────────┴──────────┴──────────┴────────┘  │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Cooling Capacity & Design
```
┌─────────────────────────────────────────────────────────────┐
│                    COOLING DESIGN PARAMETERS                 │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ASHRAE THERMAL GUIDELINES (TC 9.9)                         │
│  ┌──────────────┬──────────────┬─────────────────────────┐  │
│  │ Class        │ Temp Range   │ Humidity Range          │  │
│  ├──────────────┼──────────────┼─────────────────────────┤  │
│  │ A1 (Strict)  │ 15-32°C      │ 20-80% RH               │  │
│  │              │ (59-90°F)    │ DP: -12 to 17°C         │  │
│  │ A2 (Std)     │ 10-35°C      │ 20-80% RH               │  │
│  │              │ (50-95°F)    │ DP: -12 to 17°C         │  │
│  │ A3 (Wide)    │ 5-40°C       │ 8-85% RH                │  │
│  │              │ (41-104°F)   │ DP: -12 to 24°C         │  │
│  │ A4 (Broad)   │ 5-45°C       │ 8-90% RH                │  │
│  │              │ (41-113°F)   │ DP: -12 to 24°C         │  │
│  └──────────────┴──────────────┴─────────────────────────┘  │
│                                                              │
│  DELTA T (ΔT):                                              │
│  • Supply Air Temp - Return Air Temp                        │
│  • Traditional: 10-15°C (18-27°F)                          │
│  • High ΔT (contained): 20-25°C (36-45°F)                  │
│  • Higher ΔT = less airflow = less fan energy              │
│                                                              │
│  CFM (Cubic Feet per Minute) per kW:                       │
│  • CFM = kW × 3160 / ΔT(°F)                                │
│  • At 20°F ΔT: ~158 CFM/kW                                 │
│  • At 35°F ΔT: ~90 CFM/kW                                  │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

### 4. High-Density AI/ML Infrastructure

```
┌─────────────────────────────────────────────────────────────┐
│              AI/ML RACK REQUIREMENTS                         │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  NVIDIA DGX H100 (Example)                                  │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • 8× H100 GPUs (700W each) = 5.6 kW               │    │
│  │  • 2× CPUs (350W each) = 0.7 kW                    │    │
│  │  • Memory, NVLink, networking = ~0.7 kW            │    │
│  │  • Total: ~7 kW per 4U system                       │    │
│  │  • 8 systems/rack = 56 kW + networking = ~60 kW    │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  POWER REQUIREMENTS:                                        │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • 3-phase 415V/480V to rack                        │    │
│  │  • 100A-200A per phase                              │    │
│  │  • 60-100 kW per rack                               │    │
│  │  • Redundant A/B feeds (2N)                         │    │
│  │  • High-efficiency PSUs (99%+)                      │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  COOLING REQUIREMENTS:                                      │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • Direct-to-chip liquid cooling MANDATORY          │    │
│  │  • Facility water: 40-45°C supply, 50-55°C return   │    │
│  │  • CDU (Coolant Distribution Unit) per row/rack     │    │
│  │  • Leak detection: rope, spot, flow monitoring      │    │
│  │  • Quick-disconnect fittings (dripless)             │    │
│  │  • Reservoir for thermal ride-through               │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  NETWORK IMPACT:                                            │
│  • NVLink/NVSwitch: 900 GB/s GPU-GPU (intra-node)         │
│  • InfiniBand/RoCE: 400-800G per GPU (inter-node)        │
│  • 8 GPUs × 800G = 6.4 Tbps per system                     │
│  • 8 systems = 51.2 Tbps rack uplink capacity              │
│  • Optical transceivers generate significant heat          │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

### 5. Monitoring & Management

#### DCIM / BMS Integration
```
┌─────────────────────────────────────────────────────────────┐
│              POWER & COOLING MONITORING                      │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  METRICS TO COLLECT:                                        │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  POWER:                                             │    │
│  │  • Per rack: kW, kVA, PF, Amps per phase           │    │
│  │  • Per outlet (switched PDU): W, kWh               │    │
│  │  • UPS: Load %, battery runtime, health            │    │
│  │  • Utility: kW, PF, harmonics, voltage             │    │
│  │  • PUE: Real-time, daily, monthly                  │    │
│  │                                                      │    │
│  │  COOLING:                                           │    │
│  │  • Cold aisle temp (multiple sensors)              │    │
│  │  • Hot aisle temp / ΔT                             │    │
│  │  • Humidity, dew point                             │    │
│  │  • CRAC/CRAH: fan speed, valve position, capacity  │    │
│  │  • Chilled water: supply/return temp, flow, ΔP     │    │
│  │  • CDU: flow rate, supply/return temp, pressure    │    │
│  │  • Leak detection: status, location                │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  ALERTING THRESHOLDS:                                       │
│  • Rack power > 80% circuit rating                         │
│  • Cold aisle temp > 27°C (A1) / 35°C (A2)                │
│  • ΔT > design + 5°C (airflow issue)                       │
│  • Humidity > 60% RH / < 20% RH                            │
│  • UPS battery < 10 min runtime                            │
│  • Leak detected                                           │
│  • CDU flow < 80% design                                    │
│                                                              │
│  TOOLS:                                                     │
│  • DCIM: Nlyte, Sunbird, Device42, NetBox (plugins)       │
│  • BMS: Johnson Controls, Schneider, Siemens, Honeywell   │
│  • Vendor: Vertiv Geist, Raritan, ServerTech, PDI          │
│  • Open Source: Prometheus + Grafana, OpenDCIM             │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Network Devices (switches, routers)** | [Module 11](../01-switch-architecture/README.md) | Power consumption, cooling needs |
| **Data Center Topologies** | [Module 11](../07-data-center-topologies/README.md) | Rack density drives power/cooling |
| **Cabling** | [Module 11](../06-cabling-structured-wiring/README.md) | Cable management affects airflow |
| **Out-of-Band Management** | [Module 11](../09-out-of-band-management/README.md) | Monitor power/cooling via OOB |

---

## 🧪 Practical Exercises

### Lab 1: Power Capacity Planning
```bash
#!/bin/bash
# Power Calculator for Rack Design

calculate_rack_power() {
    local servers=$1
    local server_watts=$2
    local switches=$3
    local switch_watts=$4
    local storage=$5
    local storage_watts=$6
    local overhead_pct=${7:-1.2}  # 20% overhead for fans, losses
    
    server_total=$((servers * server_watts))
    switch_total=$((switches * switch_watts))
    storage_total=$((storage * storage_watts))
    
    subtotal=$((server_total + switch_total + storage_total))
    total=$((subtotal * overhead_pct / 100))
    
    echo "=== Rack Power Calculation ==="
    echo "Servers: $servers × ${server_watts}W = ${server_total}W"
    echo "Switches: $switches × ${switch_watts}W = ${switch_total}W"
    echo "Storage: $storage × ${storage_watts}W = ${storage_total}W"
    echo "Subtotal: ${subtotal}W"
    echo "With ${overhead_pct}% overhead: ${total}W"
    
    # Circuit sizing (80% rule)
    echo ""
    echo "=== Circuit Sizing (208V, 3-phase) ==="
    amps=$((total * 1000 / (208 * 1.732 * 95 / 100)))  # 95% PF
    echo "Required: ${amps}A per phase"
    echo "Recommended circuit: $(( (amps + 19) / 20 * 20 ))A (round up to 20A increments)"
    
    # PUE impact
    for pue in 1.2 1.4 1.6; do
        facility=$((total * pue / 100))
        echo "PUE $pue: Facility power = ${facility}W"
    done
}

# Example: 20 servers @ 400W, 2 switches @ 300W, 4 storage @ 200W
calculate_rack_power 20 400 2 300 4 200 120
```

### Lab 2: Cooling CFM Calculation
```bash
# CFM per kW at various Delta-T
# CFM = kW × 3160 / ΔT(°F)

for dt in 15 20 25 30 35; do
    cfm=$(echo "scale=0; 10 * 3160 / $dt" | bc)
    echo "10 kW rack, ΔT ${dt}°F: ${cfm} CFM"
done

# Airflow per server (typical 1U: 50-100 CFM)
# 20 servers × 75 CFM = 1500 CFM required
# At ΔT 20°F: 10 kW needs 1580 CFM ✓
# At ΔT 15°F: 10 kW needs 2100 CFM ✗ (insufficient)
```

### Lab 3: PUE Monitoring Query (Prometheus)
```promql
# PUE = Total Facility Power / IT Equipment Power
# Assuming metrics:
# facility_power_watts (from BMS/PDU)
# it_equipment_power_watts (from rPDUs)

# Real-time PUE
facility_power_watts / it_equipment_power_watts

# Daily average PUE
avg_over_time(facility_power_watts[24h]) / avg_over_time(it_equipment_power_watts[24h])

# Alert: PUE > 1.5 for 1 hour
avg_over_time(facility_power_watts[1h]) / avg_over_time(it_equipment_power_watts[1h]) > 1.5

# Rack power utilization
rack_power_watts / (circuit_rating_amps * 208 * 1.732 * 0.8 * 0.95) * 100 > 80
```

### Lab 4: Thermal Imaging & Airflow Verification
```bash
# Using thermal camera (FLIR, Seek, or smartphone attachment)
# 1. Scan cold aisle: verify uniform temp, no hot spots
# 2. Scan hot aisle: verify containment, no leakage
# 3. Scan rack fronts: check for recirculation
# 4. Scan rack rears: check exhaust temps
# 5. Scan floor tiles: verify perforation % matches load
# 6. Scan CRAC/CRAH: coil temp, fan operation

# Key measurements:
# • Cold aisle: 18-27°C (target 22°C)
# • Hot aisle: < 35°C (target 30-32°C)
# • ΔT: 8-15°C
# • Rack intake variance: < 2°C across rack height
# • Hot spot at top of rack: indicates recirculation

# Smoke test (visual airflow verification):
# • Use smoke pencil or fog machine
# • Verify air enters cold aisle, exits hot aisle
# • Check for bypass airflow (around rack sides, under rack)
# • Verify blanking panels installed
```

---

## 📖 Further Reading

### Standards & Guidelines
- **ASHRAE TC 9.9** - Thermal Guidelines for Data Processing Environments
- **ISO/IEC 30134** - KPIs for Data Centre Energy Efficiency (PUE, WUE, CUE)
- **EU Code of Conduct for Data Centres** - Best practices
- **The Green Grid** - PUE, DCiE, water usage effectiveness

### Vendor Resources
- [Vertiv (formerly Emerson Network Power)](https://www.vertiv.com/) - UPS, thermal, rPDU
- [Schneider Electric APC](https://www.apc.com/) - UPS, cooling, PDU, DCIM
- [Eaton](https://www.eaton.com/) - UPS, PDU, power management
- [Raritan/Legrand](https://www.raritan.com/) - Intelligent PDU, KVM
- [Geist](https://www.geistglobal.com/) - PDU, environmental monitoring
- [CoolIT Systems](https://coolitsystems.com/) - Direct liquid cooling
- [Submer](https://submer.com/) - Immersion cooling

### Tools
- [NetBox](https://netbox.dev/) - DCIM with power/cooling modeling
- [OpenDCIM](https://www.opendcim.org/) - Open source DCIM
- [Prometheus + Grafana](https://prometheus.io/) - Monitoring stack
- [DCIM Power Calculator](https://www.vertiv.com/en-us/support/tools/) - Vendor calculators

---

## 🔄 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [← Data Center Topologies](../07-data-center-topologies/README.md) | [Module 11 Overview](../README.md) | [Out-of-Band Management →](../09-out-of-band-management/README.md) |

---

*Last Updated: 2024 | Module 11: Network Devices & Infrastructure*