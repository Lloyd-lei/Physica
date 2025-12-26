# Testing Guide

Physica uses a layered testing strategy to ensure correctness from the AST level up to numerical simulation.

## Test Layers

1.  **Unit Tests (`tests/core`, `tests/semantic`)**:
    *   Verify immutability, hashing, and structural equality.
    *   Verify type constraints (e.g., Dimensions).
    *   **Mocking**: Minimal mocking; prefer real `Expr` nodes as they are lightweight.

2.  **Engine Tests (`tests/engine`, `tests/transform`)**:
    *   Verify symbolic rules (e.g., `diff(x**2) == 2*x`).
    *   **Property-Based**: Use `hypothesis` to generate random expressions and verify invariants (e.g., `diff(f+g) == diff(f) + diff(g)`).

3.  **Integration Tests (`tests/compiler`, `tests/physics`)**:
    *   Verify the full pipeline: `Expr -> Compile -> Run`.
    *   Compare against `numpy` or `scipy` ground truth.

## Running Tests

*   Run all: `pytest`
*   Run specific module: `pytest tests/core`
*   Run with coverage: `pytest --cov=physica`

