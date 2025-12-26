# Contributing to Physica

Thank you for your interest in contributing to Physica! As a system aimed at rigorous physical derivation, we maintain high standards for code quality and interface stability.

## Distributed Development Workflow

To allow multiple developers to work in parallel, we follow these rules:

1.  **Contract First**: Before implementing logic, agree on the Interface Contract (Type signatures in `core/`, `engine/`, etc.). Do not change public method signatures without discussion.
2.  **Branching**: Use feature branches named `feature/<module>-<desc>` (e.g., `feature/engine-diff-rules`).
3.  **No Breaking Changes**: If you must change a core interface, you are responsible for updating all dependent modules.

## Code Standards

We strive for "Rust-like" rigor in Python:

*   **Strict Typing**: All public functions and classes MUST have type hints. Use `mypy` to verify.
*   **Immutability**: `Expr` nodes and `Context` objects are immutable. Never mutate `self`.
*   **Documentation**: Every public API must have a docstring explaining:
    *   Args and Returns types.
    *   Invariants (e.g., "Returns a sorted tuple").
    *   Failure modes (e.g., "Returns Derivative node if differentiation fails").

## Development Environment

1.  **Install**: `uv sync` (or `pip install -e ".[dev]"`)
2.  **Lint**: `ruff check .`
3.  **Type Check**: `mypy .`
4.  **Test**: `pytest`

## Pull Request Process

1.  Ensure `mypy` and `pytest` pass locally.
2.  Add a test case in `tests/` that covers your new feature.
3.  Link to the relevant Issue/Task.

