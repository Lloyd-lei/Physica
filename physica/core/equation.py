"""
Module: equation.py
Type: Implementation
Role: Defines equality and relational nodes.
Public API:
    - Eq: Represents LHS = RHS.
Dependencies:
    - Internal: physica.core.expr
    - External: None
Dependent Modules:
    - physica.engine.differential_eq
To Implement:
    - Eq: Add methods to move terms (lhs - rhs = 0).
"""

from .expr import Expr

class Eq(Expr):
    """Represents an equality."""
    pass

