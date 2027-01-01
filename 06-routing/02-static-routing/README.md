# 06.2 Static Routing

> **Module**: [06 Routing](../README.md) | **Topic**: 02 of 14 | **Estimated Time**: 45-60 min

---

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Configure static routes (next-hop, interface, recursive)
- [ ] Understand floating static routes for backup paths
- [ ] Explain default routes (0.0.0.0/0, ::/0) and gateway of last resort
- [ ] Compare static vs dynamic routing trade-offs
- [ ] Troubleshoot static routing issues (recursive lookup failure, black holes)

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [01 Routing vs Forwarding](../01-routing-vs-forwarding/README.md) | [Module 06: Routing](../README.md) | [03 Distance Vector Protocols](../03-distance-vector-protocols/README.md) |

**Breadcrumb**: [Home](../../README.md) > [Module 06](../README.md) > **06.2 Static Routing**

---

## 📖 Related Topics

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Connected Routes](../../05-network-layer/01-network-layer-functions/README.md#connected-routes) | 05 | Directly attached networks (AD=0) |
| [Administrative Distance](../06-interior-vs-exterior-gateway-protocols/README.md#administrative-distance) | 06.6 | Static routes AD=1 (Cisco) / 5 (Juniper) |
| [Default Routing](../02-static-routing/README.md#default-routes) | This topic | Gateway of last resort |
| [Route Redistribution](../08-route-redistribution-filtering/README.md) | 06.8 | Redistributing static into dynamic protocols |

---

## 🔑 Key Concepts

### What is Static Routing?

**Static routing** = manually configured routes in the RIB. No routing protocol runs; the administrator defines the path.

| Characteristic | Value |
|----------------|-------|
| **Administrative Distance** | 1 (Cisco), 5 (Juniper) — very trusted |
| **Metric** | Usually 0 or 1 (not used for path selection) |
| **Convergence** | Instant (no protocol), but manual intervention needed for changes |
| **Overhead** | Zero protocol traffic |
| **Scalability** | Poor — O(N²) for full mesh |

---

## 📝 Static Route Types

### 1. Next-Hop Static Route
```cisco
ip route 192.168.10.0 255.255.255.0 10.1.1.2
```
- Next-hop IP must be reachable (recursive lookup)
- Most common type

### 2. Directly Connected / Interface Static Route
```cisco
ip route 192.168.10.0 255.255.255.0 GigabitEthernet0/1
```
- Used for point-to-point links (no ARP needed)
- Avoids recursive lookup

### 3. Fully Specified Static Route (Next-hop + Interface)
```cisco
ip route 192.168.10.0 255.255.255.0 GigabitEthernet0/1 10.1.1.2
```
- Best of both: explicit interface + next-hop
- Prevents recursive lookup issues on multi-access networks

### 4. Default Route (Gateway of Last Resort)
```cisco
ip route 0.0.0.0 0.0.0.0 10.1.1.1
ipv6 route ::/0 2001:db8::1
```
- Matches any destination not in routing table
- Essential for stub networks, Internet edge

### 5. Floating Static Route (Backup)
```cisco
ip route 192.168.10.0 255.255.255.0 10.1.1.2 10
ip route 192.168.10.0 255.255.255.0 10.2.2.2 200
```
- Higher AD than primary (e.g., AD=10 for backup vs OSPF AD=110)
- Activates only when primary route withdrawn

### 6. Recursive Static Route
```cisco
ip route 192.168.10.0 255.255.255.0 10.1.1.2
! 10.1.1.2 learned via OSPF
```
- Next-hop resolved via another route
- **Risk**: If recursive path fails, static route may stay active (black hole)

---

## 📊 Static vs Dynamic Routing Comparison

| Factor | Static Routing | Dynamic Routing |
|--------|----------------|-----------------|
| **Configuration** | Manual per route | Protocol auto-discovers |
| **Adaptability** | None (manual change) | Automatic (topology changes) |
| **Convergence** | Instant (if reachable) | Seconds-minutes |
| **Bandwidth Overhead** | Zero | Hello/LSA/Update packets |
| **CPU/Memory** | Minimal | Moderate to high |
| **Scalability** | Poor (small networks) | Excellent (Internet-scale) |
| **Predictability** | High (deterministic) | Depends on metrics/policies |
| **Troubleshooting** | Simple (show run) | Complex (debug, logs) |
| **Use Case** | Stub, edge, backup, lab | Enterprise core, ISP, DC |

---

## 🔧 Configuration Examples

### Cisco IOS/IOS-XE
```cisco
! Basic static route
ip route 10.10.10.0 255.255.255.0 192.168.1.2

! Default route
ip route 0.0.0.0 0.0.0.0 192.168.1.1

! Floating static (backup for OSPF)
ip route 10.10.10.0 255.255.255.0 192.168.2.2 200

! IPv6
ipv6 route 2001:db8:10::/64 2001:db8:1::2
ipv6 route ::/0 2001:db8:1::1

! Verify
show ip route static
show ipv6 route static
```

### Juniper JunOS
```juniper
routing-options {
    static {
        route 10.10.10.0/24 next-hop 192.168.1.2;
        route 0.0.0.0/0 next-hop 192.168.1.1;
        route 10.10.10.0/24 next-hop 192.168.2.2 preference 200;  ! floating
    }
    rib inet6.0 {
        static {
            route 2001:db8:10::/64 next-hop 2001:db8:1::2;
            route ::/0 next-hop 2001:db8:1::1;
        }
    }
}
```

### Linux (iproute2)
```bash
# Basic
ip route add 10.10.10.0/24 via 192.168.1.2
ip route add default via 192.168.1.1

# With metric (lower = preferred)
ip route add 10.10.10.0/24 via 192.168.2.2 metric 200

# Verify
ip route show
ip -6 route show
```

---

## ⚠️ Common Pitfalls & Troubleshooting

| Issue | Cause | Fix |
|-------|-------|-----|
| **Recursive lookup failure** | Next-hop unreachable, no route to next-hop | Use fully specified route or ensure IGP covers next-hop |
| **Black hole** | Static route points to down interface, no tracking | Use IP SLA / track objects (Cisco) or BFD |
| **Asymmetric routing** | Return path different, firewall drops | Ensure symmetric static routes both directions |
| **Suboptimal path** | Static doesn't adapt to link failure | Use floating static or migrate to dynamic |
| **Typo in prefix/mask** | Manual error | Peer review, automation (Ansible, Terraform) |

### Cisco IP SLA Tracking Example
```cisco
! Track primary next-hop reachability
ip sla 1
 icmp-echo 192.168.1.2 source-ip 192.168.1.1
 frequency 5
ip sla schedule 1 life forever start-time now

track 1 ip sla 1 reachability

! Primary route (tracked)
ip route 10.10.10.0 255.255.255.0 192.168.1.2 track 1

! Floating backup (no track, higher AD)
ip route 10.10.10.0 255.255.255.0 192.168.2.2 200
```

---

## 📋 Summary Checklist

- [ ] Static routes: manual, AD=1/5, zero overhead, no adaptation
- [ ] Types: next-hop, interface, fully specified, default, floating, recursive
- [ ] Default route (0.0.0.0/0, ::/0) = gateway of last resort
- [ ] Floating static = backup with higher AD
- [ ] Recursive lookup risk: next-hop must be reachable
- [ ] Use IP SLA / BFD / track objects for fast failover
- [ ] Best for: stub networks, edge, backup, small labs

---

## 🧪 Quick Self-Test

<details>
<summary><b>Q1: What AD does a static route have on Cisco? On Juniper?</b></summary>
Cisco: 1. Juniper: 5 (preference).
</details>

<details>
<summary><b>Q2: When would you use a floating static route?</b></summary>
As a backup path with higher AD than the primary dynamic routing protocol (e.g., AD 200 vs OSPF 110).
</details>

<details>
<summary><b>Q3: What is recursive lookup in static routing?</b></summary>
Resolving the static route's next-hop IP via another route in the RIB (e.g., static next-hop learned via OSPF).
</details>

<details>
<summary><b>Q4: How do you prevent a static route from creating a black hole when the next-hop fails?</b></summary>
Use IP SLA tracking, BFD, or object tracking to withdraw the route when next-hop unreachable.
</details>

---

## 📚 Further Reading

- **RFC 1812** — Section 3.3.2: Static Routes
- Cisco: *Configuring Static Routing* (IOS/XE/NX-OS guides)
- Juniper: *Static Routes Configuration Guide*
- Linux: `man 8 ip-route`
- [Lab 06.1: Static Routing](../../labs/06-static-routing/README.md)
- [Module 06.8: Route Redistribution](../08-route-redistribution-filtering/README.md) — redistributing static routes

---

<div align="center">

**[⬆ Top](#062-static-routing)** | **[⬅ Prev: Routing vs Forwarding](../01-routing-vs-forwarding/README.md)** | **[📖 Module Index](../README.md)** | **[➡ Next: Distance Vector Protocols →](../03-distance-vector-protocols/README.md)**

</div>