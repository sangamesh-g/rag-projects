# Code RAG Chunking Notes

# Core Principle

The best chunk is:

> The smallest self-contained meaningful unit.

Chunking is NOT about:
- fixed characters
- fixed lines
- fixed tokens

Chunking IS about:
- preserving semantic meaning
- preserving logical boundaries
- maximizing retrieval precision

---

# Why Chunking Matters

Embedding models compress an entire chunk into ONE vector.

If chunk contains:
- too many ideas
- unrelated logic
- mixed responsibilities

then embedding quality degrades.

This causes:
- noisy retrieval
- weak similarity matching
- poor RAG answers

---

# Bad Chunking Strategies

## 1. Fixed Character Chunking

Example:

```python
chunk_size = 500
```

Problems:
- splits functions in half
- destroys context
- breaks syntax boundaries
- creates incomplete semantics

Avoid this for code.

---

## 2. Whole File Chunking

Problems:
- too much semantic dilution
- many unrelated concepts in one vector
- poor retrieval precision

Avoid unless files are very small.

---

## 3. Tiny Line-Level Chunks

Problems:
- insufficient context
- ambiguous meaning
- weak embeddings

Example:

```python
return authenticate(user)
```

This alone has poor semantic meaning.

---

# Recommended Chunking Strategy for Code RAG

# Primary Strategy

Use AST-based semantic chunking:

- one function = one chunk
- one class = one chunk
- optionally one method = one chunk

This preserves:
- logical structure
- intent
- behavior
- semantic coherence

---

# Recommended Chunk Sizes

## Good Initial Range

| Metric | Recommended |
|---|---|
| Tokens | 100–500 |
| Lines | 20–150 |
| Characters | ~500–3000 |

---

# Important Rule

Do NOT optimize for exact token counts.

Optimize for:
- semantic coherence
- single responsibility
- retrievability

---

# Recommended Production Heuristic

## Keep Chunk If:

```python
token_count(chunk) <= 500
```

OR

```python
line_count(chunk) <= 150
```

---

# If Chunk Is Too Large

Large chunks reduce retrieval quality.

Example problems:
- giant service classes
- huge training loops
- monolithic utility files

---

# What To Do If Chunk Is Too Large

# Strategy 1 — Split Class Into Methods

Instead of:

```python
class UserService:
```

extract:

```python
UserService.login()
UserService.logout()
UserService.reset_password()
```

as separate chunks.

This is usually the BEST solution.

---

# Strategy 2 — Split Large Functions Logically

Split by:
- comments
- logical blocks
- sections
- loops
- helper stages

Example:

```python
def train_model():

    # preprocessing
    ...

    # training
    ...

    # evaluation
    ...
```

Can become:
- preprocessing chunk
- training chunk
- evaluation chunk

---

# Strategy 3 — Parent-Child Retrieval

Store:
- small retrievable chunks
- larger parent context

Retrieve:
- child chunk first
- expand to parent later

Used in advanced RAG systems.

---

# Recommended Rules For This Project

# Initial Version

Use:

- one function = one chunk
- one class = one chunk

IF:

```python
lines <= 150
```

Otherwise:
- split by methods
- split logically

This is already significantly better than naive chunking.

---

# Metadata Is Extremely Important

Small chunks lose context.

Recover context using metadata.

Always store:

```json
{
  "repository": "...",
  "file_path": "...",
  "chunk_type": "...",
  "symbol_name": "...",
  "imports": [...],
  "docstring": "..."
}
```

Metadata improves retrieval quality WITHOUT increasing chunk size.

---

# Why Imports Matter

Imports provide semantic signals.

Example:

```python
import torch
import transformers
```

Immediately implies:
- machine learning
- deep learning
- NLP

This improves embedding quality indirectly.

---

# Why Docstrings Matter

Docstrings are natural-language summaries of code intent.

Embedding models understand natural language extremely well.

Docstrings improve:
- semantic matching
- query understanding
- retrieval quality

---

# Real Production Systems Often Use

| Technique | Purpose |
|---|---|
| AST chunking | semantic boundaries |
| token-aware splitting | size control |
| hierarchical retrieval | global + local context |
| reranking | improve precision |
| hybrid BM25 + vector | keyword + semantic search |
| parent-child chunks | context recovery |

---

# Golden Rules

# Rule 1

Never split in the middle of:
- functions
- classes
- logical blocks

---

# Rule 2

One chunk should contain:
- one responsibility
- one coherent behavior
- one semantic intent

---

# Rule 3

Smaller is NOT always better.

Too-small chunks lose:
- context
- meaning
- intent

---

# Rule 4

Bigger is NOT always better.

Too-large chunks create:
- semantic dilution
- noisy embeddings
- retrieval ambiguity

---

# Rule 5

Semantic chunking > fixed chunking

Always prefer:
- AST-aware chunking
- structure-aware chunking
- meaning-preserving chunking

over:
- character splitting
- arbitrary token windows

---

# Best Initial Architecture

For this project:

## Stage 1

AST extraction:
- functions
- classes

## Stage 2

Filter oversized chunks

## Stage 3

Split oversized chunks logically

## Stage 4

Generate embeddings

## Stage 5

Manual cosine similarity retrieval

---

# Most Important Insight

Good RAG quality depends more on:

- chunk quality
- chunk semantics
- retrieval design

than on:
- larger LLMs
- larger embedding models

Poor chunking can destroy even excellent embeddings.