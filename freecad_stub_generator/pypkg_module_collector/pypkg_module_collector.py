# coding: utf8
"""This package is used to generate stubs for the following libraries: FreeCAD, PySide2.

© All rights reserved.
Jared Cook

See the LICENSE.TXT file for more details.

Author : Jared Cook
"""
import sys
import os.path, pkgutil
import re
import inspect
from typing import Set, List, Optional
import FreeCAD
import FreeCADGui
import PySide2

class pypkg_module_collector:

    def __init__(self, freecad_enabled: bool, pyside2_enabled: bool):
        """
        Initialization of the Modules Collector.        
        """
        self.freecad_modules = set()
        self.pyside2_modules = set()

        if(freecad_enabled):
            print(bcolors.OKBLUE + "Collecting FreeCAD Modules List." + bcolors.ENDC)
            self._generate_freecad_modules_list()

        if(pyside2_enabled):
            print("Collecting Pyside2 Modules List.")
            self._generate_pyside2_modules_list()
            

    def get_freecad_modules(self) -> Set[str]:
        """Returns FreeCAD Modules Set."""
        return self.freecad_modules
    
    
    def get_pyside2_modules(self) -> Set[str]:
        """Returns PySide2 Modules Set."""
        return self.pyside2_modules
    
            
    def _generate_freecad_modules_list(self) -> None:
        """
        Creates a list of Modules for FreeCAD.
        """
        pkgpath = os.path.dirname(FreeCAD.__file__)
        loaded_freecad_modules = [name for _, name, _ in pkgutil.iter_modules([pkgpath])]

        # Get dictionary that maps module names to modules which have already been loaded.
        for module_name, module in sys.modules.items():            
            freecad_regex_string = re.compile("^.*freecad.*$", flags=re.IGNORECASE)
            try:
                # Collects loaded freeCAD Modules
                if (re.search(freecad_regex_string, str(inspect.getmodule(module)))):
                    self.freecad_modules.add(str(inspect.getmodule(module).__name__))
                    print(str(inspect.getmodule(module).__name__))
            except:
                pass
        print(self.freecad_modules)
        self.freecad_modules.update(loaded_freecad_modules)


    def _generate_pyside2_modules_list(self) -> None:
        """
        Creates a list of Modules for PySide2.
        """
        pkgpath = os.path.dirname(PySide2.__file__)
        loaded_pyside2_modules = [name for _, name, _ in pkgutil.iter_modules([pkgpath])]

        # Get dictionary that maps module names to modules which have already been loaded.
        for module_name, module in sys.modules.items():
            pyside2_regex_string = re.compile("^.*pyside.*$", flags=re.IGNORECASE)
            try:                    
                # Collect loaded PySide2 Modules
                if (re.search(pyside2_regex_string, str(inspect.getmodule(module)))):
                    self.pyside2_modules.add(str(inspect.getmodule(module).__name__))
                    print(str(inspect.getmodule(module).__name__))
            except:
                pass
        print(self.pyside2_modules)
        self.pyside2_modules.update(loaded_pyside2_modules)



def freecad_modules_test() -> None:
    """
    Tests the generated module output when both FreeCAD & PySide2 are enabled.
    """
    from PySide2.QtWidgets import QApplication
    app = QApplication(sys.argv)
    FreeCADGui.showMainWindow()
    FreeCAD.newDocument(name="FreeCAD Modules Collector")

    modules_test = pypkg_module_collector(freecad_enabled=True,
                                           pyside2_enabled=True)    

    print(modules_test.get_freecad_modules())
    print(modules_test.get_pyside2_modules())

    sys.exit(app.exec_())

        
if __name__ == "__main__":
    freecad_modules_test()
