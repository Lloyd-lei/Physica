# Physica Recognizer Module

The `recognizer` identifies structures and traits within expressions. It is the "brain" that decides what mathematical objects we are dealing with (e.g., "This is a linear ODE" or "This is a Hamiltonian").

## Goals

*   **Read-Only**: Recognizers analyze expressions but **NEVER** modify them.
*   **Traits over Types**: Uses a multi-label system (TraitSet) instead of a rigid class hierarchy.
*   **Evidence**: Can optionally provide evidence or confidence scores for its decisions.

## Key Classes

*   **`Recognizer`**: Abstract base class for all recognizers.
*   **`RecognizeResult`**: Standard output format containing traits and metadata.
*   **`TraitSet`**: Collection of identified capabilities (e.g., `linear`, `self_adjoint`).

## Design Rules (from Rubric)

1.  **Match Interface**: `match(expr, ctx) -> RecognizeResult | None`.
2.  **Registry**: Recognizers are registered and run based on priority.
3.  **Traceable**: The recognition process should be debuggable.

