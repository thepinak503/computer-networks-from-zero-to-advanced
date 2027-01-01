# File Transfer Protocols — FTP, SFTP, SCP, rsync

> **Module 08** | **Topic 06** | **Status**: 📋 Planned

---

## Navigation

[Home](../../README.md) > [Module 08](../README.md) > **File Transfer**

| Previous | Module Index | Next |
|----------|--------------|------|
| [← Email Protocols](../05-email-protocols/README.md) | [Module 08: Application Layer](../README.md) | [Remote Access →](../07-remote-access/README.md) |

---

## Related Topics

- [Remote Access](../07-remote-access/README.md) — SSH foundation for SFTP/SCP
- [Module 07: Transport Layer](../../07-transport-layer/README.md) — TCP foundations
- [Module 09: Network Security](../../09-network-security/README.md) — SSH security
- [Module 11: Network Devices](../../11-network-devices-and-infrastructure/README.md) — Device config transfer

---

## Overview

File transfer protocols enable moving files between systems. This topic covers the legacy FTP, the secure SSH-based alternatives (SFTP, SCP), and the modern synchronization tool rsync.

---

## Learning Objectives

- [ ] Explain FTP active vs passive mode and NAT traversal issues
- [ ] Compare SFTP vs SCP vs rsync capabilities
- [ ] Understand SSH subsystem architecture for SFTP
- [ ] Describe rsync algorithm (delta transfer, rolling checksum)
- [ ] Analyze security implications of each protocol
- [ ] Choose appropriate protocol for use case

---

## 1. FTP — File Transfer Protocol

### Architecture

```mermaid
graph TB
    subgraph "FTP Control Connection (Port 21)"
        Client[Client] <---> Server[Server]
    end
    
    subgraph "FTP Data Connection"
        Active[Active Mode:<br/>Server connects to Client<br/>PORT command]
        Passive[Passive Mode:<br/>Client connects to Server<br/>PASV/EPSV command]
    end
```

### Active vs Passive Mode

| Aspect | Active Mode | Passive Mode |
|--------|-------------|--------------|
| **Data Connection** | Server → Client | Client → Server |
| **Client Command** | `PORT h1,h2,h3,h4,p1,p2` | `PASV` / `EPSV` |
| **Server Response** | Connects to client IP:port | Returns IP:port to connect |
| **NAT/Firewall** | **Breaks** (server can't reach client) | **Works** (client initiates) |
| **Default** | Historical default | **Modern default** |

### FTP Commands

| Command | Purpose |
|---------|---------|
| `USER` / `PASS` | Authentication |
| `TYPE A` / `TYPE I` | ASCII / Binary mode |
| `MODE S` / `MODE B` | Stream / Block mode |
| `STRU F` / `STRU R` | File / Record structure |
| `RETR` | Retrieve (download) |
| `STOR` | Store (upload) |
| `LIST` / `NLST` | Directory listing |
| `CWD` / `PWD` | Change/print working directory |
| `MKD` / `RMD` | Make/remove directory |
| `DELE` | Delete file |
| `RNFR` / `RNTO` | Rename from/to |
| `SITE` | Site-specific commands |
| `QUIT` | Close connection |

### FTP over TLS (FTPS)

| Mode | Description |
|------|-------------|
| **Explicit FTPS** | Port 21, `AUTH TLS` / `AUTH SSL` command |
| **Implicit FTPS** | Port 990, TLS from connection start (deprecated) |

**Problem**: Firewalls can't inspect PASV/PORT commands inside TLS → need `CCC` (Clear Command Channel) or fixed passive port range.

---

## 2. SFTP — SSH File Transfer Protocol

### Architecture

```mermaid
graph TB
    Client[SFTP Client] --> SSH[SSH Transport Layer]
    SSH --> Subsystem[SFTP Subsystem]
    Subsystem --> Server[SFTP Server]
```

### Key Characteristics

| Aspect | Description |
|--------|-------------|
| **Protocol** | SSH subsystem (not FTP over SSH) |
| **Port** | 22 (same as SSH) |
| **Authentication** | SSH auth (password, key, keyboard-interactive, GSSAPI) |
| **Encryption** | Full SSH encryption (AES-GCM, ChaCha20-Poly1305) |
| **Integrity** | Built-in (HMAC) |
| **Commands** | Packet-based, not text-based |

### SFTP Packet Types

| Packet | Purpose |
|--------|---------|
| `SSH_FXP_INIT` | Version negotiation |
| `SSH_FXP_OPEN` | Open file (read/write/append) |
| `SSH_FXP_CLOSE` | Close handle |
| `SSH_FXP_READ` | Read from handle |
| `SSH_FXP_WRITE` | Write to handle |
| `SSH_FXP_LSTAT` / `FSTAT` / `STAT` | File attributes |
| `SSH_FXP_OPENDIR` / `READDIR` | Directory listing |
| `SSH_FXP_REMOVE` / `RMDIR` / `MKDIR` | File/dir operations |
| `SSH_FXP_RENAME` | Rename |
| `SSH_FXP_SYMLINK` / `READLINK` | Symlinks |
| `SSH_FXP_SETSTAT` / `FSETSTAT` | Set attributes |

### SFTP vs FTPS

| Feature | SFTP | FTPS |
|---------|------|------|
| **Port** | 22 (single) | 21 + data ports |
| **Firewall** | Easy (single port) | Hard (dynamic ports) |
| **Authentication** | SSH keys, agents | Certs, user/pass |
| **Directory Ops** | Native | Limited (MLSD) |
| **Resume** | Native | REST command |
| **Client Support** | Universal (OpenSSH) | Varies |

---

## 3. SCP — Secure Copy Protocol

### Architecture

```mermaid
sequenceDiagram
    participant Client
    participant Server
    
    Client->>Server: SSH connection
    Client->>Server: scp -t /remote/path (source) or scp -f /remote/path (dest)
    Server->>Client: OK (0 byte)
    Client->>Client: Send file metadata (mode, size, name)
    Server->>Client: OK
    Client->>Client: Stream file data
    Server->>Client: OK
    Client->>Client: Close
```

### Characteristics

| Aspect | Description |
|--------|-------------|
| **Protocol** | RCP over SSH (deprecated design) |
| **Port** | 22 |
| **Features** | Copy only (no directory ops, no resume) |
| **Wildcards** | Expanded by shell on remote side |
| **Speed** | Fast (simple streaming) |
| **Status** | **Deprecated** — use SFTP or rsync |

### SCP Limitations

- No directory listing, creation, deletion
- No resume on interrupt
- Shell injection risk with wildcards
- No file attribute preservation (timestamps, permissions)
- OpenSSH 9.0+ warns: "scp is deprecated, use sftp or rsync"

---

## 4. rsync — Remote Synchronization

### Algorithm: Rolling Checksum (Delta Transfer)

```mermaid
graph TB
    Source[Source File] --> Chunks[Fixed-size Chunks]
    Chunks --> Weak[Weak Rolling Checksum<br/>Adler-32]
    Chunks --> Strong[Strong Checksum<br/>MD5/SHA1/xxHash]
    
    Dest[Destination File] --> Search[Sliding Window]
    Search --> Match[Match Weak Checksum]
    Match --> Verify[Verify Strong Checksum]
    Verify --> MatchFound[Match: Send Reference]
    Verify --> NoMatch[No Match: Send Literal Data]
    
    Result[Delta Instructions] --> Reconstruct[Reconstruct on Receiver]
```

### Key Features

| Feature | Description |
|---------|-------------|
| **Delta Transfer** | Send only changed blocks |
| **Compression** | `-z` (zlib, zstd, lz4) |
| **Preservation** | `-a` (archive: perms, times, links, devices) |
| **Remote Shell** | `-e ssh` (default), `-e "ssh -p 2222"` |
| **Daemon Mode** | `rsync://host/module` (port 873) |
| **Filters** | `--include`, `--exclude`, `--filter` |
| **Dry Run** | `-n` / `--dry-run` |
| **Progress** | `--progress`, `--info=progress2` |
| **Partial** | `--partial` (keep partial files) |
| **Append** | `--append` / `--append-verify` |

### Common rsync Commands

```bash
# Local sync
rsync -av /source/ /dest/

# Remote push (local → remote)
rsync -avz -e ssh /source/ user@host:/dest/

# Remote pull (remote → local)
rsync -avz -e ssh user@host:/source/ /dest/

# Daemon mode (rsync://)
rsync -avz rsync://host/module/ /dest/

# Mirror (delete extraneous)
rsync -avz --delete /source/ /dest/

# Backup with hardlinks (Time Machine style)
rsync -avz --link-dest=/prev/backup /source/ /new/backup/
```

### rsync over SSH vs Daemon

| Aspect | SSH Transport | Daemon (rsync://) |
|--------|---------------|-------------------|
| **Authentication** | SSH keys/agents | Password file or none |
| **Encryption** | Full SSH | None (or stunnel) |
| **Port** | 22 | 873 |
| **Speed** | Slower (encryption) | Faster (no encryption) |
| **Use Case** | Internet, untrusted | LAN, trusted, high volume |

---

## 5. Comparison Summary

| Feature | FTP | FTPS | SFTP | SCP | rsync |
|---------|-----|------|------|-----|-------|
| **Security** | None | TLS | SSH | SSH | SSH (or none) |
| **Port(s)** | 21 + dynamic | 21/990 + dynamic | 22 | 22 | 22 (SSH) or 873 |
| **Firewall Friendly** | No | No | **Yes** | **Yes** | **Yes** (SSH) |
| **Directory Ops** | Full | Full | Full | None | Full |
| **Resume** | REST | REST | Native | No | Native |
| **Delta Sync** | No | No | No | No | **Yes** |
| **Compression** | No | No | SSH | SSH | Built-in (`-z`) |
| **Attributes** | Limited | Limited | Full | Basic | **Full** |
| **Scripting** | Text commands | Text commands | Batch/API | Simple | **Rich CLI** |
| **Status** | Legacy | Legacy | **Standard** | **Deprecated** | **Standard** |

---

## 6. Security Considerations

### FTP
- ❌ Clear text credentials
- ❌ Clear text data
- ❌ Active mode breaks NAT
- ⚠️ FTPS: Complex firewall, certificate management

### SFTP/SCP
- ✅ Encrypted authentication
- ✅ Encrypted data
- ✅ Single port (22)
- ✅ Key-based auth (no passwords)
- ✅ Integrity protection
- ⚠️ SCP: Shell injection, deprecated

### rsync
- ✅ Over SSH: Same as SFTP
- ⚠️ Daemon mode: No encryption (use stunnel/VPN)
- ✅ Verify checksums (`-c`)
- ✅ Read-only modules for backup

---

## 7. Choosing the Right Tool

```mermaid
graph TD
    Start[Need file transfer?] --> Secure{Need security?}
    Secure -->|No| FTP[FTP - only for public anonymous]
    Secure -->|Yes| Protocol{Protocol?}
    
    Protocol -->|Interactive<br/>Human use| SFTP[SFTP]
    Protocol -->|Automation<br/>Scripts| RSYNC[rsync over SSH]
    Protocol -->|Large sync<br/>Backup/Mirror| RSYNC
    Protocol -->|One-time copy<br/>Small files| SFTP or SCP
    Protocol -->|High-speed LAN<br/>Trusted network| rsync daemon
    Protocol -->|Legacy system<br/>No SSH| FTPS
```

---

## 8. Troubleshooting

```bash
# SFTP debug
sftp -v user@host

# SSH debug (underlies SFTP/SCP/rsync -e ssh)
ssh -vvv user@host

# rsync debug
rsync -avz --progress -e "ssh -vvv" /source/ user@host:/dest/

# Test FTP
ftp -v host
# Or
lftp -u user,pass host

# Check SFTP subsystem
ssh user@host "sftp -v 2>&1 | head -20"

# rsync daemon test
rsync rsync://host/
```

---

## Summary

| Use Case | Recommended |
|----------|-------------|
| **Human interactive transfer** | SFTP (FileZilla, WinSCP, `sftp` CLI) |
| **Automated scripts/backups** | `rsync -avz -e ssh` |
| **Large dataset synchronization** | `rsync -avz --delete -e ssh` |
| **High-speed LAN mirror** | `rsync` daemon (port 873) |
| **Legacy system without SSH** | FTPS (explicit TLS) |
| **Public anonymous download** | FTP (read-only) or HTTP |

**Avoid**: Plain FTP, SCP (deprecated), FTPS implicit mode.

---

## Further Reading

- [RFC 959](https://tools.ietf.org/html/rfc959) — FTP
- [RFC 4217](https://tools.ietf.org/html/rfc4217) — FTPS
- [RFC 4251-4254](https://tools.ietf.org/html/rfc4251) — SSH Protocol
- [SFTP Protocol](https://datatracker.ietf.org/doc/html/draft-ietf-secsh-filexfer-13) — SFTP v3/v6
- [rsync Algorithm](https://rsync.samba.org/tech_report/) — Tridgell's thesis
- [rsync Man Page](https://download.samba.org/pub/rsync/rsync.html)

---

## Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [← Email Protocols](../05-email-protocols/README.md) | [Module 08: Application Layer](../README.md) | [Remote Access →](../07-remote-access/README.md) |