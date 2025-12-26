from dataclasses import dataclass, field
from typing import Set, List, Any, Optional
from physica.core.expr import Expr

@dataclass(frozen=True)
class RecognizeResult:
    """
    The result of a recognition attempt.
    """
    traits: Set[str]
    kind: str
    confidence: float = 1.0
    evidence: Optional[str] = None
    suggested_transforms: List[str] = field(default_factory=list)

class Recognizer:
    """
    Base class for all recognizers.
    """
    def match(self, expr: Expr, ctx: Any) -> Optional[RecognizeResult]:
        raise NotImplementedError
