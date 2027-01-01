[Home](../../README.md)
> [Module 10: Wireless & Mobile Networks](../README.md)
> Wi-Fi Security: WEP → WPA → WPA2 → WPA3

[← Previous Topic](../02-wifi-evolution/README.md)
[Module Index](../README.md)
[Next Topic →](../04-cellular-architecture/README.md)

---

# 10.3 Wi-Fi Security: WEP → WPA → WPA2 → WPA3
**

---

## 📍 Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [10.2 Wi-Fi Evolution](../02-wifi-evolution/README.md) | [Module 10: Wireless & Mobile Networks](../README.md) | [10.4 Cellular Architecture](../04-cellular-architecture/README.md) |

---

## 🎯 Learning Objectives

- [ ] Explain why WEP failed: RC4 weaknesses, IV reuse, key scheduling
- [ ] Describe WPA (TKIP) as stopgap: MIC, per-packet keys, IV sequencing
- [ ] Detail WPA2 (CCMP/AES-CCMP): 4-way handshake, PTK/GTK hierarchy, replay protection
- [ ] Analyze WPA3: SAE (Dragonfly), OWE, 192-bit suite, management frame protection
- [ ] Compare Enterprise (802.1X/EAP) vs Personal (PSK/SAE) modes
- [ ] Understand PMF (802.11w): protected management frames
- [ ] Evaluate attacks: dictionary, KRACK, Dragonblood, evil twin, PMKID

---

## 📖 Core Concepts

### Security Protocol Evolution

```mermaid
timeline
    title Wi-Fi Security Evolution
    1997 : WEP (Wired Equivalent Privacy)
         : RC4 stream cipher, 40/104-bit key, 24-bit IV
         : **BROKEN** (2001: Fluhrer-Mantin-Shamir)
    2003 : WPA (Wi-Fi Protected Access)
         : TKIP (Temporal Key Integrity Protocol)
         : Per-packet keys, MIC, IV sequencing
         : **DEPRECATED** (2012)
    2004 : WPA2 (802.11i / CCMP)
         : AES-CCMP (Counter with CBC-MAC)
         : 4-way handshake, PTK/GTK, 128-bit
         : **STANDARD** (mandatory 2006+)
    2018 : WPA3 (Wi-Fi Protected Access 3)
         : SAE (Simultaneous Authentication of Equals)
         : OWE (Opportunistic Wireless Encryption)
         : 192-bit Suite B, PMF mandatory
         : **CURRENT BEST PRACTICE**
```

---

### WEP: Why It Failed

```mermaid
graph TD
    WEP[WEP Encryption]
    WEP --> RC4[RC4 Stream Cipher]
    RC4 --> KSA[Key Scheduling Algorithm]
    RC4 --> PRGA[Pseudo-Random Generation Algorithm]
    KSA --> WEAK[Weak IVs: (B+3, 255, N)]
    PRGA --> KEYSTREAM[Keystream = RC4(Key || IV)]
    KEYSTREAM --> XOR[Ciphertext = Plaintext XOR Keystream]
    XOR --> CRC[ICV = CRC-32 (Linear!)]
    CRC --> ATTACK[Attacks]
    ATTACK --> FMS[FMS Attack: 2^24 IVs → Key]
    ATTACK --> KOREK[KoreK: Statistical key recovery]
    ATTACK --> PTW[PTW: 40k packets → 104-bit key]
    ATTACK --> CHOPCHOP[ChopChop: Decrypt without key]
    ATTACK --> FRAG[Fragmentation: Replay/Injection]
    style WEP fill:#fce4ec
    style ATTACK fill:#ffcdd2
```

| WEP Flaw | Impact | Exploit |
|----------|--------|---------|
| **24-bit IV** | Reuse after 16M packets (minutes) | IV collision → keystream reuse |
| **Weak IVs** | (B+3, 255, N) leak key bytes | FMS/KoreK statistical attack |
| **No key management** | Static keys, no rotation | PTW: 40k packets for 104-bit |
| **Linear ICV (CRC-32)** | Bit-flipping without detection | ChopChop, fragmentation attack |
| **No replay protection** | Capture → replay | Injection, DoS |

---

### WPA (TKIP): The Stopgap

```mermaid
graph LR
    TKIP[TKIP Enhancements over WEP]
    TKIP --> P1[Per-Packet Key Mixing<br/>Phase 1 + Phase 2]
    TKIP --> P2[MIC: Michael<br/>Message Integrity Check]
    TKIP --> P3[IV Sequencing<br/>48-bit IV, no reuse]
    TKIP --> P4[Replay Counter<br/>Frame counter]
    TKIP --> P5[Key Rotation<br/>Temporal keys]

    style TKIP fill:#fff3e0
```

| TKIP Feature | Purpose | Limitation |
|--------------|---------|------------|
| **Phase 1 Key Mix** | Combine MAC + TK + TSC → 80-bit | Complexity, not cryptographically strong |
| **Phase 2 Key Mix** | Per-packet RC4 key from Phase 1 + IV | Still uses RC4 |
| **Michael MIC** | 64-bit integrity check | Vulnerable to collision (birthday ~2^32) |
| **48-bit IV (TSC)** | Prevents IV reuse | Counter can wrap |
| **Key Rotation** | Periodic TK refresh | Not forward-secure |

> **TKIP deprecated in 802.11-2012. Disable on all networks.**

---

### WPA2: CCMP / AES-CCMP

```mermaid
graph TD
    CCMP[CCMP: AES in CCM Mode]
    CCMP --> CTR[CTR Mode: Encryption]
    CCMP --> CBCMAC[CBC-MAC: Authentication]
    CCMP --> UNIFIED[Unified: Single AES Pass]

    CTR --> PN[Packet Number (48-bit)]
    CTR --> NONCE[Nonce: Priority + Addr2 + PN]
    CTR --> KEYSTREAM[AES-CTR Keystream]
    KEYSTREAM --> ENC[Ciphertext = Plaintext XOR Keystream]

    CBCMAC --> AAD[Additional Auth Data<br/>Header + PN]
    CBCMAC --> TAG[MIC: 64/128-bit Tag]
    TAG --> FRAME[Frame = Header || Ciphertext || MIC]

    style CCMP fill:#e8f5e9
```

#### Key Hierarchy

```
Master Key (MK)
    │
    ├── PMK (Pairwise Master Key) = MK (PSK) or from 802.1X
    │       │
    │       ├── PTK (Pairwise Transient Key) = PRF(PMK, "Pairwise key expansion",
    │              Min(AA,SPA) || Max(AA,SPA) || Min(ANonce,SNonce) || Max(ANonce,SNonce))
    │       │       ├── KCK (Key Confirmation Key) — 128-bit — MIC for handshake
    │       │       ├── KEK (Key Encryption Key) — 128-bit — GTK encryption
    │       │       ├── TK (Temporal Key) — 128-bit — CCMP encryption
    │       │       └── (TK for other AKMs)
    │       │
    │       └── GTK (Group Temporal Key) — Random, distributed encrypted with KEK
    │               └── Used for broadcast/multicast
    │
    └── (GMK, GMK for group management)
```

#### 4-Way Handshake

```mermaid
sequenceDiagram
    participant Supplicant (STA)
    participant Authenticator (AP)

    Note over Supplicant, Authenticator: PMK established (PSK or 802.1X)

    Authenticator->>Supplicant: Msg 1: ANonce
    Supplicant->>Authenticator: Msg 2: SNonce, MIC (KCK)
    Authenticator->>Supplicant: Msg 3: GTK (encrypted w/ KEK), MIC (KCK)
    Supplicant->>Authenticator: Msg 4: MIC (KCK)

    Note over Supplicant, Authenticator: PTK derived, GTK installed
    Note over Supplicant, Authenticator: Secure data exchange begins
```

| Message | Contents | Purpose |
|---------|----------|---------|
| **Msg 1** | ANonce (random) | AP proves liveness, contributes to PTK |
| **Msg 2** | SNonce, MIC | STA proves PMK knowledge, confirms PTK |
| **Msg 3** | GTK (encrypted), MIC | AP distributes group key, confirms PTK |
| **Msg 4** | MIC | STA acknowledges GTK, confirms installation |

#### KRACK Attack (Key Reinstallation Attack)

```mermaid
graph LR
    KRACK[KRACK: CVE-2017-13077/78/79/80/81]
    KRACK --> VULN[Vulnerability: Msg 3 Retransmission]
    VULN --> REINSTALL[PTK Reinstallation → Nonce/PN Reset]
    REINSTALL --> IMPACT[Impact]
    IMPACT --> DECRYPT[Decrypt Packets]
    IMPACT --> REPLAY[Replay Packets]
    IMPACT --> FORGE[Forge Packets (GCMP/CCMP)]
    IMPACT --> GROUP[Group Key Reinstall → GTK Reset]

    style KRACK fill:#ffcdd2
```

- **Root cause**: Standard allows retransmission of Msg 3; supplicant reinstalls PTK, resetting nonce/PN
- **Mitigation**: Don't reinstall PTK on retransmission (wpa_supplicant, hostapd patches)
- **Affected**: All WPA2 implementations (client + AP)

---

### WPA3: SAE, OWE, Suite B

```mermaid
graph TD
    WPA3[WPA3 Enhancements]
    WPA3 --> SAE[SAE: Simultaneous Authentication of Equals<br/>Dragonfly Key Exchange]
    WPA3 --> OWE[OWE: Opportunistic Wireless Encryption<br/>Open networks + encryption]
    WPA3 --> SUITEB[192-bit Suite B<br/>Government/Enterprise]
    WPA3 --> PMF[PMF Mandatory<br/>802.11w Management Frame Protection]
    WPA3 --> TRANS[Transition Mode<br/>WPA2/WPA3 Mixed]

    style WPA3 fill:#e8f5e9
```

#### SAE (Dragonfly) — Replaces PSK 4-Way Handshake

```mermaid
sequenceDiagram
    participant STA
    participant AP

    Note over STA, AP: Password → PWE (Password Element) via hash-to-curve

    STA->>AP: Commit: scalar, element
    AP->>STA: Commit: scalar, element

    Note over STA, AP: Both derive shared secret: ss = scalar_STA * element_AP = scalar_AP * element_STA
    Note over STA, AP: PMK = KDF(ss, "SAE", ...)

    STA->>AP: Confirm: MIC(PMK)
    AP->>STA: Confirm: MIC(PMK)

    Note over STA, AP: PTK derived from PMK (same as WPA2)
```

| Property | WPA2-PSK | WPA3-SAE |
|----------|----------|----------|
| **Offline Dictionary** | Vulnerable (capture 4-way) | **Resistant** (no PSK-equivalent exchange) |
| **Forward Secrecy** | No (PMK static) | **Yes** (ephemeral scalars) |
| **Active Attack** | MITM possible | **Detected** (commit mismatch) |
| **Side-Channel** | N/A | Timing/cache (Dragonblood — patched) |

#### OWE (Opportunistic Wireless Encryption)

```mermaid
sequenceDiagram
    participant Client
    participant AP

    Note over Client, AP: No password. DH key exchange on association.

    Client->>AP: Association Request (DH Public Key)
    AP->>Client: Association Response (DH Public Key)

    Note over Client, AP: Both derive PMK = KDF(DH_Shared_Secret, "OWE")
    Note over Client, AP: 4-way handshake proceeds with this PMK
```

- **Use case**: Open Wi-Fi (cafes, airports) — encryption without authentication
- **No protection** against evil twin (no server auth)
- **DH Groups**: 19 (ECC 256), 20 (ECC 384), 21 (ECC 521)

#### 192-bit Suite B (WPA3-Enterprise 192-bit)

| Component | Algorithm | Strength |
|-----------|-----------|----------|
| **Key Derivation** | HMAC-SHA-384 | 192-bit |
| **Pairwise Cipher** | GCMP-256 (AES-GCM) | 256-bit key |
| **Group Cipher** | GCMP-256 / BIP-GMAC-256 | 256-bit |
| **Key Management** | EAP-TLS with Curve P-384 | 192-bit |
| **Management Protection** | BIP-GMAC-256 | 256-bit |

---

### Enterprise vs Personal

```mermaid
graph LR
    subgraph Personal[Personal (SAE/PSK)]
        P1[Single Password] --> P2[SAE (WPA3) or PSK (WPA2)]
        P2 --> P3[No Identity Separation]
        P3 --> P4[Compromise = All Devices]
    end

    subgraph Enterprise[Enterprise (802.1X/EAP)]
        E1[Unique Credentials per User/Device] --> E2[EAP Methods]
        E2 --> E3[EAP-TLS: Certs (Strongest)]
        E2 --> E4[EAP-PEAP: MSCHAPv2 (Legacy)]
        E2 --> E5[EAP-TTLS: PAP/CHAP/MSCHAPv2]
        E2 --> E6[EAP-SIM/AKA: Cellular]
        E3 --> E7[RADIUS Server]
        E4 --> E7
        E5 --> E7
        E6 --> E7
        E7 --> E8[Dynamic Keys per Session]
        E8 --> E9[Revocation, Accounting, Policy]
    end

    style Personal fill:#fff3e0
    style Enterprise fill:#e3f2fd
```

---

### PMF (802.11w): Protected Management Frames

```mermaid
graph TD
    PMF[PMF: 802.11w]
    PMF --> UNICAST[Unicast Management Frames<br/>Encrypted with PTK]
    PMF --> MULTICAST[Multicast/Broadcast<br/>BIP (GMAC/BIP-CMAC)]
    PMF --> ACTION[Action Frames<br/>Protected]

    UNICAST --> DEAUTH[Deauth/Disassoc Protection]
    UNICAST --> AUTH[Auth/Reassoc Protection]
    MULTICAST --> BEACON[Beacon Protection]
    MULTICAST --> PROBE[Probe Response Protection]

    style PMF fill:#e8f5e9
```

| Frame Type | Protection | WPA2 | WPA3 |
|------------|------------|------|------|
| **Deauth/Disassoc** | Encrypted (PTK) | Optional | **Mandatory** |
| **Beacon/ProbeResp** | BIP (GMAC) | Optional | **Mandatory** |
| **Action Frames** | Encrypted (PTK) | Optional | **Mandatory** |
| **SA Query** | BIP-CMAC | Optional | **Mandatory** |

---

---

## 🧪 Hands-On: Capture & Analyze 4-Way Handshake

```bash
# 1. Monitor mode
sudo airmon-ng start wlan0

# 2. Capture handshake (target BSSID)
sudo airodump-ng --bssid AA:BB:CC:DD:EE:FF -c 6 -w capture wlan0mon

# 3. Force deauth (if needed) to capture handshake
sudo aireplay-ng --deauth 5 -a AA:BB:CC:DD:EE:FF wlan0mon

# 4. Analyze with Wireshark
# Filter: eapol
# Look for 4 EAPOL-Key messages
# Verify: Key Descriptor Type=2 (CCMP), Key Info bits
```

```python
#!/usr/bin/env python3
"""Verify WPA2 4-way handshake from pcap"""

from scapy.all import *

def analyze_handshake(pcap_file):
    pkts = rdpcap(pcap_file)
    eapol_pkts = [p for p in pkts if p.haslayer(EAPOL)]

    for i, p in enumerate(eapol_pkts):
        key = p[EAPOL]
        key_info = key.key_info
        key_desc = key.key_descriptor_type

        msg_num = "?"
        if key_info & 0x08: msg_num = "1"  # Install
        if key_info & 0x04: msg_num = "3"  # Key ACK
        if key_info & 0x02: msg_num = "2"  # Key MIC
        if key_info & 0x01: msg_num = "4"  # Secure

        print(f"EAPOL Msg {msg_num}: Desc={key_desc}, Info=0x{key_info:04x}, "
              f"Len={key.key_length}, Replay={key.replay_counter.hex()}")

# Usage: analyze_handshake("capture-01.cap")
```

---

## 📋 Summary Checklist

- [ ] **WEP**: RC4, 24-bit IV, CRC-32 ICV → broken (FMS, PTW, ChopChop)
- [ ] **WPA/TKIP**: Per-packet keys, Michael MIC, 48-bit IV → deprecated
- [ ] **WPA2/CCMP**: AES-CCMP, 4-way handshake, PTK/GTK hierarchy, KRACK vuln
- [ ] **WPA3**: SAE (Dragonfly) — forward secrecy, offline dict resistant; OWE for open nets
- [ ] **WPA3-Enterprise 192-bit**: Suite B, GCMP-256, P-384, BIP-GMAC-256
- [ ] **PMF (802.11w)**: Mandatory in WPA3; protects deauth, beacon, action frames
- [ ] **Enterprise (802.1X/EAP)**: Per-user keys, RADIUS, cert-based (EAP-TLS) preferred
- [ ] **Attacks**: Dictionary (WPA2), KRACK, Dragonblood (SAE side-channels), Evil twin, PMKID

---

## 📚 Further Reading

| Resource | Type | Focus |
|----------|------|-------|
| [IEEE 802.11i-2004](https://standards.ieee.org/ieee/802.11i/) | Standard | Original WPA2/CCMP |
| [IEEE 802.11w-2009](https://standards.ieee.org/ieee/802.11w/) | Standard | PMF |
| [WPA3 Specification](https://www.wi-fi.org/download.php?file=/sites/default/files/private/WPA3_Specification_v3.0.pdf) | Spec | Wi-Fi Alliance WPA3 |
| *Dragonfly Key Exchange* (Harkins, RFC 7664) | RFC | SAE protocol |
| *KRACK: Key Reinstallation Attacks* (Vanhoef & Piessens, 2017) | Paper | WPA2 vulnerability |
| *Dragonblood: Analyzing WPA3 SAE* (Vanhoef & Ronen, 2019) | Paper | SAE side-channels |
| [Hashcat WPA/WPA2](https://hashcat.net/wiki/doku.php?id=example_hashes#wpa_wpa2) | Tool | Offline cracking reference |

---
** — *Next: [Cellular Architecture](../04-cellular-architecture/README.md)*

## 🔗 Related Concepts

| Module | Topic | Connection |
|--------|-------|------------|
| [Network Security (Module 09)](../09-network-security/README.md) | Access Control | 802.1X/EAP |
| [Network Security (Module 09)](../09-network-security/README.md) | Crypto | WPA3 crypto |
| [Data Link Layer (Module 04)](../04-data-link-layer/README.md) | Ethernet | Wired vs wireless |
| [Physical Layer (Module 03)](../03-physical-layer/README.md) | Modulation | QAM/OFDMA |


<div align="center">
**[⬆ Back to Top](#wi-fi-security-wep-wpa-wpa2-wpa3)** | **[📖 Module Index](../README.md)** | **[← Previous](../02-wifi-evolution/README.md)** | **[Next →](../04-cellular-architecture/README.md)**
</div>
