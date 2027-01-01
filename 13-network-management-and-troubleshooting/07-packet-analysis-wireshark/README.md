[Home](../../README.md) > [Module 13](../README.md) > Packet Analysis with Wireshark

---

# Packet Analysis with Wireshark

Deep packet inspection techniques for troubleshooting, performance analysis, and security investigation using Wireshark and command-line tools.

## Learning Objectives

By the end of this topic, you will be able to:

- [ ] Capture traffic effectively in various network positions
- [ ] Master Wireshark display filters, coloring rules, and profiles
- [ ] Analyze TCP/UDP conversations, retransmissions, and flow graphs
- [ ] Decrypt TLS/SSL traffic with key logs
- [ ] Use command-line tools (tshark, tcpdump) for automation
- [ ] Build custom dissectors and Lua scripts for proprietary protocols

---

## Capture Strategies

### Where to Capture

```mermaid
graph LR
    Client[Client] -->|SPAN/TAP| Switch1[Access Switch]
    Switch1 -->|SPAN/TAP| Switch2[Distribution Switch]
    Switch2 -->|SPAN/TAP| Core[Core Switch]
    Core -->|SPAN/TAP| Server[Server]
    
    Cap1[Capture Point 1\nClient-side] --> Client
    Cap2[Capture Point 2\nServer-side] --> Server
    Cap3[Capture Point 3\nMid-path] --> Switch2
    Cap4[Capture Point 4\nFirewall/LB] --> Core
```

| Position | Pros | Cons | Best For |
|----------|------|------|----------|
| **Host (client/server)** | Full context, no config needed | Single perspective, host load | Application troubleshooting |
| **SPAN Port** | Centralized, multiple VLANs | Oversubscription drops, no errors | General troubleshooting |
| **Network TAP** | No drops, sees errors, passive | Cost, physical access | Performance, security, compliance |
| **Inline/Proxy** | Full control, modification | Latency, failure point | SSL inspection, WAF |

### Capture Filters (tcpdump/tshark -f)

```bash
# Host filters
host 10.10.10.5                    # To/from specific host
src host 10.10.10.5                # From host
dst host 10.10.10.5                # To host
net 10.10.0.0/16                   # Subnet

# Port filters
port 80                            # HTTP
portrange 8000-9000                # Port range
src port 443                       # From port

# Protocol filters
tcp                                # TCP only
udp                                # UDP only
icmp                               # ICMP only
ip proto 47                        # GRE (protocol number)

# Compound filters
tcp port 443 and host 10.10.10.5   # HTTPS to specific host
(vlan 100) and (tcp port 80)       # VLAN tagged HTTP
not (port 22 or port 53)           # Exclude SSH and DNS

# Advanced
tcp[tcpflags] & tcp-syn != 0       # SYN packets only
tcp[tcpflags] & tcp-fin != 0       # FIN packets
ip[6:2] > 1500                     # Packets > 1500 bytes (fragmented)
```

### Capture Best Practices

| Practice | Reason |
|----------|--------|
| **Use ring buffers** | Prevent disk fill: `tshark -b files:10 -b filesize:100` |
| **Capture full packets** | Don't truncate (`-s 0` or `-s 65535`) |
| **Timestamp accurately** | Use hardware timestamping if available |
| **Isolate capture traffic** | Don't capture on management interface used for SSH |
| **Document context** | Note time, topology, config, symptoms |
| **Sanitize before sharing** | Remove sensitive data (Edit → Packet List → Anonymize) |

---

## Wireshark Mastery

### Essential Display Filters

```wireshark
# === BASIC FILTERS ===
ip.addr == 10.10.10.5              # Packets to/from IP
ip.src == 10.10.10.5               # Source IP
ip.dst == 10.10.10.5               # Destination IP
tcp.port == 443                    # TCP port
udp.port == 53                     # UDP port
vlan.id == 100                     # VLAN ID

# === TCP ANALYSIS ===
tcp.analysis.retransmission        # Retransmissions
tcp.analysis.fast_retransmission   # Fast retransmit
tcp.analysis.out_of_order          # Out of order
tcp.analysis.duplicate_ack         # Duplicate ACKs
tcp.analysis.zero_window           # Zero window
tcp.analysis.window_full           # Window full
tcp.flags.syn == 1                 # SYN packets
tcp.flags.reset == 1               # RST packets
tcp.flags.fin == 1                 # FIN packets
tcp.window_size == 0               # Zero window size
tcp.len > 0                        # Packets with payload

# === CONVERSATIONS ===
tcp.stream eq 0                    # Follow TCP stream #0
udp.stream eq 1                    # Follow UDP stream #1
conversation.id == 5               # Conversation ID

# === TLS/SSL ===
tls.handshake.type == 1            # Client Hello
tls.handshake.type == 2            # Server Hello
tls.handshake.type == 11           # Certificate
tls.alert_message                  # TLS alerts
ssl.alert_message.desc == 10       # Unexpected message

# === HTTP ===
http.request.method == "GET"       # GET requests
http.response.code >= 400          # Error responses
http.host contains "api"           # Host header
http.content_type contains "json"  # JSON content

# === DNS ===
dns.flags.response == 0            # Queries
dns.flags.response == 1            # Responses
dns.qry.name contains "example"    # Query name
dns.flags.rcode != 0               # DNS errors

# === ICMP ===
icmp.type == 8                     # Echo request
icmp.type == 0                     # Echo reply
icmp.type == 3                     # Destination unreachable
icmp.type == 11                    # Time exceeded

# === PERFORMANCE ===
frame.time_delta > 1.0             # Inter-packet gap > 1s
frame.time_delta_displayed > 0.1   # Displayed delta > 100ms
tcp.time_delta > 0.5               # TCP delta > 500ms
```

### Coloring Rules (View → Coloring Rules)

| Priority | Name | Filter | Foreground | Background |
|----------|------|--------|------------|------------|
| 1 | TCP Errors | tcp.analysis.retransmission or tcp.analysis.fast_retransmission | White | Red |
| 2 | TCP RST | tcp.flags.reset == 1 | White | Orange |
| 3 | Zero Window | tcp.analysis.zero_window | White | Yellow |
| 4 | DNS Errors | dns.flags.rcode != 0 | White | Pink |
| 5 | HTTP Errors | http.response.code >= 400 | Black | Light Red |
| 6 | TLS Alerts | tls.alert_message | White | Purple |
| 7 | ICMP Errors | icmp.type == 3 or icmp.type == 11 | Black | Light Yellow |
| 8 | Checksum Errors | tcp.checksum_bad or udp.checksum_bad | White | Dark Red |

### Profiles for Different Use Cases

```
Profiles (Edit → Configuration Profiles):
├── Default
├── Troubleshooting
│   ├── Columns: Time, Source, Destination, Protocol, Length, Info, TCP Stream, Delta
│   ├── Coloring: All error rules enabled
│   └── Layout: Packet list + details + bytes
├── Security
│   ├── Columns: Time, Source, Dest, Protocol, Length, Info, DNS Qry, HTTP Host
│   ├── Coloring: DNS errors, TLS alerts, suspicious ports
│   └── Layout: Packet list + details
├── Performance
│   ├── Columns: Time, Source, Dest, Protocol, Length, Info, TCP Seq, TCP Ack, Delta, Win
│   ├── Coloring: Retransmits, OOO, Zero window, Window full
│   └── Layout: Packet list + details + TCP stream graph
└── VoIP
    ├── Columns: Time, Source, Dest, Protocol, Length, Info, RTP SSRC, Jitter
    ├── Coloring: RTP markers, DTMF
    └── Layout: Packet list + flow graph
```

---

## TCP Deep Analysis

### TCP Handshake Analysis

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    
    Note over C,S: Normal 3-way Handshake
    C->>S: SYN (seq=1000, win=64240, mss=1460, SACK_PERM, TSval=100)
    S->>C: SYN/ACK (seq=2000, ack=1001, win=65535, mss=1460, SACK_PERM, TSval=200)
    C->>S: ACK (seq=1001, ack=2001, win=64240, TSval=101)
    
    Note over C,S: Key Fields to Check
    Note right of C: MSS (max segment size)\nWin Scale (window scaling)\nSACK Permitted\nTimestamps
```

**Common Handshake Issues:**
| Issue | Wireshark Signature | Cause |
|-------|---------------------|-------|
| **SYN only (no SYN/ACK)** | Client SYN, no response | Firewall, routing, server down, SYN flood protection |
| **SYN/ACK but no ACK** | Server SYN/ACK, client repeats SYN | Client firewall, asymmetric routing |
| **RST after SYN** | SYN → RST/ACK | Port closed, service not listening |
| **Long delay** | Large delta between SYN and SYN/ACK | Server overloaded, DNS reverse lookup, firewall inspection |

### Retransmission Analysis

```wireshark
# Find all retransmissions
tcp.analysis.retransmission

# Find fast retransmissions (3 DUP ACKs)
tcp.analysis.fast_retransmission

# Find spurious retransmissions (ack already received)
tcp.analysis.spurious_retransmission

# Retransmission rate
# Statistics → TCP Stream Graph → Round Trip Time Graph
```

**Retransmission Types:**
| Type | Trigger | Indication |
|------|---------|------------|
| **RTO Retransmit** | Timeout (RTO expires) | Congestion, loss, path failure |
| **Fast Retransmit** | 3 Duplicate ACKs | Single packet loss, mild congestion |
| **Spurious Retransmit** | ACK already received | Delayed ACK, reordering, measurement |

### Window Analysis

```wireshark
# Zero window (receiver buffer full)
tcp.analysis.zero_window

# Window full (sender filled window)
tcp.analysis.window_full

# Window scaling (check handshake)
tcp.options.wscale
```

**Window Scaling Calculation:**
```
True Window = TCP Window Field * 2^Scale Factor
Scale Factor from SYN: tcp.options.wscale (0-14)
```

### TCP Throughput Graph

```
Statistics → TCP Stream Graph → Throughput Graph
- Shows bytes/sec over time
- Identifies congestion windows
- Reveals bottleneck bandwidth
```

---

## TLS/SSL Decryption

### Method 1: Pre-Master Secret Log (Recommended)

```bash
# Set environment variable (Linux/macOS)
export SSLKEYLOGFILE=/home/user/sslkeys.log

# Launch application (browser, curl, etc.)
firefox &
# or
curl --sslkeyfile /home/user/sslkeys.log https://example.com
```

```wireshark
# Configure Wireshark
Edit → Preferences → Protocols → TLS
  → (Pre)-Master-Secret log filename: /home/user/sslkeys.log
```

### Method 2: Private Key (RSA Only, Legacy)

```wireshark
Edit → Preferences → Protocols → TLS
  → RSA keys list: 
    IP: 10.10.10.5, Port: 443, Protocol: http, Key File: server.key
```

> ⚠️ **Warning:** Only works for RSA key exchange. **Does not work** for:
> - ECDHE (Forward Secrecy)
> - DHE
> - TLS 1.3 (mandatory forward secrecy)

### Verifying Decryption

```wireshark
# Check for decrypted data
tls.app_data && !tls.encrypted_app_data

# View decrypted HTTP
http && tls.app_data
```

---

## Command-Line Analysis (tshark)

### Essential tshark Commands

```bash
# Read capture file
tshark -r capture.pcapng

# Apply display filter
tshark -r capture.pcapng -Y "tcp.analysis.retransmission"

# Extract fields
tshark -r capture.pcapng -T fields -e frame.time -e ip.src -e ip.dst -e tcp.port -e tcp.len

# Follow TCP stream (output raw)
tshark -r capture.pcapng -z "follow,tcp,ascii,0"

# Conversation statistics
tshark -r capture.pcapng -q -z conv,tcp
tshark -r capture.pcapng -q -z conv,udp
tshark -r capture.pcapng -q -z conv,ip

# Endpoint statistics
tshark -r capture.pcapng -q -z endpoints,ip

# HTTP statistics
tshark -r capture.pcapng -q -z http,stat

# IO Graphs (packet rate over time)
tshark -r capture.pcapng -q -z "io,phs,1,tcp"

# Expert info (errors/warnings)
tshark -r capture.pcapng -q -z expert

# Export objects (HTTP files, TLS certs)
tshark -r capture.pcapng --export-objects http,/tmp/export/
```

### Automation Scripts

```bash
#!/bin/bash
# analyze_retransmissions.sh
PCAP=$1

echo "=== Retransmission Analysis ==="
tshark -r "$PCAP" -Y "tcp.analysis.retransmission" -T fields \
  -e frame.number -e frame.time -e ip.src -e ip.dst -e tcp.srcport -e tcp.dstport -e tcp.seq -e tcp.len \
  | head -20

echo -e "\n=== Retransmission Rate ==="
TOTAL=$(tshark -r "$PCAP" -Y "tcp" -T fields -e frame.number | wc -l)
RETRANS=$(tshark -r "$PCAP" -Y "tcp.analysis.retransmission" -T fields -e frame.number | wc -l)
echo "Total TCP packets: $TOTAL"
echo "Retransmissions: $RETRANS"
echo "Rate: $(echo "scale=4; $RETRANS*100/$TOTAL" | bc)%"

echo -e "\n=== Top Retransmitting Flows ==="
tshark -r "$PCAP" -Y "tcp.analysis.retransmission" -T fields \
  -e tcp.stream | sort | uniq -c | sort -rn | head -10
```

---

## Custom Dissectors (Lua)

### Basic Lua Dissector Template

```lua
-- custom_proto.lua
local custom_proto = Proto("custom", "Custom Protocol")

-- Fields
local f_msg_type = ProtoField.uint8("custom.msg_type", "Message Type", base.HEX)
local f_payload_len = ProtoField.uint16("custom.payload_len", "Payload Length", base.DEC)
local f_payload = ProtoField.bytes("custom.payload", "Payload")

custom_proto.fields = { f_msg_type, f_payload_len, f_payload }

function custom_proto.dissector(buffer, pinfo, tree)
    pinfo.cols.protocol = "CUSTOM"
    
    local subtree = tree:add(custom_proto, buffer(), "Custom Protocol Data")
    
    local offset = 0
    subtree:add(f_msg_type, buffer(offset, 1))
    offset = offset + 1
    
    subtree:add(f_payload_len, buffer(offset, 2))
    local plen = buffer(offset, 2):uint()
    offset = offset + 2
    
    subtree:add(f_payload, buffer(offset, plen))
    
    -- Dissect payload based on msg_type
    local msg_type = buffer(0, 1):uint()
    if msg_type == 0x01 then
        -- Call sub-dissector
        Dissector.get("json"):call(buffer(offset, plen):tvb(), pinfo, subtree)
    end
end

-- Register on UDP port 9999
local udp_port = DissectorTable.get("udp.port")
udp_port:add(9999, custom_proto)
```

### Loading Custom Dissectors

```bash
# Copy to Wireshark plugins directory
cp custom_proto.lua ~/.local/lib/wireshark/plugins/  # Linux
cp custom_proto.lua ~/Library/Application\ Support/Wireshark/plugins/  # macOS

# Or launch with plugin
tshark -X lua_script:custom_proto.lua -r capture.pcapng
```

---

## Packet Capture Automation

### Remote Capture with SSH

```bash
# Capture on remote host, stream to local Wireshark
ssh user@router "tcpdump -i eth0 -U -w - 'tcp port 443'" | wireshark -k -i -

# With tshark to file
ssh user@router "tcpdump -i eth0 -U -w - 'tcp port 443'" | tshark -i - -w local_capture.pcapng
```

### Capture on Cisco (Embedded Packet Capture)

```cisco
! Configure capture buffer
monitor capture buffer PKT_CAP size 10 max-size 1518 circular

! Define capture point
monitor capture point ip CEF_CAP all both

! Associate buffer and point
monitor capture point associate CEF_CAP PKT_CAP

! Start capture
monitor capture point start CEF_CAP

! Stop and export
monitor capture point stop CEF_CAP
monitor capture buffer PKT_CAP export tftp://10.100.1.50/capture.pcap
```

### Automated Capture on Alert

```python
# capture_on_alert.py
import subprocess
import time
from prometheus_api_client import PrometheusConnect

prom = PrometheusConnect(url="http://prometheus:9090")

def capture_on_high_retransmit():
    query = 'rate(tcp_retransmissions_total[1m]) > 10'
    result = prom.custom_query(query)
    
    for alert in result:
        device = alert['metric']['instance']
        print(f"High retransmit on {device}, starting capture...")
        
        # Start remote capture
        subprocess.run([
            "ssh", f"netadmin@{device}",
            "tcpdump -i any -w /tmp/capture_$(date +%s).pcap -G 300 -W 5 'tcp'"
        ], detach=True)

if __name__ == "__main__":
    while True:
        capture_on_high_retransmit()
        time.sleep(60)
```

---

## Related Topics

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Packet-Level Thinking](../00-packet-level-thinking/README.md) | 00 | Foundational packet analysis concepts |
| [Physical Layer Analysis](../03-physical-layer/03-physical-analysis/README.md) | 03 | Physical layer captures |
| [Security Analysis](../09-network-security/04-security-analysis/README.md) | 09 | Security-focused packet analysis |
| [TCP Analysis](../07-transport-layer/03-tcp-analysis/README.md) | 07 | Transport-layer deep dive |

---

## Navigation

👈 **Previous:** [Troubleshooting Methodologies](../06-troubleshooting-methodologies/README.md)

👉 **Next:** [Common Failure Scenarios](../08-common-failure-scenarios/README.md)

📚 **Module Index:** [Module 13: Network Management & Troubleshooting](../README.md)