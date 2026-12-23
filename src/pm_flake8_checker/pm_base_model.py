"""PM102: interface data types are dataclass, never pydantic BaseModel.

backend/AGENTS.md defines interface data with dataclass only.
"""

import ast

from .rule_base import ErrVisitor


class _BaseModelVisitor(ErrVisitor):
    def visit_ClassDef(self, node):
        for base in node.bases:
            if ast.unparse(base).split(".")[-1] == "BaseModel":
                self._err(
                    node,
                    "PM102",
                    f"class '{node.name}' inherits pydantic BaseModel, use dataclass",
                )
        self.generic_visit(node)


def checkBaseModel(tree, filename):
    """Return [(lineno, col, message)] for PM102 violations in tree."""
    visitor = _BaseModelVisitor()
    visitor.visit(tree)
    return visitor.errors
