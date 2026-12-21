# 1. Languages, Kleene star, recursive definitions, regular expressions

Cohen ch. 2–4 · Lectures 1–7 · Midterm Q1 and Q2(a) came from here.

## 1.1 Vocabulary you must be able to define

| Term | Meaning | Example |
|---|---|---|
| Alphabet Σ | Finite set of letters | Σ = {a, b} |
| String / word | Finite sequence of letters | `abba` |
| Λ (lambda, also ε) | The empty string, length 0 | Λ·w = w |
| length(w) | Number of letters | length(aba) = 3, length(Λ) = 0 |
| reverse(w) | w written backwards | reverse(abb) = bba |
| Language | A set of words over Σ | EVEN-LENGTH, PALINDROME |
| PALINDROME | Words with w = reverse(w) | Λ, a, aba, abba |
| Concatenation | xy = x followed by y | (ab)(ba) = abba |
| ∅ vs {Λ} | ∅ has no words; {Λ} has one word (the empty one) | ∅* = {Λ} |

Teacher's method for listing a language: **list words in "truth-table order"** (length 0, then 1, then 2 … and inside each length in alphabetical/binary order), ticking the ones that belong. Example: "start and end with the same letter" → {Λ?, a, b, aa, bb, aaa, aba, bab, bbb, …}. (Whether Λ counts depends on the wording; say which you chose.)

## 1.2 Kleene star and plus

- **S\*** = all concatenations of **zero or more** words from S. Always contains Λ.
- **S⁺** = all concatenations of **one or more** words from S. Contains Λ only if Λ ∈ S.
- Σ\* = every string over Σ.
- Useful facts: (S\*)\* = S\*; S⁺ = S·S\*; if Λ ∈ S then S⁺ = S\*.

### How to answer "find S\* and describe the language" (Midterm Q1a, 2 marks)

**Q: S = {aa, ab}. Find S\* and describe it.**

1. List by number of factors:
   - 0 factors: Λ
   - 1 factor: aa, ab
   - 2 factors: aaaa, aaab, abaa, abab
   - 3 factors: aaaaaa, aaaaab, aaabaa, aaabab, abaaaa, abaaab, ababaa, ababab …
2. S\* = {Λ, aa, ab, aaaa, aaab, abaa, abab, aaaaaa, …}
3. Look for the pattern: every factor is "a followed by any letter".
4. **Description:** all strings of **even length** in which **every letter in an odd position (1st, 3rd, 5th, …) is `a`**; the even positions can be a or b. Equivalently, the string never has `b` in an odd position. RE: (aa + ab)\* = (a(a + b))\*.  ✅ checked by script.

### Other classic S\* questions (Assignment 1 = Cohen ch. 2 problems)

| S | What S\* is | Watch out |
|---|---|---|
| {a, b} | all strings; 2ⁿ words of length n | |
| {aa, b} | strings where a's come in even-length runs (clumps) | words of length n follow Fibonacci: 1, 1, 2, 3, 5, 8 … (length 4: 5 words, length 5: 8, length 6: 13) |
| {ab, ba} | even-length strings made of ab/ba blocks; can't contain aaa or bbb | smallest word not in S\*: `a` (and smallest even one: `aa`) |
| {a, ab, ba} | every b must sit in its own factor next to an a (ab or ba) | not the same as "no bbb": abba = ab·ba is in, but bb and abb have no bbb and are still out |
| {aa, aba, baa} | every word has an even number of a's | aabaa = aa·baa |
| {aa, ab, ba, bb} | all even-length strings | |
| {xx, xxx} | xⁿ for every n ≥ 2 (and Λ) | count factorizations = number of ways to write n as sums of 2's and 3's (order matters) |

**Proving a word is in S\*:** show the factoring, e.g. abbabaabab with S = {a, bb, bab, abaab}: a·bb·abaab·… try every split from the left; if one split fails, back-track (Assignment 1 Q19 shows greedy "longest first" can fail).

## 1.3 Recursive definitions (Midterm Q1b, 3 marks)

A recursive definition has three parts:
1. **Rule 1 (base):** some specific words are in L.
2. **Rule 2 (step):** if w is in L, then these new words built from w are in L.
3. **Rule 3 (closure):** nothing else is in L.

**Q: Define recursively the language of even-length strings over {a, b}.**
- Rule 1: Λ is in EVEN-LENGTH.
- Rule 2: If w is in EVEN-LENGTH, then so are waa, wab, wba, wbb.
- Rule 3: No other strings are in EVEN-LENGTH.

Show it works: Λ → ab (rule 2) → abba (rule 2). Every rule-2 step adds 2 letters, so lengths stay even, and every even string can be built 2 letters at a time.

More you should be able to write:

| Language | Base | Step |
|---|---|---|
| EVEN numbers | 2 ∈ EVEN | x ∈ EVEN ⇒ x + 2 ∈ EVEN |
| Odd-length strings | a, b | w ⇒ waa, wab, wba, wbb |
| aⁿbⁿ (n ≥ 1) | ab | w ⇒ awb |
| PALINDROME | Λ, a, b | w ⇒ awa, bwb |
| Strings starting with a | a | w ⇒ wa, wb |
| Σ\* (Kleene closure) | Λ | w ⇒ wa, wb |
| Positive integers | 1 | x ⇒ x + 1 |
| Arithmetic expressions AE | any number | x, y ∈ AE ⇒ (x), −x, x+y, x−y, x\*y, x/y, x\*\*y |

Using a recursive definition to prove something (Cohen's AE example): "no AE contains the substring `//`" — the base (numbers) has none, and each rule puts an operator only between two AEs, never two in a row.

## 1.4 Regular expressions (Midterm Q2a, 6 marks — 2 marks each)

**Formal definition (learn word for word):**
1. Every letter of Σ, and Λ, is a regular expression.
2. If r₁ and r₂ are REs, so are (r₁), r₁r₂, r₁ + r₂, and r₁\*.
3. Nothing else is a regular expression.

`+` means OR (union), juxtaposition means concatenation, `*` is Kleene star. Precedence: `*` before concatenation before `+`.

### The method for writing an RE
1. Write the shortest words and some medium ones, in order.
2. Ask: what is **forced** (start, end, a required substring) and what is **free** (anything = (a + b)\*)?
3. Build the forced part and put (a + b)\* in the free gaps.
4. For "does NOT contain …" questions, build an RE out of **safe blocks** (pieces that can't create the forbidden pattern) and add a safe tail.
5. **Test**: check 2–3 words that must be in, and 2–3 that must be out (especially Λ and the shortest words).

### Library of standard answers (✅ = checked by script on all strings to length 9–10)

| Language over {a, b} | RE |
|---|---|
| All strings | (a + b)\* |
| Contains aa | (a + b)\*aa(a + b)\* ✅ |
| Does not contain aa | (b + ab)\*(Λ + a) ✅ |
| Starts with a | a(a + b)\* |
| Ends with b | (a + b)\*b |
| Second letter is b | (a + b)b(a + b)\* ✅ |
| Next-to-last letter is a | (a + b)\*a(a + b) ✅ |
| Starts and ends with the same letter | a + b + a(a + b)\*a + b(a + b)\*b ✅ |
| Contains both a and b | (a + b)\*(ab + ba)(a + b)\* ✅ |
| Even length | ((a + b)(a + b))\* |
| Odd length | (a + b)((a + b)(a + b))\* ✅ |
| Exactly one a | b\*ab\* ✅ |
| At most one a | b\*(Λ + a)b\* ✅ |
| At least one a | (a + b)\*a(a + b)\* |
| Even number of b's | a\*(ba\*ba\*)\*  or  (a + ba\*b)\* ✅ |
| Odd number of a's | b\*a b\*(ab\*ab\*)\* |
| Number of a's divisible by 3 | (b\*ab\*ab\*ab\*)\*b\* ✅ |
| Does not end in ba | Λ + a + b + (a + b)\*(aa + ab + bb) ✅ |
| EVEN-EVEN (even a's and even b's) | (aa + bb + (ab + ba)(aa + bb)\*(ab + ba))\* ✅ |

### Midterm Q2a solved (all ✅)

**1. Over {a, b, c}, words that do not contain bb.**
Safe blocks: `a`, `c`, and a `b` that is immediately followed by a non-b (`ba`, `bc`). A single b may also end the word.
**(a + c + ba + bc)\*(Λ + b)**

**2. Over {a, b, c}, words that start with aa or bb and do not end in a double letter (aa, bb, cc).**
The word `aa` itself ends in a double letter, so it is excluded. Length-3 words share letters between the start and the end, so treat them separately:
**aa(b + c) + bb(a + c) + (aa + bb)(a + b + c)\*(ab + ac + ba + bc + ca + cb)**

**3. Over {a, b}, an even number of b's.**  **a\*(ba\*ba\*)\***  (Λ and all-a words have zero b's, which is even.)

### RE identities (Assignment 2 = Cohen ch. 4 problems)
- (a\*b)\*a\* = a\*(ba\*)\* = (a + b)\*  ✅
- (R\*S)\*R\* = R\*(SR\*)\* for any REs R, S  ✅ (e.g. R = a + bb, S = ba\*)
- (a + b)\* = (a\* + b\*)\* = (a\*b\*)\* = (a + b\*)\*
- r + r = r, (r\*)\* = r\*, Λ\* = Λ, ∅\* = Λ, rΛ = r, r∅ = ∅
- **Every finite language is regular:** write its words joined by +, e.g. {baa, ab, abb} = baa + ab + abb.

To show two REs are **not** equal, give one word that one generates and the other doesn't. To show they **are** equal, argue each generates the other's words (or convert both to FAs).
