"""PM101: every FastAPI route needs a stable operation_id and a docstring.

fastapi-mcp uses operation_id as the MCP tool id and the docstring as the
tool description, so a route without them is broken for MCP clients.
"""

import ast

from .rule_base import ErrVisitor

# Object names whose HTTP-method decorators mark a FastAPI route.
# app/main.py decorates `app`; feature modules decorate `router`.
_ROUTE_OBJECTS = frozenset({"app", "router", "sysRouter", "apiRouter"})
_HTTP_METHODS = frozenset({"get", "post", "put", "patch", "delete", "head", "options"})


def _isRouteDecorator(decorator):
    """True for @<router>.<http-method>(...) on a known router object."""
    if not isinstance(decorator, ast.Call):
        return False
    func = decorator.func
    if not isinstance(func, ast.Attribute) or func.attr not in _HTTP_METHODS:
        return False
    return isinstance(func.value, ast.Name) and func.value.id in _ROUTE_OBJECTS


def _operationId(decorator):
    """operation_id keyword value; '' when missing or empty."""
    for kw in decorator.keywords:
        if kw.arg == "operation_id" and isinstance(kw.value, ast.Constant):
            value = kw.value.value
            if isinstance(value, str) and value:
                return value
    return ""


class _RouteVisitor(ErrVisitor):
    def _checkRoute(self, node):
        for decorator in node.decorator_list:
            if not _isRouteDecorator(decorator):
                continue
            if not _operationId(decorator):
                self._err(
                    node, "PM101", f"route '{node.name}' missing non-empty operation_id"
                )
            if ast.get_docstring(node) is None:
                self._err(node, "PM101", f"route '{node.name}' missing docstring")

    def visit_FunctionDef(self, node):
        self._checkRoute(node)
        self.generic_visit(node)

    def visit_AsyncFunctionDef(self, node):
        self._checkRoute(node)
        self.generic_visit(node)


def checkRoute(tree, filename):
    """Return [(lineno, col, message)] for PM101 violations in tree."""
    visitor = _RouteVisitor()
    visitor.visit(tree)
    return visitor.errors
