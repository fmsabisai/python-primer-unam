# Chapter 8: References and memory

In C, this chapter is about **pointers**: variables that hold the memory address of
another value. Python has no pointers you can see, but underneath, *every* Python
variable works like one. Understanding this explains Python's most surprising
behaviour.

## Names and objects

Every value in Python (a number, a string, a list) is an **object** somewhere in
memory. A variable is a **name** that **refers** to an object. `id()` gives the
object's identity (in the standard Python, its memory address):

```python
a = [1, 2, 3]
b = a                 # b refers to the SAME list as a; nothing is copied
print(id(a), id(b))
print(a is b)         # is: the same object?
```

Think of names as **labels on boxes**, not as boxes. `b = a` sticks a second label on
the same box.

## Mutable and immutable

Some objects can be changed after they are made (**mutable**): lists, dictionaries,
most objects of your own classes. Others cannot (**immutable**): numbers, strings,
tuples, `True`/`False`, `None`.

With a mutable object, a change through one name is visible through every name:

```python
a = [1, 2, 3]
b = a
b.append(4)
print(a)              # a changed too: it is the same list
```

With an immutable object, "changing" it really makes a new object and moves the
label:

```python
x = 10
y = x
y = y + 1             # y now refers to a new object, 11; x still refers to 10
print(x, y)
```

## Letting functions change things

In C you pass a pointer (`&x`) to let a function change the caller's variable. In
Python, when you pass a **mutable** object, the function gets a reference to the same
object, so it can change it:

```python
def add_bonus(marks, bonus):
    for i in range(len(marks)):
        marks[i] += bonus        # changes the caller's list, in place


class_marks = [45, 60, 72]
add_bonus(class_marks, 5)
print(class_marks)
```

But a function **cannot** make the caller's *name* refer to something else, and it
cannot change an immutable object. Assigning to a parameter only moves the local
label:

```python
def try_to_reset(marks, count):
    marks = []        # only the local name now points at a new, empty list
    count = 0


my_marks = [45, 60]
my_count = 2
try_to_reset(my_marks, my_count)
print(my_marks, my_count)    # unchanged
```

The Pythonic way to give back new values is simply to **return** them, several at
once if you like:

```python
def min_and_max(values):
    return min(values), max(values)


low, high = min_and_max([7, -2, 9, 4])
print(low, high)
```

## Swapping

C needs a temporary variable and pointers to swap two values. In Python:

```python
x, y = 1, 2
x, y = y, x
print(x, y)

items = ["c", "a", "b"]
items[0], items[1] = items[1], items[0]     # swap two items of a list, in place
print(items)
```

## `None`

`None` is Python's "no value here", a little like C's `NULL`. Functions return it
when they have nothing to return, and it is often used for "not found" or "not set
yet". Test for it with `is`:

```python
def find(values, target):
    for i, v in enumerate(values):
        if v == target:
            return i
    return None


where = find([5, 8, 13], 21)
if where is None:
    print("Not found")
```

## Copies

When you *do* want a separate list, make a **copy**:

```python
original = [1, 2, 3]
copy1 = original.copy()      # or list(original), or original[:]
copy1.append(99)
print(original, copy1)
```

These are **shallow** copies: a new outer list, but any lists *inside* it are still
shared. For a fully independent copy of nested data, use `copy.deepcopy`:

```python
import copy

grid = [[0, 0], [0, 0]]
shallow = grid.copy()
deep = copy.deepcopy(grid)
grid[0][0] = 7
print(shallow)    # [[7, 0], [0, 0]]: the inner list is shared
print(deep)       # [[0, 0], [0, 0]]
```

## Where does the memory come from?

In C you ask for memory with `malloc` and must give it back with `free`; forgetting
to is a **memory leak**, and using it after `free` is a crash waiting to happen.

Python does this for you. Making a list, string or object gets memory automatically.
Python counts how many names (and other objects) refer to each object, and when the
count drops to zero, the memory is freed. A **garbage collector** also cleans up
groups of objects that only refer to each other. You never write `free`.

```python
import sys

data = [0] * 1000          # a list of 1000 zeros: Python finds the memory
print(sys.getsizeof(data), "bytes for the list itself")
data = None                # nothing refers to the list now: its memory is freed
```

The price is speed and control: C lets you decide exactly where every byte goes,
which is why Python itself, and the fast parts of libraries like NumPy, are written
in C.

## The four classic reference mistakes

C has four classic memory mistakes. Python has its own four:

1. **Accidental sharing.** `b = a` with a list, then changing `b`.
2. **The repeated inner list.** `[[0] * 3] * 3` makes *three references to one row*.
3. **A mutable default argument.** `def add(item, items=[])` makes the empty list
   *once*, when the function is defined, so it is shared by every call. Use
   `items=None` and `if items is None: items = []` instead.
4. **`is` instead of `==`.** `is` asks "the same object?", `==` asks "equal values?".
   Use `is` only with `None` (and `True`/`False`).

Mistakes 2 and 3 in action:

```python
grid = [[0] * 3] * 3
grid[0][0] = 1
print(grid)                          # every row changed!

grid = [[0] * 3 for _ in range(3)]   # the right way: a new row each time
grid[0][0] = 1
print(grid)
```

```python
def add(item, items=[]):
    items.append(item)
    return items


print(add("a"), add("b"))   # ['a', 'b'] ['a', 'b']: surprise!
```

## References and AI

AI assistants write code with these mistakes too, especially the mutable default
argument. When an AI gives you a function that changes a list, ask yourself: does it
change the caller's list, or return a new one? Which did you want? Then ask the AI
the same question, and check its answer by running the code.

## Try it yourself

Predict, then run:

```python
a = [1, 2]
b = a
a = a + [3]      # + makes a NEW list
print(a, b)

c = [1, 2]
d = c
c += [3]         # += changes the list IN PLACE
print(c, d)
```

## Exercises

### Exercise 16: Sort three

Write `swap(values, i, j)`, which swaps the items at positions `i` and `j` of the list
`values` **in place** (it returns nothing). Read three whole numbers into a list and
use `swap` to put them in order, smallest first, then print them:

```
-4 2 9
```

Do not use `sort` or `sorted`. Example: input `9 2 -4` gives `-4 2 9`.

Hint: three compare-and-swap steps are enough: positions (0, 1), then (1, 2), then
(0, 1) again.

*Use AI the smart way:* explain to an AI why `swap` can change your list but could not
swap two plain number variables passed to it. Ask it to check your explanation.

```python exercise 16
import sys

def swap(values, i, j):
    # Swap values[i] and values[j].
    pass


def main():
    numbers = [int(w) for w in sys.stdin.read().split()]
    # Sort numbers with swap, then print them.
```

(`[int(w) for w in ...]` is a **list comprehension**: a short way to build a list
with a loop. It is the same as starting with `[]` and appending `int(w)` for each
word.)

### Exercise 17: Above average

Read a count `n`, then `n` decimal numbers. Store them in a list, work out the
average, and print it and every number above it, in their original order, two
decimals each:

```
Average: 5.00
Above average: 8.00 6.50
```

If no number is above the average, print `Above average: none`. If `n` is less
than 1, print `Nothing to do`.

Example: input `4` then `2 8 3.5 6.5` gives the output above.

*Use AI the smart way:* in C, this exercise is about `malloc` and `free`. Ask an AI
*"What does Python do behind the scenes when my list grows?"*

```python exercise 17
import sys

def main():
    words = sys.stdin.read().split()
    # Your code here.
    pass
```
