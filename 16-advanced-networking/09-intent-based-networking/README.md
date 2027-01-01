[Home](../../README.md)
> [Module 16: Advanced Networking Concepts](../README.md)
> Intent-Based Networking (IBN)

[← Previous Topic](../08-software-defined-networking/README.md)
[Module Index](../README.md)
[Next Topic →](../10-in-band-network-telemetry/README.md)

---

# Intent-Based Networking (IBN)

**Intent-Based Networking** elevates network operations from imperative "how" to declarative "what" - operators express business intent, and the system continuously validates, translates, and enforces it through closed-loop automation.

## Learning Objectives

- [ ] Understand IBN architecture: intent, translation, assurance, activation
- [ ] Define intent using YANG models, natural language, or policy DSL
- [ ] Implement closed-loop assurance: observe → analyze → act
- [ ] Design intent compilation: intent → policy → config → device
- [ ] Integrate with GitOps for intent-as-code workflows

---

## IBN Architecture

```mermaid
graph TB
    subgraph Intent [Intent Layer]
        I1[Business Intent\nNatural Language / YANG / DSL]
        I2[Intent Repository\nVersioned, Signed]
    end
    
    subgraph Translation [Translation Layer]
        T1[Intent Compiler\nIntent → Policy]
        T2[Policy Renderer\nPolicy → Config]
        T3[Path Computation\nCSPF, SR, TE]
        T4[Validation\nFormal Verification]
    end
    
    subgraph Activation [Activation Layer]
        A1[Config Push\nNETCONF/gNMI/CLI]
        A2[Change Management\nDry-run, Staging]
        A3[Rollback\nCanary, Blue-Green]
    end
    
    subgraph Assurance [Assurance Layer]
        AS1[Telemetry Collection\nStreaming, gNMI, SNMP]
        AS2[State Analysis\nIntent vs Actual]
        AS3[Anomaly Detection\nML, Thresholds]
        AS4[Remediation\nAuto-heal, Alert]
    end
    
    I1 --> I2
    I2 --> T1
    T1 --> T2
    T2 --> T3
    T3 --> T4
    T4 --> A1
    A1 --> A2
    A2 --> A3
    A3 --> AS1
    AS1 --> AS2
    AS2 --> AS3
    AS3 --> AS4
    AS4 -.->|Feedback| I2
    
    style Intent fill:#e8f5e9
    style Translation fill:#fff3e0
    style Activation fill:#e3f2fd
    style Assurance fill:#fce4ec
```

### Intent Lifecycle

| Phase | Description | Tools |
|-------|-------------|-------|
| **Author** | Define intent (YANG, DSL, NL) | IDE, CLI, Portal |
| **Validate** | Syntax, semantics, conflicts | Lint, Formal verification |
| **Compile** | Intent → Device config | Compiler, Renderer |
| **Simulate** | Dry-run, impact analysis | Digital twin, Batfish |
| **Deploy** | Push to devices | gNMI, NETCONF, Ansible |
| **Assure** | Continuous verification | Streaming telemetry |
| **Remediate** | Drift detection, auto-heal | Closed-loop automation |

---

## Intent Representation

### YANG-Based Intent (IETF Intent Classification)

```yang
module ietf-network-intent {
  namespace "urn:ietf:params:xml:ns:yang:ietf-network-intent";
  prefix intent;
  
  import ietf-network { prefix nw; }
  import ietf-network-topology { prefix nt; }
  
  container intents {
    list intent {
      key "name";
      leaf name { type string; }
      leaf description { type string; }
      leaf intent-type { type identityref { base intent-type; } }
      leaf status { type enumeration { enum pending; enum active; enum failed; } }
      
      container intent-expectation {
        // Abstract expectations
        choice expectation-type {
          case connectivity {
            container connectivity {
              leaf source { type nw:node-id; }
              leaf destination { type nw:node-id; }
              leaf bandwidth { type uint64; units "bps"; }
              leaf latency { type uint32; units "ms"; }
              leaf availability { type decimal64 { fraction-digits 2; } }
            }
          }
          case security {
            container security {
              leaf zone { type string; }
              leaf action { type enumeration { enum permit; enum deny; } }
              leaf protocol { type uint8; }
              leaf port-range { type string; }
            }
          }
          case slice {
            container slice {
              leaf slice-id { type string; }
              leaf s-nssai { type string; }  // 5G slice
              leaf guaranteed-bw { type uint64; }
              leaf max-latency { type uint32; }
            }
          }
        }
      }
      
      container intent-context {
        leaf-list network-elements { type nw:node-id; }
        leaf-list links { type nt:link-id; }
        leaf-list services { type string; }
      }
    }
  }
}
```

### Policy DSL Example (Cisco ACI / Apstra Style)

```yaml
# Intent: "All PCI workloads must be isolated and encrypted"
intent:
  name: "pci-isolation"
  version: "1.2"
  metadata:
    owner: "security-team"
    compliance: ["PCI-DSS", "SOX"]
  
  # Abstract policy
  policy:
    - name: "pci-segmentation"
      type: "segmentation"
      scope:
        workload_selector:
          labels:
            compliance: "pci"
      rules:
        - action: "deny"
          direction: "both"
          except:
            - workload_selector:
                labels:
                  tier: "database"
                  compliance: "pci"
        - action: "encrypt"
          protocol: "ipsec"
          cipher: "aes-256-gcm"
  
    - name: "pci-monitoring"
      type: "telemetry"
      scope:
        workload_selector:
          labels:
            compliance: "pci"
      metrics:
        - flow-logs: "all"
        - packet-capture: "anomaly"
        - retention: "365d"
```

---

## Closed-Loop Assurance

```mermaid
graph LR
    A[Telemetry\nStreaming] --> B[State Database\nActual State]
    C[Intent Repository\nDesired State] --> D[Comparator]
    B --> D
    D --> E{Match?}
    E -->|Yes| F[Compliant]
    E -->|No| G[Drift Detected]
    G --> H[Root Cause Analysis]
    H --> I[Remediation Plan]
    I --> J[Auto-Remediate\nor Alert]
    J --> K[Validate Fix]
    K --> B
    
    style E fill:#fff3e0
    style G fill:#ffebee
    style J fill:#e8f5e9
```

### Assurance Metrics

| Category | Metrics | Sources |
|----------|---------|---------|
| **Connectivity** | Reachability, path latency, jitter, loss | gNMI, TWAMP, BFD |
| **Capacity** | Interface utilization, queue depth, buffer drops | gNMI, SNMP, sFlow |
| **Security** | Flow logs, ACL hits, anomalous flows | NetFlow, IPFIX, Zeek |
| **Compliance** | Config drift, certificate expiry, policy violations | gNMI, NETCONF, GitOps |

---

## Intent Compilation Pipeline

```mermaid
graph LR
    A[Intent\nYANG/DSL] --> B[Compiler]
    B --> C[Intermediate\nPolicy IR]
    C --> D[Renderer\nVendor-specific]
    D --> E[Device Config\nNETCONF/gNMI]
    
    B --> B1[Decompose]
    B --> B2[Resolve Refs]
    B --> B3[Optimize]
    
    C --> C1[Abstract Policy]
    C --> C2[Constraints]
    
    D --> D1[Cisco IOS-XR]
    D --> D2[Juniper JunOS]
    D --> D3[Arista EOS]
    D --> D4[SONiC]
    D --> D5[P4Runtime]
```

### Formal Verification (Batfish/ERA)

```python
# Batfish: Verify intent before deployment
from pybatfish.client.commands import *
from pybatfish.question import bfq
from pybatfish.question.question import load_questions

bf_session = Session(host="batfish")
bf_session.set_network("my-network")
bf_session.init_snapshot("configs/", name="candidate", overwrite=True)

# Verify reachability intent
reachability = bfq.reachability(
    startLocation="/network/nodes[@name='fw']/interfaces[@name='wan']",
    headers=HeaderConstraints(dstIps="192.168.1.0/24")
).answer()

# Verify no unintended access
flow = bfq.testFilters(
    filters="acl-internet-in",
    headers=HeaderConstraints(srcIps="0.0.0.0/0", dstIps="10.0.0.0/8", 
                              ipProtocols=["TCP"], dstPorts=["22", "3389"])
).answer()

# Differential analysis (candidate vs reference)
diff = bfq.differentialReachability(
    snapshot="candidate", reference_snapshot="production"
).answer()
```

---

## GitOps for Intent-as-Code

```mermaid
graph LR
    A[Git Repo\nIntent Definitions] --> B[CI Pipeline\nValidate, Test]
    B --> C[ArgoCD/Flux\nGitOps Controller]
    C --> D[Cluster\nIntent Controller]
    D --> E[SDN Controller\n/ Devices]
    
    E --> F[Telemetry]
    F --> G[Drift Detection]
    G --> H{In Sync?}
    H -->|No| I[Alert / Auto-sync]
    I --> C
```

### GitOps Repository Structure

```
gitops/
├── intents/
│   ├── connectivity/
│   │   ├── dc1-to-dc2.yaml
│   │   └── branch-to-hq.yaml
│   ├── security/
│   │   ├── pci-segmentation.yaml
│   │   └── zero-trust.yaml
│   └── slices/
│       ├── 5g-embb.yaml
│       └── 5g-urllc.yaml
├── policies/
│   ├── rendered/
│   │   ├── dc1-firewall.yaml
│   │   └── dc2-router.yaml
│   └── templates/
│       ├── firewall.j2
│       └── router.j2
├── validation/
│   ├── batfish-tests/
│   └── schema/
└── argocd/
    ├── applications.yaml
    └── projects.yaml
```

---

## Cross-References

| Module | Topic | Relationship |
|--------|-------|--------------|
| [Module 13](../../13-network-management/README.md) | Network Management | IBN as evolution of NMS |
| [Module 14](../../14-service-provider-mpls/README.md) | GitOps | Intent-as-code, ArgoCD/Flux |
| [Module 16](../08-software-defined-networking/README.md) | SDN | SDN as IBN substrate |
| [Module 16](../10-in-band-network-telemetry/README.md) | INT | Telemetry for assurance |

---

## Hands-On Lab

```bash
# Apstra (Juniper) - Intent-based DC fabric
# Apstra FreeTier available

# Cisco ACI - Application Centric Infrastructure
# APIC simulator: https://devnet.cisco.com/aci

# OpenSource: Nautobot + Golden Config
pip install nautobot
nautobot-server init
nautobot-server runserver

# Batfish verification
docker run -d -p 9997:9997 -p 9996:9996 batfish/batfish
# Then use pybatfish as shown above

# GitOps with ArgoCD
kubectl create namespace argocd
kubectl apply -n argocd -f https://raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml

# Intent controller example (K8s operator)
kubectl apply -f https://github.com/openshift/cluster-network-operator/releases/latest/download/0000_50_cluster-network-operator_01_namespace.yaml
```

---

## Further Reading

- [RFC 9315](https://tools.ietf.org/html/rfc9315) - Intent Classification
- [RFC 9316](https://tools.ietf.org/html/rfc9316) - Intent-Based Networking Framework
- [IETF NMRG](https://datatracker.ietf.org/rg/nmrg/) - Network Management Research Group
- [TM Forum IBN](https://www.tmforum.org/resources/standard/intent-based-networking/)
- [ONF IBN](https://opennetworking.org/intent-based-networking/)
- [Batfish](https://batfish.org/) - Network Configuration Analysis
- [Nautobot](https://nautobot.com/) - Network Source of Truth

---

[<< Previous: Software-Defined Networking](../08-software-defined-networking/README.md) | [Module 16 Index](../README.md) | [Next: In-Band Network Telemetry >>](../10-in-band-network-telemetry/README.md)

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Management (Module 13)](../13-network-management-and-troubleshooting/README.md) | Iac | Intent-based IaC |
| [Advanced Networking (Module 16)](../16-advanced-networking/README.md) | Sdn | SDN assurance |
| [Cloud Networking (Module 14)](../14-virtualization-and-cloud-networking/README.md) | Cloud | Cloud intent |


<div align="center">
**[⬆ Back to Top](#intent-based-networking-ibn)** | **[📖 Module Index](../README.md)** | **[← Previous](../08-software-defined-networking/README.md)** | **[Next →](../10-in-band-network-telemetry/README.md)**
</div>
