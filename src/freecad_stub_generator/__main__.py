# SPDX-FileCopyrightText: Copyright (c) 2022-2026, Jared Cook
# SPDX-License-Identifier: GPL-3.0-or-later
"""Entry point for ``python -m freecad_stub_generator``."""

import sys

from .freecad_stub_generator import main

if __name__ == "__main__":
    sys.exit(main())
