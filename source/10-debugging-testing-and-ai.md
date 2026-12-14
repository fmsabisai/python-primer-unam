# Chapter 10: Debugging, testing and AI

Every programmer writes bugs. Good programmers are not the ones who never make
mistakes, but the ones who **find** them quickly, and who **test** well enough that
fewer of them survive. This matters more than ever when some of your code comes from
an AI.

## Reading a traceback

When a program crashes, Python prints a **traceback**: the chain of function calls
that led to the error. Run this:

```python
# This cell has a mistake on purpose.
def average(values):
    return sum(values) / len(values)


def report(name, values):
    print(name, "average:", average(values))


report("Group A", [60, 70, 80])
report("Group B", [])
```

Read it **from the bottom up**:

1. The last line is the error: `ZeroDivisionError: division by zero`.
2. Just above: *where* it happened, `return sum(values) / len(values)` in `average`.
3. Above that: *who called it*, `report`, called from the last line of the cell.

The bug is not really in `average`: it is that nobody decided what the average of an
empty list should be. Finding *where* it crashed is step one; finding *why* is the
real work.

### Common errors

| Error | Usually means |
|---|---|
| `SyntaxError` | Python cannot read the code: a missing `)`, `:` or quote |
| `IndentationError` | the spaces at the start of a line are wrong |
| `NameError` | a name that does not exist (yet): a typo, or a cell not run |
| `TypeError` | the wrong type: `"5" + 3`, or the wrong number of arguments |
| `ValueError` | the right type, but a bad value: `int("five")` |
| `IndexError` / `KeyError` | a list position or dictionary key that is not there |
| `AttributeError` | no such method or field: `"abc".push("d")` |

## A method for debugging

1. **Reproduce** the bug: find the smallest input that shows it.
2. **Predict**: what *should* happen at each step?
3. **Observe**: find the first place where what happens differs from your prediction.
4. **Fix** the cause, not the symptom.
5. **Test** again, with the input that failed *and* the ones that worked before.

The simplest way to observe is to **print**. An f-string with `=` shows the name and
the value:

```python
def total_price(prices, discount):
    total = 0
    for p in prices:
        total += p
        print(f"{p=} {total=}")          # debugging print: remove it afterwards
    return total - total * discount


print(total_price([10, 20, 30], 10))    # a 10% discount... or is it?
```

The prints show the adding is fine; the problem is the discount. `10` should be
`0.10`. Which would you change: the function, or the call? Why?

### Rubber duck debugging

Explain your code, line by line, out loud, to someone, or to a rubber duck. Very
often you hear the bug as you say it. An AI can be the duck: explain your code to it
and ask it to *ask you questions* rather than give you the answer.

### Debuggers

A **debugger** lets you stop a program at any line and look at every variable.
VS Code and JupyterLab on your own computer have one built in (click beside a line
number to set a *breakpoint*). The playground in the browser does not, so here
`print` is your friend.

## Testing

A test is code that checks other code. The simplest test is `assert`:

```python
def is_leap(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


assert is_leap(2024)
assert not is_leap(2023)
assert not is_leap(1900)
assert is_leap(2000)
print("All leap year tests passed")
```

Group the tests into a function, so you can run them again after every change:

```python
def test_is_leap():
    cases = {2024: True, 2023: False, 1900: False, 2000: True, 2100: False}
    for year, expected in cases.items():
        assert is_leap(year) == expected, f"is_leap({year}) should be {expected}"
    print("test_is_leap passed")


test_is_leap()
```

The message after the comma is shown when the test fails: make it say what went
wrong.

### Choosing test cases

- **Normal** cases: typical values.
- **Edges**: where the behaviour changes (49, 50, 51), and the smallest and largest
  allowed values.
- **Empty** inputs: `""`, `[]`, 0.
- **Wrong** inputs: negative numbers, text where a number should be.

That is exactly how the tests in this course's exercises were chosen.

### Testing tools

Larger projects use a test framework. The most popular in Python is
[pytest](https://docs.pytest.org): you write functions whose names start with
`test_`, full of `assert`s, and `pytest` finds and runs them all, and reports which
failed. The standard library also has `unittest` and `doctest`.

## Reviewing code from an AI

Treat AI code like code from a confident stranger: probably helpful, sometimes
wrong, never trusted without checking. Before you use it:

1. **Read every line.** Could you explain each one? If not, ask, or do not use it.
2. **Run it** with normal cases, edges and empty input.
3. **Check what it assumes**: the format of the input, that a list is not empty,
   that a file exists.
4. **Look for the classics**: off-by-one in `range`, `=` versus `==` logic slips, a
   mutable default argument, changing a list while looping over it.
5. **Check the facts**: functions or options that do not exist (AIs sometimes invent
   them). Look them up in the documentation.
6. **Prefer simple code**: if it is too clever to understand, it is too clever to
   trust.

### Bug hunt

An AI wrote this function to count the vowels in a text. Test it, find the bugs (there
are two), and fix them:

```python
def count_vowels(text):
    count = 0
    for i in range(1, len(text)):
        if text[i] in "aeiou":
            count += 1
    return count


print(count_vowels("Apple"))     # should be 2
print(count_vowels("UNAM"))      # should be 2
```

```python
# Write tests for your fixed count_vowels here, with assert.
```

## Try it yourself

Go back to an exercise you have already solved and write a `test_...` function for
one of its helper functions (for example `is_prime` or `factorial`). Include at least
one edge case the course's tests do *not* check.

```python
# Your tests here.
```
