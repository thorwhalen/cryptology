---
title: "Guide 04: The index of coincidence"
subtitle: "How often do two letters match? One number that tells one alphabet from several"
---

# The index of coincidence

**By the end you can tell, from counting letters alone, whether a message uses one alphabet or several, and if several, how many.**

## The big idea

Take a page of English. Close your eyes and put your finger on a letter. Now put it on another letter somewhere else. Are they the same letter? In English that happens about 66 times in every 1000 tries. In a jumble of random letters it happens only about 38 times in 1000. That number, the chance that two letters picked at random match, is the **index of coincidence**. Some kinds of encryption leave it alone. Others wreck it. So it tells you what kind of cipher you're facing before you've read a single word.

![Two grids of 1000 squares. On the left, English text: 66 green squares mark the pairs of letters that matched. On the right, random letters: only 38 orange squares matched.](figures/04-match-grids.png)

## Which ciphers it breaks

The index of coincidence (IoC for short) won't usually hand you the key. What it gives you is the kind of cipher, and for the Vigenère family, the length of the key. That's often the hardest step.

| Cipher family | Does the IoC help? | How |
|---|---|---|
| Caesar, affine, keyword, any simple substitution | Yes, as an identifier | IoC stays near 0.066, like English. Tells you "one alphabet": go to frequency analysis (Guide 02). |
| Transposition (rail fence, columnar) | Yes, as an identifier | IoC stays near 0.066, and the letter counts themselves look exactly like English. |
| Vigenère, Beaufort, variant Beaufort | Yes, strongly | IoC drops toward 0.038. Splitting into columns finds the key length. |
| Autokey, running key | Partly | IoC is low, but no key length makes the columns look like English. That itself is a clue. |
| Playfair, Hill (two letters at a time) | A little | IoC lands in between (around 0.045 to 0.055). Other tests settle it (Guide 09). |
| Enigma and other machines | No | The alphabet changes every letter and never repeats in a short message. |

> **In the app:** The family tree shows the [polyalphabetic](https://apps.thorwhalen.com/cryptology/#/tree/polyalphabetic) family, where the [Vigenère cipher](https://apps.thorwhalen.com/cryptology/#/tree/vigenere) lives.

## Why it works

### A tiny experiment

Write the word `BANANA` on six slips of paper and drop them in a hat. Pull out one slip and keep it out. Pull a second. What's the chance that both slips show the same letter? Make a guess before you read on.

Count the ways. You have 6 slips for the first pick and 5 left for the second, so there are $6 \times 5 = 30$ ways to pull two slips in order. Now count the ways that give a match:

- Two A's: there are 3 A's for the first pick and 2 A's left for the second, so $3 \times 2 = 6$ ways.
- Two N's: $2 \times 1 = 2$ ways.
- Two B's: there's only one B, so $1 \times 0 = 0$ ways.

That's $6 + 2 + 0 = 8$ matching ways out of 30, so the chance of a match is $8/30 \approx 0.267$. More than one in four. `BANANA` is almost all A's and N's, so of course its matching chance is high.

### Why English is lumpy

English uses its letters very unevenly. About 12.7% of the letters in ordinary English are E, about 9.1% are T, and fewer than 1 in 1000 are Z. Pick two letters at random. The chance that both are E is $0.127 \times 0.127 \approx 0.016$. The chance that both are T is $0.091 \times 0.091 \approx 0.008$. Do this for all 26 letters, add the answers, and you get about **0.066**.

Now imagine a language where every letter is equally common, so each one is 1/26 of the text. The chance that both picks are A is $\frac{1}{26} \times \frac{1}{26}$, and the same for B, and so on. Twenty-six of those add up to exactly $\frac{1}{26} \approx$ **0.038**. (Nobody speaks this language. It would sound like a cat walking across a keyboard.)

![Bar chart, letters sorted from E down to Z. Each bar is the chance that both of two random picks are that letter. The E bar is the tallest at 0.016; a dashed orange line shows the much lower 1/26 times 1/26 value for random letters.](figures/04-where-matches-come-from.png)

So the IoC measures **how lumpy** the letter counts are. Tall peaks and deep valleys give a high IoC. A flat spread gives a low one.

### What encryption does to the lumps

So what happens to the lumps when you encrypt? That depends on the cipher, and this is the whole trick.

A **substitution** renames letters. If every e becomes `X`, then `X` is now the most common letter. The peaks move to new letters, but they're just as tall. The IoC doesn't care which letter is tall, only how tall the peaks are. So it stays the same.

A **transposition** moves letters around. They're all still there, in a different order. The counts don't change at all, so neither does the IoC.

A **Vigenère** cipher uses several alphabets. Each letter is shifted by an amount that depends on its position. With the key `STORM`, the 1st, 6th, 11th... letters are shifted by S, the 2nd, 7th, 12th... by T, and so on. So the plaintext e's turn into five different ciphertext letters. Each tall peak gets chopped into five smaller peaks spread across the alphabet. The counts flatten out, and the IoC drops toward 0.038.

![Two bar charts of letter counts for the same message. Top, the plaintext in green: tall peaks at E, T, O, N, A. Bottom, the same message after a Vigenère cipher with key STORM, in orange: the bars are much more even.](figures/04-flattened.png)

## The grown-up version

### Naming the pieces

Mathematicians use a few short symbols here. Each one is a name for something you already did with `BANANA`.

- $N$ is the total number of letters in the text. For `BANANA`, $N = 6$.
- $f_A$ is the number of times A appears (the "frequency" of A). For `BANANA`, $f_A = 3$, $f_B = 1$, $f_N = 2$, and every other letter has $f = 0$.
- $f_i$ means "the count of letter number $i$", where $i$ runs through the alphabet: $i = 1$ for A, $i = 2$ for B, up to $i = 26$ for Z.

### The sigma sign

The Greek capital letter sigma, $\sum$, means "add up". Writing

$$\sum_{i=1}^{26} f_i$$

means "work out $f_i$ for every letter from $i = 1$ (A) to $i = 26$ (Z), and add all 26 answers together". That sum is just $N$, the total number of letters. Sigma saves you from writing out a sum with 26 terms (which gets old fast).

### The formula

In `BANANA` you worked out "count times (count minus one)" for each letter, added them up, and divided by "total times (total minus one)". In symbols, that's:

$$\mathrm{IoC} = \frac{\sum_{i=1}^{26} f_i\,(f_i - 1)}{N\,(N - 1)}$$

Read it out loud like this: "For every letter, multiply its count by one less than its count. Add those up. Divide by the total number of letters times one less than the total." The top counts the ordered pairs of slips that match. The bottom counts all the ordered pairs. Check it on `BANANA`. The top is $3 \times 2 + 1 \times 0 + 2 \times 1 = 8$ and the bottom is $6 \times 5 = 30$. That gives $8/30 \approx 0.267$, the same as the hat.

### Kappa: the numbers to remember

Cryptographers write the IoC they expect from a language with the Greek letter kappa, $\kappa$.

- $\kappa_{\text{English}} \approx 0.066$. (Different counts of English give values from 0.065 to 0.067. Any of these is fine.)
- $\kappa_{\text{random}} = \frac{1}{26} \approx 0.038$.

If $p_i$ is the fraction of English text that is letter $i$ (so $p_E = 0.127$), then $\kappa_{\text{English}} = \sum_{i=1}^{26} p_i^2$, which is exactly the "add up all 26 bars" sum from the chart above.

Some books multiply the IoC by 26, so English becomes about 1.73 and random text becomes 1.00. Same measurement, different scale, like inches and centimeters. Check which scale a tool uses before you compare numbers.

## A worked example

Here's a 271-letter message, encrypted with a Vigenère cipher. Let's pretend we don't know the key.

```
LASCU YAHYA MLSBQ WISIT SWBFF KICBQ FMCRZ QHBVR GKHYD WXKVQ
CLKYQ FMVVN GTHWU FTZCK UTAVU LUFFG YAHWX GNFFU DTGKM UDCWX
WMHVD KTBUM KFOCX OHCUQ FUCOI AMVEA FTAVA FBHZZ KBRVF ZXPFJ
OTGRN JTGJW WROEP SGCKQ LAOKE SBRFZ DRHYU KMVVX AZVKU KGCKI
ZTHZF KXSDE DHCBG FWSIF ZXGVH WGHYE LXDRF EBREU YAHRZ VMSCX
FHCEQ OAOKK GNTZZ VMVVD W
```

(The spaces every five letters are only there to help your eyes. They aren't word breaks.)

### Step 1: the IoC of the whole message

Count every letter. The most common are F (21 times), K (18), V (17) and H (15). The rarest are P (2) and J (3). Now work out $f(f-1)$ for each of the 26 letters and add them up. F gives $21 \times 20 = 420$, for example, and K gives $18 \times 17 = 306$. All 26 together come to 3064. The bottom of the fraction is $271 \times 270 = 73170$. So:

$$\mathrm{IoC} = \frac{3064}{73170} \approx 0.042$$

That's far below English (0.066) and close to random (0.038). So it isn't a substitution, and it isn't a transposition. Something has flattened the letter counts, and the first suspect is the Vigenère family.

For comparison, the plaintext (the message before encryption) has an IoC of $5086/73170 \approx 0.070$. That's a little above 0.066, which is normal for a short text with lots of t's and e's. Encrypt the same plaintext with a keyword substitution, or shuffle it with a columnar transposition, and the IoC stays at exactly 0.070.

![Horizontal bars showing the index of coincidence of the same 271-letter message: plaintext, substitution and transposition all at 0.070, near the English line at 0.066; two Vigenère versions at 0.046 and 0.042, near the random line at 0.038.](figures/04-ioc-by-cipher.png)

### Step 2: split into columns

If the key has 5 letters, then every 5th letter was shifted by the same amount. Write the ciphertext in rows of 5. Each column is now a plain Caesar cipher: one alphabet, shifted. A Caesar cipher keeps the lumps of English, so each column should have an IoC near 0.066.

![The ciphertext written in rows of five letters, each column painted a different color. Under each column is the key letter that shifted it: S, T, O, R, M.](figures/04-columns.png)

But we don't know the key length yet. So we try them all. For each guess $L$ (for "length"), split the ciphertext into $L$ columns, work out each column's IoC, and take the average. For the guess $L = 5$, the five columns have 55, 54, 54, 54 and 54 letters, and their IoCs are:

| Column | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| IoC | 0.063 | 0.072 | 0.089 | 0.076 | 0.060 |

The average is $(0.063 + 0.072 + 0.089 + 0.076 + 0.060) / 5 \approx 0.072$. That looks like English.

### Step 3: compare all the guesses

| Guess $L$ | 1 | 2 | 3 | 4 | **5** | 6 | 7 | 8 | 9 | **10** | 11 | 12 | 13 | 14 | **15** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Average IoC | .042 | .043 | .045 | .045 | **.072** | .048 | .040 | .044 | .050 | **.070** | .041 | .048 | .040 | .043 | **.080** |

![Bar chart of the average column IoC for guessed key lengths 1 to 16. Most bars sit near the random line. Bars at 5, 10 and 15 jump up past the English line.](figures/04-period-scan.png)

Three guesses jump: 5, 10 and 15. Why three? Because if the key is `STORM`, cutting the text into 10 columns also keeps same-shifted letters together. Column 1 then holds the 1st, 11th, 21st... letters, and S shifted every single one. Any multiple of the true length works. So **choose the smallest length that jumps**: 5.

Did you spot that 15 scored even higher than 5? With 15 columns, each column holds only 18 letters, and short columns give jumpy numbers (more on that below). Never pick the tallest bar blindly.

### Step 4: what next?

You're now facing five Caesar ciphers, side by side. Solve each column with frequency analysis (see Guide 02, Frequency analysis, and Guide 05, Repeats and key length, which finishes this example). For the record, the key was `STORM`, and the message begins `the lighthouse keeper had not spoken to anyone...`.

> **In the app:** [Counts](https://apps.thorwhalen.com/cryptology/#/workbench/counts) shows the IoC of any text, with English (0.067) and random letters (0.038) marked. [Vigenère](https://apps.thorwhalen.com/cryptology/#/workbench/vigenere) cuts a text into slices for each key length and shows each slice's IoC.

## Friedman's estimate

William Friedman, the American cryptologist who invented the index of coincidence around 1920, also found a way to guess the key length straight from the IoC of the whole message. No splitting needed.

Here's the idea. Pick two letters at random from a Vigenère message whose key has length $L$. Either they're in the same column or they aren't.

- They land in the same column about $\frac{1}{L}$ of the time. Then the same key letter shifted both, so they match as often as English letters do: $\kappa_{\text{English}}$.
- The rest of the time, $1 - \frac{1}{L}$, they were shifted by different amounts, and they match about as often as random letters: $\kappa_{\text{random}}$.

So we expect

$$\mathrm{IoC} \approx \frac{1}{L}\,\kappa_{\text{English}} + \left(1 - \frac{1}{L}\right)\kappa_{\text{random}}$$

Solve that for $L$ and you get **Friedman's estimate**:

$$L \approx \frac{\kappa_{\text{English}} - \kappa_{\text{random}}}{\mathrm{IoC} - \kappa_{\text{random}}} = \frac{0.066 - 0.038}{\mathrm{IoC} - 0.038}$$

Try it on our message, where the IoC was 0.0419:

$$L \approx \frac{0.066 - 0.0385}{0.0419 - 0.0385} = \frac{0.0275}{0.0034} \approx 8$$

The true answer is 5, so Friedman's guess is rough. Why so far off? Look at the bottom of that fraction: 0.0034, a tiny difference. A wobble of 0.002 in the IoC (perfectly normal for 271 letters) changes the answer a lot. Treat Friedman's estimate as a ballpark ("small key, not a huge one") and let the column test find the exact length. Longer texts make it more reliable. (A more exact version of the formula also uses $N$, but for a few hundred letters it gives nearly the same answer: here, 7.9.)

## When to try it

Always, and early. The IoC takes a few minutes by hand and seconds with a spreadsheet, so work it out for every new ciphertext, right after you count the letters. Then read it:

- **IoC near 0.066 and the counts look like English** (e, t, a, o at the top): a transposition. The letters are right. Only their order is wrong.
- **IoC near 0.066, but the wrong letters are common**: a substitution of some kind (Caesar, affine, keyword, general).
- **IoC between 0.038 and about 0.055**: several alphabets. Run the column test. A clear jump at some length means Vigenère, Beaufort or a relative.
- **Low IoC and no length jumps**: think autokey, running key, or a cipher that works on pairs of letters.

### When not to

- **Very short messages** (under about 50 letters). The numbers wobble too much to trust.
- **Messages made of digits or symbols** that stand for pairs of letters (such as a Polybius square). Turn them back into single symbols first, or the IoC measures the wrong thing.
- When you already know the cipher type from the story or a hint. Then the IoC is a check, not a search.

## Traps and tips

![Two shaded bands showing the IoC of many simulated texts. For English-like text the band is centered near 0.066, and for random letters near 0.038. At 20 letters both bands are wide and overlap; by 500 letters they are thin and far apart.](figures/04-short-texts.png)

- **Short texts give wobbly numbers.** In the chart above, 20-letter samples of English-like text land anywhere between 0.037 and 0.11, and random ones between 0.021 and 0.063. The ranges overlap, so at 20 letters you can't tell the two apart. By 200 letters, English-like text stays between about 0.058 and 0.074, and random text between about 0.037 and 0.041. The longer the text, the more you can trust the IoC.
- **Columns are shorter than the whole text.** Split a 271-letter message into 15 columns and each one holds only 18 letters. Their IoCs are noisy, which is why a multiple of the key length can outscore the key length itself.
- **Unusual texts have unusual IoCs.** A list of names, a text full of numbers spelled out, or a message that avoids the letter e can sit well away from 0.066. Treat anything from 0.060 to 0.075 as "English-like".
- **Strip spaces and punctuation first.** Count only letters, and treat capitals and small letters as the same.
- **Two layers of cipher.** A substitution followed by a transposition still has an English-like IoC, because neither step flattens the counts. If the IoC says "one alphabet" but nothing you try reads, suspect two steps.
- **Don't round too early.** Keep at least four decimal places while you work. The differences that matter are in the third.

## By hand or by computer

The IoC is arithmetic on counts: a calculator's job, and a computer's when there are lots of them. Do each job by hand two or three times, on short texts and on different days, so you know what it involves. Then hand the chore over and keep the judging (the chapter *Brain, pencil or computer?* explains why, and what each choice gains and costs[^g04-why]). Times are rough, for a practiced reader and a ciphertext of about 300 letters.

| Job | By hand | Learn with | Just do it |
|---|---|---|---|
| The IoC of the whole text | 15 to 20 minutes | Counts[^g04-counts], letter-count sheet[^g04-sheet-letters] | dCode[^g04-dcode-ioc] |
| Split into L columns and average their IoCs, for L from 1 to 10 | 2 to 3 hours | Vigenère[^g04-vigenere], Vigenère sheet[^g04-sheet-vigenere] | Guballa[^g04-guballa-vig], dCode[^g04-dcode-vigenere] |
| Friedman's estimate of the key length | 2 minutes with a calculator | Vigenère sheet[^g04-sheet-vigenere] | n/a |

Each job in this table is a line or two of Python: see With Python, below.

[^g04-why]: [Brain, pencil or computer?](https://apps.thorwhalen.com/cryptology/#/guides/00-brain-pencil-or-computer), the chapter before Guide 1.
[^g04-counts]: Counts, in the cryptology app: [apps.thorwhalen.com/cryptology/#/workbench/counts](https://apps.thorwhalen.com/cryptology/#/workbench/counts). Letter counts beside English's, the IoC, the length and its factors.
[^g04-sheet-letters]: Letter counts and IoC, a spreadsheet: [apps.thorwhalen.com/cryptology/#/tools/sheet-letter-counts](https://apps.thorwhalen.com/cryptology/#/tools/sheet-letter-counts), to copy into Google Sheets or download for Excel.
[^g04-dcode-ioc]: dCode's index of coincidence: [dcode.fr/index-coincidence](https://www.dcode.fr/index-coincidence).
[^g04-vigenere]: Vigenère, in the cryptology app: [apps.thorwhalen.com/cryptology/#/workbench/vigenere](https://apps.thorwhalen.com/cryptology/#/workbench/vigenere). Slices for any key length, with each slice's IoC.
[^g04-sheet-vigenere]: Vigenère slices and IoC by key length, a spreadsheet: [apps.thorwhalen.com/cryptology/#/tools/sheet-vigenere-slices](https://apps.thorwhalen.com/cryptology/#/tools/sheet-vigenere-slices), to copy into Google Sheets or download for Excel.
[^g04-guballa-vig]: Guballa's Vigenère solver: [guballa.de/vigenere-solver](https://www.guballa.de/vigenere-solver).
[^g04-dcode-vigenere]: dCode's Vigenère solver: [dcode.fr/vigenere-cipher](https://www.dcode.fr/vigenere-cipher).

## With Python

<!-- cribs-elsewhere: ioc -->

Working with a pencil? Skip this section. The IoC itself is Guide 01's `ioc`. This guide adds the Vigenère cipher, so you can make one and undo it, and the two key-length tests: the column test and Friedman's estimate.

<!-- cribs: vigenere, vigenere_decrypt -->

`cycle(key)` is an endless belt. It hands out S, T, O, R, M, S, T, O, ... for as long as anyone asks. That's safe, because `zip` stops as soon as the text runs out. So `zip` pairs each letter with the key letter above it, and `shift` moves the letter by that key letter's number (`to_number("S")` is 18). Decrypting is the same thing with the shift turned backwards.

<!-- cribs: average_ioc, friedman -->

`mean` comes from the `statistics` module and gives the average: `mean([1, 2, 3, 4])` is 2.5. `average_ioc` is the column test from Step 2. `columns(text, n)` cuts the text into `n` columns (every `n`-th letter), and `mean` averages their IoCs. `friedman` is Friedman's formula. Its two kappas have default values, 0.066 and $1/26$, so you can leave them out or give others, such as `english=0.067`.

Here's the whole worked example, by computer:

```python
import cribs

t = cribs.letters("""
LASCU YAHYA MLSBQ WISIT SWBFF KICBQ FMCRZ QHBVR GKHYD WXKVQ
CLKYQ FMVVN GTHWU FTZCK UTAVU LUFFG YAHWX GNFFU DTGKM UDCWX
WMHVD KTBUM KFOCX OHCUQ FUCOI AMVEA FTAVA FBHZZ KBRVF ZXPFJ
OTGRN JTGJW WROEP SGCKQ LAOKE SBRFZ DRHYU KMVVX AZVKU KGCKI
ZTHZF KXSDE DHCBG FWSIF ZXGVH WGHYE LXDRF EBREU YAHRZ VMSCX
FHCEQ OAOKK GNTZZ VMVVD W""")
print(round(cribs.ioc(t), 4), round(cribs.friedman(t), 1))
for n in range(1, 16):
    print(n, round(cribs.average_ioc(t, n), 3))
```

The first line is Step 1 plus Friedman's estimate: an IoC of 0.0419 and a key length of about 8. The table is Step 3, row for row. Lengths 5, 10 and 15 stand out, and the smallest, 5, is the key length. The program measures. You still choose.

**Cryptography corner.** Once you have the key, `vigenere_decrypt` reads the message. Encrypt the same plaintext with a different key and the IoC drops again:

```python
import cribs

p = cribs.vigenere_decrypt(t, "STORM")
print(p[:60])
c = cribs.vigenere(p, "STORMY")
print(round(cribs.ioc(p), 3), round(cribs.ioc(c), 3))
```

The plaintext scores 0.070, as in Step 1. The new ciphertext, with a 6-letter key, scores 0.043. Flat again.

**Your turn:** run the column test and Friedman's estimate on `c`. Which lengths stand out now, and which do you choose?

Run all of this in the [Guide 04 notebook](https://colab.research.google.com/github/thorwhalen/cryptology/blob/main/python/notebooks/book-04-index-of-coincidence.ipynb). The app's lessons [ioc](https://apps.thorwhalen.com/cryptology/#/python/ioc) and [slice](https://apps.thorwhalen.com/cryptology/#/python/slice) build the IoC and the every-`n`-th-letter slices the slow way.

## Try it yourself

1. Work out the IoC of the word `LETTERS`. (Hint: $N = 7$.)
2. A 400-letter ciphertext has an IoC of 0.067. When you count the letters, the most common are E, T, A and O, in about the right amounts for English. What kind of cipher is it most likely to be, and why?
3. A ciphertext has an IoC of 0.044. Use Friedman's estimate (with 0.066 and 0.038) to guess the key length. Then the column test gives averages of 0.044 for length 3, 0.068 for length 6, 0.045 for length 7 and 0.069 for length 12. What key length do you choose?

> **In the app:** [Spot the cipher](https://apps.thorwhalen.com/cryptology/#/ex/spot/1) asks you to tell one alphabet from several by the IoC. The [Vigenère](https://apps.thorwhalen.com/cryptology/#/ex/vigenere/1) exercise takes you from the key length to the answer.

## Words to know

- **Index of coincidence (IoC)**: the chance that two letters picked at random from a text are the same letter.
- **Kappa ($\kappa$)**: the IoC you expect from a language or from random letters: about 0.066 for English and $1/26 \approx 0.038$ for random letters.
- **Sigma ($\sum$)**: a sign that means "add up all of these".
- **Frequency ($f$)**: how many times a letter appears in a text.
- **Monoalphabetic**: using one cipher alphabet for the whole message (Caesar, substitution).
- **Polyalphabetic**: switching between several cipher alphabets (Vigenère, Beaufort).
- **Period or key length**: how many letters the key has before it repeats.
- **Column test**: splitting a ciphertext into $L$ columns and averaging their IoCs to test whether the key length is $L$.
- **Friedman's estimate**: a formula that guesses the key length from the IoC of the whole message.

## Going further

- [Index of coincidence (Wikipedia)](https://en.wikipedia.org/wiki/Index_of_coincidence)
- [Index of coincidence (Practical Cryptography)](http://practicalcryptography.com/cryptanalysis/text-characterisation/index-coincidence/)
- [William F. Friedman (Wikipedia)](https://en.wikipedia.org/wiki/William_F._Friedman)
- [Vigenère cipher (Wikipedia)](https://en.wikipedia.org/wiki/Vigen%C3%A8re_cipher)
- Simon Singh, *The Code Book* (1999), chapter 2, on how the Vigenère cipher was finally broken.
- [The National Cipher Challenge: hints, tips and cribs](https://www.cipherchallenge.org/hints-tips-and-cribs-etc/)

## Answers

1. `LETTERS` has L 1, E 2, T 2, R 1, S 1. The top is $0 + 2 + 2 + 0 + 0 = 4$ (from E: $2 \times 1$ and T: $2 \times 1$). The bottom is $7 \times 6 = 42$. IoC $= 4/42 \approx 0.095$.
2. A transposition. The IoC is English-like, so only one alphabet is in play. And the common letters are the right ones (E, T, A, O), so the letters have not been renamed, only moved.
3. Friedman: $(0.066 - 0.038)/(0.044 - 0.038) = 0.028/0.006 \approx 4.7$, so "around 5". The column test jumps at 6 and 12, and 12 is a multiple of 6. Choose **6**, the smallest length that jumps. (Friedman was close, but not exact, as usual.)

**Your turn (With Python).** Lengths 6 and 12 stand out, with averages of 0.076 and 0.078. Lengths 3 and 9 rise a little (0.057 and 0.058), because a column of every third letter holds letters from only two of the six key letters. Friedman's estimate is 6.2. Choose 6, the smallest length that jumps.
