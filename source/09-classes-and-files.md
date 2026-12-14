# Chapter 9: Classes and files

## Grouping related data

A student has a name and a mark. You could keep them in two separate lists, but it is
easy to get them out of step. Better: keep each student's data **together**. In C you
would use a `struct`. Python has several ways; the clearest is a **data class**:

```python
from dataclasses import dataclass


@dataclass
class Student:
    name: str
    mark: int


s = Student("Ndapewa", 74)
print(s)
print(s.name, s.mark)
s.mark += 2
print(s.mark)
```

- `class Student:` defines a new **type** called `Student`. By convention class
  names start with a capital letter.
- `@dataclass` (a *decorator*) writes the boring parts for you: a way to create a
  student from its fields, a readable `print`, and `==` that compares the fields.
- `name: str` and `mark: int` are the **fields** (C calls them members), with their
  types. Python does not enforce these types; they are documentation, and tools can
  check them.
- `s.name` reads a field with a dot, like `s.name` in C.

## Lists of objects

```python
students = [
    Student("Ndapewa", 74),
    Student("Johannes", 48),
    Student("Maria", 91),
]
for s in students:
    print(f"{s.name:<10}{s.mark:>4}")

best = max(students, key=lambda s: s.mark)
print("Top:", best.name)
```

`key=lambda s: s.mark` tells `max` to compare students by their mark. A `lambda` is a
small function without a name: `lambda s: s.mark` means "given `s`, give back
`s.mark`".

## Methods: functions that belong to a class

A class can also hold **methods**: functions that work on one object, which they
receive as their first parameter, named `self` by convention:

```python
@dataclass
class Student:
    name: str
    mark: int

    def passed(self):
        return self.mark >= 50

    def report(self):
        result = "PASS" if self.passed() else "FAIL"
        return f"{self.name}: {self.mark} ({result})"


for s in [Student("Tangeni", 50), Student("Frans", 49)]:
    print(s.report())
```

Objects are mutable and passed by reference (chapter 8): a function that changes
`student.mark` changes the caller's student.

## Dictionaries

When you look things up by a key, such as a name, a **dictionary** (`dict`) is often
simpler than a class:

```python
marks = {"Ndapewa": 74, "Johannes": 48}
marks["Maria"] = 91               # add or change
print(marks["Maria"])
print("Aina" in marks)
for name, mark in marks.items():
    print(name, mark)
```

Use a dictionary for "look up a value by a key", and a class for "one thing with a
fixed set of fields".

## Files

Variables disappear when the program ends. To keep data, write it to a **file**.

In the playground, files are saved in your browser, next to the notebooks: open the
full JupyterLab view to see them in the file browser.

### Writing a file

```python
with open("marks.txt", "w") as f:
    f.write("Ndapewa 74\n")
    f.write("Johannes 48\n")
    print("Maria 91", file=f)     # print can write to a file too
print("Saved")
```

- `open(name, "w")` opens a file for **w**riting. It creates the file, or **empties**
  it if it already exists. Use `"a"` to **a**dd to the end instead.
- `with` closes the file automatically at the end of the block, even if an error
  happens. Always use it.
- `write` does not add a newline for you; `print(..., file=f)` does.

### Reading a file

```python
with open("marks.txt") as f:
    for line in f:
        name, mark = line.split()
        print(f"{name} got {int(mark)}")
```

`open(name)` opens for reading. Looping over the file gives one line at a time, each
ending with `\n`. To read everything at once, use `f.read()`; for a list of lines,
`f.read().splitlines()`.

If the file does not exist, Python raises `FileNotFoundError`. You can catch it with
`try` and `except`:

```python
try:
    with open("no-such-file.txt") as f:
        print(f.read())
except FileNotFoundError:
    print("That file does not exist (yet).")
```

### Text in, text out

Text files with one record per line are simple and universal. For tables, the
**CSV** format (comma-separated values) is understood by every spreadsheet, and
Python's `csv` module reads and writes it:

```python
import csv

with open("marks.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "mark"])
    writer.writerow(["Ndapewa", 74])
    writer.writerow(["Maria", 91])

with open("marks.csv", newline="") as f:
    for row in csv.DictReader(f):
        print(row["name"], int(row["mark"]))
```

## Try it yourself

Add a method `grade(self)` to `Student` that returns the letter grade from exercise
06, and print a grade for each student in a list.

```python
# Your experiments here.
```

## Exercises

### Exercise 18: Student records

Read a count `n`, then `n` lines, each with a first name and a whole-number mark.
Store each student in an object of a class (use `@dataclass`) and print a report:
every student with PASS (50 or more) or FAIL, the class average with one decimal, and
the top student. If two share the top mark, name the first one.

Input:

```
3
Ndapewa 74
Johannes 48
Maria 91
```

Output:

```
Ndapewa: 74 (PASS)
Johannes: 48 (FAIL)
Maria: 91 (PASS)
Average: 71.0
Top student: Maria (91)
```

Hint: `max` returns the *first* of several equal largest values. Is that what you
want here?

*Use AI the smart way:* when it works, ask an AI to review your class design: *"What
would you change, and why?"* Decide for yourself which suggestions make the code
clearer.

```python exercise 18
from dataclasses import dataclass


@dataclass
class Student:
    name: str
    mark: int


def main():
    n = int(input())
    students = []
    # Read n lines into students, then print the report.
```
