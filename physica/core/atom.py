from dataclasses import dataclass
from .expr import Expr
from typing import Set

@dataclass(frozen=True)
class Atom(Expr):
    """Base class for atomic expressions (leaves in the AST)."""
    pass

@dataclass(frozen=True)
class Symbol(Atom):
    """
    Represents a symbolic variable.
    
    Example: Symbol("x")
    """
    name: str

    def structural_hash(self) -> int:
        return hash((type(self).__name__, self.name))

    @property
    def free_symbols(self) -> Set[str]:
        return {self.name}

@dataclass(frozen=True)
class Number(Atom):
    """
    Represents a numeric constant.
    
    Example: Number(3.14)
    """
    value: float | int | complex

    def structural_hash(self) -> int:
        return hash((type(self).__name__, self.value))
