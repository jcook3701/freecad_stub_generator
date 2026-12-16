# SPDX-FileCopyrightText: Copyright (c) 2022-2026, Jared Cook
# SPDX-License-Identifier: GPL-3.0-or-later
"""Generate Python type stubs for FreeCAD and its Qt binding with mypy.stubgen."""

import argparse
import importlib
import os
import sys

from mypy import stubgen
from mypy.stubgen import Options

from . import get_modules


class FreecadStubgen:
    """Generates FreeCAD and Qt for Python (PySide) stubs."""

    def __init__(
        self,
        stubs_path: str = os.path.expanduser("~/.python3_stubs/"),
        freecad_modules_enable: bool = False,
        pyside_modules_enable: bool = False,
        **legacy_flags: bool,
    ) -> None:
        freecad_modules_enable = legacy_flags.pop(
            "freeCAD_modules_enable", freecad_modules_enable
        )
        pyside_modules_enable = legacy_flags.pop(
            "pySide_modules_enable", pyside_modules_enable
        )
        if legacy_flags:
            raise TypeError(f"Unexpected arguments: {', '.join(legacy_flags)}")
        self._stubsPath = stubs_path
        self.generate_stubs_dir(self._stubsPath)

        # FreeCAD modules
        self._freecadModules: list[str] = []
        self._freecadPath = self._stubsPath
        if freecad_modules_enable:
            self._freecadModules = get_modules.freecad_module_search()
            self.generate_stubs_dir(self._freecadPath)
            freecad_stub_options = self.stub_options(
                output_path=self._freecadPath,
                modules_list=self._freecadModules,
                inspect=False,
                include_docstrings=True,
            )
            stubgen.generate_stubs(freecad_stub_options)

        # Qt binding modules (FreeCAD's PySide, PySide6 or PySide2)
        self._pysideModules: list[str] = []
        self._pysidePath = self._stubsPath
        if pyside_modules_enable:
            self._pysideModules = get_modules.pyside_module_search()
            self.generate_stubs_dir(self._pysidePath)
            pyside_stub_options = self.stub_options(
                output_path=self._pysidePath,
                modules_list=self._pysideModules,
                inspect=False,
                include_docstrings=True,
            )
            stubgen.generate_stubs(pyside_stub_options)

    def generate_stubs_dir(self, stubs_path: str) -> None:
        """Create the output folder if it doesn't exist."""
        if not os.path.exists(stubs_path):
            os.makedirs(stubs_path)

    def stub_options(
        self,
        output_path: str,
        search_path: list[str] | None = None,
        modules_list: list[str] | None = None,
        inspect: bool = False,
        include_docstrings: bool = True,
    ) -> Options:
        """Return mypy.stubgen Options for stub generation."""
        return Options(
            pyversion=sys.version_info[:2],
            no_import=False,
            doc_dir="",
            search_path=search_path if search_path is not None else [],
            interpreter="",
            ignore_errors=True,
            parse_only=False,
            include_private=True,
            output_dir=output_path,
            modules=list(modules_list or []),
            packages=[],
            files=[],
            verbose=False,
            quiet=True,
            export_less=False,
            inspect=inspect,
            include_docstrings=include_docstrings,
        )


def main(argv: list[str] | None = None) -> int:
    """Run stub generation from the command line and return the exit code."""
    parser = argparse.ArgumentParser(
        description="Generate FreeCAD and Qt for Python (PySide6/PySide2) stubs."
    )
    parser.add_argument(
        "--stubs-path",
        default=os.path.expanduser("~/.python3_stubs/"),
        help="Output directory for generated stubs (default: ~/.python3_stubs/)",
    )
    parser.add_argument(
        "--freecad",
        action="store_true",
        help="Generate FreeCAD module stubs",
    )
    parser.add_argument(
        "--pyside",
        action="store_true",
        help="Generate stubs for FreeCAD's Qt binding (PySide, PySide6 or PySide2)",
    )

    args = parser.parse_args(argv)

    try:
        # Import FreeCAD first: it puts its own PySide package on sys.path.
        freecad = importlib.import_module("FreeCAD")
        binding = get_modules.qt_binding()
        qt_widgets = importlib.import_module(f"{binding.__name__}.QtWidgets")
    except ImportError as error:
        print(
            f"freecad_stub_generator: {error}\n"
            "Run it with a Python that can import FreeCAD and its Qt binding.",
            file=sys.stderr,
        )
        return 1

    # Some FreeCAD modules expect a Qt application object; keep a reference to
    # it while the stubs are generated. No event loop is started.
    _qt_app = qt_widgets.QApplication.instance() or qt_widgets.QApplication(
        sys.argv[:1]
    )
    freecad.newDocument(name="Python FreeCAD Stubs")

    FreecadStubgen(
        stubs_path=args.stubs_path,
        freecad_modules_enable=args.freecad,
        pyside_modules_enable=args.pyside,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
