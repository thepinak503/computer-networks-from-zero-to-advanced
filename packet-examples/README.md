# Packet Examples & Analysis

> **Purpose**: Curated packet captures and analysis guides for major protocols

---

## 📁 Directory Structure

```
packet-examples/
├── README.md                    # This file
├── ethernet/                    # IEEE 802.3 frames
├── ipv4/                        # IPv4 packets
├── ipv6/                        # IPv6 packets
├── icmp/                        # ICMPv4/v6 messages
├── arp/                         # ARP requests/replies
├── ndp/                         # Neighbor Discovery Protocol
├── tcp/                         # TCP segments
├── udp/                         # UDP datagrams
├── dns/                         # DNS queries/responses
├── dhcp/                        # DHCP exchanges
├── http/                        # HTTP/1.1 requests
├── http2/                       # HTTP/2 frames
├── http3/                       # HTTP/3 QUIC packets
├── tls/                         # TLS handshakes
├── wifi/                        # 802.11 frames
├── bgp/                         # BGP messages
├── ospf/                        # OSPF LSAs
├── mpls/                        # MPLS labels
├── vxlan/                       # VXLAN encapsulated
└── tools/                       # Analysis scripts, filters
```

---

## 📦 Protocol Coverage

| Protocol | Directory | Captures | Analysis Guide | Key Fields |
|----------|-----------|----------|----------------|------------|
| Ethernet | `ethernet/` | 5 | [Guide](ethernet/README.md) | MAC, Type, FCS |
| IPv4 | `ipv4/` | 8 | [Guide](ipv4/README.md) | TTL, Protocol, Fragment |
| IPv6 | `ipv6/` | 6 | [Guide](ipv6/README.md) | Next Header, Hop Limit |
| ICMP | `icmp/` | 6 | [Guide](icmp/README.md) | Type, Code |
| ARP | `arp/` | 3 | [Guide](arp/README.md) | Opcode, Hardware/Proto |
| NDP | `ndp/` | 4 | [Guide](ndp/README.md) | RS/RA/NS/NA |
| TCP | `tcp/` | 12 | [Guide](tcp/README.md) | Seq, Ack, Flags, Window |
| UDP | `udp/` | 3 | [Guide](udp/README.md) | Ports, Length, Checksum |
| DNS | `dns/` | 8 | [Guide](dns/README.md) | QTYPE, RCODE, Flags |
| DHCP | `dhcp/` | 5 | [Guide](dhcp/README.md) | Message Type, Options |
| HTTP/1.1 | `http/` | 6 | [Guide](http/README.md) | Method, Status, Headers |
| HTTP/2 | `http2/` | 4 | [Guide](http2/README.md) | Frames, Streams |
| HTTP/3 | `http3/` | 3 | [Guide](http3/README.md) | QUIC + H3 frames |
| TLS 1.3 | `tls/` | 7 | [Guide](tls/README.md) | Handshake, Records |
| Wi-Fi | `wifi/` | 6 | [Guide](wifi/README.md) | FC, Duration, Addr1-4 |
| BGP | `bgp/` | 4 | [Guide](bgp/README.md) | OPEN, UPDATE, KEEPALIVE |
| OSPF | `ospf/` | 5 | [Guide](ospf/README.md) | Hello, LSU, LSAck |
| MPLS | `mpls/` | 3 | [Guide](mpls/README.md) | Label, Exp, S, TTL |
| VXLAN | `vxlan/` | 3 | [Guide](vxlan/README.md) | VNI, Flags |

---

## 📋 Capture File Standards

### Naming Convention
```
protocol-scenario-variant.pcapng
Examples:
- tcp-handshake-normal.pcapng
- tcp-retransmission-fast-recovery.pcapng
- dns-query-recursive.pcapng
- tls13-handshake-0rtt.pcapng
```

### Required Metadata (PCAPNG)
- **Section Header Block**: Description, capture tool, OS
- **Interface Description Block**: Link type, speed, TS resolution
- **Packet Blocks**: Timestamp (ns resolution), original length

### Quality Requirements
- [ ] No sensitive data (passwords, tokens, real IPs)
- [ ] Anonymized MACs (use `00:00:00:xx:xx:xx` pattern)
- [ ] Truncated to relevant bytes (snaplen 1518 typical)
- [ ] Multiple captures per protocol (normal, edge cases, errors)

---

## 🔍 Analysis Guide Template

Each protocol directory contains `README.md` with:

```markdown
# Protocol Analysis Guide

## Header Structure
Field-by-field breakdown with offsets

## Common Scenarios
| Scenario | Capture File | Key Observations |
|----------|--------------|------------------|
| Normal handshake | `tcp-handshake.pcapng` | SYN, SYN-ACK, ACK |
| Retransmission | `tcp-retransmit.pcapng` | DupACK, RTO |

## Wireshark Display Filters
```wireshark
# Basic
tcp.port == 80
# Advanced
tcp.analysis.retransmission && tcp.port == 443
```

## Field Reference Table
| Field | Offset | Size | Values | Meaning |
|-------|--------|------|--------|---------|
| Source Port | 0 | 16-bit | 0-65535 | Sender port |

## Common Issues
- Checksum errors (hardware offload)
- Missing handshake (capture start)
- Encrypted payload (TLS)

## Related Modules
- Module XX: [Topic](../XX-module/topic/README.md)
```

---

## 🛠️ Tools Directory

```
tools/
├── filters/
│   ├── wireshark-display-filters.md    # Curated display filters
│   ├── wireshark-capture-filters.md    # Capture filters
│   └── tshark-commands.md              # CLI analysis
├── scripts/
│   ├── extract-tcp-streams.py          # Follow TCP streams
│   ├── analyze-retransmissions.py      # Retransmission stats
│   ├── dns-extractor.py                # Parse DNS queries
│   └── tls-handshake-parser.py         # Extract TLS params
├── anonymize/
│   └── pcap-anonymizer.py              # Remove sensitive data
└── convert/
    ├── pcap-to-json.py                 # For programmatic analysis
    └── pcap-to-csv.py                  # For spreadsheet analysis
```

---

## 📥 Obtaining Captures

### Generating Your Own
```bash
# Capture on interface
sudo tcpdump -i eth0 -w capture.pcapng -s 0

# With Wireshark
wireshark -k -i eth0

# Filtered capture
tcpdump -i eth0 -w http.pcapng port 80
```

### Public Repositories
- [Wireshark Sample Captures](https://wiki.wireshark.org/SampleCaptures)
- [CloudShark](https://www.cloudshark.org/captures)
- [PacketTotal](https://packettotal.com/)

---

## 🔗 Cross-References

| Resource | Link |
|----------|------|
| Module 04 (Data Link) | [Ethernet Analysis](../04-data-link-layer/ethernet-analysis/README.md) |
| Module 05 (Network) | [IP/ICMP Analysis](../05-network-layer/ip-analysis/README.md) |
| Module 07 (Transport) | [TCP/UDP Analysis](../07-transport-layer/tcp-analysis/README.md) |
| Module 08 (Application) | [HTTP/DNS Analysis](../08-application-layer/http-analysis/README.md) |
| Journeys | [End-to-End](../end-to-end-journeys/README.md) |
| Labs | [Wireshark Labs](../labs/wireshark/README.md) |

---

## ⚖️ Legal & Ethics

- **No private data**: All captures anonymized
- **No malware captures**: Educational only
- **License**: Captures CC0, Analysis guides MIT
- **Attribution**: Credit original sources where applicable

---

<div align="center">

**[⬆ Back to Top](#packet-examples--analysis)** | **[📁 Browse Protocols](.)** | **[🏠 Repository Root](../README.md)**

</div>