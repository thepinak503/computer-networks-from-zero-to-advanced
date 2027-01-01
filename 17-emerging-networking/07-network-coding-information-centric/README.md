# Network Coding & Information-Centric Networking

> **Module 17: Emerging & Specialized Networking** → **Topic 7 of 8**

---

## Navigation

| Previous | Module Index | Next |
|:--------:|:------------:|:----:|
| [06 6G & Beyond](../06-6g-beyond/README.md) | [Module 17 Overview](../README.md) | [08 AI/ML for Networking](../08-ai-ml-for-networking/README.md) |

**Breadcrumb:** [Home](../../README.md) > [Module 17](../README.md) > Network Coding & Information-Centric Networking

---

## Related Topics

| Module | Topic | Connection |
|--------|-------|------------|
| [Module 05](../../05-network-layer/README.md) | Multicast | Network coding for multicast, COPE for wireless |
| [Module 08](../../08-application-layer/README.md) | Content Delivery | ICN/NDN for content distribution, caching |
| [Module 15](../../15-advanced-topics/README.md) | Future Internet | NDN as future internet architecture, CCNx |
| [Module 17](../03-underwater-acoustic-networks/README.md) | Underwater | Fountain codes for high-loss UAN links |
| [Module 12](../../12-network-performance/README.md) | Performance | Throughput gains, delay reduction via coding |

---

## Overview

**Network Coding (NC)** allows intermediate nodes to **combine packets** (algebraically) rather than just forward them, achieving **max-flow min-cut** capacity in multicast and improving robustness, throughput, and security. **Information-Centric Networking (ICN)** shifts from **host-centric** (IP addresses) to **content-centric** (named data), enabling **in-network caching**, **multicast by default**, and **security bound to content**.

```mermaid
graph TB
    subgraph NC[Network Coding]
        NC1[Linear Combination\nat Intermediate Nodes]
        NC2[Random Linear\nNetwork Coding (RLNC)]
        NC3[Fountain Codes\nLT, Raptor]
        NC4[COPE: XOR Coding\nfor Wireless]
        NC5[Secure NC:\nHomomorphic Signatures]
    end

    subgraph ICN[Information-Centric Networking]
        IC1[Named Data: /org/video/seg1]
        IC2[Interest/Data Packets]
        IC3[In-Network Caching]
        IC4[Multicast by Default]
        IC5[Content Security:\nSignature on Data]
        IC6[NDN / CCNx / MobilityFirst]
    end

    NC -->|Reliability,| ICN
    NC -->|Efficiency| ICN
```

---

## Network Coding Fundamentals

### The Butterfly Network (Canonical Example)

```mermaid
graph LR
    S[Source\nA, B] --> N1[Node 1]
    S --> N2[Node 2]
    N1 --> N3[Node 3\nA⊕B]
    N2 --> N3
    N3 --> R1[Receiver 1\nWants A]
    N3 --> R2[Receiver 2\nWants B]
    N1 --> R1
    N2 --> R2
    
    Note over N3: Without coding:\nCapacity = 1.5\nWith XOR coding:\nCapacity = 2 (max-flow)
```

**Without coding**: Center link carries either A or B → 1.5 total rate
**With XOR coding**: Center link carries A⊕B → both receivers decode → rate 2

### Linear Network Coding (LNC)

**Encoding** at node:
$$\mathbf{y} = \sum_{i=1}^k \alpha_i \mathbf{x}_i$$
Where $\alpha_i \in \mathbb{F}_q$ (finite field), $\mathbf{x}_i$ = input packets (vectors over $\mathbb{F}_q$)

**Decoding**: Receiver collects $k$ linearly independent coded packets → solves linear system.

| Field | Operations | Overhead | Use Case |
|-------|------------|----------|----------|
| **GF(2)** (XOR) | XOR only | 1 bit/coeff | COPE, wireless, simple |
| **GF(2⁸)** | Table lookup | 1 byte/coeff | General purpose (RLNC) |
| **GF(2¹⁶)** | Table/CRC | 2 bytes/coeff | High throughput |
| **RLNC (Random)** | Random coeffs | $k \cdot \log_2 q$ | No coordination needed |

---

## Random Linear Network Coding (RLNC)

### Key Properties

| Property | Description |
|----------|-------------|
| **Decentralized** | No central coordinator; random coefficients |
| **Rateless** | Generate unlimited coded packets |
| **Robust** | Probability of linear independence → 1 as field size grows |
| **Overhead** | Coefficient vector per packet ($k \cdot \log_2 q$ bits) |

### Decoding Probability

Probability that $k$ random vectors in $\mathbb{F}_q^k$ are linearly independent:
$$P_{success} = \prod_{i=0}^{k-1} \left(1 - \frac{1}{q^{k-i}}\right) \approx 1 - \frac{1}{q-1} \quad (\text{for large } k)$$

For $q=256$ (GF(2⁸)): $P_{success} > 0.996$ for $k \geq 10$

### Generations & Sliding Window

```mermaid
graph LR
    subgraph Gen[Generation-Based]
        G1[Packets 1..k] --> G2[Code over Gen 1]
        G3[Packets k+1..2k] --> G4[Code over Gen 2]
        G2 --> G5[Decode per Generation]
    end

    subgraph Slide[Sliding Window]
        S1[Window: Packets i..i+W] --> S2[Code over Window]
        S3[Slide: Remove old, add new] --> S4[Continuous Coding]
        S2 --> S5[Overlap enables\nSeamless Decoding]
    end
```

---

## Fountain Codes (Rateless Codes)

### LT Codes (Luby Transform)

**Encoding**: Degree distribution $\Omega(d)$ (Robust Soliton)
1. Choose degree $d \sim \Omega(d)$
2. Pick $d$ random source symbols
3. Output XOR of chosen symbols

**Decoding**: Belief propagation (peeling decoder)
- Find degree-1 output → recover source symbol
- XOR recovered symbol from other outputs
- Repeat until all recovered

### Raptor Codes (RaptorQ - RFC 6330)

**Pre-code** (LDPC/High-Density Parity Check) + **LT code**
- Pre-code repairs LT failures
- Near-optimal: $k + O(\sqrt{k} \log^2 k)$ symbols suffice
- **Standardized**: IETF RFC 6330, 3GPP MBMS, DVB-H

| Code | Overhead | Decoding Complexity | Standard |
|------|----------|---------------------|----------|
| **LT** | ~5-10% | $O(k \log k)$ | Proprietary |
| **Raptor** | ~1-2% | $O(k)$ | RFC 5053 |
| **RaptorQ** | <1% | $O(k)$ | RFC 6330 |

---

## COPE: Practical Wireless Network Coding

### Opportunistic Coding (XOR-based)

```mermaid
sequenceDiagram
    participant A
    participant B
    participant R as Relay
    participant C
    participant D

    A->>R: Packet P1 (to C)
    B->>R: Packet P2 (to D)
    C->>R: ACK P1 (overheard by R)
    D->>R: ACK P2 (overheard by R)
    Note over R: R knows C has P1, D has P2
    R->>C: P1 ⊕ P2 (coded)
    R->>D: P1 ⊕ P2 (coded)
    C->>C: Decode P2 = (P1⊕P2) ⊕ P1
    D->>D: Decode P1 = (P1⊕P2) ⊕ P2
```

**Conditions for COPE coding opportunity**:
1. **Reception**: Neighbors overhear each other's packets
2. **State**: Node knows what neighbors have (via ACKs/headers)
3. **Coding**: Can XOR packets for different next-hops

---

## Secure Network Coding

### Pollution Attacks

**Attack**: Malicious node injects invalid coded packets → corrupts decoding at receivers.

**Defenses**:
| Approach | Mechanism | Overhead |
|----------|-----------|----------|
| **Homomorphic Signatures** | Sign packets; verify linear combinations | High (pairing-based crypto) |
| **Homomorphic MACs** | Symmetric key, verify tags | Medium |
| **Subspace Signatures** | Sign subspace basis | Lower |
| **Batch Verification** | Verify multiple at once | Amortized |
| **Watchdog/ACK** | Detect pollution via ACKs | No crypto |

---

## Information-Centric Networking (ICN)

### Core Principles

| Principle | IP (Host-Centric) | ICN (Content-Centric) |
|-----------|-------------------|----------------------|
| **Naming** | IP addresses (locators) | Hierarchical names: `/org/video/seg1` |
| **Routing** | Destination-based | Name-based (longest prefix match) |
| **Forwarding** | Unicast by default | Multicast by default (Interest aggregation) |
| **Caching** | Optional (CDN) | **Native**, in-network (every router) |
| **Security** | Channel security (TLS/IPSec) | **Object security** (signature on Data) |
| **Mobility** | Hard (IP change) | Natural (name unchanged) |

### NDN Packet Types

```
Interest Packet:
┌─────────────────────────────────────────┐
│ Name: /example/video/segment1           │
│ Selectors: (min/max suffix, etc.)       │
│ Nonce: (loop prevention)                │
│ Lifetime: (max wait time)               │
│ HopLimit: (max hops)                    │
└─────────────────────────────────────────┘

Data Packet:
┌─────────────────────────────────────────┐
│ Name: /example/video/segment1           │
│ MetaInfo: (ContentType, Freshness)      │
│ Content: (payload bytes)                │
│ Signature: (SHA256 + RSA/ECDSA)         │
│   KeyLocator: (name of signing key)     │
└─────────────────────────────────────────┘
```

### NDN Forwarding Plane (3 Data Structures)

```mermaid
graph TB
    subgraph FIB[FIB - Forwarding Interest Base]
        F1[Name Prefix → Next Hop(s)]
        F2[Longest Prefix Match]
        F3[Multiple Faces per Prefix]
    end

    subgraph PIT[PIT - Pending Interest Table]
        P1[Interest Name → Incoming Faces]
        P2[Timer per Entry]
        P3[Aggregation: Same name = one entry]
    end

    subgraph CS[CS - Content Store]
        C1[Name → Data Packet]
        C2[Cache Replacement: LRU, LFU, etc.]
        C3[On-path Caching: Every router]
    end

    Interest --> PIT
    PIT --> FIB
    FIB --> Forward
    Data --> PIT
    PIT --> CS
    CS --> Satisfy
```

---

## ICN Architectures Comparison

| Architecture | Naming | Routing | Security | Status |
|--------------|--------|---------|----------|--------|
| **NDN** (Named Data Networking) | Hierarchical, typed | NLSR (link-state) | Per-data signatures | Mature, testbeds |
| **CCNx** (Content-Centric Networking) | Flat (SHA-256 hash) | CCNxKE | Per-data signatures | PARC, IETF RFC 8569 |
| **MobilityFirst** | GUID + NA | Global Name Resolution | Trust anchors | NSF FIA |
| **DONA** | Flat (hash) | DHT-based | Per-data | Early research |
| **PURSUIT** | Bloom-filter based | Topology-based | Publication/subscription | EU project |

---

## ICN for Video Streaming

```mermaid
sequenceDiagram
    participant Client
    participant Router1
    participant Router2
    participant Server

    Client->>Router1: Interest /video/seg1
    Router1->>Router2: Interest /video/seg1 (aggregated)
    Router2->>Server: Interest /video/seg1
    Server-->>Router2: Data /video/seg1
    Note over Router2: Cache seg1
    Router2-->>Router1: Data /video/seg1
    Note over Router1: Cache seg1
    Router1-->>Client: Data /video/seg1
    
    Note over Client,Router1: Next segment: Interest /video/seg2\nRouter1 serves from CS!
```

**Benefits**: Native multicast (one Interest → multiple clients), caching at every hop, seamless mobility.

---

## Network Coding + ICN Synergy

| NC Contribution to ICN | ICN Contribution to NC |
|------------------------|------------------------|
| **Coded Caching** | Cache coded packets, not just raw |
| **Multicast Efficiency** | Native multicast delivers coded packets to many |
| **Loss Recovery** | Interest retransmission → request missing degrees of freedom |
| **Security** | Sign coded packets; verify combinations |
| **Mobility** | Consumer follows content, not location |

---

## Mathematical Models

### NC Multicast Capacity

<details>
<summary><strong>Max-Flow Min-Cut for Multicast</strong></summary>

**Theorem** (Ahlswede et al., 2000): For a network with source $S$ and receivers $R_1,\dots,R_n$, the **multicast capacity** equals the minimum cut capacity between $S$ and any receiver:

$$C_{multicast} = \min_{i} \min_{cut(S,R_i)} \text{Capacity}(cut)$$

**Achievable** with linear network coding over sufficiently large field.

**Without coding** (routing only): Capacity can be strictly less (Butterfly network: 1.5 vs 2).
</details>

### Fountain Code Overhead

**LT Codes** (Robust Soliton Distribution):
$$\Omega(d) = \frac{\rho(d) + \tau(d)}{Z}$$
Where $\rho(d)$ = ideal soliton, $\tau(d)$ = spike for robustness, $Z$ = normalization.

**Expected overhead** for LT: $\epsilon \approx 0.05-0.10$ (5-10%)

**RaptorQ** overhead: $\epsilon \approx 0.001-0.01$ (0.1-1%)

---

## Practical Exercise

### Simulate RLNC for Multicast

```python
import numpy as np
import random

class RLNCEncoder:
    def __init__(self, k, field_size=256):
        self.k = k  # Generation size
        self.q = field_size
        # GF(256) multiplication table
        self.gf_mul = self._gf256_mul_table()
    
    def _gf256_mul_table(self):
        # Generate GF(256) with primitive polynomial x^8 + x^4 + x^3 + x^2 + 1
        mul = np.zeros((256, 256), dtype=np.uint8)
        for i in range(256):
            for j in range(256):
                mul[i, j] = self._gf256_mul(i, j)
        return mul
    
    def _gf256_mul(self, a, b):
        if a == 0 or b == 0:
            return 0
        # Using log/antilog tables would be faster
        res = 0
        while b:
            if b & 1:
                res ^= a
            b >>= 1
            a <<= 1
            if a & 0x100:
                a ^= 0x11D  # Primitive polynomial
        return res
    
    def encode(self, packets):
        """packets: list of k bytearrays (same length)"""
        coeffs = np.random.randint(0, 256, self.k, dtype=np.uint8)
        # Ensure non-zero combination
        while np.all(coeffs == 0):
            coeffs = np.random.randint(0, 256, self.k, dtype=np.uint8)
        
        pkt_len = len(packets[0])
        coded = bytearray(pkt_len)
        for i in range(self.k):
            if coeffs[i] == 0:
                continue
            for j in range(pkt_len):
                coded[j] ^= self.gf_mul[coeffs[i], packets[i][j]]
        
        return bytes(coded), coeffs.tobytes()

class RLNCDecoder:
    def __init__(self, k, field_size=256):
        self.k = k
        self.q = field_size
        self.received = []  # (coeffs, coded_packet)
        self.gf_mul = self._gf256_mul_table()
        self.gf_inv = self._gf256_inv_table()
    
    def _gf256_mul_table(self):
        mul = np.zeros((256, 256), dtype=np.uint8)
        for i in range(256):
            for j in range(256):
                mul[i, j] = self._gf256_mul(i, j)
        return mul
    
    def _gf256_inv_table(self):
        inv = np.zeros(256, dtype=np.uint8)
        for i in range(1, 256):
            for j in range(1, 256):
                if self._gf256_mul(i, j) == 1:
                    inv[i] = j
                    break
        return inv
    
    def _gf256_mul(self, a, b):
        res = 0
        while b:
            if b & 1:
                res ^= a
            b >>= 1
            a <<= 1
            if a & 0x100:
                a ^= 0x11D
        return res
    
    def receive(self, coeffs, coded_packet):
        self.received.append((np.frombuffer(coeffs, dtype=np.uint8), coded_packet))
        if len(self.received) >= self.k:
            return self.try_decode()
        return None
    
    def try_decode(self):
        # Gaussian elimination over GF(256)
        n = len(self.received)
        pkt_len = len(self.received[0][1])
        
        # Build augmented matrix [C | Y]
        C = np.zeros((n, self.k), dtype=np.uint8)
        Y = np.zeros((n, pkt_len), dtype=np.uint8)
        for i, (coeffs, pkt) in enumerate(self.received):
            C[i, :] = coeffs
            Y[i, :] = np.frombuffer(pkt, dtype=np.uint8)
        
        # Row reduce
        rank = 0
        for col in range(self.k):
            # Find pivot
            pivot = -1
            for row in range(rank, n):
                if C[row, col] != 0:
                    pivot = row
                    break
            if pivot == -1:
                continue
            
            # Swap
            if pivot != rank:
                C[[rank, pivot]] = C[[pivot, rank]]
                Y[[rank, pivot]] = Y[[pivot, rank]]
            
            # Normalize pivot row
            inv_pivot = self.gf_inv[C[rank, col]]
            C[rank] = self.gf_mul[inv_pivot, C[rank]]
            Y[rank] = self.gf_mul[inv_pivot, Y[rank]]
            
            # Eliminate other rows
            for row in range(n):
                if row != rank and C[row, col] != 0:
                    factor = C[row, col]
                    C[row] ^= self.gf_mul[factor, C[rank]]
                    Y[row] ^= self.gf_mul[factor, Y[rank]]
            
            rank += 1
            if rank == self.k:
                break
        
        if rank < self.k:
            return None  # Not full rank
        
        # Extract solution (first k rows)
        return [bytes(Y[i]) for i in range(self.k)]

# Test
k = 10
packets = [bytearray(random.getrandbits(8) for _ in range(100)) for _ in range(k)]

encoder = RLNCEncoder(k)
decoder = RLNCDecoder(k)

received = 0
while True:
    coded, coeffs = encoder.encode(packets)
    result = decoder.receive(coeffs, coded)
    received += 1
    if result is not None:
        break

print(f"Decoded after {received} packets (overhead: {(received-k)/k*100:.1f}%)")
print(f"Match: {result == packets}")
```

---

## Summary Checklist

- [ ] Explain butterfly network and why coding achieves max-flow
- [ ] Compare LNC fields: GF(2) vs GF(2⁸) vs GF(2¹⁶)
- [ ] Describe RLNC: random coefficients, rateless, decentralized
- [ ] Explain fountain codes: LT (Robust Soliton), Raptor/RaptorQ
- [ ] Describe COPE: opportunistic XOR coding in wireless
- [ ] Identify pollution attacks and defenses (homomorphic signatures/MACs)
- [ ] Contrast IP vs ICN: naming, routing, caching, security, mobility
- [ ] Explain NDN data structures: FIB, PIT, CS
- [ ] Compare NDN, CCNx, MobilityFirst architectures
- [ ] Analyze synergy: coded caching, multicast, loss recovery in ICN

---

*Next: [AI/ML for Networking](../08-ai-ml-for-networking/README.md) — Machine learning transforming network management, control, and security.*