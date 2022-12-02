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
from typing import List, Dict

class FreecadStubTyper:

    def __init__(self, stubs_path: str = os.path.expanduser('~') + "/.python3_stubs/"):

        self._stubsDict: Dict = {"FreeCAD": ""}
        self._stubsPath = stubs_path

    
    # @param dictionary of name -> path to edit
    def modify_stubs_imports(self) -> None:

        for key, value in self._stubsDict:
            print(key, value)


            stub_file: str = f"{self._stubsPath}/{key}/__init__.py"
        
            with open(stub_file, "r") as file:
            #     filedata = file.read()                
            #    print(filedata)


def main() -> None:
    print("")


if __name__ == "__main__":
    main()


