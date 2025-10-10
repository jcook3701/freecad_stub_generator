# coding: utf-8
"""Module to discover FreeCAD and PySide2 modules.

© All rights reserved. Jared Cook
See the LICENSE.TXT file for more details.
Author: Jared Cook
"""

import os
import itertools
import pkgutil
import re
import sys
from typing import List, Pattern, Any

import FreeCAD
import PySide2

# Regex patterns to match FreeCAD modules and workbenches
freecadSearchItems: List[Pattern[str]] = [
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
pysideSearchItems: List[Pattern[str]] = [re.compile(r"^.*pyside.*$(?i)")]


def search_package_modules(queries: List[Pattern[str]]) -> List[str]:
    """Search all imported modules for names matching the regex patterns."""
    available_modules = sys.modules.keys()

    def regex_search(query: Pattern[str], module: str) -> List[str]:
        results = re.findall(query, module)
        return list(filter(None, results))

    found_modules = list(
        itertools.chain(
            *[
                list(itertools.chain(*[regex_search(query, module) for module in available_modules]))
                for query in queries
            ]
        )
    )
    return found_modules


def search_package_submodules(package: Any) -> List[str]:
    """Return a list of submodules for the specified package."""
    prefix = package.__name__ + "."
    package_path: List[str] = list(package.__path__)

    def walk_submodule_path(prefix: str, path: List[str]) -> List[str]:
        result: List[str] = []
        for importer, module_name, is_pkg in pkgutil.iter_modules(path, prefix):
            result.append(module_name)
        return result

    results = list(
        itertools.chain(
            *[walk_submodule_path(prefix, path.split(os.sep)) for path in package_path]
        )
    )
    return results


def freecad_module_search() -> List[str]:
    """Return all FreeCAD modules and submodules."""
    modules = search_package_modules(freecadSearchItems)
    sub_modules = search_package_submodules(FreeCAD)
    return list(set(modules + sub_modules))


def pyside_module_search() -> List[str]:
    """Return all PySide2 modules and submodules."""
    modules = search_package_modules(pysideSearchItems)
    sub_modules = search_package_submodules(PySide2)
    return list(set(modules + sub_modules))
