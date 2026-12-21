# 7. Pushdown automata, Turing machines, pumping lemma (and non-regular languages)

Cohen ch. 10, 14, 19 (outline) · Lecture 32 onward · Final S26 Q3: define PDA, TM, pumping lemma (5) and build a PDA (10).

## 7.1 Pushdown automaton (PDA)

**Idea:** an NFA plus a **stack** (unlimited memory, last in first out). The stack lets it count and match, so PDAs accept exactly the **context-free languages**.

**Formal definition:** P = (Q, Σ, Γ, δ, q₀, F) where Q states, Σ input alphabet, Γ stack alphabet, q₀ start, F final states, and δ(q, a, X) = set of (p, γ): in state q, reading a (or Λ) with X on top of the stack (or Λ = don't look), go to p and replace X by the string γ. Written on an edge as **a, X → γ** (read a, pop X, push γ).

**Cohen's flowchart form** (the slides use it): START, READ (branch on the input letter or Δ = end of input), PUSH x, POP (branch on the letter popped, or Δ = empty stack), ACCEPT, REJECT.

Acceptance: by reaching a final state after the whole input is read (the convention used here). Use a bottom marker **$** pushed at the start so you can test "stack is empty".

**Deterministic vs nondeterministic:** nondeterministic PDAs are more powerful (EVENPALINDROME needs guessing the middle), unlike FAs where DFA = NFA.

### Standard PDAs (✅ = simulated by script on all strings up to length 10)

**aⁿbⁿ** ✅
```
q0 --Λ,Λ→$--> q1
q1 --a,Λ→A--> q1            push one A per a
q1 --Λ,Λ→Λ--> q2            switch to the b part
q2 --b,A→Λ--> q2            pop one A per b
q2 --Λ,$→Λ--> q_accept      stack back to bottom: accept
```
Cohen flowchart version:
```
START → PUSH $ → READ ─a→ PUSH A → (back to READ)
                   └─b→ POP ─A→ READ₂ ─b→ POP ─A→ READ₂ …
                   READ₂ ─Δ→ POP ─$→ ACCEPT     (anything else → REJECT)
```

**aⁿb²ⁿ:** push AA for each a, pop one A per b ✅.

**EVENPALINDROME (ww^R):** push each letter; **guess** the middle with a Λ-move; then pop and match each letter; accept on $ ✅. (With a centre marker c, i.e. wcw^R, the PDA is deterministic.)

**Equal number of a's and b's:** one state; the stack holds the surplus. Reading a: if top is B pop it, else push A. Reading b: if top is A pop it, else push B. Accept when $ is on top at the end ✅.

### Final S26 Q3 ii (10 marks): PDA for aⁱbʲcᵏdˡ where i = j or j = k or i = l (i, j, k, l ≥ 0)
Key idea: **three branches**, chosen nondeterministically at the start. Each branch matches one pair with the stack and skips the other letters.

```
q0 --Λ,Λ→$--> s
s  --Λ,Λ→Λ--> p1 | r1 | t1          (guess which equality holds)

Branch 1, i = j:  p1 --a,Λ→A--> p1   p1 --Λ--> p2
                  p2 --b,A→Λ--> p2   p2 --Λ,$→Λ--> p3
                  p3 --c--> p3       p3 --Λ--> p4      p4 --d--> p4      p4 final
Branch 2, j = k:  r1 --a--> r1       r1 --Λ--> r2
                  r2 --b,Λ→B--> r2   r2 --Λ--> r3
                  r3 --c,B→Λ--> r3   r3 --Λ,$→Λ--> r4  r4 --d--> r4      r4 final
Branch 3, i = l:  t1 --a,Λ→A--> t1   t1 --Λ--> t2
                  t2 --b--> t2       t2 --Λ--> t3      t3 --c--> t3      t3 --Λ--> t4
                  t4 --d,A→Λ--> t4   t4 --Λ,$→Λ--> t5                    t5 final
```
(`--c-->` means read c, don't touch the stack.) The order a…b…c…d is enforced because each branch only moves forward through the blocks.

Trace `abccd` (i=1, j=1): branch 1: push A, pop A on b, $ on top → p3, read cc, → p4, read d, accept ✅.
Trace `abbccd`: i=1, j=2, k=2, l=1 → branch 2 (j = k) or branch 3 (i = l) accepts ✅.

✅ The script simulates this PDA on every string over {a, b, c, d} up to length 7 and agrees with the definition. (If your copy of the paper reads "i = k" for the middle condition, change branch 2 to: push A for a's, skip b's, pop on c's, skip d's.)

### Model answer: "Define PDA with example"
A pushdown automaton is a finite automaton with an added stack: P = (Q, Σ, Γ, δ, q₀, F), where each move depends on the state, the input letter (or Λ) and the top of the stack, and may replace the top symbol by a string. It accepts a word if some computation reads the whole word and ends in a final state. PDAs accept exactly the context-free languages. Example: the PDA that pushes A for each a and pops one A for each b, accepting when the stack is empty, accepts aⁿbⁿ, which no FA can accept.

### CFG ↔ PDA (state the theorem)
Every CFG has an equivalent PDA and every PDA has an equivalent CFG. Quick CFG → PDA: push S; then repeatedly either replace the nonterminal on top by the right side of one of its productions (Λ-move), or pop a terminal on top that matches the next input letter; accept when the stack is empty.

## 7.2 Turing machine (define with example)

**Definition:** T = (Q, Σ, Γ, δ, q₀, HALT) with an infinite **tape** (blank Δ), a read/write **head**, and δ(q, X) = (p, Y, L or R): in state q reading X, write Y, move left or right, go to p. The input starts on the tape; the machine accepts by reaching HALT. A TM can read and **write**, move **both ways**, and has unlimited memory, so it is more powerful than PDAs and FAs (it models any algorithm — Church–Turing thesis).

**Example: aⁿbⁿ (n ≥ 1)** ✅ (mark one a as A and one b as B per pass):

| State | read | write, move, next |
|---|---|---|
| q1 | a | A, R, q2 |
| q2 | a / B | same, R, q2 |
| q2 | b | B, L, q3 |
| q3 | B | B, L, q3 |
| q3 | a | a, L, q4 |
| q3 | A | A, R, q5 |
| q4 | a | a, L, q4 |
| q4 | A | A, R, q1 |
| q5 | B | B, R, q5 |
| q5 | Δ | Δ, R, HALT |

Missing entries crash (reject). Trace `aabb`: AabB → AABB → q5 scans BB → Δ → HALT.

Hierarchy: **FA (regular) ⊂ PDA (context-free) ⊂ TM (recursively enumerable)**.

## 7.3 Non-regular languages and the pumping lemma

**Pumping lemma for regular languages (Cohen's version):** Let L be an infinite language accepted by an FA with N states. Then every word w in L with length(w) > N can be split as w = xyz, with **y ≠ Λ** and **length(xy) ≤ N**, such that **xyⁿz is in L for all n = 0, 1, 2, …** (Reason: the path for w must repeat a state; y is the loop.)

**How to prove a language is NOT regular (proof by contradiction):**
1. Assume L is regular, accepted by an FA with N states.
2. Choose a word w in L longer than N, chosen so the loop must be in a useful place (e.g. aᴺbᴺ).
3. Since length(xy) ≤ N, y is made only of a's: y = aᵏ, k ≥ 1.
4. Pump: xy²z = aᴺ⁺ᵏbᴺ has more a's than b's, so it's not in L. Contradiction.
5. So L is not regular.

Standard non-regular languages: aⁿbⁿ, PALINDROME (use aᴺbaᴺ), EQUAL (same as aⁿbⁿ argument), aⁿ² , aᵖ for prime p, ww.

**Model answer "Define pumping lemma with example":** state the lemma above, then give the aⁿbⁿ proof in 4 lines.

**Pumping lemma for CFLs (if asked):** for every CFL L there is p such that every w in L with |w| ≥ p can be written uvxyz with |vy| ≥ 1 and |vxy| ≤ p, and uvⁿxyⁿz ∈ L for all n ≥ 0. Use it to show aⁿbⁿcⁿ and aⁿbⁿaⁿ are not context-free.

## 7.4 Decidability one-liners (in case)
For FAs it is decidable whether L = ∅ (is any final state reachable?), whether L is infinite (is there a reachable loop that can reach a final state?) and whether two FAs are equivalent (build the FA for (L₁ ∩ L₂') + (L₁' ∩ L₂) and test for emptiness). For CFGs, emptiness, finiteness and membership (CYK) are decidable; equivalence and ambiguity are not.
