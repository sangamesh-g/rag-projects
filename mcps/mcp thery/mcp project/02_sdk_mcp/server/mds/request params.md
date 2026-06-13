Message 1: Client → Server

protocolVersion
"protocolVersion":"2025-03-26"

This is MCP version.

Not SDK version.

Not Python package version.

Protocol version.

Think:

HTTP/1.1
HTTP/2
HTTP/3

Same idea.

capabilities
"capabilities":{}

Client capabilities.

Client says:

I don't advertise any special features.
clientInfo
"clientInfo":{
  "name":"test",
  "version":"1.0"
}

Client identifies itself.

Examples:

{
  "name":"Claude Desktop"
}
---
Message 2: Server → Client

capabilities
{
  "experimental":{},
  "resources":{
      "subscribe":false,
      "listChanged":false
  },
  "tools":{
      "listChanged":false
  }
}

This is extremely important.

The server is advertising features.

resources.subscribe
"subscribe":false

Means:

Client cannot subscribe to resource updates.

No push notifications.

Example unsupported:

resource://notes/all changed

Automatically notifying clients.

resources.listChanged
"listChanged":false

Means:

Server won't notify
when resource list changes.
tools.listChanged
"listChanged":false

Means:

Tool list is static.

No dynamic tool creation.

Example unsupported:

create new tool at runtime

and notify clients.

serverInfo
"serverInfo":{
  "name":"notes-server",
  "version":"1.0.0"
}

This came from:

Server(
    name="notes-server",
    version="1.0.0"
)

The SDK generated this automatically.
---
Message 3: Client → Server
now requesting for tools/lists take place
{
  "jsonrpc":"2.0",
  "id":2,
  "method":"tools/list",
  "params":{}
}
---
Message 4: Server → Client

{
  "result":{
      "tools":[...]
  }
}
---
---
# MCP Initialization: clientInfo and capabilities

## Purpose

Before any MCP tool or resource can be used, the client and server perform an initialization handshake.

The goal is:

1. Identify the client and server
2. Verify protocol compatibility
3. Advertise supported features
4. Negotiate optional capabilities

---

# Initialization Flow

Client:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "initialize",
  "params": {
    "protocolVersion": "2025-03-26",
    "capabilities": {},
    "clientInfo": {
      "name": "test",
      "version": "1.0"
    }
  }
}
```

Server:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "protocolVersion": "2025-03-26",
    "capabilities": {
      "resources": {
        "subscribe": false,
        "listChanged": false
      },
      "tools": {
        "listChanged": false
      }
    },
    "serverInfo": {
      "name": "notes-server",
      "version": "1.0.0"
    }
  }
}
```

---

# clientInfo

## Purpose

Identifies the client application.

Example:

```json
{
  "clientInfo": {
    "name": "Claude Desktop",
    "version": "0.8.0"
  }
}
```

or

```json
{
  "clientInfo": {
    "name": "LangChain Agent",
    "version": "1.0"
  }
}
```

or

```json
{
  "clientInfo": {
    "name": "VSCode",
    "version": "2.1"
  }
}
```

---

## Why It Exists

Allows the server to know who is connecting.

Example:

```text
Client A → Claude Desktop
Client B → VSCode Extension
Client C → LangChain Agent
```

A server may choose different behavior based on the client.

Example:

```python
if client_name == "Claude Desktop":
    ...
```

Most servers do not need this.

---

# serverInfo

## Purpose

Identifies the server.

Example:

```json
{
  "serverInfo": {
    "name": "notes-server",
    "version": "1.0.0"
  }
}
```

Generated from:

```python
Server(
    name="notes-server",
    version="1.0.0"
)
```

---

# Capabilities

## Purpose

Capabilities advertise supported MCP features.

Think:

```text
"I support these protocol features."
```

Capabilities are NOT actions.

Capabilities are protocol metadata.

---

# Client Capabilities

Sent by the client.

Example:

```json
{
  "capabilities": {}
}
```

Meaning:

```text
No optional capabilities advertised.
```

---

Example:

```json
{
  "capabilities": {
    "roots": {
      "listChanged": true
    }
  }
}
```

Meaning:

```text
Client supports roots.
Client can receive root change notifications.
```

---

# Server Capabilities

Sent by the server.

Example:

```json
{
  "capabilities": {
    "resources": {
      "subscribe": false,
      "listChanged": false
    },
    "tools": {
      "listChanged": false
    }
  }
}
```

Meaning:

```text
Supports resources.
Supports tools.
No subscriptions.
No change notifications.
```

---

# resources.subscribe

Controls resource subscriptions.

## false

```json
{
  "resources": {
    "subscribe": false
  }
}
```

Meaning:

```text
Client must poll.
Server will not push updates.
```

Flow:

```text
Client
  ↓
read_resource
  ↓
gets data

resource changes

nothing happens

client must call read_resource again
```

---

## true

```json
{
  "resources": {
    "subscribe": true
  }
}
```

Meaning:

```text
Client may subscribe.
Server may push updates.
```

Flow:

```text
Client subscribes
      ↓
resource changes
      ↓
server sends notification
```

---

# resources.listChanged

Controls notifications when available resources change.

## false

```json
{
  "resources": {
    "listChanged": false
  }
}
```

Meaning:

```text
Resource list is assumed static.
```

---

## true

```json
{
  "resources": {
    "listChanged": true
  }
}
```

Meaning:

```text
Server may notify clients when new resources appear.
```

Example:

```text
resource://notes/all
```

Later:

```text
resource://notes/archive
```

Server can notify clients automatically.

---

# tools.listChanged

Controls notifications when available tools change.

## false

```json
{
  "tools": {
    "listChanged": false
  }
}
```

Meaning:

```text
Tool list is static.
```

Suitable for:

```text
create_note
get_note
search_notes
update_note
delete_note
list_notes
```

---

## true

```json
{
  "tools": {
    "listChanged": true
  }
}
```

Meaning:

```text
Tool set can change dynamically.
```

Example:

```text
User installs plugin
      ↓
New tool appears
      ↓
Server notifies client
```

---

# Should My Notes Server Advertise Capabilities?

For your project:

```json
{
  "resources": {
    "subscribe": false,
    "listChanged": false
  },
  "tools": {
    "listChanged": false
  }
}
```

is completely correct.

Reason:

```text
Tools are static.
Resources are static.
No subscriptions needed.
```

---

# How Capabilities Differentiate Client A and Client B

Example:

Client A:

```json
{
  "capabilities": {
    "roots": {
      "listChanged": true
    }
  }
}
```

Client B:

```json
{
  "capabilities": {}
}
```

Server immediately knows:

```text
Client A supports root notifications.
Client B does not.
```

Therefore:

```text
Feature available for A.
Feature disabled for B.
```

---

# Important Interview Answer

What are MCP capabilities?

Capabilities are feature advertisements exchanged during initialization that allow clients and servers to discover which optional protocol features the other side supports before normal MCP operations begin.

They are used for capability negotiation, feature discovery, and protocol compatibility.

