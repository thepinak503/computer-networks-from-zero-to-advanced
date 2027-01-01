[Home](../../README.md)
> [Module 10: Wireless & Mobile Networks](../README.md)
> Emerging Wireless

[← Previous Topic](../11-wireless-planning-optimization/README.md)
[Module Index](../README.md)
[Next Topic →](../11-network-devices-and-infrastructure/README.md)

---

## ⚛️ Quantum Networking

### Quantum Key Distribution (QKD)

```mermaid
graph LR
    Alice[Alice\nSender] -->|Quantum Channel\nSingle Photons| Bob[Bob\nReceiver]
    Alice -->|Classical Channel\nAuthenticated| Bob
    
    Note right of Alice: Prepare qubits\nRandom basis
    Note right of Bob: Measure qubits\nRandom basis
    Note over Alice,Bob: Sifting → Error Correction → Privacy Amplification → Secret Key
```

### QKD Protocols

| Protocol | Principle | Distance | Rate |
|----------|-----------|----------|------|
| **BB84** | Polarization encoding | 100-200 km (fiber) | Mbps |
| **E91** | Entanglement (Ekert) | 100+ km | Lower |
| **CV-QKD** | Continuous variable | 50-100 km | Higher |
| **MDI-QKD** | Measurement-device-independent | 200+ km | Moderate |
| **Satellite QKD** | Free-space (Micius) | 1200+ km | Low |

### Quantum Network Stack

```
Application Layer: Quantum apps (voting, contracts, sensing)
Transport Layer:   Quantum teleportation, entanglement swapping
Network Layer:     Quantum routing, repeater chains
Link Layer:        Entanglement generation, purification
Physical Layer:    Photon sources, detectors, quantum memories
```

### Quantum Internet Timeline

| Milestone | Target |
|-----------|--------|
| **Metropolitan QKD** | 2025-2027 (commercial) |
| **Inter-city (500 km)** | 2028-2030 (trusted nodes) |
| **Quantum Repeaters** | 2030-2035 (entanglement swapping) |
| **Continental** | 2035-2040 (satellite + fiber) |
| **Global Quantum Internet** | 2040+ |

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Emerging Networking (Module 17)](../17-emerging-networking/README.md) | 6G | 6G research |
| [Emerging Networking (Module 17)](../17-emerging-networking/README.md) | Thz | THz communication |


<div align="center">
**[⬆ Back to Top](#emerging-wireless)** | **[📖 Module Index](../README.md)** | **[← Previous](../11-wireless-planning-optimization/README.md)** | **[Next →](../11-network-devices-and-infrastructure/README.md)**
</div>
