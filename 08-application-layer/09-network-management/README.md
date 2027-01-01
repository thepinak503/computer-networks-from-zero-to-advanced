# Network Management — SNMP, NETCONF, gNMI

> **Module 08** | **Topic 09** | **Status**: 📋 Planned

---

## Navigation

[Home](../../README.md) > [Module 08](../README.md) > **Network Management**

| Previous | Module Index | Next |
|----------|--------------|------|
| [← Network Time](../08-network-time/README.md) | [Module 08: Application Layer](../README.md) | [Directory Services →](../10-directory-services/README.md) |

---

## Related Topics

- [Module 11: Network Devices](../../11-network-devices-and-infrastructure/README.md) — Device architecture
- [Module 13: Network Management & Troubleshooting](../../13-network-management-and-troubleshooting/README.md) — FCAPS, monitoring, observability
- [Module 16: Advanced Networking](../../16-advanced-networking/README.md) — gNMI, gNOI, P4Runtime
- [Module 05: Network Layer](../../05-network-layer/README.md) — IP addressing for management

---

## Overview

Network management protocols enable monitoring, configuration, and control of network infrastructure. This topic covers the evolution from SNMP (legacy, ubiquitous) to NETCONF/YANG (model-driven) to gNMI (streaming telemetry, modern).

---

## Learning Objectives

- [ ] Explain SNMP architecture: managers, agents, MIBs, traps
- [ ] Compare SNMPv1/v2c/v3: security models
- [ ] Understand NETCONF: RPC, datastores, YANG modeling
- [ ] Describe RESTCONF: NETCONF over HTTPS
- [ ] Explain gNMI: gRPC, streaming telemetry, OpenConfig
- [ ] Compare approaches: polling vs streaming, imperative vs declarative
- [ ] Analyze modern network automation stacks

---

## 1. SNMP — Simple Network Management Protocol

### Architecture

```mermaid
graph TB
    NMS[NMS<br/>Network Management System] --> UDP161[UDP 161]
    UDP161 --> Agent[SNMP Agent<br/>on Device]
    Agent --> MIB[MIB<br/>Management Information Base]
    
    Agent --> UDP162[UDP 162]
    UDP162 --> NMS[Trap/Inform Receiver]
```

### SNMP Versions

| Version | Security | Authentication | Encryption | Status |
|---------|----------|----------------|------------|--------|
| **v1** | Community string (cleartext) | None | None | **Deprecated** |
| **v2c** | Community string (cleartext) | None | None | **Legacy** (still widely used) |
| **v3** | USM (User-based Security Model) | MD5/SHA | DES/AES | **Standard** |

### SNMPv3 Security Models

| Model | Auth | Privacy | Use Case |
|-------|------|---------|----------|
| **noAuthNoPriv** | None | None | Monitoring only |
| **authNoPriv** | MD5/SHA | None | Authenticated read |
| **authPriv** | MD5/SHA | DES/AES | **Full security** |

### SNMP Operations

| Operation | Direction | Description |
|-----------|-----------|-------------|
| **Get** | NMS → Agent | Retrieve single OID |
| **GetNext** | NMS → Agent | Retrieve next OID (walk) |
| **GetBulk** | NMS → Agent | Retrieve multiple (v2c/v3) |
| **Set** | NMS → Agent | Modify value |
| **Response** | Agent → NMS | Response to Get/Set |
| **Trap** | Agent → NMS | Async notification (unacked) |
| **Inform** | Agent → NMS | Async notification (acked) |
| **Report** | Agent → NMS | v3 engine errors |

### MIB Structure

```mermaid
graph TB
    ISO[iso(1)] --> Org[org(3)]
    Org --> Dod[dod(6)]
    Dod --> Internet[internet(1)]
    Internet --> Mgmt[mgmt(2)]
    Mgmt --> Mib2[mib-2(1)]
    
    Mib2 --> System[system(1)]
    Mib2 --> Interfaces[interfaces(2)]
    Mib2 --> At[at(3)]
    Mib2 --> Ip[ip(4)]
    Mib2 --> Icmp[icmp(5)]
    Mib2 --> Tcp[tcp(6)]
    Mib2 --> Udp[udp(7)]
    Mib2 --> Egp[egp(8)]
    Mib2 --> Transmission[transmission(10)]
    Mib2 --> Snmp[snmp(11)]
```

### Common OIDs

| OID | Name | Description |
|-----|------|-------------|
| `1.3.6.1.2.1.1.1` | sysDescr | System description |
| `1.3.6.1.2.1.1.3` | sysUpTime | Uptime (timeticks) |
| `1.3.6.1.2.1.1.5` | sysName | Hostname |
| `1.3.6.1.2.1.2.1` | ifNumber | Number of interfaces |
| `1.3.6.1.2.1.2.2.1.2` | ifDescr | Interface description |
| `1.3.6.1.2.1.2.2.1.10` | ifInOctets | In octets (counter32) |
| `1.3.6.1.2.1.2.2.1.16` | ifOutOctets | Out octets (counter32) |
| `1.3.6.1.2.1.2.2.1.6` | ifHCInOctets | In octets (counter64) |
| `1.3.6.1.2.1.2.2.1.8` | ifOperStatus | up(1), down(2), testing(3) |

### SNMP Traps vs Informs

| Aspect | Trap | Inform |
|--------|------|--------|
| **Acknowledgment** | No | Yes |
| **Reliability** | Fire-and-forget | Retried until ack |
| **Overhead** | Lower | Higher |
| **v1/v2c** | Yes | v2c only |
| **v3** | Yes | Yes |

---

## 2. NETCONF — Network Configuration Protocol

### Architecture (RFC 6241)

```mermaid
graph TB
    Client[NETCONF Client] --> SSH[SSH Transport<br/>Port 830]
    SSH --> Server[NETCONF Server]
    Server --> Datastores[Datastores]
    Datastores --> Running[running<br/>Current config]
    Datastores --> Candidate[candidate<br/>Staging area]
    Datastores --> Startup[startup<br/>Boot config]
    Server --> YANG[YANG Models]
```

### NETCONF Layers

```mermaid
graph TB
    RPC[RPC Layer<br/>&lt;rpc&gt;, &lt;rpc-reply&gt;]
    Operations[Operations Layer<br/>get, get-config, edit-config, copy-config,<br/>delete-config, lock, unlock, close-session, kill-session]
    Content[Content Layer<br/>Configuration Data (YANG)]
    Transport[Transport Layer<br/>SSH, TLS, SOAP, BEEP]
```

### Key Operations

| Operation | Purpose |
|-----------|---------|
| `<get>` | Retrieve running config + state |
| `<get-config>` | Retrieve configuration datastore |
| `<edit-config>` | Modify configuration (merge, replace, create, delete) |
| `<copy-config>` | Copy between datastores |
| `<delete-config>` | Delete configuration datastore |
| `<lock>` / `<unlock>` | Lock datastore for exclusive access |
| `<commit>` | Commit candidate to running (confirmed commit) |
| `<validate>` | Validate configuration |
| `<notification>` | Async event notifications |

### NETCONF Example

```xml
<!-- Get interface config -->
<rpc message-id="101" xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
  <get-config>
    <source><running/></source>
    <filter type="subtree">
      <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
        <interface>
          <name>GigabitEthernet0/0</name>
        </interface>
      </interfaces>
    </filter>
  </get-config>
</rpc>

<!-- Edit config (set IP) -->
<rpc message-id="102" xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
  <edit-config>
    <target><candidate/></target>
    <config>
      <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
        <interface>
          <name>GigabitEthernet0/0</name>
          <ipv4 xmlns="urn:ietf:params:xml:ns:yang:ietf-ip">
            <address>
              <ip>192.0.2.1</ip>
              <netmask>255.255.255.0</netmask>
            </address>
          </ipv4>
        </interface>
      </interfaces>
    </config>
  </edit-config>
</rpc>
<rpc message-id="103">
  <commit/>
</rpc>
```

### YANG — Yet Another Next Generation (RFC 7950)

```yang
module example-interfaces {
  namespace "urn:example:interfaces";
  prefix ex;
  
  import ietf-interfaces { prefix if; }
  import ietf-yang-types { prefix yang; }
  
  container interfaces {
    list interface {
      key "name";
      leaf name { type string; }
      leaf description { type string; }
      leaf type { type identityref { base if:interface-type; } }
      leaf enabled { type boolean; default true; }
      leaf mtu { type uint16 { range "64..9216"; } }
    }
  }
}
```

### YANG Data Types

| Type | Description |
|------|-------------|
| `int8`..`int64`, `uint8`..`uint64` | Signed/unsigned integers |
| `decimal64` | Fixed-point decimal |
| `string` | Human-readable |
| `boolean` | true/false |
| `enumeration` | Named values |
| `bits` | Bitmask |
| `identityref` | Reference to identity |
| `instance-identifier` | Path to data node |
| `leafref` | Reference to leaf |
| `union` | Choice of types |

---

## 3. RESTCONF — NETCONF over HTTPS

### Mapping

| NETCONF | RESTCONF |
|---------|----------|
| `<get-config>` | GET /restconf/data/... |
| `<edit-config>` | PATCH / PUT / POST / DELETE |
| `<rpc>` | POST /restconf/operations/... |
| `<notification>` | Server-Sent Events (SSE) |
| Transport | HTTPS (TLS) |
| Encoding | XML or JSON |

### Example

```bash
# Get interface (JSON)
curl -X GET https://device/restconf/data/ietf-interfaces:interfaces/interface=GigabitEthernet0/0 \
  -H "Accept: application/yang-data+json" \
  -u user:pass

# Set IP (JSON)
curl -X PATCH https://device/restconf/data/ietf-interfaces:interfaces/interface=GigabitEthernet0/0 \
  -H "Content-Type: application/yang-data+json" \
  -d '{"ietf-ip:ipv4":{"address":[{"ip":"192.0.2.1","netmask":"255.255.255.0"}]}}' \
  -u user:pass
```

---

## 4. gNMI — gRPC Network Management Interface

### Architecture

```mermaid
graph TB
    Client[gNMI Client] --> gRPC[gRPC over HTTP/2<br/>Port 9339]
    gRPC --> Server[gNMI Server]
    Server --> OpenConfig[OpenConfig Models]
    Server --> Vendor[Vendor Models]
```

### gNMI RPCs

| RPC | Purpose |
|-----|---------|
| **Get** | Snapshot of config/state |
| **Set** | Modify config (update, replace, delete) |
| **Subscribe** | **Streaming telemetry** (ONCE, STREAM, POLL) |
| **Capabilities** | List supported models, encodings |

### Subscription Modes

```mermaid
graph TB
    Subscribe[Subscribe] --> Once[ONCE<br/>Single snapshot]
    Subscribe --> Stream[STREAM<br/>Continuous updates]
    Subscribe --> Poll[POLL<br/>Client requests updates]
    
    Stream --> Sample[SAMPLE<br/>Periodic (e.g., every 10s)]
    Stream --> OnChange[ON_CHANGE<br/>Only when value changes]
    Stream --> TargetDefined[TARGET_DEFINED<br/>Per-path config]
```

### OpenConfig Models

```protobuf
// OpenConfig Interfaces (simplified)
message Interface {
  string name = 1;
  Config config = 2;
  State state = 3;
  Subinterfaces subinterfaces = 4;
}

message Config {
  string name = 1;
  string type = 2;          // IANA-ifType
  bool enabled = 3;
  string description = 4;
  int32 mtu = 5;
}

message State {
  string name = 1;
  string type = 2;
  bool enabled = 3;
  Counters counters = 4;
}

message Counters {
  uint64 in_octets = 1;
  uint64 out_octets = 2;
  uint64 in_errors = 3;
  uint64 out_errors = 4;
}
```

### gNMI Path Encoding

```
# xpath-like
/interfaces/interface[name=eth0]/state/counters/in-octets

# JSON_IETF (gnmi encoding)
{
  "path": "/interfaces/interface[name=eth0]/state/counters/in-octets",
  "type": "UINT64",
  "value": "1234567890"
}
```

---

## 5. Comparison: SNMP vs NETCONF vs gNMI

| Aspect | SNMP | NETCONF/RESTCONF | gNMI |
|--------|------|------------------|------|
| **Transport** | UDP 161/162 | SSH 830 / HTTPS 443 | gRPC/HTTP/2 9339 |
| **Encoding** | BER (binary) | XML / JSON | Protobuf (binary) |
| **Model** | MIB (OID tree) | YANG | YANG (OpenConfig) |
| **Operations** | Get/Set/Trap | CRUD + RPC | Get/Set/Subscribe |
| **Telemetry** | Polling + Traps | Notifications (SSE) | **Native streaming** |
| **Transactions** | No | Yes (candidate, confirmed commit) | Yes (Set with validation) |
| **State/Config** | Mixed | Separate (config vs state) | Separate |
| **Tooling** | Universal (snmpwalk, etc.) | yangcli, ncclient | gnmi_cli, gnmi_target |
| **Learning Curve** | Low | Medium | Medium-High |
| **Legacy Support** | Universal | Modern devices | Modern (2018+) |

---

## 6. Modern Network Automation Stack

```mermaid
graph TB
    subgraph "Automation Layer"
        Ansible[Ansible]
        Terraform[Terraform]
        Nornir[Nornir/Python]
    end
    
    subgraph "Abstraction Layer"
        NAPALM[NAPALM<br/>Unified API]
        Netmiko[Netmiko<br/>SSH/CLI]
        Scrapli[Scrapli<br/>Async SSH]
    end
    
    subgraph "Protocol Layer"
        SNMP[SNMP]
        NETCONF[NETCONF]
        RESTCONF[RESTCONF]
        gNMI[gNMI]
        CLI[CLI Scraping]
    end
    
    subgraph "Devices"
        Router[Router]
        Switch[Switch]
        Firewall[Firewall]
        LB[Load Balancer]
    end
    
    Ansible --> NAPALM
    Terraform --> NAPALM
    Nornir --> Scrapli
    
    NAPALM --> NETCONF
    NAPALM --> RESTCONF
    NAPALM --> gNMI
    NAPALM --> SNMP
    NAPALM --> CLI
    
    NETCONF --> Router
    RESTCONF --> Switch
    gNMI --> Firewall
    SNMP --> LB
    CLI --> Router
```

### Recommended Approach (2024)

| Task | Protocol | Tool |
|------|----------|------|
| **Config push** | NETCONF/RESTCONF/gNMI | Ansible (netconf, restconf), Terraform |
| **State collection** | gNMI (streaming) | Telegraf + Prometheus, gnmi_collector |
| **Legacy devices** | SNMP v3 | snmp_exporter, Ansible snmp |
| **CLI-only devices** | SSH/CLI | Scrapli, Netmiko |
| **Validation** | gNMI/NETCONF validate | CI/CD pipeline |

---

## 7. Telemetry Comparison

| Method | Latency | Granularity | Scalability | Implementation |
|--------|---------|-------------|-------------|----------------|
| **SNMP Polling** | 30s-5min | Coarse | Limited (UDP, serial) | Universal |
| **SNMP Traps** | Event-driven | Event-only | Good | Universal |
| **NETCONF Notifications** | Event-driven | Configurable | Medium | Modern devices |
| **RESTCONF SSE** | Event-driven | Configurable | Medium | Modern devices |
| **gNMI Streaming** | Sub-second | Per-counter | **Excellent** (HTTP/2) | Modern devices |

---

## Summary

| Protocol | Best For | Status |
|----------|----------|--------|
| **SNMPv3** | Monitoring legacy, universal support | **Maintain** |
| **NETCONF** | Config management, transactions | **Standard** |
| **RESTCONF** | Web-friendly config, JSON | **Standard** |
| **gNMI** | **Streaming telemetry**, modern automation | **Future** |
| **OpenConfig** | Vendor-neutral models | **Adopt** |

**Migration Path**: SNMP → NETCONF/RESTCONF for config → gNMI for telemetry

---

## Further Reading

- [RFC 3411-3418](https://tools.ietf.org/html/rfc3411) — SNMPv3
- [RFC 6241](https://tools.ietf.org/html/rfc6241) — NETCONF
- [RFC 8040](https://tools.ietf.org/html/rfc8040) — RESTCONF
- [RFC 7950](https://tools.ietf.org/html/rfc7950) — YANG 1.1
- [gNMI Specification](https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md)
- [OpenConfig Models](https://github.com/openconfig/public/tree/master/release/models)
- [Network Automation with Ansible](https://docs.ansible.com/ansible/latest/network/index.html)

---

## Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [← Network Time](../08-network-time/README.md) | [Module 08: Application Layer](../README.md) | [Directory Services →](../10-directory-services/README.md) |