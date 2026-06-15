# MCP vs LangChain Cheat Notes

## Core MCP Concepts

MCP defines **three different capability types**:

| MCP Type  | Purpose                      | Example                              |
| --------- | ---------------------------- | ------------------------------------ |
| Tools     | Perform actions              | create_issue(), send_email()         |
| Resources | Provide data/knowledge       | README.md, API docs, database schema |
| Prompts   | Reusable workflows/templates | Review PR, Generate Release Notes    |

Think:

```text
Tool      = Do something
Resource  = Read something
Prompt    = Guide the model
```

---

# Why MCP Separates Them

These are fundamentally different concepts:

```text
create_issue()        -> Action
README.md             -> Knowledge
review_pr_prompt      -> Workflow
```

MCP intentionally preserves this distinction.

---

# LangChain's Mental Model

Traditional LangChain agents mainly understand:

```text
LLM
 ↓
Tool Calls
 ↓
External World
```

So LangChain naturally maps:

```text
MCP Tool
   ↓
LangChain Tool
```

But it has no first-class MCP concepts for:

```text
Resource
Prompt
```

---

# Common MCP → LangChain Mapping

Most integrations do:

```text
MCP Tool      → Tool
MCP Resource  → Tool
MCP Prompt    → Tool
```

Example:

```python
create_issue()
read_resource()
run_prompt()
```

Everything becomes callable.

---

# Why Convert Everything To Tools?

Because tools are discoverable by the LLM.

The model receives:

```json
[
  {
    "name": "create_issue"
  },
  {
    "name": "read_resource"
  }
]
```

The LLM can decide which one to call.

---

# Downsides Of Converting Everything To Tools

## Resource Semantics Lost

Original:

```text
repo://README.md
```

Converted:

```python
read_readme()
```

Lost information:

* URI structure
* Navigation
* Resource metadata
* Caching opportunities
* Retrieval semantics

---

## Prompt Semantics Lost

Original:

```text
review_pr
```

Converted:

```python
run_review_pr()
```

Lost information:

* Prompt registry
* Prompt versioning
* Workflow semantics
* Prompt composition

---

# How Resources Should Ideally Work

Resources are knowledge, not actions.

Typical production flow:

```text
MCP Resource
      ↓
Loader
      ↓
Chunking
      ↓
Embedding
      ↓
Vector DB
      ↓
Retriever
      ↓
LLM
```

Example:

```text
User:
How authentication works?

Retriever:
Find auth.md

LLM:
Uses auth.md context
```

The LLM does NOT choose resources directly.

The retriever chooses them.

---

# How Retrievers Know What To Retrieve

The retriever indexes MCP resources.

Example:

```text
repo://README.md
repo://docs/auth.md
repo://docs/api.md
```

During ingestion:

```text
MCP Resources
     ↓
Embeddings
     ↓
Vector Store
```

At runtime:

```text
Question
     ↓
Similarity Search
     ↓
Relevant Documents
     ↓
LLM
```

---

# How Prompts Should Ideally Work

Prompts are workflow templates.

Example:

```text
review_pr
summarize_repo
release_notes
```

Store them in a registry:

```python
PROMPTS = {
    "review_pr": "...",
    "summarize_repo": "...",
}
```

Routing layer decides:

```python
if task == "review_pr":
    use PROMPTS["review_pr"]
```

No tool call required.

---

# How Does The LLM Discover Prompts?

It doesn't automatically.

You need one of:

### Option 1

Convert prompts to tools.

```python
run_prompt("review_pr")
```

### Option 2

Expose a prompt registry.

```text
Available Workflows:
- review_pr
- summarize_repo
```

Planner chooses one.

### Option 3

User manually selects one.

(Claude Desktop often does this.)

---

# Claude Desktop vs LangChain

## Claude Desktop

Native MCP support.

Understands:

```text
Tools
Resources
Prompts
```

Separately.

No conversion needed.

---

## LangChain

Primarily understands:

```text
Tools
```

Therefore adapters often convert:

```text
Resources → Tools
Prompts   → Tools
```

for compatibility.

---

# GitHub MCP Style Architecture

Conceptually:

```text
Tools:
  create_issue
  create_pr

Resources:
  files
  commits
  pull_requests

Prompts:
  review_pr
  summarize_repo
```

Native MCP clients preserve all three.

LangChain adapters may flatten them.

---

# Apify MCP Style

Mostly action-oriented.

Examples:

```text
run_actor
search_actor
get_dataset
```

Because many capabilities are already actions, tool conversion is less problematic.

---

# Production Architectures

## Small Projects

Flatten everything.

```text
MCP
 ↓
Tool Adapter
 ↓
LangChain
```

Simple and effective.

---

## Medium Projects

Preserve semantics.

```text
MCP Tool
    ↓
Tool

MCP Resource
    ↓
Retriever

MCP Prompt
    ↓
Prompt Registry
```

---

## Large Systems

Capability Registry Pattern.

```text
Capability Registry

├─ Tools
├─ Resources
└─ Prompts
```

Then:

```text
Action?
  → Tool

Need Knowledge?
  → Resource/Retriever

Need Workflow?
  → Prompt
```

---

# Recommended Production Mapping

Best long-term architecture:

```text
MCP Tool
    ↓
LangChain Tool

MCP Resource
    ↓
Retriever / Knowledge Source

MCP Prompt
    ↓
Prompt Registry / Workflow
```

Compatibility layer (optional):

```text
get_resource(uri)
get_prompt(name)
```

can still be exposed as tools for LLM discovery.

---

# Key Insight

Converting everything into tools is not wrong.

It is usually a compatibility adaptation.

The important question is:

```text
Are you merely exposing them as tools?

OR

Are you destroying the distinction internally?
```

Production systems usually:

* Preserve MCP semantics internally
* Expose tools externally when needed

This gives compatibility today and flexibility tomorrow.
