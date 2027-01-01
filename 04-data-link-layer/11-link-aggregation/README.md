[Home](../../README.md)
> [Module 04: Data Link Layer](../README.md)
> 11. Link Aggregation (LACP, 802.1AX)

[← Previous Topic](../10-spanning-tree-protocol/README.md)
[Module Index](../README.md)
[Next Topic →](../12-ppp-hdlc/README.md)

---

# 11. Link Aggregation (LACP, 802.1AX)

> **Combining multiple physical links into one logical link — Bandwidth, Redundancy, Load Balancing**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [10. Spanning Tree Protocol](../10-spanning-tree-protocol/README.md) | [Module 04: Data Link Layer](../README.md) | [12. PPP/HDLC](../12-ppp-hdlc/README.md) |

**Related Topics:**
- [08. Ethernet Switching](../08-ethernet-ieee-802-3/README.md) — Switch forwarding
- [10. STP](../10-spanning-tree-protocol/README.md) — LACP bundles seen as single link by STP
- [14. Data Center Ethernet](../14-data-center-ethernet/README.md) — MLAG, vPC (multi-chassis)
- [Module 11: Switch Architecture](../../11-switching/README.md) — Hash-based load balancing

---

## 🎯 Learning Objectives

- [ ] Explain why link aggregation is needed (bandwidth, redundancy, STP workaround)
- [ ] Compare Static (manual) vs Dynamic (LACP) aggregation
- [ ] Understand LACP state machine: Actor/Partner, States, PDUs
- [ ] Configure load balancing algorithms (hash fields)
- [ ] Understand Multi-Chassis Link Aggregation (MLAG, vPC, VSS, StackWise)
- [ ] Troubleshoot common LACP issues

---

## 🤔 Why Link Aggregation?

**Problems with Single Links**:
- **Bandwidth ceiling**: 10G, 25G, 100G max per physical port
- **No redundancy**: Link failure = downtime (STP convergence 50s / <1s)
- **STP blocks**: Parallel links = loop → STP blocks all but one

**Link Aggregation Solution**:
```
Physical:     [10G] [10G] [10G] [10G]
                    │
Logical:      ──────► [40G Aggregate] ──────►
                    │
            • Single MAC
            • Single STP instance
            • Load balanced across members
            • Automatic failover
```

---

## 📋 Static vs Dynamic (LACP)

| Feature | Static (Manual) | LACP (802.1AX) |
|---------|-----------------|----------------|
| **Configuration** | Manual on both ends | Negotiated |
| **Failover** | Link down only | Link down + LACP timeout |
| **Misconfig Detection** | None | Yes (PDU mismatch) |
| **Standby Links** | No | Yes (max-active) |
| **Standards** | Vendor proprietary | IEEE 802.1AX (formerly 802.3ad) |

> **Best Practice**: Always use **LACP** — detects miswiring, enables standby, standard.

---

## 🔄 LACP — Link Aggregation Control Protocol

### LACPDU Structure:
```
┌─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
│Subtype  │Version  │Actor    │Actor    │Actor    │Actor    │Actor    │
│0x01     │1        │Sys Pri  │Sys MAC  │Port Pri │Port Num │Port Key │
├─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
│Partner  │Partner  │Partner  │Partner  │Partner  │Collector│Terminat │
│Sys Pri  │Sys MAC  │Port Pri │Port Num │Port Key │Max Delay│or       │
└─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘
```

### Key Parameters:
| Parameter | Description |
|-----------|-------------|
| **System Priority** | Lower = better (default 32768) — Used for tie-breaking |
| **System MAC** | Switch MAC — Part of System ID |
| **Port Priority** | Lower = better (default 32768) — Used for standby selection |
| **Port Number** | Unique per port |
| **Port Key** | **Aggregation key** — Ports with same key can aggregate |
| **Activity** | Active (sends LACPDU) / Passive (waits for LACPDU) |
| **Timeout** | Short (1s) / Long (30s) — Detection speed |

### LACP State Machine (Per Port):

```
States (bit flags in LACPDU):
┌─────────────────────────────────────────────────────────────┐
│  ACTIVITY     │  TIMEOUT    │  AGGREGATION  │  SYNC         │
│  (Active)     │  (Short)    │  (Aggregatable)│  (In Sync)   │
├───────────────┼─────────────┼───────────────┼───────────────┤
│  COLLECTING   │  DISTRIBUTING│  DEFAULTED    │  EXPIRED      │
│  (Rx frames)  │  (Tx frames) │  (No partner) │  (Timeout)   │
└───────────────┴─────────────┴───────────────┴───────────────┘

Transition to OPERATIONAL (Collecting + Distributing):
1. Receive LACPDU from partner
2. Partner's info matches our config (key, aggregation)
3. Partner sends SYNC=1 (in sync)
4. Wait for WAIT_WHILE_TIMER (short timeout)
5. → COLLECTING=1, DISTRIBUTING=1 → OPERATIONAL
```

---

## ⚖️ Load Balancing (Distribution Algorithms)

**LACP does NOT specify load balancing** — Vendor implementation.

### Common Hash Fields:
| Algorithm | Fields Used | Use Case |
|-----------|-------------|----------|
| **src-dst-mac** | Src MAC, Dst MAC | Simple, L2 only |
| **src-dst-ip** | Src IP, Dst IP | Routed traffic |
| **src-dst-ip-port** | Src/Dst IP, Src/Dst Port | Best distribution (5-tuple) |
| **src-dst-ip-vlan** | Src/Dst IP + VLAN | Multi-tenant |
| **enhanced** | All above + flow label (IPv6) | Maximum entropy |

### Hash Properties:
```
Hash = f(packet_fields) % N_members

Desired:
- Deterministic (same flow → same link) — Prevents reordering
- Uniform distribution — Equal utilization
- Minimal disruption on member change — Consistent hashing
```

### Per-Flow vs Per-Packet:
| Mode | Description | Reordering Risk |
|------|-------------|-----------------|
| **Per-Flow** (Standard) | Hash per flow → single link | None |
| **Per-Packet** | Round-robin / packet spray | **High** — Avoid for TCP! |

---

## 🏗️ Multi-Chassis Link Aggregation (MLAG)

**Problem**: LACP requires single logical switch. How to aggregate across **two physical switches**?

```
          ┌─────────────┐
          │   SERVER    │
          │  (2×10G)    │
          └──────┬──────┘
                 │
       ┌─────────┼─────────┐
       ▼         ▼         ▼
  ┌────────┐ ┌────────┐ ┌────────┐
  │SWITCH A│ │SWITCH B│ │SWITCH C│
  └────┬───┘ └────┬───┘ └────┬───┘
       │          │          │
       └──────────┴──────────┘
            MLAG Peer Link
```

### Solutions:

| Vendor | Technology | Key Points |
|--------|------------|------------|
| **Arista** | **MLAG** | Dual-control plane, peer-link, dual-homed LAG |
| **Cisco Nexus** | **vPC** (Virtual Port Channel) | Peer-link, peer-keepalive, orphan ports |
| **Cisco Catalyst** | **VSS** (Virtual Switching System) | Single control plane, SSO |
| **Cisco Catalyst** | **StackWise** | Stack cables, single control plane |
| **Juniper** | **MC-LAG** (Multi-Chassis LAG) | ICCP, dual-active detection |
| **Standard** | **EVPN ESI** | Ethernet Segment Identifier — BGP-based |

### MLAG/vPC Key Components:
| Component | Purpose |
|-----------|---------|
| **Peer Link** | Sync MAC tables, forward orphan traffic, carry keepalives |
| **Peer Keepalive** | Separate link/management — Detect split-brain |
| **Dual-Homed LAG** | Same LAG ID on both switches, same System ID (vPC) / different (MLAG) |
| **Orphan Ports** | Single-homed ports — Must handle failover |

---

## 📊 LACP Configuration Examples

### Cisco IOS/NX-OS:
```cisco
! LACP Active on both sides (recommended)
interface range Gi1/0/1 - 4
 channel-group 1 mode active
 
! Load balancing
port-channel load-balance src-dst-ip-port

! vPC (Nexus)
vpc domain 10
 peer-keepalive destination 10.1.1.2 source 10.1.1.1
 peer-link
  interface Po100
   switchport mode trunk
   spanning-tree port type network
 vpc 10
  interface Po10
   vpc 10
```

### Arista EOS:
```arista
! MLAG
mlag configuration
 domain-id DC1
 local-interface Vlan4094
 peer-address 10.1.1.2
 peer-link Port-Channel 100
 
! MLAG Port-Channel
interface Port-Channel 10
 mlag 10
 
! Load balancing
port-channel load-balance src-dst-ip-port
```

### Linux (bonding):
```bash
# /etc/network/interfaces
auto bond0
iface bond0 inet static
    address 192.168.1.10/24
    bond-mode 4              # 802.3ad LACP
    bond-miimon 100          # Link monitoring (ms)
    bond-lacp-rate fast      # 1 second (slow=30s)
    bond-xmit-hash-policy layer3+4  # src-dst-ip-port
    bond-slaves eth1 eth2 eth3 eth4
```

---

## 🔧 Troubleshooting LACP

| Symptom | Cause | Fix |
|---------|-------|-----|
| **Port stuck in "Individual"** | LACP not negotiated | Check both sides: `mode active` |
| **Port suspended** | Partner key mismatch | Verify same VLANs, speed, duplex |
| **Uneven load** | Hash algorithm | Change to `src-dst-ip-port` |
| **Flapping** | Short timeout + flaky link | Use `lacp-rate slow` (30s) |
| **MLAG split-brain** | Peer-link down, keepalive down | Check peer-link, keepalive path |
| **Orphan port blackhole** | MLAG failover | Configure orphan port handling |

### Debug Commands:
```cisco
! Cisco
show lacp neighbor
show lacp sys-id
show port-channel summary
show port-channel load-balance
debug lacp all

! Arista
show lacp counters
show mlag
show mlag detail

! Linux
cat /proc/net/bonding/bond0
```

---

## 💡 Key Takeaways

| Concept | Insight |
|---------|---------|
| **LACP = Dynamic** | Always prefer over static — detects misconfig, enables standby |
| **Port Key** | Determines which ports can aggregate — auto from speed/duplex/VLAN |
| **System Priority** | Lower wins — Controls which switch becomes "active" in MLAG |
| **Load Balancing** | Hash-based, per-flow — `src-dst-ip-port` best for distribution |
| **MLAG/vPC** | Two switches, one logical LAG — Requires peer-link + keepalive |
| **EVPN ESI** | Standard multi-chassis — BGP-based, no proprietary peer-link |

---

---

## ✅ Self-Check

- [ ] Can explain difference between Static and LACP aggregation
- [ ] Understand LACPDU fields: Actor/Partner System ID, Port Key, State flags
- [ ] Know load balancing algorithms and when to use each
- [ ] Understand MLAG/vPC components: Peer-link, Keepalive, Dual-homed LAG
- [ ] Can troubleshoot: Individual state, Suspended, Uneven load, Split-brain

---

| Previous | Module Index | Next |
|----------|--------------|------|
| [10. Spanning Tree Protocol](../10-spanning-tree-protocol/README.md) | [Module 04: Data Link Layer](../README.md) | [12. PPP/HDLC](../12-ppp-hdlc/README.md) |

<div align="center">
**[⬆ Back to Top](#11-link-aggregation-lacp-8021ax)** | **[📖 Module Index](../README.md)** | **[← Previous](../10-spanning-tree-protocol/README.md)** | **[Next →](../12-ppp-hdlc/README.md)**
</div>
