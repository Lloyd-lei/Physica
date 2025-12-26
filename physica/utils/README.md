# Physica Utils Module

The `utils` module contains shared utilities for error handling, caching, debugging, and configuration.

## Key Components

*   **`errors.py`**: The hierarchy of Physica exceptions (`PhysicaError`, `DimensionError`).
*   **`cache.py`**: Memoization decorators and structural hashing helpers.
*   **`debug.py`**: Tools for inspecting ASTs and Recognizer traces.

## Design Rules

1.  **Minimal Dependencies**: Utils should be importable by most other modules (watch for circular deps with `core`).

