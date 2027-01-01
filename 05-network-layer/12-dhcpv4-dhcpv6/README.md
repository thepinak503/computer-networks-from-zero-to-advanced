[Home](../../README.md) > [Module 05](../README.md) > DHCPv4 & DHCPv6

# DHCPv4 & DHCPv6

**DHCP (Dynamic Host Configuration Protocol)** automates IP address assignment and network configuration. DHCPv4 (RFC 2131) for IPv4, DHCPv6 (RFC 8415) for IPv6.

---

## DHCPv4

### DORA Process (4 Messages)

```
Client                                        Server
  │                                              │
  ├──── DHCPDISCOVER (broadcast) ──────────────▶│
  │  "I need an IP"                            │
  │                                              │
  │◀─── DHCPOFFER (broadcast/unicast) ─────────┤
  │  "Here's 192.168.1.100, lease 24h"         │
  │                                              │
  ├──── DHCPREQUEST (broadcast) ──────────────▶│
  │  "I'll take 192.168.1.100"                 │
  │                                              │
  │◀─── DHCPACK (broadcast/unicast) ───────────┤
  │  "Confirmed, your lease starts now"        │
  │                                              │
```

### Message Types

| Opcode | Name | Direction |
|--------|------|-----------|
| 1 | DHCPDISCOVER | Client → Server |
| 2 | DHCPOFFER | Server → Client |
| 3 | DHCPREQUEST | Client → Server |
| 4 | DHCPDECLINE | Client → Server |
| 5 | DHCPACK | Server → Client |
| 6 | DHCPNAK | Server → Client |
| 7 | DHCPRELEASE | Client → Server |
| 8 | DHCPINFORM | Client → Server |

### DHCPv4 Packet Format

```
┌────────────────────────────────────────────────────────────────────┐
│ op(1) │ htype(1) │ hlen(1) │ hops(1) │                              │
├────────────────────────────────────────────────────────────────────┤
│                    xid (Transaction ID, 4 bytes)                   │
├────────────────────────────────────────────────────────────────────┤
│ secs(2) │ flags(2) │                                          │
├────────────────────────────────────────────────────────────────────┤
│                    ciaddr (Client IP, 4 bytes)                     │
├────────────────────────────────────────────────────────────────────┤
│                    yiaddr (Your IP, 4 bytes)                       │
├────────────────────────────────────────────────────────────────────┤
│                    siaddr (Server IP, 4 bytes)                     │
├────────────────────────────────────────────────────────────────────┤
│                    giaddr (Relay Agent IP, 4 bytes)                │
├────────────────────────────────────────────────────────────────────┤
│                    chaddr (Client MAC, 16 bytes)                   │
├────────────────────────────────────────────────────────────────────┤
│                    sname (Server name, 64 bytes)                   │
├────────────────────────────────────────────────────────────────────┤
│                    file (Boot file, 128 bytes)                     │
├────────────────────────────────────────────────────────────────────┤
│                    options (variable, min 312 bytes)               │
└────────────────────────────────────────────────────────────────────┘
```

**Key fields:**
- **op**: 1=BOOTREQUEST, 2=BOOTREPLY
- **xid**: Random transaction ID (matches request/reply)
- **flags**: Bit 0 = Broadcast flag (1 = reply broadcast)
- **giaddr**: Relay agent IP (0 if no relay)
- **Options**: Start with **Magic Cookie** `99.130.83.99`

### Common DHCPv4 Options

| Code | Name | Description |
|------|------|-------------|
| 1 | Subnet Mask | Client's subnet mask |
| 3 | Router | Default gateway(s) |
| 6 | DNS Servers | Recursive resolvers |
| 15 | Domain Name | DNS suffix |
| 51 | Lease Time | Seconds (e.g., 86400 = 24h) |
| 53 | DHCP Message Type | 1–8 (see table above) |
| 54 | Server Identifier | Server IP |
| 58 | Renewal Time (T1) | Typically 50% of lease |
| 59 | Rebinding Time (T2) | Typically 87.5% of lease |
| 60 | Vendor Class Identifier | Client vendor string |
| 61 | Client Identifier | Unique client ID (often MAC) |
| 82 | Relay Agent Information | Circuit ID, Remote ID |
| 121 | Classless Static Route | Push static routes |

### Lease State Machine

```
INIT → SELECTING → REQUESTING → BOUND
                    ↑              │
                    │              ▼
                    │         RENEWING (at T1)
                    │              │
                    │              ▼
                    │         REBINDING (at T2)
                    │              │
                    └──────────────┘ (NAK or timeout)
```

| State | Timer | Action |
|-------|-------|--------|
| **SELECTING** | — | Wait for OFFER |
| **REQUESTING** | — | Sent REQUEST, wait for ACK |
| **BOUND** | Lease time | Normal operation |
| **RENEWING** | T1 (50%) | Unicast REQUEST to server |
| **REBINDING** | T2 (87.5%) | Broadcast REQUEST to any server |
| **EXPIRED** | Lease end | Release address, restart |

### DHCP Relay Agent (ip helper)

Forwards DHCP across subnets (broadcast → unicast to server).

```
Client (192.168.1.0/24)          Relay (192.168.1.1)          Server (10.0.0.10)
      │                               │                            │
      ├─ DISCOVER (bcast) ───────────▶│                            │
      │                               ├─ DISCOVER (unicast) ─────▶│
      │                               │                            │
      │                               │◀─ OFFER (unicast) ────────┤
      │                               │                            │
      │◀─ OFFER (bcast) ──────────────┤                            │
```

**Relay sets giaddr** = its interface IP facing client. Server uses giaddr to select scope.

---

## DHCPv6 (RFC 8415)

### Key Differences from DHCPv4

| Aspect | DHCPv4 | DHCPv6 |
|--------|--------|--------|
| Transport | UDP 67/68 | UDP 546/547 |
| Broadcast | Yes | **No** (uses multicast) |
| Client ID | MAC-based (Option 61) | **DUID** (mandatory) |
| Address config | Only method | **Complements SLAAC** |
| Options | TLV (1 byte code) | TLV (2 byte code) |
| Authentication | Weak (Option 90) | **Reconfigure Key** + **AUTH** |
| Prefix Delegation | No | **Yes (IA_PD)** |

### DHCPv6 Message Types

| Code | Name | Direction |
|------|------|-----------|
| 1 | SOLICIT | Client → Server/Relay |
| 2 | ADVERTISE | Server → Client |
| 3 | REQUEST | Client → Server |
| 4 | CONFIRM | Client → Server (validate) |
| 5 | RENEW | Client → Server |
| 6 | REBIND | Client → Server (any) |
| 7 | REPLY | Server → Client |
| 8 | RELEASE | Client → Server |
| 9 | DECLINE | Client → Server |
| 10 | RECONFIGURE | Server → Client |
| 11 | INFORMATION-REQUEST | Client → Server |
| 12 | RELAY-FORW | Relay → Server |
| 13 | RELAY-REPL | Server → Relay |

### DUID (DHCP Unique Identifier)

**Replaces MAC-based client ID.** Three types:

| Type | Name | Format |
|------|------|--------|
| 1 | **DUID-LLT** | Link-Layer + Time (MAC + timestamp) |
| 2 | **DUID-EN** | Enterprise Number + identifier |
| 3 | **DUID-LL** | Link-Layer (MAC only) |

```
DUID-LLT (most common):
┌──────────┬────────────┬──────────────────┬──────────┐
│ Type=1   │ Hardware   │ Time (sec since  │ Link-Layer │
│ (2 bytes)│ Type (2B)  │ 2000-01-01, 4B)  │ Address    │
└──────────┴────────────┴──────────────────┴──────────┘
```

**Stable across reboots/reinstalls** (stored in `/var/lib/dhcp/duid` or similar).

### Identity Association (IA)

DHCPv6 assigns addresses/prefixes via **IA containers**:

| IA Type | Code | Purpose |
|---------|------|---------|
| **IA_NA** | 3 | Non-temporary Address (stateful address) |
| **IA_TA** | 4 | Temporary Address (privacy) |
| **IA_PD** | 25 | **Prefix Delegation** (for routers) |

Each IA has **IAID** (4 bytes, chosen by client) + **T1/T2** timers.

### Solicit → Advertise → Request → Reply (SARR)

```
Client (fe80::1)                    Server (ff02::1:2) / Relay
    │                                    │
    ├─ SOLICIT (multicast) ────────────▶│
    │  IA_NA(IAID=1), DUID, options     │
    │                                    │
    │◀─ ADVERTISE (unicast) ────────────┤
    │  IA_NA(IAID=1), address, T1/T2    │
    │                                    │
    ├─ REQUEST (multicast) ────────────▶│
    │  IA_NA(IAID=1), same address      │
    │                                    │
    │◀─ REPLY (unicast) ────────────────┤
    │  IA_NA(IAID=1), confirmed         │
    │                                    │
```

**Rapid Commit** (Option 14): 2-message exchange (SOLICIT+REPLY) if both support.

### Prefix Delegation (IA_PD) — RFC 8415 §6.3

**Router requests prefix** for downstream network:

```
Client (Router)                      Server (ISP)
    │                                    │
    ├─ SOLICIT w/ IA_PD(IAID=1) ───────▶│
    │                                    │
    │◀─ ADVERTISE w/ IA_PD + /56 ───────┤
    │  2001:db8:1234:5600::/56           │
    │                                    │
    ├─ REQUEST w/ IA_PD ───────────────▶│
    │                                    │
    │◀─ REPLY confirmed ────────────────┤
    │                                    │
```

Router then sub-delegates `/64` from received `/56` to LAN interfaces.

### DHCPv6 Options (Selected)

| Code | Name | Description |
|------|------|-------------|
| 1 | Client ID | DUID |
| 2 | Server ID | DUID |
| 3 | IA_NA | Non-temp address |
| 4 | IA_TA | Temp address |
| 5 | IA_ADDR | Address in IA |
| 6 | Option Request | Client's desired options |
| 7 | Preference | Server preference (0–255) |
| 8 | Elapsed Time | Time since start |
| 9 | Relay Message | Encapsulated msg |
| 11 | Auth | Authentication |
| 12 | Unicast | Server unicast addr |
| 13 | Status Code | Success/failure |
| 14 | Rapid Commit | 2-message mode |
| 15 | User Class | Client class |
| 16 | Vendor Class | Vendor info |
| 17 | Vendor Options | Vendor-specific |
| 23 | DNS Servers | Recursive resolvers |
| 24 | Domain Search List | DNS suffixes |
| 25 | IA_PD | Prefix Delegation |
| 26 | IA_PREFIX | Prefix in IA_PD |
| 31 | NTP Servers | Time servers |
| 32 | SIP Servers | VoIP |

### DHCPv6 Relay Agent

Similar to v4 but uses **multicast**:

```
Client → Relay (ff02::1:2) → Server (unicast)
Server → Relay (unicast) → Client (unicast)
```

**Relay options**: Interface-ID (18), Remote-ID (37), etc.

---

## DHCPv4 vs DHCPv6 Comparison

| Feature | DHCPv4 | DHCPv6 |
|---------|--------|--------|
| **Address Assignment** | Primary method | Stateful (complements SLAAC) |
| **Stateless Config** | No | Information-Request (DNS, NTP) |
| **Prefix Delegation** | No | Yes (IA_PD) |
| **Client Identifier** | MAC (Option 61) | DUID (mandatory) |
| **Broadcast** | Yes | No (multicast ff02::1:2) |
| **Relay** | giaddr | Relay-forward/reply messages |
| **Authentication** | Weak | Reconfigure Key + Auth option |
| **Lease Timers** | T1/T2 in options | T1/T2 in IA container |

---

## Related Topics

- [IPv4 Addressing](02-ipv4-addressing/README.md) — DHCPv4 provides addresses
- [IPv6 Addressing](09-ipv6-addressing/README.md) — SLAAC vs DHCPv6
- [ICMPv6 & NDP](11-icmpv6-ndp/README.md) — RA M/O flags control DHCPv6 use
- [Module 14: Cloud](../14-virtualization-and-cloud-networking/README.md) — VPC DHCP options, prefix delegation
- [Module 13: Troubleshooting](../13-network-management-and-troubleshooting/README.md) — `dhclient`, `dhcpcd`, `systemd-networkd`, packet captures

---

**Previous:** [ICMPv6 & NDP](11-icmpv6-ndp/README.md) | **Next:** [NAT & PAT](13-nat-pat/README.md)