"""Build the whole web site into dist/, ready for GitHub Pages or any web server.

    pip install -r requirements.txt     once
    python tools/build_site.py
    python -m http.server -d dist       then open http://localhost:8000

dist/        the topic list and notebook panel (from site/)
dist/lite/   JupyterLite, with the notebooks from content/ and Python (Pyodide)
"""
import json
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
sys.path.insert(0, str(ROOT / "tools"))
import build_notebooks  # noqa: E402


def topics() -> list[dict]:
    result = []
    for src in sorted((ROOT / "source").glob("[0-9][0-9]-*.md")):
        text = src.read_text(encoding="utf-8")
        title = re.match(r"# Chapter \d+: (.+)", text).group(1).strip()
        exercises = re.findall(r"^```python exercise (\d\d)", text, flags=re.M)
        result.append({"id": src.stem, "number": src.stem[:2], "title": title,
                       "file": src.stem + ".ipynb", "exercises": exercises})
    return result


def main() -> int:
    if build_notebooks.main() != 0:
        return 1
    # Empty dist/ rather than delete it, so a web server running inside it keeps working.
    DIST.mkdir(exist_ok=True)
    for item in DIST.iterdir():
        if item.is_dir():
            for child in item.iterdir():
                shutil.rmtree(child) if child.is_dir() else child.unlink()
        else:
            item.unlink()
    subprocess.run([sys.executable, "-m", "jupyter", "lite", "build",
                    "--lite-dir", str(ROOT / "lite"),
                    "--contents", str(ROOT / "content"),
                    "--output-dir", str(DIST / "lite")], check=True, cwd=ROOT)
    shutil.copytree(ROOT / "site", DIST, dirs_exist_ok=True)
    shutil.copytree(ROOT / "pdf", DIST / "pdf", dirs_exist_ok=True)   # made by tools/build_pdfs.py
    (DIST / "topics.json").write_text(json.dumps(topics(), indent=1), encoding="utf-8")
    with zipfile.ZipFile(DIST / "python-primer-notebooks.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for nb in sorted((ROOT / "content").glob("*.ipynb")):
            z.write(nb, f"python-primer/{nb.name}")
    (DIST / ".nojekyll").write_text("")
    print(f"Site built in {DIST}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
