# Module 03: Physical Layer

> **Prerequisites**: [Module 02: Network Models](../02-network-models/README.md)  
> **Estimated Time**: 6-8 hours  
> **Next Module**: [04-data-link-layer](../04-data-link-layer/README.md)

---

## 🎯 Learning Objectives

By the end of this module, you will be able to:

- [ ] Distinguish analog vs digital signals and their properties
- [ ] Explain signal encoding: line coding, block coding, scrambling
- [ ] Describe modulation techniques: ASK, FSK, PSK, QAM
- [ ] Compare transmission media: twisted pair, coax, fiber, wireless
- [ ] Apply Nyquist and Shannon capacity theorems
- [ ] Understand multiplexing: FDM, TDM, WDM

---

## 📚 Table of Contents

| # | Topic | Status | Key Concepts |
|---|-------|--------|--------------|
| 03.1 | [Introduction to Physical Communication](intro-physical-communication/README.md) | 📋 Planned | Bits on media, signals, propagation |
| 03.2 | [Analog and Digital Signals](analog-digital-signals/README.md) | 📋 Planned | Continuous vs discrete, periodic vs aperiodic |
| 03.3 | [Periodic and Non-Periodic Signals](periodic-nonperiodic-signals/README.md) | 📋 Planned | Sine waves, Fourier analysis |
| 03.4 | [Sine Waves](sine-waves/README.md) | 📋 Planned | Amplitude, frequency, phase, wavelength |
| 03.5 | [Amplitude, Frequency, Phase](amplitude-frequency-phase/README.md) | 📋 Planned | Signal parameters, measurement |
| 03.6 | [Wavelength](wavelength/README.md) | 📋 Planned | λ = v/f, medium dependency |
| 03.7 | [Time and Frequency Domains](time-frequency-domains/README.md) | 📋 Planned | Fourier transform, spectrum |
| 03.8 | [Bit Rate](bit-rate/README.md) | 📋 Planned | bps, bandwidth relationship |
| 03.9 | [Baud Rate](baud-rate/README.md) | 📋 Planned | Symbols/sec vs bits/sec |
| 03.10 | [Bandwidth (Physical)](bandwidth-physical/README.md) | 📋 Planned | Hz, channel capacity |
| 03.11 | [Signal Encoding](signal-encoding/README.md) | 📋 Planned | Digital→signal conversion |
| 03.12 | [Line Coding](line-coding/README.md) | 📋 Planned | NRZ, Manchester, Differential Manchester |
| 03.13 | [NRZ](nrz/README.md) | 📋 Planned | Non-Return-to-Zero, variants |
| 03.14 | [Manchester Encoding](manchester-encoding/README.md) | 📋 Planned | Self-clocking, Ethernet 10BASE-T |
| 03.15 | [Differential Manchester](differential-manchester/README.md) | 📋 Planned | Token Ring, noise immunity |
| 03.16 | [Block Coding](block-coding/README.md) | 📋 Planned | 4B/5B, 8B/10B, synchronization |
| 03.17 | [Scrambling](scrambling/README.md) | 📋 Planned | B8ZS, HDB3, long-distance |
| 03.18 | [Modulation](modulation/README.md) | 📋 Planned | Digital→analog for transmission |
| 03.19 | [ASK](ask/README.md) | 📋 Planned | Amplitude Shift Keying |
| 03.20 | [FSK](fsk/README.md) | 📋 Planned | Frequency Shift Keying |
| 03.21 | [PSK](psk/README.md) | 📋 Planned | Phase Shift Keying, BPSK, QPSK |
| 03.22 | [QAM](qam/README.md) | 📋 Planned | Quadrature Amplitude Modulation |
| 03.23 | [Digital and Analog Transmission](digital-analog-transmission/README.md) | 📋 Planned | Baseband vs passband |
| 03.24 | [Serial and Parallel Communication](serial-parallel-communication/README.md) | 📋 Planned | Single vs multiple lanes |
| 03.25 | [Synchronous and Asynchronous](synchronous-asynchronous/README.md) | 📋 Planned | Clock recovery, start/stop bits |
| 03.26 | [Simplex, Half-Duplex, Full-Duplex](simplex-half-full-duplex/README.md) | 📋 Planned | Directionality modes |
| 03.27 | [Multiplexing](multiplexing/README.md) | 📋 Planned | Sharing medium, FDM/TDM/WDM |
| 03.28 | [FDM](fdm/README.md) | 📋 Planned | Frequency Division Multiplexing |
| 03.29 | [TDM](tdm/README.md) | 📋 Planned | Time Division Multiplexing |
| 03.30 | [WDM](wdm/README.md) | 📋 Planned | Wavelength Division Multiplexing |
| 03.31 | [Noise](noise/README.md) | 📋 Planned | Thermal, intermodulation, crosstalk, impulse |
| 03.32 | [Attenuation](attenuation/README.md) | 📋 Planned | Signal loss, dB, repeaters |
| 03.33 | [Distortion](distortion/README.md) | 📋 Planned | Delay distortion, nonlinear |
| 03.34 | [Signal-to-Noise Ratio (SNR)](snr/README.md) | 📋 Planned | SNR, dB, quality metric |
| 03.35 | [Nyquist Theorem](nyquist-theorem/README.md) | 📋 Planned | Noiseless channel capacity |
| 03.36 | [Shannon Capacity Theorem](shannon-capacity/README.md) | 📋 Planned | Noisy channel theoretical limit |
| 03.37 | [Transmission Impairments](transmission-impairments/README.md) | 📋 Planned | Attenuation, distortion, noise combined |
| 03.38 | [Transmission Media](transmission-media-physical/README.md) | 📋 Planned | Guided vs unguided taxonomy |
| 03.39 | [Twisted-Pair Cable](twisted-pair-cable/README.md) | 📋 Planned | UTP/STP, categories (Cat5e-Cat8) |
| 03.40 | [Coaxial Cable](coaxial-cable/README.md) | 📋 Planned | RG-6, RG-58, broadband vs baseband |
| 03.41 | [Fiber-Optic Cable](fiber-optic-cable/README.md) | 📋 Planned | SMF, MMF, core/cladding, modes |
| 03.42 | [Radio Waves](radio-waves/README.md) | 📋 Planned | LF-HF-VHF-UHF-SHF-EHF, propagation |
| 03.43 | [Microwaves](microwaves/README.md) | 📋 Planned | Line-of-sight, terrestrial/satellite |
| 03.44 | [Infrared](infrared/README.md) | 📋 Planned | Short-range, line-of-sight |
| 03.45 | [Satellite Communication](satellite-communication/README.md) | 📋 Planned | GEO, MEO, LEO, latency, footprint |
| 03.46 | [Repeaters and Physical-Layer Equipment](repeaters-physical-equipment/README.md) | 📋 Planned | Repeaters, hubs, media converters |

---

## 🔑 Key Terms Introduced

| Term | Definition | Module Reference |
|------|------------|------------------|
| **Signal** | Physical representation of data | 03.1 |
| **Bandwidth (Hz)** | Frequency range of channel | 03.10 |
| **Bit Rate** | Bits per second transmitted | 03.8 |
| **Baud Rate** | Symbols per second | 03.9 |
| **Line Coding** | Digital data → digital signal | 03.12 |
| **Modulation** | Digital data → analog signal | 03.18 |
| **Multiplexing** | Multiple signals on one medium | 03.27 |
| **Nyquist Rate** | 2×bandwidth for noiseless channel | 03.35 |
| **Shannon Capacity** | Bandwidth × log₂(1+SNR) | 03.36 |
| **Attenuation** | Signal power loss over distance | 03.32 |
| **SNR** | Signal power / Noise power | 03.34 |

---

## 📐 Mermaid Diagrams

| Diagram | Description | File |
|---------|-------------|------|
| Signal Properties | Amplitude, frequency, phase visualization | `diagrams/signal-properties.mmd` |
| Line Coding Comparison | NRZ, Manchester, Diff Manchester waveforms | `diagrams/line-coding.mmd` |
| Modulation Constellations | ASK, FSK, PSK, QAM diagrams | `diagrams/modulation-constellations.mmd` |
| Multiplexing Types | FDM, TDM, WDM visual comparison | `diagrams/multiplexing.mmd` |
| Fiber Optic Modes | Single-mode vs multi-mode propagation | `diagrams/fiber-modes.mmd` |
| Shannon-Nyquist | Capacity curves, SNR vs bitrate | `diagrams/shannon-nyquist.mmd` |
| Media Comparison | Bandwidth, distance, cost comparison | `diagrams/media-comparison.mmd` |

---

## 🧪 Lab Exercises

| Lab | Description | Skills Practiced |
|-----|-------------|------------------|
| [Lab 03.1: Signal Analysis](../labs/03-signal-analysis/README.md) | Oscilloscope/spectrum analyzer basics | Signal measurement |
| [Lab 03.2: Cable Testing](../labs/03-cable-testing/README.md) | TDR, certification tester | Media verification |
| [Lab 03.3: Wi-Fi Spectrum](../labs/03-wifi-spectrum/README.md) | Channel analysis, interference | Wireless physical layer |

---

## 📖 Further Reading

### Standards
- [IEEE 802.3](https://standards.ieee.org/ieee/802.3/) — Physical layer specs per Ethernet variant
- [TIA/EIA-568](https://www.tiaonline.org/) — Structured cabling standards
- [ITU-T G.652](https://www.itu.int/rec/T-REC-G.652) — Standard single-mode fiber

### Textbooks
- Kurose & Ross, Ch. 1 (Physical media)
- Tanenbaum & Wetherall, Ch. 2 (Physical layer)
- Stallings, *Data and Computer Communications*, Ch. 3-4

### Reference
- [Shannon, C. E. (1948). A Mathematical Theory of Communication](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf)
- [Nyquist, H. (1924). Certain Factors Affecting Telegraph Speed](https://www.bell-labs.com/usr/nyquist/)

---

## ✅ Completion Checklist

- [ ] All 46 topics written with 16-section structure
- [ ] All Mermaid diagrams created and validated
- [ ] Cross-references to Modules 02, 04, 10 working
- [ ] Glossary terms added to [GLOSSARY.md](../GLOSSARY.md)
- [ ] IEEE/ITU references added to [REFERENCES.md](../REFERENCES.md)
- [ ] Lab exercises created and tested
- [ ] Peer review completed

---

## 🔗 Cross-References

| Topic | Related Modules | Connection |
|-------|----------------|------------|
| Signals & Encoding | [Module 02](../02-network-models/README.md#026-physical-layer-l1), [Module 04](../04-data-link-layer/README.md#0421-media-access-control-mac) | Physical layer service to Data Link layer |
| Transmission Media (Copper/Fiber/Wireless) | [Module 04](../04-data-link-layer/README.md#0430-ethernet), [Module 10](../10-wireless-and-mobile-networks/README.md), [Module 11](../11-network-devices-and-infrastructure/README.md#116-optics--transceivers) | Media → Ethernet → Wi-Fi/Cellular → Optics |
| Multiplexing (FDM/TDM/WDM) | [Module 04](../04-data-link-layer/README.md#0429-channelization), [Module 10](../10-wireless-and-mobile-networks/README.md#101-wireless-fundamentals) | Physical multiplexing → MAC channelization → OFDMA |
| Shannon/Nyquist Capacity | [Module 12](../12-network-performance/README.md#121-performance-fundamentals) | Theoretical limits → practical performance engineering |
| Physical Layer Standards | [Module 11](../11-network-devices-and-infrastructure/README.md#116-optics--transceivers), [Module 16](../16-advanced-networking/README.md#03-p4-data-plane-programming) | Ethernet PHY → Optics → Programmable PHY |

---



<div align="center">

**[⬆ Back to Top](#module-03-physical-layer)** | **[📖 Previous Module](../02-network-models/README.md)** | **[📖 Next Module →](../04-data-link-layer/README.md)** | **[🏠 Repository Root](../README.md)**

</div>