[Home](../../README.md) > [Module 14](../README.md) > Serverless & Edge Networking

# Serverless & Edge Networking

**Serverless** = functions-as-a-service (FaaS) with automatic scaling, no server management. **Edge** = compute at PoPs close to users. Both require specialized networking: **cold start optimization**, **VPC integration**, **global routing**, **HTTP/3**, and **distributed state**.

---

## Serverless Networking Models

| Model | Provider | Networking |
|-------|----------|------------|
| **Public Endpoint** | All | HTTPS endpoint, auto TLS, DDoS protection |
| **VPC Integration** | AWS Lambda (VPC), GCP Cloud Run (VPC), Azure Functions (VNet) | ENI in subnet, NAT for egress |
| **Private Link / Service Connect** | AWS PrivateLink, GCP PSC, Azure Private Link | No public IP, private IP only |
| **Edge Functions** | Cloudflare Workers, Lambda@Edge, Fastly Compute@Edge, Deno Deploy | Global PoP, no VPC (mostly) |

---

## AWS Lambda Networking

```mermaid
graph TB
    subgraph Lambda["Lambda Execution Environment"]
        Runtime[Runtime: Node.js, Python, Go, Java, Custom]
        Extensions[Extensions API]
    end

    subgraph NetworkModes["Network Modes"]
        Public[Public Endpoint<br/>API Gateway / Function URL]
        VPC[VPC Mode<br/>ENI in Private Subnet]
        VPCLattice[VPC Lattice<br/>Service Mesh for Lambda]
    end

    Runtime -->|HTTP Request| Public
    Runtime -->|ENI| VPC
    Runtime -->|Lattice| VPCLattice

    subgraph VPCDetails["VPC Mode Details"]
        ENI[ENI per AZ<br/>(shared across functions)]
        SG[Security Group]
        NAT[NAT Gateway<br/>for egress]
        VPCEndpoints[VPC Endpoints<br/>S3, DynamoDB, etc.]
    end

    VPC --> ENI
    ENI --> SG
    ENI --> NAT
    ENI --> VPCEndpoints
```

### Lambda VPC Improvements (2019+)

| Feature | Before (Legacy) | After (Hyperplane ENI) |
|---------|-----------------|------------------------|
| **ENI Creation** | Per function invocation | Shared ENI per subnet/AZ |
| **Cold Start Impact** | +10-30s (ENI attach) | <1s (ENI pre-created) |
| **IP Utilization** | 1 IP per concurrent execution | 1 IP per 65K connections |
| **Scaling** | Limited by ENI quota | Near-instant scaling |

```bash
# Lambda VPC Config (CloudFormation/SAM)
Resources:
  MyFunction:
    Type: AWS::Lambda::Function
    Properties:
      VpcConfig:
        SubnetIds:
          - subnet-xxx
          - subnet-yyy
        SecurityGroupIds:
          - sg-zzz
```

---

## GCP Cloud Run Networking

```mermaid
graph TB
    subgraph CloudRun["Cloud Run Service"]
        Revision[Revision: Container Image]
        Connector[Serverless VPC Access Connector]
    end

    subgraph VPC["VPC Network"]
        Subnet[Subnet: 10.10.0.0/28<br/>(Connector subnet)]
        Resources[Cloud SQL, Memorystore, GCE, PSC]
        Internet[Internet Egress]
    end

    Revision -->|egress: all/private-ranges| Connector
    Connector -->|VPC Connector| Subnet
    Subnet --> Resources
    Subnet -.->|NAT| Internet
```

| Egress Setting | Behavior |
|----------------|----------|
| **all** (default) | All traffic via VPC Connector (NAT for internet) |
| **private-ranges-only** | RFC 1918 + Google APIs via VPC; internet direct |
| **none** | No VPC access (public internet only) |

---

## Azure Functions Networking

```mermaid
graph TB
    subgraph Functions["Azure Functions (Premium/Dedicated)"]
        App[Function App]
        Plan[Premium Plan / ASE]
    end

    subgraph VNet["Virtual Network Integration"]
        Regional[Regional VNet Integration<br/>Subnet delegation: Microsoft.Web/serverFarms]
        Gateway[Gateway-required VNet Integration<br/>(legacy, Point-to-Site VPN)]
    end

    App -->|Regional| Regional
    Regional -->|Delegated Subnet| VNetResources[Private Endpoints, SQL, Storage, etc.]
    App -.->|Hybrid Connections| OnPrem[On-Premises TCP Services]
```

---

## Edge Computing Platforms

| Platform | Runtime | PoPs | Networking |
|----------|---------|------|------------|
| **Cloudflare Workers** | V8 Isolates (JS/WASM) | 300+ cities | Global Anycast, HTTP/3, KV/D1/R2 at edge |
| **AWS Lambda@Edge** | Node.js, Python | 400+ CloudFront PoPs | CloudFront trigger (Viewer/Origin Request/Response) |
| **Fastly Compute@Edge** | WASM (Rust, Go, JS) | 70+ PoPs | VCL replacement, HTTP/3, TLS termination |
| **Deno Deploy** | V8 Isolates (TS/JS) | 35+ regions | Global HTTPS, KV, BroadcastChannel |
| **Vercel Edge Functions** | V8 Isolates | 30+ regions | Next.js Middleware, Edge Config |
| **Netlify Edge Functions** | Deno | Global | Edge handlers, Transform |

---

## Cloudflare Workers Deep Dive

```mermaid
graph TB
    User[User] -->|DNS: Anycast| CF[Cloudflare PoP<br/>Nearest to User]
    CF -->|Worker Script| Worker[Worker Runtime<br/>V8 Isolate]
    Worker -->|Fetch| KV[Workers KV<br/>Global Key-Value]
    Worker -->|Fetch| D1[D1 Database<br/>SQLite at Edge]
    Worker -->|Fetch| R2[R2 Storage<br/>Object Storage]
    Worker -->|Fetch| Origin[Origin Server<br/>Cache Miss]
    Origin -.->|Response| Worker
    Worker -->|Response| User
```

### Worker Networking Capabilities

```typescript
// Cloudflare Worker: fetch with edge control
export default {
  async fetch(request, env, ctx): Promise<Response> {
    // Modify request headers
    const url = new URL(request.url);
    
    // Cache at edge
    const cache = caches.default;
    let response = await cache.match(request);
    
    if (!response) {
      response = await fetch(request, {
        cf: {
          cacheTtl: 3600,
          cacheEverything: true,
          resolveOverride: "origin.example.com",
        }
      });
      ctx.waitUntil(cache.put(request, response.clone()));
    }
    
    // HTTP/3, 0-RTT, connection reuse automatic
    return response;
  }
}
```

---

## Lambda@Edge (CloudFront Functions)

```mermaid
graph LR
    Viewer[Viewer] -->|1. Viewer Request| CF[CloudFront]
    CF -->|2. Origin Request| Origin[Origin: S3, ALB, Custom]
    Origin -->|3. Origin Response| CF
    CF -->|4. Viewer Response| Viewer

    subgraph Triggers["Lambda@Edge Triggers"]
        VR[Viewer Request<br/>Modify headers, auth, redirect]
        OR[Origin Request<br/>Modify before origin]
        ORes[Origin Response<br/>Cache control, transform]
        VRes[Viewer Response<br/>Headers, compression]
    end
```

| Trigger | Use Case | Limits |
|---------|----------|--------|
| **Viewer Request** | Auth, A/B testing, bot detection | 128 MB, 5ms CPU |
| **Origin Request** | Normalize headers, auth to origin | 128 MB, 50ms CPU |
| **Origin Response** | Compress, cache control, transform | 128 MB, 50ms CPU |
| **Viewer Response** | Security headers, CORS | 128 MB, 5ms CPU |

---

## HTTP/3 & QUIC at Edge

```mermaid
graph TB
    Client[Client<br/>Chrome, Firefox, curl] -->|QUIC/UDP/443| Edge[Edge PoP]
    Edge -->|HTTP/3| Origin[Origin]

    subgraph QUICBenefits["QUIC Benefits"]
        ZeroRTT[0-RTT Resumption]
        NoHOL[No Head-of-Line Blocking]
        Migration[Connection Migration]
        Encryption[Always Encrypted (TLS 1.3)]
    end

    Edge --> ZeroRTT
    Edge --> NoHOL
    Edge --> Migration
    Edge --> Encryption
```

| Platform | HTTP/3 Support |
|----------|----------------|
| **Cloudflare** | Automatic (enable in dashboard) |
| **AWS CloudFront** | Supported (enable in distribution) |
| **Fastly** | Supported (enable in service) |
| **Cloudflare Workers** | Native `fetch()` uses HTTP/3 when available |
| **Lambda@Edge** | Via CloudFront HTTP/3 |

---

## Cold Start & Networking Optimization

| Technique | Impact |
|-----------|--------|
| **Provisioned Concurrency** (Lambda) | Pre-warmed instances, no cold start |
| **Min Instances** (Cloud Run) | Keep N instances warm |
| **VPC Reuse** (Hyperplane ENI) | Eliminate ENI attach latency |
| **Connection Pooling** | Reuse TCP/TLS connections (HTTP keep-alive, SDK clients) |
| **Edge Caching** | Cache at PoP, avoid origin round-trip |
| **Local Invoke** | Test locally (SAM CLI, wrangler, func) |

---

## Distributed State at Edge

| Store | Consistency | Latency | Use Case |
|-------|-------------|---------|----------|
| **Cloudflare KV** | Eventual | <10ms read | Config, feature flags, tokens |
| **Cloudflare D1** | Strong (SQLite) | <50ms | User sessions, small DB |
| **Cloudflare Durable Objects** | Strong (per-object) | <10ms | WebSocket coordination, counters |
| **Fastly KV** | Eventual | <10ms | Config, auth tokens |
| **AWS DynamoDB Global Tables** | Eventual | <50ms cross-region | Global app state |
| **Azure Cosmos DB** | Tunable (5 models) | <10ms | Multi-master global apps |

---

## Related Topics

- [Module 08: HTTP/3](../08-application-layer/03-http1-http2-http3/README.md) — HTTP/3, QUIC fundamentals
- [Module 15: CDN & Edge](../15-modern-internet-architecture/03-content-delivery-networks/README.md) — CDN architecture, caching
- [Module 16: Edge Computing](../16-advanced-networking/README.md) — Edge computing patterns
- [Cloud Networking](07-cloud-networking/README.md) — VPC integration for serverless
- [Multi-Cloud & Hybrid](08-multi-cloud-hybrid/README.md) — Edge across clouds

---

## Quick Comparison: Choosing Edge Platform

| Requirement | Recommended |
|-------------|-------------|
| **Maximum PoPs, easiest deploy** | Cloudflare Workers |
| **Integrated with CloudFront/CDN** | Lambda@Edge / CloudFront Functions |
| **WASM, Rust, full control** | Fastly Compute@Edge |
| **TypeScript native, Deno ecosystem** | Deno Deploy / Netlify Edge |
| **Next.js / React framework** | Vercel Edge Functions |
| **AWS ecosystem, VPC required** | Lambda@Edge + CloudFront |
| **Global SQL at edge** | Cloudflare D1 / Durable Objects |

---

**Previous:** [Multi-Cloud & Hybrid](08-multi-cloud-hybrid/README.md) | **Next:** [Data Center Interconnect (DCI)](10-data-center-interconnect/README.md)