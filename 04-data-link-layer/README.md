# Module 04: Data Link Layer

> **Prerequisites**: [Module 03: Physical Layer](../03-physical-layer/README.md)  
> **Estimated Time**: 6-8 hours  
> **Next Module**: [05-network-layer](../05-network-layer/README.md)

---

## 🎯 Learning Objectives

By the end of this module, you will be able to:

- [ ] Explain Data Link layer responsibilities: framing, addressing, error control, flow control, media access
- [ ] Compare framing methods and frame structure
- [ ] Understand MAC addressing, unicast/multicast/broadcast
- [ ] Analyze error detection: parity, checksum, CRC, Hamming codes
- [ ] Explain flow control: stop-and-wait, sliding window, ARQ protocols
- [ ] Describe MAC protocols: ALOHA, CSMA/CD, CSMA/CA
- [ ] Understand Ethernet, switching, VLANs, STP
- [ ] Explain PPP, HDLC, Wi-Fi MAC fundamentals

---

## 📚 Table of Contents

| # | Topic | Status | Key Concepts |
|---|-------|--------|--------------|
| 04.1 | [Data Link Layer Responsibilities](dll-responsibilities/README.md) | 📋 Planned | Framing, addressing, error/flow control, MAC |
| 04.2 | [Framing](framing/README.md) | 📋 Planned | Character stuffing, bit stuffing, length field |
| 04.3 | [Frame Structure](frame-structure/README.md) | 📋 Planned | Preamble, header, payload, trailer/FCS |
| 04.4 | [Physical Addressing](physical-addressing/README.md) | 📋 Planned | MAC addresses, OUI, UAA vs LAA |
| 04.5 | [MAC Addresses](mac-addresses/README.md) | 📋 Planned | 48-bit EUI-48, 64-bit EUI-64, format |
| 04.6 | [Unicast, Multicast, Broadcast](unicast-multicast-broadcast/README.md) | 📋 Planned | Address types, MAC/IPv4/IPv6 mapping |
| 04.7 | [Error Detection](error-detection/README.md) | 📋 Planned | Redundancy, detection vs correction |
| 04.8 | [Error Correction](error-correction/README.md) | 📋 Planned | FEC, Hamming codes, Reed-Solomon |
| 04.9 | [Parity Checks](parity-checks/README.md) | 📋 Planned | Even/odd, 2D parity, limitations |
| 04.10 | [Checksum](checksum/README.md) | 📋 Planned | Internet checksum, ones' complement |
| 04.11 | [CRC (Cyclic Redundancy Check)](crc/README.md) | 📋 Planned | Polynomial division, CRC-32, hardware |
| 04.12 | [Hamming Distance](hamming-distance/README.md) | 📋 Planned | Minimum distance, detection/correction bounds |
| 04.13 | [Hamming Code](hamming-code/README.md) | 📋 Planned | (7,4) code, parity bit positions |
| 04.14 | [Flow Control](flow-control-dll/README.md) | 📋 Planned | Receiver-driven, credit-based |
| 04.15 | [Stop-and-Wait](stop-and-wait/README.md) | 📋 Planned | Simple, inefficient, baseline |
| 04.16 | [Sliding Window](sliding-window-dll/README.md) | 📋 Planned | Go-Back-N, Selective Repeat |
| 04.17 | [Go-Back-N ARQ](go-back-n-arq/README.md) | 📋 Planned | Cumulative ACK, retransmit window |
| 04.18 | [Selective Repeat ARQ](selective-repeat-arq/README.md) | 📋 Planned | Individual ACK, buffer management |
| 04.19 | [Automatic Repeat Request (ARQ)](arq/README.md) | 📋 Planned | Error control taxonomy |
| 04.20 | [Reliable vs Unreliable Transmission](reliable-unreliable/README.md) | 📋 Planned | Service primitives, guarantees |
| 04.21 | [Media Access Control (MAC)](media-access-control/README.md) | 📋 Planned | Sublayer, shared medium coordination |
| 04.22 | [Random Access Protocols](random-access-protocols/README.md) | 📋 Planned | Contention-based, collisions |
| 04.23 | [ALOHA](aloha/README.md) | 📋 Planned | Pure ALOHA, throughput ~18% |
| 04.24 | [Slotted ALOHA](slotted-aloha/README.md) | 📋 Planned | Time slots, throughput ~36% |
| 04.25 | [CSMA](csma/README.md) | 📋 Planned | Carrier sense, persistence variants |
| 04.26 | [CSMA/CD](csma-cd/README.md) | 📋 Planned | Collision detection, Ethernet half-duplex |
| 04.27 | [CSMA/CA](csma-ca/README.md) | 📋 Planned | Collision avoidance, RTS/CTS, Wi-Fi |
| 04.28 | [Controlled Access](controlled-access/README.md) | 📋 Planned | Token passing, polling, reservation |
| 04.29 | [Channelization](channelization/README.md) | 📋 Planned | FDMA, TDMA, CDMA |
| 04.30 | [Ethernet](ethernet/README.md) | 📋 Planned | IEEE 802.3, dominant LAN technology |
| 04.31 | [Ethernet Frame Structure](ethernet-frame-structure/README.md) | 📋 Planned | Preamble, SFD, MACs, type/len, payload, FCS |
| 04.32 | [IEEE 802 Standards](ieee-802-standards/README.md) | 📋 Planned | 802.3, 802.11, 802.1Q, 802.1D, 802.1AX |
| 04.33 | [MAC Learning](mac-learning/README.md) | 📋 Planned | Switch learning, aging, flooding |
| 04.34 | [Switching](switching-dll/README.md) | 📋 Planned | Store-and-forward, cut-through, fragment-free |
| 04.35 | [VLAN Fundamentals](vlan-fundamentals/README.md) | 📋 Planned | 802.1Q tagging, broadcast domains |
| 04.36 | [Spanning Tree Protocol](spanning-tree-protocol/README.md) | 📋 Planned | 802.1D, RSTP (802.1w), MSTP (802.1s) |
| 04.37 | [Link Aggregation](link-aggregation/README.md) | 📋 Planned | 802.1AX (LACP), load balancing |
| 04.38 | [PPP](ppp/README.md) | 📋 Planned | Point-to-Point Protocol, LCP, NCP |
| 04.39 | [HDLC](hdlc/README.md) | 📋 Planned | High-Level Data Link Control, bit stuffing |
| 04.40 | [Wi-Fi MAC Fundamentals](wifi-mac-fundamentals/README.md) | 📋 Planned | 802.11 DCF/PCF, frame types, ACK |

---

## 🔑 Key Terms Introduced

| Term | Definition | Module Reference |
|------|------------|------------------|
| **Frame** | Layer 2 PDU: header + payload + trailer | 04.3 |
| **MAC Address** | 48-bit hardware address | 04.5 |
| **FCS** | Frame Check Sequence (CRC-32) | 04.11 |
| **ARQ** | Automatic Repeat Request | 04.19 |
| **CSMA/CD** | Carrier Sense Multiple Access / Collision Detection | 04.26 |
| **CSMA/CA** | Carrier Sense Multiple Access / Collision Avoidance | 04.27 |
| **VLAN** | Virtual LAN, 802.1Q tag | 04.35 |
| **STP** | Spanning Tree Protocol | 04.36 |
| **LACP** | Link Aggregation Control Protocol | 04.37 |
| **PPP** | Point-to-Point Protocol | 04.38 |

---

## 📐 Mermaid Diagrams

| Diagram | Description | File |
|---------|-------------|------|
| Frame Structure | Generic frame with fields | `diagrams/frame-structure.mmd` |
| Ethernet Frame | Detailed 802.3 frame | `diagrams/ethernet-frame.mmd` |
| CSMA/CD Flow | Collision detection timeline | `diagrams/csma-cd.mmd` |
| CSMA/CA Flow | RTS/CTS/DATA/ACK sequence | `diagrams/csma-ca.mmd` |
| Sliding Window | Go-Back-N vs Selective Repeat | `diagrams/sliding-window.mmd` |
| MAC Learning | Switch learning process | `diagrams/mac-learning.mmd` |
| STP States | Blocking/Listening/Learning/Forwarding | `diagrams/stp-states.mmd` |
| VLAN Tagging | 802.1Q tag insertion | `diagrams/vlan-tagging.mmd` |

---

## 🧪 Lab Exercises

| Lab | Description | Skills Practiced |
|-----|-------------|------------------|
| [Lab 04.1: Ethernet Analysis](../labs/04-ethernet-analysis/README.md) | Wireshark: frame fields, MACs, FCS | Frame analysis |
| [Lab 04.2: Switch Configuration](../labs/04-switch-config/README.md) | VLANs, trunking, STP | Switch management |
| [Lab 04.3: Wi-Fi Capture](../labs/04-wifi-capture/README.md) | 802.11 frames, management/control/data | Wireless analysis |

---

## 📖 Further Reading

### Standards
- [IEEE 802.3](https://standards.ieee.org/ieee/802.3/) — Ethernet
- [IEEE 802.11](https://standards.ieee.org/ieee/802.11/) — Wi-Fi
- [IEEE 802.1Q](https://standards.ieee.org/ieee/802.1q/) — VLANs
- [IEEE 802.1D/1w/1s](https://standards.ieee.org/ieee/802.1d/) — STP/RSTP/MSTP
- [RFC 1661](https://www.rfc-editor.org/rfc/rfc1661) — PPP

### Textbooks
- Kurose & Ross, Ch. 5 (Link Layer)
- Tanenbaum & Wetherall, Ch. 3 (Data Link Layer)
- Perlman, *Interconnections* (STP, bridging)

---

## ✅ Completion Checklist

- [ ] All 40 topics written with 16-section structure
- [ ] All Mermaid diagrams created and validated
- [ ] Cross-references to Modules 03, 05, 10, 11 working
- [ ] Glossary terms added to [GLOSSARY.md](../GLOSSARY.md)
- [ ] IEEE/RFC references added to [REFERENCES.md](../REFERENCES.md)
- [ ] Lab exercises created and tested
- [ ] Peer review completed

---

## 🔗 Cross-References

| Topic | Related Modules | Connection |
|-------|----------------|------------|
| Framing & Error Detection | [Module 03](../03-physical-layer/README.md#0311-signal-encoding), [Module 05](../05-network-layer/README.md#0520-ipv4-fragmentation) | Physical bit errors → frame errors → IP fragmentation |
| MAC Addressing & ARP | [Module 05](../05-network-layer/README.md#0537-arp), [Module 11](../11-network-devices-and-infrastructure/README.md#111-switch-architecture) | MAC → ARP/NDP → Switch MAC learning |
| Flow Control (Stop-and-Wait, Sliding Window) | [Module 07](../07-transport-layer/README.md#0715-flow-control), [Module 12](../12-network-performance/README.md#122-queueing-theory) | Link-layer flow control → TCP flow control → Queueing theory |
| MAC Protocols (CSMA/CD, CSMA/CA) | [Module 10](../10-wireless-and-mobile-networks/README.md#102-wi-fi-evolution-80211-abgnacaxbe) | Wired MAC → Wireless MAC (802.11 DCF/PCF) |
| Ethernet, VLANs, STP, LACP | [Module 11](../11-network-devices-and-infrastructure/README.md#111-switch-architecture), [Module 14](../14-virtualization-and-cloud-networking/README.md#141-network-virtualization-fundamentals) | Switch features → Cloud overlay networking |
| PPP, HDLC, Wi-Fi MAC | [Module 06](../06-routing/README.md#0617-ospf), [Module 10](../10-wireless-and-mobile-networks/README.md#103-wi-fi-security-wepwpawpa2wpa3) | Point-to-point links → Routing over links → Wi-Fi security |

---



<div align="center">

**[⬆ Back to Top](#module-04-data-link-layer)** | **[📖 Previous Module](../03-physical-layer/README.md)** | **[📖 Next Module →](../05-network-layer/README.md)** | **[🏠 Repository Root](../README.md)**

</div>