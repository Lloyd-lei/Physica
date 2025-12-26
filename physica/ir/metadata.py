"""
Module: metadata.py
Type: Protocol / Data Class
Role: Defines standard metadata carried by all IR nodes.
Public API:
    - IRMetadata: Stores shape, dtype, device.
    - IRNode: Protocol ensuring metadata presence.
Dependencies:
    - Internal: None
    - External: typing, dataclasses
Dependent Modules:
    - physica.ir.*
To Implement:
    - IRMetadata: Add support for sparsity flags.
"""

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
