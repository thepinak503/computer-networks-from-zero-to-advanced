[Home](../../README.md)
> [Module 16: Advanced Networking Concepts](../README.md)
> P4 Data Plane Programming

[← Previous Topic](../02-segment-routing/README.md)
[Module Index](../README.md)
[Next Topic →](../04-ebpf-xdp-networking/README.md)

---

# P4 Data Plane Programming

**P4 (Programming Protocol-independent Packet Processors)** is a domain-specific language for defining packet processing behavior in programmable data planes (switches, NICs, FPGAs, ASICs).

## Learning Objectives

- [ ] Understand P4 architecture: programmable parser, match-action tables, deparser
- [ ] Write P4 programs for custom protocols and network functions
- [ ] Compile and deploy to targets: BMv2, Tofino, P4Runtime, P4C
- [ ] Implement stateful processing with registers, meters, counters
- [ ] Integrate with control plane via P4Runtime/gNMI

---

## P4 Architecture

```mermaid
graph LR
    A[Parser] --> B[Ingress Match-Action]
    B --> C[Egress Match-Action]
    C --> D[Deparser]
    
    subgraph "Stateful Memory"
        E[Registers]
        F[Counters]
        G[Meters]
        H[Register Arrays]
    end
    
    B -.-> E
    B -.-> F
    B -.-> G
    C -.-> E
    C -.-> F
    C -.-> G
```

### Core Components

| Component | Purpose | Key Constructs |
|-----------|---------|----------------|
| **Parser** | Extract headers, build PHV | `state`, `transition`, `extract`, `verify` |
| **Match-Action** | Forwarding logic | `table`, `action`, `key`, `matches` |
| **Control** | Pipeline flow | `apply`, `if/else`, `switch` |
| **Deparser** | Reconstruct packet | `emit`, `deparse` |
| **Externs** | Target-specific | `checksum`, `hash`, `random`, `timestamp` |

---

## P4 Program Structure

```p4
// Header definitions
header ethernet_t {
    bit<48> dstAddr;
    bit<48> srcAddr;
    bit<16> etherType;
}

header ipv4_t {
    bit<4> version;
    bit<4> ihl;
    bit<8> diffserv;
    bit<16> totalLen;
    bit<16> identification;
    bit<3> flags;
    bit<13> fragOffset;
    bit<8> ttl;
    bit<8> protocol;
    bit<16> hdrChecksum;
    bit<32> srcAddr;
    bit<32> dstAddr;
}

// Parser
parser MyParser(packet_in packet,
                out headers hdr,
                inout metadata meta,
                inout standard_metadata_t sm) {
    state start {
        packet.extract(hdr.ethernet);
        transition select(hdr.ethernet.etherType) {
            0x0800: parse_ipv4;
            default: accept;
        }
    }
    state parse_ipv4 {
        packet.extract(hdr.ipv4);
        transition accept;
    }
}

// Ingress control
control MyIngress(inout headers hdr,
                  inout metadata meta,
                  inout standard_metadata_t sm) {
    
    // Match-action table
    table ipv4_lpm {
        key = { hdr.ipv4.dstAddr: lpm; }
        actions = { ipv4_forward; drop; }
        size = 1024;
        default_action = drop();
    }
    
    action ipv4_forward(bit<48> dstMac, bit<9> port) {
        hdr.ethernet.dstAddr = dstMac;
        hdr.ethernet.srcAddr = sm.egress_spec;
        sm.egress_spec = port;
        hdr.ipv4.ttl = hdr.ipv4.ttl - 1;
    }
    
    apply {
        if (hdr.ipv4.isValid()) {
            ipv4_lpm.apply();
        }
    }
}
```

---

## Target Architectures

| Target | Type | P4 Version | Use Case |
|--------|------|------------|----------|
| **BMv2 (simple_switch)** | Software switch | P4_16 | Development, testing, education |
| **Tofino (Intel)** | Fixed-function ASIC | P4_16 + TNA | High-performance production |
| **FPGA (NetFPGA, Xilinx)** | Reconfigurable | P4_16 | Research, custom acceleration |
| **vPP (Vector Packet Processing)** | Software | P4_16 | DPDK integration |
| **P4Pi (Raspberry Pi)** | Embedded | P4_16 | Edge, IoT |

---

## P4Runtime & Control Plane Integration

```mermaid
sequenceDiagram
    participant CP as Control Plane
    participant PR as P4Runtime Server
    participant DP as Data Plane (P4)
    
    CP->>PR: SetForwardingPipelineConfig (P4Info + Device Config)
    CP->>PR: WriteRequest (TableEntry: Insert/Modify/Delete)
    PR->>DP: Program tables
    DP-->>PR: IdleTimeout notification
    PR-->>CP: StreamMessageResponse
    
    CP->>PR: ReadRequest (Counters, Meters, Registers)
    PR-->>CP: ReadResponse (Telemetry data)
```

### Table Entry Example

```protobuf
// P4Runtime TableEntry
table_entry {
  table_id: 33554432  // ipv4_lpm
  match {
    field_id: 1       // hdr.ipv4.dstAddr
    lpm {
      value: "\xC0\xA8\x01\x00"  // 192.168.1.0
      prefix_len: 24
    }
  }
  action {
    action_id: 16842753  // ipv4_forward
    params {
      param_id: 1  // dstMac
      value: "\x00\x11\x22\x33\x44\x55"
    }
    params {
      param_id: 2  // port
      value: "\x00\x02"
    }
  }
  priority: 10
  idle_timeout_ns: 30000000000
}
```

---

## Advanced P4 Features

<details>
<summary><strong>Stateful Processing</strong></summary>

```p4
// Register array for flow state
register<bit<32>>(10000) flow_counters;

// Meter for rate limiting
meter<bit<32>, bit<32>>(1000) token_bucket_meter {
    type: packets;
}

// Counter for statistics
counter<bit<64>, bit<64>>(10000) ipv4_counters {
    type: packets_and_bytes;
}
```

</details>

<details>
<summary><strong>Recirculation & Cloning</strong></summary>

```p4
// Clone packet to CPU for control plane
action clone_to_cpu() {
    clone3(standard_metadata_t.INGRESS_CLONE, 0, 0);
}

// Recirculate for multi-pass processing
action recirculate() {
    resubmit();  // or recirculate()
}
```

</details>

<details>
<summary><strong>Digest/Notifications</strong></summary>

```p4
// Learning digest for MAC learning
digest<bit<48>>(1024) mac_learn_digest;

action learn_mac(bit<48> src) {
    mac_learn_digest.pack(src);
}
```

</details>

---

## Cross-References

| Module | Topic | Relationship |
|--------|-------|--------------|
| [Module 11](../../11-smartnics-dpdk/README.md) | SmartNICs | P4 on SmartNICs (BlueField, IPU) |
| [Module 14](../../14-service-provider-mpls/README.md) | Programmable Data Plane | P4 for SRv6, EVPN, custom encaps |
| [Module 16](../04-ebpf-xdp-networking/README.md) | eBPF/XDP | P4 vs eBPF: hardware vs kernel |
| [Module 16](../08-software-defined-networking/README.md) | SDN | P4Runtime as southbound API |

---

## Hands-On Lab

```bash
# Install P4C compiler
git clone https://github.com/p4lang/p4c
cd p4c && mkdir build && cd build
cmake .. && make -j$(nproc) && sudo make install

# Compile P4 program for BMv2
p4c --target bmv2 --arch v1model my_program.p4

# Run BMv2 switch
simple_switch --interface 0@veth0 --interface 1@veth1 my_program.json

# P4Runtime client (Python)
pip install p4runtime-sh
p4runtime-sh --grpc-addr localhost:9559 --device-id 1 --election-id 0,1
```

---

## Further Reading

- [P4_16 Language Spec](https://p4.org/p4-spec/docs/P4-16-v1.2.2.html)
- [P4Runtime Spec](https://github.com/p4lang/p4runtime)
- [P4 Tutorials](https://github.com/p4lang/tutorials)
- [BMv2 Repository](https://github.com/p4lang/behavioral-model)
- [P4_16 Examples](https://github.com/p4lang/p4c/blob/master/testdata/p4_16_samples/)

---

[<< Previous: Segment Routing](../02-segment-routing/README.md) | [Module 16 Index](../README.md) | [Next: eBPF/XDP Networking >>](../04-ebpf-xdp-networking/README.md)

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Network Devices (Module 11)](../11-network-devices-and-infrastructure/README.md) | Switch | Programmable switch |
| [Routing (Module 06)](../06-routing/README.md) | Data Plane | Data plane programming |
| [Management (Module 13)](../13-network-management-and-troubleshooting/README.md) | Modern Mgmt | P4Runtime |


<div align="center">
**[⬆ Back to Top](#p4-data-plane-programming)** | **[📖 Module Index](../README.md)** | **[← Previous](../02-segment-routing/README.md)** | **[Next →](../04-ebpf-xdp-networking/README.md)**
</div>
