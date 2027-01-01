# 10.6 Mobile IP & Roaming

> **"Mobility is not a feature. It's the default state of modern devices. The network must follow the user, not the other way around."**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [10.5 5G Deep Dive](../05-5g-deep-dive/README.md) | [Module 10: Wireless & Mobile Networks](../README.md) | [10.7 Satellite Networks](../07-satellite-networks/README.md) |

---

## 🎯 Learning Objectives

- [ ] Explain Mobile IPv4: Home Agent, Foreign Agent, Care-of Address, tunneling
- [ ] Detail Mobile IPv6: Binding Updates, Route Optimization, Home Address Option
- [ ] Compare PMIPv6 (Proxy Mobile IPv6): LMA, MAG, NETLMM
- [ ] Understand GTP tunneling in 3GPP: GTPv1-U, GTPv2-C, GTP-U path management
- [ ] Analyze handover types: Hard, Soft, Make-before-break, Conditional, DAPS
- [ ] Describe roaming architectures: Home-routed, Local breakout, SEPP, IPX
- [ ] Evaluate 5G roaming: N32/N33, SEPP, PRINS, S8HR vs LBO
- [ ] Compare Wi-Fi roaming: 802.11r/k/v, Fast BSS Transition, OKC, 802.11ai

---

## 📖 Core Concepts

### Mobile IPv4 (RFC 5944)

```mermaid
sequenceDiagram
    participant MN as Mobile Node
    participant HA as Home Agent
    participant FA as Foreign Agent
    participant CN as Correspondent Node

    Note over MN, HA: Registration
    MN->>FA: Agent Solicitation
    FA->>MN: Agent Advertisement (CoA)
    MN->>FA: Registration Request (Home Addr, CoA, Lifetime)
    FA->>HA: Registration Request (tunnel)
    HA->>FA: Registration Reply
    FA->>MN: Registration Reply

    Note over CN, MN: Data Path (Home Agent Tunneling)
    CN->>HA: IP Packet (Dst=Home Addr)
    HA->>FA: Tunnel: IP-in-IP (Dst=CoA)
    FA->>MN: Decapsulate → Deliver

    Note over MN, CN: Route Optimization (Optional)
    MN->>CN: Binding Update (Home Addr → CoA)
    CN->>MN: Direct to CoA (IP-in-IP)
```

| Component | Role |
|-----------|------|
| **Home Agent (HA)** | Router on home network, intercepts packets for MN, tunnels to CoA |
| **Foreign Agent (FA)** | Router on visited network, provides CoA, decapsulates tunnel |
| **Care-of Address (CoA)** | Topologically correct address on visited network |
| **Home Address** | Permanent IP address (stable for transport connections) |
| **Binding Cache** | HA/CN mapping: Home Address ↔ CoA |

**Limitations**: Triangle routing (via HA), FA required, ingress filtering, scalability.

---

### Mobile IPv6 (RFC 6275)

```mermaid
graph TD
    subgraph MIPv6[Mobile IPv6 Enhancements]
        HA[Home Agent<br/>Home Link Only]
        BU[Binding Update<br/>MN → HA/CN]
        BA[Binding Acknowledgement<br/>HA/CN → MN]
        RO[Route Optimization<br/>Direct MN ↔ CN]
        HO[Home Address Option<br/>Extension Header]
        CGA[Cryptographically Generated Address<br/>CGA/HBA for Security]
    end

    subgraph Flow[Packet Flow]
        CN[CN] -->|Dst=Home Addr| HA
        HA -->|Tunnel| MN
        MN -.->|Binding Update| CN
        CN -.->|Direct to CoA| MN
    end

    style MIPv6 fill:#e3f2fd
    style Flow fill:#e8f5e9
```

#### Key Differences from Mobile IPv4

| Feature | Mobile IPv4 | Mobile IPv6 |
|---------|-------------|-------------|
| **Foreign Agent** | Required | **Not required** (CoA = IPv6 address) |
| **Route Optimization** | Optional, complex | **Mandatory, built-in** |
| **Tunneling** | IP-in-IP (encapsulation) | **IPv6-in-IPv6 (routing header)** |
| **Security** | Weak (FA challenge) | **Strong (CGA, IPsec, Return Routability)** |
| **Movement Detection** | Agent Adv/Solicit | **Router Adv/Neighbor Unreachability** |
| **Prefix Delegation** | Manual/FA | **DHCPv6 / SLAAC** |

#### Binding Update Procedure

```
MN → CN/HA: Binding Update (Dst=Home Addr, Src=CoA)
  - Home Address Option (Home Addr)
  - Nonce Option (return routability)
  - Alternate CoA Option (if multiple)

CN/HA → MN: Binding Acknowledgement (Status=0 Success)
  - Binding Authorization Data (authenticator)
```

---

### Proxy Mobile IPv6 (PMIPv6) — RFC 5213

```mermaid
sequenceDiagram
    participant MN as Mobile Node
    participant MAG as Mobile Access Gateway
    participant LMA as Local Mobility Anchor

    Note over MN, MAG: MN attaches to MAG (no MIP stack on MN)
    MN->>MAG: Link-layer attachment (DHCPv6, RA)
    MAG->>LMA: Proxy Binding Update (PBU)<br/>(MN ID, HNP, MAG Address)
    LMA->>MAG: Proxy Binding Acknowledgement (PBA)<br/>(HNP, MAG Address)
    LMA->>LMA: Create Binding Cache Entry<br/>Install tunnel (GRE/IP-in-IP)

    Note over MN, LMA: Bi-directional tunnel MAG ↔ LMA
    MN->>CN: Packet (Src=HNP)
    MAG->>LMA: Tunnel to LMA
    LMA->>Internet: Route to CN

    CN->>MN: Packet (Dst=HNP)
    LMA->>MAG: Tunnel to MAG
    MAG->>MN: Deliver
```

| Entity | Function |
|--------|----------|
| **Mobile Access Gateway (MAG)** | Access router, detects MN attachment, manages tunnel to LMA |
| **Local Mobility Anchor (LMA)** | Home agent equivalent, topological anchor for HNP |
| **Home Network Prefix (HNP)** | /64 prefix assigned to MN, stable across MAGs |
| **Proxy Binding Update (PBU)** | MAG → LMA: "MN attached here" |
| **Proxy Binding Ack (PBA)** | LMA → MAG: "Tunnel established, HNP confirmed" |

**Used in**: 3GPP PMIP-based S2a/S2b (Wi-Fi offload), NETLMM, WiMAX.

---

### 3GPP GTP Tunneling

```mermaid
graph TD
    subgraph GTPv2_C[GTPv2-C (Control Plane)]
        C1[Create Session Request/Response]
        C2[Modify Bearer Request/Response]
        C3[Delete Session Request/Response]
        C4[Create Bearer Request/Response]
        C5[Handover: Forward Relocation, Context Request]
    end

    subgraph GTPv1_U[GTPv1-U (User Plane)]
        U1[T-PDU: Tunnelled Packet Data Unit]
        U2[Echo Request/Response (Path Mgmt)]
        U3[Error Indication]
        U4[End Marker (Handover)]
        U5[G-PDU Extension Headers: PDCP PDU #, QoS]
    end

    subgraph Interfaces[GTP Interfaces]
        I1[S1-U: eNB ↔ SGW]
        I2[S5/S8: SGW ↔ PGW]
        I3[S4: SGW ↔ SGW (HO)]
        I4[X2-U: eNB ↔ eNB (HO)]
        I5[N3: gNB ↔ UPF (5G)]
        I6[N9: UPF ↔ UPF]
    end

    GTPv2_C --> Interfaces
    GTPv1_U --> Interfaces
    style GTPv2_C fill:#e3f2fd
    style GTPv1_U fill:#e8f5e9
    style Interfaces fill:#fff3e0
```

#### GTPv1-U Header

```
0                   1                   2                   3
0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|V|P| 0 |E|S|PN|       Message Type (0xFF = T-PDU)             |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|         Length (Payload)        |       TEID (Tunnel Endpoint ID)       |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Sequence Number (opt)      |    N-PDU # (opt)    |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Extension Headers (opt)                      |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

| Field | Size | Description |
|-------|------|-------------|
| **V** | 3 bits | Version (1 for GTPv1, 2 for GTPv2) |
| **P** | 1 bit | Protocol Type (1 = GTP) |
| **E** | 1 bit | Extension Header flag |
| **S** | 1 bit | Sequence Number flag |
| **PN** | 1 bit | N-PDU Number flag |
| **Message Type** | 8 bits | 0xFF = T-PDU (user plane) |
| **TEID** | 32 bits | Tunnel Endpoint Identifier (demux key) |
| **Sequence Number** | 16 bits | Optional, for reordering |
| **N-PDU Number** | 8 bits | Optional, PDCP PDU number |

---

### Handover Types

```mermaid
graph LR
    subgraph Hard[Hard Handover<br/>Break-before-make]
        H1[UE measures target]
        H1 --> H2[UE reports]
        H2 --> H3[Source decides]
        H3 --> H4[Target prepares]
        H4 --> H5[Source releases]
        H5 --> H6[UE syncs to target]
        H6 --> H7[Target confirms]
    end

    subgraph Soft[Soft Handover<br/>Make-before-break (CDMA/WCDMA)]
        S1[UE adds target to active set]
        S1 --> S2[Simultaneous: Source + Target]
        S2 --> S3[Macro-diversity combining]
        S3 --> S4[Source dropped when quality OK]
    end

    subgraph Cond[Conditional Handover<br/>5G NR]
        C1[Source configures conditions]
        C2[UE evaluates autonomously]
        C3[UE executes when met]
        C4[Reduced latency, no signaling delay]
    end

    subgraph DAPS[DAPS Handover<br/>Dual Active Protocol Stack]
        D1[UE maintains both source + target]
        D2[PDCP duplication active]
        D3[Zero packet loss, seamless]
        D4[Source released after target stable]
    end

    style Hard fill:#ffcdd2
    style Soft fill:#fff3e0
    style Cond fill:#c8e6c9
    style DAPS fill:#e3f2fd
```

| Handover Type | 3GPP Generation | Key Characteristic | Latency |
|---------------|-----------------|-------------------|---------|
| **Hard HO** | 2G, 4G, 5G | Break-before-make | 50-150 ms |
| **Soft/Softer HO** | 3G (WCDMA) | Make-before-make, macro-diversity | Seamless |
| **X2 HO** | 4G | eNB-eNB direct, no MME | ~50 ms |
| **Conditional HO** | 5G NR | UE autonomous execution | **< 20 ms** |
| **DAPS HO** | 5G NR (Rel-16) | Dual active, PDCP duplication | **0 ms loss** |
| **SRVCC** | 4G→3G/2G | IMS voice continuity | ~200 ms |
| **EPS Fallback** | 5G→4G | VoNR → VoLTE | ~100 ms |

---

### Roaming Architectures

```mermaid
graph TD
    subgraph HR[Home-Routed Roaming<br/>S8HR (4G) / HR (5G)]
        UE[UE] --> VPLMN[VPLMN]
        VPLMN -->|S8 / N9| HPLMN[HPLMN]
        HPLMN --> Internet[Internet]
        Note1[Traffic via HPLMN<br/>Policy control at home<br/>Higher latency]
    end

    subgraph LBO[Local Breakout<br/>LBO (4G/5G)]
        UE[UE] --> VPLMN[VPLMN]
        VPLMN --> Internet[Internet]
        VPLMN -.->|S8/N9 (Control)| HPLMN[HPLMN]
        Note2[Traffic local in VPLMN<br/>Lower latency<br/>VPLMN policy applies]
    end

    subgraph HR_5G[5G Roaming: S8HR / LBO / SEPP]
        UE[UE] --> VPLMN[VPLMN]
        VPLMN -->|N32/N33| SEPP_V[SEPP VPLMN]
        SEPP_V -->|PRINS| SEPP_H[SEPP HPLMN]
        SEPP_H --> HPLMN[HPLMN]
        Note3[SEPP: Security Edge Protection Proxy<br/>PRINS: PRotocol for N32 INterconnect Security<br/>IPX: IP eXchange (GRX replacement)]
    end

    style HR fill:#ffcdd2
    style LBO fill:#c8e6c9
    style HR_5G fill:#e3f2fd
```

| Architecture | 4G Interface | 5G Interface | Traffic Path | Control Path |
|--------------|--------------|--------------|--------------|--------------|
| **Home-Routed** | S8 (GTPv2) | **HR (N9)** | VPLMN → HPLMN → Internet | S8 / N9 |
| **Local Breakout** | S8 (control only) | **LBO (N9 control)** | VPLMN → Internet | S8 / N9 |
| **5G SEPP** | — | **N32/N33** | HR or LBO | **N32 (SEPP-SEPP)** |
| **IPX** | GRX | IPX | Inter-PLMN transit | Diameter/HTTP/2 |

---

### Wi-Fi Roaming

```mermaid
graph TD
    subgraph Legacy[Legacy Roaming]
        L1[Open System Auth]
        L1 --> L2[Association Request/Response]
        L2 --> L3[4-Way Handshake]
        L3 --> L4[DHCP Renew]
        NoteL[100-500 ms, disrupts TCP]
    end

    subgraph OKC[Opportunistic Key Caching (OKC)]
        O1[PMK Cached at AP]
        O1 --> O2[Reassociation + 4-Way (short)]
        O2 --> O3[PMKSA used]
        NoteO[Vendor-specific, no standard]
    end

    subgraph FastBSS[802.11r (Fast BSS Transition)]
        F1[FT: Over-the-Air / Over-the-DS]
        F1 --> F2[Initial Mobility Domain Setup]
        F2 --> F3[Reassociation: R0KH/R1KH]
        F3 --> F4[PTK derived from PMK-R0/R1]
        F4 --> F5[No 4-Way, Fast Reauth]
        NoteF[Standard, ~20-50 ms]
    end

    subgraph Enhancements[802.11k/v/ai]
        K[802.11k: RRM<br/>Neighbor Report, Beacon Request]
        V[802.11v: BTM<br/>BSS Transition Management]
        AI[802.11ai: FILS<br/>Fast Initial Link Setup]
        MBO[MBO/OCE<br/>Multi-Band Operation]
    end

    Legacy --> OKC
    OKC --> FastBSS
    FastBSS --> Enhancements
    style Legacy fill:#ffcdd2
    style OKC fill:#fff3e0
    style FastBSS fill:#c8e6c9
    style Enhancements fill:#e3f2fd
```

| Standard | Feature | Benefit |
|----------|---------|---------|
| **802.11r (FT)** | Fast BSS Transition | Pre-auth, key hierarchy (PMK-R0/R1), <50 ms |
| **802.11k** | Radio Resource Management | Neighbor reports, channel load, beacon requests |
| **802.11v** | BSS Transition Management | AP-directed roaming, load balancing |
| **802.11ai (FILS)** | Fast Initial Link Setup | Pre-shared key via DH, <100 ms initial connect |
| **802.11az** | Next Gen Positioning | Ranging for seamless roaming decisions |
| **MBO/OCE** | Multi-band Operation | Cell preference, non-preferred channel reporting |

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **Cellular Architecture** | [10.4](../04-cellular-architecture/README.md) | GTP, S1/N3, handover procedures |
| **5G Deep Dive** | [10.5](../05-5g-deep-dive/README.md) | Conditional HO, DAPS HO, network slicing roaming |
| **Network Layer/IP** | [Module 05](../05-network-layer/README.md) | Mobile IP, tunneling, IPv6 |
| **Transport Layer** | [Module 07](../07-transport-layer/README.md) | TCP behavior during handover, MPTCP |
| **Internet Architecture** | [Module 15](../15-modern-internet-architecture/README.md) | Inter-PLMN, IPX, GRX, peering |
| **Wi-Fi Evolution** | [10.2](../02-wifi-evolution/README.md) | 802.11r/k/v/ai roaming enhancements |

---

## 🧪 Hands-On: Mobile IPv6 Lab (Linux)

```bash
# Enable Mobile IPv6 on Linux (mip6d - UMIP)
sudo apt install umip

# Configure Home Agent (HA)
cat > /etc/mip6d.conf <<EOF
HomeAgent
Interface "eth0" {
    HomeLinkPrefix 2001:db8:1::/64
}
EOF

# Configure Mobile Node (MN)
cat > /etc/mip6d.conf <<EOF
MobileNode
HomeAddress 2001:db8:1::100
HomeAgentAddress 2001:db8:1::1
Interface "wlan0" {
    CareOfAddress auto
}
EOF

# Start
sudo systemctl start mip6d

# Test binding update
mip6dctl binding
```

---

## 📋 Summary Checklist

- [ ] **Mobile IPv4**: HA, FA, CoA, IP-in-IP tunnel, triangle routing, limitations
- [ ] **Mobile IPv6**: No FA, route optimization, binding updates, CGA/HBA security
- [ ] **PMIPv6**: MAG/LMA, network-based mobility, no client stack, HNP
- [ ] **GTP**: GTPv2-C (control), GTPv1-U (user), TEID, S1/S5/S8/N3/N9 interfaces
- [ ] **Handover**: Hard (break-before-make), Soft (CDMA), X2/NG, Conditional, DAPS
- [ ] **Roaming**: Home-routed vs LBO, 5G SEPP/N32/N33/PRINS, IPX
- [ ] **Wi-Fi Roaming**: 802.11r (FT), 11k/v/ai, OKC, FILS, MBO

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| [RFC 6275](https://datatracker.ietf.org/doc/rfc6275/) | RFC | Mobile IPv6 |
| [RFC 5213](https://datatracker.ietf.org/doc/rfc5213/) | RFC | Proxy Mobile IPv6 |
| [3GPP TS 29.274](https://www.3gpp.org/ftp/Specs/latest/Rel-18/29_series/) | Standard | GTPv2-C |
| [3GPP TS 29.281](https://www.3gpp.org/ftp/Specs/latest/Rel-18/29_series/) | Standard | GTPv1-U |
| [3GPP TS 23.401](https://www.3gpp.org/ftp/Specs/latest/Rel-18/23_series/) | Standard | 4G Roaming |
| [3GPP TS 23.502](https://www.3gpp.org/ftp/Specs/latest/Rel-18/23_series/) | Standard | 5G Roaming (N32, SEPP) |
| [802.11r-2008](https://standards.ieee.org/ieee/802.11r/) | Standard | Fast BSS Transition |

---

> **"The best handover is the one the user never notices. Conditional HO and DAPS in 5G finally make that possible at cellular scale."** — *Next: [Satellite Networks](../07-satellite-networks/README.md)*