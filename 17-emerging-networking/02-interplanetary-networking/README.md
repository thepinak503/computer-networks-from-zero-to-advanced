# Interplanetary Networking

> **Module 17: Emerging & Specialized Networking** → **Topic 2 of 8**

---

## Navigation

| Previous | Module Index | Next |
|:--------:|:------------:|:----:|
| [01 Quantum Networking](../01-quantum-networking/README.md) | [Module 17 Overview](../README.md) | [03 Underwater Acoustic Networks](../03-underwater-acoustic-networks/README.md) |

**Breadcrumb:** [Home](../../README.md) > [Module 17](../README.md) > Interplanetary Networking

---

## Related Topics

| Module | Topic | Connection |
|--------|-------|------------|
| [Module 05](../../05-network-layer/README.md) | Network Layer (IP) | Bundle Protocol (BPv7) replaces IP for DTN |
| [Module 07](../../07-transport-layer/README.md) | Delay-Tolerant Transport | TCP fails at interplanetary delays; LTP, TCPCL, BP |
| [Module 10](../../10-wireless-and-mobile-networks/README.md) | Satellite & Space | Deep space links, relay orbiters, optical comms |
| [Module 15](../../15-advanced-topics/README.md) | Resilience & Future Internet | DTN architecture, space internet architecture |
| [Module 17](../03-underwater-acoustic-networks/README.md) | Underwater Acoustic | Shared DTN challenges: high delay, disruption, asymmetry |

---

## Overview

Interplanetary networking addresses communication across the solar system where **light-time delays** range from **3 minutes (Earth-Mars at opposition)** to **4+ hours (Earth-Neptune)**, with frequent **disruptions** from planetary occlusion, solar conjunction, and limited contact windows. Traditional TCP/IP fails; **Delay-Tolerant Networking (DTN)** with the **Bundle Protocol (BP)** is the foundation.

```mermaid
graph TB
    subgraph Earth[Earth Ground Segment]
        E1[Mission Control] --> E2[Ground Stations]
        E2 --> E3[DSN: Goldstone, Madrid, Canberra]
    end

    subgraph Space[Space Segment]
        S1[Relay Orbiters\n(MRO, MAVEN, TGO)] 
        S2[Deep Space Probes\n(Voyager, New Horizons)]
        S3[Planetary Assets\n(Rovers, Landers)]
    end

    subgraph Links[Communication Links]
        L1[RF: X-band, Ka-band\n~kbps-Mbps]
        L2[Optical: Lasercomm\n~100 Mbps-Gbps]
        L3[Proximity: UHF, WiFi\n~Mbps]
    end

    E3 <-->|3 min - 4 hr| S1
    S1 <-->|ms - min| S3
    S2 <-->|hours| E3
```

---

## Key Challenges

| Challenge | Impact | Mitigation |
|-----------|--------|------------|
| **Propagation Delay** | 3 min – 4+ hr RTT | Asynchronous store-and-forward, no ACK-based flow control |
| **Intermittent Connectivity** | Occlusion, conjunction, scheduling | Contact graph routing, custody transfer |
| **Asymmetric Data Rates** | Uplink ≪ Downlink (often 1:100) | Rate adaptation, compression, priority queuing |
| **High Bit Error Rates** | 10⁻³ – 10⁻⁶ (vs 10⁻⁹ terrestrial) | Strong FEC (LDPC, Turbo), ARQ only on proximity links |
| **Limited Power/Compute** | Spacecraft constraints | Lightweight protocols, hardware acceleration |
| **Security** | Long exposure, physical access | Bundle authentication, encryption, key management |

---

## Delay-Tolerant Networking (DTN) Architecture

### Bundle Protocol (BPv7 - RFC 9171)

```mermaid
graph TB
    subgraph App[Application Layer]
        A1[CFDP: File Transfer]
        A2[AMS: Messaging]
        A3[Custom Apps]
    end

    subgraph BP[Bundle Protocol Layer]
        B1[Bundle Processing]
        B2[Custody Transfer]
        B3[Fragmentation/Reassembly]
        B4[Routing: CGR, Prophet, Epidemic]
    end

    subgraph Conv[Convergence Layer]
        C1[LTP: Licklider Transmission\nProtocol over RF]
        C2[TCPCL: TCP Convergence\nLayer for proximity]
        C3[UDPCL: UDP Convergence Layer]
        C4[ION: Interplanetary\nOverlay Network]
    end

    subgraph Link[Link Layer]
        D1[CCSDS Space Link Protocols]
        D2[Proximity-1, SLE]
        D3[Optical Comms]
    end

    App --> BP
    BP --> Conv
    Conv --> Link
```

### Bundle Structure (BPv7)

```
┌─────────────────────────────────────────────────────────────┐
│                    Primary Block                            │
│  Version=7 | Flags | CRC Type | Block Count | ...           │
├─────────────────────────────────────────────────────────────┤
│                    Canonical Blocks                         │
│  • Payload Block (data)                                     │
│  • Metadata Extension Block (security, QoS, etc.)           │
│  • Previous Node Block (hop-by-hop accounting)              │
│  • Bundle Age Block (creation timestamp)                    │
│  • Hop Count Block (limit traversal)                        │
│  • Maximum Latency Block (expiration)                       │
└─────────────────────────────────────────────────────────────┘
```

---

## Routing in DTN

### Contact Graph Routing (CGR) - RFC 9174

**Core concept**: Pre-compute routes using **contact plan** — scheduled link availability between nodes.

```mermaid
flowchart TD
    A[Contact Plan Input] --> B[Time-Expanded Graph]
    B --> C[Dijkstra/CSP on\nTime-Expanded Graph]
    C --> D[Forwarding Table:\nNext Hop + Departure Time]
    D --> E[Bundle Forwarding\nat Scheduled Contact]
    
    subgraph Contact_Plan[Contact Plan Example]
        CP1["Earth ↔ MRO: Daily 08:00-10:00 UTC\nRate: 2 Mbps, Delay: 12 min"]
        CP2["MRO ↔ Curiosity: Daily 14:00-14:30\nRate: 256 kbps, Delay: 15 min"]
        CP3["Earth ↔ TGO: Daily 20:00-22:00\nRate: 1 Mbps, Delay: 10 min"]
    end
```

### Other Routing Approaches

| Algorithm | Type | Best For | Trade-off |
|-----------|------|----------|-----------|
| **CGR** | Scheduled, deterministic | Known orbits, planned contacts | Requires accurate contact plan |
| **Prophet** | Probabilistic, history-based | Opportunistic, sparse contacts | Delivery delay, overhead |
| **Epidemic** | Flooding | Maximum delivery probability | High resource usage |
| **Spray-and-Wait** | Controlled replication | Resource-constrained | Tunable delivery vs. overhead |
| **BAR** | Beacon-based | Planetary surface mesh | Local knowledge only |

---

## Key Protocols

### Licklider Transmission Protocol (LTP) - RFC 5326

**Purpose**: Reliable transport over **long-delay, high-error** links (RF space links).

```mermaid
sequenceDiagram
    participant Sender
    participant Receiver
    
    Sender->>Receiver: Red Part (critical, retransmitted)
    Sender->>Receiver: Green Part (non-critical, no retransmit)
    Receiver-->>Sender: Report Segment (reception status)
    Sender->>Receiver: Retransmit missing Red Part
    Note over Sender,Receiver: Checkpoint for custody transfer
```

| Segment Type | Reliability | Use Case |
|--------------|-------------|----------|
| **Red** | Retransmitted | Critical data (headers, custody signals) |
| **Green** | Best-effort | Bulk payload, science data |

### CCSDS File Delivery Protocol (CFDP) - CCSDS 727.0-B-5

**Purpose**: Reliable file transfer over DTN (replaces FTP/SCP).

```
┌────────────────────────────────────────────┐
│           CFDP Transaction                  │
├────────────────────────────────────────────┤
│  1. Metadata PDU (file info, checksum)     │
│  2. File Data PDUs (segmented, sequenced)  │
│  3. EOF PDU (end marker, final checksum)   │
│  4. Finished PDU (acknowledgment)          │
│  5. NAK/EOF/ACK exchanges (reliability)    │
└────────────────────────────────────────────┘
```

### Asynchronous Message Service (AMS)

Lightweight publish/subscribe for DTN — used for telemetry, commands, alerts.

---

## Current Deployments

| Mission/Network | Nodes | Protocol Stack | Status |
|-----------------|-------|----------------|--------|
| **Mars Relay Network** | MRO, MAVEN, TGO, Curiosity, Perseverance, InSight | BP/LTP/CFDP | Operational since 2004 |
| **ISS DTN** | ISS, Ground (White Sands, Guam) | BP/TCPCL | Operational (2018+) |
| **LunaNet** | Lunar Gateway, Surface assets, Earth | BP/LTP/Optical | In development (Artemis) |
| **Deep Space Network** | DSN stations, Voyagers, New Horizons | Legacy + BP transition | Evolving |
| **ESA ESTRACK** | ESA ground stations, Mars Express, BepiColombo | CFDP, BP | Operational |
| **JAXA** | Hayabusa2, MMX, SLIM | CFDP, DTN | Operational |

---

## Optical Communications (Lasercomm)

| Parameter | RF (Ka-band) | Optical (1550 nm) |
|-----------|--------------|-------------------|
| **Data Rate** | 6 Mbps (Mars) | 100 Mbps – 10 Gbps |
| **Aperture** | 3-34 m | 10-30 cm |
| **Power** | 100-400 W | 5-50 W |
| **Pointing** | ~0.1° | ~μrad (challenging) |
| **Atmosphere** | Minimal impact | Clouds block, turbulence |
| **TRL** | 9 (operational) | 6-8 (demo: LLCD, LCRD, DSOC) |

```mermaid
graph LR
    subgraph DSOC[Deep Space Optical Comm Demo]
        O1[Psyche Spacecraft\n2023 Launch] -->|267 Mbps @ 0.4 AU| O2[Palomar 5m Telescope]
        O2 --> O3[JPL Table Mountain\nUplink Beacon]
        O3 -.->|Adaptive Optics| O1
    end
```

---

## Security in Interplanetary Networks

| Threat | Countermeasure |
|--------|----------------|
| **Eavesdropping** | Bundle Payload Encryption (BIBE - RFC 6258) |
| **Replay/Injection** | Bundle Authentication Block (BAB - RFC 6257) |
| **Key Distribution** | Pre-shared keys, QKD (future), hierarchical key mgmt |
| **Custody Theft** | Custody transfer with cryptographic proof |

**Bundle Security Blocks:**
- **BIBE** (Block Integrity & Confidentiality): AES-GCM, ChaCha20-Poly1305
- **BAB** (Bundle Authentication): HMAC-SHA256, ECDSA-P256, Ed25519
- **BCB** (Bundle Confidentiality): Encrypts payload + extension blocks

---

## Mathematical Models

### Contact Graph Routing Optimization

<details>
<summary><strong>CGR Path Selection</strong></summary>

Given contact plan $C = \{(u,v,t_{start},t_{end},rate,delay)\}$, find path minimizing delivery time:

$$T_{delivery} = \min_{P \in \mathcal{P}} \left( \sum_{(u,v) \in P} \left[ t_{depart}(u,v) + \frac{L}{R(u,v)} + d(u,v) \right] \right)$$

Where:
- $t_{depart}$ = earliest departure after bundle arrival at $u$
- $L$ = bundle size, $R$ = link rate, $d$ = propagation delay
- $\mathcal{P}$ = set of valid paths in time-expanded graph

**Complexity**: Polynomial in contact plan size (unlike general DTN routing which is NP-hard).
</details>

### Link Budget for Optical Comm

$$P_r = P_t + G_t + G_r - L_{fs} - L_{atm} - L_{point} - L_{other}$$

Where $G_t = 20\log_{10}(\pi D_t/\lambda)$, $L_{fs} = 20\log_{10}(4\pi d/\lambda)$

---

## Practical Exercise

### Simulate Contact Graph Routing

```python
from heapq import heappush, heappop
from dataclasses import dataclass
from typing import List, Dict, Tuple

@dataclass
class Contact:
    from_node: str
    to_node: str
    start: float      # seconds since epoch
    end: float
    rate: float       # bps
    delay: float      # seconds

def cgr_route(contacts: List[Contact], source: str, dest: str, 
              bundle_size: float, start_time: float) -> List[Tuple]:
    """Compute earliest-delivery path using CGR."""
    # Build time-expanded graph
    nodes = set()
    for c in contacts:
        nodes.add(c.from_node)
        nodes.add(c.to_node)
    
    # Dijkstra on state: (node, time) -> earliest arrival at dest
    # State: (arrival_time, node, current_time)
    pq = [(start_time, source, start_time)]
    best = {}  # (node, time_bin) -> earliest_arrival
    
    while pq:
        arrival, node, current = heappop(pq)
        
        if node == dest:
            return arrival  # Found earliest delivery
        
        # Find contacts departing from this node after current time
        for c in contacts:
            if c.from_node != node:
                continue
            if c.end <= current:
                continue
            
            depart = max(current, c.start)
            if depart >= c.end:
                continue
            
            # Transmission time
            tx_time = bundle_size / c.rate
            if depart + tx_time > c.end:
                continue  # Doesn't fit in contact window
            
            next_arrival = depart + tx_time + c.delay
            next_state = (c.to_node, next_arrival)
            
            if next_state not in best or next_arrival < best[next_state]:
                best[next_state] = next_arrival
                heappush(pq, (next_arrival, c.to_node, next_arrival))
    
    return None  # No route found

# Example: Earth -> MRO -> Curiosity
contacts = [
    Contact("Earth", "MRO", 0, 7200, 2e6, 720),      # 2 Mbps, 12 min delay
    Contact("MRO", "Curiosity", 50400, 52200, 256e3, 900),  # 256 kbps, 15 min
    Contact("Earth", "TGO", 72000, 79200, 1e6, 600),       # 1 Mbps, 10 min
]

result = cgr_route(contacts, "Earth", "Curiosity", 10e6, 0)  # 10 Mbit bundle
print(f"Earliest delivery: {result/3600:.2f} hours" if result else "No route")
```

---

## Future Directions

| Initiative | Goal | Timeline |
|------------|------|----------|
| **LunaNet** | Lunar internet architecture | 2026+ (Artemis) |
| **Solar System Internet** | Unified DTN across agencies | 2030+ |
| **Quantum Links** | Entanglement distribution for clock sync/QKD | 2035+ |
| **AI/ML Routing** | Predictive contact planning, anomaly detection | 2025+ |
| **Optical Ground Stations** | Global network for lasercomm | 2025+ |

---

## Summary Checklist

- [ ] Explain why TCP/IP fails for interplanetary links
- [ ] Describe DTN architecture and Bundle Protocol (BPv7)
- [ ] Compare CGR, Prophet, Epidemic routing
- [ ] Explain LTP red/green segment design
- [ ] Describe CFDP transaction flow
- [ ] Calculate link budgets for RF vs. optical
- [ ] Analyze custody transfer and security blocks
- [ ] Design a contact plan for a Mars mission

---

*Next: [Underwater Acoustic Networks](../03-underwater-acoustic-networks/README.md) — Networking in the ocean with acoustic physics constraints.*