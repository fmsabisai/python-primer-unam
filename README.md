# Python Primer · UNAM 2027

**Introduction to Python programming for beginners, for a world with AI assistants.**

A free, hands-on course for hobbyists, makers, self-learners and students who are
starting out in programming. Every chapter is a Jupyter notebook with notes to read,
examples to run, exercises that check themselves, and space for exercises of your own.
Python runs in your browser: nothing to install. No previous programming experience is
needed.

### ▶ [Open the Python Primer](https://fmsabisai.github.io/python-primer-unam/): pick a topic, and its notebook opens beside the list

📘 [**The whole course in one PDF**](pdf/Python-Primer-UNAM-2027.pdf) ·
📝 [**Exercise workbook**](pdf/Python-Primer-UNAM-2027-Exercises.pdf) ·
one PDF per chapter in the table below

The course follows the same chapters and exercises as its sister course, the
[C Primer](https://fmsabisai.github.io/c-primer-playground/).

## The chapters

| | Chapter | Notebook | PDF | Exercises |
|---|---|---|---|---|
| 0 | Learning Python in the age of AI | [notebook](content/00-learning-python-in-the-age-of-ai.ipynb) | [PDF](pdf/chapters/00-learning-python-in-the-age-of-ai.pdf) | |
| 1 | Getting set up | [notebook](content/01-getting-set-up.ipynb) | [PDF](pdf/chapters/01-getting-set-up.pdf) | |
| 2 | Your first program | [notebook](content/02-your-first-program.ipynb) | [PDF](pdf/chapters/02-your-first-program.pdf) | 01, 02 |
| 3 | Variables, types and input | [notebook](content/03-variables-types-and-input.ipynb) | [PDF](pdf/chapters/03-variables-types-and-input.pdf) | 03 to 05 |
| 4 | Making decisions | [notebook](content/04-making-decisions.ipynb) | [PDF](pdf/chapters/04-making-decisions.pdf) | 06, 07 |
| 5 | Loops | [notebook](content/05-loops.ipynb) | [PDF](pdf/chapters/05-loops.pdf) | 08 to 10 |
| 6 | Functions | [notebook](content/06-functions.ipynb) | [PDF](pdf/chapters/06-functions.pdf) | 11, 12 |
| 7 | Lists and strings | [notebook](content/07-lists-and-strings.ipynb) | [PDF](pdf/chapters/07-lists-and-strings.pdf) | 13 to 15 |
| 8 | References and memory | [notebook](content/08-references-and-memory.ipynb) | [PDF](pdf/chapters/08-references-and-memory.pdf) | 16, 17 |
| 9 | Classes and files | [notebook](content/09-classes-and-files.ipynb) | [PDF](pdf/chapters/09-classes-and-files.pdf) | 18 |
| 10 | Debugging, testing and AI | [notebook](content/10-debugging-testing-and-ai.ipynb) | [PDF](pdf/chapters/10-debugging-testing-and-ai.pdf) | |
| 11 | Where next | [notebook](content/11-where-next.ipynb) | [PDF](pdf/chapters/11-where-next.pdf) | |
| | My workspace (a blank notebook for your own exercises) | [notebook](content/my-workspace.ipynb) |  | |

## Download the PDFs

- 📘 [**The whole course in one PDF**](pdf/Python-Primer-UNAM-2027.pdf): every chapter, ready to read offline or print.
- 📝 [**Exercise workbook**](pdf/Python-Primer-UNAM-2027-Exercises.pdf): all 18 exercises, with their starter code and an example test.
- One PDF per chapter: see the table above, or the [`pdf/chapters`](pdf/chapters) folder.

On GitHub, open a PDF and click the **Download** button (the arrow, top right). On the
site, the **PDF** button above each notebook opens that chapter's PDF.

## How it works

- **The site** ([`site/`](site)) lists the topics on the left. Choosing one opens its
  notebook in the panel beside it, with buttons to go to the next topic, download the
  notebook, open it in the full JupyterLab, or reset it.
- **The notebooks** run in [JupyterLite](https://jupyterlite.readthedocs.io), with
  Python compiled to WebAssembly ([Pyodide](https://pyodide.org)). Everything runs in
  the browser; a learner's changes are saved in that browser.
- **The exercises** work like the C Primer's: a program reads its input and prints its
  output, and the tests in [`exercises/NN-name/tests`](exercises) compare the output
  character by character. The check cell under each exercise runs them:
  `check("03", main)`. `run(main, "4 5")` runs a program once with input you choose.
- Each notebook carries its own checker and tests, so it also works in JupyterLab,
  VS Code or Google Colab.

## Working on the course

The notebooks in `content/` are **generated**: edit the Markdown sources in
[`source/`](source), not the notebooks. In a source file, a ` ```python ` block
becomes a code cell, and a ` ```python exercise NN ` block becomes exercise NN's
starter code followed by its check cell.

```
python -m venv .venv                      # once
.venv/Scripts/pip install -r requirements.txt   (bin/ on macOS and Linux)

python tools/build_notebooks.py           # source/ -> content/
python tools/test_notebooks.py            # run every example cell
python tools/build_pdfs.py                # source/ -> pdf/ (needs Chrome or Edge)
python tools/build_site.py                # build the whole site into dist/
python -m http.server -d dist             # then open http://localhost:8000
```

`tools/test_notebooks.py --solutions DIR` also checks a folder of solution files
(`01.py` ... `18.py`) against the tests. The reference solutions are deliberately not
in this repository.

After editing a chapter, rebuild the PDFs and commit them with it (like the notebooks,
they are generated files).

On every push to `main`, GitHub Actions checks that the notebooks match their sources,
runs every example cell, builds the site and publishes it with GitHub Pages
(**Settings → Pages → Source: GitHub Actions**).

---

The course began in 2025 with the C Primer, for students at the University of Namibia.
