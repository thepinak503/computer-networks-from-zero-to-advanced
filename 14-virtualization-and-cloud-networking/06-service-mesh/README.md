[Home](../../README.md) > [Module 14](../README.md) > Service Mesh

# Service Mesh

A **service mesh** is a dedicated infrastructure layer for handling service-to-service communication. It provides **observability**, **security** (mTLS), **traffic management**, and **resilience** — transparently, without application code changes.

---

## Architecture

```mermaid
graph TB
    subgraph Mesh["Service Mesh Control Plane"]
        Pilot[Pilot / Control Plane<br/>Config, Certificates, Policy]
        Citadel[Citadel / CA<br/>mTLS Cert Rotation]
        Galley[Galley / Config<br/>Validation, Distribution]
    end

    subgraph DataPlane["Data Plane (Sidecars)"]
        AppA[App A] --> SidecarA[Envoy Sidecar]
        AppB[App B] --> SidecarB[Envoy Sidecar]
        AppC[App C] --> SidecarC[Envoy Sidecar]
    end

    Pilot -->|xDS APIs| SidecarA
    Pilot -->|xDS APIs| SidecarB
    Pilot -->|xDS APIs| SidecarC
    Citadel -->|Certs| SidecarA
    Citadel -->|Certs| SidecarB
    Citadel -->|Certs| SidecarC

    SidecarA <--->|mTLS| SidecarB
    SidecarB <--->|mTLS| SidecarC
```

| Plane | Responsibility | Components |
|-------|----------------|------------|
| **Control Plane** | Configuration, policy, certificate management | Pilot, Citadel, Galley (Istio); Control Plane (Linkerd); Cilium Agent |
| **Data Plane** | Proxy traffic, enforce policy, collect telemetry | Envoy (sidecar/per-node); Linkerd2-proxy (Rust); Cilium eBPF (kernel) |

---

## Sidecar Pattern

```mermaid
sequenceDiagram
    participant App as Application
    participant Sidecar as Envoy Sidecar
    participant Mesh as Mesh Peer

    App->>Sidecar: HTTP/gRPC request (localhost:8080)
    Sidecar->>Sidecar: mTLS handshake (if not established)
    Sidecar->>Mesh: Encrypted request (mutual auth)
    Mesh->>Sidecar: Encrypted response
    Sidecar->>App: Plaintext response
```

| Aspect | Detail |
|--------|--------|
| **Injection** | Mutating webhook (Istio), Linkerd inject, Cilium CNI |
| **Intercept** | iptables REDIRECT (Istio), TPROXY, eBPF (Cilium) |
| **Port** | Application listens on `localhost`; sidecar on `0.0.0.0:15001` (inbound) |
| **Lifecycle** | Sidecar starts before app, stops after (pause container in K8s) |

---

## mTLS (Mutual TLS)

```mermaid
graph LR
    subgraph CertMgmt["Certificate Management"]
        RootCA[Root CA<br/>Offline/Online]
        InterCA[Intermediate CA<br/>Per cluster/namespace]
        WorkloadCert[Workload Certificate<br/>SPIFFE ID: spiffe://cluster/ns/sa/app]
    end

    RootCA --> InterCA
    InterCA --> WorkloadCert

    classDef ca fill:#e8f5e9,stroke:#2e7d32;
    class RootCA,InterCA,WorkloadCert ca;
```

| Feature | Implementation |
|---------|----------------|
| **Identity** | SPIFFE ID (`spiffe://trust-domain/ns/sa/workload`) |
| **Certificate Rotation** | Automated (24h default), short-lived (SDS - Secret Discovery Service) |
| **Trust Domain** | Cluster-scoped; multi-cluster via trust domain federation |
| **Permissive Mode** | Accept both mTLS and plaintext (migration) |
| **Strict Mode** | mTLS only (zero trust) |

---

## Traffic Management

| Capability | Istio (Envoy) | Linkerd | Cilium |
|------------|---------------|---------|--------|
| **Traffic Split** | `VirtualService` (weight) | `TrafficSplit` (SMI) | `CiliumEnvoyConfig` |
| **Retry/Timeout** | `VirtualService` | `RetryBudget`, `Timeout` | `CiliumEnvoyConfig` |
| **Circuit Breaker** | `DestinationRule` | `TrafficSplit` + config | `CiliumEnvoyConfig` |
| **Fault Injection** | `VirtualService` (delay, abort) | Not native | `CiliumEnvoyConfig` |
| **Mirroring** | `VirtualService` (shadow) | Not native | `CiliumEnvoyConfig` |
| **Rate Limiting** | EnvoyFilter / Global | Not native | `CiliumEnvoyConfig` |

```yaml
# Istio VirtualService: Canary 10%
apiVersion: networking.istio.io/v1beta1
kind: VirtualService
metadata:
  name: my-service
spec:
  hosts:
  - my-service
  http:
  - route:
    - destination:
        host: my-service
        subset: v1
      weight: 90
    - destination:
        host: my-service
        subset: v2
      weight: 10
```

---

## Observability

| Signal | Collection | Visualization |
|--------|------------|---------------|
| **Metrics** | Prometheus scrape (Envoy stats) | Grafana dashboards (Istio, Linkerd, Cilium) |
| **Traces** | OpenTelemetry / Zipkin / Jaeger | Jaeger, Tempo, Zipkin UI |
| **Logs** | Envoy access logs → Loki/Elastic | Grafana Loki, Kibana |
| **Flow Visibility** | Sidecar intercepts all L7 | Service graph (Kiali, Linkerd Viz, Hubble) |

```mermaid
graph LR
    Sidecar[Envoy Sidecar] -->|Metrics| Prom[Prometheus]
    Sidecar -->|Traces| OTel[OTel Collector]
    Sidecar -->|Access Logs| Loki[Loki]
    Prom --> Grafana[Grafana Dashboards]
    OTel --> Jaeger[Jaeger/Tempo]
    Loki --> Grafana
```

---

## Service Mesh Comparison

| Feature | **Istio** | **Linkerd** | **Cilium Service Mesh** |
|---------|-----------|-------------|-------------------------|
| **Proxy** | Envoy (C++) | Linkerd2-proxy (Rust) | Envoy (C++) / eBPF |
| **Control Plane** | Istiod (monolithic) | Linkerd Control Plane | Cilium Agent (per node) |
| **Architecture** | Sidecar (per pod) | Sidecar (per pod) | Sidecar / Per-node (eBPF) |
| **Resource Usage** | Higher (Envoy) | Lower (Rust, minimal) | Low (eBPF, no sidecar option) |
| **mTLS** | Full (SPIFFE/SPIRE) | Full (automatic) | Full (SPIFFE) |
| **L7 Policy** | Yes (EnvoyFilter, AuthZ) | Limited (HTTPRoute) | Yes (CiliumNetworkPolicy L7) |
| **Multi-cluster** | Multi-primary, replicated | Multi-cluster (mirror) | Cluster Mesh (native) |
| **VM/Bare Metal** | Istio CNI, VM integration | Linkerd CNI | Native (Cilium on VM) |
| **Learning Curve** | Steep | Low | Medium |
| **CNCF Status** | Graduated | Graduated | Graduated |

---

## Zero Trust Integration

```mermaid
graph TB
    subgraph ZeroTrust["Zero Trust Architecture"]
        Policy[Policy Engine<br/>OPA/Rego, CiliumNetworkPolicy]
        Identity[Identity Provider<br/>SPIFFE/SPIRE, OIDC]
        Mesh[Service Mesh<br/>mTLS, Authorization]
        Gateway[API Gateway<br/>Ingress, Egress]
    end

    Identity -->|Workload Identity| Mesh
    Policy -->|Authorization Rules| Mesh
    Mesh -->|Enforce| Gateway
    Gateway -->|External Access| Internet[Internet/Users]
```

| Zero Trust Principle | Mesh Implementation |
|---------------------|---------------------|
| **Never trust, always verify** | mTLS on every hop |
| **Least privilege** | L3/L4/L7 NetworkPolicy per workload |
| **Micro-segmentation** | Per-namespace, per-workload policies |
| **Continuous verification** | Short-lived certs, continuous authZ evaluation |

---

## Deployment Models

| Model | Description | Trade-offs |
|-------|-------------|------------|
| **Sidecar (per pod)** | Proxy per application pod | High resource overhead, max isolation |
| **Per-node (DaemonSet)** | One proxy per node (Cilium, Merbridge) | Lower overhead, shared fate |
| **Proxyless (gRPC xDS)** | Application links xDS client library | No proxy, app must support xDS |
| **Ambient (Istio)** | Waypoint proxy per namespace + ztunnel per node | No sidecar, gradual adoption |

---

## Related Topics

- [Module 07: mTLS](../07-transport-layer/README.md) — TLS 1.3, mutual auth fundamentals
- [Module 08: gRPC](../08-application-layer/12-emerging-protocols/README.md) — gRPC, HTTP/2, xDS
- [Module 09: Zero Trust](../09-network-security/07-zero-trust-architecture/README.md) — Zero trust principles
- [Module 16: Sidecar / eBPF](../16-advanced-networking/04-ebpf-xdp-networking/README.md) — Cilium eBPF datapath
- [Kubernetes Networking](05-kubernetes-networking/README.md) — Pod networking, NetworkPolicy
- [Cloud Networking](07-cloud-networking/README.md) — Cloud load balancers, ingress

---

## Quick Start: Istio

```bash
# Install Istio
istioctl install --set profile=demo -y

# Enable sidecar injection
kubectl label namespace default istio-injection=enabled

# Deploy sample app
kubectl apply -f samples/bookinfo/platform/kube/bookinfo.yaml

# Verify mTLS
istioctl authn tls-check bookinfo-productpage.default.svc.cluster.local

# Observe
istioctl dashboard kiali
```

---

## Summary

| Concept | Key Takeaway |
|---------|--------------|
| **Service Mesh** | Infrastructure layer for service communication |
| **Sidecar** | Proxy intercepts all inbound/outbound traffic |
| **mTLS** | Mutual authentication + encryption (SPIFFE identity) |
| **Control Plane** | Configures data plane via xDS (Envoy) or custom API |
| **Traffic Management** | Canary, retry, timeout, circuit breaker, mirroring |
| **Observability** | Metrics (Prometheus), Traces (OTel/Jaeger), Logs (Loki) |
| **Zero Trust** | Mesh enforces identity-based least-privilege access |

---

**Previous:** [Kubernetes Networking](05-kubernetes-networking/README.md) | **Next:** [Cloud Networking](07-cloud-networking/README.md)