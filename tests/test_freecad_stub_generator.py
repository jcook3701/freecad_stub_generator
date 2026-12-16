# SPDX-FileCopyrightText: Copyright (c) 2022-2026, Jared Cook
# SPDX-License-Identifier: GPL-3.0-or-later
import importlib
import re
from pathlib import Path
from types import ModuleType

import pytest

from freecad_stub_generator import FreecadStubgen, get_modules


def test_freecad_stubgen_init(tmp_path: Path) -> None:
    # No FreeCAD or Qt installation is required if generation is disabled.
    target = tmp_path / "stubs"
    generator = FreecadStubgen(stubs_path=str(target))
    assert target.is_dir()
    assert generator._freecadModules == []
    assert generator._pyside2Modules == []


def test_case_insensitive_discovery() -> None:
    assert any(
        pattern.search("FreeCAD") for pattern in get_modules.FREECAD_SEARCH_ITEMS
    )
    assert any(pattern.search("PySide2") for pattern in get_modules.PYSIDE_SEARCH_ITEMS)
    assert not re.search(r"^freecad$", "other", re.IGNORECASE)


def test_non_package_module_has_no_submodules() -> None:
    assert get_modules.search_package_submodules(ModuleType("FreeCAD")) == []


def test_package_discovery(tmp_path: Path) -> None:
    (tmp_path / "module.py").write_text("VALUE = 1\n")
    package = ModuleType("example")
    package.__path__ = [str(tmp_path)]
    assert get_modules.search_package_submodules(package) == ["example.module"]


def test_discovery_loads_runtime_only_when_requested(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    requested: list[str] = []

    def load(name: str) -> ModuleType:
        requested.append(name)
        return ModuleType(name)

    monkeypatch.setattr(importlib, "import_module", load)
    get_modules.freecad_module_search()
    get_modules.pyside_module_search()
    assert requested == ["FreeCAD", "PySide2"]


def test_legacy_keywords(tmp_path: Path) -> None:
    FreecadStubgen(
        stubs_path=str(tmp_path),
        freeCAD_modules_enable=False,
        pySide_modules_enable=False,
    )
    with pytest.raises(TypeError, match="Unexpected arguments"):
        FreecadStubgen(stubs_path=str(tmp_path), unexpected=True)
