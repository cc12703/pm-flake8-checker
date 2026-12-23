"""flake8 plugin entry point, registered as 'PM' via the flake8.extension entry point.

Rule implementations live in sibling modules, one file per rule:
pm_route (PM101), pm_base_model (PM102), pm_session (PM103), pm_language (PM302).
Behavior is pinned by tests/test_pm_checker.py.
"""

import importlib.metadata

from .pm_base_model import checkBaseModel
from .pm_language import checkLanguage
from .pm_route import checkRoute
from .pm_session import checkSession


class PMChecker:
    """flake8 AST plugin; runs every rule module and merges their errors."""

    name = "pm-flake8-checker"
    try:
        version = importlib.metadata.version("pm-flake8-checker")
    except importlib.metadata.PackageNotFoundError:
        version = "0"

    def __init__(self, tree, filename, lines=None):
        self.tree = tree
        self.filename = filename
        self.lines = lines

    def run(self):
        for line, col, text in (
            *checkRoute(self.tree, self.filename),
            *checkBaseModel(self.tree, self.filename),
            *checkSession(self.tree, self.filename),
            *checkLanguage(self.tree, self.filename),
        ):
            yield line, col, text, type(self)
