"""
Module: ode_to_state_space.py
Type: Implementation (Lowering Pass)
Role: Converts high-order ODEs to first-order state space IR.
Public API:
    - ode_to_state_space: The lowering function.
Dependencies:
    - Internal: physica.core.equation, physica.ir.matrix
    - External: None
Dependent Modules:
    - physica.compiler.pipeline
To Implement:
    - ode_to_state_space: Extract A, B, C, D matrices from linear ODE.
"""

def ode_to_state_space(expr, ctx):
    """Lowers ODE to state space form."""
    pass

