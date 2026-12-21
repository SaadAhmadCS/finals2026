# 4. Nondeterministic finite automata and NFA → DFA

Cohen ch. 7 (NFA part) · Lectures 12–14 · Midterm Q2b (4 marks, "direct method").

## 4.1 Definition
An **NFA** is like an FA except that a state may have **0, 1 or several** edges for the same letter, and (NFA-Λ) edges may be labelled **Λ** (move without reading). A word is accepted if **at least one** path ends in a final state.

Formal: M = (Q, Σ, δ, q₀, F) with δ: Q × (Σ ∪ {Λ}) → **set** of states.

**Theorem:** for every NFA there is an equivalent DFA (so NFAs accept exactly the regular languages).

## 4.2 The direct (subset) method
1. **Λ-closure** of a set = the set plus every state reachable by Λ-edges only.
2. DFA start state = Λ-closure of the NFA start.
3. For each new DFA state (a set S) and each letter x: next = Λ-closure(all states reachable from S on x).
4. Repeat until no new sets appear. The empty set ∅ is the dead state.
5. A DFA state is **final if it contains any NFA final state**.

Present it as a table; then draw the DFA with sets as state names.

## 4.3 Midterm S26 Q2b solved
NFA over {0, 1}: start 1; 1 –1→ 1 (loop); 1 –0→ 2; 1 –0→ 3; 2 –0→ 2 (loop); 2 –1→ 4; 4 –0→ 4 (loop); 4 –Λ→ 3; 3 –0,1→ 5. Finals: 4 and 5.

Λ-closure(4) = {3, 4}; every other state's closure is itself.

| DFA state | on 0 | on 1 | final? |
|---|---|---|---|
| → {1} | {2,3} | {1} | |
| {2,3} | {2,5} | {3,4,5} | |
| {2,5} | {2} | {3,4} | ✔ (5) |
| {3,4,5} | {3,4,5} | {5} | ✔ |
| {2} | {2} | {3,4} | |
| {3,4} | {3,4,5} | {5} | ✔ |
| {5} | ∅ | ∅ | ✔ |
| ∅ (dead) | ∅ | ∅ | |

How each row was found (show at least two like this in the exam):
- {2,3} on 0: 2 –0→ 2, 3 –0→ 5 ⇒ {2,5}. On 1: 2 –1→ 4 (closure {3,4}), 3 –1→ 5 ⇒ {3,4,5}.
- {3,4,5} on 0: 3 –0→ 5, 4 –0→ 4 (closure {3,4}), 5 has no edges ⇒ {3,4,5}. On 1: only 3 –1→ 5 ⇒ {5}.

✅ The script builds the same table and checks DFA = NFA on every string up to length 12.

## 4.4 Two more you should be able to do

**"Second-to-last letter is a"** — NFA: p –a,b→ p, p –a→ q, q –a,b→ r (+).

| DFA state | a | b |
|---|---|---|
| → {p} | {p,q} | {p} |
| {p,q} | {p,q,r} | {p,r} |
| + {p,q,r} | {p,q,r} | {p,r} |
| + {p,r} | {p,q} | {p} |

**"Contains aa"** — NFA: 1 –a,b→ 1, 1 –a→ 2, 2 –a→ 3, 3 –a,b→ 3 (+).

| DFA state | a | b |
|---|---|---|
| → {1} | {1,2} | {1} |
| {1,2} | {1,2,3} | {1} |
| + {1,2,3} | {1,2,3} | {1,3} |
| + {1,3} | {1,2,3} | {1,3} |

(+{1,2,3} and +{1,3} are equivalent; merging them gives the 3-state "contains aa" DFA.) ✅ both.

## 4.5 Converting an FA to an NFA, and why NFAs help
Every DFA is already an NFA. NFAs are useful because they are easy to build: "guess" where the pattern starts. Example: "ends in abb" as an NFA is just 1 –a,b→ 1, 1 –a→ 2 –b→ 3 –b→ 4(+).

## 4.6 Short-answer facts
- DFA vs NFA: DFA has exactly one move per (state, letter) and no Λ-edges; NFA may have none, several, or Λ-moves.
- An NFA with n states can need up to 2ⁿ DFA states.
- NFA, DFA, TG and RE all define the same class: **regular languages**.
