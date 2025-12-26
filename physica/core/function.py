"""
Module: function.py
Type: Implementation
Role: Defines symbolic function calls.
Public API:
    - FunctionCall: Represents f(x).
    - FunctionSymbol: Represents the symbol 'f'.
Dependencies:
    - Internal: physica.core.expr
    - External: None
Dependent Modules:
    - physica.engine.*
To Implement:
    - FunctionCall: Validate argument count against function signature.
"""

from .expr import Expr

class FunctionCall(Expr):
    """Represents a function call like sin(x)."""
    def __init__(self, func, args):
        self.func = func
        self.args = args

