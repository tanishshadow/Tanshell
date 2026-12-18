"""Read-only status report for the machine running Orbit Shell."""

from __future__ import annotations

import os
import platform
import sys
from pathlib import Path


def count_path_executables() -> int:
    """Count executable files in PATH, ignoring unreadable or missing folders."""
    seen: set[Path] = set()
    for entry in os.environ.get("PATH", "").split(os.pathsep):
        directory = Path(entry or ".")
        try:
            for candidate in directory.iterdir():
                try:
                    if candidate.is_file() and os.access(candidate, os.X_OK):
                        seen.add(candidate.resolve())
                except OSError:
                    continue
        except OSError:
            continue
    return len(seen)


def main() -> None:
    """Print a compact, read-only host status report."""
    rows = (
        ("Platform", f"{platform.system()} {platform.release()}"),
        ("Architecture", platform.machine() or "unknown"),
        ("Python", platform.python_version()),
        ("Working directory", str(Path.cwd())),
        ("PATH executables", str(count_path_executables())),
    )

    print("Tan Shell · Host Status")
    print("─" * 28)
    for label, value in rows:
        print(f"{label:18} {value}")


if __name__ == "__main__":
    main()
