[Home](../../README.md) > [Module 14](../README.md) > Container Networking (CNI)

# Container Networking (CNI)

**CNI** (Container Network Interface) is the standard plugin interface for configuring network interfaces in Linux containers. It defines a simple JSON-based contract between container runtimes (containerd, CRI-O, Podman, Docker) and network plugins.

---

## CNI Specification Overview

| Component | Description |
|-----------|-------------|
| **Plugin Types** | `main` (creates interface), `ipam` (allocates IP), `meta` (chaining) |
| **Operations** | `ADD` (create), `DEL` (delete), `CHECK` (validate), `VERSION` |
| **Configuration** | JSON via stdin, environment variables, args |
| **Result** | JSON to stdout: interfaces, IPs, routes, DNS |

```json
{
  "cniVersion": "1.0.0",
  "name": "my-network",
  "type": "bridge",
  "bridge": "cni0",
  "isGateway": true,
  "ipMasq": true,
  "ipam": {
    "type": "host-local",
    "subnet": "10.244.1.0/24",
    "routes": [{ "dst": "0.0.0.0/0" }]
  },
  "dns": { "nameservers": ["8.8.8.8"] }
}
```

---

## CNI Plugin Categories

| Category | Plugins | Purpose |
|----------|---------|---------|
| **Main (Interface)** | bridge, macvlan, ipvlan, vlan, ptp, host-device | Create container interface |
| **IPAM (Address)** | host-local, dhcp, static, whereabouts | Allocate/manage IP addresses |
| **Meta/Chaining** | flannel, calico, cilium, weave, multus | Combine multiple plugins |
| **Filter/Policy** | firewall, bandwidth, portmap, sbr, tuning | Traffic shaping, port mapping |

---

## Chaining: The Power of CNI

Plugins execute in sequence — output of one becomes input to next.

```mermaid
graph LR
    Runtime[Container Runtime] --> ADD[ADD Request]
    ADD --> P1[Plugin 1: ptp<br/>Create veth pair]
    P1 --> P2[Plugin 2: host-local<br/>Allocate IP]
    P2 --> P3[Plugin 3: bandwidth<br/>Configure QoS]
    P3 --> P4[Plugin 4: portmap<br/>Port forwarding]
    P4 --> P5[Plugin 5: firewall<br/>Apply iptables rules]
    P5 --> Result[Result: Interface + IP + Routes]
```

**Example Chain Config** (multus delegates to multiple networks):
```json
{
  "cniVersion": "1.0.0",
  "name": "multus-net",
  "type": "multus",
  "delegates": [
    { "type": "macvlan", "master": "eth0", "ipam": { "type": "host-local", "subnet": "192.168.1.0/24" } },
    { "type": "bridge", "bridge": "cni0", "ipam": { "type": "host-local", "subnet": "10.244.0.0/16" } }
  ]
}
```

---

## Major CNI Plugins Comparison

| Plugin | Type | Data Plane | Control Plane | Encryption | Best For |
|--------|------|------------|---------------|------------|----------|
| **bridge** | Built-in | Linux bridge | Local (host-local IPAM) | No | Single-host, simple |
| **macvlan** | Built-in | MACVLAN (kernel) | Local | No | Bare-metal performance |
| **ipvlan** | Built-in | IPVLAN (kernel) | Local | No | Shared MAC, L3 isolation |
| **Flannel** | Overlay | VXLAN / host-gw / IPsec | etcd / kube-api | Optional (IPsec) | Simple K8s overlay |
| **Calico** | Routing | BGP / VXLAN / WireGuard | BGP (bird/calico-bgp) | WireGuard | Scale, policy, eBPF |
| **Cilium** | eBPF | eBPF / VXLAN / Native routing | Cilium Agent (kvstore) | WireGuard / IPsec | Observability, L7 policy, performance |
| **Weave** | Overlay | VXLAN (userspace) | Gossip / etcd | Optional | Simplicity, encryption |
| **Multus** | Meta | Multiple (delegates) | CRD (NetworkAttachmentDefinition) | Via delegates | Multi-homed pods |

---

## Flannel (Simple Overlay)

```mermaid
graph TB
    subgraph Node1["Node 1"]
        P1[Pod 1<br/>10.244.1.2]
        FL1[flannel.1<br/>VXLAN VNI=1]
    end

    subgraph Node2["Node 2"]
        P2[Pod 2<br/>10.244.2.3]
        FL2[flannel.1<br/>VXLAN VNI=1]
    end

    P1 --> FL1
    FL1 -.->|VXLAN/UDP/4789| FL2
    FL2 --> P2

    ETCD[(etcd/K8s API<br/>Subnet allocation)]
    FL1 <---> ETCD
    FL2 <---> ETCD
```

- **Backend**: VXLAN (default), host-gw (direct routing), IPsec, wireguard
- **Subnet**: /24 per node from cluster CIDR (e.g., 10.244.0.0/16)
- **MTU**: 1450 (VXLAN) or 1500 (host-gw)

---

## Calico (BGP + Policy)

```mermaid
graph TB
    subgraph Node["K8s Node"]
        Pod1[Pod A]
        Pod2[Pod B]
        Calico[Calico Node<br/>Felix + BIRD]
        VETH[veth pairs]
    end

    Calico -->|BGP Peer| RR[Route Reflector<br/>(calico-typha)]
    Calico -->|Policy| K8sAPI[K8s API<br/>NetworkPolicy]
    Calico -->|Datapath| Kernel[eBPF/iptables/nftables]

    Pod1 --> VETH
    Pod2 --> VETH
    VETH --> Calico
```

| Mode | Description |
|------|-------------|
| **BGP** | Pod routes distributed via BGP; no overlay; true L3 fabric |
| **VXLAN** | Encapsulation for non-BGP underlays (cloud) |
| **WireGuard** | Encryption for cross-node traffic |
| **eBPF** | High-performance datapath (Cilium-compatible) |
| **Policy** | NetworkPolicy + Calico GlobalNetworkPolicy (L3/L4/L7) |

---

## Cilium (eBPF-Native)

```mermaid
graph TB
    subgraph Node["K8s Node (Cilium)"]
        Pod1[Pod A]
        Pod2[Pod B]
        Cilium[Cilium Agent]
        BPF[BPF Maps<br/>Endpoint, Policy, NAT, LB]
        XDP[XDP/TC<br/>Datapath]
    end

    Pod1 --> XDP
    Pod2 --> XDP
    XDP --> BPF
    Cilium --> BPF
    Cilium --> K8sAPI[K8s API<br/>CiliumNetworkPolicy]
    Cilium --> KV[KVStore<br/>etcd/consul]

    classDef ebpf fill:#e8eaf6,stroke:#3f51b5;
    class BPF,XDP ebpf;
```

| Feature | Implementation |
|---------|----------------|
| **L3/L4 Policy** | BPF maps (endpoint ID → policy verdict) |
| **L7 Policy** | BPF socket filters (HTTP, gRPC, Kafka) |
| **Load Balancing** | BPF MAGLEV (consistent hashing) |
| **Encryption** | WireGuard (kernel) or IPsec |
| **Observability** | Hubble (flow logs, metrics, traces) |
| **Cluster Mesh** | Multi-cluster connectivity via CiliumClusterwideNetworkPolicy |

---

## Multus (Multi-Interface Pods)

```yaml
# NetworkAttachmentDefinition (CRD)
apiVersion: "k8s.cni.cncf.io/v1"
kind: NetworkAttachmentDefinition
metadata:
  name: macvlan-net
  namespace: default
spec:
  config: '{
    "cniVersion": "0.3.1",
    "type": "macvlan",
    "master": "eth0",
    "mode": "bridge",
    "ipam": { "type": "host-local", "subnet": "192.168.1.0/24" }
  }'
---
# Pod annotation for second interface
apiVersion: v1
kind: Pod
metadata:
  name: multi-homed-pod
  annotations:
    k8s.v1.cni.cncf.io/networks: '[
      { "name": "macvlan-net", "interface": "net1" },
      { "name": "bridge-net", "interface": "net2", "ips": ["10.244.1.50/24"] }
    ]'
spec:
  containers:
  - name: app
    image: nginx
```

---

## CNI in Kubernetes

| Component | Role |
|-----------|------|
| **kubelet** | Calls CNI plugins via CNI binary (ADD/DEL/CHECK) |
| **CNI Config** | `/etc/cni/net.d/` — first lexicographic file wins |
| **CNI Binaries** | `/opt/cni/bin/` — plugin executables |
| **Pod Network** | Pause container gets network namespace; app containers share it |

```bash
# On node: manual CNI test
CNI_COMMAND=ADD \
CNI_CONTAINERID=test123 \
CNI_NETNS=/proc/12345/ns/net \
CNI_IFNAME=eth0 \
CNI_PATH=/opt/cni/bin \
/opt/cni/bin/bridge < /etc/cni/net.d/10-bridge.conf
```

---

## Related Topics

- [Linux Network Namespaces](03-linux-network-namespaces/README.md) — netns, veth, bridge (CNI foundation)
- [Module 05: IP Addressing](../05-network-layer/README.md) — IPAM, subnets
- [Module 07: Transport Layer](../07-transport-layer/README.md) — Port mapping, load balancing
- [Module 11: CNI Plugins](../11-network-devices-and-infrastructure/README.md) — SmartNIC offload, DPDK
- [Kubernetes Networking](05-kubernetes-networking/README.md) — Pod CIDR, Service, Ingress, NetworkPolicy
- [Module 16: eBPF/XDP](../16-advanced-networking/04-ebpf-xdp-networking/README.md) — Cilium datapath

---

## Quick Reference: Choosing a CNI

| Requirement | Recommended |
|-------------|-------------|
| Simple, single cluster, no policy | Flannel (VXLAN) |
| NetworkPolicy, BGP, scale | Calico (BGP or eBPF) |
| L7 visibility, high performance, service mesh ready | Cilium |
| Multi-cluster, encryption by default | Cilium / Calico WireGuard |
| Multiple interfaces per pod | Multus + any delegate |
| Bare metal, line-rate performance | Calico (eBPF) or Cilium |
| Cloud managed (EKS/GKE/AKS) | Cloud provider CNI (VPC-native) |

---

**Previous:** [Linux Network Namespaces](03-linux-network-namespaces/README.md) | **Next:** [Kubernetes Networking](05-kubernetes-networking/README.md)