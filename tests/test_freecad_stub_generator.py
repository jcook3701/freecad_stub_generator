# SPDX-FileCopyrightText: Copyright (c) 2022-2026, Jared Cook
# SPDX-License-Identifier: GPL-3.0-or-later
import importlib
import os
import re
import subprocess
import sys
import textwrap
from collections.abc import Callable
from pathlib import Path
from types import ModuleType

import pytest

from freecad_stub_generator import FreecadStubgen, freecad_stub_generator, get_modules

SRC_DIR = Path(__file__).resolve().parents[1] / "src"


def test_freecad_stubgen_init(tmp_path: Path) -> None:
    # No FreeCAD or Qt installation is required if generation is disabled.
    target = tmp_path / "stubs"
    generator = FreecadStubgen(stubs_path=str(target))
    assert target.is_dir()
    assert generator._freecadModules == []
    assert generator._pysideModules == []


def test_case_insensitive_discovery() -> None:
    assert any(
        pattern.search("FreeCAD") for pattern in get_modules.FREECAD_SEARCH_ITEMS
    )
    for name in ("PySide", "PySide6", "PySide2"):
        assert any(pattern.search(name) for pattern in get_modules.PYSIDE_SEARCH_ITEMS)
    assert not re.search(r"^freecad$", "other", re.IGNORECASE)


def test_non_package_module_has_no_submodules() -> None:
    assert get_modules.search_package_submodules(ModuleType("FreeCAD")) == []


def test_package_discovery(tmp_path: Path) -> None:
    (tmp_path / "module.py").write_text("VALUE = 1\n")
    package = ModuleType("example")
    package.__path__ = [str(tmp_path)]
    assert get_modules.search_package_submodules(package) == ["example.module"]


def fake_importer(
    available: set[str], requested: list[str]
) -> Callable[[str], ModuleType]:
    """Return an import_module stand-in that only knows the given module names."""

    def load(name: str) -> ModuleType:
        requested.append(name)
        if name not in available:
            raise ModuleNotFoundError(f"No module named {name!r}")
        return ModuleType(name)

    return load


@pytest.mark.parametrize(
    ("available", "expected"),
    [
        ({"PySide", "PySide6", "PySide2"}, "PySide"),
        ({"PySide6", "PySide2"}, "PySide6"),
        ({"PySide2"}, "PySide2"),
    ],
)
def test_qt_binding_order(
    monkeypatch: pytest.MonkeyPatch, available: set[str], expected: str
) -> None:
    monkeypatch.setattr(importlib, "import_module", fake_importer(available, []))
    assert get_modules.qt_binding().__name__ == expected


def test_qt_binding_missing(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(importlib, "import_module", fake_importer(set(), []))
    with pytest.raises(ImportError, match="No Qt for Python binding"):
        get_modules.qt_binding()


def test_discovery_loads_runtime_only_when_requested(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    requested: list[str] = []
    monkeypatch.setattr(
        importlib, "import_module", fake_importer({"FreeCAD", "PySide6"}, requested)
    )
    get_modules.freecad_module_search()
    get_modules.pyside_module_search()
    assert requested == ["FreeCAD", "PySide", "PySide6"]


def test_legacy_keywords(tmp_path: Path) -> None:
    FreecadStubgen(
        stubs_path=str(tmp_path),
        freeCAD_modules_enable=False,
        pySide_modules_enable=False,
    )
    with pytest.raises(TypeError, match="Unexpected arguments"):
        FreecadStubgen(stubs_path=str(tmp_path), unexpected=True)


def test_main_reports_missing_freecad(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(importlib, "import_module", fake_importer(set(), []))
    assert freecad_stub_generator.main(["--stubs-path", str(tmp_path)]) == 1
    assert "FreeCAD" in capsys.readouterr().err


def write_fake_runtime(root: Path, binding: str) -> None:
    """Write stand-in FreeCAD and Qt modules whose event loop must never run."""
    (root / "FreeCAD.py").write_text("def newDocument(name):\n    return name\n")
    package = root / binding
    package.mkdir()
    (package / "__init__.py").write_text("")
    (package / "QtWidgets.py").write_text(textwrap.dedent("""
            class QApplication:
                _instance = None

                def __init__(self, argv):
                    QApplication._instance = self

                @classmethod
                def instance(cls):
                    return cls._instance

                def exec(self):
                    raise SystemExit("the Qt event loop must not be started")

                exec_ = exec
            """))


@pytest.mark.parametrize("binding", ["PySide", "PySide6", "PySide2"])
def test_cli_exits_after_generating(tmp_path: Path, binding: str) -> None:
    runtime = tmp_path / "runtime"
    runtime.mkdir()
    write_fake_runtime(runtime, binding)
    stubs = tmp_path / "stubs"
    env = {**os.environ, "PYTHONPATH": os.pathsep.join([str(runtime), str(SRC_DIR)])}
    result = subprocess.run(
        [sys.executable, "-m", "freecad_stub_generator", "--stubs-path", str(stubs)],
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert stubs.is_dir()


def test_help_names_both_bindings(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exit_info:
        freecad_stub_generator.main(["--help"])
    assert exit_info.value.code == 0
    help_text = capsys.readouterr().out
    assert "PySide6" in help_text
    assert "PySide2" in help_text
