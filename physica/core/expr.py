"""
Module: expr.py
Type: Protocol / Base Class
Role: Defines the fundamental `Expr` protocol and base class for all AST nodes.
Public API:
    - ExprProtocol: The structural protocol for expressions.
    - Expr: The immutable, hashable base class implementation.
Dependencies:
    - Internal: None
    - External: typing, dataclasses
Dependent Modules:
    - All other modules in physica depend on this.
To Implement:
    - __add__, __mul__ etc.: Must return symbolic Operation nodes (e.g. Add, Mul).
"""

from dataclasses import dataclass, field
from typing import Tuple, Set, Any, Protocol, runtime_checkable, Optional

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
        """Returns immediate child nodes."""
        return ()

    def structural_hash(self) -> int:
        """Returns a hash unique to the structure of the expression."""
        return hash((type(self).__name__, self.children))
    
    @property
    def free_symbols(self) -> Set[str]:
        """Returns the set of free symbols in this expression."""
        return set()

    def __hash__(self) -> int:
        return self.structural_hash()
    
    def __eq__(self, other: Any) -> bool:
        if not isinstance(other, Expr):
            return NotImplemented
        return self.structural_hash() == other.structural_hash()

    def __add__(self, other: Any) -> "Expr":
        """
        Symbolic addition.
        Contract: Returns an 'Add' node or simplified Expr.
        """
        return NotImplemented

    def __radd__(self, other: Any) -> "Expr":
        return NotImplemented
    
    def __mul__(self, other: Any) -> "Expr":
        """
        Symbolic multiplication.
        Contract: Returns a 'Mul' node or simplified Expr.
        """
        return NotImplemented
    
    def __rmul__(self, other: Any) -> "Expr":
        return NotImplemented

    def __pow__(self, other: Any) -> "Expr":
        """
        Symbolic power.
        Contract: Returns a 'Pow' node or simplified Expr.
        """
        return NotImplemented
