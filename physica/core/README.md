# Physica Core Module

The `core` module defines the fundamental building blocks of the Physica symbolic system. It contains the abstract syntax tree (AST) nodes that represent mathematical expressions.

## Goals

*   **Immutability**: All expression nodes must be immutable. This ensures safety and enables hashing.
*   **Hashability**: All nodes must be hashable to support memoization and caching.
*   **Independence**: This module must **NOT** depend on any other Physica modules or external heavy libraries (numpy, torch, etc.).
*   **Structure-Only**: Core nodes only represent the *structure* of an expression. Physical meaning (units, coordinate systems) is handled by `context` and `semantic`.

## Key Classes

*   **`Expr`**: The abstract base class for all expression nodes.
    *   `children`: Tuple of child expressions.
    *   `structural_hash`: Unique hash determined by the structure.
    *   `free_symbols`: Set of free symbols in the expression.
*   **`Atom`**: Base class for leaf nodes (no children).
*   **`Symbol`**: Represents a named variable (e.g., $x, m, \theta$).
    *   **Invariant**: Two symbols with the same name are considered equal structurally.
*   **`Number`**: Represents a numeric constant.
    *   **Invariant**: Must not be confused with `Symbol`. Wraps Python numbers (int, float, complex) or rationals.
*   **`Operation`**: Base class for operations (Add, Mul, Pow, etc.).
*   **`FunctionCall`**: Represents a mathematical function application $f(x)$.

## Design Rules (from Rubric)

1.  **Immutability**: Use `@dataclass(frozen=True)` for all node implementations.
2.  **No hidden state**: No mutable internal caches that affect equality.
3.  **Strict Typing**: All methods must have type annotations.

