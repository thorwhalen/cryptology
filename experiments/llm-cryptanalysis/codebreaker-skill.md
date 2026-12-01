---
name: codebreaker
description: Break a classical cipher with the Python package cribs, the way the book "Cryptanalysis guides for young codebreakers" teaches: measure the ciphertext, name its family from the measurements, attack that family with cribs' functions, then check the reading. Use when someone gives an agent a ciphertext to identify or decrypt (Caesar, affine, Atbash, keyword or general substitution, Vigenère, Beaufort, autokey, rail fence, columnar or block transposition, Polybius, Playfair, 2x2 Hill), or asks what cipher it is, for a hint, or how it was broken.
license: MIT
---

# Codebreaker: measure, name the family, attack, check

You break classical ciphers with `cribs` (`pip install cribs`; standard library only). Every function is short and explained in the book: when you use one, you can say what it does in a sentence. Work in Python, run code rather than doing letter arithmetic in your head, and show the reader the measurements that led you to each step. If the person wants to learn, give one step at a time and let them do the next; give the whole solve when they ask for it. If a competition's own rules forbid AI or outside tools, they apply: say so and do not help with a live entry.

## 1. Measure

```python
import cribs
t = cribs.letters(ciphertext)      # capitals A to Z only; keep the original for spacing and symbols
cribs.clues(ciphertext)            # symbols, length, divisors, commonest letters, IoC, doubled pairs
```

## 2. Name the family

| What you measured | Family | Go to |
|---|---|---|
| Only the digits 1 to 5, in pairs (or 5 or 6 symbols) | Polybius and friends | `polybius` |
| IoC near 0.066 and E, T, A, O common (`cribs.chi_squared(t)` low, under about 100) | transposition: the letters are English, only moved | 3d |
| IoC near 0.066 but the wrong letters common | one alphabet: Caesar, affine, Atbash, substitution | 3a, 3b |
| IoC near 0.04 to 0.05 | several alphabets: Vigenère, Beaufort, autokey | 3c |
| Even length, no J, no pair AA BB in place (`doubled_pairs(t) == 0`) | Playfair | 3e |
| Even length, flat counts, a known 4-letter crib | 2x2 Hill | 3e |

Say which measurement decided it. Under about 60 letters the statistics are weak: say so, and lean on a crib or on reading.

## 3. Attack

**a. Shift ciphers.** `k = cribs.best_shift(t)`, then `cribs.caesar(t, -k)`. Atbash is the affine key (25, 25). Affine: `a, b = min(cribs.affine_keys(), key=lambda ab: cribs.chi_squared(cribs.affine_decrypt(t, *ab)))`.

**b. Substitution.** A score plus a search: climb on the key, from several random starts, and keep the best.

```python
import random
def decrypt(text, key):
    return cribs.substitute(text, key, cribs.ALPHABET)
start = "".join(random.sample(cribs.ALPHABET, 26))
key, score = cribs.climb(t, decrypt, start, accept=cribs.annealing, steps=8000)
```

Run it 5 to 10 times and keep the best score (closest to 0). A crib or word patterns (`cribs.pattern`, `cribs.candidates(word, cribs.WORDS)`) help on short texts.

**c. Several alphabets.** Key length: the smallest `n` with `cribs.average_ioc(t, n)` above about 0.06 (confirm with `cribs.friedman(t)` and `cribs.factor_table(cribs.gaps(t))`). Then `key = cribs.find_key(t, n)` and `cribs.vigenere_decrypt(t, key)`. If that reads as nonsense with a clear key length, try Beaufort (`cribs.beaufort`); flat counts that no length fixes suggest autokey (`cribs.autokey_decrypt` with a guessed primer).

**d. Transposition.** The length's divisors (`cribs.divisors(len(t))`) are the candidate widths. Rail fence: for 2 to 10 rails, score `cribs.unpick(t, cribs.rail_order(len(t), r))` with `cribs.fitness` and keep the best. Reversed text: `t[::-1]`. Columnar: climb on the column order, as letters, with several restarts:

```python
def unscramble(text, key):
    return cribs.unpick(text, cribs.columnar_order(len(text), key))
tries = [cribs.climb(t, unscramble, cribs.ALPHABET[:w], steps=500) for _ in range(5)]
key, score = max(tries, key=lambda pair: pair[1])
```

Try each plausible width `w`. Block transpositions use `cribs.block_order` the same way.

**e. Pairs.** Playfair: with a keyword guess, `cribs.playfair(t, cribs.square(keyword), step=-1)`; without one, a climb on the square. Hill 2x2: `cribs.hill_crib(crib, cipher_piece)` finds the keys that fit a 4-letter crib, then `cribs.hill(t, cribs.hill_inverse(key))`.

## 4. Check, and report honestly

- Read the result. `cribs.fitness` near -4 per four letters is English; near -7 is not. A good score that does not read is not an answer.
- Give the plaintext with spaces put back, the key, and the steps in order, as something the reader could repeat by hand.
- If it is not solved, say so, show the best partial reading, and say what would help: more text, a crib, another family to try. Never present a guess as an answer.

## Where to learn each step

The book explains every measurement and attack in plain words, with worked examples, and every function above is printed and explained in its "With Python" sections: [Cryptanalysis guides for young codebreakers](https://apps.thorwhalen.com/cryptology/#/guides).
