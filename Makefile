# Makefile
# =========================================
# Project: FreeCAD Stub Generator
# =========================================

# --------------------------------------------------
# ⚙️ Environment Settings
# --------------------------------------------------
SHELL := /bin/bash
.SHELLFLAGS := -O globstar -c
# --------------------------------------------------
# 📁 Build Directories
# --------------------------------------------------
SRC_DIR := src
TEST_DIR := tests
SPHINX_DIR = docs/sphinx
JEKYLL_DIR = docs/jekyll
SPHINX_BUILD_DIR = $(SPHINX_DIR)/_build/html
JEKYLL_OUTPUT_DIR = $(JEKYLL_DIR)/sphinx
# --------------------------------------------------
# 🐍 Python / Virtual Environment ⚙️
# --------------------------------------------------
PYTHON := python3.11
VENV_DIR = .venv
VENV_SYS_DIR = .venv-system
# --------------------------------------------------
# 🐍 Python Dependencies
# --------------------------------------------------
DEPS := .
DEV_DEPS := .[dev]
DEV_DOCS := .[docs]
# --------------------------------------------------
# 🏗️ FreeCAD environment variables ⚙️
# --------------------------------------------------
# NOTE: (previously in .env) 
QT_QPA_PLATFORM := offscreen
FREECAD_STUB_GENERATOR := $(HOME)/Documents/git_repo/freecad-stub-generator/freecad_stub_generator/
FREECAD_MOD := /usr/share/freecad/Mod/Web:/usr/share/freecad/Mod/Tux:/usr/share/freecad/Mod/Draft:/usr/share/freecad/Mod/OpenSCAD:/usr/share/freecad/Mod/Import:/usr/share/freecad/Mod/Path:/usr/share/freecad/Mod/Drawing:/usr/share/freecad/Mod/Part:/usr/share/freecad/Mod/Material:/usr/share/freecad/Mod/Points:/usr/share/freecad/Mod/Test:/usr/share/freecad/Mod/Arch:/usr/share/freecad/Mod/Image:/usr/share/freecad/Mod/Robot:/usr/share/freecad/Mod/AddonManager:/usr/share/freecad/Mod/Start:/usr/share/freecad/Mod/Inspection:/usr/share/freecad/Mod/PartDesign:/usr/share/freecad/Mod/ReverseEngineering:/usr/share/freecad/Mod/Fem:/usr/share/freecad/Mod/Surface:/usr/share/freecad/Mod/Sketcher:/usr/share/freecad/Mod/Measure:/usr/share/freecad/Mod/TechDraw:/usr/share/freecad/Mod/Show:/usr/share/freecad/Mod/Spreadsheet:/usr/share/freecad/Mod/Raytracing:/usr/share/freecad/Mod/MeshPart:/usr/share/freecad/Mod/Mesh:/usr/share/freecad/Mod/Idf:/usr/share/freecad/Mod:/usr/lib/freecad/Mod
FREECAD_LIB := /usr/lib/freecad/lib:/usr/lib/freecad-python3/lib
FREECAD_EXT := /usr/share/freecad/Ext
FREECAD_BIN := /usr/lib/freecad/bin
FREECAD_MACRO := $(HOME)/.FreeCAD/Macro:/usr/lib/freecad/Macro
# --------------------------------------------------
# Python path to include FreeCAD modules
# --------------------------------------------------
PYTHONPATH := $(FREECAD_STUB_GENERATOR):$(FREECAD_MOD):$(FREECAD_LIB):$(FREECAD_EXT):$(QT_LIB):$(FREECAD_BIN):$(FREECAD_MACRO):$(PYTHONPATH)

# --------------------------------------------------
# 🐍️ Python Commands (venv, activate, pip)
# --------------------------------------------------
CREATE_VENV := $(PYTHON) -m venv $(VENV_DIR)
CREATE_VENV_SYS := $(PYTHON) -m venv --system-site-packages $(VENV_SYS_DIR)
ACTIVATE = source $(VENV_DIR)/bin/activate
ACTIVATE_SYS = source $(VENV_SYS_DIR)/bin/activate
PIP := $(ACTIVATE) && $(PYTHON) -m pip
PIP_SYS := $(ACTIVATE_SYS) && $(PYTHON) -m pip
# --------------------------------------------------
# 🧠 Typing (mypy)
# --------------------------------------------------
MYPY := $(ACTIVATE) && $(PYTHON) -m mypy
# --------------------------------------------------
# 🔍 Linting (ruff, yaml)
# --------------------------------------------------
RUFF := $(ACTIVATE) && $(PYTHON) -m ruff
YAMLLINT := $(ACTIVATE) && $(PYTHON) -m yamllint
# --------------------------------------------------
# 🧪 Testing (pytest)
# --------------------------------------------------
PYTEST := $(ACTIVATE) && $(PYTHON) -m pytest
# --------------------------------------------------
# 📘 Documentation (Sphinx + Jekyll)
# --------------------------------------------------
SPHINX := $(ACTIVATE) && $(PYTHON) -m sphinx -b markdown
JEKYLL_BUILD := bundle exec jekyll build
JEKYLL_CLEAN := bundle exec jekyll clean
JEKYLL_SERVE := bundle exec jekyll serve

# -------------------------------------------------------------------
.PHONY: all venv install ruff-lint-check ruff-lint-fix yaml-lint-check \
	lint-check typecheck test docs jekyll-serve clean help
# -------------------------------------------------------------------
# Default: run lint, typecheck, tests, and docs
# -------------------------------------------------------------------
all: install lint-check typecheck test docs

# TODO: I need this need to be looked through and tested again.
# --------------------------------------------------
# Virtual Environment Setup
# --------------------------------------------------
venv:
	@echo "Creating virtual environment..."
	$(CREATE_VENV)
	@echo "✅ Virtual environment created."

venv-system:
	@echo "Creating virtual environment with system packages..."
	$(CREATE_VENV_SYS)
	@echo "✅ System venv created."

install: venv
	@echo "📦 Installing project dependencies..."
	$(PIP) install --upgrade pip
	$(PIP) install -e $(DEV_DEPS)
	@echo "✅ Dependencies installed."

install-system: venv-system
	@echo "📦 Installing project dependencies in system venv..."
	$(PIP_SYS) install --upgrade pip
	$(PIP_SYS) install -e $(DEPS)
	@echo "✅ System dependencies installed."

# --------------------------------------------------
# Linting (ruff, yaml)
# --------------------------------------------------
ruff-lint-check: install
	@echo "🔍 Running ruff linting..."
	$(RUFF) check $(SRC_DIR) $(TEST_DIR)

ruff-lint-fix: install
	@echo "🎨 Running ruff lint fixes..."
	$(RUFF) check --fix --show-files $(SRC_DIR) $(TEST_DIR)

yaml-lint-check:
	@echo "🔍 Running yamllint..."
	$(YAMLLINT) .

lint-check: ruff-lint-check yaml-lint-check

# --------------------------------------------------
# Typechecking (MyPy)
# --------------------------------------------------
typecheck: install
	@echo "🧠 Checking types (MyPy)..."
	$(MYPY) $(SRC_DIR)

# --------------------------------------------------
# Testing (pytest)
# --------------------------------------------------
test: install
	@echo "🧪 Running tests with pytest..."
	$(PYTEST) -v --maxfail=1 --disable-warnings $(TEST_DIR)


# --------------------------------------------------
# Documentation (Sphinx + Jekyll)
# --------------------------------------------------
# Note: build Sphinx Markdown and copy into Jekyll
docs:
	@echo "🔨 Building Sphinx documentation 📘 as Markdown..."
	export PYTHONPATH=$(PYTHONPATH) && \
	$(SPHINX) $(SPHINX_DIR) $(JEKYLL_OUTPUT_DIR)
	@echo "✅ Sphinx Markdown build complete!"
	@echo "🔨 Building Jekyll site..."
	cd $(JEKYLL_DIR) && $(JEKYLL_BUILD)
	@echo "✅ Full documentation build complete!"

jekyll-serve: docs
	@echo "🚀 Starting Jekyll development server..."
	cd $(JEKYLL_DIR) && $(JEKYLL_SERVE)

# --------------------------------------------------
# Run freecad_stub_generator program
# --------------------------------------------------
run: install-system
	@echo "🏃‍♂️ running freecad_stub_generator.freecad_stub_generator..."
	export QT_QPA_PLATFORM=$(QT_QPA_PLATFORM) && \
	export PYTHONPATH=$(PYTHONPATH) && \
	$(ACTIVATE_SYS) && $(PYTHON) -m freecad_stub_generator.freecad_stub_generator \
		--stubs-path ./stubs \
	        --freecad \
		--pyside

# --------------------------------------------------
# Clean artifacts
# --------------------------------------------------
clean:
	@echo "🧹 Clening build artifacts..."
	rm -rf $(SPHINX_DIR)/_build $(JEKYLL_OUTPUT_DIR)
	cd $(JEKYLL_DIR) && $(JEKYLL_CLEAN)
	rm -rf build dist *.egg-info
	find $(SRC_DIR) $(TEST_DIR) -name "__pycache__" -type d -exec rm -rf {} +
	-[ -d "$(VENV_DIR)" ] && rm -r $(VENV_DIR)
	-[ -d "$(VENV_SYS_DIR)" ] && rm -r $(VENV_SYS_DIR)
	@echo "🧹 Cleaned build artifacts."

# --------------------------------------------------
# Help menu
# --------------------------------------------------
help:
	@echo "📦 freecad_stub_generator Makefile"
	@echo ""
	@echo "Usage:"
	@echo "  make venv                   Create virtual environment"
	@echo "  make install                Install dependencies"
	@echo "  make ruff-lint-check        Run Ruff linter"
	@echo "  make ruff-lint-fix          Auto-fix lint issues with python ruff"
	@echo "  make yaml-lint-check        Run YAML linter"
	@echo "  make lint-check             Run all project linters (ruff, & yaml)"
	@echo "  make typecheck              Run Mypy type checking"
	@echo "  make test                   Run Pytest suite"
	@echo "  make docs                   Build Sphinx + Jekyll documentation"
	@echo "  make clean                  Clean build artifacts"
	@echo "  make run                    Run freecad_stub_generator.py"
	@echo "  make all                    Run lint, typecheck, test, and docs"
