"""PM103: DB sessions stay inside app/data/model/ (transaction boundary).

SQLAlchemy session handling is owned by the model layer; routes and
services must call the model functions instead of opening sessions.
"""

from .rule_base import ErrVisitor


class _SessionVisitor(ErrVisitor):
    def __init__(self, filename):
        super().__init__()
        self.filename = filename.replace("\\", "/")

    def visit_Name(self, node):
        if node.id == "_Session" and "data/model" not in self.filename:
            self._err(node, "PM103", "_Session used outside app/data/model/")
        self.generic_visit(node)


def checkSession(tree, filename):
    """Return [(lineno, col, message)] for PM103 violations in tree."""
    visitor = _SessionVisitor(filename)
    visitor.visit(tree)
    return visitor.errors
