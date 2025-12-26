# Physica Engine Module

The `engine` module contains the symbolic manipulation logic. It applies mathematical rules to transform expressions.

## Goals

*   **Symbolic Only**: Does **NOT** perform numerical execution.
*   **Rules**: Implements calculus, algebra, and series expansion rules.
*   **Fallback**: Operations that cannot be fully evaluated must return a symbolic representation (e.g., `Derivative` node), not fail.

## Key Functions

*   **`diff(expr, var, ctx)`**: Symbolic differentiation.
*   **`expand(expr)`**: Algebraic expansion.
*   **`simplify(expr, ctx)`**: General simplification (may reside in `transform` or use engine rules).

## Design Rules (from Rubric)

1.  **Pure Functions**: Logic should be stateless where possible.
2.  **Context Aware**: Complex operations (like gradient in curvilinear coordinates) depend on `Context`.
3.  **No Backend Deps**: Strictly symbolic.

