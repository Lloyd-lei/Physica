"""
Module: calculus.py
Type: Implementation
Role: Defines calculus operations as inert AST nodes (Derivative, Integral).
Public API:
    - Derivative: Represents d/dx f(x) (unevaluated).
    - Integral: Represents int f(x) dx (unevaluated).
Dependencies:
    - Internal: physica.core.expr
    - External: None
Dependent Modules:
    - physica.engine.calculus (uses these as fallback).
To Implement:
    - Derivative: Support partial derivatives and multi-variable notation.
    - Integral: Support definite integrals with limits.
"""

from .expr import Expr

class Derivative(Expr):
    """Represents a derivative operation."""
    pass

class Integral(Expr):
    """Represents an integral operation."""
    pass

