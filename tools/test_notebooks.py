"""Run every code cell of every notebook in content/, as a learner would.

    python tools/test_notebooks.py                    run all the notebooks
    python tools/test_notebooks.py --solutions DIR    also check DIR/NN.py against
                                                      the tests of each exercise

A cell whose first line is "# This cell has a mistake on purpose." must fail; every
other cell must run without an error. input() answers "7", as if typed. Cells that
import a library that is not installed here (numpy, pandas...) are skipped.
With --solutions, each exercise cell is replaced by the solution file, and its check
cell must report that every test passed.
"""
from __future__ import annotations

import builtins
import contextlib
import io
import json
import os
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MISTAKE = "# This cell has a mistake on purpose."
os.environ.setdefault("MPLBACKEND", "Agg")


def run_notebook(path: Path, solutions: Path | None) -> list[str]:
    nb = json.loads(path.read_text(encoding="utf-8"))
    problems: list[str] = []
    scope: dict = {"__name__": "__main__"}
    used_solution = False
    for c in nb["cells"]:
        if c["cell_type"] != "code":
            continue
        source = "".join(c["source"])
        tags = c["metadata"].get("tags", [])
        exercise = next((t[9:] for t in tags if t.startswith("exercise-")), None)
        if exercise and solutions:
            source = (solutions / f"{exercise}.py").read_text(encoding="utf-8")
            used_solution = True
        expect_error = source.startswith(MISTAKE)
        out = io.StringIO()
        error = None
        saved = builtins.input, sys.stdin
        builtins.input = lambda prompt="": "7"
        sys.stdin = io.StringIO("")
        try:
            with contextlib.redirect_stdout(out):
                exec(compile(source, f"{path.name}:{c['id']}", "exec"), scope)
        except ModuleNotFoundError as exc:
            print(f"  skip {c['id']}: {exc}")
            continue
        except BaseException as exc:
            error = f"{type(exc).__name__}: {exc}"
        finally:
            builtins.input, sys.stdin = saved
        if error and not expect_error:
            problems.append(f"{path.name} cell {c['id']} failed: {error}")
        if expect_error and not error:
            problems.append(f"{path.name} cell {c['id']} should fail but ran")
        if "check" in tags and solutions and used_solution:
            text = out.getvalue()
            if "all" not in text or "passed" not in text:
                problems.append(f"{path.name} {source.strip()}:\n{text}")
            else:
                print("  " + text.strip())
            used_solution = False
    return problems


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    solutions = None
    if "--solutions" in sys.argv:
        solutions = Path(sys.argv[sys.argv.index("--solutions") + 1]).resolve()
    problems = []
    notebooks = sorted((ROOT / "content").glob("*.ipynb"))
    home = os.getcwd()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        os.chdir(tmp)                     # chapter 9 writes files
        try:
            for path in notebooks:
                print(path.name)
                problems += run_notebook(path, solutions)
        finally:
            os.chdir(home)
    if problems:
        print("\nPROBLEMS:")
        for p in problems:
            print(" -", p)
        return 1
    print(f"\nAll {len(notebooks)} notebooks ran as expected.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
