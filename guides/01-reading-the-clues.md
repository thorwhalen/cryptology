---
title: "Guide 01: Reading the clues"
subtitle: "What a ciphertext tells you before you try a single key"
---

# Reading the clues

**By the end you can look at a ciphertext, take six quick measurements, and say which family of cipher made it, before you try a single key.**

## The big idea

Suppose a friend hands you a page of capital letters and says, "Break it." Where do you start? A good detective doesn't arrest the first person through the door. She looks at the mud on the boots and the time on the stopped clock, and only then names a suspect. Codebreakers work the same way. Every cipher changes a message, but no cipher changes everything. Some keep the letters and only move them. Some keep the shape of English but rename every letter. Some need an even number of letters. Some never use J. These leftovers are clues, and you can read them without knowing the key. Five minutes spent reading them can save you hours on the wrong attack.

![A mystery ciphertext at the top, with an arrow down to six colored cards: which symbols appear, how long the message is, the shape of the letter counts, the index of coincidence, doubled letters, and whether spaces are kept.](figures/01-clue-board.png)

## Which ciphers it helps with

Reading the clues breaks nothing by itself. It picks your next attack, which is why it helps with every cipher.

| Cipher family | What the clues tell you | Which clue gives it away |
|---|---|---|
| Morse, binary, Baconian | It is an encoding, not a cipher: decode it, then start again | Only two or three different symbols |
| Polybius, Nihilist, ADFGVX | Letters were turned into pairs of symbols | Digits, or only the letters A D F G V X |
| Transposition (rail fence, columns) | Letters kept, only their order changed | Letter counts look exactly like English |
| Caesar | One alphabet, slid along | Counts look like English moved sideways |
| Affine, keyword substitution | One alphabet, scrambled | Counts as bumpy as English, but on the wrong letters |
| Vigenère, Beaufort | Several alphabets taking turns | Counts flatter than English; all 26 letters appear |
| Playfair and other 5 x 5 squares | Letters encrypted two at a time | Even length, J never appears, no pair is a double |
| Hill | Letters mixed in blocks | Even length (or a multiple of 3), very flat counts |

What can't the clues do? They can't tell you the key. And they can't separate two ciphers that leave the same leftovers. From the outside, an affine cipher and a keyword substitution look identical. For those jobs you need the attacks in the later guides.

## Why it works

Think about what each kind of cipher actually does to a message.

A **transposition** shuffles the letters, like shaking the tiles of a word game in a bag. The tiles don't change. If the message had 24 E's going in, it has 24 E's coming out.

A **substitution** leaves every letter where it is but gives it a new name. Say every E becomes L. Now the ciphertext has 24 L's. The pattern of one letter very common, a few fairly common and some rare survives, just on different letters.

A **polyalphabetic** cipher like Vigenère takes turns between several alphabets. The first E might become L, the next S, the one after that K. The 24 E's get spread over several letters, and the tall bars flatten out.

Try this with a pencil. Take any paragraph from a book and count how many times each letter appears. E will be near the top, followed by T, A, O, I and N, and you'll hardly find a J, Q, X or Z. That pattern is English's fingerprint. Each kind of cipher smudges it in its own way, and the smudge tells you which cipher did it.

![Six bar charts of letter counts. The hidden English message and message B have identical bars. Message A has the same bars moved seven letters to the right. Message F has bumpy bars on the wrong letters. Message C is flatter, with all 26 letters. Message E is fairly flat with no J.](figures/01-frequency-shapes.png)

## The six clues, one by one

### Clue 1: which symbols appear?

Look before you count. Write down every different symbol the ciphertext uses.

- **Two or three symbols** (dots and dashes, zeros and ones, A and B in groups of five) mean an **encoding** such as Morse code, binary or the Baconian code. An encoding has no secret key. Decode it, then start reading clues again on what comes out. Setters like to hide a real cipher under an encoding.
- **Digits 1 to 5 in pairs** mean a **Polybius square**: a 5 x 5 grid where each letter is named by its row and column. The pair `15` means row 1, column 5.
- **Larger two-digit numbers**, often above 55, suggest the **Nihilist cipher**, which adds a key to Polybius numbers.
- **Only A, D, F, G and X** (or A, D, F, G, V and X) is the famous signature of the **ADFGX** and **ADFGVX** ciphers from World War I.
- **25 letters, with J never appearing** suggests a cipher built on a 5 x 5 square, which only has room for 25 letters (usually I and J share a cell). Playfair, bifid and four-square all do this.
- **More than 26 different symbols** suggests a **homophonic** cipher, where common letters get several symbols each.
- **Pictures or odd marks** are usually a plain substitution in costume. Give each symbol a letter of your own and solve it as a substitution.
- **Ordinary letters A to Z**: keep measuring.

![A table drawn as colored rows. Left column: samples such as dots and dashes, groups of zeros and ones, digit pairs, only A D F G V X, and letters with no J. Middle column: the clue. Right column: the suspected cipher.](figures/01-symbol-sets.png)

### Clue 2: how long is it?

Count the letters. Then break the count into its **factors** (the whole numbers that divide it exactly).

- An **odd** length rules out Playfair, four-square and the 2 x 2 Hill cipher. All three work on pairs of letters, so their ciphertexts always come out even.
- A length that makes a neat rectangle hints at a **columnar transposition**, which writes the message into a grid. A length of 165 could be a grid of 5 by 33, 11 by 15 or 15 by 11.
- A multiple of 3 leaves room for a 3 x 3 Hill cipher. A multiple of 25 suggests a cipher called Cadenus.

![The number 165 broken into 3 times 5 times 11, with three grids of squares that hold exactly 165 letters: 5 rows of 33, 11 rows of 15 and 15 rows of 11. A red note says an odd length rules out Playfair and the 2 by 2 Hill cipher.](figures/01-length-factors.png)

### Clue 3: the shape of the letter counts

Draw a bar chart: one bar per letter, as tall as that letter's count. Which of these four shapes do you see?

1. **Exactly like English.** E tallest, then T, A, O, I, N; J, Q, X, Z almost absent. The letters are real, and only their order has changed. Suspect a **transposition**.
2. **English slid sideways.** The same skyline of tall and short bars, moved along the alphabet. Suspect a **Caesar** cipher. Here's a handy landmark. English ends with a run of rare letters, V W X Y Z. In a Caesar ciphertext, that run of near-empty bars shows up somewhere else.
3. **Bumpy, but on the wrong letters.** A few very tall bars and several empty ones, like English, but the tall bars sit on letters such as B or U, and no slide fits. Suspect an **affine** or **keyword substitution**.
4. **Flattened.** No tower stands far above the rest, and almost every letter appears. Suspect **several alphabets** (Vigenère and its cousins) or a cipher that works on pairs.

### Clue 4: the index of coincidence

Shape is easy to see and hard to compare. Is this chart flatter than that one, or about the same? The **index of coincidence** (IoC) settles it with one number. It answers one question. If you pick two letters from the text at random, what's the chance they're the same letter?

In English, letters repeat a lot (all those E's and T's), so the chance is about 0.067, roughly 1 in 15. If every letter were equally likely, it would be 1 in 26, about 0.038. A substitution or a transposition doesn't change how often letters repeat, so both keep the English value. Several alphabets spread the repeats out, and the IoC sinks toward 0.038. Guide 04, The index of coincidence, uses this number to find the length of a Vigenère key.

### Clue 5: doubled letters

English is full of doubled letters: LL, EE, SS, OO, TT. A substitution keeps them (LL becomes ZZ). A transposition breaks most of them up and makes a few new ones by accident. The interesting clue is a double that **never** turns up where you'd expect one.

Playfair can't encrypt a pair of identical letters, so the setter splits each double with an X before encrypting. Here's what that does. Cut a Playfair ciphertext into pairs (letters 1 and 2, letters 3 and 4, and so on), and **no pair is ever two copies of the same letter**. Doubles can still appear across the join between two pairs. But if a long text has no doubles inside its pairs at all, Playfair is the prime suspect.

### Clue 6: are the spaces kept?

If the ciphertext keeps its word breaks, that's a gift. One-letter words are nearly always A or I. The commonest three-letter word is THE. A word like `XYZZX` has a letter pattern you can search for among real words. That's exactly why most competition ciphers strip out the spaces or group the letters in fives. When the spaces are left in, start there (Guide 02, Frequency analysis, and Guide 06, Cribs and patterns, show how).

> **In the app:** [Counts](https://apps.thorwhalen.com/cryptology/#/workbench/counts) measures a ciphertext for you: its length, each letter's count beside English's, the commonest letters and the IoC. [The method, step by step](https://apps.thorwhalen.com/cryptology/#/guide) asks the same questions one at a time and tells you where each answer leads.

## The grown-up version

Here are the names codebreakers use for what you've been measuring.

**Letter frequency.** A letter's frequency is how often it appears, usually as a fraction or a percentage of all the letters. If E appears 24 times in 165 letters, its frequency is $24/165 \approx 0.145$, or 14.5%. The sign $\approx$ means "is approximately equal to".

**Factorization.** Writing a number as primes multiplied together, such as $165 = 3 \times 5 \times 11$ or $168 = 2 \times 2 \times 2 \times 3 \times 7$. Every rectangle that holds the text exactly has sides built from these factors.

**Index of coincidence.** Say a text has $N$ letters, and a particular letter appears $f$ times. The number of ways to pick two copies of that letter is $f(f-1)/2$, and the number of ways to pick any two letters is $N(N-1)/2$. Add up the first count over all 26 letters and divide by the second (the halves cancel):

$$\text{IoC} = \frac{\sum f(f-1)}{N(N-1)}$$

The symbol $\sum$ (the Greek capital letter sigma) means "add this up for every letter". So for each letter you work out $f(f-1)$, add the 26 results, and divide by $N(N-1)$.

Here's a tiny example you can check in your head. The text `AABB` has $N = 4$, $f = 2$ for A and $f = 2$ for B. So the IoC is $\frac{2 \times 1 + 2 \times 1}{4 \times 3} = \frac{4}{12} \approx 0.333$. Pick two letters from `AABB`, and one time in three they match.

Two numbers are worth remembering:

$$\kappa_{\text{English}} \approx 0.067 \qquad \kappa_{\text{random}} = \tfrac{1}{26} \approx 0.038$$

The Greek letter $\kappa$ (kappa) is the traditional name for these benchmark values. Think of them as signposts, because a short text wobbles around them. Below about 100 letters, trust the overall shape more than the third decimal place.

**Monoalphabetic and polyalphabetic.** A monoalphabetic cipher uses one cipher alphabet for the whole message (Caesar, affine, substitution). A polyalphabetic cipher switches between several (Vigenère, Beaufort). The IoC is the quickest way to tell them apart.

## Worked example: a lineup of six suspects

Here's an original message, written for this guide:

`the lighthouse keeper counted the ships every evening and wrote their names in a small green book one night a ship with no name and no lights slipped past the rocks and vanished into the fog before dawn`

It has 165 letters. I encrypted it six different ways. Pretend you don't know which is which. Here are the first 50 symbols of each.

```text
A: AOLSP NOAOV BZLRL LWLYJ VBUAL KAOLZ OPWZL CLYFL CLUPU NHUKD
B: ETEEN HPRNN TIESG BNHIH MNHIP HKVHT FFALH KRTES YIDER SMROE
C: YVKQW MMHNT IYJYK JDKWQ UZBZJ RZMSY MWVXS BJFEJ JKSWT LOTIK
D: 44 23 15 31 24 22 23 44 23 34 45 43 15
   25 15 15 35 15 42 13 34 45 33 44 15
E: PBLSN CBPAH PTDLL RCSLE GHZUS FFQRC PRPVX LXCBX CXGLK IDOKG
F: IUEYV SUIUC JHEXE EDEGN CJBIE TIUEH UVDHE KEGPE KEBVB SLBTM
```

Now take the measurements. These are the real counts for the whole of each message.

| | Symbols used | Length | Missing letters | Commonest letters | IoC | Doubles inside pairs |
|---|---|---|---|---|---|---|
| A | 22 letters | 165 | E G Q X | L 24, U 17, A 13, O 13 | 0.067 | (odd length) |
| B | 22 letters | 165 | J Q X Z | E 24, N 17, T 13, H 13 | 0.067 | (odd length) |
| C | all 26 | 165 | none | T 16, K 14 | 0.046 | (odd length) |
| D | digits 1 to 5 | 165 pairs | | `15` appears 24 times | | |
| E | 25 letters | 168 | J | L 17, C 15 | 0.050 | 0 out of 84 |
| F | 22 letters | 165 | F O Q W | E 24, B 17, I 13, U 13 | 0.067 | (odd length) |

Before you read on, try naming one or two yourself. (D should take you about four seconds.) Then read the clues, one suspect at a time.

**Message D** is the easy one. Only the digits 1 to 5, always in pairs: that's a Polybius square. Notice that the pair `15` appears 24 times, exactly as often as E appears in the plaintext. Polybius is really a substitution that writes each letter as two digits. Swap each pair for a letter of your choice and solve it as a substitution.

**Message E** has an even length (168, though the plaintext had 165, so the setter added padding). It uses 25 letters with no J, and its IoC is 0.050, between English and random. Cut it into pairs and hunt for doubles. The text has five doubled letters (`LL`, `FF`, `EE`, `CC`, `CC`), but every one of them straddles the join between two pairs. Not one of the 84 pairs is a double. Prime suspect: **Playfair**.

**Message C** uses all 26 letters. Its bars are flat (no letter appears more than 16 times in 165), and its IoC is 0.046, well below English. That points to **several alphabets**. Here's a test. Take every third letter. Then take every third letter starting from the second, then from the third. The average IoC of these three slices jumps to 0.068, right at the English value. For slices of 2, 4, 5 and 7 it stays between 0.042 and 0.051. So it's a **Vigenère-type cipher with a key of length 3** (Guides 04 and 05 show how to finish it).

That leaves A, B and F. All three have an IoC of exactly 0.067, so each uses one alphabet. Which is which?

**Message B**'s commonest letters are E, N, T, H, and J, Q, X, Z never appear. That's just what English looks like. In fact its bar chart is identical to the plaintext's. The letters are all real; only their order is scrambled. Suspect: **transposition**. The length, $165 = 3 \times 5 \times 11$, says to try grids that are 3, 5, 11 or 15 columns wide. (It was a 5-column transposition.)

**Message A**'s commonest letter is L, and E and G never appear. Does English, slid along, fit its chart? English's tallest bar is E. If E moved to L, that's a slide of 7 places (F, G, H, I, J, K, L). Now check the landmarks. A slide of 7 carries English's rare X and Z to E and G, and those are exactly the two letters missing from message A. English's common T would land on A, and A has 13 copies, one of its tallest bars. The whole skyline fits. Suspect: **Caesar, shift 7**. Try it: move every letter back 7, and `AOLSP NOAOV` turns into `theli ghtho`. Solved.

**Message F**'s commonest letter happens to be E. But its second-tallest bar is B, and O, one of the commonest English letters, never appears at all. No slide of the English skyline fits. Bumpy bars on the wrong letters: suspect a **keyword substitution** (or an affine cipher). Frequency analysis and common words will finish it (Guide 02).

Six suspects, six different ciphers, and not one key tried.

![A number line for the index of coincidence, from 0.03 to 0.076. Random text is marked at 0.038 and English at 0.067. Messages A, B and F sit stacked at 0.067, message E at 0.050 and message C at 0.046.](figures/01-ioc-scale.png)

## A decision flowchart

Here's the whole routine on one page. Start at the top and answer each question in order.

![A flowchart. Questions on the left, in order: only two or three symbols? digits or only A D F G V X? bars like English? IoC near 0.067? even length with no J and no doubled pair? do slices look like English? Each yes leads right to a suspect: an encoding, Polybius or ADFGVX, transposition, a one-alphabet cipher, Playfair, the Vigenère family. The last no leads to Hill, autokey, or a hidden extra layer.](figures/01-decision-flowchart.png)

> **In the app:** The [family tree](https://apps.thorwhalen.com/cryptology/#/tree) shows every family of cipher, how they're related, and the clues each one leaves.

## When to use it, and when not to

Use it first. Every time you meet a new ciphertext, before you guess anything, spend the five minutes. They point you at the right attack.

Use it again when you're stuck. Half an hour of Vigenère keys and nothing to show for it? Go back and measure again. Did you check that the IoC was actually low? Did you assume the length was even without counting?

Don't treat it as a verdict. The clues narrow down the suspects; they don't convict anyone. A short message can fool any measurement, and a clever setter can add a twist (see below). If the clues say "Caesar" and none of the 26 shifts reads, the clues weren't wrong about everything. Something else is going on.

## Traps and tips

- **Short texts wobble.** In 50 letters of English, T can easily beat E, and the IoC might come out at 0.055 instead of 0.067. Lean on the shape and the missing letters more than on exact numbers.
- **Unusual texts.** A message about "jazz quizzes" is full of Z's and Q's. A list of names, or a text written to avoid the letter E, will throw the counts off too. Read the story or context that comes with the cipher.
- **Padding.** Setters often add X's or random letters to fill the last row of a grid or to make the length even. A length one or two more than you expected isn't a disaster.
- **Reversed text.** Writing a message backwards doesn't change a single count. If every clue says "transposition", try reading it backwards before anything clever.
- **Layers.** A message might be put into Morse and then enciphered, or substituted and then transposed. If you peel off one layer and get gibberish, measure the gibberish. It's a new ciphertext with clues of its own.

## By hand or by computer

Reading the clues is mostly measuring, and measuring is what computers are for. The judgement (which family do these numbers point to?) is the part worth keeping. Do each job by hand two or three times, on short texts and on different days, so you know what it involves. Then hand the chore over and keep the judging (the chapter *Brain, pencil or computer?* explains why, and what each choice gains and costs[^g01-why]). Times are rough, for a practiced reader and a ciphertext of about 300 letters.

| Job | By hand | Learn with | Just do it |
|---|---|---|---|
| Note the symbols, the length and its factors | 2 to 5 minutes | Counts[^g01-counts] | dCode identifier[^g01-dcode-id] |
| Count every letter | 10 to 15 minutes | Counts[^g01-counts], letter-count sheet[^g01-sheet-letters] | dCode[^g01-dcode-freq] |
| Work out the IoC from the counts | 10 to 15 minutes, with a calculator | Counts[^g01-counts], letter-count sheet[^g01-sheet-letters] | dCode[^g01-dcode-ioc] |
| Name the likely cipher | a minute of thinking, once you have the numbers | n/a | dCode identifier[^g01-dcode-id], Boxentriq[^g01-boxentriq] |

Each job in this table is a line or two of Python: see With Python, below.

[^g01-why]: [Brain, pencil or computer?](https://apps.thorwhalen.com/cryptology/#/guides/00-brain-pencil-or-computer), the chapter before Guide 1.
[^g01-counts]: Counts, in the cryptology app: [apps.thorwhalen.com/cryptology/#/workbench/counts](https://apps.thorwhalen.com/cryptology/#/workbench/counts). Letter counts beside English's, the IoC, the length and its factors.
[^g01-dcode-id]: dCode's cipher identifier: [dcode.fr/cipher-identifier](https://www.dcode.fr/cipher-identifier).
[^g01-sheet-letters]: Letter counts and IoC, a spreadsheet: [apps.thorwhalen.com/cryptology/#/tools/sheet-letter-counts](https://apps.thorwhalen.com/cryptology/#/tools/sheet-letter-counts), to copy into Google Sheets or download for Excel.
[^g01-dcode-freq]: dCode's frequency analysis: [dcode.fr/frequency-analysis](https://www.dcode.fr/frequency-analysis).
[^g01-dcode-ioc]: dCode's index of coincidence: [dcode.fr/index-coincidence](https://www.dcode.fr/index-coincidence).
[^g01-boxentriq]: Boxentriq's cipher identifier: [boxentriq.com/code-breaking/cipher-identifier](https://www.boxentriq.com/code-breaking/cipher-identifier).

## With Python

If you're working with a pencil, skip this section. If you've read *Python for codebreakers*, here's the clue board as code: six short functions, one for each measurement, and one that takes them all at once. They all live in the `cribs` package, so after `import cribs` you can call `cribs.symbols(...)`, `cribs.clues(...)` and the rest.

<!-- cribs: symbols, divisors -->

`symbols` answers Clue 1. A **set** keeps one copy of each thing, so `set("BANANA")` holds just A, B and N. `sorted` works on text too, putting the letters in alphabetical order, and `"".join` glues them back into one piece of text: `"".join(sorted(set("BANANA")))` is `ABN`. The innermost step, `"".join(text.split())`, removes spaces and line breaks first, so they aren't counted as symbols. `divisors` answers Clue 2: it keeps every number from 2 to `n` that leaves no remainder.

<!-- cribs: ioc -->

This is the formula from the grown-up version, piece by piece. `Counter(text)` counts every letter, and `.values()` gives the counts $f$. The round brackets work out $f(f-1)$ for each one, `sum` adds them up, and the last step divides by $N(N-1)$.

<!-- cribs: doubled_pairs, bars -->

`doubled_pairs` is the Playfair test of Clue 5. `text[::2]` is letters 1, 3, 5, ... and `text[1::2]` is letters 2, 4, 6, ..., so `zip` hands out the pairs one at a time: letters 1 and 2, then 3 and 4. A true test counts as 1 in `sum`, so the answer is the number of pairs that are one letter twice. `bars` draws the bar chart of Clue 3 on its side, one row of `#` per letter.

<!-- cribs: clues -->

`clues` takes all the measurements and returns a dictionary: the name of each clue and its value. It counts letters on a cleaned copy of the text, but it looks for symbols in the text as given, so digits and dots still show up.

Here it is on message E of the lineup, the whole message:

```python
import cribs

e = """PBLSN CBPAH PTDLL RCSLE GHZUS FFQRC PRPVX LXCBX CXGLK IDOKG
XABUF SRCLH KOLFP LKOTL RKNEE LGLOH ANGUG LNCBP RQCPQ VMPOI
GUBKD RKGUG MKCOU TXSPV SCCQR QSYPB LEHGL QOKCW OKLPR CCKMU
BURCG BFOFG HBFED ALZ"""
for name, value in cribs.clues(e).items():
    print(name, value)
```

Every clue the worked example read by hand is there: 25 symbols with no J, an even length of 168, an IoC of 0.050 (Python drops the last zero) and not a single doubled pair. Prime suspect: Playfair, in a fraction of a second.

Message C needed one more test, cutting it into slices and measuring each one. The primer's `columns` does the cutting.

```python
import cribs

c = cribs.letters("""
YVKQW MMHNT IYJYK JDKWQ UZBZJ RZMSY MWVXS BJFEJ JKSWT LOTIK
XTHKY VKNFT FAKXW TFGSF ZRLFK JBHTC QTBKS WMMHG XVOUK OYVTT
BGRSG SRTTZ OLVZX GRNDV JRVFG ZYVKW CIPGG SRBFB OXVKI WTYCZ
MSLTU HJTUW SJFKT""")
print(round(cribs.ioc(c), 3))
print([round(cribs.ioc(col), 3) for col in cribs.columns(c, 3)])
```

The whole message scores 0.046: flat. Each of the three slices scores far higher, and their average is the 0.068 from the worked example. One English-like alphabet per slice means a key of length 3.

**Your turn:** run `cribs.clues` on only the first 50 letters of message A (the first line of the lineup). Which clues still say "Caesar, shift 7", and which ones wobble?

Run all of this in the [Guide 01 notebook](https://colab.research.google.com/github/thorwhalen/cryptology/blob/main/python/notebooks/book-01-reading-the-clues.ipynb). The app's lessons [count](https://apps.thorwhalen.com/cryptology/#/python/count) and [ioc](https://apps.thorwhalen.com/cryptology/#/python/ioc) build the same tools the slow way, one loop at a time.

## Try it yourself

1. A ciphertext uses only the letters A, D, F, G, V and X, always an even number of them. What's your first suspect?
2. A ciphertext of 120 letters has an IoC of 0.066, and its four commonest letters are E, T, O and A. Which family is it, and which grid widths would you try first?
3. A ciphertext's commonest letter is H, and the letters A, C and M never appear. Assuming it's a Caesar cipher, what's the shift? (Hint: which English letter is commonest, and how far is it from H?)

> **In the app:** [Spot the cipher](https://apps.thorwhalen.com/cryptology/#/ex/spot/1) gives you texts to diagnose from their counts and IoC. The [Family tree quiz](https://apps.thorwhalen.com/cryptology/#/ex/family-quiz/1) and the [Strategy quiz](https://apps.thorwhalen.com/cryptology/#/ex/strategy-quiz/1) check the order of the clues.

## Answers

1. ADFGVX. The six letters are its signature. (It writes each letter as two of these symbols and then only rearranges them, so the length stays even.)
2. A transposition: the IoC is English and so are the commonest letters. $120 = 2 \times 2 \times 2 \times 3 \times 5$, so it fits many grids: try widths 4, 5, 6, 8, 10 and 12 first.
3. If H stands for E, the shift is 3 (E to F, G, H). Check: a shift of 3 sends English's rare letters X, Z and J to A, C and M, which explains why exactly those three are missing. Now try the shift and see if words appear.

**Your turn (With Python).** L is still the commonest letter (11 of the 50), and the IoC, 0.073, still says one alphabet. But the length, 50, is now even, so it no longer rules out Playfair (the one doubled pair does that instead). And far more letters are missing: E, G, I, M, Q, T and X, not just E and G. Short texts keep the big clues and blur the fine ones.

## Words to know

- **Ciphertext**: the scrambled message. **Plaintext**: the original message.
- **Encoding**: a fixed way of rewriting letters (Morse, binary) with no secret key.
- **Frequency**: how often a letter appears, as a count or a percentage.
- **Factor**: a whole number that divides another exactly; 5 is a factor of 165.
- **Index of coincidence (IoC)**: the chance that two letters picked at random from a text are the same; about 0.067 for English and 0.038 for random letters.
- **Monoalphabetic**: using one cipher alphabet throughout. **Polyalphabetic**: switching between several.
- **Transposition**: a cipher that moves letters without changing them. **Substitution**: a cipher that changes letters without moving them.
- **Padding**: extra letters added to make the length fit a grid.

## Going further

- Video: [How to Break an Unknown Cipher](https://www.youtube.com/watch?v=td-mS7jkOy8), Cryptography for Everybody (CrypTool), 15 minutes.
- [Index of coincidence](https://en.wikipedia.org/wiki/Index_of_coincidence) on Wikipedia.
- [Frequency analysis](https://en.wikipedia.org/wiki/Frequency_analysis) on Wikipedia.
- [Practical Cryptography: English letter frequencies](http://practicalcryptography.com/cryptanalysis/letter-frequencies-various-languages/english-letter-frequencies/).
- [The National Cipher Challenge resources](https://www.cipherchallenge.org/resources-media/), including the BOSS training lessons.
- Simon Singh, *The Code Book* (1999), and his [Black Chamber](https://simonsingh.net/The_Black_Chamber/) site with interactive cipher tools.
