[Home](../../README.md)
> [Module 16: Advanced Networking Concepts](../README.md)
> Linux Kernel Networking Internals

[← Previous Topic](../05-dpdk-high-performance/README.md)
[Module Index](../README.md)
[Next Topic →](../07-network-function-virtualization/README.md)

---

# Linux Kernel Networking Internals

Deep dive into the Linux kernel networking stack: packet path, socket layer, TCP/IP implementation, traffic control, and modern extensions (XDP, BPF, io_uring).

## Learning Objectives

- [ ] Trace packet flow: NIC → driver → XDP → tc → netfilter → socket
- [ ] Understand sk_buff, net_device, socket, inet_connection_sock
- [ ] Configure advanced traffic control: HTB, FQ, CAKE, QFQ
- [ ] Use netlink for kernel/userspace communication
- [ ] Debug with ftrace, bpftrace, perf, dropwatch

---

## Packet Processing Path

```mermaid
graph TD
    A[NIC RX Interrupt] --> B[NAPI Poll]
    B --> C[XDP Hook]
    C --> D{XDP Verdict}
    D -->|XDP_PASS| E[skb_alloc]
    D -->|XDP_DROP| F[Drop]
    D -->|XDP_TX| G[TX Same IF]
    D -->|XDP_REDIRECT| H[Redirect]
    
    E --> I[netif_receive_skb]
    I --> J[Ingress tc-BPF]
    J --> K[Netfilter: NF_INET_PRE_ROUTING]
    K --> L[Routing Decision]
    L --> M[Netfilter: NF_INET_LOCAL_IN]
    M --> N[Socket Lookup]
    N --> O[TCP/UDP Input]
    O --> P[Socket Queue]
    P --> Q[Application Read]
    
    style C fill:#fff3e0
    style J fill:#e3f2fd
    style K fill:#fce4ec
```

### Key Data Structures

```c
// struct sk_buff - socket buffer (packet metadata)
struct sk_buff {
    struct sk_buff *next, *prev;
    struct sock *sk;           // owning socket
    struct net_device *dev;    // ingress/egress device
    unsigned char *head, *data, *tail, *end;
    unsigned int len, data_len;
    __u16 queue_mapping;       // RSS queue
    __u16 tc_index;            // traffic class
    __u32 mark;                // fwmark
    __u32 priority;            // SKB priority
    struct nf_conntrack *ct;   // conntrack
    struct bpf_prog *xdp_prog; // XDP program
    // ... 200+ fields
};

// struct net_device - network interface
struct net_device {
    char name[IFNAMSIZ];
    struct net_device_ops *netdev_ops;
    struct ethtool_ops *ethtool_ops;
    struct napi_struct *napi;
    unsigned int mtu;
    unsigned int flags;        // IFF_UP, IFF_RUNNING, IFF_PROMISC
    netdev_features_t features; // NETIF_F_HW_CSUM, TSO, GRO, LRO
    // XDP support
    struct bpf_prog *xdp_prog;
    // ...
};

// struct sock - socket (transport endpoint)
struct sock {
    struct sock_common __sk_common;
    struct proto *sk_prot;     // tcp_prot, udp_prot
    struct socket *sk_socket;
    struct sk_buff_head sk_receive_queue;
    struct sk_buff_head sk_write_queue;
    struct sk_filter *sk_filter; // BPF socket filter
    // ...
};
```

---

## Socket Layer & Network Namespace

```mermaid
graph LR
    A[Application] --> B[sys_socket]
    B --> C[sock_create]
    C --> D[inet_create]
    D --> E[sk_alloc]
    E --> F[proto->init]
    F --> G[sk->sk_prot = proto]
    
    style G fill:#e8f5e9
```

### Network Namespace Isolation

```bash
# Create network namespace
ip netns add ns1

# Move interface to namespace
ip link set eth1 netns ns1

# Execute in namespace
ip netns exec ns1 ip addr add 10.0.0.1/24 dev eth1
ip netns exec ns1 ip link set eth1 up

# veth pair for namespace communication
ip link add veth0 type veth peer name veth1
ip link set veth1 netns ns1
ip addr add 10.0.0.1/24 dev veth0
ip netns exec ns1 ip addr add 10.0.0.2/24 dev veth1
```

---

## Traffic Control (tc)

```mermaid
graph TD
    A[Root Qdisc] --> B[Classful: HTB, CBQ, HFSC]
    A --> C[Classless: FQ, CAKE, QFQ, RED]
    
    B --> D[Classes]
    D --> E[Filters: u32, fw, flower, bpf]
    
    C --> F[Direct Packet Scheduling]
```

### Hierarchical Token Bucket (HTB)

```bash
# Create root HTB qdisc
tc qdisc add dev eth0 root handle 1: htb default 30

# Create parent class (100Mbps)
tc class add dev eth0 parent 1: classid 1:1 htb rate 100mbit burst 15k

# Create child classes
tc class add dev eth0 parent 1:1 classid 1:10 htb rate 50mbit ceil 100mbit burst 15k prio 1
tc class add dev eth0 parent 1:1 classid 1:20 htb rate 30mbit ceil 50mbit burst 15k prio 2
tc class add dev eth0 parent 1:1 classid 1:30 htb rate 20mbit ceil 30mbit burst 15k prio 3

# Attach filters (u32)
tc filter add dev eth0 protocol ip parent 1:0 prio 1 u32 \
  match ip dport 80 0xffff flowid 1:10
tc filter add dev eth0 protocol ip parent 1:0 prio 1 u32 \
  match ip dport 443 0xffff flowid 1:10
tc filter add dev eth0 protocol ip parent 1:0 prio 2 u32 \
  match ip sport 22 0xffff flowid 1:20

# FQ_Codel for fair queuing (modern default)
tc qdisc add dev eth0 root fq_codel
```

### CAKE (Common Applications Kept Enhanced)

```bash
# Single-command AQM + shaper
tc qdisc add dev eth0 root cake bandwidth 100mbit \
  rtt 100ms nat dual-srchost

# Overhead compensation (DOCSIS, Ethernet)
tc qdisc add dev eth0 root cake bandwidth 100mbit \
  overhead 22 mpu 64
```

---

## Netfilter & Conntrack

```mermaid
graph LR
    A[Netfilter Hooks] --> B[PRE_ROUTING]
    A --> C[INPUT]
    A --> D[FORWARD]
    A --> E[OUTPUT]
    A --> F[POST_ROUTING]
    
    B --> G[Connection Tracking]
    G --> H[State: NEW/ESTABLISHED/RELATED/INVALID]
    H --> I[NAT: SNAT/DNAT/MASQUERADE]
```

### nftables (Modern Replacement for iptables)

```bash
# Table and chain
nft add table inet filter
nft add chain inet filter input { type filter hook input priority 0 \; policy drop \; }
nft add chain inet filter forward { type filter hook forward priority 0 \; policy drop \; }
nft add chain inet filter output { type filter hook output priority 0 \; policy accept \; }

# Rules
nft add rule inet filter input iif lo accept
nft add rule inet filter input ct state established,related accept
nft add rule inet filter input tcp dport { 22, 80, 443 } accept
nft add rule inet filter input icmp type echo-request limit rate 5/second accept

# NAT
nft add table nat
nft add chain nat postrouting { type nat hook postrouting priority 100 \; }
nft add rule nat postrouting oif eth0 masquerade
```

---

## TCP Implementation Internals

### Congestion Control Algorithms

| Algorithm | Loss-Based | Delay-Based | Hybrid | BBR |
|-----------|------------|-------------|--------|-----|
| **Cubic** | ✓ | | | Default Linux |
| **BBR v2/v3** | | | | Model-based |
| **Vegas** | | ✓ | | Delay-based |
| **Westwood** | | | ✓ | Bandwidth est. |
| **DCTCP** | | | | Datacenter (ECN) |

```bash
# View/set congestion control
sysctl net.ipv4.tcp_available_congestion_control
sysctl net.ipv4.tcp_congestion_control=bbr

# TCP tuning for high throughput
sysctl -w net.core.rmem_max=16777216
sysctl -w net.core.wmem_max=16777216
sysctl -w net.ipv4.tcp_rmem='4096 87380 16777216'
sysctl -w net.ipv4.tcp_wmem='4096 65536 16777216'
sysctl -w net.ipv4.tcp_window_scaling=1
sysctl -w net.ipv4.tcp_timestamps=1
sysctl -w net.ipv4.tcp_sack=1
sysctl -w net.ipv4.tcp_fastopen=3
```

---

## Modern Kernel Networking

### io_uring for Network I/O

```c
// Zero-copy socket I/O with io_uring
struct io_uring ring;
io_uring_queue_init(256, &ring, 0);

// Prepare recvmsg
struct io_uring_sqe *sqe = io_uring_get_sqe(&ring);
io_uring_prep_recvmsg(sqe, sockfd, &msg, 0);
sqe->flags |= IOSQE_BUFFER_SELECT;
sqe->buf_group = 1;  // Registered buffer group

io_uring_submit(&ring);

// Wait for completion
struct io_uring_cqe *cqe;
io_uring_wait_cqe(&ring, &cqe);
// cqe->res = bytes received
io_uring_cqe_seen(&ring, cqe);
```

### BPF Integration Points

| Hook | Program Type | Use Case |
|------|--------------|----------|
| XDP | `BPF_PROG_TYPE_XDP` | Early packet processing |
| tc (ingress/egress) | `BPF_PROG_TYPE_SCHED_CLS` | Traffic shaping, filtering |
| cgroup | `BPF_PROG_TYPE_CGROUP_SKB` | Container networking |
| socket | `BPF_PROG_TYPE_SOCK_OPS` | TCP congestion, RTO |
| flow_dissector | `BPF_PROG_TYPE_FLOW_DISSECTOR` | Custom flow keys |
| lwt | `BPF_PROG_TYPE_LWT_*` | Lightweight tunnels |

---

## Debugging & Observability

```bash
# Drop monitoring
dropwatch -l kas

# Packet trace
bpftrace -e 'kprobe:netif_receive_skb { @[comm] = count(); }'

# TCP retransmits
bpftrace -e 'kprobe:tcp_retransmit_skb { @[pid,comm] = count(); }'

# Socket latency
bpftrace -e 'kprobe:tcp_sendmsg { @start[tid] = nsecs; } kretprobe:tcp_sendmsg /@start[tid]/ { @lat = hist(nsecs - @start[tid]); delete(@start[tid]); }'

# Network namespace list
ip netns list
lsns -t net

# Conntrack table
conntrack -L
nft list table inet filter
```

---

## Cross-References

| Module | Topic | Relationship |
|--------|-------|--------------|
| [Module 05](../../05-forwarding-plane/README.md) | IP Stack | Forwarding, routing, FIB |
| [Module 07](../../07-transport-layer/README.md) | TCP Stack | Congestion control, sockets |
| [Module 14](../../14-service-provider-mpls/README.md) | Container Networking | CNI, veth, netns, eBPF CNI |
| [Module 16](../04-ebpf-xdp-networking/README.md) | eBPF/XDP | Kernel hooks, verifier, maps |

---

## Hands-On Lab

```bash
# Kernel config for networking
zcat /proc/config.gz | grep -E "NET|TCP|XDP|BPF"

# Compile kernel with networking debug
make menuconfig
# Networking support → Networking options → [*] TCP: advanced congestion control
# [*] Network packet drop monitoring
# [*] BPF JIT

# ftrace networking events
echo 1 > /sys/kernel/debug/tracing/events/net/enable
cat /sys/kernel/debug/tracing/trace

# Netlink monitor
strace -f -e trace=network ip link set eth0 up
```

---

## Further Reading

- [Linux Kernel Networking](https://www.kernel.org/doc/html/latest/networking/index.html)
- [TCP Implementation](https://www.kernel.org/doc/html/latest/networking/ip-sysctl.html)
- [Traffic Control](https://man7.org/linux/man-pages/man8/tc.8.html)
- [nftables](https://wiki.nftables.org/)
- [io_uring](https://kernel.dk/io_uring.pdf)
- [BPF Documentation](https://docs.kernel.org/bpf/)
- [Understanding Linux Network Internals](https://www.oreilly.com/library/view/understanding-linux-network/0596002556/)

---

[<< Previous: DPDK High Performance](../05-dpdk-high-performance/README.md) | [Module 16 Index](../README.md) | [Next: Network Function Virtualization >>](../07-network-function-virtualization/README.md)

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Network Layer (Module 05)](../05-network-layer/README.md) | Forwarding | Kernel forwarding |
| [Network Devices (Module 11)](../11-network-devices-and-infrastructure/README.md) | Router | Linux router |
| [Cloud Networking (Module 14)](../14-virtualization-and-cloud-networking/README.md) | Namespaces | Kernel namespaces |


<div align="center">
**[⬆ Back to Top](#linux-kernel-networking-internals)** | **[📖 Module Index](../README.md)** | **[← Previous](../05-dpdk-high-performance/README.md)** | **[Next →](../07-network-function-virtualization/README.md)**
</div>
