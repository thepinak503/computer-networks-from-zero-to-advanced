# 03. Network Access Control (NAC) — 802.1X, EAP, RADIUS

> **Navigation:** [Home](../../../README.md) > [Module 09](../README.md) > **Network Access Control**

---

## 🎯 Learning Objectives

- [ ] Explain IEEE 802.1X port-based access control architecture
- [ ] Compare EAP methods (PEAP, EAP-TLS, EAP-TTLS, EAP-PWD)
- [ ] Describe RADIUS protocol and its role in NAC
- [ ] Design NAC deployment with posture assessment and guest access
- [ ] Integrate NAC with Zero Trust and cloud identity providers

---

## 🏗️ 802.1X Architecture

```mermaid
graph LR
    Supplicant[Supplicant\n(Client Device)]
    Authenticator[Authenticator\n(Switch/AP/Controller)]
    AuthServer[Authentication Server\n(RADIUS / IdP)]
    
    Supplicant <-- EAPOL --> Authenticator
    Authenticator <-- RADIUS/EAP --> AuthServer
    
    style Supplicant fill:#e3f2fd
    style Authenticator fill:#fff3e0
    style AuthServer fill:#e8f5e9
```

| Component | Role | Example |
|-----------|------|---------|
| **Supplicant** | Requests access, presents credentials | Laptop, phone, IoT device, 802.1X client |
| **Authenticator** | Enforces port state, relays EAP | Switch (wired), AP/WLC (wireless), controller |
| **Authentication Server** | Validates credentials, authorizes | RADIUS (FreeRADIUS, ISE, NPS, Aruba ClearPass) |

### Port States

| State | Description | Traffic Allowed |
|-------|-------------|-----------------|
| **Unauthorized** | Pre-authentication | EAPOL only (802.1X frames) |
| **Authorized** | Post-success | All traffic per VLAN/ACL |
| **Force-Authorized** | Bypass 802.1X | All traffic (legacy devices) |
| **Force-Unauthorized** | Permanently blocked | None |

---

## 🔐 EAP Methods — Choosing the Right One

| EAP Method | Credentials | Mutual Auth | Server Cert Required | Client Cert | Use Case |
|------------|-------------|-------------|---------------------|-------------|----------|
| **EAP-TLS** | Client + Server Cert | ✅ | ✅ | ✅ | **Highest security**, device auth, BYOD with MDM |
| **PEAP-MSCHAPv2** | Username/Password | ✅ (server) | ✅ | ❌ | Legacy AD, easy deployment |
| **EAP-TTLS-PAP/MSCHAPv2** | Username/Password | ✅ (server) | ✅ | ❌ | Legacy, non-Windows clients |
| **EAP-PWD** | Password (SAE-like) | ✅ | ❌ | ❌ | IoT, no PKI, resistant to offline dict attack |
| **EAP-SIM/AKA/AKA'** | SIM credentials | ✅ | ❌ | ❌ | Cellular offload, 5G integration |
| **EAP-FAST** | PAC (Protected Access Credential) | ✅ | ❌ | ❌ | Cisco, faster than PEAP |

> **Recommendation**: **EAP-TLS** for managed devices (certificates via MDM/SCEP). **EAP-PWD** or **EAP-TEAP** for IoT. Avoid PEAP-MSCHAPv2 where possible (vulnerable to offline dictionary attacks if server cert not validated).

### EAP-TLS Flow (Certificate-Based)

```mermaid
sequenceDiagram
    participant S as Supplicant
    participant A as Authenticator
    participant R as RADIUS Server
    
    S->>A: EAPOL-Start
    A->>S: EAP-Request/Identity
    S->>A: EAP-Response/Identity (user@realm)
    A->>R: RADIUS Access-Request (EAP payload)
    R->>A: RADIUS Access-Challenge (EAP-TLS Start)
    A->>S: EAP-Request (TLS ServerHello, Certificate, ServerKeyExchange, CertificateRequest)
    S->>A: EAP-Response (TLS ClientHello, Client Certificate, ClientKeyExchange, CertificateVerify)
    A->>R: RADIUS Access-Request (TLS payload)
    R->>A: RADIUS Access-Challenge (TLS Finished)
    A->>S: EAP-Request (TLS Finished)
    S->>A: EAP-Response (Empty)
    A->>R: RADIUS Access-Request
    R->>A: RADIUS Access-Accept (MPPE keys, VLAN, ACL)
    A->>S: EAPOL-Success + VLAN/ACL assignment
```

---

## 📡 RADIUS Protocol (RFC 2865/2866)

| Code | Packet Type | Direction |
|------|-------------|-----------|
| 1 | Access-Request | NAS → Server |
| 2 | Access-Accept | Server → NAS |
| 3 | Access-Reject | Server → NAS |
| 4 | Accounting-Request | NAS → Server |
| 5 | Accounting-Response | Server → NAS |
| 11 | Access-Challenge | Server → NAS |
| 12 | Status-Server | Either |
| 13 | Status-Client | Either |

### Key RADIUS Attributes

| Attribute | Type | Description |
|-----------|------|-------------|
| **User-Name** (1) | String | Identity (often outer identity in tunneled EAP) |
| **User-Password** (2) | String | PAP password (obfuscated with shared secret) |
| **CHAP-Password** (3) | String | CHAP challenge/response |
| **NAS-IP-Address** (4) | IPv4 | Authenticator IP |
| **NAS-Port** (5) | Integer | Physical/virtual port |
| **Service-Type** (6) | Integer | Framed, Login, Callback, etc. |
| **Framed-Protocol** (7) | Integer | PPP, SLIP, etc. |
| **Framed-IP-Address** (8) | IPv4 | Assigned IP |
| **Filter-ID** (11) | String | ACL name to apply |
| **Reply-Message** (18) | String | Human-readable message |
| **State** (24) | String | Server state for challenge/response |
| **Class** (25) | String | Sent back in accounting |
| **Vendor-Specific** (26) | VSA | Cisco AV-pair, Microsoft, Aruba, etc. |
| **Session-Timeout** (27) | Integer | Max session seconds |
| **Termination-Action** (29) | Integer | Default/RADIUS-Request |
| **Called-Station-ID** (30) | String | AP MAC (BSSID) |
| **Calling-Station-ID** (31) | String | Client MAC |
| **EAP-Message** (79) | Octets | Encapsulated EAP |
| **Message-Authenticator** (80) | Octets | HMAC-MD5 over packet (required for EAP) |

### RADIUS VSAs (Vendor-Specific Attributes) — Common Examples

| Vendor | VSA | Purpose |
|--------|-----|---------|
| **Cisco** | `cisco-av-pair` | `ip:subnet-mask=255.255.255.0`, `ip:dacl=ACL_NAME` |
| **Microsoft** | `MS-Tunnel-Type` | VLAN ID, tunnel attributes |
| **Aruba** | `Aruba-User-Role` | Role-based enforcement |
| **IETF** | `Tunnel-Private-Group-ID` (81) | **Standard VLAN assignment** |

---

## 🏥 Posture Assessment & Compliance

```mermaid
graph TD
    Client[Client Connects]
    Client --> NAC[802.1X Auth]
    NAC --> Posture[Posture Agent Check]
    
    Posture --> Checks{Checks}
    Checks --> OS[OS Version / Patch Level]
    Checks --> AV[Antivirus / EDR Running]
    Checks --> FW[Host Firewall Enabled]
    Checks --> Disk[Disk Encryption]
    Checks --> Cert[Device Certificate Valid]
    Checks --> App[Approved Apps Only]
    
    Checks --> Result{Compliant?}
    Result -->|Yes| Full[Full Access VLAN]
    Result -->|Partial| Quarantine[Quarantine VLAN\nRemediation Server]
    Result -->|No| Guest[Guest VLAN\nInternet Only]
    
    Quarantine --> Rem[Remediation Portal\nUpdates, AV Install]
    Rem --> Recheck[Re-check Posture]
    Recheck --> Result
    
    style Full fill:#c8e6c9
    style Quarantine fill:#fff3e0
    style Guest fill:#ffcdd2
```

| Posture Check | Tool/Method | Remediation |
|---------------|-------------|-------------|
| OS Patch Level | WMI, OVAL, MDM API | WSUS/Intune/Jamf deploy |
| AV/EDR Running | WMI, registry, agent API | Install/update agent |
| Host Firewall | WMI, netsh, PowerShell | Enable via policy |
| Disk Encryption | BitLocker/FileVault status | Enable encryption |
| Certificate Validity | PKI/SCEP/AD CS | Renew via SCEP/EST |
| Forbidden Apps | Software inventory | Uninstall via MDM |

---

## 👥 Guest & BYOD Access

| Access Type | Authentication | Authorization | Typical VLAN |
|-------------|----------------|---------------|--------------|
| **Corporate Device** | EAP-TLS (cert) | Full access + posture | Corporate VLAN |
| **BYOD (MDM)** | EAP-TLS / PEAP | Conditional (posture) | BYOD VLAN |
| **Guest (Sponsored)** | Captive portal + SMS/email | Internet only | Guest VLAN |
| **Guest (Self-Reg)** | Captive portal + click-through | Internet only, rate-limited | Guest VLAN |
| **IoT/Headless** | MAB (MAC Auth Bypass) | Profile-based (no 802.1X) | IoT VLAN |
| **Printer/VoIP** | MAB or 802.1X | Profile-based | Device VLAN |

### MAB (MAC Authentication Bypass)

```mermaid
sequenceDiagram
    participant Device
    participant Switch
    participant RADIUS
    
    Device->>Switch: Connects (no 802.1X supplicant)
    Switch->>Switch: Wait timeout (typically 30-90s)
    Switch->>RADIUS: Access-Request (User-Name=MAC, Calling-Station-ID=MAC)
    RADIUS->>RADIUS: Lookup MAC in endpoint DB
    alt Known Device
        RADIUS->>Switch: Access-Accept (VLAN, ACL, Profile)
    else Unknown Device
        RADIUS->>Switch: Access-Reject or Guest VLAN
    end
```

> **MAB Security**: Weak (MAC spoofing). Always combine with profiling, static IP assignment, and dedicated VLANs with strict ACLs.

---

## ☁️ Cloud & Zero Trust Integration

| Integration | Protocol | Use Case |
|-------------|----------|----------|
| **Azure AD / Entra ID** | RADIUS (NPS extension), SAML/OIDC | Cloud identity for 802.1X |
| **Okta / Ping / ForgeRock** | RADIUS, LDAP, SCIM | IdP as RADIUS backend |
| **Google Workspace** | RADIUS (via LDAP), SAML | Chromebook/device auth |
| **SCEP/EST** | HTTPS | Certificate enrollment for EAP-TLS |
| **MDM (Intune, Jamf, VMware)** | MDM API, SCEP | Push certs, posture data |
| **Zero Trust (Zscaler, Netskope, Cloudflare)** | SAML/OIDC, RADIUS | Identity-aware proxy, replace VPN |

---

## ✅ Self-Check Questions

1. **Recall**: What are the three roles in 802.1X? Which device acts as the Authenticator in a wireless network?
2. **Compare**: EAP-TLS vs PEAP-MSCHAPv2 — which provides stronger security? Why?
3. **Explain**: Why is Message-Authenticator (RADIUS attribute 80) required for EAP?
4. **Apply**: A VoIP phone doesn't support 802.1X. How do you securely onboard it?
5. **Design**: You need NAC for 5,000 endpoints with BYOD, IoT, and guest access. Sketch the VLAN/ACL/RADIUS design.
6. **Troubleshoot**: 802.1X authentication succeeds but the client gets no IP. What RADIUS attributes should you check?

---

## 🔗 Related Topics & Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Cryptography Foundations](../02-cryptography-foundations/README.md) | 09 | **Previous topic** — EAP-TLS uses certificates/PKI |
| [Zero Trust Architecture](../07-zero-trust-architecture/README.md) | 09 | NAC as network-layer enforcement point |
| [Wi-Fi Security](../../10-wireless-and-mobile-networks/03-wi-fi-security/README.md) | 10 | 802.1X over Wi-Fi (WPA2/3-Enterprise) |
| [Cloud IAM](../../14-virtualization-and-cloud-networking/07-cloud-networking/README.md) | 14 | Cloud identity providers as RADIUS backend |
| [VPNs](../06-vpns/README.md) | 09 | 802.1X for VPN client auth (EAP) |
| [Device Profiling](../../11-network-devices-and-infrastructure/README.md) | 11 | MAB + profiling for headless devices |
| [RADIUS/DIAMETER](../../08-application-layer/README.md) | 08 | AAA protocol details |

---

## 📖 Key References

| Reference | Link |
|-----------|------|
| IEEE 802.1X-2020 | [Port-Based NAC](https://standards.ieee.org/ieee/802.1x/) |
| RFC 3748 / RFC 5247 | [EAP / EAP-PSK](https://www.rfc-editor.org/rfc/rfc3748) |
| RFC 2865 / 2866 | [RADIUS Auth/Accounting](https://www.rfc-editor.org/rfc/rfc2865) |
| RFC 3579 | [RADIUS Support for EAP](https://www.rfc-editor.org/rfc/rfc3579) |
| RFC 5281 | [EAP-TTLS](https://www.rfc-editor.org/rfc/rfc5281) |
| RFC 5931 | [EAP-PWD](https://www.rfc-editor.org/rfc/rfc5931) |
| NIST SP 800-114 | [Enterprise Wireless Security](https://csrc.nist.gov/publications/detail/sp/800-114/final) |

---

## 🧭 Navigation

| Previous | Next |
|----------|------|
| [02. Cryptography Foundations](../02-cryptography-foundations/README.md) | [04. Firewall Technologies](../04-firewall-technologies/README.md) |