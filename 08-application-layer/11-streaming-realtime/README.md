# Streaming & Real-Time — RTP/RTCP, RTSP, WebRTC

> **Module 08** | **Topic 11** | **Status**: 📋 Planned

---

## Navigation

[Home](../../README.md) > [Module 08](../README.md) > **Streaming & Real-Time**

| Previous | Module Index | Next |
|----------|--------------|------|
| [← Directory Services](../10-directory-services/README.md) | [Module 08: Application Layer](../README.md) | [Emerging Protocols →](../12-emerging-protocols/README.md) |

---

## Related Topics

- [Module 07: Transport Layer](../../07-transport-layer/README.md) — UDP, QUIC foundations
- [Module 10: Wireless & Mobile Networks](../../10-wireless-and-mobile-networks/README.md) — Wireless streaming challenges
- [Module 12: Network Performance](../../12-network-performance/README.md) — QoS, congestion control
- [Module 15: Modern Internet Architecture](../../15-modern-internet-architecture/README.md) — CDNs, edge streaming

---

## Overview

Real-time streaming protocols enable live video, audio, and interactive communication over IP networks. This topic covers the foundational RTP/RTCP, the control protocol RTSP, and the browser-native WebRTC stack.

---

## Learning Objectives

- [ ] Explain RTP: packet format, timestamping, payload types
- [ ] Describe RTCP: sender/receiver reports, SDES, feedback
- [ ] Understand RTSP: session control, interleaved data
- [ ] Explain WebRTC architecture: ICE, STUN, TURN, DTLS-SRTP
- [ ] Compare HLS, DASH, CMAF for adaptive streaming
- [ ] Analyze latency vs quality trade-offs
- [ ] Describe congestion control for real-time media (GCC, Scream)

---

## 1. RTP — Real-time Transport Protocol (RFC 3550)

### RTP Packet Format

```mermaid
graph TB
    RTP[RTP Packet] --> V[V=2<br/>2 bits]
    RTP --> P[P: Padding<br/>1 bit]
    RTP --> X[X: Extension<br/>1 bit]
    RTP --> CC[CC: CSRC Count<br/>4 bits]
    RTP --> M[M: Marker<br/>1 bit]
    RTP --> PT[PT: Payload Type<br/>7 bits]
    RTP --> Seq[Sequence Number<br/>16 bits]
    RTP --> TS[Timestamp<br/>32 bits]
    RTP --> SSRC[SSRC<br/>32 bits]
    RTP --> CSRC[CSRC List<br/>0-15 × 32 bits]
    RTP --> Ext[Extension Header<br/>Optional]
    RTP --> Payload[Payload<br/>Variable]
    RTP --> Pad[Padding<br/>If P=1]
```

### Key Fields

| Field | Purpose |
|-------|---------|
| **Version (V)** | Always 2 |
| **Padding (P)** | Last byte contains pad count |
| **Extension (X)** | Extension header present |
| **CSRC Count (CC)** | Number of contributing sources |
| **Marker (M)** | Frame boundary, speaker change |
| **Payload Type (PT)** | Format of payload (see table) |
| **Sequence Number** | Incremented per packet, detects loss |
| **Timestamp** | Sampling instant (media clock rate) |
| **SSRC** | Synchronization Source — unique stream ID |
| **CSRC** | Contributing Sources (mixer) |

### Common Payload Types

| PT | Encoding | Clock Rate | Channels |
|----|----------|------------|----------|
| 0 | PCMU (G.711 μ-law) | 8000 | 1 |
| 3 | GSM | 8000 | 1 |
| 8 | PCMA (G.711 A-law) | 8000 | 1 |
| 9 | G.722 | 8000 | 1 |
| 18 | G.729 | 8000 | 1 |
| 96-127 | Dynamic (H.264, VP8, Opus, etc.) | Varies | Varies |

**Dynamic PT mapping via SDP:**
```
a=rtpmap:96 H264/90000
a=rtpmap:111 opus/48000/2
a=fmtp:111 minptime=10;useinbandfec=1
```

### RTP Header Extensions

| Extension | URI | Purpose |
|-----------|-----|---------|
| **Abs Send Time** | `urn:ietf:params:rtp-hdrext:toffset` | Sender absolute timestamp |
| **Transport-wide CC** | `urn:ietf:params:rtp-hdrext:transport-wide-cc` | Congestion control |
| **Audio Level** | `urn:ietf:params:rtp-hdrext:ssrc-audio-level` | Voice activity |
| **Video Orientation** | `urn:ietf:params:rtp-hdrext:video-orientation` | Rotation |
| **Mid (Stream ID)** | `urn:ietf:params:rtp-hdrext:mid` | Multiplexing (BUNDLE) |
| **RID (RTP Stream ID)** | `urn:ietf:params:rtp-hdrext:rid` | Simulcast |

---

## 2. RTCP — RTP Control Protocol

### RTCP Packet Types

| Type | Value | Purpose |
|------|-------|---------|
| **SR** | 200 | Sender Report |
| **RR** | 201 | Receiver Report |
| **SDES** | 202 | Source Description |
| **BYE** | 203 | Goodbye |
| **APP** | 204 | Application-defined |
| **RTPFB** | 205 | Transport-layer Feedback |
| **PSFB** | 206 | Payload-specific Feedback |
| **XR** | 207 | Extended Reports |

### Sender Report (SR)

```
NTP Timestamp (64-bit) — Wall clock when report sent
RTP Timestamp (32-bit) — Corresponding RTP timestamp
Sender's Packet Count (32-bit) — Total RTP packets sent
Sender's Octet Count (32-bit) — Total payload octets sent
```

### Receiver Report (RR)

```
SSRC of source
Fraction Lost (8-bit) — Fraction since last report
Cumulative Packets Lost (24-bit)
Extended Highest Sequence (32-bit)
Interarrival Jitter (32-bit) — Statistical variance
Last SR Timestamp (32-bit) — NTP time of last SR from this source
Delay Since Last SR (32-bit)
```

### RTCP Feedback (RFC 4585)

| Feedback Type | Purpose |
|---------------|---------|
| **NACK** | Negative ACK — request retransmission |
| **TMMBR/TMMBN** | Temporary Max Media Bit Rate |
| **REMB** | Receiver Estimated Max Bitrate |
| **FIR** | Full Intra Request (keyframe) |
| **PLR** | Picture Loss Recovery |
| **TSTR** | Temporal-Spatial Trade-off Request |

---

## 3. RTSP — Real Time Streaming Protocol (RFC 7826)

### RTSP Architecture

```mermaid
sequenceDiagram
    participant Client
    participant Server
    
    Client->>Server: OPTIONS rtsp://server/media
    Server->>Client: 200 OK (Public: DESCRIBE, SETUP, PLAY, PAUSE, TEARDOWN)
    
    Client->>Server: DESCRIBE rtsp://server/media
    Server->>Client: 200 OK (SDP)
    
    Client->>Server: SETUP rtsp://server/media/track1
    Client->>Server: Transport: RTP/AVP;unicast;client_port=5000-5001
    Server->>Client: 200 OK (Session: 12345; Transport: server_port=6000-6001)
    
    Client->>Server: PLAY rtsp://server/media Session: 12345
    Client->>Server: Range: npt=0-
    Server->>Client: 200 OK (RTP-Info: url=...;seq=1;rtptime=0)
    
    Note over Client,Server: RTP/RTCP streams flow
    
    Client->>Server: PAUSE rtsp://server/media Session: 12345
    Server->>Client: 200 OK
    
    Client->>Server: TEARDOWN rtsp://server/media Session: 12345
    Server->>Client: 200 OK
```

### RTSP Methods

| Method | Purpose |
|--------|---------|
| **OPTIONS** | Get supported methods |
| **DESCRIBE** | Get session description (SDP) |
| **SETUP** | Configure transport (ports, mode) |
| **PLAY** | Start playback |
| **PAUSE** | Pause playback |
| **TEARDOWN** | End session |
| **GET_PARAMETER** | Get parameter value |
| **SET_PARAMETER** | Set parameter value |
| **REDIRECT** | Redirect to another server |

### Transport Modes

```
# Unicast RTP/UDP
Transport: RTP/AVP;unicast;client_port=5000-5001;server_port=6000-6001

# Multicast
Transport: RTP/AVP;multicast;destination=239.255.1.1;port=5000-5001;ttl=16

# Interleaved (RTP over RTSP TCP)
Transport: RTP/AVP/TCP;interleaved=0-1
```

---

## 4. WebRTC — Web Real-Time Communication

### Architecture

```mermaid
graph TB
    subgraph "WebRTC Stack"
        App[Application]
        API[WebRTC API<br/>RTCPeerConnection, MediaStream]
        Signaling[Signaling<br/>Offer/Answer + ICE Candidates]
        
        subgraph "Media Engine"
            Capture[Capture<br/>getUserMedia]
            Encode[Encode<br/>VP8/VP9/H.264/AV1, Opus]
            RTP[RTP/RTCP<br/>SRTP]
        end
        
        subgraph "Transport"
            ICE[ICE<br/>Candidate Gathering]
            STUN[STUN<br/>Binding]
            TURN[TURN<br/>Relay]
            DTLS[DTLS-SRTP<br/>Key Exchange]
        end
        
        subgraph "Network"
            UDP[UDP]
            TCP[TCP (TURN)]
        end
    end
    
    App --> API
    API --> Signaling
    API --> Capture
    Capture --> Encode
    Encode --> RTP
    RTP --> DTLS
    DTLS --> ICE
    ICE --> STUN
    ICE --> TURN
    ICE --> UDP
    TURN --> TCP
```

### Signaling (SDP Offer/Answer)

```sdp
v=0
o=- 1234567890 2 IN IP4 192.0.2.1
s=WebRTC Session
t=0 0
a=group:BUNDLE 0 1
a=msid-semantic: WMS stream1

m=video 9 UDP/TLS/RTP/SAVPF 96 97 98
c=IN IP4 0.0.0.0
a=rtcp:9 IN IP4 0.0.0.0
a=ice-ufrag:abc123
a=ice-pwd:def456ghi789
a=fingerprint:sha-256 AA:BB:CC:...
a=setup:actpass
a=mid:0
a=sendrecv
a=rtpmap:96 VP8/90000
a=rtpmap:97 VP9/90000
a=rtpmap:98 H264/90000
a=rtcp-fb:96 goog-remb
a=rtcp-fb:96 transport-cc
a=rtcp-fb:96 ccm fir
a=rtcp-fb:96 nack
a=rtcp-fb:96 nack pli

m=audio 9 UDP/TLS/RTP/SAVPF 111
c=IN IP4 0.0.0.0
a=rtcp:9 IN IP4 0.0.0.0
a=ice-ufrag:abc123
a=ice-pwd:def456ghi789
a=fingerprint:sha-256 AA:BB:CC:...
a=setup:actpass
a=mid:1
a=sendrecv
a=rtpmap:111 opus/48000/2
a=fmtp:111 minptime=10;useinbandfec=1
a=rtcp-fb:111 transport-cc
a=rtcp-fb:111 ccm fir
```

### ICE — Interactive Connectivity Establishment

```mermaid
graph TB
    Candidate[Candidate Gathering] --> Types
    Types --> Host[Host<br/>Local IP:Port]
    Types --> ServerReflexive[Server Reflexive<br/>STUN: Public IP:Port]
    Types --> PeerReflexive[Peer Reflexive<br/>From peer]
    Types --> Relayed[Relayed<br/>TURN: Relay IP:Port]
    
    Candidate --> Priority[Priority Calculation]
    Priority --> Pair[Candidate Pairs]
    Pair --> Connectivity[Connectivity Checks]
    Connectivity --> STUNBind[STUN Binding Requests]
    Connectivity --> Nomination[Nominated Pair]
    Nomination --> Selected[Selected Pair]
```

### TURN — Traversal Using Relays around NAT

```mermaid
sequenceDiagram
    participant Client
    participant TURN Server
    participant Peer
    
    Client->>TURN Server: Allocate Request
    TURN Server-->>Client: Allocate Response (Relayed Address)
    
    Client->>Peer: Send Candidate (Relayed)
    Peer->>Client: Connectivity Check
    
    Client->>TURN Server: Send Indication (Peer data)
    TURN Server->>Peer: Data Indication
    
    Peer->>TURN Server: Send Indication (Client data)
    TURN Server->>Client: Data Indication
```

### DTLS-SRTP

- DTLS handshake over UDP (same port as RTP)
- Derives SRTP keys from DTLS master secret
- Provides encryption, authentication, integrity
- Perfect forward secrecy (ephemeral keys)

---

## 5. Adaptive Streaming (HLS, DASH, CMAF)

### HLS — HTTP Live Streaming (Apple)

```
Master Playlist (master.m3u8)
#EXTM3U
#EXT-X-STREAM-INF:BANDWIDTH=800000,RESOLUTION=640x360,CODECS="avc1.4d401e,mp4a.40.2"
stream_360p.m3u8
#EXT-X-STREAM-INF:BANDWIDTH=1500000,RESOLUTION=1280x720,CODECS="avc1.4d401f,mp4a.40.2"
stream_720p.m3u8

Media Playlist (stream_720p.m3u8)
#EXTM3U
#EXT-X-TARGETDURATION:6
#EXTINF:6.0,
segment_001.ts
#EXTINF:6.0,
segment_002.ts
#EXTINF:6.0,
segment_003.ts
```

### DASH — Dynamic Adaptive Streaming over HTTP (MPEG-DASH)

```xml
<!-- MPD (Media Presentation Description) -->
<MPD xmlns="urn:mpeg:dash:schema:mpd:2011" minBufferTime="PT2S" profiles="urn:mpeg:dash:profile:isoff-live:2011">
  <Period>
    <AdaptationSet mimeType="video/mp4" segmentAlignment="true">
      <Representation id="360p" bandwidth="800000" width="640" height="360" codecs="avc1.4d401e">
        <SegmentTemplate timescale="90000" duration="540000" media="video_360p_$Number$.m4s" initialization="video_360p_init.m4s"/>
      </Representation>
      <Representation id="720p" bandwidth="1500000" width="1280" height="720" codecs="avc1.4d401f">
        <SegmentTemplate timescale="90000" duration="540000" media="video_720p_$Number$.m4s" initialization="video_720p_init.m4s"/>
      </Representation>
    </AdaptationSet>
  </Period>
</MPD>
```

### CMAF — Common Media Application Format

- Single segment format (fMP4) for both HLS and DASH
- Enables single encoding, dual packaging
- Low-latency CMAF (LHLS, LL-DASH) with partial segments

---

## 6. Congestion Control for Real-Time Media

### Google Congestion Control (GCC)

```mermaid
graph TB
    Sender[Sender] --> Link[Network]
    Link --> Receiver[Receiver]
    Receiver --> Feedback[RTCP Transport-CC<br/>Arrival times, ECN]
    Feedback --> Sender
    
    Sender --> Controller[Controller]
    Controller --> Arrival[Arrival Time Filter]
    Controller --> Delay[Delay Gradient]
    Controller --> Loss[Loss Rate]
    Controller --> Rate[Target Bitrate]
```

### Scream (SCReAM) — Self-Clocked Rate Adaptation for Multimedia

- Receiver-driven
- Uses RTCP feedback
- Competes fairly with TCP

### Comparison

| Algorithm | Sender/Receiver | Feedback | Use Case |
|-----------|-----------------|----------|----------|
| **GCC** | Sender | Transport-CC | WebRTC (Chrome) |
| **Scream** | Receiver | RTCP | WebRTC (Firefox), conferencing |
| **NADA** | Sender | RTT + Loss | Real-time video |
| **BBR** | Sender | RTT + Delivery Rate | Not for real-time (latency) |

---

## 7. Latency Comparison

| Technology | Typical Latency | Use Case |
|------------|-----------------|----------|
| **Traditional HLS/DASH** | 10-30 seconds | VOD, live TV |
| **Low-Latency HLS/DASH** | 2-5 seconds | Live sports |
| **CMAF Low Latency** | 1-3 seconds | Live events |
| **WebRTC** | < 500 ms | Video calls, gaming |
| **SRT (Secure Reliable Transport)** | 100-500 ms | Contribution, backhaul |
| **RIST (Reliable Internet Stream Transport)** | 100-500 ms | Professional contribution |

---

## Summary

| Protocol | Layer | Purpose | Key Feature |
|----------|-------|---------|-------------|
| **RTP** | Application | Media transport | Timestamp, sequence, SSRC |
| **RTCP** | Application | Quality/control | SR/RR, feedback, SDES |
| **RTSP** | Application | Session control | DESCRIBE, SETUP, PLAY |
| **WebRTC** | Browser API | Real-time comm | ICE, DTLS-SRTP, SRTP |
| **HLS/DASH** | HTTP | Adaptive streaming | Manifest + segments |
| **SRT/RIST** | UDP | Contribution | ARQ, encryption |

---

## Further Reading

- [RFC 3550](https://tools.ietf.org/html/rfc3550) — RTP/RTCP
- [RFC 4585](https://tools.ietf.org/html/rfc4585) — RTCP Feedback
- [RFC 7826](https://tools.ietf.org/html/rfc7826) — RTSP 2.0
- [WebRTC Specification](https://w3c.github.io/webrtc-pc/)
- [RFC 8445](https://tools.ietf.org/html/rfc8445) — ICE
- [RFC 5766](https://tools.ietf.org/html/rfc5766) — TURN
- [RFC 5764](https://tools.ietf.org/html/rfc5764) — DTLS-SRTP
- [SRT Protocol](https://github.com/Haivision/srt)
- [RIST Specification](https://www.ristforum.org/specification/)

---

## Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [← Directory Services](../10-directory-services/README.md) | [Module 08: Application Layer](../README.md) | [Emerging Protocols →](../12-emerging-protocols/README.md) |