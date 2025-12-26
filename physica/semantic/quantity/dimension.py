"""
Module: dimension.py
Type: Implementation
Role: Defines physical dimensions and dimensional analysis rules.
Public API:
    - Dimension: Represents powers of base dimensions [L], [M], [T].
Dependencies:
    - Internal: None
    - External: dataclasses, typing
Dependent Modules:
    - physica.transform.dimension_check
To Implement:
    - __mul__, __pow__: Implement dimension arithmetic.
"""

from dataclasses import dataclass, field
from typing import Dict

@dataclass(frozen=True)
class Dimension:
    """
    Represents physical dimensions as a map of base powers.
    
    Example: Acceleration -> {L: 1, T: -2}
    """
    powers: Dict[str, int] = field(default_factory=dict)
    
    @staticmethod
    def dimensionless():
        return Dimension({})
    
    def __mul__(self, other: "Dimension") -> "Dimension":
        # Implementation to merge powers
        return NotImplemented
