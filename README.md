# FreeCAD Stub Generator

Generate FreeCAD and PySide2 Python type stubs for IDE autocompletion using
`mypy.stubgen`.

## Development

Use Python 3.11, create a virtual environment, and install with
`python -m pip install -e '.[dev]'`. Run `python -m pytest` for the
hardware-independent unit tests.

## Usage

```bash
freecad_stub_generator --help
```

Actual stub generation requires a compatible native FreeCAD and PySide2
installation accessible to the same Python interpreter. Configure that
environment locally before invoking `--freecad` or `--pyside`. The default
output directory is `~/.python3_stubs/`.

The generator does not install FreeCAD or Qt. Native stub generation must be
validated separately against the installed FreeCAD version.

## Documentation

Existing documentation is preserved in `docs/jekyll` and `docs/sphinx`.

Inspired by [freecad-stubs](https://github.com/CyrilWaechter/freecad-stubs)
and [freecad-python-stubs](https://github.com/Vanuan/freecad-python-stubs).

Distributed under [GPL-3.0-or-later](LICENSE). Previously granted rights for historical versions remain unaffected. See the versioned [contributor agreement](cla/v3/agreement.md).
