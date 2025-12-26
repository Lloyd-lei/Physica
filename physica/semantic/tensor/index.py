from dataclasses import dataclass

@dataclass(frozen=True)
class Index:
    """
    Represents a tensor index.
    
    Attributes:
        name: The label of the index (e.g., 'mu', 'i').
        covariant: True for lower index (subscript), False for upper (superscript).
    """
    name: str
    covariant: bool = True  # Default to lower index
