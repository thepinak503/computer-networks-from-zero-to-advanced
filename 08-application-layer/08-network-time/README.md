# Network Time — NTP, PTP

> **Module 08** | **Topic 08** | **Status**: 📋 Planned

---

## Navigation

[Home](../../README.md) > [Module 08](../README.md) > **Network Time**

| Previous | Module Index | Next |
|----------|--------------|------|
| [← Remote Access](../07-remote-access/README.md) | [Module 08: Application Layer](../README.md) | [Network Management →](../09-network-management/README.md) |

---

## Related Topics

- [Module 07: Transport Layer](../../07-transport-layer/README.md) — UDP/TCP for time protocols
- [Module 09: Network Security](../../09-network-security/README.md) — NTP security, NTS
- [Module 11: Network Devices](../../11-network-devices-and-infrastructure/README.md) — Device clock sync
- [Module 15: Modern Internet Architecture](../../15-modern-internet-architecture/README.md) — Time infrastructure

---

## Overview

Accurate time synchronization is critical for security (certificates, logs, Kerberos), distributed systems (consensus, ordering), financial trading, telecommunications, and scientific applications. This topic covers NTP (ubiquitous, millisecond accuracy) and PTP (specialized, sub-microsecond accuracy).

---

## Learning Objectives

- [ ] Explain NTP architecture: stratum, reference clocks, algorithms
- [ ] Understand NTP packet format and clock selection (marzullo, intersection)
- [ ] Configure NTP servers and clients (chrony, ntpd, systemd-timesyncd)
- [ ] Describe NTP security: symmetric keys, Autokey, NTS
- [ ] Explain PTP (IEEE 1588): hardware timestamping, boundary/transparent clocks
- [ ] Compare NTP vs PTP: accuracy, cost, deployment
- [ ] Analyze time sync in virtualized/cloud environments

---

## 1. NTP — Network Time Protocol

### Architecture

```mermaid
graph TB
    subgraph "Stratum 0: Reference Clocks"
        GPS[GPS/GNSS Receiver]
        Atomic[Atomic Clock]
        Radio[Radio Clock<br/>WWVB, DCF77, MSF]
    end
    
    subgraph "Stratum 1: Primary Servers"
        S1a[Stratum 1 Server] --> GPS
        S1b[Stratum 1 Server] --> Atomic
    end
    
    subgraph "Stratum 2: Secondary Servers"
        S2a[Stratum 2] --> S1a
        S2b[Stratum 2] --> S1b
    end
    
    subgraph "Stratum 3+: Clients/Servers"
        S3[Stratum 3] --> S2a
        Client[Client] --> S3
        Client --> S2b
    end
    
    classDef s0 fill:#ffcccc
    classDef s1 fill:#ffe0cc
    classDef s2 fill:#ffffcc
    classDef s3 fill:#e0ffe0
    class GPS,Atomic,Radio s0
    class S1a,S1b s1
    class S2a,S2b s2
    class S3,Client s3
```

### Stratum Levels

| Stratum | Description | Typical Accuracy |
|---------|-------------|------------------|
| **0** | Reference clock (GPS, atomic, radio) | < 1 µs |
| **1** | Directly connected to stratum 0 | 1-10 µs |
| **2** | Synchronized to stratum 1 | 10-100 µs |
| **3-15** | Cascaded synchronization | Degrades each hop |
| **16** | Unsynchronized | — |

### NTP Packet Format (RFC 5905)

```mermaid
graph TB
    Packet[NTP Packet - 48 bytes] --> LI[LI: Leap Indicator<br/>2 bits]
    Packet --> VN[VN: Version Number<br/>3 bits]
    Packet --> Mode[Mode: 3=client, 4=server<br/>3 bits]
    Packet --> Stratum[Stratum: 0-15<br/>8 bits]
    Packet --> Poll[Poll Interval: log2 sec<br/>8 bits]
    Packet --> Precision[Precision: log2 sec<br/>8 bits]
    Packet --> RootDelay[Root Delay<br/>32 bits fixed-point]
    Packet --> RootDisp[Root Dispersion<br/>32 bits fixed-point]
    Packet --> RefID[Reference ID<br/>32 bits]
    Packet --> RefTime[Reference Timestamp<br/>64 bits]
    Packet --> OrigTime[Originate Timestamp<br/>64 bits]
    Packet --> RxTime[Receive Timestamp<br/>64 bits]
    Packet --> TxTime[Transmit Timestamp<br/>64 bits]
    Packet --> Ext[Extension Fields<br/>Optional]
```

### NTP Timestamps

- 64-bit fixed-point: 32 bits seconds + 32 bits fraction
- Seconds since Jan 1, 1900 (wraps 2036, use NTPv5/extended)
- Resolution: ~233 picoseconds

### Clock Selection Algorithm

```mermaid
graph TB
    Candidates[Candidate Servers] --> Filter[Intersection Algorithm<br/>"Truechimers"]
    Filter --> Cluster[Clustering Algorithm<br/>Marzullo's Algorithm]
    Cluster --> Select[Select Best<br/>Lowest Root Distance]
    Select --> Combine[Combine Offset<br/>Weighted Average]
    Combine --> Discipline[Clock Discipline<br/>PLL/FLL]
```

### Key Metrics

| Metric | Description | Good Value |
|--------|-------------|------------|
| **Offset** | Local clock vs true time | < 1 ms (LAN), < 50 ms (WAN) |
| **Jitter** | Variation in offset | < 1 ms |
| **Delay** | Round-trip time | < 1 ms (LAN) |
| **Dispersion** | Accumulated error | < 10 ms |
| **Reach** | Octal success/fail history | 377 (all 8 recent ok) |

---

## 2. NTP Implementations

### ntpd (Reference Implementation)

```ntp
# /etc/ntp.conf
driftfile /var/lib/ntp/ntp.drift
leapfile /usr/share/zoneinfo/leap-seconds.list

# Pool servers
pool 0.pool.ntp.org iburst
pool 1.pool.ntp.org iburst
pool 2.pool.ntp.org iburst
pool 3.pool.ntp.org iburst

# Local reference (if GPS/PPS)
# server 127.127.28.0 prefer
# fudge 127.127.28.0 refid GPS

# Security
restrict default kod nomodify notrap nopeer noquery
restrict -6 default kod nomodify notrap nopeer noquery
restrict 127.0.0.1
restrict -6 ::1
```

### chrony (Modern, Better for Intermittent/VM)

```conf
# /etc/chrony/chrony.conf
pool pool.ntp.org iburst maxsources 4
driftfile /var/lib/chrony/drift
makestep 1.0 3
rtcsync
logdir /var/log/chrony

# Local stratum 1 with PPS
# refclock PPS /dev/pps0 lock NMEA refid GPS
# refclock SHM 0 refid NMEA

# NTS (Network Time Security)
# server time.cloudflare.com nts
# server nts.ntp.se nts
```

### systemd-timesyncd (Simple Client Only)

```ini
# /etc/systemd/timesyncd.conf
[Time]
NTP=pool.ntp.org
FallbackNTP=0.pool.ntp.org 1.pool.ntp.org
RootDistanceMaxSec=5
PollIntervalMinSec=32
PollIntervalMaxSec=2048
```

### Comparison

| Feature | ntpd | chrony | systemd-timesyncd |
|---------|------|--------|-------------------|
| **Role** | Client/Server | Client/Server | Client only |
| **VM/Intermittent** | Poor | **Excellent** | Good |
| **PPS/Hardware** | Yes | Yes | No |
| **NTS Support** | No | **Yes** | No |
| **Config Complexity** | High | Medium | Low |
| **Default on** | RHEL, FreeBSD | Fedora, Arch, Debian | systemd systems |

---

## 3. NTP Security

### Threats

| Threat | Description |
|--------|-------------|
| **Spoofing** | Fake NTP responses |
| **Replay** | Replay old packets |
| **MITM** | Intercept/modify |
| **Amplification** | NTP reflection DDoS (monlist) |
| **Kiss-o'-Death** | Rate limiting abuse |

### Traditional Security

| Method | Description | Limitation |
|--------|-------------|------------|
| **Symmetric Keys** | Shared secret (MD5/SHA1) | Key distribution, no forward secrecy |
| **Autokey** | Public key crypto (RFC 5906) | Complex, deprecated, vulnerabilities |

### NTS — Network Time Security (RFC 8915)

```mermaid
sequenceDiagram
    participant Client
    participant NTS-KE Server
    participant NTP Server
    
    Note over Client,NTS-KE Server: 1. NTS Key Establishment (HTTPS)
    Client->>NTS-KE Server: TLS Handshake + NTS-KE Request
    NTS-KE Server-->>Client: NTS-KE Response (Cookies, Keys)
    
    Note over Client,NTP Server: 2. NTP with NTS Extension
    Client->>NTP Server: NTP Request + NTS Cookie + AEAD
    NTP Server->>NTP Server: Validate Cookie, Decrypt
    NTP Server-->>Client: NTP Response + AEAD
```

**NTS Components:**
- **NTS-KE**: Key establishment over TLS (port 4460)
- **NTP with NTS Extension**: Encrypted/authenticated NTP (port 123)
- **Cookies**: Stateless server, client stores keys

### NTS Deployment

```conf
# chrony.conf with NTS
server time.cloudflare.com nts
server nts.ntp.se nts
server time.google.com nts
ntsdumpdir /var/lib/chrony
```

---

## 4. PTP — Precision Time Protocol (IEEE 1588)

### Why PTP?

- NTP: Software timestamping → ~ms accuracy (OS jitter, network asymmetry)
- PTP: **Hardware timestamping** at NIC → **sub-µs to ns accuracy**

### PTP Architecture

```mermaid
graph TB
    GM[Grandmaster Clock<br/>Stratum 0 Source] --> BC1[Boundary Clock]
    BC1 --> BC2[Boundary Clock]
    BC2 --> TC[Transparent Clock]
    TC --> OC1[Ordinary Clock<br/>Slave]
    TC --> OC2[Ordinary Clock<br/>Slave]
    BC1 --> OC3[Ordinary Clock]
```

### Clock Types

| Type | Role | Ports |
|------|------|-------|
| **Grandmaster (GM)** | Root time source | 1 |
| **Boundary Clock (BC)** | Syncs to upstream, serves downstream | Multiple |
| **Transparent Clock (TC)** | Forwards, corrects residence time | Multiple |
| **Ordinary Clock (OC)** | End device (master or slave) | 1 |

### PTP Messages (IEEE 1588v2)

| Message | Type | Purpose |
|---------|------|---------|
| **Sync** | Event | Master → Slave (t1) |
| **Follow_Up** | General | Master → Slave (precise t1) |
| **Delay_Req** | Event | Slave → Master (t3) |
| **Delay_Resp** | General | Master → Slave (t4) |
| **Pdelay_Req** | Event | Peer delay (TC/BC) |
| **Pdelay_Resp** | Event | Peer delay response |
| **Pdelay_Resp_Follow_Up** | General | Precise peer delay |
| **Announce** | General | Best Master Clock Algorithm |
| **Signaling** | General | Non-time data (unicast config) |

### Offset Calculation

```
t1 = Master sends Sync (hardware timestamp)
t2 = Slave receives Sync (hardware timestamp)
t3 = Slave sends Delay_Req (hardware timestamp)
t4 = Master receives Delay_Req (hardware timestamp)

Offset = ((t2 - t1) + (t3 - t4)) / 2
Path Delay = ((t4 - t1) - (t3 - t2)) / 2
```

### Profiles

| Profile | Standard | Use Case |
|---------|----------|----------|
| **Default** | IEEE 1588v2 | General |
| **Power** | IEEE C37.238 | Substations |
| **Telecom** | ITU-T G.8265.x / G.8275.x | Phase/time sync |
| **Financial** | IEEE 802.1AS | Trading |
| **Automotive** | IEEE 802.1AS | In-vehicle |

### Linux PTP (linuxptp)

```bash
# phc2sys: NIC hardware clock → system clock
# pmc: PTP management client
# phc_ctl: PHC control

# Master (Grandmaster)
ptp4l -i eth0 -m -S -2

# Slave
ptp4l -i eth0 -s -m
phc2sys -s eth0 -w
```

### Hardware Timestamping

```bash
# Check NIC capabilities
ethtool -T eth0

# Output example:
# Time stamping parameters for eth0:
# Capabilities:
#     hardware-transmit     (SOF_TIMESTAMPING_TX_HARDWARE)
#     hardware-receive      (SOF_TIMESTAMPING_RX_HARDWARE)
#     hardware-raw-clock    (SOF_TIMESTAMPING_RAW_HARDWARE)
# PTP Hardware Clock: 0
```

---

## 5. NTP vs PTP Comparison

| Aspect | NTP | PTP |
|--------|-----|-----|
| **Accuracy** | 1 ms - 100 ms | < 1 µs (LAN), ns (with HW) |
| **Timestamping** | Software (OS) | Hardware (NIC/PHY) |
| **Network** | Any IP network | LAN (low latency/jitter req) |
| **Hardware Cost** | None | NIC with PTP, Grandmaster |
| **Protocol** | UDP 123 | UDP 319/320, L2 (Ethertype 0x88F7) |
| **Scalability** | Internet-scale | LAN/VLAN |
| **Configuration** | Simple | Complex (profiles, VLANs) |
| **Security** | NTS (emerging) | Limited (MACsec, IPsec) |
| **Use Cases** | General servers, logs, certs | Telecom, finance, power, industrial |

---

## 6. Time in Virtualized/Cloud Environments

### Challenges

- No hardware clock access
- Hypervisor steals CPU cycles → jitter
- Live migration breaks continuity
- No PTP hardware access (usually)

### Solutions

| Platform | Solution |
|----------|----------|
| **VMware** | VMware Tools time sync (disable, use NTP in guest) |
| **Hyper-V** | Hyper-V time sync (disable, use NTP) |
| **KVM/QEMU** | kvm-clock (paravirtualized), ptp_kvm |
| **AWS** | Amazon Time Sync Service (169.254.169.123) |
| **GCP** | Metadata server (169.254.169.254) |
| **Azure** | Host time sync (disable, use NTP) |

### Best Practice for VMs

```conf
# chrony.conf for VM
pool pool.ntp.org iburst maxsources 4
# Add local metadata service if available
# server 169.254.169.123 iburst  # AWS
# server 169.254.169.254 iburst  # GCP
makestep 1.0 3
rtcsync
```

---

## 7. Monitoring and Troubleshooting

```bash
# NTP status
ntpq -p
chronyc sources -v
chronyc tracking
chronyc ntpdata

# PTP status
pmc -u -b 0 'GET TIME_STATUS_NP'
pmc -u -b 0 'GET PORT_DATA_SET'
phc_ctl /dev/ptp0 get

# System clock
timedatectl status
timedatectl show --property=NTPSynchronized

# Check offset
ntpdate -q pool.ntp.org
chronyc sourcestats
```

### Grafana Dashboards

- **NTP**: `ntpq` exporter → Prometheus → Grafana
- **PTP**: `linuxptp` exporter → Prometheus → Grafana
- Alert on: offset > threshold, stratum 16, reach < 377

---

## Summary

| Protocol | Accuracy | Deployment | Hardware | Best For |
|----------|----------|------------|----------|----------|
| **NTP** | ~1-50 ms | Internet, LAN | None | General servers, certificates, logs |
| **NTP+NTS** | ~1-50 ms | Internet | None | Authenticated time |
| **PTP (SW)** | ~1-10 µs | LAN | NIC (basic) | Better LAN sync |
| **PTP (HW)** | < 100 ns | LAN | PTP NIC, GM | Telecom, finance, power, scientific |

**Recommendation**: 
- **All servers**: chrony with NTS to public pools
- **Critical infrastructure**: PTP with hardware timestamping
- **VMs**: chrony to metadata service + pool

---

## Further Reading

- [RFC 5905](https://tools.ietf.org/html/rfc5905) — NTPv4
- [RFC 8915](https://tools.ietf.org/html/rfc8915) — NTS
- [IEEE 1588-2019](https://standards.ieee.org/ieee/1588/10211/) — PTPv2.1
- [chrony Documentation](https://chrony-project.org/documentation.html)
- [linuxptp](https://linuxptp.sourceforge.net/)
- [NTP Pool Project](https://www.ntppool.org/)
- [Time Synchronization in Financial Networks](https://www.nist.gov/pml/time-and-frequency-division/time-synchronization-financial-networks)

---

## Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [← Remote Access](../07-remote-access/README.md) | [Module 08: Application Layer](../README.md) | [Network Management →](../09-network-management/README.md) |