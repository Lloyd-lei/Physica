"""
Module: space.py
Type: Implementation (Data Class)
Role: Defines mathematical spaces.
Public API:
    - Space: Represents a space like R^n or Hilbert Space.
Dependencies:
    - Internal: None
    - External: dataclasses
Dependent Modules:
    - physica.context.coordinate.*
To Implement:
    - Space: Add topology properties.
"""

from dataclasses import dataclass
from typing import Optional

@dataclass(frozen=True)
class Space:
    """
    Represents a mathematical space.
    
    Example: RealLine, R3, HilbertSpace
    """
    name: str
    dimension: int | float  # float for fractional dimensions?
    
    # Potential future fields: topology, field_type
