# coding: utf-8
"""FreeCAD Stub Generator Package

© All rights reserved. Jared Cook
See the LICENSE.TXT file for more details.
Author: Jared Cook
"""

import sys
import os
from typing import List
from PySide2.QtWidgets import QApplication
from mypy import stubgen
from mypy.stubgen import Options
import FreeCAD

from . import get_modules


class FreecadStubgen:
    """Generates FreeCAD and PySide2 stubs."""

    def __init__(
        self,
        stubs_path: str = os.path.expanduser("~") + "/.python3_stubs/",
        freeCAD_modules_enable: bool = False,
        pySide_modules_enable: bool = False,
    ):
        self._stubsPath = stubs_path
        self.generate_stubs_dir(self._stubsPath)

        # FreeCAD modules
        self._freecadModules: List[str] = []
        self._freecadPath = os.path.join(self._stubsPath, "freecad")
        if freeCAD_modules_enable:
            self.import_all_freecad_modules()
            self._freecadModules = get_modules.freecad_module_search()
            self.generate_stubs_dir(self._freecadPath)
            freecad_stub_options = self.stub_options(
                output_path=self._freecadPath,
                modules_list=self._freecadModules,
                inspect=True,  # <-- Use inspect for full API
                include_docstrings=True,
            )
            stubgen.generate_stubs(freecad_stub_options)

        # PySide2 modules
        self._pyside2Modules: List[str] = []
        self._pyside2Path = os.path.join(self._stubsPath, "pyside2")
        if pySide_modules_enable:
            self.import_all_pyside_modules()
            self._pyside2Modules = get_modules.pyside_module_search()
            self.generate_stubs_dir(self._pyside2Path)
            pyside2_stub_options = self.stub_options(
                output_path=self._pyside2Path,
                modules_list=self._pyside2Modules,
                inspect=True,
                include_docstrings=True,
            )
            stubgen.generate_stubs(pyside2_stub_options)

    def generate_stubs_dir(self, stubs_path: str) -> None:
        """Create the output folder if it doesn't exist."""
        if not os.path.exists(stubs_path):
            os.makedirs(stubs_path)

    def stub_options(
        self,
        output_path: str,
        search_path: List[str] = [""],
        modules_list: List[str] = [""],
        inspect: bool = False,
        include_docstrings: bool = True,
    ) -> Options:
        """Return mypy.stubgen Options for stub generation."""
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
            packages=[],
            files=[],
            verbose=False,
            quiet=True,
            export_less=False,
            inspect=inspect,
            include_docstrings=include_docstrings,
        )

    def import_all_freecad_modules(self):
        """Import all standard FreeCAD modules/workbenches."""
        try:
            import Part
            import Draft
            import Arch
            import Path
            import Mesh
            import Fem
            import Drawing
            import TechDraw
            import Sketcher
            import Robot
            import Points
            import OpenSCAD
            import Material
            import Measure
            import Surface
            import ReverseEngineering
            import Image
            import Raytracing
            import Test
            import Web
            # Add more workbenches as installed
        except Exception as e:
            print(f"Warning: Could not import some FreeCAD modules: {e}")

    def import_all_pyside_modules(self):
        """Import all PySide2 modules."""
        try:
            import PySide2.QtCore
            import PySide2.QtGui
            import PySide2.QtWidgets
            import PySide2.QtXml
            import PySide2.QtUiTools
            import PySide2.QtSvg
            import PySide2.QtNetwork
        except Exception as e:
            print(f"Warning: Could not import some PySide2 modules: {e}")


def main() -> None:
    """Entry point for running stub generation."""
    app = QApplication(sys.argv)
    FreeCAD.newDocument(name="Python FreeCAD Stubs")
    FreecadStubgen(
        stubs_path=os.path.expanduser("~") + "/.python3_stubs/",
        freeCAD_modules_enable=True,
        pySide_modules_enable=False,
    )
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
