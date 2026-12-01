---
title: "Guide 07: Transposition detective work"
subtitle: "All the right letters, in all the wrong places"
---

**By the end you can tell, just from counting letters, whether a message has been scrambled or disguised, and you can unscramble the common scrambles by hand: reversal, rail fence, columnar and block transposition.**

## The big idea

Shuffle the letters of LISTEN and you can get SILENT. Same six letters, each in a new spot. That's a transposition, and it's one of the two basic ways to hide a message.

A **substitution** cipher swaps each letter for a different one but leaves it where it was. A **transposition** cipher keeps every letter exactly as it is and moves it somewhere else. The whole message becomes one big anagram, made by following a rule.

That leaves a fingerprint. Count the letters of a transposition and you get ordinary English counts: lots of E and T, hardly any Z or Q. Letter by letter, the ciphertext looks English. Word by word, it's gibberish.

![Letter counts of a 274-letter ciphertext made by transposition follow the normal English line closely (E and T tall, J, Q, X and Z tiny), while the same message made by substitution has its bars shuffled: C, S and U tall, E and T almost empty.](figures/07-frequencies.png)

Once you know it's a transposition, you're a detective. Somebody moved these letters by a **rule**. Work out the rule, run it backward, and the message falls out.

## Which ciphers it breaks

| Cipher | Do these methods help? | How |
|---|---|---|
| Reversal | Yes | Read it backward. |
| Rail fence | Yes | Try 2, 3, 4... rails; work out how many letters sit on each rail. |
| Columnar transposition | Yes | Try widths that divide the length; cut into columns; slide them until rows read. |
| Block (permutation) transposition | Yes | Same grid, but cut into rows instead of columns. |
| Double transposition | Partly | Much harder: a computer search is usually needed. |
| Substitution, Caesar, affine | No | The letter counts give them away as *not* transpositions (Guide 02, Frequency analysis). |
| Vigenère, Playfair, Hill | No | Their letter counts are flatter than English (Guide 04 and Guide 09). |
| A substitution and a transposition together | Partly | Counts look like a substitution; solve that part with a computer search (Guide 08). |

## Why it works

### Spotting a transposition

A transposition only moves letters around. So anything you measure by **counting** single letters comes out just as it would for English. That gives you four tells.

1. **The letter counts match English.** E is the most common, then T, A, O, I, N, S, H, R. J, Q, X and Z are rare or missing.
2. **About 40 percent of the letters are vowels** (A, E, I, O, U), as in English.
3. **The index of coincidence** (the chance that two letters picked at random from the text are the same) is about 0.067, the value for English. (Guide 04 explains it. A substitution keeps this number too, but a Vigenère cipher pushes it down toward 0.038.)
4. **But nothing reads.** No THE, no AND, no words at all. Or sometimes it reads backward.

Here's a neat extra clue. In English, Q is almost always followed by U. A transposition can pull them apart, but it can't delete the U. So if the ciphertext has three Qs, it'll have at least three Us.

### The family of scrambles

**Reversal.** The simplest of all: write the message backward. `THGINOTSELDNACEROMDNES` is "send more candles tonight" backward. You'll spot it when THE turns up as EHT, or a word ending like ING turns up as GNI.

**Rail fence.** Write the message in a zigzag across a few horizontal lines (the **rails**), then read each rail from left to right.

![The plaintext THEOWLFLIESATMIDNIGHT written in a zigzag over three rails, colored by rail, and read off rail by rail to give TWITNT, HOLLEAMDIH and EFSIG.](figures/07-rail-fence.png)

The key is only the number of rails, so there's just a handful to try. The fiddly part of undoing it is knowing how many letters landed on each rail. With 3 rails the zigzag repeats every 4 letters (down, down, up, up). Of our 21 letters, positions 1, 5, 9, 13, 17 and 21 sit on rail 1. That's 6 letters. Positions 3, 7, 11, 15 and 19 sit on rail 3, which makes 5. The other 10 are on rail 2. So cut the ciphertext `TWITNTHOLLEAMDIHEFSIG` into pieces of 6, 10 and 5 letters: `TWITNT`, `HOLLEAMDIH`, `EFSIG`. Put them back on their rails and read the zigzag.

**Columnar transposition.** Pick a keyword, say TIGER. Write the message in rows under it, one letter per keyword letter, so five to a row. Number the keyword's letters in alphabetical order (E is 1, G is 2, I is 3, R is 4, T is 5). Then read down each column, in that number order.

![The message MEETTHEQUEEN... written in rows of five under the keyword TIGER, with column order 5 3 2 1 4; the columns are read in the order 1 to 5 to make the ciphertext TUTRANGA EQABEONM EENEGOIE TETITBTP MHEHDNRH.](figures/07-columnar-grid.png)

**Block transposition** (also called a **permutation cipher**). Cut the message into blocks, say of 4 letters, and shuffle the letters inside every block the same way. With the shuffle "2nd, 4th, 1st, 3rd", `LOOK UNDE RTHE BIGS TONE` becomes `OKLO NEUD TERH ISBG OETN`. Look closely and it's the columnar grid in disguise. Write the message in rows of 4, and the shuffle moves whole columns. The only difference is that you read the result row by row instead of column by column.

> **In the app:** The family tree shows the [transposition](https://apps.thorwhalen.com/cryptology/#/tree/transposition) family: [rail fence](https://apps.thorwhalen.com/cryptology/#/tree/railfence), [columnar](https://apps.thorwhalen.com/cryptology/#/tree/columnar), [block](https://apps.thorwhalen.com/cryptology/#/tree/block) and [reversal](https://apps.thorwhalen.com/cryptology/#/tree/reversal).

## The grown-up version

### Width from factors

For a columnar or block transposition, the number of columns is called the **width** (or **period**). Suppose the sender filled the grid completely, maybe adding filler letters such as X at the end. Then the width times the number of rows equals the length of the message. So the width has to be a **factor** (or **divisor**) of the length, a number that divides it with nothing left over.

![A 40-letter message can fill grids that are 2, 4, 5, 8 or 10 letters wide (2 by 20, 4 by 10, 5 by 8, 8 by 5, 10 by 4), because those are the factors of 40; the 5-wide grid is highlighted.](figures/07-factors.png)

Write the length $n$ as a product of primes: $40 = 2 \times 2 \times 2 \times 5$. Every factor is built from some of those primes, which gives 2, 4, 5, 8, 10 and 20. A width of 1 or 40 wouldn't scramble anything, and 20 would leave just two rows. So in practice you try 4, 5, 8 and 10 first. And if the length is prime, like 37 or 41? That's a strong hint the grid **wasn't** filled completely, so the columns have two different heights (see Traps and tips).

### Letter contacts

Once the letters sit in a grid of the right width, the columns are still in the wrong order. To anagram them you use **contacts**, pairs of letters that sit next to each other in English.

- **Q is followed by U.** No contact is stronger.
- Common pairs (**digraphs**): TH, HE, IN, ER, AN, RE, ON, AT, EN, ND, ST, ES.
- Impossible or very rare pairs: QX, JZ, HQ, any consonant tripled.
- Rare letters (J, K, Q, V, X, Z) make excellent anchors, because they have so few partners.

## A worked example

You receive this ciphertext (40 letters):

```
TUTRANGA EQABEONM EENEGOIE TETITBTP MHEHDNRH
```

**Step 1. Is it a transposition?** Count the letters: E 8, T 6, N 4, A 3, H 3, then B, G, I, M, O, R twice each, and D, P, Q and U once. E and T are on top, as in English. There's no J, X or Z. The vowels are A (3), E (8), I (2), O (2), U (1), so 16 of 40, exactly 40 percent. The index of coincidence is 0.078, close to English's 0.067 (short texts wobble). And there's one Q and one U. Everything says English letters, yet nothing reads. It's a transposition.

**Step 2. Which widths?** The length is 40, so try widths 4, 5, 8 and 10. Start with 5.

**Step 3. Cut into strips.** In a columnar transposition the ciphertext is just the columns, one after another. Width 5 means 8 rows, so cut the ciphertext into 5 strips of 8 letters. Call them A to E and stand them side by side.

| A | B | C | D | E |
|---|---|---|---|---|
| T | E | E | T | M |
| U | Q | E | E | H |
| T | A | N | T | E |
| R | B | E | I | H |
| A | E | G | T | D |
| N | O | O | B | N |
| G | N | I | T | R |
| A | M | E | P | H |

**Step 4. Use the Q.** Strip B has Q in row 2. Which strip has U in row 2? Only A. So strip A goes right after strip B. Reading B then A down the rows gives the pairs ET, QU, AT, BR, EA, ON, NG, MA. Several of those are common English pairs. Good sign.

**Step 5. Grow the chain to the right.** What comes after A? Try each strip that's left:

| B A + C | B A + D | B A + E |
|---|---|---|
| ETE | ETT | ETM |
| QUE | QUI | QUH |
| ATN | ATT | ATH |
| BRE | BRI | BRH |
| EAG | EAT | EAD |
| ONO | ONB | ONN |
| NGI | NGT | NGR |
| MAE | MAP | MAH |

QUH can't happen, so E is out. Between C and D, D gives QUI, BRI, EAT and MAP, which look like bits of words. Go with D.

**Step 6. Place the last two.** C and E are left, and they go on the left. Try E then C, and C then E:

- E C B A D: MEETT, HEQUE, ENATT, HEBRI, DGEAT, NOONB, RINGT, HEMAP
- C E B A D: EMETT, EHQUE, ... which puts H before Q, impossible.

So the order is E C B A D. Read the rows: `meett hequee natth ebrid geatn oonbr ingth emap`, which is "meet the queen at the bridge at noon bring the map".

![On the left, the ciphertext cut into five strips of eight letters labeled A to E; on the right, the strips slid into the order E C B A D so the rows read MEETT HEQUE ENATT HEBRI..., with the row containing Q and U outlined.](figures/07-strips.png)

**Step 7 (bonus). Recover the key.** The strips were read in the order A, B, C, D, E, and those were columns 4, 3, 2, 5, 1 of the plaintext grid. So the numbers across the top were 5, 3, 2, 1, 4. Which keyword has that alphabetical order? TIGER. You don't need the keyword to read this message, but the next message might use the same one.

> **In the app:** [Columns](https://apps.thorwhalen.com/cryptology/#/workbench/columns) writes your text into a grid of the width you choose; tap one column, then another, to swap them. [Blocks](https://apps.thorwhalen.com/cryptology/#/workbench/blocks) does the same for short blocks, and [Rail fence](https://apps.thorwhalen.com/cryptology/#/workbench/rail) reads the text along a zigzag of the rails you choose.

## Double transposition: a harder note

A **double transposition** does a columnar transposition, then does another one to the result, often with a second keyword. The letter counts still match English, so the tells are the same. But after two scrambles the strips no longer line up into tidy rows, and anagramming by hand gets very hard. That's exactly why armies used it, right into the Second World War. To break it you usually need a long message and a computer that searches both keys at once, scored the way Guide 08 (Scoring and hill climbing) explains.

## When to try it

- The letter counts look like English, but nothing reads.
- The ciphertext has a Q with no U next to it, or THE appears backward as EHT.
- The length has handy factors (40, 48, 60, 72...), especially if it ends in a few Xs.
- Reach for the rail fence first (only a few keys), then reversal, then columnar widths in order.

**When not to:** if E and T aren't near the top of your counts, or Z or Q are suspiciously common, it isn't a pure transposition. Try substitution first.

## Traps and tips

- **Short texts wobble.** In 40 letters, E might come third instead of first. Look at the overall shape (common letters common, rare letters rare), not the exact order.
- **Incomplete grids.** If the last row wasn't filled, the leftmost columns of the plaintext grid are one letter longer than the rest, so the strips aren't all the same length. With 42 letters in width 5, two columns have 9 letters and three have 8, and you have to guess which strips are the long ones.
- **Filler letters.** Senders often pad the last row with X or other nulls. A few Xs in a row near the end of a decryption are padding. You didn't make a mistake.
- **Columnar or block?** Try both. Cut the ciphertext into columns (vertical strips) and also into rows of the same width. Only one will anagram into English.
- **Use squared paper and scissors.** Write the strips on squared paper, cut them out and slide them around. It's much faster than rewriting the grid every time you change your mind.
- **Start from rare letters.** Q, J, X, Z and V have few partners, so they pin down neighbors quickly.
- **Word spaces are gone.** Real messages lose their spaces and punctuation before they're scrambled, so learn to read through the gaps. `MEETTHEQUEEN` is three words.

## By hand or by computer

With transposition, counting tells you what you're facing in seconds. The rearranging is where the hours go. Do each job by hand two or three times, on short texts and on different days, so you know what it involves. Then hand the chore over and keep the judging (the chapter *Brain, pencil or computer?* explains why, and what each choice gains and costs[^g07-why]). Times are rough, for a practiced reader and a ciphertext of about 300 letters.

| Job | By hand | Learn with | Just do it |
|---|---|---|---|
| List the possible widths from the length | 2 minutes | Counts[^g07-counts] | n/a |
| Write the text in a grid and move the columns | 10 to 20 minutes a width | Columns[^g07-columns], grid sheet[^g07-sheet-columnar] | dCode[^g07-dcode-columnar] |
| Try rail fences of 2 to 6 rails | about 5 minutes a rail count | Rail fence[^g07-rail] | dCode[^g07-dcode-rail] |
| Try every order of a block of 5 | 120 orders: hours | Blocks[^g07-blocks] | dCode[^g07-dcode-transposition] |

Each job in this table is a line or two of Python. See With Python, below.

[^g07-why]: [Brain, pencil or computer?](https://apps.thorwhalen.com/cryptology/#/guides/00-brain-pencil-or-computer), the chapter before Guide 1.
[^g07-counts]: Counts, in the cryptology app: [apps.thorwhalen.com/cryptology/#/workbench/counts](https://apps.thorwhalen.com/cryptology/#/workbench/counts). Letter counts beside English's, the IoC, the length and its factors.
[^g07-columns]: Columns, in the cryptology app: [apps.thorwhalen.com/cryptology/#/workbench/columns](https://apps.thorwhalen.com/cryptology/#/workbench/columns). Any width; tap two columns to swap them.
[^g07-sheet-columnar]: Columnar grid, a spreadsheet: [apps.thorwhalen.com/cryptology/#/tools/sheet-columnar](https://apps.thorwhalen.com/cryptology/#/tools/sheet-columnar), to copy into Google Sheets or download for Excel.
[^g07-dcode-columnar]: dCode's columnar transposition solver: [dcode.fr/columnar-transposition-cipher](https://www.dcode.fr/columnar-transposition-cipher).
[^g07-rail]: Rail fence, in the cryptology app: [apps.thorwhalen.com/cryptology/#/workbench/rail](https://apps.thorwhalen.com/cryptology/#/workbench/rail).
[^g07-dcode-rail]: dCode's rail fence solver: [dcode.fr/rail-fence-cipher](https://www.dcode.fr/rail-fence-cipher).
[^g07-blocks]: Blocks, in the cryptology app: [apps.thorwhalen.com/cryptology/#/workbench/blocks](https://apps.thorwhalen.com/cryptology/#/workbench/blocks). Rearranges every block the same way.
[^g07-dcode-transposition]: dCode's transposition solver: [dcode.fr/transposition-cipher](https://www.dcode.fr/transposition-cipher).

## With Python

<!-- cribs-elsewhere: divisors -->

Here's the trick that keeps this section short: **every transposition is a list of positions**. Number the plaintext's letters from 0. A transposition only says which position to take first, which second, and so on. Write that list down, and one function encrypts the whole family. One more undoes it.

<!-- cribs: pick, unpick -->

`pick` takes the letters in the order the list says. `unpick` runs it backward. `zip` pairs each ciphertext letter with the position it came from, `sorted` puts the pairs back in position order, and out comes the plaintext. Rail fence, columnar or block, only the list changes. So the rest of the section makes lists.

<!-- cribs: key_order -->

`key_order` sorts the column numbers by their keyword letters. For TIGER, E (column 3) comes first, then G (2), I (1), R (4) and T (0).

<!-- cribs: rail_order -->

On 3 rails the zigzag repeats every 4 letters, and that's the `lap`. `min(i % lap, lap - i % lap)` is the rail of position `i`, counting down for the first half of the lap and back up for the second. Sorting the positions by rail reads the fence rail by rail. Since `sorted` keeps ties in their old order, each rail comes out left to right.

The next two need a comprehension with two `for`s, the second inside the first. `[r + c for r in "AB" for c in "12"]` gives `A1`, `A2`, `B1`, `B2`. That's exactly how you read a grid column by column, or block by block.

<!-- cribs: columnar_order, block_order -->

`columnar_order` walks the columns in keyword order and goes down each one: column `c` holds positions `c`, `c + w`, `c + 2w`, and so on. `block_order` walks the blocks and takes the positions inside each one in the shuffled order.

<!-- cribs: CONTACTS, contacts -->

`contacts` counts how many of a text's neighboring pairs are on the guide's list of common pairs. The more it finds, the more English the rows.

**Cryptography corner.** Encrypting is `pick`. These lines make the guide's own ciphertexts, and undo the first:

```python
import cribs
order = cribs.rail_order(21, 3)
print(*order)
rail = cribs.pick("THEOWLFLIESATMIDNIGHT", order)
print(rail, cribs.unpick(rail, order))
blocks = cribs.block_order(20, [1, 3, 0, 2])
print(cribs.pick("LOOKUNDERTHEBIGSTONE", blocks))
tiger = cribs.columnar_order(40, "TIGER")
print(cribs.pick("MEETTHEQUEENATTHEBRIDGEATNOONBRINGTHEMAP", tiger))
```

To break the TIGER message you need one last tool. `permutations`, from `itertools`, hands out every order of a few things: `permutations("ABC")` gives ABC, ACB, BAC, BCA, CAB and CBA. Five strips have 120 orders. That's hours by hand, and a blink here.

```python
import cribs
from itertools import permutations
t = "TUTRANGAEQABEONMEENEGOIETETITBTPMHEHDNRH"
print(cribs.divisors(len(t)))
def unscramble(text, order):
    return cribs.unpick(text, cribs.columnar_order(len(text), order))
best = max(permutations(range(5)),
           key=lambda o: cribs.contacts(unscramble(t, o)))
print(best, unscramble(t, best))
```

`columnar_order` accepts a list of numbers as well as a keyword, because `key_order` sorts numbers just as happily as letters. The winner, (4, 2, 1, 0, 3), tells you two things. Count the strips from 0 and it reads E C B A D, the order from Step 6. Add 1 to each number and you get 5 3 2 1 4, TIGER's numbers from Step 7. Notice that the computer never looked at the Q and U the way you did. It only counts common pairs. The runner-up scores just one pair less, so on short texts, read the winner before you trust it.

**Your turn.** Break exercise 4 below (`OUEHAONRETLKDTM`, width 3) the same way, with `permutations(range(3))`. Which order wins?

Run all of this in the [Colab notebook for this guide](https://colab.research.google.com/github/thorwhalen/cryptology/blob/main/python/notebooks/book-07-transposition-detective-work.ipynb). The app's lessons [Grid](https://apps.thorwhalen.com/cryptology/#/python/grid), [Columns](https://apps.thorwhalen.com/cryptology/#/python/columns), [Rearrange](https://apps.thorwhalen.com/cryptology/#/python/rearrange) and [Bonus](https://apps.thorwhalen.com/cryptology/#/python/bonus) build the same tools the slow way, step by step.

## Try it yourself

1. This message was written on 3 rails: `MMMIETETINGTEADH` (16 letters). How many letters are on each rail? What does it say?
2. A transposition ciphertext has 36 letters. Which widths should you try?
3. Is this a transposition? `TLLAA OLXBL LUHAA OLIYP KNLHA UVVUI YPUNA OLTHW`. (Hint: count E and L.)
4. This columnar transposition has width 3: `OUEHAONRETLKDTM`. Cut it into 3 strips of 5 and find the order that reads.

> **In the app:** Practice with [Columnar transposition](https://apps.thorwhalen.com/cryptology/#/ex/columnar/1), [Block transposition](https://apps.thorwhalen.com/cryptology/#/ex/block/1) and [Rail fence](https://apps.thorwhalen.com/cryptology/#/ex/rail/1).

## Answers

1. The zigzag repeats every 4 letters. Rail 1 gets positions 1, 5, 9, 13 (4 letters), rail 3 gets positions 3, 7, 11, 15 (4 letters), and rail 2 the other 8. Split: `MMMI`, `ETETINGT`, `EADH`. Read the zigzag: "meet me at midnight".
2. The factors of 36 are 2, 3, 4, 6, 9, 12 and 18. Try 4, 6 and 9 first, then 3 and 12.
3. No. There is no E at all, and L (rare-ish in English) appears 8 times in 40 letters. The letters themselves have been changed, so it is a substitution. (It is a Caesar shift of 7: L stands for E. It is the worked example's message again.)
4. The strips are `OUEHA`, `ONRET` and `LKDTM`. Order 3, 1, 2 gives rows LOO, KUN, DER, THE, MAT: "look under the mat".

**Your turn (With Python).** The winner is (2, 0, 1): counting from 0, strip 2 first, then strips 0 and 1. That is the order 3, 1, 2 of exercise 4, and `unscramble` reads `LOOKUNDERTHEMAT`.

## Words to know

- **Transposition**: a cipher that keeps the letters but changes their order.
- **Substitution**: a cipher that changes the letters but keeps their order.
- **Reversal**: writing the message backward.
- **Rail fence**: writing the message in a zigzag across rails and reading each rail.
- **Columnar transposition**: writing in rows under a keyword and reading the columns in keyword order.
- **Block (permutation) transposition**: shuffling the letters inside each block of fixed size the same way.
- **Width (period)**: the number of columns in the grid, or the size of each block.
- **Factor (divisor)**: a number that divides another with nothing left over.
- **Contact**: two letters that sit next to each other in the text.
- **Digraph**: a pair of letters, such as TH.
- **Anagramming**: rearranging letters (or columns) until words appear.
- **Null (padding)**: a meaningless letter added to fill a grid.
- **Double transposition**: two transpositions, one after the other.

## Going further

- [Practical Cryptography: Rail fence cipher](http://practicalcryptography.com/ciphers/classical-era/rail-fence/)
- [Practical Cryptography: Columnar transposition cipher](http://practicalcryptography.com/ciphers/classical-era/columnar-transposition/)
- [Wikipedia: Transposition cipher](https://en.wikipedia.org/wiki/Transposition_cipher) (includes double transposition)
- [Wikipedia: Rail fence cipher](https://en.wikipedia.org/wiki/Rail_fence_cipher)
- Simon Singh, *The Code Book* (1999), chapter 1, for transposition in history.
- [The National Cipher Challenge](https://www.cipherchallenge.org/) for practice ciphertexts.
