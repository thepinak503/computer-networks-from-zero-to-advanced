# Neuromorphic & Brain-Computer Interfaces

> **Module 17: Emerging & Specialized Networking** → **Topic 5 of 8**

---

## Navigation

| Previous | Module Index | Next |
|:--------:|:------------:|:----:|
| [04 Molecular & Nanoscale Communication](../04-molecular-nanoscale-communication/README.md) | [Module 17 Overview](../README.md) | [06 6G & Beyond](../06-6g-beyond/README.md) |

**Breadcrumb:** [Home](../../README.md) > [Module 17](../README.md) > Neuromorphic & Brain-Computer Interfaces

---

## Related Topics

| Module | Topic | Connection |
|--------|-------|------------|
| [Module 03](../../03-physical-layer/README.md) | Physical Layer | Neural signals (spikes, LFP, EEG), electrodes, tissue interface |
| [Module 17](../04-molecular-nanoscale-communication/README.md) | Molecular | Synaptic transmission = molecular communication |
| [Module 17](../06-6g-beyond/README.md) | 6G | Integrated sensing & communication, neural interfaces |
| [Module 16](../../16-deterministic-networking/README.md) | TSN/DetNet | Real-time neural data streams, closed-loop control |
| [Module 12](../../12-network-performance/README.md) | Performance | Ultra-low latency, high reliability for BCI |

---

## Overview

Neuromorphic computing and Brain-Computer Interfaces (BCI) represent the convergence of **neuroscience, microelectronics, and networking**. They create **bio-hybrid networks** where biological neurons and silicon neurons communicate via **spikes** — the native language of the nervous system. Applications span **medical restoration** (paralysis, blindness), **human augmentation**, and **neuromorphic computing** (event-driven, ultra-low power AI).

```mermaid
graph TB
    subgraph Bio[Biological Neural Network]
        B1[Cortex / Peripheral Nerves]
        B2[Action Potentials (Spikes)]
        B3[Local Field Potentials]
        B4[Neurotransmitters]
    end

    subgraph Interface[Neural Interface]
        I1[Electrodes: Utah, Michigan,\nNeuropixels, Stentrode, ECoG]
        I2[Optical: Calcium Imaging,\nOptogenetics]
        I3[Molecular: Neurotransmitter Sensors]
    end

    subgraph Silicon[Neuromorphic Silicon]
        S1[Spiking Neural Networks (SNN)]
        S2[Event Cameras (DVS)]
        S3[Neuromorphic Chips:\nLoihi, TrueNorth, SpiNNaker]
        S4[Neural Signal Processors]
    end

    subgraph Net[Network & Compute]
        N1[Real-time Stream Processing]
        N2[Closed-Loop Control]
        N3[Cloud/Edge Offload]
        N4[Wireless Telemetry]
    end

    Bio <--> Interface
    Interface <--> Silicon
    Silicon --> Net
    Net --> Interface
```

---

## Neural Signal Modalities

| Modality | Spatial Res. | Temporal Res. | Invasiveness | Information Content |
|----------|--------------|---------------|--------------|---------------------|
| **Single-Unit (Spikes)** | ~50 μm | <1 ms | High (penetrating) | Highest: precise timing, rate |
| **Multi-Unit (MUA)** | ~100-300 μm | <1 ms | High | Population activity |
| **LFP (Local Field)** | ~200-500 μm | ~1 ms | High | Network oscillations, sync |
| **ECoG** | ~1-5 mm | <1 ms | Medium (epidural) | Mesoscale, good SNR |
| **EEG** | ~1-3 cm | <1 ms | Non-invasive | Macroscale, low spatial res |
| **fMRI** | ~1-3 mm | ~1-2 s | Non-invasive | Hemodynamic (slow) |
| **Calcium Imaging** | ~1 μm | ~10-100 ms | High (optical) | Population, cell-type specific |

---

## Neural Interface Technologies

### Invasive (Penetrating)

| Technology | Electrodes | Channels | Key Features |
|------------|------------|----------|--------------|
| **Utah Array** | 100 (10×10) | 96 | Clinical (BrainGate), rigid |
| **Michigan Probe** | 16-128 | 16-128 | Flexible shanks, high density |
| **Neuropixels** | 960+ | 384 simultaneous | CMOS, high density, research |
| **Neuralink N1** | 1024 | 1024 | Flexible threads, wireless, robotic insert |
| **Stentrode** | 16 | 16 | Endovascular, no craniotomy |
| **Neurograins** | 1 per grain | 1000s (distributed) | Wireless, 0.25 mm² each |

### Semi-Invasive / Surface

| Technology | Electrodes | Channels | Key Features |
|------------|------------|----------|--------------|
| **ECoG Grid** | 64-256 | 64-256 | Clinical epilepsy mapping, BCI |
| **sEEG** | 100-200 | 100-200 | Depth electrodes, clinical |
| **μECoG** | 100-1000 | 100-1000 | High-density, flexible |

### Non-Invasive

| Technology | Channels | Key Features |
|------------|----------|--------------|
| **High-density EEG** | 64-256 | Research, consumer (OpenBCI) |
| **fNIRS** | 10-100 | Hemodynamic, portable |
| **MEG** | 306 | Millisecond, expensive |

---

## Neuromorphic Computing

### Spiking Neural Networks (SNN)

**Key difference from ANNs**: Information encoded in **spike timing**, not continuous activations.

```mermaid
graph LR
    subgraph ANN[Artificial Neural Network]
        A1[Continuous Values] --> A2[Multiply-Accumulate]
        A2 --> A3[Activation Function]
        A3 --> A4[Dense Computation]
    end

    subgraph SNN[Spiking Neural Network]
        S1[Spike Events] --> S2[Accumulate Membrane Potential]
        S2 --> S3[Threshold Crossing]
        S3 --> S4[Emit Spike]
        S4 -.-> S1
    end
```

### Neuron Models

| Model | Complexity | Biological Fidelity | Use Case |
|-------|------------|---------------------|----------|
| **LIF** (Leaky Integrate-and-Fire) | Low | Low | Large-scale simulation, hardware |
| **AdEx** (Adaptive Exponential) | Medium | Medium | Cortical neuron types |
| **Izhikevich** | Medium | High | Spiking patterns, bursting |
| **Hodgkin-Huxley** | High | Highest | Detailed biophysics |

**LIF Dynamics**:
$$\tau_m \frac{dV}{dt} = -(V - V_{rest}) + R_m I_{syn}(t)$$
$$\text{If } V \geq V_{th}: \text{spike}, V \leftarrow V_{reset}$$

### Neuromorphic Hardware

| Chip | Neurons | Synapses | Technology | Key Feature |
|------|---------|----------|------------|-------------|
| **Intel Loihi 2** | 1M | 120M | Intel 4 (7nm) | On-chip learning, 6-core x86 |
| **IBM TrueNorth** | 1M | 256M | 28nm CMOS | 4096 cores, event-driven |
| **SpiNNaker 2** | 10M | ~1B | 22nm FDSOI | ARM cores, real-time |
| **BrainScaleS-2** | 512k | ~100M | 180nm CMOS | Analog neurons, 1000× speed |
| **DYNAP-SE2** | 1k | 64k | 28nm FDSOI | Mixed-signal, ultra-low power |

---

## Brain-Computer Interface (BCI) Systems

### BCI Pipeline

```mermaid
flowchart TD
    A[Neural Acquisition\nElectrodes, Optical] --> B[Signal Conditioning\nFilter, Amplify, Digitize]
    B --> C[Feature Extraction\nSpike Sorting, Rate, LFP Bands]
    C --> D[Decoding / Classification\nLinear, Kalman, RNN, SNN]
    D --> E[Control Output\nCursor, Robot, Speech,\nStimulation]
    E --> F[Feedback\nVisual, Sensory, Proprioceptive]
    F --> A
```

### Decoding Approaches

| Approach | Method | Latency | Training Data | Use Case |
|----------|--------|---------|---------------|----------|
| **Linear (OLS, Ridge)** | Wiener filter, PVA | <1 ms | Minutes | Motor control |
| **Kalman Filter** | State-space model | <1 ms | Minutes | Continuous control |
| **RNN/LSTM** | Deep learning | 1-10 ms | Hours | Complex dynamics |
| **SNN Decoder** | Event-driven | <0.1 ms | Moderate | Neuromorphic hardware |
| **Transformer** | Attention | 5-20 ms | Large | Speech, language |

---

## Communication in Neural Interfaces

### Wireless Telemetry Constraints

| Constraint | Typical Value | Impact |
|------------|---------------|--------|
| **Power Budget** | 1-10 mW (implant) | Limits data rate, range |
| **Data Rate** | 10-100 Mbps (per 100 ch) | Compression essential |
| **Latency** | <5 ms (closed-loop) | Real-time processing on-implant |
| **Bandwidth** | 2.4/5.8 GHz ISM, MICS 400 MHz | Tissue attenuation |
| **Safety** | SAR < 2 W/kg, Temp rise < 1°C | Power density limits |

### Compression for Neural Data

| Technique | Compression Ratio | Latency | Quality |
|-----------|-------------------|---------|---------|
| **Spike Detection + Timestamp** | 100-1000× | <0.1 ms | Lossless for spikes |
| **Threshold Crossing** | 10-50× | <0.1 ms | Loses waveform |
| **Feature Extraction** | 5-20× | 0.1-1 ms | Task-specific |
| **SNN-based** | 10-100× | <1 ms | Adaptive, event-driven |
| **Compressed Sensing** | 5-10× | 1-5 ms | Theoretical guarantees |

---

## Closed-Loop Systems

```mermaid
sequenceDiagram
    participant Brain
    participant Implant
    participant Processor
    participant Stimulator
    participant Periphery

    Brain->>Implant: Neural activity (intent)
    Implant->>Processor: Spike stream (wireless/on-chip)
    Processor->>Processor: Decode intent (SNN/ML)
    Processor->>Stimulator: Command (spinal, muscle, sensory)
    Stimulator->>Periphery: Electrical stimulation
    Periphery->>Brain: Sensory feedback (proprioception, touch)
    Note over Brain,Periphery: Loop latency < 10-20 ms critical
```

### Applications

| Application | Neural Target | Output | Status |
|-------------|---------------|--------|--------|
| **Motor BCI** | Motor cortex | Cursor, robotic arm, FES | Clinical trials (BrainGate) |
| **Speech BCI** | Ventral sensory/motor | Text, synthesized speech | Clinical trials (UCSF, Stanford) |
| **Visual Prosthesis** | V1, LGN, Retina | Phosphene patterns | Clinical (Argus II, Orion) |
| **Memory Prosthesis** | Hippocampus | Pattern stimulation | Research (DARPA RAM) |
| **Epilepsy Control** | Seizure focus | Responsive stimulation | FDA approved (RNS System) |
| **DBS Adaptive** | STN, GPi | Closed-loop DBS | Clinical trials |

---

## Networking Challenges for BCI

| Challenge | Requirement | Solutions |
|-----------|-------------|-----------|
| **Ultra-low Latency** | <1-5 ms end-to-end | On-implant processing, TSN/DetNet, 6G URLLC |
| **High Reliability** | 99.999% for safety | Redundancy, error correction, priority queuing |
| **Security/Privacy** | Neural data = ultimate PII | Encryption, on-device inference, differential privacy |
| **Scalability** | 1000s channels (future) | Event-based, compressive, hierarchical |
| **Coexistence** | Multiple implants, medical devices | Spectrum sharing, cognitive radio |

---

## Mathematical Models

### Spike Train Metrics

<details>
<summary><strong>Distance Measures Between Spike Trains</strong></summary>

**Victor-Purpura Distance** (cost to transform):
$$D_{VP} = \min \left( \text{cost of adding/deleting/shifting spikes} \right)$$
Shift cost = $q \cdot |\Delta t|$

**Van Rossum Distance** (kernel convolution):
$$D_{VR}^2 = \int \left( (S_1 * h)(t) - (S_2 * h)(t) \right)^2 dt$$
Where $h(t) = \frac{1}{\tau} e^{-t/\tau}$

**ISI Distance** (inter-spike interval):
$$D_{ISI}(t) = \frac{|ISI_1(t) - ISI_2(t)|}{\max(ISI_1(t), ISI_2(t))}$$
</details>

### Information Rate in Neural Coding

**Spike count code** (Poisson neuron):
$$I = \frac{1}{2} \log_2\left(1 + \frac{r T}{\text{Fano factor}}\right) \text{ bits/spike window}$$

**Temporal code** (precision $\Delta t$):
$$I \approx \log_2\left(\frac{T}{\Delta t}\right) \text{ bits/spike}$$

For cortical neurons: ~1-4 bits/spike depending on coding scheme.

---

## Practical Exercise

### Simulate LIF Neuron & SNN Layer

```python
import numpy as np

class LIFNeuron:
    def __init__(self, tau_m=20e-3, V_rest=-70e-3, V_th=-50e-3, 
                 V_reset=-70e-3, R_m=100e6, dt=0.1e-3):
        self.tau_m = tau_m
        self.V_rest = V_rest
        self.V_th = V_th
        self.V_reset = V_reset
        self.R_m = R_m
        self.dt = dt
        self.V = V_rest
        self.spikes = []
    
    def step(self, I_syn, t):
        # Euler integration
        dV = (-(self.V - self.V_rest) + self.R_m * I_syn) / self.tau_m * self.dt
        self.V += dV
        
        if self.V >= self.V_th:
            self.V = self.V_reset
            self.spikes.append(t)
            return True
        return False

class SNNLayer:
    def __init__(self, n_in, n_out, w_max=1e-9):
        self.weights = np.random.uniform(0, w_max, (n_out, n_in))
        self.neurons = [LIFNeuron() for _ in range(n_out)]
    
    def step(self, input_spikes, t):
        """input_spikes: binary array [n_in]"""
        I_syn = self.weights @ input_spikes  # [n_out]
        output_spikes = np.zeros(len(self.neurons), dtype=bool)
        for i, neuron in enumerate(self.neurons):
            output_spikes[i] = neuron.step(I_syn[i], t)
        return output_spikes

# Simple test: 10 input neurons -> 5 output neurons
layer = SNNLayer(10, 5)
T = 100e-3
dt = 0.1e-3
n_steps = int(T / dt)

for step in range(n_steps):
    t = step * dt
    # Poisson input at 50 Hz
    input_spikes = np.random.rand(10) < 50 * dt
    out = layer.step(input_spikes, t)

# Count output spikes
for i, n in enumerate(layer.neurons):
    print(f"Neuron {i}: {len(n.spikes)} spikes")
```

---

## Standards & Ethics

| Standard/Initiative | Scope |
|---------------------|-------|
| **IEEE 2731** | BCI Data Format & Interoperability |
| **IEEE 2733** | BCI Security & Privacy |
| **ISO/IEC 30146** | BCI Systems Engineering |
| **Neurorights Foundation** | Ethical guidelines, mental privacy |
| **FDA Guidance** | BCI Investigational Device Exemption (IDE) |
| **EU AI Act** | High-risk AI (BCI qualifies) |

---

## Summary Checklist

- [ ] Compare neural recording modalities (spatial/temporal/invasiveness trade-offs)
- [ ] Explain LIF neuron dynamics and SNN operation
- [ ] Contrast neuromorphic chips (Loihi, TrueNorth, SpiNNaker)
- [ ] Describe BCI pipeline: acquisition → decoding → control → feedback
- [ ] Analyze wireless telemetry constraints for implants
- [ ] Explain closed-loop latency requirements (<10-20 ms)
- [ ] Compare decoding methods: linear, Kalman, RNN, SNN
- [ ] Identify ethical/privacy concerns unique to neural data

---

*Next: [6G & Beyond](../06-6g-beyond/README.md) — The next generation of wireless with AI-native, THz, and holographic MIMO.*