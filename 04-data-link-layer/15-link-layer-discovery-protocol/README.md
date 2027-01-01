[Home](../../README.md)
> [Module 04: Data Link Layer](../README.md)
> 15. Link Layer Discovery Protocol (LLDP, 802.1AB)

[← Previous Topic](../14-data-center-ethernet/README.md)
[Module Index](../README.md)
[Next Topic →](../05-network-layer/README.md)

---

# 15. Link Layer Discovery Protocol (LLDP, 802.1AB)

> **Neighbor discovery at Layer 2 — The standard for "who's connected to my port"**

---

## 📍 Navigation

| Previous | Module Index | Next Module |
|----------|--------------|-------------|
| [14. Data Center Ethernet](../14-data-center-ethernet/README.md) | [Module 04: Data Link Layer](../README.md) | [Module 05: Network Layer](../../05-network-layer/README.md) |

**Related Topics:**
- [08. Ethernet](../08-ethernet-ieee-802-3/README.md) — LLDP runs over Ethernet
- [09. VLANs](../09-vlans-ieee-802-1q/README.md) — LLDP advertises VLAN info
- [10. STP](../10-spanning-tree-protocol/README.md) — LLDP-MED for voice VLAN
- [11. Link Aggregation](../11-link-aggregation/README.md) — LLDP for LACP peer detection
- [14. Data Center Ethernet](../14-data-center-ethernet/README.md) — DCBX over LLDP
- [Module 11: Switch Architecture](../../11-switching/README.md) — Neighbor discovery in switches

---

## 🎯 Learning Objectives

- [ ] Explain LLDP purpose: Neighbor discovery, topology mapping, troubleshooting
- [ ] Decode LLDP frame: LLDPDU, TLVs, Chassis/Port ID subtypes
- [ ] Understand mandatory vs optional TLVs
- [ ] Configure LLDP timers (tx-interval, hold-multiplier, reinit-delay)
- [ ] Understand LLDP-MED for Voice VLAN, PoE, Inventory
- [ ] Explain DCBX (Data Center Bridging Exchange) over LLDP
- [ ] Compare LLDP vs CDP (Cisco Discovery Protocol)

---

## 🤔 Why LLDP?

**Problem**: In a multi-vendor network, how does a switch know:
- What device is connected to each port?
- What VLANs the neighbor supports?
- What the neighbor's management IP is?
- What capabilities the neighbor has?

**Solution**: **LLDP (IEEE 802.1AB)** — Standard, vendor-neutral, Layer 2 neighbor discovery.

```
Switch A ◄──── LLDP ────► Switch B
  │                        │
  ├── "I am Switch A"      │
  ├── "Port Gi1/0/1"       │
  ├── "VLANs 10,20,30"     │
  ├── "Mgmt IP 10.0.0.1"   │
  ├── "Capabilities: B,R"  │
  └── "PoE: 30W available" │
```

---

## 📋 LLDP Frame Format

```
Ethernet Frame:
┌────────┬────────┬────────┬────────────────────────────────┬─────┐
│Dst MAC │Src MAC │Type=0x88CC│           LLDPDU             │ FCS │
│01:80:C2:00:00:0E│         │  (Link Layer Discovery PDU)    │     │
└────────┴────────┴────────┴────────────────────────────────┴─────┘
  Nearest Bridge         EtherType for LLDP
  (non-forwarded)
```

### LLDPDU Structure:
```
┌─────────────┬─────────────┬─────────────┬─────────────┬─────────────┐
│ Chassis ID  │ Port ID     │ Time to Live│ Optional    │ End of      │
│ TLV         │ TLV         │ TLV         │ TLVs...     │ LLDPDU TLV  │
│ (Mandatory) │ (Mandatory) │ (Mandatory) │ (Optional)  │ (Mandatory) │
└─────────────┴─────────────┴─────────────┴─────────────┴─────────────┘
```

### TLV (Type-Length-Value) Format:
```
┌──────────────────┬──────────────────┐
│ Type (7 bits)    │ Length (9 bits)  │  ← 2 bytes
├──────────────────┴──────────────────┤
│ Value (Length octets)               │
└──────────────────────────────────────┘
```

| Type | Name | Mandatory | Description |
|------|------|-----------|-------------|
| **0** | **End of LLDPDU** | ✅ | Marks end (Length=0) |
| **1** | **Chassis ID** | ✅ | Identifies the device |
| **2** | **Port ID** | ✅ | Identifies the port |
| **3** | **Time to Live** | ✅ | TTL in seconds (0 = shutdown) |
| 4 | Port Description | | Human-readable port name |
| 5 | System Name | | Hostname / FQDN |
| 6 | System Description | | Full description (OS, version) |
| 7 | System Capabilities | | Bridge, Router, WLAN, Phone, etc. |
| 8 | Management Address | | IP for management |
| 9-127 | Reserved / Organizationally Specific | | Vendor extensions |

---

## 🏷️ Chassis ID Subtypes (TLV Type 1)

| Subtype | Value | Description | Example |
|---------|-------|-------------|---------|
| **1** | Chassis Component | EntPhysicalAlias | `module-1` |
| **2** | Interface Alias | ifAlias | `Uplink-to-Core` |
| **3** | **Port Component** | EntPhysicalAlias | `port-5` |
| **4** | **MAC Address** | **MAC** | `00:11:22:33:44:55` |
| **5** | Network Address | IP address | `192.168.1.1` |
| **6** | Interface Name | ifName | `GigabitEthernet1/0/1` |
| **7** | Locally Assigned | Any string | `SW-CORE-01` |

> **Most common**: **4 (MAC Address)** or **7 (Locally Assigned)**

---

## 🔌 Port ID Subtypes (TLV Type 2)

| Subtype | Value | Description | Example |
|---------|-------|-------------|---------|
| **1** | Interface Alias | ifAlias | `To-Dist-Switch` |
| **2** | Port Component | EntPhysicalAlias | `port-1` |
| **3** | **MAC Address** | **MAC** | `00:11:22:33:44:56` |
| **4** | Network Address | IP | `10.0.0.1` |
| **5** | **Interface Name** | **ifName** | `Gi1/0/1` |
| **6** | Agent Circuit ID | DHCP Relay Agent | `circuit-100` |
| **7** | Locally Assigned | Any string | `Port-5` |

> **Most common**: **3 (MAC Address)** or **5 (Interface Name)**

---

## ⏱️ LLDP Timers

| Timer | Default | Range | Description |
|-------|---------|-------|-------------|
| **tx-interval** | 30 sec | 5-32768 | Period between LLDPDU transmissions |
| **hold-multiplier** | 4 | 2-10 | TTL = tx-interval × hold-multiplier |
| **reinit-delay** | 2 sec | 1-10 | Delay before reinitializing after link up |
| **tx-delay** | 2 sec | 1-8192 | Minimum delay between successive LLDPDUs |
| **notification-interval** | 5 sec | 5-3600 | Throttle SNMP notifications |

**Default TTL**: 30 × 4 = **120 seconds**

---

## 🎙️ LLDP-MED (Media Endpoint Discovery) — ANSI/TIA-1057

**Extensions for VoIP phones, PoE devices, inventory.**

### Additional TLVs (Organizationally Specific, OUI 00-12-BB):

| TLV | Type | Description |
|-----|------|-------------|
| **Capabilities** | 1 | Device type, supported MED TLVs |
| **Network Policy** | 2 | **Voice VLAN**, DSCP, Priority, Tagged/Untagged |
| **Extended Power-via-MDI** | 3 | **PoE** — Power type, source, priority, value |
| **Inventory - Hardware Rev** | 4 | Hardware revision |
| **Inventory - Firmware Rev** | 5 | Firmware revision |
| **Inventory - Software Rev** | 6 | Software revision |
| **Inventory - Serial Number** | 7 | Serial number |
| **Inventory - Manufacturer** | 8 | Manufacturer name |
| **Inventory - Model Name** | 9 | Model name |
| **Inventory - Asset ID** | 10 | Asset tracking ID |

### Network Policy TLV (Voice VLAN):
```
┌─────────────────────────────────────────────────────────────────┐
│ Application Type (1) │ VLAN ID (2) │ L2 Priority (1) │ DSCP (1) │
│ 1=Voice, 2=Voice Sig,│ Tagged=0,   │ 0-7             │ 0-63     │
│ 3=Guest, 4=Guest Sig,│ Untagged=1  │                 │          │
└─────────────────────────────────────────────────────────────────┘
```

**Phone receives**: "Use VLAN 20, Tagged, Priority 5, DSCP 46"

### PoE TLV:
```
Power Type:        1=PD (Phone), 2=PSE (Switch)
Power Source:      1=Primary, 2=Backup, 3=Unknown
Power Priority:    1=Critical, 2=High, 3=Low
Power Value:       0.1W units (e.g., 154 = 15.4W)
```

---

## 🔧 DCBX — DCB Exchange Protocol (over LLDP)

**Auto-negotiates DCB parameters** between switches and servers.

### DCBX TLVs (Organizationally Specific, OUI 00-80-C2):

| TLV | Purpose |
|-----|---------|
| **Control** | Version, Sequence, Acknowledgment |
| **PFC** | Willing/Capable, MBC, PFC Enable bitmap (per priority) |
| **ETS** | Willing/Capable, TSA (Strict/ETS), TCG bandwidth % |
| **Application Priority** | FCoE=3, iSCSI=4, RoCE=5 (maps app → priority) |
| **QCN** | Willing/Capable, QCN parameters |

### DCBX State Machine:
```
1. LLDP discovers peer
2. DCBX Control TLV exchanged (version check)
3. Feature TLVs exchanged (PFC, ETS, App Priority)
4. If "Willing" → Accept peer config
5. If not "Willing" → Use local config, peer must match
6. Mismatch → Log error, disable feature
```

---

## 🆚 LLDP vs CDP (Cisco Discovery Protocol)

| Feature | LLDP (802.1AB) | CDP (Cisco Proprietary) |
|---------|----------------|-------------------------|
| **Standard** | IEEE Open Standard | Cisco Proprietary |
| **Multicast MAC** | 01:80:C2:00:00:0E | 01:00:0C:CC:CC:CC |
| **EtherType** | 0x88CC | 0x2000 (SNAP) |
| **VLAN Info** | Via TLVs (Port VLAN, VLAN Name) | Built-in |
| **Voice VLAN** | LLDP-MED | Built-in (CDPv2) |
| **PoE Info** | LLDP-MED | CDP Power TLV |
| **Trust Boundary** | Manual / LLDP-MED | Auto (CDP trusts phone) |
| **Multi-vendor** | ✅ Yes | ❌ Cisco only |
| **Default Enabled** | Often disabled | Enabled on Cisco |

> **Best Practice**: Enable **LLDP** everywhere, **CDP** only for Cisco phones (or use LLDP-MED).

---

## 🔧 Configuration Examples

### Cisco IOS:
```cisco
! Global enable
lldp run

! Timers
lldp timer 30
lldp holdtime 120
lldp reinit 2

! Per-interface
interface Gi1/0/1
 lldp transmit
 lldp receive
 lldp med-tlv-select all   ! Enable LLDP-MED
 
! CDP (for phones)
cdp run
interface Gi1/0/1
 cdp enable
```

### Arista EOS:
```arista
! Enable
lldp run

! Timers
lldp timer 30
lldp holdtime 120
lldp reinit 2

! DCBX
lldp tlv-select dcbx

! DCBX Application Priority
dcbx application-priority 3 3   ! FCoE
dcbx application-priority 4 4   ! iSCSI
dcbx application-priority 5 5   ! RoCE
```

### Linux (lldpd):
```bash
# /etc/lldpd.conf
configure lldp tx-interval 30
configure lldp tx-hold 4
configure lldp med fast-start 3
configure lldp med location civic "C=US,ST=CA,L=SF,PC=94105"
configure system description "Ubuntu 22.04, Kernel 5.15"
```

---

## 🔍 Troubleshooting with LLDP

### Common Commands:
```cisco
! Show neighbors
show lldp neighbors
show lldp neighbors detail
show lldp neighbors Gi1/0/1

! Show local info
show lldp traffic
show lldp interface Gi1/0/1

! Debug
debug lldp packets
debug lldp errors

! LLDP-MED
show lldp neighbors detail | include MED
show lldp med-config
```

### Use Cases:
| Scenario | LLDP Helps |
|----------|------------|
| **Cable tracing** | "Which port on Switch B connects to Switch A Gi1/0/1?" |
| **VLAN mismatch** | "Neighbor advertises VLAN 10, I have VLAN 20" |
| **Voice VLAN** | Phone gets VLAN 20 via LLDP-MED Network Policy |
| **PoE negotiation** | Switch advertises 30W, Phone requests 15.4W |
| **DCBX** | Server and switch agree on PFC/ETS for RoCE |
| **Inventory** | Collect neighbor model, serial, firmware |

---

## 💡 Key Takeaways

| Concept | Insight |
|---------|---------|
| **LLDP = Standard Neighbor Discovery** | Vendor-neutral, runs over Ethernet (01:80:C2:00:00:0E) |
| **Mandatory TLVs** | Chassis ID, Port ID, TTL, End of LLDPDU |
| **Chassis/Port ID** | Usually MAC Address (subtype 4/3) or Interface Name |
| **TTL** | tx-interval × hold-multiplier (default 120s) |
| **LLDP-MED** | Voice VLAN, PoE, Inventory — Critical for VoIP |
| **DCBX** | Auto-negotiates PFC, ETS, App Priority for lossless Ethernet |
| **vs CDP** | LLDP = open standard; CDP = Cisco-only; Run both if needed |

---

---

## ✅ Self-Check

- [ ] Can decode LLDP frame: EtherType 0x88CC, LLDPDU with TLVs
- [ ] Know mandatory TLVs: Chassis ID, Port ID, TTL, End of LLDPDU
- [ ] Understand Chassis/Port ID subtypes (MAC=4/3, Interface Name=7/5)
- [ ] Can configure LLDP timers (tx-interval, hold-multiplier)
- [ ] Know LLDP-MED TLVs: Network Policy (Voice VLAN), Extended PoE, Inventory
- [ ] Understand DCBX over LLDP for PFC/ETS/App Priority
- [ ] Compare LLDP vs CDP

---

| Previous | Module Index | Next Module |
|----------|--------------|-------------|
| [14. Data Center Ethernet](../14-data-center-ethernet/README.md) | [Module 04: Data Link Layer](../README.md) | [Module 05: Network Layer](../../05-network-layer/README.md) |

<div align="center">
**[⬆ Back to Top](#15-link-layer-discovery-protocol-lldp-8021ab)** | **[📖 Module Index](../README.md)** | **[← Previous](../14-data-center-ethernet/README.md)** | **[Next →](../05-network-layer/README.md)**
</div>
