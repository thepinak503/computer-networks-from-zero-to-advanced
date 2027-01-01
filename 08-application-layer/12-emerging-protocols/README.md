# Emerging Protocols — gRPC, GraphQL, MQTT, CoAP

> **Module 08** | **Topic 12** | **Status**: 📋 Planned

---

## Navigation

[Home](../../README.md) > [Module 08](../README.md) > **Emerging Protocols**

| Previous | Module Index | Next |
|----------|--------------|------|
| [← Streaming & Real-Time](../11-streaming-realtime/README.md) | [Module 08: Application Layer](../README.md) | — |

---

## Related Topics

- [HTTP Versions](../03-http-versions/README.md) — HTTP/2, HTTP/3 foundations
- [TLS/SSL](../04-tls-ssl/README.md) — Transport security
- [Network Management](../09-network-management/README.md) — gNMI, NETCONF
- [Module 15: Modern Internet Architecture](../../15-modern-internet-architecture/README.md) — Service mesh, APIs
- [Module 16: Advanced Networking](../../16-advanced-networking/README.md) — gRPC, gNMI, P4Runtime

---

## Overview

Modern applications demand new communication patterns beyond traditional request-response. This topic covers gRPC (high-performance RPC), GraphQL (flexible query), MQTT (lightweight pub/sub for IoT), and CoAP (constrained REST for IoT).

---

## Learning Objectives

- [ ] Explain gRPC: HTTP/2, protobuf, streaming, code generation
- [ ] Describe GraphQL: schema, queries, mutations, subscriptions
- [ ] Understand MQTT: publish/subscribe, QoS, retained messages, MQTT 5.0
- [ ] Explain CoAP: REST for constrained, DTLS, observe, block-wise
- [ ] Compare protocols: latency, overhead, use cases
- [ ] Analyze service mesh integration (Envoy, Istio)
- [ ] Understand protocol evolution: gRPC-Web, GraphQL over WebSocket, MQTT over WebSocket

---

## 1. gRPC — Google Remote Procedure Call

### Architecture

```mermaid
graph TB
    Client[gRPC Client] --> Stub[Generated Stub]
    Stub --> Runtime[gRPC Runtime]
    Runtime --> HTTP2[HTTP/2 Transport]
    HTTP2 --> TLS[TLS]
    TLS --> Network[Network]
    
    Network --> TLS2[TLS]
    TLS2 --> HTTP2_2[HTTP/2]
    HTTP2_2 --> Runtime2[gRPC Runtime]
    Runtime2 --> Server[Server Implementation]
```

### Protocol Stack

```
gRPC Application
    ↓
Protocol Buffers (Serialization)
    ↓
HTTP/2 (Multiplexing, Framing, Flow Control)
    ↓
TLS (Encryption, Authentication)
    ↓
TCP
```

### Protobuf Schema (proto3)

```protobuf
syntax = "proto3";

package user.v1;

service UserService {
  // Unary RPC
  rpc GetUser(GetUserRequest) returns (User);
  
  // Server streaming
  rpc ListUsers(ListUsersRequest) returns (stream User);
  
  // Client streaming
  rpc CreateUsers(stream CreateUserRequest) returns (CreateUsersResponse);
  
  // Bidirectional streaming
  rpc Chat(stream Message) returns (stream Message);
}

message User {
  string id = 1;
  string name = 2;
  string email = 3;
  repeated string roles = 4;
  google.protobuf.Timestamp created_at = 5;
}

message GetUserRequest {
  string id = 1;
}

message ListUsersRequest {
  int32 page_size = 1;
  string page_token = 2;
}
```

### gRPC vs REST

| Aspect | gRPC | REST |
|--------|------|------|
| **Contract** | Protobuf (binary, schema-first) | OpenAPI (JSON, optional) |
| **Transport** | HTTP/2 (required) | HTTP/1.1 or HTTP/2 |
| **Serialization** | Binary (protobuf) | JSON (text) |
| **Performance** | High (multiplexing, binary) | Lower (text, HOL blocking) |
| **Streaming** | Native (4 modes) | Not native (SSE, WebSocket) |
| **Browser Support** | gRPC-Web (proxy) | Native |
| **Code Gen** | Multi-language (built-in) | OpenAPI generators |
| **Debugging** | Harder (binary) | Easier (human-readable) |

### gRPC Streaming Modes

```mermaid
graph TB
    Unary[Unary<br/>Request → Response]
    ServerStream[Server Streaming<br/>Request → Stream<Response>]
    ClientStream[Client Streaming<br/>Stream<Request> → Response]
    BidiStream[Bidirectional<br/>Stream<Request> ↔ Stream<Response>]
```

### gRPC-Web (Browser Support)

```mermaid
graph LR
    Browser[Browser<br/>gRPC-Web Client] --> Envoy[Envoy Proxy<br/>gRPC-Web → gRPC]
    Envoy --> Backend[gRPC Backend]
    
    Browser -.->|Text/Binary| Envoy
    Envoy -.->|HTTP/2| Backend
```

---

## 2. GraphQL — Query Language for APIs

### Core Concepts

```mermaid
graph TB
    Client[Client] --> Query[Query/Mutation/Subscription]
    Query --> Schema[Schema<br/>Type Definitions]
    Schema --> Resolvers[Resolvers<br/>Data Fetching]
    Resolvers --> Sources[Data Sources<br/>DB, REST, gRPC, etc.]
```

### Schema Definition

```graphql
type User {
  id: ID!
  name: String!
  email: String!
  posts: [Post!]!
  profile: Profile
}

type Post {
  id: ID!
  title: String!
  content: String!
  author: User!
  comments: [Comment!]!
}

type Profile {
  bio: String
  avatarUrl: String
}

type Query {
  user(id: ID!): User
  users(filter: UserFilter, pagination: Pagination): UserConnection!
  me: User
}

type Mutation {
  createUser(input: CreateUserInput!): User!
  updateUser(id: ID!, input: UpdateUserInput!): User!
  deleteUser(id: ID!): Boolean!
}

type Subscription {
  userCreated: User!
  postUpdated(id: ID!): Post!
}

input UserFilter {
  nameContains: String
  emailDomain: String
}

input Pagination {
  first: Int
  after: String
  last: Int
  before: String
}

type UserConnection {
  edges: [UserEdge!]!
  pageInfo: PageInfo!
}

type UserEdge {
  node: User!
  cursor: String!
}

type PageInfo {
  hasNextPage: Boolean!
  hasPreviousPage: Boolean!
  startCursor: String
  endCursor: String
}
```

### Query Example

```graphql
query GetUserWithPosts($userId: ID!) {
  user(id: $userId) {
    id
    name
    email
    posts(first: 5, orderBy: CREATED_AT_DESC) {
      edges {
        node {
          id
          title
          createdAt
          comments(first: 3) {
            edges {
              node {
                content
                author {
                  name
                }
              }
            }
          }
        }
      }
    }
  }
}
```

### GraphQL over WebSocket (Subscriptions)

```mermaid
sequenceDiagram
    Client->>Server: Connection Init
    Server->>Client: Connection Ack
    Client->>Server: Start (Subscription Query)
    Server->>Client: Data (Initial)
    Note over Client,Server: Event occurs
    Server->>Client: Data (Update)
    Client->>Server: Stop
```

### GraphQL vs REST

| Aspect | GraphQL | REST |
|--------|---------|------|
| **Fetching** | Single request, exact data | Multiple endpoints, over/under-fetch |
| **Versioning** | Schema evolution (deprecate fields) | URL versioning |
| **Caching** | Complex (normalized cache) | Simple (HTTP cache) |
| **Real-time** | Subscriptions | WebSocket/SSE |
| **Learning Curve** | Higher | Lower |
| **Tooling** | Apollo, Relay, urql | Universal |

---

## 3. MQTT — Message Queuing Telemetry Transport

### Architecture (Publish/Subscribe)

```mermaid
graph TB
    Pub1[Publisher 1] --> Broker[MQTT Broker]
    Pub2[Publisher 2] --> Broker
    Pub3[Publisher 3] --> Broker
    
    Broker --> Sub1[Subscriber 1]
    Broker --> Sub2[Subscriber 2]
    Broker --> Sub3[Subscriber 3]
    
    Topic[Topic: sensors/temperature/room1] -.-> Broker
```

### MQTT Packet Structure

```mermaid
graph TB
    Packet[MQTT Packet] --> Fixed[Fixed Header<br/>1-5 bytes]
    Packet --> Variable[Variable Header<br/>Optional]
    Packet --> Payload[Payload<br/>Optional]
    
    Fixed --> Type[Packet Type<br/>4 bits]
    Fixed --> Flags[Flags<br/>4 bits]
    Fixed --> Length[Remaining Length<br/>Variable 1-4 bytes]
```

### MQTT 3.1.1 vs 5.0

| Feature | 3.1.1 | 5.0 |
|---------|-------|-----|
| **Session Expiry** | No | Yes |
| **Message Expiry** | No | Yes |
| **Reason Codes** | Limited | Comprehensive |
| **User Properties** | No | Yes (key-value) |
| **Topic Aliases** | No | Yes |
| **Shared Subscriptions** | No | Yes (`$share/group/topic`) |
| **Request/Response** | No | Yes (response topic, correlation data) |
| **Will Delay** | No | Yes |

### QoS Levels

| QoS | Name | Delivery | Overhead |
|-----|------|----------|----------|
| **0** | At most once | Fire and forget | Lowest |
| **1** | At least once | Acknowledged (PUBACK) | Medium |
| **2** | Exactly once | Four-part handshake | Highest |

### MQTT Topics

```
# Hierarchy
sensors/+/temperature     # Single level wildcard
sensors/#                 # Multi-level wildcard

# Reserved
$SYS/broker/clients/active
$SYS/broker/messages/received

# Shared subscription
$share/group1/sensors/+/temperature
```

### MQTT Packet Types

| Type | Value | Direction | Purpose |
|------|-------|-----------|---------|
| CONNECT | 1 | C→S | Connect |
| CONNACK | 2 | S→C | Connect ack |
| PUBLISH | 3 | Both | Publish message |
| PUBACK | 4 | Both | QoS 1 ack |
| PUBREC | 5 | Both | QoS 2 part 1 |
| PUBREL | 6 | Both | QoS 2 part 2 |
| PUBCOMP | 7 | Both | QoS 2 complete |
| SUBSCRIBE | 8 | C→S | Subscribe |
| SUBACK | 9 | S→C | Subscribe ack |
| UNSUBSCRIBE | 10 | C→S | Unsubscribe |
| UNSUBACK | 11 | S→C | Unsubscribe ack |
| PINGREQ | 12 | C→S | Keepalive |
| PINGRESP | 13 | S→C | Keepalive ack |
| DISCONNECT | 14 | C→S | Disconnect |
| AUTH | 15 | Both | Extended auth (5.0) |

---

## 4. CoAP — Constrained Application Protocol (RFC 7252)

### Overview

- **REST for constrained devices** (IoT, 6LoWPAN)
- **UDP** with reliability layer
- **DTLS** for security
- **Binary encoding** (compact)

### CoAP Message Format

```mermaid
graph TB
    CoAP[CoAP Message] --> Ver[Ver: 01<br/>2 bits]
    CoAP --> T[T: Type<br/>2 bits]
    CoAP --> TKL[TKL: Token Length<br/>4 bits]
    CoAP --> Code[Code: Method/Response<br/>8 bits]
    CoAP --> MID[Message ID<br/>16 bits]
    CoAP --> Token[Token<br/>0-8 bytes]
    CoAP --> Options[Options<br/>Variable]
    CoAP --> Payload[Payload<br/>Optional]
```

### CoAP Methods

| Code | Method | Description |
|------|--------|-------------|
| 0.01 | GET | Retrieve |
| 0.02 | POST | Create |
| 0.03 | PUT | Update/replace |
| 0.04 | DELETE | Delete |

### CoAP Response Codes

| Class | Code | Meaning |
|-------|------|---------|
| **2.xx** | Success | 2.01 Created, 2.02 Deleted, 2.03 Valid, 2.04 Changed, 2.05 Content |
| **4.xx** | Client Error | 4.00 Bad Request, 4.01 Unauthorized, 4.04 Not Found, 4.05 Method Not Allowed |
| **5.xx** | Server Error | 5.00 Internal Error, 5.01 Not Implemented, 5.03 Service Unavailable |

### CoAP Options (Key)

| Number | Name | Purpose |
|--------|------|---------|
| 1 | If-Match | ETag match |
| 3 | Uri-Host | Host header |
| 4 | ETag | Entity tag |
| 5 | If-None-Match | ETag not match |
| 7 | Uri-Port | Port |
| 8 | Location-Path | Location path |
| 11 | Uri-Path | Path segment |
| 12 | Content-Format | Media type |
| 14 | Max-Age | Cache time |
| 15 | Uri-Query | Query string |
| 17 | Accept | Content negotiation |
| 20 | Location-Query | Location query |
| 23 | Block2 | Block-wise transfer (GET) |
| 27 | Block1 | Block-wise transfer (POST/PUT) |
| 35 | Proxy-Uri | Proxy URI |
| 39 | Proxy-Scheme | Proxy scheme |
| 60 | Size1 | Size estimate |

### CoAP Features

| Feature | Description |
|---------|-------------|
| **Confirmable (CON)** | Requires ACK, retransmission |
| **Non-confirmable (NON)** | Fire and forget |
| **ACK** | Acknowledgment |
| **RST** | Reset (reject) |
| **Observe** | Server pushes updates (RFC 7641) |
| **Block-wise** | Fragment large payloads |
| **Multicast** | Group communication |
| **DTLS** | Security (PSK, RPK, X.509) |

---

## 5. MQTT vs CoAP Comparison

| Aspect | MQTT | CoAP |
|--------|------|------|
| **Transport** | TCP | UDP |
| **Pattern** | Pub/Sub | Request/Response |
| **Broker** | Required | Not required |
| **QoS** | 3 levels | CON/NON |
| **Security** | TLS | DTLS |
| **Overhead** | ~2 bytes min | ~4 bytes min |
| **Discovery** | Topic-based | .well-known/core |
| **Caching** | Retained messages | Max-Age, ETag |
| **Suitability** | Reliable networks | Constrained, lossy |

---

## 6. Protocol Selection Guide

```mermaid
graph TD
    Start[Choose Protocol] --> Internal{Internal<br/>Service-to-Service?}
    Internal -->|Yes| Perf{Need Streaming<br/>& Performance?}
    Perf -->|Yes| gRPC[gRPC]
    Perf -->|No| GraphQL[GraphQL<br/>(flexible queries)]
    Internal -->|No| Public{Public API?}
    Public -->|Yes| Web{Web Client?}
    Web -->|Yes| GraphQLWeb[GraphQL or REST]
    Web -->|No| Mobile{Mobile/IoT?}
    Mobile -->|Yes| MQTTIoT[MQTT/CoAP]
    Mobile -->|No| RESTAPI[REST]
    Start --> IoT{IoT Device?}
    IoT -->|Yes| Constrained{Constrained<br/>(6LoWPAN)?}
    Constrained -->|Yes| CoAP[CoAP]
    Constrained -->|No| MQTTIoT2[MQTT]
    IoT -->|No| Realtime{Real-time<br/>Web App?}
    Realtime -->|Yes| WebRTC[WebRTC or gRPC-Web]
    Realtime -->|No| GraphQLSub[GraphQL Subscription]
```

---

## 7. Service Mesh Integration

### Envoy + gRPC

```yaml
# Envoy gRPC config
static_resources:
  listeners:
  - name: grpc_listener
    address:
      socket_address:
        address: 0.0.0.0
        port_value: 9000
    filter_chains:
    - filters:
      - name: envoy.filters.network.http_connection_manager
        typed_config:
          "@type": type.googleapis.com/envoy.extensions.filters.network.http_connection_manager.v3.HttpConnectionManager
          stat_prefix: grpc
          route_config:
            name: grpc_route
            virtual_hosts:
            - name: grpc_service
              domains: ["*"]
              routes:
              - match:
                  prefix: "/"
                  grpc: {}
                route:
                  cluster: grpc_backend
          http_filters:
          - name: envoy.filters.http.router
  clusters:
  - name: grpc_backend
    type: STRICT_DNS
    lb_policy: ROUND_ROBIN
    http2_protocol_options: {}
    load_assignment:
      cluster_name: grpc_backend
      endpoints:
      - lb_endpoints:
        - endpoint:
            address:
              socket_address:
                address: grpc-service
                port_value: 50051
```

### Istio + gRPC

```yaml
# DestinationRule for gRPC load balancing
apiVersion: networking.istio.io/v1beta1
kind: DestinationRule
metadata:
  name: grpc-service
spec:
  host: grpc-service
  trafficPolicy:
    loadBalancer:
      simple: LEAST_REQUEST
    connectionPool:
      http:
        h2UpgradePolicy: UPGRADE
        http2MaxRequests: 1000
```

---

## Summary

| Protocol | Style | Transport | Best For |
|----------|-------|-----------|----------|
| **gRPC** | RPC | HTTP/2 | Internal services, streaming, polyglot |
| **GraphQL** | Query | HTTP/WS | Flexible APIs, public, mobile |
| **MQTT** | Pub/Sub | TCP | IoT, messaging, unreliable networks |
| **CoAP** | REST | UDP | Constrained IoT, 6LoWPAN |
| **WebRTC** | P2P Media | UDP | Browser real-time (video, data) |
| **gRPC-Web** | RPC | HTTP/1.1/2 | Browser gRPC clients |

---

## Further Reading

- [gRPC Documentation](https://grpc.io/docs/)
- [Protocol Buffers](https://protobuf.dev/)
- [GraphQL Specification](https://spec.graphql.org/)
- [MQTT 5.0 Specification](https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html)
- [RFC 7252](https://tools.ietf.org/html/rfc7252) — CoAP
- [RFC 7641](https://tools.ietf.org/html/rfc7641) — CoAP Observe
- [RFC 8323](https://tools.ietf.org/html/rfc8323) — CoAP over TCP/TLS/WebSockets
- [Envoy gRPC](https://www.envoyproxy.io/docs/envoy/latest/configuration/http/http_filters/grpc_json_transcoder_filter)
- [Istio Traffic Management](https://istio.io/latest/docs/tasks/traffic-management/)

---

## Navigation

| Previous | Module Index | Next |
|----------|--------------|------|
| [← Streaming & Real-Time](../11-streaming-realtime/README.md) | [Module 08: Application Layer](../README.md) | — |