[Home](../../README.md) > [Module 13](../README.md) > Monitoring & Observability

---

# Monitoring & Observability

Building comprehensive network observability — metrics, logs, traces, and alerting for proactive network operations.

## Learning Objectives

By the end of this topic, you will be able to:

- [ ] Design a network observability stack (metrics, logs, traces)
- [ ] Implement SNMP, streaming telemetry, and flow collection
- [ ] Build meaningful dashboards and alerting rules
- [ ] Apply RED/USE methods for network services
- [ ] Correlate network and application telemetry
- [ ] Implement distributed tracing for network paths

---

## Observability Pillars for Networks

```mermaid
graph TB
    subgraph Pillars[Three Pillars of Observability]
        Metrics[Metrics\nQuantitative measurements\nover time]
        Logs[Logs\nImmutable event records\nwith timestamps]
        Traces[Traces\nRequest flow across\ncomponents]
    end
    
    subgraph Network[Network-Specific]
        Flows[Flow Records\nNetFlow/IPFIX/sFlow]
        Streaming[Streaming Telemetry\ngNMI/NETCONF]
        SNMP[SNMP Polling\nLegacy but universal]
        Active[Active Probing\nPing, TWAMP, iPerf]
    end
    
    Metrics --> Flows
    Metrics --> Streaming
    Metrics --> SNMP
    Metrics --> Active
    Logs --> Syslog[Syslog/Journald]
    Logs --> Audit[Audit Logs]
    Traces --> PathTrace[Path Tracing]
    Traces --> AppTrace[App-Level Tracing]
```

### Network Telemetry Sources Comparison

| Source | Latency | Granularity | Overhead | Best For |
|--------|---------|-------------|----------|----------|
| **SNMP Polling** | 30-300s | Interface/device | Low | Universal compatibility, inventory |
| **Streaming Telemetry (gNMI)** | <1s | Sub-interface, per-flow | Medium | High-res metrics, real-time |
| **NetFlow/IPFIX** | 1-60s | Per-flow | Low | Traffic analysis, security, capacity |
| **sFlow** | 1-10s | Sampled packets | Very Low | High-speed links, overview |
| **Active Probing** | Configurable | End-to-end path | Medium | SLA verification, path health |
| **Syslog** | Real-time | Event-driven | Low | Config changes, faults, security |

---

## Metrics Collection Architecture

### Prometheus + SNMP Exporter

```yaml
# prometheus.yml
global:
  scrape_interval: 60s
  evaluation_interval: 60s

scrape_configs:
  # SNMP targets via exporter
  - job_name: 'snmp-network-devices'
    static_configs:
      - targets:
          - 'core-01:161'
          - 'core-02:161'
          - 'dist-01:161'
        labels:
          environment: 'production'
          role: 'core'
    metrics_path: /snmp
    params:
      module: [if_mib]
    relabel_configs:
      - source_labels: [__address__]
        target_label: __param_target
      - source_labels: [__param_target]
        target_label: instance
      - target_label: __address__
        replacement: snmp-exporter:9116

  # gNMI streaming targets (via gnmi-collector)
  - job_name: 'gnmi-streaming'
    static_configs:
      - targets:
          - 'core-01:57400'
          - 'core-02:57400'
        labels:
          environment: 'production'
          role: 'core'
    metrics_path: /metrics

  # Node exporter for Linux hosts
  - job_name: 'node-exporter'
    static_configs:
      - targets: ['host-01:9100', 'host-02:9100']
        labels:
          environment: 'production'

alerting:
  alertmanagers:
    - static_configs:
        - targets: ['alertmanager:9093']

rule_files:
  - 'rules/*.yml'
```

### SNMP Exporter Module (if_mib.yml)

```yaml
# snmp_exporter/if_mib.yml
modules:
  if_mib:
    walk:
      - 1.3.6.1.2.1.2.2.1.2    # ifDescr
      - 1.3.6.1.2.1.31.1.1.1.1 # ifName
      - 1.3.6.1.2.1.2.2.1.7    # ifAdminStatus
      - 1.3.6.1.2.1.2.2.1.8    # ifOperStatus
      - 1.3.6.1.2.1.31.1.1.1.6 # ifHCInOctets
      - 1.3.6.1.2.1.31.1.1.1.10 # ifHCOutOctets
      - 1.3.6.1.2.1.2.2.1.14   # ifInErrors
      - 1.3.6.1.2.1.2.2.1.20   # ifOutErrors
      - 1.3.6.1.2.1.2.2.1.13   # ifInDiscards
      - 1.3.6.1.2.1.2.2.1.19   # ifOutDiscards
      - 1.3.6.1.2.1.2.2.1.9    # ifLastChange
      - 1.3.6.1.2.1.31.1.1.1.18 # ifHighSpeed
    metrics:
      - name: if_admin_status
        oid: 1.3.6.1.2.1.2.2.1.7
        type: Enum
        indexes:
          - labelname: ifIndex
            type: Integer
        lookups:
          - labels: [ifAdminStatus]
            labelname: status
            mapping:
              "1": "up"
              "2": "down"
              "3": "testing"
      
      - name: if_oper_status
        oid: 1.3.6.1.2.1.2.2.1.8
        type: Enum
        indexes:
          - labelname: ifIndex
            type: Integer
        lookups:
          - labels: [ifOperStatus]
            labelname: status
            mapping:
              "1": "up"
              "2": "down"
              "3": "testing"
              "4": "unknown"
              "5": "dormant"
              "6": "notPresent"
              "7": "lowerLayerDown"
      
      - name: if_hc_in_octets
        oid: 1.3.6.1.2.1.31.1.1.1.6
        type: Counter64
        indexes:
          - labelname: ifIndex
            type: Integer
      
      - name: if_hc_out_octets
        oid: 1.3.6.1.2.1.31.1.1.1.10
        type: Counter64
        indexes:
          - labelname: ifIndex
            type: Integer
      
      - name: if_errors_total
        oid: 1.3.6.1.2.1.2.2.1.14
        type: Counter64
        indexes:
          - labelname: ifIndex
            type: Integer
            direction: in
      - name: if_errors_total
        oid: 1.3.6.1.2.1.2.2.1.20
        type: Counter64
        indexes:
          - labelname: ifIndex
            type: Integer
            direction: out
```

---

## Streaming Telemetry with gNMI

### gNMI Collector Configuration

```yaml
# gnmi-collector/config.yaml
targets:
  - name: core-switches
    addresses:
      - core-01:57400
      - core-02:57400
    credentials:
      username: "{{ env.GNMI_USER }}"
      password: "{{ env.GNMI_PASS }}"
    subscriptions:
      - name: interface-counters
        paths:
          - /interfaces/interface/state/counters
        mode: SAMPLE
        sample_interval: 10s
        heartbeat_interval: 30s
      - name: bgp-peers
        paths:
          - /network-instances/network-instance/protocols/protocol/bgp/neighbors/neighbor/state
        mode: ON_CHANGE
      - name: system-metrics
        paths:
          - /system/cpu/state/utilization
          - /system/memory/state/used
        mode: SAMPLE
        sample_interval: 30s

outputs:
  - type: prometheus
    address: 0.0.0.0:9101
    path: /metrics
  - type: kafka
    brokers:
      - kafka-01:9092
      - kafka-02:9092
    topic: network-telemetry
    format: json
```

### OpenConfig Telemetry Paths

| Path | Description | Recommended Mode |
|------|-------------|------------------|
| `/interfaces/interface/state/counters` | Interface counters (octets, packets, errors) | SAMPLE 10-30s |
| `/interfaces/interface/state/oper-status` | Operational status | ON_CHANGE |
| `/bgp/neighbors/neighbor/state/session-state` | BGP session state | ON_CHANGE |
| `/bgp/neighbors/neighbor/state/messages` | BGP message counters | SAMPLE 30s |
| `/ospf/areas/area/interfaces/interface/state` | OSPF interface state | ON_CHANGE |
| `/system/cpu/state/utilization` | CPU utilization | SAMPLE 30s |
| `/system/memory/state/used` | Memory usage | SAMPLE 60s |
| `/optical/physical-channels/channel/state` | Optical power levels | SAMPLE 60s |

---

## Flow Collection (NetFlow/IPFIX/sFlow)

### Collector Architecture

```mermaid
graph LR
    Devices[Network Devices] -->|NetFlow v9/IPFIX/sFlow| Collector[Flow Collector\nnProbe, ntopng, ElastiFlow]
    Collector -->|Enrich| Enrichment[GeoIP, ASN,\nThreat Intel]
    Enrichment --> Storage[(Time-Series DB\nClickHouse, InfluxDB)]
    Storage --> Query[Query/API Layer]
    Query --> Dashboards[Grafana/Kibana]
    Query --> Alerts[Alerting Engine]
```

### nProbe Configuration (nfcapd)

```bash
# /etc/nprobe/nprobe.conf
# Listen on UDP 2055 for NetFlow v5/v9
-n 2055

# Listen on UDP 6343 for IPFIX
-i 6343

# Listen on UDP 6343 for sFlow
-s 6343

# Output to Kafka
-k kafka-01:9092,kafka-02:9092
-K netflow

# Or output to file (nfcapd format)
-w /var/log/nprobe/
-W 300  # Rotate every 5 minutes

# Enable plugins
-p nprobe.d/geoip.so
-p nprobe.d/asn.so
```

### ElastiFlow (NetFlow → Elasticsearch)

```yaml
# elastiflow.yml
elastiflow:
  netflow:
    host: "0.0.0.0"
    port: 2055
    workers: 4
    queue_size: 10000
  
  ipfix:
    host: "0.0.0.0"
    port: 4739
    workers: 4
  
  sflow:
    host: "0.0.0.0"
    port: 6343
    workers: 2

processor:
  enrich:
    geoip: true
    asn: true
    dns: false
    threat_intel: true
    custom_fields:
      - name: "device_role"
        source: "exporter_ip"
        mapping:
          "10.10.10.1": "core"
          "10.10.20.1": "distribution"
  
  aggregate:
    interval: 60s
    dimensions:
      - "src_ip"
      - "dst_ip"
      - "src_port"
      - "dst_port"
      - "protocol"
      - "device_role"

output:
  elasticsearch:
    hosts: ["es-01:9200", "es-02:9200"]
    index: "elastiflow-%{+yyyy.MM.dd}"
    bulk_size: 5000
    flush_interval: 10s
```

---

## Alerting Strategy

### RED Method for Network Services

| Signal | Network Equivalent | Example |
|--------|-------------------|---------|
| **Rate** | Throughput (bps/pps) | `rate(if_hc_in_octets[5m]) * 8` |
| **Errors** | Error rate (CRC, drops) | `rate(if_errors_total[5m])` |
| **Duration** | Latency (active probing) | `probe_duration_seconds` |
| **Saturation** | Utilization % | `(rate(if_hc_in_octets[5m]) * 8) / if_high_speed` |

### USE Method for Network Devices

| Signal | Metrics |
|--------|---------|
| **Utilization** | CPU %, Memory %, Interface %, TCAM %, Buffer % |
| **Saturation** | Queue depth, Buffer drops, Input/output errors |
| **Errors** | CRC errors, Framing errors, Overruns, Underruns |

### Alert Rules (Prometheus)

```yaml
# rules/network-alerts.yml
groups:
  - name: network-interface
    interval: 30s
    rules:
      - alert: InterfaceDown
        expr: |
          if_oper_status{status="down"} == 1
          and if_admin_status{status="up"} == 1
        for: 2m
        labels:
          severity: critical
          team: network
        annotations:
          summary: "Interface {{ $labels.ifDescr }} on {{ $labels.instance }} is down"
          description: "Interface {{ $labels.ifDescr }} (index {{ $labels.ifIndex }}) has been operationally down for 2 minutes while administratively up."
          runbook: "https://runbooks.example.com/interface-down"
      
      - alert: InterfaceFlapping
        expr: |
          rate(if_oper_status_changes_total[10m]) > 0.1
        for: 5m
        labels:
          severity: warning
          team: network
        annotations:
          summary: "Interface {{ $labels.ifDescr }} on {{ $labels.instance }} is flapping"
          description: "Interface has changed state {{ $value }} times per minute."
      
      - alert: HighInterfaceUtilization
        expr: |
          (
            rate(if_hc_in_octets[5m]) * 8 / (if_high_speed * 1000000)
          ) > 0.85
        for: 10m
        labels:
          severity: warning
          team: network
        annotations:
          summary: "Interface {{ $labels.ifDescr }} on {{ $labels.instance }} at {{ $value | humanizePercentage }} utilization"
          description: "Inbound utilization exceeded 85% for 10 minutes."
      
      - alert: InterfaceErrors
        expr: |
          rate(if_errors_total[5m]) > 10
        for: 5m
        labels:
          severity: warning
          team: network
        annotations:
          summary: "High error rate on {{ $labels.ifDescr }} ({{ $labels.instance }})"
          description: "{{ $value }} errors/second (input+output)."

  - name: network-device
    rules:
      - alert: DeviceUnreachable
        expr: |
          up{job="snmp-network-devices"} == 0
        for: 1m
        labels:
          severity: critical
          team: network
        annotations:
          summary: "Device {{ $labels.instance }} unreachable via SNMP"
      
      - alert: HighCPUUtilization
        expr: |
          system_cpu_utilization > 85
        for: 15m
        labels:
          severity: warning
        annotations:
          summary: "High CPU on {{ $labels.instance }}"
      
      - alert: HighMemoryUtilization
        expr: |
          (system_memory_used / system_memory_total) > 0.9
        for: 10m
        labels:
          severity: warning
        annotations:
          summary: "High memory on {{ $labels.instance }}"
      
      - alert: BGPPeerDown
        expr: |
          bgp_peer_session_state{state="established"} == 0
          and bgp_peer_configured == 1
        for: 1m
        labels:
          severity: critical
        annotations:
          summary: "BGP peer {{ $labels.peer_ip }} on {{ $labels.instance }} is down"
      
      - alert: OpticalPowerLow
        expr: |
          optical_rx_power_dbm < -25
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "Low optical RX power on {{ $labels.interface }} ({{ $labels.instance }})"
          description: "RX power is {{ $value }} dBm (threshold: -25 dBm)"

  - name: network-flow
    rules:
      - alert: DDoSDetected
        expr: |
          sum(rate(flow_bytes_total[1m])) by (dst_ip) > 10000000000
        for: 2m
        labels:
          severity: critical
          team: security
        annotations:
          summary: "Potential DDoS targeting {{ $labels.dst_ip }}"
      
      - alert: UnusualTrafficPattern
        expr: |
          (rate(flow_bytes_total[5m]) / rate(flow_bytes_total[1h])) > 10
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "Traffic spike detected for {{ $labels.src_ip }} -> {{ $labels.dst_ip }}"
```

---

## Dashboards (Grafana)

### Key Dashboard Panels

```json
{
  "dashboard": {
    "title": "Network Overview",
    "panels": [
      {
        "title": "Interface Utilization (Top 10)",
        "type": "timeseries",
        "targets": [
          {
            "expr": "topk(10, sum by (instance, ifDescr) (rate(if_hc_in_octets[5m]) * 8))",
            "legendFormat": "{{instance}} - {{ifDescr}}"
          }
        ],
        "unit": "bits/sec"
      },
      {
        "title": "Interface Error Rate",
        "type": "timeseries",
        "targets": [
          {
            "expr": "sum by (instance, ifDescr) (rate(if_errors_total[5m]))",
            "legendFormat": "{{instance}} - {{ifDescr}}"
          }
        ],
        "unit": "ops/sec"
      },
      {
        "title": "BGP Peer Status",
        "type": "stat",
        "targets": [
          {
            "expr": "count by (instance, peer_ip) (bgp_peer_session_state{state=\"established\"})",
            "legendFormat": "Established"
          },
          {
            "expr": "count by (instance, peer_ip) (bgp_peer_session_state{state!=\"established\"})",
            "legendFormat": "Not Established"
          }
        ]
      },
      {
        "title": "Device Health",
        "type": "table",
        "targets": [
          {
            "expr": "up{job=\"snmp-network-devices\"}",
            "format": "table"
          }
        ],
        "transformations": [
          { "type": "organize", "options": { "excludeByName": {"Time": true} } }
        ]
      },
      {
        "title": "Flow Volume by Protocol",
        "type": "piechart",
        "targets": [
          {
            "expr": "sum by (protocol) (rate(flow_bytes_total[5m]))",
            "legendFormat": "{{protocol}}"
          }
        ]
      }
    ]
  }
}
```

---

## Distributed Tracing for Networks

### Path Tracing Architecture

```mermaid
graph LR
    App[Application] -->|OpenTelemetry| Collector[OTel Collector]
    Collector -->|Trace| Tempo[Tempo/Jaeger]
    
    Network[Network Path] -->|TWAMP/OWAMP| Probes[Active Probes]
    Probes -->|Metrics| Prometheus
    
    Collector -->|Correlation| Correlation[Correlation Engine]
    Prometheus -->|Metrics| Correlation
    Tempo -->|Traces| Correlation
    
    Correlation --> Dashboard[Unified Dashboard]
```

### OpenTelemetry Network Attributes

```yaml
# Semantic conventions for network spans
span_attributes:
  # Network connection
  - net.transport: "tcp" | "udp" | "ip"
  - net.peer.ip: "10.10.20.5"
  - net.peer.port: 443
  - net.host.ip: "10.10.10.1"
  - net.host.port: 54321
  
  # Network path
  - net.path.mtu: 1500
  - net.path.hops: 3
  - net.path.rtt_ms: 2.5
  - net.path.jitter_ms: 0.3
  
  # Device context
  - device.vendor: "cisco"
  - device.model: "Catalyst 9500"
  - device.role: "core"
  - interface.name: "GigabitEthernet0/0"
  - interface.ifindex: 1
```

---

## Log Aggregation

### Syslog → Loki Pipeline

```yaml
# promtail-config.yml
server:
  http_listen_port: 9080
  grpc_listen_port: 0

positions:
  filename: /tmp/positions.yaml

clients:
  - url: http://loki:3100/loki/api/v1/push

scrape_configs:
  - job_name: network-syslog
    syslog:
      listen_address: 0.0.0.0:1514
      labels:
        job: network-syslog
        protocol: udp
    relabel_configs:
      - source_labels: ['__syslog_message_hostname']
        target_label: 'device'
      - source_labels: ['__syslog_message_app_name']
        target_label: 'facility'
      - regex: '(%[A-Z]+-[0-9]+-[A-Z_]+):'
        source_labels: ['__syslog_message']
        target_label: 'message_id'
```

### Structured Logging Query Examples

```logql
# All config changes
{job="network-syslog"} |~ "(?i)config.*changed"

# BGP events
{job="network-syslog"} |~ "BGP.*(established|dropped|reset)"

# Interface flaps
{job="network-syslog"} |~ "LINEPROTO.*(UP|DOWN)"

# Errors by device
{job="network-syslog"} |~ "(?i)error|fail" | stats by (device) | sort by (count) desc

# Authentication failures
{job="network-syslog"} |~ "(?i)authentication failed|login invalid"
```

---

## Related Topics

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Performance Metrics](../12-network-performance/02-performance-metrics/README.md) | 12 | Deep dive on performance metrics |
| [TCP Metrics](../07-transport-layer/04-tcp-metrics/README.md) | 07 | Transport-layer observability |
| [Device Telemetry](../11-network-operations/05-device-telemetry/README.md) | 11 | Vendor-specific telemetry |
| [Packet Analysis](../07-packet-analysis-wireshark/README.md) | 13 | Deep packet inspection for troubleshooting |

---

## Navigation

👈 **Previous:** [Configuration Management & IaC](../04-configuration-management-iac/README.md)

👉 **Next:** [Troubleshooting Methodologies](../06-troubleshooting-methodologies/README.md)

📚 **Module Index:** [Module 13: Network Management & Troubleshooting](../README.md)