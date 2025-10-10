# coding: utf-8
"""Module to discover FreeCAD and PySide2 modules.

© All rights reserved. Jared Cook

See the LICENSE.TXT file for more details.

Author: Jared Cook
"""
import itertools
import pkgutil
import re
import sys
from typing import List, Pattern

import FreeCAD
import PySide2

# Regex patterns to match FreeCAD modules and workbenches
freecadSearchItems: List[Pattern] = [
    re.compile(r"^.*freecad.*$(?i)"),
    re.compile(r"^Arch$(?i)"),
    re.compile(r"^Draft$(?i)"),
    re.compile(r"^.*draw.*$(?i)"),
    re.compile(r"^.*fem.*$(?i)"),
    re.compile(r"^.*image.*$(?i)"),
    re.compile(r"^.*inspection.*$(?i)"),
    re.compile(r"^.*mesh.*$(?i)"),
    re.compile(r"^.*part.*$(?i)"),
    re.compile(r"^Path$(?i)"),
    re.compile(r"^Points$(?i)"),
    re.compile(r"^.*raytracing.*$(?i)"),
    re.compile(r"^.*reverseengineering.*$(?i)"),
    re.compile(r"^.*robot.*$(?i)"),
    re.compile(r"^.*sketcher.*$(?i)"),
    re.compile(r"^.*techdraw.*$(?i)"),
    re.compile(r"^.*test.*$(?i)"),
    re.compile(r"Web$(?i)"),
]

# Regex patterns to match PySide2 modules
pysideSearchItems: List[Pattern] = [re.compile(r"^.*pyside.*$(?i)")]


def search_package_modules(queries: List[Pattern]) -> List[str]:
    """Search all imported modules for names matching the regex patterns."""
    availableModules = sys.modules.keys()

    def regex_search(query: Pattern, module: str) -> List[str]:
        results = re.findall(query, module)
        return list(filter(None, results))

    foundModules = list(
        itertools.chain(
            *map(
                lambda query: list(
                    itertools.chain(*map(lambda module: regex_search(query, module), availableModules))
                ),
                queries,
            )
        )
    )
    return foundModules


def search_package_submodules(package) -> List[str]:
    """Return a list of submodules for the specified package."""
    prefix = package.__name__ + "."
    package_path = list(package.__path__)

    def walk_submodule_path(prefix: str, path: List[str]) -> List[str]:
        result = []
        for importer, module_name, is_pkg in pkgutil.iter_modules(path, prefix):
            result.append(module_name)
        return result

    results = list(
        itertools.chain(
            *map(lambda path: walk_submodule_path(prefix, path.split(os.sep)), package_path)
        )
    )
    return results


def freecad_module_search() -> List[str]:
    """Return all FreeCAD modules and submodules."""
    modules = search_package_modules(freecadSearchItems)
    sub_modules = search_package_submodules(FreeCAD)
    return modules + sub_modules


def pyside_module_search() -> List[str]:
    """Return all PySide2 modules and submodules."""
    modules = search_package_modules(pysideSearchItems)
    sub_modules = search_package_submodules(PySide2)
    return modules + sub_modules
