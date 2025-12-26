from dataclasses import dataclass, field
from typing import Tuple, Set, Any, Protocol, runtime_checkable

@runtime_checkable
class ExprProtocol(Protocol):
    """Protocol defining the interface for all expressions."""
    
    @property
    def children(self) -> Tuple["ExprProtocol", ...]: ...
    
    def structural_hash(self) -> int: ...
    
    @property
    def free_symbols(self) -> Set[str]: ...

@dataclass(frozen=True)
class Expr:
    """
    Base class for all symbolic expressions.
    
    Invariants:
    - Immutable (frozen=True)
    - Hashable
    - Structure-aware equality
    """
    
    @property
    def children(self) -> Tuple["Expr", ...]:
        return ()

    def structural_hash(self) -> int:
        return hash((type(self).__name__, self.children))
    
    @property
    def free_symbols(self) -> Set[str]:
        return set()

    def __hash__(self) -> int:
        return self.structural_hash()
    
    def __eq__(self, other: Any) -> bool:
        if not isinstance(other, Expr):
            return NotImplemented
        return self.structural_hash() == other.structural_hash()

    def __add__(self, other: Any) -> "Expr":
        # Placeholder for deferred operation
        return NotImplemented

    def __radd__(self, other: Any) -> "Expr":
        return NotImplemented
    
    # ... other operators ...
