# 07. Zero Trust Architecture

> **Navigation:** [Home](../../../README.md) > [Module 09](../README.md) > **Zero Trust Architecture**

---

## 🎯 Learning Objectives

- [ ] Explain Zero Trust principles: never trust, always verify, assume breach
- [ ] Map ZTA components: Policy Engine, Policy Administrator, Policy Enforcement Point
- [ ] Design micro-segmentation with identity-based policies
- [ ] Compare ZTNA (Zero Trust Network Access) vs traditional VPN
- [ ] Implement continuous verification with device posture and risk scoring

---

## 🏛️ Zero Trust Core Principles

| Principle | Description | Network Implication |
|-----------|-------------|---------------------|
| **Never Trust, Always Verify** | No implicit trust based on network location | Every request authenticated, authorized, encrypted |
| **Assume Breach** | Attacker already inside | Minimize blast radius, detect lateral movement |
| **Least Privilege** | Minimum access needed | Just-in-time, just-enough, context-aware |
| **Continuous Verification** | Trust is dynamic, not static | Re-authenticate, re-authorize on context change |
| **Micro-Segmentation** | Segment to the workload level | Identity-based, not IP-based |

---

## 🏗️ ZTA Logical Architecture (NIST SP 800-207)

```mermaid
graph TB
    subgraph "Control Plane"
        PE[Policy Engine\nDecision: Allow/Deny\nRisk Score, Context]
        PA[Policy Administrator\nEnforce Decision\nConfigure PEPs]
    end
    
    subgraph "Data Plane"
        PEP1[PEP: Gateway/Proxy\nIngress/Egress Control]
        PEP2[PEP: Host Agent\nProcess-Level Enforcement]
        PEP3[PEP: Cloud Service\nAPI Gateway, SASE]
    end
    
    subgraph "Data Sources"
        CTI[Threat Intelligence]
        CDM[Continuous Diagnostics\n& Mitigation]
        IAM[Identity Provider\nIdP, MFA, PAM]
        SIEM[SIEM / Logs]
        MDM[MDM / EDR\nDevice Posture]
    end
    
    PE --> PA
    PA --> PEP1
    PA --> PEP2
    PA --> PEP3
    
    CTI --> PE
    CDM --> PE
    IAM --> PE
    SIEM --> PE
    MDM --> PE
    
    Subject[Subject\nUser, Device, Service] --> PEP1
    Subject --> PEP2
    Subject --> PEP3
    PEP1 --> Resource[Resource\nApp, Data, Service]
    PEP2 --> Resource
    PEP3 --> Resource
    
    style PE fill:#e3f2fd
    style PA fill:#fff3e0
    style PEP1 fill:#e8f5e9
    style PEP2 fill:#e8f5e9
    style PEP3 fill:#e8f5e9
```

### Component Roles

| Component | Function | Examples |
|-----------|----------|----------|
| **Policy Engine (PE)** | Compute access decision (allow/deny) based on policy + context | OPA, Cedar, custom risk engine |
| **Policy Administrator (PA)** | Translate decisions into PEP configuration | Controller, API gateway config |
| **Policy Enforcement Point (PEP)** | Enforce decisions at data plane | Gateway, sidecar, host agent, cloud firewall |

---

## 🔐 Trust Algorithm — Continuous Verification

```mermaid
graph TD
    Request[Access Request\nUser + Device + Resource] --> AuthN[Authentication\nWho are you?\nMFA, Cert, FIDO2, Passwordless]
    AuthN --> AuthZ[Authorization\nWhat can you do?\nRBAC, ABAC, ReBAC]
    AuthZ --> Posture[Device Posture\nIs device healthy?\nMDM, EDR, Patch Level, Encryption]
    Posture --> Context[Request Context\nWhere, When, How?\nGeo, Time, Network, Sensitivity]
    Context --> Risk[Risk Scoring\nML/Rule-based\nAnomaly, Threat Intel]
    Risk --> Decision{Policy Engine\nDecision}
    Decision -->|Allow| Grant[Grant Access\nShort-lived Token\nContinuous Re-eval]
    Decision -->|Deny| Deny[Deny + Log\nStep-up Auth\nQuarantine]
    Decision -->|Step-Up| StepUp[Require MFA\nRe-auth\nDevice Remediation]
    
    style Decision fill:#fff3e0
    style Grant fill:#c8e6c9
    style Deny fill:#ffcdd2
    style StepUp fill:#fff3e0
```

### Context Factors for Risk Scoring

| Factor | Low Risk | Medium Risk | High Risk |
|--------|----------|-------------|-----------|
| **Device** | Managed, compliant, encrypted | Managed, minor issues | Unmanaged, jailbroken, no EDR |
| **Location** | Corporate office, known IP | Home (known), coffee shop | New country, Tor, VPN, proxy |
| **Time** | Business hours | After hours | 3 AM, weekend |
| **Behavior** | Normal pattern | Slight deviation | Impossible travel, mass download |
| **Resource Sensitivity** | Public | Internal | Crown jewels (PII, IP, prod) |
| **Threat Intel** | Clean | Suspicious IP/domain | Known C2, malware hash |

---

## 🎯 ZTNA — Zero Trust Network Access (VPN Replacement)

| Aspect | Traditional VPN | ZTNA |
|--------|-----------------|------|
| **Trust Model** | Network-based (inside = trusted) | Identity-based (never trust) |
| **Access Granularity** | Entire subnet/VLAN | Single application/resource |
| **Visibility** | Limited (IP/port) | Full (user, device, app, data) |
| **Lateral Movement** | Easy once inside | Blocked by default |
| **User Experience** | Client, split tunnel issues | Agentless (browser), seamless |
| **Deployment** | Appliance, client | Cloud-delivered (SASE), agent |

### ZTNA Architectures

```mermaid
graph TB
    subgraph "Client-Initiated (Agent)"
        User1[User] --> Agent[ZTNA Agent]
        Agent --> Broker[ZTNA Broker\nControl Plane]
        Broker --> Connector[App Connector\nNear App]
        Connector --> App1[Private App]
    end
    
    subgraph "Service-Initiated (Agentless)"
        User2[User] --> Browser[Browser]
        Browser --> Edge[ZTNA Edge\nCloud Proxy]
        Edge --> Broker2[ZTNA Broker]
        Broker2 --> Connector2[App Connector]
        Connector2 --> App2[Private App / SaaS]
    end
    
    style Broker fill:#e3f2fd
    style Broker2 fill:#e3f2fd
    style Edge fill:#fff3e0
```

| Vendor | Architecture | Key Feature |
|--------|--------------|-------------|
| **Zscaler Private Access (ZPA)** | Service-initiated | App segmentation, no inbound ports |
| **Cloudflare Access** | Service-initiated | Identity providers, short-lived certs |
| **Tailscale** | Mesh (WireGuard) | Device identity, ACLs, subnet routers |
| **Netskope Private Access** | Service-initiated | Inline CASB, DLP |
| **Palo Alto Prisma Access** | Both | Global network, FWaaS |
| **Twine / Pomerium** | Open source | OIDC, mTLS, sidecar |

---

## 🧱 Micro-Segmentation — Beyond VLANs

| Approach | Granularity | Enforcement | Scale |
|----------|-------------|-------------|-------|
| **VLAN/ACL** | Subnet (L3) | Switch/Router ACL | Limited, static |
| **VRF** | Routing table (L3) | Router | Medium, complex |
| **VXLAN + ACL** | VNI (L2/L3) | VTEP/Overlay | Large, dynamic |
| **Host Firewall (iptables/nftables/eBPF)** | Process/Port (L4/L7) | Host kernel | Per-workload |
| **Service Mesh (Istio/Cilium/Linkerd)** | Service/Identity (L7) | Sidecar/eBPF | Kubernetes-native |
| **Identity-Based (ZTNA/SASE)** | User+Device+App (L7) | Cloud proxy/agent | Universal |

### Cilium/eBPF Micro-Segmentation Example

```yaml
# CiliumNetworkPolicy - Identity-based (not IP-based)
apiVersion: cilium.io/v2
kind: CiliumNetworkPolicy
metadata:
  name: backend-api-policy
spec:
  endpointSelector:
    matchLabels:
      app: backend-api
  ingress:
  - fromEndpoints:
    - matchLabels:
        app: frontend
    toPorts:
    - ports:
      - port: "8080"
        protocol: TCP
      rules:
        http:
        - method: "GET"
          path: "/api/v1/*"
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
```

---

## ☁️ Zero Trust in Cloud (Module 14 Integration)

| Cloud Capability | Zero Trust Mapping |
|------------------|-------------------|
| **Cloud IAM (AWS IAM, Azure RBAC, GCP IAM)** | Policy Engine for cloud APIs |
| **VPC/Network Firewall** | PEP for network traffic |
| **PrivateLink / Service Connect** | PEP for service-to-service (no Internet) |
| **WAF / API Gateway** | PEP for L7 (authZ, rate limit, schema validation) |
| **Verified Access / Identity-Aware Proxy** | ZTNA for cloud apps |
| **Workload Identity / SPIFFE/SPIRE** | Strong identity for workloads |
| **Confidential Computing (TEE/SEV)** | Hardware-enforced isolation |

---

## ✅ Self-Check Questions

1. **Recall**: What are the three core components of ZTA logical architecture (NIST 800-207)?
2. **Explain**: How does "assume breach" change network design compared to perimeter-based security?
3. **Compare**: ZTNA vs VPN for a contractor needing access to one internal web app. Which is better and why?
4. **Apply**: Design a trust algorithm for accessing a production database. List 5 context factors and their weight.
5. **Design**: You have 500 microservices in Kubernetes. How do you implement micro-segmentation without IP-based rules?
6. **Critique**: "We implemented MFA so we're Zero Trust." Why is this statement incorrect?

---

## 🔗 Related Topics & Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| [VPNs](../06-vpns/README.md) | 09 | **Previous topic** — ZTNA replaces VPN |
| [Network Segmentation](../10-network-segmentation/README.md) | 09 | Micro-segmentation as ZT implementation |
| [Cloud Networking](../../14-virtualization-and-cloud-networking/07-cloud-networking/README.md) | 14 | Cloud-native ZT (IAM, PrivateLink, SPIFFE) |
| [Modern Internet Architecture](../../15-modern-internet-architecture/README.md) | 15 | Zero Trust on the Internet (BeyondCorp, MASQUE) |
| [Network Access Control](../03-network-access-control/README.md) | 09 | NAC as network-layer PEP |
| [Identity & Authentication](../../08-application-layer/README.md) | 08 | IdP, MFA, FIDO2, OIDC for ZT |
| [Service Mesh](../../14-virtualization-and-cloud-networking/06-service-mesh/README.md) | 14 | L7 micro-segmentation (Istio, Cilium, Linkerd) |

---

## 📖 Key References

| Reference | Link |
|-----------|------|
| NIST SP 800-207 | [Zero Trust Architecture](https://csrc.nist.gov/publications/detail/sp/800-207/final) |
| NIST SP 800-207A | [ZTA Deployment Examples](https://csrc.nist.gov/publications/detail/sp/800-207a/final) |
| CISA Zero Trust Maturity Model | [cisa.gov/zero-trust](https://www.cisa.gov/zero-trust) |
| Google BeyondCorp | [BeyondCorp Papers](https://cloud.google.com/beyondcorp) |
| Forrester Zero Trust eXtended | [Forrester ZTX](https://www.forrester.com/report/the-zero-trust-extended-framework/RES147328) |
| OPA / Cedar | [Policy Engines](https://www.openpolicyagent.org/) |
| SPIFFE/SPIRE | [Workload Identity](https://spiffe.io/) |

---

## 🧭 Navigation

| Previous | Next |
|----------|------|
| [06. VPNs](../06-vpns/README.md) | [08. DDoS Mitigation](../08-ddos-mitigation/README.md) |