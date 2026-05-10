# AST Walk and `isinstance()` Complete Notes

---

# 1. What is AST?

AST means:

```text
Abstract Syntax Tree
```

Python converts source code into a tree structure.

Example code:

```python
import os
x = 10
```

Python internally converts this into:

```text
Module
 ├── Import
 │    └── alias(os)
 │
 └── Assign
      ├── Name(x)
      └── Constant(10)
```

This tree is made of Python objects/classes.

---

# 2. `ast.parse()`

```python
import ast

code = """
import os
x = 10
"""

tree = ast.parse(code)
```

`ast.parse()` converts source code into AST objects.

---

# 3. What is `tree`?

`tree` is NOT text.

It is a Python object.

```python
print(type(tree))
```

Output:

```python
<class '_ast.Module'>
```

Meaning:

```text
tree is a Module object
```

because the whole Python file becomes a:

```python
ast.Module
```

node.

---

# 4. AST Nodes are Python Classes

Every syntax element becomes a class.

| Python Syntax | AST Class |
|---|---|
| whole file | `Module` |
| `import os` | `Import` |
| variable | `Name` |
| `10` | `Constant` |
| function call | `Call` |
| `if` statement | `If` |

---

# 5. Internal Structure

When parser sees:

```python
import os
```

it creates:

```python
ast.Import(
    names=[
        ast.alias(name='os')
    ]
)
```

So:

```text
Import
 └── alias
```

---

# 6. Why `<class '_ast.Import'>` Appears

Example:

```python
for node in ast.walk(tree):
    print(type(node))
```

Output:

```python
<class '_ast.Module'>
<class '_ast.Import'>
<class '_ast.alias'>
```

These are the ACTUAL OBJECT TYPES inside the AST tree.

---

# 7. Understanding Each One

## `<class '_ast.Module'>`

Represents:

```text
entire python file
```

Example:

```python
import os
```

whole file becomes:

```python
Module(...)
```

---

## `<class '_ast.Import'>`

Represents:

```python
import os
```

statement.

---

## `<class '_ast.alias'>`

Represents:

```text
individual imported module names
```

Example:

```python
import os, sys
```

becomes:

```text
Import
 ├── alias(os)
 └── alias(sys)
```

because one import statement can contain multiple imports.

---

# 8. Full Flow

## Source Code

```python
import os
```

---

## `ast.parse()`

Creates:

```text
Module
 └── Import
      └── alias(os)
```

---

## `ast.walk(tree)`

Visits ALL nodes:

```text
Module
Import
alias
```

---

## `type(node)`

Shows actual class:

```python
<class '_ast.Module'>
<class '_ast.Import'>
<class '_ast.alias'>
```

---

# 9. Custom `ast.walk()` Implementation

```python
import ast

def my_ast_walk(node):
    yield node

    for child in ast.iter_child_nodes(node):
        yield from my_ast_walk(child)
```

This recursively traverses AST nodes.

---

# 10. Step-by-Step Execution

Suppose:

```python
tree = ast.parse("import os")
```

Tree:

```text
Module
 └── Import
      └── alias
```

---

## First Call

```python
my_ast_walk(Module)
```

---

## Step 1

```python
yield node
```

returns:

```text
Module
```

---

## Step 2

```python
ast.iter_child_nodes(Module)
```

finds child:

```text
Import
```

---

## Recursive Call

```python
my_ast_walk(Import)
```

---

## Step 3

```python
yield node
```

returns:

```text
Import
```

---

## Step 4

```python
ast.iter_child_nodes(Import)
```

finds:

```text
alias
```

---

## Recursive Call

```python
my_ast_walk(alias)
```

---

## Step 5

```python
yield node
```

returns:

```text
alias
```

---

# 11. Final Traversal

Traversal sequence:

```text
Module
Import
alias
```

---

# 12. Why `alias` Exists

Python allows:

```python
import os, sys, math
```

One import statement contains multiple imported modules.

So AST stores them separately:

```text
Import
 ├── alias(os)
 ├── alias(sys)
 └── alias(math)
```

---

# 13. `ast.iter_child_nodes(node)`

This extracts child AST nodes.

Example:

```python
import ast

tree = ast.parse("x = 10")

assign = tree.body[0]

print(assign)
```

AST:

```text
Assign
 ├── Name(x)
 └── Constant(10)
```

`iter_child_nodes(assign)` returns:

```text
Name(x)
Constant(10)
```

---

# 14. Simplified Internal Implementation of `iter_child_nodes`

```python
for field in node._fields:

    value = getattr(node, field)

    if isinstance(value, ast.AST):
        yield value

    elif isinstance(value, list):

        for item in value:

            if isinstance(item, ast.AST):
                yield item
```

---

# 15. `_fields`

Each AST node stores its components.

Example:

```python
import ast

tree = ast.parse("x = 10")

assign = tree.body[0]

print(assign._fields)
```

Output:

```python
('targets', 'value', 'type_comment')
```

Meaning:

```text
Assign node contains:
- targets
- value
- type_comment
```

---

# 16. What is `isinstance()`?

General syntax:

```python
isinstance(object, class)
```

It checks:

```text
"Is this object created from this class?"
```

---

# 17. Simple Example of `isinstance()`

```python
x = 10

print(isinstance(x, int))
```

Output:

```python
True
```

because:

```text
10 is an object of int class
```

---

# 18. `isinstance()` with AST

Example:

```python
isinstance(node, ast.Import)
```

means:

```text
"Is this AST node an Import node?"
```

---

# 19. Example

```python
import ast

tree = ast.parse("import os")

for node in ast.walk(tree):

    if isinstance(node, ast.Import):
        print("FOUND IMPORT")
```

Output:

```text
FOUND IMPORT
```

because parser created an:

```python
ast.Import
```

object.

---

# 20. Internal Mental Model

When parser sees:

```python
import os
```

it creates:

```python
Import(
    names=[
        alias(name='os')
    ]
)
```

objects internally.

So:

```python
isinstance(node, ast.Import)
```

checks whether current node object is an Import object.

---

# 21. Difference Between `Import` and `ImportFrom`

## `import os`

AST node:

```python
ast.Import
```

---

## `from os import path`

AST node:

```python
ast.ImportFrom
```

Example:

```python
import ast

tree = ast.parse("from os import path")

for node in ast.walk(tree):
    print(type(node).__name__)
```

Output:

```text
Module
ImportFrom
alias
```

---

# 22. AST is NOT Text

Most important concept:

AST is NOT printed tree text.

AST is:

```text
real Python objects connected together as a tree
```

Like:

```text
filesystem folders/files
```

but for source code structure.

---

# 23. Final Mental Model

## Source Code

```python
import os
```

---

## AST Objects

```text
Module object
 └── Import object
      └── alias object
```

---

## `ast.walk()`

Traverses:

```text
Module → Import → alias
```

---

## `type(node)`

Shows:

```python
<class '_ast.Module'>
<class '_ast.Import'>
<class '_ast.alias'>
```

because those are the actual Python object types.

---

# 24. Core Understanding

```python
ast.parse(code)
```

creates:

```text
tree of Python objects
```

Then:

```python
ast.walk(tree)
```

visits every object.

Then:

```python
type(node)
```

shows the class of each object.

That is why you see:

```python
<class '_ast.Module'>
<class '_ast.Import'>
<class '_ast.alias'>
```