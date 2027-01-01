# 10. Network Segmentation & Micro-Segmentation

> **Navigation:** [Home](../../../README.md) > [Module 09](../README.md) > **Network Segmentation**

---

## 🎯 Learning Objectives

- [ ] Compare segmentation technologies: VLAN, VRF, VXLAN, host-based, identity-based
- [ ] Design segmentation strategy: zones, trust boundaries, choke points
- [ ] Implement micro-segmentation in Kubernetes (Cilium, Calico, Istio)
- [ ] Apply Zero Trust segmentation: identity > IP
- [ ] Automate segmentation policy with GitOps and policy-as-code

---

## 🏗️ Segmentation Technologies Comparison

| Technology | Layer | Scope | Granularity | Dynamic? | Use Case |
|------------|-------|-------|-------------|----------|----------|
| **VLAN (802.1Q)** | L2 | Switch/Network | Port/Subnet | ❌ Static | Traditional LAN, DMZ separation |
| **PVLAN (Private VLAN)** | L2 | Switch | Port isolation | ❌ Static | Shared hosting, DMZ servers |
| **VRF (Virtual Routing)** | L3 | Router/Firewall | Routing table | ❌ Config | MPLS, multi-tenant, management plane |
| **VXLAN (RFC 7348)** | L2-over-L3 | Data Center/Cloud | VNI (16M) | ✅ Control plane | Overlay, multi-tenant DC, EVPN |
| **Host Firewall (iptables/nftables/eBPF)** | L4/L7 | Host/Container | Process/Port | ✅ API | Workload-level, zero trust |
| **Service Mesh (Istio/Cilium/Linkerd)** | L7 | Kubernetes | Service/Identity | ✅ CRD | mTLS, authZ, observability |
| **Identity-Based (ZTNA/SASE)** | L7 | Universal | User+Device+App | ✅ Cloud | Zero Trust, replaces VPN |

---

## 🎯 Segmentation Design — Zones & Trust Boundaries

```mermaid
graph TB
    Internet[Internet] --> EdgeFW[Edge Firewall]
    EdgeFW --> DMZ[DMZ Zone\nPublic Services\nWeb, DNS, Mail]
    EdgeFW --> AppZone[Application Zone\nApp Servers, APIs]
    EdgeFW --> DataZone[Data Zone\nDatabases, Storage]
    EdgeFW --> MgmtZone[Management Zone\nJump Hosts, Monitoring, AAA]
    EdgeFW --> UserZones[User Zones\nCorp, Guest, BYOD, IoT]
    EdgeFW --> Cloud[Cloud Connectivity\nTransit Gateway, Direct Connect]
    
    DMZ -->|App Traffic| AppZone
    AppZone -->|DB Queries| DataZone
    MgmtZone -->|SSH/HTTPS| All
    UserZones -->|Proxy/VPN/ZTNA| AppZone
    
    style DMZ fill:#ffcdd2
    style AppZone fill:#fff3e0
    style DataZone fill:#ffcdd2
    style MgmtZone fill:#fce4ec
    style UserZones fill:#e3f2fd
    style Cloud fill:#e8f5e9
```

### Trust Zone Principles

| Zone | Trust Level | Access Policy | Examples |
|------|-------------|---------------|----------|
| **Internet** | Untrusted | Default deny, explicit allow | — |
| **DMZ** | Low | Inbound: specific ports. Outbound: restricted | Web servers, load balancers |
| **Application** | Medium | Inbound: from DMZ/LB only. Outbound: Data zone, APIs | App servers, middleware |
| **Data** | High | Inbound: App zone only. Outbound: None (or backup) | Databases, secrets vault |
| **Management** | Highest | Inbound: Jump hosts only. MFA required | AAA, monitoring, config mgmt |
| **User (Corp)** | Medium | Outbound: Proxy/ZTNA. No direct Internet | Employee laptops |
| **User (Guest/IoT)** | Low | Internet only. Rate limited. No corp access | Guest Wi-Fi, sensors |

---

## 🔧 VLAN — Foundation (Module 04 Refresher)

| Feature | Detail |
|---------|--------|
| **Tag** | 12-bit VLAN ID (1-4094) in 802.1Q header |
| **Trunk** | Carries multiple VLANs (tagged) |
| **Access Port** | Single VLAN (untagged) |
| **Native VLAN** | Untagged on trunk (security risk if mismatched) |
| **PVLAN** | Primary + Secondary (Isolated/Community) for port isolation |

> **Limitation**: VLANs are L2, static, don't scale across data centers, no L7 awareness.

---

## 🌐 VRF — Virtual Routing & Forwarding

```mermaid
graph LR
    Physical[Physical Router] --> VRF1[VRF: Customer A\nTable: inet.0]
    Physical --> VRF2[VRF: Customer B\nTable: inet.1]
    Physical --> VRF3[VRF: Management\nTable: mgmt.0]
    Physical --> VRF4[VRF: Internet\nTable: inet.2]
    
    VRF1 -.->|Route Leak| VRF2
    VRF3 -.->|Route Leak| VRF4
    
    style VRF1 fill:#e3f2fd
    style VRF2 fill:#e8f5e9
    style VRF3 fill:#fce4ec
    style VRF4 fill:#fff3e0
```

| Concept | Description |
|---------|-------------|
| **VRF Instance** | Separate routing table, interfaces, FIB |
| **Route Distinguisher (RD)** | 64-bit prepended to make prefixes unique per VRF |
| **Route Target (RT)** | BGP extended community for import/export (VPNv4/VPNv6) |
| **Route Leaking** | Controlled prefix sharing between VRFs (import/export maps) |

### VRF Use Cases

| Use Case | Example |
|----------|---------|
| **MPLS L3VPN** | Customer isolation on provider backbone |
| **Management Plane** | Separate OOB management network |
| **Internet/Intranet Separation** | Default VRF = Internet, VRF = Corp |
| **Multi-tenant Hosting** | Per-customer routing on shared hardware |

---

## 📦 VXLAN + EVPN — Modern Data Center Overlay

```mermaid
graph TB
    subgraph "Underlay (IP Fabric)"
        Spine1[Spine 1]
        Spine2[Spine 2]
        Leaf1[Leaf 1]
        Leaf2[Leaf 2]
        Leaf3[Leaf 3]
        Spine1 --> Leaf1
        Spine1 --> Leaf2
        Spine1 --> Leaf3
        Spine2 --> Leaf1
        Spine2 --> Leaf2
        Spine2 --> Leaf3
    end
    
    subgraph "Overlay (VXLAN/EVPN)"
        VTEP1[VTEP: Leaf 1\nVNI 1000: Tenant A]
        VTEP2[VTEP: Leaf 2\nVNI 1000: Tenant A]
        VTEP3[VTEP: Leaf 3\nVNI 2000: Tenant B]
        
        VTEP1 -.->|VXLAN Tunnel| VTEP2
        VTEP1 -.->|VXLAN Tunnel| VTEP3
    end
    
    Leaf1 --> VTEP1
    Leaf2 --> VTEP2
    Leaf3 --> VTEP3
    
    style VTEP1 fill:#e3f2fd
    style VTEP2 fill:#e8f5e9
```

### Key Components

| Component | Role |
|-----------|------|
| **VNI (VXLAN Network Identifier)** | 24-bit (16M) — tenant/segment ID |
| **VTEP (VXLAN Tunnel Endpoint)** | Encapsulates/decapsulates (Leaf switch, hypervisor) |
| **EVPN (RFC 7432)** | Control plane: BGP MP-BGP for MAC/IP advertisement |
| **Route Types** | Type 2 (MAC/IP), Type 3 (IMET), Type 5 (IP Prefix) |
| **ARP/ND Suppression** | Reduce broadcast via proxy |

### EVPN Route Types

| Type | Content | Purpose |
|------|---------|---------|
| **Type 1** | Ethernet Auto-Discovery | Per-EVI, per-ESI (multi-homing) |
| **Type 2** | MAC/IP Advertisement | Host routes (MAC + IP), mobility |
| **Type 3** | Inclusive Multicast (IMET) | BUM traffic forwarding |
| **Type 4** | Ethernet Segment | Multi-homing, DF election |
| **Type 5** | IP Prefix Route | Inter-subnet routing, external connectivity |

---

## ☸️ Micro-Segmentation in Kubernetes

### Cilium (eBPF) — Identity-Based

```yaml
# CiliumNetworkPolicy - L3/L4/L7
apiVersion: cilium.io/v2
kind: CiliumNetworkPolicy
metadata:
  name: payment-api-policy
spec:
  endpointSelector:
    matchLabels:
      app: payment-api
  ingress:
  - fromEndpoints:
    - matchLabels:
        app: checkout-service
    toPorts:
    - ports:
      - port: "8080"
        protocol: TCP
      rules:
        http:
        - method: "POST"
          path: "/v1/charge"
          headers:
          - "Authorization: Bearer *"
  - fromEndpoints:
    - matchLabels:
        app: monitoring
    toPorts:
    - ports:
      - port: "9090"
        protocol: TCP
  egress:
  - toEndpoints:
    - matchLabels:
        k8s:io.kubernetes.pod.namespace: kube-system
        k8s:app: kube-dns
    toPorts:
    - ports:
      - port: "53"
        protocol: UDP
  - toCIDR:
    - 10.0.0.0/8  # Internal services
    toPorts:
    - ports:
      - port: "443"
        protocol: TCP
      rules:
        http:
        - method: "GET"
          path: "/health"
```

### Calico — NetworkPolicy + GlobalPolicy

```yaml
# Calico GlobalNetworkPolicy (cluster-wide)
apiVersion: projectcalico.org/v3
kind: GlobalNetworkPolicy
metadata:
  name: deny-inter-namespace
spec:
  selector: all()
  types:
  - Ingress
  - Egress
  ingress:
  - action: Allow
    source:
      namespaceSelector: projectcalico.org/name == "kube-system"
  - action: Allow
    source:
      namespaceSelector: projectcalico.org/name == "monitoring"
  egress:
  - action: Allow
    destination:
      namespaceSelector: projectcalico.org/name == "kube-system"
  - action: Allow
    destination:
      selector: "app == 'database'"
```

### Istio — Service Mesh (L7)

```yaml
# Istio AuthorizationPolicy
apiVersion: security.istio.io/v1beta1
kind: AuthorizationPolicy
metadata:
  name: payment-api-authz
  namespace: payments
spec:
  selector:
    matchLabels:
      app: payment-api
  rules:
  - from:
    - source:
        principals: ["cluster.local/ns/checkout/sa/checkout-service"]
    to:
    - operation:
        methods: ["POST"]
        paths: ["/v1/charge*"]
    when:
    - key: request.auth.claims[role]
      values: ["customer", "admin"]
```

---

## 🔐 Zero Trust Segmentation — Identity > IP

| Traditional | Zero Trust |
|-------------|------------|
| IP-based allow-lists | Identity-based (SPIFFE, mTLS) |
| Static VLAN/VRF | Dynamic, workload-centric |
| Network choke points | Distributed enforcement (sidecar, eBPF) |
| "Trust but verify" | "Never trust, always verify" |
| Perimeter-based | Identity perimeter |

### SPIFFE/SPIRE — Workload Identity

```mermaid
graph TB
    SPIRE[SPIRE Server\nRoot CA] --> Agent1[SPIRE Agent\nNode 1]
    SPIRE --> Agent2[SPIRE Agent\nNode 2]
    
    Agent1 --> Workload1[Workload A\nSPIFFE ID: spiffe://trust.domain/ns/payments/sa/payment-api]
    Agent1 --> Workload2[Workload B\nSPIFFE ID: spiffe://trust.domain/ns/checkout/sa/checkout]
    Agent2 --> Workload3[Workload C\nSPIFFE ID: spiffe://trust.domain/ns/inventory/sa/inventory]
    
    Workload1 --> mTLS[mTLS Connection\nVerify SPIFFE ID]
    Workload2 --> mTLS
    Workload3 --> mTLS
    
    style SPIRE fill:#e3f2fd
    style mTLS fill:#e8f5e9
```

---

## 📋 Segmentation Policy as Code (GitOps)

```yaml
# Example: Policy definition in Git (Cilium/Calico/Istio)
# Repository structure:
policies/
├── base/
│   ├── default-deny-all.yaml
│   ├── allow-dns.yaml
│   └── allow-monitoring.yaml
├── environments/
│   ├── staging/
│   │   ├── frontend-policy.yaml
│   │   └── backend-policy.yaml
│   └── production/
│       ├── frontend-policy.yaml
│       ├── backend-policy.yaml
│       └── payment-pci-policy.yaml
└── teams/
    ├── platform/
    │   └── platform-policies.yaml
    └── payments/
        └── payment-policies.yaml
```

| Benefit | Description |
|---------|-------------|
| **Version Control** | Audit trail, rollback, review via PR |
| **Testing** | CI validates syntax, dry-run, simulation |
| **Consistency** | Same policy language across environments |
| **Automation** | ArgoCD/Flux sync policies to clusters |
| **Compliance** | Policy-as-code enables automated checks |

---

## ✅ Self-Check Questions

1. **Recall**: What is the difference between VLAN and VXLAN in terms of scale and scope?
2. **Explain**: How does EVPN Type 2 route enable host mobility?
3. **Compare**: Cilium vs Calico vs Istio for micro-segmentation. Which layer does each enforce?
4. **Apply**: Write a Cilium policy allowing frontend → API on POST /orders, but blocking frontend → database direct.
5. **Design**: Segment a 3-tier app (web, app, db) across dev/staging/prod using VXLAN/EVPN and Kubernetes NetworkPolicy.
6. **Critique**: "We use VLANs everywhere so we're segmented." What's missing?

---

## 🔗 Related Topics & Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Secure Routing](../09-secure-routing/README.md) | 09 | **Previous topic** — Routing between segments |
| [Zero Trust Architecture](../07-zero-trust-architecture/README.md) | 09 | Micro-segmentation implements ZT |
| [VLANs (Module 04)](../../04-data-link-layer/09-vlans/README.md) | 04 | **Module 04** — VLAN fundamentals |
| [VRF (Module 11)](../../11-network-devices-and-infrastructure/README.md) | 11 | VRF on routers/switches |
| [VXLAN/EVPN (Module 14)](../../14-virtualization-and-cloud-networking/02-vxlan-evpn/README.md) | 14 | **Module 14** — Deep dive on VXLAN/EVPN |
| [Service Mesh (Module 14)](../../14-virtualization-and-cloud-networking/06-service-mesh/README.md) | 14 | Istio/Cilium/Linkerd for L7 segmentation |
| [Cloud Networking (Module 14)](../../14-virtualization-and-cloud-networking/07-cloud-networking/README.md) | 14 | Cloud segmentation (SG, NACL, VPC) |

---

## 📖 Key References

| Reference | Link |
|-----------|------|
| RFC 7348 | [VXLAN](https://www.rfc-editor.org/rfc/rfc7348) |
| RFC 7432 | [EVPN](https://www.rfc-editor.org/rfc/rfc7432) |
| RFC 9135 | [IP Prefix Route (Type 5)](https://www.rfc-editor.org/rfc/rfc9135) |
| Cilium Docs | [NetworkPolicy](https://docs.cilium.io/en/stable/security/policy/) |
| Calico Docs | [NetworkPolicy](https://docs.tigera.io/calico/latest/security/network-policy) |
| Istio Docs | [AuthorizationPolicy](https://istio.io/latest/docs/reference/config/security/authorization-policy/) |
| SPIFFE/SPIRE | [Workload Identity](https://spiffe.io/) |
| NIST SP 800-207 | [Zero Trust Architecture](https://csrc.nist.gov/publications/detail/sp/800-207/final) |

---

## 🧭 Navigation

| Previous | Next |
|----------|------|
| [09. Secure Routing](../09-secure-routing/README.md) | [11. Threat Intelligence](../11-threat-intelligence/README.md) |