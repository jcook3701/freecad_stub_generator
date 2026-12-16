# SPDX-FileCopyrightText: Copyright (c) 2022-2026, Jared Cook
# SPDX-License-Identifier: GPL-3.0-or-later
"""Check the project's documented release version before production promotion."""

import re
import tomllib
from pathlib import Path


def test_jekyll_release_version() -> None:
    root = Path(__file__).resolve().parents[1]
    metadata = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))
    version = metadata["project"]["version"]
    config = (root / "docs/jekyll/_config.yml").read_text(encoding="utf-8")
    versions = re.findall(
        r'^version:\s*["\']?([0-9.]+)["\']?\s*$', config, re.MULTILINE
    )
    assert versions == [version]
