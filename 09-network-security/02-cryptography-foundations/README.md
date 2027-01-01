# 02. Cryptography Foundations

> **Navigation:** [Home](../../../README.md) > [Module 09](../README.md) > **Cryptography Foundations**

---

## 🎯 Learning Objectives

- [ ] Distinguish symmetric vs asymmetric crypto and when to use each
- [ ] Explain hash functions, MACs, and authenticated encryption
- [ ] Describe key derivation, key exchange, and PKI fundamentals
- [ ] Identify appropriate algorithms for given security requirements
- [ ] Recognize common crypto mistakes (ECB mode, nonce reuse, custom crypto)

---

## 🔑 Symmetric Cryptography

| Property | Description |
|----------|-------------|
| **Key** | Single shared secret (128–256 bits) |
| **Speed** | Fast (GB/s on modern CPUs, AES-NI) |
| **Use Case** | Bulk encryption, data at rest, TLS record layer |
| **Challenge** | Secure key distribution |

### Block Ciphers

| Algorithm | Block Size | Key Sizes | Status | Notes |
|-----------|------------|-----------|--------|-------|
| **AES** (Rijndael) | 128-bit | 128, 192, 256 | ✅ Standard | FIPS 197, AES-NI ubiquitous |
| **ChaCha20** | 512-bit (stream) | 256 | ✅ Preferred | ARX-based, no hardware needed, constant-time |
| **Triple DES** | 64-bit | 112/168 | ❌ Deprecated | Sweet32, NIST SP 800-131A |
| **Blowfish/Twofish** | 64/128-bit | Variable | ⚠️ Legacy | Not standardized |

### Modes of Operation

```mermaid
graph LR
    subgraph "ECB (❌ NEVER USE)"
        E1[Block 1] --> E1E[Encrypt]
        E2[Block 2] --> E2E[Encrypt]
        E3[Block 3] --> E3E[Encrypt]
    end
    
    subgraph "CBC"
        IV[IV] --> C1E[Encrypt]
        P1[Block 1] --> C1E
        C1E --> C2E[Encrypt]
        P2[Block 2] --> C2E
        C2E --> C3E[Encrypt]
        P3[Block 3] --> C3E
    end
    
    subgraph "CTR (Stream-like)"
        CTR[Counter] --> E1E[Encrypt]
        E1E --> XOR1[⊕]
        P1[Block 1] --> XOR1
        CTR1[Counter+1] --> E2E[Encrypt]
        E2E --> XOR2[⊕]
        P2[Block 2] --> XOR2
    end
    
    subgraph "GCM / CCM (AEAD) ✅ RECOMMENDED"
        AAD[AAD] --> GHASH
        IV[Nonce] --> CTR_ENC[CTR Encrypt]
        CTR_ENC --> GHASH
        P[Plaintext] --> CTR_ENC
        GHASH --> TAG[Auth Tag]
    end
    
    style E1E fill:#ffcdd2
    style E2E fill:#ffcdd2
    style E3E fill:#ffcdd2
```

| Mode | Integrity | Parallelizable | Nonce/IV Requirement | Use Case |
|------|-----------|----------------|---------------------|----------|
| **ECB** | ❌ | ✅ | None | **NEVER** (pattern leakage) |
| **CBC** | ❌ | ❌ (enc) / ✅ (dec) | Random, unpredictable | Legacy, padding oracle risk |
| **CTR** | ❌ | ✅ | Unique per key (never reuse!) | Stream-like, disk encryption |
| **GCM** | ✅ (AEAD) | ✅ | **Unique per key** (96-bit preferred) | **TLS 1.2/1.3, IPsec, SSH** |
| **CCM** | ✅ (AEAD) | ❌ | Unique per key | Constrained environments |
| **ChaCha20-Poly1305** | ✅ (AEAD) | ✅ | Unique per key (96-bit) | **TLS 1.3, WireGuard, QUIC** |

> ⚠️ **Critical**: Never reuse a (key, nonce) pair in CTR/GCM/ChaCha20. Nonce reuse = catastrophic key stream reuse = plaintext recovery.

---

## 🔐 Asymmetric Cryptography

| Property | Description |
|----------|-------------|
| **Keys** | Public (encrypt/verify) + Private (decrypt/sign) |
| **Speed** | Slow (KB/s–MB/s), used for key exchange/signatures |
| **Use Case** | Key establishment, digital signatures, certificates |

### Key Algorithms

| Algorithm | Type | Key Sizes | Security Level | Status |
|-----------|------|-----------|----------------|--------|
| **RSA** | Encryption/Signature | 2048, 3072, 4096 | ~112/128/150-bit | ✅ Widely deployed, slow |
| **ECDSA** | Signature | P-256, P-384, P-521 | ~128/192/256-bit | ✅ Standard, nonce reuse = key leak |
| **EdDSA** (Ed25519/Ed448) | Signature | 256/448-bit | ~128/224-bit | ✅ **Preferred** — deterministic, fast |
| **ECDH** (X25519/X448) | Key Agreement | 256/448-bit | ~128/224-bit | ✅ **Preferred** for key exchange |
| **Kyber** (ML-KEM) | KEM | 512/768/1024 | ~128/192/256-bit | 🔮 **Post-Quantum** (FIPS 203) |
| **Dilithium** (ML-DSA) | Signature | 2/3/5 | ~128/192/256-bit | 🔮 **Post-Quantum** (FIPS 204) |

### Key Exchange in Practice

```mermaid
sequenceDiagram
    participant Client
    participant Server
    
    Note over Client,Server: TLS 1.3 (ECDHE)
    Client->>Server: ClientHello (key_share: X25519)
    Server->>Client: ServerHello (key_share: X25519), Certificate, CertificateVerify, Finished
    Note right of Client: Derive shared secret: ECDH(client_priv, server_pub)
    Note right of Server: Derive shared secret: ECDH(server_priv, client_pub)
    Client->>Server: Finished
    Note over Client,Server: Application data encrypted with AEAD (AES-GCM / ChaCha20-Poly1305)
```

> **Forward Secrecy**: Ephemeral key exchange (DHE/ECDHE) ensures past sessions stay secure even if long-term keys are compromised later.

---

## #️⃣ Hash Functions & MACs

| Function | Output | Speed | Status | Use Case |
|----------|--------|-------|--------|----------|
| **SHA-256** | 256-bit | Fast | ✅ Standard | Certificates, TLS 1.2 PRF, Bitcoin |
| **SHA-384** | 384-bit | Fast | ✅ Standard | TLS 1.3 (SHA-384 cipher suites) |
| **SHA-3 / SHAKE** | Variable | Medium | ✅ Standard | Post-quantum, extensible output |
| **BLAKE2/3** | Variable | **Very Fast** | ✅ Modern | Checksums, deduplication, crypto apps |
| **MD5 / SHA-1** | 128/160-bit | Fast | ❌ **Broken** | Legacy only, collision attacks |

### MAC vs Hash

| Construction | Security | Standard |
|--------------|----------|----------|
| **HMAC** (Hash-based MAC) | PRF security | RFC 2104, FIPS 198 |
| **CMAC** (CBC-MAC) | Block cipher based | NIST SP 800-38B |
| **Poly1305** | One-time authenticator | RFC 7539 (with ChaCha20) |
| **GMAC** | GCM auth tag | NIST SP 800-38D |

> **Rule**: Never use raw hash as MAC (length extension attacks). Use HMAC or AEAD.

---

## 🔄 Key Derivation Functions (KDF)

| KDF | Input | Output | Use Case |
|-----|-------|--------|----------|
| **HKDF** (RFC 5869) | IKM + salt + info | Multiple keys | **TLS 1.3, IKEv2, Signal** — extract-then-expand |
| **PBKDF2** | Password + salt + iterations | Key | Password storage (legacy), key stretching |
| **Argon2** (id/d/i) | Password + salt + params | Key | **Modern password hashing** — memory-hard |
| **scrypt** | Password + salt + N/r/p | Key | Memory-hard, older alternative |
| **TLS 1.3 PRF** | HKDF-SHA256/384 | Traffic keys | Derives handshake & application keys |

---

## 📜 Public Key Infrastructure (PKI)

```mermaid
graph TB
    RootCA[Root CA\nOffline, Air-gapped]
    SubCA1[Subordinate CA 1\nTLS Certificates]
    SubCA2[Subordinate CA 2\nCode Signing]
    SubCA3[Subordinate CA 3\nEmail/S/MIME]
    
    RootCA --> SubCA1
    RootCA --> SubCA2
    RootCA --> SubCA3
    
    SubCA1 --> ServerCert[Server Certificate\nwww.example.com]
    SubCA1 --> ClientCert[Client Certificate\nuser@corp.com]
    SubCA2 --> CodeCert[Code Signing Cert]
    SubCA3 --> EmailCert[Email Cert]
    
    style RootCA fill:#c8e6c9
    style SubCA1 fill:#ffe0b2
    style SubCA2 fill:#ffe0b2
    style SubCA3 fill:#ffe0b2
```

### Certificate Types & Validation

| Type | Validation | Use Case | Browser Trust |
|------|------------|----------|---------------|
| **DV** (Domain Validated) | DNS/HTTP challenge | Public HTTPS | ✅ |
| **OV** (Organization Validated) | Business identity | Corporate sites | ✅ |
| **EV** (Extended Validation) | Rigorous legal | Banking, high-value | ✅ (green bar deprecated) |
| **Wildcard** | `*.example.com` | Subdomains | ✅ |
| **SAN** (Subject Alt Name) | Multiple names | Multi-domain | ✅ |
| **Self-Signed** | None | Internal, testing | ❌ |
| **Private PKI** | Internal CA | Enterprise, mTLS | ⚠️ Must distribute root |

### Certificate Transparency (RFC 6962)

- **SCTs** (Signed Certificate Timestamps) embedded in cert or via TLS extension
- **Logs** are append-only, publicly auditable
- Prevents rogue CA issuance going undetected

---

## 🛡️ Authenticated Encryption (AEAD) — The Gold Standard

```mermaid
graph LR
    AAD[AAD\nAssociated Data\n(not encrypted,\nbut authenticated)]
    PT[Plaintext]
    Key[Key]
    Nonce[Nonce\n(Unique per key!)]
    
    AAD --> AEAD[AEAD Encrypt\nAES-GCM / ChaCha20-Poly1305]
    PT --> AEAD
    Key --> AEAD
    Nonce --> AEAD
    
    AEAD --> CT[Ciphertext]
    AEAD --> TAG[Auth Tag]
    
    CT --> DECRYPT[AEAD Decrypt]
    TAG --> DECRYPT
    AAD --> DECRYPT
    Key --> DECRYPT
    Nonce --> DECRYPT
    
    DECRYPT --> PT2[Plaintext ✓]:::success
    DECRYPT -.-> FAIL[Auth Failed ✗]:::fail
    
    classDef success fill:#c8e6c9
    classDef fail fill:#ffcdd2
```

| AEAD | Cipher | Tag Size | Nonce Size | Max Data per Key |
|------|--------|----------|------------|------------------|
| **AES-GCM** | AES-CTR + GHASH | 128-bit | 96-bit (rec) | 2^39 - 256 bytes |
| **ChaCha20-Poly1305** | ChaCha20 + Poly1305 | 128-bit | 96-bit | 2^38 bytes |
| **AES-CCM** | AES-CTR + CBC-MAC | 128-bit | 56-104-bit | 2^30 bytes |

> **TLS 1.3 Mandates AEAD**: No more CBC, RC4, or non-AEAD ciphers.

---

## ⚠️ Common Crypto Mistakes

| Mistake | Consequence | Fix |
|---------|-------------|-----|
| **ECB mode** | Pattern leakage (penguin image) | Use CBC/CTR/GCM |
| **Nonce reuse (CTR/GCM/ChaCha)** | Keystream reuse → plaintext recovery | Counter-based, random 96-bit, or XChaCha20 |
| **Custom crypto** | Invariably broken | Use libsodium, OpenSSL, BoringSSL, Go crypto |
| **Hardcoded keys** | Universal compromise | Key management (HSM, KMS, Vault) |
| **Weak RNG** | Predictable keys/nonces | `/dev/urandom`, `getrandom()`, CTR_DRBG |
| **No authentication (CBC w/o MAC)** | Padding oracle, bit-flipping | Use AEAD or Encrypt-then-MAC |
| **Same key for multiple purposes** | Cross-protocol attacks | Key separation via KDF labels |
| **Ignoring post-quantum** | Future break (Harvest Now, Decrypt Later) | Hybrid KEM (X25519+Kyber) |

---

## ✅ Self-Check Questions

1. **Recall**: Why is AES-GCM preferred over AES-CBC + HMAC?
2. **Explain**: What happens if you reuse a nonce with ChaCha20-Poly1305?
3. **Apply**: You need to encrypt 10 TB of backup data. Which algorithm/mode? How do you manage keys?
4. **Analyze**: A developer uses `SHA-256(password)` for password storage. What's wrong? What should they use?
5. **Design**: Compare RSA-2048 vs X25519 for key exchange in TLS. Consider performance, forward secrecy, post-quantum.
6. **Critique**: "We encrypt with AES-256 so we're secure." Why is this statement incomplete?

---

## 🔗 Related Topics & Cross-References

| Topic | Module | Relationship |
|-------|--------|--------------|
| [Security Principles](../01-security-principles-threat-models/README.md) | 09 | **Previous topic** — Crypto implements CIA |
| [TLS/SSL](../../08-application-layer/04-tls-ssl/README.md) | 08 | Applied crypto: handshake, record layer, certificates |
| [HTTPS/DNSSEC](../../08-application-layer/02-dns/README.md) | 08 | TLS for HTTPS, DNSSEC for DNS integrity |
| [IPsec (AH/ESP/IKE)](../../05-network-layer/15-ipsec/README.md) | 05 | Network-layer crypto |
| [WireGuard / VPNs](../06-vpns/README.md) | 09 | Modern VPN crypto (Noise protocol, ChaCha20-Poly1305) |
| [BGPsec](../../06-routing/13-routing-security/README.md) | 06 | Cryptographic route validation |
| [SSH / Remote Access](../../08-application-layer/07-remote-access/README.md) | 08 | Key-based auth, host keys |
| [Post-Quantum Crypto](../../17-emerging-networking/01-quantum-networking/README.md) | 17 | Kyber, Dilithium, hybrid KEM |

---

## 📖 Key References

| Reference | Link |
|-----------|------|
| NIST SP 800-57 | [Key Management](https://csrc.nist.gov/publications/detail/sp/800-57-part-1/rev-5/final) |
| NIST SP 800-38A/G/D | [Block Cipher Modes](https://csrc.nist.gov/projects/block-cipher-techniques) |
| RFC 8446 | [TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446) |
| RFC 7539 | [ChaCha20-Poly1305](https://www.rfc-editor.org/rfc/rfc7539) |
| RFC 5869 | [HKDF](https://www.rfc-editor.org/rfc/rfc5869) |
| FIPS 140-3 | [Crypto Module Validation](https://csrc.nist.gov/projects/cryptographic-module-validation-program) |
| FIPS 203/204/205 | [Post-Quantum Standards](https://csrc.nist.gov/projects/post-quantum-cryptography) |
| Bernstein et al. | [NaCl/libsodium](https://nacl.cr.yp.to/) |

---

## 🧭 Navigation

| Previous | Next |
|----------|------|
| [01. Security Principles & Threat Models](../01-security-principles-threat-models/README.md) | [03. Network Access Control](../03-network-access-control/README.md) |