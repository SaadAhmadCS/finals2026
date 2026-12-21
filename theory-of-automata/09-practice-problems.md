# 9. Practice problems with full solutions

Grouped in the order the final usually asks them. Try each one on paper first, then check. ✅ = answer checked by `verify/checks.py`.

---

## A. Languages, S\*, recursive definitions

**P1.** S = {b, aa}. List the words of S\* up to length 4. How many words of length 6?
> Up to length 4: **Λ, b, aa, bb, aab, baa, bbb, aaaa, aabb, baab, bbaa, bbbb** (an a can never stand alone, so abba is out). The counts by length follow Fibonacci (1, 1, 2, 3, 5, 8, 13), so there are **13** words of length 6 ✅. Description: all strings in which the a's come in runs of even length.

**P2.** S = {ab, ba}. Can a word of S\* contain aaa? Give the smallest string of even length not in S\*.
> No: each block has one a and one b, so at most two a's can touch (…ba·ab…). Smallest even-length string not in S\*: **aa**.

**P3.** Give a recursive definition of the strings over {a, b} that contain aa.
> Rule 1: aa ∈ L. Rule 2: if w ∈ L then aw, bw, wa, wb ∈ L. Rule 3: nothing else ✅.

---

## B. Regular expressions

**P4.** Write REs (over {a, b} unless stated):

| | Language | RE |
|---|---|---|
| a | exactly two b's | a\*ba\*ba\* ✅ |
| b | at least two a's | (a + b)\*a(a + b)\*a(a + b)\* ✅ |
| c | no substring ab | b\*a\* ✅ |
| d | every a is immediately followed by bb | (b + abb)\* ✅ |
| e | over {a,b,c}, exactly one c | (a + b)\*c(a + b)\* ✅ |
| f | ends in a double letter | (a + b)\*(aa + bb) ✅ |
| g | does not contain bbb | (a + ba + bba)\*(Λ + b + bb) ✅ |

---

## C. DFA design

**P5.** Build DFAs (start = state listed first; + = final).

a. **Ends in abb** ✅ — remember how much of abb the input ends with.

| | a | b |
|---|---|---|
| −0 | 1 | 0 |
| 1 (ends a) | 1 | 2 |
| 2 (ends ab) | 1 | 3 |
| +3 (ends abb) | 1 | 0 |

b. **Contains abb** ✅ — same, but state 3 loops on a, b forever.

c. **Length mod 3 = 1** ✅: 0 → 1 → 2 → 0 on any letter; final 1.

d. **Odd a's AND even b's** ✅: EVEN-EVEN's four states (EE, OE, EO, OO); final only OE.

e. **Binary numbers divisible by 3** ✅ (state = value mod 3; reading bit x sends r to 2r + x mod 3):

| | 0 | 1 |
|---|---|---|
| ±0 | 0 | 1 |
| 1 | 2 | 0 |
| 2 | 1 | 2 |

---

## D. FA / TG → RE, and Kleene constructions

**P6.** Convert the "ends in ab" FA to an RE by state elimination. FA: q0 –a→ q1, q0 –b→ q0; q1 –a→ q1, q1 –b→ q2(+); q2 –a→ q1, q2 –b→ q0.
> Add − –Λ→ q0 and q2 –Λ→ +.
> Eliminate q2: q1 –ba→ q1 (new loop), q1 –bb→ q0, q1 –b→ +.
> Eliminate q1 (loop a + ba): q0 –a(a + ba)\*bb→ q0, q0 –a(a + ba)\*b→ +.
> Eliminate q0 (loop b + a(a + ba)\*bb):
> **RE = (b + a(a + ba)\*bb)\* a(a + ba)\*b** — equal to (a + b)\*ab ✅.

**P7.** Build the union of FA₁ = "contains aa" (x₁ −, x₂, x₃ +) and FA₂ = "ends in b" (y₁ −, y₂ +) with z-states.

| z | pair | a | b | |
|---|---|---|---|---|
| −z1 | x₁,y₁ | z2 | z3 | |
| z2 | x₂,y₁ | z4 | z3 | |
| +z3 | x₁,y₂ | z2 | z3 | (y₂) |
| +z4 | x₃,y₁ | z4 | z5 | (x₃) |
| +z5 | x₃,y₂ | z4 | z5 | |
✅ For **intersection**, only z5 would be final.

---

## E. NFA → DFA

**P8a.** NFA: 1 –a,b→ 1, 1 –a→ 2, 2 –b→ 3(+). ✅

| | a | b |
|---|---|---|
| → {1} | {1,2} | {1} |
| {1,2} | {1,2} | {1,3} |
| + {1,3} | {1,2} | {1} |

**P8b.** NFA with Λ: q0 loops on a, q0 –Λ→ q1, q1 loops on b, q1 –a→ q2(+). (Language a\*b\*a.) ✅

| | a | b |
|---|---|---|
| → {q0,q1} (closure of q0) | {q0,q1,q2} | {q1} |
| + {q0,q1,q2} | {q0,q1,q2} | {q1} |
| {q1} | {q2} | {q1} |
| + {q2} | ∅ | ∅ |
| ∅ | ∅ | ∅ |

---

## F. Moore and Mealy

**P9a. Moore → Mealy.** Moore: q0 (output 0) and q1 (output 1); from either state, a → q1 and b → q0.
> Mealy: same two states; every a-edge prints 1, every b-edge prints 0 (output of the state entered).

**P9b. Mealy → Moore.** Mealy "bb detector": A: a/0 → A, b/0 → B; B: a/0 → A, b/1 → B.
> Edges into A print only 0 ⇒ A keeps output 0. Edges into B print 0 (from A) and 1 (from B) ⇒ split B⁰, B¹.
> Moore: A (0): a→A, b→B⁰; B⁰ (0): a→A, b→B¹; B¹ (1): a→A, b→B¹ ✅.

**P10. Circuit.** new A = input OR old B; new B = old A; output = input XOR old A. Build the Mealy machine.

| State (A,B) | input 0 | input 1 |
|---|---|---|
| q0 (0,0) | q0 / 0 | q2 / 1 |
| q1 (0,1) | q2 / 0 | q2 / 1 |
| q2 (1,0) | q1 / 1 | q3 / 0 |
| q3 (1,1) | q3 / 1 | q3 / 0 |
✅ (e.g. q1, input 0: new A = 0 OR 1 = 1, new B = 0 ⇒ q2; output 0 XOR 0 = 0)

---

## G. CFGs, trees, ambiguity, CNF

**P11.** Write CFGs.
| | Language | CFG |
|---|---|---|
| a | aⁿbᵐcⁿ | S → aSc \| B ; B → bB \| Λ ✅ |
| b | aⁿbᵐ, m ≥ n | S → aSb \| B ; B → bB \| Λ ✅ |
| c | aⁱbʲ, i ≠ j | S → aSb \| aA \| bB ; A → aA \| Λ ; B → bB \| Λ ✅ |
| d | wcw^R over {a,b} | S → aSa \| bSb \| c ✅ |

**P12.** Using S → aB \| bA, A → a \| aS \| bAA, B → b \| bS \| aBB, give a leftmost derivation of aabbba.
> S ⇒ aB ⇒ aaBB ⇒ aabB ⇒ aabbS ⇒ aabbbA ⇒ aabbba.
> (Productions used: S→aB, B→aBB, B→b, B→bS, S→bA, A→a.)

**P12b.** Show S → SS \| a is ambiguous.
> `aaa` has two trees: S(S(S(a), S(a)), S(a)) and S(S(a), S(S(a), S(a))). Unambiguous version: S → aS \| a.

**P13.** Convert S → aAb \| B ; A → aA \| Λ ; B → bB \| b to CNF.
> Λ: A nullable ⇒ S → aAb \| ab \| B ; A → aA \| a ; B → bB \| b.
> Units: S → B ⇒ S → bB \| b.
> Terminals: X → a, Y → b ⇒ S → XAY \| XY \| YB \| b ; A → XA \| a ; B → YB \| b.
> Long: S → XAY ⇒ S → XZ, Z → AY.
> **CNF:** S → XZ \| XY \| YB \| b ; Z → AY ; A → XA \| a ; B → YB \| b ; X → a ; Y → b ✅

---

## H. PDAs

**P14a.** PDA for aⁿbᵐcⁿ. ✅
> q0 –Λ,Λ→$→ q1; q1 –a,Λ→A→ q1; q1 –Λ→ q2; q2 –b→ q2 (stack untouched); q2 –Λ→ q3; q3 –c,A→Λ→ q3; q3 –Λ,$→Λ→ accept.

**P14b.** PDA for aⁱbʲcᵏ with i = j or j = k (smaller version of the final question). ✅
> Branch 1 (i = j): push A per a, pop per b, need $, then read c's freely.
> Branch 2 (j = k): skip a's, push B per b, pop per c, need $ at the end.

---

## I. Pumping lemma

**P15.** Prove aⁿb²ⁿ is not regular.
> Suppose an FA with N states accepts it. Take w = aᴺb²ᴺ. By the pumping lemma w = xyz with length(xy) ≤ N and y ≠ Λ, so y = aᵏ (k ≥ 1). Then xy²z = aᴺ⁺ᵏb²ᴺ has 2(N + k) ≠ 2N, so it is not in the language. Contradiction.

**P16.** Prove PALINDROME is not regular.
> Take w = aᴺbaᴺ. y lies in the first block of a's: y = aᵏ. xy²z = aᴺ⁺ᵏbaᴺ is not a palindrome. Contradiction.

---

## J. Definitions to rehearse (1 mark each in Q3 i)
FA, DFA vs NFA, TG, GTG, regular expression, Kleene's theorem (3 parts), Moore machine, Mealy machine, CFG, derivation tree, ambiguous grammar, CNF, PDA, Turing machine, pumping lemma, regular vs context-free language. Each answer: one-sentence definition + a tiny example (draw it).
