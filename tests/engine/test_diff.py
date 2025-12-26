import pytest
from physica.engine.calculus import diff
from physica.core.atom import Symbol

@pytest.mark.xfail(reason="Diff not implemented yet")
def test_diff_symbol(x):
    """Test differentiation of a symbol."""
    assert diff(x, x) == Symbol("1")  # Should return Number(1) eventually
    assert diff(x, Symbol("y")) == Symbol("0")

