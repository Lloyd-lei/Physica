"""
Module: operations.py
Type: Implementation
Role: Defines algebraic operations (Add, Mul, Pow) as AST nodes.
Public API:
    - Add: Symbolic addition.
    - Mul: Symbolic multiplication.
    - Pow: Symbolic power.
Dependencies:
    - Internal: physica.core.expr
    - External: None
Dependent Modules:
    - physica.engine.*
To Implement:
    - Add/Mul: Implement flattening and sorting in __init__ for canonicalization.
"""

from .expr import Expr

class Add(Expr):
    """Addition operation."""
    pass

class Mul(Expr):
    """Multiplication operation."""
    pass

class Pow(Expr):
    """Power operation."""
    pass

