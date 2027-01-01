# Quantum Networking

> **Module 17: Emerging & Specialized Networking** → **Topic 1 of 8**

---

## Navigation

| Previous | Module Index | Next |
|:--------:|:------------:|:----:|
| — | [Module 17 Overview](../README.md) | [02 Interplanetary Networking](../02-interplanetary-networking/README.md) |

**Breadcrumb:** [Home](../../README.md) > [Module 17](../README.md) > Quantum Networking

---

## Related Topics

| Module | Topic | Connection |
|--------|-------|------------|
| [Module 03](../../03-physical-layer/README.md) | Physical Layer | Quantum signals, photonic qubits, fiber/waveguide propagation |
| [Module 09](../../09-network-security/README.md) | Cryptography | QKD (Quantum Key Distribution), post-quantum cryptography |
| [Module 10](../../10-wireless-and-mobile-networks/README.md) | Satellite & Space | Satellite QKD, free-space quantum channels |
| [Module 17](../07-network-coding-information-centric/README.md) | Network Coding | Quantum network coding, entanglement-assisted coding |

---

## Overview

Quantum networking leverages quantum mechanical phenomena—superposition, entanglement, and measurement—to enable communication capabilities impossible with classical networks. The field encompasses **Quantum Key Distribution (QKD)** for information-theoretic security, **quantum repeaters** for long-distance entanglement distribution, and the **quantum internet** for distributed quantum computing and sensing.

```mermaid
graph TB
    subgraph QKD[Quantum Key Distribution]
        Q1[Prepare & Measure] --> Q2[Sifting]
        Q2 --> Q3[Error Correction]
        Q3 --> Q4[Privacy Amplification]
        Q4 --> Q5[Secret Key]
    end

    subgraph Repeater[Quantum Repeaters]
        R1[Entanglement Swapping] --> R2[Entanglement Purification]
        R2 --> R3[Quantum Memory]
        R3 --> R4[Long-Distance Entanglement]
    end

    subgraph Internet[Quantum Internet Stack]
        I1[Application: Distributed QC, Sensing, Clock Sync]
        I2[Transport: Quantum Teleportation, Entanglement Routing]
        I3[Network: Entanglement Distribution, Routing]
        I4[Link: QKD, Entanglement Generation]
        I5[Physical: Photons, Matter Qubits, Quantum Memories]
    end

    QKD -.-> Repeater
    Repeater -.-> Internet
```

---

## Key Concepts

### 1. Quantum Key Distribution (QKD)

| Protocol | Year | Basis | Key Feature |
|----------|------|-------|-------------|
| **BB84** | 1984 | 4 polarization states | First practical QKD, prepare-and-measure |
| **E91** | 1991 | Entangled pairs (EPR) | Entanglement-based, device-independent potential |
| **B92** | 1992 | 2 non-orthogonal states | Simplified BB84, fewer states |
| **COW** | 2004 | Coherent pulses | Differential phase, robust for fiber |
| **TF-QKD** | 2018 | Twin-field | Measurement-device-independent, >500 km |

<details>
<summary><strong>BB84 Protocol Steps</strong></summary>

```mermaid
sequenceDiagram
    participant Alice
    participant Quantum_Channel
    participant Bob
    participant Classical_Channel

    Alice->>Quantum_Channel: Random bits + random bases (H/V, D/A)
    Quantum_Channel-->>Bob: Measure in random bases
    Bob->>Classical_Channel: Announce bases used
    Alice->>Classical_Channel: Announce matching bases
    Classical_Channel->>Alice: Sifted key (matching bases only)
    Classical_Channel->>Bob: Sifted key
    Alice->>Bob: Error correction (Cascade/LDPC)
    Alice->>Bob: Privacy amplification
    Note over Alice,Bob: Final secret key
```
</details>

### 2. Quantum Repeaters & Entanglement Distribution

The fundamental challenge: **no-cloning theorem** prevents direct amplification of quantum signals.

```mermaid
graph LR
    A[Node A] -.->|Entanglement| B[Quantum Memory]
    B -.->|Entanglement Swapping| C[Quantum Memory]
    C -.->|Entanglement| D[Node B]
    
    subgraph Purification
        P1[Noisy EPR Pairs] --> P2[Entanglement Purification]
        P2 --> P3[High-Fidelity EPR Pair]
    end
```

**Key Components:**
- **Quantum Memories**: Store qubits (trapped ions, NV centers, atomic ensembles, rare-earth doped crystals)
- **Entanglement Swapping**: Bell-state measurement on two entangled pairs creates entanglement between outer nodes
- **Entanglement Purification**: Distill high-fidelity pairs from multiple noisy pairs

### 3. Quantum Network Stack (QIRG Architecture)

```
┌─────────────────────────────────────┐
│        Application Layer            │  Distributed QC, Sensing, Clock Sync
├─────────────────────────────────────┤
│        Transport Layer              │  Teleportation, Entanglement Routing
├─────────────────────────────────────┤
│         Network Layer               │  Entanglement Distribution, Routing
├─────────────────────────────────────┤
│          Link Layer                 │  QKD, Entanglement Generation, Heralding
├─────────────────────────────────────┤
│         Physical Layer              │  Photons, Matter Qubits, Quantum Memories
└─────────────────────────────────────┘
```

---

## Quantum Network Protocols

### Entanglement-Based Protocols

| Protocol | Purpose | Mechanism |
|----------|---------|-----------|
| **Teleportation** | Transmit unknown quantum state | Bell measurement + classical communication + correction |
| **Superdense Coding** | Send 2 classical bits via 1 qubit | Pre-shared entanglement + encoding + Bell measurement |
| **Entanglement Swapping** | Extend entanglement distance | Joint Bell measurement on adjacent pairs |
| **Quantum Relay** | Extend QKD distance | Trusted node or measurement-device-independent |

### Routing in Quantum Networks

```mermaid
flowchart TD
    A[Entanglement Request] --> B{Path Available?}
    B -->|Yes| C[Reserve Quantum Memories]
    B -->|No| D[Path Discovery / Entanglement Generation]
    C --> E[Generate Elementary Links]
    D --> E
    E --> F[Entanglement Swapping]
    F --> G[Purification if Needed]
    G --> H[Deliver End-to-End Entanglement]
    H --> I[Application Use: Teleportation/QKD]
```

---

## Current Implementations & Testbeds

| Network | Location | Distance | Technology | Status |
|---------|----------|----------|------------|--------|
| **Beijing-Shanghai** | China | 2,000 km | Trusted-node QKD | Operational (2017) |
| **Micius Satellite** | Global | 7,600 km | Satellite QKD | Operational (2016) |
| **Tokyo QKD Network** | Japan | 100+ km | Multi-protocol | Operational |
| **Dutch Quantum Network** | Netherlands | 50 km | Entanglement-based | Research |
| **QNET (US)** | Chicago/Boston | 100+ km | Multi-node | Research |
| **Quantum Internet Alliance** | EU | Pan-European | Full stack | Research |

---

## Challenges & Open Problems

| Challenge | Description | Approaches |
|-----------|-------------|------------|
| **Quantum Memory Lifetime** | Coherence times ~ms–s, need hours | Error correction, better materials, spin-photon interfaces |
| **Entanglement Rate** | Low generation rates (Hz–kHz) | Multiplexing, deterministic sources, cavity QED |
| **Loss in Fiber** | 0.2 dB/km limits direct QKD to ~100-200 km | Quantum repeaters, satellite links, TF-QKD |
| **Standardization** | ETSI QKD, IETF QIRG, ITU-T SG13 | Active standardization efforts |
| **Integration** | Classical + quantum co-existence | Wavelength division multiplexing, shared infrastructure |

---

## Mathematical Foundations

### Fidelity & Entanglement Quality

<details>
<summary><strong>Key Metrics</strong></summary>

**Fidelity** with respect to target Bell state $|\Phi^+\rangle = \frac{|00\rangle + |11\rangle}{\sqrt{2}}$:
$$F = \langle\Phi^+|\rho|\Phi^+\rangle$$

**Entanglement of Formation** (cost to create):
$$E_F(\rho) = \min \sum_i p_i S(\rho_A^i)$$

**Secret Key Rate** (Devetak-Winter bound):
$$R \geq I(A:B) - \min\{I(A:E), I(B:E)\}$$

For BB84 with single photons:
$$R = q \cdot \left[1 - H_2(e) - H_2(e)\right] = q \cdot [1 - 2H_2(e)]$$

Where $q$ is sifting factor (1/2 for BB84), $e$ is QBER.
</details>

---

## Practical Exercise

### Simulate BB84 Key Exchange

```python
import random
import hashlib

def bb84_simulate(n_bits=1000, eve_present=False):
    """Simulate BB84 QKD with optional eavesdropper."""
    # Alice generates random bits and bases
    alice_bits = [random.randint(0, 1) for _ in range(n_bits)]
    alice_bases = [random.randint(0, 1) for _ in range(n_bits)]  # 0=Z, 1=X
    
    # Eve intercept-resend attack
    if eve_present:
        eve_bases = [random.randint(0, 1) for _ in range(n_bits)]
        eve_bits = []
        for i in range(n_bits):
            if eve_bases[i] == alice_bases[i]:
                eve_bits.append(alice_bits[i])
            else:
                eve_bits.append(random.randint(0, 1))
        # Eve resends
        bob_bases = [random.randint(0, 1) for _ in range(n_bits)]
        bob_bits = []
        for i in range(n_bits):
            if bob_bases[i] == eve_bases[i]:
                bob_bits.append(eve_bits[i])
            else:
                bob_bits.append(random.randint(0, 1))
    else:
        # Direct transmission (ideal)
        bob_bases = [random.randint(0, 1) for _ in range(n_bits)]
        bob_bits = alice_bits.copy()
    
    # Sifting
    matching = [i for i in range(n_bits) if alice_bases[i] == bob_bases[i]]
    sifted_alice = [alice_bits[i] for i in matching]
    sifted_bob = [bob_bits[i] for i in matching]
    
    # Error rate
    errors = sum(1 for a, b in zip(sifted_alice, sifted_bob) if a != b)
    qber = errors / len(sifted_alice) if sifted_alice else 0
    
    return {
        'raw_bits': n_bits,
        'sifted_bits': len(sifted_alice),
        'qber': qber,
        'secure': qber < 0.11  # BB84 threshold
    }

# Run simulation
print("No Eve:", bb84_simulate(eve_present=False))
print("With Eve:", bb84_simulate(eve_present=True))
```

---

## Further Reading

- **Quantum Network Explorer (QNE)**: [qne.quantum-network.com](https://qne.quantum-network.com)
- **IETF QIRG**: [Quantum Internet Research Group](https://datatracker.ietf.org/rg/qirg/)
- **ETSI QKD Standards**: [ETSI ISG-QKD](https://www.etsi.org/technologies/quantum-key-distribution)
- **Quantum Internet Alliance**: [quantum-internet.team](https://quantum-internet.team)
- **Textbook**: "Quantum Computation and Quantum Information" by Nielsen & Chuang

---

## Summary Checklist

- [ ] Understand QKD protocols (BB84, E91, TF-QKD)
- [ ] Explain quantum repeater architecture (memories, swapping, purification)
- [ ] Describe quantum network stack layers
- [ ] Compare trusted-node vs. measurement-device-independent QKD
- [ ] Identify current testbeds and their limitations
- [ ] Calculate secret key rates for given QBER
- [ ] Analyze entanglement fidelity requirements for applications

---

*Next: [Interplanetary Networking](../02-interplanetary-networking/README.md) — Networking across the solar system with delay-tolerant architectures.*