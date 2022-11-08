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
from mypy import stubgen
from mypy.stubgen import Options
import FreeCAD
import FreeCADGui
import Part
from PySide2.QtWidgets import QApplication

# from freecad_stub_generator import bcolors
# import bcolors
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

        self.STUBSPATH = path
        self.generate_stubs_dir(self.STUBSPATH)

        self.FREECAD_MODULES = []
        self.FREECAD_PATH = self.STUBSPATH # + "FreeCAD"
        if(freeCAD_modules_enable):
            self.FREECAD_MODULES = get_modules.freecad_module_search()
            self.generate_stubs_dir(self.FREECAD_PATH)
            print(self.FREECAD_MODULES)
            freecad_stub_options = self.stub_options(
                stub_output_path=self.FREECAD_PATH,
                modules_list=self.FREECAD_MODULES
            )
            stubgen.generate_stubs(freecad_stub_options)


        self.PYSIDE2_MODULES = []
        self.PYSIDE2_PATH = self.STUBSPATH # + "PySide2"
        if(pySide_modules_enable):
            self.PYSIDE2_MODULES = get_modules.pyside_module_search()
            self.generate_stubs_dir(self.PYSIDE2_PATH)
            print(self.PYSIDE2_MODULES)
            pyside2_stub_options = self.stub_options(
                stub_output_path=self.PYSIDE2_PATH,
                modules_list=self.PYSIDE2_MODULES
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
    # @param stub_output_path: str -
    # @param modules_list: List[str] -
    # @return Options -
    def stub_options(self, stub_output_path: str, modules_list: List[str]) -> Options:
        return Options(
            pyversion=sys.version_info[:2],
            no_import=False,
            doc_dir="",
            search_path=[""],
            interpreter="",
            ignore_errors=True,
            parse_only=False,
            include_private=True,
            output_dir=stub_output_path,
            modules=list(modules_list),
            packages=[],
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
        pySide_modules_enable=True)
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()


