[Home](../../README.md)
> [Module 11: Network Devices & Infrastructure](../README.md)
> Out Of Band Management

[← Previous Topic](../08-power-cooling/README.md)
[Module Index](../README.md)
[Next Topic →](../10-network-documentation/README.md)

---

> Out Of Band Management

[← Previous Topic](../08-power-cooling/README.md)
[Module Index](../README.md)
[Next Topic →](../10-network-documentation/README.md)

> Out Of Band Management

[← Previous Topic](../08-power-cooling/README.md)
[Module Index](../README.md)
[Next Topic →](../10-network-documentation/README.md)

[← Previous Topic](../08-power-cooling/README.md)
[Module Index](../README.md)
[Next Topic →](../10-network-documentation/README.md)

[← Previous Topic](../08-power-cooling/README.md)
[Module Index](../README.md)
[Next Topic →](../10-network-documentation/README.md)

[← Previous Topic](../08-power-cooling/README.md)
[Module Index](../README.md)
[Next Topic →](../10-network-documentation/README.md)

# Out-of-Band Management

> **Module 11, Topic 9** | **Status**: 📋 Planned | **Estimated Effort**: 2-3 hours

## 🎯 Learning Objectives

By the end of this topic, you will be able to:

- [ ] Explain the purpose and architecture of out-of-band (OOB) management
- [ ] Compare OOB technologies: Serial Console, IPMI, Redfish, iDRAC/iLO/IMM
- [ ] Design a dedicated management network with proper segmentation
- [ ] Implement secure remote access: jump hosts, VPN, serial-over-LAN
- [ ] Automate infrastructure management with Redfish/API
- [ ] Plan for disaster recovery: lights-out management, power control

## 🧠 Mental Model

```
┌─────────────────────────────────────────────────────────────────────┐
│                    IN-BAND vs OUT-OF-BAND                            │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  IN-BAND MANAGEMENT (Production Network)                            │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │  Admin ──► VPN ──► Firewall ──► Production Switch ──► Server │   │
│  │         Uses production interfaces (eth0, bond0)            │   │
│  │         Fails when: OS down, network down, firewall blocks  │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                      │
│  OUT-OF-BAND MANAGEMENT (Dedicated Management Network)             │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │  Admin ──► OOB Network ──► Mgmt Switch ──► BMC/iDRAC/iLO    │   │
│  │         Independent of server OS                            │   │
│  │         Works when: OS crashed, powered off, network down   │   │
│  │         Provides: Power control, KVM, virtual media, BIOS   │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
```

## 📚 Core Concepts

### 1. OOB Management Technologies

#### Serial Console (Traditional)
```
┌─────────────────────────────────────────────────────────────┐
│                    SERIAL CONSOLE                            │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Physical:                                                  │
│  • RS-232 (DB9/RJ45) to console server                     │
│  • Console server: 16-48 ports, SSH/Telnet access          │
│  • Baud rate: 9600, 19200, 38400, 57600, 115200            │
│                                                              │
│  Connection:                                                │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Admin ──► SSH ──► Console Server ──► Serial Port  │    │
│  │                              │                      │    │
│  │                              ▼                      │    │
│  │                       ┌─────────────┐               │    │
│  │                       │   Server    │               │    │
│  │                       │  (Console)  │               │    │
│  │                       └─────────────┘               │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  Pros: Universal, works at BIOS/bootloader, simple         │
│  Cons: No GUI, no virtual media, slow, cable management    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### IPMI (Intelligent Platform Management Interface)
```
┌─────────────────────────────────────────────────────────────┐
│                    IPMI ARCHITECTURE                         │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  IPMI 2.0 (Legacy but widespread)                          │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  BMC (Baseboard Management Controller)              │    │
│  │  • Separate ARM microcontroller                     │    │
│  │  • Dedicated NIC (or shared via NCSI)              │    │
│  │  • Runs independent firmware                        │    │
│  │                                                      │    │
│  │  Interfaces:                                        │    │
│  │  • IPMI over LAN (RMCP+ on UDP 623)                │    │
│  │  • IPMI over Serial (SOL - Serial over LAN)        │    │
│  │  • Local: KCS, SMIC, BT (host to BMC)              │    │
│  │                                                      │    │
│  │  Functions:                                         │    │
│  │  • Sensor monitoring (temp, voltage, fans)         │    │
│  │  • Power control (on/off/cycle/status)             │    │
│  │  • FRU (Field Replaceable Unit) inventory          │    │
│  │  • SEL (System Event Log)                          │    │
│  │  • SOL (Serial over LAN) for console               │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  Security Concerns:                                         │
│  • Default passwords, clear-text auth (IPMI 1.5)          │
• Cipher suite 0 (no encryption) in RMCP+                   │
│  • Vulnerabilities: RAKP, hash disclosure                   │
│  • Mitigation: Dedicated VLAN, firewall, disable if unused │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Redfish (Modern RESTful API)
```
┌─────────────────────────────────────────────────────────────┐
│                    REDFISH API                               │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  DMTF Standard (Successor to IPMI)                         │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • RESTful HTTP/HTTPS (JSON)                        │    │
│  │  • OData conventions                                │    │
│  │  • Schema-driven (metadata.xml)                    │    │
│  │  • Hypermedia (HATEOAS)                            │    │
│  │  • Session-based auth (Basic, Token, Cert)         │    │
│  │  • Eventing (Server-Sent Events, Webhooks)         │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  Resource Model:                                            │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  /redfish/v1/                                       │    │
│  │   ├── Systems/           # Compute nodes            │    │
│  │   ├── Chassis/           # Physical enclosures      │    │
│  │   ├── Managers/          # BMCs                     │    │
│  │   ├── Fabric/            # Network fabric           │    │
│  │   ├── Storage/           # Storage systems          │    │
│  │   ├── Registries/        # Message registries       │    │
│  │   ├── AccountService/    # User accounts            │    │
│  │   ├── SessionService/    # Sessions                 │    │
│  │   ├── EventService/      # Subscriptions            │    │
│  │   └── TelemetryService/  # Metrics                  │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  Common Operations:                                         │
│  GET    /redfish/v1/Systems/1              # System info   │
│  POST   /redfish/v1/Systems/1/Actions/     # Power actions │
│           ComputerSystem.Reset             # (On/Off/Restart)│
│  PATCH  /redfish/v1/Managers/1/            # Config BMC    │
│           NetworkProtocol/HTTPS/Port       #               │
│  GET    /redfish/v1/Chassis/1/Sensors/     # Sensor readings│
│  POST   /redfish/v1/Managers/1/            # Firmware update│
│           Actions/Manager.Update           #               │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Vendor Implementations
| Vendor | Product | IPMI | Redfish | Proprietary |
|--------|---------|------|---------|-------------|
| **Dell** | iDRAC | ✓ | ✓ | racadm, WS-MAN |
| **HPE** | iLO | ✓ | ✓ | RIBCL, RESTful |
| **Lenovo** | XClarity (IMM) | ✓ | ✓ | ASU, CLI |
| **Supermicro** | IPMI/BMC | ✓ | ✓ | IPMIView, SUM |
| **Cisco** | CIMC | ✓ | ✓ | XML API |
| **NVIDIA** | BMC (DGX) | ✓ | ✓ | Redfish only |

### 2. Management Network Design

#### Network Segmentation
```
┌─────────────────────────────────────────────────────────────┐
│              OOB MANAGEMENT NETWORK DESIGN                   │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  PHYSICAL SEPARATION (Preferred)                            │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  PRODUCTION NETWORK                    MGMT NETWORK │    │
│  │  ┌─────────────────┐                  ┌─────────────┐│    │
│  │  │ Core Switches   │                  │ Mgmt Switch ││    │
│  │  │   (Spine/Leaf)  │                  │  (Dedicated)││    │
│  │  └────────┬────────┘                  └──────┬──────┘│    │
│  │           │                                    │       │    │
│  │  ┌────────┴────────┐                  ┌────────┴────┐  │    │
│  │  │  Server NICs    │                  │  Server BMCs│  │    │
│  │  │  (eth0, eth1)   │                  │  (dedicated)│  │    │
│  │  └─────────────────┘                  └─────────────┘  │    │
│  │                                                          │    │
│  │  Zero overlap, separate hardware, separate paths       │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  LOGICAL SEPARATION (VLAN) - If Physical Not Possible      │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Shared Switch Fabric                              │    │
│  │  ┌─────────────────────────────────────────────┐   │    │
│  │  │ VLAN 100: Production Traffic                │   │    │
│  │  │ VLAN 999: Management (BMC, Switch Mgmt)    │   │    │
│  │  │                                                │   │    │
│  │  │ ACL: Mgmt VLAN → No Internet, No Production │   │    │
│  │  │ ACL: Production → No Mgmt VLAN              │   │    │
│  │  └─────────────────────────────────────────────┘   │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  MANAGEMENT NETWORK ADDRESSING:                             │
│  • RFC 1918: 10.x.x.x/8 or 172.16-31.x.x/12                │
│  • Per site: 10.<site>.<rack>.0/24                         │
│  • BMC IPs: Static or DHCP with reservations               │
│  • DNS: bmc-<hostname>.<domain>, mgmt-<device>.<domain>    │
│  • No direct Internet access                                │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Access Architecture
```
┌─────────────────────────────────────────────────────────────┐
│              OOB ACCESS ARCHITECTURE                         │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  TIER 1: DIRECT ACCESS (Emergency)                         │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Admin Laptop ──► Console Cable ──► Serial Console  │    │
│  │  Admin Laptop ──► Crash Cart (KVM) ──► Server       │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  TIER 2: JUMP HOST / BASTION                               │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Admin ──► SSH/VPN ──► Jump Host ──► Mgmt Network  │    │
│  │                          │                           │    │
│  │                          ├──► SSH to BMC (IPMI/Redfish)│
│  │                          ├──► SSH to Switch Mgmt      │
│  │                          ├──► Serial Console Server   │
│  │                          └──► Web UI (HTTPS) to BMC   │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  TIER 3: CENTRALIZED MANAGEMENT PLATFORM                    │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Admin ──► Web UI / API ──► Management Platform    │    │
│  │                              │                      │    │
│  │                              ▼                      │    │
│  │                    ┌──────────────────┐            │    │
│  │                    │ Dell OpenManage  │            │    │
│  │                    │ HPE OneView      │            │    │
│  │                    │ Lenovo XClarity  │            │    │
│  │                    │ Cisco Intersight │            │    │
│  │                    │ Redfish Aggregator            │    │
│  │                    └──────────────────┘            │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### 3. Secure Remote Access

#### Jump Host Hardening
```
┌─────────────────────────────────────────────────────────────┐
│              JUMP HOST BEST PRACTICES                        │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  NETWORK:                                                   │
│  • Separate management VLAN/subnet                          │
│  • No direct Internet access                                │
│  • Ingress: Only from admin subnets (VPN, office)          │
│  • Egress: Only to management network (BMCs, switches)     │
│  • No access to production networks                         │
│                                                              │
│  HOST:                                                      │
│  • Minimal OS (Ubuntu minimal, RHEL core, Bottlerocket)    │
│  • No user shells (only SSH proxy)                         │
│  • Immutable / read-only root filesystem                   │
│  • Automatic updates (security only)                       │
│  • Audit logging (auditd, syslog to SIEM)                  │
│                                                              │
│  SSH CONFIGURATION:                                         │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Port 2222 (non-standard)                          │    │
│  │  PermitRootLogin no                                 │    │
│  │  PasswordAuthentication no                          │    │
│  │  PubkeyAuthentication yes                           │    │
│  │  AuthorizedKeysFile .ssh/authorized_keys            │    │
│  │  AllowUsers admin@mgmt-net                         │    │
│  │  MaxAuthTries 3                                     │    │
│  │  LoginGraceTime 30                                  │    │
│  │  ClientAliveInterval 300                            │    │
│  │  ClientAliveCountMax 2                              │    │
│  │  Banner /etc/ssh/banner                             │    │
│  │  # Force jump through this host                    │    │
│  │  Match Host * exec "ssh -W %h:%p jump-host"        │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  MFA:                                                       │
│  • SSH certificates (short-lived)                           │
│  • TOTP (Google Authenticator PAM)                          │
│  • Hardware tokens (YubiKey FIDO2)                          │
│  • PAM + RADIUS/LDAP with MFA                               │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Serial-over-LAN (SOL) & Virtual KVM
```
┌─────────────────────────────────────────────────────────────┐
│              SOL & VIRTUAL KVM                               │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  SERIAL OVER LAN (IPMI SOL):                                │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  ipmitool -I lanplus -H <bmc-ip> -U <user> -P <pwd> │    │
│  │      sol activate                                   │    │
│  │                                                      │    │
│  │  # Exit: ~. (tilde + dot)                          │    │
│  │  # Configure SOL:                                  │    │
│  │  ipmitool -I lanplus -H <bmc-ip> sol set enabled true│   │
│  │  ipmitool -I lanplus -H <bmc-ip> sol set baud-rate 115200│ │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  VIRTUAL KVM (HTML5/Java):                                  │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • Access via BMC Web UI                            │    │
│  │  • HTML5 viewer (no Java plugin needed)             │    │
│  │  • Full keyboard/video/mouse                        │    │
│  │  • Works at BIOS, bootloader, OS level             │    │
│  │  • Virtual Media: Mount ISO remotely                │    │
│  │  • Session recording (audit)                        │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  REDFISH VIRTUAL MEDIA:                                     │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  # Mount ISO                                        │    │
│  │  curl -X POST -H "Content-Type: application/json"  │    │
│  │    -d '{"Image": "https://repo/os.iso",             │    │
│  │         "Inserted": true,                          │    │
│  │         "WriteProtected": true}'                   │    │
│  │    https://bmc/redfish/v1/Managers/1/              │    │
│  │    VirtualMedia/CD/Actions/VirtualMedia.InsertMedia│    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### 4. Automation with Redfish

#### Infrastructure as Code (Redfish)
```
┌─────────────────────────────────────────────────────────────┐
│              REDFISH AUTOMATION EXAMPLES                     │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  PYTHON REDFISH LIBRARY (python-redfish):                   │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  import redfish                                     │    │
│  │                                                      │    │
│  │  # Connect                                          │    │
│  │  REDFISH_OBJ = redfish.redfish_client(             │    │
│  │      base_url="https://bmc.example.com",           │    │
│  │      username="admin", password="secret",          │    │
│  │      default_prefix="/redfish/v1"                  │    │
│  │  )                                                  │    │
│  │  REDFISH_OBJ.login(auth="session")                 │    │
│  │                                                      │    │
│  │  # Get system info                                 │    │
│  │  system = REDFISH_OBJ.get("/redfish/v1/Systems/1") │    │
│  │  print(system.dict["PowerState"])                  │    │
│  │  print(system.dict["ProcessorSummary"]["Count"])   │    │
│  │                                                      │    │
│  │  # Power cycle                                     │    │
│  │  body = {"ResetType": "GracefulRestart"}           │    │
│  │  REDFISH_OBJ.post(                                 │    │
│  │      "/redfish/v1/Systems/1/Actions/              │    │
│  │       ComputerSystem.Reset", body=body)           │    │
│  │                                                      │    │
│  │  # Configure BIOS                                  │    │
│  │  bios = REDFISH_OBJ.get("/redfish/v1/Systems/1/   │    │
│  │       Bios")                                       │    │
│  │  bios_attr = bios.dict["Attributes"]               │    │
│  │  bios_attr["ProcTurboMode"] = "Enabled"            │    │
│  │  REDFISH_OBJ.patch("/redfish/v1/Systems/1/Bios",  │    │
│  │      body={"Attributes": bios_attr})               │    │
│  │                                                      │    │
│  │  REDFISH_OBJ.logout()                              │    │  │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  ANSIBLE REDFISH MODULES:                                   │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  - name: Power on server                            │    │
│  │    redfish_power:                                   │    │
│  │      category: Systems                              │    │
│  │      command: PowerOn                               │    │
│  │      baseuri: "{{ bmc_ip }}"                        │    │
│  │      username: "{{ bmc_user }}"                     │    │
│  │      password: "{{ bmc_pass }}"                     │    │
│  │                                                      │    │
│  │  - name: Set BIOS attributes                        │    │
│  │    redfish_bios:                                    │    │
│  │      category: Systems                              │    │
│  │      bios_attributes:                               │    │
│  │        ProcTurboMode: Enabled                       │    │
│  │        PowerProfile: MaxPerf                        │    │
│  │      baseuri: "{{ bmc_ip }}"                        │    │
│  │      username: "{{ bmc_user }}"                     │    │
│  │      password: "{{ bmc_pass }}"                     │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Fleet Management
```
┌─────────────────────────────────────────────────────────────┐
│              FLEET MANAGEMENT PATTERNS                       │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  INVENTORY COLLECTION:                                      │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  # Parallel Redfish queries                         │    │
│  │  for bmc in bmc_list:                               │    │
│  │      submit_task(collect_inventory, bmc)           │    │
│  │                                                      │    │
│  │  # Store in CMDB/NetBox                             │    │
│  │  # Fields: Model, Serial, BIOS ver, BMC ver,       │    │
│  │  #        CPU, Memory, Storage, NICs, Sensors      │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  FIRMWARE BASELINE:                                         │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  # Define baseline per model                        │    │
│  │  baseline = {                                       │    │
│  │      "R750": {"BIOS": "2.10.0", "iDRAC": "5.10.0",  │    │
│  │                "PERC": "25.0.0", "NIC": "12.10.0"}, │    │
│  │      "R660": {...}                                  │    │
│  │  }                                                  │    │
│  │                                                      │    │
│  │  # Check compliance                                 │    │
│  │  for server in servers:                             │    │
│  │      current = get_firmware(server)                 │    │
│  │      target = baseline[server.model]                │    │
│  │      if current != target:                          │    │
│  │          schedule_update(server, target)            │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  HEALTH MONITORING:                                         │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  # Poll Redfish TelemetryService                    │    │
│  │  # Or subscribe to EventService                     │    │
│  │                                                      │    │
│  │  Metrics:                                           │    │
│  │  • Temperature (inlet, exhaust, CPU, GPU)          │    │
│  │  • Power (consumption, PSU health, redundancy)     │    │
│  │  • Fans (speed, redundancy, fault)                 │    │
│  │  • Memory (ECC errors, health)                     │    │
│  │  • Storage (SMART, RAID status)                    │    │
│  │  • Network (link status, errors)                   │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### 5. Disaster Recovery & Lights-Out

#### Power Control Scenarios
```
┌─────────────────────────────────────────────────────────────┐
│              POWER CONTROL OPERATIONS                        │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  GRACEFUL SHUTDOWN (OS Cooperative):                        │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  1. Trigger OS shutdown via IPMI/Redfish           │    │
│  │     ipmitool -I lanplus -H <bmc> chassis power soft │    │
│  │     Redfish: POST /Systems/1/Actions/              │    │
│  │       ComputerSystem.Reset {"ResetType": "GracefulShutdown"}│
│  │  2. Wait for OS to halt (monitor PowerState)       │    │
│  │  3. Verify power off                                │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  HARD POWER CYCLE (Last Resort):                            │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  1. Power off                                       │    │
│  │     ipmitool chassis power off                      │    │
│  │     Redfish: {"ResetType": "ForceOff"}             │    │
│  │  2. Wait 10-30 seconds (capacitor drain)           │    │
│  │  3. Power on                                        │    │
│  │     ipmitool chassis power on                       │    │
│  │     Redfish: {"ResetType": "On"}                   │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  POWER CAPPING / BUDGETING:                                 │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  # Set power limit (watts)                          │    │
│  │  ipmitool raw 0x2e 0x4e 0x00 0x01 0x64 0x00  # 100W │    │
│  │  Redfish: PATCH /Chassis/1/Power/PowerControl/0    │    │
│  │    {"PowerLimit": {"LimitInWatts": 500,            │    │
│  │      "LimitException": "LogEventOnly"}}            │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Disaster Recovery Procedures
```
┌─────────────────────────────────────────────────────────────┐
│              OOB DISASTER RECOVERY                           │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  SCENARIO 1: NETWORK PARTITION                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • Production network down                          │    │
│  │  • OOB management network still accessible          │    │
│  │  • Action: Remote power cycle, check console logs   │    │
│  │  • Fix: Network config, routing, firewall           │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  SCENARIO 2: OS CRASH / KERNEL PANIC                        │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • Server unresponsive on production                │    │
│  │  • Connect via SOL: capture crash dump              │    │
│  │  • Trigger NMI: ipmitool chassis power diag         │    │
│  │  • Power cycle if needed                            │    │
│  │  • Boot into recovery mode via virtual media        │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  SCENARIO 3: BMC FAILURE                                    │
│  ┌─────────────────────────────────────────────────────┐    │
│  • BMC not responding                                   │    │
│  • Action: Cold reset BMC (power cycle server, wait)   │    │
│  • Or: Dedicated BMC reset button/pin                   │    │
│  • Last resort: Replace server (hardware failure)      │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  SCENARIO 4: DATA CENTER POWER LOSS                         │
│  ┌─────────────────────────────────────────────────────┐    │
│  • UPS on battery                                       │    │
│  • Monitor via OOB: BMC reports input power lost       │    │
• Graceful shutdown of non-critical workloads            │    │
• Preserve battery for critical systems                  │    │
• Auto-power-on when utility restored (BMC policy)       │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

## 🧪 Practical Exercises

### Lab 1: IPMI Basics
```bash
# Install ipmitool
apt-get install ipmitool  # or yum install ipmitool

# Local BMC access (from host OS)
ipmitool sensor list
ipmitool fru print
ipmitool sel list
ipmitool chassis status
ipmitool power status

# Remote BMC access
ipmitool -I lanplus -H 10.0.0.100 -U admin -P password chassis status
ipmitool -I lanplus -H 10.0.0.100 -U admin -P password sol activate

# Power operations
ipmitool -I lanplus -H <bmc> -U <user> -P <pwd> chassis power on
ipmitool -I lanplus -H <bmc> -U <user> -P <pwd> chassis power off
ipmitool -I lanplus -H <bmc> -U <user> -P <pwd> chassis power cycle
ipmitool -I lanplus -H <bmc> -U <user> -P <pwd> chassis power soft

# User management
ipmitool -I lanplus -H <bmc> -U <user> -P <pwd> user list
ipmitool -I lanplus -H <bmc> -U <user> -P <pwd> user set name 3 newuser
ipmitool -I lanplus -H <bmc> -U <user> -P <pwd> user set password 3 newpass
ipmitool -I lanplus -H <bmc> -U <user> -P <pwd> channel setaccess 1 3 link=on ipmi=on callin=on privilege=4
```

### Lab 2: Redfish Exploration
```bash
# Using curl (replace with your BMC)
BMC="https://10.0.0.100"
AUTH="-u admin:password"

# Service Root
curl -k $AUTH $BMC/redfish/v1/ | jq .

# Systems
curl -k $AUTH $BMC/redfish/v1/Systems/ | jq .
curl -k $AUTH $BMC/redfish/v1/Systems/1 | jq .

# Power Actions
curl -k $AUTH -X POST $BMC/redfish/v1/Systems/1/Actions/ComputerSystem.Reset \
  -H "Content-Type: application/json" \
  -d '{"ResetType": "GracefulRestart"}'

# Manager (BMC) Network Config
curl -k $AUTH $BMC/redfish/v1/Managers/1/NetworkProtocol/ | jq .

# Sensors (Thermal, Power, Fan)
curl -k $AUTH $BMC/redfish/v1/Chassis/1/Sensors/ | jq .

# Virtual Media
curl -k $AUTH -X POST $BMC/redfish/v1/Managers/1/VirtualMedia/CD/Actions/VirtualMedia.InsertMedia \
  -H "Content-Type: application/json" \
  -d '{"Image": "http://repo/ubuntu.iso", "Inserted": true}'
```

### Lab 3: Ansible Redfish Playbook
```yaml
- name: Configure Server Fleet via Redfish
  hosts: bmc_servers
  gather_facts: no
  vars:
    redfish_bios_settings:
      ProcTurboMode: "Enabled"
      PowerProfile: "MaxPerf"
      MemoryOperatingMode: "OptimizerMode"
      NodeInterleaving: "Enabled"
  
  tasks:
    - name: Get system inventory
      redfish_info:
        category: Systems
        baseuri: "{{ bmc_ip }}"
        username: "{{ bmc_user }}"
        password: "{{ bmc_pass }}"
      register: system_info

    - name: Set BIOS attributes
      redfish_bios:
        category: Systems
        bios_attributes: "{{ redfish_bios_settings }}"
        baseuri: "{{ bmc_ip }}"
        username: "{{ bmc_user }}"
        password: "{{ bmc_pass }}"

    - name: Ensure power on
      redfish_power:
        category: Systems
        command: PowerOn
        baseuri: "{{ bmc_ip }}"
        username: "{{ bmc_user }}"
        password: "{{ bmc_pass }}"

    - name: Configure NTP on BMC
      redfish_config:
        category: Managers
        command: ModifyManagerAttributes
        manager_attributes:
          NTPEnable: true
          NTPServers: ["ntp1.example.com", "ntp2.example.com"]
        baseuri: "{{ bmc_ip }}"
        username: "{{ bmc_user }}"
        password: "{{ bmc_pass }}"
```

### Lab 4: Management Network Verification
```bash
# Verify management network isolation
# From jump host
nmap -sS -p 22,80,443,623,4433 10.100.0.0/24  # Mgmt subnet

# Should only reach:
# - BMC ports: 623 (IPMI), 443 (HTTPS/Redfish), 22 (SSH SOL)
# - Switch mgmt: 22, 443, 830 (NETCONF), 57400 (gNMI)
# - Console servers: 22, 443

# Test no production access
ping -c 1 10.0.1.10  # Should fail (production subnet)
nc -zv 10.0.1.10 22  # Should fail

# Verify DNS
dig +short bmc-server01.mgmt.example.com
dig +short mgmt-switch01.mgmt.example.com

# Check time sync (critical for logs/certs)
chronyc sources -v  # On jump host and BMCs
```

## 🔄 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [← Power & Cooling](../08-power-cooling/README.md) | [Module 11 Overview](../README.md) | [Network Documentation →](../10-network-documentation/README.md) |

*Last Updated: 2024 | Module 11: Network Devices & Infrastructure*

<div align="center">
**[⬆ Back to Top](#out-of-band-management)** | **[📖 Module Index](../README.md)** | **[← Previous](../08-power-cooling/README.md)** | **[Next →](../10-network-documentation/README.md)**
</div>
