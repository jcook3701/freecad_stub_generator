# coding: utf8
"""@package freecad_stub_generator
This module generates FreeCAD & PySide2 stubs using mypy.stubgen. See README.md for further info.

© All rights reserved.
Jared Cook

See the LICENSE.TXT file for more details.

Author : Jared Cook
"""
import sys
import os
from typing import List
from PySide2 import QtCore
from mypy import stubgen
from mypy.stubgen import Options
import FreeCAD
import FreeCADGui
import Part
from PySide2.QtWidgets import QApplication

import get_modules

## freeCAD_stubgen
#
# Stub Generator for FreeCAD, FreeCADgui, & PySide2.
class freeCAD_stubgen:

    ## @var STUBSPATH
    # Path where generated stubs will be exported.y
    ## @var FREECAD_MODULES
    # 
    ## @var FREECAD_PATH
    #
    ## @var PYSIDE2_MODULES
    #
    ## @var PYSIDE2_PATH
    #
    
    ## The constructor for the freeCAD_stubgen class.
    # @param self - The object pointer.
    # @param stubs_path
    # @param freeCAD_modules_enable
    # @param pySide_modules_enable
    def __init__(self, stubs_path: str = "",
                 freeCAD_modules_enable: bool = False,
                 pySide_modules_enable: bool = False):

        path = ""
        if(stubs_path == path):
            path = os.path.expanduser('./out/')
        else:
            path = stubs_path

        self._stubsPath = path
        self.generate_stubs_dir(self._stubsPath)

        self._freecadModules = []
        self._freecadPath = self._stubsPath # + "FreeCAD"
        if(freeCAD_modules_enable):
            self._freecadModules = get_modules.freecad_module_search()
            self.generate_stubs_dir(self._freecadPath)
            print(self._freecadModules)
            freecad_stub_options = self.stub_options(
                output_path=self._freecadPath,
                # search_path=[get_modules.freecadPath],
                modules_list=self._freecadModules
            )
            stubgen.generate_stubs(freecad_stub_options)


        self._pyside2Modules = []
        self.pyside2Path = self._stubsPath # + "PySide2"
        if(pySide_modules_enable):
            self._pyside2Modules = get_modules.pyside_module_search()
            self.generate_stubs_dir(self.pyside2Path)
            print(self._pyside2Modules)
            pyside2_stub_options = self.stub_options(
                output_path=self.pyside2Path,
                modules_list=self._pyside2Modules
            )

            stubgen.generate_stubs(pyside2_stub_options)
        

    ## Generates a stub directory where generated stubs will be stored.
    # @param self - The object pointer.
    # @param stubs_path: str - 
    def generate_stubs_dir(self, stubs_path: str) -> None:
        # Create the output folder if it doesn't already exist.
        stubs_dir = stubs_path
        if not os.path.exists(stubs_dir):
            os.makedirs(stubs_dir)


    ## Default options for stub generation.
    # @param self - The object pointer.
    # @param output_path: str -
    # @param modules_list: List[str] -
    # @return Options -
    def stub_options(
            self,
            output_path: str,
            search_path: List[str] = [""],
            modules_list: List[str] = [""]
    ) -> Options:
        return Options(
            pyversion=sys.version_info[:2],
            no_import=False,
            doc_dir="",
            search_path=search_path,
            interpreter="",
            ignore_errors=True,
            parse_only=False,
            include_private=True,
            output_dir=output_path,
            modules=list(modules_list),
            packages=["FreeCAD"],
            files=[],
            verbose=False,
            quiet=True,
            export_less=False,
        )


def main() -> None:
    """Generate freecad stubs"""
    app = QApplication(sys.argv)
    FreeCADGui.showMainWindow()  # Apparently it generate better stubs if GUI is up
    FreeCAD.newDocument(name="Python FreeCAD Stubs")
    freeCAD_stubgen(
        stubs_path=os.path.expanduser('~') + "/.python3_stubs/",
        freeCAD_modules_enable=True,
        pySide_modules_enable=False)

    

    sys.exit(app.exec_())

if __name__ == "__main__":
    main()


