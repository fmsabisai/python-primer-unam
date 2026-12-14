"""Builds the course PDFs from the chapter sources in source/ and the exercise tests.

    python tools/build_pdfs.py

Needs Python 3 with the `markdown` and `pygments` packages
(`pip install markdown pygments`) and Google Chrome or Microsoft Edge, which
turns the pages into PDFs. Writes:

    pdf/Python-Primer-UNAM-2027.pdf             every chapter
    pdf/Python-Primer-UNAM-2027-Exercises.pdf   every exercise
    pdf/chapters/NN-name.pdf               one per chapter
"""
import base64
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
REPO_URL = "https://github.com/fmsabisai/python-primer-unam"
SITE_URL = "https://fmsabisai.github.io/python-primer-unam/"
TITLE = "Python Primer · UNAM 2027"

BROWSERS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge",
]

CSS = """
@page {
  size: A4; margin: 20mm 18mm 22mm;
  @bottom-left { content: "Python Primer · UNAM 2027"; font: 8pt 'Century Gothic', Arial, sans-serif; color: #6d6f71; }
  @bottom-right { content: counter(page); font: 8pt 'Century Gothic', Arial, sans-serif; color: #6d6f71; }
}
@page cover { margin: 0; @bottom-left { content: none; } @bottom-right { content: none; } }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font: 10.5pt/1.55 'Segoe UI', Calibri, Arial, sans-serif; color: #1d1d1f; margin: 0; }
h1, h2, h3, h4 { font-family: 'Century Gothic', 'Segoe UI', Arial, sans-serif; line-height: 1.25;
  break-after: avoid; page-break-after: avoid; }
h1 { color: #e11b22; font-size: 24pt; margin: 0 0 14pt; padding-bottom: 6pt; border-bottom: 3px solid #fec017; }
h2 { font-size: 15pt; margin: 20pt 0 6pt; color: #1d1d1f; }
h3 { font-size: 12pt; margin: 14pt 0 4pt; color: #e11b22; }
p, li { orphans: 3; widows: 3; }
a { color: #c2161c; text-decoration: none; }
code { font: 9.3pt Consolas, 'Cascadia Mono', 'Courier New', monospace; background: #f3f3f4;
  padding: 0.5pt 3pt; border-radius: 3px; }
pre { background: #f6f6f7; border: 1px solid #e3e3e5; border-left: 4px solid #e11b22; border-radius: 4px;
  padding: 8pt 10pt; overflow: hidden; white-space: pre-wrap; break-inside: avoid; page-break-inside: avoid; }
pre code { background: none; padding: 0; font-size: 9pt; line-height: 1.45; }
table { border-collapse: collapse; margin: 8pt 0 10pt; font-size: 9.6pt; break-inside: avoid; }
th, td { border: 1px solid #d9dadb; padding: 4pt 7pt; text-align: left; vertical-align: top; }
th { background: #f3f3f4; font-family: 'Century Gothic', Arial, sans-serif; }
blockquote { margin: 10pt 0; padding: 6pt 12pt; background: #fff8e1; border-left: 4px solid #fec017; border-radius: 3px; }
blockquote p { margin: 4pt 0; }
hr { border: 0; border-top: 1px solid #d9dadb; margin: 16pt 0; }
.chapter { break-before: page; page-break-before: always; }
.chapter:first-of-type { break-before: auto; }
.cover { page: cover; height: 297mm; display: flex; flex-direction: column; align-items: center;
  justify-content: center; text-align: center; padding: 30mm; break-after: page; }
.cover img { width: 62mm; margin-bottom: 18mm; }
.cover .title { font: 700 34pt/1.15 'Century Gothic', Arial, sans-serif; color: #1d1d1f; margin: 0; }
.cover .sub { font: 15pt/1.4 'Century Gothic', Arial, sans-serif; color: #e11b22; margin: 10mm 0 0; }
.cover .meta { font: 10.5pt 'Segoe UI', Arial, sans-serif; color: #6d6f71; margin-top: 26mm; }
.cover .bar { width: 50mm; height: 3px; background: #fec017; margin: 10mm auto 0; }
.toc h2 { margin-top: 0; }
.toc ol { list-style: none; padding: 0; font-size: 11.5pt; }
.toc li { padding: 4pt 0; border-bottom: 1px dotted #d9dadb; }
.toc .num { display: inline-block; width: 26pt; color: #e11b22; font-weight: 700; }
.chapter-head { font: 9pt 'Century Gothic', Arial, sans-serif; color: #6d6f71; margin-bottom: 4pt; }
"""


def find_browsers():
    found = []
    for b in BROWSERS:
        path = b if os.path.isabs(b) and os.path.exists(b) else shutil.which(b)
        if path and path not in found:
            found.append(path)
    if not found:
        sys.exit("Could not find Chrome or Edge to make the PDFs.")
    return found


EXERCISE_FENCE = re.compile(r"^```python exercise (\d\d)\n(.*?)^```$", re.S | re.M)


def exercise_code(match):
    number, code = match.group(1), match.group(2)
    return (f"```python\n{code}```\n\n*In the notebook, the cell under this one checks your "
            f"program: `check(\"{number}\", main)`.*")


def render(text):
    text = EXERCISE_FENCE.sub(exercise_code, text)
    return markdown.markdown(
        text, extensions=["fenced_code", "tables", "codehilite", "sane_lists", "toc"],
        extension_configs={"codehilite": {"guess_lang": False, "noclasses": True,
                                          "pygments_style": "friendly"}})


def logo_data():
    data = (ROOT / "site" / "assets" / "unam-logo-vertical.png").read_bytes()
    return "data:image/png;base64," + base64.b64encode(data).decode()


def cover(title, sub):
    return f"""<section class="cover">
  <img src="{logo_data()}" alt="UNAM, University of Namibia">
  <p class="title">{html.escape(title)}</p>
  <div class="bar"></div>
  <p class="sub">{html.escape(sub)}</p>
  <p class="meta">University of Namibia · 2027 edition<br>{REPO_URL.replace('https://', '')}</p>
</section>"""


def page(title, body):
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<title>{html.escape(title)}</title><style>{CSS}</style></head><body>{body}</body></html>"""


def wait_for(path, limit=90):
    """On Windows the browser can return before the PDF is written: wait for it."""
    size, end = -1, time.time() + limit
    while time.time() < end:
        if path.exists() and path.stat().st_size > 0:
            if path.stat().st_size == size:
                return True
            size = path.stat().st_size
        time.sleep(0.5)
    return path.exists()


def to_pdf(browsers, html_text, out, tmp):
    src = Path(tmp) / (out.stem + ".html")
    src.write_text(html_text, encoding="utf-8")
    out.parent.mkdir(parents=True, exist_ok=True)
    final, out = out, Path(tmp) / (out.stem + ".pdf")
    # Some computers block one browser's headless mode (Edge, by work policy,
    # for example), so try each browser found until one writes the PDF.
    for browser in list(browsers):
        subprocess.run([browser, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                        "--no-first-run", f"--user-data-dir={Path(tmp) / ('profile-' + out.stem)}",
                        f"--print-to-pdf={out}", src.as_uri()],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
        if wait_for(out):
            break
        browsers.remove(browser)  # do not try it again for the next file
    if not out.exists():
        sys.exit(f"No browser could write {final}")
    # Antivirus or a PDF viewer can hold the old file for a moment: retry.
    for attempt in range(20):
        try:
            os.replace(out, final)
            break
        except PermissionError:
            if attempt == 19:
                print(f"  SKIPPED {final.relative_to(ROOT).as_posix()}: it is open in another "
                      "program. Close it and run this again.")
                return
            time.sleep(0.5)
    print(f"  {final.relative_to(ROOT).as_posix()}  ({final.stat().st_size // 1024} KB)")


def chapter_title(md_file):
    first = md_file.read_text(encoding="utf-8").splitlines()[0]
    return first.lstrip("# ").strip()


def exercises(chapters):
    """Each exercise's section of its chapter: (number, chapter number, Markdown)."""
    found = []
    for md in chapters:
        text = md.read_text(encoding="utf-8")
        if "\n## Exercises" not in text:
            continue
        section = text.split("\n## Exercises", 1)[1]
        for part in re.split(r"\n(?=### Exercise \d\d)", section)[1:]:
            number = re.match(r"### Exercise (\d\d)", part).group(1)
            found.append((number, md, part.strip()))
    return found


def example_tests(number):
    folder = next((ROOT / "exercises").glob(f"{number}-*"))
    tests = sorted((folder / "tests").glob("*.in"))
    lines = [f"\n**Tests:** the checker runs your program on {len(tests)} "
             f"test{'s' if len(tests) != 1 else ''}. The first one:\n"]
    given = tests[0].read_text(encoding="utf-8")
    expected = tests[0].with_suffix(".out").read_text(encoding="utf-8")
    if given.strip():
        lines.append(f"Input:\n\n```\n{given.rstrip(chr(10))}\n```\n")
    else:
        lines.append("Input: *(none)*\n")
    lines.append(f"Output:\n\n```\n{expected.rstrip(chr(10))}\n```\n")
    return "\n".join(lines)


WORKBOOK_INTRO = f"""# How the exercises work

Every chapter of the Python Primer from chapter 2 on ends with exercises: 18 in all,
the same as in the C Primer. Each exercise is a small program that **reads its input
and prints its output**, and the tests compare what it prints, character by
character, with the expected answer.

**The easiest way to do them** is in the playground, where every chapter is a
notebook and Python runs in your browser:
[{SITE_URL.replace('https://', '')}]({SITE_URL})

In the notebook, each exercise has two cells:

1. The start of your program, `def main():`, with a comment saying what to do.
2. A check cell, `check("NN", main)`. Run it (Shift+Enter) and it runs your program
   on every test and reports the result. If a test fails, it shows the input, the
   expected output and what your program printed.

`run(main, "4 5")` runs your program once, as if you had typed `4 5`.

**Without a computer?** Work the exercises out on paper from this workbook first: what
the program must read, what it must print, and the steps in between. Then type them in.

**No prompts.** Do not print messages such as `Enter your name:`. The tests compare
everything your program prints, so the output must be exactly what was asked for.

**Use AI the smart way.** Every exercise has a tip on using an AI assistant as a
tutor, not a ghostwriter. Chapter 0 explains why.
"""


def main():
    browser = find_browsers()
    chapters = sorted((ROOT / "source").glob("[0-9][0-9]-*.md"))
    out_dir = ROOT / "pdf"
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        print("Chapters:")
        for md in chapters:
            body = (f'<div class="chapter-head">{TITLE}</div>'
                    f'<div class="chapter">{render(md.read_text(encoding="utf-8"))}</div>')
            to_pdf(browser, page(chapter_title(md), body), out_dir / "chapters" / (md.stem + ".pdf"), tmp)

        print("The whole course:")
        toc = "".join(
            f'<li><span class="num">{md.stem[:2].lstrip("0") or "0"}</span>'
            f'{html.escape(chapter_title(md).split(": ", 1)[-1])}</li>' for md in chapters)
        body = (cover("Python Primer", "Introduction to Python programming for beginners, in the age of AI")
                + f'<section class="toc"><h2>Contents</h2><ol>{toc}</ol>'
                f'<p>Every chapter is also a notebook you can run in your browser, and the exercises '
                f'check themselves there: <a href="{SITE_URL}">{SITE_URL.replace("https://", "")}</a>. '
                f'The exercises are also collected in the companion workbook.</p></section>'
                + "".join(f'<div class="chapter">{render(md.read_text(encoding="utf-8"))}</div>'
                          for md in chapters))
        to_pdf(browser, page(TITLE, body), out_dir / "Python-Primer-UNAM-2027.pdf", tmp)

        print("The exercise workbook:")
        parts = []
        for number, md, text in exercises(chapters):
            chapter = chapter_title(md)
            text = re.sub(r"^### (Exercise \d\d: .+)$", r"# \1", text, count=1, flags=re.M)
            head, _, rest = text.partition("\n")
            text = f"{head}\n\n*Goes with {chapter.split(':')[0].lower()}: {chapter.split(': ', 1)[1]}.*\n{rest}"
            parts.append(f'<div class="chapter">{render(text + chr(10) + example_tests(number))}</div>')
        body = (cover("Python Primer: Exercises", "18 exercises that check themselves")
                + f'<div class="chapter">{render(WORKBOOK_INTRO)}</div>' + "".join(parts))
        to_pdf(browser, page(TITLE + " Exercises", body), out_dir / "Python-Primer-UNAM-2027-Exercises.pdf", tmp)


if __name__ == "__main__":
    main()
