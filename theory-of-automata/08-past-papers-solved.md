# 8. Past papers, fully solved (same teacher)

Both papers are by Waheed Ahmad Khan. The questions are copied in my own words; every answer is ✅ checked by `verify/checks.py`.

---

## Terminal exam, Spring 2026 (8 Jun 2026) — 3 hours, 50 marks

Mark weights printed on the paper: Q1 (CLO-2) 45%, Q2 (CLO-3) 27%, Q3 (CLO-4) 28%.

### Q1 i. Find the star of the FA and say what language it accepts (5)
FA: x₁ ± –a→ x₂ +, x₁ –b→ x₄; x₂ loops on a, x₂ –b→ x₃ +; x₃ –a,b→ x₄; x₄ loops on a, b (dead).

**Language of the FA:** Λ + aa\* + aa\*b — the empty word, a block of a's, or a block of a's followed by one b.

**Star (closure algorithm, 03-tg-gtg-kleene.md §3.4):**

| z | set | a | b | |
|---|---|---|---|---|
| z1 | {x₁} | z2 | z3 | ± |
| z2 | {x₁,x₂} | z2 | z4 | + |
| z3 | {x₄} | z3 | z3 | dead |
| z4 | {x₁,x₃,x₄} | z5 | z3 | + |
| z5 | {x₁,x₂,x₄} | z5 | z4 | + |

**Language of the star:** (a + ab)\* — Λ, or words that start with a and never contain bb.

### Q1 ii. TG → RE (5)
**a\*(abba + bb + abb)(a + b)\*** — working in 03-tg-gtg-kleene.md §3.3.

### Q1 iii. DFAs (2.5 + 2.5)
1. **1(01 + 10)\* + 0(11 + 10)\*** (answer over {0,1}):

| | 0 | 1 |
|---|---|---|
| −q0 | R | P |
| +P | P0 | P1 |
| P0 | X | P |
| P1 | P | X |
| +R | X | R1 |
| R1 | R | R |
| X (dead) | X | X |

2. **Does not end in aaa or bbb:**

| | a | b |
|---|---|---|
| ±S | A1 | B1 |
| +A1 | A2 | B1 |
| +A2 | A3 | B1 |
| A3 | A3 | B1 |
| +B1 | A1 | B2 |
| +B2 | A1 | B3 |
| B3 | A1 | B3 |

### Q1 iv. Mealy machine for the circuit (5)
Equations: new B = old A; new A = input XOR (old A AND old B); output = NOT(input AND old B).

| State (A,B) | input 0 | input 1 |
|---|---|---|
| q0 (0,0) | q0 / 1 | q2 / 1 |
| q1 (0,1) | q0 / 1 | q2 / 0 |
| q2 (1,0) | q1 / 1 | q3 / 1 |
| q3 (1,1) | q3 / 1 | q1 / 0 |

Show all 8 calculations in the exam (see 05-moore-mealy.md §5.5).

### Q2 i. Convert to CNF (5)
S → ASA \| aA \| aB, A → B \| S, B → b \| Λ ⇒
```
S → AY | SA | AS | XA | XB | a
A → AY | SA | AS | XA | XB | a | b
Y → SA      X → a      B → b
```
Full steps in 06-cfg-trees-ambiguity-cnf.md §6.7.

### Q2 ii. CFGs (10)
1. a\*(ba\*)\*b\*: S → ABC ; A → aA \| Λ ; B → bAB \| Λ ; C → bC \| Λ (this is all of (a + b)\*).
2. Odd number of a's: S → bS \| aT ; T → bT \| aS \| Λ.
3. Star of CFG2: S → XS \| Λ ; X → bX \| aT ; T → bT \| aX \| Λ.
4. Union: S → S₁ \| S₂ with CFG1 renamed to S₁, A₁, B₁, C₁ and CFG2 renamed to S₂, T.

### Q3 i. Define with examples (5): PDA, CNF, Turing machine, pumping lemma, Mealy machine
Model answers: PDA → 07 §7.1, CNF → 06 §6.7, TM → 07 §7.2, pumping lemma → 07 §7.3, Mealy → 05 §5.7. One definition + one small example each (1 mark each), so keep each to 4–5 lines.

### Q3 ii. PDA for aⁱbʲcᵏdˡ, i = j or j = k or i = l (10)
Three nondeterministic branches with a $ bottom marker; full machine and traces in 07 §7.1.

---

## Midterm, Spring 2026 (15 Apr 2026) — 90 minutes, 25 marks

### Q1 a. S = {aa, ab}: find S\* and describe it (2)
S\* = {Λ, aa, ab, aaaa, aaab, abaa, abab, aaaaaa, …} = (aa + ab)\*: all **even-length** strings with **a in every odd position**.

### Q1 b. Recursive definition of even-length strings over {a, b} (3)
Rule 1: Λ ∈ L. Rule 2: if w ∈ L then waa, wab, wba, wbb ∈ L. Rule 3: nothing else is in L.

### Q2 a. Regular expressions (6)
1. Over {a,b,c}, no bb: **(a + c + ba + bc)\*(Λ + b)**
2. Over {a,b,c}, starts with aa or bb and does not end in a double letter: **aa(b + c) + bb(a + c) + (aa + bb)(a + b + c)\*(ab + ac + ba + bc + ca + cb)**
3. Even number of b's: **a\*(ba\*ba\*)\***

### Q2 b. NFA → DFA by the direct method (4)

| DFA state | 0 | 1 | final |
|---|---|---|---|
| → {1} | {2,3} | {1} | |
| {2,3} | {2,5} | {3,4,5} | |
| {2,5} | {2} | {3,4} | ✔ |
| {3,4,5} | {3,4,5} | {5} | ✔ |
| {2} | {2} | {3,4} | |
| {3,4} | {3,4,5} | {5} | ✔ |
| {5} | ∅ | ∅ | ✔ |
| ∅ | ∅ | ∅ | |

### Q2 c. TG → RE (4)
The TG is the EVEN-EVEN machine: **(aa + bb + (ab + ba)(aa + bb)\*(ab + ba))\***

### Q2 d. DFAs (6)
a. No aaa or bbb as a substring: 6-state machine S, A1, A2, B1, B2, D (02-finite-automata.md §2.3 A).
b. Even number of 0's **or** exactly two 1's: 8-state product machine (02 §2.3 D).

---

## What the two papers tell you about the final
- **Q1 (about 45%)**: FA/TG/RE work — a Kleene operation on an FA (star, union or concatenation), a TG → RE, two DFAs, and a Moore/Mealy item (circuit or conversion).
- **Q2 (about 27%)**: CFGs — CNF conversion plus writing CFGs and combining them (union, concatenation, star).
- **Q3 (about 28%)**: short definitions with examples, and one PDA for a counting language.
- The same DFA ("no aaa or bbb") appeared in the midterm and again (as "does not end in") in the final. Expect repeats with a twist.
