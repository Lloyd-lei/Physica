"""
Module: tensor_to_einsum.py
Type: Implementation (Lowering Pass)
Role: Converts tensor expressions to optimal einsum strings.
Public API:
    - tensor_to_einsum: The lowering function.
Dependencies:
    - Internal: physica.core.tensor, physica.ir.tensor_ir
    - External: None
Dependent Modules:
    - physica.compiler.pipeline
To Implement:
    - tensor_to_einsum: Traverse AST and build Einstein summation string.
"""

def tensor_to_einsum(expr, ctx):
    """Lowers tensor expr to EinsumIR."""
    pass

