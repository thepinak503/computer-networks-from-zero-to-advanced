# Diagrams Library

> **Purpose**: Centralized Mermaid diagrams organized by type for reuse across modules

---

## 📁 Directory Structure

```
diagrams/
├── README.md                    # This file
├── sequence/                    # Protocol flows, handshakes, communications
├── flowchart/                   # Decision processes, algorithms, state flows
├── architecture/                # System/component relationships, network topologies
├── state/                       # Protocol state machines
├── class/                       # Header structures, packet formats
├── gantt/                       # Timing, scheduling (rare)
└── shared/                      # Common components, legends, templates
```

---

## 🎨 Diagram Types & Conventions

### Sequence Diagrams (`sequence/`)
- **Use for**: Protocol exchanges, handshakes, request/response flows
- **Naming**: `protocol-action.mmd` (e.g., `tcp-handshake.mmd`, `dns-query.mmd`)
- **Participants**: Color-coded (Client=blue, Server=green, Router=orange, Attacker=red)

### Flowcharts (`flowchart/`)
- **Use for**: Decision trees, algorithms, packet processing pipelines
- **Naming**: `process-name.mmd` (e.g., `routing-decision.mmd`, `stp-election.mmd`)
- **Shapes**: Rectangles=process, Diamonds=decision, Parallelograms=input/output

### Architecture Diagrams (`architecture/`)
- **Use for**: Network topologies, component relationships, deployment models
- **Naming**: `system-component.mmd` (e.g., `enterprise-hierarchical.mmd`, `spine-leaf.mmd`)
- **Style**: C4 model-inspired (Context, Container, Component, Code)

### State Diagrams (`state/`)
- **Use for**: Protocol state machines (TCP, BGP, STP, DHCP)
- **Naming**: `protocol-states.mmd` (e.g., `tcp-state-machine.mmd`, `bgp-states.mmd`)

### Class Diagrams (`class/`)
- **Use for**: Packet headers, data structures, API interfaces
- **Naming**: `protocol-header.mmd` (e.g., `ipv4-header.mmd`, `tcp-header.mmd`)

---

## 📋 Diagram Index

### Sequence Diagrams
| File | Module | Description |
|------|--------|-------------|
| `sequence/tcp-handshake.mmd` | 07 | 3-way handshake with ISNs |
| `sequence/tcp-termination.mmd` | 07 | 4-way FIN exchange |
| `sequence/tls13-handshake.mmd` | 09 | TLS 1.3 full + 0-RTT |
| `sequence/dns-resolution.mmd` | 08 | Recursive DNS query flow |
| `sequence/dhcp-dora.mmd` | 05 | Discover/Offer/Request/ACK |
| `sequence/arp-request.mmd` | 05 | ARP request/reply |
| `sequence/ndp-ra-ns-na.mmd` | 05 | IPv6 NDP flow |
| `sequence/ospf-adjacency.mmd` | 06 | Hello → DD → Request → Update |
| `sequence/bgp-establishment.mmd` | 06 | Open → Keepalive → Update |
| `sequence/wifi-association.mmd` | 10 | Probe → Auth → Assoc → 4-way HS |

### Flowcharts
| File | Module | Description |
|------|--------|-------------|
| `flowchart/routing-decision.mmd` | 06 | LPM → AD → Metric → ECMP |
| `flowchart/stp-port-election.mmd` | 04 | Root/Designated/Blocked |
| `flowchart/tcp-congestion.mmd` | 07 | Slow Start → CA → FR → FR |
| `flowchart/packet-forwarding.mmd` | 06 | Ingress → LPM → Rewrite → Egress |
| `flowchart/dhcp-state.mmd` | 05 | Init → Select → Request → Bound |
| `flowchart/nat-decision.mmd` | 05 | Inside/Outside → Translation table |
| `flowchart/certificate-validation.mmd` | 09 | Chain → Revocation → Expiry → Trust |

### Architecture Diagrams
| File | Module | Description |
|------|--------|-------------|
| `architecture/osi-7-layers.mmd` | 02 | OSI model with protocols |
| `architecture/tcpip-4-layers.mmd` | 02 | TCP/IP model with protocols |
| `architecture/enterprise-hierarchical.mmd` | 01 | Core/Distribution/Access |
| `architecture/spine-leaf.mmd` | 01 | Data center fabric |
| `architecture/vxlan-overlay.mmd` | 14 | VTEP, VNI, underlay/overlay |
| `architecture/kubernetes-networking.mmd` | 14 | CNI, Services, Ingress |
| `architecture/cdn-architecture.mmd` | 15 | Edge, Origin, DNS routing |
| `architecture/5g-core.mmd` | 10 | AMF, SMF, UPF, AUSF |

### State Diagrams
| File | Module | Description |
|------|--------|-------------|
| `state/tcp-state-machine.mmd` | 07 | 11 states, all transitions |
| `state/bgp-fsm.mmd` | 06 | Idle → Connect → Active → OpenSent → OpenConfirm → Established |
| `state/stp-port-states.mmd` | 04 | Blocking → Listening → Learning → Forwarding → Disabled |
| `state/dhcp-client-states.mmd` | 05 | Init → Selecting → Requesting → Bound → Renewing → Rebinding |
| `state/ospf-neighbor-states.mmd` | 06 | Down → Init → 2-Way → ExStart → Exchange → Loading → Full |

### Class Diagrams (Packet Headers)
| File | Module | Description |
|------|--------|-------------|
| `class/ethernet-frame.mmd` | 04 | Preamble, MACs, Type, Payload, FCS |
| `class/ipv4-header.mmd` | 05 | All 14 fields with bit offsets |
| `class/ipv6-header.mmd` | 05 | Fixed 40-byte + extensions |
| `class/tcp-header.mmd` | 07 | 10 required + options |
| `class/udp-header.mmd` | 07 | 4 fields, 8 bytes |
| `class/icmp-header.mmd` | 05 | Type, Code, Checksum, Rest |
| `class/dns-message.mmd` | 08 | Header, Question, Answer, Authority, Additional |

---

## ✅ Diagram Quality Checklist

Before committing any diagram:
- [ ] Renders correctly on [mermaid.live](https://mermaid.live/)
- [ ] Renders correctly on GitHub
- [ ] Meaningful title and participant labels
- [ ] Color coding consistent with standards
- [ ] No syntax errors
- [ ] Explanatory notes for complex steps
- [ ] Linked from relevant module README

---

## 🎨 Style Guide

### Colors (CSS classes)
```mermaid
%%{init: {'themeVariables': {
  'primaryColor': '#1f77b4',      // Client / Blue
  'secondaryColor': '#2ca02c',    // Server / Green
  'tertiaryColor': '#ff7f0e',     // Network / Orange
  'primaryBorderColor': '#d62728' // Security/Attacker / Red
}}}%%
```

### Participant Aliases
```mermaid
sequenceDiagram
    participant C as Client (Browser)
    participant S as Server (Web)
    participant R as Router
    participant D as DNS
```

### Notes for Clarity
```mermaid
sequenceDiagram
    A->>B: SYN (seq=1000)
    Note over A,B: 3-way handshake begins
    B->>A: SYN-ACK (seq=2000, ack=1001)
```

---

## 🔧 Tooling

### Validation
```bash
# Install mermaid-cli
npm install -g @mermaid-js/mermaid-cli

# Validate all diagrams
for f in **/*.mmd; do mmdc -i "$f" -o /dev/null; done
```

### Export for Documentation
```bash
# Export to SVG
mmdc -i diagram.mmd -o diagram.svg

# Export to PNG
mmdc -i diagram.mmd -o diagram.png
```

---

## 📝 Contributing Diagrams

1. Create in appropriate subdirectory
2. Follow naming convention
3. Add to this index table
4. Link from module README
5. Validate rendering

---

<div align="center">

**[⬆ Back to Top](#diagrams-library)** | **[📁 Browse Diagrams](.)** | **[🏠 Repository Root](../README.md)**

</div>