from typing import Protocol, Any, Tuple, Optional
from dataclasses import dataclass

@dataclass(frozen=True)
class IRMetadata:
    """Metadata for IR nodes."""
    shape: Tuple[int, ...]
    dtype: str
    device: Optional[str] = None

class IRNode(Protocol):
    """Protocol for all IR nodes."""
    metadata: IRMetadata
