# build_candidate.py for freecad_stub_generator
#
# SPDX-FileCopyrightText: Copyright (c) 2022-2026, Jared Cook
# SPDX-License-Identifier: GPL-3.0-or-later

"""Build and seal a Python package set without publishing or modifying tracked files."""

import argparse
import json
import subprocess
import sys
from pathlib import Path

from release_plan import committed_adapter, git, seal_built_packages, verify_versions


def build_candidate(
    root: Path, target: str, version: str, output: Path
) -> dict[str, object]:
    """Build only from an exact clean checkout into a new external directory."""
    root = root.resolve()
    output = output.resolve()
    if output.is_relative_to(root) or output.exists():
        raise ValueError(
            "Candidate output must be a new directory outside the checkout"
        )
    head = git(root, "rev-parse", "--verify", "--end-of-options", target + "^{commit}")
    if head != git(root, "rev-parse", "HEAD"):
        raise ValueError("Package checkout does not match target commit")
    if git(root, "status", "--porcelain"):
        raise ValueError("A clean checkout is required")
    if committed_adapter(root, head).get("kind") != "python":
        raise ValueError("Python package adapter required")
    verify_versions(root, head, version)
    output.mkdir(mode=0o700, parents=True, exist_ok=False)
    subprocess.run(
        [sys.executable, "-m", "build", "--outdir", str(output)],
        cwd=root,
        check=True,
        stdin=subprocess.DEVNULL,
    )
    subprocess.run(
        [
            sys.executable,
            "-m",
            "twine",
            "check",
            "--strict",
            *map(str, sorted(output.iterdir())),
        ],
        cwd=root,
        check=True,
        stdin=subprocess.DEVNULL,
    )
    return seal_built_packages(root, head, version, output)


def main() -> None:
    """Print the sealed manifest; no upload or version mutation is available."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--current-version", required=True)
    parser.add_argument("--target", default="HEAD")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        sys.stdout.write(
            json.dumps(
                build_candidate(
                    Path.cwd(), args.target, args.current_version, args.output
                ),
                indent=2,
            )
            + "\n"
        )
    except (ValueError, OSError, KeyError, subprocess.CalledProcessError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
