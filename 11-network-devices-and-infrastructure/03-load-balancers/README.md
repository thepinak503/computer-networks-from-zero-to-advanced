[Home](../../README.md) > [Module 11](../README.md) > Load Balancers

---

# Load Balancers

> **Module 11, Topic 3** | **Status**: 📋 Planned | **Estimated Effort**: 3-4 hours

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Explain L4 (transport) vs L7 (application) load balancing
- [ ] Describe common load balancing algorithms and their trade-offs
- [ ] Understand health checking mechanisms (active, passive, synthetic)
- [ ] Analyze DSR (Direct Server Return) vs proxy modes
- [ ] Compare hardware, software, and cloud-native load balancers
- [ ] Evaluate modern architectures (MAGLEV, Envoy, eBPF-based)

---

## 🧠 Mental Model

```
┌─────────────────────────────────────────────────────────────────────┐
│                      LOAD BALANCER ARCHITECTURE                      │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│   CLIENTS                                                            │
│     │                                                                │
│     ▼                                                                │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │                    LOAD BALANCER                             │   │
│  │                                                              │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌────────────────────┐  │   │
│  │  │  LISTENER   │─►│  POLICY     │─►│  BACKEND POOL      │  │   │
│  │  │  (VIP:Port) │  │  ENGINE     │  │  Selection + Health│  │   │
│  │  └─────────────┘  └─────────────┘  └────────────────────┘  │   │
│  │        │                │                   │               │   │
│  │        ▼                ▼                   ▼               │   │
│  │  ┌─────────────────────────────────────────────────────┐   │   │
│  │  │              PROCESSING LAYER                        │   │   │
│  │  │  L4: 5-tuple hash, NAT, DSR                         │   │   │
│  │  │  L7: HTTP parsing, routing, TLS termination         │   │   │
│  │  └─────────────────────────────────────────────────────┘   │   │
│  └─────────────────────────────────────────────────────────────┘   │
│     │                                                                │
│     ▼                                                                │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐           │
│  │ Server 1 │  │ Server 2 │  │ Server 3 │  │ Server N │  BACKENDS │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘           │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 📚 Core Concepts

### 1. L4 vs L7 Load Balancing

| Aspect | Layer 4 (Transport) | Layer 7 (Application) |
|--------|---------------------|----------------------|
| **Visibility** | IP + Port (5-tuple) | Full HTTP/HTTP2/gRPC |
| **Decision Basis** | Source/Dest IP, Port, Protocol | URL, Headers, Cookies, Body |
| **Latency** | Lower (minimal processing) | Higher (parsing, termination) |
| **Throughput** | Higher (100s Gbps) | Lower (10s Gbps) |
| **Features** | DSR, SYN proxy, basic NAT | Content routing, auth, rate limit |
| **TLS** | Pass-through only | Termination, offload, re-encrypt |
| **Protocol Support** | TCP, UDP, SCTP, QUIC | HTTP/1.1, HTTP/2, gRPC, WebSocket |

#### L4 Load Balancing (5-tuple Hash)
```
┌─────────────────────────────────────────────────────────────┐
│                    L4 HASH-BASED LB                          │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Packet: [SRC IP] [DST IP] [SRC PORT] [DST PORT] [PROTO]   │
│                      │                    │                  │
│                      ▼                    ▼                  │
│            ┌─────────────────────────────────────┐          │
│            │      CONSISTENT HASH RING           │          │
│            │                                     │          │
│            │  Server A  ●──────────────────●     │          │
│            │            │                   │     │          │
│            │  Server B  ●                   ●     │          │
│            │            │                   │     │          │
│            │  Server C  ●───────────────●   │     │          │
│            │                                 │          │
│            │  Hash(5-tuple) → Position on ring        │          │
│            │  Next server clockwise = selected         │          │
│            └─────────────────────────────────────┘          │
│                                                              │
│  ✓ Per-flow consistency (no reordering)                     │
│  ✓ Minimal state                                            │
│  ✗ No visibility into application health                    │
│  ✗ Can't route based on URL/content                         │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### L7 Load Balancing (Content-Aware)
```
┌─────────────────────────────────────────────────────────────┐
│                    L7 REQUEST ROUTING                        │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  HTTP Request:                                               │
│  GET /api/users/123 HTTP/1.1                                │
│  Host: api.example.com                                      │
│  Authorization: Bearer <token>                              │
│  X-User-ID: 456                                             │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  ROUTING RULES                                      │    │
│  │  ┌──────────────────────────────────────────────┐   │    │
│  │  │ if (path.startsWith("/api/v1/"))             │   │    │
│  │  │     → backend-api-v1 (canary 10%)            │   │    │
│  │  │ elif (header("X-User-ID") % 2 == 0)          │   │    │
│  │  │     → backend-even                           │   │    │
│  │  │ elif (cookie("session") exists)              │   │    │
│  │  │     → backend-sticky                         │   │    │
│  │  │ else                                         │   │    │
│  │  │     → backend-default                        │   │    │
│  │  └──────────────────────────────────────────────┘   │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  ✓ Content-based routing                                    │
│  ✓ TLS termination, auth offload                            │
│  ✓ Request/response transformation                          │
│  ✗ Higher latency, CPU intensive                            │
│  ✗ Connection state complexity                              │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

### 2. Load Balancing Algorithms

#### Static Algorithms
| Algorithm | Description | Best For |
|-----------|-------------|----------|
| **Round Robin** | Sequential distribution | Homogeneous backends |
| **Weighted RR** | Weight-based distribution | Heterogeneous capacity |
| **IP Hash** | Source IP → backend mapping | Session affinity (no cookies) |
| **URL Hash** | Request URL → backend | Caching optimization |

#### Dynamic Algorithms
| Algorithm | Description | Best For |
|-----------|-------------|----------|
| **Least Connections** | Fewest active connections | Variable request latency |
| **Least Response Time** | Lowest avg response time | Latency-sensitive apps |
| **Weighted Least Conn** | LC × weight | Heterogeneous + variable |
| **Adaptive/Feedback** | Real-time metrics (CPU, QPS) | Auto-scaling environments |

#### Modern Algorithms
```
┌─────────────────────────────────────────────────────────────┐
│              ADVANCED LOAD BALANCING ALGORITHMS              │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  1. POWER OF TWO CHOICES (P2C)                              │
│     • Pick 2 random backends, send to less loaded           │
│     • Exponential improvement over random                   │
│     • Used in: Google MAGLEV, Netflix, HAProxy              │
│                                                              │
│  2. CONSISTENT HASHING WITH BOUNDED LOADS                   │
│     • Consistent hash + capacity constraints                │
│     • Prevents hotspots during scaling                      │
│     • Used in: gRPC, Envoy, Cassandra                       │
│                                                              │
│  3. LEAST REQUEST + LATENCY (EWMA)                          │
│     • Exponentially weighted moving average of latency      │
│     • Adapts to backend performance changes                 │
│     • Used in: Envoy, gRPC LB                               │
│                                                              │
│  4. RING HASH / KETAMA                                      │
│     • Servers on ring, keys map to nearest server           │
│     • Minimal reshuffle on add/remove                       │
│     • Used in: Memcached, Redis Cluster, MAGLEV             │
│                                                              │
│  5. MAGLEV HASHING (Google)                                 │
│     • Permutation-based consistent hashing                  │
│     • Near-perfect uniformity, minimal disruption           │
│     • Handles 1M+ backends, 10M+ QPS                        │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

### 3. Health Checking

```
┌─────────────────────────────────────────────────────────────┐
│                  HEALTH CHECK TYPES                          │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ACTIVE (Probing)                                           │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  HTTP/HTTPS    │ GET /health → 200 OK               │    │
│  │  TCP           │ SYN → SYN/ACK → RST                │    │
│  │  gRPC          │ grpc.health.v1.Health/Check        │    │
│  │  Custom        │ Script/binary execution            │    │
│  │                │                                    │    │
│  │  Interval: 5-30s, Timeout: 2-10s, Threshold: 2-3   │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  PASSIVE (In-band)                                          │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • Monitor real traffic for failures                │    │
│  │  • HTTP 5xx, TCP RST, connection timeout            │    │
│  │  • Faster detection, no extra traffic               │    │
│  │  • Can't detect idle backend failures               │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  SYNTHETIC (Canary)                                         │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • Realistic transaction simulation                 │    │
│  │  • Login → Query → Logout                           │    │
│  │  • Validates full application stack                 │    │
│  │  • Higher cost, run less frequently                 │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Health Check State Machine
```
┌─────────────────────────────────────────────────────────────┐
│              BACKEND HEALTH STATE MACHINE                    │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│      ┌─────────┐     Success (N)      ┌─────────┐           │
│      │ STARTING│ ───────────────────► │ HEALTHY │           │
│      └─────────┘                      └────┬────┘           │
│         ▲                                  │                │
│         │ Failure (M)                      │ Failure (M)    │
│         │                                  ▼                │
│         │                          ┌─────────────┐          │
│         └───────────────────────── │ UNHEALTHY   │          │
│                                    └─────────────┘          │
│                                                              │
│  Parameters:                                                 │
│  • Healthy Threshold (N): Consecutive successes to mark up  │
│  • Unhealthy Threshold (M): Consecutive failures to mark down│
│  • Interval: Time between checks                            │
│  • Timeout: Max wait for response                           │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

### 4. Forwarding Modes

#### Proxy Mode (Full Proxy)
```
┌─────────────────────────────────────────────────────────────┐
│                    PROXY MODE (TERMINATING)                  │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Client ──► [LB: VIP] ──► [LB: SNAT IP] ──► Backend        │
│                  │                  │                        │
│                  ▼                  ▼                        │
│            TCP Termination    New Connection                │
│            (Optional TLS)     (Source NAT)                  │
│                                                              │
│  ✓ Full L7 visibility                                       │
│  ✓ TLS termination, content inspection                      │
│  ✓ Connection pooling, multiplexing                         │
│  ✗ Higher latency                                           │
│  ✗ LB becomes bottleneck (stateful)                         │
│  ✗ Backend sees LB IP, not client IP (needs X-Forwarded-For)│
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### DSR (Direct Server Return)
```
┌─────────────────────────────────────────────────────────────┐
│                    DSR MODE (NON-TERMINATING)                │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Client ──► [LB: VIP] ──► Backend ──► Client (Direct)       │
│                  │              │                            │
│                  ▼              ▼                            │
│            L4 Forward      Backend has VIP                   │
│            (No SNAT)       on loopback                       │
│                                                              │
│  ✓ Ultra-low latency (return path bypasses LB)              │
│  ✓ LB handles only ingress (massive scale)                  │
│  ✓ Backend sees real client IP                              │
│  ✗ No L7 processing (L4 only)                               │
│  ✗ No TLS termination                                       │
│  ✗ Backend must not send RST for LB's SYN                   │
│  ✗ Asymmetric routing challenges                            │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Hybrid: NAT + DSR
```
┌─────────────────────────────────────────────────────────────┐
│              FULL NAT vs DSR vs HYBRID                       │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  FULL NAT (Proxy):        Client IP → LB IP → Backend IP    │
│  DSR:                     Client IP → VIP → Backend (VIP)   │
│  HYBRID (AWS NLB):        Client IP → LB → Backend (preserve│
│                           client IP via proxy protocol)     │
│                                                              │
│  Proxy Protocol v1/v2:                                      │
│  PROXY TCP4 192.168.1.100 10.0.1.50 54321 80\r\n           │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

### 5. Modern Load Balancer Architectures

#### Google MAGLEV
```
┌─────────────────────────────────────────────────────────────┐
│                    MAGLEV ARCHITECTURE                       │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  • Software L4 LB on commodity servers                      │
│  • Consistent hashing (Maglev hashing)                      │
│  • 1M+ connections per core                                 │
│  • Connection tracking in userspace (XDP/eBPF)              │
│  • ECMP for scaling across MAGLEV instances                 │
│  • No dedicated hardware                                    │
│                                                              │
│  Flow:                                                       │
│  Client → Router (ECMP) → MAGLEV Pool → Backend             │
│                                                              │
│  Key Innovations:                                           │
│  • Connection migration without disruption                  │
│  • Sub-millisecond failover                                 │
│  • Programmable via config (not code)                       │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Envoy Proxy (L7 Service Mesh)
```
┌─────────────────────────────────────────────────────────────┐
│                    ENVOY ARCHITECTURE                        │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                  LISTENER                            │    │
│  │  • Address:port, TLS config, filter chain            │    │
│  └─────────────────────┬────────────────────────────────┘    │
│                        │                                      │
│                        ▼                                      │
│  ┌─────────────────────────────────────────────────────┐    │
│  │              FILTER CHAIN (Pipeline)                 │    │
│  │  ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐        │    │
│  │  │ Network│ │  HTTP  │ │ Router │ │ Cluster│        │    │
│  │  │ Filter │ │ Filter │ │ Filter │ │ Manager│        │    │
│  │  └────────┘ └────────┘ └────────┘ └────────┘        │    │
│  └─────────────────────────────────────────────────────┘    │
│                        │                                      │
│                        ▼                                      │
│  ┌─────────────────────────────────────────────────────┐    │
│  │              CLUSTER MANAGER                         │    │
│  │  • Service Discovery (EDS, CDS, SDS)                │    │
│  │  • Load Balancing (L4/L7 algorithms)                │    │
│  │  • Health Checking (active/passive)                 │    │
│  │  • Outlier Detection (passive)                      │    │
│  │  • Circuit Breaking                                 │    │
│  │  • Retry / Timeout / Shadowing                      │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### eBPF/XDP Load Balancing (Kernel Bypass)
```
┌─────────────────────────────────────────────────────────────┐
│                    XDP/BPF LOAD BALANCER                     │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Packet arrives at NIC                                      │
│        │                                                     │
│        ▼                                                     │
│  ┌─────────────────────────────────────────────────────┐    │
│  │              XDP PROGRAM (Kernel)                    │    │
│  │  • Runs at driver level (before sk_buff alloc)      │    │
│  │  • 5-tuple hash → backend selection                 │    │
│  │  • Redirect via XDP_REDIRECT / XDP_TX               │    │
│  │  • Per-CPU maps for connection tracking             │    │
│  │  • Tail calls for chaining programs                 │    │
│  └─────────────────────────────────────────────────────┘    │
│        │                                                     │
│        ▼                                                     │
│  Backend NIC (XDP_REDIRECT) or TX (XDP_TX)                  │
│                                                              │
│  Projects: Cilium, Katran (Facebook), MetalLB, Kube-Proxy   │
│  Performance: 10M+ pps per core, < 1μs latency              │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔗 Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| **TCP/UDP Transport** | [Module 07](../07-transport-layer/README.md) | L4 LB operates on transport headers |
| **HTTP/1.1, HTTP/2, HTTP/3** | [Module 08](../08-application-layer/03-http-versions/README.md) | L7 LB parses application protocols |
| **TLS/SSL Termination** | [Module 08](../08-application-layer/04-tls-ssl/README.md) | L7 LB offloads cryptographic operations |
| **Cloud Load Balancers** | [Module 14](../14-virtualization-and-cloud-networking/07-cloud-networking/README.md) | AWS ALB/NLB, GCP Cloud LB, Azure LB |
| **CDN Architecture** | [Module 15](../15-modern-internet-architecture/03-content-delivery-networks/README.md) | Global load balancing, edge routing |
| **eBPF/XDP** | [Module 16](../16-advanced-networking/04-ebpf-xdp-networking/README.md) | Kernel-level LB implementation |

---

## 🧪 Practical Exercises

### Lab 1: HAProxy Configuration (L4/L7)
```haproxy
# L4 TCP Load Balancer
frontend tcp_in
    bind *:3306
    mode tcp
    default_backend mysql_servers

backend mysql_servers
    mode tcp
    balance roundrobin
    option mysql-check user haproxy
    server mysql1 10.0.1.10:3306 check
    server mysql2 10.0.1.11:3306 check

# L7 HTTP Load Balancer
frontend http_in
    bind *:80
    bind *:443 ssl crt /etc/haproxy/certs/
    mode http
    acl api_path path_beg /api/
    use_backend api_servers if api_path
    default_backend web_servers

backend api_servers
    mode http
    balance leastconn
    option httpchk GET /health
    http-check expect status 200
    server api1 10.0.2.10:8080 check inter 5s
    server api2 10.0.2.11:8080 check inter 5s
```

### Lab 2: NGINX Load Balancing
```nginx
upstream backend {
    least_conn;
    server 10.0.1.10:8080 weight=3 max_fails=3 fail_timeout=30s;
    server 10.0.1.11:8080 weight=2 max_fails=3 fail_timeout=30s;
    server 10.0.1.12:8080 backup;
    keepalive 32;
}

server {
    listen 80;
    location / {
        proxy_pass http://backend;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_http_version 1.1;
        proxy_set_header Connection "";
        health_check interval=5s fails=3 passes=2 uri=/health;
    }
}
```

### Lab 3: eBPF/XDP Load Balancer (Cilium/Katran)
```bash
# Deploy Cilium with L4LB
cilium install --enable-l4lb --enable-ipv4 --enable-ipv6

# Check BPF maps
bpftool map show
bpftool map dump name cilium_lb4_reverse_nat

# Katran (Facebook's L4LB)
# https://github.com/facebookincubator/katran
```

### Lab 4: Cloud Load Balancer Comparison
```bash
# AWS ALB (L7)
aws elbv2 create-load-balancer --name my-alb --type application \
    --subnets subnet-1 subnet-2 --security-groups sg-1

# AWS NLB (L4)
aws elbv2 create-load-balancer --name my-nlb --type network \
    --subnets subnet-1 subnet-2

# GCP Cloud Load Balancing
gcloud compute forwarding-rules create my-lb \
    --load-balancing-scheme=EXTERNAL --ports=80 \
    --network=default --target-http-proxy=my-proxy
```

---

## 📖 Further Reading

### Industry Architecture Papers
- "MAGLEV: A Fast and Reliable Software Network Load Balancer" (Google, NSDI 2017)
- "Envoy: C++ L7 Proxy for Service Mesh" (Lyft/CNCF)
- "Katran: High-Performance L4 Load Balancer with XDP" (Facebook)
- "Consistent Hashing with Bounded Loads" (Google, 2017)

### Open Source Projects
- [HAProxy](https://www.haproxy.org/) - Mature L4/L7 LB
- [NGINX](https://nginx.org/) - Web server + LB
- [Envoy](https://www.envoyproxy.io/) - Cloud-native edge/service proxy
- [Cilium](https://cilium.io/) - eBPF-based networking/LB
- [MetalLB](https://metallb.universe.tf/) - Bare metal LB for Kubernetes
- [Katran](https://github.com/facebookincubator/katran) - XDP L4 LB
- [Traefik](https://traefik.io/) - Cloud-native application proxy

### Cloud Provider Documentation
- [AWS Elastic Load Balancing](https://docs.aws.amazon.com/elasticloadbalancing/)
- [GCP Cloud Load Balancing](https://cloud.google.com/load-balancing/docs)
- [Azure Load Balancer](https://learn.microsoft.com/en-us/azure/load-balancer/)

---

## 🔄 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [← Router Architecture](../02-router-architecture/README.md) | [Module 11 Overview](../README.md) | [Firewalls & Security Appliances →](../04-firewalls-security-appliances/README.md) |

---

*Last Updated: 2024 | Module 11: Network Devices & Infrastructure*