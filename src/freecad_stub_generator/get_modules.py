# SPDX-FileCopyrightText: Copyright (c) 2022-2026, Jared Cook
# SPDX-License-Identifier: GPL-3.0-or-later
"""Discover FreeCAD and Qt for Python (PySide) modules."""

import importlib
import itertools
import pkgutil
import re
import sys
from re import Pattern
from types import ModuleType
from typing import Any

# Qt for Python bindings, in the order they are tried. FreeCAD ships its own
# ``PySide`` package that forwards to whichever binding FreeCAD was built with;
# FreeCAD 1.x and later use PySide6, older releases use PySide2.
QT_BINDINGS: tuple[str, ...] = ("PySide", "PySide6", "PySide2")

# Regex patterns to match FreeCAD modules and workbenches
FREECAD_SEARCH_ITEMS: list[Pattern[str]] = [
    re.compile(r"^.*freecad.*$", re.IGNORECASE),
    re.compile(r"^Arch$", re.IGNORECASE),
    re.compile(r"^Draft$", re.IGNORECASE),
    re.compile(r"^.*draw.*$", re.IGNORECASE),
    re.compile(r"^.*fem.*$", re.IGNORECASE),
    re.compile(r"^.*image.*$", re.IGNORECASE),
    re.compile(r"^.*inspection.*$", re.IGNORECASE),
    re.compile(r"^.*mesh.*$", re.IGNORECASE),
    re.compile(r"^.*part.*$", re.IGNORECASE),
    re.compile(r"^Path$", re.IGNORECASE),
    re.compile(r"^Points$", re.IGNORECASE),
    re.compile(r"^.*raytracing.*$", re.IGNORECASE),
    re.compile(r"^.*reverseengineering.*$", re.IGNORECASE),
    re.compile(r"^.*robot.*$", re.IGNORECASE),
    re.compile(r"^.*sketcher.*$", re.IGNORECASE),
    re.compile(r"^.*techdraw.*$", re.IGNORECASE),
    re.compile(r"^.*test.*$", re.IGNORECASE),
    re.compile(r"Web$", re.IGNORECASE),
]

# Regex patterns to match PySide, PySide6 and PySide2 modules
PYSIDE_SEARCH_ITEMS: list[Pattern[str]] = [re.compile(r"^.*pyside.*$", re.IGNORECASE)]


def search_package_modules(queries: list[Pattern[str]]) -> list[str]:
    """Search all imported modules for names matching the regex patterns."""
    available_modules = tuple(sys.modules)

    def regex_search(query: Pattern[str], module: str) -> list[str]:
        results = re.findall(query, module)
        return list(filter(None, results))

    found_modules = list(
        itertools.chain(
            *[
                list(
                    itertools.chain(
                        *[regex_search(query, module) for module in available_modules]
                    )
                )
                for query in queries
            ]
        )
    )
    return found_modules


def search_package_submodules(package: Any) -> list[str]:
    """Return a list of submodules for the specified package."""
    prefix = package.__name__ + "."
    package_path: list[str] = list(getattr(package, "__path__", ()))

    def walk_submodule_path(prefix: str, path: list[str]) -> list[str]:
        result: list[str] = []
        for _, module_name, _ in pkgutil.iter_modules(path, prefix):
            result.append(module_name)
        return result

    results = list(
        itertools.chain(*[walk_submodule_path(prefix, [path]) for path in package_path])
    )
    return results


def freecad_module_search() -> list[str]:
    """Return all FreeCAD modules and submodules."""
    package = importlib.import_module("FreeCAD")
    modules = search_package_modules(FREECAD_SEARCH_ITEMS)
    sub_modules = search_package_submodules(package)
    return sorted(set(modules + sub_modules))


def qt_binding() -> ModuleType:
    """Import and return the first available Qt for Python binding.

    Tries the names in ``QT_BINDINGS`` in order. Raises ImportError if none
    of them can be imported.
    """
    for name in QT_BINDINGS:
        try:
            return importlib.import_module(name)
        except ImportError:
            continue
    raise ImportError(
        f"No Qt for Python binding found (tried {', '.join(QT_BINDINGS)})."
    )


def pyside_module_search() -> list[str]:
    """Return all modules and submodules of the Qt binding chosen by qt_binding()."""
    package = qt_binding()
    modules = search_package_modules(PYSIDE_SEARCH_ITEMS)
    sub_modules = search_package_submodules(package)
    return sorted(set(modules + sub_modules))
