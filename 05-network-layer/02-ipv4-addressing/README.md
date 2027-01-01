[Home](../../README.md) > [Module 05](../README.md) > IPv4 Addressing

# IPv4 Addressing

IPv4 uses **32-bit addresses** written in dotted-decimal notation (e.g., `192.168.1.1`). This provides ~4.3 billion addresses, now exhausted.

## Address Structure

```
32 bits total
┌──────────────┬──────────────┐
│  Network ID  │   Host ID    │
│   (prefix)   │   (suffix)   │
└──────────────┴──────────────┘
```

The boundary between network and host portions is defined by the **subnet mask** or **CIDR prefix length** (e.g., `/24`).

## Address Classes (Legacy)

| Class | First Octet Range | Default Mask | CIDR | Use Case |
|-------|-------------------|--------------|------|----------|
| A | 1–126 | 255.0.0.0 | /8 | Large networks |
| B | 128–191 | 255.255.0.0 | /16 | Medium networks |
| C | 192–223 | 255.255.255.0 | /24 | Small networks |
| D | 224–239 | N/A | /4 | Multicast |
| E | 240–255 | N/A | — | Reserved |

> **Note:** Classful addressing is obsolete. **CIDR** (Classless Inter-Domain Routing) replaced it in 1993 (RFC 1519).

## Special Addresses

| Address | Purpose |
|---------|---------|
| `0.0.0.0` | Default route / "this host on this network" |
| `127.0.0.0/8` | Loopback (localhost = `127.0.0.1`) |
| `169.254.0.0/16` | Link-local (APIPA / autoconfig) |
| `224.0.0.0/4` | Multicast |
| `255.255.255.255` | Limited broadcast |

## Private Address Ranges (RFC 1918)

| Range | CIDR | Addresses | Typical Use |
|-------|------|-----------|-------------|
| 10.0.0.0 – 10.255.255.255 | 10.0.0.0/8 | 16,777,216 | Large enterprises |
| 172.16.0.0 – 172.31.255.255 | 172.16.0.0/12 | 1,048,576 | Medium enterprises |
| 192.168.0.0 – 192.168.255.255 | 192.168.0.0/16 | 65,536 | Home/SOHO |

These are **not routable on the public Internet** — require NAT.

## Carrier-Grade NAT (CGN) Shared Space (RFC 6598)

| Range | CIDR | Purpose |
|-------|------|---------|
| 100.64.0.0 – 100.127.255.255 | 100.64.0.0/10 | ISP-internal CGN |

## Subnet Mask / CIDR Notation

```
IP:       192.168.1.130
Mask:     255.255.255.192  =  /26
Binary:   11111111.11111111.11111111.11000000

Network:  192.168.1.128/26
Hosts:    192.168.1.129 – 192.168.1.190  (62 usable)
Broadcast: 192.168.1.191
```

## Calculations

<details>
<summary>Usable Hosts Formula</summary>

```
Usable hosts = 2^(32 - prefix) - 2
             = 2^(host bits) - 2
```

The `-2` accounts for network address (all host bits 0) and broadcast (all host bits 1).
</details>

<details>
<summary>Subnet Mask ↔ CIDR Conversion</summary>

| CIDR | Mask | Host Bits | Usable Hosts |
|------|------|-----------|--------------|
| /8 | 255.0.0.0 | 24 | 16,777,214 |
| /16 | 255.255.0.0 | 16 | 65,534 |
| /24 | 255.255.255.0 | 8 | 254 |
| /25 | 255.255.255.128 | 7 | 126 |
| /26 | 255.255.255.192 | 6 | 62 |
| /27 | 255.255.255.224 | 5 | 30 |
| /28 | 255.255.255.240 | 4 | 14 |
| /29 | 255.255.255.248 | 3 | 6 |
| /30 | 255.255.255.252 | 2 | 2 |
| /31 | 255.255.255.254 | 1 | 2* (RFC 3021, ptp) |
| /32 | 255.255.255.255 | 0 | 1 (host route) |

</details>

## Public vs Private Addressing

```
┌─────────────────────────────────────────────────────┐
│                   Internet                          │
│              (Public IPv4 space)                    │
└─────────────────┬───────────────────────────────────┘
                  │ NAT
        ┌─────────┴─────────┐
        │   Edge Router     │
        └─────────┬─────────┘
                  │
        ┌─────────┴─────────┐
        │  Private Network  │
        │  (RFC 1918 space) │
        └───────────────────┘
```

## Related Topics

- [Subnetting & Supernetting](04-subnetting-supernetting/README.md) — Dividing/aggregating networks
- [Module 02: Addressing Fundamentals](../02-addressing/README.md) — MAC, IP, port addressing
- [Module 14: Cloud Networking](../14-virtualization-and-cloud-networking/README.md) — VPC CIDR planning, CGNAT
- [NAT & PAT](13-nat-pat/README.md) — Translating private ↔ public

---

**Previous:** [Network Layer Functions](01-network-layer-functions/README.md) | **Next:** [IPv4 Header Structure](03-ipv4-header-structure/README.md)