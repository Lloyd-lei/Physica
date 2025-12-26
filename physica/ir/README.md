# Physica IR (Intermediate Representation) Module

The `ir` module defines the target structures for compilation. These structures are closer to numerical execution and remove symbolic ambiguity.

## Goals

*   **Executable**: IR nodes map directly to numerical operations (Matrix multiplication, Einsum, Sampling).
*   **Metadata**: IR must carry executable metadata: `dtype`, `shape`, `device`.
*   **No Core Dependency**: IR should generally not depend on `physica.core.Expr`. It stands alone as a computation graph.

## Key Classes

*   **`MatrixIR`**: Dense/Sparse/Block matrix operations.
*   **`OperatorGraphIR`**: Directed graph of operators.
*   **`TensorIR`**: Einsum-like tensor contraction plans.
*   **`ProbabilisticIR`**: MCMC/Sampler specifications.

## Design Rules (from Rubric)

1.  **Explicit Metadata**: `shape` and `dtype` are required.
2.  **Backend Agnostic**: IR is not NumPy or Torch code yet. It's a structured description of *what* to compute.
3.  **Serialization**: IR should be easily serializable (future goal).

