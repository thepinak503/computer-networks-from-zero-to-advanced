# Lab Infrastructure

> **Purpose**: VMs, containers, scripts, configs for reproducible labs

---
## 📁 Directory Structure

```
tools/
├── vms/
│   ├── ubuntu-router/
│   ├── ubuntu-host/
│   └── kali-linux/
├── containers/
│   ├── Dockerfile.router
│   ├── Dockerfile.host
│   └── docker-compose.yml
├── containerlab/
│   ├── clab-simple.yaml
│   ├── clab-ospf.yaml
│   ├── clab-bgp.yaml
│   └── clab-vxlan.yaml
├── scripts/
│   ├── setup-lab.sh
│   ├── cleanup-lab.sh
│   └── verify-connectivity.sh
└── configs/
    ├── frr/
    ├── bird/
    ├── nginx/
    └── wireguard/
```

---
## 🚀 Quick Start: Containerlab

```bash
# Install containerlab
sudo bash -c "$(curl -sL https://get.containerlab.dev)"

# Deploy a lab
containerlab deploy -t tools/containerlab/clab-simple.yaml

# Access nodes
docker exec -it clab-simple-router bash

# Destroy
containerlab destroy -t tools/containerlab/clab-simple.yaml
```

---
## 🔗 Navigation

[Home](../../README.md) | [Labs Library](../README.md)

<div align="center">
**[⬆ Back to Top](#lab-infrastructure)** | **[🏠 Home](../../README.md)** | **[📖 Modules](../../README.md#-learning-modules)**
</div>
