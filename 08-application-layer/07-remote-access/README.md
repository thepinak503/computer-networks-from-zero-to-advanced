# Remote Access — SSH, Telnet, RDP, VNC

> **Module 08** | **Topic 07** | **Status**: 📋 Planned

---

## Navigation

[Home](../../README.md) > [Module 08](../README.md) > **Remote Access**

| Previous | Module Index | Next |
|----------|--------------|------|
| [← File Transfer](../06-file-transfer/README.md) | [Module 08: Application Layer](../README.md) | [Network Time →](../08-network-time/README.md) |

---

## Related Topics

- [File Transfer](../06-file-transfer/README.md) — SFTP/SCP over SSH
- [TLS/SSL](../04-tls-ssl/README.md) — Certificate-based auth
- [Module 09: Network Security](../../09-network-security/README.md) — Hardening, VPNs
- [Module 11: Network Devices](../../11-network-devices-and-infrastructure/README.md) — Device management

---

## Overview

Remote access protocols enable administrators and users to control systems over the network. This topic covers the secure standard (SSH), legacy protocols (Telnet), and graphical remote desktop solutions (RDP, VNC).

---

## Learning Objectives

- [ ] Explain SSH protocol architecture: transport, authentication, connection
- [ ] Configure SSH key-based authentication, agent forwarding, multiplexing
- [ ] Describe SSH tunneling: local, remote, dynamic (SOCKS)
- [ ] Understand Telnet security issues and why it's obsolete
- [ ] Compare RDP vs VNC: architecture, performance, security
- [ ] Analyze remote access security best practices

---

## 1. SSH — Secure Shell

### Protocol Architecture

```mermaid
graph TB
    subgraph "SSH Protocol Stack"
        App[Applications<br/>Shell, SFTP, SCP, Port Forwarding]
        Conn[Connection Protocol<br/>RFC 4254<br/>Channels, Multiplexing]
        Auth[Authentication Protocol<br/>RFC 4252<br/>publickey, password, keyboard-interactive]
        Trans[Transport Layer Protocol<br/>RFC 4253<br/>Encryption, Integrity, Compression, Key Exchange]
        TCP[TCP Port 22]
    end
    
    App --> Conn
    Conn --> Auth
    Auth --> Trans
    Trans --> TCP
```

### SSH Connection Phases

```mermaid
sequenceDiagram
    participant Client
    participant Server
    
    Note over Client,Server: 1. Transport Layer Setup
    Client->>Server: SSH_MSG_KEXINIT (algorithms)
    Server->>Client: SSH_MSG_KEXINIT
    Client->>Server: SSH_MSG_KEX_ECDH_INIT / KEXDH_INIT
    Server->>Client: SSH_MSG_KEX_ECDH_REPLY / KEXDH_REPLY
    Note over Client,Server: Key Exchange Complete<br/>New Keys Derived
    
    Note over Client,Server: 2. Service Request
    Client->>Server: SSH_MSG_SERVICE_REQUEST (ssh-userauth)
    Server->>Client: SSH_MSG_SERVICE_ACCEPT
    
    Note over Client,Server: 3. Authentication
    Client->>Server: SSH_MSG_USERAUTH_REQUEST (none)
    Server->>Client: SSH_MSG_USERAUTH_FAILURE (methods: publickey,password)
    Client->>Server: SSH_MSG_USERAUTH_REQUEST (publickey)
    Server->>Client: SSH_MSG_USERAUTH_PK_OK
    Client->>Server: SSH_MSG_USERAUTH_REQUEST (publickey + signature)
    Server->>Client: SSH_MSG_USERAUTH_SUCCESS
    
    Note over Client,Server: 4. Connection
    Client->>Server: SSH_MSG_CHANNEL_OPEN (session)
    Server->>Client: SSH_MSG_CHANNEL_OPEN_CONFIRMATION
    Client->>Server: SSH_MSG_CHANNEL_REQUEST (pty-req, shell)
    Server->>Client: SSH_MSG_CHANNEL_SUCCESS
```

### Key Exchange Algorithms (Modern)

| Algorithm | Type | Security |
|-----------|------|----------|
| `curve25519-sha256` | ECDH | **Preferred** (fast, secure) |
| `ecdh-sha2-nistp256` | ECDH | Good |
| `diffie-hellman-group16-sha512` | DH | Good (4096-bit) |
| `diffie-hellman-group14-sha256` | DH | Acceptable (2048-bit) |

### Host Key Algorithms

| Algorithm | Key Size | Status |
|-----------|----------|--------|
| `ssh-ed25519` | 256-bit | **Preferred** |
| `ecdsa-sha2-nistp256` | 256-bit | Good |
| `rsa-sha2-512` / `rsa-sha2-256` | 2048+ | Acceptable |
| `ssh-rsa` (SHA-1) | 1024+ | **Deprecated** |

### Authentication Methods

| Method | Description | Security |
|--------|-------------|----------|
| **publickey** | Asymmetric key pair | **Best** |
| **password** | Username/password | Weak (brute-force) |
| **keyboard-interactive** | Challenge-response (TOTP, PAM) | Good with MFA |
| **gssapi-with-mic** | Kerberos/GSSAPI | Enterprise |
| **hostbased** | Host trust + user | Legacy, avoid |

### SSH Configuration (sshd_config)

```ssh
# Security hardening
Port 22
Protocol 2
PermitRootLogin no
PubkeyAuthentication yes
PasswordAuthentication no
PermitEmptyPasswords no
ChallengeResponseAuthentication no
UsePAM yes

# Key exchange
KexAlgorithms curve25519-sha256,ecdh-sha2-nistp256
HostKeyAlgorithms ssh-ed25519,ecdsa-sha2-nistp256
Ciphers chacha20-poly1305@openssh.com,aes256-gcm@openssh.com,aes128-gcm@openssh.com
MACs hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com

# Access control
AllowUsers alice bob
AllowGroups sshusers
DenyUsers *
MaxAuthTries 3
MaxSessions 5
LoginGraceTime 30
ClientAliveInterval 300
ClientAliveCountMax 2

# Logging
SyslogFacility AUTH
LogLevel VERBOSE

# SFTP
Subsystem sftp internal-sftp
```

### SSH Client Config (~/.ssh/config)

```ssh
Host *
    # Security
    HostKeyAlgorithms ssh-ed25519,ecdsa-sha2-nistp256
    PubkeyAcceptedAlgorithms ssh-ed25519,ecdsa-sha2-nistp256
    
    # Multiplexing (faster subsequent connections)
    ControlMaster auto
    ControlPath ~/.ssh/control-%r@%h:%p
    ControlPersist 10m
    
    # Keep alive
    ServerAliveInterval 60
    ServerAliveCountMax 3
    
    # Agent forwarding (use cautiously)
    ForwardAgent no

Host production-*
    User admin
    IdentityFile ~/.ssh/id_ed25519_prod
    ForwardAgent yes  # Only for trusted hosts

Host github.com
    User git
    IdentityFile ~/.ssh/id_ed25519_github
    IdentitiesOnly yes
```

---

## 2. SSH Tunneling (Port Forwarding)

### Local Forwarding (`-L`)

```bash
# Local port 8080 → remotehost:80 via SSH server
ssh -L 8080:remotehost:80 user@sshserver

# Access via http://localhost:8080
```

```mermaid
graph LR
    Client[Client<br/>localhost:8080] --> SSH[SSH Tunnel]
    SSH --> SSHServer[SSH Server]
    SSHServer --> Target[Target<br/>remotehost:80]
```

### Remote Forwarding (`-R`)

```bash
# Remote port 8080 on SSH server → localhost:3000
ssh -R 8080:localhost:3000 user@sshserver

# On SSH server: curl http://localhost:8080
```

```mermaid
graph LR
    SSHServer[SSH Server<br/>localhost:8080] --> SSH[SSH Tunnel]
    SSH --> Client[Client<br/>localhost:3000]
```

### Dynamic Forwarding (`-D`) — SOCKS Proxy

```bash
# SOCKS5 proxy on localhost:1080
ssh -D 1080 user@sshserver

# Configure browser: SOCKS5 localhost:1080
```

```mermaid
graph LR
    Browser[Browser] --> SOCKS[SOCKS5<br/>localhost:1080]
    SOCKS --> SSH[SSH Tunnel]
    SSH --> SSHServer[SSH Server]
    SSHServer --> Internet[Internet]
```

### SSH Jump Host (ProxyJump)

```bash
# Direct: ssh -J bastion user@target
# Config:
Host target
    HostName 10.0.1.50
    ProxyJump bastion
    User appuser

Host bastion
    HostName bastion.example.com
    User bastionuser
```

---

## 3. SSH Agent and Key Management

### SSH Agent

```bash
# Start agent
eval $(ssh-agent -s)

# Add key
ssh-add ~/.ssh/id_ed25519

# List keys
ssh-add -l

# Agent forwarding (allow remote host to use local agent)
ssh -A user@host  # Or ForwardAgent yes in config
```

### Key Types and Generation

```bash
# Ed25519 (recommended)
ssh-keygen -t ed25519 -C "user@host" -f ~/.ssh/id_ed25519

# ECDSA P-256
ssh-keygen -t ecdsa -b 256 -C "user@host" -f ~/.ssh/id_ecdsa

# RSA (if needed for compatibility)
ssh-keygen -t rsa -b 4096 -C "user@host" -f ~/.ssh/id_rsa
```

### Hardware Security Keys (FIDO/U2F)

```bash
# Generate resident key on YubiKey
ssh-keygen -t ed25519-sk -O resident -O verify-required

# Or non-resident (credential ID stored on host)
ssh-keygen -t ed25519-sk
```

---

## 4. Telnet — Legacy Protocol

### Why Telnet is Obsolete

| Issue | Impact |
|-------|--------|
| **Clear text** | Credentials, data visible on wire |
| **No encryption** | MITM trivial |
| **No integrity** | Data modification undetected |
| **No authentication** | Trusts network |
| **Port 23** | Well-known, scanned |

### Telnet Protocol (RFC 854)

- NVT (Network Virtual Terminal) — 7-bit ASCII
- Option negotiation: `WILL`, `WON'T`, `DO`, `DON'T`
- Options: Echo, Suppress Go Ahead, Terminal Type, Window Size, etc.

### Modern Use Cases (Only)

- Network device initial setup (before SSH configured)
- Testing TCP connectivity (`telnet host port`)
- Legacy equipment that cannot be upgraded

---

## 5. RDP — Remote Desktop Protocol

### Architecture

```mermaid
graph TB
    Client[RDP Client<br/>mstsc, FreeRDP, Remmina] --> TCP[TCP 3389]
    TCP --> Server[RDP Server<br/>Terminal Services]
    Server --> Session[Session Manager]
    Session --> Desktop[Desktop/RemoteApp]
```

### Key Features

| Feature | Description |
|---------|-------------|
| **Graphics** | Bitmap, vector, GPU acceleration (RemoteFX) |
| **Audio** | Redirection (server → client) |
| **Drive/Printer Redirection** | Local resources on remote |
| **Clipboard** | Bidirectional |
| **Smart Card** | Redirect for auth |
| **Multi-touch** | Gesture support |
| **Network Level Authentication (NLA)** | Pre-auth before session |

### RDP Security

| Version | Security |
|---------|----------|
| **RDP 4.0/5.0** | RC4, no NLA — **Vulnerable** |
| **RDP 6.0+** | SSL/TLS, NLA |
| **RDP 8.0+** | AES, UDP transport, H.264 |
| **RDP 10+** | H.265, improved compression |

### Hardening RDP

- Enable **Network Level Authentication** (NLA)
- Restrict with **RD Gateway** (HTTPS wrapper)
- Use **VPN** — never expose 3389 to internet
- Enforce **TLS 1.2+** and strong ciphers
- Limit users/groups via **Remote Desktop Users**
- Enable **Account Lockout** on failed attempts
- Monitor **Event Logs** (4624, 4625, 4778)

---

## 6. VNC — Virtual Network Computing

### Architecture (RFB Protocol)

```mermaid
graph TB
    Client[VNC Viewer] --> TCP[TCP 5900+N]
    TCP --> Server[VNC Server<br/>Xvnc, x11vnc, winvnc]
    Server --> Framebuffer[Framebuffer<br/>Screen Scraping]
```

### Key Characteristics

| Aspect | Description |
|--------|-------------|
| **Protocol** | RFB (Remote Framebuffer) — simple, stateless |
| **Port** | 5900 + display number (5900, 5901, ...) |
| **Authentication** | VNC auth (DES, weak), TLS plugins |
| **Encryption** | None (standard), TLS via VeNCrypt, SSH tunnel |
| **Performance** | Screen scraping — higher bandwidth than RDP |
| **Cross-platform** | Excellent (Linux, Windows, macOS, mobile) |

### VNC Variants

| Variant | Features |
|---------|----------|
| **TightVNC** | Tight encoding, JPEG, file transfer |
| **RealVNC** | Commercial, cloud connectivity, encryption |
| **UltraVNC** | Windows-specific, plugin architecture |
| **TigerVNC** | High-performance, TLS, PAM |
| **x11vnc** | Attach to existing X11 display |
| **WayVNC** | Wayland support |

### VNC over SSH Tunnel

```bash
# Local: ssh -L 5901:localhost:5901 user@remote
# Then connect VNC viewer to localhost:5901
```

---

## 7. RDP vs VNC Comparison

| Feature | RDP | VNC |
|---------|-----|-----|
| **Protocol** | Semantic (drawing commands) | Bitmap (framebuffer) |
| **Performance** | Better (less bandwidth) | Higher bandwidth |
| **Windows Integration** | Native | Add-on |
| **Linux Support** | FreeRDP, xrdp | Native (X11/Wayland) |
| **Multi-user** | Native (Terminal Services) | Per-display |
| **Audio Redirection** | Native | Limited |
| **Print/Drive Redirection** | Native | Limited |
| **Security** | NLA, TLS, Gateway | SSH tunnel required |
| **Mobile Clients** | Microsoft Remote Desktop | Many (VNC Viewer, etc.) |

---

## 8. Remote Access Security Best Practices

### SSH
- [ ] Disable password auth, use keys only
- [ ] Use Ed25519 keys
- [ ] Enable MFA (Google Authenticator PAM, YubiKey)
- [ ] Restrict users/groups (`AllowUsers`, `AllowGroups`)
- [ ] Disable root login
- [ ] Use non-standard port (reduces noise, not security)
- [ ] Enable fail2ban / SSHGuard
- [ ] Monitor auth logs
- [ ] Rotate host keys periodically

### RDP
- [ ] Never expose 3389 to internet
- [ ] Use RD Gateway / VPN
- [ ] Enforce NLA
- [ ] Restrict by IP (firewall)
- [ ] Use MFA (Azure MFA, Duo, etc.)
- [ ] Enable encryption (TLS 1.2+)

### VNC
- [ ] Always tunnel over SSH/VPN
- [ ] Use TLS-enabled variant (TigerVNC, RealVNC)
- [ ] Strong passwords + view-only passwords
- [ ] Restrict to localhost + SSH tunnel

### General
- [ ] **Zero Trust**: Verify every connection
- [ ] **Bastion/Jump Hosts**: Single entry point
- [ ] **Session Recording**: Audit trail
- [ ] **Just-in-Time Access**: Temporary credentials
- [ ] **Privileged Access Management (PAM)**: CyberArk, HashiCorp Boundary, Teleport

---

## Summary

| Protocol | Port | Security | Use Case |
|----------|------|----------|----------|
| **SSH** | 22 | **Excellent** | CLI admin, tunneling, file transfer |
| **Telnet** | 23 | **None** | Legacy only, testing |
| **RDP** | 3389 | Good (with NLA/TLS) | Windows GUI admin, remote work |
| **VNC** | 5900+ | Poor (needs tunnel) | Cross-platform GUI, headless Linux |

**Recommendation**: SSH for all CLI access. RDP for Windows GUI (via VPN/Gateway). VNC only over SSH tunnel for Linux GUI.

---

## Further Reading

- [RFC 4251-4254](https://tools.ietf.org/html/rfc4251) — SSH Protocol
- [RFC 854](https://tools.ietf.org/html/rfc854) — Telnet
- [MS-RDPBCGR](https://docs.microsoft.com/en-us/openspecs/windows_protocols/ms-rdpbcgr/) — RDP Specification
- [RFB Protocol](https://github.com/rfbproto/rfbproto/blob/master/rfbproto.rst) — VNC Protocol
- [Mozilla SSH Guidelines](https://infosec.mozilla.org/guidelines/openssh)
- [Teleport](https://goteleport.com/) — Modern SSH access plane

---

## Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [← File Transfer](../06-file-transfer/README.md) | [Module 08: Application Layer](../README.md) | [Network Time →](../08-network-time/README.md) |