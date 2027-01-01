[Home](../../README.md)
> [Module 11: Network Devices & Infrastructure](../README.md)
> 1. Create a new site with rack

[← Previous Topic](../09-out-of-band-management/README.md)
[Module Index](../README.md)
[Next Topic →](../12-network-performance/README.md)

---

> 1. Create a new site with rack

[← Previous Topic](../09-out-of-band-management/README.md)
[Module Index](../README.md)
[Next Topic →](../12-network-performance/README.md)

> 1. Create a new site with rack

[← Previous Topic](../09-out-of-band-management/README.md)
[Module Index](../README.md)
[Next Topic →](../12-network-performance/README.md)

[← Previous Topic](../09-out-of-band-management/README.md)
[Module Index](../README.md)
[Next Topic →](../12-network-performance/README.md)

[← Previous Topic](../09-out-of-band-management/README.md)
[Module Index](../README.md)
[Next Topic →](../12-network-performance/README.md)

[← Previous Topic](../09-out-of-band-management/README.md)
[Module Index](../README.md)
[Next Topic →](../12-network-performance/README.md)

# Network Documentation & Diagramming

> **Module 11, Topic 10** | **Status**: 📋 Planned | **Estimated Effort**: 2-3 hours

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Create comprehensive network documentation: logical, physical, L1/L2/L3 diagrams
- [ ] Implement IPAM (IP Address Management) and subnet tracking
- [ ] Use NetBox/Nautobot as source of truth for network infrastructure
- [ ] Automate documentation generation from live network state
- [ ] Apply GitOps workflows for network documentation
- [ ] Establish documentation standards and review processes

## 🧠 Mental Model

```
┌─────────────────────────────────────────────────────────────────────┐
│                    DOCUMENTATION LAYERS                              │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  LAYER 1: PHYSICAL (L1)                                             │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │  • Rack elevations (front/rear)                            │   │
│  │  • Cable paths, patch panels, fiber trays                  │   │
│  │  • Power: PDU, UPS, circuit mapping                        │   │
│  │  • Cooling: CRAC, containment, airflow                     │   │
│  │  • Asset tags, serial numbers, locations                   │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                              │                                      │
│                              ▼                                      │
│  LAYER 2: LOGICAL (L2/L3)                                           │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │  • L2: VLANs, trunks, STP, MLAG, port-channels            │   │
│  │  • L3: Subnets, VRFs, routing protocols, BGP/OSPF         │   │
│  │  • Overlay: VXLAN VNIs, EVPN, VRF mappings                │   │
│  │  • Security: Firewall zones, ACLs, micro-segmentation     │   │
│  │  • Services: LB, NAT, VPN, multicast                       │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                              │                                      │
│                              ▼                                      │
│  LAYER 3: OPERATIONAL                                                │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │  • Runbooks, SOPs, emergency procedures                    │   │
│  │  • Change management, maintenance windows                  │   │
│  │  • Capacity planning, utilization trends                   │   │
│  │  • Compliance, audit evidence                              │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
```

## 📚 Core Concepts

### 1. Diagram Types & Standards

#### Physical Diagrams
```
┌─────────────────────────────────────────────────────────────┐
│              PHYSICAL DIAGRAM EXAMPLE                        │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  RACK ELEVATION (Front View)                                 │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  U42 ┌─────────────────────────────────────────┐   │    │
│  │      │  Patch Panel - Fiber (LC) - 48 port     │   │    │
│  │  U41 ├─────────────────────────────────────────┤   │    │
│  │      │  Patch Panel - Copper (Cat6A) - 48 port │   │    │
│  │  U40 ├─────────────────────────────────────────┤   │    │
│  │      │  Leaf Switch - 48×25G + 8×100G (ToR)   │   │    │
│  │  U39 ├─────────────────────────────────────────┤   │    │
│  │      │  Server 01 (2U)                         │   │    │
│  │  U38 ├─────────────────────────────────────────┤   │    │
│  │      │  Server 01 (cont)                       │   │    │
│  │  ... │  ...                                    │   │    │
│  │  U03 ├─────────────────────────────────────────┤   │    │
│  │      │  rPDU A (Vertical, 24×C13 + 6×C19)     │   │    │
│  │  U02 ├─────────────────────────────────────────┤   │    │
│  │      │  rPDU B (Vertical, 24×C13 + 6×C19)     │   │    │
│  │  U01 └─────────────────────────────────────────┘   │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  CABLE SCHEMATIC                                             │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Leaf-Switch:Port-49 ──► MPO-12 OM4 ──► Spine-1:Port-1│   │
│  │  Leaf-Switch:Port-50 ──► MPO-12 OM4 ──► Spine-2:Port-1│   │
│  │  Server-01:NIC1 ──► Cat6A (Blue) ──► Leaf:Port-1      │   │
│  │  Server-01:NIC2 ──► Cat6A (Blue) ──► Leaf:Port-2      │   │
│  │  Leaf:Mgmt ──► Cat6A (White) ──► Mgmt-Switch:Port-5   │   │
│  │  Leaf:Console ──► Serial (Black) ──► Console-Svr:Port-3│  │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Logical Diagrams (L2/L3)
```
┌─────────────────────────────────────────────────────────────┐
│              LOGICAL L3 DIAGRAM EXAMPLE                      │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                  CORE / SPINE LAYER                  │    │
│  │  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐ │    │
│  │  │ Spine 1 │  │ Spine 2 │  │ Spine 3 │  │ Spine 4 │ │    │
│  │  │ AS 65001│  │ AS 65001│  │ AS 65001│  │ AS 65001│ │    │
│  │  └────┬────┘  └────┬────┘  └────┬────┘  └────┬────┘ │    │
│  └───────┼────────────┼────────────┼────────────┼───────┘    │
│          │            │            │            │             │
│  ┌────────┴────┐  ┌────┴────┐  ┌────┴────┐  ┌────┴────┐     │
│  │   POD 1     │  │  POD 2  │  │  POD 3  │  │  POD N  │     │
│  │  (Leaf Pair)│  │ (Leaf Pair)              │           │     │
│  └──────┬──────┘  └────┬────┘  └────┬────┘  └────┬────┘     │
│         │              │            │            │            │
│  ┌──────┴──────┐       │       ┌────┴────┐        │            │
│  │ VRF: PROD   │       │       │ VRF: DEV│        │            │
│  │ 10.1.0.0/16 │       │       │ 10.2.0.0/16      │            │
│  │ ┌────────┐  │       │       │ ┌──────┐ │        │            │
│  │ │ VLAN 10│  │       │       │ │VLAN 20│ │        │            │
│  │ │ Web    │  │       │       │ │ App   │ │        │            │
│  │ └────────┘  │       │       │ └──────┘ │        │            │
│  │ ┌────────┐  │       │       │ ┌──────┐ │        │            │
│  │ │ VLAN 11│  │       │       │ │VLAN 21│ │        │            │
│  │ │ DB     │  │       │       │ │ Cache │ │        │            │
│  │ └────────┘  │       │       │ └──────┘ │        │            │
│  └─────────────┘       │       └──────────┘        │            │
│                        │                            │            │
│  ┌─────────────────────┴────────────────────────────┴────────┐  │
│  │              BORDER / EDGE (Internet, DCI, Cloud)         │  │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐      │  │
│  │  │ Internet │ │  DCI     │ │ Cloud GW │ │ Partner  │      │  │
│  │  │  Edge    │ │  Router  │ │  (AWS/AZ)│ │  Link    │      │  │
│  │  │  BGP     │ │  BGP/MPLS│ │  BGP     │ │  BGP     │      │  │
│  │  └──────────┘ └──────────┘ └──────────┘ └──────────┘      │  │
│  └────────────────────────────────────────────────────────────┘  │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Diagram Standards
| Standard | Purpose | Tools |
|----------|---------|-------|
| **Cisco Icons** | Network equipment symbols | Draw.io, Visio, Lucidchart |
| **AWS/GCP/Azure Icons** | Cloud architecture | Cloud provider libraries |
| **UML Deployment** | Software/hardware mapping | PlantUML, Mermaid |
| **ArchiMate** | Enterprise architecture | Archi, Sparx EA |
| **Custom** | Organization-specific | Draw.io stencils |

### 2. IP Address Management (IPAM)

#### Hierarchical IPAM Structure
```
┌─────────────────────────────────────────────────────────────┐
│              IPAM HIERARCHY EXAMPLE                          │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  10.0.0.0/8 (Organization)                                  │
│  ├── 10.0.0.0/12  →  Site: DC-EAST (10.0-15.x.x)          │
│  │   ├── 10.0.0.0/16   →  Pod: POD-01                      │
│  │   │   ├── 10.0.0.0/20    →  VRF: PROD                   │
│  │   │   │   ├── 10.0.0.0/24    →  VLAN 10: Web Tier      │
│  │   │   │   ├── 10.0.1.0/24    →  VLAN 11: App Tier      │
│  │   │   │   ├── 10.0.2.0/24    →  VLAN 12: DB Tier       │
│  │   │   │   └── 10.0.15.0/24   →  Loopbacks /32          │
│  │   │   ├── 10.0.16.0/20   →  VRF: DEV                    │
│  │   │   ├── 10.0.32.0/20   →  VRF: MGMT                   │
│  │   │   └── 10.0.48.0/20   →  VRF: STORAGE                │
│  │   ├── 10.1.0.0/16   →  Pod: POD-02                      │
│  │   └── 10.255.0.0/16 →  Interconnect / Loopbacks        │
│  ├── 10.16.0.0/12  →  Site: DC-WEST                       │
│  ├── 10.32.0.0/12  →  Site: CLOUD-AWS                     │
│  └── 10.48.0.0/12  →  Site: CLOUD-AZURE                   │
│                                                              │
│  RESERVATIONS:                                               │
│  • .1: Gateway (SVI/VRF)                                    │
│  • .2-.9: Network infrastructure (switches, routers)       │
│  • .10-.19: Load balancers, firewalls                       │
│  • .20-.250: Servers (DHCP pool)                           │
│  • .251-.254: Reserved / VIPs                               │
│  • .255: Broadcast                                           │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### IPAM Data Model (NetBox)
```
┌─────────────────────────────────────────────────────────────┐
│              NETBOX IPAM MODEL                               │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  VRF (Virtual Routing and Forwarding)                       │
│  ├── Name: PROD, DEV, MGMT, STORAGE                         │
│  ├── RD: 65001:100 (Route Distinguisher)                    │
│  ├── Import/Export Targets (RT)                             │
│  └── Description                                            │
│                                                              │
│  Prefix (Subnet)                                            │
│  ├── Prefix: 10.0.0.0/24                                    │
│  ├── VRF: PROD                                              │
│  ├── Site: DC-EAST                                          │
│   ├── VLAN: 10 (Web)                                        │
│  ├── Role: production                                       │
│  ├── Status: active                                         │
│  ├── Is Pool: true (DHCP)                                   │
│  └── Description                                            │
│                                                              │
│  IP Address                                                  │
│  ├── Address: 10.0.0.10/24                                  │
│  ├── VRF: PROD                                              │
│  ├── Assigned Object: Interface (server01/eth0)            │
│  ├── Role: primary / secondary / vrrp / anycast             │
│  ├── Status: active / reserved / dhcp                       │
│  ├── DNS Name: web01.prod.example.com                       │
│  └── Description                                            │
│                                                              │
│  VLAN                                                        │
│  ├── VID: 10                                                │
│  ├── Name: WEB_PROD                                         │
│  ├── Site: DC-EAST                                          │
│  ├── Group: Production                                      │
│  ├── Status: Active                                         │
│  └── Description                                            │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### 3. NetBox / Nautobot as Source of Truth

#### NetBox Data Model Overview
```
┌─────────────────────────────────────────────────────────────┐
│              NETBOX CORE MODELS                              │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  INFRASTRUCTURE                                             │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Region → Site → Location → Rack → Device           │    │
│  │       ↓                        ↓                    │    │
│  │    Building                  Device Type            │    │
│  │    Floor                     (Model)                │    │
│  │    Room                      Manufacturer           │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  DEVICES                                                    │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Device                                              │    │
│  │  ├── Device Role: leaf, spine, firewall, server    │    │
│  │  ├── Device Type: NVIDIA SN2100, Cisco 93180YC-FX  │    │
│  │  ├── Platform: sonic, nxos, eos, linux             │    │
│  │  ├── Position: U40-U41 (rack units)                │    │
│  │  ├── Face: front / rear                            │    │
│  │  ├── Primary IP: 10.0.0.1/32                       │    │
│  │  ├── Tags: production, dc-east, pod-01             │    │
│  │  └── Custom Fields: owner, cost_center, warranty   │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  INTERFACES & CONNECTIONS                                   │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Interface                                           │    │
│  │  ├── Name: Ethernet1, eth0, swp1                   │    │
│  │  ├── Type: 1000base-t, 25gbase-x-sfp28, virtual    │    │
│  │  ├── Enabled: true/false                           │    │
│  │  ├── Mode: access / tagged / tagged-all / LAG      │    │
│  │  ├── Untagged VLAN / Tagged VLANs                  │    │
│  │  ├── Connected Endpoint: Interface / CircuitTerm   │    │
│  │  ├── Cable: Cable object (color, length, type)     │    │
│  │  └── IP Addresses (assigned)                       │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  CABLES                                                     │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Cable                                               │    │
│  │  ├── Termination A: Interface A                    │    │
│  │  ├── Termination B: Interface B                    │    │
│  │  ├── Type: cat6a, om4, os2, dac-100g, aoc-25g      │    │
│  │  ├── Color: blue, yellow, orange, aqua, violet     │    │
│  │  ├── Length: 3.5m                                  │    │
│  │  ├── Length Unit: m                                │    │
│  │  ├── Label: DC1-03-TR01-R42-P24                    │    │
│  │  └── Status: connected / planned / decommissioning │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### NetBox Automation (API)
```python
#!/usr/bin/env python3
"""
NetBox Automation Examples
"""
import pynetbox
import os

nb = pynetbox.api(
    url=os.getenv('NETBOX_URL', 'https://netbox.example.com'),
    token=os.getenv('NETBOX_TOKEN')
)

# 1. Create a new site with rack
site = nb.dcim.sites.create(
    name="DC-EAST-02",
    slug="dc-east-02",
    region={"name": "US-EAST"},
    physical_address="123 Data Center Dr, Ashburn, VA",
    latitude=39.0438,
    longitude=-77.4874
)

rack = nb.dcim.racks.create(
    name="R42",
    site={"name": "DC-EAST-02"},
    u_height=42,
    outer_width=19,
    outer_depth=42
)

# 2. Add a leaf switch
device_type = nb.dcim.device_types.get(model="SN2100")
device_role = nb.dcim.device_roles.get(slug="leaf-switch")
platform = nb.dcim.platforms.get(slug="sonic")

leaf = nb.dcim.devices.create(
    name="leaf-pod01-01",
    device_type={"id": device_type.id},
    device_role={"id": device_role.id},
    platform={"id": platform.id},
    site={"name": "DC-EAST-02"},
    rack={"name": "R42"},
    position=40,
    face="front",
    primary_ip4="10.0.0.1/32",
    tags=["production", "pod-01"]
)

# 3. Create interfaces
for i in range(1, 57):
    nb.dcim.interfaces.create(
        device={"name": "leaf-pod01-01"},
        name=f"Ethernet{i}",
        type="25gbase-x-sfp28" if i <= 48 else "100gbase-x-qsfp28",
        enabled=True
    )

# 4. Create VLANs and prefixes
vlan = nb.ipam.vlans.create(
    vid=10,
    name="WEB_PROD",
    site={"name": "DC-EAST-02"},
    group={"name": "Production"},
    status="active"
)

prefix = nb.ipam.prefixes.create(
    prefix="10.0.0.0/24",
    vrf={"name": "PROD"},
    vlan={"vid": 10},
    site={"name": "DC-EAST-02"},
    role={"name": "production"},
    status="active",
    is_pool=True,
    description="Web Tier - Pod 01"
)

# 5. Cable connections
# Cable leaf to spine
cable = nb.dcim.cables.create(
    termination_a_type="dcim.interface",
    termination_a_id=leaf_interface.id,
    termination_b_type="dcim.interface",
    termination_b_id=spine_interface.id,
    type="om4",
    color="aqua",
    length=15,
    length_unit="m",
    label="DC-EAST-02-R42-P49-to-Spine1-P1",
    status="connected"
)

print(f"Created: {leaf.name}, VLAN {vlan.vid}, Prefix {prefix.prefix}")
```

### 4. Automated Documentation Generation

#### From Live Network (Network Discovery)
```
┌─────────────────────────────────────────────────────────────┐
│              NETWORK DISCOVERY → NETBOX                      │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  DISCOVERY SOURCES:                                         │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • SNMP: LLDP neighbors, interface descriptions    │    │
│  │  • NETCONF/gNMI: YANG models, structured data      │    │
│  │  • API: Vendor APIs (Meraki, Meraki, Cisco DNA)    │    │
│  │  • Config parsing: Ansible, NAPALM, Nornir         │    │
│  │  • BGP: RIB/FIB, peer sessions                     │    │
│  │  • ARP/NDP: IP-to-MAC mappings                     │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  RECONCILIATION WORKFLOW:                                   │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  1. Discover → Normalize → Compare with NetBox     │    │
│  │  2. Identify: New, Changed, Missing, Unexpected    │    │
│  │  3. Present diff for approval                       │    │
│  │  4. Auto-apply (safe changes) / Manual review      │    │
│  │  5. Audit trail                                     │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  TOOLS:                                                     │
│  • Nautobot + Nautobot Device Onboarding                   │
│  • NetBox + netbox-plugin-onboarding                       │
│  • Nornir + nornir-netbox                                  │
│  • Ansible + netbox.netbox collection                      │
│  • Suzieq (network observability)                          │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Diagram Generation (Mermaid/Draw.io)
```mermaid
%% Mermaid L3 Topology Diagram (Auto-generated from NetBox)
graph TB
    subgraph SPINE["Spine Layer (AS 65001)"]
        SPINE1[Spine-1<br/>10.255.0.1]
        SPINE2[Spine-2<br/>10.255.0.2]
        SPINE3[Spine-3<br/>10.255.0.3]
        SPINE4[Spine-4<br/>10.255.0.4]
    end
    
    subgraph POD1["Pod 1 - DC-EAST"]
        LEAF1A[Leaf-1A<br/>10.0.0.1]
        LEAF1B[Leaf-1B<br/>10.0.0.2]
    end
    
    subgraph POD2["Pod 2 - DC-EAST"]
        LEAF2A[Leaf-2A<br/>10.1.0.1]
        LEAF2B[Leaf-2B<br/>10.1.0.2]
    end
    
    subgraph EDGE["Edge/Border"]
        EDGE1[Border-1<br/>10.255.1.1]
        EDGE2[Border-2<br/>10.255.1.2]
    end
    
    %% Spine-Leaf connections (ECMP)
    SPINE1 --- LEAF1A
    SPINE1 --- LEAF1B
    SPINE1 --- LEAF2A
    SPINE1 --- LEAF2B
    SPINE2 --- LEAF1A
    SPINE2 --- LEAF1B
    SPINE2 --- LEAF2A
    SPINE2 --- LEAF2B
    SPINE3 --- LEAF1A
    SPINE3 --- LEAF1B
    SPINE3 --- LEAF2A
    SPINE3 --- LEAF2B
    SPINE4 --- LEAF1A
    SPINE4 --- LEAF1B
    SPINE4 --- LEAF2A
    SPINE4 --- LEAF2B
    
    %% MLAG pairs
    LEAF1A -. MLAG .- LEAF1B
    LEAF2A -. MLAG .- LEAF2B
    
    %% Edge connections
    SPINE1 --- EDGE1
    SPINE2 --- EDGE1
    SPINE3 --- EDGE2
    SPINE4 --- EDGE2
```

```python
# Python: Generate Mermaid from NetBox
def generate_mermaid_topology(nb):
    """Generate Mermaid diagram from NetBox data"""
    
    # Query spine and leaf devices
    spines = nb.dcim.devices.filter(role="spine-switch", status="active")
    leaves = nb.dcim.devices.filter(role="leaf-switch", status="active")
    
    mermaid = ["graph TB"]
    mermaid.append("    subgraph SPINE[\"Spine Layer\"]")
    for spine in spines:
        mgmt_ip = str(spine.primary_ip4).split('/')[0] if spine.primary_ip4 else "N/A"
        mermaid.append(f'        {spine.name.replace("-", "")}[{spine.name}<br/>{mgmt_ip}]')
    mermaid.append("    end")
    
    # Group leaves by pod/site
    pods = {}
    for leaf in leaves:
        pod = leaf.tags.filter(name__startswith="pod-").first()
        pod_name = pod.name if pod else "unknown"
        if pod_name not in pods:
            pods[pod_name] = []
        pods[pod_name].append(leaf)
    
    for pod_name, pod_leaves in pods.items():
        mermaid.append(f'    subgraph {pod_name.upper().replace("-", "")}["{pod_name}"]')
        for leaf in pod_leaves:
            mgmt_ip = str(leaf.primary_ip4).split('/')[0] if leaf.primary_ip4 else "N/A"
            mermaid.append(f'        {leaf.name.replace("-", "")}[{leaf.name}<br/>{mgmt_ip}]')
        mermaid.append("    end")
        
        # MLAG edges
        if len(pod_leaves) == 2:
            mermaid.append(f'        {pod_leaves[0].name.replace("-", "")} -. MLAG .- {pod_leaves[1].name.replace("-", "")}')
    
    # Spine-Leaf connections (from cables)
    for spine in spines:
        for leaf in leaves:
            # Check if cable exists
            cables = nb.dcim.cables.filter(
                termination_a_device_id=spine.id,
                termination_b_device_id=leaf.id
            )
            if cables:
                mermaid.append(f'    {spine.name.replace("-", "")} --- {leaf.name.replace("-", "")}')
    
    return "\n".join(mermaid)
```

### 5. GitOps for Network Documentation

#### Workflow
```
┌─────────────────────────────────────────────────────────────┐
│              GITOPS DOCUMENTATION WORKFLOW                   │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  REPOSITORY STRUCTURE:                                      │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  netbox-data/                                       │    │
│  │  ├── sites/                                         │    │
│  │  │   ├── dc-east-01.yml                            │    │
│  │  │   └── dc-west-01.yml                            │    │
│  │  ├── devices/                                       │    │
│  │  │   ├── leaf-pod01-01.yml                         │    │
│  │  │   └── spine-01.yml                              │    │
│  │  ├── vlans/                                         │    │
│  │  │   ├── production.yml                           │    │
│  │  │   └── development.yml                          │    │
│  │  ├── prefixes/                                     │    │
│  │  │   ├── 10.0.0.0-16.yml                          │    │
│  │  │   └── 10.1.0.0-16.yml                          │    │
│  │  ├── cables/                                       │    │
│  │  │   ├── pod01-leaf-to-spine.yml                  │    │
│  │  │   └── pod02-leaf-to-spine.yml                  │    │
│  │  └── diagrams/                                     │    │
│  │      ├── l3-topology.mmd                          │    │
│  │      └── rack-elevations/                         │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  PIPELINE:                                                  │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  1. PR opened: Add new VLAN, device, cable         │    │
│  │  2. CI: Validate YAML schema (netbox-cli validate) │    │
│  │  3. CI: Dry-run (netbox-cli diff)                  │    │
│  │  4. Review: Network team approves                  │    │
│  │  5. Merge: Auto-sync to NetBox (webhook or cron)   │    │
│  │  6. Post-sync: Generate diagrams, update docs      │    │
│  │  7. Deploy: Push diagrams to wiki/Confluence       │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  TOOLS:                                                     │
│  • netbox-cli: Validate, diff, sync                        │
│  • netbox-docker: Local development                        │
│  • GitHub Actions / GitLab CI / Jenkins                    │
│  • Renovate/Dependabot: Keep NetBox version updated        │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### CI Pipeline Example (GitHub Actions)
```yaml
# .github/workflows/netbox-sync.yml
name: NetBox Sync

on:
  push:
    branches: [main]
    paths:
      - 'netbox-data/**'
  pull_request:
    paths:
      - 'netbox-data/**'

jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      
      - name: Install netbox-cli
        run: pip install netbox-cli pynetbox
      
      - name: Validate YAML syntax
        run: |
          find netbox-data -name "*.yml" -exec python -c "
          import yaml, sys
          yaml.safe_load(open(sys.argv[1]))
          " {} \;
      
      - name: Validate against NetBox schema
        env:
          NETBOX_URL: ${{ secrets.NETBOX_URL }}
          NETBOX_TOKEN: ${{ secrets.NETBOX_TOKEN }}
        run: |
          netbox-cli validate netbox-data/
      
      - name: Dry-run diff
        env:
          NETBOX_URL: ${{ secrets.NETBOX_URL }}
          NETBOX_TOKEN: ${{ secrets.NETBOX_TOKEN }}
        run: |
          netbox-cli diff netbox-data/ --output json > diff.json
          cat diff.json
      
      - name: Comment PR with diff
        if: github.event_name == 'pull_request'
        uses: actions/github-script@v6
        with:
          script: |
            const fs = require('fs');
            const diff = JSON.parse(fs.readFileSync('diff.json'));
            let body = '## NetBox Sync Diff\n\n';
            if (diff.create.length || diff.update.length || diff.delete.length) {
              body += `| Action | Count |\n|--------|-------|\n`;
              body += `| Create | ${diff.create.length} |\n`;
              body += `| Update | ${diff.update.length} |\n`;
              body += `| Delete | ${diff.delete.length} |\n`;
            } else {
              body += 'No changes detected.';
            }
            github.rest.issues.createComment({
              issue_number: context.issue.number,
              owner: context.repo.owner,
              repo: context.repo.repo,
              body: body
            });

  sync:
    needs: validate
    if: github.ref == 'refs/heads/main' && github.event_name == 'push'
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Sync to NetBox
        env:
          NETBOX_URL: ${{ secrets.NETBOX_URL }}
          NETBOX_TOKEN: ${{ secrets.NETBOX_TOKEN }}
        run: |
          netbox-cli sync netbox-data/ --confirm
      
      - name: Generate diagrams
        run: |
          python scripts/generate_diagrams.py
      
      - name: Commit diagrams
        run: |
          git config user.name "github-actions"
          git config user.email "actions@github.com"
          git add diagrams/
          git commit -m "docs: Update generated diagrams [skip ci]" || exit 0
          git push
```

## 🧪 Practical Exercises

### Lab 1: NetBox Setup (Docker)
```bash
# Quick NetBox deployment
docker run -d --name netbox \
  -p 8000:8000 \
  -e SUPERUSER_NAME=admin \
  -e SUPERUSER_EMAIL=admin@example.com \
  -e SUPERUSER_PASSWORD=admin123 \
  -e ALLOWED_HOSTS="*" \
  netboxcommunity/netbox:latest

# Access: http://localhost:8000
# Default login: admin / admin123

# With PostgreSQL and Redis (production-like)
docker-compose up -d
# Use official netbox-docker repo
git clone https://github.com/netbox-community/netbox-docker
cd netbox-docker
docker-compose up -d
```

### Lab 2: NetBox Data Entry (CLI)
```bash
# Install netbox-cli
pip install netbox-cli

# Configure
export NETBOX_URL=https://netbox.example.com
export NETBOX_TOKEN=your-api-token

# Create site
netbox-cli create site --name "DC-EAST-01" --slug "dc-east-01" --region "US-EAST"

# Create rack
netbox-cli create rack --name "R42" --site "DC-EAST-01" --u-height 42

# Create device type (if not exists)
netbox-cli create device-type --manufacturer "NVIDIA" --model "SN2100" --slug "sn2100" --u-height 1

# Create device role
netbox-cli create device-role --name "Leaf Switch" --slug "leaf-switch" --color "00ff00"

# Create device
netbox-cli create device \
  --name "leaf-pod01-01" \
  --device-type "SN2100" \
  --device-role "Leaf Switch" \
  --site "DC-EAST-01" \
  --rack "R42" \
  --position 40 \
  --face front \
  --primary-ip "10.0.0.1/32" \
  --platform "sonic" \
  --tags "production,pod-01"

# Create interfaces (batch)
for i in {1..56}; do
  speed="25gbase-x-sfp28"
  if [ $i -gt 48 ]; then speed="100gbase-x-qsfp28"; fi
  netbox-cli create interface \
    --device "leaf-pod01-01" \
    --name "Ethernet$i" \
    --type "$speed"
done
```

### Lab 3: Cable Management
```bash
# Create cable between leaf and spine
netbox-cli create cable \
  --termination-a "dcim.interface" --termination-a-id 123 \
  --termination-b "dcim.interface" --termination-b-id 456 \
  --type "om4" \
  --color "aqua" \
  --length 15 --length-unit "m" \
  --label "DC-EAST-01-R42-P49-to-Spine1-P1" \
  --status "connected"

# Trace path
netbox-cli cable-trace --device "leaf-pod01-01" --interface "Ethernet49"

# Cable report
netbox-cli report cables --site "DC-EAST-01" --format csv > cables.csv
```

### Lab 4: Diagram Generation Script
```python
#!/usr/bin/env python3
"""
Generate network diagrams from NetBox
Outputs: Mermaid (.mmd), Draw.io (.drawio), GraphViz (.dot)
"""
import pynetbox
import os
from collections import defaultdict

nb = pynetbox.api(
    url=os.getenv('NETBOX_URL'),
    token=os.getenv('NETBOX_TOKEN')
)

def generate_l3_topology():
    """Generate L3 topology diagram in Mermaid format"""
    
    # Get all active spine/leaf devices
    spines = list(nb.dcim.devices.filter(role="spine-switch", status="active"))
    leaves = list(nb.dcim.devices.filter(role="leaf-switch", status="active"))
    
    mermaid = ["graph TB"]
    
    # Spine subgraph
    mermaid.append("    subgraph SPINE[\"Spine Layer (AS 65001)\"]")
    for spine in spines:
        ip = str(spine.primary_ip4).split('/')[0] if spine.primary_ip4 else "N/A"
        mermaid.append(f'        S_{spine.name.replace("-", "_")}["{spine.name}<br/>{ip}"]')
    mermaid.append("    end")
    
    # Group leaves by pod
    pods = defaultdict(list)
    for leaf in leaves:
        pod_tag = next((t for t in leaf.tags if t.name.startswith("pod-")), None)
        pod_name = pod_tag.name if pod_tag else "unknown"
        pods[pod_name].append(leaf)
    
    for pod_name, pod_leaves in sorted(pods.items()):
        mermaid.append(f'    subgraph {pod_name.upper().replace("-", "_")}["{pod_name}"]')
        for leaf in pod_leaves:
            ip = str(leaf.primary_ip4).split('/')[0] if leaf.primary_ip4 else "N/A"
            mermaid.append(f'        L_{leaf.name.replace("-", "_")}["{leaf.name}<br/>{ip}"]')
        mermaid.append("    end")
        
        # MLAG
        if len(pod_leaves) == 2:
            mermaid.append(f'        L_{pod_leaves[0].name.replace("-", "_")} -. MLAG .- L_{pod_leaves[1].name.replace("-", "_")}')
    
    # Connections from cables
    for spine in spines:
        spine_interfaces = nb.dcim.interfaces.filter(device_id=spine.id)
        for spine_iface in spine_interfaces:
            if spine_iface.connected_endpoint:
                remote = spine_iface.connected_endpoint
                if hasattr(remote, 'device') and remote.device:
                    remote_device = remote.device
                    if remote_device.device_role and remote_device.device_role.slug == "leaf-switch":
                        mermaid.append(f'    S_{spine.name.replace("-", "_")} --- L_{remote_device.name.replace("-", "_")}')
    
    return "\n".join(mermaid)

def generate_rack_elevation(site_name, rack_name):
    """Generate rack elevation diagram"""
    rack = nb.dcim.racks.get(name=rack_name, site__name=site_name)
    devices = nb.dcim.devices.filter(rack_id=rack.id)
    
    # Build elevation map
    elevation = {}
    for device in devices:
        if device.position and device.face:
            for u in range(device.position, device.position + (device.device_type.u_height or 1)):
                elevation[u] = {
                    'name': device.name,
                    'face': device.face,
                    'type': device.device_type.model,
                    'height': device.device_type.u_height
                }
    
    # Generate text diagram
    lines = [f"Rack Elevation: {rack.name} ({rack.site.name})"]
    lines.append("=" * 50)
    for u in range(rack.u_height, 0, -1):
        if u in elevation:
            d = elevation[u]
            face_marker = "F" if d['face'] == "front" else "R"
            lines.append(f"U{u:2d} │ {face_marker} │ {d['name']:<30} ({d['type']})")
        else:
            lines.append(f"U{u:2d} │   │ [EMPTY]")
    
    return "\n".join(lines)

# Generate and save
os.makedirs("diagrams", exist_ok=True)

with open("diagrams/l3-topology.mmd", "w") as f:
    f.write(generate_l3_topology())

with open("diagrams/rack-DC-EAST-01-R42.txt", "w") as f:
    f.write(generate_rack_elevation("DC-EAST-01", "R42"))

print("Diagrams generated in diagrams/")
```

## 🔄 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [← Out-of-Band Management](../09-out-of-band-management/README.md) | [Module 11 Overview](../README.md) | — (End of Module 11) |

*Last Updated: 2024 | Module 11: Network Devices & Infrastructure*

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Management (Module 13)](../13-network-management-and-troubleshooting/README.md) | Management | NetBox/Nautobot |
| [Data Link Layer (Module 04)](../04-data-link-layer/README.md) | Lldp | LLDP discovery |


<div align="center">
**[⬆ Back to Top](#1-create-a-new-site-with-rack)** | **[📖 Module Index](../README.md)** | **[← Previous](../09-out-of-band-management/README.md)** | **[Next →](../12-network-performance/README.md)**
</div>
