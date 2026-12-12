"""Run every bundled shortest-path case against main.py."""

from __future__ import annotations

import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time


ROOT = Path(__file__).resolve().parents[1]
INPUTS = ROOT / "tests" / "input"
REFERENCES = ROOT / "tests" / "reference"


def normalized_lines(path: Path) -> list[bytes]:
    """Compare lines while ignoring trailing whitespace and final blank lines."""
    lines = [line.rstrip() for line in path.read_bytes().splitlines()]
    while lines and not lines[-1]:
        lines.pop()
    return lines


def main() -> int:
    all_passed = True
    for case in sorted(INPUTS.glob("*.in")):
        expected = REFERENCES / f"{case.stem}.out"
        with tempfile.TemporaryDirectory() as directory:
            temp = Path(directory)
            input_dir = temp / "input"
            output_dir = temp / "output"
            input_dir.mkdir()
            output_dir.mkdir()
            (input_dir / case.name).write_bytes(case.read_bytes())

            environment = os.environ.copy()
            environment["INPUT_DIR"] = str(input_dir)
            environment["OUTPUT_DIR"] = str(output_dir)
            started = time.perf_counter()
            result = subprocess.run(
                [sys.executable, str(ROOT / "main.py")],
                cwd=ROOT,
                env=environment,
                capture_output=True,
            )
            elapsed = time.perf_counter() - started
            actual = output_dir / f"{case.stem}.out"
            passed = (
                result.returncode == 0
                and actual.is_file()
                and normalized_lines(actual) == normalized_lines(expected)
            )

        status = "PASS" if passed else "FAIL"
        print(f"{status} {case.name} ({elapsed:.3f}s)")
        if not passed:
            all_passed = False
            if result.stderr:
                print(result.stderr.decode(errors="replace"), end="")
    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
