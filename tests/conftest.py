import pytest
from physica.core.atom import Symbol, Number

@pytest.fixture
def x():
    return Symbol("x")

@pytest.fixture
def y():
    return Symbol("y")

@pytest.fixture
def one():
    return Number(1)

