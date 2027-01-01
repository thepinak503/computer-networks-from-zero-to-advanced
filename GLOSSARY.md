# Glossary — Computer Networks: Zero to Advanced

> **Purpose**: Authoritative definitions for all technical terms used across the repository.  
> **Scope**: Every term defined at first use in any module should have an entry here.  
> **Format**: `Term` — Definition. *See also: [Related Term](link), [Module XX](link)*  
> **Conventions**: 
> - Acronyms expanded at first mention: `Transmission Control Protocol (TCP)`
> - Layer references: `(L2)`, `(L3)`, `(L4)`, `(L7)`
> - RFC references: `[RFC 791]`
> - Cross-links to modules: `[Module 05](../05-network-layer/README.md)`

---

## 🔤 Alphabetical Index

### A

**Access Control List (ACL)** — Ordered list of permit/deny rules applied to traffic for filtering. Applied inbound/outbound on interfaces. *See also: [Firewall], [Module 09](../09-network-security/README.md), [Module 11](../11-network-devices-and-infrastructure/README.md)*

**Acknowledgment (ACK)** — Signal from receiver to sender confirming successful receipt of data. In TCP: cumulative acknowledgment of next expected sequence number. *See also: [TCP], [Selective Acknowledgment (SACK)], [Module 07](../07-transport-layer/README.md)*

**Address Resolution Protocol (ARP)** — L2/L3 protocol mapping IPv4 addresses to MAC addresses on broadcast domains. Stateless, no authentication (vulnerable to spoofing). [RFC 826]. *See also: [NDP], [Gratuitous ARP], [Proxy ARP], [Module 04](../04-data-link-layer/README.md), [Module 05](../05-network-layer/README.md)*

**Anycast** — Addressing method where single IP assigned to multiple interfaces; traffic routed to nearest (by routing metric). Used for DNS root servers, CDN edges. *See also: [Unicast], [Multicast], [Module 05](../05-network-layer/README.md), [Module 15](../15-modern-internet-architecture/README.md)*

**Application Layer (L7)** — Top layer of TCP/IP model. Protocols: HTTP, DNS, TLS, SMTP, SSH, etc. Provides services directly to user applications. *See also: [Module 08](../08-application-layer/README.md)*

**Autonomous System (AS)** — Collection of IP networks under single administrative control with unified routing policy. Identified by AS Number (ASN). *See also: [BGP], [ASN], [Module 06](../06-routing/README.md), [Module 15](../15-modern-internet-architecture/README.md)*

**Autonomous System Number (ASN)** — Unique identifier for an AS. 16-bit (1-65535) or 32-bit (RFC 4893). Public vs private ranges. *See also: [Autonomous System (AS)], [Module 06](../06-routing/README.md)*

### B

**Bandwidth** — Maximum data transfer capacity of a link, measured in bits per second (bps). Not synonymous with throughput. *See also: [Throughput], [Latency], [Module 03](../03-physical-layer/README.md), [Module 12](../12-network-performance/README.md)*

**BGP (Border Gateway Protocol)** — Path vector EGP routing protocol between ASes. Policy-driven, not metric-driven. Runs over TCP port 179. [RFC 4271, RFC 9293]. *See also: [IGP], [EBGP], [IBGP], [Module 06](../06-routing/README.md), [Module 15](../15-modern-internet-architecture/README.md)*

**BGPsec** — BGP security extension adding cryptographic validation of AS_PATH. [RFC 8205]. *See also: [BGP], [RPKI], [Module 06](../06-routing/README.md), [Module 09](../09-network-security/README.md)*

**Bit** — Binary digit (0 or 1). Fundamental unit of information. Physical layer transmits bits as signals. *See also: [Baud], [Symbol], [Module 03](../03-physical-layer/README.md)*

**Border Gateway Protocol (BGP)** — See **BGP**.

**Bridge** — L2 device connecting network segments, forwarding frames based on MAC learning. Transparent bridge vs source-route bridge. *See also: [Switch], [Spanning Tree Protocol], [Module 04](../04-data-link-layer/README.md), [Module 11](../11-network-devices-and-infrastructure/README.md)*

**Broadcast** — One-to-all delivery within a broadcast domain (L2: FF:FF:FF:FF:FF:FF; L3: 255.255.255.255 or directed broadcast). *See also: [Broadcast Domain], [Multicast], [Module 04](../04-data-link-layer/README.md)*

**Broadcast Domain** — Set of devices receiving each other's broadcast frames. Bounded by routers (L3) or VLANs (L2). *See also: [Collision Domain], [VLAN], [Module 04](../04-data-link-layer/README.md)*

**Bufferbloat** — Excessive buffering in network devices causing high latency under load. Mitigated by AQM (CoDel, PIE, FQ-CoDel). *See also: [AQM], [CoDel], [Latency], [Module 12](../12-network-performance/README.md)*

**Byte** — 8 bits. Standard unit for measuring data volumes, memory, throughput (B/s vs bps). *See also: [Octet], [Module 02](../02-network-models/README.md)*

### C

**CIDR (Classless Inter-Domain Routing)** — IP addressing scheme replacing classful networks. Notation: `192.168.0.0/16` (prefix length). Enables aggregation, VLSM. [RFC 4632]. *See also: [Subnetting], [VLSM], [Module 05](../05-network-layer/README.md)*

**Circuit Switching** — Dedicated end-to-end path reserved for session duration. Guaranteed bandwidth, connection setup/teardown overhead. Telephone network model. *See also: [Packet Switching], [Module 01](../01-network-types-and-architectures/README.md)*

**Classless Inter-Domain Routing (CIDR)** — See **CIDR**.

**Collision Domain** — Network segment where packet collisions can occur. Hubs = single collision domain; switches = per-port. *See also: [Broadcast Domain], [CSMA/CD], [Module 04](../04-data-link-layer/README.md)*

**Congestion Control** — End-to-end mechanisms preventing network overload. TCP: AIMD, slow start, congestion avoidance, fast recovery. [RFC 5681, RFC 9002]. *See also: [Flow Control], [AQM], [Module 07](../07-transport-layer/README.md), [Module 12](../12-network-performance/README.md)*

**Connection-Oriented** — Communication requiring connection establishment before data transfer (stateful). Examples: TCP, SCTP, virtual circuits. *See also: [Connectionless], [Three-Way Handshake], [Module 07](../07-transport-layer/README.md)*

**Connectionless** — Communication without prior setup; each packet routed independently (stateless). Examples: IP, UDP, ICMP. *See also: [Connection-Oriented], [Datagram], [Module 01](../01-network-types-and-architectures/README.md)*

**Control Plane** — Network functions making forwarding decisions: routing protocols, ARP/NDP, management plane. Runs on CPU. *See also: [Data Plane], [Management Plane], [Module 06](../06-routing/README.md), [Module 11](../11-network-devices-and-infrastructure/README.md)*

**CRL (Certificate Revocation List)** — List of revoked X.509 certificates signed by CA. Alternative: OCSP. *See also: [PKI], [OCSP], [Module 09](../09-network-security/README.md)*

**CSMA/CD (Carrier Sense Multiple Access / Collision Detection)** — Half-duplex Ethernet MAC protocol. Listen before transmit; detect collision; back off exponentially. Obsolete in full-duplex switched Ethernet. *See also: [CSMA/CA], [Ethernet], [Module 04](../04-data-link-layer/README.md)*

**CSMA/CA (Carrier Sense Multiple Access / Collision Avoidance)** — Wi-Fi MAC protocol. Avoid collisions via RTS/CTS, random backoff, ACKs. *See also: [CSMA/CD], [802.11], [Module 04](../04-data-link-layer/README.md), [Module 10](../10-wireless-and-mobile-networks/README.md)*

### D

**Data Link Layer (L2)** — Layer 2 of OSI/TCP/IP. Framing, MAC addressing, error detection, flow control, media access. Protocols: Ethernet, 802.11, PPP, HDLC. *See also: [Module 04](../04-data-link-layer/README.md)*

**Data Plane** — Packet forwarding path: lookup, modify, transmit. Runs on ASIC/NPU/DPU for line-rate performance. *See also: [Control Plane], [Forwarding], [Module 11](../11-network-devices-and-infrastructure/README.md)*

**Datagram** — Self-contained packet in connectionless service. No sequencing, no guaranteed delivery. IP packets, UDP segments. *See also: [Connectionless], [Packet], [Module 01](../01-network-types-and-architectures/README.md)*

**Decapsulation** — Removing headers/trailers as packet moves up protocol stack. Reverse of encapsulation. *See also: [Encapsulation], [Module 02](../02-network-models/README.md)*

**DHCP (Dynamic Host Configuration Protocol)** — Automated IP address assignment. Client-server: DISCOVER → OFFER → REQUEST → ACK. Lease management, options. [RFC 2131, RFC 8415]. *See also: [BOOTP], [DHCPv6], [Module 05](../05-network-layer/README.md)*

**Dijkstra's Algorithm** — Shortest path first (SPF) algorithm used by link-state protocols (OSPF, IS-IS). Computes tree from single source. O((E+V) log V) with priority queue. *See also: [OSPF], [IS-IS], [Link State], [Module 06](../06-routing/README.md)*

**Directed Broadcast** — Broadcast to all hosts in specific subnet (e.g., 192.168.1.255/24). Often disabled for security. *See also: [Broadcast], [Smurf Attack], [Module 05](../05-network-layer/README.md)*

**Distance Vector** — Routing algorithm where routers share distance (metric) to destinations with neighbors. Bellman-Ford. Examples: RIP, EIGRP. *See also: [Link State], [Path Vector], [Module 06](../06-routing/README.md)*

**DNS (Domain Name System)** — Hierarchical, distributed naming system mapping domain names to IP addresses (and more). UDP/TCP port 53. *See also: [DNSSEC], [DoH], [DoT], [Module 08](../08-application-layer/README.md)*

**DNSSEC (DNS Security Extensions)** — Cryptographic authentication of DNS responses. RRSIG, DNSKEY, DS, NSEC/NSEC3 records. [RFC 4033/4034/4035]. *See also: [DNS], [Module 08](../08-application-layer/README.md), [Module 09](../09-network-security/README.md)*

**DoH (DNS over HTTPS)** — DNS queries/responses encapsulated in HTTPS. Privacy, bypasses local DNS policy. [RFC 8484]. *See also: [DNS], [DoT], [Module 08](../08-application-layer/README.md)*

**DoT (DNS over TLS)** — DNS over TLS (port 853). Encrypted, authenticated. [RFC 7858]. *See also: [DNS], [DoH], [Module 08](../08-application-layer/README.md)*

**DSCP (Differentiated Services Code Point)** — 6-bit field in IP header (TOS byte) for QoS classification. Values: EF (46), AF41 (34), CS0-CS7. [RFC 2474]. *See also: [QoS], [DiffServ], [Module 12](../12-network-performance/README.md)*

**Dual Stack** — Running IPv4 and IPv6 simultaneously on same interfaces. Primary transition mechanism. *See also: [IPv6 Transition], [Module 05](../05-network-layer/README.md)*

### E

**EBGP (External BGP)** — BGP peering between different ASes. TTL=1 by default, next-hop unchanged. *See also: [IBGP], [BGP], [Module 06](../06-routing/README.md)*

**ECMP (Equal-Cost Multi-Path)** — Forwarding packets over multiple equal-cost paths. Per-flow hashing (5-tuple). *See also: [Load Balancing], [Module 06](../06-routing/README.md), [Module 15](../15-modern-internet-architecture/README.md)*

**ECN (Explicit Congestion Notification)** — IP/TCP mechanism signaling congestion without loss. ECT(0)/ECT(1) set by sender, CE marked by router. [RFC 3168]. *See also: [Congestion Control], [AQM], [Module 07](../07-transport-layer/README.md), [Module 12](../12-network-performance/README.md)*

**Ethernet** — Family of L2 wired LAN technologies (IEEE 802.3). CSMA/CD (half-duplex), frames, MAC addresses, FCS. Speeds: 10M–800G. *See also: [IEEE 802.3], [Frame], [MAC Address], [Module 03](../03-physical-layer/README.md), [Module 04](../04-data-link-layer/README.md)*

**Encapsulation** — Adding headers/trailers as data moves down protocol stack. Each layer wraps upper-layer PDU. *See also: [Decapsulation], [PDU], [Module 02](../02-network-models/README.md)*

**EPL (Ethernet Private Line)** — Point-to-point Ethernet service. *See also: [EVPL], [E-Line], [Module 14](../14-virtualization-and-cloud-networking/README.md)*

**EVPL (Ethernet Virtual Private Line)** — Point-to-multipoint Ethernet service with VLAN multiplexing. *See also: [EPL], [Module 14](../14-virtualization-and-cloud-networking/README.md)*

**EVPN (Ethernet VPN)** — BGP-based control plane for L2VPN/L3VPN. MAC/IP advertisement via BGP MP-BGP. [RFC 7432]. *See also: [VXLAN], [MPLS], [Module 14](../14-virtualization-and-cloud-networking/README.md), [Module 16](../16-advanced-networking/README.md)*

### F

**FCS (Frame Check Sequence)** — 32-bit CRC at end of Ethernet frame for error detection. Polynomial: 0x04C11DB7. *See also: [CRC], [Ethernet], [Module 04](../04-data-link-layer/README.md)*

**Flow Control** — Receiver telling sender to slow down. TCP: sliding window (rwnd). L2: PAUSE frames (802.3x), PFC (802.1Qbb). *See also: [Congestion Control], [TCP Window], [Module 04](../04-data-link-layer/README.md), [Module 07](../07-transport-layer/README.md)*

**Forwarding** — Data plane operation: receive packet → lookup destination → transmit out egress interface. *See also: [Routing], [Data Plane], [FIB], [Module 06](../06-routing/README.md), [Module 11](../11-network-devices-and-infrastructure/README.md)*

**Forwarding Information Base (FIB)** — Optimized forwarding table derived from RIB. Used by data plane for line-rate lookup. *See also: [RIB], [Forwarding], [Module 06](../06-routing/README.md), [Module 11](../11-network-devices-and-infrastructure/README.md)*

**Fragmentation** — Splitting packet into smaller pieces to fit MTU. IPv4: router or sender (DF=0). IPv6: sender only (no router fragmentation). *See also: [MTU], [PMTUD], [Module 05](../05-network-layer/README.md)*

**Frame** — L2 Protocol Data Unit. Header + Payload + Trailer (FCS). Ethernet frame: Preamble + SFD + Dst MAC + Src MAC + EtherType + Payload + FCS. *See also: [Packet], [Segment], [Module 04](../04-data-link-layer/README.md)*

**Fully Qualified Domain Name (FQDN)** — Complete domain name including all labels to root (e.g., `www.example.com.`). Trailing dot = absolute. *See also: [DNS], [Module 08](../08-application-layer/README.md)*

### G

**Gateway** — Device connecting networks with different protocols/architectures. Default gateway = router for non-local traffic. *See also: [Router], [Module 01](../01-network-types-and-architectures/README.md), [Module 05](../05-network-layer/README.md)*

**Gratuitous ARP** — Unsolicited ARP Reply (sender IP = target IP). Used for duplicate address detection, MAC update notification. *See also: [ARP], [DAD], [Module 05](../05-network-layer/README.md)*

**gRPC** — High-performance RPC framework using HTTP/2, Protocol Buffers. Unary, server/client/bidirectional streaming. *See also: [HTTP/2], [Protobuf], [Module 08](../08-application-layer/README.md)*

### H

**Half-Duplex** — Communication in one direction at a time. Shared medium (hub, Wi-Fi). CSMA/CD or CSMA/CA required. *See also: [Full-Duplex], [Module 03](../03-physical-layer/README.md), [Module 04](../04-data-link-layer/README.md)*

**Handshake** — Protocol exchange establishing connection/state. TCP: 3-way (SYN, SYN-ACK, ACK). TLS: 1-RTT or 0-RTT. *See also: [Three-Way Handshake], [TLS Handshake], [Module 07](../07-transport-layer/README.md), [Module 08](../08-application-layer/README.md)*

**Header** — Control information prepended to payload at each layer. Contains addresses, flags, length, checksums, options. *See also: [Trailer], [Payload], [Module 02](../02-network-models/README.md)*

**Hop** — Single router-to-router traversal. TTL/Hop Limit decremented each hop. *See also: [TTL], [Traceroute], [Module 05](../05-network-layer/README.md)*

**Host** — End system (computer, phone, IoT device) with IP address. Not a router/switch. *See also: [Node], [Module 00](../00-introduction/README.md)*

**HTTP (Hypertext Transfer Protocol)** — Application protocol for web. Request/response, stateless. Versions: 1.1, 2, 3. *See also: [HTTPS], [TLS], [Module 08](../08-application-layer/README.md)*

**HTTPS** — HTTP over TLS. Encrypted, authenticated. Port 443. *See also: [HTTP], [TLS], [Module 08](../08-application-layer/README.md), [Module 09](../09-network-security/README.md)*

**Hub** — L1 repeater. Single collision domain, single broadcast domain. Obsolete. *See also: [Switch], [Repeater], [Module 04](../04-data-link-layer/README.md), [Module 11](../11-network-devices-and-infrastructure/README.md)*

### I

**IANA (Internet Assigned Numbers Authority)** — Coordinates global IP addressing, ASNs, protocol parameters, DNS root. Operated by ICANN. *See also: [ICANN], [RIR], [Module 05](../05-network-layer/README.md), [Module 15](../15-modern-internet-architecture/README.md)*

**ICANN (Internet Corporation for Assigned Names and Numbers)** — Non-profit managing DNS root, IP allocation, protocol parameters. *See also: [IANA], [RIR], [Module 15](../15-modern-internet-architecture/README.md)*

**ICMP (Internet Control Message Protocol)** — L3 control/error messaging. Echo request/reply (ping), Destination Unreachable, Time Exceeded, Redirect. IPv4 [RFC 792], IPv6 [RFC 4443]. *See also: [Ping], [Traceroute], [Module 05](../05-network-layer/README.md)*

**IEEE 802.3** — Ethernet standard family. Defines PHY, MAC, framing, auto-negotiation. *See also: [Ethernet], [Module 03](../03-physical-layer/README.md), [Module 04](../04-data-link-layer/README.md)*

**IEEE 802.11** — Wi-Fi standard family. Defines PHY (a/b/g/n/ac/ax/be), MAC (DCF, PCF, QoS, mesh). *See also: [Wi-Fi], [Module 04](../04-data-link-layer/README.md), [Module 10](../10-wireless-and-mobile-networks/README.md)*

**IEEE 802.1Q** — VLAN tagging standard. 4-byte tag inserted after Src MAC: TPID (0x8100) + TCI (PCP+DEI+VID). *See also: [VLAN], [Trunk], [Module 04](../04-data-link-layer/README.md), [Module 14](../14-virtualization-and-cloud-networking/README.md)*

**IGP (Interior Gateway Protocol)** — Routing protocol within single AS. Examples: OSPF, IS-IS, RIP, EIGRP. *See also: [EGP], [BGP], [Module 06](../06-routing/README.md)*

**IP (Internet Protocol)** — L3 protocol for addressing and routing packets across networks. IPv4 [RFC 791], IPv6 [RFC 8200]. Best-effort, connectionless. *See also: [IPv4], [IPv6], [Module 05](../05-network-layer/README.md)*

**IP Address** — Numerical label identifying network interface. IPv4: 32-bit (dotted decimal). IPv6: 128-bit (hex colon-separated). *See also: [IPv4 Address], [IPv6 Address], [Module 05](../05-network-layer/README.md)*

**IPsec (IP Security)** — L3 security suite: AH (authentication), ESP (encryption+auth), IKE (key exchange). Transport/tunnel mode. [RFC 4301, 4303]. *See also: [AH], [ESP], [IKE], [Module 05](../05-network-layer/README.md), [Module 09](../09-network-security/README.md)*

**IPv4** — Internet Protocol version 4. 32-bit addresses (~4.3B). Header: 20-60 bytes. [RFC 791]. *See also: [IPv6], [Module 05](../05-network-layer/README.md)*

**IPv6** — Internet Protocol version 6. 128-bit addresses (~3.4×10³⁸). Fixed 40-byte header, extension headers. [RFC 8200]. *See also: [IPv4], [NDP], [SLAAC], [Module 05](../05-network-layer/README.md)*

**IS-IS (Intermediate System to Intermediate System)** — Link-state IGP. Originally OSI CLNP, adapted for IP. TLV-based, hierarchical (Level 1/2). [ISO 10589, RFC 1195]. *See also: [OSPF], [Link State], [Module 06](../06-routing/README.md)*

### J

**Jitter** — Variation in packet arrival time (delay variance). Measured in ms. Critical for real-time (VoIP, video). *See also: [Latency], [QoS], [Module 12](../12-network-performance/README.md)*

### K

**Keepalive** — Periodic message verifying peer reachability. TCP keepalive (idle time, interval, probes). BGP keepalive (60s default). *See also: [TCP], [BGP], [Module 07](../07-transport-layer/README.md), [Module 06](../06-routing/README.md)*

### L

**Label (MPLS)** — 20-bit identifier for forwarding equivalence class (FEC). Stackable. Special labels: 0 (IPv4 Explicit NULL), 3 (Implicit NULL). *See also: [MPLS], [FEC], [Module 16](../16-advanced-networking/README.md)*

**LACP (Link Aggregation Control Protocol)** — Dynamic link aggregation negotiation (IEEE 802.1AX). Active/passive modes. *See also: [Link Aggregation], [Module 04](../04-data-link-layer/README.md), [Module 11](../11-network-devices-and-infrastructure/README.md)*

**Latency** — Time for packet to travel source to destination. Components: propagation, transmission, queuing, processing. Measured in ms. *See also: [Bandwidth], [Throughput], [Jitter], [Module 03](../03-physical-layer/README.md), [Module 12](../12-network-performance/README.md)*

**Layer** — Abstraction boundary in protocol stack. OSI: 7 layers. TCP/IP: 4-5 layers. Each layer provides service to layer above. *See also: [Encapsulation], [Module 02](../02-network-models/README.md)*

**Link** — Physical or logical connection between two nodes. *See also: [Interface], [Module 00](../00-introduction/README.md)*

**Link Aggregation** — Combining multiple physical links into single logical link. Increased bandwidth, redundancy. Static or LACP. *See also: [LACP], [Module 04](../04-data-link-layer/README.md), [Module 11](../11-network-devices-and-infrastructure/README.md)*

**Link State** — Routing algorithm where each router floods topology (link states) to all routers. Each runs SPF independently. Examples: OSPF, IS-IS. *See also: [Distance Vector], [Path Vector], [Dijkstra], [Module 06](../06-routing/README.md)*

**LLDP (Link Layer Discovery Protocol)** — Vendor-neutral L2 neighbor discovery. Advertises chassis/port ID, capabilities, VLAN. [IEEE 802.1AB]. *See also: [CDP], [Module 04](../04-data-link-layer/README.md), [Module 11](../11-network-devices-and-infrastructure/README.md)*

**Load Balancing** — Distributing traffic across multiple paths/servers. L4: 5-tuple hash. L7: content-aware. *See also: [ECMP], [Module 06](../06-routing/README.md), [Module 11](../11-network-devices-and-infrastructure/README.md)*

**Longest Prefix Match (LPM)** — IP forwarding rule: most specific prefix wins. /32 > /24 > /16 > /0. *See also: [Forwarding], [FIB], [Module 05](../05-network-layer/README.md), [Module 06](../06-routing/README.md)*

**LPM (Longest Prefix Match)** — See **Longest Prefix Match**.

### M

**MAC Address (Media Access Control Address)** — 48-bit (EUI-48) or 64-bit (EUI-64) globally unique L2 identifier. OUI (24 bits) + vendor-assigned. *See also: [OUI], [EUI-64], [Module 04](../04-data-link-layer/README.md)*

**Management Plane** — Network device configuration/monitoring: CLI, SNMP, NETCONF, gNMI, SSH. Separate from control/data planes. *See also: [Control Plane], [Data Plane], [Module 11](../11-network-devices-and-infrastructure/README.md), [Module 13](../13-network-management-and-troubleshooting/README.md)*

**Maximum Transmission Unit (MTU)** — Largest packet size (bytes) transmittable without fragmentation. Ethernet: 1500. Jumbo frames: 9000. *See also: [Fragmentation], [PMTUD], [Module 04](../04-data-link-layer/README.md), [Module 05](../05-network-layer/README.md)*

**MPLS (Multiprotocol Label Switching)** — Label-based forwarding. Ingress imposes label, core swaps, egress pops. L3VPN, L2VPN, TE, SR. [RFC 3031]. *See also: [Label], [FEC], [LSP], [Module 16](../16-advanced-networking/README.md)*

**MTU (Maximum Transmission Unit)** — See **Maximum Transmission Unit**.

**Multicast** — One-to-many delivery to group members. IPv4: 224.0.0.0/4. IPv6: ff00::/8. IGMP/MLD for group management. PIM for routing. *See also: [Unicast], [Anycast], [IGMP], [PIM], [Module 05](../05-network-layer/README.md)*

### N

**NAT (Network Address Translation)** — Translating IP addresses/ports. Types: Static, Dynamic, PAT (NAPT). Breaks end-to-end principle. *See also: [PAT], [STUN], [ICE], [Module 05](../05-network-layer/README.md)*

**NDP (Neighbor Discovery Protocol)** — IPv6 replacement for ARP, ICMP redirects, router discovery. NS/NA, RS/RA, DAD. [RFC 4861]. *See also: [ARP], [SLAAC], [Module 05](../05-network-layer/README.md)*

**Network Layer (L3)** — Layer 3 of OSI/TCP/IP. Addressing, routing, forwarding, fragmentation. Protocols: IP, ICMP, routing protocols. *See also: [Module 05](../05-network-layer/README.md)*

**Node** — Any device connected to network (host, router, switch). *See also: [Host], [Module 00](../00-introduction/README.md)*

### O

**OUI (Organizationally Unique Identifier)** — First 24 bits of MAC address, assigned by IEEE to vendor. *See also: [MAC Address], [Module 04](../04-data-link-layer/README.md)*

**OSPF (Open Shortest Path First)** — Link-state IGP. Areas (backbone 0), LSA types 1-11, SPF (Dijkstra). [RFC 2328, RFC 5340]. *See also: [IS-IS], [Link State], [Area], [Module 06](../06-routing/README.md)*

**Overlay Network** — Virtual network built on top of (overlaying) underlay network. Encapsulation: VXLAN, Geneve, GRE. *See also: [Underlay], [VXLAN], [Module 14](../14-virtualization-and-cloud-networking/README.md)*

### P

**Packet** — L3 Protocol Data Unit (IP packet). Header + Payload. *See also: [Frame], [Segment], [Datagram], [Module 05](../05-network-layer/README.md)*

**Path Vector** — Routing algorithm where path (AS sequence) is advertised. Loop detection via AS_PATH. BGP. *See also: [Distance Vector], [Link State], [Module 06](../06-routing/README.md)*

**PAT (Port Address Translation) / NAPT** — NAT mapping multiple private IPs to single public IP using port numbers. *See also: [NAT], [Module 05](../05-network-layer/README.md)*

**Payload** — Actual data carried by protocol unit, excluding headers/trailers. *See also: [Header], [Trailer], [Module 02](../02-network-models/README.md)*

**PFC (Priority-based Flow Control)** — Per-priority PAUSE frames (802.1Qbb). Lossless Ethernet for storage/RoCE. *See also: [Flow Control], [RoCE], [Module 04](../04-data-link-layer/README.md), [Module 14](../14-virtualization-and-cloud-networking/README.md)*

**Physical Layer (L1)** — Layer 1 of OSI. Bits on media: voltages, light, radio. Encoding, modulation, connectors. *See also: [Module 03](../03-physical-layer/README.md)*

**PMTUD (Path MTU Discovery)** — Discovering path MTU by sending packets with DF=1 and listening for ICMP Packet Too Big. [RFC 1191, RFC 8201]. *See also: [MTU], [Fragmentation], [Module 05](../05-network-layer/README.md)*

**Port** — 16-bit transport-layer endpoint identifier. Well-known (0-1023), registered (1024-49151), ephemeral (49152-65535). *See also: [Socket], [Module 07](../07-transport-layer/README.md)*

**Prefix** — Network portion of IP address (CIDR notation). `192.168.0.0/16` = prefix length 16. *See also: [CIDR], [LPM], [Module 05](../05-network-layer/README.md)*

**Protocol** — Formal rules governing communication. Syntax, semantics, synchronization. *See also: [Module 02](../02-network-models/README.md)*

**Protocol Data Unit (PDU)** — Unit of data at specific layer. L1: bit, L2: frame, L3: packet, L4: segment, L5-7: message. *See also: [Frame], [Packet], [Segment], [Module 02](../02-network-models/README.md)*

**Proxy ARP** — Router answering ARP requests for off-subnet destinations. Enables subnetting without host config. Security risk. *See also: [ARP], [Module 05](../05-network-layer/README.md)*

### Q

**QoS (Quality of Service)** — Mechanisms providing differentiated treatment: classification, marking, queuing, scheduling, policing, shaping. *See also: [DiffServ], [IntServ], [DSCP], [Module 12](../12-network-performance/README.md)*

### R

**RADIUS (Remote Authentication Dial-In User Service)** — AAA protocol. UDP 1812/1813. Client-server. Used for 802.1X, VPN. *See also: [AAA], [802.1X], [Module 09](../09-network-security/README.md)*

**RDMA (Remote Direct Memory Access)** — Zero-copy network data transfer between application memories. RoCE, iWARP, InfiniBand. *See also: [RoCE], [Module 14](../14-virtualization-and-cloud-networking/README.md), [Module 16](../16-advanced-networking/README.md)*

**Repeater** — L1 device regenerating signals. Extends distance. No intelligence. *See also: [Hub], [Module 03](../03-physical-layer/README.md)*

**RIB (Routing Information Base)** — Control plane database of all learned routes. Best route selected → FIB. *See also: [FIB], [Routing], [Module 06](../06-routing/README.md), [Module 11](../11-network-devices-and-infrastructure/README.md)*

**RFC (Request for Comments)** — IETF document series. Standards, BCPs, FYIs, informational. *See also: [IETF], [REFERENCES.md](REFERENCES.md)*

**RoCE (RDMA over Converged Ethernet)** — RDMA over Ethernet (not IP). Requires lossless fabric (PFC, ECN). v1 (L2), v2 (IP routable). *See also: [RDMA], [PFC], [Module 14](../14-virtualization-and-cloud-networking/README.md), [Module 16](../16-advanced-networking/README.md)*

**Router** — L3 device forwarding packets between networks based on IP address. Runs routing protocols, builds RIB/FIB. *See also: [Switch], [Gateway], [Module 01](../01-network-types-and-architectures/README.md), [Module 05](../05-network-layer/README.md), [Module 11](../11-network-devices-and-infrastructure/README.md)*

**Routing** — Control plane process: learning paths, building RIB. Protocols: OSPF, IS-IS, BGP, static. *See also: [Forwarding], [Control Plane], [Module 06](../06-routing/README.md)*

**Routing Information Base (RIB)** — See **RIB**.

**RSTP (Rapid Spanning Tree Protocol)** — Faster convergence STP (802.1w). Port roles: root, designated, alternate, backup. *See also: [STP], [MSTP], [Module 04](../04-data-link-layer/README.md)*

### S

**Segment** — L4 Protocol Data Unit (TCP segment, UDP datagram). Header + Payload. *See also: [Packet], [Frame], [Module 07](../07-transport-layer/README.md)*

**SLAAC (Stateless Address Autoconfiguration)** — IPv6 address assignment via NDP RA (prefix + EUI-64/Random). No server. [RFC 4862]. *See also: [NDP], [DHCPv6], [Module 05](../05-network-layer/README.md)*

**Socket** — API endpoint for network communication: (IP, Port, Protocol). `socket()`, `bind()`, `listen()`, `accept()`, `connect()`. *See also: [Port], [Module 07](../07-transport-layer/README.md)*

**Spanning Tree Protocol (STP)** — Loop prevention in bridged networks (802.1D). Blocking ports. Slow convergence (30-50s). *See also: [RSTP], [MSTP], [Module 04](../04-data-link-layer/README.md)*

**SSL/TLS (Secure Sockets Layer / Transport Layer Security)** — Cryptographic protocol for secure communication. TLS 1.2 [RFC 5246], TLS 1.3 [RFC 8446]. Handshake, record layer. *See also: [HTTPS], [Certificate], [Module 08](../08-application-layer/README.md), [Module 09](../09-network-security/README.md)*

**STP (Spanning Tree Protocol)** — See **Spanning Tree Protocol**.

**Switch** — L2 device forwarding frames based on MAC address table. Per-port collision domain, single broadcast domain (unless VLANs). *See also: [Bridge], [Router], [VLAN], [Module 04](../04-data-link-layer/README.md), [Module 11](../11-network-devices-and-infrastructure/README.md)*

### T

**TCP (Transmission Control Protocol)** — L4 reliable, connection-oriented, byte-stream protocol. Flow control, congestion control, ordered delivery. [RFC 9293]. *See also: [UDP], [Three-Way Handshake], [Module 07](../07-transport-layer/README.md)*

**Three-Way Handshake** — TCP connection establishment: SYN → SYN-ACK → ACK. Exchanges initial sequence numbers, window scale, MSS. *See also: [TCP], [Module 07](../07-transport-layer/README.md)*

**Throughput** — Actual data transfer rate achieved (bits/sec). ≤ Bandwidth. Affected by loss, latency, window size. *See also: [Bandwidth], [Goodput], [Module 12](../12-network-performance/README.md)*

**TLS (Transport Layer Security)** — See **SSL/TLS**.

**Traffic Engineering** — Controlling traffic paths to optimize performance/utilization. MPLS-TE, SR-TE, BGP-LS. *See also: [MPLS], [Segment Routing], [Module 06](../06-routing/README.md), [Module 16](../16-advanced-networking/README.md)*

**Trailer** — Control information appended after payload (L2: FCS). Rare in upper layers. *See also: [Header], [FCS], [Module 02](../02-network-models/README.md)*

**TTL (Time To Live)** — IPv4 8-bit field decremented per hop. Prevents infinite loops. 0 → discard + ICMP Time Exceeded. *See also: [Hop Limit], [Traceroute], [Module 05](../05-network-layer/README.md)*

**Tunnel** — Encapsulating protocol within another. Payload + inner header + outer header. GRE, IPsec, VXLAN, GTP. *See also: [Encapsulation], [Overlay], [Module 14](../14-virtualization-and-cloud-networking/README.md)*

### U

**UDP (User Datagram Protocol)** — L4 connectionless, unreliable, message-oriented protocol. Minimal header (8 bytes). No flow/congestion control. [RFC 768]. *See also: [TCP], [Module 07](../07-transport-layer/README.md)*

**Underlay Network** — Physical network providing connectivity for overlay. IP fabric, routing protocols. *See also: [Overlay Network], [Module 14](../14-virtualization-and-cloud-networking/README.md)*

**Unicast** — One-to-one delivery. Single source, single destination. Default for IP. *See also: [Multicast], [Anycast], [Broadcast], [Module 05](../05-network-layer/README.md)*

**URL (Uniform Resource Locator)** — Web resource address: `scheme://host:port/path?query#fragment`. *See also: [HTTP], [Module 08](../08-application-layer/README.md)*

### V

**VLAN (Virtual Local Area Network)** — Logical broadcast domain on shared switch fabric. Tagged (802.1Q) or untagged (access port). VID 1-4094. *See also: [IEEE 802.1Q], [Trunk], [Access Port], [Module 04](../04-data-link-layer/README.md)*

**VXLAN (Virtual Extensible LAN)** — L2 overlay over L3 underlay. 24-bit VNI (16M segments). UDP port 4789. [RFC 7348]. *See also: [EVPN], [Overlay], [Module 14](../14-virtualization-and-cloud-networking/README.md)*

### W

**WAN (Wide Area Network)** — Network spanning large geographic distance. Leased lines, MPLS, Internet VPN, SD-WAN. *See also: [LAN], [SD-WAN], [Module 01](../01-network-types-and-architectures/README.md)*

**Wi-Fi** — Wireless LAN (IEEE 802.11). CSMA/CA, channels, frames, authentication, encryption. *See also: [IEEE 802.11], [Module 04](../04-data-link-layer/README.md), [Module 10](../10-wireless-and-mobile-networks/README.md)*

**Wire Speed / Line Rate** — Forwarding at physical link capacity without buffering delay. ASIC/NPU/DPU required. *See also: [Data Plane], [Module 11](../11-network-devices-and-infrastructure/README.md)*

---

## 🏷️ Terms by Module

### Module 00: Introduction
- Communication, Signal, Bandwidth, Latency, Network, Node, Host, Link, Topology

### Module 01: Network Types & Architectures
- PAN, LAN, MAN, WAN, Client-Server, P2P, Topology, Circuit Switching, Packet Switching, Connection-Oriented, Connectionless, Layering, Encapsulation

### Module 02: Network Models
- OSI Model, TCP/IP Model, Encapsulation, Decapsulation, PDU, Multiplexing, Demultiplexing, Layer Responsibilities

### Module 03: Physical Layer
- Signal, Encoding, Modulation, Media, Multiplexing, Bandwidth, Data Rate, Nyquist, Shannon, Synchronization

### Module 04: Data Link Layer
- Frame, Framing, MAC, LLC, Error Detection, CRC, Flow Control, Sliding Window, CSMA/CD, CSMA/CA, Ethernet, VLAN, STP, LACP, LLDP

### Module 05: Network Layer & IP
- IP, IPv4, IPv6, Addressing, CIDR, Subnetting, Forwarding, LPM, Fragmentation, ICMP, ARP, NDP, DHCP, NAT, IPsec, Multicast

### Module 06: Routing
- Routing, Forwarding, Control Plane, Data Plane, RIB, FIB, IGP, EGP, Distance Vector, Link State, Path Vector, OSPF, IS-IS, BGP, ECMP, Convergence

### Module 07: Transport Layer
- Port, Socket, TCP, UDP, Connection, Handshake, Reliability, Flow Control, Congestion Control, Retransmission, Window, QUIC

### Module 08: Application Layer
- DNS, HTTP, TLS, SMTP, SSH, NTP, SNMP, DHCP, gRPC, MQTT, CoAP, WebRTC

### Module 09: Network Security
- CIA, PKI, Certificate, TLS, IPsec, Firewall, IDS/IPS, VPN, Zero Trust, DDoS, RPKI, BGPsec, NAC, 802.1X

### Module 10: Wireless & Mobile
- Spectrum, Fading, MIMO, OFDM, 802.11, Cellular, 5G, Mobile IP, Handover, IoT Wireless, Satellite

### Module 11: Network Devices
- Switch, Router, ASIC, TCAM, Load Balancer, Firewall, SmartNIC, DPU, Structured Cabling, DC Topology, OOB Management

### Module 12: Performance
- Latency, Throughput, Jitter, Loss, Queueing, AQM, ECN, QoS, DiffServ, Bufferbloat, Capacity Planning

### Module 13: Management
- FCAPS, SNMP, NETCONF, gNMI, YANG, Telemetry, IaC, Observability, Troubleshooting, Packet Analysis

### Module 14: Virtualization & Cloud
- Namespace, Bridge, VXLAN, EVPN, CNI, Kubernetes Networking, Service Mesh, Cloud VPC, DCI

### Module 15: Modern Internet
- AS, Peering, IXP, CDN, DNS Infrastructure, RPKI, Web Performance, Internet Governance

### Module 16: Advanced Networking
- MPLS, Segment Routing, P4, eBPF, DPDK, Linux Kernel Networking, NFV, SDN, Intent-Based, INT, TSN, DetNet

### Module 17: Emerging Networking
- Quantum Networking, DTN, Underwater, Molecular, 6G, Network Coding, ICN, AI/ML for Networking

---

## 📝 Contribution Guidelines

### Adding New Terms

1. **Add to alphabetical section** — Maintain strict alphabetical order
2. **Add to module index** — List under relevant module(s)
3. **Include cross-references** — *See also:* links to related terms and modules
4. **Cite sources** — RFC numbers, IEEE standards, or textbook references
5. **Keep definitions concise** — One paragraph, ~50-100 words max

### Template

```markdown
**Term (Abbreviation)** — Definition. Key attributes. [RFC XXXX]. *See also: [Related Term], [Module XX](../XX-module-name/README.md)*
```

### Quality Checks

- [ ] Alphabetically sorted
- [ ] Acronym expanded at first use
- [ ] Layer reference included (L1-L7)
- [ ] RFC/standard cited where applicable
- [ ] Cross-references to modules use relative paths
- [ ] *See also* includes 2-5 related terms
- [ ] Added to module index section

---

*Glossary is a living document. Update it whenever new terms are introduced in modules!*