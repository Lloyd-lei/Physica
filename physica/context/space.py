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
