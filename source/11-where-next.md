# Chapter 11: Where next

You now know the core of Python: values and variables, decisions, loops, functions,
lists and strings, references, classes and files, and how to debug and test. That is
the foundation of every Python program, however large. Here is where you can go from
here.

## A taste of data science

Python's biggest strength is its **libraries**: code other people wrote, ready to use.
Three of the most famous are **NumPy** (fast maths on large tables of numbers),
**pandas** (spreadsheet-like data tables) and **Matplotlib** (charts). They work in
the playground too: the first `import` downloads them, which needs an internet
connection and takes a few seconds.

```python
import numpy as np

marks = np.array([74, 48, 91, 60, 85, 52, 39, 77])
print("Average:", marks.mean())
print("Highest:", marks.max())
print("Passed:", (marks >= 50).sum(), "of", marks.size)
print("Plus 5 each:", marks + 5)      # no loop needed
```

```python
import matplotlib.pyplot as plt

names = ["Ndapewa", "Johannes", "Maria", "Aina", "Carlos"]
marks = [74, 48, 91, 60, 85]
colours = ["#17803d" if m >= 50 else "#e11b22" for m in marks]

plt.bar(names, marks, color=colours)
plt.axhline(50, color="grey", linestyle="--")
plt.title("Marks (the dashed line is the pass mark)")
plt.ylabel("Mark")
plt.show()
```

```python
import pandas as pd

table = pd.DataFrame({"name": names, "mark": marks})
table["result"] = table["mark"].map(lambda m: "PASS" if m >= 50 else "FAIL")
print(table.sort_values("mark", ascending=False))
print(table["mark"].describe())
```

## Paths you can follow

| If you like... | Learn | Where to start |
|---|---|---|
| Data, science, research | NumPy, pandas, Matplotlib, Jupyter | [Python Data Science Handbook](https://jakevdp.github.io/PythonDataScienceHandbook/) (free online) |
| Machine learning and AI | scikit-learn, then PyTorch | [scikit-learn tutorials](https://scikit-learn.org/stable/tutorial/) |
| Web sites and apps | Flask or Django, some HTML and SQL | [Flask tutorial](https://flask.palletsprojects.com/tutorial/) |
| Automating boring tasks | files, Excel, PDFs, web pages | [Automate the Boring Stuff with Python](https://automatetheboringstuff.com) (free online) |
| Electronics and making | MicroPython on a Raspberry Pi Pico or ESP32 | [micropython.org](https://micropython.org) |
| Games | Pygame | [pygame.org](https://www.pygame.org) |
| How computers really work | C | the [C Primer](https://fmsabisai.github.io/c-primer-playground/), this course's sister |

## Topics to learn next in Python itself

- **Dictionaries and sets** in depth, and **comprehensions** (`[x * x for x in values]`).
- **Exceptions**: `try`, `except`, `finally`, and raising your own.
- **Modules and packages**: splitting a program into files; installing libraries
  with `pip`, inside a **virtual environment**.
- **Classes** in depth: inheritance, and when *not* to use classes.
- **Type hints** and tools that check them, such as `mypy`.
- **Git and GitHub**, to keep the history of your work and share it.

## Keep practising

- Solve small problems often: [Exercism's Python track](https://exercism.org/tracks/python)
  (free, with human mentors), Advent of Code every December, Project Euler for maths
  lovers.
- **Build something you want**: a budget tracker, a quiz for your friends, a program
  that renames your photos. A project you care about teaches more than any exercise.
- Read other people's code, and let them read yours.

## A last word on AI

The tools will keep getting better, and they will write more and more code. What will
stay valuable is what you practised in this course: understanding a problem,
breaking it into pieces, reading code critically, testing it, and explaining it. Keep
using AI as a tutor, a reviewer and a sparring partner, and keep doing the thinking
yourself.

Good luck, and enjoy programming!
