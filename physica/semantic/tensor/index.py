"""
Module: index.py
Type: Implementation
Role: Defines tensor indices and covariance properties.
Public API:
    - Index: Represents an index like 'mu' (up/down).
Dependencies:
    - Internal: None
    - External: dataclasses
Dependent Modules:
    - physica.semantic.tensor.contraction
To Implement:
    - Index: Add equality check (name + covariance).
"""

from dataclasses import dataclass

@dataclass(frozen=True)
class Index:
    """
    Represents a tensor index.
    
    Attributes:
        name: The label of the index (e.g., 'mu', 'i').
        covariant: True for lower index (subscript), False for upper (superscript).
    """
    name: str
    covariant: bool = True  # Default to lower index
