[Home](../../README.md)
> [Module 17: Emerging & Specialized Networking](../README.md)
> Underwater Acoustic Networks (UAN)

[← Previous Topic](../02-interplanetary-networking/README.md)
[Module Index](../README.md)
[Next Topic →](../04-molecular-nanoscale-communication/README.md)

---

# Underwater Acoustic Networks (UAN)

> **Module 17: Emerging & Specialized Networking** → **Topic 3 of 8**

---

## Overview

Underwater Acoustic Networks enable communication in oceans, lakes, and rivers where **electromagnetic waves attenuate rapidly** (skin depth ~cm at GHz). **Sound waves** propagate kilometers but with **extreme physics**: low speed of sound (~1500 m/s), high latency, severe multipath, Doppler spread, and frequency-dependent attenuation.

```mermaid
graph TB
    subgraph Surface[Surface Segment]
        S1[Buoys / Gateways] 
        S2[Satellite Link]
        S3[Shore Station]
    end

    subgraph Water[Water Column]
        W1[AUVs / Gliders]
        W2[Fixed Sensors]
        W3[Moored Arrays]
        W4[Seafloor Nodes]
    end

    subgraph Physics[Acoustic Physics]
        P1[Speed: ~1500 m/s]
        P2[Attenuation: f² dependence]
        P3[Multipath: Surface/Bottom bounce]
        P4[Doppler: Platform + Current]
        P5[Noise: Shipping, Snapping Shrimp, Thermal]
    end

    S1 <-->|Acoustic Modem| W1
    S1 <-->|Acoustic Modem| W2
    W1 <-->|Ad-hoc| W3
    W3 <-->|Long-range| W4
    Physics -.->|Constraints all links| S1
```

---

## Acoustic Channel Physics

### Propagation Loss (Thorpe Model)

$$TL(f, r) = 20\log_{10}(r) + \alpha(f) \cdot r + A$$

| Component | Formula | Typical Value |
|-----------|---------|---------------|
| **Spreading Loss** | $20\log_{10}(r)$ (spherical) / $10\log_{10}(r)$ (cylindrical) | 60-80 dB @ 1 km |
| **Absorption** | $\alpha(f) \approx 0.11\frac{f^2}{1+f^2} + 44\frac{f^2}{4100+f^2} + 2.75\times10^{-4}f^2 + 0.003$ (dB/km) | 0.5 dB/km @ 1 kHz, 50 dB/km @ 100 kHz |
| **Anomalies** | $A$ (shadow zones, convergence zones) | ±10-20 dB |

### Bandwidth-Distance Trade-off

| Distance | Frequency Band | Bandwidth | Data Rate |
|----------|----------------|-----------|-----------|
| **Very Long** (10-100 km) | 1-10 kHz | 1-5 kHz | 100 bps - 5 kbps |
| **Long** (1-10 km) | 10-30 kHz | 5-15 kHz | 5-20 kbps |
| **Medium** (100 m - 1 km) | 30-100 kHz | 20-50 kHz | 50-200 kbps |
| **Short** (<100 m) | 100-500 kHz | 100+ kHz | 1-10 Mbps |

---

## Channel Impairments

```mermaid
graph TB
    subgraph Impairments[Underwater Channel Impairments]
        I1[Multipath Spread\n1-100 ms\nISI: Inter-Symbol Interference]
        I2[Doppler Spread\n10-500 Hz\nTime-varying channel]
        I3[Frequency-Dependent\nAttenuation\nLow-pass characteristic]
        I4[Ambient Noise\nShipping, Biological,\nThermal, Seismic]
        I5[Shadow Zones\nRefraction by\nSound Speed Profile]
    end
```

### Sound Speed Profile (SSP)

$$c(z) = 1449 + 4.6T + 0.055T^2 + 1.3(S-35) + 0.016z$$

Where $T$=temperature (°C), $S$=salinity (ppt), $z$=depth (m)

**Effects:**
- **Refraction**: Rays bend toward lower sound speed
- **Shadow Zones**: Regions unreachable by direct rays
- **Convergence Zones**: Focused energy at specific ranges
- **Surface Duct**: Trapped propagation near surface

---

## UAN Protocol Stack

```mermaid
graph TB
    subgraph App[Application]
        A1[Ocean Monitoring]
        A2[AUV Control]
        A3[Tsunami Warning]
        A4[Offshore Ops]
    end

    subgraph Net[Network Layer]
        N1[Routing: VBF, DBR,\nHydrocast, Vector-based]
        N2[Addressing: Geographic,\nDepth-based, ID-based]
    end

    subgraph MAC[MAC Layer]
        M1[Contention: MACA-U,\nT-Lohi, Slotted FAMA]
        M2[Reservation: TDMA,\nCDMA, FDMA]
        M3[Handshake: RTS/CTS\nwith long propagation]
    end

    subgraph PHY[Physical Layer]
        P1[Modulation: OFDM,\nFSK, PSK, Chirp]
        P2[Equalization: DFE,\nOFDM, Sparse]
        P3[Coding: LDPC,\nTurbo, Fountain]
        P4[Sync: Preamble,\nPilot tones]
    end

    App --> Net
    Net --> MAC
    MAC --> PHY
```

---

## MAC Protocols for UAN

### Challenge: Long Propagation Delay

| Protocol | Type | Key Idea | Pros | Cons |
|----------|------|----------|------|------|
| **MACA-U** | Contention | RTS/CTS with propagation delay compensation | Handles long delay | Overhead, collisions at sender |
| **T-Lohi** | Contention | Tone-based, low duty cycle | Low energy | Low throughput |
| **Slotted FAMA** | Contention | Floor acquisition with slots | Reduces collisions | Synchronization needed |
| **UW-MAC** | Reservation | TDMA with guard times | Deterministic | Inflexible, sync overhead |
| **SFAMA** | Hybrid | Slotted FAMA + polling | Balanced | Complex |

```mermaid
sequenceDiagram
    participant A as Node A
    participant B as Node B
    Note over A,B: Propagation delay: τ = d/1500

    A->>B: RTS (includes τ estimate)
    B-->>A: CTS (after τ + processing)
    Note over A,B: Data fits in CTS-to-DATA window
    A->>B: DATA
    B-->>A: ACK
```

---

## Routing Protocols

### Vector-Based Forwarding (VBF)

**Concept**: Forward packets within a **routing pipe** (cylinder) from source to destination.

```mermaid
graph LR
    S[Source] -->|Routing Pipe| D[Destination]
    
    subgraph Pipe[Routing Pipe Radius R]
        N1[Node 1\nIn pipe: Forward]
        N2[Node 2\nIn pipe: Forward]
        N3[Node 3\nOut of pipe: Drop]
    end
```

**Forwarding condition**: Node forwards if its perpendicular distance to S-D line < threshold $R$.

### Depth-Based Routing (DBR)

**Concept**: Forward toward **shallower depth** (toward surface/gateway).

| Metric | Formula | Use Case |
|--------|---------|----------|
| **Depth Difference** | $\Delta d = d_{current} - d_{neighbor}$ | Positive = forward |
| **Holding Time** | $T_{hold} = \frac{\Delta d_{max} - \Delta d}{\Delta d_{max}} \cdot T_{max}$ | Smaller depth diff = shorter wait |

### Hydrocast

**Concept**: **Pressure/depth** as routing metric + **vector** toward destination.

---

## Physical Layer Techniques

### Modulation Comparison

| Modulation | Bandwidth Efficiency | Doppler Resilience | Complexity | Typical Use |
|------------|---------------------|-------------------|------------|-------------|
| **FSK** (M-FSK) | Low (0.5-1 bps/Hz) | High | Low | Long-range, low SNR |
| **PSK** (BPSK/QPSK) | Medium (1-2 bps/Hz) | Medium | Medium | Medium range |
| **OFDM** | High (2-6 bps/Hz) | Low (needs CP) | High | Short-range, high rate |
| **Chirp/Spread Spectrum** | Low | Very High | Medium | Harsh channels, ranging |
| **Single-Carrier + DFE** | Medium-High | Medium | Medium | Balanced |

### OFDM for UAN (Challenges & Solutions)

| Challenge | Solution |
|-----------|----------|
| **Long Multipath** (10-100 ms) | Long Cyclic Prefix (20-50% overhead) |
| **Doppler Spread** | Pilot-aided estimation, ICI cancellation |
| **Frequency Nulls** | Adaptive bit loading, coded OFDM |
| **PAPR** | Clipping, tone reservation, SC-FDE alternative |

---

## Network Coding in UAN

**Why**: High loss, asymmetric links, broadcast nature → **Fountain codes** (LT, Raptor) ideal.

```mermaid
flowchart TD
    A[Source: k packets] --> B[Encode: Infinite stream\nof coded packets]
    B --> C[Broadcast to\nneighbors]
    C --> D[Node collects\nany k' ≈ k packets]
    D --> E[Decode: Original k packets]
    
    subgraph Benefit[Benefits]
        B1[No ACK/NACK needed]
        B2[Robust to loss\npattern]
        B3[Natural multicast]
        B4[Rateless: adapt to\nchannel quality]
    end
```

---

## Applications & Deployments

| Application | Requirements | Example Deployments |
|-------------|--------------|---------------------|
| **Ocean Observing** | Long-term, low rate, reliable | Argo floats, cabled observatories (NEPTUNE, OOI) |
| **AUV/ROV Control** | Medium rate, low latency (relatively) | WHOI Nereus, MBARI Dorado, Kongsberg HUGIN |
| **Tsunami Warning** | High reliability, low latency | DART buoys (NOAA), S-net (Japan) |
| **Offshore Industry** | Reliable, secure, medium rate | Equinor, Shell subsea monitoring |
| **Defense/ASW** | Stealth, low probability of intercept | US Navy SWARMS, NATO CMRE |
| **Aquaculture** | Low cost, short range, many nodes | Salmon farm monitoring (Norway, Chile) |

---

## Standards & Organizations

| Standard/Org | Scope | Key Documents |
|--------------|-------|---------------|
| **IEEE 802.15.4z** | UWB ranging (air) | Not directly UAN |
| **IEEE 802.11** | WiFi (air) | Reference only |
| **IETF** | DTN, TCPCL, LTP | RFC 4838, 5326, 7242 |
| **ANEP** | Acoustic Network Protocol | NATO STANAG 4748 |
| **WHOI** | Micro-modem, protocols | Open-source modem |
| **SUNSET** | FP7 EU project | UAN protocol stack |
| **UNET** | Singapore/A*STAR | Simulation + real testbed |

---

## Mathematical Models

### Capacity of Underwater Acoustic Channel

<details>
<summary><strong>Shannon Capacity with Frequency-Dependent SNR</strong></summary>

$$C = \int_{f_1}^{f_2} \log_2\left(1 + \frac{P(f) |H(f)|^2}{N(f)}\right) df$$

Where:
- $H(f) = \frac{1}{r} e^{-\alpha(f)r/20} e^{-j2\pi f \tau(r)}$ (channel response)
- $N(f) = N_{thermal}(f) + N_{shipping}(f) + N_{bio}(f) + N_{seismic}(f)$
- $P(f)$ = transmit power spectral density (subject to $\int P(f)df \leq P_{total}$)

**Optimal power allocation**: Water-filling over frequency:
$$P^*(f) = \max\left(0, \nu - \frac{N(f)}{|H(f)|^2}\right)$$

Result: Capacity heavily skewed to **low frequencies** (1-20 kHz) for long range.
</details>

### Optimal Packet Size Trade-off

$$L^* = \arg\max_L \frac{L(1-P_e(L))}{T_{prop} + L/R + T_{overhead}}$$

Where $P_e(L) \approx 1 - (1-p_b)^L$ increases with packet length.

---

## Practical Exercise

### Simulate UAN Link Budget

```python
import numpy as np

def absorption_coeff(f_khz):
    """Francois-Garrison absorption (dB/km)"""
    f = f_khz * 1e3
    # Simplified: Ainslie & McColm
    boric = 0.106 * (f/1000)**2 / (1 + (f/1000)**2)
    magnesium = 0.52 * (1 + f/1000) * (f/1000)**2 / (1 + (f/1000)**2)
    sulfuric = 0.00049 * f**2
    return boric + magnesium + sulfuric  # dB/km

def tl_thorpe(f_khz, r_km, spreading='spherical'):
    """Transmission loss (dB)"""
    alpha = absorption_coeff(f_khz)
    if spreading == 'spherical':
        spread = 20 * np.log10(r_km * 1000)
    else:
        spread = 10 * np.log10(r_km * 1000)
    return spread + alpha * r_km

def snr_estimate(f_khz, r_km, tx_power_w=10, noise_db=50, bw_hz=5000):
    """Estimate SNR (dB)"""
    tl = tl_thorpe(f_khz, r_km)
    tx_db = 10 * np.log10(tx_power_w * 1000)  # mW to dBm
    rx_db = tx_db - tl
    noise_db_hz = noise_db - 10 * np.log10(bw_hz)
    return rx_db - noise_db_hz

# Example: 10 km link at 15 kHz
for f in [5, 15, 30, 50]:
    snr = snr_estimate(f, 10, tx_power_w=10, bw_hz=5000)
    print(f"{f} kHz @ 10 km: TL={tl_thorpe(f, 10):.1f} dB, SNR={snr:.1f} dB")
```

---

## Summary Checklist

- [ ] Explain why EM waves don't work underwater
- [ ] Derive transmission loss: spreading + absorption + anomalies
- [ ] Compare UAN MAC protocols (MACA-U, T-Lohi, FAMA)
- [ ] Describe VBF, DBR, Hydrocast routing
- [ ] Analyze OFDM challenges in UAN (multipath, Doppler)
- [ ] Explain why fountain codes suit UAN
- [ ] Calculate link budget for given distance/frequency/power
- [ ] Identify major noise sources and their spectra

---

*Next: [Molecular & Nanoscale Communication](../04-molecular-nanoscale-communication/README.md) — Communication at the molecular level using chemical signals.*

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Physical Layer (Module 03)](../03-physical-layer/README.md) | Wireless Physical | Acoustic PHY |
| [Transport Layer (Module 07)](../07-transport-layer/README.md) | Dccp | DTN transport |
| [Wireless & Mobile (Module 10)](../10-wireless-and-mobile-networks/README.md) | Iot | Underwater IoT |
| [Transport Layer (Module 07)](../07-transport-layer/README.md) | Quic | FEC in QUIC |
| [Performance (Module 12)](../12-network-performance/README.md) | Congestion | Coding for congestion |


<div align="center">
**[⬆ Back to Top](#underwater-acoustic-networks-uan)** | **[📖 Module Index](../README.md)** | **[← Previous](../02-interplanetary-networking/README.md)** | **[Next →](../04-molecular-nanoscale-communication/README.md)**
</div>
