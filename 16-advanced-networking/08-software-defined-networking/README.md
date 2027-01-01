[Home](../../README.md)
> [Module 16: Advanced Networking Concepts](../README.md)
> Software-Defined Networking (SDN)

[← Previous Topic](../07-network-function-virtualization/README.md)
[Module Index](../README.md)
[Next Topic →](../09-intent-based-networking/README.md)

---

# Software-Defined Networking (SDN)

**SDN** separates the control plane from the data plane, enabling centralized network control, programmability, and automation through well-defined APIs.

## Learning Objectives

- [ ] Understand SDN architecture: control plane, data plane, northbound/southbound APIs
- [ ] Implement OpenFlow flow tables, group tables, meter tables
- [ ] Use P4Runtime for programmable data plane control
- [ ] Configure gNMI/gNOI for model-driven telemetry and operations
- [ ] Build SDN applications: topology, path computation, policy

---

## SDN Architecture

```mermaid
graph TB
    subgraph Apps [Applications / Northbound]
        A1[Topology Discovery]
        A2[Path Computation]
        A3[Policy Engine]
        A4[Service Orchestration]
        A5[Analytics/Telemetry]
    end
    
    subgraph CP [Control Plane / SDN Controller]
        C1[Device Manager]
        C2[Flow Manager]
        C3[Topology Manager]
        C4[Statistics Manager]
        C5[Northbound API: REST/gRPC]
    end
    
    subgraph SB [Southbound Interface]
        S1[OpenFlow]
        S2[P4Runtime]
        S3[gNMI/gNOI]
        S4[NETCONF/YANG]
        S5[OVSDB]
    end
    
    subgraph DP [Data Plane / Network Devices]
        D1[OpenFlow Switch]
        D2[P4 Switch]
        D3[gNMI Router]
        D4[OVS]
        D5[Whitebox Switch]
    end
    
    Apps --> CP
    CP --> SB
    SB --> DP
    
    style CP fill:#e3f2fd
    style SB fill:#fff3e0
```

### Control Plane Functions

| Function | Description | Protocols |
|----------|-------------|-----------|
| **Device Discovery** | Learn topology, capabilities | LLDP, OpenFlow Features, gNMI Get |
| **Flow Management** | Install/modify/delete flows | OpenFlow FlowMod, P4Runtime Write |
| **Path Computation** | CSPF, SPF, segment routing | Internal algorithms |
| **Policy Enforcement** | ACL, QoS, segmentation | Flow rules, group tables |
| **Telemetry Collection** | Counters, port stats, flow stats | OpenFlow Stats, gNMI Subscribe |
| **Failure Detection** | Link/node failure, fast failover | BFD, OpenFlow PortStatus |

---

## OpenFlow 1.5+ Flow Tables

```mermaid
graph LR
    A[Packet In] --> B[Table 0: Ingress ACL]
    B --> C[Table 1: L2 Forwarding]
    C --> D[Table 2: L3 Routing]
    D --> E[Table 3: MPLS/SR]
    E --> F[Table 4: QoS/Policing]
    F --> G[Table 5: Egress ACL]
    G --> H[Output Port]
    
    B -.->|Goto| C
    C -.->|Goto| D
    D -.->|Goto| E
```

### Flow Entry Structure

| Field | Description |
|-------|-------------|
| **Match** | Header fields, metadata, tunnel ID |
| **Priority** | 0-65535 (higher = more specific) |
| **Idle Timeout** | Seconds of inactivity before expiry |
| **Hard Timeout** | Absolute lifetime in seconds |
| **Cookie** | Opaque controller identifier |
| **Instructions** | Apply-Actions, Clear-Actions, Write-Actions, Goto-Table, Write-Metadata, Meter |
| **Counters** | Packet/byte count, duration |

### OpenFlow FlowMod Example

```python
# Ryu/OpenFlow 1.3 flow mod
from ryu.ofproto import ofproto_v1_3
from ryu.lib.packet import ethernet, ipv4, tcp

def add_flow(datapath, priority, match, actions, idle_timeout=0, hard_timeout=0):
    ofproto = datapath.ofproto
    parser = datapath.ofproto_parser
    
    inst = [parser.OFPInstructionActions(ofproto.OFPIT_APPLY_ACTIONS, actions)]
    
    mod = parser.OFPFlowMod(
        datapath=datapath,
        priority=priority,
        match=match,
        instructions=inst,
        idle_timeout=idle_timeout,
        hard_timeout=hard_timeout,
        cookie=0x12345678,
        flags=ofproto.OFPFF_SEND_FLOW_REM
    )
    datapath.send_msg(mod)

# Example: Allow HTTP from 10.0.0.0/8 to 192.168.1.0/24
match = parser.OFPMatch(
    eth_type=0x0800,
    ipv4_src=('10.0.0.0', '255.0.0.0'),
    ipv4_dst=('192.168.1.0', '255.255.255.0'),
    ip_proto=6,  # TCP
    tcp_dst=80
)
actions = [parser.OFPActionOutput(ofproto.OFPP_NORMAL)]
add_flow(datapath, 100, match, actions)
```

---

## Group Tables (OpenFlow 1.1+)

```mermaid
graph TD
    A[Group Table] --> B[Type: All]
    A --> C[Type: Select]
    A --> D[Type: Indirect]
    A --> E[Type: Fast Failover]
    
    B --> B1[Multicast/Broadcast]
    C --> C1[Load Balancing: Hash/Weight]
    D --> D1[Simple Forwarding]
    E --> E1[Link/Node Protection]
```

### Group Mod Example: ECMP Load Balancing

```python
# Select group for ECMP
buckets = [
    parser.OFPBucket(weight=50, actions=[parser.OFPActionOutput(1)]),
    parser.OFPBucket(weight=50, actions=[parser.OFPActionOutput(2)]),
]

group_mod = parser.OFPGroupMod(
    datapath=datapath,
    command=ofproto.OFPGC_ADD,
    type_=ofproto.OFPGT_SELECT,
    group_id=100,
    buckets=buckets
)
datapath.send_msg(group_mod)

# Flow pointing to group
match = parser.OFPMatch(eth_type=0x0800, ipv4_dst='192.168.1.0/24')
inst = [parser.OFPInstructionActions(ofproto.OFPIT_APPLY_ACTIONS,
    [parser.OFPActionGroup(group_id=100)])]
```

---

## Meter Tables (OpenFlow 1.3+)

```mermaid
graph LR
    A[Meter Table] --> B[Meter Band: Drop]
    A --> C[Meter Band: DSCP Remark]
    
    B --> B1[Rate: packets/sec or KB/sec]
    B --> B2[Burst Size]
    C --> C1[Prec Level]
    C --> C2[Rate + Burst]
```

---

## P4Runtime Control

```mermaid
sequenceDiagram
    participant Ctrl as SDN Controller
    participant P4R as P4Runtime Server
    participant Sw as P4 Switch
    
    Ctrl->>P4R: SetForwardingPipelineConfig(P4Info, DeviceConfig)
    Ctrl->>P4R: WriteRequest(TableEntry: Insert)
    P4R->>Sw: Program Match-Action Tables
    Ctrl->>P4R: ReadRequest(Counter: Port, Flow)
    P4R-->>Ctrl: ReadResponse(Statistics)
    Ctrl->>P4R: StreamChannel(PacketIn/PacketOut)
```

### P4Runtime Table Entry (Protobuf)

```protobuf
table_entry {
  table_id: 0x12345678  // ipv4_lpm
  match {
    field_id: 1         // hdr.ipv4.dstAddr
    lpm {
      value: "\xC0\xA8\x01\x00"
      prefix_len: 24
    }
  }
  action {
    action_id: 0x87654321  // ipv4_forward
    params {
      param_id: 1   // dst_mac
      value: "\x00\x11\x22\x33\x44\x55"
    }
    params {
      param_id: 2   // port
      value: "\x00\x02"
    }
  }
  priority: 100
  idle_timeout_ns: 30000000000
  meter_config {
    meter_id: 100
    cir: 1000000    // 1Gbps
    cburst: 15000
    pir: 2000000
    pburst: 15000
  }
}
```

---

## gNMI / gNOI (Model-Driven)

```mermaid
graph LR
    A[gNMI] --> B[Capabilities]
    A --> C[Get]
    A --> D[Set]
    A --> E[Subscribe]
    
    F[gNOI] --> G[Cert Management]
    F --> H[OS Install/Upgrade]
    F --> I[Reboot/Power]
    F --> J[File Transfer]
    
    K[YANG Models] --> L[OpenConfig]
    K --> M[IETF]
    K --> N[Vendor]
```

### gNMI Subscribe (Telemetry)

```protobuf
// Subscription for interface counters (10s sample)
subscribe {
  subscription {
    path {
      elem { name: "interfaces" }
      elem { name: "interface" }
      elem { name: "state" }
      elem { name: "counters" }
    }
    mode: SAMPLE
    sample_interval: 10000000000  // 10s nanoseconds
    heartbeat_interval: 30000000000
  }
  encoding: PROTO
}
```

---

## SDN Controllers Comparison

| Controller | Language | Southbound | Northbound | Use Case |
|------------|----------|------------|------------|----------|
| **ONOS** | Java | OpenFlow, P4Runtime, gNMI, NETCONF | REST, gRPC | Carrier, Enterprise |
| **OpenDaylight** | Java | OpenFlow, NETCONF, PCEP, BGP-LS | REST, RESTCONF | Enterprise, IoT |
| **Ryu** | Python | OpenFlow, OF-Config, NETCONF | REST, WebSocket | Research, Education |
| **Faucet** | Python | OpenFlow | Prometheus, StackStorm | Access, Campus |
| **Stratum** | C++ | P4Runtime, gNMI | gNMI | P4 Switches |
| **SONiC** | Python/C | SAI, gNMI | REST, gNMI | Data Center |

---

## Cross-References

| Module | Topic | Relationship |
|--------|-------|--------------|
| [Module 06](../../06-routing-control-plane/README.md) | Control Plane | SDN controller as control plane |
| [Module 14](../../14-service-provider-mpls/README.md) | SDN Controller | BGP-LS, PCEP, TE tunnels |
| [Module 16](../03-data-plane-programming-p4/README.md) | P4Runtime | P4 data plane control |
| [Module 16](../04-ebpf-xdp-networking/README.md) | gNMI | Model-driven telemetry |
| [Module 16](../09-intent-based-networking/README.md) | Intent-Based | SDN as IBN substrate |

---

## Hands-On Lab

```bash
# ONOS (requires Java 11+)
docker run -d --name onos -p 8181:8181 -p 6653:6653 -p 8101:8101 onosproject/onos

# Ryu controller
pip install ryu
ryu-manager ryu.app.simple_switch_13

# Mininet for testing
sudo mn --controller=remote,ip=127.0.0.1,port=6653 --topo=linear,4 --switch=ovsk,protocols=OpenFlow13

# P4Runtime (Stratum + bmv2)
docker run -d --name stratum -p 9559:9559 stratumproject/stratum_bmv2

# gNMI client (gnmic)
gnmic -a localhost:9339 -u admin -p admin \
  get --path "/interfaces/interface[name=eth0]/state/counters"

# OpenConfig models
git clone https://github.com/openconfig/public.git
```

---

## Further Reading

- [OpenFlow Spec](https://www.opennetworking.org/software-defined-standards/specifications/)
- [P4Runtime Spec](https://github.com/p4lang/p4runtime)
- [gNMI Spec](https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md)
- [gNOI Spec](https://github.com/openconfig/reference/blob/master/rpc/gnoi/gnoi-specification.md)
- [OpenConfig Models](https://github.com/openconfig/public)
- [ONOS Documentation](https://docs.onosproject.org/)
- [Stratum Documentation](https://stratumproject.io/docs/)

---

[<< Previous: Network Function Virtualization](../07-network-function-virtualization/README.md) | [Module 16 Index](../README.md) | [Next: Intent-Based Networking >>](../09-intent-based-networking/README.md)

<div align="center">
**[⬆ Back to Top](#software-defined-networking-sdn)** | **[📖 Module Index](../README.md)** | **[← Previous](../07-network-function-virtualization/README.md)** | **[Next →](../09-intent-based-networking/README.md)**
</div>
