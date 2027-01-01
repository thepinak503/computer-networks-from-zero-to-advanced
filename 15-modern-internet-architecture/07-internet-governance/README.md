[Home](../../README.md)
> [Module 15: Modern Internet Architecture](../README.md)
> 07. Internet Governance

[← Previous Topic](../06-internet-measurement-atlas/README.md)
[Module Index](../README.md)
[Next Topic →](../08-web-performance-core-web-vitals/README.md)

---

# 07. Internet Governance

[Home](../../README.md) > [Module 15](../README.md) > Internet Governance

---

## Overview

Internet governance is the **shared principles, norms, rules, decision-making procedures, and programs that shape the evolution and use of the Internet**. It operates through a **multi-stakeholder model** involving governments, private sector, civil society, technical community, and academia—distinct from traditional intergovernmental treaty models.

---

## Governance Ecosystem Map

```mermaid
graph TB
    subgraph "Technical Coordination"
        IANA[IANA Functions<br/>ICANN PTI]
        IETF[IETF<br/>Standards Development]
        IAB[IAB<br/>Architectural Oversight]
        IRTF[IRTF<br/>Research]
        RIR[RIRs<br/>Number Resources]
        W3C[W3C<br/>Web Standards]
    end

    subgraph "Policy & Coordination"
        ICANN[ICANN<br/>Names + Numbers Policy]
        GAC[GAC<br/>Governmental Advisory]
        IGF[IGF<br/>Internet Governance Forum]
        WSIS[WSIS Process<br/>UN Follow-up]
        NETmundial[NETmundial<br/>Multi-stakeholder Statement]
    end

    subgraph "Operational Community"
        NOG[NOGs<br/>Network Operator Groups]
        IXP[IXP Associations<br/>Euro-IX, APIX, etc.]
        MANRS[MANRS<br/>Routing Security]
        DNSOPS[DNS-OARC<br/>DNS Operations]
        SEC[Security Community<br/>FIRST, TF-CSIRT]
    end

    subgraph "Stakeholder Groups"
        GOV[Governments]
        PS[Private Sector<br/>ISPs, Tech, CDNs]
        CS[Civil Society<br/>Rights, Access]
        TECH[Technical Community]
        ACAD[Academia]
    end

    GOV --> ICANN
    PS --> ICANN
    CS --> ICANN
    TECH --> ICANN
    ACAD --> ICANN

    ICANN --> IANA
    ICANN --> GAC
    IETF --> IAB
    RIR --> IANA
```

---

## Key Organizations

### ICANN (Internet Corporation for Assigned Names and Numbers)
- **Role**: Coordinate global DNS, IP addresses, protocol parameters
- **Model**: Multi-stakeholder, bottom-up consensus
- **Key Functions**:
  - **IANA Functions** (via PTI): Root zone management, .int/.arpa, protocol parameters
  - **gTLD Policy**: New gTLD program, registry/registrar contracts
  - **Policy Development**: GNSO (generic names), ccNSO (country codes), ASO (addresses)

### RIRs (Regional Internet Registries)
| RIR | Region | Established |
|-----|--------|-------------|
| **ARIN** | North America | 1997 |
| **RIPE NCC** | Europe, Middle East, Central Asia | 1992 |
| **APNIC** | Asia-Pacific | 1993 |
| **LACNIC** | Latin America & Caribbean | 2002 |
| **AFRINIC** | Africa | 2005 |

- **Function**: Allocate IPv4/IPv6/ASNs, maintain whois, reverse DNS
- **Policy**: Open bottom-up process (anyone can participate)
- **Coordination**: NRO (Number Resource Organization) for global policy

### IETF (Internet Engineering Task Force)
- **Mission**: "Make the Internet work better" via open standards
- **Structure**: Areas → Working Groups → BoFs
- **Output**: RFCs (Standards Track, BCP, Informational, Experimental)
- **Governance**: IESG (engineering), IAB (architecture), ISOC (legal home)

---

## Multi-Stakeholder Model

### Principles (NETmundial 2014, Tunis Agenda 2005)
1. **Inclusivity**: All affected stakeholders can participate
2. **Transparency**: Open processes, documented decisions
3. **Accountability**: Mechanisms for review and redress
4. **Consensus-driven**: Rough consensus, not voting
5. **Distributed**: No single point of control
6. **Subsidiarity**: Decisions at lowest effective level

### Stakeholder Roles

| Group | Participation Mechanism | Influence |
|-------|------------------------|-----------|
| **Governments** | GAC (ICANN), ITU, UN processes | Policy sovereignty, public interest |
| **Private Sector** | ICANN constituencies, IETF, W3C | Investment, implementation, innovation |
| **Civil Society** | ICANN ALAC/NCUC, IGF, rights orgs | Human rights, access, inclusion |
| **Technical Community** | IETF, RIRs, NOGs, operators | Protocol design, operations, security |
| **Academia** | IRTF, research grants, IGF | Long-term research, measurement |

---

## Internet Governance Forum (IGF)

- **Mandate**: UN Secretary-General (WSIS 2005), renewed 2015, 2025
- **Format**: Annual global meeting + national/regional IGFs (NRIs)
- **Role**: **Dialogue only** — no binding decisions
- **Themes**: Access, security, human rights, development, fragmentation
- **Output**: Chair summaries, best practices, community building

---

## Current Governance Challenges

### 1. Fragmentation / Splinternet

```mermaid
graph TB
    GLOBAL[Global Internet<br/>Interoperable, Open] -->|Technical| FRAG_TECH[Technical Fragmentation<br/>Protocol divergence,<br/>incompatible standards]
    GLOBAL -->|Policy| FRAG_POL[Policy Fragmentation<br/>Data localization,<br/>content blocking]
    GLOBAL -->|Commercial| FRAG_COM[Commercial Fragmentation<br/>Walled gardens,<br/>proprietary protocols]
    GLOBAL -->|Geopolitical| FRAG_GEO[Geopolitical Fragmentation<br/>National internets,<br/>sovereign control]
```

| Dimension | Examples |
|-----------|----------|
| **Technical** | China's IPv9 proposal, Russia's Runet, alternative root systems |
| **Policy** | GDPR (EU), Data Localization (Russia, China, India), CLOUD Act (US) |
| **Commercial** | Facebook Free Basics, Apple Private Relay, Google QUIC deployment |
| **Geopolitical** | Great Firewall, Runet sovereignty law, Iran's National Information Network |

### 2. Cybersecurity & Critical Infrastructure
- **Supply chain attacks** (SolarWinds, Log4j)
- **Ransomware** on critical infrastructure
- **State-sponsored** APTs, espionage
- **Governance response**: Paris Call, UN GGE/OEWG norms, CISA directives

### 3. Emerging Technologies
| Technology | Governance Questions |
|------------|---------------------|
| **AI/ML** | Training data, bias, automated content moderation |
| **IoT** | Security standards, botnet liability, spectrum |
| **Blockchain/Web3** | Naming (ENS, Handshake), identity, regulation |
| **Quantum** | Post-quantum crypto transition, export controls |
| **Satellite Mega-constellations** | Spectrum, orbital debris, jurisdiction (Starlink, Kuiper) |

### 4. Human Rights & Content
- **Encryption** vs. lawful access (EARN IT, UK Online Safety Bill)
- **Content moderation** at scale (Section 230, DSA, network enforcement)
- **Digital divide** — meaningful access (UN SDG 9.c)
- **Surveillance** — state and commercial (Pegasus, data brokers)

---

## Standards Governance

### IETF Process

```mermaid
graph LR
    IDEA[Idea / Problem] --> BOF[BoF: Birds of Feather]
    BOF --> WG[Working Group Formed]
    WG --> ID[Internet-Draft<br/>Individual or WG]
    ID --> REVIEW[WG Review<br/>Iterate]
    REVIEW --> WGLC[WG Last Call]
    WGLC --> IESG[IESG Review<br/>Technical, IANA, Security]
    IESG --> IETFLC[IETF Last Call]
    IETFLC --> APPROVE[IESG Approval]
    APPROVE --> RFC[RFC Editor<br/>Publish RFC]
```

### Consensus Model
- **Rough Consensus**: "Humming" in room, mailing list discussion
- **Not Voting**: No majority rule; objections must be technically addressed
- **Appeal**: To IESG → IAB → ISOC Board (rare)

---

## Internet Number Resource Governance

### IPv4 Exhaustion & Transfer Policies
- **RIR Policies**: Needs-based allocation → transfer markets
- **Inter-RIR Transfers**: ARIN↔RIPE↔APNIC (specified transfer policies)
- **IPv6 Deployment**: Global policy for /32 minimum allocation

### ASN Governance
- **32-bit ASNs**: Standard since 2007 (RFC 4893)
- **Assignment**: RIRs via needs justification
- **Transfer**: Similar to IPv4 policies

---

## Governance Participation Guide

### For Network Engineers/Operators

| Venue | Why Participate | How to Start |
|-------|-----------------|--------------|
| **RIR Meetings** | Number policy, RPKI, IPv6 | Attend (free), join mailing lists |
| **NOGs (NANOG, RIPE, APRICOT, etc.)** | Operations, peering, security | Attend, present, join PC |
| **IETF** | Protocol standards affecting you | Join WG mailing list, attend |
| **MANRS** | Routing security baseline | Join, implement, audit |
| **ICANN** | DNS policy, gTLDs, root ops | Remote participation, ALAC |
| **IGF** | Policy dialogue, rights | Attend national/regional IGF |

### Effective Participation
- [ ] **Listen first**: Understand culture, history, players
- [ ] **Contribute technically**: Data, measurements, implementation experience
- [ ] **Build relationships**: Consensus requires trust
- [ ] **Document positions**: Written comments, position papers
- [ ] **Follow through**: Implement, test, report back

---

## Future Governance Trends

| Trend | Implication |
|-------|-------------|
| **AI in Governance** | Automated content moderation, policy analysis, abuse detection |
| **Digital Sovereignty** | National data laws, local infrastructure mandates |
| **Decentralized Governance** | DAOs for protocol governance (e.g., Ethereum, ICANN DAO experiments) |
| **Environmental Sustainability** | Green Internet standards, carbon-aware routing |
| **Digital Public Infrastructure** | GovStack, DPI standards, interoperable ID/payments |
| **UN Global Digital Compact** | 2024 Summit outcome, multi-stakeholder governance framework |

---

## Further Reading

- **NETmundial Statement** — <https://netmundial.br/> (2014 multi-stakeholder principles)
- **Tunis Agenda** — WSIS 2005 (IGF mandate)
- **ICANN Bylaws** — <https://icann.org/resources/pages/governance/bylaws-en>
- **IETF Tao** — <https://www.ietf.org/tao/> (Guide to IETF)
- **RIPE NCC Governance** — <https://www.ripe.net/about-us/governance>
- **MANRS** — <https://manrs.org/> (Routing security norms)
- **Internet Governance Forum** — <https://intgovforum.org/>
- **Global Commission on Internet Governance** — "One Internet" report (2016)
- **DeNardis** — "The Global War for Internet Governance" (2014)
- **Mueller** — "Networks and States: The Global Politics of Internet Governance" (2010)

---

## Summary

| Layer | Governance Mechanism | Key Bodies |
|-------|---------------------|------------|
| **Names (DNS)** | Multi-stakeholder policy | ICANN, GNSO, ccNSO, GAC |
| **Numbers (IP/ASN)** | Bottom-up RIR policy | RIRs, NRO, ASO |
| **Protocols** | Rough consensus, running code | IETF, IAB, IESG, ISOC |
| **Operations** | Voluntary norms, peer pressure | MANRS, NOGs, IXP associations |
| **Policy/Law** | National + international law | Governments, ITU, UN, IGF |
| **Human Rights** | Advocacy, norms, law | Civil society, IGF, UN HRC |

---

*Previous: [06. Internet Measurement & Atlas](../06-internet-measurement-atlas/README.md) | Next: [08. Web Performance & Core Web Vitals](../08-web-performance-core-web-vitals/README.md)*

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Network Security (Module 09)](../09-network-security/README.md) | Compliance | Standards |
| [Application Layer (Module 08)](../08-application-layer/README.md) | Emerging | Protocol standards |
| [Emerging Networking (Module 17)](../17-emerging-networking/README.md) | Quantum | Quantum standards |


<div align="center">
**[⬆ Back to Top](#07-internet-governance)** | **[📖 Module Index](../README.md)** | **[← Previous](../06-internet-measurement-atlas/README.md)** | **[Next →](../08-web-performance-core-web-vitals/README.md)**
</div>
