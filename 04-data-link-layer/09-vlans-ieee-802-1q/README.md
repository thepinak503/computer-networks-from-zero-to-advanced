[Home](../../README.md)
> [Module 04: Data Link Layer](../README.md)
> 09. VLANs (IEEE 802.1Q)

[← Previous Topic](../08-ethernet-ieee-802-3/README.md)
[Module Index](../README.md)
[Next Topic →](../10-spanning-tree-protocol/README.md)

---

# 09. VLANs (IEEE 802.1Q)

> **Virtual LANs — Segmenting broadcast domains at Layer 2**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [08. Ethernet IEEE 802.3](../08-ethernet-ieee-802-3/README.md) | [Module 04: Data Link Layer](../README.md) | [10. Spanning Tree Protocol](../10-spanning-tree-protocol/README.md) |

**Related Topics:**
- [08. Ethernet Frame](../08-ethernet-ieee-802-3/README.md#vlan-tagging-ieee-8021q) — VLAN tag format
- [11. Switch Architecture](../../11-switching/README.md) — VLAN implementation in switches
- [14. Data Center Ethernet](../14-data-center-ethernet/README.md) — VXLAN, EVPN (overlay VLANs)
- [Module 05: Inter-VLAN Routing](../../05-network-layer/README.md#inter-vlan-routing) — Router-on-a-stick, SVI

---

## 🎯 Learning Objectives

- [ ] Explain why VLANs are needed (broadcast domains, security, management)
- [ ] Decode 802.1Q tag: TPID, PCP, DEI, VID
- [ ] Configure Access vs Trunk ports
- [ ] Understand Native VLAN and its security implications
- [ ] Explain QinQ (802.1ad) for provider bridging
- [ ] Describe Private VLANs and Voice VLANs

---

## 🤔 Why VLANs?

**Without VLANs**: One big broadcast domain
```
All PCs ──────► [SWITCH] ──────► Router
  │                    │
  └── Broadcast ───────┘  → Everyone hears everything!
```

**Problems**:
- Broadcast storms (ARP, DHCP, NetBIOS)
- Security: All hosts can sniff each other
- Management: Move user = rewire cable

**With VLANs**: Logical segmentation
```
VLAN 10 (Sales)    VLAN 20 (Engineering)    VLAN 30 (Guest)
   │                    │                       │
   └──────┬─────────────┴──────────────────────┘
          ▼
    [SWITCH with VLANs]
          │
          ▼
    Router (Inter-VLAN)
```

---

## 🏷️ 802.1Q Tag Format

```
VLAN Tag (4 bytes):
┌──────────────┬──────────────────────────────────────┐
│   TPID       │              TCI                     │
│   (2 bytes)  │         (2 bytes)                    │
├──────────────┼──────────┬─────┬─────────────────────┤
│   0x8100     │  PCP (3) │DEI │      VID (12)       │
│              │  Priority│/CFI│      VLAN ID        │
└──────────────┴──────────┴─────┴─────────────────────┘
```

| Field | Bits | Values | Description |
|-------|------|--------|-------------|
| **TPID** | 16 | 0x8100 | Tag Protocol Identifier (EtherType) |
| **PCP** | 3 | 0-7 | Priority Code Point (802.1p) — QoS |
| **DEI** | 1 | 0/1 | Drop Eligible Indicator (was CFI) — Congestion marking |
| **VID** | 12 | 0-4095 | VLAN Identifier (0, 4095 reserved) |

### PCP Values (802.1p):
| PCP | Priority | Traffic Type |
|-----|----------|--------------|
| 1 | Background | Bulk, scavenger |
| 0 | Best Effort | Default |
| 2 | Excellent Effort | Business critical |
| 3 | Critical Applications | ERP, CRM |
| 4 | Video (<100ms latency) | Video conferencing |
| 5 | Voice (<10ms latency) | VoIP |
| 6 | Internetwork Control | Routing protocols |
| 7 | Network Control | STP, LACP, BFD |

---

## 🔌 Port Types

### Access Port
- **Single VLAN** (untagged frames)
- Connected to end hosts (PC, printer, AP)
- **Ingress**: Untagged → Tag with port's VLAN (PVID)
- **Egress**: Tag stripped → Untagged to host

```
Host ──► [Access Port, VLAN 10] ──► Switch Fabric
          Ingress: Add tag VID=10
          Egress:  Strip tag
```

### Trunk Port
- **Multiple VLANs** (tagged frames)
- Connected to switches, routers, servers, hypervisors
- **Ingress**: Tagged frames accepted (if VLAN allowed)
- **Egress**: Tags preserved (except Native VLAN)

```
Switch ──► [Trunk Port, Allowed: 10,20,30] ──► Switch/Router
          Ingress: Validate tag in allowed list
          Egress:  Keep tags (except Native VLAN)
```

### Hybrid Port (Vendor-specific)
- Mix of tagged and untagged VLANs
- Some VLANs tagged, some untagged on same port

---

## 🏠 Native VLAN

**Untagged traffic on a trunk port** = Native VLAN.

### Default Behavior:
- Frames **without tag** on trunk → Assigned to Native VLAN
- Frames **egressing** Native VLAN → Tag **stripped**
- Default Native VLAN = **VLAN 1** (on most vendors)

### Security Risk: VLAN Hopping
```
Attacker on VLAN 10 (Access) ──► Switch
           │
           ├── Crafted double-tagged frame:
           │   Outer: VLAN 10 (Native of trunk)
           │   Inner: VLAN 20 (Target)
           │
           ▼
       Trunk to Switch 2
           │
           ▼
       Switch 2 strips outer (VLAN 10) → Forward inner (VLAN 20)!
```

### Mitigation:
1. **Change Native VLAN** from 1 to unused (e.g., 999)
2. **Tag Native VLAN** (`vlan dot1q tag native` on Cisco)
3. **Disable DTP** (Dynamic Trunking Protocol) — `switchport nonegotiate`
4. **Prune unused VLANs** from trunk (`switchport trunk allowed vlan`)

---

## 🏢 QinQ (802.1ad) — Provider Bridging

**Double tagging**: Customer VLAN (C-TAG) + Service Provider VLAN (S-TAG)

```
Customer Network          Provider Network
    │                          │
    ├── C-TAG (0x8100) ──────►│
    │   VID = 100             │
    │                          ▼
    │                     [Provider Edge]
    │                          │
    │                     Adds S-TAG (0x88A8)
    │                          │
    ▼                          ▼
    │                     [Provider Core]
    │                     (Switches on S-TAG only)
    │                          │
    ▼                          ▼
    │                     [Provider Edge]
    │                          │
    │                     Strips S-TAG
    │                          │
    │                          ▼
    └──── C-TAG (0x8100) ◄────┘
        VID = 100
```

| Tag | TPID | Name | Purpose |
|-----|------|------|---------|
| **Inner** | 0x8100 | C-TAG (Customer) | Customer's VLAN |
| **Outer** | 0x88A8 | S-TAG (Service) | Provider's VLAN |

### S-TAG Format (802.1ad):
```
┌──────────────┬──────────┬─────┬─────────────────────┐
│   TPID       │  PCP (3) │DEI  │      VID (12)       │
│   0x88A8     │  Priority│/CFI │      VLAN ID        │
└──────────────┴──────────┴─────┴─────────────────────┘
```

---

## 🔒 Private VLANs (PVLAN)

**Subdivide a VLAN** into isolated communities while sharing same IP subnet.

```
Primary VLAN (100) ─────────────────────────────┐
                                                 │
    ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
    │ Isolated     │  │ Community A  │  │ Community B  │
    │ (Secondary)  │  │ (Secondary)  │  │ (Secondary)  │
    │              │  │              │  │              │
    │ Port 1       │  │ Port 2,3     │  │ Port 4,5     │
    │ Port 6       │  │              │  │              │
    └──────────────┘  └──────────────┘  └──────────────┘
         │                 │                  │
         └─────────────────┴──────────────────┘
                    │
            Promiscuous Port
            (Router, Gateway)
```

| Port Type | Can Talk To |
|-----------|-------------|
| **Promiscuous** | All (Primary VLAN) — Router, Firewall |
| **Isolated** | Only Promiscuous — Fully isolated from peers |
| **Community** | Promiscuous + Same Community — Group collaboration |

---

## 🎙️ Voice VLAN (Auxiliary VLAN)

**IP Phone + PC on same switch port** — Separate voice/data traffic.

```
IP Phone (2 ports) ──► [Switch Port]
    │                     │
    ├── PC (Data) ────────┤  → Access VLAN 10 (Data)
    │                     │
    └── Voice ────────────┤  → Voice VLAN 20 (Tagged)
                          │
              Switch port: Voice VLAN + Data VLAN
```

### CDP/LLDP-MED:
- Switch advertises Voice VLAN via **CDP** (Cisco) or **LLDP-MED** (Standard)
- Phone auto-configures: Tags voice, passes PC untagged

---

## 📊 VLAN Design Best Practices

| Principle | Recommendation |
|-----------|----------------|
| **One VLAN = One IP Subnet** | /24 per VLAN (typically) |
| **VLAN per Function** | Users, Servers, Mgmt, Voice, Guest, IoT |
| **No VLAN 1 for Data** | Use VLAN 1 only for management (or disable) |
| **Native VLAN ≠ Data VLAN** | Dedicated unused Native (e.g., 999) |
| **Trunk Pruning** | Only allow needed VLANs on trunk |
| **Consistent Numbering** | 10=Mgmt, 20=Users, 30=Servers, 40=Voice, 50=Guest, 999=Native |
| **Document** | VLAN ID ↔ Name ↔ Subnet ↔ Purpose ↔ Ports |

---

## 🧪 Hands-On: VLAN Configuration Examples

### Cisco IOS:
```cisco
! Access Port
interface Gi1/0/1
 description User Port
 switchport mode access
 switchport access vlan 20
 spanning-tree portfast
 
! Trunk Port
interface Gi1/0/24
 description Uplink to Core
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,999
 switchport trunk native vlan 999
 vlan dot1q tag native
 no negotiation
 
! Voice VLAN
interface Gi1/0/5
 description IP Phone + PC
 switchport mode access
 switchport access vlan 20
 switchport voice vlan 40
 spanning-tree portfast
```

### Linux (iproute2):
```bash
# Create VLAN interface
ip link add link eth0 name eth0.20 type vlan id 20
ip addr add 192.168.20.1/24 dev eth0.20
ip link set eth0.20 up

# QinQ (double tag)
ip link add link eth0 name eth0.100 type vlan id 100
ip link add link eth0.100 name eth0.100.200 type vlan id 200 protocol 802.1ad
```

---

## 💡 Key Takeaways

| Concept | Insight |
|---------|---------|
| **VLAN = Broadcast Domain** | Layer 2 segmentation, not Layer 3 |
| **802.1Q Tag** | 4 bytes: TPID(0x8100) + PCP(3) + DEI(1) + VID(12) |
| **Access Port** | Untagged to host, single VLAN (PVID) |
| **Trunk Port** | Tagged frames, multiple VLANs |
| **Native VLAN** | Untagged on trunk — security risk if VLAN 1 |
| **QinQ** | Double tag: C-TAG (0x8100) + S-TAG (0x88A8) |
| **Private VLAN** | Isolated/Community/Promiscuous within one VLAN |
| **Voice VLAN** | Separate voice traffic via CDP/LLDP-MED |

---

---

## ✅ Self-Check

- [ ] Can decode 802.1Q tag fields (TPID, PCP, DEI, VID)
- [ ] Know difference between Access and Trunk ports
- [ ] Understand Native VLAN security risk and mitigations
- [ ] Can explain QinQ double-tagging structure
- [ ] Know Private VLAN port types and communication rules
- [ ] Can configure VLANs on switch/router (conceptually)

---

| Previous | Module Index | Next |
|----------|--------------|------|
| [08. Ethernet IEEE 802.3](../08-ethernet-ieee-802-3/README.md) | [Module 04: Data Link Layer](../README.md) | [10. Spanning Tree Protocol](../10-spanning-tree-protocol/README.md) |

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Network Layer (Module 05)](../05-network-layer/README.md) | Subnetting | L2 vs L3 segmentation |
| [Cloud Networking (Module 14)](../14-virtualization-and-cloud-networking/README.md) | Vxlan | Overlay VLANs |


<div align="center">
**[⬆ Back to Top](#09-vlans-ieee-8021q)** | **[📖 Module Index](../README.md)** | **[← Previous](../08-ethernet-ieee-802-3/README.md)** | **[Next →](../10-spanning-tree-protocol/README.md)**
</div>
