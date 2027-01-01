[Home](../../README.md)
> [Module 13: Network Management & Troubleshooting](../README.md)
> Modern Management: NETCONF, RESTCONF, gNMI

[← Previous Topic](../02-snmp-deep-dive/README.md)
[Module Index](../README.md)
[Next Topic →](../04-configuration-management-iac/README.md)

---

# Modern Management: NETCONF, RESTCONF, gNMI

Next-generation network management protocols built for automation, programmability, and model-driven operations.

## Learning Objectives

By the end of this topic, you will be able to:

- [ ] Compare NETCONF, RESTCONF, and gNMI architectures and use cases
- [ ] Work with YANG data models for configuration and state
- [ ] Implement NETCONF over SSH with capabilities exchange
- [ ] Use RESTCONF for RESTful API access to YANG data
- [ ] Leverage gNMI for high-performance telemetry and config
- [ ] Choose the right protocol for your automation stack

---

## Protocol Comparison

```mermaid
graph LR
    subgraph Legacy[Legacy]
        CLI[CLI / Expect Scripts]
        SNMP[SNMP]
    end
    
    subgraph Modern[Model-Driven Management]
        NETCONF[NETCONF\nRFC 6241]
        RESTCONF[RESTCONF\nRFC 8040]
        gNMI[gNMI\ngRPC Network Management Interface]
    end
    
    CLI -.->|Fragile| Modern
    SNMP -.->|Limited| Modern
    
    NETCONF --- RESTCONF
    NETCONF --- gNMI
    RESTCONF --- gNMI
```

| Aspect | NETCONF | RESTCONF | gNMI |
|--------|---------|----------|------|
| **Transport** | SSH (port 830) | HTTPS (port 443) | gRPC (HTTP/2) |
| **Encoding** | XML | JSON / XML | Protobuf |
| **Data Model** | YANG | YANG | YANG / OpenConfig |
| **Operations** | RPC (get, edit-config, etc.) | REST (GET, POST, PUT, PATCH, DELETE) | gRPC (Get, Set, Subscribe) |
| **Notifications** | `<notification>` | Event streams (SSE) | Subscribe (streaming) |
| **Transactions** | Candidate + Commit | Atomic per request | Transactional Set |
| **Performance** | Good | Moderate | **Excellent** (HTTP/2, binary) |
| **Tooling** | Mature (ncclient, NETCONF clients) | Growing (REST clients) | Emerging (gnmi-cli, gNMIc) |
| **Best For** | Config management, transactional changes | Web-friendly APIs, integration | Telemetry, high-scale, OpenConfig |

---

## YANG Data Modeling

### YANG Module Structure

```yang
module example-router {
  yang-version 1.1;
  namespace "http://example.com/router";
  prefix ex;
  
  import ietf-interfaces { prefix if; }
  import ietf-ip { prefix ip; }
  
  organization "Example Corp";
  contact "netops@example.com";
  description "Router configuration model";
  revision 2024-01-15 { description "Initial revision"; }
  
  container router {
    list interface {
      key "name";
      leaf name { type string; }
      leaf description { type string; }
      leaf enabled { type boolean; default true; }
      
      container ipv4 {
        uses ip:ipv4-config;
      }
      
      container ipv6 {
        uses ip:ipv6-config;
      }
    }
  }
  
  rpc reboot {
    input {
      leaf delay { type uint32; default 0; }
    }
    output {
      leaf success { type boolean; }
    }
  }
  
  notification link-change {
    leaf interface { type leafref { path "/ex:router/ex:interface/ex:name"; } }
    leaf oper-status { type enumeration { enum up; enum down; } }
  }
}
```

### Key YANG Concepts

| Concept | Description | Example |
|---------|-------------|---------|
| **Module** | Top-level schema unit | `ietf-interfaces` |
| **Container** | Grouping of related nodes | `container interfaces { }` |
| **List** | Multiple instances with keys | `list interface { key "name"; }` |
| **Leaf** | Single value with type | `leaf mtu { type uint16; }` |
| **Leaf-list** | Array of values | `leaf-list dns-servers { type inet:ip-address; }` |
| **Choice/Case** | Mutually exclusive options | `choice auth { case local { } case radius { } }` |
| **Augment** | Extend existing model | `augment "/if:interfaces/if:interface" { }` |
| **Deviation** | Vendor non-compliance | `deviate not-supported; ` |
| **RPC** | Operations | `rpc get-config { }` |
| **Notification** | Async events | `notification link-down { }` |

---

## NETCONF Deep Dive

### Protocol Stack

```mermaid
graph TB
    App[Application] --> RPC[RPC Layer]
    RPC --> Ops[Operations: get, edit-config, lock, unlock, close-session, kill-session]
    
    subgraph Messages[Message Layer]
        Hello[Hello Message]
        RPCMsg[<rpc>]
        RPCReply[<rpc-reply>]
        Notif[<notification>]
    end
    
    RPC --> Messages
    
    subgraph Transport[Secure Transport - SSH]
        SSH[SSH Subsystem: netconf]
    end
    
    Messages --> Transport
```

### Capabilities Exchange

```xml
<!-- Client Hello -->
<hello xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
  <capabilities>
    <capability>urn:ietf:params:netconf:base:1.0</capability>
    <capability>urn:ietf:params:netconf:base:1.1</capability>
    <capability>urn:ietf:params:netconf:capability:writable-running:1.0</capability>
    <capability>urn:ietf:params:netconf:capability:candidate:1.0</capability>
    <capability>urn:ietf:params:netconf:capability:confirmed-commit:1.0</capability>
    <capability>urn:ietf:params:netconf:capability:rollback-on-error:1.0</capability>
    <capability>urn:ietf:params:netconf:capability:validate:1.0</capability>
    <capability>urn:ietf:params:netconf:capability:startup:1.0</capability>
    <capability>urn:ietf:params:netconf:capability:url:1.0</capability>
    <capability>http://tail-f.com/ns/netconf/ssh/1.0</capability>
    <!-- YANG module capabilities -->
    <capability>urn:ietf:params:xml:ns:yang:ietf-interfaces?module=ietf-interfaces&revision=2014-05-08</capability>
  </capabilities>
  <session-id>42</session-id>
</hello>
```

### Core Operations

```xml
<!-- Get Config -->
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

<!-- Edit Config (merge) -->
<rpc message-id="102" xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
  <edit-config>
    <target><candidate/></target>
    <default-operation>merge</default-operation>
    <config>
      <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
        <interface>
          <name>GigabitEthernet0/1</name>
          <description>Uplink to Core</description>
          <enabled>true</enabled>
        </interface>
      </interfaces>
    </config>
  </edit-config>
</rpc>

<!-- Commit with confirmed commit (auto-rollback) -->
<rpc message-id="103" xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
  <commit>
    <confirmed/>
    <confirm-timeout>600</confirm-timeout>
  </commit>
</rpc>

<!-- Confirm commit -->
<rpc message-id="104" xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
  <commit/>
</rpc>
```

### NETCONF with Python (ncclient)

```python
from ncclient import manager
from ncclient.xml_ import to_ele

# Connect
with manager.connect(
    host='10.10.10.1',
    port=830,
    username='netadmin',
    password='secret',
    hostkey_verify=False,
    device_params={'name': 'iosxe'}  # or 'junos', 'nxos', 'iosxr'
) as m:
    
    # Get capabilities
    print("Capabilities:", m.server_capabilities)
    
    # Get running config (subtree filter)
    filter_xml = """
    <filter type="subtree">
        <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces"/>
    </filter>
    """
    config = m.get_config(source='running', filter=filter_xml)
    print(config.xml)
    
    # Edit config
    config_xml = """
    <config>
        <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
            <interface>
                <name>GigabitEthernet0/2</name>
                <description>Configured via NETCONF</description>
                <enabled>true</enabled>
            </interface>
        </interfaces>
    </config>
    """
    m.edit_config(target='candidate', config=config_xml, default_operation='merge')
    
    # Validate then commit
    m.validate(source='candidate')
    m.commit()
    
    # Subscribe to notifications
    def callback(notification):
        print("Notification:", notification)
    
    m.create_subscription(stream_name='NETCONF')
    # ... handle notifications
```

---

## RESTCONF Deep Dive

### RESTCONF Mapping

| NETCONF Operation | RESTCONF Method | URI Pattern |
|-------------------|-----------------|-------------|
| `<get-config>` | GET | `/restconf/data/{yang-module}:{container}` |
| `<get>` | GET | `/restconf/data/{yang-module}:{container}?content=config` |
| `<edit-config>` (merge) | PATCH | `/restconf/data/{yang-module}:{container}` |
| `<edit-config>` (create) | POST | `/restconf/data/{yang-module}:{container}` |
| `<edit-config>` (replace) | PUT | `/restconf/data/{yang-module}:{container}/{key}` |
| `<edit-config>` (delete) | DELETE | `/restconf/data/{yang-module}:{container}/{key}` |
| `<rpc>` (custom) | POST | `/restconf/operations/{yang-module}:{rpc-name}` |
| `<create-subscription>` | GET (SSE) | `/restconf/streams/{stream-name}` |

### RESTCONF Examples

```bash
# Get interface config (JSON)
curl -X GET https://10.10.10.1/restconf/data/ietf-interfaces:interfaces \
  -H "Accept: application/yang-data+json" \
  -u netadmin:secret -k

# Get specific interface
curl -X GET https://10.10.10.1/restconf/data/ietf-interfaces:interfaces/interface=GigabitEthernet0/0 \
  -H "Accept: application/yang-data+json" -u netadmin:secret -k

# Create interface (POST)
curl -X POST https://10.10.10.1/restconf/data/ietf-interfaces:interfaces \
  -H "Content-Type: application/yang-data+json" \
  -H "Accept: application/yang-data+json" \
  -u netadmin:secret -k \
  -d '{
    "ietf-interfaces:interface": {
      "name": "GigabitEthernet0/3",
      "description": "Created via RESTCONF",
      "type": "iana-if-type:ethernetCsmacd",
      "enabled": true,
      "ietf-ip:ipv4": {
        "address": [{"ip": "192.168.10.1", "netmask": "255.255.255.0"}]
      }
    }
  }'

# Update interface (PATCH)
curl -X PATCH https://10.10.10.1/restconf/data/ietf-interfaces:interfaces/interface=GigabitEthernet0/3 \
  -H "Content-Type: application/yang-data+json" \
  -u netadmin:secret -k \
  -d '{"ietf-interfaces:interface": {"description": "Updated via RESTCONF"}}'

# Delete interface
curl -X DELETE https://10.10.10.1/restconf/data/ietf-interfaces:interfaces/interface=GigabitEthernet0/3 \
  -u netadmin:secret -k

# Invoke RPC (reboot)
curl -X POST https://10.10.10.1/restconf/operations/example-router:reboot \
  -H "Content-Type: application/yang-data+json" \
  -u netadmin:secret -k \
  -d '{"input": {"delay": 30}}'

# Stream notifications (Server-Sent Events)
curl -N https://10.10.10.1/restconf/streams/NETCONF \
  -H "Accept: text/event-stream" -u netadmin:secret -k
```

### RESTCONF Response Codes

| Code | Meaning |
|------|---------|
| 200 OK | Successful GET, PATCH, PUT |
| 201 Created | Successful POST |
| 204 No Content | Successful DELETE |
| 400 Bad Request | Invalid request body |
| 401 Unauthorized | Auth required |
| 403 Forbidden | Insufficient permissions |
| 404 Not Found | Resource doesn't exist |
| 409 Conflict | Resource exists (POST) or constraint violation |
| 412 Precondition Failed | If-Match/If-None-Match mismatch |
| 500 Internal Error | Server error |

---

## gNMI Deep Dive

### gNMI Service Definition

```protobuf
service gNMI {
  // Capabilities exchange
  rpc Capabilities(CapabilitiesRequest) returns (CapabilitiesResponse);
  
  // Get snapshot of data
  rpc Get(GetRequest) returns (GetResponse);
  
  // Set (create, update, delete, replace)
  rpc Set(SetRequest) returns (SetResponse);
  
  // Subscribe to telemetry
  rpc Subscribe(SubscribeRequest) returns (stream SubscribeResponse);
}

message Path {
  repeated string elem = 1;  // Path elements: ["interfaces", "interface[name=eth0]", "state", "counters"]
  string origin = 2;         // Module origin: "openconfig-interfaces"
}

message PathElem {
  string name = 1;
  map<string, string> key = 2;  // List keys: {"name": "eth0"}
}
```

### Subscription Modes

```mermaid
graph LR
    subgraph Modes[Subscription Modes]
        Stream[STREAM\nContinuous updates]
        Once[ONCE\nSingle snapshot]
        Poll[POLL\nOn-demand]
    end
    
    subgraph Sample[Sample Intervals]
        Target[Target-defined\nDevice pushes at its interval]
        Config[Config-defined\nClient specifies interval]
    end
    
    Stream --> Target
    Stream --> Config
    Once --> Config
    Poll --> Config
```

### gNMI with gnmi-cli

```bash
# Capabilities
gnmi-cli -address 10.10.10.1:57400 -username netadmin -password secret \
  -capabilities

# Get interface state
gnmi-cli -address 10.10.10.1:57400 -username netadmin -password secret \
  -get -xpath "/interfaces/interface[name=eth0]/state/counters"

# Set config (replace)
gnmi-cli -address 10.10.10.1:57400 -username netadmin -password secret \
  -set -replace "/interfaces/interface[name=eth0]/config/description=gNMI configured"

# Subscribe streaming telemetry (1 second interval)
gnmi-cli -address 10.10.10.1:57400 -username netadmin -password secret \
  -subscribe -xpath "/interfaces/interface/state/counters" \
  -mode sample -interval 1000000000

# Subscribe ONCE
gnmi-cli -address 10.10.10.1:57400 -username netadmin -password secret \
  -subscribe -xpath "/interfaces/interface/state" -mode once
```

### gNMI with Python (gNMIc / pygnmi)

```python
from pygnmi.client import gNMIclient

with gNMIclient(target=('10.10.10.1', 57400), username='netadmin', password='secret') as client:
    
    # Capabilities
    caps = client.capabilities()
    print("Supported models:", caps.models)
    
    # Get
    result = client.get(path=['/interfaces/interface[name=eth0]/state/counters'])
    print(result)
    
    # Set (update)
    client.set(update=[
        ('/interfaces/interface[name=eth0]/config/description', 'Updated via gNMI', 'string')
    ])
    
    # Subscribe streaming
    for response in client.subscribe(
        subscribe_mode='STREAM',
        subscription_list=[
            {'path': '/interfaces/interface/state/counters', 'mode': 'SAMPLE', 'sample_interval': 1000000000}
        ]
    ):
        print("Telemetry:", response)
        # Process streaming updates
```

---

## OpenConfig & Model Ecosystems

```mermaid
graph TB
    subgraph Standards[Standards Bodies]
        IETF[IETF YANG Models\nietf-interfaces, ietf-routing, ietf-bgp]
        IEEE[IEEE Models\n802.1Q, 802.3]
    end
    
    subgraph OpenConfig[OpenConfig Models\nVendor-neutral, operational focus]
        OCIf[openconfig-interfaces]
        OCBgp[openconfig-bgp]
        OCVlan[openconfig-vlan]
        OCPlatform[openconfig-platform]
    end
    
    subgraph Vendor[Vendor Models\nExtensions & deviations]
        Cisco[Cisco Native YANG]
        Juniper[Juniper YANG]
        Arista[Arista YANG]
        Nokia[Nokia SR OS YANG]
    end
    
    IETF --> OpenConfig
    IEEE --> OpenConfig
    OpenConfig --> Vendor
    Vendor -->|Deviations| OpenConfig
```

### Model Selection Guidelines

| Scenario | Recommended Models |
|----------|-------------------|
| **Multi-vendor config** | OpenConfig + IETF standard models |
| **Vendor-specific features** | Vendor native YANG (with OpenConfig fallback) |
| **Telemetry/streaming** | OpenConfig (rich state models) + gNMI |
| **Legacy device support** | IETF standard models (widest support) |
| **Custom extensions** | Augment standard models; avoid full custom |

---

## Protocol Selection Decision Tree

```mermaid
flowchart TD
    Start[Choose Management Protocol] --> WebAPI{Need REST/HTTP\nintegration?}
    WebAPI -->|Yes| RESTCONF[RESTCONF\nJSON over HTTPS]
    WebAPI -->|No| Scale{High-scale\ntelemetry?}
    Scale -->|Yes| gNMI[gNMI\ngRPC/Protobuf]
    Scale -->|No| Transactional{Need transactions\ncandidate config?}
    Transactional -->|Yes| NETCONF[NETCONF\nXML over SSH]
    Transactional -->|No| Legacy{Legacy devices\nonly SNMP/CLI?}
    Legacy -->|Yes| Hybrid[Hybrid: SNMP + NETCONF/RESTCONF]
    Legacy -->|No| Preference{Team preference\n& tooling?}
    Preference --> NETCONF
    Preference --> RESTCONF
    Preference --> gNMI
```

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Network Devices (Module 11)](../11-network-devices-and-infrastructure/README.md) | Devices | Device management |
| [Cloud Networking (Module 14)](../14-virtualization-and-cloud-networking/README.md) | Cloud | Cloud management |
| [Network Security (Module 09)](../09-network-security/README.md) | Monitoring | Security management |
| [Advanced Networking (Module 16)](../16-advanced-networking/README.md) | P4 | P4Runtime |
| [Advanced Networking (Module 16)](../16-advanced-networking/README.md) | Gnmi | gNMI |


<div align="center">
**[⬆ Back to Top](#modern-management-netconf-restconf-gnmi)** | **[📖 Module Index](../README.md)** | **[← Previous](../02-snmp-deep-dive/README.md)** | **[Next →](../04-configuration-management-iac/README.md)**
</div>
