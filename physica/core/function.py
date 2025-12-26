from .expr import Expr

class FunctionCall(Expr):
    """Represents a function call like sin(x)."""
    def __init__(self, func, args):
        self.func = func
        self.args = args

