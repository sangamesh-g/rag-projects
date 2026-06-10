# MCP Server Architecture

## Project Structure

```text
✓ models.py
✓ storage.py
✓ tools.py
✓ registry.py
✓ resources.py
✓ protocol.py
✓ transport.py
✓ server.py
```

---

# Complete Request Flow Example

## Incoming Request

STDIN receives:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/list"
}
```

---

## Step 1: Transport Layer

The transport reads raw data from STDIN.

```python
request = transport.read_message()
```

Returns:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/list"
}
```

**Responsibility:**

- Read bytes from STDIN
- Parse JSON
- Return Python dictionary

---

## Step 2: Protocol Layer

```python
protocol.handle_request(request)
```

Protocol examines:

```python
method = request["method"]
```

Matches:

```text
tools/list
```

**Responsibility:**

- Validate JSON-RPC
- Route requests
- Build responses
- Handle errors

---

## Step 3: Registry Layer

Protocol delegates to Tool Registry:

```python
tool_registry.list_tools()
```

Returns:

```python
[
    "create_note",
    "get_note",
    "update_note",
    "delete_note",
    "search_notes",
    "list_notes"
]
```

**Responsibility:**

- Maintain registered tools
- Lookup tools
- Dispatch tool calls

---

## Step 4: Protocol Builds Response

Protocol creates JSON-RPC response:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": [
    "create_note",
    "get_note",
    "update_note",
    "delete_note",
    "search_notes",
    "list_notes"
  ]
}
```

---

## Step 5: Transport Writes Response

```python
transport.write_message(response)
```

Writes to STDOUT:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": [...]
}
```

Client receives response.

---

# What Have You Built?

At this stage you have manually implemented an MCP server from scratch.

---

## 1. Transport Layer

Responsible for communication.

Implemented:

- STDIN
- STDOUT
- Message serialization
- Message deserialization

```text
Client
   ↔
Transport
```

---

## 2. Protocol Layer

Responsible for JSON-RPC processing.

Implemented:

- Request parsing
- Response creation
- Error handling
- Method routing

Supported methods:

```text
initialize
tools/list
tools/call
resources/list
resources/read
```

---

## 3. MCP Layer

Implemented core MCP functionality.

### Tool APIs

```text
tools/list
tools/call
```

### Resource APIs

```text
resources/list
resources/read
```

### Initialization

```text
initialize
```

---

## 4. Application Layer

Your actual business logic.

Implemented tools:

```text
create_note
get_note
update_note
delete_note
search_notes
list_notes
```

---

## 5. Storage Layer

Persistent storage implementation.

```text
notes.json
```

Responsibilities:

- Read notes
- Write notes
- Update notes
- Delete notes

---

# Full Request Lifecycle

```text
Client
   ↓
STDIN
   ↓
Transport
   ↓
Protocol
   ↓
Tool Registry
   ↓
Tool
   ↓
Storage
   ↓
notes.json
```

---

# Full Response Lifecycle

```text
notes.json
   ↑
Storage
   ↑
Tool
   ↑
Registry
   ↑
Protocol
   ↑
Transport
   ↑
STDOUT
   ↑
Client
```

---

# Layered Architecture Overview

```text
┌──────────────────────┐
│        Client        │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│      Transport       │
│ (stdin / stdout)     │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│      Protocol        │
│      JSON-RPC        │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│      Registry        │
│ Tool / Resource Map  │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│   Application Layer  │
│       Tools          │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│     Storage Layer    │
│      notes.json      │
└──────────────────────┘
```

---

# Final Result

You now have a fully functional MCP server implementing:

- Transport Layer (STDIO)
- JSON-RPC Protocol Layer
- MCP Protocol Layer
- Tool Registry
- Resource Registry
- Tool Execution Engine
- Persistent Storage
- End-to-End Request/Response Flow

This is essentially a minimal version of what frameworks like :contentReference[oaicite:0]{index=0} provide automatically, except you've built every layer yourself and understand the complete request lifecycle.