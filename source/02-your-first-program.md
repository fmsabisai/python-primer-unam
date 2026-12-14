# Chapter 2: Your first program

## Hello, World, line by line

```python
# My first Python program
def main():
    print("Hello, World!")


main()
```

- `# My first Python program` is a **comment**: a note for people. Python ignores
  everything from `#` to the end of the line.
- `def main():` **defines** a function called `main`. The colon `:` says "a block of
  code follows".
- `print("Hello, World!")` is indented by four spaces, so it is *inside* `main`.
  `print` is a built-in function that shows text. The text between the quotes is a
  **string**.
- `main()` (not indented) **calls** the function: it runs the code inside it.

Strictly speaking, Python does not need `main` at all. This one line is a complete
program:

```python
print("Hello, World!")
```

So why bother with `main`? Because the exercises check your program by running
`main` many times with different inputs, and because larger programs are always
organised into functions. It is a good habit from day one.

## How Python runs your code

C and some other languages are **compiled**: a compiler first translates the whole
program into machine code, and then you run that. Python is **interpreted**: the
Python interpreter reads your program and carries it out statement by statement.
(Behind the scenes it first turns your code into a simpler form called *bytecode*,
but you never see that step.)

This has two consequences you will notice:

- You can run a single line and see the result at once, which is what notebooks are
  built on.
- Some mistakes are only found when Python *reaches* that line. A spelling mistake
  in a part of the program that does not run yet goes unnoticed.

```python
def greet():
    print("Hello!")
    prnt("This line has a typo")   # not noticed until greet() runs


print("The program started")
```

Python accepted the cell, because `greet` was never called. Add a line `greet()`
at the end and run it again to see the error.

## Printing text

`print` can take several values, separated by commas. It puts a space between them
and ends with a new line:

```python
print("Python", "is", "fun")
print("Two plus two is", 2 + 2)
print()                       # an empty line
print("The end")
```

You can change what goes between the values and at the end, with `sep` and `end`:

```python
print("2027", "12", "14", sep="-")
print("No new line here...", end="")
print(" so this continues the same line.")
```

Strings can use double quotes `"..."` or single quotes `'...'`. Use the other kind
when the text contains a quote:

```python
print('She said "hello"')
print("It's a lovely day")
```

### Escape sequences

Some characters cannot be typed straight into a string. You write them with a
**backslash** `\` followed by a letter:

| Write | You get |
|---|---|
| `\n` | a new line |
| `\t` | a tab |
| `\"` | a double quote, inside `"..."` |
| `\'` | a single quote, inside `'...'` |
| `\\` | one backslash |

```python
print("Line one\nLine two")
print("Name\tMark")
print("Ana\t74")
print("A backslash: \\ and a quote: \"")
```

For long text over several lines, use **triple quotes**:

```python
print("""Roses are red,
Violets are blue,
Python is readable,
And so are you.""")
```

## Comments

```python
# A comment on its own line explains the code below it.
print("Hi")  # A comment at the end of a line explains that line.
```

Good comments say **why**, not what. `# add one to count` above `count = count + 1`
tells the reader nothing new; `# the list starts at 0, people count from 1` does.

## Layout and style: indentation matters

In many languages, spaces at the start of a line are only for looks. In Python they
are **part of the language**: indentation tells Python which lines belong to which
block. Use **four spaces** for each level (the notebook does this for you when you
press Tab or Enter after a `:`).

```python
# This cell has a mistake on purpose.
def main():
print("Not indented!")
```

The Python community follows a style guide called **PEP 8**. The most important
points for now: four spaces per indent, lowercase names with underscores
(`total_marks`), a space after commas and around `=` and `+`, and lines that are not
too long. Code is read far more often than it is written.

## Try it yourself

Predict what each cell prints *before* you run it:

```python
print("A", "B", "C", sep="")
print("1\t2\t3")
print("x", end="!")
print("y")
```

```python
# Write your own experiment here.
```

## Exercises

### Exercise 01: Hello, World!

Make `main` print exactly this line:

```
Hello, World!
```

Capital letters, the comma and the `!` all count: the tests compare every character.

*Use AI the smart way:* paste your program into an AI assistant and ask *"Explain
each line of this program to a beginner."* Then close the chat and explain it to
yourself out loud.

```python exercise 01
def main():
    # Print the line here.
    pass
```

(`pass` means "do nothing". Replace it with your code.)

### Exercise 02: Escape sequences

Print this text exactly. The last three lines of the list start with a **tab**, not
spaces. Use as many `print` calls as you like, or just one.

```
Welcome to "Python Primer" at UNAM!
Your files live in C:\Users\student\python-primer
Lessons:
	1. print()
	2. Escape sequences
100% ready to code.
```

Hints: the quotes and the backslashes need escape sequences. If a test fails,
the checker shows a tab as `→`.

*Use AI the smart way:* ask an AI *"What is a raw string in Python, and when would it
help with Windows paths?"* Could you use one here?

```python exercise 02
def main():
    # Print the six lines here.
    pass
```
