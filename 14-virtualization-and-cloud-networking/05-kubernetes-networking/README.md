[Home](../../README.md) > [Module 14](../README.md) > Kubernetes Networking

# Kubernetes Networking

Kubernetes networking model: **every Pod gets its own IP**, all Pods communicate **without NAT**, and agents (kubelet, kube-proxy) see Pod IPs directly. This requires CNI plugin implementation.

---

## Kubernetes Network Model

```
┌─────────────────────────────────────────────────────────────────┐
│                      Kubernetes Cluster                         │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐         │
│  │   Node 1    │    │   Node 2    │    │   Node 3    │         │
│  │  ┌───────┐  │    │  ┌───────┐  │    │  ┌───────┐  │         │
│  │  │Pod A  │  │    │  │Pod C  │  │    │  │Pod E  │  │         │
│  │  │10.0.1.2│  │    │  │10.0.2.3│  │    │  │10.0.3.4│  │         │
│  │  └───┬───┘  │    │  └───┬───┘  │    │  └───┬───┘  │         │
│  │      │      │    │      │      │    │      │      │         │
│  │  ┌───▼───┐  │    │  ┌───▼───┐  │    │  ┌───▼───┐  │         │
│  │  │ CNI   │  │    │  │ CNI   │  │    │  │ CNI   │  │         │
│  │  │Plugin │  │    │  │Plugin │  │    │  │Plugin │  │         │
│  │  └───┬───┘  │    │  └───┬───┘  │    │  └───┬───┘  │         │
│  └──────│──────┘    └──────│──────┘    └──────│──────┘         │
│         │                │                │                    │
│         └────────────────┼────────────────┘                    │
│                          │                                     │
│              ┌───────────▼───────────┐                          │
│              │      Cluster CIDR     │                          │
│              │    10.0.0.0/16        │                          │
│              └───────────────────────┘                          │
└─────────────────────────────────────────────────────────────────┘
```

**Requirements:**
1. Pod-to-Pod communication (same node, cross-node) — no NAT
2. Pod-to-Service communication — cluster-internal load balancing
3. External-to-Service communication — Ingress/LoadBalancer
4. Pod-to-External communication — egress NAT/gateway

---

## Pod Networking

| Aspect | Detail |
|--------|--------|
| **Pod CIDR** | Cluster-wide range (e.g., `10.244.0.0/16`), subdivided per node (`/24`) |
| **Pause Container** | Holds network namespace; all app containers share it |
| **Interface** | `eth0` in Pod = veth peer in host root ns (or VXLAN, BGP route) |
| **DNS** | `coredns` resolves `service.namespace.svc.cluster.local` |

```bash
# Pod network inspection
kubectl exec -it pod-name -- ip addr show eth0
kubectl exec -it pod-name -- ip route
kubectl exec -it pod-name -- cat /etc/resolv.conf
```

---

## Service (ClusterIP, NodePort, LoadBalancer)

```mermaid
graph TB
    Client[Client Pod] -->|ClusterIP:Port| KubeProxy[kube-proxy<br/>iptables/IPVS]
    KubeProxy -->|Load Balance| Endpoint1[Endpoint: Pod A]
    KubeProxy -->|Load Balance| Endpoint2[Endpoint: Pod B]
    KubeProxy -->|Load Balance| Endpoint3[Endpoint: Pod C]

    subgraph ServiceTypes["Service Types"]
        ClusterIP[ClusterIP<br/>Internal only<br/>Virtual IP]
        NodePort[NodePort<br/>ClusterIP +<br/>NodeIP:30000-32767]
        LoadBalancer[LoadBalancer<br/>NodePort +<br/>Cloud LB]
        ExternalName[ExternalName<br/>CNAME alias]
        Headless[Headless<br/>clusterIP: None<br/>Direct DNS to Pods]
    end
```

| Type | Use Case | Access |
|------|----------|--------|
| **ClusterIP** (default) | Internal microservices | `service.namespace.svc.cluster.local` |
| **NodePort** | External access (dev/test) | `<NodeIP>:<NodePort>` |
| **LoadBalancer** | Production external | Cloud LB provisions public IP |
| **ExternalName** | Legacy/external service | CNAME to external DNS |
| **Headless** | StatefulSets, direct Pod access | DNS returns Pod IPs directly |

---

## kube-proxy Modes

| Mode | Mechanism | Performance | Max Services |
|------|-----------|-------------|--------------|
| **userspace** | Userspace proxy (legacy) | Low | ~1,000 |
| **iptables** | DNAT rules in netfilter | Medium | ~10,000 |
| **IPVS** (default) | Kernel IPVS (hash table) | High | 100,000+ |
| **nftables** | Modern nftables (beta) | High | 100,000+ |

```bash
# Check kube-proxy mode
kubectl get configmap kube-proxy -n kube-system -o yaml | grep mode
```

---

## Ingress

```mermaid
graph LR
    Internet[Internet] --> LB[LoadBalancer<br/>(AWS ALB, GCP L7, NGINX)]
    LB --> Ingress[Ingress Controller<br/>NGINX, Traefik, Istio]
    Ingress -->|Host/Path Rules| Svc1[Service A]
    Ingress -->|Host/Path Rules| Svc2[Service B]
    Svc1 --> Pod1[Pod A]
    Svc2 --> Pod2[Pod B]
```

```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: app-ingress
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx
  rules:
  - host: app.example.com
    http:
      paths:
      - path: /api
        pathType: Prefix
        backend:
          service:
            name: api-service
            port:
              number: 80
      - path: /web
        pathType: Prefix
        backend:
          service:
            name: web-service
            port:
              number: 80
  tls:
  - hosts: [app.example.com]
    secretName: tls-secret
```

---

## NetworkPolicy (K8s Native L3/L4 Policy)

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-frontend-to-api
  namespace: production
spec:
  podSelector:
    matchLabels:
      app: api
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          app: frontend
    ports:
    - protocol: TCP
      port: 8080
  egress:
  - to:
    - podSelector:
        matchLabels:
          app: database
    ports:
    - protocol: TCP
      port: 5432
  - to:
    - namespaceSelector:
        matchLabels:
          name: kube-system
    ports:
    - protocol: UDP
      port: 53  # DNS
```

| Policy Type | Selector | Scope |
|-------------|----------|-------|
| **podSelector** | Labels on Pods | Same namespace |
| **namespaceSelector** | Labels on Namespaces | Cross-namespace |
| **ipBlock** | CIDR ranges | External IPs |
| **Combined** | `podSelector` + `namespaceSelector` | Precise targeting |

**Default Deny**: Create a policy selecting all pods with empty `ingress`/`egress` to deny all.

---

## DNS in Kubernetes

```mermaid
graph TB
    Pod[Pod] -->|DNS Query| CoreDNS[CoreDNS<br/>Deployment]
    CoreDNS -->|Cluster Records| K8sAPI[K8s API Server]
    CoreDNS -->|External| Upstream[Upstream DNS<br/>8.8.8.8, 1.1.1.1]

    subgraph Records["CoreDNS Records"]
        A[service.namespace.svc.cluster.local → ClusterIP]
        AAAA[service.namespace.svc.cluster.local → IPv6]
        SRV[_port._proto.service.namespace.svc.cluster.local]
        PTR[Pod IP → pod-ip.namespace.pod.cluster.local]
    end
```

```yaml
# CoreDNS ConfigMap customization
apiVersion: v1
kind: ConfigMap
metadata:
  name: coredns
  namespace: kube-system
data:
  Corefile: |
    .:53 {
        errors
        health
        ready
        kubernetes cluster.local in-addr.arpa ip6.arpa {
            pods insecure
            fallthrough in-addr.arpa ip6.arpa
        }
        prometheus :9153
        forward . /etc/resolv.conf
        cache 30
        loop
        reload
        loadbalance
    }
```

---

## CNI Integration in Kubernetes

| CNI Plugin | Pod CIDR | Service CIDR | Key Features |
|------------|----------|--------------|--------------|
| **Flannel** | `/24` per node | kube-proxy (IPVS) | Simple, VXLAN |
| **Calico** | `/26` per node | kube-proxy / eBPF | BGP, NetworkPolicy, WireGuard |
| **Cilium** | `/24` per node | eBPF (no kube-proxy) | L7 Policy, Hubble, Cluster Mesh |
| **AWS VPC CNI** | ENI secondary IPs | kube-proxy | VPC-native, Security Groups |
| **Azure CNI** | VNet IPs | kube-proxy | VNet integration |
| **GKE Dataplane V2** | VPC IPs | eBPF | Cilium-based, Network Policy |

---

## Advanced: Dual-Stack (IPv4 + IPv6)

```yaml
# Kubelet config
featureGates:
  IPv6DualStack: true

# Service with dual-stack
apiVersion: v1
kind: Service
metadata:
  name: dualstack-svc
spec:
  ipFamilyPolicy: PreferDualStack
  ipFamilies:
  - IPv6
  - IPv4
  ports:
  - port: 80
    targetPort: 8080
```

---

## Related Topics

- [Container Networking (CNI)](04-container-networking-cni/README.md) — CNI plugins, chaining, IPAM
- [Module 05: IP Addressing & Services](../05-network-layer/README.md) — IP, NAT, DNS fundamentals
- [Module 07: Service/Ingress](../07-transport-layer/README.md) — Load balancing, proxy
- [Module 08: DNS](../08-application-layer/02-dns/README.md) — DNS hierarchy, resolution
- [Module 16: eBPF/Cilium](../16-advanced-networking/04-ebpf-xdp-networking/README.md) — Cilium datapath
- [Service Mesh](06-service-mesh/README.md) — L7 policy, mTLS, traffic management

---

## Quick Reference

| Task | Command |
|------|---------|
| Check Pod IP | `kubectl get pod -o wide` |
| Debug DNS | `kubectl exec -it pod -- nslookup service.namespace` |
| View Service endpoints | `kubectl get endpoints` |
| Test Service connectivity | `kubectl run -it --rm curl --image=curlimages/curl -- curl service.namespace` |
| Check NetworkPolicy | `kubectl get networkpolicy -A` |
| View kube-proxy rules | `iptables -t nat -L KUBE-SERVICES` / `ipvsadm -Ln` |

---

**Previous:** [Container Networking (CNI)](04-container-networking-cni/README.md) | **Next:** [Service Mesh](06-service-mesh/README.md)