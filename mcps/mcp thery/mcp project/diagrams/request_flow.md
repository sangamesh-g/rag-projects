# Create Note Request Flow

## User Request

```text
Create a note called MCP
with content Learn MCP deeply
```

---

## End-to-End Flow

```text
+--------+
|  User  |
+----+---+
     |
     | Natural Language
     v
+------------------+
| LangChain Agent  |
+--------+---------+
         |
         | Decide Tool
         v
+------------------+
|   MCP Client     |
+--------+---------+
         |
         | tools/call
         v
+------------------+
|   MCP Server     |
+--------+---------+
         |
         | Dispatch
         v
+------------------+
|   create_note    |
+--------+---------+
         |
         | Save
         v
+------------------+
|   notes.json     |
+--------+---------+
         |
         | Success
         v
+------------------+
|   create_note    |
+--------+---------+
         |
         | Result
         v
+------------------+
|   MCP Server     |
+--------+---------+
         |
         | Response
         v
+------------------+
|   MCP Client     |
+--------+---------+
         |
         | Tool Result
         v
+------------------+
| LangChain Agent  |
+--------+---------+
         |
         | Final Reply
         v
+--------+
|  User  |
+--------+
```

---

# Initialization Phase (Before Any User Request)

Before the agent can choose tools, it must know
which tools exist.

```text
Application Start
        |
        v
Connect MCP Server
        |
        v
tools/list
        |
        v
Receive Tool Metadata
        |
        v
Convert To LangChain Tools
        |
        v
Agent Ready
```

---

A useful mental model is:

```text
Human Worker
      +
Toolbox