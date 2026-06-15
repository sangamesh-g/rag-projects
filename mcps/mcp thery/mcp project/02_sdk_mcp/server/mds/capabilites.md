# MCP Capabilities Cheat Sheet

## What Are Capabilities?

Capabilities are **feature advertisements** exchanged during the `initialize` phase.

They answer:

> What categories of functionality does this MCP server support?

Capabilities do **NOT** contain actual tools, resources, or prompts.

They only advertise that those systems exist.

---

## Common Misunderstanding

Many people think:

```json
{
  "capabilities": {
    "tools": [
      "create_note",
      "search_notes"
    ]
  }
}
```

This is wrong.

Capabilities never contain tool names.

Correct:

```json
{
  "capabilities": {
    "tools": {}
  }
}
```

Meaning:

```text
This server supports the Tool System.
```

Actual tools are discovered later through:

```text
tools/list
```

---

# Discovery Flow

```text
Client
  |
  | initialize
  |
Server
  |
  | capabilities
  |
Client
  |
  | tools/list
  |
Server
  |
  | create_note
  | search_notes
  | update_note
```

Capabilities only tell the client:

```text
Tools exist.
```

Discovery tells the client:

```text
These specific tools exist.
```

---

# Raw MCP Example

My Raw MCP dispatcher:

```python
if method == "initialize":
    return self._initialize(request_id)

elif method == "tools/list":
    ...

elif method == "tools/call":
    ...

elif method == "resources/list":
    ...

elif method == "resources/read":
    ...
```

Since the dispatcher supports:

```text
tools/list
tools/call
```

the server supports:

```text
tools
```

Since it supports:

```text
resources/list
resources/read
```

the server supports:

```text
resources
```

Therefore initialize should advertise:

```python
{
    "capabilities": {
        "tools": {},
        "resources": {}
    }
}
```

---

# Why Capabilities Exist

Imagine an unknown server.

The client does not know whether the server supports:

```text
Tools
Resources
Prompts
Sampling
Completions
```

Capabilities allow the server to advertise supported feature families before discovery begins.

Without capabilities the client would have to guess.

---

# Raw MCP vs SDK MCP

## Raw MCP

I manually create:

```python
{
    "capabilities": {
        "tools": {},
        "resources": {}
    }
}
```

inside initialize.

Everything is my responsibility.

---

## MCP SDK

I register:

```python
@mcp.tool()
```

```python
@mcp.resource()
```

```python
@mcp.prompt()
```

The SDK automatically builds capabilities.

I do not manually create them.

The SDK inspects its registries and generates the capability response during initialize.

---

# LangChain + MCP

Architecture:

```text
User
  ↓
LangChain Agent
  ↓
MCP Client
  ↓
MCP Server
```

Flow:

```text
initialize
    ↓
capabilities
    ↓
tools/list
resources/list
prompts/list
    ↓
convert to LangChain Tools
    ↓
Agent uses tools
```

Capabilities are primarily used by the MCP Client, not directly by LangChain.

The MCP Client performs discovery and then exposes discovered tools to LangChain.

---

# Real SDK Initialize Example

Code:

```python
init = await self.session.initialize()

print(init)
```

Output:

```python
Connected to MCP server:

meta=None

protocolVersion='2025-11-25'

capabilities=ServerCapabilities(
    experimental={},
    logging=None,
    prompts=PromptsCapability(
        listChanged=False
    ),
    resources=ResourcesCapability(
        subscribe=False,
        listChanged=False
    ),
    tools=ToolsCapability(
        listChanged=False
    ),
    completions=None,
    tasks=None
)

serverInfo=Implementation(
    name='notes-server',
    title=None,
    version='1.0.0',
    websiteUrl=None,
    icons=None
)

instructions=None
```

---

# Understanding Every Field

## protocolVersion

```python
protocolVersion='2025-11-25'
```

Meaning:

```text
Which MCP protocol version the server supports.
```

Similar to:

```text
HTTP/1.1
HTTP/2
HTTP/3
```

for HTTP.

---

## serverInfo

```python
Implementation(
    name='notes-server',
    version='1.0.0'
)
```

Meaning:

```text
Server metadata.
```

Used for identification and debugging.

---

## capabilities

Contains all advertised feature families.

---

# ToolsCapability

```python
tools=ToolsCapability(
    listChanged=False
)
```

Meaning:

```text
Tool system is supported.
```

---

## listChanged

```python
listChanged=False
```

Meaning:

```text
The tool list is expected to remain stable.
```

Server will NOT notify clients when tools are added or removed.

---

### If True

```python
ToolsCapability(
    listChanged=True
)
```

Meaning:

```text
Tool list may change while the server is running.
```

Example:

```text
Plugin loaded
New tool appears
```

Server can notify clients.

---

# ResourcesCapability

```python
ResourcesCapability(
    subscribe=False,
    listChanged=False
)
```

Meaning:

```text
Resource system supported.
```

---

## subscribe

```python
subscribe=False
```

Meaning:

```text
Clients cannot subscribe to resource updates.
```

The client must manually re-read resources.

---

### If True

```python
subscribe=True
```

Meaning:

```text
Client can subscribe to changes.
```

Example:

```text
resource://logs/live
```

When new logs arrive:

```text
Server pushes update
```

without requiring:

```text
resources/read
```

again.

---

## listChanged

```python
listChanged=False
```

Meaning:

```text
Resource list remains stable.
```

No resource-added/resource-removed notifications.

---

# PromptsCapability

```python
PromptsCapability(
    listChanged=False
)
```

Meaning:

```text
Prompt system supported.
```

---

## listChanged

```python
listChanged=False
```

Meaning:

```text
Prompt list remains stable.
```

The server will not dynamically add or remove prompts.

---

# logging

```python
logging=None
```

Meaning:

```text
Server does not advertise MCP logging capability.
```

Some servers expose structured logs through MCP.

My notes server does not.

---

# completions

```python
completions=None
```

Meaning:

```text
Completion capability not supported.
```

Completion APIs can provide suggestions/autocomplete.

Example:

```text
resource URI suggestions
prompt argument suggestions
tool parameter suggestions
```

---

# tasks

```python
tasks=None
```

Meaning:

```text
Task capability not supported.
```

Tasks are used for long-running background operations.

Example:

```text
Generate report
Process dataset
Run workflow
```

---

# experimental

```python
experimental={}
```

Meaning:

```text
No custom experimental features advertised.
```

Servers may expose non-standard capabilities here.

---

# instructions

```python
instructions=None
```

Meaning:

```text
Server did not provide additional instructions to clients.
```

Some servers may send guidance such as:

```text
Always authenticate first.
Read resources before calling tools.
```

---

# Most Important Thing To Remember

Capabilities answer:

```text
What feature families exist?
```

Discovery answers:

```text
What specific items exist?
```

Example:

```text
Capabilities
    ↓
Tools Supported
Resources Supported
Prompts Supported

Discovery
    ↓
create_note
search_notes
update_note

resource://notes/all

summarize_notes_prompt
```

Capabilities are feature advertisements.

Discovery provides the actual contents.
