# Physica Compiler Module

The `compiler` module bridges the gap between symbolic Expressions (`core`) and numerical execution (`ir` -> `backend`).

## Goals

*   **Pipeline**: Define a standard compilation flow: `Recognize -> Select Lowering -> Lower -> Optimize -> Emit`.
*   **Extensibility**: New physics or math types can be supported by adding new lowering passes without changing the core compiler loop.
*   **Targeting**: Support multiple backends (NumPy, Torch, JAX) via different Emitters.

## Pipeline Steps

1.  **Recognize**: Use `recognizer` to identify traits (e.g., "This is a linear ODE").
2.  **Lowering Selection**: Choose the best strategy based on traits (e.g., "Use StateSpaceLowering for linear ODE").
3.  **Lowering**: Convert `Expr` + `Context` -> `IR`.
4.  **Optimization**: Optimize the IR (CSE, Fusion).
5.  **Emission**: Convert `IR` -> Backend Code.

## Design Rules (from Rubric)

1.  **Traits Driven**: Compilation path is decided by traits, not `isinstance` checks on Expr.
2.  **One-way**: Compiler depends on everything else, but nothing depends on Compiler.

