# 2. Finite automata (FA / DFA)

Cohen ch. 5 · Lectures 8–11 · Assignment 3 = Cohen ch. 5 problems · Every paper has 2–4 DFA design marks.

## 2.1 Definition (learn it)

A finite automaton is:
1. A finite set of **states**, one of them the **start state** (marked − or →), and some (maybe none) **final states** (marked + or a double circle).
2. An **alphabet** Σ of input letters.
3. A **transition function** that, for **every** state and **every** letter, gives exactly **one** next state.

Formal 5-tuple: M = (Q, Σ, δ, q₀, F), δ: Q × Σ → Q.

A word is **accepted** if, starting at the start state and following one edge per letter, the machine ends in a final state. Λ is accepted only if the start state is also final (marked ±).

Rules that cost marks when broken in a **DFA**: every state needs exactly one edge for **each** letter (add a **dead/trap state** for "impossible" moves); exactly one start state; no Λ-edges; edges carry single letters.

**Transition table** = the FA in table form. Mark start with −, finals with +.

| State | a | b |
|---|---|---|
| −x₁ | x₂ | x₁ |
| x₂ | x₃ | x₁ |
| +x₃ | x₃ | x₃ |

This is "contains aa". Trace `baab`: x₁ –b→ x₁ –a→ x₂ –a→ x₃ –b→ x₃ ✔ accepted.

## 2.2 The design method (use it every time)

1. **Decide what the machine must remember** about the input read so far — that is your list of states. Name states by meaning ("last letter a", "seen aa", "even so far").
2. Write the **start state** = "nothing read yet".
3. Fill the table: for each state and each letter, ask "what do I remember now?".
4. Mark finals = states whose meaning satisfies the condition.
5. Add a **dead state** if some input makes acceptance impossible.
6. **Test** with Λ, the shortest accepted word, and a word that must be rejected.

Typical "memories":
- **Substring / prefix / suffix** questions → how much of the pattern is matched right now.
- **Counting mod k** (even/odd, divisible by 3) → the count mod k.
- **Exact or bounded counts** (exactly two 1's) → 0, 1, 2, "3 or more" (dead or overflow).
- **Two conditions with AND/OR** → product construction (pairs of memories).
- **Complement** ("does NOT …") → build the DFA for the positive condition, then swap final and non-final states (only works on a complete DFA).

## 2.3 Worked designs (all ✅ checked by script)

### A. No aaa and no bbb as a substring (Midterm Q2d.a; repeated in the final)
Memory: the letter and length of the current run (1 or 2), or "already saw a triple" (dead).

| State | meaning | a | b |
|---|---|---|---|
| ±S | nothing read | A1 | B1 |
| +A1 | ends in exactly one a | A2 | B1 |
| +A2 | ends in aa | D | B1 |
| +B1 | ends in exactly one b | A1 | B2 |
| +B2 | ends in bb | A1 | D |
| D | saw aaa or bbb (dead) | D | D |

```mermaid
stateDiagram-v2
    direction LR
    [*] --> S
    S --> A1: a
    S --> B1: b
    A1 --> A2: a
    A1 --> B1: b
    A2 --> D: a
    A2 --> B1: b
    B1 --> A1: a
    B1 --> B2: b
    B2 --> A1: a
    B2 --> D: b
    D --> D: a,b
```
Finals: S, A1, A2, B1, B2 (everything except D).

### B. Does NOT END in aaa or bbb (Final S26 Q1 iii.2)
Different from A: a triple in the middle is fine, only the **end** matters. Replace the dead state by two "ends in a triple" states that you can leave.

| State | a | b |
|---|---|---|
| ±S | A1 | B1 |
| +A1 | A2 | B1 |
| +A2 | A3 | B1 |
| A3 (ends aaa, non-final) | A3 | B1 |
| +B1 | A1 | B2 |
| +B2 | A1 | B3 |
| B3 (ends bbb, non-final) | A1 | B3 |

Shortcut you can mention: this is the complement of (a + b)\*(aaa + bbb).

### C. 1(01 + 10)\* + 0(11 + 10)\* (Final S26 Q1 iii.1)
The paper says "over a, b" but the RE uses 0 and 1, so answer over {0, 1} and say so. After the first letter the machine reads 2-letter blocks.

| State | meaning | 0 | 1 |
|---|---|---|---|
| −q0 | start | R | P |
| +P | after 1, at a block boundary of (01+10)\* | P0 | P1 |
| P0 | inside a block, read 0, need 1 | X | P |
| P1 | inside a block, read 1, need 0 | P | X |
| +R | after 0, at a block boundary of (11+10)\* | X | R1 |
| R1 | read 1, next can be 1 or 0 | R | R |
| X | dead | X | X |

### D. Even number of 0's OR exactly two 1's (Midterm Q2d.b) — product construction
Machine 1 remembers parity of 0's: E, O. Machine 2 remembers number of 1's: 0, 1, 2, 3+ (3+ = "too many", loops on 1).
Product states = pairs (8 states). On 0: flip parity, keep count. On 1: keep parity, count + 1 (3+ stays 3+).
Finals = pairs where parity is E **OR** count is 2: E0, E1, E2, E3, O2.

| State | 0 | 1 |
|---|---|---|
| ±E0 | O0 | E1 |
| +E1 | O1 | E2 |
| +E2 | O2 | E3 |
| +E3 | O3 | E3 |
| O0 | E0 | O1 |
| O1 | E1 | O2 |
| +O2 | E2 | O3 |
| O3 | E3 | O3 |

The script's minimization confirms that all 8 states are needed. For **AND** instead of OR, the only change is the final states (pairs where both hold).

### E. More designs from Assignment 3 (Cohen ch. 5)

| Language over {a, b} | States and table (start first, + = final) |
|---|---|
| Second letter is b | −1: a→2, b→2; 2: a→D, b→+3; +3: loops; D: dead |
| Words with exactly 4 letters | count 0,1,2,3,+4, 5+ dead |
| Even length not divisible by 6 | count length mod 6: 0..5; finals 2 and 4 ✅ |
| Begin **or** end with a double letter | s: a→a, b→b; a: a→Y, b→mb; b: a→ma, b→Y; +Y loops (began with double); ma: a→+maa, b→mb; mb: a→ma, b→+mbb; +maa: a→maa, b→mb; +mbb: a→ma, b→mbb ✅ |
| Even number of `ab` substrings | E: a→Ea, b→E; Ea: a→Ea, b→O; O: a→Oa, b→O; Oa: a→Oa, b→E; finals E, Ea ✅ |
| Do not end in `ba` | track the last two letters; final unless the last two are `ba` |
| Next-to-last letter is a | remember the last two letters: 4 states aa, ab, ba, bb (the start behaves like bb); finals aa, ab |
| Only a's or only b's (incl. Λ) | ±s: a→+A, b→+B; A: a→A, b→D; B: a→D, b→B; D dead. RE: a\* + b\* |
| Odd number of `abc` (over a,b,c) | parity × "how much of abc matched" (Cohen Q18) |

### F. EVEN-EVEN
| State | a | b |
|---|---|---|
| ±q0 (even a, even b) | q1 | q2 |
| q1 (odd a, even b) | q0 | q3 |
| q2 (even a, odd b) | q3 | q0 |
| q3 (odd a, odd b) | q2 | q1 |

## 2.4 Facts often asked as short questions
- An FA with all states final accepts Σ\*; with no final states accepts ∅.
- Two FAs are **equivalent** if they accept the same language (even if they look different).
- Every FA language can be written as an RE and vice versa (Kleene's theorem, next file).
- **Complement:** swap final/non-final in a complete DFA. Example: "contains aa" (finals x₃) → "no aa" (finals x₁, x₂) ✅.
- Assignment 3 Q10–11: number of distinct 2-state FAs over {a, b} = 4 (choices of finals) × 2⁴ (edges) = 64; 3-state with fixed start: 2³ × 3⁶ = 5832.
- A **removable state** (Cohen Q13) is a non-start state that no edge from another state enters; erasing it and its outgoing edges leaves a valid FA with the same language, because no input can ever reach it.

## 2.5 Minimizing (quick check, useful to tidy an answer)
1. Split states into {final} and {non-final}.
2. Repeatedly split any group whose states go to **different groups** on some letter.
3. When nothing splits, merge each group into one state.

Example (Final Q1i, next file): the 5-state closure machine minimizes to 3 states because z1 ≡ z4 and z2 ≡ z5.
