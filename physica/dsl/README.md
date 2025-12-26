# Physica DSL Module

The `dsl` (Domain Specific Language) module provides the user-facing surface API. It is syntactic sugar designed to make writing physics formulas in Python feel natural.

## Goals

*   **Concise**: `symbols('x y')` instead of `Symbol('x'), Symbol('y')`.
*   **Context Management**: Helpers to easily set up contexts (`with Euclidean3D: ...`).
*   **Shortcuts**: Common operators (`grad`, `div`, `curl`) available directly.

## Design Rules

1.  **Thin Layer**: DSL should mostly delegate to `core` and `engine`.
2.  **No Logic**: Do not implement complex logic here; just shortcuts.

