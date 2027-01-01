[Home](../../README.md) > [Module 05](../README.md) > Subnetting & Supernetting

# Subnetting & Supernetting

**Subnetting** divides a network into smaller subnetworks. **Supernetting** (CIDR aggregation) combines multiple networks into a larger prefix.

## Subnetting

### Why Subnet?
- Reduce broadcast domains
- Improve security (segmentation)
- Efficient address allocation
- Hierarchical routing

### Subnet Calculation

**Given**: Network `192.168.1.0/24`, need 4 subnets

```
Original:  192.168.1.0/24  (256 addresses, 254 usable)
Borrow:    2 bits          (2^2 = 4 subnets)
New mask:  /26  (255.255.255.192)

Subnets:
┌────────────────────┬─────────────────────┬────────────┬──────────────┐
│ Subnet             │ Range               │ Usable     │ Broadcast    │
├────────────────────┼─────────────────────┼────────────┼──────────────┤
│ 192.168.1.0/26     │ .1 – .62            │ 62         │ .63          │
│ 192.168.1.64/26    │ .65 – .126          │ 62         │ .127         │
│ 192.168.1.128/26   │ .129 – .190         │ 62         │ .191         │
│ 192.168.1.192/26   │ .193 – .254         │ 62         │ .255         │
└────────────────────┴─────────────────────┴────────────┴──────────────┘
```

### Subnetting Algorithm

```python
def subnet(network_cidr, num_subnets):
    """Return list of subnet CIDRs"""
    import ipaddress
    net = ipaddress.ip_network(network_cidr)
    bits_needed = (num_subnets - 1).bit_length()
    new_prefix = net.prefixlen + bits_needed
    return list(net.subnets(new_prefix=new_prefix))
```

### Variable Length Subnet Masking (VLSM)

Allocate subnets by size requirement (largest first):

```
Need:  100 hosts, 50 hosts, 2 hosts (ptp), 2 hosts (ptp)

192.168.1.0/24
├─ 192.168.1.0/25      → 126 usable (for 100)
├─ 192.168.1.128/26    → 62 usable  (for 50)
├─ 192.168.1.192/30    → 2 usable   (ptp link A)
└─ 192.168.1.196/30    → 2 usable   (ptp link B)
```

> **Rule**: Sort requirements descending, allocate largest subnets first.

### Subnet Zero & All-Ones Subnet

Historically, first (subnet zero) and last (all-ones) subnets were reserved. **RFC 1878** (1995) allows using all subnets — modern gear uses them by default.

## Supernetting (Route Aggregation)

Combine contiguous prefixes into a shorter prefix:

```
192.168.0.0/24
192.168.1.0/24
192.168.2.0/24
192.168.3.0/24
    │
    ▼
192.168.0.0/22   (192.168.0.0 – 192.168.3.255)
```

**Requirements for aggregation:**
1. Contiguous address blocks
2. Same prefix length
3. First block's network ID aligns on new boundary

### Aggregation Algorithm

```python
def aggregate(prefixes):
    """Return aggregated prefixes"""
    import ipaddress
    nets = [ipaddress.ip_network(p) for p in prefixes]
    return ipaddress.collapse_addresses(nets)
```

## CIDR Notation Summary

| Notation | Mask | Block Size | Use Case |
|----------|------|------------|----------|
| /8 | 255.0.0.0 | 16.7M | Class A, large ISP |
| /16 | 255.255.0.0 | 65K | Class B, enterprise |
| /24 | 255.255.255.0 | 256 | Class C, LAN |
| /28 | 255.255.255.240 | 16 | Small DMZ |
| /30 | 255.255.255.252 | 4 | Point-to-point |
| /31 | 255.255.255.254 | 2 | Point-to-point (RFC 3021) |
| /32 | 255.255.255.255 | 1 | Host route / loopback |

## Quick Reference: Borrowing Bits

| Borrowed Bits | Subnets Created | New Prefix | Hosts/Subnet |
|---------------|-----------------|------------|--------------|
| 1 | 2 | /25 | 126 |
| 2 | 4 | /26 | 62 |
| 3 | 8 | /27 | 30 |
| 4 | 16 | /28 | 14 |
| 5 | 32 | /29 | 6 |
| 6 | 64 | /30 | 2 |
| 7 | 128 | /31 | 2* |

## Related Topics

- [IPv4 Addressing](02-ipv4-addressing/README.md) — Address classes, private ranges
- [IP Forwarding & LPM](05-ip-forwarding-longest-prefix-match/README.md) — How routers use prefixes
- [Module 06: Routing](../06-routing-protocols/README.md) — Route summarization in OSPF/BGP
- [Module 11: Devices](../11-network-devices-and-infrastructure/README.md) — Router interface addressing
- [Module 14: Cloud](../14-virtualization-and-cloud-networking/README.md) — VPC CIDR planning, subnet design

---

**Previous:** [IPv4 Header Structure](03-ipv4-header-structure/README.md) | **Next:** [IP Forwarding & Longest Prefix Match](05-ip-forwarding-longest-prefix-match/README.md)