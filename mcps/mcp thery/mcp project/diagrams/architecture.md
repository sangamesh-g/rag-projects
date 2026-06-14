# Personal Knowledge Assistant Architecture

## High-Level System

```text
+--------------------+
|       User         |
+---------+----------+
          |
          |
          v
+--------------------+
|  LangChain Agent   |
|     (Client AI)    |
+---------+----------+
          |
          |
          v
+--------------------+
|     MCP Client     |
+---------+----------+
          |
          |
          | JSON-RPC
          |
          v
+--------------------+
|     MCP Server     |
+---------+----------+
          |
          |
   +------+------+------+
   |      |      |      |
   v      v      v      v

 Tools Resources Prompts

          |
          |
          v

+--------------------+
|    notes.json      |
+--------------------+
```

---

# Component Responsibilities

## 1. User

The user never talks directly to the MCP Server.

Example:

```text
Create a note called MCP
```

The user only talks to the AI agent.

---

## 2. LangChain Agent

The LangChain agent acts as the brain.

Responsibilities:

- Understand intent
- Decide which tool to use
- Decide what arguments to send
- Generate final response

Example:

User says:

```text
Create a note called MCP
```

Agent thinks:

```text
I should call create_note
```

The agent itself never stores notes.

---

## 3. MCP Client

The MCP Client is a protocol adapter.

Responsibilities:

```text
Discover tools
Call tools
Read resources
Get prompts
```

The client knows:

```text
HOW
to communicate
```

but does not know:

```text
HOW
create_note works internally
```

---

## 4. MCP Server

The MCP Server exposes capabilities.

Responsibilities:

```text
Register tools
Register resources
Register prompts
Execute requests
Return results
```

Think of it as:

```text
API Server
for AI systems
```

---

## 5. Tools

Tools perform actions.

Examples:

```text
create_note
search_notes
update_note
delete_note
```

A tool usually:

```text
changes state
```

Example:

```text
create_note()
```

writes to storage.

---

## 6. Resources

Resources expose data.

Example:

```text
resource://notes/all
```

Resources are usually:

```text
read-only
```

Think:

```text
GET endpoint
```

instead of

```text
POST endpoint
```

---

## 7. Prompts

Prompts are reusable templates.

Example:

```text
Summarize all notes
```

A client can discover these prompts dynamically.

---

## 8. Storage

Storage contains actual data.

Current implementation:

```text
notes.json
```

Everything eventually reaches storage.

```
create_note
    ↓
storage.py
    ↓
notes.json
```