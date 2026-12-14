"""Turn the chapter sources in source/ into Jupyter notebooks in content/.

    python tools/build_notebooks.py           build every notebook
    python tools/build_notebooks.py --check   fail if content/ is out of date

Each chapter is written as Markdown in source/NN-slug.md. The generator splits it
into notebook cells:

  * Markdown becomes Markdown cells, one per "## " section.
  * A ```python block becomes a code cell (an example to run).
  * A ```python exercise NN block becomes the starter code of exercise NN, followed
    by a cell that checks it: check("NN", main).

The tests come from exercises/NN-name/tests/*.in and *.out, like in the C Primer.
They are copied into the first code cell of each notebook, with the checker, so a
notebook works on its own: in the Python Primer playground, in JupyterLab, in VS
Code or in Google Colab.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "source"
CONTENT = ROOT / "content"
EXERCISES = ROOT / "exercises"
CHECKER = ROOT / "tools" / "checker.py"

KERNEL = {
    "kernelspec": {"name": "python", "display_name": "Python (Pyodide)", "language": "python"},
    "language_info": {"name": "python", "file_extension": ".py", "mimetype": "text/x-python"},
}

OWN_EXERCISES = """## Your own exercises

This part is yours. Make up small problems about this chapter and solve them here:
change an example above, combine two ideas, or try something you are curious about.
Add as many cells as you like (the **+** button, or press `B` outside a cell).

A good habit: write down what your code should do *before* you write it, then check
it with `assert`, like this:

```python
assert 2 + 2 == 4, "maths is broken"
```

If an `assert` is true nothing happens. If it is false, Python stops with an error
and shows your message."""

OWN_TEMPLATE = [
    ("markdown", "### My exercise 1\n\n*What should it do? Write it here (double-click to edit).*"),
    ("code", "# My exercise 1\n"),
    ("markdown", "### My exercise 2\n\n*What should it do?*"),
    ("code", "# My exercise 2\n"),
]


def load_tests() -> dict[str, tuple[str, list[tuple[str, str]]]]:
    tests = {}
    for folder in sorted(EXERCISES.glob("[0-9][0-9]-*")):
        cases = []
        for given in sorted((folder / "tests").glob("*.in")):
            expected = given.with_suffix(".out")
            cases.append((read_text(given), read_text(expected)))
        tests[folder.name[:2]] = (folder.name, cases)
    return tests


def read_text(path: Path) -> str:
    # newline="" keeps the file's line endings exactly as they are.
    text = path.read_text(encoding="utf-8", newline="")
    if "\r" in text:
        sys.exit(f"{path}: has Windows line endings (\\r\\n); the tests must use \\n")
    return text


def lines(text: str) -> list[str]:
    """Notebook JSON stores a cell's text as a list of lines, each keeping its \\n."""
    parts = text.splitlines(keepends=True)
    return parts


def split_chapter(text: str) -> list[tuple[str, str, str | None]]:
    """Split Markdown into (kind, text, exercise) pieces."""
    pieces: list[tuple[str, str, str | None]] = []
    markdown: list[str] = []

    def flush_markdown():
        block = "\n".join(markdown).strip("\n")
        markdown.clear()
        if not block.strip():
            return
        # One Markdown cell per "## " section keeps the cells a readable size.
        chunk: list[str] = []
        fence = False
        for line in block.split("\n"):
            if line.startswith("```"):
                fence = not fence
            if line.startswith("## ") and not fence and chunk and "".join(chunk).strip():
                pieces.append(("markdown", "\n".join(chunk).strip("\n"), None))
                chunk = []
            chunk.append(line)
        if "".join(chunk).strip():
            pieces.append(("markdown", "\n".join(chunk).strip("\n"), None))

    rows = text.split("\n")
    i = 0
    while i < len(rows):
        row = rows[i]
        m = re.fullmatch(r"```python(?:\s+exercise\s+(\d\d))?\s*", row)
        if m:
            flush_markdown()
            j = i + 1
            while rows[j].strip() != "```":
                j += 1
            pieces.append(("code", "\n".join(rows[i + 1:j]), m.group(1)))
            i = j + 1
            continue
        markdown.append(row)
        i += 1
    flush_markdown()
    return pieces


def cell(kind: str, text: str, cid: str, **metadata) -> dict:
    c = {"cell_type": kind, "id": cid, "metadata": metadata, "source": lines(text)}
    if kind == "code":
        c["execution_count"] = None
        c["outputs"] = []
    return c


def setup_cell(numbers: list[str], tests: dict) -> str:
    checker = CHECKER.read_text(encoding="utf-8").strip("\n")
    table = {n: tests[n] for n in numbers}
    body = ["TESTS = {"]
    for n, (name, cases) in table.items():
        body.append(f"    {n!r}: ({name!r}, [")
        for given, expected in cases:
            body.append(f"        ({given!r}, {expected!r}),")
        body.append("    ]),")
    body.append("}")
    return checker + "\n\n" + "\n".join(body) + "\n"


def build_notebook(source: Path, tests: dict) -> dict:
    pieces = split_chapter(source.read_text(encoding="utf-8"))
    numbers = [ex for _, _, ex in pieces if ex]
    for n in numbers:
        if n not in tests:
            sys.exit(f"{source.name}: exercise {n} has no folder in exercises/")

    cells: list[dict] = []
    counter = 0

    def add(kind, text, **metadata):
        nonlocal counter
        counter += 1
        cells.append(cell(kind, text, f"{source.stem[:2]}-{counter:03d}", **metadata))

    # The title goes first, then the checker (if this chapter has exercises).
    kind, text, _ = pieces[0]
    add(kind, text)
    if numbers:
        add("markdown",
            "**▶ Start here: run the next cell** (click it, then press **Shift+Enter**). "
            "It loads the exercise checker and the tests for this chapter. "
            "You do not need to read it. If you later see `NameError: name 'check' is not defined`, "
            "run it again.")
        add("code", setup_cell(numbers, tests),
            jupyter={"source_hidden": True}, tags=["setup"])
    for kind, text, exercise in pieces[1:]:
        if exercise:
            add("code", text, tags=[f"exercise-{exercise}"])
            add("code", f'check("{exercise}", main)', tags=["check"])
        else:
            add(kind, text)
    add("markdown", OWN_EXERCISES)
    for kind, text in OWN_TEMPLATE:
        add(kind, text)
    return {"cells": cells, "metadata": KERNEL, "nbformat": 4, "nbformat_minor": 5}


def workspace(tests: dict) -> dict:
    cells = [
        cell("markdown", "# My workspace\n\n"
             "A blank notebook for your own exercises, experiments and notes. "
             "It is saved in this browser, like every notebook in the playground. "
             "Use **File → Download** now and then to keep a copy.\n\n"
             "The first code cell loads `run()`, which runs a program as if you typed its input, "
             "and `check()` with the tests of every exercise in the course.", "ws-001"),
        cell("code", setup_cell(sorted(tests), tests), "ws-002",
             jupyter={"source_hidden": True}, tags=["setup"]),
        cell("markdown", "## Try a program with your own input\n\n"
             "`run(main, \"...\")` gives your program the text as its input, so you do not have "
             "to type it every time.", "ws-003"),
        cell("code", "def main():\n    name = input()\n    print(f\"Hi, {name}!\")\n\n\nrun(main, \"Ana\")", "ws-004"),
        cell("markdown", "## My exercises", "ws-005"),
    ]
    for i, (kind, text) in enumerate(OWN_TEMPLATE, 6):
        cells.append(cell(kind, text, f"ws-{i:03d}"))
    for i, text in enumerate(["### My exercise 3\n\n*What should it do?*", "# My exercise 3\n"], 10):
        cells.append(cell("markdown" if i == 10 else "code", text, f"ws-{i:03d}"))
    return {"cells": cells, "metadata": KERNEL, "nbformat": 4, "nbformat_minor": 5}


def dump(nb: dict) -> str:
    return json.dumps(nb, indent=1, ensure_ascii=False) + "\n"


def main() -> int:
    check_only = "--check" in sys.argv
    tests = load_tests()
    outputs = {CONTENT / (src.stem + ".ipynb"): dump(build_notebook(src, tests))
               for src in sorted(SOURCE.glob("[0-9][0-9]-*.md"))}
    outputs[CONTENT / "my-workspace.ipynb"] = dump(workspace(tests))

    stale = []
    for path, text in outputs.items():
        old = path.read_text(encoding="utf-8") if path.exists() else None
        if old != text:
            stale.append(path.name)
            if not check_only:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8", newline="\n")
    extra = [p.name for p in CONTENT.glob("*.ipynb") if p not in outputs]

    if check_only:
        if stale or extra:
            print("content/ is out of date. Run: python tools/build_notebooks.py")
            for name in stale + extra:
                print("  ", name)
            return 1
        print(f"content/ is up to date ({len(outputs)} notebooks)")
        return 0
    for name in extra:
        print(f"note: content/{name} has no source; delete it if it is old")
    print(f"built {len(stale)} of {len(outputs)} notebooks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
