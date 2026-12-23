"""Shared helpers for PM rule modules."""

import ast


class ErrVisitor(ast.NodeVisitor):
    """Base visitor that collects (lineno, col, 'CODE msg') error tuples."""

    def __init__(self):
        self.errors = []

    def _err(self, node, code, msg):
        self.errors.append((node.lineno, node.col_offset, f"{code} {msg}"))
