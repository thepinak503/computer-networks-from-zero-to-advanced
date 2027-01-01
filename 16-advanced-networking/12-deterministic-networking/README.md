[Home](../../README.md)
> [Module 16: Advanced Networking Concepts](../README.md)
> Deterministic Networking (DetNet)

[← Previous Topic](../11-time-sensitive-networking/README.md)
[Module Index](../README.md)
[Next Topic →](../17-emerging-networking/README.md)

---

# Deterministic Networking (DetNet)

**DetNet** extends deterministic capabilities to Layer 3 (IP/MPLS) networks, providing bounded latency, zero congestion loss, and high reliability for critical applications over routed networks. It complements TSN (L2) with L3 routing, segmentation, and service protection.

## Learning Objectives

- [ ] Understand DetNet architecture: data plane, control plane, service/forwarding sub-layers
- [ ] Implement DetNet flows: PREOF, packet replication/elimination, ordering
- [ ] Configure DetNet transit nodes: queuing, latency compensation, policing
- [ ] Design DetNet for 5G, industrial IoT, and mission-critical networks
- [ ] Integrate with SR/MPLS, IPv6, and P4 programmable data planes

---

## DetNet Architecture

```mermaid
graph TB
    subgraph App [Application Layer]
        A1[Industrial Control]
        A2[5G URLLC]
        A3[Avionics]
        A4[Financial Trading]
    end
    
    subgraph DN [DetNet Service Sub-layer]
        S1[Service Protection\nPREOF: Replication/Elimination]
        S2[Service Ordering\nSequence Number]
        S3[Flow Identification\nFlow ID + Seq Num]
    end
    
    subgraph FW [DetNet Forwarding Sub-layer]
        F1[Forwarding\nMPLS/SR/IPv6]
        F2[Queuing & Scheduling\nTAS, CBS, ATS]
        F3[Latency Compensation\nRegulation]
        F4[Congestion Protection\nAdmission Control]
    end
    
    subgraph CP [Control Plane]
        C1[Path Computation\nCSPF, SR-PCE]
        C2[Resource Reservation\nRSVP-TE, SR-Policy]
        C3[OAM\nDetNet PM, BFD]
    end
    
    App --> DN
    DN --> FW
    FW --> CP
    CP -.-> DN
    CP -.-> FW
    
    style DN fill:#e8f5e9
    style FW fill:#fff3e0
    style CP fill:#e3f2fd
```

### DetNet Data Plane Encapsulation

#### MPLS DetNet (RFC 8964)

```mermaid
graph LR
    A[Ethernet] --> B[MPLS Label Stack]
    B --> C[S-Label\nService Label]
    B --> D[F-Label\nForwarding Label]
    B --> D[DetNet Control Word]
    D --> E[Payload]
    
    style D fill:#fff3e0
```

| Field | Size | Description |
|-------|------|-------------|
| **S-Label** | 20 bits | Service identifier (VPN, slice) |
| **F-Label** | 20 bits | Forwarding path (SR, RSVP-TE) |
| **d-CW** | 32 bits | DetNet Control Word |
| **Sequence Number** | 16/28 bits | Flow sequencing |
| **Flow ID** | 20 bits | DetNet flow identifier |
| **R-Flag** | 1 bit | Replication indicator |
| **E-Flag** | 1 bit | Elimination indicator |

#### IPv6 DetNet (RFC 8938)

```mermaid
graph LR
    A[Ethernet] --> B[IPv6 Header]
    B --> C[HBH Option]
    C --> D[DetNet Option]
    D --> E[Flow ID]
    D --> F[Seq Num]
    D --> G[Options]
    D --> H[Payload]
    
    style D fill:#fff3e0
```

#### DetNet over SRv6 (RFC 8986)

```mermaid
graph LR
    A[Ethernet] --> B[IPv6]
    B --> C[SRH]
    C --> D[SID List]
    D --> E[DetNet End.X SID]
    E --> F[Payload]
    
    style E fill:#e3f2fd
```

---

## Packet Replication, Elimination, Ordering (PREOF)

```mermaid
graph TD
    A[Source] --> B[Replication\nSeq: 1,2,3...]
    B --> C[Path A]
    B --> D[Path B]
    C --> E[Elimination]
    D --> E
    E --> F[Ordering\nRe-sequence]
    F --> G[Destination]
    
    style B fill:#e3f2fd
    style E fill:#e8f5e9
    style F fill:#fff3e0
```

### PREOF Functions

| Function | Location | Description |
|----------|----------|-------------|
| **Replication** | Source/Relay | Copy packet, assign seq num, send on disjoint paths |
| **Elimination** | Destination/Relay | Track received seq nums, discard duplicates |
| **Ordering** | Destination | Reorder out-of-sequence packets, hold timer |

### DetNet Control Word (d-CW)

```mermaid
graph LR
    A[Reserved] --> B[Flow ID]
    B --> C[Sequence Number]
    C --> D[Flags]
    
    D --> D1[R: Replication]
    D --> D2[E: Elimination]
    D --> D3[O: Ordering]
    D --> D4[Reserved]
```

---

## Queuing & Scheduling for DetNet

### Time-Aware Shaper (TAS) - 802.1Qbv

Same as TSN: GCL-based time-slotted transmission.

### Credit-Based Shaper (CBS) - 802.1Qav

```mermaid
graph LR
    A[Credit Counter] --> B[IdleSlope: +credit]
    A --> C[SendSlope: -credit]
    
    B --> D[credit >= 0 → Transmit]
    C --> E[credit < 0 → Wait]
    
    style A fill:#fff3e0
```

| Parameter | Class A | Class B |
|-----------|---------|---------|
| **idleSlope** | 75% link | 25% link |
| **sendSlope** | -25% link | -75% link |
| **hiCredit** | max frame | max frame |
| **loCredit** | -max frame | -max frame |

### Asynchronous Traffic Shaping (ATS) - 802.1Qcr

```mermaid
graph TD
    A[Ingress] --> B[Traffic Spec\nTspec: rate, burst]
    B --> C[Rate Control\nInterleaved Regulator]
    C --> D[Eligibility Time\nper packet]
    D --> E[Egress Scheduler\nCBS/TAS]
    E --> F[Wire]
    
    style C fill:#e8f5e9
```

- **Eligibility Time**: `max(arrival_time, last_eligibility + packet_len / rate)`
- **Interleaved Regulator**: Per-flow state, scalable
- **Compatible** with TAS, CBS, Strict Priority

---

## DetNet Flow Setup

### Flow Identification

```yang
module ietf-detnet-flow {
  container detnet-flows {
    list flow {
      key "flow-id";
      leaf flow-id { type uint32; }
      leaf flow-name { type string; }
      
      container traffic-spec {
        leaf interval { type uint32; units "µs"; }
        leaf max-packets-per-interval { type uint32; }
        leaf max-payload-size { type uint32; }
        leaf min-payload-size { type uint32; }
      }
      
      container traffic-req {
        leaf min-bandwidth { type uint64; units "bps"; }
        leaf max-latency { type uint32; units "µs"; }
        leaf max-latency-variation { type uint32; units "µs"; }
        leaf max-loss { type decimal64 { fraction-digits 9; } }
        leaf max-consecutive-loss { type uint32; }
        leaf max-misordering { type uint32; }
      }
      
      container member-flows {
        list member-flow {
          key "index";
          leaf index { type uint8; }
          leaf src-ip { type inet:ip-address; }
          leaf dst-ip { type inet:ip-address; }
          leaf src-port { type inet:port-number; }
          leaf dst-port { type inet:port-number; }
          leaf protocol { type uint8; }
          leaf dscp { type inet:dscp; }
        }
      }
      
      container service-protection {
        leaf protection-type { 
          type enumeration { 
            enum none; 
            enum replication; 
            enum elimination; 
            enum preof; 
          } 
        }
        leaf sequence-number-length { type enumeration { enum 16-bit; enum 28-bit; } }
        leaf history-length { type uint16; }
      }
    }
  }
}
```

---

## Control Plane: SR-Policy for DetNet

```mermaid
graph LR
    A[Controller] --> B[SR-PCE]
    B --> C[CSPF with Constraints]
    C --> D[Disjoint Paths]
    D --> E[SR Policy\nCandidate Paths]
    E --> F[Headend]
    
    style B fill:#e3f2fd
```

### SR Policy for DetNet (RFC 9256 + DetNet Extensions)

```yaml
sr-policy:
  name: "detnet-flow-100"
  color: 1000
  endpoint: 192.0.2.10
  candidate-paths:
    - preference: 100
      type: explicit
      segment-lists:
        # Primary path
        - weight: 1
          segments:
            - sid: 16001  # Node A
            - sid: 16002  # Node B
            - sid: 16003  # Node C
        # Backup path (link-disjoint)
        - weight: 1
          segments:
            - sid: 16001  # Node A
            - sid: 24010  # Adj A-D
            - sid: 16004  # Node D
            - sid: 16003  # Node C
      constraints:
        bandwidth: 100000000    # 100 Mbps
        max-latency: 1000       # 1ms
        max-jitter: 100         # 100µs
        disjointness: link
        protection-type: preof
```

---

## DetNet Use Cases

### 5G URLLC Transport

```mermaid
graph LR
    A[gNB-DU] --> B[DetNet Edge]
    B --> C[MPLS/SR Core]
    C --> D[DetNet Edge]
    D --> E[gNB-CU]
    
    A -.->|eCPRI| B
    E -.->|F1| D
    
    style A fill:#e3f2fd
    style E fill:#e3f2fd
    style C fill:#fff3e0
```

| Requirement | Value |
|-------------|-------|
| **Latency** | < 1ms (fronthaul), < 5ms (midhaul) |
| **Jitter** | < 100µs |
| **Reliability** | 99.9999% (6 nines) |
| **Availability** | 99.999% |

### Industrial IoT (Industry 4.0)

```mermaid
graph TB
    A[PLC] --> B[DetNet Switch]
    B --> C[Robot Cell 1]
    B --> D[Robot Cell 2]
    B --> E[AGV Fleet]
    B --> F[Quality Inspection]
    B --> G[MES/ERP\nBest Effort]
    
    style C fill:#e8f5e9
    style D fill:#e8f5e9
    style E fill:#e8f5e9
```

- **Cycle Times**: 125µs - 4ms
- **Determinism**: Zero congestion loss
- **Convergence**: IT/OT on single network

### Aerospace (AFDX / ARINC 664)

```mermaid
graph LR
    A[Avionics Switch] --> B[End System 1]
    A --> C[End System 2]
    A --> D[End System N]
    
    A -.->|VL: Virtual Links| B
    A -.->|VL: Virtual Links| C
```

- **Virtual Links**: Bandwidth allocation, latency bounds
- **Redundancy**: Dual bus (A/B), frame replication
- **Certification**: DO-178C, DO-254

---

## Cross-References

| Module | Topic | Relationship |
|--------|-------|--------------|
| [Module 04](../../04-ethernet-switching/README.md) | Ethernet | TSN L2 for DetNet L3 |
| [Module 05](../../05-forwarding-plane/README.md) | MPLS | DetNet MPLS encapsulation |
| [Module 06](../../06-routing-control-plane/README.md) | Traffic Engineering | RSVP-TE, SR-Policy for DetNet |
| [Module 11](../../11-smartnics-dpdk/README.md) | Industrial Switches | TSN/DetNet hardware |
| [Module 16](../11-time-sensitive-networking/README.md) | TSN | TSN as L2 substrate |
| [Module 17](../../17-future-networks/README.md) | 6G | DetNet for 6G transport |

---

## Hands-On Lab

```bash
# Linux DetNet Support (kernel 5.15+)
# CONFIG_NET_DETNET=y

# MPLS DetNet
modprobe mpls_router
modprobe mpls_gso

# Enable DetNet on interface
ip link set dev eth0 type mpls_router

# Configure DetNet flow (tc-detnet)
tc qdisc add dev eth0 root handle 1: detnet

# Add flow
tc filter add dev eth0 parent 1: protocol mpls \
  flower mpls_label 1000 \
  action detnet \
  flow_id 100 \
  seq_num_len 16 \
  history_len 64 \
  replication_mode duplicate \
  elimination_mode duplicate

# SR-Policy for DetNet (FRR)
# /etc/frr/frr.conf
segment-routing
  sr-policy
    color 1000 end-point 192.0.2.10
    candidate-path preference 100 explicit
      segment-list
        index 10 mpls label 16001
        index 20 mpls label 16002
        index 30 mpls label 16003
      constraints
        bandwidth 100000
        max-latency 1000
        disjointness link
    candidate-path preference 200 explicit
      segment-list
        index 10 mpls label 16001
        index 20 mpls label 24010
        index 30 mpls label 16004
        index 40 mpls label 16003

# P4 DetNet (Intel Tofino)
# Use P4Runtime to program DetNet tables
```

---

## Further Reading

- [RFC 8655](https://tools.ietf.org/html/rfc8655) - DetNet Architecture
- [RFC 8938](https://tools.ietf.org/html/rfc8938) - DetNet Data Plane (IPv6)
- [RFC 8964](https://tools.ietf.org/html/rfc8964) - DetNet Data Plane (MPLS)
- [RFC 8966](https://tools.ietf.org/html/rfc8966) - DetNet Flow Information Model
- [RFC 9016](https://tools.ietf.org/html/rfc9016) - DetNet Service Sub-layer
- [RFC 9017](https://tools.ietf.org/html/rfc9017) - DetNet Bounded Latency
- [RFC 9056](https://tools.ietf.org/html/rfc9056) - DetNet YANG Model
- [IETF DetNet WG](https://datatracker.ietf.org/wg/detnet/)
- [DetNet over SRv6](https://datatracker.ietf.org/doc/draft-ietf-detnet-sr/)

---

[<< Previous: Time-Sensitive Networking](../11-time-sensitive-networking/README.md) | [Module 16 Index](../README.md)

<div align="center">
**[⬆ Back to Top](#deterministic-networking-detnet)** | **[📖 Module Index](../README.md)** | **[← Previous](../11-time-sensitive-networking/README.md)** | **[Next →](../17-emerging-networking/README.md)**
</div>
