---
title: "Guide 08: Scoring and hill climbing"
subtitle: "Teaching a computer to ask: how English is this?"
---

**By the end you can explain exactly how a computer cracks a substitution cipher with no human help: how it scores a guess, how it improves the guess one small change at a time, and why it sometimes gets stuck.**

## The big idea

A simple substitution cipher has more possible keys than there are grains of sand on Earth, so nobody can try them all. Good news: you don't have to.

You need two things. The first is a **score**, a number that says how much a piece of text looks like English. The second is a way to **improve** a key. Change it a tiny bit, and keep the change only if the score goes up. Do that a few thousand times and gibberish slowly turns into English. This is called **hill climbing**, because you're always walking uphill on the score. The picture below shows a real run, from nonsense to the real message.

![As a computer swaps letters in its key and keeps only the swaps that raise the score, the decryption of a real substitution cipher turns from nonsense into "the old lighthouse keeper had kept a diary for forty years".](figures/08-snapshots.png)

Codebreaking websites have a "solve" button that does exactly this. So why learn what's inside it? Because then you'll know when to trust the button, and what to do when it fails. That's what this guide is for.

## Which ciphers it breaks

| Cipher family | Does scoring and hill climbing help? | How |
|---|---|---|
| Simple substitution, keyword substitution | Yes, this is its best use | The key is a scrambled alphabet. A move swaps two letters. |
| Columnar and block transposition | Yes | The key is a column order. A move swaps two columns or slides a run of them. |
| Playfair, four-square | Yes, with care | The key is a 5x5 square. Moves swap letters, rows or columns. Needs simulated annealing and 100+ letters. |
| Vigenère, Beaufort | It works, but there is a faster way | Find the key length first (Guide 04 and Guide 05), then each column is just a Caesar shift. |
| Caesar, affine | Not needed | Only 26 or 312 keys: just try them all and score each one. |
| Hill | Rarely | A crib solves it directly (Guide 09, Two letters at a time). |
| One-time pad | No | Every possible message is equally likely, so the score cannot pick the right one. |

The score is useful almost everywhere, even when you don't climb. Got a handful of possible decryptions? Score them, and read the best one first.

## Why it works

### Step 1: what makes text "English"?

Single letter counts are a start (E is common, Z is rare), but they can't tell `theoldlighthouse` from `ehtolhgidtlouseh`. Both have exactly the same letters. What really marks English is which letters sit **next to each other**. TH, HE and ING are everywhere. QX and JZW never happen.

So instead of single letters, count groups of four letters in a row, called **quadgrams**. Take a few big books, slide a four-letter window along every sentence, and count how often each window shows up. The table in this guide came from about 4.8 million quadgrams in public-domain novels. THAT, THER and WITH are near the top, along with NTHE and DTHE (the end of one word running into "the"). Most of the 456,976 possible quadgrams never turn up at all.

To score a piece of text, slide the same window along it and look up each quadgram.

![Every four-letter window of THEWINDBLEW gets a score between -3 and -5, adding up to -32.45. The same eleven letters shuffled, WTNHBIEDLWE, are mostly windows English never uses, each scoring -7.68, for a total of -56.37.](figures/08-quadgram-window.png)

The English phrase scores about -32. The shuffled phrase, made of exactly the same letters, scores about -56. Higher (closer to zero) means more English. That leaves two puzzles. Why are the numbers negative? And why do we **add** them?

### Step 2: why add instead of multiply?

The quadgram THEW makes up about 0.00089 of all quadgrams in the books, roughly 9 in every 10,000. That number is its **probability**. To get the chance of a whole text, you'd multiply the probabilities of all its quadgrams together. For our 297-letter message, that's 294 small numbers multiplied together. The answer has more than 1,100 zeros after the decimal point. Trouble: ordinary computer numbers can't go below about $10^{-308}$ (a decimal point followed by 307 zeros and then a 1). Anything smaller quietly becomes exactly 0. Then every key scores 0, and you can't tell any of them apart.

The fix is a tool mathematicians use all the time: the **logarithm**, or **log** for short.

![The numbers 1, 0.1, 0.01, 0.001 and so on, with their logs 0, -1, -2, -3 below them, and the rule that multiplying 0.001 by 0.01 is the same as adding -3 and -2.](figures/08-powers-of-ten.png)

Here's the whole idea. The log of a number counts **how many times you multiply by 10** to get it.

- $\log_{10} 1000 = 3$, because $10 \times 10 \times 10 = 1000$.
- $\log_{10} 1 = 0$, because you multiply by 10 zero times.
- For numbers smaller than 1, you divide instead, and the count goes negative: $\log_{10} 0.001 = -3$, because $1 \div 10 \div 10 \div 10 = 0.001$.
- Numbers in between have logs in between. THEW's probability, 0.00089, is a bit less than 0.001, so its log is a bit less than -3. It's -3.05.

The little 10 in $\log_{10}$ just says "we're counting tens". Now the magic: multiplying two numbers is the same as **adding** their logs. Try it: $0.001 \times 0.01 = 0.00001$. Count the tens: $(-3) + (-2) = -5$, and sure enough $\log_{10} 0.00001 = -5$. In symbols:

$$\log_{10}(a \times b) = \log_{10} a + \log_{10} b$$

So instead of multiplying 294 tiny probabilities (and getting a number too small to store), we add 294 logs and get an ordinary number like -1187. Every probability is less than 1, so every log is negative, and so is the total. A bigger probability means a log closer to zero, so **closer to zero is more English**.

One snag. A quadgram that never appeared in the books has probability 0, and $\log_{10} 0$ doesn't exist (you'd have to divide by 10 forever). So we pretend each unseen quadgram appeared a tenth of a time. In our table that gives a floor of -7.68, about 1 chance in 48 million.

## The grown-up version

### The fitness score

Write the text as letters, and call its quadgrams $q_1, q_2, q_3, \dots$ (the first four letters, then letters 2 to 5, and so on). A text of $n$ letters has $n - 3$ of them. Write $p(q)$ for the probability of quadgram $q$ in the big books. The **fitness** of the text is

$$F = \sum_{i=1}^{n-3} \log_{10} p(q_i)$$

The symbol $\sum$ is a capital Greek S, for "sum". It tells you to let $i$ run from 1 up to $n-3$. Each time, work out $\log_{10} p(q_i)$. Then add up everything you got. It's just shorthand for $\log_{10} p(q_1) + \log_{10} p(q_2) + \dots + \log_{10} p(q_{n-3})$.

Longer texts have more terms, so their totals are bigger negative numbers. To compare texts of different lengths, divide by the number of quadgrams. English averages about -4 per quadgram. Random letters average about -7.

### Hill climbing

A **key** is whatever the cipher needs. For substitution, it's a scrambled alphabet saying which plain letter each cipher letter stands for. The **search space** is the set of all keys. For substitution there are $26! = 26 \times 25 \times 24 \times \dots \times 2 \times 1$, about $4 \times 10^{26}$ of them (the "!" is read "factorial"). Check a billion keys a second and you'd need about 13 billion years, nearly the age of the universe. A **move** is a small change to a key. Here, it's swapping two letters.

1. Start with a random key. Decrypt with it and score the result.
2. Make a move: swap two letters of the key at random.
3. Decrypt and score again. If the score went **up**, keep the new key. If not, undo the swap.
4. Go back to step 2. Stop when thousands of moves in a row haven't helped.

The final key is a **local maximum**: no single swap can improve it. If you're lucky, it's the real key.

### Local maxima and random restarts

Picture all possible keys spread out as a landscape, where the height of the ground is the score. Hill climbing is a walker in thick fog. They can only feel the slope under their feet, and they only ever step uphill.

![A landscape of scores over all possible keys, with two small hills marked "stuck" and one tall mountain marked "the real answer". A climber who starts between the small hills and only walks uphill ends on a small hilltop.](figures/08-landscape.png)

Every hilltop feels like the top, because every step from it goes down. A small hilltop is a **local maximum**, a key that looks right "nearby" but decrypts to nonsense. The tallest peak, the real key, is the **global maximum**. The simplest cure is to **restart**. Run the climb again from a different random key, several times, and keep the best result.

### Simulated annealing

A smarter cure lets the walker take a few downhill steps, especially early on, so they can wander off a small hill and find a bigger one. The name comes from blacksmiths. When they **anneal** metal they heat it and let it cool slowly, so the atoms can shuffle into a strong arrangement before they freeze in place. **Simulated annealing** copies that.

It keeps a number called the **temperature**, $T$, which starts high and drops a little after every move. A better key is always kept. A worse key is sometimes kept, with a chance that depends on how much worse it is and how hot things are. Write $\Delta$ (the Greek capital "delta", meaning "change") for the new score minus the old score. For a worse key $\Delta$ is negative, and the chance of keeping it is

$$P = 10^{\Delta / T}$$

For example, at $T = 30$ a move that is 30 points worse has $\Delta / T = -1$, so $P = 10^{-1} = 0.1$. It's kept 1 time in 10. Later, at $T = 3$, the same move has $\Delta / T = -10$, so $P = 10^{-10}$, which is practically never. Hot means adventurous, cold means careful. By the end it behaves like plain hill climbing.

## A worked example

Here's the start of a ciphertext made with a simple substitution (297 letters in all, spaces and punctuation removed).

```
ZITGS RSOUI ZIGXL TATTH TKIQR ATHZQ ROQKN YGKYG KZNNT QKLTC
TKNFO UIZIT VKGZT RGVFZ ITVTQ ZITKZ ITLIO HLZIQ ZHQLL TRQFR ...
```

**Step 1. Score the ciphertext as it is.** Read as if it were plain English, it scores -2160.2. That's -7.35 per quadgram, which is gibberish, as expected. The real message (which the computer doesn't know) scores -1186.9, or -4.04 per quadgram.

**Step 2. Climb.** The program starts from a random key (score -2110.5) and tries one random swap per iteration. Here's a real moment from the run. At iteration 1000 the score is -1307.0, and the decryption begins like this:

```
theofdfichthouseleeperhadleptadiarkgorgort...
```

Some moves it might try:

| Swap these plain letters | New score | Change | Kept? |
|---|---|---|---|
| k and y | -1288.3 | +18.7 | yes |
| g and f | -1286.7 | +20.3 | yes |
| l and k | -1302.9 | +4.1 | yes |
| e and t | -1764.0 | -456.9 | no |

Swapping e and t would wreck every THE, so the score falls off a cliff. Swapping g and f turns `gorgort` into `forfort`, part of "for forty", and the score jumps.

**Step 3. Watch the score.** The program ran 6 climbs (restarts) of 4,000 iterations each. Two of them reached exactly -1186.9 and read `theoldlighthousekeeperhadkeptadiaryforfortyyears...`. The other four stopped on lower hills, between -1597 and -1734.

![Score against iteration for six restarts of hill climbing on the same substitution ciphertext: two climb all the way to the score of the real message, about -1187, while four flatten out between about -1600 and -1730 and never improve again.](figures/08-climb-run.png)

One of the stuck climbs ended on `ewaobtbhdwewoulacaapanwitcapeithingfonfon...`, scoring -1597.1. Look closely and you'll see bits of English (`ing`, `with`), but in the wrong places. No single swap fixes it. It would need several swaps at once, and each one on its own makes the score worse. That's a local maximum.

**Step 4. Try annealing.** Same ciphertext, now with simulated annealing (temperature lowered smoothly from 30 to 0.3 over 8,000 iterations). It solved it in one go. In the picture you can see the score wobble down as well as up while it's hot.

![Simulated annealing on the same ciphertext: the score zigzags up and down early while the temperature (orange curve) is high, then settles and climbs to the score of the real message once the temperature drops.](figures/08-annealing.png)

For a fair contest, the program then gave each method 30 fresh random starts of 8,000 iterations. Plain hill climbing found the message 8 times out of 30. Simulated annealing found it 22 times. Neither is magic. They're both walkers in fog, following different rules.

## How it extends to other ciphers

Here's the best part. Only two things change from cipher to cipher: **what a key looks like** and **what a move is**. The score stays the same.

- **Columnar or block transposition.** The key is an order of columns, such as 3-1-4-0-2. Moves: swap two columns, or lift a run of neighboring columns and put it somewhere else (a run that is already in the right order should move as one piece). Try each possible width in turn (Guide 07, Transposition detective work).
- **Playfair.** The key is a 5x5 square of letters (Guide 09). Moves: swap two letters, swap two rows or two columns, or flip the square. The landscape is very bumpy, so annealing works much better than plain climbing, and it needs about 100 letters or more.
- **Anything new.** If someone invents a cipher you've never seen, ask two questions. What's the key? And what's a small change to it? Answer both, and you can climb.

> **In the app:** The app has no hill climber. In [Substitution](https://apps.thorwhalen.com/cryptology/#/workbench/substitution) you do by hand what a climber does: try a change to the key, and keep it if more of the text reads as English.

## When to try it

- You have identified a cipher with a key too big to try in full (substitution, transposition, Playfair).
- You have at least about 100 letters. Around 200 or more is comfortable.
- You have a few candidate decryptions and want the computer to rank them: score them all.

**When not to:** when the key space is small (just try every key), when a smarter method exists (IoC for Vigenère, a crib for Hill), or when the text is very short.

## Traps and tips

- **Short texts fool the score.** With 40 letters, a wrong key can score better than the right one. The real message only wins when there's enough text for the patterns to show.
- **Unusual text scores badly.** A message full of names, foreign words or a deliberate trick (like never using the letter E) is less "English" than the books, so the climber may prefer a wrong key. If a solve is nearly readable, finish it by hand.
- **Nearly right is a great place to be.** A decryption like `theoldlichthouse` tells you exactly which swap to make next. Humans are very good at the last few letters.
- **Restart before you worry.** If the result isn't readable, the climb probably stopped on a small hill. Run it again from a new random key before you suspect the cipher type.
- **Compare like with like.** Only compare totals for texts of the same length, or use the average per quadgram.
- **Strip everything but letters** before scoring, or make sure spaces and punctuation are handled the same way everywhere.
- **A score that never gets near English** (stuck around -6 per quadgram whatever you do) usually means you've guessed the wrong cipher type. More restarts won't help.

## By hand or by computer

This guide is about what computers do, so here's the honest answer. Do one or two steps by hand to see the idea, then let a program run the thousands. Do each job by hand two or three times, on short texts and on different days, so you know what it involves. Then hand the chore over and keep the judging (the chapter *Brain, pencil or computer?* explains why, and what each choice gains and costs[^g08-why]). Times are rough, for a practiced reader and a ciphertext of about 300 letters.

| Job | By hand | Learn with | Just do it |
|---|---|---|---|
| Score one text with quadgrams | 20 minutes or more | n/a | CrypTool 2[^g08-cryptool2] |
| One hill-climbing step: swap two letters and rescore | 5 to 10 minutes | Substitution[^g08-substitution], substitution sheet[^g08-sheet-substitution] | n/a |
| A full hill climb or simulated annealing | thousands of steps: impossible by hand | n/a | quipqiup[^g08-quipqiup], Guballa[^g08-guballa-sub], CrypTool 2[^g08-cryptool2] |

Each job in this table is a line or two of Python. See With Python, below.

[^g08-why]: [Brain, pencil or computer?](https://apps.thorwhalen.com/cryptology/#/guides/00-brain-pencil-or-computer), the chapter before Guide 1.
[^g08-cryptool2]: CrypTool 2, a free learning environment with real attacks (Windows): [cryptool.org/en/ct2](https://www.cryptool.org/en/ct2/).
[^g08-substitution]: Substitution, in the cryptology app: [apps.thorwhalen.com/cryptology/#/workbench/substitution](https://apps.thorwhalen.com/cryptology/#/workbench/substitution). You choose the letters; it fills in the text.
[^g08-sheet-substitution]: Substitution key and partial decrypt, a spreadsheet: [apps.thorwhalen.com/cryptology/#/tools/sheet-substitution](https://apps.thorwhalen.com/cryptology/#/tools/sheet-substitution), to copy into Google Sheets or download for Excel.
[^g08-quipqiup]: quipqiup, a substitution solver: [quipqiup.com](https://quipqiup.com/).
[^g08-guballa-sub]: Guballa's substitution solver: [guballa.de/substitution-solver](https://www.guballa.de/substitution-solver).

## With Python

<!-- cribs-elsewhere: substitute, pick, unpick, columnar_order -->

Here's the "solve" button with its lid off. Inside are a score, a move, a rule for keeping moves, and one function that climbs with any of them.

First the score. `log10`, from the `math` module, counts the tens for you. `log10(1000)` is 3.0 and `log10(0.001)` is -3.0.

<!-- cribs: make_scores -->

`make_scores` is how a quadgram table is made. It counts every quadgram of a long sample text with `Counter`, turns each count into a share of the total, and keeps its log. The second thing it gives back is the floor, the log of a tenth of a quadgram, for the ones never seen.

<!-- cribs: QUADGRAMS, FLOOR -->

`QUADGRAMS` and `FLOOR` come with the package: the same recipe on the novels this guide counted, keeping only the quadgrams seen at least twice. Opening a file isn't codebreaking, so we'll skip how it's read.

<!-- cribs: fitness -->

`fitness` is the formula $F$ in one line: look up every quadgram, take the floor for unseen ones, and add.

Then the move. `sample(key, 2)`, from the `random` module, picks two different letters of the key at random.

<!-- cribs: swapped -->

`swapped` swaps those two letters everywhere in the key with `str.maketrans`, the same trick as `substitute` (Guide 02).

Then the rule. A rule looks at the change in score and at how far along the climb is (`progress`, from 0 at the start to 1 at the end), and says keep or not.

<!-- cribs: uphill, annealing -->

`uphill` keeps only improvements. `annealing` cools from `hot` to `cold` as the climb goes on, and also keeps a worse key when `random()` (a random number between 0 and 1) falls below $10^{\Delta / T}$, the guide's chance $P$.

<!-- cribs: climb -->

`climb` is the four steps of "Hill climbing". The decryption, the move and the rule are its arguments. (Yes, you can hand a function to another function, like any other value.) That's this guide's big sentence in code: only what a key looks like and what a move is change from cipher to cipher. Hill climbing and annealing are one function with two rules.

Here are the scores from "Why it works":

```python
import cribs
print(round(cribs.QUADGRAMS["THEW"], 2), round(cribs.FLOOR, 2))
print(round(cribs.fitness("THEWINDBLEW"), 2))
print(round(cribs.fitness("WTNHBIEDLWE"), 2))
```

Now the lighthouse keeper's 297 letters. For substitution the key is the cipher alphabet, and decrypting swaps it back to the plain one. `"".join(random.sample(cribs.ALPHABET, 26))` is a random starting key, and `for _ in range(6)` repeats six times: the `_` says we never need the counter.

```python
import cribs
import random
t = cribs.letters("""
ZITGS RSOUI ZIGXL TATTH TKIQR ATHZQ ROQKN YGKYG KZNNT QKLTC
TKNFO UIZIT VKGZT RGVFZ ITVTQ ZITKZ ITLIO HLZIQ ZHQLL TRQFR
ZITLZ KQFUT SOUIZ LITLG DTZOD TLLQV YQKGX ZQZLT QVITF ITROT
RIOLU KQFRR QXUIZ TKYGX FRZIT ROQKN OFQSG EATRE ITLZD GLZGY
OZVQL GKROF QKNWX ZZITS QLZZT FHQUT LVTKT VKOZZ TFOFQ EGRTL
ITIQR FTCTK LTTFW TYGKT QFRLI TVQLL XKTZI TNIOR QLTEK TZ""")
def decrypt(text, key):
    return cribs.substitute(text, key, cribs.ALPHABET)
print(round(cribs.fitness(t), 1))
for _ in range(6):
    start = "".join(random.sample(cribs.ALPHABET, 26))
    key, score = cribs.climb(t, decrypt, start)
    print(round(score, 1), decrypt(t, key)[:30])
```

This takes a few seconds. Every climb starts somewhere random, so your results will differ from the ones printed here. Over many runs, about one climb in four reaches about -1187 and reads `THEOLDLIGHTHOUSE`, and the rest stop on lower hills. If none of your six got there, run the block again. Annealing, with twice the steps, gets there about two runs in three, like the guide's 22 of 30. Stopped short? Run it again:

```python
import cribs
start = "".join(random.sample(cribs.ALPHABET, 26))
key, score = cribs.climb(t, decrypt, start,
                         accept=cribs.annealing, steps=8000)
print(round(score, 1), decrypt(t, key)[:30])
```

Its temperatures, 30 down to 0.3, suit about 300 letters. A much longer text needs a hotter start, which is why `hot` is an argument.

**Other ciphers, and a cryptography corner.** Decrypt with the sender's key (the letters of a keyboard, row by row), scramble the result with a columnar transposition, and climb that with the same `climb`. Only the decryption changes. A column order written as letters, `"ABCDEFG"`, lets `swapped` work unchanged.

```python
import cribs
plain = decrypt(t, "QWERTYUIOPASDFGHJKLZXCVBNM")
order = cribs.columnar_order(len(plain), "PLANETS")
scrambled = cribs.pick(plain, order)
def unscramble(text, key):
    return cribs.unpick(text, cribs.columnar_order(len(text), key))
tries = [cribs.climb(scrambled, unscramble, "ABCDEFG", steps=500)
         for _ in range(5)]
key, score = max(tries, key=lambda pair: pair[1])
print(key, unscramble(scrambled, key)[:30])
```

One climb alone often stops on a near miss that reads the message shifted by a column or two: a run of columns already in the right order that single swaps cannot move as one piece. Five restarts and `max` nearly always find the real order, a key whose letters sort the same way as PLANETS.

**Your turn.** Score `THEOLDLICHTHOUSE` and `THEOLDLIGHTHOUSE` with `cribs.fitness`. Which is closer to zero, and by about how much?

Run all of this in the [Colab notebook for this guide](https://colab.research.google.com/github/thorwhalen/cryptology/blob/main/python/notebooks/book-08-scoring-and-hill-climbing.ipynb). The app has no lesson on climbing yet.

## Try it yourself

1. Using the idea "count the tens": what is $\log_{10} 100$? What is $\log_{10} 0.0001$? Use logs to find $0.01 \times 0.001 \times 0.1$.
2. The quadgrams of THEWIND are THEW (-3.05), HEWI (-3.67), EWIN (-3.86) and WIND (-3.72). What is the fitness of THEWIND? What is its average per quadgram?
3. In simulated annealing with $P = 10^{\Delta/T}$: at temperature $T = 10$, what is the chance of keeping a move that is 20 points worse? What about at $T = 20$? At $T = 40$?
4. A friend runs a hill climber on a 30-letter substitution cipher and gets a perfectly readable but wrong answer. How is that possible?

> **In the app:** [Substitution without word breaks](https://apps.thorwhalen.com/cryptology/#/ex/substitution-blocks/1) is the kind of text a hill climber is built for. Solve one by hand, and notice which steps you would hand to a computer.

## Answers

1. $\log_{10} 100 = 2$ (two tens). $\log_{10} 0.0001 = -4$ (divide by 10 four times). For the product, add the logs: $(-2) + (-3) + (-1) = -6$, so the answer is $0.000001$.
2. $-3.05 - 3.67 - 3.86 - 3.72 = -14.30$. There are 4 quadgrams, so the average is $-14.30 \div 4 = -3.575$, about -3.58: very English.
3. At $T = 10$: $\Delta / T = -20 / 10 = -2$, so $P = 10^{-2} = 0.01$, or 1 in 100. At $T = 20$: $-1$, so 1 in 10. At $T = 40$: $-0.5$, so $P = 10^{-0.5} \approx 0.32$, about 1 in 3.
4. A short text has few quadgrams, so many different keys can turn it into something English-looking. With only 30 letters there may be a wrong key whose decryption scores higher than the real message, and the climber has no way to know which one the sender meant. More text, or a crib, settles it.

**Your turn (With Python).** `THEOLDLIGHTHOUSE` scores about -49.5 and `THEOLDLICHTHOUSE` about -53.9: the right spelling is closer to zero by about 4.4. One letter put right changes four quadgrams, which is why a nearly right decryption keeps climbing.

## Words to know

- **Quadgram**: a group of four letters in a row, such as TION.
- **Fitness (score)**: a number saying how English a text looks; here, the sum of the logs of its quadgram probabilities. Closer to zero is better.
- **Probability**: how often something happens, as a fraction of all the times it could.
- **Logarithm ($\log_{10}$)**: how many times you multiply (or, if negative, divide) by 10 to get a number.
- **Key space (search space)**: the set of all possible keys.
- **Move**: a small change to a key, such as swapping two letters.
- **Hill climbing**: keep making moves, keeping only the ones that raise the score.
- **Local maximum**: a key that no single move can improve, but that is not the best key.
- **Random restart**: starting the climb again from a new random key.
- **Simulated annealing**: hill climbing that sometimes keeps worse keys, more often while the "temperature" is high.
- **Temperature**: the number in simulated annealing that controls how often worse moves are accepted. It starts high and falls.

## Going further

- Video: [Hill Climbing Algorithm & Artificial Intelligence](https://www.youtube.com/watch?v=oSdPmxRCWws), Computerphile, 7 minutes (the idea in general).
- Video: [Basics of Cryptology, Part 8: Hill Climbing](https://www.youtube.com/watch?v=RB5rDdEAF7U), Cryptography for Everybody (CrypTool), 22 minutes (for strong readers and adults).
- [Practical Cryptography: quadgram statistics as a fitness measure](http://practicalcryptography.com/cryptanalysis/text-characterisation/quadgrams/) (with a downloadable quadgram table)
- [Practical Cryptography: breaking a substitution cipher by hill climbing](http://practicalcryptography.com/cryptanalysis/stochastic-searching/cryptanalysis-simple-substitution-cipher/)
- The chapter *AI as a codebreaker*, after the guides: what today's AI chatbots and agents can do with ciphers, measured.
- [Wikipedia: Hill climbing](https://en.wikipedia.org/wiki/Hill_climbing)
- [Wikipedia: Simulated annealing](https://en.wikipedia.org/wiki/Simulated_annealing)
- [Wikipedia: Logarithm](https://en.wikipedia.org/wiki/Logarithm)
- Simon Singh, *The Code Book* (1999), for the history of the ciphers these methods break.
- [The National Cipher Challenge](https://www.cipherchallenge.org/) for practice ciphertexts of every kind.
