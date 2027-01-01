# Directory Services — LDAP, Active Directory

> **Module 08** | **Topic 10** | **Status**: 📋 Planned

---

## Navigation

[Home](../../README.md) > [Module 08](../README.md) > **Directory Services**

| Previous | Module Index | Next |
|----------|--------------|------|
| [← Network Management](../09-network-management/README.md) | [Module 08: Application Layer](../README.md) | [Streaming & Real-Time →](../11-streaming-realtime/README.md) |

---

## Related Topics

- [Network Management](../09-network-management/README.md) — LDAP for device auth
- [Module 09: Network Security](../../09-network-security/README.md) — Authentication, Kerberos
- [Remote Access](../07-remote-access/README.md) — SSH/LDAP integration
- [Module 11: Network Devices](../../11-network-devices-and-infrastructure/README.md) — Device authentication

---

## Overview

Directory services provide centralized identity and access management. LDAP (Lightweight Directory Access Protocol) is the standard protocol, with Microsoft Active Directory being the dominant enterprise implementation. This topic covers LDAP fundamentals, AD architecture, and modern identity patterns.

---

## Learning Objectives

- [ ] Explain LDAP architecture: DIT, entries, attributes, objectClasses
- [ ] Describe LDAP operations: bind, search, modify, add, delete
- [ ] Understand Active Directory: domains, forests, trusts, GPOs
- [ ] Explain Kerberos integration with AD
- [ ] Describe LDAP security: SASL, TLS, ACLs
- [ ] Analyze modern identity: SCIM, OIDC, Entra ID (Azure AD)

---

## 1. LDAP — Lightweight Directory Access Protocol

### Directory Information Tree (DIT)

```mermaid
graph TB
    Root[Root] --> DC[dc=example,dc=com]
    DC --> OU1[ou=People]
    DC --> OU2[ou=Groups]
    DC --> OU3[ou=Servers]
    DC --> OU4[ou=Applications]
    
    OU1 --> UID1[uid=alice]
    OU1 --> UID2[uid=bob]
    UID1 --> CN1[cn=Alice Smith]
    UID2 --> CN2[cn=Bob Jones]
    
    OU2 --> CN3[cn=admins]
    OU2 --> CN4[cn=developers]
    CN3 --> Member1[member: uid=alice]
    CN4 --> Member2[member: uid=bob]
```

### Entry Structure

```
dn: uid=alice,ou=People,dc=example,dc=com
objectClass: top
objectClass: person
objectClass: organizationalPerson
objectClass: inetOrgPerson
uid: alice
cn: Alice Smith
sn: Smith
givenName: Alice
mail: alice@example.com
telephoneNumber: +1 555 123 4567
userPassword: {SSHA}xxxxxxxx
```

### Key Concepts

| Concept | Description |
|---------|-------------|
| **DN** | Distinguished Name — unique path (like absolute file path) |
| **RDN** | Relative DN — leftmost component (`uid=alice`) |
| **Entry** | Collection of attributes (like a record) |
| **Attribute** | Key-value pair (`mail: alice@example.com`) |
| **ObjectClass** | Schema definition — required/allowed attributes |
| **Schema** | Defines objectClasses, attributes, syntax, matching rules |

### LDAP Operations

| Operation | Description |
|-----------|-------------|
| **Bind** | Authenticate (simple, SASL) |
| **Unbind** | Close connection |
| **Search** | Query with base DN, scope, filter, attributes |
| **Compare** | Check if attribute value matches |
| **Add** | Create new entry |
| **Delete** | Remove entry |
| **Modify** | Change attributes (add, delete, replace) |
| **ModifyDN** | Rename/move entry |
| **Extended** | Custom operations (StartTLS, Password Modify) |
| **Abandon** | Cancel previous request |

### Search Parameters

```ldap
# Base DN
ou=People,dc=example,dc=com

# Scope
# base     - only base object
# onelevel - immediate children
# sub      - entire subtree (default)

# Filter
(uid=alice)
(&(objectClass=person)(|(cn=Alice*)(sn=Smith)))
(|(memberOf=cn=admins,ou=Groups,dc=example,dc=com)(memberOf=cn=devops,...))

# Attributes
cn mail telephoneNumber
# Or: 1.1 (no attributes - existence check)
```

### LDAP URLs

```
ldap://host:389/dc=example,dc=com??sub?(objectClass=person)
ldaps://host:636/ou=People,dc=example,dc=com?cn,mail?sub?(uid=alice)
```

---

## 2. LDAP Security

### Transport Security

| Method | Port | Description |
|--------|------|-------------|
| **LDAP** | 389 | Clear text (with StartTLS) |
| **StartTLS** | 389 | Upgrade to TLS on same port |
| **LDAPS** | 636 | TLS from start (deprecated but used) |

### Authentication (Bind)

```mermaid
graph TB
    Simple[Simple Bind<br/>DN + Password] --> Clear[Clear Text<br/>Requires TLS]
    SASL[SASL Bind<br/>Mechanism + Credentials] --> Mechanisms
    
    Mechanisms --> EXTERNAL[EXTERNAL<br/>Client Cert]
    Mechanisms --> DIGEST[DIGEST-MD5<br/>Challenge-Response]
    Mechanisms --> GSSAPI[GSSAPI<br/>Kerberos]
    Mechanisms --> SCRAM[SCRAM-SHA-256<br/>Salted Challenge]
```

### Access Control (ACLs)

```
# OpenLDAP ACL syntax
access to attrs=userPassword
  by self write
  by anonymous auth
  by * none

access to dn.subtree="ou=People,dc=example,dc=com"
  by dn.exact="cn=admin,dc=example,dc=com" write
  by group.exact="cn=hr,ou=Groups,dc=example,dc=com" read
  by users read
  by * none
```

---

## 3. Active Directory — Microsoft's LDAP Directory

### AD Architecture

```mermaid
graph TB
    Forest[Forest] --> Domain1[Domain A<br/>corp.example.com]
    Forest --> Domain2[Domain B<br/>eu.example.com]
    Forest --> Domain3[Domain C<br/>asia.example.com]
    
    Domain1 --> OU1[OU: Users]
    Domain1 --> OU2[OU: Computers]
    Domain1 --> OU3[OU: Servers]
    Domain1 --> OU4[OU: Groups]
    
    OU1 --> User1[User: alice]
    OU2 --> Comp1[Computer: DESKTOP-001]
    OU3 --> Srv1[Server: DC01]
    OU4 --> Group1[Group: Domain Admins]
```

### AD Partitions (Naming Contexts)

| Partition | DN | Purpose | Replication |
|-----------|-----|---------|-------------|
| **Domain** | `dc=corp,dc=example,dc=com` | Users, computers, groups | All DCs in domain |
| **Configuration** | `cn=Configuration,dc=...` | Sites, services, partitions | All DCs in forest |
| **Schema** | `cn=Schema,cn=Configuration,dc=...` | Object/attribute definitions | All DCs in forest |
| **Domain DNS** | `dc=DomainDnsZones,dc=...` | DNS records (AD-integrated) | All DCs in domain |
| **Forest DNS** | `dc=ForestDnsZones,dc=...` | DNS records (forest-wide) | All DCs in forest |

### Key AD Objects

| Object | ObjectClass | Key Attributes |
|--------|-------------|----------------|
| **User** | `user` | `sAMAccountName`, `userPrincipalName`, `unicodePwd`, `memberOf` |
| **Computer** | `computer` | `dNSHostName`, `servicePrincipalName`, `operatingSystem` |
| **Group** | `group` | `groupType` (security/distribution, scope), `member` |
| **OU** | `organizationalUnit` | `ou`, `gpLink` (GPO) |
| **GPO** | `groupPolicyContainer` | `displayName`, `gPCFileSysPath` |
| **Site** | `site` | `siteObject`, `subnet` links |
| **Subnet** | `subnet` | `siteObject`, `networkAddress` |

### AD Replication

```mermaid
graph TB
    DC1[DC01] <--> DC2[DC02]
    DC1 <--> DC3[DC03]
    DC2 <--> DC3
    
    KCC[KCC<br/>Knowledge Consistency Checker] --> Topology[Topology Generation]
    Topology --> Connections[Replication Connections]
    
    RPC[RPC over IP] --> DC1
    RPC --> DC2
    SMTP[SMTP] --> DC3[Inter-site]
    
    Compression[Compression] --> RPC
    ChangeNotify[Change Notification] --> IntraSite
    Schedule[Schedule] --> InterSite
```

### AD Trusts

| Trust Type | Direction | Transitive | Use Case |
|------------|-----------|------------|----------|
| **Parent-Child** | Two-way | Yes | Domain tree |
| **Tree-Root** | Two-way | Yes | Forest root |
| **External** | One/Two-way | No | Different forest (legacy) |
| **Forest** | One/Two-way | Yes | Forest-to-forest |
| **Realm** | One/Two-way | Config | Kerberos realm (Unix) |

---

## 4. Kerberos in Active Directory

### Integration

- AD domain controller = Kerberos KDC (Key Distribution Center)
- User password = Kerberos long-term key
- SPN (Service Principal Name) maps service → account

### Authentication Flow

```mermaid
sequenceDiagram
    participant User
    participant Client
    participant KDC[KDC (DC)]
    participant Service
    
    User->>Client: Password
    Client->>KDC: AS-REQ (username + pre-auth timestamp encrypted with hash)
    KDC->>Client: AS-REP (TGT encrypted with user key, session key)
    
    Client->>KDC: TGS-REQ (TGT + SPN of service)
    KDC->>Client: TGS-REP (Service Ticket encrypted with service key, session key)
    
    Client->>Service: AP-REQ (Service Ticket + Authenticator)
    Service->>Client: AP-REP (Mutual auth)
```

### Key AD Kerberos Attributes

| Attribute | Purpose |
|-----------|---------|
| `userPrincipalName` | `user@REALM` (Kerberos principal) |
| `servicePrincipalName` | `HTTP/web.example.com`, `MSSQL/sql.example.com` |
| `msDS-KeyVersionNumber` | Key version for password changes |
| `msDS-SupportedEncryptionTypes` | AES, RC4, DES (disable weak) |

---

## 5. Group Policy (GPO)

### GPO Processing Order (LSDOU)

```mermaid
graph TB
    Local[Local GPO] --> Site[Site GPO]
    Site --> Domain[Domain GPO]
    Domain --> OU[OU GPO]
    OU --> ChildOU[Child OU GPO]
    ChildOU --> Result[Resultant Set of Policy]
```

### GPO Components

| Component | Path | Description |
|-----------|------|-------------|
| **GPT** | `SYSVOL\Policies\{GUID}` | Files (registry, scripts, templates) |
| **GPC** | AD `groupPolicyContainer` | Metadata, version, links |
| **SYSVOL** | Replicated folder | Shared across DCs |

---

## 6. Modern Identity Protocols

### SCIM — System for Cross-domain Identity Management (RFC 7644)

```http
# Create user
POST /scim/v2/Users
{
  "schemas": ["urn:ietf:params:scim:schemas:core:2.0:User"],
  "userName": "alice",
  "name": {"givenName": "Alice", "familyName": "Smith"},
  "emails": [{"value": "alice@example.com", "primary": true}]
}

# List users
GET /scim/v2/Users?filter=userName eq "alice"
```

### OIDC / OAuth 2.0

- **OpenID Connect**: Identity layer on OAuth 2.0
- **ID Token**: JWT with user claims
- **UserInfo Endpoint**: Additional claims
- **Discovery**: `/.well-known/openid-configuration`

### Microsoft Entra ID (Azure AD)

| Feature | AD On-Premises | Entra ID |
|---------|----------------|----------|
| **Protocol** | LDAP, Kerberos | OAuth 2.0, OIDC, SAML, SCIM |
| **Structure** | Domains, OUs, Forests | Tenants, Administrative Units |
| **Auth** | NTLM, Kerberos | FIDO2, Passwordless, MFA |
| **Management** | GPMC, RSAT | Portal, Graph API, PowerShell |
| **Hybrid** | AD Connect sync | Cloud-first, writeback |

---

## 7. LDAP vs Active Directory

| Feature | LDAP (OpenLDAP, 389DS) | Active Directory |
|---------|------------------------|------------------|
| **Protocol** | LDAPv3 | LDAPv3 + Kerberos + RPC |
| **Schema** | Standard (RFC 4512) | Extended (many proprietary) |
| **Replication** | Multi-master (syncrepl) | Multi-master (KCC) |
| **GPO** | No | Yes |
| **Kerberos** | External (MIT/Heimdal) | Integrated (KDC) |
| **DNS** | External | Integrated (AD-integrated zones) |
| **Trusts** | Manual | Automatic (forest) |
| **Management** | CLI, web UIs | ADUC, GPMC, RSAT, PowerShell |
| **Cloud** | Self-hosted | Entra ID (cloud-native) |

---

## 8. Common Tasks

### LDAP Search (OpenLDAP)

```bash
# Anonymous search
ldapsearch -x -H ldap://ldap.example.com -b "dc=example,dc=com" "(uid=alice)"

# Authenticated search
ldapsearch -x -H ldap://ldap.example.com -D "cn=admin,dc=example,dc=com" -W \
  -b "ou=People,dc=example,dc=com" "(objectClass=person)" cn mail

# With StartTLS
ldapsearch -x -H ldap://ldap.example.com -ZZ -b "dc=example,dc=com" ...
```

### Active Directory PowerShell

```powershell
# Get user
Get-ADUser -Identity alice -Properties *

# Find users in group
Get-ADGroupMember -Identity "Domain Admins" -Recursive

# Create user
New-ADUser -Name "Alice Smith" -GivenName Alice -Surname Smith `
  -SamAccountName alice -UserPrincipalName alice@corp.example.com `
  -Path "OU=Users,DC=corp,DC=example,DC=com" -Enabled $true `
  -AccountPassword (ConvertTo-SecureString "Pass123!" -AsPlainText -Force)

# Link GPO
New-GPLink -Name "Workstation Policy" -Target "OU=Workstations,DC=corp,DC=example,DC=com"
```

---

## Summary

| Component | Purpose | Key Protocols |
|-----------|---------|---------------|
| **LDAP** | Directory access | LDAPv3, StartTLS, SASL |
| **Active Directory** | Enterprise identity | LDAP, Kerberos, RPC, DNS |
| **Kerberos** | Ticket-based auth | AS/TGS/AP exchanges |
| **GPO** | Policy management | SMB, RPC, WMI |
| **Modern Identity** | Cloud, SaaS | SCIM, OIDC, SAML |

---

## Further Reading

- [RFC 4510-4519](https://tools.ietf.org/html/rfc4510) — LDAPv3
- [RFC 4523](https://tools.ietf.org/html/rfc4523) — LDAP Schema
- [MS-ADTS](https://docs.microsoft.com/en-us/openspecs/windows_protocols/ms-adts/) — AD Technical Specification
- [MS-KILE](https://docs.microsoft.com/en-us/openspecs/windows_protocols/ms-kile/) — Kerberos Extensions
- [OpenLDAP Admin Guide](https://www.openldap.org/doc/admin24/)
- [Active Directory Documentation](https://docs.microsoft.com/en-us/windows-server/identity/ad-ds/)
- [SCIM 2.0](https://tools.ietf.org/html/rfc7644)

---

## Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [← Network Management](../09-network-management/README.md) | [Module 08: Application Layer](../README.md) | [Streaming & Real-Time →](../11-streaming-realtime/README.md) |