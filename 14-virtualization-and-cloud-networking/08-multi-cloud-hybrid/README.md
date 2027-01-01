[Home](../../README.md) > [Module 14](../README.md) > Multi-Cloud & Hybrid Networking

# Multi-Cloud & Hybrid Networking

**Multi-cloud** = using multiple cloud providers (AWS, GCP, Azure). **Hybrid** = connecting on-premises data centers with cloud. Both require **secure, reliable, scalable connectivity** with consistent policy and observability.

---

## Connectivity Options

| Method | Latency | Bandwidth | Encryption | Use Case |
|--------|---------|-----------|------------|----------|
| **Site-to-Site VPN** | ~10-50ms | Up to 1.25 Gbps (AWS), 3 Gbps (Azure) | IPsec | Low cost, quick setup, dev/test |
| **Direct Connect / Interconnect / ExpressRoute** | ~1-5ms | 50 Mbps - 100 Gbps | MACsec (optional) / None | Production, compliance, high throughput |
| **Cloud WAN / NCC / Virtual WAN** | Varies | Aggregated | IPsec/MACsec | Multi-region, multi-cloud hub |
| **Transit Gateway Peering** | ~2-10ms | 50 Gbps per attachment | None (private) | AWS multi-region / multi-account |
| **Service Mesh / Overlay** | App-level | App-level | mTLS | Application-layer connectivity |

---

## Architecture Patterns

### 1. Hub-and-Spoke (Transit Gateway / Virtual WAN / NCC)

```mermaid
graph TB
    subgraph Hub["Transit Hub (TGW / Virtual WAN / NCC)"]
        HubRT[Route Tables<br/>Segmentation: Prod, Dev, Shared]
        HubFW[Central Firewall<br/>Inspection VPC/VNet]
    end

    subgraph Spoke1["Spoke: AWS Prod"]
        VPC1[VPC: 10.1.0.0/16]
        TGW1[TGW Attachment]
    end

    subgraph Spoke2["Spoke: GCP Prod"]
        VPC2[VPC: 10.2.0.0/16]
        NCC1[NCC Spoke]
    end

    subgraph Spoke3["Spoke: Azure Prod"]
        VNET1[VNet: 10.3.0.0/16]
        VWAN1[VWAN Connection]
    end

    subgraph OnPrem["On-Premises"]
        DC[Data Center]
        DX[Direct Connect / Interconnect / ExpressRoute]
    end

    VPC1 --> TGW1 --> HubRT
    VPC2 --> NCC1 --> HubRT
    VNET1 --> VWAN1 --> HubRT
    DX --> HubRT

    HubRT --> HubFW --> Internet[Internet Egress]
```

| Platform | Hub Service | Max Attachments | Route Tables |
|----------|-------------|-----------------|--------------|
| **AWS** | Transit Gateway | 5,000 per TGW | Multiple (segmentation) |
| **GCP** | Network Connectivity Center | 1,000 per hub | Hub-level + spoke-level |
| **Azure** | Virtual WAN | 1,000 per hub | Hub routing + custom |

---

### 2. Full Mesh (VPC Peering / VNet Peering)

```mermaid
graph TB
    VPC1[VPC A] ---|Peering| VPC2[VPC B]
    VPC2 ---|Peering| VPC3[VPC C]
    VPC1 ---|Peering| VPC3

    classDef warn fill:#fff3e0,stroke:#ef6c00;
    class VPC1,VPC2,VPC3 warn;
```

**Limitations:**
- **Non-transitive**: A↔B, B↔C ≠ A↔C
- **No overlapping CIDRs**
- **Quota limits**: 125 (AWS), 500 (GCP), 500 (Azure) per VPC/VNet
- **Operational complexity**: O(n²) peerings

---

### 3. Cloud-to-Cloud Direct Interconnect

| Connection | Providers | Bandwidth | Notes |
|------------|-----------|-----------|-------|
| **AWS ↔ GCP** | Partner Interconnect (Equinix, Megaport, PacketFabric) | 50 Mbps - 100 Gbps | Layer 2/3; BGP |
| **AWS ↔ Azure** | ExpressRoute Direct / Direct Connect Partner | 10 Gbps - 100 Gbps | ExpressRoute Global Reach |
| **GCP ↔ Azure** | Partner Interconnect + ExpressRoute | 10 Gbps+ | Via colocation |
| **Multi-cloud Fabric** | Megaport, Equinix Fabric, PacketFabric, Console Connect | On-demand | API-driven, minutes to provision |

```mermaid
graph LR
    AWS[AWS<br/>Direct Connect] -->|Cross-Connect| IX[Equinix / Megaport<br/>Cloud Exchange]
    IX -->|Cross-Connect| GCP[GCP<br/>Cloud Interconnect]
    IX -->|Cross-Connect| Azure[Azure<br/>ExpressRoute]

    classDef ix fill:#e8f5e9,stroke:#2e7d32;
    class IX ix;
```

---

## Routing Strategies

### BGP as the Universal Language

```mermaid
graph TB
    subgraph Cloud["Cloud Provider"]
        CR[Cloud Router / TGW / Virtual WAN]
    end

    subgraph OnPrem["On-Premises"]
        CE[Customer Edge Router]
    end

    CE <--eBGP--> CR
    CR -->|Advertise| CloudPrefixes[Cloud Prefixes<br/>10.0.0.0/8]
    CE -->|Advertise| OnPremPrefixes[On-Prem Prefixes<br/>192.168.0.0/16]
```

| Best Practice | Description |
|---------------|-------------|
| **Use BGP Communities** | Tag routes (prod, dev, shared, backup) for policy |
| **AS Path Prepending** | Influence inbound path (active/backup) |
| **MED** | Influence outbound path to on-prem |
| **Route Filtering** | Accept only expected prefixes (max-prefix) |
| **BFD** | Sub-second failure detection |

---

## Network Segmentation Across Clouds

```mermaid
graph TB
    subgraph Segments["Network Segments (Consistent Across Clouds)"]
        Prod[Production<br/>10.x.0.0/16]
        Stage[Staging<br/>10.y.0.0/16]
        Dev[Development<br/>10.z.0.0/16]
        Shared[Shared Services<br/>DNS, AD, Monitoring<br/>10.254.0.0/16]
        Mgmt[Management<br/>Bastion, Logging<br/>10.255.0.0/16]
    end

    Hub[Transit Hub] --> Prod
    Hub --> Stage
    Hub --> Dev
    Hub --> Shared
    Hub --> Mgmt

    Prod -.->|No direct| Stage
    Stage -.->|No direct| Dev
    Shared -.->|Allow| Prod
    Shared -.->|Allow| Stage
```

| Tool | Purpose |
|------|---------|
| **Terraform / Pulumi** | IaC for consistent CIDR allocation |
| **IPAM (NetBox, Infoblox, BlueCat)** | Central IP address management |
| **Cloud Provider CIDR** | AWS: 10.0.0.0/8, GCP: 10.0.0.0/8, Azure: 10.0.0.0/8 (plan non-overlapping) |

---

## Security & Policy Consistency

| Challenge | Solution |
|-----------|----------|
| **Different firewall models** (SG vs NSG vs Firewall Rules) | Abstract with **CiliumNetworkPolicy**, **Calico GlobalNetworkPolicy**, **Firewall Manager** |
| **Encryption everywhere** | IPsec (VPN), MACsec (Direct Connect), mTLS (Service Mesh), WireGuard (overlay) |
| **Centralized logging** | Flow logs → S3/GCS/Blob → SIEM (Splunk, Datadog, Sentinel) |
| **Compliance** | Guardrails via **AWS Config**, **GCP Policy Controller**, **Azure Policy** |

---

## Observability Across Clouds

```mermaid
graph LR
    subgraph Sources["Telemetry Sources"]
        VPCFlow[VPC Flow Logs]
        NSGFlow[NSG Flow Logs]
        VPCFlowGCP[VPC Flow Logs]
        MeshTelemetry[Service Mesh Metrics/Traces]
    end

    Collector[OpenTelemetry Collector / Fluent Bit / Vector]

    subgraph Backends["Observability Backends"]
        Metrics[Prometheus / Mimir / Cortex]
        Traces[Tempo / Jaeger]
        Logs[Loki / Elasticsearch]
    end

    Sources --> Collector
    Collector --> Metrics
    Collector --> Traces
    Collector --> Logs
```

---

## Cost Optimization

| Strategy | Savings |
|----------|---------|
| **Consolidate egress** | Single Transit Gateway / Virtual WAN egress point |
| **Use Private Interconnect** | Avoid internet egress charges (up to $0.09/GB) |
| **Regional proximity** | Deploy in same metro for inter-cloud traffic |
| **Data transfer pools** | Enterprise agreements (AWS EDD, GCP CUD, Azure EA) |
| **Compress/deduplicate** | Application-level before cross-cloud transfer |

---

## Related Topics

- [Module 06: BGP](../06-routing/11-bgp-in-practice/README.md) — BGP for cloud interconnect
- [Module 15: Peering](../15-modern-internet-architecture/02-autonomous-systems-peering/README.md) — IXP, peering strategies
- [Module 16: Intent-Based Networking](../16-advanced-networking/09-intent-based-networking/README.md) — Automation across clouds
- [Cloud Networking](07-cloud-networking/README.md) — VPC/VNet fundamentals
- [Serverless & Edge](09-serverless-edge-networking/README.md) — Edge connectivity
- [DCI](10-data-center-interconnect/README.md) — Physical interconnect

---

## Decision Matrix: Choosing Connectivity

| Requirement | Recommended |
|-------------|-------------|
| **< 1 Gbps, quick, dev/test** | Site-to-Site VPN (IPsec) |
| **> 1 Gbps, production, compliance** | Dedicated Interconnect (DX/Interconnect/ExpressRoute) |
| **Multi-region, multi-cloud hub** | Cloud WAN / NCC / Virtual WAN |
| **Low latency, high throughput, partner ecosystem** | Cloud Exchange (Equinix, Megaport) |
| **Application-layer security, mTLS** | Service Mesh (Istio/Linkerd/Cilium) + overlay |
| **Disaster recovery, backup** | VPN + scheduled replication |

---

**Previous:** [Cloud Networking](07-cloud-networking/README.md) | **Next:** [Serverless & Edge Networking](09-serverless-edge-networking/README.md)