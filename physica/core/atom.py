"""
Module: atom.py
Type: Implementation
Role: Defines atomic AST nodes (leaves) that have no children.
Public API:
    - Atom: Base class for leaf nodes.
    - Symbol: Represents a named variable.
    - Number: Represents a numeric constant.
Dependencies:
    - Internal: physica.core.expr
    - External: typing, dataclasses
Dependent Modules:
    - physica.engine.*
    - physica.recognizer.*
To Implement:
    - Symbol: Add metadata support (assumptions).
    - Number: Add support for rationals/complex.
"""

from dataclasses import dataclass
from .expr import Expr
from typing import Set, Union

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
    value: Union[float, int, complex]

    def structural_hash(self) -> int:
        return hash((type(self).__name__, self.value))
