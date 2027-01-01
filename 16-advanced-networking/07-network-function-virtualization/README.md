[Home](../../README.md)
> [Module 16: Advanced Networking Concepts](../README.md)
> Network Function Virtualization (NFV)

[← Previous Topic](../06-linux-kernel-networking/README.md)
[Module Index](../README.md)
[Next Topic →](../08-software-defined-networking/README.md)

---

# Network Function Virtualization (NFV)

**NFV** decouples network functions from proprietary hardware, running them as software (VNFs) on standard compute infrastructure. ETSI NFV defines the architectural framework for lifecycle management, orchestration, and infrastructure.

## Learning Objectives

- [ ] Understand ETSI NFV architecture: VNF, NFVI, VIM, MANO
- [ ] Design VNF descriptors (VNFD) and network service descriptors (NSD)
- [ ] Implement VNF onboarding, instantiation, scaling, healing
- [ ] Compare VM-based vs container-based VNFs (CNF)
- [ ] Integrate with orchestrators: OSM, ONAP, Tacker, Kubernetes

---

## ETSI NFV Architecture

```mermaid
graph TB
    subgraph MANO [MANO - Management and Orchestration]
        NFVO[NFV Orchestrator]
        VNFM[VNF Manager]
        VIM[Virtual Infrastructure Manager]
    end
    
    subgraph NFVI [NFVI - NFV Infrastructure]
        Compute[Compute]
        Storage[Storage]
        Network[Network]
        VIM2[VIM]
    end
    
    subgraph VNF [VNF - Virtual Network Functions]
        VNF1[VNF: vFirewall]
        VNF2[VNF: vLB]
        VNF3[VNF: vEPC]
        VNF4[VNF: vRouter]
    end
    
    NFVO --> VNFM
    NFVO --> VIM
    VNFM --> VIM
    VIM --> NFVI
    VIM --> VNF
    
    style NFVO fill:#e3f2fd
    style VNFM fill:#e8f5e9
    style VIM fill:#fff3e0
```

### Reference Points

| Reference Point | Between | Purpose |
|-----------------|---------|---------|
| **Os-Ma-nfvo** | NFVO ↔ VNFM | VNF lifecycle management |
| **Or-Vnfm** | NFVO ↔ VNFM | VNF package management |
| **Or-Vi** | NFVO ↔ VIM | Resource management |
| **Vi-Vnfm** | VIM ↔ VNFM | Resource allocation |
| **Ve-Vnfm-em** | VNFM ↔ EM | VNF-specific management |
| **Ve-Vnfm-vnf** | VNFM ↔ VNF | VNF configuration |

---

## VNF Descriptor (VNFD) - ETSI SOL001/SOL006

```yaml
# TOSCA-based VNFD (simplified)
vnfd:
  id: "vnf-firewall-1.0"
  name: "Virtual Firewall"
  version: "1.0"
  provider: "Acme Networks"
  
  vdu:
    - id: "fw-vdu"
      name: "Firewall VDU"
      description: "Firewall processing unit"
      vm_image: "acme/firewall:v1.0"
      flavor:
        vcpu: 4
        memory: 8192  # MB
        storage: 50   # GB
      interfaces:
        - id: "mgmt"
          type: "management"
        - id: "lan"
          type: "internal"
        - id: "wan"
          type: "external"
      monitoring:
        - id: "cpu-usage"
          type: "cpu_utilization"
        - id: "session-count"
          type: "custom"
  
  cp:
    - id: "mgmt-cp"
      type: "management"
      vdu: "fw-vdu"
      interface: "mgmt"
    - id: "lan-cp"
      type: "internal"
      vdu: "fw-vdu"
      interface: "lan"
    - id: "wan-cp"
      type: "external"
      vdu: "fw-vdu"
      interface: "wan"
  
  vnf_config:
    - id: "rule-set"
      type: "file"
      path: "/etc/firewall/rules.yaml"
  
  lifecycle:
    instantiate:
      script: "scripts/instantiate.sh"
    scale:
      script: "scripts/scale.sh"
    heal:
      script: "scripts/heal.sh"
    terminate:
      script: "scripts/terminate.sh"
```

---

## Network Service Descriptor (NSD)

```yaml
nsd:
  id: "ns-fw-lb-1.0"
  name: "Firewall + Load Balancer Service"
  version: "1.0"
  
  vnfd:
    - vnfd_id: "vnf-firewall-1.0"
      vnf_profile:
        id: "fw-profile"
        min_instances: 1
        max_instances: 3
        scaling_aspects:
          - id: "capacity"
            max_scale_level: 3
    - vnfd_id: "vnf-lb-1.0"
      vnf_profile:
        id: "lb-profile"
        min_instances: 1
        max_instances: 2
  
  sap:
    - id: "wan-sap"
      type: "external"
      cp: "fw-wan-cp"
    - id: "lan-sap"
      type: "external"
      cp: "lb-lan-cp"
  
  vl:
    - id: "fw-lb-internal"
      type: "internal"
      cp: ["fw-lan-cp", "lb-wan-cp"]
      dhcp: true
  
  nsd_composition:
    - ns_df:
        id: "default-df"
        vnf_profile: ["fw-profile", "lb-profile"]
        vl_profile:
          - vl: "fw-lb-internal"
```

---

## VNF Lifecycle Management

```mermaid
stateDiagram-v2
    [*] --> Onboarded : onboarding
    Onboarded --> Instantiating : instantiate
    Instantiating --> Instantiated : success
    Instantiating --> Onboarded : failure (rollback)
    Instantiated --> Scaling : scale out/in
    Scaling --> Instantiated : success
    Instantiated --> Healing : heal (VNF/VM)
    Healing --> Instantiated : success
    Instantiated --> Terminating : terminate
    Terminating --> Onboarded : success
    Onboarded --> [*] : delete
```

### Scaling Types

| Type | Trigger | Action |
|------|---------|--------|
| **Horizontal** | CPU/MEM/Throughput | Add/remove VNF instances |
| **Vertical** | Resource pressure | Resize VM (CPU/RAM) - requires reboot |
| **Scale-in/out** | Policy/threshold | VNFM orchestrates |
| **Auto-scale** | VIM metrics + VNFM policy | Closed loop |

---

## Containerized Network Functions (CNF)

```mermaid
graph LR
    A[VNF: VM-based] --> B[Heavyweight]
    A --> C[Full OS]
    A --> D[Seconds to boot]
    A --> E[GBs memory]
    
    F[CNF: Container-based] --> G[Lightweight]
    F --> H[Shared kernel]
    F --> I[Milliseconds to start]
    F --> J[MBs memory]
    
    style F fill:#e8f5e9
```

### CNF Deployment with Kubernetes

```yaml
# CNF as Deployment
apiVersion: apps/v1
kind: Deployment
metadata:
  name: cnf-firewall
spec:
  replicas: 3
  selector:
    matchLabels:
      app: cnf-firewall
  template:
    metadata:
      labels:
        app: cnf-firewall
      annotations:
        k8s.v1.cni.cncf.io/networks: '["sriov-net", "host-net"]'
    spec:
      containers:
      - name: firewall
        image: acme/firewall-cnf:v1.0
        resources:
          requests:
            cpu: "2"
            memory: "4Gi"
            intel.com/sriov: "1"
          limits:
            cpu: "4"
            memory: "8Gi"
            intel.com/sriov: "1"
        env:
        - name: INTERFACE_LAN
          value: "net1"
        - name: INTERFACE_WAN
          value: "net2"
        securityContext:
          capabilities:
            add: ["NET_ADMIN", "SYS_RESOURCE"]
      affinity:
        nodeAffinity:
          requiredDuringSchedulingIgnoredDuringExecution:
            nodeSelectorTerms:
            - matchExpressions:
              - key: feature.node.kubernetes.io/network-sriov.capable
                operator: Exists
```

---

## Infrastructure: SR-IOV, DPDK, Hugepages

```mermaid
graph TB
    A[NIC: Physical Port] --> B[PF: Physical Function]
    B --> C[VF: Virtual Functions xN]
    C --> D[VM/VNF: VFIO-PCI Passthrough]
    C --> E[Container: SR-IOV CNI]
    
    F[DPDK PMD] --> G[Poll Mode: No Interrupts]
    G --> H[Hugepages: 2MB/1GB]
    H --> I[Zero-Copy RX/TX]
    
    style D fill:#e3f2fd
    style E fill:#e8f5e9
```

### SR-IOV Configuration

```bash
# Enable VFs on PF
echo 8 > /sys/class/net/eth0/device/sriov_numvfs

# Configure VF
ip link set eth0 vf 0 mac 00:11:22:33:44:55 vlan 100 spoofchk off
ip link set eth0 vf 0 trust on

# In VM: VF appears as ethX
# In Container: SR-IOV CNI attaches VF

# DPDK hugepages
echo 1024 > /sys/kernel/mm/hugepages/hugepages-2048kB/nr_hugepages
mount -t hugetlbfs none /mnt/huge
```

---

## Orchestrators Comparison

| Feature | OSM | ONAP | Tacker | K8s (CNF) |
|---------|-----|------|--------|-----------|
| **Scope** | ETSI NFV | Telco-grade | OpenStack | Cloud-native |
| **VNF Type** | VM, K8s | VM, K8s | VM | K8s (CNF) |
| **LCM** | Full SOL003 | Full SOL003 | SOL003 partial | K8s native |
| **Scaling** | Policy-driven | Policy-driven | Basic | HPA/VPA |
| **Complexity** | Medium | High | Low | Low |
| **Community** | ETSI | Linux Foundation | OpenStack | CNCF |

---

## Cross-References

| Module | Topic | Relationship |
|--------|-------|--------------|
| [Module 14](../../14-service-provider-mpls/README.md) | Cloud/VNF | VNF deployment, service chaining |
| [Module 16](../08-software-defined-networking/README.md) | SDN | SDN-controlled NFVI network |
| [Module 11](../../11-smartnics-dpdk/README.md) | VNF Appliances | DPDK/VPP on SmartNICs |
| [Module 07](../../07-transport-layer/README.md) | Container Networking | CNI, multus, SR-IOV |

---

## Hands-On Lab

```bash
# ETSI OSM (lightweight)
# Requires: K8s cluster, Helm
helm repo add osm https://osm.etsi.org/charts
helm install osm osm/osm --namespace osm --create-namespace

# Onboard VNF package
osm vnfd-create firewall_vnfd.tar.gz
osm nsd-create fw_lb_nsd.tar.gz

# Instantiate NS
osm ns-create --ns_name my-fw-lb --nsd_name fw-lb-nsd --vim_account k8s-vim

# Tacker (OpenStack)
pip install python-tackerclient
openstack vnf package create firewall_vnfd.csar
openstack vnf create --vnfd-id <id> my-firewall

# CNF with K8s
kubectl apply -f cnf-firewall.yaml
kubectl get pods -l app=cnf-firewall -o wide
```

---

## Further Reading

- [ETSI NFV White Papers](https://www.etsi.org/nfv)
- [ETSI GS NFV 001](https://www.etsi.org/deliver/etsi_gs/NFV/001_099/001/01.01.01_60/gs_NFV001v010101p.pdf) - Use Cases
- [ETSI GS NFV 002](https://www.etsi.org/deliver/etsi_gs/NFV/001_099/002/01.01.01_60/gs_NFV002v010101p.pdf) - Architecture
- [ETSI SOL001](https://www.etsi.org/deliver/etsi_gs/NFV-SOL/001_099/001/03.03.01_60/gs_NFV-SOL001v030301p.pdf) - VNFD
- [OSM Documentation](https://osm.etsi.org/docs/)
- [ONAP Documentation](https://docs.onap.org/)
- [Kubernetes Network Custom Resource](https://github.com/k8snetworkplumbingwg/multi-network-demo)

---

[<< Previous: Linux Kernel Networking](../06-linux-kernel-networking/README.md) | [Module 16 Index](../README.md) | [Next: Software-Defined Networking >>](../08-software-defined-networking/README.md)

<div align="center">
**[⬆ Back to Top](#network-function-virtualization-nfv)** | **[📖 Module Index](../README.md)** | **[← Previous](../06-linux-kernel-networking/README.md)** | **[Next →](../08-software-defined-networking/README.md)**
</div>
