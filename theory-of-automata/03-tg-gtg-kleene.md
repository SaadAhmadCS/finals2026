# 3. Transition graphs, GTGs and Kleene's theorem

Cohen ch. 6–7 · Lectures 15–19 · Midterm Q2c and Final Q1 i–ii (10 marks) came from here.

## 3.1 Transition graph (TG) and generalized TG (GTG)

**TG:** like an FA, but
- edges may be labelled with **strings** (`ab`, `bba`) or **Λ**;
- a state may have **zero, one or many** edges for the same input (nondeterministic);
- there may be **several start states**;
- a word is accepted if **some** path from a start to a final state spells it exactly.

**GTG:** like a TG, but edges are labelled with **regular expressions** (`a*`, `(ab+ba)`).

So: every FA is a TG, every TG is a GTG.

## 3.2 Kleene's theorem

> Any language that can be defined by an FA, a TG or a regular expression can be defined by all three.

Proof in three parts (be able to name them):
1. **Part 1: FA ⇒ TG.** Every FA already is a TG.
2. **Part 2: TG ⇒ RE.** State elimination (below).
3. **Part 3: RE ⇒ FA.** Build FAs for letters and Λ, then combine with the union, concatenation and closure (star) algorithms.

## 3.3 Part 2: converting a TG to an RE (state elimination) — 4–5 marks each paper

**Steps:**
1. **One start state with no incoming edges:** if needed add a new start `−` with a Λ-edge to each old start.
2. **One final state with no outgoing edges:** add a new `+` with Λ-edges from every old final.
3. **Merge parallel edges:** two edges p → q labelled r₁ and r₂ become one edge (r₁ + r₂).
4. **Eliminate the middle states one at a time.** For a state X with a loop r₂, and every pair of an incoming edge p –r₁→ X and outgoing edge X –r₃→ q, add the edge p –r₁r₂\*r₃→ q. Then delete X.
5. When only `−` and `+` remain, the label of the single edge between them is the RE.

```
   p --r1--> X --r3--> q        with loop r2 on X
becomes
   p ----- r1 (r2)* r3 -----> q
```

Tip: eliminate the states with the fewest connections first. Different orders give different-looking but equivalent REs.

### Final S26 Q1 ii (5 marks)
TG: start `−` with a loop `a`; `−` –ab→ P –ba→ Q –Λ→ `+`; `−` –bb→ R –Λ→ `+`; `−` –abb→ `+`; `+` has a loop `a, b`.

Solution:
- Eliminate P: `−` –ab·ba→ Q. Eliminate Q: `−` –abba·Λ = abba→ `+`.
- Eliminate R: `−` –bb→ `+`.
- Now `−` → `+` has three parallel edges: abba, bb, abb → merge: (abba + bb + abb).
- The loop a on `−` comes before, the loop (a + b) on `+` comes after (it's the final state, so first add a new final with a Λ-edge, then eliminate the old one).

**RE = a\*(abba + bb + abb)(a + b)\***  ✅ checked against the TG by script.

### Midterm S26 Q2c (4 marks) — the EVEN-EVEN machine
TG: q0 (start and final), a-edges both ways q0↔q1 and q2↔q3, b-edges both ways q0↔q2 and q1↔q3.

Solution:
1. New start `−` –Λ→ q0, and q0 –Λ→ new `+`.
2. Eliminate q1: q0 –aa→ q0 (loop), q0 –ab→ q3, q3 –ba→ q0, q3 –bb→ q3 (loop).
3. Eliminate q2: q0 –bb→ q0, q0 –ba→ q3, q3 –ab→ q0, q3 –aa→ q3.
4. Merge: loop on q0 is (aa + bb); q0 → q3 is (ab + ba); q3 → q0 is (ab + ba); loop on q3 is (aa + bb).
5. Eliminate q3: q0 gets an extra loop (ab + ba)(aa + bb)\*(ab + ba).
6. q0's loop becomes aa + bb + (ab + ba)(aa + bb)\*(ab + ba).

**RE = (aa + bb + (ab + ba)(aa + bb)\*(ab + ba))\***  — the language EVEN-EVEN ✅.

## 3.4 Part 3: RE ⇒ FA (Cohen's algorithms with z-states)

Start from the FA pieces for single letters, then combine.

### Union FA₁ + FA₂ (product / z-states)
Each new state zᵢ is a pair (state of FA₁, state of FA₂). Start = (start₁, start₂). On a letter, move both parts. A z-state is **final if either** part is final (for intersection: if both are).

Example: FA₁ = "ends in a" (x₁ −, x₂ +), FA₂ = "even length" (y₁ ±, y₂).

| z-state | pair | a | b | final? |
|---|---|---|---|---|
| ±z1 | x₁, y₁ | z2 | z3 | yes (y₁) |
| +z2 | x₂, y₂ | z4 | z1 | yes (x₂) |
| z3 | x₁, y₂ | z4 | z1 | no |
| +z4 | x₂, y₁ | z2 | z3 | yes (both) |

✅ accepts "ends in a OR even length".

### Concatenation FA₁FA₂
z-states are sets: (state of FA₁, plus any states of FA₂ we might be in). **Whenever FA₁ reaches a final state, also add FA₂'s start state** to the set (we might switch to FA₂ here). A z-state is final if it contains a final state of FA₂.

Example: FA₁ = "ends in a", FA₂ = "starts with a" ⇒ product language (a + b)\*a·a(a + b)\* = "contains aa"; the construction gives the 4-state "contains aa" machine ✅.

### Closure FA\* (star) — Final S26 Q1 i (5 marks)

Rules:
1. New start state = the old start, made **final** (so Λ is accepted; if the old start is entered again later, split it so you don't accept wrongly).
2. z-states are **sets** of old states.
3. **Whenever a set contains a final state, add the old start state to the set** (we may begin a new factor).
4. A z-state is final if it contains an old final state.

**The FA:** x₁ ±, x₂ +, x₃ +, x₄ (dead). x₁ –a→ x₂, x₁ –b→ x₄, x₂ –a→ x₂, x₂ –b→ x₃, x₃ –a,b→ x₄, x₄ loops.

**Language of the FA:** L = Λ + aa\* + aa\*b, i.e. Λ, a block of a's, or a block of a's followed by one b ✅.

**Building L\*:**

| z | set | on a | on b | final |
|---|---|---|---|---|
| z1 | {x₁} | {x₂} → contains final, add x₁ → {x₁,x₂} = z2 | {x₄} = z3 | ± |
| z2 | {x₁,x₂} | {x₂} ∪ {x₂} + x₁ = z2 | {x₄, x₃} + x₁ = {x₁,x₃,x₄} = z4 | + |
| z3 | {x₄} | z3 | z3 | dead |
| z4 | {x₁,x₃,x₄} | {x₂,x₄} + x₁ = {x₁,x₂,x₄} = z5 | {x₄} = z3 | + |
| z5 | {x₁,x₂,x₄} | z5 | {x₃,x₄} + x₁ = z4 | + |

✅ The script checks this machine accepts exactly L\*.

**Language of L\*:** (a + ab)\* = Λ plus all words that **start with a and never contain bb**. (Each factor is a⁺ or a⁺b, so every b is preceded by an a.)

Tidy answer: z1 ≡ z4 and z2 ≡ z5, so the minimal DFA has 3 states: S ± (a→P, b→D), P + (a→P, b→S), D dead.

## 3.5 NFA and Kleene's theorem (Part 3 shortcut)
An RE can also be turned into an NFA (Λ-edges allowed) by gluing pieces:
- r₁ + r₂: new start with Λ-edges to both machines.
- r₁r₂: Λ-edges from the finals of r₁ to the start of r₂.
- r\*: new start that is final, Λ-edge into r, Λ-edges from r's finals back to its start.
Then convert the NFA to a DFA (next file).
