```text
GitHub Repo
    ↓
Clone Repository
    ↓
Recursive File Scanner
    ↓
AST Parser
    ↓
Code Chunk Extractor
    ↓
Metadata Builder
    ↓
Embedding Generator
    ↓
Vector Store (initially numpy arrays)
    ↓
Semantic Retrieval
    ↓
Top-K Results
```
---
```text
MASTER ROADMAP
PHASE 0 — Foundations (Very Important)

Goal:
Understand how modern RAG systems work internally.

Learn These First Principles
0.1 Embeddings

Understand:

what embeddings are
vector space intuition
cosine similarity
semantic meaning
dimensionality

You must understand WHY this works.

Example mental model:

authentication function
        ≈
login logic

because embeddings place them near each other in vector space.

0.2 Retrieval

Understand:

query → embedding → nearest neighbors

Core concepts:

dense retrieval
sparse retrieval
semantic similarity
top-k search
ANN vs brute force
0.3 Chunking

Most beginners completely fail here.

Understand:

why chunking matters
semantic boundaries
retrieval granularity
context preservation

For code:

BAD:

fixed 500 chars

GOOD:

one function = one chunk
one class = one chunk
0.4 Context Windows

Learn:

token limits
context packing
retrieval budgeting
why retrieving too much hurts LLMs
PHASE 1 — Repository Ingestion

Goal:
Build repository loader pipeline.

Features
1.1 Clone Repository

Input:

repo_url

Output:

local repository

Learn:

Git cloning
repository structure
caching repositories
1.2 Recursive File Scanner

Build:

get_python_files()

Learn:

filesystem traversal
filtering
repository layouts
1.3 Ignore Noise

Skip:

venv
build
dist
cache
migrations
test artifacts

Learn:

retrieval quality starts with clean ingestion
PHASE 2 — AST Parsing Engine

This is the REAL beginning.

Goal

Understand source code structurally.

Features
2.1 Parse Python AST

Use:

ast.parse()

Learn:

Abstract Syntax Trees
syntax nodes
compiler parsing
2.2 Extract Imports

Extract:

import x
from y import z

Why?

Imports are semantic signals.

Example:

import jwt

strongly implies:

authentication/security
2.3 Extract Functions

Extract:

function name
docstring
source code
arguments
decorators
2.4 Extract Classes

Extract:

class name
methods
inheritance
docstrings
2.5 Extract Methods Separately

VERY important.

A class can contain many semantic behaviors.

Each method should become retrievable independently.

PHASE 3 — Semantic Chunking

This phase determines retrieval quality.

Goal

Convert code into meaningful retrievable chunks.

Chunk Schema

Each chunk should contain:

{
    "type": "function",
    "name": "authenticate_user",
    "class_name": None,
    "docstring": "...",
    "imports": [...],
    "code": "...",
    "file_path": "...",
    "repo_name": "..."
}
Learn
Chunk Granularity

Tradeoff:

Small chunks:

✅ precise
❌ lose context

Large chunks:

✅ more context
❌ noisy retrieval

Best Strategy for Code

Usually:

function-level chunks
method-level chunks
class-level chunks
PHASE 4 — Embedding Pipeline

Now semantics begin.

Goal

Convert chunks into vectors.

Features
4.1 Install Sentence Transformers

Use:

all-MiniLM-L6-v2

Why?

fast
lightweight
strong baseline
excellent for learning
4.2 Generate Embeddings

Input:

code chunk

Output:

384-dimensional vector
IMPORTANT LEARNING

Understand:

embedding model
    ≠
LLM

Embedding models optimize similarity.

LLMs optimize generation.

Different objectives.

PHASE 5 — Vector Store (Manual)

DO NOT USE CHROMADB YET.

This phase is critical.

Goal

Understand retrieval internals manually.

Features
5.1 Store Embeddings in NumPy
embeddings_matrix.shape

Example:

(1200, 384)

Meaning:

1200 chunks
384 dimensions each
5.2 Manual Cosine Similarity

Implement yourself.

Do NOT use frameworks.

Learn:

similarity(query, chunk)
5.3 Top-K Retrieval

Retrieve:

top_k = 5

most similar chunks.

Learn
Why Cosine Similarity?

Because magnitude matters less than direction.

Semantic meaning lives in direction.

PHASE 6 — Retrieval Pipeline

Now the system becomes usable.

Query Flow
User Query
    ↓
Embed Query
    ↓
Compute Similarities
    ↓
Sort Scores
    ↓
Return Top-K
Features
6.1 Query Embedding

Example:

"Where is JWT authentication handled?"
6.2 Similarity Ranking

Return:

[
    (score, chunk),
    ...
]
6.3 Debug Visibility

VERY important.

Print:

similarity scores
retrieved chunks
embedding shapes
retrieval latency

Production RAG debugging is EVERYTHING.

PHASE 7 — RAG Answer Generation

Now add an LLM.

Goal

Use retrieved chunks as context.

Prompt Construction

Example:

You are a code assistant.

Context:
[retrieved code]

Question:
How does authentication work?
Learn
Prompt Engineering

Understand:

instruction hierarchy
context formatting
grounding
hallucination reduction
PHASE 8 — Retrieval Quality Improvements

This separates toy systems from serious systems.

8.1 Hybrid Retrieval

Combine:

Dense Search
    +
BM25

Why?

Embeddings sometimes miss exact identifiers.

Example:

AuthJWTManager

BM25 catches exact terms.

Dense retrieval catches semantics.

8.2 Metadata Filtering

Search only:

type == "class"

or:

file_path contains auth
8.3 Query Expansion

Transform:

"login"

into:

authentication signin oauth jwt session
8.4 Multi-Vector Retrieval

Separate embeddings for:

code
docstring
imports
comments
PHASE 9 — Reranking

Massive retrieval improvement.

Flow
Initial Retrieval (Top 20)
        ↓
Cross Encoder Reranker
        ↓
Top 5 Better Results
Learn

Difference between:

Bi-Encoder

Fast retrieval.

Cross-Encoder

Slow but accurate ranking.

PHASE 10 — ChromaDB / Vector DB

NOW you can use vector databases.

Because now you understand:

what embeddings are
what retrieval does internally
why ANN exists
Learn
Why Vector DBs Exist

Brute force:

O(N)

Vector DB:

Approximate nearest neighbor

Much faster.

Explore
Chroma
Pinecone
Weaviate
Qdrant
FAISS
PHASE 11 — Advanced Retrieval

Now things become truly interesting.

11.1 Repository Graph Retrieval

Build relationships:

function calls
imports
inheritance
dependencies

Now retrieval becomes graph-aware.

11.2 Dependency Traversal

Retrieve:

caller → callee

chains.

11.3 Context Expansion

Retrieve neighboring code automatically.

11.4 Symbol Resolution

Map:

authenticate()

to actual implementation.

PHASE 12 — Production Engineering

This is where real systems differ.

Learn
Incremental Indexing

Only re-index changed files.

Embedding Cache

Avoid recomputing embeddings.

Parallel Processing

Large repositories require concurrency.

Chunk Deduplication

Avoid repeated retrieval noise.

Retrieval Metrics

Measure:

Recall@K
MRR
Precision
latency
PHASE 13 — Evaluation Framework

Most RAG systems fail because they are never evaluated.

Build Benchmark Queries

Example:

Where is rate limiting implemented?
How are JWT tokens validated?
Where are database sessions created?

Measure whether retrieval succeeds.

PHASE 14 — UI / Interface

Optional but valuable.

Build
CLI
python search.py
Streamlit UI

Interactive semantic search.

VSCode Extension

Long-term advanced goal.

PHASE 15 — Agentic Codebase Assistant

Ultimate advanced phase.

Capabilities
Multi-Hop Retrieval

Example:

Find auth middleware
→ inspect JWT utility
→ inspect config loader
→ explain flow
Tool-Using Agent

Can:

search repo
open files
follow imports
inspect symbols
```
---
```text
1. Repository cloning
2. File scanning
3. AST parsing
4. Chunk extraction
5. Metadata building
6. Embedding generation
7. Manual cosine retrieval
8. Top-k semantic search
9. LLM answer generation
10. Hybrid retrieval
11. Reranking
12. ChromaDB
13. Graph retrieval
14. Evaluation framework
15. Agentic workflows
```