# coding: utf-8
"""FreeCAD Stub Generator Package

© All rights reserved. Jared Cook

See the LICENSE.TXT file for more details.

Author: Jared Cook
"""
import sys
import os
import argparse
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
        stubs_path: str = os.path.expanduser("~/.python3_stubs/"),
        freeCAD_modules_enable: bool = False,
        pySide_modules_enable: bool = False,
    ):
        self._stubsPath = stubs_path
        self.generate_stubs_dir(self._stubsPath)

        # FreeCAD modules
        self._freecadModules: List[str] = []
        self._freecadPath = self._stubsPath
        if freeCAD_modules_enable:
            self._freecadModules = get_modules.freecad_module_search()
            self.generate_stubs_dir(self._freecadPath)
            freecad_stub_options = self.stub_options(
                output_path=self._freecadPath,
                modules_list=self._freecadModules,
                inspect=False,
                include_docstrings=True,
            )
            stubgen.generate_stubs(freecad_stub_options)

        # PySide2 modules
        self._pyside2Modules: List[str] = []
        self._pyside2Path = self._stubsPath
        if pySide_modules_enable:
            self._pyside2Modules = get_modules.pyside_module_search()
            self.generate_stubs_dir(self._pyside2Path)
            pyside2_stub_options = self.stub_options(
                output_path=self._pyside2Path,
                modules_list=self._pyside2Modules,
                inspect=False,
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


def main() -> None:
    """Entry point for running stub generation."""
    parser = argparse.ArgumentParser(description="Generate FreeCAD and PySide2 stubs.")
    parser.add_argument(
        "--stubs-path",
        default=os.path.expanduser("~/.python3_stubs/"),
        help="Output directory for generated stubs",
    )
    parser.add_argument(
        "--freecad",
        action="store_true",
        help="Generate FreeCAD module stubs",
    )
    parser.add_argument(
        "--pyside",
        action="store_true",
        help="Generate PySide2 module stubs",
    )

    args = parser.parse_args()

    app = QApplication(sys.argv)
    FreeCAD.newDocument(name="Python FreeCAD Stubs")

    FreecadStubgen(
        stubs_path=args.stubs_path,
        freeCAD_modules_enable=args.freecad,
        pySide_modules_enable=args.pyside,
    )

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
