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
