import os
import sys
sys.path.insert(0, os.path.abspath('../../src'))

# -- Project information -----------------------------------------------------
project = 'freecad_stub_generator'
author = 'Jared Cook'
release = '0.0.1'

# -- General configuration ---------------------------------------------------
extensions = [
    "sphinx.ext.autodoc",           # auto-generate doc from docstrings
    "sphinx.ext.napoleon",          # Google/NumPy style
    "sphinx_autodoc_typehints",     # use type hints in docs
    "myst_parser",                  # Markdown support
]

templates_path = ['_templates']
exclude_patterns = []

# -- Options for HTML output -------------------------------------------------
html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']
