[Home](../../README.md)
> [Module 13: Network Management & Troubleshooting](../README.md)
> SNMP Deep Dive

[← Previous Topic](../01-network-management-architectures/README.md)
[Module Index](../README.md)
[Next Topic →](../03-modern-management-netconf-restconf-gnmi/README.md)

---

# SNMP Deep Dive

Mastering the Simple Network Management Protocol — from fundamentals to advanced v3 security, MIB navigation, and practical automation.

## Learning Objectives

By the end of this topic, you will be able to:

- [ ] Explain SNMP architecture: managers, agents, MIBs, OIDs
- [ ] Compare SNMPv1, v2c, v3 — security models and message formats
- [ ] Navigate standard and vendor MIBs using OIDs
- [ ] Configure SNMPv3 with USM and VACM
- [ ] Build SNMP-based monitoring and automation workflows
- [ ] Troubleshoot common SNMP connectivity and performance issues

---

## SNMP Architecture

```mermaid
graph LR
    Manager[NMS / Manager] -->|Get/Set/Trap| Agent[SNMP Agent]
    Agent --> MIB[MIB Database]
    Agent -->|Notifications| Manager
    
    subgraph AgentInternals[Agent Internals]
        MIB --> Scalar[Scalar Objects]
        MIB --> Tables[Tabular Objects]
        MIB --> Notifications[Notification Definitions]
    end
    
    style Manager fill:#f9f,stroke:#333
    style Agent fill:#bbf,stroke:#333
```

### Core Components

| Component | Role |
|-----------|------|
| **Manager (NMS)** | Initiates requests, receives traps/informs, runs management applications |
| **Agent** | Runs on managed device, maintains MIB, responds to requests, sends notifications |
| **MIB (Management Information Base)** | Hierarchical database of managed objects, defined in SMI |
| **OID (Object Identifier)** | Globally unique address for each managed object (e.g., `1.3.6.1.2.1.1.1.0`) |

---

## SNMP Versions Comparison

| Feature | SNMPv1 | SNMPv2c | SNMPv3 |
|---------|--------|---------|--------|
| **Authentication** | Community string (cleartext) | Community string (cleartext) | USM: MD5/SHA/AES |
| **Encryption** | None | None | DES/AES/3DES (privacy) |
| **Access Control** | None | None | VACM (View-based) |
| **Message Format** | Simple | Enhanced (GetBulk, Inform) | Secure (msgGlobalData + msgSecurityParameters) |
| **Port** | 161/162 | 161/162 | 161/162 |
| **64-bit Counters** | No | Yes (HC counters) | Yes |
| **Current Status** | Deprecated | Legacy (widely used) | **Standard** |

### SNMPv3 Security Model

```mermaid
graph TB
    subgraph USM[User-based Security Model - USM]
        User[User Identity] --> Auth[Authentication Protocol]
        Auth -->|MD5/SHA-1/SHA-2| Integrity[Data Integrity]
        User --> Priv[Privacy Protocol]
        Priv -->|DES/AES/3DES| Confidentiality[Data Confidentiality]
    end
    
    subgraph VACM[View-based Access Control Model - VACM]
        Group[Security Group] --> View[MIB View]
        View --> Included[Included Subtrees]
        View --> Excluded[Excluded Subtrees]
        Group --> Access[Access Policy]
        Access --> Read[Read View]
        Access --> Write[Write View]
        Access --> Notify[Notify View]
    end
    
    USM -->|Security Level| VACM
```

**Security Levels:**
| Level | Auth | Privacy | Use Case |
|-------|------|---------|----------|
| `noAuthNoPriv` | None | None | Public read-only (not recommended) |
| `authNoPriv` | MD5/SHA | None | Authenticated read/write |
| `authPriv` | MD5/SHA | DES/AES | **Production standard** |

---

## MIB Structure & Navigation

### OID Hierarchy

```
iso(1)
 └── org(3)
      └── dod(6)
           └── internet(1)
                ├── directory(1)
                ├── mgmt(2)           ← Standard MIBs (RFC 1213)
                │    └── mib-2(1)
                │         ├── system(1)
                │         ├── interfaces(2)
                │         ├── ip(4)
                │         ├── tcp(6)
                │         ├── udp(7)
                │         └── snmp(11)
                ├── experimental(3)
                ├── private(4)
                │    └── enterprises(1)  ← Vendor MIBs
                │         ├── cisco(9)
                │         ├── juniper(2636)
                │         ├── arista(30065)
                │         └── ...
                └── security(5)
```

### Essential Standard MIBs

| MIB | OID Prefix | Purpose | Key Objects |
|-----|------------|---------|-------------|
| **SNMPv2-MIB** | `1.3.6.1.2.1` | Core system info | `sysDescr`, `sysUpTime`, `sysContact`, `sysLocation` |
| **IF-MIB** | `1.3.6.1.2.1.2` / `1.3.6.1.2.1.31` | Interface stats | `ifTable`, `ifXTable` (HC counters), `ifStackTable` |
| **IP-MIB** | `1.3.6.1.2.1.4` | IP layer stats | `ipAddrTable`, `ipRouteTable`, `ipNetToMediaTable` |
| **TCP-MIB** | `1.3.6.1.2.1.6` | TCP connections | `tcpConnTable`, `tcpListenerTable` |
| **UDP-MIB** | `1.3.6.1.2.1.7` | UDP endpoints | `udpTable`, `udpEndpointTable` |
| **SNMP-MIB** | `1.3.6.1.2.1.11` | SNMP agent stats | `snmpInPkts`, `snmpOutPkts`, `snmpInBadVersions` |
| **ENTITY-MIB** | `1.3.6.1.2.1.47` | Physical inventory | `entPhysicalTable`, `entAliasMappingTable` |

### IF-MIB Deep Dive

```mermaid
graph TB
    ifTable[ifTable - Legacy 32-bit] --> ifIndex
    ifTable --> ifDescr
    ifTable --> ifType
    ifTable --> ifMtu
    ifTable --> ifSpeed
    ifTable --> ifPhysAddress
    ifTable --> ifAdminStatus
    ifTable --> ifOperStatus
    ifTable --> ifLastChange
    ifTable --> ifInOctets[32-bit]
    ifTable --> ifOutOctets[32-bit]
    ifTable --> ifInErrors
    ifTable --> ifOutErrors
    ifTable --> ifInDiscards
    ifTable --> ifOutDiscards
    
    ifXTable[ifXTable - High Capacity 64-bit] --> ifName
    ifXTable --> ifInMulticastPkts
    ifXTable --> ifInBroadcastPkts
    ifXTable --> ifOutMulticastPkts
    ifXTable --> ifOutBroadcastPkts
    ifXTable --> ifHCInOctets[64-bit]
    ifXTable --> ifHCOutOctets[64-bit]
    ifXTable --> ifHCInUcastPkts
    ifXTable --> ifHCOutUcastPkts
    ifXTable --> ifLinkUpDownTrapEnable
    ifXTable --> ifHighSpeed
    ifXTable --> ifPromiscuousMode
    ifXTable --> ifConnectorPresent
```

**When to use which:**
- **ifTable** — Legacy compatibility, 32-bit counters wrap at ~4GB (fast interfaces wrap in seconds)
- **ifXTable** — **Always prefer for monitoring**; 64-bit counters, extended attributes

---

## SNMPv3 Configuration Examples

### Cisco IOS/XE

```cisco
! Define SNMPv3 group with authPriv
snmp-server group NETWORK-MGMT v3 auth read ALL-MIB write ALL-MIB notify ALL-MIB

! Create user with AES-128 privacy
snmp-server user admin NETWORK-MGMT v3 auth sha AUTH_PASSWORD priv aes 128 PRIV_PASSWORD

! Restrict access via ACL
snmp-server community public RO 10
access-list 10 permit 10.100.0.0 0.0.255.255

! Enable traps
snmp-server enable traps snmp linkdown linkup coldstart warmstart
snmp-server enable traps config
snmp-server host 10.100.1.50 version 3 auth admin
```

### Juniper JunOS

```junos
snmp {
    v3 {
        usm {
            local-engine {
                user admin {
                    authentication-sha-256 authentication-key "$9$complex-key";
                    privacy-aes128 privacy-key "$9$complex-key";
                }
            }
        }
        vacm {
            security-to-group {
                security-model usm {
                    security-name admin {
                        group network-mgmt;
                    }
                }
            }
            access {
                group network-mgmt {
                    default-context-prefix {
                        security-model usm {
                            security-level privacy {
                                read-view all-mibs;
                                write-view all-mibs;
                                notify-view all-mibs;
                            }
                        }
                    }
                }
            }
        }
    }
    view all-mibs {
        oid .1 include;
    }
    trap-group nmstps {
        version v3;
        targets {
            10.100.1.50;
        }
    }
    trap-options {
        source-address lo0.0;
    }
}
```

### Linux net-snmp (snmpd.conf)

```bash
# SNMPv3 user with authPriv
createUser admin SHA "authpassword" AES "privpassword"

# VACM: group, view, access
group network-mgmt usm admin
view all included .1
access network-mgmt "" usm privacy exact all all all

# Traps
trapsink 10.100.1.50 admin
trap2sink 10.100.1.50 admin

# System info
syslocation "DC1-Rack03"
syscontact "netops@example.com"

# Extend with custom scripts
extend disk-usage /usr/local/bin/check_disk.sh
```

---

## SNMP Operations & Message Types

### Protocol Data Units (PDUs)

| PDU Type | Direction | Purpose | SNMP Version |
|----------|-----------|---------|--------------|
| **GetRequest** | Manager → Agent | Retrieve single/multiple values | All |
| **GetNextRequest** | Manager → Agent | Retrieve next OID (walk) | All |
| **GetBulkRequest** | Manager → Agent | Efficient bulk retrieval | v2c, v3 |
| **SetRequest** | Manager → Agent | Modify writable objects | All |
| **GetResponse** | Agent → Manager | Response to Get/Set | All |
| **Trap** | Agent → Manager | Unacknowledged notification | All |
| **InformRequest** | Agent → Manager | Acknowledged notification | v2c, v3 |
| **Report** | Manager/Agent | Error reporting (v3) | v3 only |

### GetBulk vs GetNext

```mermaid
sequenceDiagram
    participant M as Manager
    participant A as Agent
    
    Note over M,A: GetNext (walk 100 interfaces)
    loop 100 times
        M->>A: GetNext(ifDescr.1)
        A->>M: Response(ifDescr.2=value)
    end
    
    Note over M,A: GetBulk (non-repeaters=0, max-repetitions=100)
    M->>A: GetBulk(ifDescr.1)
    A->>M: Response(ifDescr.2...ifDescr.101)
```

**GetBulk Parameters:**
- `non-repeaters` — Number of OIDs to get once (scalar objects)
- `max-repetitions` — Number of iterations for remaining OIDs (tabular)

---

## Practical Automation with SNMP

### Python: pysnmp Example

```python
from pysnmp.hlapi import *

# SNMPv3 GET
iterator = getCmd(
    SnmpEngine(),
    UsmUserData('admin', 'authpassword', 'privpassword', 
                authProtocol=usmHMACSHAAuthProtocol,
                privProtocol=usmAesCfb128Protocol),
    UdpTransportTarget(('10.10.10.1', 161)),
    ContextData(),
    ObjectType(ObjectIdentity('1.3.6.1.2.1.1.1.0'))  # sysDescr
)

for errorIndication, errorStatus, errorIndex, varBinds in iterator:
    if errorIndication:
        print(f"Error: {errorIndication}")
    elif errorStatus:
        print(f"SNMP Error: {errorStatus.prettyPrint()}")
    else:
        for varBind in varBinds:
            print(f"{varBind[0]} = {varBind[1]}")
```

### Bulk Walk with GetBulk

```python
from pysnmp.hlapi import *

def walk_bulk(host, user, auth_pwd, priv_pwd, oid):
    iterator = bulkCmd(
        SnmpEngine(),
        UsmUserData(user, auth_pwd, priv_pwd,
                    authProtocol=usmHMACSHAAuthProtocol,
                    privProtocol=usmAesCfb128Protocol),
        UdpTransportTarget((host, 161)),
        ContextData(),
        0, 50,  # non-repeaters, max-repetitions
        ObjectType(ObjectIdentity(oid))
    )
    
    results = []
    for errorIndication, errorStatus, errorIndex, varBinds in iterator:
        if errorIndication or errorStatus:
            break
        for varBind in varBinds:
            if not str(varBind[0]).startswith(oid):
                return results  # End of subtree
            results.append((str(varBind[0]), str(varBind[1])))
    return results

# Walk ifTable
interfaces = walk_bulk('10.10.10.1', 'admin', 'authpwd', 'privpwd', '1.3.6.1.2.1.2.2.1.2')  # ifDescr
```

### Prometheus SNMP Exporter Config

```yaml
# snmp.yml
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
    metrics:
      - name: if_description
        oid: 1.3.6.1.2.1.2.2.1.2
        type: DisplayString
        indexes:
          - labelname: ifIndex
            type: Integer
      - name: if_hc_in_octets
        oid: 1.3.6.1.2.1.31.1.1.1.6
        type: Counter64
        indexes:
          - labelname: ifIndex
            type: Integer
```

---

## Troubleshooting SNMP

### Common Issues Matrix

| Symptom | Likely Cause | Verification |
|---------|--------------|--------------|
| **Timeout** | ACL/firewall blocking UDP 161 | `tcpdump -i any udp port 161` |
| **Authentication failure** | Wrong community/user/password | Check agent logs; verify USM config |
| **No such object** | OID doesn't exist on device | Walk parent OID; check MIB support |
| **Wrap counters** | Using 32-bit on high-speed links | Switch to ifXTable (64-bit) |
| **High CPU on agent** | Excessive polling frequency | Reduce poll interval; use GetBulk |
| **Traps not received** | Trap destination wrong; UDP 162 blocked | `tcpdump -i any udp port 162` |
| **SNMPv3 engineID mismatch** | EngineID changed (reboot/HA failover) | Re-sync engineID; use persistent storage |

### Debug Commands

```bash
# Test connectivity
snmpwalk -v3 -l authPriv -u admin -a SHA -A authpwd -x AES -X privpwd 10.10.10.1 1.3.6.1.2.1.1

# Debug with verbose
snmpwalk -v3 -l authPriv -u admin -a SHA -A authpwd -x AES -X privpwd -d 10.10.10.1 1.3.6.1.2.1.1

# Capture packets
tcpdump -i eth0 -nn -s0 -v udp port 161 or udp port 162

# Check agent status (Cisco)
show snmp
show snmp user
show snmp group
show snmp engineID
```

---

## Performance Best Practices

| Practice | Impact |
|----------|--------|
| **Use GetBulk** | Reduces round trips by 10-50x for table walks |
| **Poll ifXTable, not ifTable** | Avoids 32-bit counter wrap; accurate on 10G+ |
| **Cache MIB metadata** | Avoids repeated MIB parsing |
| **Adjust poll intervals** | 60-300s for counters; 5-15m for inventory |
| **Limit varbinds per request** | ~50 varbinds max per PDU for reliability |
| **Use persistent engineID** | Prevents v3 re-sync after reboots |
| **Enable SNMP throttling** | Protects agent CPU during bursts |

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Network Devices (Module 11)](../11-network-devices-and-infrastructure/README.md) | Switch | Switch SNMP |
| [Network Devices (Module 11)](../11-network-devices-and-infrastructure/README.md) | Router | Router SNMP |
| [Application Layer (Module 08)](../08-application-layer/README.md) | Network Management | SNMP apps |


<div align="center">
**[⬆ Back to Top](#snmp-deep-dive)** | **[📖 Module Index](../README.md)** | **[← Previous](../01-network-management-architectures/README.md)** | **[Next →](../03-modern-management-netconf-restconf-gnmi/README.md)**
</div>
