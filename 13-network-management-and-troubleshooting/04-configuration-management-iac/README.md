[Home](../../README.md)
> [Module 13: Network Management & Troubleshooting](../README.md)
> Configuration Management & Infrastructure as Code

[← Previous Topic](../03-modern-management-netconf-restconf-gnmi/README.md)
[Module Index](../README.md)
[Next Topic →](../05-monitoring-observability/README.md)

---

# Configuration Management & Infrastructure as Code

Applying software engineering practices to network configuration — version control, automation, testing, and GitOps workflows.

## Learning Objectives

By the end of this topic, you will be able to:

- [ ] Design network configuration as code repositories
- [ ] Implement IaC workflows with Ansible, Terraform, and Nornir
- [ ] Build CI/CD pipelines for network changes
- [ ] Apply testing strategies: linting, unit, integration, contract
- [ ] Implement GitOps for network configuration
- [ ] Manage secrets and sensitive data in automation

---

## Network IaC Principles

### Why Network IaC?

```mermaid
graph LR
    Manual[Manual CLI\nChanges] -->|Problems| Issues[Drift, Errors,\nNo Audit Trail,\nSlow, Not Repeatable]
    IaC[Network IaC] -->|Benefits| Benefits[Version Control,\nPeer Review,\nAutomated Testing,\nAudit Trail,\nRepeatable,\nFast]
    
    style Manual fill:#fcc,stroke:#333
    style IaC fill:#cfc,stroke:#333
```

### Core Principles

| Principle | Traditional | IaC Approach |
|-----------|-------------|--------------|
| **Source of Truth** | Running config on device | Git repository |
| **Change Process** | Direct CLI/SSH | Pull request → CI → Deploy |
| **State Management** | Implicit (device) | Explicit (state files, desired state) |
| **Testing** | Manual verification | Automated (lint, unit, integration) |
| **Rollback** | Manual config replace | Git revert + re-deploy |
| **Documentation** | Separate, often stale | Self-documenting code + generated docs |

---

## Repository Structure

```
network-infrastructure/
├── .github/
│   └── workflows/           # CI/CD pipelines
├── ansible/
│   ├── inventory/
│   │   ├── production/
│   │   │   ├── hosts.yml
│   │   │   └── group_vars/
│   │   └── staging/
│   ├── playbooks/
│   │   ├── deploy.yml
│   │   ├── validate.yml
│   │   └── rollback.yml
│   ├── roles/
│   │   ├── common/
│   │   ├── interfaces/
│   │   ├── routing/
│   │   ├── vlans/
│   │   └── security/
│   ├── group_vars/
│   │   ├── all.yml
│   │   ├── core.yml
│   │   ├── distribution.yml
│   │   └── access.yml
│   └── ansible.cfg
├── terraform/
│   ├── modules/
│   │   ├── vpc/
│   │   ├── transit-gateway/
│   │   ├── firewall-rules/
│   │   └── load-balancer/
│   ├── environments/
│   │   ├── production/
│   │   │   ├── main.tf
│   │   │   ├── variables.tf
│   │   │   └── terraform.tfvars
│   │   └── staging/
│   └── providers.tf
├── nornir/
│   ├── inventory/
│   ├── tasks/
│   └── scripts/
├── tests/
│   ├── unit/
│   ├── integration/
│   └── contract/
├── docs/
│   ├── architecture.md
│   ├── runbooks/
│   └── generated/           # Auto-generated from code
├── scripts/
│   ├── generate-docs.py
│   └── validate-config.py
├── .pre-commit-config.yaml
├── Makefile
└── README.md
```

---

## Ansible for Network Automation

### Inventory Design

```yaml
# ansible/inventory/production/hosts.yml
all:
  children:
    core:
      hosts:
        core-01:
          ansible_host: 10.10.10.1
          platform: iosxe
          role: core
        core-02:
          ansible_host: 10.10.10.2
          platform: iosxe
          role: core
      vars:
        ansible_network_os: iosxe
        ansible_connection: network_cli
        ansible_become: yes
        ansible_become_method: enable
    
    distribution:
      hosts:
        dist-01:
          ansible_host: 10.10.20.1
          platform: nxos
        dist-02:
          ansible_host: 10.10.20.2
          platform: nxos
      vars:
        ansible_network_os: nxos
    
    access:
      hosts:
        access-[01:48]:
          platform: iosxe
      vars:
        ansible_network_os: iosxe
  
  vars:
    ansible_user: "{{ vault_ansible_user }}"
    ansible_password: "{{ vault_ansible_password }}"
    ansible_ssh_common_args: '-o StrictHostKeyChecking=no'
```

### Group Variables (Hierarchical)

```yaml
# ansible/group_vars/all.yml
---
# Global settings
ntp_servers:
  - 10.100.1.10
  - 10.100.1.11

dns_servers:
  - 10.100.1.50
  - 10.100.1.51

snmp:
  location: "DC1"
  contact: "netops@example.com"
  communities:
    - name: "readonly"
      acl: "SNMP-ACL-RO"
    - name: "readwrite"
      acl: "SNMP-ACL-RW"

syslog_servers:
  - host: 10.100.1.100
    port: 514
    protocol: udp
    severity: informational

# Feature flags
feature_vxlan: true
feature_evpn: true
feature_telemetry: true

# Common prefixes
management_prefix: "10.100.0.0/16"
loopback_prefix: "10.255.0.0/16"
```

```yaml
# ansible/group_vars/core.yml
---
bgp_asn: 65001
router_id_prefix: "10.255.0"

core_interfaces:
  - name: "Loopback0"
    description: "Router ID"
    ipv4: "10.255.0.1/32"
    ospf_area: 0
  - name: "Loopback1"
    description: "BGP Router ID"
    ipv4: "10.255.1.1/32"
    ospf_area: 0

uplink_interfaces:
  - local: "GigabitEthernet0/0"
    peer: "dist-01"
    peer_interface: "Ethernet1/1"
    ipv4: "10.10.100.0/31"
    bfd: true
```

### Role-Based Playbook

```yaml
# ansible/roles/interfaces/tasks/main.yml
---
- name: Configure interfaces
  cisco.ios.ios_interfaces:
    config:
      - name: "{{ item.name }}"
        description: "{{ item.description | default('') }}"
        enabled: "{{ item.enabled | default(true) }}"
        mtu: "{{ item.mtu | default(9000) }}"
        speed: "{{ item.speed | default('auto') }}"
        duplex: "{{ item.duplex | default('auto') }}"
    state: merged
  loop: "{{ interfaces_config | default([]) }}"
  register: interface_result

- name: Configure IP addresses
  cisco.ios.ios_l3_interfaces:
    config:
      - name: "{{ item.name }}"
        ipv4:
          - address: "{{ item.ipv4 }}"
    state: merged
  loop: "{{ interfaces_config | selectattr('ipv4', 'defined') | list }}"
  when: interface_result.changed

- name: Save running config
  cisco.ios.ios_config:
    lines: []
    save_when: changed
```

### Main Deploy Playbook

```yaml
# ansible/playbooks/deploy.yml
---
- name: Deploy network configuration
  hosts: all
  gather_facts: no
  vars_files:
    - "../group_vars/all.yml"
  
  pre_tasks:
    - name: Validate required variables
      assert:
        that:
          - ansible_network_os is defined
          - ansible_host is defined
        fail_msg: "Missing required inventory variables"
    
    - name: Backup running config
      cisco.ios.ios_config:
        backup: yes
      register: backup_result
      when: ansible_network_os in ['ios', 'iosxe', 'nxos']
  
  roles:
    - role: common
      tags: [common, always]
    - role: interfaces
      tags: [interfaces]
    - role: vlans
      tags: [vlans]
    - role: routing
      tags: [routing]
    - role: security
      tags: [security]
  
  post_tasks:
    - name: Validate configuration
      include_role:
        name: validate
      tags: [validate]
    
    - name: Generate diff report
      debug:
        msg: "Configuration deployed. Changed: {{ interface_result.changed | default(false) }}"
```

---

## Terraform for Cloud Network Resources

### Provider Configuration

```hcl
# terraform/providers.tf
terraform {
  required_version = ">= 1.5"
  
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 3.0"
    }
    google = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
    # Network device providers
    iosxe = {
      source  = "CiscoDevNet/iosxe"
      version = "~> 1.0"
    }
  }
  
  backend "s3" {
    bucket         = "tf-state-network"
    key            = "production/terraform.tfstate"
    region         = "us-east-1"
    encrypt        = true
    dynamodb_table = "tf-locks"
  }
}

provider "aws" {
  region = var.aws_region
  default_tags {
    tags = {
      Environment = var.environment
      ManagedBy   = "terraform"
      Repository  = "network-infrastructure"
    }
  }
}
```

### Network Module Example

```hcl
# terraform/modules/vpc/main.tf
resource "aws_vpc" "main" {
  cidr_block           = var.cidr_block
  enable_dns_hostnames = true
  enable_dns_support   = true
  
  tags = merge(var.common_tags, {
    Name = "${var.environment}-vpc"
  })
}

resource "aws_subnet" "public" {
  for_each = { for idx, cidr in var.public_subnet_cidrs : idx => cidr }
  
  vpc_id                  = aws_vpc.main.id
  cidr_block              = each.value
  availability_zone       = data.aws_availability_zones.available.names[each.key]
  map_public_ip_on_launch = true
  
  tags = merge(var.common_tags, {
    Name = "${var.environment}-public-${each.key}"
    Type = "public"
  })
}

resource "aws_subnet" "private" {
  for_each = { for idx, cidr in var.private_subnet_cidrs : idx => cidr }
  
  vpc_id            = aws_vpc.main.id
  cidr_block        = each.value
  availability_zone = data.aws_availability_zones.available.names[each.key]
  
  tags = merge(var.common_tags, {
    Name = "${var.environment}-private-${each.key}"
    Type = "private"
  })
}

resource "aws_route_table" "public" {
  vpc_id = aws_vpc.main.id
  
  route {
    cidr_block = "0.0.0.0/0"
    gateway_id = aws_internet_gateway.main.id
  }
  
  tags = merge(var.common_tags, { Name = "${var.environment}-public-rt" })
}

resource "aws_route_table_association" "public" {
  for_each = aws_subnet.public
  subnet_id      = each.value.id
  route_table_id = aws_route_table.public.id
}
```

### Environment Configuration

```hcl
# terraform/environments/production/main.tf
module "vpc" {
  source = "../../modules/vpc"
  
  environment = "production"
  cidr_block  = "10.0.0.0/16"
  
  public_subnet_cidrs  = ["10.0.1.0/24", "10.0.2.0/24", "10.0.3.0/24"]
  private_subnet_cidrs = ["10.0.11.0/24", "10.0.12.0/24", "10.0.13.0/24"]
  
  common_tags = {
    Project     = "network-platform"
    CostCenter  = "IT-NETWORK"
    Compliance  = "PCI-DSS"
  }
}

module "transit_gateway" {
  source = "../../modules/transit-gateway"
  
  vpc_id = module.vpc.vpc_id
  
  attachments = {
    "shared-services" = {
      vpc_id = "vpc-0123456789"
    }
    "workload-prod" = {
      vpc_id = "vpc-0987654321"
    }
  }
}
```

---

## Nornir for Python-Based Automation

### Inventory & Configuration

```python
# nornir/config.yaml
inventory:
  plugin: SimpleInventory
  options:
    host_file: "inventory/hosts.yaml"
    group_file: "inventory/groups.yaml"
    defaults_file: "inventory/defaults.yaml"

runner:
  plugin: threaded
  options:
    num_workers: 20

ssh:
  timeout: 30
  keepalive: 30
```

```yaml
# nornir/inventory/hosts.yaml
core-01:
  hostname: "10.10.10.1"
  platform: "iosxe"
  groups: ["core", "production"]
  data:
    role: "core"
    bgp_asn: 65001

core-02:
  hostname: "10.10.10.2"
  platform: "iosxe"
  groups: ["core", "production"]
  data:
    role: "core"
    bgp_asn: 65001
```

### Nornir Task Example

```python
# nornir/tasks/deploy_interfaces.py
from nornir import InitNornir
from nornir_scrapli.tasks import send_configs
from nornir_utils.plugins.functions import print_result
from jinja2 import Environment, FileSystemLoader

def render_interface_config(task):
    """Render interface configuration from template."""
    env = Environment(loader=FileSystemLoader('templates'))
    template = env.get_template('interfaces.j2')
    config = template.render(host=task.host)
    return config.splitlines()

def deploy_interfaces(task):
    """Deploy interface configuration."""
    # Render config
    config_lines = render_interface_config(task)
    
    # Send config
    result = task.run(
        task=send_configs,
        configs=config_lines,
        dry_run=task.nornir.config.dry_run
    )
    
    # Save config if changed
    if result.changed:
        task.run(
            task=send_configs,
            configs=["write memory"] if task.host.platform == "iosxe" else ["copy running-config startup-config"]
        )
    
    return result

def main():
    nr = InitNornir(config_file="config.yaml")
    
    # Filter to target devices
    targets = nr.filter(role="core")
    
    # Run deployment
    results = targets.run(task=deploy_interfaces)
    print_result(results)
    
    # Check for failures
    failed = [h for h, r in results.items() if r.failed]
    if failed:
        print(f"FAILED on: {failed}")
        return 1
    return 0

if __name__ == "__main__":
    exit(main())
```

```jinja2
{# nornir/templates/interfaces.j2 #}
{% for intf in host.data.interfaces %}
interface {{ intf.name }}
 description {{ intf.description }}
{% if intf.enabled is defined and not intf.enabled %} shutdown {% endif %}
{% if intf.mtu is defined %} mtu {{ intf.mtu }} {% endif %}
{% if intf.ipv4 is defined %} ip address {{ intf.ipv4 }} {% endif %}
{% if intf.ospf_area is defined %} ip ospf {{ host.data.ospf_process_id }} area {{ intf.ospf_area }} {% endif %}
{% if intf.bfd is defined and intf.bfd %} bfd interval 300 min_rx 300 multiplier 3 {% endif %}
 no shutdown
{% endfor %}
```

---

## CI/CD Pipeline for Network Changes

### GitHub Actions Workflow

```yaml
# .github/workflows/network-deploy.yml
name: Network Configuration Deploy

on:
  push:
    branches: [main]
    paths:
      - 'ansible/**'
      - 'terraform/**'
      - 'nornir/**'
  pull_request:
    branches: [main]

env:
  ANSIBLE_HOST_KEY_CHECKING: False

jobs:
  lint:
    name: Lint & Validate
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      
      - name: Install dependencies
        run: |
          pip install ansible ansible-lint yamllint nornir nornir-scrapli
      
      - name: Ansible Lint
        run: ansible-lint ansible/
      
      - name: YAML Lint
        run: yamllint ansible/ nornir/
      
      - name: Terraform Format Check
        run: |
          cd terraform
          terraform fmt -check -recursive
      
      - name: Terraform Validate
        run: |
          cd terraform/environments/production
          terraform init -backend=false
          terraform validate

  test:
    name: Unit & Integration Tests
    runs-on: ubuntu-latest
    needs: lint
    steps:
      - uses: actions/checkout@v4
      
      - name: Run unit tests
        run: |
          pip install pytest pytest-mock
          pytest tests/unit/ -v
      
      - name: Run contract tests
        run: |
          pip install batfish
          pytest tests/contract/ -v

  plan:
    name: Terraform Plan
    runs-on: ubuntu-latest
    needs: test
    if: github.event_name == 'pull_request'
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Terraform
        uses: hashicorp/setup-terraform@v3
      
      - name: Terraform Plan
        id: plan
        run: |
          cd terraform/environments/production
          terraform init
          terraform plan -out=tfplan
      
      - name: Upload Plan
        uses: actions/upload-artifact@v4
        with:
          name: tfplan
          path: terraform/environments/production/tfplan
      
      - name: Comment PR with Plan
        uses: actions/github-script@v7
        with:
          script: |
            const fs = require('fs');
            const plan = fs.readFileSync('terraform/environments/production/tfplan.txt', 'utf8');
            github.rest.issues.createComment({
              issue_number: context.issue.number,
              owner: context.repo.owner,
              repo: context.repo.repo,
              body: '## Terraform Plan\n```\n' + plan + '\n```'
            })

  deploy-staging:
    name: Deploy to Staging
    runs-on: ubuntu-latest
    needs: test
    if: github.ref == 'refs/heads/main'
    environment: staging
    steps:
      - uses: actions/checkout@v4
      
      - name: Deploy Ansible to Staging
        run: |
          cd ansible
          ansible-playbook -i inventory/staging/hosts.yml playbooks/deploy.yml --vault-password-file ${{ secrets.ANSIBLE_VAULT_PASSWORD }}
      
      - name: Run validation tests
        run: |
          cd ansible
          ansible-playbook -i inventory/staging/hosts.yml playbooks/validate.yml

  deploy-production:
    name: Deploy to Production
    runs-on: ubuntu-latest
    needs: [deploy-staging, plan]
    if: github.ref == 'refs/heads/main'
    environment: production
    steps:
      - uses: actions/checkout@v4
      
      - name: Download Terraform Plan
        uses: actions/download-artifact@v4
        with:
          name: tfplan
          path: terraform/environments/production/
      
      - name: Apply Terraform
        run: |
          cd terraform/environments/production
          terraform apply -auto-approve tfplan
      
      - name: Deploy Ansible to Production
        run: |
          cd ansible
          ansible-playbook -i inventory/production/hosts.yml playbooks/deploy.yml --vault-password-file ${{ secrets.ANSIBLE_VAULT_PASSWORD }}
      
      - name: Post-deployment validation
        run: |
          cd ansible
          ansible-playbook -i inventory/production/hosts.yml playbooks/validate.yml
      
      - name: Notify on success
        if: success()
        run: |
          curl -X POST ${{ secrets.SLACK_WEBHOOK }} \
            -d '{"text": "✅ Network deployment to production completed successfully"}'
      
      - name: Notify on failure
        if: failure()
        run: |
          curl -X POST ${{ secrets.SLACK_WEBHOOK }} \
            -d '{"text": "❌ Network deployment to production FAILED"}'
```

---

## Testing Strategies

### Test Pyramid for Network IaC

```mermaid
graph TB
    subgraph Tests[Test Layers]
        E2E[E2E / Integration Tests\nReal devices or high-fidelity sims\nSlow, expensive, high confidence]
        Contract[Contract Tests\nBatfish / pyATS\nVerify intent vs config\nMedium speed]
        Unit[Unit Tests\nJinja2 templates, logic\nFast, isolated, many]
        Lint[Static Analysis\nansible-lint, yamllint, tfsec\nFastest, catch syntax/issues]
    end
    
    Lint --> Unit
    Unit --> Contract
    Contract --> E2E
```

### Contract Testing with Batfish

```python
# tests/contract/test_routing.py
from pybatfish.client.commands import *
from pybatfish.question import bfq
import pytest

bf_session = bf.session(host="batfish")
bf_session.set_network("network-infra")
bf_session.set_snapshot("configs", "snapshot", overwrite=True)

def test_no_undefined_references():
    """Ensure no references to undefined structures."""
    undefined = bfq.undefinedReferences().answer().frame()
    assert len(undefined) == 0, f"Undefined references: {undefined}"

def test_bgp_peers_established():
    """Verify all BGP peers should establish."""
    bgp = bfq.bgpPeerConfiguration().answer().frame()
    for _, row in bgp.iterrows():
        assert row['Peer_AS'] != row['Local_AS'] or row['Type'] == 'internal', \
            f"iBGP peer {row['Peer_IP']} has same AS"

def test_ospf_area_consistency():
    """Verify OSPF area types are consistent."""
    areas = bfq.ospfAreaConfiguration().answer().frame()
    for area in areas['Area'].unique():
        area_types = areas[areas['Area'] == area]['Area_Type'].unique()
        assert len(area_types) == 1, f"Area {area} has mixed types: {area_types}"

def test_no_unused_acls():
    """Ensure all ACLs are applied somewhere."""
    acls = bfq.aclConfiguration().answer().frame()
    applied = bfq.aclApplied().answer().frame()
    unused = set(acls['ACL_Name']) - set(applied['ACL_Name'])
    assert len(unused) == 0, f"Unused ACLs: {unused}"

def test_mtu_consistency():
    """Verify MTU matches across L2 adjacencies."""
    mtu_mismatch = bfq.mtuMismatch().answer().frame()
    assert len(mtu_mismatch) == 0, f"MTU mismatches: {mtu_mismatch}"
```

---

## GitOps for Network Configuration

### GitOps Workflow

```mermaid
graph LR
    Dev[Developer] --> PR[Pull Request]
    PR --> CI[CI Pipeline\nLint, Test, Plan]
    CI --> Review[Peer Review\nApproval Required]
    Review --> Merge[Merge to Main]
    Merge --> CD[CD Pipeline\nDeploy to Staging]
    CD --> Validate[Automated Validation]
    Validate --> Promote[Manual Promotion\nto Production]
    Promote --> Prod[Production Deploy]
    Prod --> Monitor[Drift Detection\nContinuous Reconciliation]
    Monitor -->|Drift Alert| Dev
```

### ArgoCD Application for Network

```yaml
# argocd/applications/network-config.yaml
apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: network-config-production
  namespace: argocd
spec:
  project: network
  source:
    repoURL: https://github.com/org/network-infrastructure.git
    targetRevision: main
    path: ansible
    plugin:
      name: ansible-playbook
  destination:
    server: https://kubernetes.default.svc
    namespace: network-automation
  syncPolicy:
    automated:
      prune: true
      selfHeal: true
      allowEmpty: false
    syncOptions:
      - CreateNamespace=true
    retry:
      limit: 3
      backoff:
        duration: 30s
        factor: 2
        maxDuration: 5m
  ignoreDifferences:
    - group: ""
      kind: Secret
      jsonPointers:
        - /data/ansible_vault_password
```

---

## Secrets Management

### Ansible Vault

```bash
# Encrypt sensitive file
ansible-vault encrypt group_vars/all/vault.yml

# Edit encrypted file
ansible-vault edit group_vars/all/vault.yml

# View without decrypting to disk
ansible-vault view group_vars/all/vault.yml

# Use in playbook
ansible-playbook -i inventory/production/hosts.yml playbooks/deploy.yml --vault-password-file ~/.vault_pass
```

```yaml
# group_vars/all/vault.yml (encrypted)
vault_ansible_user: "netadmin"
vault_ansible_password: "super-secret-password"
vault_snmp_v3_auth: "auth-key-123"
vault_snmp_v3_priv: "priv-key-456"
vault_tacacs_key: "tacacs-secret"
vault_radius_secret: "radius-secret"
```

### External Secrets (AWS Secrets Manager)

```yaml
# .github/workflows/network-deploy.yml (add to deploy steps)
- name: Retrieve secrets from AWS Secrets Manager
  uses: aws-actions/aws-secretsmanager-get-secrets@v2
  with:
    secret-ids: |
      network/production/ansible
      network/production/tacacs
    parsing: json
  id: secrets

- name: Set Ansible vault password
  run: echo "${{ steps.secrets.outputs.network/production/ansible }}" > .vault_pass
```

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Network Devices (Module 11)](../11-network-devices-and-infrastructure/README.md) | Devices | Device management |
| [Cloud Networking (Module 14)](../14-virtualization-and-cloud-networking/README.md) | Cloud | Cloud management |
| [Network Security (Module 09)](../09-network-security/README.md) | Monitoring | Security management |
| [Network Devices (Module 11)](../11-network-devices-and-infrastructure/README.md) | Documentation | NetBox IaC |


<div align="center">
**[⬆ Back to Top](#configuration-management-infrastructure-as-code)** | **[📖 Module Index](../README.md)** | **[← Previous](../03-modern-management-netconf-restconf-gnmi/README.md)** | **[Next →](../05-monitoring-observability/README.md)**
</div>
