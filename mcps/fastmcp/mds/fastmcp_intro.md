FastMCP manages:

- Tool Discovery
- Tool Registry
- Tool Lookup
- Tool Execution
- Schema Generation
- Validation

---
Mental Model

Think of FastMCP as:

Decorator Layer
        +
Registry Layer
        +
Schema Generation Layer
        +
Validation Layer
---
FastMCP eliminates an entire class of bugs because:

@mcp.tool()
def create_note(
    title: str,
    content: str
):
    ...

becomes the single source of truth.

FastMCP generates:

Tool Name
Description
Input Schema
Required Fields
Type Validation

from the function itself.

So many SDK debugging sessions simply disappear.