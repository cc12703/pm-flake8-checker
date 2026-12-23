"""PM302: log messages and raised exception messages use English.

backend/AGENTS.md mandates English messages. Docstrings are out of scope
"""

import ast
import re

from .rule_base import ErrVisitor

_CJK = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff]")

_LOG_METHODS = frozenset(
    {"debug", "info", "warning", "warn", "error", "exception", "critical", "log"}
)


def _literalCjk(node):
    """True when a string constant inside node contains Chinese characters."""
    for sub in ast.walk(node):
        if (
            isinstance(sub, ast.Constant)
            and isinstance(sub.value, str)
            and _CJK.search(sub.value)
        ):
            return True
    return False


class _LanguageVisitor(ErrVisitor):
    def visit_Call(self, node):
        func = node.func
        if (
            isinstance(func, ast.Attribute)
            and func.attr in _LOG_METHODS
            and isinstance(func.value, ast.Name)
            and func.value.id == "logger"
        ):
            for arg in node.args:
                if _literalCjk(arg):
                    self._err(
                        node, "PM302", "log message contains Chinese, use English"
                    )
                    break
        self.generic_visit(node)

    def visit_Raise(self, node):
        if node.exc is not None and _literalCjk(node.exc):
            self._err(
                node, "PM302", "raised exception message contains Chinese, use English"
            )
        self.generic_visit(node)


def checkLanguage(tree, filename):
    """Return [(lineno, col, message)] for PM302 violations in tree."""
    errors = []
    visitor = _LanguageVisitor()
    visitor.visit(tree)
    errors.extend(visitor.errors)
    return errors
