import os
import re

root = '/home/pinak/coding/computer-networks-from-zero-to-advanced'

# Mapping of module dir to list of (topic_num, topic_title, dir_name)
module_topics = {
    '00-introduction': [
        (1, 'What is Communication?', '01-what-is-communication'),
        (2, 'What is a Computer Network?', '02-what-is-a-computer-network'),
        (3, 'Why Do Networks Exist?', '03-why-do-networks-exist'),
        (4, 'Fundamental Terminology', '04-fundamental-terminology'),
        (5, 'Packet-Level Thinking', '05-packet-level-thinking'),
        (6, 'Network vs Internet vs Web', '06-network-vs-internet-vs-web'),
        (7, 'Measuring Network Performance', '07-measuring-network-performance'),
        (8, 'End-to-End Principle', '08-end-to-end-principle'),
        (9, 'Common Misconceptions', '09-common-misconceptions'),
        (10, 'Security-First Preview', '10-security-first-preview'),
    ],
    '01-network-types-and-architectures': [
        (1, 'PAN / LAN / MAN / WAN', '01-pan-lan-man-wan'),
        (2, 'Client-Server vs Peer-to-Peer', '02-client-server-vs-peer-to-peer'),
        (3, 'Network Topologies', '03-network-topologies'),
        (4, 'Circuit vs Packet Switching', '04-circuit-vs-packet-switching'),
        (5, 'Connection-Oriented vs Connectionless', '05-connection-oriented-vs-connectionless'),
        (6, 'Service Models', '06-service-models'),
        (7, 'Protocol Layering', '07-protocol-layering'),
        (8, 'Internet Architecture', '08-internet-architecture'),
    ],
    '02-network-models': [
        (1, 'OSI Reference Model', '01-osi-reference-model'),
        (2, 'TCP/IP Model', '02-tcp-ip-model'),
        (3, 'Layer Responsibilities Mapping', '03-layer-responsibilities-mapping'),
        (4, 'Encapsulation & Decapsulation', '04-encapsulation-decapsulation'),
        (5, 'Data Units', '05-data-units'),
        (6, 'Addressing at Each Layer', '06-addressing-at-each-layer'),
        (7, 'Multiplexing & Demultiplexing', '07-multiplexing-demultiplexing'),
        (8, 'Protocol Data Units', '08-protocol-data-units'),
        (9, 'Cross-Layer Interactions', '09-cross-layer-interactions'),
        (10, 'Model Critiques & Modern Relevance', '10-model-critiques-modern-relevance'),
    ],
    '03-physical-layer': [
        (1, 'Signals: Analog vs Digital', '01-signals-analog-vs-digital'),
        (2, 'Transmission Media', '02-transmission-media'),
        (3, 'Encoding Schemes', '03-encoding-schemes'),
        (4, 'Bandwidth & Data Rate', '04-bandwidth-data-rate'),
        (5, 'Multiplexing', '05-multiplexing'),
        (6, 'Spread Spectrum', '06-spread-spectrum'),
        (7, 'Modulation', '07-modulation'),
        (8, 'Error Detection at Physical Layer', '08-error-detection-physical'),
        (9, 'Synchronization & Clock Recovery', '09-synchronization-clock-recovery'),
        (10, 'Ethernet Physical Layer Evolution', '10-ethernet-physical-evolution'),
        (11, 'Fiber Optics Deep Dive', '11-fiber-optics-deep-dive'),
        (12, 'Wireless Physical Layer', '12-wireless-physical-layer'),
    ],
    '04-data-link-layer': [
        (1, 'Framing Methods', '01-framing-methods'),
        (2, 'Error Detection: CRC, Checksum', '02-error-detection-crc'),
        (3, 'Error Correction: Hamming, Reed-Solomon', '03-error-correction'),
        (4, 'Flow Control: Stop-and-Wait, Sliding Window', '04-flow-control'),
        (5, 'MAC: Random Access (ALOHA, CSMA, CSMA/CD, CSMA/CA)', '05-mac-random-access'),
        (6, 'MAC: Controlled Access (Polling, Token, Reservation)', '06-mac-controlled-access'),
        (7, 'MAC: Channelization (FDMA, TDMA, CDMA, OFDMA)', '07-mac-channelization'),
        (8, 'Ethernet (IEEE 802.3)', '08-ethernet-ieee-802-3'),
        (9, 'VLANs (IEEE 802.1Q)', '09-vlans-ieee-802-1q'),
        (10, 'Spanning Tree Protocol (STP/RSTP/MSTP)', '10-spanning-tree-protocol'),
        (11, 'Link Aggregation (LACP, 802.3ad)', '11-link-aggregation'),
        (12, 'PPP & HDLC', '12-ppp-hdlc'),
        (13, 'Wi-Fi Data Link (802.11 MAC)', '13-wifi-data-link'),
        (14, 'Data Center Ethernet: PFC, ETS, DCBX', '14-data-center-ethernet'),
        (15, 'Link Layer Discovery Protocol (LLDP)', '15-link-layer-discovery-protocol'),
    ],
    '05-network-layer': [
        (1, 'Network Layer Functions', '01-network-layer-functions'),
        (2, 'IPv4 Addressing', '02-ipv4-addressing'),
        (3, 'IPv4 Header Structure', '03-ipv4-header-structure'),
        (4, 'Subnetting & Supernetting', '04-subnetting-supernetting'),
        (5, 'IP Forwarding & Longest Prefix Match', '05-ip-forwarding-longest-prefix-match'),
        (6, 'Fragmentation & Reassembly', '06-fragmentation-reassembly'),
        (7, 'ICMPv4', '07-icmpv4'),
        (8, 'ARP & RARP', '08-arp-rarp'),
        (9, 'IPv6 Addressing', '09-ipv6-addressing'),
        (10, 'IPv6 Header & Extension Headers', '10-ipv6-header-extension-headers'),
        (11, 'ICMPv6 & NDP', '11-icmpv6-ndp'),
        (12, 'DHCPv4 & DHCPv6', '12-dhcpv4-dhcpv6'),
        (13, 'NAT & PAT', '13-nat-pat'),
        (14, 'IPv6 Transition Mechanisms', '14-ipv6-transition-mechanisms'),
        (15, 'IPsec (AH, ESP, IKE)', '15-ipsec'),
        (16, 'Multicast (IGMP, MLD, PIM)', '16-multicast'),
        (17, 'Anycast & Load Balancing', '17-anycast-load-balancing'),
        (18, 'Network Layer Security', '18-network-layer-security'),
    ],
    '06-routing': [
        (1, 'Routing vs Forwarding', '01-routing-vs-forwarding'),
        (2, 'Static Routing', '02-static-routing'),
        (3, 'Distance Vector Protocols (RIP, EIGRP)', '03-distance-vector-protocols'),
        (4, 'Link State Protocols (OSPF, IS-IS)', '04-link-state-protocols'),
        (5, 'Path Vector (BGP)', '05-path-vector-bgp'),
        (6, 'Interior vs Exterior Gateway Protocols', '06-interior-vs-exterior-gateway-protocols'),
        (7, 'Routing Metrics & Path Selection', '07-routing-metrics-path-selection'),
        (8, 'Route Redistribution & Filtering', '08-route-redistribution-filtering'),
        (9, 'Convergence & Fast Reroute', '09-convergence-fast-reroute'),
        (10, 'Traffic Engineering', '10-traffic-engineering'),
        (11, 'BGP in Practice', '11-bgp-in-practice'),
        (12, 'Segment Routing (SR-MPLS, SRv6)', '12-segment-routing'),
        (13, 'Routing Security', '13-routing-security'),
        (14, 'Data Plane Programming (P4, eBPF/XDP)', '14-data-plane-programming'),
    ],
    '07-transport-layer': [
        (1, 'Transport Layer Services', '01-transport-layer-services'),
        (2, 'UDP', '02-udp'),
        (3, 'TCP Connection Management', '03-tcp-connection-management'),
        (4, 'TCP Segment Structure', '04-tcp-segment-structure'),
        (5, 'TCP Reliability: Sequence/ACK, Retransmission', '05-tcp-reliability'),
        (6, 'TCP Flow Control', '06-tcp-flow-control'),
        (7, 'TCP Congestion Control', '07-tcp-congestion-control'),
        (8, 'TCP Timers', '08-tcp-timers'),
        (9, 'TCP Optimization', '09-tcp-optimization'),
        (10, 'TCP Security', '10-tcp-security'),
        (11, 'QUIC & HTTP/3', '11-quic-http3'),
        (12, 'SCTP', '12-sctp'),
        (13, 'DCCP', '13-dccp'),
        (14, 'Transport Layer Multiplexing Deep Dive', '14-transport-layer-multiplexing'),
        (15, 'Middlebox Interactions', '15-middlebox-interactions'),
        (16, 'Transport Layer Evolution', '16-transport-layer-evolution'),
    ],
    '08-application-layer': [
        (1, 'Application Layer Paradigms', '01-application-layer-paradigms'),
        (2, 'DNS', '02-dns'),
        (3, 'HTTP/1.1, HTTP/2, HTTP/3', '03-http-versions'),
        (4, 'TLS/SSL', '04-tls-ssl'),
        (5, 'Email: SMTP, IMAP, POP3', '05-email-protocols'),
        (6, 'File Transfer: FTP, SFTP, SCP, rsync', '06-file-transfer'),
        (7, 'Remote Access: SSH, Telnet, RDP, VNC', '07-remote-access'),
        (8, 'Network Time: NTP, PTP', '08-network-time'),
        (9, 'Network Management: SNMP, NETCONF, gNMI', '09-network-management'),
        (10, 'Directory Services: LDAP, Active Directory', '10-directory-services'),
        (11, 'Streaming & Real-Time: RTP/RTCP, RTSP, WebRTC', '11-streaming-realtime'),
        (12, 'Emerging Protocols: gRPC, GraphQL, MQTT, CoAP', '12-emerging-protocols'),
    ],
    '09-network-security': [
        (1, 'Security Principles & Threat Models', '01-security-principles-threat-models'),
        (2, 'Cryptography Foundations', '02-cryptography-foundations'),
        (3, 'Network Access Control: 802.1X, NAC', '03-network-access-control'),
        (4, 'Firewall Technologies', '04-firewall-technologies'),
        (5, 'Intrusion Detection/Prevention (IDS/IPS)', '05-intrusion-detection-prevention'),
        (6, 'VPNs: IPsec, SSL/TLS, WireGuard', '06-vpns'),
        (7, 'Zero Trust Architecture', '07-zero-trust-architecture'),
        (8, 'DDoS Mitigation', '08-ddos-mitigation'),
        (9, 'Secure Routing: RPKI, BGPsec, ROA', '09-secure-routing'),
        (10, 'Network Segmentation & Micro-segmentation', '10-network-segmentation'),
        (11, 'Threat Intelligence & Hunting', '11-threat-intelligence'),
        (12, 'Security Monitoring & SIEM', '12-security-monitoring-siem'),
        (13, 'Incident Response', '13-incident-response'),
        (14, 'Compliance & Standards', '14-compliance-standards'),
        (15, 'Emerging Threats', '15-emerging-threats'),
    ],
    '10-wireless-and-mobile-networks': [
        (1, 'Wireless Fundamentals', '01-wireless-fundamentals'),
        (2, 'Wi-Fi (802.11 a/b/g/n/ac/ax/be)', '02-wifi-evolution'),
        (3, 'Wi-Fi Security: WEP/WPA/WPA2/WPA3', '03-wifi-security'),
        (4, 'Cellular: 2G/3G/4G/5G Architecture', '04-cellular-architecture'),
        (5, '5G Deep Dive', '05-5g-deep-dive'),
        (6, 'Mobile IP & Roaming', '06-mobile-ip-roaming'),
        (7, 'Satellite Networks', '07-satellite-networks'),
        (8, 'IoT Wireless: LoRaWAN, Zigbee, Thread, Matter', '08-iot-wireless'),
        (9, 'Bluetooth & BLE', '09-bluetooth-ble'),
        (10, 'Vehicular Networks (V2X)', '10-vehicular-networks'),
        (11, 'Wireless Network Planning & Optimization', '11-wireless-planning-optimization'),
        (12, 'Emerging Wireless: Wi-Fi 7/8, 6G, THz, Li-Fi', '12-emerging-wireless'),
    ],
    '11-network-devices-and-infrastructure': [
        (1, 'Switch Architecture', '01-switch-architecture'),
        (2, 'Router Architecture', '02-router-architecture'),
        (3, 'Load Balancers', '03-load-balancers'),
        (4, 'Firewalls & Security Appliances', '04-firewalls-security-appliances'),
        (5, 'Network Interface Cards (SmartNICs, DPUs)', '05-network-interface-cards'),
        (6, 'Cabling & Structured Wiring', '06-cabling-structured-wiring'),
        (7, 'Data Center Topologies', '07-data-center-topologies'),
        (8, 'Power & Cooling', '08-power-cooling'),
        (9, 'Out-of-Band Management', '09-out-of-band-management'),
        (10, 'Network Documentation & Diagramming', '10-network-documentation'),
    ],
    '12-network-performance': [
        (1, 'Performance Metrics & Measurement', '01-performance-metrics-measurement'),
        (2, 'Queueing Theory for Networks', '02-queueing-theory'),
        (3, 'Congestion Control Theory', '03-congestion-control-theory'),
        (4, 'Active Queue Management (AQM)', '04-active-queue-management'),
        (5, 'Explicit Congestion Notification (ECN)', '05-explicit-congestion-notification'),
        (6, 'Quality of Service (QoS)', '06-quality-of-service'),
        (7, 'Traffic Engineering for Performance', '07-traffic-engineering-performance'),
        (8, 'Network Benchmarking Tools', '08-network-benchmarking-tools'),
        (9, 'Performance Troubleshooting', '09-performance-troubleshooting'),
        (10, 'Capacity Planning', '10-capacity-planning'),
    ],
    '13-network-management-and-troubleshooting': [
        (1, 'Network Management Architectures', '01-network-management-architectures'),
        (2, 'SNMP Deep Dive', '02-snmp-deep-dive'),
        (3, 'Modern Management: NETCONF/RESTCONF/gNMI', '03-modern-management-netconf-restconf-gnmi'),
        (4, 'Configuration Management & IaC', '04-configuration-management-iac'),
        (5, 'Monitoring & Observability', '05-monitoring-observability'),
        (6, 'Troubleshooting Methodologies', '06-troubleshooting-methodologies'),
        (7, 'Packet Analysis with Wireshark', '07-packet-analysis-wireshark'),
        (8, 'Common Failure Scenarios & Runbooks', '08-common-failure-scenarios'),
    ],
    '14-virtualization-and-cloud-networking': [
        (1, 'Network Virtualization Concepts', '01-network-virtualization-concepts'),
        (2, 'VXLAN & EVPN', '02-vxlan-evpn'),
        (3, 'Network Namespaces & Linux Bridge', '03-linux-network-namespaces'),
        (4, 'Container Networking (CNI, CNI plugins)', '04-container-networking-cni'),
        (5, 'Kubernetes Networking', '05-kubernetes-networking'),
        (6, 'Service Mesh (Istio, Linkerd, Cilium)', '06-service-mesh'),
        (7, 'Cloud Networking (AWS, GCP, Azure)', '07-cloud-networking'),
        (8, 'Multi-Cloud & Hybrid Networking', '08-multi-cloud-hybrid'),
        (9, 'Serverless & Edge Networking', '09-serverless-edge-networking'),
        (10, 'Data Center Interconnect (DCI)', '10-data-center-interconnect'),
    ],
    '15-modern-internet-architecture': [
        (1, 'Internet Architecture Evolution', '01-internet-architecture-evolution'),
        (2, 'Autonomous Systems & Peering', '02-autonomous-systems-peering'),
        (3, 'Content Delivery Networks (CDNs)', '03-content-delivery-networks'),
        (4, 'DNS Infrastructure at Scale', '04-dns-infrastructure-scale'),
        (5, 'Internet Routing Security', '05-internet-routing-security'),
        (6, 'Internet Measurement & Atlas', '06-internet-measurement-atlas'),
        (7, 'Internet Governance', '07-internet-governance'),
        (8, 'Web Performance & Core Web Vitals', '08-web-performance-core-web-vitals'),
        (9, 'Privacy on the Internet', '09-privacy-on-internet'),
        (10, 'Censorship & Circumvention', '10-censorship-circumvention'),
        (11, 'Internet Resilience & Critical Infrastructure', '11-internet-resilience'),
        (12, 'Future Internet Architectures', '12-future-internet-architectures'),
    ],
    '16-advanced-networking': [
        (1, 'MPLS & MPLS-TE', '01-mpls-mpls-te'),
        (2, 'Segment Routing (SR-MPLS, SRv6)', '02-segment-routing'),
        (3, 'Data Plane Programming (P4)', '03-data-plane-programming-p4'),
        (4, 'eBPF/XDP for Networking', '04-ebpf-xdp-networking'),
        (5, 'DPDK & High-Performance Packet Processing', '05-dpdk-high-performance'),
        (6, 'Linux Kernel Networking', '06-linux-kernel-networking'),
        (7, 'Network Function Virtualization (NFV)', '07-network-function-virtualization'),
        (8, 'Software-Defined Networking (SDN)', '08-software-defined-networking'),
        (9, 'Intent-Based Networking', '09-intent-based-networking'),
        (10, 'In-Band Network Telemetry (INT)', '10-in-band-network-telemetry'),
        (11, 'Time-Sensitive Networking (TSN)', '11-time-sensitive-networking'),
        (12, 'Deterministic Networking (DetNet)', '12-deterministic-networking'),
    ],
    '17-emerging-networking': [
        (1, 'Quantum Networking', '01-quantum-networking'),
        (2, 'Interplanetary Networking (DTN)', '02-interplanetary-networking'),
        (3, 'Underwater Acoustic Networks', '03-underwater-acoustic-networks'),
        (4, 'Molecular & Nanoscale Communication', '04-molecular-nanoscale-communication'),
        (5, 'Neuromorphic & Brain-Computer Interfaces', '05-neuromorphic-brain-computer-interfaces'),
        (6, '6G & Beyond', '06-6g-beyond'),
        (7, 'Network Coding & Information-Centric Networking', '07-network-coding-information-centric'),
        (8, 'AI/ML for Networking', '08-ai-ml-for-networking'),
    ],
}

def fix_module_toc(module_dir, topics):
    readme_path = os.path.join(root, module_dir, 'README.md')
    if not os.path.exists(readme_path):
        print(f"Missing: {readme_path}")
        return
    
    with open(readme_path, 'r') as f:
        content = f.read()
    
    # Build new TOC table
    mod_num = module_dir.split('-')[0]
    toc_lines = ['## 📚 Table of Contents', '', '| # | Topic | Status | Key Concepts |', '|---|-------|--------|--------------|']
    
    for i, (num, title, dir_name) in enumerate(topics):
        topic_id = f"{mod_num}.{num}"
        link = f"{dir_name}/README.md"
        # Add a brief key concept based on title
        key_concept = title
        toc_lines.append(f"| {topic_id} | [{title}]({link}) | 📋 Planned | {key_concept} |")
    
    toc_lines.append('')
    toc_lines.append('---')
    new_toc = '\n'.join(toc_lines)
    
    # Replace the TOC section (from "## 📚 Table of Contents" to next "---")
    pattern = r'(## 📚 Table of Contents\n\n\| # \| Topic \| Status \| Key Concepts \|\n\|---.*?\n---)'
    new_content = re.sub(pattern, new_toc, content, flags=re.DOTALL)
    
    if new_content != content:
        with open(readme_path, 'w') as f:
            f.write(new_content)
        print(f"Fixed TOC: {module_dir}")
    else:
        print(f"No change needed: {module_dir}")

for module_dir, topics in module_topics.items():
    fix_module_toc(module_dir, topics)

print("All TOCs fixed!")
