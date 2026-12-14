# Chapter 4: Making decisions

## `if` and `else`

A program often has to choose what to do. `if` runs a block only when a
**condition** is true; `else` runs a block when it is false:

```python
mark = 64
if mark >= 50:
    print("PASS")
    print("Well done!")
else:
    print("FAIL")
print("This line always runs")
```

The colon `:` starts the block, and the **indentation** says what is inside it.
There are no braces `{ }` as in C: the four spaces *are* the structure. Change `mark`
to 42 and run the cell again.

## Comparisons

| Operator | Means |
|---|---|
| `==` | equal to (two `=` signs!) |
| `!=` | not equal to |
| `<` `>` | less than, greater than |
| `<=` `>=` | less than or equal, greater than or equal |

A comparison gives a `bool`, `True` or `False`:

```python
x = 7
print(x > 5, x == 10, x != 10)
print("apple" < "banana")       # strings compare in dictionary order
print("Zebra" < "apple")        # ...but capitals come before small letters!
```

`=` **assigns**, `==` **compares**. Mixing them up is one of the most common
beginner mistakes. Python at least refuses `if x = 5:` with an error, unlike C.

Python lets you **chain** comparisons the way you would write them in maths:

```python
mark = 85
print(0 <= mark <= 100)
```

## Several choices: `elif`

`elif` ("else if") checks another condition when the previous ones were false.
Python tries them from the top and runs **only the first** block that matches:

```python
temperature = 31
if temperature >= 35:
    print("Very hot")
elif temperature >= 25:
    print("Warm")
elif temperature >= 15:
    print("Mild")
else:
    print("Cold")
```

The order matters: 31 is also `>= 15`, but the `Warm` branch came first.

## Combining conditions

`and`, `or` and `not` combine conditions:

```python
age = 20
has_ticket = True
if age >= 18 and has_ticket:
    print("Come in")
if not has_ticket or age < 18:
    print("Sorry")
```

- `a and b` is true only if both are true.
- `a or b` is true if at least one is true.
- `not a` turns true into false and false into true.

Python stops as soon as it knows the answer: in `x != 0 and 10 / x > 1`, the
division never happens when `x` is 0. This is called **short-circuit** evaluation.

## Truthy and falsy values

`if` also accepts values that are not `True` or `False`. Zero, empty strings and empty
lists count as false; everything else counts as true:

```python
name = ""
if name:
    print("Hello", name)
else:
    print("No name given")
```

## `match`: choosing by value

When you compare one value against many fixed choices, `match` (Python 3.10 and
later) can be clearer than a long `elif` chain:

```python
day = 6
match day:
    case 6 | 7:
        print("Weekend")
    case 1 | 2 | 3 | 4 | 5:
        print("Weekday")
    case _:
        print("Not a day")
```

`|` means "or", and `case _` catches everything else. Use `if`/`elif` for ranges such
as `mark >= 80`, and `match` for a list of exact values.

## The conditional expression

For a simple either-or **value**, there is a one-line form:

```python
mark = 48
result = "PASS" if mark >= 50 else "FAIL"
print(result)
```

## Testing decisions: think about edges

Most bugs in decisions sit at the **edges**: the exact values where the answer
changes. If the pass mark is 50, test 49, 50 and 51, not just 20 and 90. Also test
the strange inputs: 0, negative numbers, very large numbers. Each test of the
exercises below was chosen this way.

```python
def describe(n):
    if n > 0:
        return "positive"
    elif n < 0:
        return "negative"
    return "zero"


for n in [-1, 0, 1]:
    print(n, describe(n))
```

(`def ... return` and `for` are coming in the next two chapters; here they just run
the test three times.)

## Try it yourself

Write an `if` that prints whether a number is even or odd, and test it with 0, 7 and
-4.

```python
number = 7
# Your code here
```

## Exercises

### Exercise 06: Grade calculator

Read a whole-number mark and print its grade:

| Mark | Output |
|---|---|
| 80 to 100 | `Grade: A` |
| 70 to 79 | `Grade: B` |
| 60 to 69 | `Grade: C` |
| 50 to 59 | `Grade: D` |
| 0 to 49 | `Grade: F` |
| anything else | `Invalid mark` |

(This scale is an example for practice, not an official UNAM rule.) Example: input
`85` gives `Grade: A`.

Hints: check for invalid marks first, then go from the highest grade down with
`elif`. The tests include the edges: 80, 79, 50, 49, 0, 100.

*Use AI the smart way:* before you run the checker, ask an AI *"What test cases should
I use for a grade calculator?"* Compare its list with yours.

```python exercise 06
def main():
    mark = int(input())
    # Print the grade.
```

### Exercise 07: Leap year

Read a year and say whether it is a leap year:

```
2024 is a leap year
1900 is not a leap year
```

A year is a leap year if it divides by 4, except that years dividing by 100 are not,
except that years dividing by 400 are. Example: `2000` is a leap year.

Hint: "divides by 4" is `year % 4 == 0`. You can write it as one condition with
`and`, `or` and `not`, or as an `if`/`elif` chain.

*Use AI the smart way:* write your condition first. Then ask an AI to write it, and
check both against 1900, 2000, 2023 and 2024.

```python exercise 07
def main():
    year = int(input())
    # Decide and print.
```
