# TLS/SSL — Transport Layer Security

> **Module 08** | **Topic 04** | **Status**: 📋 Planned

---

## Navigation

[Home](../../README.md) > [Module 08](../README.md) > **TLS/SSL**

| Previous | Module Index | Next |
|----------|--------------|------|
| [← HTTP Versions](../03-http-versions/README.md) | [Module 08: Application Layer](../README.md) | [Email Protocols →](../05-email-protocols/README.md) |

---

## Related Topics

- [HTTP Versions](../03-http-versions/README.md) — HTTPS = HTTP over TLS
- [Module 07: Transport Layer](../../07-transport-layer/README.md) — QUIC integrates TLS 1.3
- [Module 09: Network Security](../../09-network-security/README.md) — Cryptography foundations, PKI
- [Module 15: Modern Internet Architecture](../../15-modern-internet-architecture/README.md) — Certificate transparency, privacy

---

## Overview

TLS (Transport Layer Security) and its predecessor SSL (Secure Sockets Layer) provide encryption, authentication, and integrity for network communications. TLS 1.3 (2018) is the current standard, offering significant security and performance improvements over TLS 1.2.

---

## Learning Objectives

- [ ] Explain TLS handshake (1.2 vs 1.3) and key exchange mechanisms
- [ ] Understand certificate structure, validation, and PKI trust model
- [ ] Identify cipher suites and their components (KEX, AUTH, CIPHER, MAC)
- [ ] Compare TLS 1.2 and 1.3: removed features, performance gains
- [ ] Describe session resumption (session IDs, tickets, PSK)
- [ ] Analyze common attacks and mitigations (downgrade, BEAST, POODLE, etc.)
- [ ] Configure secure TLS deployments (cipher selection, HSTS, OCSP stapling)

---

## 1. TLS Handshake Overview

### TLS 1.2 Handshake (Full)

```mermaid
sequenceDiagram
    participant Client
    participant Server
    
    Client->>Server: ClientHello (versions, ciphers, extensions)
    Server->>Client: ServerHello (version, cipher, extensions)
    Server->>Client: Certificate (chain)
    Server->>Client: ServerKeyExchange (if DHE/ECDHE)
    Server->>Client: CertificateRequest (optional, mTLS)
    Server->>Client: ServerHelloDone
    Client->>Server: ClientKeyExchange (pre-master secret)
    Client->>Server: CertificateVerify (if mTLS)
    Client->>Server: ChangeCipherSpec
    Client->>Server: Finished
    Server->>Client: ChangeCipherSpec
    Server->>Client: Finished
    Note over Client,Server: Application Data Encrypted
```

### TLS 1.3 Handshake (1-RTT)

```mermaid
sequenceDiagram
    participant Client
    participant Server
    
    Client->>Server: ClientHello (versions, ciphers, key_share, signature_algorithms)
    Server->>Client: ServerHello (version, cipher, key_share)
    Server->>Client: EncryptedExtensions
    Server->>Client: Certificate (encrypted)
    Server->>Client: CertificateVerify (encrypted)
    Server->>Client: Finished (encrypted)
    Client->>Server: Finished (encrypted)
    Note over Client,Server: Application Data Encrypted
```

### Key Differences

| Aspect | TLS 1.2 | TLS 1.3 |
|--------|---------|---------|
| **Round Trips** | 2-RTT (full) | 1-RTT (full) |
| **Key Exchange** | RSA, DHE, ECDHE | Only (EC)DHE — forward secrecy mandatory |
| **Cipher Suites** | Many (including weak) | 5 approved: AES-GCM, ChaCha20-Poly1305 |
| **Compression** | Supported | Removed (CRIME) |
| **Renegotiation** | Supported | Removed |
| **Session Resumption** | Session ID, Session Ticket | PSK (Pre-Shared Key) only |
| **0-RTT** | No | Yes (with replay risk) |

---

## 2. Cipher Suites

### Naming Convention

```
TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384
│      │      │        │         │
│      │      │        │         └── MAC / PRF: SHA384
│      │      │        └──────────── Cipher: AES-256-GCM
│      │      └──────────────────── Authentication: RSA
│      └─────────────────────────── Key Exchange: ECDHE
└────────────────────────────────── Protocol: TLS
```

### TLS 1.3 Cipher Suites (Only 5)

| Cipher Suite | Key Exchange | Auth | Cipher | Hash |
|--------------|--------------|------|--------|------|
| `TLS_AES_256_GCM_SHA384` | (EC)DHE | Cert | AES-256-GCM | SHA-384 |
| `TLS_CHACHA20_POLY1305_SHA256` | (EC)DHE | Cert | ChaCha20-Poly1305 | SHA-256 |
| `TLS_AES_128_GCM_SHA256` | (EC)DHE | Cert | AES-128-GCM | SHA-256 |
| `TLS_AES_128_CCM_SHA256` | (EC)DHE | Cert | AES-128-CCM | SHA-256 |
| `TLS_AES_128_CCM_8_SHA256` | (EC)DHE | Cert | AES-128-CCM-8 | SHA-256 |

### Deprecated/Weak (TLS 1.2 only)

| Cipher | Issue |
|--------|-------|
| `TLS_RSA_*` | No forward secrecy |
| `*_CBC_*` | Padding oracle attacks (Lucky 13) |
| `*_RC4_*` | Biases, broken |
| `*_3DES_*` | Small block size (Sweet32) |
| `*_SHA` | SHA-1 collisions |

---

## 3. Certificates and PKI

### X.509 Certificate Structure

```mermaid
graph TB
    Cert[Certificate] --> TBSCert[TBSCertificate]
    TBSCert --> Version[Version v3]
    TBSCert --> Serial[Serial Number]
    TBSCert --> SigAlg[Signature Algorithm]
    TBSCert --> Issuer[Issuer DN]
    TBSCert --> Validity[Validity Period]
    TBSCert --> Subject[Subject DN]
    TBSCert --> SPKI[Subject Public Key Info]
    TBSCert --> Extensions[Extensions]
    
    Extensions --> SAN[Subject Alternative Name]
    Extensions --> KU[Key Usage]
    Extensions --> EKU[Extended Key Usage]
    Extensions --> BC[Basic Constraints]
    Extensions --> AKID[Authority Key Identifier]
    Extensions --> SKID[Subject Key Identifier]
    Extensions --> CRL[CRL Distribution Points]
    Extensions --> AIA[Authority Info Access]
    Extensions --> CT[Certificate Transparency]
    
    Cert --> SigAlg2[Signature Algorithm]
    Cert --> Signature[Signature Value]
```

### Key Extensions

| Extension | Purpose |
|-----------|---------|
| **Subject Alternative Name (SAN)** | DNS names, IPs, emails covered |
| **Key Usage** | digitalSignature, keyEncipherment, keyCertSign, crlSign |
| **Extended Key Usage** | serverAuth, clientAuth, codeSigning, ocspSigning |
| **Basic Constraints** | CA:TRUE/FALSE, pathlen |
| **Authority Key Identifier** | Links to issuer's key |
| **CRL Distribution Points** | Where to fetch revocation list |
| **Authority Info Access** | OCSP responder URL, CA issuers URL |

### Certificate Types

| Type | Validation Level | Use Case |
|------|------------------|----------|
| **DV (Domain Validated)** | Control of domain | Most websites |
| **OV (Organization Validated)** | Org identity + domain | Business sites |
| **EV (Extended Validation)** | Rigorous org verification | High-trust (banks) — UI indicator deprecated |
| **Wildcard** | `*.example.com` | Subdomains |
| **Multi-Domain (SAN)** | Multiple names in one cert | Microservices, CDNs |
| **Self-Signed** | No CA trust | Development, internal |

---

## 4. Certificate Validation

### Trust Chain

```mermaid
graph TB
    Root[Root CA<br/>Self-signed, in Trust Store] --> Intermediate[Intermediate CA]
    Intermediate --> Leaf[Leaf Certificate<br/>example.com]
    
    Client[Client] --> TrustStore[(OS/Browser Trust Store)]
    TrustStore --> Root
```

### Validation Steps

1. **Path building**: Leaf → Intermediate(s) → Root (in trust store)
2. **Signature verification**: Each cert signed by issuer's private key
3. **Validity period**: `notBefore` ≤ now ≤ `notAfter`
4. **Revocation check**: CRL / OCSP / OCSP Stapling
5. **Name matching**: Hostname matches SAN (or CN, deprecated)
6. **Key usage**: `serverAuth` EKU present
7. **Basic constraints**: Path length, CA flag
8. **Policy constraints**: Certificate policies (optional)

### Revocation Checking

| Method | Pros | Cons |
|--------|------|------|
| **CRL** | Complete list | Large, stale, latency |
| **OCSP** | Real-time | Privacy (responder sees queries), latency |
| **OCSP Stapling** | Fast, private | Server must fetch/staple |
| **CRLite / OCSP Stapling + Must-Staple** | Best of both | Requires deployment |

---

## 5. Session Resumption

### TLS 1.2 Methods

| Method | Mechanism | Storage |
|--------|-----------|---------|
| **Session ID** | Server caches session, client sends ID | Server memory |
| **Session Ticket** | Server encrypts session state, client stores ticket | Client (stateless server) |

### TLS 1.3: PSK (Pre-Shared Key)

```mermaid
sequenceDiagram
    participant Client
    participant Server
    
    Note over Client, Server: First Connection (establish PSK)
    Client->>Server: ClientHello
    Server->>Client: ... Finished + NewSessionTicket
    Client->>Client: Store PSK (ticket)
    
    Note over Client, Server: Resumption (0-RTT or 1-RTT)
    Client->>Server: ClientHello + PSK binder + (0-RTT data)
    alt 0-RTT
        Server->>Client: Response (after validation)
    else 1-RTT
        Server->>Client: ServerHello + Finished
    end
```

### PSK Modes

| Mode | Description |
|------|-------------|
| **PSK-only** | Resumption only, no (EC)DHE — no forward secrecy |
| **PSK with (EC)DHE** | Resumption + fresh key exchange — forward secrecy |
| **External PSK** | Pre-shared out-of-band (e.g., TLS-PSK, TLS-EAP) |

---

## 6. TLS 1.3 0-RTT

### How It Works

- Client sends `early_data` with `ClientHello` using PSK from previous session
- Server can process before handshake completes
- **Replay risk**: 0-RTT data can be captured and replayed

### Safe 0-RTT Usage

```mermaid
graph TB
    Safe[Safe for 0-RTT] --> GET[GET requests]
    Safe --> HEAD[HEAD requests]
    Safe --> IDEM[Idempotent APIs]
    
    Unsafe[Unsafe for 0-RTT] --> POST[POST/PUT/PATCH/DELETE]
    Unsafe --> PAY[Payments]
    Unsafe --> AUTH[Authentication/Authorization]
    Unsafe --> STATE[State-changing operations]
```

### Mitigations

- **Anti-replay window**: Server tracks recent ClientHello random values
- **Application-level idempotency keys**: Client generates unique key per request
- **Limit 0-RTT**: Only for specific endpoints, short time window

---

## 7. Common Attacks and Mitigations

| Attack | Target | Mitigation |
|--------|--------|------------|
| **Downgrade** | Force TLS 1.2/1.1/SSLv3 | `TLS_FALLBACK_SCSV`, disable old versions |
| **BEAST** | TLS 1.0 CBC IV prediction | Disable TLS 1.0, use TLS 1.1+ |
| **CRIME/BREACH** | Compression + secrets | Disable TLS compression, HTTP compression care |
| **POODLE** | SSLv3 CBC padding oracle | Disable SSLv3, TLS_FALLBACK_SCSV |
| **Lucky 13** | TLS 1.2 CBC timing | Use AEAD ciphers (GCM, ChaCha20-Poly1305) |
| **ROBOT** | RSA PKCS#1 v1.5 oracle | Disable RSA key exchange, use (EC)DHE |
| **Sweet32** | 3DES 64-bit block | Disable 3DES |
| **Logjam** | Weak DH groups | Use FFDHE 2048+ or ECDHE |
| **DROWN** | SSLv2 + RSA key reuse | Disable SSLv2, don't reuse keys |

---

## 8. Secure Deployment Configuration

### Recommended TLS 1.3 Config (2024)

```nginx
# Nginx example
ssl_protocols TLSv1.2 TLSv1.3;
ssl_ciphers TLS_AES_256_GCM_SHA384:TLS_CHACHA20_POLY1305_SHA256:TLS_AES_128_GCM_SHA256;
ssl_prefer_server_ciphers off;  # TLS 1.3 ignores this

# TLS 1.2 fallback (if needed)
ssl_ciphers 'ECDHE-ECDSA-AES256-GCM-SHA384:ECDHE-RSA-AES256-GCM-SHA384:ECDHE-ECDSA-CHACHA20-POLY1305:ECDHE-RSA-CHACHA20-POLY1305:ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256';

# Security headers
add_header Strict-Transport-Security "max-age=31536000; includeSubDomains; preload" always;
add_header X-Content-Type-Options nosniff always;
add_header X-Frame-Options DENY always;

# OCSP Stapling
ssl_stapling on;
ssl_stapling_verify on;
ssl_trusted_certificate /path/to/chain.pem;
resolver 1.1.1.1 8.8.8.8 valid=300s;
resolver_timeout 5s;

# Session resumption
ssl_session_cache shared:SSL:10m;
ssl_session_timeout 10m;
ssl_session_tickets off;  # Prefer PSK tickets
```

### Hardening Checklist

- [ ] TLS 1.2 and 1.3 only (disable TLS 1.0, 1.1, SSLv3)
- [ ] TLS 1.3 preferred (no config needed — negotiated automatically)
- [ ] AEAD ciphers only (AES-GCM, ChaCha20-Poly1305)
- [ ] ECDHE key exchange (P-256, X25519)
- [ ] Certificate: ECDSA P-256 or RSA 2048+ (ECDSA preferred)
- [ ] HSTS with preload
- [ ] OCSP Stapling enabled
- [ ] Certificate Transparency monitoring
- [ ] No compression (TLS or HTTP for secrets)
- [ ] Secure renegotiation (TLS 1.2) / disabled (TLS 1.3)

---

## 9. Testing Tools

```bash
# TestSSL.sh - comprehensive
./testssl.sh example.com

# SSL Labs API
curl "https://api.ssllabs.com/api/v3/analyze?host=example.com&publish=off&all=done"

# OpenSSL
openssl s_client -connect example.com:443 -tls1_3
openssl s_client -connect example.com:443 -tls1_2 -cipher 'ECDHE-ECDSA-AES256-GCM-SHA384'

# Check certificate
openssl x509 -in cert.pem -text -noout

# Check OCSP
openssl ocsp -issuer chain.pem -cert cert.pem -url http://ocsp.example.com -resp_text
```

---

## Summary

| Topic | Key Points |
|-------|------------|
| **TLS 1.3** | 1-RTT handshake, mandatory forward secrecy, 5 cipher suites, 0-RTT |
| **Certificates** | X.509 v3, SAN, EKU, CT logs, validation chain to trust store |
| **Ciphers** | AEAD only (AES-GCM, ChaCha20-Poly1305), (EC)DHE key exchange |
| **Resumption** | PSK (session tickets), optional (EC)DHE for forward secrecy |
| **Attacks** | Downgrade, padding oracles, compression, weak DH — all mitigated in 1.3 |
| **Deployment** | TLS 1.2+ only, HSTS, OCSP stapling, CT monitoring |

---

## Further Reading

- [RFC 8446](https://tools.ietf.org/html/rfc8446) — TLS 1.3
- [RFC 5246](https://tools.ietf.org/html/rfc5246) — TLS 1.2
- [RFC 5280](https://tools.ietf.org/html/rfc5280) — X.509 PKI
- [Mozilla SSL Configuration Generator](https://ssl-config.mozilla.org/)
- [SSL/TLS Deployment Best Practices](https://github.com/ssllabs/research/wiki/SSL-and-TLS-Deployment-Best-Practices) — SSL Labs
- [Bulletproof SSL and TLS](https://www.feistyduck.com/books/bulletproof-ssl-and-tls/) — Ivan Ristić

---

## Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [← HTTP Versions](../03-http-versions/README.md) | [Module 08: Application Layer](../README.md) | [Email Protocols →](../05-email-protocols/README.md) |