# Chapter 5: Loops

Computers are good at doing the same thing many times without getting bored. A
**loop** repeats a block of code.

## `while`

`while` repeats its block **as long as** a condition is true:

```python
count = 1
while count <= 5:
    print("Count is", count)
    count += 1
print("Done")
```

Python checks the condition before each round. If you forget `count += 1`, the
condition stays true forever: an **infinite loop**. In a notebook, stop one with the
■ (Interrupt) button or **Kernel → Interrupt**; if that does not work, restart the
kernel.

## `for` and `range`

`for` goes through a sequence of values one at a time. `range` makes a sequence of
whole numbers:

```python
for i in range(5):
    print(i)
```

`range(5)` gives 0, 1, 2, 3, 4: five numbers, starting at 0, **stopping before** 5.

| You write | You get |
|---|---|
| `range(5)` | 0, 1, 2, 3, 4 |
| `range(1, 6)` | 1, 2, 3, 4, 5 |
| `range(0, 20, 5)` | 0, 5, 10, 15 |
| `range(10, 0, -1)` | 10, 9, ..., 1 |

```python
for n in range(10, 0, -2):
    print(n, end=" ")
print("Lift off!")
```

`for` also works directly on a string (one character at a time) and on a list (one
item at a time). You will use this all the time from chapter 7:

```python
for letter in "UNAM":
    print(letter)
for town in ["Windhoek", "Oshakati", "Katima Mulilo"]:
    print(town)
```

Use `for` when you know how many times to repeat (or what to go through), and
`while` when you repeat until something happens.

## Repeat until: `while True` and `break`

C has a `do ... while` loop that always runs at least once. Python does not; instead,
loop "forever" and **`break`** out when you are done:

```python
total = 0
number = 1
while True:
    total += number
    if total > 100:
        break
    number += 1
print(f"1 + 2 + ... + {number} = {total}, the first sum over 100")
```

## `break` and `continue`

- `break` leaves the loop at once.
- `continue` skips the rest of this round and goes on with the next one.

```python
for n in range(1, 11):
    if n % 3 == 0:
        continue          # skip multiples of 3
    if n > 8:
        break             # stop after 8
    print(n, end=" ")
```

## Adding things up

A very common pattern: start a **running total** at 0 and add to it in the loop.

```python
total = 0
for n in range(1, 101):
    total += n
print("1 + 2 + ... + 100 =", total)
```

## Reading until the input ends

Many programs read values until there are no more. The easiest way in Python: read
all of the input and split it into words (as in chapter 3), then loop over them.

```python
import sys

def main():
    count = 0
    for word in sys.stdin.read().split():
        number = int(word)
        print(number, "squared is", number * number)
        count += 1
    print(count, "numbers")


run(main, "3 4\n5")
```

To read **lines** instead (for text where the spaces matter), loop over `sys.stdin`:

```python
def main():
    for line in sys.stdin:
        line = line.rstrip("\n")       # remove the line break at the end
        print(f"[{line}] has {len(line)} characters")


run(main, "hello\nhow are you\n")
```

## Nested loops

A loop inside a loop: the inner loop runs completely for each round of the outer one.

```python
for row in range(1, 4):
    for col in range(1, 5):
        print(row * col, end="\t")
    print()
```

## Off-by-one errors

The most common loop bug is going round once too often or once too few times.
`range(1, 10)` stops at **9**. When a loop misbehaves, check the first and last
values by hand: print them, or run the loop with a tiny input such as 1 or 2.

## Try it yourself

1. Print the even numbers from 2 to 20 with `range` (no `if`).
2. Print a triangle of `*`, one star on the first line, two on the second, up to 5.
   Hint: `"*" * 3` is `"***"`.

```python
# Your experiments here.
```

## Exercises

### Exercise 08: Times table

Read a whole number `n` and print its times table from 1 to 12:

```
7 x 1 = 7
7 x 2 = 14
...
7 x 12 = 84
```

*Use AI the smart way:* if your table stops at 11, do not ask for the fix. Ask *"How
does range decide where to stop?"*

```python exercise 08
def main():
    n = int(input())
    # Print the table.
```

### Exercise 09: FizzBuzz

Read a whole number `n` and print the numbers from 1 to `n`, one per line, but:

- for multiples of 3, print `Fizz` instead
- for multiples of 5, print `Buzz`
- for multiples of both, print `FizzBuzz`

Hints: check the "both" case first. Why does the order matter? A number that divides
by both 3 and 5 divides by 15.

*Use AI the smart way:* FizzBuzz is so famous that an AI will write it instantly. That
is the point: write it yourself first, then compare with an AI version and decide
which is clearer.

```python exercise 09
def main():
    n = int(input())
    # Your loop here.
```

### Exercise 10: Sum and average

Read decimal numbers until the input ends (on one line or on several), then print how
many there were, their sum and their average, two decimals each:

```
Count: 6
Sum: 108.00
Average: 18.00
```

If there are no numbers at all, print `No numbers entered`.

Example: input `4 8 15 16 23 42` gives the output above.

*Use AI the smart way:* the empty input is a trap in many languages. Ask an AI *"What
happens in Python when you divide by zero?"*, then make sure your program never does.

```python exercise 10
import sys

def main():
    # Read every number, then print the count, sum and average.
    pass
```
