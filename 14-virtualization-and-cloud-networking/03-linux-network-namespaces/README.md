[Home](../../README.md) > [Module 14](../README.md) > Linux Network Namespaces

# Linux Network Namespaces

**Network namespaces** (`netns`) isolate network stack instances: interfaces, routing tables, firewall rules, sockets, and proc/sys entries. They are the foundation of container networking, VRF-lite, and network virtualization on Linux.

---

## Namespace Types (CLONE_NEWNET)

| Resource | Isolated per netns? |
|----------|---------------------|
| Network interfaces (lo, eth0, veth, vlan, vxlan, bridge) | ✅ Yes |
| Routing tables (main, local, policy routing) | ✅ Yes |
| Netfilter/iptables/nftables rules | ✅ Yes |
| Socket ports (TCP/UDP listeners) | ✅ Yes |
| /proc/net/* , /sys/class/net/* | ✅ Yes |
| Neighbor tables (ARP, NDP) | ✅ Yes |
| Netlink sockets | ✅ Yes |
| **Physical devices** (PCI NICs) | ❌ No (must move into ns) |

---

## Creating & Managing Namespaces

```bash
# Create namespace
ip netns add ns1

# List namespaces
ip netns list
ip netns list-id

# Execute command in namespace
ip netns exec ns1 ip link
ip netns exec ns1 bash

# Delete namespace
ip netns del ns1

# Persistent namespace (survives reboot)
mkdir -p /etc/netns/ns1
echo "nameserver 8.8.8.8" > /etc/netns/ns1/resolv.conf
```

---

## Virtual Ethernet (veth) Pairs

**veth** = virtual Ethernet tunnel — a pair of interfaces connected like a pipe. One end in each namespace.

```mermaid
graph LR
    subgraph NS1["Namespace: ns1"]
        VETH1[veth1<br/>10.1.1.1/24]
    end

    subgraph NS2["Namespace: ns2"]
        VETH2[veth2<br/>10.1.1.2/24]
    end

    VETH1 ===|veth pair| VETH2

    classDef ns fill:#e8eaf6,stroke:#3f51b5;
    class NS1,NS2 ns;
```

```bash
# Create veth pair
ip link add veth1 type veth peer name veth2

# Move veth1 to ns1
ip link set veth1 netns ns1

# Configure in ns1
ip netns exec ns1 ip addr add 10.1.1.1/24 dev veth1
ip netns exec ns1 ip link set veth1 up

# Configure in ns2 (host/root ns)
ip addr add 10.1.1.2/24 dev veth2
ip link set veth2 up

# Test connectivity
ip netns exec ns1 ping 10.1.1.2
```

---

## Linux Bridge

Connects multiple interfaces (physical, veth, vlan, vxlan) at L2.

```bash
# Create bridge
ip link add name br0 type bridge
ip link set br0 up

# Add interfaces to bridge
ip link set veth1 master br0
ip link set veth2 master br0
ip link set eth0 master br0  # physical port

# Show bridge FDB (MAC table)
bridge fdb show dev br0

# VLAN filtering (802.1Q)
ip link set br0 type bridge vlan_filtering 1
bridge vlan add dev veth1 vid 10 pvid untagged
bridge vlan add dev veth2 vid 10 pvid untagged
```

```mermaid
graph TB
    subgraph Bridge["Bridge: br0 (VLAN Filtering Enabled)"]
        direction TB
        P1[Port 1: veth1<br/>PVID 10, Untagged]
        P2[Port 2: veth2<br/>PVID 10, Untagged]
        P3[Port 3: eth0<br/>Tagged: 10,20,30]
        P4[Port 4: vxlan100<br/>Tagged: 10]
    end

    P1 --- P2
    P2 --- P3
    P3 --- P4
```

---

## VLAN Interfaces (802.1Q Sub-interfaces)

```bash
# Create VLAN sub-interface on physical/veth
ip link add link eth0 name eth0.10 type vlan id 10
ip link set eth0.10 up

# In namespace
ip netns exec ns1 ip link add link veth1 name veth1.20 type vlan id 20
```

---

## VRF (Virtual Routing and Forwarding)

Lightweight L3 isolation — separate routing tables, shared interfaces.

```bash
# Create VRF
ip link add vrf-blue type vrf table 10
ip link set vrf-blue up

# Assign interface to VRF
ip link set eth1 master vrf-blue

# Execute in VRF context
ip vrf exec vrf-blue ping 192.168.1.1
ip vrf exec vrf-blue ip route

# Systemd service for persistent VRF
# /etc/systemd/system/vrf-blue.service
```

| VRF vs netns | VRF | netns |
|--------------|-----|-------|
| **Isolation Level** | L3 only (routing tables) | Full stack (L2+L3+sockets) |
| **Interface Ownership** | Interfaces enslaved to VRF | Interfaces moved into ns |
| **Use Case** | Multi-tenancy, VRF-lite, PE routers | Containers, network functions |
| **Overhead** | Lower (single kernel stack) | Higher (separate stack) |

---

## Network Namespace + Bridge Topology

```mermaid
graph TB
    subgraph Host["Host (Root Namespace)"]
        BR[br0<br/>Bridge]
        VETH_H[veth-host]
        VXLAN[vxlan100]
    end

    subgraph NS1["Namespace: ns-app1"]
        VETH1[veth-ns1<br/>10.10.1.10/24]
        LO1[lo]
    end

    subgraph NS2["Namespace: ns-app2"]
        VETH2[veth-ns2<br/>10.10.1.11/24]
        LO2[lo]
    end

    VETH1 ===|veth pair| VETH_H
    VETH2 ===|veth pair| VETH_H2[veth-host2]

    VETH_H --- BR
    VETH_H2 --- BR
    VXLAN --- BR

    classDef ns fill:#e8eaf6,stroke:#3f51b5;
    classDef host fill:#fff3e0,stroke:#ef6c00;
    class NS1,NS2 ns;
    class Host host;
```

---

## iptables / nftables in Namespaces

```bash
# iptables (legacy) - per namespace
ip netns exec ns1 iptables -L
ip netns exec ns1 iptables -A INPUT -p tcp --dport 80 -j ACCEPT

# nftables (modern) - netns-aware
nft list netns ns1 table inet filter
nft add table netns ns1 inet filter
nft add chain netns ns1 inet filter input { type filter hook input priority 0 \; }
nft add rule netns ns1 inet filter input tcp dport 80 accept

# NAT example (ns1 -> internet via host)
ip netns exec ns1 iptables -t nat -A POSTROUTING -o veth1 -j MASQUERADE
# On host: enable IP forwarding + iptables FORWARD rules
```

---

## Practical: Container-like Network Stack

```bash
#!/bin/bash
# create-container-netns.sh

NS="container1"
VETH_HOST="veth-c1-h"
VETH_NS="veth-c1-n"
BRIDGE="cbr0"
SUBNET="10.200.1.0/24"
GW="10.200.1.1"

# 1. Create bridge
ip link add $BRIDGE type bridge
ip addr add $GW/24 dev $BRIDGE
ip link set $BRIDGE up

# 2. Create netns
ip netns add $NS

# 3. Create veth pair
ip link add $VETH_HOST type veth peer name $VETH_NS

# 4. Move NS end to namespace
ip link set $VETH_NS netns $NS

# 5. Configure host end (add to bridge)
ip link set $VETH_HOST master $BRIDGE
ip link set $VETH_HOST up

# 6. Configure namespace end
ip netns exec $NS ip addr add 10.200.1.10/24 dev $VETH_NS
ip netns exec $NS ip link set $VETH_NS up
ip netns exec $NS ip link set lo up
ip netns exec $NS ip route add default via $GW

# 7. DNS
mkdir -p /etc/netns/$NS
echo "nameserver 8.8.8.8" > /etc/netns/$NS/resolv.conf

# 8. Enable NAT for internet access
iptables -t nat -A POSTROUTING -s $SUBNET ! -o $BRIDGE -j MASQUERADE
iptables -A FORWARD -i $BRIDGE -o eth0 -j ACCEPT
iptables -A FORWARD -i eth0 -o $BRIDGE -m state --state RELATED,ESTABLISHED -j ACCEPT

echo "Namespace $NS ready. Test: ip netns exec $NS ping 8.8.8.8"
```

---

## Related Topics

- [Network Virtualization Concepts](01-network-virtualization-concepts/README.md) — Overlay foundations
- [Module 05: IP Addressing & Routing](../05-network-layer/README.md) — IP fundamentals
- [Module 07: Transport Layer](../07-transport-layer/README.md) — Socket isolation
- [Module 11: veth & Bridge](../11-network-devices-and-infrastructure/README.md) — Device architecture
- [Container Networking (CNI)](04-container-networking-cni/README.md) — CNI uses netns/veth/bridge
- [Module 16: Linux Kernel Networking](../16-advanced-networking/06-linux-kernel-networking/README.md) — sk_buff, net_device, qdisc

---

## Key Commands Reference

| Task | Command |
|------|---------|
| Create netns | `ip netns add <name>` |
| List netns | `ip netns list` |
| Run in netns | `ip netns exec <name> <cmd>` |
| Create veth pair | `ip link add <a> type veth peer name <b>` |
| Move iface to netns | `ip link set <iface> netns <name>` |
| Create bridge | `ip link add <name> type bridge` |
| Add to bridge | `ip link set <iface> master <bridge>` |
| Enable VLAN filtering | `ip link set <bridge> type bridge vlan_filtering 1` |
| Create VRF | `ip link add <name> type vrf table <id>` |
| Show FDB | `bridge fdb show dev <bridge>` |

---

**Previous:** [VXLAN & EVPN](02-vxlan-evpn/README.md) | **Next:** [Container Networking (CNI)](04-container-networking-cni/README.md)