[Home](../../README.md) > [Module 14](../README.md) > Cloud Networking

# Cloud Networking (AWS, GCP, Azure)

Cloud networking provides **virtual private networks** (VPC/VNet) with software-defined subnets, routing, gateways, and connectivity options — all managed via API.

---

## Core Concepts Comparison

| Concept | **AWS VPC** | **GCP VPC** | **Azure VNet** |
|---------|-------------|-------------|----------------|
| **Scope** | Regional | Global | Regional |
| **Subnet** | AZ-scoped | Regional (multi-AZ) | Regional |
| **CIDR** | /16 - /28 (max 5 per VPC) | /8 - /29 (auto/ custom) | /8 - /29 |
| **Routing** | Route tables per subnet | VPC-level routes (global) | Route tables per subnet |
| **Default GW** | Internet Gateway (IGW) | Cloud NAT / Cloud Router | Internet Gateway / NAT GW |
| **Private Access** | VPC Endpoints (Gateway/Interface) | Private Service Connect / PSC | Private Endpoints / Private Link |
| **Peering** | VPC Peering (non-transitive) | VPC Network Peering (non-transitive) | VNet Peering (non-transitive) |
| **Transit Hub** | Transit Gateway | Network Connectivity Center | Virtual WAN |
| **On-prem** | Direct Connect, Site-to-Site VPN | Cloud Interconnect, HA VPN | ExpressRoute, VPN Gateway |
| **Firewall** | Security Groups (stateful) + NACL (stateless) | VPC Firewall Rules (stateful) | NSG (stateful) + Azure Firewall |

---

## AWS VPC Deep Dive

```mermaid
graph TB
    subgraph VPC["VPC: 10.0.0.0/16"]
        subgraph PublicAZ1["Public Subnet AZ-a<br/>10.0.1.0/24"]
            IGW[Internet Gateway]
            NAT1[NAT Gateway]
            ALB[ALB / NLB]
            EC2_PUB[EC2 Public]
        end

        subgraph PrivateAZ1["Private Subnet AZ-a<br/>10.0.11.0/24"]
            EC2_PRIV1[EC2 Private]
            RDS1[RDS]
        end

        subgraph PrivateAZ2["Private Subnet AZ-b<br/>10.0.12.0/24"]
            EC2_PRIV2[EC2 Private]
            RDS2[RDS]
        end

        subgraph DataAZ["Data Subnet AZ-a<br/>10.0.21.0/24"]
            ES[ElastiCache]
            FS[FSx]
        end
    end

    IGW -.->|0.0.0.0/0| PublicAZ1
    NAT1 -.->|0.0.0.0/0| PrivateAZ1
    NAT1 -.->|0.0.0.0/0| PrivateAZ2

    TGW[Transit Gateway] --- VPC
    DX[Direct Connect] --- TGW
    VPN[Site-to-Site VPN] --- TGW
```

### Key AWS Components

| Component | Purpose |
|-----------|---------|
| **Internet Gateway (IGW)** | Bidirectional public internet access |
| **NAT Gateway** | Outbound-only internet for private subnets (managed, AZ-scoped) |
| **Egress-only IGW** | IPv6 outbound-only |
| **VPC Endpoints (Gateway)** | S3, DynamoDB — no internet, no NAT, prefix list routes |
| **VPC Endpoints (Interface)** | PrivateLink — ENI in subnet, powered by NLB |
| **Transit Gateway** | Hub for 5000+ VPC/VPN/DX attachments; route tables, multicast |
| **Security Groups** | Instance-level, stateful, allow rules only (default deny) |
| **NACL** | Subnet-level, stateless, allow+deny, ordered rules |

---

## GCP VPC Deep Dive

```mermaid
graph TB
    subgraph VPC["VPC: Global Resource"]
        subgraph Region1["us-central1"]
            Subnet1[Subnet: 10.10.0.0/20<br/>Regional]
            Subnet2[Subnet: 10.10.16.0/20<br/>Regional]
            CR1[Cloud Router<br/>BGP for VPN/Interconnect]
            NAT1[Cloud NAT<br/>Regional, managed]
        end

        subgraph Region2["us-east1"]
            Subnet3[Subnet: 10.10.32.0/20<br/>Regional]
            CR2[Cloud Router]
            NAT2[Cloud NAT]
        end
    end

    ILB[Internal Load Balancer<br/>Regional / Cross-region] --> Subnet1
    ILB --> Subnet3
    GLB[Global Load Balancer<br/>HTTP(S), SSL, TCP/UDP] --> ILB

    PSC[Private Service Connect<br/>APIs, Partner Services] --> VPC
    SCC[Service Directory] --> VPC
```

### Key GCP Components

| Component | Purpose |
|-----------|---------|
| **Global VPC** | Single VPC spans all regions; subnets are regional |
| **Cloud Router** | BGP for Cloud VPN/Interconnect; learns/custom routes |
| **Cloud NAT** | Managed NAT (no VM); per-region, auto-scales |
| **Private Service Connect** | Access Google APIs / partner services via private IP |
| **VPC Network Peering** | Non-transitive; export/import custom routes |
| **Network Connectivity Center** | Hub-and-spoke: VPN, Interconnect, VPC spokes |
| **Firewall Rules** | Global, stateful, target by tags/service accounts |
| **Hierarchical Firewall** | Org/folder-level policies (enforced before VPC rules) |

---

## Azure VNet Deep Dive

```mermaid
graph TB
    subgraph VNet["VNet: 10.0.0.0/16"]
        subgraph Subnet1["Subnet: App<br/>10.0.1.0/24"]
            VM1[VM / VMSS]
            ILB1[Internal LB]
        end

        subgraph Subnet2["Subnet: Data<br/>10.0.2.0/24"]
            SQL[Azure SQL]
            Storage[Storage Account]
        end

        subgraph Subnet3["Subnet: Gateway<br/>10.0.3.0/24"]
            VPNGW[VPN Gateway]
            ERGW[ExpressRoute Gateway]
            FW[Azure Firewall]
        end

        subgraph Subnet4["Subnet: AzureBastion<br/>10.0.4.0/24"]
            Bastion[Azure Bastion]
        end
    end

    VNet -->|Peering| VNet2[Another VNet]
    VNet -->|Virtual WAN| VWAN[Virtual WAN Hub]
    VWAN -->|Hub| ER[ExpressRoute]
    VWAN -->|Hub| VPN[VPN Sites]
    VWAN -->|Hub| P2S[Point-to-Site VPN]
```

### Key Azure Components

| Component | Purpose |
|-----------|---------|
| **Virtual Network (VNet)** | Regional; subnets with delegation (e.g., `Microsoft.Sql/servers`) |
| **Network Security Group (NSG)** | Subnet/NIC level, stateful, allow+deny, priority |
| **Azure Firewall** | Managed L3-L7 firewall; threat intelligence, DNAT/SNAT |
| **Virtual WAN** | Hub-and-spoke; connects VNets, VPN, ExpressRoute, P2S |
| **ExpressRoute** | Private dedicated connection (no internet) |
| **VPN Gateway** | Site-to-site (IPSec/IKEv2), Point-to-site (OpenVPN/IKEv2) |
| **Private Endpoint** | Private IP for PaaS (Storage, SQL, Cosmos, etc.) |
| **Service Endpoint** | VNet subnet → Azure service (no public IP) |
| **Load Balancer** | Standard (public/internal), Basic (legacy); HA Ports |

---

## Cross-Cloud Connectivity Patterns

```mermaid
graph LR
    subgraph OnPrem["On-Premises"]
        DC[Data Center]
    end

    subgraph AWS["AWS"]
        TGW[TGW]
        VPC1[VPC]
        VPC2[VPC]
    end

    subgraph GCP["GCP"]
        NCC[NCC Hub]
        VPC_G[VPC]
    end

    subgraph Azure["Azure"]
        VWAN[Virtual WAN]
        VNET[VNet]
    end

    DC -->|Direct Connect| TGW
    DC -->|Cloud Interconnect| NCC
    DC -->|ExpressRoute| VWAN

    TGW -.->|Transit Gateway Peering / Cloud WAN| NCC
    TGW -.->|Transit Gateway Peering / Cloud WAN| VWAN
```

| Pattern | AWS | GCP | Azure |
|---------|-----|-----|-------|
| **VPC-to-VPC** | TGW Peering, VPC Peering | VPC Peering, NCC | VNet Peering, Virtual WAN |
| **On-prem Dedicated** | Direct Connect | Cloud Interconnect | ExpressRoute |
| **On-prem VPN** | Site-to-Site VPN | HA VPN | VPN Gateway |
| **Multi-cloud Transit** | Cloud WAN (preview), TGW | Network Connectivity Center | Virtual WAN |
| **Service Access** | PrivateLink, VPC Endpoints | Private Service Connect | Private Link, Service Endpoints |

---

## DNS in Cloud

| Provider | Internal DNS | Hybrid DNS |
|----------|--------------|------------|
| **AWS** | Route 53 Resolver (VPC) + Private Hosted Zones | Route 53 Resolver Outbound/Inbound Endpoints |
| **GCP** | Cloud DNS (managed zones) + Internal DNS (auto) | Cloud DNS Forwarding Zones / Peering |
| **Azure** | Azure Private DNS Zones (auto-registration) | Azure DNS Private Resolver (inbound/outbound) |

---

## Security Best Practices

| Practice | Implementation |
|----------|----------------|
| **Least Privilege SG/NSG** | Allow only required ports/sources; no 0.0.0.0/0 on SSH/RDP |
| **Private Subnets** | Workloads in private; NAT Gateway for egress |
| **VPC Endpoints / Private Link** | Access SaaS/PaaS without internet |
| **Flow Logs** | VPC Flow Logs (AWS), VPC Flow Logs (GCP), NSG Flow Logs (Azure) → SIEM |
| **Network Segmentation** | Separate VPCs/VNets per environment (prod, staging, dev) |
| **Transit Gateway / Virtual WAN** | Centralized egress inspection, route control |
| **Encryption in Transit** | TLS 1.2+ everywhere; mTLS via Service Mesh |

---

## Related Topics

- [Module 05: VPC/IP](../05-network-layer/README.md) — IP addressing, CIDR, NAT fundamentals
- [Module 06: Cloud Routing](../06-routing/11-bgp-in-practice/README.md) — BGP for Direct Connect/Interconnect/ExpressRoute
- [Module 11: Cloud Devices](../11-network-devices-and-infrastructure/README.md) — Cloud load balancers, firewalls
- [Module 15: Internet Architecture](../15-modern-internet-architecture/README.md) — Peering, CDN, DNS at scale
- [Multi-Cloud & Hybrid](08-multi-cloud-hybrid/README.md) — Interconnect, VPN, Cloud WAN
- [Serverless & Edge Networking](09-serverless-edge-networking/README.md) — Lambda@Edge, Cloudflare Workers

---

## Quick Reference: Creating a Basic VPC/VNet

### AWS (CLI)
```bash
aws ec2 create-vpc --cidr-block 10.0.0.0/16
aws ec2 create-subnet --vpc-id vpc-xxx --cidr-block 10.0.1.0/24 --availability-zone us-east-1a
aws ec2 create-internet-gateway
aws ec2 attach-internet-gateway --vpc-id vpc-xxx --internet-gateway-id igw-xxx
aws ec2 create-route-table --vpc-id vpc-xxx
aws ec2 create-route --route-table-id rtb-xxx --destination-cidr-block 0.0.0.0/0 --gateway-id igw-xxx
```

### GCP (gcloud)
```bash
gcloud compute networks create my-vpc --subnet-mode=custom
gcloud compute networks subnets create my-subnet --network=my-vpc --region=us-central1 --range=10.10.0.0/20
gcloud compute routers create my-router --network=my-vpc --region=us-central1
gcloud compute routers nats create my-nat --router=my-router --region=us-central1 --nat-all-subnet-ip-ranges --auto-allocate-nat-external-ips
```

### Azure (CLI)
```bash
az network vnet create --name my-vnet --resource-group my-rg --address-prefix 10.0.0.0/16 --subnet-name app --subnet-prefix 10.0.1.0/24
az network vnet subnet create --vnet-name my-vnet --resource-group my-rg --name data --address-prefix 10.0.2.0/24 --delegations Microsoft.Sql/servers
az network public-ip create --name my-nat-pip --resource-group my-rg --sku Standard
az network nat gateway create --name my-nat --resource-group my-rg --public-ip-addresses my-nat-pip
az network vnet subnet update --vnet-name my-vnet --resource-group my-rg --name app --nat-gateway my-nat
```

---

**Previous:** [Service Mesh](06-service-mesh/README.md) | **Next:** [Multi-Cloud & Hybrid](08-multi-cloud-hybrid/README.md)