[Home](../../README.md) > [Module 13](../README.md) > Common Failure Scenarios

---

# Common Failure Scenarios

Pattern recognition for the most frequent network failure modes — symptoms, root causes, detection, and resolution playbooks.

## Learning Objectives

By the end of this topic, you will be able to:

- [ ] Recognize symptoms of common failure patterns
- [ ] Quickly isolate root causes using pattern matching
- [ ] Apply proven resolution playbooks
- [ ] Implement preventive measures for each scenario
- [ ] Build runbooks for organizational knowledge retention

---

## Failure Scenario Catalog

```mermaid
graph TB
    subgraph L1[Layer 1: Physical]
        F1[Optics/Cable Failures]
        F2[Power/Environmental]
        F3[Port Hardware Errors]
    end
    
    subgraph L2[Layer 2: Data Link]
        F4[STP Flapping/Loops]
        F5[LACP/MCLAG Issues]
        F6[VLAN Misconfig]
        F7[MAC Flapping]
    end
    
    subgraph L3[Layer 3: Network]
        F8[Routing Loops/Blackholes]
        F9[MTU/Fragmentation]
        F10[Asymmetric Routing]
        F11[BGP Session Flaps]
        F12[Prefix Hijacks/Leaks]
    end
    
    subgraph L4[Layer 4: Transport]
        F13[TCP Retransmit Storms]
        F14[Connection Resets]
        F15[Port Exhaustion]
    end
    
    subgraph L7[Layer 7: Application]
        F16[DNS Failures]
        F17[Certificate Issues]
        F18[Load Balancer Issues]
    end
```

---

## Layer 1: Physical Failures

### 1.1 Optics/Cable Degradation

| Aspect | Details |
|--------|---------|
| **Symptoms** | Intermittent CRC errors, link flaps, reduced throughput, "input errors" / "output errors" incrementing |
| **Detection** | `show interfaces` → CRC, runts, giants; Optical power monitoring (DOM); Cable tester |
| **Root Causes** | Dirty connectors, bend radius violations, cable aging, incompatible optics, temperature extremes |
| **Resolution** | Clean/replace connectors, verify bend radius, replace cable/optic, check compatibility matrix |
| **Prevention** | DOM monitoring alerts (Rx/Tx power), scheduled cleaning, cable management standards |

**Diagnostic Commands:**
```cisco
show interfaces transceiver detail
show interfaces TenGigabitEthernet1/0/1 counters errors
show logging | include CRC
```

**DOM Thresholds (Typical SFP+ SR):**
| Parameter | Alarm Low | Warn Low | Warn High | Alarm High |
|-----------|-----------|----------|-----------|------------|
| Rx Power | -12 dBm | -10 dBm | -1 dBm | 1 dBm |
| Tx Power | -10 dBm | -8 dBm | 2 dBm | 4 dBm |

---

### 1.2 Power/Environmental

| Aspect | Details |
|--------|---------|
| **Symptoms** | Device reloads, port errors, fan failures, temperature alarms, sudden link drops |
| **Detection** | `show environment`, `show power`, `show platform hardware` |
| **Root Causes** | PSU failure, overheating, fan failure, power circuit issues, UPS problems |
| **Resolution** | Replace PSU/fan, clean filters, verify airflow, check power circuits |
| **Prevention** | Environmental monitoring (temp/humidity), redundant PSUs, hot-aisle/cold-aisle |

---

## Layer 2: Data Link Failures

### 2.1 STP Flapping/Loops

> **Cross-Reference:** [Module 04: STP Flapping](../04-data-link-layer/04-stp/README.md)

| Aspect | Details |
|--------|---------|
| **Symptoms** | High CPU, port state changes (BLK→FWD), TC floods, MAC address flapping, broadcast storms |
| **Detection** | `show spanning-tree detail` (TC count), `show mac address-table` (flaps), CPU spikes |
| **Root Causes** | Unidirectional links, duplex mismatch, port channel misconfig, rogue switches, BPDU filtering |
| **Resolution** | Enable BPDU Guard/Filter, Root Guard, Loop Guard, UDLD, fix duplex, remove rogue devices |
| **Prevention** | PortFast on access ports, BPDU Guard everywhere, Root Guard on designated ports, UDLD aggressive |

**STP Troubleshooting Checklist:**
```bash
# Check TC frequency (should be < 1/min stable)
show spanning-tree vlan 10 detail | include "TC count|time since last Topology Change"

# Check for ports flapping
show spanning-tree vlan 10 | include "BLK|LIS|LRN|FWD"

# Identify TC source
show spanning-tree vlan 10 detail | include "from|port"

# Check UDLD status
show udld neighbors
```

---

### 2.2 LACP/MCLAG Issues

| Aspect | Details |
|--------|---------|
| **Symptoms** | Port-channel down, member ports suspended, traffic blackholed, asymmetric hashing |
| **Detection** | `show etherchannel summary`, `show lacp neighbor`, `show port-channel load-balance` |
| **Root Causes** | Mismatched: mode (active/passive), speed/duplex, VLANs, LACP rate, MCLAG peer-link issues |
| **Resolution** | Match configs on both ends, verify peer-link, check MLAG consistency |
| **Prevention** | Template-based config, pre-deployment validation, MLAG health checks |

**LACP State Machine:**
```
DETACHED → WAITING → ATTACHED → SELECTED → COLLECTING → DISTRIBUTING
                    ↑                                    ↓
                    ←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←
                    
Key: DISTRIBUTING = fully operational
```

---

### 2.3 VLAN Misconfiguration

| Aspect | Details |
|--------|---------|
| **Symptoms** | Connectivity fails for specific VLANs, DHCP fails, inter-VLAN routing broken |
| **Detection** | `show vlan brief`, `show interfaces trunk`, `show mac address-table dynamic` |
| **Root Causes** | Missing VLAN in database, trunk allowed VLAN mismatch, native VLAN mismatch, VTP issues |
| **Resolution** | Add VLAN to database, fix trunk allowed list, match native VLANs, disable VTP or fix domain |
| **Prevention** | VLAN provisioning automation, trunk validation scripts, VTP transparent mode |

---

## Layer 3: Network Failures

### 3.1 Routing Blackholes/Loops

> **Cross-Reference:** [Module 06: Route Blackholes](../06-routing/04-route-blackholes/README.md)

| Aspect | Details |
|--------|---------|
| **Symptoms** | Traceroute stops at hop, packets dropped silently, routing table has route but no forwarding |
| **Detection** | `traceroute` (stops at same hop), `show ip route`, `show ip cef`, `show ip traffic` (drop count) |
| **Root Causes** | Null0 route, missing adjacency, recursive resolution failure, uRPF drop, ACL drop |
| **Resolution** | Fix next-hop reachability, add static adjacency, correct recursive routes, adjust uRPF/ACL |
| **Prevention** | Route health monitoring, adjacency validation, uRPF loose mode |

**Blackhole Detection:**
```bash
# Check for Null0 routes
show ip route | include Null0

# Check CEF adjacency
show ip cef 10.0.0.0/8 detail
# Look for "no adjacency" or "punt"

# Check uRPF drops
show ip traffic | include "unreachable|uRPF"
```

---

### 3.2 MTU/Fragmentation Issues

> **Cross-Reference:** [Module 05: MTU/Asymmetric Routing](../05-network-layer/05-mtu-fragmentation/README.md)

| Aspect | Details |
|--------|---------|
| **Symptoms** | Large packets fail (VPN, jumbo frames), PMTUD blackhole, "fragmentation needed but DF set" |
| **Detection** | `ping -s 1472 -M do` (Linux), `ping -f -l 1472` (Windows), ICMP type 3 code 4 |
| **Root Causes** | Mismatched MTU, tunnel overhead (GRE/IPsec/VXLAN), firewall blocking ICMP, PMTUD failure |
| **Resolution** | Match MTU end-to-end, enable MSS clamping, allow ICMP type 3 code 4, set tunnel MTU |
| **Prevention** | Standardize MTU (9000 for DC), MSS clamping on firewalls, ICMP allowance |

**MTU Troubleshooting:**
```bash
# Test path MTU (Linux)
ping -M do -s 1472 10.10.10.1   # 1500 MTU
ping -M do -s 8972 10.10.10.1   # 9000 MTU

# Check interface MTU
show interfaces | include MTU

# Check tunnel MTU
show interfaces Tunnel0 | include MTU
```

---

### 3.3 Asymmetric Routing

> **Cross-Reference:** [Module 05: Asymmetric Routing](../05-network-layer/06-asymmetric-routing/README.md)

| Aspect | Details |
|--------|---------|
| **Symptoms** | Stateful firewall drops, TCP resets, one-way connectivity, load balancer issues |
| **Detection** | Traceroute from both directions differ, firewall logs (TCP SYN without SYN/ACK) |
| **Root Causes** | Multiple paths with different metrics, policy-based routing, HSRP/VRRP misconfig |
| **Resolution** | Symmetric routing design, TCP state bypass, firewall asymmetric routing config |
| **Prevention** | Single path design, ECMP symmetric hashing, firewall asymmetric routing support |

---

### 3.4 BGP Session Flaps

| Aspect | Details |
|--------|---------|
| **Symptoms** | BGP peer state cycles (Idle→Connect→Active→OpenSent→OpenConfirm→Established→Idle), route churn |
| **Detection** | `show bgp neighbors` (flap count, uptime), `show bgp ipv4 unicast summary`, syslog |
| **Root Causes** | Hold timer expiry (keepalive loss), MTU mismatch, TTL=1 (multihop), route-map loops, CPU exhaustion |
| **Resolution** | Increase hold timer, fix MTU, set ebgp-multihop, simplify route-maps, check CPU |
| **Prevention** | BFD for fast detection, appropriate timers, route-map testing, CPU monitoring |

**BGP Flap Analysis:**
```bash
# Check flap statistics
show bgp ipv4 unicast neighbors 192.0.2.1 | include "flaps|uptime"

# Check for route-map loops
show bgp ipv4 unicast neighbors 192.0.2.1 received-routes | head -20

# Enable BFD
router bgp 65001
 neighbor 192.0.2.1 fall-over bfd
```

---

## Layer 4: Transport Failures

### 4.1 TCP Retransmission Storms

| Aspect | Details |
|--------|---------|
| **Symptoms** | High retransmit rate, low throughput, application timeouts, duplicate ACKs |
| **Detection** | Packet capture (Wireshark: `tcp.analysis.retransmission`), netstat -s |
| **Root Causes** | Congestion, packet loss, bufferbloat, middlebox interference, window scaling issues |
| **Resolution** | Identify loss location (traceroute + capture), QoS, ECN, buffer tuning, MSS clamping |
| **Prevention** | Active queue management (RED/CoDel), ECN, proper buffer sizing |

---

### 4.2 Connection Resets (RST)

| Aspect | Details |
|--------|---------|
| **Symptoms** | "Connection reset by peer", intermittent failures, RST packets in capture |
| **Detection** | `tcp.flags.reset == 1` in Wireshark, firewall logs, application logs |
| **Root Causes** | Application crash, firewall/IDS blocking, load balancer timeout, TCP keepalive failure, port exhaustion |
| **Resolution** | Check application health, firewall rules, LB idle timeout, increase ephemeral ports |
| **Prevention** | Health checks, appropriate timeouts, connection pooling, monitoring |

**Common RST Sources:**
| Source | Indicator |
|--------|-----------|
| **Application** | RST after data, FIN not seen |
| **Firewall** | RST on SYN (block), RST mid-flow (policy) |
| **Load Balancer** | RST on idle timeout, RST on backend failure |
| **OS** | RST on listen queue overflow, RST on invalid state |

---

## Layer 7: Application Failures

### 7.1 DNS Failures

> **Cross-Reference:** [Module 08: DNS Issues](../08-network-management-protocols/04-dns/README.md)

| Aspect | Details |
|--------|---------|
| **Symptoms** | "Name resolution failed", intermittent resolution, slow lookups, NXDOMAIN for valid names |
| **Detection** | `dig`, `nslookup`, `dnsperf`, packet capture (DNS QR, RCODE) |
| **Root Causes** | Server down, network unreachable, delegation broken, cache poisoning, rate limiting, EDNS0 issues |
| **Resolution** | Verify server health, check delegation, flush caches, allow EDNS0/TCP, increase rate limits |
| **Prevention** | Multiple recursive resolvers, DNSSEC validation, monitoring (dnsperf), anycast DNS |

---

### 7.2 Certificate/TLS Issues

| Aspect | Details |
|--------|---------|
| **Symptoms** | "Certificate expired", "Hostname mismatch", "Untrusted CA", "Handshake failed", TLS alerts |
| **Detection** | Browser errors, `openssl s_client`, certificate monitoring, TLS alerts in capture |
| **Root Causes** | Expired cert, wrong CN/SAN, missing intermediate, revoked cert, protocol/cipher mismatch |
| **Resolution** | Renew/replace cert, fix SAN, install full chain, update trust store, negotiate protocols |
| **Prevention** | Certificate automation (ACME/Let's Encrypt), monitoring (expiry alerts), CT log monitoring |

**Certificate Checks:**
```bash
# Check certificate details
openssl s_client -connect example.com:443 -servername example.com </dev/null

# Check expiry
openssl x509 -in cert.pem -text -noout | grep "Not After"

# Verify chain
openssl verify -CAfile ca-bundle.crt cert.pem
```

---

## Failure Pattern Quick Reference

| Symptom Pattern | Most Likely Scenario | First Diagnostic |
|-----------------|---------------------|------------------|
| CRC errors + link flaps | Optic/cable degradation | `show int transceiver detail` |
| High CPU + TC floods | STP loop/flap | `show spanning-tree detail` |
| Port-channel down | LACP mismatch | `show lacp neighbor` |
| Traceroute stops mid-path | Blackhole | `show ip cef <prefix> detail` |
| Large packets fail, small work | MTU issue | `ping -M do -s 1472` |
| One-way connectivity | Asymmetric routing | Bidirectional traceroute |
| BGP flap every 90-180s | Hold timer / keepalive loss | `show bgp neighbors` |
| High retransmits, low throughput | Congestion/loss | Packet capture both ends |
| RST on connection start | Firewall block | Firewall logs, capture at firewall |
| DNS works sometimes | Multiple resolvers, one broken | `dig @each-resolver` |
| TLS handshake fails | Cert/Cipher mismatch | `openssl s_client` |

---

## Building Organizational Runbooks

### Runbook Template per Scenario

```markdown
# RUNBOOK: [Scenario Name] (ID: FLT-XXX)

## Quick Diagnosis (30 seconds)
- [ ] Check: [Single command to confirm]
- [ ] Expected: [Normal output]
- [ ] If abnormal: Go to Step 2

## Detailed Diagnosis (5 minutes)
1. [Command 1] → Look for: [pattern]
2. [Command 2] → Look for: [pattern]
3. [Command 3] → Look for: [pattern]

## Root Cause Categories
| Category | Probability | Indicators |
|----------|-------------|------------|
| [Cause 1] | High | [Indicators] |
| [Cause 2] | Medium | [Indicators] |

## Resolution Steps
### For [Cause 1]:
1. [Step 1]
2. [Step 2]
3. Verify: [Validation command]

### For [Cause 2]:
1. [Step 1]
2. [Step 2]
3. Verify: [Validation command]

## Escalation
- If not resolved in [time]: Escalate to [team/role]
- Vendor case needed if: [criteria]

## Prevention
- [Monitoring alert to add]
- [Config standard to enforce]
- [Automation to implement]

## Related Incidents
- INC-XXXX: [Link]
- INC-YYYY: [Link]
```

---

## Related Topics

| Topic | Module | Relationship |
|-------|--------|--------------|
| [STP Flapping](../04-data-link-layer/04-stp/README.md) | 04 | Detailed STP failure analysis |
| [MTU/Asymmetric Routing](../05-network-layer/05-mtu-fragmentation/README.md) | 05 | MTU and asymmetric routing deep dive |
| [Route Blackholes](../06-routing/04-route-blackholes/README.md) | 06 | Routing failure analysis |
| [DNS Issues](../08-network-management-protocols/04-dns/README.md) | 08 | DNS troubleshooting |
| [Packet Analysis](../07-packet-analysis-wireshark/README.md) | 13 | Using captures to diagnose these scenarios |

---

## Navigation

👈 **Previous:** [Packet Analysis with Wireshark](../07-packet-analysis-wireshark/README.md)

📚 **Module Index:** [Module 13: Network Management & Troubleshooting](../README.md)

---

## Module 13 Complete!

You have completed all 8 topics in Module 13:

1. ✅ [Network Management Architectures](../01-network-management-architectures/README.md)
2. ✅ [SNMP Deep Dive](../02-snmp-deep-dive/README.md)
3. ✅ [Modern Management: NETCONF/RESTCONF/gNMI](../03-modern-management-netconf-restconf-gnmi/README.md)
4. ✅ [Configuration Management & IaC](../04-configuration-management-iac/README.md)
5. ✅ [Monitoring & Observability](../05-monitoring-observability/README.md)
6. ✅ [Troubleshooting Methodologies](../06-troubleshooting-methodologies/README.md)
7. ✅ [Packet Analysis with Wireshark](../07-packet-analysis-wireshark/README.md)
8. ✅ [Common Failure Scenarios](../08-common-failure-scenarios/README.md)

**Next Module:** [Module 14: Cloud Networking](../../14-virtualization-and-cloud-networking/README.md)