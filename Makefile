# Makefile for freecad_stub_generator

# Python command (use your venv if needed)
PYTHON := .venv/bin/python
PIP := $(PYTHON) -m pip

# Paths
SRC_DIR := src
TEST_DIR := tests

# Dev dependencies
DEV_DEPS := .[dev]

# Commands
RUFF := $(PYTHON) -m ruff
MYPY := $(PYTHON) -m mypy
PYTEST := $(PYTHON) -m pytest

# -------------------------------------------------------------------
.PHONY: all install lint typecheck test docs clean

# Default: run lint, typecheck, tests, and docs
all: lint typecheck test docs

# Install dev dependencies
install:
	$(PIP) install --upgrade pip
	$(PIP) install -e $(DEV_DEPS)

# Lint and auto-fix
lint:
	$(RUFF) check $(SRC_DIR) $(TEST_DIR)
	$(RUFF) --fix $(SRC_DIR) $(TEST_DIR)

# Type checking
typecheck:
	$(MYPY) $(SRC_DIR)

# Run tests
test:
	$(PYTEST) -v --maxfail=1 --disable-warnings $(TEST_DIR)

docs:
	cd docs && make html

# Clean build artifacts
clean:
	rm -rf build dist *.egg-info
	find $(SRC_DIR) -name "__pycache__" -type d -exec rm -rf {} +
	find $(TEST_DIR) -name "__pycache__" -type d -exec rm -rf {} +
