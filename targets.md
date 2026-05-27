# Learning Roadmap

## Done

- ToolNode

## Next

- StateGraph
- State
- Nodes
- Edges
- Conditional edges
- START / END
- Compile
- ReAct graph

## Then

- Memory
- Checkpointer
- Persistence
- Interrupts
- Streaming
- Subgraphs
- Multi-agent

## Then

- RAG agent
- SQL agent
- Research agent

## Then

- MCP server
- MCP client
- Transport
- Resources
- Tool exposure

If I learn these, then I will be ready to build production-ready applications.

---

## Phase 0 - LangChain Mental Model

Status: done

- Why LangChain exists
- Internal architecture
- Core abstractions
- Runnable system
- LCEL internals
- Execution flow
- Callback system
- Observability
- Production placement
- Limitations
- Anti-patterns
- When not to use

## Phase 1 - LangChain Implementation

Status: in progress

### Done or mostly done

- Documents
- Loaders
- Splitters
- Prompt templates
- Messages
- Chat models
- Output parsers
- LCEL
- Runnable architecture
- Chains
- Memory (basic agent memory now)
- Retrieval / RAG
- Tools
- Tool execution
- ReAct
- StateGraph
- Agent loop fundamentals

### Remaining

- Function calling internals
- Callbacks
- Streaming
- Tracing
- LangSmith
- Production observability
- Advanced memory
- Structured outputs / parser recovery
- Multi-tool orchestration
- Human-in-loop patterns
- Error recovery nodes
- Parallel execution graphs
- Checkpointing / persistence
- Durable execution
- Interrupt / resume
- Agent state persistence

About 10-15 topics remain if studied deeply.

## Phase 2 - LlamaIndex

Status: not started

Topics:

- Documents
- Nodes
- Parsers
- Indexes
- VectorStoreIndex
- SummaryIndex
- TreeIndex
- KnowledgeGraphIndex
- Retrievers
- Query Engines
- Synthesizers
- Postprocessors
- Router retrieval
- Recursive retrieval
- Composable retrieval

About 15 topics.

## Phase 3 - Production Projects

Status: not started

- PDF RAG
- Repo search
- Code retrieval
- Hybrid retrieval
- Agentic RAG
- SQL agent
- Research agent
- Memory agent
- Multi-agent
- Autonomous workflow engine

About 10 large projects.

## Phase 4 - Agents

Status: partially entered accidentally

Already touched:

- ReAct
- Tool loops
- StateGraph

Still left:

- Plan-and-execute
- Supervisor patterns
- Reflection
- Task decomposition
- Long-term memory
- Self-correction
- Context engineering
- Multi-agent orchestration
- LangGraph deep internals
- CrewAI comparison
- AutoGen comparison
- Supervisor trees
- Hierarchical agents
- Autonomous agents

About 12-14 topics.

## Phase 5 - MCP

Status: not started

- Protocol
- Client architecture
- Server architecture
- Transport
- Tool registration
- Resources
- Prompts
- Security
- Deployment
- MCP server implementation

About 10 topics.

## Total Rough Remaining

- Phase 1 remaining: about 12
- Phase 2: about 15
- Phase 3: about 10
- Phase 4: about 13
- Phase 5: about 10

About 60 topics or projects remain.

## Difficulty Curve

- Phase 1: easy
- Phase 2: medium
- Phase 3: heavy production
- Phase 4: hardest
- Phase 5: protocol engineering

You are around 30-35% through the roadmap if RAG plus LangChain internals are solid.

---

## Next Concepts That Will Make StateGraph Feel Deeper

- Durable execution (checkpoint / restart)
- Human-in-loop nodes
- Parallel branches plus reducers
- Memory hierarchy
- Supervisor / multi-agent graphs
- Dynamic routing graphs
- Tool failure recovery
- Event-driven orchestration
- Long-running workflows
- State versioning / migrations

---

## AI Ops

AI Ops =

- Monitoring
- Tracing
- Evaluation
- Guardrails
- Cost control
- Prompt management
- Fallbacks
- Reliability
- Deployment
- Observability
- Optimization
- Operations
