import sys

# Make sure src is in sys.path so imports work
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

from freecad_stub_generator import freecad_stub_generator
from freecad_stub_generator import get_modules


def test_import_package():
    """Test that the package imports without errors."""
    assert hasattr(freecad_stub_generator, "FreecadStubgen")
    assert hasattr(get_modules, "freecad_module_search")
    assert hasattr(get_modules, "pyside_module_search")


def test_freecad_stubgen_init(monkeypatch):
    """Test initializing FreecadStubgen without generating actual stubs."""
    # Monkeypatch stubgen.generate_stubs to do nothing
    monkeypatch.setattr("mypy.stubgen.generate_stubs", lambda opts: None)

    stubgen = freecad_stub_generator.FreecadStubgen(
        stubs_path="./.test_stubs",
        freeCAD_modules_enable=False,
        pySide_modules_enable=False,
    )

    # Check attributes exist
    assert hasattr(stubgen, "_stubsPath")
    assert hasattr(stubgen, "_freecadModules")
    assert hasattr(stubgen, "_pyside2Modules")

    # Cleanup test directory
    import shutil
    shutil.rmtree("./.test_stubs", ignore_errors=True)
