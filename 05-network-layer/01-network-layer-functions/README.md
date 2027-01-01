[Home](../../README.md) > [Module 05](../README.md) > Network Layer Functions

# Network Layer Functions

The network layer (Layer 3) is responsible for **host-to-host communication** across multiple networks. It provides the fundamental service of delivering packets from source to destination, possibly traversing many intermediate routers.

## Core Responsibilities

| Function | Description |
|----------|-------------|
| **Logical Addressing** | Assigns unique addresses (IP addresses) to every device |
| **Routing** | Determines the optimal path for packet delivery |
| **Forwarding** | Moves packets from input interface to correct output interface |
| **Fragmentation & Reassembly** | Splits large packets for MTU-limited links, reassembles at destination |
| **Error Reporting** | Reports delivery problems via ICMP |
| **Congestion Control** | Manages network load (ECN, packet drops) |

## Key Concepts

<details>
<summary>Packet vs Frame vs Segment</summary>

| Unit | Layer | Encapsulates |
|------|-------|--------------|
| **Segment** | Transport (L4) | Application data + L4 header |
| **Packet** | Network (L3) | Segment + IP header |
| **Frame** | Data Link (L2) | Packet + L2 header/trailer |

</details>

<details>
<summary>Connectionless vs Connection-Oriented</summary>

The Internet's network layer (IP) is **connectionless (datagram)**:
- No setup/teardown
- Each packet routed independently
- No guaranteed delivery, order, or bandwidth

Contrast with **virtual circuits** (ATM, MPLS, X.25) where a path is established first.
</details>

## Service Model

```
┌─────────────────────────────────────┐
│        Transport Layer (L4)         │
│     TCP / UDP / SCTP / QUIC         │
├─────────────────────────────────────┤
│        Network Layer (L3)           │
│        IP (v4 / v6)                 │
│  Best-effort, connectionless        │
├─────────────────────────────────────┤
│       Data Link Layer (L2)          │
│   Ethernet, Wi-Fi, PPP, etc.        │
└─────────────────────────────────────┘
```

**IP provides "best-effort" delivery:**
- ✅ No guarantee of delivery
- ✅ No guarantee of order
- ✅ No guarantee of duplicate-free
- ✅ No congestion feedback (explicit)

Higher layers (TCP, QUIC) add reliability, ordering, flow control.

## Router Functions

A router performs:
1. **Receive** frame on input interface
2. **Decapsulate** to extract IP packet
3. **Lookup** destination in forwarding table (longest prefix match)
4. **Decrement TTL/Hop Limit**, verify checksum
5. **Encapsulate** in new L2 frame for output interface
6. **Transmit**

## Related Topics

- [IPv4 Addressing](02-ipv4-addressing/README.md) — Logical addressing details
- [IP Forwarding & LPM](05-ip-forwarding-longest-prefix-match/README.md) — How routers forward packets
- [Module 06: Routing Protocols](../06-routing-protocols/README.md) — How forwarding tables are built
- [Module 11: Network Devices](../11-network-devices-and-infrastructure/README.md) — Router architecture

---

**Next:** [IPv4 Addressing](02-ipv4-addressing/README.md)