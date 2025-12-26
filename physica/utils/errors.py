"""
Module: errors.py
Type: Utility
Role: Defines the exception hierarchy for Physica.
Public API:
    - PhysicaError: Base exception.
Dependencies:
    - Internal: None
    - External: None
Dependent Modules:
    - All modules
To Implement:
    - Define subtypes: DimensionError, CompilerError, etc.
"""

class PhysicaError(Exception):
    """Base class for all Physica exceptions."""
    pass

