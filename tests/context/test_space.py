import pytest
from physica.context.space import Space

def test_space_immutability():
    """Test that Space is immutable."""
    r3 = Space("R3", 3)
    with pytest.raises(AttributeError):
        r3.dimension = 4

