---
title: "Python for codebreakers"
subtitle: "Just enough Python to hand the chores to a computer"
---

# Python for codebreakers

**By the end you can hold a ciphertext in Python, cut it up, count it, shift it, and crack a Caesar cipher in one line, using a handful of tools you understand completely.**

If you are working with a pencil and squared paper, skip this chapter: nothing in the guides depends on it except their **With Python** sections. Come back when you want a computer to do the chores. This is not a course in Python. It teaches the few pieces of the language a codebreaker needs, each one when a codebreaking job calls for it, and it builds small tools you will reuse in every guide. The app's Python lessons are the slow road to the same place: they build everything from scratch, one step at a time. This chapter is the fast road.

## Three ways to run it

You can run every line of this book in one of three places.

- **In the app.** Each [Python lesson](https://apps.thorwhalen.com/cryptology/#/python) in the cryptology app has fiddles: boxes of code you can change and run right in the page, with nothing to install. They are the quickest way to try the plain Python of this chapter's first three sections.
- **In Google Colab**, a free notebook in your web browser. Each section of this book that uses Python has a Colab notebook with all its code, ready to run. A notebook's first cell is `%pip install cribs`, which fetches this book's package for you.
- **On your own computer**, with Python installed. Type `pip install cribs` once in a terminal. Mind the final s: a different package, called `crib`, has nothing to do with this book.

**cribs** is the package that goes with this book. Every tool the book builds is in it, so you can use the tools without typing them in. A crib, in codebreaking, is a word you guess is in the message; a crib sheet is what you keep beside you. To use the package, start with the line `import cribs`.

Here is your first Python. A text goes in quotes. A number does not. A name on the left of `=` is a **variable**: a label you stick on a value, so you can use it again. `print` shows values. Anything after a `#` is a **comment**, a note for people that Python ignores.

```python
t = "WKH RZO IOLHV DW PLGQLJKW"   # a ciphertext, in quotes
key = 3                            # a whole number
print(t, key)                      # WKH RZO IOLHV DW PLGQLJKW 3
```

A ciphertext that runs over several lines goes between three quotes, `"""` at each end, so you can paste it exactly as it was printed. Numbers can be whole, like `3`, or decimal, like `0.066`.

The code in this book comes in two kinds of block. A **definition block** spells a tool out: it starts with the import lines it needs, if any, then the tool itself, and it uses other tools by their bare names, like `chunks(t, 5)`. An **example block** uses the tools: it starts with `import cribs` and puts the package's name in front of each tool, like `cribs.chunks(t, 5)`. Under an example block you see what the computer printed. Paste either kind into a fresh notebook, after `%pip install cribs`, and it runs as it is. Blocks of plain Python, like the one above, show what they print in a comment.

**Try it:** put a short ciphertext of your own in a variable and print it.

> **In the app:** [Hold the ciphertext](https://apps.thorwhalen.com/cryptology/#/python/hold). **In Colab:** [this chapter's notebook](https://colab.research.google.com/github/thorwhalen/cryptology/blob/main/python/notebooks/book-00-python-for-codebreakers.ipynb).

## Pieces of a text

A codebreaker is forever looking at parts of a text: the first letter, the last five, every other letter. Python counts positions from 0, so in `t = "THEOWLFLIESATMIDNIGHT"`, `t[0]` is the first letter and `t[-1]` the last. `len(t)` is the length.

A **slice** takes a piece. `t[3:6]` runs from position 3 up to, but not including, 6. `t[0::3]` starts at 0 and takes every third letter: exactly what you need when a Vigenère key of length 3 shifts every third letter the same way (Guide 04) or a transposition writes a text in rows of 3 (Guide 07). With a step of `-1`, a slice runs backwards, which breaks the reversal cipher in one line:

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

Text also has **methods**: tools that belong to it, written after a dot. `.upper()` gives capitals and `.lower()` small letters (this book writes ciphertext in capitals and guesses in lower case). `.replace(" ", "")` swaps every space for nothing. `+` glues two texts together, `*` repeats one, and `in` asks whether a crib appears in a text:

```python
note = "The owl flies at midnight"
print(note.upper().replace(" ", ""))   # THEOWLFLIESATMIDNIGHT
print("AB" + "CD", "#" * 5)            # ABCD #####
print("OWL" in "THEOWLFLIES")          # True
```

**Try it:** a word is hidden in every third letter of `"MQZIXVDKJNWPIRBGYGHFUTCL"`. Find it with one slice.

> **In the app:** [Clean it](https://apps.thorwhalen.com/cryptology/#/python/clean) and [Look at parts of it](https://apps.thorwhalen.com/cryptology/#/python/slice). **In Colab:** [this chapter's notebook](https://colab.research.google.com/github/thorwhalen/cryptology/blob/main/python/notebooks/book-00-python-for-codebreakers.ipynb).

## Many things in a row

Codebreaking means trying many things: every key, every width, every word. Python keeps many things in a row in a **list**, written in square brackets: `["THE", "OWL"]`. `.split()` cuts a text into a list of words, and `"".join(...)` glues a list back into one text, with whatever is in the quotes between the pieces:

```python
words = "THE OWL FLIES AT MIDNIGHT".split()
print(words)              # ['THE', 'OWL', 'FLIES', 'AT', 'MIDNIGHT']
print("".join(words))     # THEOWLFLIESATMIDNIGHT
```

`range(3)` counts 0, 1, 2. `range(2, 8)` counts from 2 up to 7. To make a list of tries, you write a **comprehension**: a list of what you want, `for` each thing, `if` it passes a test. It reads almost like English, and it is the one way of looping this book uses most:

```python
t = "THEOWLFLIESATMIDNIGHT"
words = "THE OWL FLIES AT MIDNIGHT".split()
print([t[i::3] for i in range(3)])  # ['TOFETDG', 'HWLSMNH', 'ELIAIIT']
long = [w for w in words if len(w) > 2 and w != "THE"]
print(long)                         # ['OWL', 'FLIES', 'MIDNIGHT']
```

Tests compare: `==` means "is equal to" (one `=` is for naming things), `!=` "is not equal to", and `<`, `>`, `<=`, `>=` mean what they do in math. `and` needs both tests to pass, `or` needs one of them.

When you want to *do* something for each thing, such as print it, use the `for` statement. The lines it repeats are indented. `if` works the same way, and `+=` adds to what a variable already holds. A third number in `range` is the step, so `range(0, 21, 7)` counts 0, 7, 14:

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

The loop that printed rows of 7 is something you will want again and again, with other texts and other widths. So give it a name. `def` makes a **function**: a named tool. The names in its brackets are its **arguments**, the things you hand it. The line in triple quotes under it is its docstring, a one-line note on what it does. `return` hands back the result.

<!-- cribs: chunks, grouped -->

`chunks` cuts a text into pieces of `n` letters with a comprehension: `range(0, len(text), n)` gives the place where each piece starts. `grouped` is built from `chunks`: it glues the pieces back together with spaces, the way ciphertexts are printed in blocks of five. That is how the whole book works: each tool is a line or two, built from tools you already have. In `n=5`, the 5 is a **default**: if you say nothing, you get fives. To ask for something else, name the argument when you call it, `grouped(t, n=7)`.

Three more tools for looking at a text:

<!-- cribs: show_grid, columns, ngrams -->

`show_grid` prints instead of returning: it writes the text in rows, a space between the letters, as you would on squared paper. `columns` gives the columns of that grid: column 0 is every `n`-th letter starting from position 0, column 1 every `n`-th letter starting from 1, and so on. Splitting a Vigenère text into columns (Guide 04) and reading a transposition down its columns (Guide 07) are both this one line. `ngrams` slides a window of `n` letters along the text, one step at a time: pairs for Guide 05, groups of four for Guide 08.

Definition blocks bring in only the tools they need, by name, with `from cribs import chunks`; then `chunks` works on its own. Example blocks bring in the whole package with `import cribs`, and write `cribs.chunks`, so you always see where a tool came from:

```python
import cribs
t = "THEOWLFLIESATMIDNIGHT"
print(cribs.grouped(t))
print(cribs.grouped(t, n=7))
cribs.show_grid(t, 7)
print(cribs.columns(t, 7))
```

Look at the grid and the columns together: the columns are the grid read downwards.

**Try it:** write a function `reverse(text)` that returns its text backwards, with the slice from *Pieces of a text*, and use it on `"THGINDIMTASEILFLWOEHT"`.

> **In the app:** [Keep a tool](https://apps.thorwhalen.com/cryptology/#/python/functions). **In Colab:** [this chapter's notebook](https://colab.research.google.com/github/thorwhalen/cryptology/blob/main/python/notebooks/book-00-python-for-codebreakers.ipynb), and the [strings workbook](https://colab.research.google.com/github/thorwhalen/cryptology/blob/main/python/notebooks/strings.ipynb).

## Conveyor belts: iterables and iterators

Anything you can walk through, one item at a time, with `for` is an **iterable**: a text (letter by letter), a list, a `range`. There are two kinds. A list is like a shelf: everything is on it at once, and you can look at it as often as you like. An **iterator** is like a conveyor belt: it hands you the next item only when you ask for it, and once an item has gone by, it is gone. A comprehension in round brackets instead of square ones makes a belt. `list(...)` empties a belt onto a shelf, so you can see what was on it:

```python
belt = (ch for ch in "OWL")
print(list(belt))     # ['O', 'W', 'L']
print(list(belt))     # []  the belt is empty now
```

`iter(...)` puts any iterable on a belt, and `next(...)` asks the belt for one more item. A `for` loop does exactly that for you, again and again, until the belt is empty:

```python
belt = iter("OWL")
print(next(belt), next(belt))   # O W
print(list(belt))               # ['L']  only what was left
```

Why bother with belts? Because a belt never needs to hold everything at once, and the tools that add up, glue or compare (`sum`, `"".join`, `max`) take any iterable. So you can feed a belt straight into them, and you will see that in almost every tool from now on.

Python has a few ready-made belt makers that do a codebreaker's chores. `zip` pairs up two iterables, like the teeth of a zip, and stops when the shorter one runs out. `cycle`, from the standard library's `itertools` module, is an endless belt that repeats its input forever. That sounds dangerous, but `zip` stops at the end of the message, so `zip(message, cycle(key))` writes a repeating key under a message, which is the whole of the Vigenère cipher's set-up (Guide 04). Each pair can be split into two names as it arrives: `for ch, k in ...` gives the letter and its key letter.

```python
from itertools import cycle
print(list(zip("OWL", "ABC")))  # [('O', 'A'), ('W', 'B'), ('L', 'C')]
pairs = zip("ATTACKATDAWN", cycle("KEY"))
print("".join(k for ch, k in pairs))  # KEYKEYKEYKEY
```

`filter` keeps the items that pass a test, `map` applies a function to every item, and `enumerate` numbers the items, which you need to say *where* a crib fits (Guide 06). In `filter(str.isalpha, ...)`, the test `str.isalpha` (is it a letter?) has no brackets after it: you are not using it, you are handing it to `filter` to use, as a value.

```python
print("".join(filter(str.isalpha, "Owl, 9 pm!")))   # Owlpm
print(list(map(len, ["THE", "OWL", "FLIES"])))     # [3, 3, 5]
print(list(enumerate("OWL")))    # [(0, 'O'), (1, 'W'), (2, 'L')]
```

That gives the tool every codebreaker uses first, to clean a ciphertext:

<!-- cribs: letters -->

It makes the text capitals, `filter` keeps only the letters, and `join` glues the belt of letters back into one text. Clean a text once with `letters`. Every tool after this one expects capitals from A to Z and nothing else.

```python
import cribs
print(cribs.letters("The owl flies at midnight!"))
```

**Try it:** with `enumerate` and a comprehension, list the positions of every E in `"THEOWLFLIESATMIDNIGHT"`.

> **In the app:** [Read a grid by columns](https://apps.thorwhalen.com/cryptology/#/python/columns), [Keep a tool](https://apps.thorwhalen.com/cryptology/#/python/functions) and [Three imports worth knowing](https://apps.thorwhalen.com/cryptology/#/python/bonus). **In Colab:** [this chapter's notebook](https://colab.research.google.com/github/thorwhalen/cryptology/blob/main/python/notebooks/book-00-python-for-codebreakers.ipynb).

## Letters as numbers

To shift a letter three places, the computer needs letters to be numbers: A is 0, B is 1, and so on up to Z, which is 25. Python does arithmetic with `+`, `-`, `*` and `/`, and has three more you will need: `//` divides and drops the remainder, `%` gives only the remainder, and `**` is "to the power of".

```python
print(7 + 3, 7 - 3, 7 * 3, 7 / 2)   # 10 4 21 3.5
print(7 // 2, 7 % 2, 2 ** 5)        # 3 1 32
print((25 + 3) % 26, -1 % 26)       # 2 25
```

The last line is the important one. `%` with 26 is a clock with 26 hours: count three on from 25 (Z) and you go round to 2 (C); count one back from 0 (A) and you land on 25 (Z). Guide 03 calls this clock arithmetic, and writes it "mod 26".

<!-- cribs: ALPHABET, to_number, to_letter -->

`ALPHABET` is written in capitals because it is a **constant**: a value that never changes. `.index` finds where a letter sits in it. `to_letter` goes the other way, and `% 26` makes the clock wrap round, so `to_letter(29)` is D. With those two, a Caesar cipher takes two more lines:

<!-- cribs: shift, caesar -->

`shift` turns a letter into a number, adds `k`, and turns it back into a letter. `caesar` sends every letter of the text through `shift`, on a belt, straight into `join`. A positive `k` encrypts; the same `k` made negative decrypts.

```python
import cribs
print(cribs.to_number("D"), cribs.to_letter(29), cribs.shift("Y", 3))
print(cribs.caesar("THEOWLFLIES", 3))
print(cribs.caesar("WKHRZOIOLHV", -3))
```

**Try it:** encrypt your name with key 13, then encrypt the result with key 13 again. Why do you get your name back?

> **In the app:** [Letters as numbers](https://apps.thorwhalen.com/cryptology/#/python/numbers). **In Colab:** [this chapter's notebook](https://colab.research.google.com/github/thorwhalen/cryptology/blob/main/python/notebooks/book-00-python-for-codebreakers.ipynb), and the [functions workbook](https://colab.research.google.com/github/thorwhalen/cryptology/blob/main/python/notebooks/def-and-lambda.ipynb).

## Counting

Counting letters is the oldest move in codebreaking (Guide 02). To count, you need somewhere to write "E: 10, T: 6", and Python's place for that is a **dictionary**. Like a real dictionary, it has entries you look up by a word, called a key, to find what goes with it, called its value. A substitution key is a natural dictionary: each cipher letter, and the letter you guess it stands for.

```python
guess = {"W": "t", "K": "h", "H": "e"}
print(guess["W"], guess.get("Q", "?"))   # t ?
print(list(guess.items()))   # [('W', 't'), ('K', 'h'), ('H', 'e')]
```

`guess["W"]` looks up W. Looking up a key that is not there is an error, so `.get("Q", "?")` says what to give back instead. `.items()` hands out the pairs, and `.values()` just the values.

You could count letters into a dictionary yourself, one by one, and the counter workbook shows how. But the standard library's `collections` module has a **Counter** that does it in one step. It is a dictionary of counts, it gives 0 for a letter that never appears, and `.most_common(n)` hands back the top `n`:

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

`sum` adds up anything you can walk through, here the counts, which come to the length of the text. The last two lines draw a bar chart, one row of `#` per letter. One more trick: a test that comes out true counts as 1 and a false one as 0, so `sum` can count what passes a test. `round` keeps a number readable:

```python
import cribs
t = cribs.letters("Meet me at the gate when the bell rings at seven")
print(sum(ch == "E" for ch in t))
print(round(sum(ch == "E" for ch in t) / len(t), 2))
```

The second line is the share of the text that is E. English is about 0.13; this sentence, chosen to be full of E, has rather more.

**Try it:** count the letters of a paragraph copied from any book, and check whether E, T and A come out near the top.

> **In the app:** [Count letters](https://apps.thorwhalen.com/cryptology/#/python/count) and [Rank them](https://apps.thorwhalen.com/cryptology/#/python/rank). **In Colab:** [this chapter's notebook](https://colab.research.google.com/github/thorwhalen/cryptology/blob/main/python/notebooks/book-00-python-for-codebreakers.ipynb), and the [counter workbook](https://colab.research.google.com/github/thorwhalen/cryptology/blob/main/python/notebooks/counter.ipynb).

## The best of many: your first codebreak

`max` picks the biggest item, `min` the smallest, and `sorted` puts them all in order. Each takes a `key=`: a function that says *what* to compare. With `key=len`, the longest word wins. `reverse=True` sorts from the top down.

```python
words = ["OWL", "MIDNIGHT", "AT", "FLIES"]
print(max(words, key=len), min(words, key=len))   # MIDNIGHT AT
by_length = sorted(words, key=len, reverse=True)
print(by_length)        # ['MIDNIGHT', 'FLIES', 'OWL', 'AT']
print(max(words, key=lambda w: w.count("I")))     # MIDNIGHT
```

The last line uses a **lambda**: a tiny function with no name, written right where it is needed. `lambda w: w.count("I")` means "given a word `w`, give back how many I's it has". `.count` counts how often one text appears in another.

Now put it together. A Caesar cipher has only 26 keys. For each one, decrypt and count the E's: English is full of them, so the right key should give the most. That is a crude **score**, and trying all 26 keys is a **search**. Here is a ciphertext made with `cribs.caesar` and a key we will not tell you:

```python
import cribs
t = "XPPEXPLEESPRLEPHSPYESPMPWWCTYRDLEDPGPY"
best = max(range(26), key=lambda k: cribs.caesar(t, -k).count("E"))
print(best, cribs.caesar(t, -best))
```

The line that starts `best =` is the whole codebreak: a Caesar cipher cracked in one line. A score can be fooled, though, by a short text or one with few E's, so look at the runners-up too, and keep the judging for yourself: does it read as English?

```python
import cribs
t = "XPPEXPLEESPRLEPHSPYESPMPWWCTYRDLEDPGPY"
ranked = sorted(range(26), reverse=True,
                key=lambda k: cribs.caesar(t, -k).count("E"))
print(ranked[:3])
```

Every computer attack in this book has the same two parts. Guide 02 makes the score much better than counting E's, with chi-squared; Guide 08 makes the search much better than trying every key, with hill climbing, for ciphers with more keys than any computer could try one by one. But the idea never changes: **a score plus a search is a codebreaker.**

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
