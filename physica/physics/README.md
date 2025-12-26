# Physica Physics Module

The `physics` module contains high-level "recipes" and domain-specific APIs. It does **not** introduce new low-level mechanisms. Instead, it composes `core`, `engine`, and `context` to solve standard physics problems.

## Goals

*   **User Friendly**: Provide familiar APIs for physicists (e.g., `SchrodingerEquation`, `EulerLagrange`).
*   **Composition**: Demonstrate how to use the lower layers of Physica.
*   **Standard Library**: A growing collection of standard models and derivations.

## Organization

*   `mechanics/`: Classical mechanics (Lagrangian, Hamiltonian).
*   `quantum/`: Quantum mechanics (Operators, States).
*   `em/`: Electromagnetism (Maxwell's).
*   `statmech/`: Statistical Mechanics.
*   `fluids/`: Fluid Dynamics.

## Design Rules (from Rubric)

1.  **No New Internals**: Physics modules should mostly generate `Expr` trees and Contexts.
2.  **Course-Level API**: Naming should match standard physics textbooks.

