"""
Module: operator.py
Type: Implementation
Role: Defines abstract operator nodes.
Public API:
    - OperatorSymbol: Represents an operator (e.g. Hamiltonian H).
Dependencies:
    - Internal: physica.core.expr
    - External: None
Dependent Modules:
    - physica.semantic.operator.*
To Implement:
    - OperatorSymbol: Add traits (Hermitian, Unitary).
"""

from .expr import Expr

class OperatorSymbol(Expr):
    """Represents an abstract operator."""
    pass

