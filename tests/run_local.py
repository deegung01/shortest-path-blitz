"""Run the public kit examples against the Shortest Path Blitz entry."""

from __future__ import annotations

import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time


ROOT = Path(__file__).resolve().parents[1]


def normalized_lines(path: Path) -> list[bytes]:
    """Ignore trailing whitespace and trailing empty lines for comparison."""
    lines = [line.rstrip() for line in path.read_bytes().splitlines()]
    while lines and not lines[-1]:
        lines.pop()
    return lines


def main() -> int:
    examples_value = os.environ.get("KIT_EXAMPLES")
    if not examples_value:
        print("SKIP: KIT_EXAMPLES is not set.")
        return 0

    examples = Path(examples_value)
    inputs = examples / "input"
    references = examples / "reference"
    all_passed = True

    for case in sorted(inputs.glob("*.in")):
        expected = references / f"{case.stem}.out"
        with tempfile.TemporaryDirectory() as temporary_directory:
            temporary = Path(temporary_directory)
            input_dir = temporary / "input"
            output_dir = temporary / "output"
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
                and expected.is_file()
                and normalized_lines(actual) == normalized_lines(expected)
            )

        print(f"{'PASS' if passed else 'FAIL'} {case.name} ({elapsed:.3f}s)")
        if not passed:
            all_passed = False
            if result.stderr:
                print(result.stderr.decode(errors="replace"), end="")

    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
