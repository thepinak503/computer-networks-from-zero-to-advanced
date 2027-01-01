# Module 14: Virtualization & Cloud Networking — Overlays, CNI & Cloud Architecture

> **"The network is no longer the substrate — it's a programmable abstraction layer."**

---

## 📖 Module Overview

This module covers **virtualization and cloud networking** — the technologies that decouple network topology from physical infrastructure. We'll explore VXLAN/EVPN overlays, Kubernetes CNI plugins, cloud provider networking (AWS/Azure/GCP), service mesh, and the emerging standards for cloud-native connectivity.

**Estimated Study Time:** 8–12 hours

---

## 🎯 Learning Objectives

| Objective | Description |
|-----------|-------------|
| **Design overlay networks** | VXLAN, Geneve, NVGRE — encapsulation, control plane, scaling |
| **Implement EVPN** | BGP MPLS-based Ethernet VPN for L2/L3 services, multi-homing |
| **Master Kubernetes networking** | CNI (Cilium, Calico, Flannel), kube-proxy, Service, Ingress, Gateway API |
| **Architect cloud networks** | VPC, Transit Gateway, PrivateLink, VNet, Cloud Router, NCC |
| **Deploy service mesh** | Istio, Linkerd, Cilium — mTLS, traffic management, observability |

---

## 📋 Prerequisites

| Requirement | Status |
|-------------|--------|
| **Module 04: Data Link Layer** | ✅ Required (VLAN, MAC) |
| **Module 05: Network Layer** | ✅ Required (IP, routing) |
| **Module 06: Routing** | ✅ Required (BGP, EVPN) |
| **Module 11: Devices** | ✅ Helpful (VXLAN on switches) |
| **Container basics (Docker, Kubernetes)** | ✅ Required |

> **Previous Module:** [Module 13: Network Management & Troubleshooting](../13-network-management-and-troubleshooting/README.md)  
> **Next Module:** [Module 15: Modern Internet Architecture](../15-modern-internet-architecture/README.md)

---

## 📚 Detailed Table of Contents

### 14.1 Network Virtualization Fundamentals

#### Why Overlay Networks?
| Problem | Overlay Solution |
|---------|------------------|
| **VLAN limit** (4094) | VXLAN VNI: 24-bit (16M) |
| **L2 adjacency across L3** | Encapsulate L2 in L3 (VXLAN) |
| **Multi-tenancy isolation** | Separate VNIs + VRFs |
| **VM mobility** | IP stays same, underlay routes to new host |
| **Physical topology independence** | Logical topology ≠ physical |

#### Encapsulation Protocols
| Protocol | Header Size | Control Plane | Key Features |
|----------|-------------|---------------|--------------|
| **VXLAN** (RFC 7348) | 50 bytes (8+8+14+20) | BGP EVPN, Flood & Learn | UDP 4789, 24-bit VNI, ECMP-friendly |
| **Geneve** (RFC 8926) | Variable (8+4+TLVs) | Flexible (OVN, VPP) | Extensible TLVs, metadata, OVS native |
| **NVGRE** (RFC 7637) | 42 bytes | Limited | GRE-based, 24-bit VSID, no UDP port |
| **STT** (Nicira) | 64 bytes | Custom | TCP-like, stateless offload friendly |

**VXLAN Frame Format**:
```
Outer Ethernet (Dst MAC = Next Hop, Src MAC = Local VTEP)
  Outer IPv4/IPv6 (Dst = Remote VTEP, Src = Local VTEP)
    Outer UDP (Dst Port = 4789, Src Port = Hash of inner headers for ECMP)
      VXLAN Header (Flags=0x08, Reserved, VNI[24], Reserved)
        Inner Ethernet Frame (Original L2 frame)
          FCS (optional, usually stripped)
```

### 14.2 VXLAN Data Plane & Control Plane

#### Flood & Learn (Legacy)
```
1. Host A sends frame to Host B (unknown MAC)
2. VTEP floods to all VTEPs in VNI (multicast or head-end replication)
3. Remote VTEP decaps, learns Host A MAC → VTEP mapping
4. Host B replies → Remote VTEP knows Host A location → unicast
```
**Problems**: Flood traffic, slow convergence, no multi-homing

#### BGP EVPN (RFC 7432) — Modern Standard
```
Route Types:
  Type 1: Ethernet Auto-Discovery (per ES, per VLAN)
  Type 2: MAC/IP Advertisement (Host routes: MAC + IP + VNI)
  Type 3: Inclusive Multicast Ethernet Tag (IMET) — BUM forwarding
  Type 4: Ethernet Segment (ES) — Multi-homing, DF election
  Type 5: IP Prefix Route — L3VPN, inter-subnet routing
```

#### EVPN Multi-Homing (Active-Active)
```
Host ──► VTEP1 (ESI-1)
     └──► VTEP2 (ESI-1)  ← Same ESI (Ethernet Segment Identifier)

DF Election (Designated Forwarder):
  - Per Ethernet Segment, per VLAN
  - Based on IP address (highest wins)
  - DF forwards BUM; non-DF discards ingress BUM
  
Aliasing:
  - VTEP1 advertises MAC with ESI-1
  - VTEP2 advertises same MAC with ESI-1
  - Remote VTEP load-balances to both (ECMP)
```

#### VXLAN + EVPN in Data Center
```
Underlay: Spine-Leaf (IS-IS/OSPF/BGP) — Loopback reachability
Overlay:  VXLAN (VNI) + BGP EVPN (Type 2, 5 routes)
          VRF per tenant (L3VPN)
          Anycast Gateway (same IP/MAC on all leafs)
```

### 14.3 Kubernetes Networking (CNI)

#### Kubernetes Network Model
```
Requirements:
1. All Pods can communicate with all other Pods (no NAT)
2. All Nodes can communicate with all Pods (no NAT)
3. Pod IP = Pod's view of its IP (no translation)
4. Services provide stable IP + load balancing
```

#### CNI (Container Network Interface) Specification
```json
// CNI Plugin Interface
// ADD: Create network interface for container
// DEL: Remove network interface
// CHECK: Verify connectivity
// VERSION: Plugin version

// Input (stdin): JSON config
// Output (stdout): JSON result (IP, gateway, routes, DNS)
```

#### Major CNI Plugins Comparison
| CNI | Data Plane | Control Plane | Encryption | Policy | Performance | Complexity |
|-----|------------|---------------|------------|--------|-------------|------------|
| **Flannel** | VXLAN, host-gw | None (etcd) | No | No | Good | Low |
| **Calico** | BGP, VXLAN, WireGuard | BGP (Bird/RR) | WireGuard | NetworkPolicy | Excellent | Medium |
| **Cilium** | eBPF, VXLAN, WireGuard | eBPF, CRDs | WireGuard | NetworkPolicy, L7 | Best | High |
| **Weave Net** | VXLAN (fastdp) | Gossip | Optional | NetworkPolicy | Good | Low |
| **Antrea** | OVS, VXLAN | OVSDB | IPsec | NetworkPolicy | Good | Medium |
| **Multus** | Meta-plugin | Multiple | Via delegates | Via delegates | N/A | Multi-net |

#### Cilium Deep Dive (eBPF-based)
```
eBPF Programs at Hook Points:
  XDP (ingress)        → DDoS mitigation, load balancing
  TC (ingress/egress)  → L3/L4/L7 policy, encryption, observability
  Socket operations    → Connect/redirect acceleration
  cgroup               → Socket-level policy

Key Features:
  - No kube-proxy (eBPF Service LB)
  - L7 Policy (HTTP, gRPC, Kafka)
  - Transparent Encryption (WireGuard)
  - Hubble Observability (flows, metrics, traces)
  - Cluster Mesh (multi-cluster)
  - BGP Control Plane (Cilium BGPPeeringPolicy)
```

#### Kubernetes Service & Ingress
```
Service Types:
  ClusterIP     → Internal LB (kube-proxy/eBPF)
  NodePort      → Port on every node
  LoadBalancer  → Cloud LB provisioned
  ExternalName  → DNS CNAME
  Headless      → No cluster IP (direct pod IPs)

Ingress (Legacy) → Ingress Controller (Nginx, Traefik, ALB)
Gateway API (Modern) → GatewayClass, Gateway, HTTPRoute, TLSRoute, GRPCRoute
```

### 14.4 Cloud Provider Networking

#### AWS VPC Networking
```
VPC (CIDR: 10.0.0.0/16)
  ├── Subnet Public (10.0.1.0/24) — IGW route
  ├── Subnet Private (10.0.2.0/24) — NAT GW route
  ├── Subnet Database (10.0.3.0/24) — No internet route
  
Components:
  IGW (Internet Gateway)           → Public internet
  NAT Gateway (Managed, AZ-scoped) → Private → Internet
  Transit Gateway                  → Hub-spoke VPC/VPN/DX
  VPC Peering                      → 1:1 VPC (non-transitive)
  PrivateLink (Interface Endpoint) → AWS services (S3, DynamoDB) privately
  VPC Endpoint (Gateway)           → S3, DynamoDB (prefix list)
  Client VPN / Site-to-Site VPN    → Remote access / Hybrid
  Direct Connect                   → Dedicated 1/10/100G
```

#### Azure Virtual Network (VNet)
```
VNet (Address Space)
  ├── Subnet (Delegated for services: AKS, App Gateway, etc.)
  ├── NSG (Network Security Group) — L3/L4 firewall
  ├── ASG (Application Security Group) — Group by app tier
  ├── UDR (User Defined Routes) — Custom next hop (NVA, Firewall)
  ├── Service Endpoint → PaaS (Storage, SQL) via backbone
  ├── Private Endpoint (Private Link) → PaaS via NIC in subnet
  ├── VNet Peering (Global) → Transitive via hub
  ├── Virtual WAN → Hub-spoke (VPN, ExpressRoute, P2S)
  ├── ExpressRoute → Dedicated circuit (Peering: Private, Microsoft)
  └── Azure Firewall / Firewall Manager → Managed NGFW
```

#### Google Cloud VPC
```
VPC (Global resource, Regional subnets)
  ├── Subnet (Regional, Private Google Access)
  ├── Firewall Rules (Global, Implied deny/allow)
  ├── Cloud Router (BGP) → Cloud VPN / Interconnect
  ├── Cloud NAT (Managed, Regional) → Private → Internet
  ├── VPC Peering (Non-transitive) → Export/Import custom routes
  ├── Shared VPC (Host + Service Projects) → Centralized network
  ├── Private Service Connect → Google APIs / Consumer services
  ├── Network Connectivity Center (NCC) → Hub-spoke (VPN, Interconnect, Router)
  ├── Cloud Armor (WAF, DDoS) → L7/L4 protection
  └── Traffic Director (Service Mesh) → Global load balancing
```

### 14.5 Service Mesh

#### Architecture
```
Data Plane: Sidecar Proxy (Envoy) per Pod
Control Plane: Istiod (Istio), Linkerd Controller, Cilium Agent

┌─────────────────────────────────────────────────────────┐
│                   Control Plane                          │
│  Config (CRDs) → xDS API → Sidecars                      │
│  Cert Rotation (mTLS) → SPIFFE/SPIRE                     │
└─────────────────────────────────────────────────────────┘
                              │
          ┌───────────────────┼───────────────────┐
          ▼                   ▼                   ▼
    ┌─────────┐         ┌─────────┐         ┌─────────┐
    │ Pod A   │         │ Pod B   │         │ Pod C   │
    │┌───────┐│         │┌───────┐│         │┌───────┐│
    ││ Envoy ││         ││ Envoy ││         ││ Envoy ││
    │└───────┘│         │└───────┘│         │└───────┘│
    └─────────┘         └─────────┘         └─────────┘
```

#### xDS APIs (Envoy Discovery)
| API | Purpose |
|-----|---------|
| **LDS** (Listener Discovery) | What listeners (ports, filters) |
| **RDS** (Route Discovery) | HTTP/TCP routes, virtual hosts |
| **CDS** (Cluster Discovery) | Upstream clusters (endpoints, LB) |
| **EDS** (Endpoint Discovery) | Endpoint IPs, health, metadata |
| **SDS** (Secret Discovery) | TLS certs, validation contexts |
| **RDS** (Runtime Discovery) | Extension configs |

#### Service Mesh Comparison
| Feature | Istio | Linkerd | Cilium |
|---------|-------|---------|--------|
| **Data Plane** | Envoy | Linkerd2-proxy (Rust) | eBPF (no sidecar option) |
| **Control Plane** | Istiod (Go) | Linkerd Controller (Go/Rust) | Cilium Agent (Go/eBPF) |
| **mTLS** | Yes (SPIFFE) | Yes (automatic) | Yes (WireGuard/eBPF) |
| **L7 Policy** | HTTP, gRPC, Kafka, MySQL | HTTP, gRPC | HTTP, gRPC, Kafka, DNS |
| **Multi-cluster** | Multi-primary, replicated | Multi-cluster (linkerd) | Cluster Mesh |
| **Performance** | Higher overhead | Low overhead | Lowest (kernel) |
| **Complexity** | High | Low | Medium |

### 14.6 Network Functions Virtualization (NFV)

#### ETSI NFV Architecture
```
┌─────────────────────────────────────────────────────────────┐
│                    NFV Orchestrator (NFVO)                  │
│              (Lifecycle mgmt, resource orchestration)       │
└──────────────────────────┬──────────────────────────────────┘
                           │
         ┌─────────────────┼─────────────────┐
         ▼                 ▼                 ▼
┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
│ VNF Manager     │ │ VNF Manager     │ │ VNF Manager     │
│ (Firewall)      │ │ (Load Balancer) │ │ (Router)        │
└────────┬────────┘ └────────┬────────┘ └────────┬────────┘
         │                   │                   │
         ▼                   ▼                   ▼
┌─────────────────────────────────────────────────────────────┐
│              Virtualized Infrastructure Manager (VIM)       │
│           (OpenStack, Kubernetes, VMware vCloud)            │
└─────────────────────────────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│           NFVI (Compute, Storage, Network Hardware)         │
└─────────────────────────────────────────────────────────────┘
```

#### Cloud-Native Network Functions (CNF)
- **Containerized VNFs** (Cloud-native, Kubernetes-native)
- **Examples**: Calico (CNI), MetalLB (LB), Cilium (CNI+Policy), FRR (Routing), Envoy (Proxy)
- **Management**: Helm, Operators, GitOps (ArgoCD, Flux)

### 14.7 Emerging Standards

#### Gateway API (Kubernetes SIG-NETWORK)
```
Resources:
  GatewayClass      → Controller definition (cluster-scoped)
  Gateway           → Listener config (namespaced)
  HTTPRoute         → HTTP matching + backend refs
  TLSRoute          → TLS passthrough + SNI matching
  GRPCRoute         → gRPC method matching
  TCPRoute / UDPRoute → L4 routes
  ReferenceGrant    → Cross-namespace backend permission
```

#### Service Mesh Interface (SMI)
```
Standard APIs for service mesh portability:
  TrafficSpecs      → Traffic definitions
  TrafficSplit      → Canary, A/B, blue-green
  TrafficAccess     → mTLS, authorization
  TrafficMetrics    → Standard metrics
```

#### Multi-Cluster Networking
| Approach | Description |
|----------|-------------|
| **Cilium Cluster Mesh** | Global eBPF, shared etcd or kvstore |
| **Istio Multi-Cluster** | Multi-primary, replicated control plane |
| **Submariner** | Lighthouse (discovery), Gateway (tunnel) |
| **KubeFed** | Federation API (deprecated → Cluster API) |
| **Cluster API (CAPI)** | Declarative cluster lifecycle |

### 14.8 Cloud Network Design Patterns

#### Hub-Spoke (Transit Gateway / Virtual WAN / NCC)
```
Hub (Inspection, Egress, Shared Services)
  ├── Spoke 1 (Prod)
  ├── Spoke 2 (Staging)
  ├── Spoke 3 (Security)
  └── Spoke 4 (Data/Analytics)
  
Routes: Default → Hub; Hub → Spokes (selective)
```

#### Landing Zone / Network Foundation
```
Management Account
  ├── Network Account (Transit Gateway, Firewall, DNS, VPN/DX)
  ├── Security Account (GuardDuty, Security Hub, Config)
  ├── Log Archive Account (Centralized logs)
  └── Workload Accounts (Connected via TGW/VWAN/NCC)
```

#### Zero-Trust Network Access (ZTNA)
```
User → Identity Provider → Policy Engine → App Connector → Private App
                    │
                    ├── Device posture (MDM)
                    ├── Risk score (UEBA)
                    └── Continuous verification
```

### 14.9 Common Misconceptions
| Misconception | Reality |
|---------------|---------|
| "VXLAN replaces VLAN" | VXLAN overlays VLAN; both coexist (VLAN in underlay, VXLAN in overlay) |
| "CNI = CNI plugin only" | CNI = spec + plugin + IPAM + runtime integration |
| "Service mesh = sidecars only" | Cilium, Istio Ambient, Linkerd (sidecarless modes exist) |
| "Cloud networking = VPC only" | Hybrid (VPN/DX/ExpressRoute/Interconnect) is first-class |
| "Gateway API replaces Ingress" | Gateway API supersedes Ingress but both coexist; migration path exists |
| "NFV = OpenStack" | Kubernetes (CNF) is the dominant NFV platform now |

---

## 📖 Key RFCs & Standards

| RFC/Spec | Title | Relevance |
|----------|-------|-----------|
| [RFC 7348](https://www.rfc-editor.org/rfc/rfc7348) | VXLAN | Overlay encapsulation |
| [RFC 7432](https://www.rfc-editor.org/rfc/rfc7432) | BGP EVPN | Control plane for VXLAN |
| [RFC 8926](https://www.rfc-editor.org/rfc/rfc8926) | Geneve | Extensible encapsulation |
| [CNI Spec](https://github.com/containernetworking/cni) | CNI | Container networking interface |
| [Gateway API](https://gateway-api.sigs.k8s.io/) | Gateway API | Kubernetes ingress successor |
| [SPIFFE/SPIRE](https://spiffe.io/) | Secure Identity | Workload identity for mTLS |

---

## 🧪 Hands-On Exercises

### Exercise 1: VXLAN + EVPN Lab (Containerlab)
```yaml
# clab.yaml
name: vxlan-evpn
topology:
  nodes:
    spine1:
      kind: linux
      image: frrouting/frr:latest
    leaf1:
      kind: linux
      image: frrouting/frr:latest
    leaf2:
      kind: linux
      image: frrouting/frr:latest
    host1:
      kind: linux
      image: ubuntu:22.04
    host2:
      kind: linux
      image: ubuntu:22.04
  links:
    - ["spine1:eth1", "leaf1:eth1"]
    - ["spine1:eth2", "leaf2:eth1"]
    - ["leaf1:eth2", "host1:eth1"]
    - ["leaf2:eth2", "host2:eth1"]
# Configure: IS-IS underlay, BGP EVPN overlay, VXLAN VNI 1000
```

### Exercise 2: Kubernetes CNI Comparison
```bash
# Kind cluster with different CNIs
kind create cluster --config=kind-calico.yaml
kind create cluster --config=kind-cilium.yaml
# Test: Pod-to-pod latency, throughput, policy enforcement, encryption
# Tools: kubectl exec -it pod -- iperf3 -c <other-pod>
```

### Exercise 3: Cloud Network Terraform
```hcl
# AWS VPC with Transit Gateway
resource "aws_vpc" "main" {
  cidr_block = "10.0.0.0/16"
}

resource "aws_ec2_transit_gateway" "tgw" {
  amazon_side_asn = 64512
}

resource "aws_ec2_transit_gateway_vpc_attachment" "tgw_vpc" {
  transit_gateway_id = aws_ec2_transit_gateway.tgw.id
  vpc_id             = aws_vpc.main.id
  subnet_ids         = aws_subnet.private[*].id
}
```

### Exercise 4: Service Mesh Canary Deploy
```yaml
# Istio VirtualService for canary
apiVersion: networking.istio.io/v1beta1
kind: VirtualService
metadata:
  name: myapp
spec:
  hosts:
  - myapp
  http:
  - match:
    - headers:
        x-canary:
          exact: "true"
    route:
    - destination:
        host: myapp
        subset: v2
      weight: 100
  - route:
    - destination:
        host: myapp
        subset: v1
      weight: 90
    - destination:
        host: myapp
        subset: v2
      weight: 10
```

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| *Cloud Native Networking* (Pahl et al.) | Book | CNI, Service Mesh, Cloud |
| *Kubernetes Networking* (Kim) | Book | CNI, kube-proxy, Services |
| *Designing Data-Intensive Applications* (Kleppmann) | Book | Distributed systems networking |
| *Service Mesh Patterns* (Red Hat) | Guide | Istio, Linkerd patterns |

---

## ✅ Module Completion Checklist

- [ ] Can configure VXLAN with BGP EVPN control plane
- [ ] Can explain Type 1-5 EVPN routes and multi-homing
- [ ] Can choose and configure CNI (Calico, Cilium, Flannel) for a cluster
- [ ] Can design AWS/Azure/GCP VPC with Transit Gateway / Virtual WAN / NCC
- [ ] Can deploy Istio/Linkerd/Cilium service mesh with mTLS
- [ ] Can implement Gateway API for ingress/egress
- [ ] Can design hub-spoke cloud network with shared services
- [ ] Completed all four hands-on exercises

---

## 🔗 Navigation

| Previous | Next |
|----------|------|
| [Module 13: Network Management & Troubleshooting](../13-network-management-and-troubleshooting/README.md) | [Module 15: Modern Internet Architecture](../15-modern-internet-architecture/README.md) |

---

## 🔗 Cross-References

| Topic | Related Modules | Connection |
|-------|----------------|------------|
| Network Virtualization Fundamentals (Overlay vs Underlay) | [Module 04](../04-data-link-layer/README.md#0435-vlan-fundamentals), [Module 05](../05-network-layer/README.md#0534-ip-forwarding), [Module 11](../11-network-devices-and-infrastructure/README.md#119-data-center-fabric-design) | VLANs → IP forwarding → DC fabric design |
| VXLAN Data Plane & Control Plane (Flood & Learn, BGP EVPN) | [Module 04](../04-data-link-layer/README.md#0436-spanning-tree-protocol), [Module 06](../06-routing/README.md#0620-bgp), [Module 15](../15-modern-internet-architecture/README.md#153-bgp-in-the-global-internet) | STP loop prevention → BGP EVPN → Internet BGP |
| Kubernetes Networking (CNI, Services, Ingress, Gateway API) | [Module 05](../05-network-layer/README.md#0539-nat), [Module 07](../07-transport-layer/README.md#0731-udp-datagram-structure), [Module 13](../13-network-management-and-troubleshooting/README.md#135-network-automation) | NAT → UDP services → Network automation |
| Cloud Provider Networking (AWS VPC, Azure VNet, GCP VPC) | [Module 05](../05-network-layer/README.md#0534-ip-forwarding), [Module 06](../06-routing/README.md#0620-bgp), [Module 11](../11-network-devices-and-infrastructure/README.md#114-load-balancers) | IP forwarding → BGP → Cloud load balancers |
| Service Mesh (Istio, Linkerd, Cilium, mTLS, Traffic Management) | [Module 07](../07-transport-layer/README.md#0735-quic), [Module 08](../08-application-layer/README.md#084-modern-api-patterns), [Module 09](../09-network-security/README.md#097-zero-trust-architecture) | QUIC transport → API patterns → Zero Trust |
| NFV & CNF (ETSI NFV, VNF Manager, Cloud-Native Network Functions) | [Module 11](../11-network-devices-and-infrastructure/README.md#115-network-interface-cards-smartnics-dpus), [Module 13](../13-network-management-and-troubleshooting/README.md#135-network-automation), [Module 16](../16-advanced-networking/README.md#07-network-function-virtualization) | SmartNICs/DPUs → Network automation → NFV in advanced networking |
| Emerging Standards (Gateway API, SMI, Multi-Cluster Networking) | [Module 08](../08-application-layer/README.md#084-modern-api-patterns), [Module 13](../13-network-management-and-troubleshooting/README.md#135-network-automation), [Module 16](../16-advanced-networking/README.md#08-software-defined-networking) | API patterns → Automation → SDN |
| Cloud Network Design Patterns (Hub-Spoke, Landing Zone, ZTNA) | [Module 06](../06-routing/README.md#0625-route-redistribution), [Module 09](../09-network-security/README.md#097-zero-trust-architecture), [Module 15](../15-modern-internet-architecture/README.md#158-designing-for-the-global-internet) | Route redistribution → Zero Trust → Global Internet design |

---



> **"Virtualization made the network software. Cloud made it a service. The next evolution makes it intent-driven."**

*Next: We explore Modern Internet Architecture — CDNs, DNS anycast, BGP communities, IXPs, RPKI, and the systems that make the global Internet work.*