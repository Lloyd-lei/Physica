import pytest
from physica.core.expr import Expr
from physica.core.atom import Symbol, Number

def test_expr_immutability(x):
    """Test that Expr nodes are immutable."""
    with pytest.raises(AttributeError):
        x.name = "z"

def test_expr_hashing(x, y):
    """Test structural hashing."""
    assert hash(x) == hash(Symbol("x"))
    assert hash(x) != hash(y)
    assert Symbol("x") == Symbol("x")

@pytest.mark.xfail(reason="Operations not implemented yet")
def test_expr_arithmetic(x, one):
    """Test basic arithmetic construction."""
    expr = x + one
    assert isinstance(expr, Expr)

