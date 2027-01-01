[Home](../../README.md)
> [Module 16: Advanced Networking Concepts](../README.md)
> Time-Sensitive Networking (TSN)

[← Previous Topic](../10-in-band-network-telemetry/README.md)
[Module Index](../README.md)
[Next Topic →](../12-deterministic-networking/README.md)

---

# Time-Sensitive Networking (TSN)

**TSN** is a set of IEEE 802.1 standards that provide deterministic, low-latency communication over standard Ethernet. It enables convergence of IT and OT networks for industrial automation, automotive, aerospace, and 5G fronthaul.

## Learning Objectives

- [ ] Understand TSN standards: 802.1Qbv, 802.1Qbu, 802.1Qci, 802.1AS, 802.1CB
- [ ] Configure time-aware shaper (TAS), frame preemption, stream reservation
- [ ] Implement precise time synchronization with 802.1AS (gPTP)
- [ ] Design TSN networks for industrial, automotive, 5G use cases
- [ ] Integrate with Linux: tc-taprio, tc-etf, PTP (linuxptp)

---

## TSN Standards Overview

| Standard | Title | Function | Key Parameters |
|----------|-------|----------|----------------|
| **802.1AS** | gPTP | Time synchronization | < 1µs accuracy |
| **802.1Qbv** | TAS | Time-Aware Shaper | Gate Control List (GCL) |
| **802.1Qbu** | Frame Preemption | Preemptable/express frames | mPacket, hold/release |
| **802.1Qci** | PSFP | Per-Stream Filtering/Policing | Stream ID, gate, flow meter |
| **802.1CB** | FRER | Frame Replication/Elimination | Sequence recovery |
| **802.1Qcc** | Stream Reservation | Centralized/distributed config | Talker/Listener |
| **802.1Qcr** | Asynchronous Shaping | Credit-based shaper | idleSlope, hiCredit |
| **802.1Qdd** | Resource Allocation | YANG models | Network config |

---

## Time Synchronization: 802.1AS (gPTP)

```mermaid
graph LR
    A[Grandmaster Clock] --> B[Boundary Clocks]
    B --> C[End Stations]
    
    A --> A1[PTP Priority1/2]
    A --> A2[Clock Class/Accuracy]
    
    C --> C1[Sync/Follow_Up]
    C --> C2[Pdelay_Req/Resp]
    C --> C3[Best Master Clock Algorithm]
```

### gPTP Message Flow

```mermaid
sequenceDiagram
    participant GM as Grandmaster
    participant BC as Boundary Clock
    participant ES as End Station
    
    GM->>BC: Sync (t1)
    GM->>BC: Follow_Up (t1)
    BC->>ES: Sync (t2')
    BC->>ES: Follow_Up (t2')
    
    ES->>BC: Pdelay_Req (t3)
    BC->>ES: Pdelay_Resp (t4)
    BC->>ES: Pdelay_Resp_Follow_Up (t4)
    
    Note over ES: Offset = ((t2'-t1) - (t4-t3))/2
    Note over ES: Path Delay = (t4-t3)/2
```

### Linux PTP Configuration (linuxptp)

```bash
# /etc/linuxptp/ptp4l.conf
[global]
twoStepFlag             1
slaveOnly               0
priority1               128
priority2               128
domainNumber            24
clockClass              248
clockAccuracy           0xFE
offsetScaledLogVariance 0xFFFF
free_running            0
freq_est_interval       1
dscp_event              56
dscp_general            46
dataset_comparison      G.8275.x
G.8275.defaultDS.localPriority 128

[eth0]
# Master port
logAnnounceInterval     0
logSyncInterval         -3
logMinDelayReqInterval  -3
announceReceiptTimeout  3
syncReceiptTimeout      0
delayAsymmetry          0
fault_reset_interval    4
neighborPropDelayThresh 20000000

[eth1]
# Slave port
logAnnounceInterval     0
logSyncInterval         -3
logMinDelayReqInterval  -3

# Run ptp4l
ptp4l -f /etc/linuxptp/ptp4l.conf -i eth0 -i eth1 -m -S

# PHC synchronization (phc2sys)
phc2sys -s eth0 -c CLOCK_REALTIME -w -m
```

---

## Time-Aware Shaper (802.1Qbv / TAS)

```mermaid
graph TD
    A[Gate Control List] --> B[Gate 0: Best Effort]
    A --> C[Gate 1: Control]
    A --> D[Gate 2: Video]
    A --> E[Gate 3: Audio]
    A --> F[Gate 7: Network Control]
    
    B --> B1[Open: 0-200µs]
    C --> C1[Open: 200-250µs]
    D --> D1[Open: 250-400µs]
    E --> E1[Open: 400-500µs]
    F --> F1[Open: 500-1000µs]
    
    style A fill:#fff3e0
```

### Gate Control List (GCL) Example

```mermaid
timeline
    title TAS Cycle: 1ms (1000µs)
    
    section Gate 7 (NC)
      Open      : 0 - 50µs
      Closed    : 50 - 1000µs
    
    section Gate 3 (Audio)
      Closed    : 0 - 250µs
      Open      : 250 - 350µs
      Closed    : 350 - 1000µs
    
    section Gate 2 (Video)
      Closed    : 0 - 350µs
      Open      : 350 - 550µs
      Closed    : 550 - 1000µs
    
    section Gate 1 (Control)
      Closed    : 0 - 550µs
      Open      : 550 - 650µs
      Closed    : 650 - 1000µs
    
    section Gate 0 (BE)
      Closed    : 0 - 650µs
      Open      : 650 - 1000µs
```

### Linux tc-taprio Configuration

```bash
# 8 traffic classes mapping
tc qdisc add dev eth0 root handle 100: taprio \
  num_tc 8 \
  map 0 1 2 3 4 5 6 7 \
  queues 1@0 1@1 1@2 1@3 1@4 1@5 1@6 1@7 \
  base-time 1555555555000000000 \
  sched-entry S 0xFE 50000 \      # Gate 7 open (NC) - 50µs
  sched-entry S 0x01 200000 \     # Gate 0 open (BE) - 200µs
  sched-entry S 0x08 100000 \     # Gate 3 open (Audio) - 100µs
  sched-entry S 0x04 200000 \     # Gate 2 open (Video) - 200µs
  sched-entry S 0x02 100000 \     # Gate 1 open (Control) - 100µs
  sched-entry S 0x01 350000 \     # Gate 0 open (BE) - 350µs
  flags 0x2 \
  txtime-delay 200000 \
  clockid CLOCK_TAI
```

### Qbv Parameters

| Parameter | Description | Typical Value |
|-----------|-------------|---------------|
| **Cycle Time** | GCL period | 125µs, 250µs, 1ms |
| **Base Time** | Reference time (TAI) | PTP synchronized |
| **Gate States** | Open/Closed per TC | Binary mask (8 bits) |
| **Time Intervals** | Duration per state | Nanoseconds |
| **Guard Band** | Pre-close margin | 10-20µs |
| **Tx Time Offset** | PHY transmission delay | Hardware-specific |

---

## Frame Preemption (802.1Qbu / 802.3br)

```mermaid
graph LR
    A[Express Frame\n(Critical)] --> B[MAC]
    C[Preemptable Frame\n(Best Effort)] --> B
    B --> D[Frame Preemption\nMux]
    D --> E[Wire]
    
    style A fill:#e8f5e9
    style C fill:#fff3e0
```

### Preemption Operation

| Concept | Description |
|---------|-------------|
| **mPacket** | Minimum preemptable fragment (64 bytes min) |
| **Hold** | Express frame arrives → pause preemptable |
| **Release** | Express done → resume preemptable |
| **Verify** | CRC check on resumed fragment |
| **Additional Fragment** | Continuation with sequence |

### Linux tc-mqprio + taprio + frame-preemption

```bash
# Enable frame preemption on interface
ethtool --set-frame-preemption eth0 preemptible-queues-mask 0xFE

# Verify
ethtool --show-frame-preemption eth0

# Combined with TAS
tc qdisc add dev eth0 root handle 100: taprio \
  num_tc 8 \
  map 0 1 2 3 4 5 6 7 \
  queues 1@0 1@1 1@2 1@3 1@4 1@5 1@6 1@7 \
  base-time 1555555555000000000 \
  sched-entry S 0xFE 50000 \
  sched-entry S 0x01 200000 \
  sched-entry S 0x08 100000 \
  sched-entry S 0x04 200000 \
  sched-entry S 0x02 100000 \
  sched-entry S 0x01 350000 \
  flags 0x2 \
  txtime-delay 200000 \
  clockid CLOCK_TAI
```

---

## Per-Stream Filtering & Policing (802.1Qci / PSFP)

```mermaid
graph LR
    A[Stream ID\n(DA+VLAN)] --> B[Stream Filter]
    B --> C[Stream Gate\nOpen/Close]
    C --> D[Flow Meter\nCIR/CBS/EIR/EBS]
    D --> E[Counter\nStats]
```

### PSFP Configuration (YANG)

```yang
module ieee802-dot1q-psfp {
  container stream-filters {
    list stream-filter {
      key "stream-filter-id";
      leaf stream-filter-id { type uint32; }
      leaf stream-handle { type uint32; }
      leaf priority-spec { type uint8; }
      leaf stream-gate-ref { type uint32; }
      leaf flow-meter-ref { type uint32; }
    }
  }
  
  container stream-gates {
    list stream-gate {
      key "stream-gate-id";
      leaf stream-gate-id { type uint32; }
      leaf gate-enabled { type boolean; }
      leaf admin-gate-states { type bits { bit open; bit closed; } }
      list gate-control-list {
        key "index";
        leaf index { type uint32; }
        leaf gate-state { type bits { bit open; bit closed; } }
        leaf time-interval { type uint64; } // nanoseconds
      }
    }
  }
  
  container flow-meters {
    list flow-meter {
      key "flow-meter-id";
      leaf flow-meter-id { type uint32; }
      leaf committed-information-rate { type uint64; } // bps
      leaf committed-burst-size { type uint64; } // bytes
      leaf excess-information-rate { type uint64; }
      leaf excess-burst-size { type uint64; }
      leaf drop-on-yellow { type boolean; }
    }
  }
}
```

---

## Frame Replication & Elimination (802.1CB / FRER)

```mermaid
graph TD
    A[Talker] --> B[Replication\nSeq: 1,2,3...]
    B --> C[Path A]
    B --> D[Path B]
    C --> E[Listener]
    D --> E
    E --> F[Elimination\nDuplicate Discard]
    F --> G[Application]
    
    style B fill:#e3f2fd
    style F fill:#e8f5e9
```

### FRER Operation

| Function | Description |
|----------|-------------|
| **Replication** | Add sequence number, send copies on disjoint paths |
| **Elimination** | Track received sequence numbers, discard duplicates |
| **Recovery** | Handle out-of-order, lost frames |
| **Reset** | Clear history on topology change |

---

## TSN Use Cases

### Industrial Automation (IEC 61158 / PROFINET)

```mermaid
graph LR
    A[PLC Controller] --> B[TSN Switch]
    B --> C[Drive 1\nIsochronous]
    B --> D[Drive 2\nIsochronous]
    B --> E[IO Module\nCyclic]
    B --> F[HMI\nBest Effort]
    
    style C fill:#e8f5e9
    style D fill:#e8f5e9
```

- **Cycle Time**: 125µs, 250µs, 500µs, 1ms, 2ms, 4ms
- **Jitter**: < 1µs
- **Profiles**: PROFINET IRT, EtherCAT, CC-Link IE TSN

### Automotive (IEEE 802.1DG)

```mermaid
graph TB
    A[Zonal Controller] --> B[TSN Switch]
    B --> C[Camera\nVideo]
    B --> D[Lidar\nHigh BW]
    B --> E[Radar\nLow Latency]
    B --> F[Infotainment\nBE]
    B --> G[OBD\nDiagnostics]
```

- **Time Sync**: 802.1AS-2020 (gPTP)
- **Traffic Classes**: 8 (NC, Audio, Video, Control, BE)
- **Frame Preemption**: Critical for safety

### 5G Fronthaul (eCPRI + TSN)

```mermaid
graph LR
    A[DU] --> B[TSN Switch]
    B --> C[RU 1]
    B --> D[RU 2]
    B --> E[RU 3]
    
    A -.->|eCPRI| B
    
    style A fill:#e3f2fd
    style C fill:#e8f5e9
```

- **Sync**: 802.1AS + SyncE (G.8275.1)
- **Latency**: < 100µs (fronthaul), < 1ms (midhaul)
- **Bandwidth**: 10-25Gbps per RU

---

## Cross-References

| Module | Topic | Relationship |
|--------|-------|--------------|
| [Module 04](../../04-ethernet-switching/README.md) | Ethernet | TSN extends 802.1Q/802.3 |
| [Module 11](../../11-smartnics-dpdk/README.md) | Industrial Switches | TSN hardware offload |
| [Module 16](../12-deterministic-networking/README.md) | DetNet | TSN as L2 for DetNet L3 |
| [Module 17](../../17-future-networks/README.md) | 6G | TSN for 6G fronthaul |

---

## Hands-On Lab

```bash
# Linux TSN Tools
sudo apt install linuxptp ethtool iproute2 tc

# Check TSN capabilities
ethtool -i eth0 | grep -i tsn
ethtool --show-features eth0 | grep -i preempt

# Time sync (gPTP)
ptp4l -i eth0 -m -S -f gptp.cfg
phc2sys -s eth0 -c CLOCK_REALTIME -w -m

# TAS configuration
tc qdisc add dev eth0 root handle 100: taprio \
  num_tc 8 map 0 1 2 3 4 5 6 7 \
  queues 1@0 1@1 1@2 1@3 1@4 1@5 1@6 1@7 \
  base-time $(date +%s%N) \
  sched-entry S 0xFF 1000000 \
  flags 0x2 clockid CLOCK_TAI

# Frame preemption
ethtool --set-frame-preemption eth0 preemptible-queues-mask 0xFE

# PSFP (requires kernel 5.12+)
tc qdisc add dev eth0 clsact
tc filter add dev eth0 ingress chain 0 pref 49152 \
  flower skip_sw action_gate \
  gate_id 1 \
  gate_open_time 0 \
  gate_close_time 50000 \
  gate_cycle_time 1000000
```

---

## Further Reading

- [IEEE 802.1 TSN Standards](https://1.ieee802.org/tsn/)
- [IEEE 802.1AS-2020](https://ieeexplore.ieee.org/document/9361622) - gPTP
- [IEEE 802.1Qbv](https://ieeexplore.ieee.org/document/8203999) - TAS
- [IEEE 802.1Qbu](https://ieeexplore.ieee.org/document/7542354) - Frame Preemption
- [IEEE 802.1Qci](https://ieeexplore.ieee.org/document/8032748) - PSFP
- [IEEE 802.1CB](https://ieeexplore.ieee.org/document/8021299) - FRER
- [Linux TSN Documentation](https://www.kernel.org/doc/html/latest/networking/tsn.html)
- [Linux PTP Project](http://linuxptp.sourceforge.net/)

---

[<< Previous: In-Band Network Telemetry](../10-in-band-network-telemetry/README.md) | [Module 16 Index](../README.md) | [Next: Deterministic Networking >>](../12-deterministic-networking/README.md)

<div align="center">
**[⬆ Back to Top](#time-sensitive-networking-tsn)** | **[📖 Module Index](../README.md)** | **[← Previous](../10-in-band-network-telemetry/README.md)** | **[Next →](../12-deterministic-networking/README.md)**
</div>
