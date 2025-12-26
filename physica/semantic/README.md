# Physica Semantic Module

The `semantic` module handles physical meaning (dimensions, units) and tensor index semantics. It acts as a constraint and consistency layer.

## Goals

*   **Dimensional Consistency**: Enforce rules like "Length + Time is illegal".
*   **Fail Fast**: Catch semantic errors early before attempted compilation.
*   **Tensor Semantics**: Manage Einstein summation, index raising/lowering, and covariance/contravariance.

## Key Classes

*   **`Dimension`**: Represents physical dimensions (L, M, T, etc.).
*   **`Unit`**: Represents concrete units (meter, kg, second).
*   **`QuantitySymbol`**: A Symbol that carries dimension/unit metadata.
*   **`Index`**: Represents a tensor index with covariant/contravariant properties.

## Design Rules (from Rubric)

1.  **Strict Dimension Checking**: Operations must validte dimensions.
2.  **Explicit Indices**: Indices are first-class citizens, distinguishing between upper ($\mu$) and lower ($\mu$).
3.  **Operator Algebra**: Explicit commutation rules.

