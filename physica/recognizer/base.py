"""
Module: base.py
Type: Base Class / Interface
Role: Defines the contract for all Recognizers.
Public API:
    - Recognizer: Abstract base class.
    - RecognizeResult: Data class for results.
Dependencies:
    - Internal: physica.core.expr
    - External: dataclasses, typing
Dependent Modules:
    - physica.recognizer.registry
To Implement:
    - match: Must be read-only and return None on failure.
"""

from dataclasses import dataclass, field
from typing import Set, List, Any, Optional
from physica.core.expr import Expr

@dataclass(frozen=True)
class RecognizeResult:
    """
    The result of a recognition attempt.
    
    Attributes:
        traits: Set of capability strings (e.g., "linear", "self_adjoint").
        kind: Primary classification (e.g., "ODE", "Matrix").
        confidence: 0.0 to 1.0 score.
        evidence: Description of why this classification was made.
        suggested_transforms: List of transform names to apply next.
    """
    traits: Set[str]
    kind: str
    confidence: float = 1.0
    evidence: Optional[str] = None
    suggested_transforms: List[str] = field(default_factory=list)

class Recognizer:
    """
    Base class for all recognizers.
    
    Contract:
    - match() must be read-only on expr.
    - match() must return None if it cannot recognize the expression.
    """
    def match(self, expr: Expr, ctx: Any) -> Optional[RecognizeResult]:
        """
        Analyze the expression and return recognition results.
        
        Args:
            expr: The expression to analyze.
            ctx: The context (Space, etc.).
            
        Returns:
            RecognizeResult if recognized, None otherwise.
        """
        raise NotImplementedError
