#!/bin/bash

readme="00-introduction/README.md"
content=$(cat "$readme")

# Replace the entire Table of Contents section with the correct 10 topics
new_toc='## 📚 Table of Contents

| # | Topic | Status | Key Concepts |
|---|-------|--------|--------------|
| 00.1 | [What is Communication?](01-what-is-communication/README.md) | 📋 Planned | Information exchange, sender/receiver/medium |
| 00.2 | [What is a Computer Network?](02-what-is-a-computer-network/README.md) | 📋 Planned | Interconnected devices, resource sharing |
| 00.3 | [Why Do Networks Exist?](03-why-do-networks-exist/README.md) | 📋 Planned | Resource sharing, communication, scalability |
| 00.4 | [Fundamental Terminology](04-fundamental-terminology/README.md) | 📋 Planned | Host, node, link, packet, protocol, layer |
| 00.5 | [Packet-Level Thinking](05-packet-level-thinking/README.md) | 📋 Planned | Encapsulation, headers, PDU transformation |
| 00.6 | [Network vs Internet vs Web](06-network-vs-internet-vs-web/README.md) | 📋 Planned | Three-layer hierarchy, common conflation |
| 00.7 | [Measuring Network Performance](07-measuring-network-performance/README.md) | 📋 Planned | Bandwidth, throughput, latency, jitter, loss |
| 00.8 | [End-to-End Principle](08-end-to-end-principle/README.md) | 📋 Planned | Saltzer/Reed/Clark, middlebox violations |
| 00.9 | [Common Misconceptions](09-common-misconceptions/README.md) | 📋 Planned | 15 myths debunked with corrections |
| 00.10 | [Security-First Preview](10-security-first-preview/README.md) | 📋 Planned | CIA triad, attack vectors, zero trust |

---'

# Use awk to replace the section
awk -v new_toc="$new_toc" '
/^## 📚 Table of Contents/ { 
    print new_toc
    in_toc = 1
    next
}
in_toc && /^---$/ { 
    in_toc = 0
    next
}
!in_toc { print }
' "$readme" > "${readme}.tmp" && mv "${readme}.tmp" "$readme"

echo "Module 00 TOC fixed!"
