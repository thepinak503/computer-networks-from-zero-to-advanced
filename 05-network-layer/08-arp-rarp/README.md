[Home](../../README.md) > [Module 05](../README.md) > ARP & RARP

# ARP & RARP

**ARP (Address Resolution Protocol)** maps IPv4 addresses to MAC addresses on the same broadcast domain. **RARP (Reverse ARP)** did the opposite (obsolete, replaced by BOOTP/DHCP).

## ARP Operation

### Problem
```
Host A (192.168.1.5) wants to send to Host B (192.168.1.10)
Host A knows: Destination IP = 192.168.1.10
Host A needs: Destination MAC = ?
```

### Solution: ARP Request/Reply

```
Host A                                    Host B
  │                                          │
  ├──── ARP Request (broadcast) ───────────▶│
  │  "Who has 192.168.1.10? Tell 192.168.1.5"│
  │                                          │
  │◀─── ARP Reply (unicast) ────────────────┤
  │  "192.168.1.10 is at aa:bb:cc:dd:ee:ff"  │
  │                                          │
```

## ARP Packet Format (Ethernet/IPv4)

```
Ethernet Header:
┌──────────────┬──────────────┬──────┐
│ Dest MAC     │ Src MAC      │ Type │
│ ff:ff:ff:ff: │ aa:bb:cc:    │ 0x0806│
│ ff:ff        │ dd:ee:ff     │ (ARP) │
└──────────────┴──────────────┴──────┘

ARP Payload (28 bytes):
┌──────────┬──────────┬────┬────┬──────────┬──────────┬──────────┬──────────┐
│ Hardware │ Protocol │ HLEN│ PLEN│ Opcode   │ Sender   │ Sender   │ Target   │
│ Type     │ Type     │     │     │          │ HW Addr  │ Prot Addr│ HW Addr  │
├──────────┼──────────┼────┼────┼──────────┼──────────┼──────────┼──────────┤
│ 1 (Eth)  │ 0x0800   │ 6  │ 4  │ 1=Req    │ 6 bytes  │ 4 bytes  │ 6 bytes  │
│          │ (IPv4)   │    │    │ 2=Reply  │          │          │ (0 for   │
│          │          │    │    │          │          │          │  request)│
├──────────┼──────────┼────┼────┼──────────┼──────────┼──────────┼──────────┤
│          │          │    │    │          │          │          │ Target   │
│          │          │    │    │          │          │          │ Prot Addr│
│          │          │    │    │          │          │          │ 4 bytes  │
└──────────┴──────────┴────┴────┴──────────┴──────────┴──────────┴──────────┘
```

| Field | Value | Meaning |
|-------|-------|---------|
| Hardware Type | 1 | Ethernet |
| Protocol Type | 0x0800 | IPv4 |
| Hardware Size | 6 | MAC address bytes |
| Protocol Size | 4 | IPv4 address bytes |
| Opcode | 1 | Request |
| | 2 | Reply |
| | 3 | RARP Request (obsolete) |
| | 4 | RARP Reply (obsolete) |

## ARP Cache (ARP Table)

Each host maintains a cache: **IP → MAC** mappings.

```
$ arp -n
Address         HWtype  HWaddress       Flags Mask  Iface
192.168.1.1     ether   aa:bb:cc:dd:ee:01 C         eth0
192.168.1.10    ether   aa:bb:cc:dd:ee:ff C         eth0
192.168.1.100   ether   11:22:33:44:55:66 C         eth0
```

| Entry Type | TTL | Source |
|------------|-----|--------|
| **Dynamic** | ~30–60 sec (configurable) | ARP Reply |
| **Static** | Permanent | Manual (`arp -s`) |
| **Incomplete** | Few seconds | Waiting for reply |

### Cache States (Linux)

| State | Meaning |
|-------|---------|
| `REACHABLE` | Recently confirmed working |
| `STALE` | Expired, will re-verify on next use |
| `DELAY` | Waiting before probing |
| `PROBE` | Actively sending ARP requests |
| `FAILED` | No reply after max probes |
| `NOARP` | No ARP needed (ptp, loopback) |
| `PERMANENT` | Static entry |

## ARP Process Flow

```mermaid
flowchart TD
    A[Need to send IP packet] --> B{Destination IP\nin same subnet?}
    B -- No --> C[Send to default gateway]
    B -- Yes --> D{ARP cache\nhas entry?}
    D -- Yes, REACHABLE --> E[Use cached MAC]
    D -- Yes, STALE --> F[Send packet, start\nbackground revalidation]
    D -- No / INCOMPLETE --> G[Queue packet\nSend ARP Request]
    G --> H{ARP Reply received?}
    H -- Yes --> I[Update cache\nTransmit queued packets]
    H -- No (timeout) --> J[ICMP Host Unreachable\nDrop queued packets]
```

## Gratuitous ARP

**Unsolicited ARP Reply** (target IP = sender IP):
- **Opcode = 2 (Reply)**
- **Target MAC = 00:00:00:00:00:00** (or sender MAC)
- **Target IP = Sender IP**

**Purposes:**
1. **Duplicate IP detection** — If reply received, conflict!
2. **Cache update** — Announce MAC change (failover, VM migration)
3. **Pre-populate** peers' caches

```
Host A (192.168.1.5, MAC aa:bb:cc:dd:ee:ff)
  │
  ├──── Gratuitous ARP ────▶ (broadcast)
  │  "192.168.1.5 is at aa:bb:cc:dd:ee:ff"
  │
  ▼ Other hosts update cache
```

## Proxy ARP

Router answers ARP requests for hosts on **other networks**:

```
Host A (192.168.1.5/24) wants 10.0.0.10
  │
  ├──── ARP Request ────▶
  │ "Who has 10.0.0.10?"
  │
  ▼ Router (proxy ARP enabled)
    ├──── ARP Reply ────▶
    │ "10.0.0.10 is at router_MAC"
    │
    ▼ Host A sends to router, router forwards
```

> **Security risk**: Can enable traffic interception. Usually disabled.

## ARP Spoofing / Poisoning

**Attack**: Send forged ARP Replies to associate attacker MAC with victim IP.

```
Attacker sends to Victim:
  "Gateway (192.168.1.1) is at ATTACKER_MAC"

Attacker sends to Gateway:
  "Victim (192.168.1.10) is at ATTACKER_MAC"

Result: MITM — all traffic flows through attacker
```

### Defenses

| Defense | Mechanism |
|---------|-----------|
| **Static ARP** | `arp -s` critical entries |
| **Dynamic ARP Inspection (DAI)** | Switch validates ARP vs DHCP snooping DB |
| **Port Security** | Limit MACs per port |
| **ARPwatch / arpalert** | Monitor for MAC/IP changes |
| **IPv6 (NDP + SEND)** | Cryptographic address ownership |

## RARP (Reverse ARP) — Obsolete

- **Purpose**: Diskless workstations discover their IP from MAC
- **Opcode 3/4**
- **Replaced by**: BOOTP → DHCP
- **No longer used**

## Related Topics

- [Module 04: Data Link Layer](../04-data-link-layer/README.md) — Ethernet, MAC addressing
- [DHCPv4/DHCPv6](12-dhcpv4-dhcpv6/README.md) — Replaced RARP, provides IP + more
- [Module 14: Cloud Networking](../14-virtualization-and-cloud-networking/README.md) — Linux bridge ARP, VXLAN ARP proxy
- [IPv6 NDP](11-icmpv6-ndp/README.md) — Neighbor Discovery replaces ARP
- [Module 13: Troubleshooting](../13-network-management-and-troubleshooting/README.md) — `arp`, `arping`, cache analysis

---

**Previous:** [ICMPv4](07-icmpv4/README.md) | **Next:** [IPv6 Addressing](09-ipv6-addressing/README.md)