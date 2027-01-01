# Email Protocols — SMTP, IMAP, POP3

> **Module 08** | **Topic 05** | **Status**: 📋 Planned

---

## Navigation

[Home](../../README.md) > [Module 08](../README.md) > **Email Protocols**

| Previous | Module Index | Next |
|----------|--------------|------|
| [← TLS/SSL](../04-tls-ssl/README.md) | [Module 08: Application Layer](../README.md) | [File Transfer →](../06-file-transfer/README.md) |

---

## Related Topics

- [TLS/SSL](../04-tls-ssl/README.md) — STARTTLS, implicit TLS for email
- [DNS](../02-dns/README.md) — MX records, SPF/DKIM/DMARC in TXT records
- [Module 09: Network Security](../../09-network-security/README.md) — DKIM, SPF, DMARC, encryption
- [Module 07: Transport Layer](../../07-transport-layer/README.md) — TCP foundations

---

## Overview

Email is one of the oldest and most widely used internet applications. It relies on a suite of protocols for submission (SMTP), retrieval (IMAP/POP3), and message formatting (MIME), with modern authentication layered on top (DKIM, SPF, DMARC).

---

## Learning Objectives

- [ ] Explain SMTP flow: submission, relay, delivery, DSN
- [ ] Compare IMAP vs POP3 for mail retrieval
- [ ] Understand MIME structure: multipart, encodings, content types
- [ ] Describe email authentication: SPF, DKIM, DMARC, ARC
- [ ] Analyze security: STARTTLS, DANE, MTA-STS, end-to-end encryption
- [ ] Troubleshoot common delivery issues

---

## 1. Email Architecture

```mermaid
graph TB
    subgraph "Sender Side"
        MUA1[MUA<br/>Mail User Agent] --> MSA[MSA<br/>Mail Submission Agent<br/>Port 587]
    end
    
    subgraph "Internet"
        MSA --> MTA1[MTA 1<br/>Mail Transfer Agent<br/>Port 25]
        MTA1 --> MTA2[MTA 2]
        MTA2 --> MTA3[MTA 3]
    end
    
    subgraph "Recipient Side"
        MTA3 --> MDA[MDA<br/>Mail Delivery Agent]
        MDA --> Mailbox[(Mailbox)]
        Mailbox --> IMAP[IMAP Server<br/>Port 993/143]
        Mailbox --> POP3[POP3 Server<br/>Port 995/110]
        IMAP --> MUA2[MUA<br/>Recipient]
        POP3 --> MUA2
    end
```

### Key Roles

| Role | Description | Protocols |
|------|-------------|-----------|
| **MUA** | User agent (Outlook, Thunderbird, Gmail web) | SMTP, IMAP, POP3 |
| **MSA** | Submission agent (auth, policy) | SMTP (587) |
| **MTA** | Transfer agent (relay, routing) | SMTP (25) |
| **MDA** | Delivery agent (local delivery, filtering) | LMTP, custom |
| **Mailbox** | Storage (Maildir, mbox, database) | IMAP, POP3 |

---

## 2. SMTP — Simple Mail Transfer Protocol

### Ports and Modes

| Port | Mode | Use Case |
|------|------|----------|
| **25** | MTA-to-MTA | Relay, no auth traditionally |
| **587** | **Submission** | MUA → MSA, **requires auth**, STARTTLS |
| **465** | **Implicit TLS** | MUA → MSA, TLS from start (legacy but still used) |
| **2525** | Alternative | When 587 blocked |

### SMTP Session (Submission)

```mermaid
sequenceDiagram
    participant Client
    participant Server
    
    Client->>Server: TCP Connect (port 587)
    Server->>Client: 220 smtp.example.com ESMTP
    Client->>Server: EHLO client.example.com
    Server->>Client: 250-PIPELINING<br/>250-SIZE 35882577<br/>250-STARTTLS<br/>250-AUTH PLAIN LOGIN XOAUTH2
    Client->>Server: STARTTLS
    Server->>Client: 220 Ready
    Note over Client,Server: TLS Handshake
    Client->>Server: EHLO client.example.com
    Server->>Client: 250-AUTH PLAIN LOGIN XOAUTH2
    Client->>Server: AUTH PLAIN <base64>
    Server->>Client: 235 Authentication successful
    Client->>Server: MAIL FROM:<sender@example.com>
    Server->>Client: 250 OK
    Client->>Server: RCPT TO:<recipient@example.org>
    Server->>Client: 250 OK
    Client->>Server: DATA
    Server->>Client: 354 End data with <CR><LF>.<CR><LF>
    Client->>Server: Headers + Body + <CR><LF>.<CR><LF>
    Server->>Client: 250 Queued as ABC123
    Client->>Server: QUIT
    Server->>Client: 221 Bye
```

### Key SMTP Commands

| Command | Purpose |
|---------|---------|
| `HELO` / `EHLO` | Identify client, request extensions |
| `MAIL FROM` | Envelope sender (return path) |
| `RCPT TO` | Envelope recipient (can repeat) |
| `DATA` | Message content (headers + body) |
| `RSET` | Reset transaction |
| `VRFY` / `EXPN` | Verify address / expand list (often disabled) |
| `STARTTLS` | Upgrade to TLS |
| `AUTH` | Authentication |
| `QUIT` | Close connection |

### Extended SMTP (ESMTP) Features

| Extension | Keyword | Purpose |
|-----------|---------|---------|
| **PIPELINING** | `PIPELINING` | Send multiple commands without waiting |
| **SIZE** | `SIZE` | Declare message size limit |
| **STARTTLS** | `STARTTLS` | TLS upgrade |
| **AUTH** | `AUTH` | Authentication mechanisms |
| **DSN** | `DSN` | Delivery Status Notifications |
| **8BITMIME** | `8BITMIME` | 8-bit content without encoding |
| **SMTPUTF8** | `SMTPUTF8` | Unicode in addresses |
| **REQUIRETLS** | `REQUIRETLS` | Mandate TLS |

---

## 3. MIME — Multipurpose Internet Mail Extensions

### Message Structure

```
From: sender@example.com
To: recipient@example.org
Subject: Test
Date: Mon, 15 Jan 2024 10:00:00 +0000
Message-ID: <abc123@example.com>
MIME-Version: 1.0
Content-Type: multipart/mixed; boundary="boundary123"

--boundary123
Content-Type: text/plain; charset=utf-8

Hello world (plain text)

--boundary123
Content-Type: text/html; charset=utf-8

<p>Hello world <strong>(HTML)</strong></p>

--boundary123
Content-Type: application/pdf; name="doc.pdf"
Content-Transfer-Encoding: base64
Content-Disposition: attachment; filename="doc.pdf"

JVBERi0xLjQKJcfs...

--boundary123--
```

### Common Content Types

| Type | Use Case |
|------|----------|
| `text/plain` | Plain text body |
| `text/html` | HTML body |
| `multipart/alternative` | Alternative representations (text + HTML) |
| `multipart/mixed` | Mixed content with attachments |
| `multipart/related` | Related parts (HTML + inline images) |
| `multipart/signed` | Signed message (S/MIME, PGP) |
| `multipart/encrypted` | Encrypted message |
| `message/rfc822` | Forwarded message |

### Transfer Encodings

| Encoding | Description | Use Case |
|----------|-------------|----------|
| `7bit` | ASCII only, lines < 998 chars | Plain ASCII |
| `8bit` | 8-bit, lines < 998 chars | 8BITMIME |
| `binary` | 8-bit, no line limit | Binary attachments |
| `quoted-printable` | Mostly ASCII, =XX for non-ASCII | Text with few non-ASCII |
| `base64` | Binary → ASCII, 33% overhead | Attachments, binary |

---

## 4. IMAP vs POP3

### IMAP (Internet Message Access Protocol) — Port 993 (TLS) / 143 (STARTTLS)

| Feature | Description |
|---------|-------------|
| **Server-side storage** | Messages stay on server |
| **Folder hierarchy** | Multiple mailboxes, nested folders |
| **Flags** | \Seen, \Answered, \Flagged, \Deleted, \Draft |
| **Search** | Server-side SEARCH command |
| **Partial fetch** | Fetch headers only, body parts |
| **IDLE** | Real-time push notifications |
| **Multiple clients** | Sync across devices |

### POP3 (Post Office Protocol v3) — Port 995 (TLS) / 110 (STARTTLS)

| Feature | Description |
|---------|-------------|
| **Download and delete** | Default: retrieve and remove from server |
| **Single mailbox** | INBOX only |
| **No server search** | Client downloads all |
| **Simple** | Minimal command set |
| **Offline-friendly** | Local copy only |

### Comparison

| Aspect | IMAP | POP3 |
|--------|------|------|
| **Storage** | Server | Client |
| **Sync** | Multi-device | Single device |
| **Folders** | Yes | No |
| **Search** | Server-side | Client-side |
| **Bandwidth** | Low (fetch headers) | High (download all) |
| **Backup** | Server responsibility | Client responsibility |
| **Modern use** | **Recommended** | Legacy only |

---

## 5. Email Authentication

### SPF (Sender Policy Framework) — RFC 7208

**DNS TXT Record:**
```
example.com. IN TXT "v=spf1 ip4:192.0.2.0/24 include:_spf.google.com ~all"
```

| Mechanism | Meaning |
|-----------|---------|
| `ip4:...` / `ip6:...` | Authorized IP ranges |
| `include:domain` | Include domain's SPF |
| `a` / `mx` | Domain's A/MX records |
| `all` | Match all (last) |

| Qualifier | Result |
|-----------|--------|
| `+` (default) | Pass |
| `-` | Fail (reject) |
| `~` | Softfail (accept but mark) |
| `?` | Neutral |

### DKIM (DomainKeys Identified Mail) — RFC 6376

**Signing:**
```
DKIM-Signature: v=1; a=rsa-sha256; d=example.com; s=selector1;
    h=from:to:subject:date; bh=base64hash; b=base64signature
```

**DNS Record:**
```
selector1._domainkey.example.com. IN TXT "v=DKIM1; k=rsa; p=PUBLIC_KEY"
```

### DMARC (Domain-based Message Authentication, Reporting, Conformance) — RFC 7489

**DNS Record:**
```
_dmarc.example.com. IN TXT "v=DMARC1; p=quarantine; rua=mailto:dmarc@example.com; ruf=mailto:forensic@example.com; sp=reject; adkim=s; aspf=s"
```

| Tag | Meaning |
|-----|---------|
| `p` | Policy: none, quarantine, reject |
| `sp` | Subdomain policy |
| `rua` | Aggregate reports (XML) |
| `ruf` | Forensic reports |
| `adkim` | DKIM alignment: relaxed (r) / strict (s) |
| `aspf` | SPF alignment: relaxed (r) / strict (s) |
| `pct` | Percentage to apply (0-100) |

### ARC (Authenticated Received Chain) — RFC 8617

- Preserves authentication results across forwarding
- Adds `ARC-Seal`, `ARC-Message-Signature`, `ARC-Authentication-Results` headers
- Critical for mailing lists, forwarders

---

## 6. Transport Security

### STARTTLS

- Opportunistic TLS on port 25/587/143/110
- **Problem**: Downgrade attacks (STRIP TLS)

### DANE (DNS-based Authentication of Named Entities) — RFC 7672

- TLSA record in DNS specifies expected certificate
- Bypasses CA trust model
- Requires DNSSEC

```
_25._tcp.example.com. IN TLSA 3 1 1 <hash>
```

### MTA-STS (Mail Transfer Agent Strict Transport Security) — RFC 8461

- Policy published at `https://mta-sts.example.com/.well-known/mta-sts.txt`
- Enforces TLS, specifies expected MX hosts
- Cached by sending MTAs

```
version: STSv1
mode: enforce
mx: mail.example.com
max_age: 86400
```

### Comparison

| Feature | STARTTLS | DANE | MTA-STS |
|---------|----------|------|---------|
| **Deployment** | Easy | Requires DNSSEC | HTTPS + DNS |
| **Trust Model** | CA-based | DNSSEC-based | CA-based (with pinning) |
| **Downgrade Protection** | No | Yes | Yes |
| **Adoption** | Universal | Low (DNSSEC req) | Growing |

---

## 7. End-to-End Encryption

| Protocol | Description |
|----------|-------------|
| **S/MIME** | X.509 certificates, CA-signed, built into Outlook/Apple Mail |
| **PGP/GPG** | Web of trust, decentralized, OpenPGP standard |
| **Autocrypt** | Opportunistic key exchange via headers, user-friendly |

---

## 8. Delivery Status Notifications (DSN)

| Status | Meaning |
|--------|---------|
| `2.x.x` | Success |
| `4.x.x` | Temporary failure (retry) |
| `5.x.x` | Permanent failure (bounce) |

**Common Codes:**
- `5.1.1` — Bad destination mailbox address
- `5.7.1` — Delivery not authorized (SPF/DMARC/reputation)
- `4.2.2` — Mailbox full
- `4.4.1` — Connection timeout

---

## 9. Troubleshooting Commands

```bash
# Test SMTP submission
swaks --to recipient@example.org --from sender@example.com \
      --server smtp.example.com:587 --tls --auth PLAIN \
      --auth-user=user --auth-password=pass

# Test IMAP
openssl s_client -connect imap.example.com:993 -crlf
# Then: A001 LOGIN user pass

# Check SPF
dig TXT example.com

# Check DKIM
dig TXT selector1._domainkey.example.com

# Check DMARC
dig TXT _dmarc.example.com

# Check MTA-STS
curl https://mta-sts.example.com/.well-known/mta-sts.txt

# Check TLS on SMTP
openssl s_client -connect smtp.example.com:587 -starttls smtp
```

---

## Summary

| Protocol | Port(s) | Purpose | Modern Best Practice |
|----------|---------|---------|---------------------|
| **SMTP** | 587 (submission), 25 (relay) | Sending | TLS required, auth required |
| **IMAP** | 993 (TLS), 143 (STARTTLS) | Retrieval + sync | **Preferred** over POP3 |
| **POP3** | 995 (TLS), 110 (STARTTLS) | Retrieval only | Legacy only |
| **SPF** | DNS TXT | Envelope sender auth | Required |
| **DKIM** | DNS TXT | Message signing | Required |
| **DMARC** | DNS TXT | Policy + reporting | Required (p=quarantine/reject) |
| **MTA-STS** | HTTPS + DNS | TLS enforcement | Recommended |
| **DANE** | DNS TLSA | Cert pinning via DNSSEC | Optional |

---

## Further Reading

- [RFC 5321](https://tools.ietf.org/html/rfc5321) — SMTP
- [RFC 3501](https://tools.ietf.org/html/rfc3501) — IMAP4
- [RFC 1939](https://tools.ietf.org/html/rfc1939) — POP3
- [RFC 2045-2049](https://tools.ietf.org/html/rfc2045) — MIME
- [RFC 7208](https://tools.ietf.org/html/rfc7208) — SPF
- [RFC 6376](https://tools.ietf.org/html/rfc6376) — DKIM
- [RFC 7489](https://tools.ietf.org/html/rfc7489) — DMARC
- [RFC 8461](https://tools.ietf.org/html/rfc8461) — MTA-STS

---

## Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [← TLS/SSL](../04-tls-ssl/README.md) | [Module 08: Application Layer](../README.md) | [File Transfer →](../06-file-transfer/README.md) |