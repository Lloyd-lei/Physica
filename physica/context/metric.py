"""
Module: metric.py
Type: Implementation (Data Class)
Role: Defines the metric structure on a space.
Public API:
    - Metric: Represents g_ij.
Dependencies:
    - Internal: None
    - External: dataclasses
Dependent Modules:
    - physica.semantic.tensor.contraction
To Implement:
    - Metric: Add method to get component Expr given coordinates.
"""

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
