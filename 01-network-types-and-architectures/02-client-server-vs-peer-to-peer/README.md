# 01.2 Client-Server vs Peer-to-Peer

> **Module:** [01 Network Types & Architectures](../README.md) | **Topic:** 2 of 8 | **Estimated Time:** 45 min

---

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Compare client-server and peer-to-peer architectural patterns
- [ ] Identify trade-offs: scalability, fault tolerance, management, security
- [ ] Recognize hybrid architectures in modern systems
- [ ] Select appropriate architecture for a given use case

---

## 🧭 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [01. PAN / LAN / MAN / WAN](../01-pan-lan-man-wan/README.md) | [Module 01: Network Types & Architectures](../README.md) | [03. Network Topologies](../03-network-topologies/README.md) |

**Breadcrumb:** [Home](../../../README.md) > [Module 01](../README.md) > **01.2 Client-Server vs Peer-to-Peer**

---

## 📖 Related Topics

| Module | Topic | Connection |
|--------|-------|------------|
| [08 Application Layer](../08-application-layer/README.md) | Application Paradigms | Client-server, P2P, hybrid at application layer |
| [15 Modern Internet Architecture](../15-modern-internet-architecture/README.md) | CDNs / Edge Computing | Client-server at massive scale with edge distribution |
| [16 Advanced Networking](../16-advanced-networking/README.md) | Service Mesh | Client-server with sidecar proxies |

---

## 🏗️ Architectural Patterns Overview

```mermaid
graph TB
    subgraph CS["Client-Server"]
        CS1[Client] --> CS2[Server]
        CS3[Client] --> CS2
        CS4[Client] --> CS2
        CS2 --> DB[(Database)]
    end
    
    subgraph P2P["Peer-to-Peer"]
        P1[Peer] <---> P2[Peer]
        P1 <---> P3[Peer]
        P2 <---> P3
        P3 <---> P4[Peer]
        P2 <---> P4
    end
    
    subgraph HYBRID["Hybrid (Modern)"]
        H1[Client] --> H2[API Gateway]
        H2 --> H3[Microservice A]
        H2 --> H4[Microservice B]
        H3 <---> H5[P2P Cache/CDN]
        H4 <---> H5
    end
    
    style CS fill:#e3f2fd
    style P2P fill:#e8f5e9
    style HYBRID fill:#fff3e0
```

---

## 📊 Comparison Table

| Dimension | **Client-Server** | **Peer-to-Peer** | **Hybrid** |
|---|---|---|---|
| **Role Asymmetry** | Distinct roles (client ≠ server) | Symmetric (all nodes = peers) | Mixed roles |
| **Resource Location** | Centralized on server(s) | Distributed across peers | Strategic placement |
| **Scalability** | Vertical + horizontal (load balancers) | Organic (more peers = more capacity) | Elastic (cloud + edge) |
| **Fault Tolerance** | Single point of failure (mitigated by HA) | High (no central node) | Designed-in resilience |
| **Management** | Centralized, easier | Decentralized, complex | Policy-driven automation |
| **Security** | Perimeter + zero trust | Reputation, encryption, incentives | Defense in depth |
| **Consistency** | Strong (ACID) | Eventual (CRDTs, gossip) | Tunable per service |
| **Latency** | RTT to server | RTT to nearest peer | Optimized via proximity |
| **Cost Model** | CapEx/OpEx for servers | Distributed (peer resources) | Pay-for-use + peer assist |
| **Typical Protocols** | HTTP/REST, gRPC, SQL, DNS | BitTorrent, IPFS, Bitcoin, WebRTC | CDN, Edge, Service Mesh |

---

## 🖥️ Client-Server Architecture

### Characteristics
- **Request/Response** model — client initiates, server responds
- **Stateful or Stateless** — servers may maintain session state
- **Centralized Control** — server enforces policy, auth, quotas

### Variants

```mermaid
graph LR
    subgraph T2["Two-Tier"]
        C2[Client] --> S2[Server + DB]
    end
    
    subgraph T3["Three-Tier"]
        C3[Client] --> W3[Web/App Server]
        W3 --> DB3[(Database)]
    end
    
    subgraph N["N-Tier / Microservices"]
        CN[Client] --> GW[API Gateway]
        GW --> MS1[Service A]
        GW --> MS2[Service B]
        MS1 --> DB1[(DB)]
        MS2 --> DB2[(DB)]
        MS1 <---> MS2
    end
```

| Tier | Description | Example |
|------|-------------|---------|
| **Two-Tier** | Client directly talks to database server | Legacy desktop apps, MS Access |
| **Three-Tier** | Presentation → Application Logic → Data | Traditional web apps (LAMP, .NET) |
| **N-Tier / Microservices** | Decomposed services, API gateway, service mesh | Netflix, Uber, Kubernetes apps |
| **Serverless / FaaS** | Functions as backend, auto-scaling | AWS Lambda, Cloudflare Workers |

### Strengths
- ✅ Clear separation of concerns
- ✅ Centralized security, logging, monitoring
- ✅ Easier schema migrations, transactions
- ✅ Mature tooling, well-understood patterns

### Weaknesses
- ❌ Server bottleneck (mitigated by load balancing, caching)
- ❌ Single point of failure (mitigated by HA, multi-AZ)
- ❌ Scaling requires infrastructure investment
- ❌ Latency for geo-distributed clients (mitigated by CDN, edge)

---

## 🔗 Peer-to-Peer Architecture

### Characteristics
- **Symmetric Roles** — every node is both client and server
- **Self-Organizing** — peers discover each other (DHT, gossip, trackers)
- **Resource Sharing** — bandwidth, storage, compute contributed by peers

### Variants

| Type | Discovery | Example | Use Case |
|------|-----------|---------|----------|
| **Centralized Index** | Central tracker/server | Napster (historical), early BitTorrent | Simple, but central point of failure |
| **Structured (DHT)** | Distributed Hash Table | BitTorrent Mainline DHT, Kad, Chord | Scalable, O(log N) lookup |
| **Unstructured** | Flooding / Random walk | Gnutella, early Bitcoin | Resilient, high overhead |
| **Hybrid** | Supernodes + DHT | Skype (original), BitTorrent with trackers | Balance of efficiency and resilience |

### BitTorrent Example (Structured P2P)
```mermaid
sequenceDiagram
    participant Alice
    participant Tracker
    participant Bob
    participant Carol
    
    Alice->>Tracker: Announce (info_hash, peer_id)
    Tracker-->>Alice: Peer list (Bob, Carol)
    Alice->>Bob: Handshake + Bitfield
    Alice->>Carol: Handshake + Bitfield
    Bob-->>Alice: Piece 5
    Carol-->>Alice: Piece 12
    Alice->>Tracker: Completed (seeder)
```

### Strengths
- ✅ No central infrastructure cost
- ✅ Scales organically with users
- ✅ Resilient to node failures
- ✅ Censorship-resistant

### Weaknesses
- ❌ Complex consistency, search, incentives
- ❌ NAT traversal challenges (STUN/TURN/ICE)
- ❌ Security: sybil attacks, poisoning, free-riding
- ❌ Unpredictable performance, churn

---

## ⚖️ Hybrid Architectures (Modern Reality)

Most production systems **combine both patterns**:

| System | Client-Server Elements | P2P Elements |
|--------|------------------------|--------------|
| **CDN (Cloudflare, Akamai)** | Origin server, API control plane | Edge caches (peer-like distribution) |
| **Video Streaming (Netflix, YouTube)** | Metadata, auth, recommendations | Peer-assisted delivery (P2P CDN) |
| **Blockchain (Ethereum, Bitcoin)** | RPC endpoints, light clients | Full nodes (P2P gossip, consensus) |
| **WebRTC** | Signaling server (STUN/TURN) | Direct peer media/data channels |
| **IPFS / Filecoin** | HTTP gateways, pinning services | Content-addressed P2P storage |
| **Service Mesh (Istio, Linkerd)** | Control plane (centralized) | Sidecar proxies (distributed data plane) |

```mermaid
graph TB
    subgraph ModernApp["Modern Application Architecture"]
        Client[Client] --> Edge[Edge / CDN]
        Edge --> GW[API Gateway]
        GW --> SVC[Microservices]
        SVC --> Cache[(Distributed Cache)]
        SVC --> MQ[Message Queue]
        SVC --> DB[(Database)]
        
        Cache -.-> P2P[Peer-to-Peer Sync]
        MQ -.-> P2P
    end
```

---

## 🎯 Selection Guide

<details>
<summary>📋 <strong>Decision Matrix</strong> (Click to expand)</summary>

| Requirement | Prefer Client-Server | Prefer P2P | Consider Hybrid |
|-------------|---------------------|------------|-----------------|
| **Strong consistency** | ✅ | ❌ | ✅ (CS for core) |
| **Massive scale, low cost** | ❌ | ✅ | ✅ |
| **Regulatory compliance** | ✅ (audit trail) | ❌ | ✅ (CS for sensitive data) |
| **Real-time collaboration** | ✅ (WebSocket) | ✅ (WebRTC) | ✅ |
| **Offline-first** | ❌ | ✅ | ✅ (local-first sync) |
| **Low latency globally** | ❌ (without edge) | ✅ (local peers) | ✅ (edge + P2P) |
| **Simple operations** | ✅ | ❌ | ❌ |
| **Censorship resistance** | ❌ | ✅ | ⚠️ |

</details>

---

## ✅ Knowledge Check

<details>
<summary>📝 <strong>Quick Quiz</strong></summary>

1. **In a pure P2P network, what happens when a new peer joins?**
   - A) It must register with a central server
   - B) It discovers peers via DHT/gossip and begins participating
   - C) It can only download, not upload
   - D) It waits for admin approval

2. **Which architecture does DNS primarily use?**
   - A) Pure P2P
   - B) Hierarchical client-server (root → TLD → authoritative)
   - C) Flat P2P with DHT
   - D) Blockchain-based

3. **A video streaming service uses CDN edge caches for popular content and P2P for long-tail content. This is:**
   - A) Pure client-server
   - B) Pure P2P
   - C) Hybrid architecture
   - D) Impossible — they're mutually exclusive

4. **What is the main challenge of NAT traversal in P2P?**
   - A) Encryption overhead
   - B) Peers behind NATs cannot accept inbound connections without assistance
   - C) Bandwidth asymmetry
   - D) Protocol ossification

<details>
<summary>✅ <strong>Answers</strong></summary>
1. **B** — P2P peers self-organize via DHT, gossip, or trackers
2. **B** — DNS is hierarchical client-server (not P2P)
3. **C** — Real-world systems blend both patterns
4. **B** — NAT blocks inbound; requires STUN/TURN/ICE for hole punching
</details>
</details>

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| [RFC 7230](https://datatracker.ietf.org/doc/html/rfc7230) | RFC | HTTP/1.1 (client-server) |
| [BitTorrent Protocol](https://www.bittorrent.org/beps/bep_0003.html) | Spec | P2P file distribution |
| [IPFS Specs](https://github.com/ipfs/specs) | Spec | Content-addressed P2P storage |
| [WebRTC](https://webrtc.org/) | Standard | Browser P2P media/data |
| Kurose & Ross, Ch. 2.6 | Textbook | P2P applications |
| [The Datacenter as a Computer](https://doi.org/10.1561/2000000059) | Book | Warehouse-scale client-server |

---

## 🏁 Topic Complete?

- [ ] Can diagram and explain client-server vs P2P vs hybrid
- [ ] Understands trade-offs for scalability, fault tolerance, operations
- [ ] Can recommend architecture for a given product requirement

---

<div align="center">

**[⬆ Back to Top](#012-client-server-vs-peer-to-peer)** | **[📖 Module Index](../README.md)** | **[⬅ Previous: PAN/LAN/MAN/WAN](../01-pan-lan-man-wan/README.md)** | **[➡ Next: Network Topologies →](../03-network-topologies/README.md)**

</div>