# FreeCAD Stub Generator

Generate Python type stubs (`.pyi` files) for FreeCAD's Python API and its Qt
binding, using [`mypy.stubgen`](https://mypy.readthedocs.io/en/stable/stubgen.html).

FreeCAD's Python modules are mostly compiled C++ extensions, so editors and
type checkers cannot see what they contain. With stubs on the search path,
VS Code (Pylance), pyright and mypy can autocomplete and type-check FreeCAD
scripts and macros.

## Project status

Early. The unit tests use stand-in (mocked) FreeCAD and Qt modules. Real
generation needs a local FreeCAD and has not been re-validated on FreeCAD 26.3
yet.

## Requirements

- Python 3.11 or newer (`mypy` is installed as a dependency).
- A local FreeCAD installation whose Python modules the same Python
  interpreter can import. In practice that means the Python version FreeCAD was
  built with, with FreeCAD's `lib` folder on `PYTHONPATH`.
- FreeCAD's Qt binding: FreeCAD's own `PySide` package, PySide6 (FreeCAD 1.x
  and later) or PySide2 (older FreeCAD). The generator uses the first one it
  finds, in that order.

The generator does not install FreeCAD or Qt. It has only been used on Linux.

## Install

```bash
git clone https://github.com/jcook3701/freecad_stub_generator.git
cd freecad_stub_generator
python3 -m venv --system-site-packages .venv
source .venv/bin/activate
pip install -e .
```

`--system-site-packages` lets the virtual environment see a FreeCAD and PySide
installed by your system package manager.

## Usage

```bash
freecad_stub_generator --help
freecad_stub_generator --freecad --pyside --stubs-path ./typings
```

| Flag | Meaning |
| --- | --- |
| `--freecad` | Generate stubs for FreeCAD modules and workbenches. |
| `--pyside` | Generate stubs for FreeCAD's Qt binding (PySide, PySide6 or PySide2). |
| `--stubs-path PATH` | Output folder. Default: `~/.python3_stubs/`. |

`python -m freecad_stub_generator` works the same way. Pass at least one of
`--freecad` or `--pyside`; with neither, only the output folder is created.
The command exits with status 0 when the stubs are written, and with 1 and a
short message when FreeCAD or a Qt binding cannot be imported.

If Python cannot find FreeCAD, add FreeCAD's library folder to `PYTHONPATH`
(for example `/usr/lib/freecad/lib` on Debian and Ubuntu). [`.env.example`](https://github.com/jcook3701/freecad_stub_generator/blob/main/.env.example) lists
the paths used on a Debian-style install; copy it to `.env` and adjust it. On a
machine without a display, set `QT_QPA_PLATFORM=offscreen`.

## Using the stubs

Point your tools at the folder you passed as `--stubs-path`. The examples use
`./typings` in your FreeCAD project, which pyright and Pylance search by default.

- **pyright** (`pyrightconfig.json`): `{ "stubPath": "typings" }`
- **VS Code / Pylance** (`settings.json`): `"python.analysis.stubPath": "typings"`
- **mypy** (`pyproject.toml`):

  ```toml
  [tool.mypy]
  mypy_path = "typings"
  ```

  or set the `MYPYPATH` environment variable to the stubs folder.

To keep one shared copy instead, use the default `~/.python3_stubs/` and point
each tool at that absolute path.

## Development

```bash
pip install -e '.[dev]'
make test             # pytest
make ruff-lint-check  # ruff
make mypy-check       # mypy
```

## Contributing

Issues and pull requests are welcome. Please read
[CONTRIBUTING](https://github.com/jcook3701/freecad_stub_generator/blob/main/.github/CONTRIBUTING.md) first. Contributions are accepted under
the [contributor license agreement](https://github.com/jcook3701/freecad_stub_generator/blob/main/cla/v3/agreement.md); the CLA check on each
pull request explains how to sign it.

## Credits

Inspired by [freecad-stubs](https://github.com/CyrilWaechter/freecad-stubs)
and [freecad-python-stubs](https://github.com/Vanuan/freecad-python-stubs).

This repository was set up with Cook's Code, Inc.'s open-source
[python3-cookiecutter](https://github.com/cookscodeinc/python3-cookiecutter)
template.

## License

Copyright (c) 2022-2026, Jared Cook. Distributed under
[GPL-3.0-or-later](https://github.com/jcook3701/freecad_stub_generator/blob/main/LICENSE.md). Previously granted rights for historical versions
remain unaffected.

## Known issues

Earlier runs did not generate stubs for the `FreeCAD.flatmesh` submodule. This
has not been rechecked on current FreeCAD versions.
