# coding: utf8
"""@package get_modules
© All rights reserved.
Jared Cook

See the LICENSE.TXT file for more details.

Author : Jared Cook
"""
import inspect
import itertools
import pkgutil
import re
import sys
from typing import Dict, List, Pattern
from types import ModuleType

import FreeCAD
import FreeCADGui
# Built-in FreeCAD workbenches
import Arch
import Draft
import Fem
import Image
import Inspection
import Mesh
import Part
import PartDesign
import Path
import Points
import Raytracing
import ReverseEngineering
import Robot
import Sketcher
import TechDraw
import Test
import Web

import PySide2
from PySide2.QtWidgets import QApplication


## link: https://wiki.freecadweb.org/Workbenches
freecadSearchItems: List[Pattern] = [re.compile(r"^.*freecad.*$(?i)"),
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
                                     re.compile(r"^Web$(?i)")]

pysideSearchItems: List[Pattern] = [re.compile(r"^.*pyside.*$(?i)")]
freecadPath: str = "/usr/lib/freecad-python3/lib/"

## Regex Search a list of Module Patterns for every imported Module.
# @param queries: List[Pattern] - List of regex pattern of package name that will be searched.
# @return List[str] - List of modules returned from package search.
def search_package_modules(queries: List[Pattern]) -> List[str]:
    availableModules = sys.modules.keys() # : Dict[str, ModuleType]
    
    ## Regex Search a specified Module Pattern for specified Module.
    # @param query: Pattern - Regex pattern of package name that will be searched.
    # @param module str - Dictionary key value as a string.
    # @return List[str] - Matched results as a list without empty values.
    def regex_search(query: Pattern, module: str) -> List[str]:
        results: List[str] = re.findall(query, module)
        final: List[str] = list(filter(None, results))
        return final

    foundModules: List[str] = list(itertools.chain(*map(lambda query:
                      list(itertools.chain(*map(lambda module:
                               regex_search(query, module),
                               availableModules))),
                      queries)))
    
    return foundModules


##
# @param package - Package name of imported package that is to be searched.
# @return List[str] - Returns a list of sub-modules for the specified package.
def search_package_submodules(package) -> List[str]:
    prefix: str = package.__name__ + "."
    package_path: List[str] = list(package.__path__)
    # print(prefix, package_path)    

    def walk_submodule_path(prefix: str, path: List[str]) -> List[str]:
        result = list()
        for importer, module_name, is_pkg in pkgutil.iter_modules(path, prefix):
            result.append(module_name)
            # module_name = __import__(modname, fromlist="dummy")
            # if is_pkg:
            # TODO: This should probably be a recursive call to the outer function to ensure
            # all submodules are collected.
        return  result

    results = list(itertools.chain(*map(lambda path:
                                       walk_submodule_path(prefix, path.split(sep=None, maxsplit=-1)),
                                       package_path)))

    return results

## Searches for all FreeCAD modules and sub-modules.
# @return List[str] - Returns a list of FreeCAD modules and sub-modules.
def freecad_module_search() -> List[str]:
    modules = search_package_modules(freecadSearchItems)
    sub_modules = search_package_submodules(FreeCAD)
    return modules + sub_modules

## Searches for all PySide2 modules and sub-modules.
# @return List[str] - Returns a list of PySide2 modules and sub-modules.
def pyside_module_search() -> List[str]:
    modules = search_package_modules(pysideSearchItems)
    sub_modules = search_package_submodules(PySide2)
    return modules + sub_modules 

## Debugging function used to list all modules currently imported into the python project.
# 
def list_imported_modules():
    for moduleName, path in sys.modules.items():
        print(moduleName, path)

def test_freecad():
    # pkgpath = os.path.dirname(FreeCAD.__file__)
    # loaded_freecad_modules = [name for _, name, _ in pkgutil.iter_modules([pkgpath])]
    # print(loaded_freecad_modules)
    print(search_package_modules(freecadSearchItems))
    print(search_package_submodules(FreeCAD))
    # print(search_package_submodules(Base))
    # print(search_package_submodules(freecad))

    

def main() -> None:
    # app = QApplication(sys.argv)
    # FreeCADGui.showMainWindow()  # Apparently it generate better stubs if GUI is up
    # FreeCAD.newDocument(name="get_modules")

    test_freecad()

    # freecadModules = freecad_module_search()
    # print(freecadModules)

    # pysideModules = pyside_module_search()
    # print(pysideModules)

    # sys.exit(app.exec_())

if __name__ == "__main__":
    main()

