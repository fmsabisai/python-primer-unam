# Chapter 1: Getting set up

To write Python you need two things: somewhere to type code, and a **Python
interpreter**, the program that reads your code and carries it out. There are three
ways to get them. Start with A; you can add B or C at any time.

## Option A: The Python Primer playground (nothing to install)

You are probably using it right now. The playground is a web page that lists the
chapters on the left and opens each one as a notebook on the right. Python itself
runs **inside your browser**, thanks to a project called
[Pyodide](https://pyodide.org) (Python rebuilt for the web) and
[JupyterLite](https://jupyterlite.readthedocs.io) (the notebook app). Your code is
not sent to any server.

Good to know:

- The first time you run a cell, Python takes a few seconds to load. After that it
  is fast.
- Your changes are **saved in this browser** on this computer. Another browser or
  computer will not see them, and clearing your browsing data deletes them.
  Use **File → Download** to keep a copy of a notebook.
- **Reset** in the playground's toolbar throws away your changes to the open
  notebook and brings back the original.
- **Open in JupyterLab** opens the full notebook app, with a file browser, several
  notebooks side by side, and a terminal-like console.

## Option B: Google Colab or GitHub Codespaces (in the cloud)

Every chapter is a normal Jupyter notebook (`.ipynb` file), so it also runs in
[Google Colab](https://colab.research.google.com) (**File → Upload notebook**) or in
a GitHub Codespace opened from the course repository. These run "real" Python on a
server, which you will want later for big programs and big data.

## Option C: Install Python on your own computer

1. Download Python 3 from [python.org/downloads](https://www.python.org/downloads/)
   (on Windows, tick **Add python.exe to PATH** in the installer).
2. Install [Visual Studio Code](https://code.visualstudio.com) and its **Python** and
   **Jupyter** extensions. VS Code opens `.ipynb` notebooks directly.
3. Or, in a terminal, run `pip install jupyterlab` and then `jupyter lab`.

You can also run a Python file, such as `hello.py`, from a terminal:

```
python hello.py
```

(on macOS and Linux it may be `python3 hello.py`).

## Working in a notebook

A notebook is a list of **cells**. Click a cell to select it.

| To... | Do this |
|---|---|
| Run a cell and move to the next | **Shift+Enter** |
| Run a cell and stay on it | **Ctrl+Enter** |
| Edit a text cell | Double-click it |
| Add a cell below | Press **Esc**, then **B** |
| Delete a cell | Press **Esc**, then **D** twice |
| Turn a cell into text / code | Press **Esc**, then **M** / **Y** |
| Undo inside a cell | **Ctrl+Z** |

Run the cells below **in order**:

```python
year = 2027
```

```python
print("The course edition is", year)
```

The second cell remembered `year` from the first. All the code cells of a notebook
share one Python **kernel** (the running interpreter), and it remembers everything
you have run, *in the order you ran it*, not the order on the page. If things get
confusing, use **Kernel → Restart Kernel** (or the ↻ button) and run the cells again
from the top.

The number in `[ ]` beside a cell shows the order in which cells were run. `[*]`
means the cell is still running.

## Your first program, in a file or a cell

In this course a **program** is usually a function called `main`. You will learn
exactly what a function is in chapter 6; for now, it is a named block of code. The
lines that belong to it are **indented** (moved to the right) by four spaces:

```python
def main():
    print("Hello, World!")


main()
```

The last line, `main()`, runs it. Try changing the message and running it again.

## Reading error messages

Sooner or later (usually sooner) Python will refuse your code. Run this cell on
purpose:

```python
# This cell has a mistake on purpose.
def main():
    print("Hello, World!"


main()
```

Python shows an **error message**. Read it from the bottom up:

- The **last line** names the kind of error (`SyntaxError`) and describes it.
- The lines above show **where**: which line, often with a `^` under the problem.

Here a `)` is missing. Fix it and run the cell again. Error messages feel unfriendly
at first, but they are the most useful help you will get, and they are always
worth reading carefully before you ask anyone else.

## Checking an exercise

From chapter 2 on, every chapter ends with exercises. Each one has:

1. A cell with the start of a program: `def main():` and a comment saying what to do.
2. A **check cell** underneath: `check("01", main)`. It gives your program the input
   of every test and compares what it prints, character by character, with the
   answer the test expects.

The checker is loaded by a cell near the top of the notebook (marked **Start here**).
Run it first. If a test fails, the checker shows the input, the expected output and
what your program printed, so you can find the difference.

## Saving your work

- In the playground, notebooks save themselves in your browser as you work
  (and when you press **Ctrl+S**).
- To keep a copy elsewhere, use **File → Download**. You can open the downloaded
  `.ipynb` file again in the playground's JupyterLab, VS Code or Colab.
- If you already know Git and GitHub, keep your notebooks in a repository of your own.

## Exercises

This chapter has no exercises to check, but do these before you go on:

1. Run every cell in this notebook. Then restart the kernel and run only the second
   `year` cell. What happens, and why?
2. Make the "Hello, World!" program print your own name on a second line.
3. Remove the `:` after `def main()` and read the error message. Then put it back.
