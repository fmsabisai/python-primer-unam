# Chapter 7: Lists and strings

C has **arrays**: a fixed number of values of one type, side by side in memory.
Python's equivalent is the **list**, which is more flexible: it grows and shrinks as
you need, and can hold any kind of value.

## Lists

```python
marks = [74, 48, 91, 60]
print(marks)
print(len(marks))          # how many items
print(marks[0])            # the first item: positions start at 0
print(marks[3])            # the last of four is at position 3
```

The position of an item is its **index**. Like in C, the first index is 0, so the
last is `len(marks) - 1`. You can change an item, add one at the end, or remove one:

```python
marks = [74, 48, 91, 60]
marks[1] = 52              # change
marks.append(85)           # add at the end
marks.remove(91)           # remove the first 91
print(marks)
print(sum(marks), max(marks), min(marks))
print(sorted(marks))       # a sorted copy; marks itself is unchanged
```

An empty list is `[]`. A very common pattern builds a list in a loop:

```python
squares = []
for n in range(1, 6):
    squares.append(n * n)
print(squares)
```

## Stay inside the list

In C, reading past the end of an array is a silent and dangerous bug. Python checks
every index, and stops with an `IndexError`:

```python
# This cell has a mistake on purpose.
marks = [74, 48, 91]
print(marks[3])
```

That is much safer, but it is still a bug in your program: the fix is to make the
index right, not to hide the error.

## Negative indexes and slices

Python counts from the end with negative indexes, and a **slice** `[start:stop]`
takes a part of a list (stopping *before* `stop`, as with `range`):

```python
letters = ["a", "b", "c", "d", "e"]
print(letters[-1], letters[-2])     # the last, and the one before it
print(letters[1:3])                 # positions 1 and 2
print(letters[:2], letters[3:])     # the first two, everything from 3
print(letters[::-1])                # the whole list, backwards
```

## Looping over lists

```python
towns = ["Windhoek", "Walvis Bay", "Rundu"]
for town in towns:                  # when you need only the items
    print(town)
for i, town in enumerate(towns):    # when you also need the positions
    print(i, town)
```

`x in list` tells you whether a value is there:

```python
print("Rundu" in towns, "Lüderitz" in towns)
```

## Lists and functions

A function can take a list and return a list. Here, a function that finds the largest
value the long way, which is exactly what `max` does for you:

```python
def largest(values):
    best = values[0]          # start with the first value, not 0: why?
    for v in values[1:]:
        if v > best:
            best = v
    return best


print(largest([3, 9, 2]), largest([-5, -1, -9]))
```

## Lists of lists

A list can hold other lists, which gives you a table (C's two-dimensional array):

```python
grid = [
    [1, 2, 3],
    [4, 5, 6],
]
print(grid[1][2])            # row 1, column 2
for row in grid:
    for value in row:
        print(value, end=" ")
    print()
```

## Strings

A string is a sequence of characters, and indexes, slices, `len`, `in` and `for` all
work on it, like on a list:

```python
word = "Namibia"
print(word[0], word[-1], word[1:4], len(word))
print("mib" in word)
for ch in word:
    print(ch, end="-")
```

One big difference: strings **cannot be changed** (they are *immutable*).
`word[0] = "n"` is an error. Instead, you make a new string:

```python
word = "Namibia"
shout = word.upper()
print(word, shout)
print(word.replace("a", "@"))
```

## Working with strings

Some of the most useful string **methods** (functions that belong to a value, called
with a dot):

```python
text = "  Never odd or even  "
print(repr(text.strip()))          # remove spaces at both ends
print(text.lower(), text.upper())
print(text.split())                # a list of the words
print("-".join(["2027", "12", "14"]))
print(text.count("e"), text.find("odd"))
print("report.pdf".endswith(".pdf"))
```

`repr()` shows a string with its quotes, so you can see spaces at the ends.

## Characters one at a time

Each character has a number, its **code point**: `ord` gives the number and `chr`
the character. And there are tests for each kind of character:

```python
print(ord("A"), chr(66))
for ch in "a1 B!":
    print(repr(ch), ch.isalpha(), ch.isdigit(), ch.isalnum(), ch.isspace())
```

## Text in the modern world

Python strings are **Unicode**: they can hold every alphabet, accent and emoji, and
`len` counts characters, not bytes:

```python
greeting = "Moro! Wa lalapo? 👋 Ñandú"
print(len(greeting))
print(len(greeting.encode("utf-8")))     # the bytes needed to store it
```

In C, each of those characters can take up to four bytes, and you have to handle
that yourself. In Python, you mostly do not.

## Try it yourself

1. Make a list of five numbers and print it backwards with a slice, and then with a
   loop.
2. Count how many vowels are in a sentence.

```python
# Your experiments here.
```

## Exercises

### Exercise 13: List statistics

Read a count `n`, then `n` whole numbers (they may be on any lines). Store them in a
list and print the largest, the smallest, and all of them in reverse order:

```
Largest: 9
Smallest: -2
Reversed: 4 9 -2 7
```

If `n` is less than 1, print `Please enter at least 1 number`.

Example: input `4` then `7 -2 9 4` gives the output above.

Hints: you may use `max`, `min` and slices, or write the loops yourself (try both!).
`" ".join(...)` needs strings, not numbers: `str(7)` is `"7"`.

*Use AI the smart way:* ask an AI *"What is the difference between list.reverse(),
reversed(list) and list[::-1]?"*

```python exercise 13
import sys

def main():
    words = sys.stdin.read().split()
    n = int(words[0])
    # Your code here.
```

### Exercise 14: Palindrome

Read lines of text until the input ends. For each line, print `Palindrome` if it
reads the same forwards and backwards, otherwise `Not a palindrome`. Ignore capital
letters, spaces and punctuation: only letters and digits count.

```
Never odd or even   ->  Palindrome
Namibia             ->  Not a palindrome
```

Hints: build a new string from the letters and digits only, in lowercase, then
compare it with itself reversed.

*Use AI the smart way:* ask an AI for *test cases* for a palindrome checker (not code).
Did it think of an empty line, or a line with only punctuation?

```python exercise 14
import sys

def main():
    for line in sys.stdin:
        line = line.rstrip("\n")
        # Your code here.
```

### Exercise 15: Word count

Read all of the input and count its lines, words and characters, like the `wc` tool:

```
Lines: 2
Words: 9
Characters: 44
```

- A line ends with a newline character `\n`.
- A word is a group of characters with no spaces, tabs or newlines inside.
- Every character counts, including spaces and newlines.

Example: the input `The quick brown fox` (new line) `jumps over the lazy dog` (new
line) gives the output above.

*Use AI the smart way:* in C this exercise needs a careful loop over the characters.
Write the Python version, then ask an AI to show you the C version and compare them.

```python exercise 15
import sys

def main():
    text = sys.stdin.read()
    # Your code here.
```
