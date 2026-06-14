# Raw MCP vs MCP SDK

## Core Observation

Both implementations expose the same capabilities:

```text
create_note
get_note
search_notes
update_note
delete_note
resource://notes/all
```

From a client perspective:

```text
Both servers behave identically.
```

The difference is:

```text
Who implements the protocol?
```

---

# Layered View

```text
Application Logic
────────────────────────
create_note()
search_notes()
storage.py

Protocol Layer
────────────────────────
JSON-RPC
Tool Discovery
Tool Execution
Resource Handling
Error Handling

Transport Layer
────────────────────────
STDIO
```

Raw MCP and SDK MCP differ in the lower layers.

Application logic remains nearly identical.

---

# What Stayed The Same

Both implementations contain:

```text
models.py
storage.py
tools.py
resources.py
notes.json
```

Why?

Because these files represent:

```text
Business Logic
```

MCP does not care how notes are stored.

MCP only cares how capabilities are exposed.

---

# Raw MCP

## Architecture

```text
stdin
  |
  v

transport.py
  |
  v

protocol.py
  |
  v

registry.py
  |
  v

tools.py
  |
  v

storage.py
  |
  v

notes.json

stdout
```

---

# What You Implemented Manually

## 1. STDIO Transport

You wrote code to:

```python
line = sys.stdin.readline()
```

and

```python
sys.stdout.write(...)
```

Responsibilities:

```text
Read messages
Write messages
Keep process alive
```

---

## 2. JSON Parsing

You manually performed:

```python
json.loads(...)
```

Responsibilities:

```text
Convert text
into Python objects
```

---

## 3. JSON-RPC Validation

You manually checked:

```text
id exists?
method exists?
params valid?
```

Responsibilities:

```text
Protocol correctness
```

---

## 4. Tool Registry

Example:

```python
TOOLS = {
    "create_note": create_note,
    "search_notes": search_notes
}
```

Responsibilities:

```text
Map tool name
to function
```

---

## 5. Tool Dispatch

Example:

```python
tool = TOOLS[name]
result = tool(**arguments)
```

Responsibilities:

```text
Find tool
Execute tool
Return result
```

---

## 6. Resource Dispatch

You manually implemented:

```text
resources/list
resources/read
```

Responsibilities:

```text
Locate resource
Read resource
Return data
```

---

## 7. Error Handling

You manually created:

```text
Unknown method
Unknown tool
Missing parameters
Malformed JSON
```

Responsibilities:

```text
Protocol safety
```

---

# What Raw MCP Teaches

Raw MCP teaches:

```text
What MCP actually is.
```

You see:

```text
Transport
↓
Protocol
↓
Dispatch
↓
Tool
```

without abstractions.

This is the best way to understand MCP internally.

---

# MCP SDK

## Architecture

```text
stdin/stdout
      |
      v

MCP SDK
      |
      v

Registered Tools
Registered Resources
Registered Prompts

      |
      v

storage.py
      |
      v

notes.json
```

---

# What Disappeared

The following files disappear completely:

```text
transport.py
protocol.py
registry.py
```

Why?

Because the SDK implements them.

---

# SDK Responsibilities

## 1. Transport Handling

Instead of:

```python
sys.stdin.readline()
```

the SDK handles:

```text
Message reading
Message writing
Session lifecycle
```

---

## 2. JSON-RPC Handling

Instead of:

```python
json.loads(...)
```

the SDK handles:

```text
Parsing
Validation
Serialization
```

---

## 3. Tool Registration

Instead of:

```python
TOOLS = {
    ...
}
```

you register tools through SDK APIs.

The SDK builds the registry.

---

## 4. Tool Dispatch

Instead of:

```python
tool = TOOLS[name]
```

the SDK automatically finds:

```text
Correct Tool
Correct Arguments
Correct Execution Path
```

---

## 5. Resource Handling

Instead of implementing:

```text
resources/list
resources/read
```

the SDK exposes helpers.

---

## 6. Error Handling

Instead of manually creating:

```text
JSON-RPC Errors
```

the SDK generates protocol-compliant errors.

---

# What SDK MCP Teaches

The SDK teaches:

```text
How MCP is used in production.
```

Most teams do not want to spend time writing:

```text
Protocol Parsers
Registries
Dispatchers
```

for every project.

The SDK removes that boilerplate.

---

# Side-by-Side Runtime Flow

## Raw MCP

```text
Request
 ↓
STDIO
 ↓
JSON Parse
 ↓
Validate
 ↓
Registry Lookup
 ↓
Dispatch
 ↓
Tool
 ↓
Response
```

Every step is your responsibility.

---

## SDK MCP

```text
Request
 ↓
SDK
 ↓
Tool
 ↓
SDK
 ↓
Response
```

Most protocol work disappears.

---

# Code Ownership Comparison

## Raw MCP

You own:

```text
Transport
Protocol
Registry
Dispatch
Tools
Resources
Storage
Errors
```

---

## SDK MCP

You own:

```text
Tools
Resources
Prompts
Storage
```

SDK owns everything else.

---

# The Real Purpose Of An SDK

An SDK is not magic.

An SDK is:

```text
A reusable implementation
of common protocol behavior.
```

Instead of rewriting:

```text
JSON-RPC
Dispatching
Validation
Error Handling
```

for every project,

you reuse a tested implementation.

---

# Mental Model

Raw MCP:

```text
You build the road.
You drive the car.
```

SDK MCP:

```text
The road already exists.
You only drive the car.
```

Both reach the same destination.

The SDK simply removes infrastructure work.

---

# Final Conclusion

Raw MCP answers:

```text
How does MCP work internally?
```

SDK MCP answers:

```text
How should MCP be built in real projects?
```

The best learning path is:

```text
Raw MCP
    ↓
Understand protocol
    ↓
MCP SDK
    ↓
Build real applications
```

Once you understand both versions, FastMCP becomes easy to understand:

```text
Raw MCP
    ↓
MCP SDK
    ↓
FastMCP
```

Each layer removes more boilerplate while preserving the same MCP concepts.