# Application Layer Paradigms

> **Module 08** | **Topic 01** | **Status**: 📋 Planned

---

## Navigation

[Home](../../README.md) > [Module 08](../README.md) > **Application Layer Paradigms**

| Previous | Module Index | Next |
|----------|--------------|------|
| — | [Module 08: Application Layer](../README.md) | [DNS →](../02-dns/README.md) |

---

## Related Topics

- [DNS](../02-dns/README.md) — Name resolution for service discovery
- [HTTP Versions](../03-http-versions/README.md) — Web application protocol
- [Module 01: Network Types & Architectures](../../01-network-types-and-architectures/README.md) — Client-server vs P2P
- [Module 07: Transport Layer](../../07-transport-layer/README.md) — TCP/UDP foundations
- [Module 15: Modern Internet Architecture](../../15-modern-internet-architecture/README.md) — CDNs, edge computing

---

## Overview

The application layer hosts the protocols and architectural patterns that define how network applications communicate. Understanding these paradigms is essential for designing scalable, resilient, and performant distributed systems.

---

## Learning Objectives

- [ ] Compare client-server, peer-to-peer, hybrid, and serverless architectures
- [ ] Explain service discovery mechanisms in each paradigm
- [ ] Understand microservices vs monolithic application design
- [ ] Analyze trade-offs: scalability, latency, fault tolerance, operational complexity
- [ ] Identify when each paradigm is appropriate

---

## 1. Client-Server Architecture

### Characteristics

| Aspect | Description |
|--------|-------------|
| **Roles** | Distinct client (requester) and server (provider) |
| **Communication** | Request-response, typically synchronous |
| **State** | Server often maintains session state |
| **Scaling** | Vertical (bigger server) or horizontal (load balancer + pool) |

```mermaid
graph TB
    Client1[Client] --> LB[Load Balancer]
    Client2[Client] --> LB
    Client3[Client] --> LB
    LB --> Server1[Server 1]
    LB --> Server2[Server 2]
    LB --> Server3[Server 3]
    Server1 --> DB[(Database)]
    Server2 --> DB
    Server3 --> DB
```

### Variants

<details>
<summary><strong>Thin Client / Fat Server</strong></summary>

- Minimal logic on client (presentation only)
- Business logic, data processing on server
- Example: Traditional web apps, mainframe terminals
</details>

<details>
<summary><strong>Fat Client / Thin Server</strong></summary>

- Rich client with business logic, caching
- Server primarily data storage/sync
- Example: Early desktop apps, some mobile apps
</details>

<details>
<summary><strong>Three-Tier / N-Tier</strong></summary>

- Presentation, Application, Data tiers separated
- Enables independent scaling and technology choices
- Standard enterprise pattern
</details>

---

## 2. Peer-to-Peer (P2P) Architecture

### Characteristics

| Aspect | Description |
|--------|-------------|
| **Roles** | All nodes are peers (both client and server) |
| **Communication** | Direct peer-to-peer, often asynchronous |
| **State** | Distributed, no central authority |
| **Scaling** | Natural horizontal scaling — more peers = more capacity |

```mermaid
graph TB
    P1[Peer 1] <---> P2[Peer 2]
    P1 <---> P3[Peer 3]
    P2 <---> P3
    P2 <---> P4[Peer 4]
    P3 <---> P4
    P4 <---> P5[Peer 5]
```

### P2P Variants

| Type | Description | Examples |
|------|-------------|----------|
| **Pure P2P** | No central server, fully decentralized | BitTorrent (DHT), Bitcoin |
| **Hybrid P2P** | Central index/discovery, direct data transfer | Napster (original), early Skype |
| **Structured P2P** | DHT-based routing (Chord, Kademlia) | BitTorrent Mainline DHT, IPFS |
| **Unstructured P2P** | Flooding/random walk for discovery | Gnutella (early) |

### Key Challenges

- **Discovery**: How to find peers and content (DHT, trackers, bootstrap nodes)
- **NAT Traversal**: STUN, TURN, ICE for direct connectivity
- **Incentives**: Prevent freeloading (tit-for-tat, token economies)
- **Consistency**: Eventual consistency, conflict resolution (CRDTs)

---

## 3. Hybrid Architectures

Modern systems often combine paradigms:

```mermaid
graph LR
    subgraph "Client Tier"
        Web[Web Browser]
        Mobile[Mobile App]
        IoT[IoT Device]
    end
    
    subgraph "Edge / CDN"
        CDN[CDN Edge Nodes]
        EdgeFn[Edge Functions]
    end
    
    subgraph "Application Tier"
        API[API Gateway]
        Svc1[Service A]
        Svc2[Service B]
        Svc3[Service C]
    end
    
    subgraph "Data Tier"
        SQL[(SQL DB)]
        NoSQL[(NoSQL)]
        Cache[(Redis)]
        Queue[Message Queue]
    end
    
    Web --> CDN
    Mobile --> CDN
    IoT --> EdgeFn
    CDN --> API
    EdgeFn --> API
    API --> Svc1
    API --> Svc2
    API --> Svc3
    Svc1 --> SQL
    Svc2 --> NoSQL
    Svc3 --> Cache
    Svc1 --> Queue
```

### Common Hybrid Patterns

| Pattern | Description |
|---------|-------------|
| **API Gateway + Microservices** | Single entry point, internal service mesh |
| **Backend-for-Frontend (BFF)** | Tailored APIs per client type |
| **Edge Computing** | Logic at CDN edge (Cloudflare Workers, Lambda@Edge) |
| **CQRS / Event Sourcing** | Separate read/write models, event-driven |

---

## 4. Serverless / Function-as-a-Service (FaaS)

### Characteristics

| Aspect | Description |
|--------|-------------|
| **Execution** | Event-triggered, ephemeral functions |
| **Scaling** | Automatic, per-request (scale to zero) |
| **Billing** | Pay-per-invocation + duration |
| **State** | External (databases, object storage, caches) |

```mermaid
sequenceDiagram
    participant Client
    participant API Gateway
    participant FaaS Platform
    participant Database
    
    Client->>API Gateway: HTTPS Request
    API Gateway->>FaaS Platform: Invoke Function
    FaaS Platform->>FaaS Platform: Cold Start / Warm Start
    FaaS Platform->>Database: Query/Update
    Database-->>FaaS Platform: Result
    FaaS Platform-->>API Gateway: Response
    API Gateway-->>Client: HTTPS Response
```

### Trade-offs

| Pros | Cons |
|------|------|
| No server management | Cold start latency |
| Automatic scaling | Vendor lock-in |
| Pay for usage | Debugging complexity |
| Built-in HA | Execution time limits |

---

## 5. Microservices vs Monolith

### Comparison

| Dimension | Monolith | Microservices |
|-----------|----------|---------------|
| **Deployment** | Single unit | Independent services |
| **Scaling** | Whole app | Per-service |
| **Tech Stack** | Uniform | Polyglot |
| **Team Autonomy** | Low | High |
| **Complexity** | Low (initially) | High (distributed systems) |
| **Debugging** | Simple | Distributed tracing needed |
| **Consistency** | ACID easy | Eventual consistency |

### Communication Patterns

```mermaid
graph LR
    subgraph "Synchronous"
        REST[REST/HTTP]
        gRPC[gRPC]
        GraphQL[GraphQL]
    end
    
    subgraph "Asynchronous"
        Queue[Message Queue]
        Event[Event Streaming]
        PubSub[Pub/Sub]
    end
    
    Client --> REST
    Client --> gRPC
    Client --> GraphQL
    ServiceA --> Queue
    ServiceA --> Event
    ServiceB --> PubSub
```

---

## 6. Service Discovery

How clients find service instances:

| Method | Description | Examples |
|--------|-------------|----------|
| **Client-Side** | Client queries registry, load balances | Netflix Eureka, Consul |
| **Server-Side** | Load balancer queries registry | AWS ALB, NGINX + Consul |
| **DNS-Based** | SRV records, TTL-based | Kubernetes CoreDNS, Consul DNS |
| **Sidecar/Service Mesh** | Proxy handles discovery | Istio, Linkerd, Consul Connect |

---

## 7. API Design Paradigms

| Paradigm | Style | Best For |
|----------|-------|----------|
| **REST** | Resource-oriented, HTTP verbs | CRUD, public APIs |
| **gRPC** | Contract-first, protobuf, HTTP/2 | Internal services, streaming |
| **GraphQL** | Query language, single endpoint | Flexible clients, federation |
| **MQTT/CoAP** | Pub/sub, lightweight | IoT, constrained devices |
| **WebSocket** | Full-duplex, persistent | Real-time, gaming, chat |

---

## Summary Table

| Paradigm | Coupling | Scalability | Latency | Operations | Best For |
|----------|----------|-------------|---------|------------|----------|
| Client-Server | Loose (contract) | Horizontal (LB) | Low | Moderate | Traditional apps, SaaS |
| P2P | None | Organic | Variable | Low (no servers) | File sharing, blockchain |
| Hybrid | Mixed | Flexible | Optimizable | High | Modern web, mobile |
| Serverless | Loose (events) | Automatic | Variable (cold start) | Low (managed) | Event processing, APIs |
| Microservices | Loose (contracts) | Per-service | Network overhead | Very High | Large teams, complex domains |

---

## Key Takeaways

1. **No silver bullet** — choose based on team size, domain complexity, scale requirements
2. **Start simple** — monolith → modular monolith → microservices (if needed)
3. **Observability is critical** — distributed tracing, metrics, logging for any distributed paradigm
4. **Network is not free** — latency, failures, partitions are realities in distributed systems
5. **Evolution over revolution** — migrate incrementally, use strangler fig pattern

---

## Further Reading

- [Microservices Patterns](https://microservices.io/patterns/) — Chris Richardson
- [Designing Data-Intensive Applications](https://dataintensive.applications/) — Martin Kleppmann
- [Building Microservices](https://www.oreilly.com/library/view/building-microservices/9781492034025/) — Sam Newman
- [Serverless Architectures](https://martinfowler.com/articles/serverless.html) — Martin Fowler

---

## Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| — | [Module 08: Application Layer](../README.md) | [DNS →](../02-dns/README.md) |