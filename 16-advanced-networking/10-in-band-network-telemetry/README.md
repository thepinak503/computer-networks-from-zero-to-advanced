[Home](../../README.md)
> [Module 16: Advanced Networking Concepts](../README.md)
> In-Band Network Telemetry (INT)

[← Previous Topic](../09-intent-based-networking/README.md)
[Module Index](../README.md)
[Next Topic →](../11-time-sensitive-networking/README.md)

---

# In-Band Network Telemetry (INT)

**INT** embeds telemetry data directly into data packets as they traverse the network, providing per-hop, per-flow visibility without requiring separate monitoring infrastructure.

## Learning Objectives

- [ ] Understand INT architecture: metadata, headers, encapsulation
- [ ] Implement INT in P4 data planes (source, transit, sink)
- [ ] Configure INT-MX (eBPF), INT-over-UDP, INT-over-Geneve
- [ ] Analyze telemetry data: latency, queue depth, congestion, path
- [ ] Integrate with analytics platforms: Kafka, ClickHouse, Grafana

---

## INT Architecture

```mermaid
graph LR
    A[Source\nHost/Switch] --> B[Transit Switches]
    B --> C[Sink\nCollector]
    
    A --> A1[Add INT Header\nMetadata Stack]
    B --> B1[Push Metadata\nPer-Hop Data]
    C --> C1[Strip Header\nProcess/Export]
    
    style A fill:#e8f5e9
    style B fill:#fff3e0
    style C fill:#e3f2fd
```

### INT Metadata Types

| Metadata | Bits | Description |
|----------|------|-------------|
| **Switch ID** | 32 | Unique device identifier |
| **Ingress Port** | 16 | Input interface |
| **Egress Port** | 16 | Output interface |
| **Egress Spec** | 16 | Resolved output port |
| **Ingress Timestamp** | 48/64 | Entry time (ns) |
| **Egress Timestamp** | 48/64 | Exit time (ns) |
| **Queue ID** | 16 | Output queue |
| **Queue Occupancy** | 32 | Bytes in queue |
| **Buffer Occupancy** | 32 | Shared buffer usage |
| **Hop Latency** | 32 | Egress - Ingress (ns) |
| **Congestion** | 1 | ECN/queue threshold |

---

## INT Encapsulation Formats

### INT over IPv4/IPv6 (INT-MX)

```mermaid
graph LR
    A[Ethernet] --> B[IPv4/IPv6]
    B --> C[UDP:Port 4789]
    C --> D[INT Header]
    D --> E[Metadata Stack]
    E --> F[Original Payload]
```

### INT over Geneve (INT-Geneve)

```mermaid
graph LR
    A[Ethernet] --> B[IPv4/IPv6]
    B --> C[UDP:Port 6081]
    C --> D[Geneve Header]
    D --> E[INT Option TLV]
    E --> F[Metadata Stack]
    F --> G[Original Payload]
```

### Native INT (P4 Switch-to-Switch)

```mermaid
graph LR
    A[Ethernet] --> B[INT ShIM]
    B --> C[INT Header]
    C --> D[Metadata Stack]
    D --> E[Payload]
```

---

## INT Header Structure (P4)

```p4
// INT Header (simplified from INT spec)
header int_header_t {
    bit<4>  version;        // 0x2
    bit<2>  rep;            // 00
    bit<1>  c;              // Copy to CPU
    bit<1>  e;              // E bit (max hops)
    bit<1>  rsvd1;
    bit<7>  rsvd2;
    bit<3>  instruction_mask_0003;
    bit<5>  instruction_mask_0407;
    bit<8>  instruction_mask_0815;
    bit<8>  instruction_mask_1623;
    bit<8>  instruction_mask_2431;
    bit<16> max_hops;       // Max 255
    bit<16> total_hops;     // Actual hops
    bit<16> instruction_count; // Valid instructions
    bit<16> rsvd3;
}

// Metadata Stack Entry (per hop)
header int_metadata_t {
    bit<32> switch_id;
    bit<16> ingress_port;
    bit<16> egress_port;
    bit<48> ingress_timestamp;  // or 64-bit
    bit<48> egress_timestamp;
    bit<16> queue_id;
    bit<32> queue_occupancy;
    bit<32> buffer_occupancy;
    bit<16> ingress_global_timestamp; // Optional
    bit<16> egress_global_timestamp;  // Optional
}

// INT Header with metadata array
header int_full_t {
    int_header_t   header;
    int_metadata_t metadata[32];  // Max hops
}
```

---

## P4 INT Implementation

### Source Node (Add INT Header)

```p4
control MyIngress(inout headers hdr, inout metadata meta, ...) {
    
    // INT instruction bitmask
    const bit<32> INT_INSTRUCTIONS = 
        (1 << 0)   // Switch ID
      | (1 << 1)   // Ingress Port
      | (1 << 2)   // Egress Port
      | (1 << 3)   // Egress Spec
      | (1 << 4)   // Ingress Timestamp
      | (1 << 5)   // Egress Timestamp
      | (1 << 6)   // Queue ID
      | (1 << 7)   // Queue Occupancy
      | (1 << 8);  // Buffer Occupancy
    
    action add_int_header() {
        hdr.int.setValid();
        hdr.int.header.version = 2;
        hdr.int.header.instruction_mask_0003 = INT_INSTRUCTIONS[7:0];
        hdr.int.header.instruction_mask_0407 = INT_INSTRUCTIONS[15:8];
        hdr.int.header.instruction_mask_0815 = INT_INSTRUCTIONS[23:16];
        hdr.int.header.instruction_mask_1623 = INT_INSTRUCTIONS[31:24];
        hdr.int.header.max_hops = 32;
        hdr.int.header.total_hops = 0;
        hdr.int.header.instruction_count = 9;
        
        // Initialize first metadata entry
        hdr.int.metadata[0].setValid();
        hdr.int.metadata[0].switch_id = SWITCH_ID;
        hdr.int.metadata[0].ingress_port = standard_metadata.ingress_port;
        hdr.int.metadata[0].ingress_timestamp = standard_metadata.ingress_global_timestamp;
    }
    
    table add_int {
        key = { hdr.ipv4.protocol: exact; }
        actions = { add_int_header; NoAction; }
        default_action = NoAction();
        size = 16;
    }
    
    apply {
        // Add INT to sampled flows (e.g., 1:1000)
        if (hdr.ipv4.isValid() && hdr.ipv4.protocol == 253) { // INT protocol
            add_int.apply();
        }
    }
}
```

### Transit Node (Push Metadata)

```p4
control MyIngress(inout headers hdr, inout metadata meta, ...) {
    
    action push_int_metadata() {
        // Check if INT header present and not at max hops
        if (hdr.int.isValid() && hdr.int.header.total_hops < hdr.int.header.max_hops) {
            bit<16> hop = hdr.int.header.total_hops;
            
            // Validate next metadata entry
            hdr.int.metadata[hop].setValid();
            
            // Populate metadata
            hdr.int.metadata[hop].switch_id = SWITCH_ID;
            hdr.int.metadata[hop].ingress_port = standard_metadata.ingress_port;
            hdr.int.metadata[hop].ingress_timestamp = standard_metadata.ingress_global_timestamp;
            
            // Increment hop count
            hdr.int.header.total_hops = hop + 1;
        }
    }
    
    apply {
        if (hdr.int.isValid()) {
            push_int_metadata();
        }
    }
}

control MyEgress(inout headers hdr, inout metadata meta, ...) {
    
    action update_egress_metadata() {
        if (hdr.int.isValid() && hdr.int.header.total_hops > 0) {
            bit<16> hop = hdr.int.header.total_hops - 1;
            
            hdr.int.metadata[hop].egress_port = standard_metadata.egress_spec;
            hdr.int.metadata[hop].egress_timestamp = standard_metadata.egress_global_timestamp;
            hdr.int.metadata[hop].queue_id = standard_metadata.enq_qid;
            hdr.int.metadata[hop].queue_occupancy = standard_metadata.deq_qdepth;
        }
    }
    
    apply {
        if (hdr.int.isValid()) {
            update_egress_metadata();
        }
    }
}
```

### Sink Node (Extract & Export)

```p4
control MyIngress(inout headers hdr, inout metadata meta, ...) {
    
    action export_int_to_cpu() {
        // Clone packet to CPU port for processing
        clone3(standard_metadata.INGRESS_CLONE, CPU_PORT, 0);
        
        // Optionally strip INT header for normal forwarding
        hdr.int.setInvalid();
    }
    
    table export_int {
        key = { hdr.int.header.total_hops: exact; }
        actions = { export_int_to_cpu; NoAction; }
        default_action = NoAction();
        size = 32;
    }
    
    apply {
        if (hdr.int.isValid()) {
            export_int.apply();
        }
    }
}
```

---

## eBPF INT (INT-MX on Linux)

```c
// XDP program to add INT header (source)
SEC("xdp")
int xdp_int_source(struct xdp_md *ctx) {
    // Parse packet, check if INT sampling
    // Push INT shim + header + first metadata
    // Redirect to TX or userspace
    return XDP_TX;
}

// tc-BPF for transit (push metadata)
SEC("tc")
int tc_int_transit(struct __sk_buff *skb) {
    // bpf_skb_adjust_room to make space
    // Fill metadata: switch_id, timestamps, queue depth
    // Use bpf_ktime_get_ns() for timestamps
    return TC_ACT_OK;
}

// Userspace collector (libbpf + ringbuf)
struct int_metadata {
    __u32 switch_id;
    __u16 ingress_port;
    __u16 egress_port;
    __u64 ingress_ts;
    __u64 egress_ts;
    __u16 queue_id;
    __u32 queue_occupancy;
};

struct int_report {
    __u32 flow_id;
    __u16 hop_count;
    struct int_metadata hops[32];
};
```

---

## Telemetry Analytics Pipeline

```mermaid
graph LR
    A[INT Sink\nCollector] --> B[Kafka\nStreaming]
    B --> C[Stream Processor\nFlink/ksqlDB]
    C --> D[Time-Series DB\nClickHouse/TimescaleDB]
    D --> E[Grafana\nDashboards]
    D --> F[Alerting\nPrometheus/Alertmanager]
    D --> G[ML Anomaly\nDetection]
    
    style B fill:#fff3e0
    style D fill:#e8f5e9
```

### Key Queries (ClickHouse)

```sql
-- Per-hop latency distribution
SELECT 
    switch_id,
    quantile(0.50)(hop_latency_ns) as p50,
    quantile(0.95)(hop_latency_ns) as p95,
    quantile(0.99)(hop_latency_ns) as p99,
    count() as samples
FROM int_telemetry
WHERE timestamp > now() - 300
GROUP BY switch_id
ORDER BY p99 DESC;

-- Path latency for specific flow
SELECT 
    flow_id,
    arrayJoin(hops) as hop,
    hop.switch_id,
    hop.hop_latency_ns
FROM int_telemetry
WHERE flow_id = '10.0.1.5:12345->192.168.1.10:80'
  AND timestamp > now() - 60
ORDER BY timestamp, hop_count;

-- Congestion hotspots
SELECT 
    switch_id,
    egress_port,
    avg(queue_occupancy) as avg_queue,
    max(queue_occupancy) as max_queue,
    countIf(congested) as congestion_events
FROM int_telemetry
ARRAY JOIN hops
WHERE timestamp > now() - 300
GROUP BY switch_id, egress_port
HAVING avg_queue > 1000000
ORDER BY avg_queue DESC;
```

---

## Cross-References

| Module | Topic | Relationship |
|--------|-------|--------------|
| [Module 12](../../12-network-telemetry/README.md) | Telemetry | INT as in-band telemetry |
| [Module 13](../../13-network-management/README.md) | Monitoring | INT for real-time visibility |
| [Module 16](../03-data-plane-programming-p4/README.md) | P4 | INT implementation in P4 |
| [Module 16](../04-ebpf-xdp-networking/README.md) | eBPF/XDP | INT-MX on Linux |

---

## Hands-On Lab

```bash
# P4 INT Tutorial (P4Lang)
git clone https://github.com/p4lang/tutorials
cd tutorials/exercises/INT
make run

# INT Collector (Go)
go get github.com/p4lang/p4runtime-go
# Implement collector using p4runtime-go

# eBPF INT (Kernel 5.10+)
# Requires: bpftool, libbpf, kernel with INT support
# See: https://github.com/Intel/INT-Toolkit

# Analytics: ClickHouse + Grafana
docker run -d --name clickhouse -p 8123:8123 -p 9000:9000 \
  -v clickhouse-data:/var/lib/clickhouse clickhouse/clickhouse-server

# Grafana dashboard for INT
# Import dashboard ID: 15556 (INT Telemetry)
```

---

## Further Reading

- [INT Specification](https://p4.org/assets/INT/INT-spec-v2.1.pdf)
- [INT Data Plane](https://github.com/p4lang/p4-applications/tree/main/INT)
- [In-band Network Telemetry](https://www.intel.com/content/www/us/en/architecture-and-technology/in-band-network-telemetry.html)
- [INT on P4](https://github.com/p4lang/tutorials/tree/master/exercises/INT)
- [ClickHouse for Network Analytics](https://clickhouse.com/docs/en/getting-started/example-datasets/network-logs)
- [gNMI vs INT](https://www.openconfig.net/blog/2021-01-15-gnmi-vs-int/)

---

[<< Previous: Intent-Based Networking](../09-intent-based-networking/README.md) | [Module 16 Index](../README.md) | [Next: Time-Sensitive Networking >>](../11-time-sensitive-networking/README.md)

<div align="center">
**[⬆ Back to Top](#in-band-network-telemetry-int)** | **[📖 Module Index](../README.md)** | **[← Previous](../09-intent-based-networking/README.md)** | **[Next →](../11-time-sensitive-networking/README.md)**
</div>
