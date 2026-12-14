# Chapter 3: Variables, types and input

## Variables

A **variable** is a name for a value. You create one by **assigning** to it with `=`:

```python
age = 19
name = "Ndapewa"
height = 1.68
print(name, "is", age, "years old and", height, "m tall")
```

Read `age = 19` as "let `age` be 19", not "age equals 19". You can assign a new
value whenever you like, and the old one is forgotten:

```python
count = 1
count = count + 1      # take the value of count, add 1, store it back in count
count += 1             # a shorter way to write the same thing
print(count)
```

Unlike C, you do not declare a type: a Python variable is a **label** that can be
stuck on any value. The *value* has a type. (Chapter 8 explains exactly what that
means, and why it matters.)

## The basic types

| Type | What it holds | Examples |
|---|---|---|
| `int` | whole numbers, as big as you like | `0`, `-7`, `2027`, `10**30` |
| `float` | numbers with a decimal point | `3.14`, `-0.5`, `1e6` |
| `str` | text (a *string* of characters) | `"UNAM"`, `'x'`, `""` |
| `bool` | true or false | `True`, `False` |

`type()` tells you the type of any value:

```python
print(type(42), type(4.2), type("42"), type(True))
```

`42` and `"42"` are very different things: one is a number, the other is two
characters of text.

```python
print(42 + 1)
print("42" + "1")     # joining two strings
```

`float` numbers are stored in binary and are often a tiny bit off. This surprises
everyone once:

```python
print(0.1 + 0.2)
print(round(0.1 + 0.2, 2))
```

## Names

A variable name can contain letters, digits and underscores, but cannot start with
a digit. Case matters: `mark`, `Mark` and `MARK` are three different names. Choose
names that say what the value *is*: `total_marks`, not `tm` or `x2`. Some words,
such as `if`, `for`, `def` and `class`, are **keywords** and cannot be names.

## Arithmetic

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` `-` `*` | add, subtract, multiply | `7 * 3` | `21` |
| `/` | divide (always gives a float) | `7 / 2` | `3.5` |
| `//` | divide and round down | `7 // 2` | `3` |
| `%` | remainder | `7 % 2` | `1` |
| `**` | power | `2 ** 10` | `1024` |

```python
print(7 / 2, 7 // 2, 7 % 2, 2 ** 10)
print(2 + 3 * 4)      # * before +, as in maths
print((2 + 3) * 4)
```

`%` is more useful than it looks: `n % 2 == 0` means "n is even", and `n % 10` is
the last digit of `n`.

## Constants

Python has no real constants. By convention, a name in CAPITAL letters is a value
that should never change while the program runs:

```python
PASS_MARK = 50
SECONDS_PER_DAY = 24 * 60 * 60
print(SECONDS_PER_DAY)
```

## Printing values: f-strings

An **f-string** has an `f` before the quote and puts values inside `{ }`:

```python
name = "Maria"
mark = 91
print(f"{name} scored {mark} out of 100")
print(f"Next year she will be {19 + 1}")
```

After a colon inside the braces you can say *how* to show the value:

```python
price = 1234.5678
print(f"{price:.2f}")      # two digits after the point: 1234.57
print(f"{price:.1f}")      # one digit: 1234.6
print(f"{price:,.2f}")     # with a thousands separator
print(f"[{7:3d}]")         # a whole number in 3 places, lined up to the right
```

`:.2f` is the one you will use most. It rounds; it does not just cut off digits.

## Reading input with `input()`

`input()` waits for the user to type a line and press Enter, then gives you that
line as a **string**. In the playground, a box appears under the cell for you to
type into. Try it:

```python
name = input()
print(f"Hello, {name}!")
```

`input()` always gives text, even when the user types digits. To do arithmetic,
convert the text with `int()` or `float()`:

```python
text = "21"
number = int(text)
print(number * 2)
print(float("2.5") * 2)
```

Usually you do both in one step: `age = int(input())`.

Several values on one line, such as `4 5`? `.split()` cuts a string into a list of
words wherever there are spaces:

```python
line = "4 5"
parts = line.split()
print(parts)
length = float(parts[0])
width = float(parts[1])
print(length * width)
```

## Reading all of the input at once

Sometimes the values may be on one line or on several, and you do not know which.
Then read **all** of the input with `sys.stdin.read()` and split it into words,
which ignores spaces and line breaks alike:

```python
import sys

def main():
    words = sys.stdin.read().split()
    length = float(words[0])
    width = float(words[1])
    print(length * width)
```

## Testing a program without typing: `run()`

Typing the input every time you test gets boring. The checker cell at the top of
this notebook also gives you `run(program, input)`, which runs your program as if
you had typed `input`:

```python
def main():
    name = input()
    print(f"Hello, {name}!")


run(main, "Ana")
run(main, "Tjiuee Kauari Hamutenya")
```

```python
def main():
    words = sys.stdin.read().split()
    print(float(words[0]) * float(words[1]))


run(main, "4 5")
run(main, "12.75\n3")     # \n: the second number is on a new line
```

## Try it yourself

1. What do `int("3.5")` and `int(3.5)` do? Predict, then run.
2. Convert 1000 seconds into minutes and seconds with `//` and `%`.

```python
# Your experiments here.
```

## Exercises

### Exercise 03: Greeting

Read one line of text, a person's full name, and greet them:

```
Hello, <name>! Welcome to Python programming.
```

The name can contain spaces. Do **not** print a prompt such as `Enter your name:`:
the tests compare everything your program prints, so `input("Enter your name: ")`
would fail. Real programs that read input from other programs (and automatic
graders) work the same way.

Example: input `Ndapewa Shikongo` gives `Hello, Ndapewa Shikongo! Welcome to Python programming.`

*Use AI the smart way:* in C, reading a name with spaces needs special care. Ask an AI
*"Why is reading a line of text easier in Python than in C?"*

```python exercise 03
def main():
    # Read the name, then print the greeting.
    pass
```

### Exercise 04: Rectangle

Read a rectangle's length and width (decimal numbers) and print its area and
perimeter, each with two digits after the decimal point:

```
Area: 20.00
Perimeter: 18.00
```

Example: input `4 5` gives the output above. Careful: in one test the two numbers
are on **separate lines**.

*Use AI the smart way:* ask *"What is the difference between round(x, 2) and
f'{x:.2f}' in Python?"* Which one does this exercise need?

```python exercise 04
import sys

def main():
    # Read the length and the width, then print the area and the perimeter.
    pass
```

### Exercise 05: Temperature

Read a temperature in degrees Celsius and print it in Fahrenheit, one decimal each:

```
36.6 C = 97.9 F
```

The formula is F = C × 9 / 5 + 32. Example: input `0` gives `0.0 C = 32.0 F`.

*Use AI the smart way:* before you run the checker, work out by hand what `-40` should
give. Then ask an AI what is special about −40 degrees.

```python exercise 05
def main():
    # Read the temperature and print the conversion.
    pass
```
