# Module 02: Network Models

> **Prerequisites**: [Module 00: Introduction](../00-introduction/README.md), [Module 01: Network Types](../01-network-types-and-architectures/README.md)  
> **Estimated Time**: 5-7 hours  
> **Next Module**: [03-physical-layer](../03-physical-layer/README.md)

---

## 🎯 Learning Objectives

By the end of this module, you will be able to:

- [ ] Explain why networking models are needed
- [ ] Describe the OSI 7-layer reference model in detail
- [ ] Describe the TCP/IP 4-layer model
- [ ] Compare OSI vs TCP/IP
- [ ] Explain encapsulation and decapsulation
- [ ] Identify Protocol Data Units (PDUs) at each layer
- [ ] Understand layer interactions and service interfaces

---

## 📚 Table of Contents

| # | Topic | Status | Key Concepts |
|---|-------|--------|--------------|
| 02.1 | [Why Networking Models?](why-networking-models/README.md) | 📋 Planned | Standardization, interoperability, modularity |
| 02.2 | [Protocols](protocols/README.md) | 📋 Planned | Rules, syntax, semantics, timing |
| 02.3 | [Protocol Suites](protocol-suites/README.md) | 📋 Planned | TCP/IP, OSI, IPX/SPX (historical) |
| 02.4 | [Protocol Standards](protocol-standards/README.md) | 📋 Planned | IETF, IEEE, ITU-T, ISO process |
| 02.5 | [OSI Reference Model](osi-reference-model/README.md) | 📋 Planned | 7 layers, ISO 7498, reference not implementation |
| 02.6 | [Physical Layer (L1)](physical-layer-osi/README.md) | 📋 Planned | Bits, media, signaling, connectors |
| 02.7 | [Data Link Layer (L2)](data-link-layer-osi/README.md) | 📋 Planned | Frames, MAC, error detection, media access |
| 02.8 | [Network Layer (L3)](network-layer-osi/README.md) | 📋 Planned | Packets, logical addressing, routing |
| 02.9 | [Transport Layer (L4)](transport-layer-osi/README.md) | 📋 Planned | Segments, ports, reliability, flow control |
| 02.10 | [Session Layer (L5)](session-layer-osi/README.md) | 📋 Planned | Dialog control, synchronization, often empty |
| 02.11 | [Presentation Layer (L6)](presentation-layer-osi/README.md) | 📋 Planned | Translation, encryption, compression |
| 02.12 | [Application Layer (L7)](application-layer-osi/README.md) | 📋 Planned | User interfaces, network services |
| 02.13 | [TCP/IP Model](tcp-ip-model/README.md) | 📋 Planned | 4 layers: Link, Internet, Transport, Application |
| 02.14 | [OSI vs TCP/IP](osi-vs-tcp-ip/README.md) | 📋 Planned | Mapping, philosophical differences |
| 02.15 | [Layer Responsibilities](layer-responsibilities/README.md) | 📋 Planned | Detailed per-layer duties |
| 02.16 | [Service Interfaces](service-interfaces/README.md) | 📋 Planned | SAP, primitives: request/indication/response/confirm |
| 02.17 | [Protocol Encapsulation](protocol-encapsulation/README.md) | 📋 Planned | Header addition at each layer |
| 02.18 | [Decapsulation](decapsulation/README.md) | 📋 Planned | Header removal at each layer |
| 02.19 | [Peer-to-Peer Communication](peer-to-peer-communication/README.md) | 📋 Planned | Virtual communication between layers |
| 02.20 | [Service Access Points (SAP)](service-access-points/README.md) | 📋 Planned | Layer boundaries, addressing |
| 02.21 | [Protocol Data Units (PDU)](protocol-data-units/README.md) | 📋 Planned | Frame, packet, segment, message |
| 02.22 | [Headers and Trailers](headers-and-trailers/README.md) | 📋 Planned | Control information placement |
| 02.23 | [Layer Interactions](layer-interactions/README.md) | 📋 Planned | Adjacent layer communication |

---

## 🔑 Key Terms Introduced

| Term | Definition | Module Reference |
|------|------------|------------------|
| **OSI Model** | 7-layer reference model (ISO 7498) | 02.5 |
| **TCP/IP Model** | 4-layer practical model (DoD) | 02.13 |
| **Encapsulation** | Adding headers at each layer | 02.17 |
| **Decapsulation** | Removing headers at each layer | 02.18 |
| **PDU** | Protocol Data Unit per layer | 02.21 |
| **SAP** | Service Access Point | 02.20 |
| **Peer Communication** | Virtual horizontal layer communication | 02.19 |
| **Protocol Suite** | Set of protocols designed to work together | 02.3 |

---

## 📐 Mermaid Diagrams

| Diagram | Description | File |
|---------|-------------|------|
| OSI 7 Layers | Detailed layer stack with functions | `diagrams/osi-7-layers.mmd` |
| TCP/IP 4 Layers | Layer stack with protocols | `diagrams/tcpip-4-layers.mmd` |
| OSI vs TCP/IP Mapping | Side-by-side layer comparison | `diagrams/osi-vs-tcpip.mmd` |
| Encapsulation Flow | Data → Segment → Packet → Frame → Bits | `diagrams/encapsulation.mmd` |
| Decapsulation Flow | Reverse process at receiver | `diagrams/decapsulation.mmd` |
| PDU Names | Frame/Packet/Segment/Message per layer | `diagrams/pdu-names.mmd` |
| Service Primitives | Request/Indication/Response/Confirm | `diagrams/service-primitives.mmd` |

---

## 🧪 Lab Exercises

| Lab | Description | Skills Practiced |
|-----|-------------|------------------|
| [Lab 02.1: Layer Identification](../labs/02-layer-identification/README.md) | Map protocols to layers | Layer classification |
| [Lab 02.2: Encapsulation Trace](../labs/02-encapsulation-trace/README.md) | Wireshark capture analysis | Header identification |
| [Lab 02.3: Model Comparison](../labs/02-model-comparison/README.md) | Compare OSI vs TCP/IP | Critical thinking |

---

## 📖 Further Reading

### Standards
- [ISO 7498](https://www.iso.org/standard/20269.html) — OSI Basic Reference Model
- [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122) — TCP/IP Host Requirements
- [RFC 1123](https://www.rfc-editor.org/rfc/rfc1123) — TCP/IP Host Requirements Update

### Textbooks
- Kurose & Ross, Ch. 1.5 (Layering)
- Tanenbaum & Wetherall, Ch. 1.4-1.5 (OSI, TCP/IP)

### Historical
- [RFC 871](https://www.rfc-editor.org/rfc/rfc871) — TCP/IP vs OSI (1982 perspective)
- Clark, D. (1988). *The Design Philosophy of the DARPA Internet Protocols*

---

## ✅ Completion Checklist

- [ ] All 23 topics written with 16-section structure
- [ ] All Mermaid diagrams created and validated
- [ ] Cross-references to Modules 00, 01, 03-08 working
- [ ] Glossary terms added to [GLOSSARY.md](../GLOSSARY.md)
- [ ] RFC/ISO references added to [REFERENCES.md](../REFERENCES.md)
- [ ] Lab exercises created and tested
- [ ] Peer review completed

---

## 🔗 Cross-References

| Topic | Related Modules | Connection |
|-------|----------------|------------|
| OSI 7-Layer Model | [Module 03](../03-physical-layer/README.md), [Module 04](../04-data-link-layer/README.md), [Module 05](../05-network-layer/README.md), [Module 07](../07-transport-layer/README.md), [Module 08](../08-application-layer/README.md) | Each layer detailed in subsequent modules |
| TCP/IP Model | [Module 05](../05-network-layer/README.md), [Module 06](../06-routing/README.md), [Module 07](../07-transport-layer/README.md), [Module 08](../08-application-layer/README.md) | Practical 4-layer view used throughout |
| Encapsulation/Decapsulation | [Module 03](../03-physical-layer/README.md), [Module 04](../04-data-link-layer/README.md), [Module 05](../05-network-layer/README.md) | Physical framing → data link frames → IP packets |
| PDUs (Protocol Data Units) | [Module 03](../03-physical-layer/README.md#0327-multiplexing), [Module 04](../04-data-link-layer/README.md#043-frame-structure), [Module 05](../05-network-layer/README.md#054-ipv4-packet-structure), [Module 07](../07-transport-layer/README.md#076-tcp-segment-structure) | Bits → Frames → Packets → Segments |
| Layer Responsibilities | All Modules 03-08 | Each module covers its respective layer |

---



<div align="center">

**[⬆ Back to Top](#module-02-network-models)** | **[📖 Previous Module](../01-network-types-and-architectures/README.md)** | **[📖 Next Module →](../03-physical-layer/README.md)** | **[🏠 Repository Root](../README.md)**

</div>