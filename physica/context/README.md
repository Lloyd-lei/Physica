# Physica Context Module

The `context` module explicitly defines the mathematical and physical environment in which expressions are evaluated. This decouples the "syntax" (core Expr) from the "semantics" (space, metric, coordinates).

## Goals

*   **Decoupling**: `Expr` nodes do not store context. Context is passed explicitly to operations like `diff` or `simplify`.
*   **Immutability**: Context objects are lightweight and immutable configurations.
*   **Hierarchy**: Supports defining Spaces, Coordinate Systems, Metrics, and Measures.

## Key Classes

*   **`Space`**: Mathematical space definition (e.g., $R^3$, Hilbert Space).
*   **`CoordinateSystem`**: Definition of coordinates (Cartesian, Spherical).
*   **`Metric`**: The metric tensor $g_{ij}$ defining distances and dot products.
*   **`Measure`**: Integration measure (e.g., $d^3x$).

## Design Rules (from Rubric)

1.  **Lightweight Objects**: Use `@dataclass(frozen=True)`.
2.  **Explicit Passing**: Operations requiring geometric meaning must take `ctx` as an argument.
3.  **No Backend Deps**: Context definitions are symbolic, not numerical arrays.

