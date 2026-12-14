# Chapter 6: Functions

## Why functions?

A **function** is a named piece of code that does one job. You have used many
already: `print`, `input`, `int`, `len`, `range`. Writing your own lets you:

- **name** an idea (`is_prime(n)` says more than ten lines of loop),
- **reuse** code instead of copying it,
- **test** each piece on its own,
- and break a big problem into small ones you can solve one at a time.

## Writing a function

```python
def area_of_rectangle(length, width):
    """Return the area of a rectangle."""
    return length * width


print(area_of_rectangle(4, 5))
big = area_of_rectangle(12.75, 3)
print(big)
```

- `def` starts the definition, then the function's **name** and its **parameters**
  in brackets: the values it needs.
- The string in triple quotes is a **docstring**: it says what the function does.
  `help(area_of_rectangle)` shows it.
- `return` sends a value back to whoever called the function, and ends the function.

When you **call** `area_of_rectangle(4, 5)`, the **arguments** 4 and 5 become the
parameters `length` and `width`.

A function without `return` gives back `None`, Python's value for "nothing":

```python
def greet(name):
    print(f"Hello, {name}!")


result = greet("Aina")
print(result)
```

**Print or return?** A function that *returns* its answer is far more useful than one
that prints it: the caller can print it, store it, compare it or use it in a
calculation. Keep printing in `main`, and let the other functions return values.

## Define before you call

Python runs a file from top to bottom. A function must be **defined** (its `def` must
have run) before it is **called**. Inside other functions, the order does not matter,
because their code only runs later. This is why programs usually end with one call
to `main()`:

```python
def main():
    print(double(21))      # fine: double exists by the time main() runs


def double(x):
    return 2 * x


main()
```

(C needs a *prototype* for this. Python does not.)

## Default values and keyword arguments

Parameters can have a **default** value, used when the caller leaves them out, and
callers can name the arguments:

```python
def power(base, exponent=2):
    return base ** exponent


print(power(5))              # 25: exponent defaults to 2
print(power(2, 10))          # 1024
print(power(exponent=3, base=2))
```

## Arguments are not copied

In C, a function gets a **copy** of each argument. In Python, the parameter becomes
another **name for the same object**. For numbers and strings this behaves like a
copy, because they cannot be changed in place:

```python
def add_one(n):
    n = n + 1          # makes the local name n point at a new number
    return n


x = 5
print(add_one(x), x)   # x is still 5
```

For lists, which *can* be changed, the function can change the caller's list.
Chapter 8 is all about this difference.

## Scope: where a variable exists

Variables created inside a function are **local**: they exist only while the function
runs, and are invisible outside it.

```python
# This cell has a mistake on purpose.
def make_secret():
    secret = 42
    return secret


make_secret()
print(secret)
```

That is a good thing: each function can use simple names like `total` or `i` without
clashing with the rest of the program. Variables created outside any function are
**global**. A function can read them, but it is clearer (and easier to test) to pass
values in as arguments and get results out with `return`.

## Functions that answer yes or no

A function whose name starts with `is_` or `has_` usually returns `True` or `False`.
Return as soon as you know the answer:

```python
def is_even(n):
    return n % 2 == 0


def has_vowel(word):
    for letter in word.lower():
        if letter in "aeiou":
            return True       # found one: no need to look further
    return False              # looked at every letter: none found


print(is_even(10), is_even(7))
print(has_vowel("rhythm"), has_vowel("Namibia"))
```

## Recursion

A function can call **itself**. Each call works on a smaller version of the problem,
until it reaches a case simple enough to answer straight away (the **base case**):

```python
def countdown(n):
    if n == 0:
        print("Lift off!")
        return
    print(n)
    countdown(n - 1)


countdown(3)
```

Without a base case, the function calls itself until Python gives up with
`RecursionError`. Loops are usually simpler in Python, but some problems (such as
walking through folders inside folders) are naturally recursive.

## The standard library

Python comes "with batteries included": hundreds of ready-made modules. Load one with
`import`:

```python
import math
import random

print(math.sqrt(2), math.pi, math.factorial(5))
print(random.randint(1, 6))           # a dice roll: run it a few times
print(round(math.sin(math.pi / 6), 3))
```

The list of modules is at [docs.python.org/3/library](https://docs.python.org/3/library/).
In the exercises, write the functions yourself (for example, do not use
`math.factorial` in exercise 12): the point is to learn how they work.

## Designing with functions (and AI)

When a problem looks big, write `main` first, calling functions that do not exist
yet, as if they did. Then write each one, and test it on its own. AI assistants are
good partners here: describe your plan and ask *"Which functions would you split this
into, and why?"*, but write the functions yourself.

Test a function with `assert`, which stops with an error if a condition is false:

```python
def is_even(n):
    return n % 2 == 0


assert is_even(0)
assert is_even(-4)
assert not is_even(7)
print("All tests passed")
```

## Try it yourself

Write `def largest(a, b, c)` that returns the largest of three numbers without using
`max`, and test it with `assert`, including the case where two numbers are equal.

```python
# Your function and tests here.
```

## Exercises

### Exercise 11: Prime check

Write the function `is_prime(n)`, which returns `True` if `n` is prime and `False` if
not. Then read whole numbers until the input ends, and for each one print:

```
7 is prime
8 is not prime
```

Numbers below 2 are not prime. Example: input `2 3 4 17` gives four lines.

Hints: a number is prime if no number from 2 up to `n - 1` divides it. You only need
to try divisors up to the square root of `n` (while `d * d <= n`): why?

*Use AI the smart way:* when your function works, ask an AI *"How could I make this
prime check faster for very large numbers?"* and make sure you understand the answer.

```python exercise 11
import sys

def is_prime(n):
    # Return True if n is prime, False if not.
    pass


def main():
    for word in sys.stdin.read().split():
        n = int(word)
        # Print the line for n.
```

### Exercise 12: Factorial

Write the function `factorial(n)`, which returns `n! = 1 × 2 × ... × n` (and `0! = 1`),
without using `math.factorial`. Read one whole number and print its factorial:

```
5! = 120
```

For negative numbers, print `Factorial is not defined for negative numbers`.

Python's whole numbers have no size limit, so `25!`, a 26-digit number, is no problem.
(In C, `21!` is already too big for the largest built-in type.)

*Use AI the smart way:* write it with a loop. Then ask an AI to explain how a
*recursive* factorial works, and write that version too.

```python exercise 12
def factorial(n):
    # Return n! (n factorial).
    pass


def main():
    n = int(input())
    # Print the answer, or the message for negative numbers.
```
