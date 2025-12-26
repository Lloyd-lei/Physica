"""
Module: tensor.py
Type: Implementation
Role: Defines tensor-specific structural nodes.
Public API:
    - TensorExpr: Base for tensor expressions.
Dependencies:
    - Internal: physica.core.expr
    - External: None
Dependent Modules:
    - physica.semantic.tensor.*
To Implement:
    - TensorExpr: Add shape/rank properties.
"""

from .expr import Expr

class TensorExpr(Expr):
    """Base class for tensor expressions."""
    pass

