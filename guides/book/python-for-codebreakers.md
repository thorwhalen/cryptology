---
title: "Python for codebreakers"
subtitle: "Just enough Python to hand the chores to a computer"
---

# Python for codebreakers

**By the end you'll be able to load a ciphertext into Python, cut it up, count it, shift it, and crack a Caesar cipher in one line, with a handful of tools you understand completely.**

Working with a pencil and squared paper? Then skip this chapter. Nothing in the guides depends on it except their **With Python** sections, so come back when you want a computer to do the chores.

This isn't a Python course. You'll meet only the bits of the language a codebreaker needs, each one at the moment a codebreaking job calls for it, and you'll build small tools you'll reuse in every guide. The app's Python lessons go to the same place by the slow road, building everything from scratch, one step at a time. This chapter is the fast road.

## Three ways to run it

Every line of Python in this book runs in any of three places.

- **In the app.** Each [Python lesson](https://apps.thorwhalen.com/cryptology/#/python) in the cryptology app has fiddles: boxes of code you can change and run right in the page, with nothing to install. They're the quickest way to try the plain Python in this chapter's first three sections.
- **In Google Colab**, a free notebook in your web browser. Each section of this book that uses Python has a Colab notebook with all its code, ready to run. A notebook's first cell is `%pip install cribs`, which fetches this book's package for you.
- **On your own computer**, with Python installed. Type `pip install cribs` once in a terminal. Mind the final s! A different package, called `crib`, has nothing to do with this book.

**cribs** is the package that goes with this book. Every tool the book builds is in it, so you can use them without typing them in. (In codebreaking, a crib is a word you guess is in the message. A crib sheet is what you keep beside you. The name does both jobs.) To use the package, start with the line `import cribs`.

Here's your first Python. A text goes in quotes. A number doesn't. A name on the left of `=` is a **variable**, a label you stick on a value so you can use it again. `print` shows values. Anything after a `#` is a **comment**: a note for people, which Python ignores.

```python
t = "WKH RZO IOLHV DW PLGQLJKW"   # a ciphertext, in quotes
key = 3                            # a whole number
print(t, key)                      # WKH RZO IOLHV DW PLGQLJKW 3
```

Got a ciphertext that runs over several lines? Put it between three quotes, `"""` at each end, and you can paste it exactly as it was printed. Numbers can be whole, like `3`, or decimal, like `0.066`.

The code in this book comes in two kinds of block. A **definition block** spells a tool out. It starts with any import lines it needs, then the tool itself, and it calls other tools by their bare names, like `chunks(t, 5)`. An **example block** uses the tools. It starts with `import cribs` and puts the package's name in front of each tool, like `cribs.chunks(t, 5)`, and under it you see what the computer printed. Paste either kind into a fresh notebook, after `%pip install cribs`, and it runs as it is. Blocks of plain Python, like the one above, show what they print in a comment.

**Try it:** put a short ciphertext of your own in a variable and print it.

> **In the app:** [Hold the ciphertext](https://apps.thorwhalen.com/cryptology/#/python/hold). **In Colab:** [this chapter's notebook](https://colab.research.google.com/github/thorwhalen/cryptology/blob/main/python/notebooks/book-00-python-for-codebreakers.ipynb).

## Pieces of a text

A codebreaker is forever looking at bits of a text: the first letter, the last five, every other letter. Python counts positions from 0 (yes, really), so in `t = "THEOWLFLIESATMIDNIGHT"`, `t[0]` is the first letter and `t[-1]` the last. `len(t)` is the length.

A **slice** takes a piece. `t[3:6]` runs from position 3 up to, but not including, 6. `t[0::3]` starts at 0 and takes every third letter. That's exactly what you need when a Vigenère key of length 3 shifts every third letter the same way (Guide 04), or when a transposition writes a text in rows of 3 (Guide 07). Give a slice a step of `-1` and it runs backwards. There goes the reversal cipher, in one line:

```python
t = "THGINDIMTASEILFLWOEHT"
print(t[::-1])               # THEOWLFLIESATMIDNIGHT
```

```python
t = "THEOWLFLIESATMIDNIGHT"
print(len(t), t[0], t[-1])   # 21 T T
print(t[3:6])                # OWL
print(t[0::3])               # TOFETDG
```

Text also has **methods**, tools that belong to it, written after a dot. `.upper()` gives capitals and `.lower()` small letters. (This book writes ciphertext in capitals and guesses in lower case.) `.replace(" ", "")` swaps every space for nothing. `+` glues two texts together, `*` repeats one, and `in` asks whether a crib appears in a text:

```python
note = "The owl flies at midnight"
print(note.upper().replace(" ", ""))   # THEOWLFLIESATMIDNIGHT
print("AB" + "CD", "#" * 5)            # ABCD #####
print("OWL" in "THEOWLFLIES")          # True
```

**Try it:** a word is hidden in every third letter of `"MQZIXVDKJNWPIRBGYGHFUTCL"`. Find it with one slice.

> **In the app:** [Clean it](https://apps.thorwhalen.com/cryptology/#/python/clean) and [Look at parts of it](https://apps.thorwhalen.com/cryptology/#/python/slice). **In Colab:** [this chapter's notebook](https://colab.research.google.com/github/thorwhalen/cryptology/blob/main/python/notebooks/book-00-python-for-codebreakers.ipynb).

## Many things in a row

Codebreaking means trying lots of things. Every key. Every width. Every word. Python keeps things in a row in a **list**, written in square brackets: `["THE", "OWL"]`. `.split()` cuts a text into a list of words, and `"".join(...)` glues a list back into one text, putting whatever is in the quotes between the pieces:

```python
words = "THE OWL FLIES AT MIDNIGHT".split()
print(words)              # ['THE', 'OWL', 'FLIES', 'AT', 'MIDNIGHT']
print("".join(words))     # THEOWLFLIESATMIDNIGHT
```

`range(3)` counts 0, 1, 2. `range(2, 8)` counts from 2 up to 7. To make a list of tries, you write a **comprehension**: what you want, `for` each thing, `if` it passes a test. It reads almost like English, and it's the kind of loop this book uses most:

```python
t = "THEOWLFLIESATMIDNIGHT"
words = "THE OWL FLIES AT MIDNIGHT".split()
print([t[i::3] for i in range(3)])  # ['TOFETDG', 'HWLSMNH', 'ELIAIIT']
long = [w for w in words if len(w) > 2 and w != "THE"]
print(long)                         # ['OWL', 'FLIES', 'MIDNIGHT']
```

Tests compare things. `==` means "is equal to" (a single `=` is for naming things), and `!=` means "is not equal to". `<`, `>`, `<=` and `>=` mean what they do in math. `and` needs both tests to pass. `or` needs just one.

When you want to *do* something to each thing, like print it, use a `for` statement. The lines it repeats are indented. `if` works the same way, and `+=` adds to whatever a variable already holds. A third number in `range` is the step, so `range(0, 21, 7)` counts 0, 7, 14:

```python
t = "THEOWLFLIESATMIDNIGHT"
for i in range(0, len(t), 7):
    print(t[i:i + 7])         # THEOWLF, then LIESATM, then IDNIGHT
vowels = ""
for ch in t:
    if ch in "AEIOU":
        vowels += ch
print(vowels)                 # EOIEAII
```

**Try it:** with a comprehension, list the words of `"THE OWL FLIES AT MIDNIGHT"` that contain an I.

> **In the app:** [Print it in a grid](https://apps.thorwhalen.com/cryptology/#/python/grid) and [Read a grid by columns](https://apps.thorwhalen.com/cryptology/#/python/columns). **In Colab:** [this chapter's notebook](https://colab.research.google.com/github/thorwhalen/cryptology/blob/main/python/notebooks/book-00-python-for-codebreakers.ipynb).

## Tools with names

You'll want that loop that printed rows of 7 again and again, with other texts and other widths. So give it a name. `def` makes a **function**, which is a tool with a name. The names in its brackets are its **arguments**, the things you hand it. The line in triple quotes under it is its docstring, a one-line note on what it does. `return` hands back the result.

<!-- cribs: chunks, grouped -->

`chunks` cuts a text into pieces of `n` letters with a comprehension, where `range(0, len(text), n)` gives the place each piece starts. `grouped` is built from `chunks`. It glues the pieces back together with spaces, the way ciphertexts are printed in blocks of five. The whole book works like this: each tool is a line or two, made from tools you already have. In `n=5`, the 5 is a **default**. Say nothing and you get fives. To ask for something else, name the argument when you call it: `grouped(t, n=7)`.

Three more tools for looking at a text:

<!-- cribs: show_grid, columns, ngrams -->

`show_grid` prints instead of returning. It writes the text in rows with a space between the letters, the way you would on squared paper. `columns` gives the columns of that grid. Column 0 is every `n`-th letter starting from position 0, column 1 is every `n`-th letter starting from 1, and so on. Splitting a Vigenère text into columns (Guide 04) and reading a transposition down its columns (Guide 07) are both this one line. `ngrams` slides a window of `n` letters along the text, one step at a time. You'll want pairs for Guide 05 and groups of four for Guide 08.

Definition blocks bring in only the tools they need, by name, with `from cribs import chunks`. After that, `chunks` works on its own. Example blocks bring in the whole package with `import cribs` and write `cribs.chunks`, so you can always see where a tool came from:

```python
import cribs
t = "THEOWLFLIESATMIDNIGHT"
print(cribs.grouped(t))
print(cribs.grouped(t, n=7))
cribs.show_grid(t, 7)
print(cribs.columns(t, 7))
```

Now look at the grid and the columns side by side. The columns are just the grid, read downwards.

**Try it:** write a function `reverse(text)` that returns its text backwards, with the slice from *Pieces of a text*, and use it on `"THGINDIMTASEILFLWOEHT"`.

> **In the app:** [Keep a tool](https://apps.thorwhalen.com/cryptology/#/python/functions). **In Colab:** [this chapter's notebook](https://colab.research.google.com/github/thorwhalen/cryptology/blob/main/python/notebooks/book-00-python-for-codebreakers.ipynb), and the [strings workbook](https://colab.research.google.com/github/thorwhalen/cryptology/blob/main/python/notebooks/strings.ipynb).

## Conveyor belts: iterables and iterators

Anything you can walk through with `for`, one item at a time, is an **iterable**. A text is one (letter by letter), and so are a list and a `range`. They come in two kinds. A list is like a shelf. Everything is on it at once, and you can look as often as you like. An **iterator** is like a conveyor belt. It hands you the next item only when you ask, and once an item has gone by, it's gone. Write a comprehension in round brackets instead of square ones and you get a belt. `list(...)` empties a belt onto a shelf, so you can see what was on it:

```python
belt = (ch for ch in "OWL")
print(list(belt))     # ['O', 'W', 'L']
print(list(belt))     # []  the belt is empty now
```

`iter(...)` puts any iterable on a belt, and `next(...)` asks the belt for one more item. A `for` loop does exactly that, over and over, until the belt is empty:

```python
belt = iter("OWL")
print(next(belt), next(belt))   # O W
print(list(belt))               # ['L']  only what was left
```

Why bother with belts? A belt never has to hold everything at once. And the tools that add up, glue or compare (`sum`, `"".join`, `max`) will take any iterable, so you can feed a belt straight into them. You'll see that in almost every tool from here on.

Python has a few ready-made belt makers that do codebreaking chores. `zip` pairs up two iterables, like the teeth of a zipper, and stops when the shorter one runs out. `cycle`, from the standard library's `itertools` module, is an endless belt that repeats its input forever. Forever sounds like trouble. But `zip` stops at the end of the message, so `zip(message, cycle(key))` writes a repeating key under a message. That's the whole set-up of the Vigenère cipher (Guide 04). You can split each pair into two names as it arrives: `for ch, k in ...` gives the letter and its key letter.

```python
from itertools import cycle
print(list(zip("OWL", "ABC")))  # [('O', 'A'), ('W', 'B'), ('L', 'C')]
pairs = zip("ATTACKATDAWN", cycle("KEY"))
print("".join(k for ch, k in pairs))  # KEYKEYKEYKEY
```

`filter` keeps the items that pass a test. `map` applies a function to every item. `enumerate` numbers the items, which you need when you want to say *where* a crib fits (Guide 06). Look closely at `filter(str.isalpha, ...)`. The test `str.isalpha` (is it a letter?) has no brackets after it. That's because you aren't calling it yourself. You're handing it to `filter`, as a value, for `filter` to call.

```python
print("".join(filter(str.isalpha, "Owl, 9 pm!")))   # Owlpm
print(list(map(len, ["THE", "OWL", "FLIES"])))     # [3, 3, 5]
print(list(enumerate("OWL")))    # [(0, 'O'), (1, 'W'), (2, 'L')]
```

And that gives you the tool every codebreaker reaches for first, the one that cleans up a ciphertext:

<!-- cribs: letters -->

It turns the text into capitals, `filter` keeps only the letters, and `join` glues the belt of letters back into one text. Clean a text once with `letters`, because every tool after this one expects capitals from A to Z and nothing else.

```python
import cribs
print(cribs.letters("The owl flies at midnight!"))
```

**Try it:** with `enumerate` and a comprehension, list the positions of every E in `"THEOWLFLIESATMIDNIGHT"`.

> **In the app:** [Read a grid by columns](https://apps.thorwhalen.com/cryptology/#/python/columns), [Keep a tool](https://apps.thorwhalen.com/cryptology/#/python/functions) and [Three imports worth knowing](https://apps.thorwhalen.com/cryptology/#/python/bonus). **In Colab:** [this chapter's notebook](https://colab.research.google.com/github/thorwhalen/cryptology/blob/main/python/notebooks/book-00-python-for-codebreakers.ipynb).

## Letters as numbers

How does a computer shift a letter three places? It can't, until the letters are numbers. So A is 0, B is 1, and so on up to Z, which is 25. Python does arithmetic with `+`, `-`, `*` and `/`, plus three more you'll need. `//` divides and drops the remainder, `%` gives only the remainder, and `**` means "to the power of".

```python
print(7 + 3, 7 - 3, 7 * 3, 7 / 2)   # 10 4 21 3.5
print(7 // 2, 7 % 2, 2 ** 5)        # 3 1 32
print((25 + 3) % 26, -1 % 26)       # 2 25
```

The last line is the one that matters. `%` with 26 is a clock with 26 hours. Count three on from 25 (Z) and you go round to 2 (C). Count one back from 0 (A) and you land on 25 (Z). Guide 03 calls this clock arithmetic, and writes it "mod 26".

<!-- cribs: ALPHABET, to_number, to_letter -->

`ALPHABET` is written in capitals because it's a **constant**, a value that never changes. `.index` finds where a letter sits in it. `to_letter` goes the other way, and `% 26` makes the clock wrap round, so `to_letter(29)` is D. With those two, a Caesar cipher takes just two more lines:

<!-- cribs: shift, caesar -->

`shift` turns a letter into a number, adds `k`, and turns it back into a letter. `caesar` sends every letter of the text through `shift`, on a belt, straight into `join`. A positive `k` encrypts. Make the same `k` negative and it decrypts.

```python
import cribs
print(cribs.to_number("D"), cribs.to_letter(29), cribs.shift("Y", 3))
print(cribs.caesar("THEOWLFLIES", 3))
print(cribs.caesar("WKHRZOIOLHV", -3))
```

**Try it:** encrypt your name with key 13, then encrypt the result with key 13 again. Why do you get your name back?

> **In the app:** [Letters as numbers](https://apps.thorwhalen.com/cryptology/#/python/numbers). **In Colab:** [this chapter's notebook](https://colab.research.google.com/github/thorwhalen/cryptology/blob/main/python/notebooks/book-00-python-for-codebreakers.ipynb), and the [functions workbook](https://colab.research.google.com/github/thorwhalen/cryptology/blob/main/python/notebooks/def-and-lambda.ipynb).

## Counting

Counting letters is the oldest move in codebreaking (Guide 02). To count, you need somewhere to write "E: 10, T: 6", and Python's place for that is a **dictionary**. Like the book kind, it has entries you look up by a word (called a key) to find what goes with it (called its value). A substitution key makes a natural dictionary: each cipher letter, and the letter you guess it stands for.

```python
guess = {"W": "t", "K": "h", "H": "e"}
print(guess["W"], guess.get("Q", "?"))   # t ?
print(list(guess.items()))   # [('W', 't'), ('K', 'h'), ('H', 'e')]
```

`guess["W"]` looks up W. Looking up a key that isn't there is an error, so `.get("Q", "?")` says what to give back instead. `.items()` hands out the pairs, and `.values()` just the values.

You could count letters into a dictionary yourself, one by one, and the counter workbook shows how. But the standard library's `collections` module has a **Counter** that does it in one step. It's a dictionary of counts that gives 0 for a letter that never appears, and `.most_common(n)` hands back the top `n`:

```python
import cribs
from collections import Counter
t = cribs.letters("Meet me at the gate when the bell rings at seven")
counts = Counter(t)
print(counts.most_common(4))
print(counts["E"], counts["Z"], sum(counts.values()), len(t))
for letter, n in counts.most_common(4):
    print(letter, "#" * n)
```

`sum` adds up anything you can walk through. Here it adds the counts, which come to the length of the text. The last two lines draw a bar chart, one row of `#` per letter. One more trick. A test that comes out true counts as 1, and a false one as 0, so `sum` can count what passes a test. `round` keeps a number readable:

```python
import cribs
t = cribs.letters("Meet me at the gate when the bell rings at seven")
print(sum(ch == "E" for ch in t))
print(round(sum(ch == "E" for ch in t) / len(t), 2))
```

The second line is the share of the text that's E. In English that's about 0.13. This sentence was picked for being full of E's, so it has rather more.

**Try it:** count the letters of a paragraph copied from any book, and check whether E, T and A come out near the top.

> **In the app:** [Count letters](https://apps.thorwhalen.com/cryptology/#/python/count) and [Rank them](https://apps.thorwhalen.com/cryptology/#/python/rank). **In Colab:** [this chapter's notebook](https://colab.research.google.com/github/thorwhalen/cryptology/blob/main/python/notebooks/book-00-python-for-codebreakers.ipynb), and the [counter workbook](https://colab.research.google.com/github/thorwhalen/cryptology/blob/main/python/notebooks/counter.ipynb).

## The best of many: your first codebreak

`max` picks the biggest item, `min` the smallest, and `sorted` puts them all in order. Each one takes a `key=`, a function that says *what* to compare. With `key=len`, the longest word wins. `reverse=True` sorts from the top down.

```python
words = ["OWL", "MIDNIGHT", "AT", "FLIES"]
print(max(words, key=len), min(words, key=len))   # MIDNIGHT AT
by_length = sorted(words, key=len, reverse=True)
print(by_length)        # ['MIDNIGHT', 'FLIES', 'OWL', 'AT']
print(max(words, key=lambda w: w.count("I")))     # MIDNIGHT
```

The last line uses a **lambda**, a tiny function with no name, written right where it's needed. `lambda w: w.count("I")` means "given a word `w`, give back how many I's it has". `.count` counts how often one text appears in another.

Time to put it together. A Caesar cipher has only 26 keys. For each one, decrypt and count the E's. English is full of them, so the right key should give the most. That's a crude **score**, and trying all 26 keys is a **search**. Here's a ciphertext made with `cribs.caesar` and a key we won't tell you:

```python
import cribs
t = "XPPEXPLEESPRLEPHSPYESPMPWWCTYRDLEDPGPY"
best = max(range(26), key=lambda k: cribs.caesar(t, -k).count("E"))
print(best, cribs.caesar(t, -best))
```

The line that starts `best =` is the whole codebreak. One line, one Caesar cipher, cracked. A score can be fooled, though, by a short text or one with few E's. So look at the runners-up too, and do the judging yourself. Does it read as English?

```python
import cribs
t = "XPPEXPLEESPRLEPHSPYESPMPWWCTYRDLEDPGPY"
ranked = sorted(range(26), reverse=True,
                key=lambda k: cribs.caesar(t, -k).count("E"))
print(ranked[:3])
```

Every computer attack in this book has these same two parts. Guide 02 builds a much better score than counting E's, called chi-squared. Guide 08 builds a much better search than trying every key, called hill climbing, for ciphers with more keys than any computer could try one by one. The parts get better. The recipe stays the same: **a score plus a search is a codebreaker.**

**Try it:** make a ciphertext of your own with `cribs.caesar`, crack it with the one line above, then find a short sentence the E count gets wrong.

> **In the app:** [Rank them](https://apps.thorwhalen.com/cryptology/#/python/rank). **In Colab:** [this chapter's notebook](https://colab.research.google.com/github/thorwhalen/cryptology/blob/main/python/notebooks/book-00-python-for-codebreakers.ipynb).

## Words to know

- **Iterable**: anything you can walk through one item at a time with `for`: a text, a list, a `range`, a belt.
- **Iterator**: a conveyor belt; it hands out the next item only when asked, and each item only once.
- **Function**: a named tool, made with `def`, that takes arguments and returns a result.
- **Argument**: a value you hand to a function, inside its brackets.
- **Comprehension**: a list (or a belt) written as "this, for each thing, if it passes a test": `[w for w in words if len(w) > 2]`.
- **Dictionary**: a table of keys and their values, such as each letter and its count.
- **Lambda**: a tiny function with no name, written where it is needed: `lambda w: w.count("E")`.
