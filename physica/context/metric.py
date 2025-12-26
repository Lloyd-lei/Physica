from dataclasses import dataclass
from typing import Any

@dataclass(frozen=True)
class Metric:
    """
    Represents a metric tensor.
    
    This is a symbolic placeholder. The actual tensor components
    would be resolved via the engine/recognizer given a context.
    """
    signature: Any = None  # e.g., (+, -, -, -)
    is_diagonal: bool = False
