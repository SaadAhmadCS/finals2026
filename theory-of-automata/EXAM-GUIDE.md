# Theory of Automata — exam-first guide (start here)

**Who this is for:** you know nothing about the subject and want the most marks for the hours you have.
**How it works:** topics are in order of marks. Each topic gives you the idea in plain words, how the teacher asks it, a fixed method, one full answer written the way it should look on your answer sheet, and the mistakes that cost marks. Practice questions with answers are at the end.

Every machine, grammar and expression in this file was checked by a script on all short strings (`verify/exam_guide_checks.py`, see the end). The older notes in this folder go deeper; each topic links to them.

**Quick links:** [1. The paper](#1-the-paper-what-gets-marks) · [2. Five words you need first](#2-five-words-you-need-before-anything-else) · [3. Topics by marks](#3-topics-in-order-of-marks) · [4. Definitions](#4-definitions-and-short-questions-model-answers) · [5. Study plan](#5-study-plan) · [6. Last-night list](#6-last-night-revision-one-page) · [7. Practice with answers](#7-practice-questions-with-answers) · [8. Easy / Medium / Hard ladder](#8-easy--medium--hard-ladder-full-marks-practice)

---

## 1. The paper: what gets marks

The same teacher set last term's papers. We have two of them: the **Spring 2026 final** and the **Spring 2026 midterm**. That is all the past-paper evidence there is, so read the rankings below as "very likely", not "certain".

### The final (Spring 2026): 3 hours, 50 marks, 3 questions

| Question | What was asked | Marks |
|---|---|---|
| Q1 i | Find the **star (\*) of a given FA** and say what language it accepts | 5 |
| Q1 ii | Convert a **TG to a regular expression** | 5 |
| Q1 iii | Two **DFAs**: one for the RE 1(01 + 10)\* + 0(11 + 10)\*, one for "does not end in aaa or bbb" | 2.5 + 2.5 |
| Q1 iv | **Mealy machine from a circuit** (gates and a DELAY) | 5 |
| Q2 i | Convert a grammar to **Chomsky Normal Form (CNF)** | 5 |
| Q2 ii | Write **CFGs** for two languages, then their **star** and **union** | 10 |
| Q3 i | **Define with examples:** PDA, CNF, Turing machine, pumping lemma, Mealy machine | 5 |
| Q3 ii | Build a **PDA** for aⁱbʲcᵏdˡ where i = j or j = k or i = l | 10 |

The paper prints "45, 27, 28" next to Q1, Q2, Q3. Those are weightings for course outcomes. The marks in brackets on the questions add up to 20 + 15 + 15 = 50. (Page 1 brackets were read directly; page 2 marks come from an earlier reading of the same paper.)

### The midterm (Spring 2026): 90 minutes, 25 marks

S\* of a set (2) · recursive definition (3) · three REs (6) · NFA → DFA (4) · TG → RE (4) · two DFAs (6).

Midterm topics come back in the final as tools: you need REs and DFAs inside the TG, Kleene and NFA questions.

### Ranked topics

Marks = marks that topic carried in the past papers.

| Rank | Topic | Final | Mid | Tier | How sure |
|---|---|---|---|---|---|
| 1 | **PDA for a counting language** | 10 (+1 definition) | – | Must-know | Fairly sure. One of two 10-mark questions. Risk: if the class did not reach PDAs this term, the 10 marks move to CFGs. |
| 2 | **Writing CFGs + union / concatenation / star of CFGs** | 10 | – | Must-know | Fairly sure. The other 10-mark question. |
| 3 | **DFA design** | 5 | 6 | Must-know | Very sure. In both papers, and DFAs are inside other questions too. |
| 4 | **TG → RE (state elimination)** | 5 | 4 | Must-know | Very sure. In both papers. |
| 5 | **CNF conversion** | 5 (+1 definition) | – | Must-know | Very sure. The teacher taught CNF on the board on 18 Dec, step by step. |
| 6 | **Kleene's theorem: star / union / concatenation of FAs** | 5 | – | Must-know | Fairly sure. A Kleene star exercise was also set as an assignment this term (8 Dec). |
| 7 | **Mealy machine from a circuit** (and Moore ↔ Mealy) | 5 (+1 definition) | – | Must-know | Fairly sure. Could come as a Moore ↔ Mealy conversion instead. |
| 8 | **Definitions with examples** | 5 | – | Must-know (cheap marks) | Very sure. |
| 9 | **NFA → DFA** | – | 4 | Should-know | Medium. Her Assignment 4 this term was all NFA and DFA. |
| 10 | **Writing regular expressions** | – | 6 | Should-know | Medium as its own question; certain as a tool. |
| 11 | **S\* and recursive definitions** | – | 5 | If time | Low for the final. |
| 12 | **Pumping lemma, Turing machine** | definitions only | – | If time (learn the definitions) | Definitions are sure; a full proof is unlikely. |
| 13 | **Parse trees and ambiguity** | – | – | If time | Taught (lecture 28) but not yet asked. |

**No lab part.** Automata is a theory-only course (3 credits, no lab on the portal), so all marks come from the written papers.

**How the paper separates students.** Each question has an easy part (copy the standard method), a medium part (apply it to a new language) and a hard or tricky part (a small trap that changes the answer). Last term: "DFA that does not **end** in aaa or bbb" looked like the midterm's "does not **contain**" question but needed a different machine; the CFG question hid that a\*(ba\*)\* is already every string; the PDA had three "or" branches. For full marks you need the trap-spotting habit. [Section 8](#8-easy--medium--hard-ladder-full-marks-practice) gives an Easy / Medium / Hard question for every major topic, with the trap explained.

**Plain advice:** ranks 1–8 cover all 50 marks of last term's final. If you master ranks 3–8 (about 30 marks) and get half of ranks 1–2, you are near 40/50.

---

## 2. Five words you need before anything else

Read this once. Everything else uses these words.

- **Alphabet (Σ):** the letters you are allowed to use. Usually Σ = {a, b} or {0, 1}.
- **String / word:** letters written one after another, like `abba`. **Λ** (lambda) is the **empty string**: no letters at all, length 0.
- **Language:** a set of strings, usually described by a rule, like "all strings with an even number of b's".
- **Machine (automaton):** a drawing of circles (**states**) and arrows (**edges**). You read the input one letter at a time and follow the arrow for that letter. The **start state** is marked **−** (or an arrow from nowhere). A **final state** is marked **+** (or a double circle). If you finish reading in a final state, the string is **accepted**.
- **Regular expression (RE):** a short formula for a language. `+` means OR, writing things side by side means "then", and `*` means "repeat 0 or more times". Example: `a*b` = any number of a's, then one b.

**The big picture in one line:** FA (finite automaton) ⊂ PDA (pushdown automaton) ⊂ TM (Turing machine). Each machine adds memory: an FA remembers only which state it is in, a PDA adds a stack, a TM adds a tape it can read and write.

Analogy: an FA is a person who can only remember one thing on a sticky note. A PDA also has a stack of plates (can only see or take the top plate). A TM has a whole notebook and a pencil.

---

## 3. Topics in order of marks

### 3.1 PDA for a counting language (10 marks)

**What it is.** A PDA is a finite automaton plus a **stack**. A stack is like a pile of plates: you can **push** a plate on top or **pop** the top plate off, nothing else. The stack lets the machine **count**: push one plate for each `a`, pop one plate for each `b`. If the plates run out exactly when the b's run out, the counts were equal.

That is why an FA cannot accept aⁿbⁿ (equal a's then b's) but a PDA can: the FA has nowhere to store "how many a's".

**How it is asked.**
- Final S26 Q3 ii (10): "Construct a PDA for aⁱbʲcᵏdˡ where i = j or j = k or i = l."
- Variants to expect: aⁿbⁿ, aⁿb²ⁿ, aⁿbᵐcⁿ, aⁱbʲcᵏ with i = j or j = k, wcwᴿ, equal numbers of a's and b's.

**Notation used here.** An edge is labelled **read, pop → push**:
- `a, Λ → A` means: read `a`, pop nothing, push `A`.
- `b, A → Λ` means: read `b`, pop an `A`, push nothing.
- `Λ, Λ → Λ` means: move without reading anything (a free jump).
- `$` is a **bottom marker**. We push it first. Seeing `$` on top later means "the stack is empty now".

(The lecture slides draw PDAs as Cohen flowcharts with START, READ, PUSH, POP, ACCEPT boxes. Both styles describe the same machine. If you use the edge style, write the one-line key above at the top of your answer.)

**Method (use for every PDA question).**
1. Find the pairs of blocks that must be **equal**. Each equality needs the stack.
2. For the first block of a pair: **push** one symbol per letter.
3. For the second block of the pair: **pop** one symbol per letter.
4. Blocks with no condition: **read and skip** (loop, stack untouched).
5. Use **Λ-edges** to move from one block to the next.
6. Accept when `$` is on top at the right moment (pop `$`, go to a final state).
7. If the condition has **"or"**, make **one branch per option** and let the machine guess at the start with Λ-edges. A PDA is allowed to guess (it is nondeterministic).
8. **Trace** one accepted and one rejected word. This earns marks and catches mistakes.

**Warm-up you must know (aⁿbⁿ).**

```
q0 --Λ,Λ→$--> q1
q1 --a,Λ→A--> q1        push one A per a
q1 --Λ,Λ→Λ--> q2        a's finished
q2 --b,A→Λ--> q2        pop one A per b
q2 --Λ,$→Λ--> q3 (final)   bottom reached: counts were equal
```

**Worked answer (Final S26 Q3 ii) — write it like this.**

> **Idea.** The word is a's, then b's, then c's, then d's. Three conditions are joined by "or", so the PDA has three branches. At the start it guesses which condition holds. Each branch compares one pair of blocks with the stack and skips the other blocks.
>
> **Key:** edge label "x, y → z" = read x, pop y, push z. Λ = nothing. $ = bottom of stack.
>
> ```
> q0 --Λ,Λ→$--> s
> s  --Λ,Λ→Λ--> p1        (branch 1: i = j)
> s  --Λ,Λ→Λ--> r1        (branch 2: j = k)
> s  --Λ,Λ→Λ--> t1        (branch 3: i = l)
>
> Branch 1 (i = j):
>   p1 --a,Λ→A--> p1      push A for each a
>   p1 --Λ,Λ→Λ--> p2
>   p2 --b,A→Λ--> p2      pop A for each b
>   p2 --Λ,$→Λ--> p3      equal: stack empty
>   p3 --c,Λ→Λ--> p3      skip c's
>   p3 --Λ,Λ→Λ--> p4
>   p4 --d,Λ→Λ--> p4      skip d's          p4 is FINAL
>
> Branch 2 (j = k):
>   r1 --a,Λ→Λ--> r1      skip a's
>   r1 --Λ,Λ→Λ--> r2
>   r2 --b,Λ→B--> r2      push B for each b
>   r2 --Λ,Λ→Λ--> r3
>   r3 --c,B→Λ--> r3      pop B for each c
>   r3 --Λ,$→Λ--> r4      equal
>   r4 --d,Λ→Λ--> r4      skip d's          r4 is FINAL
>
> Branch 3 (i = l):
>   t1 --a,Λ→A--> t1      push A for each a
>   t1 --Λ,Λ→Λ--> t2
>   t2 --b,Λ→Λ--> t2      skip b's
>   t2 --Λ,Λ→Λ--> t3
>   t3 --c,Λ→Λ--> t3      skip c's
>   t3 --Λ,Λ→Λ--> t4
>   t4 --d,A→Λ--> t4      pop A for each d
>   t4 --Λ,$→Λ--> t5      equal             t5 is FINAL
> ```
>
> **Trace 1:** `abccd` (i = 1, j = 1, k = 2, l = 1). Branch 1: push A on a; pop A on b; $ on top → p3; read c, c; → p4; read d. Input finished in p4 (final). **Accepted.**
> **Trace 2:** `aabcd` (i = 2, j = 1, k = 1, l = 1). Branch 1: AA pushed, one popped, $ not on top → stuck. Branch 2: skip aa, push B, pop on c, $ → r4, read d → **accepted** (j = k = 1).
> **Trace 3:** `aabccd` (i = 2, j = 1, k = 2, l = 1). Branch 1 fails (2 ≠ 1), branch 2 fails (1 ≠ 2), branch 3 fails (2 ≠ 1). **Rejected.**

Draw it as circles with these edges (three rows of four or five circles coming out of `s`). The order a → b → c → d is forced because each branch only moves forward.

**Mistakes that lose marks.**
- Forgetting the `$` (or the "stack empty" check). Without it, `aab` would be accepted for aⁿbⁿ.
- Making the branches share states. Then a word can start in branch 1 and finish in branch 2. Keep the branches separate.
- Popping in a branch where you should skip.
- No trace. A trace shows the examiner you understand the machine.
- If your copy of the paper reads a different condition (for example i = k), change only the branch for it: push on the first letter, skip the middle, pop on the matching letter.

Deeper: [07-pda-tm-pumping-lemma.md](07-pda-tm-pumping-lemma.md) §7.1.

---

### 3.2 Writing CFGs, and union / concatenation / star of CFGs (10 marks)

**What it is.** A **context-free grammar (CFG)** is a set of **replacement rules**. Capital letters (S, A, B …) are **nonterminals**: blanks still to be filled. Small letters (a, b) are **terminals**: final letters of the word. You start from **S** and keep replacing until only small letters remain.

Analogy: a CFG is a recipe. "S → aSb" means "a sandwich is bread, another sandwich, bread". Repeating it gives a, a, …, b, b: matched bread on both sides. That is how grammars make matched counts.

Example: S → aSb | Λ. Derivation: S ⇒ aSb ⇒ aaSbb ⇒ aabb (using Λ to stop). Language: aⁿbⁿ.

**How it is asked.**
- Final S26 Q2 ii (10): (1) CFG for a\*(ba\*)\*b\*; (2) CFG for words with an odd number of a's; (3) the star of grammar 2; (4) the union of grammars 1 and 2.

**Method for writing a CFG.**
1. **Matched counts** (aⁿbⁿ, aⁿbᵐcᵐdⁿ): put the matched letters on both sides of a nonterminal: S → aSb.
2. **Separate blocks** (a's, then b's, then c's): one nonterminal per block, joined: S → ABC, A → aA | Λ, …
3. **Any number of a letter** (x\*): X → xX | Λ.
4. **Regular language** (odd a's, ends in b, contains aa): draw the small DFA, then turn every edge into a rule (method below).
5. **Λ** ends a repeat. Always check that the shortest word can be made.

**DFA → CFG (very useful).** One nonterminal per state. For each edge p –x→ q write P → xQ. For each final state write P → Λ. The start state's nonterminal is S.

**Combining two grammars.** First **rename** the nonterminals so the two grammars share none (S₁, A₁ … and S₂, A₂ …). Then add a new start S:

| Operation | New rule |
|---|---|
| Union L₁ + L₂ | S → S₁ \| S₂ |
| Concatenation L₁L₂ | S → S₁S₂ |
| Star L₁\* | S → S₁S \| Λ |

**Worked answer (Final S26 Q2 ii) — write it like this.**

> **(1) CFG1 for a\*(ba\*)\*b\*.**
> The word is: a block of a's, then some repeats of "b followed by a's", then a block of b's. One nonterminal per part:
> ```
> S → ABC
> A → aA | Λ          (a*)
> B → bAB | Λ         ((ba*)*: each repeat is b then a block of a's)
> C → bC | Λ          (b*)
> ```
> Check: `abab` = a · (b a)(b) · Λ: S ⇒ ABC ⇒ aBC ⇒ abABC ⇒ abaBC ⇒ ababABC ⇒ ababC ⇒ abab. ✔
> (Remark worth one line: a\*(ba\*)\* already gives every string, so this language is all of (a + b)\*.)
>
> **(2) CFG2 for an odd number of a's.**
> DFA: E (even so far, start) and O (odd so far, final). On a: switch. On b: stay.
> ```
> S → bS | aT         (S = even so far)
> T → bT | aS | Λ     (T = odd so far, final)
> ```
> Check: `bab`: S ⇒ bS ⇒ baT ⇒ babT ⇒ bab. ✔  `aa` ends in S, which has no Λ rule, so it is not made. ✔
>
> **(3) CFG2\*.** Rename CFG2's start to X, then use S → XS | Λ:
> ```
> S → XS | Λ
> X → bX | aT
> T → bT | aX | Λ
> ```
> (Language: Λ plus every string that has at least one a.)
>
> **(4) CFG1 + CFG2 (union).** Rename, then S → S₁ | S₂:
> ```
> S  → S1 | S2
> S1 → A1 B1 C1
> A1 → aA1 | Λ
> B1 → bA1B1 | Λ
> C1 → bC1 | Λ
> S2 → bS2 | aT
> T  → bT | aS2 | Λ
> ```

**Mistakes that lose marks.**
- Not renaming before a union or star. If both grammars use A, the rules mix and you get a different language.
- Star written as S → S₁S without `| Λ`. Then Λ is missing.
- Reusing a nonterminal for a block of a different kind. Reusing A for every "block of a's" is fine; using A for a block of b's is not.
- No check. Derive one short word and say one word that cannot be made.

Deeper: [06-cfg-trees-ambiguity-cnf.md](06-cfg-trees-ambiguity-cnf.md) §6.2–6.4.

---

### 3.3 DFA design (5 marks in the final, 6 in the mid)

**What it is.** A **DFA** (deterministic finite automaton) is a machine where every state has **exactly one** arrow for **each** letter. You read the word left to right and follow arrows. End in a final state = accepted.

Analogy: a DFA is a guard with a tiny notebook that holds only one line. As each letter arrives, the guard rewrites that one line ("last two letters were aa", "even so far"). Each possible line is a **state**. Designing a DFA = deciding what that one line must say.

**How it is asked.**
- Final S26 Q1 iii: (1) DFA for 1(01 + 10)\* + 0(11 + 10)\*; (2) DFA for words that **do not end** in aaa or bbb. (2.5 each)
- Mid S26 Q2 d: (a) DFA with **no** aaa and **no** bbb as substrings; (b) even number of 0's **or** exactly two 1's. (6)
- The same "aaa / bbb" idea came in both papers with a twist. Expect it again.

**Method.**
1. Ask: **what must I remember** about what I have read so far? Each possible memory is a state. Give states meaningful names.
   - Pattern inside / at the end → "how much of the pattern have I just seen".
   - Even / odd, divisible by 3 → the count mod 2, mod 3.
   - "Exactly two" → counts 0, 1, 2, and "3 or more".
   - Two conditions with AND / OR → pairs of memories (product machine).
   - "Does NOT …" → build the "does" machine, then swap final and non-final states.
2. Start state = "nothing read yet".
3. Fill a **table**: for every state and every letter, which state next? No blanks allowed. Use a **dead state** for "can never be accepted now".
4. Mark final states.
5. **Test**: Λ, one short word that must be accepted, one that must be rejected. Write the tests.

**Worked answer (Final S26 Q1 iii.2): DFA over {a, b} for words that do not end in aaa or bbb.**

> **Memory needed:** the last letter and how many times in a row it has appeared, up to 3.
>
> | State | Meaning | a | b |
> |---|---|---|---|
> | ± S | nothing read | A1 | B1 |
> | + A1 | ends in exactly one a | A2 | B1 |
> | + A2 | ends in aa | A3 | B1 |
> | A3 | ends in aaa (not final) | A3 | B1 |
> | + B1 | ends in exactly one b | A1 | B2 |
> | + B2 | ends in bb | A1 | B3 |
> | B3 | ends in bbb (not final) | A1 | B3 |
>
> Final states: S, A1, A2, B1, B2. (S is final because Λ does not end in aaa or bbb.)
> **Tests:** `aab`: S → A1 → A2 → B1 (final) accepted ✔. `baaa`: S → B1 → A1 → A2 → A3 rejected ✔. `aaab`: … A3 → B1 accepted ✔ (aaa in the middle is fine).

Draw: 7 circles. Row of a-states (A1, A2, A3) on top, b-states (B1, B2, B3) below, S on the left. Every circle has one a-arrow and one b-arrow.

**The twin question (Mid S26): no aaa and no bbb anywhere.** Same table, but A3 and B3 become one **dead state** D that loops on a and b forever (a triple anywhere kills the word). Finals: S, A1, A2, B1, B2.

**Worked answer (Final S26 Q1 iii.1): 1(01 + 10)\* + 0(11 + 10)\*.** The paper says "over a, b" but the RE uses 0 and 1, so write "answered over {0, 1}".

| State | Meaning | 0 | 1 |
|---|---|---|---|
| − q0 | start | R | P |
| + P | read 1, then whole blocks 01/10 | P0 | P1 |
| P0 | inside a block, read 0, need 1 | X | P |
| P1 | inside a block, read 1, need 0 | P | X |
| + R | read 0, then whole blocks 11/10 | X | R1 |
| R1 | read the 1 of a block; 0 or 1 both finish it | R | R |
| X | dead | X | X |

Tests: `1` accepted, `101` accepted, `110` accepted, `011` accepted, `00` rejected (dead), `10` rejected (half a block).

**Mistakes that lose marks.**
- A state with a missing arrow. In a DFA every state needs an arrow for every letter. Add the dead state.
- Making the start state non-final when Λ belongs to the language (for "does not end in …", Λ is accepted).
- Confusing "does not **contain**" (dead state) with "does not **end in**" (states you can leave).
- For "complement": swapping finals on an **incomplete** machine. Complete it first.

Deeper: [02-finite-automata.md](02-finite-automata.md) §2.2–2.3 (also the 8-state "even 0's OR exactly two 1's" product machine).

---

### 3.4 TG → RE by state elimination (5 marks in the final, 4 in the mid)

**What it is.** A **TG** (transition graph) is a relaxed FA: arrows may carry whole strings like `ab` or `Λ`, a letter may have several arrows or none, and there may be several start or final states. **Kleene's theorem** says FA, TG and RE describe exactly the same languages. Converting a TG to an RE is part 2 of the proof.

Analogy: it is like simplifying a bus map. You remove one stop at a time. Every trip that used to pass through that stop becomes one direct route, labelled with everything you could do at the stop.

**How it is asked.**
- Final S26 Q1 ii (5): a TG with a loop `a` on the start, paths −ab→ ·ba→ ·Λ→ +, −bb→ ·Λ→ +, −abb→ +, and a loop a, b on the final.
- Mid S26 Q2 c (4): the EVEN-EVEN machine (4 states, a- and b-edges both ways).

**Method.**
1. If the start state has arrows coming **in**, add a new start `−` with a Λ-arrow to it. If there are several starts, add one new start with Λ-arrows to all of them.
2. If a final state has arrows going **out** (or there are several finals), add one new final `+` with Λ-arrows from every old final.
3. Merge parallel arrows: two arrows p → q labelled r₁ and r₂ become one arrow **(r₁ + r₂)**.
4. **Remove a middle state X** (not the new − or +). For every arrow in, p –r₁→ X, and every arrow out, X –r₃→ q, draw **p –r₁ (r₂)\* r₃→ q**, where r₂ is X's loop (leave out (r₂)\* if X has no loop). Then delete X.
5. Repeat step 3 and 4 until only − and + remain. The label on the − → + arrow is the answer.
6. Write one line for each removal. Each line earns marks.

**Worked answer (Final S26 Q1 ii) — write it like this.**

> **Given TG:** start `−` with loop `a`; − –ab→ P –ba→ Q –Λ→ `+`; − –bb→ R –Λ→ `+`; − –abb→ `+`; `+` has a loop a, b.
>
> **Step 1.** The start has a loop (an arrow coming in), so add new start `S` with S –Λ→ −. The final has a loop (an arrow going out), so add new final `F` with + –Λ→ F.
> **Step 2. Remove P** (in: − –ab→ P, out: P –ba→ Q, no loop): − –abba→ Q.
> **Step 3. Remove Q** (in: − –abba→ Q, out: Q –Λ→ +): − –abba→ +.
> **Step 4. Remove R** (in: − –bb→ R, out: R –Λ→ +): − –bb→ +.
> **Step 5. Merge** the three arrows − → +: (abba + bb + abb).
> **Step 6. Remove −** (in: S –Λ→ −, loop a, out: − –(abba + bb + abb)→ +): S –a\*(abba + bb + abb)→ +.
> **Step 7. Remove +** (in: from S, loop (a + b), out: + –Λ→ F): S –a\*(abba + bb + abb)(a + b)\*→ F.
>
> **RE = a\*(abba + bb + abb)(a + b)\***

**Second example to practise (Mid S26 Q2 c, EVEN-EVEN):** the answer is **(aa + bb + (ab + ba)(aa + bb)\*(ab + ba))\***. Full steps: [03-tg-gtg-kleene.md](03-tg-gtg-kleene.md) §3.3.

**Mistakes that lose marks.**
- Skipping step 1 or 2 when the start has a loop or the final has a loop. The loop then gets lost or put in the wrong place.
- Forgetting the star on the loop: it is r₁ **(r₂)\*** r₃, not r₁ r₂ r₃.
- Missing a pair. If X has 2 arrows in and 2 out, you need 4 new arrows.
- Writing only the answer. The steps carry most of the marks.

---

### 3.5 Chomsky Normal Form (CNF) conversion (5 marks + 1 in definitions)

**What it is.** A grammar is in **CNF** when every rule is one of two shapes:
- **A → BC** (exactly two nonterminals), or
- **A → a** (exactly one terminal).

Analogy: it is like rewriting a recipe so every step uses either exactly two sub-recipes or exactly one raw ingredient. The dish (the language) stays the same; only the format changes.

**How it is asked.** Final S26 Q2 i (5): "Convert to CNF: S → ASA | aA | aB, A → B | S, B → b | Λ."

**Method: the teacher's 5 steps (from her board, 18 Dec). Write them in this order with headings.**
1. **New start:** add S₀ → S.
2. **Remove Λ-rules.** Find the **nullable** nonterminals (those that can become Λ). In every rule, add a copy with each nullable symbol left out, in every combination. Then delete the X → Λ rules. Do not create an empty rule.
3. **Remove unit rules** (A → B, one nonterminal alone). Give A all of B's non-unit rules instead. Drop self-rules like S → S.
4. **Terminals inside long bodies:** in any body of length 2 or more, replace each terminal a by a new nonterminal X with X → a.
5. **Bodies longer than 2:** break A → BCD into A → BY and Y → CD.
6. **Check** every rule has shape A → BC or A → a.

**Worked answer (Final S26 Q2 i) — write it like this.**

> **Given:** S → ASA | aA | aB, A → B | S, B → b | Λ.
>
> **Step 1 (new start).** S₀ → S.
>
> **Step 2 (remove Λ).** B → Λ, so B is nullable. A → B, so A is nullable. S is not nullable (every S rule contains S or a terminal).
> S → ASA gives ASA, SA, AS, S (drop S → S). S → aA gives aA, a. S → aB gives aB, a.
> ```
> S₀ → S
> S  → ASA | SA | AS | aA | aB | a
> A  → B | S
> B  → b
> ```
> **Step 3 (remove units).** S₀ → S: S₀ gets all S rules. A → B: A gets b. A → S: A gets all S rules.
> ```
> S₀ → ASA | SA | AS | aA | aB | a
> S  → ASA | SA | AS | aA | aB | a
> A  → ASA | SA | AS | aA | aB | a | b
> B  → b
> ```
> **Step 4 (terminals in long bodies).** X → a. Then aA → XA and aB → XB.
>
> **Step 5 (long bodies).** ASA → AY with Y → SA.
>
> **Answer (CNF):**
> ```
> S₀ → AY | SA | AS | XA | XB | a
> S  → AY | SA | AS | XA | XB | a
> A  → AY | SA | AS | XA | XB | a | b
> Y  → SA
> X  → a
> B  → b
> ```
> Every rule is A → BC or A → a. ✔

(S appears on a right side here, in ASA, so step 1 matters in her method. The grammar without S₀ also generates the right words, but writing S₀ matches her steps.)

**Mistakes that lose marks.**
- Doing the steps out of order. Removing units before Λ creates new units later.
- Missing combinations in step 2. ASA with A nullable gives three new bodies (SA, AS, S), not one.
- Forgetting that A → B makes A nullable when B is nullable.
- Leaving a terminal inside a long body (aA is not CNF; XA is).
- Leaving S → S or A → A in the answer.

Deeper: [06-cfg-trees-ambiguity-cnf.md](06-cfg-trees-ambiguity-cnf.md) §6.7.

---

### 3.6 Kleene's theorem part 3: star, union, concatenation of FAs (5 marks)

**What it is.** Given FAs, build a new FA for:
- **Union** L₁ + L₂: words accepted by either machine.
- **Concatenation** L₁L₂: a word from L₁ followed by a word from L₂.
- **Star** L\*: zero or more words of L glued together.

The trick: the new states are **combinations of old states** (called z-states). Analogy: you run the old machine(s) in your head on many possible "tracks" at once, and a z-state is the list of tracks you might be on.

**How it is asked.** Final S26 Q1 i (5): "Find the star (\*) of the following FA and define the language accepted by the FA." Also an assignment this term (8 Dec) on the Kleene star.

**Method for STAR (the one that came).**
1. Write the old FA as a table. Note its start (x₁) and finals.
2. New start z1 = {x₁}, and make it **final** (Λ is in every L\*).
3. For each z-state and each letter: move every old state in the set, collect the results.
4. **If the result contains an old final state, add x₁ to it** (a new word may start here).
5. A z-state is final if it contains an old final state (and the start z1 is final).
6. Repeat until no new sets appear. Then describe the language in words.
7. **Trap:** if some path comes back to the set {x₁} alone, that set must **not** be final (only the very first z1 is final for Λ). Make a separate z-state for it. See practice question K1.

**Method for UNION.** z-states are pairs (x, y). Start = (x₁, y₁). Move both. Final if **either** part is final. (For AND/intersection: final if **both** are final.)

**Method for CONCATENATION.** z-states are sets. Start with x₁ (plus y₁ if x₁ is final). Whenever the set contains a final state of FA₁, add y₁. Final if the set contains a final state of FA₂.

**Worked answer (Final S26 Q1 i) — write it like this.**

> **Given FA:** x₁ (start and final), x₂ (final), x₃ (final), x₄ (not final).
>
> | | a | b |
> |---|---|---|
> | ± x₁ | x₂ | x₄ |
> | + x₂ | x₂ | x₃ |
> | + x₃ | x₄ | x₄ |
> | x₄ | x₄ | x₄ |
>
> **Language of the FA:** Λ, or a block of a's (aa\*), or a block of a's followed by one b (aa\*b). RE: Λ + aa\* + aa\*b.
>
> **Star:**
>
> | z-state | old states | a | b | final? |
> |---|---|---|---|---|
> | z1 | {x₁} (start) | {x₂} has a final → add x₁ → {x₁, x₂} = z2 | {x₄} = z3 | ± |
> | z2 | {x₁, x₂} | {x₂, x₂} + x₁ = {x₁, x₂} = z2 | {x₄, x₃} + x₁ = {x₁, x₃, x₄} = z4 | + |
> | z3 | {x₄} | z3 | z3 | no (dead) |
> | z4 | {x₁, x₃, x₄} | {x₂, x₄, x₄} + x₁ = {x₁, x₂, x₄} = z5 | {x₄, x₄, x₄} = z3 | + |
> | z5 | {x₁, x₂, x₄} | {x₂, x₂, x₄} + x₁ = z5 | {x₄, x₃, x₄} + x₁ = z4 | + |
>
> **Language of the star:** (a + ab)\*: Λ, or any word that **starts with a and never contains bb**.
> Check: `aab` = (a)(ab) ✔ accepted (z1 → z2 → z2 → z4). `abb` rejected (z1 → z2 → z4 → z3) ✔.

**Mistakes that lose marks.**
- Forgetting step 4 (adding x₁). Then the machine accepts only one factor, not many.
- Not describing the language in words when the question asks for it (half the marks here).
- For union: marking finals by "both" instead of "either".
- Missing a z-state. Keep going until every row is filled.

Deeper: [03-tg-gtg-kleene.md](03-tg-gtg-kleene.md) §3.4, and the teacher's union example in [10-teacher-slides-lectures-1-17.md](10-teacher-slides-lectures-1-17.md) (Lecture 17).

---

### 3.7 Mealy machine from a circuit (5 marks), and Moore ↔ Mealy

**What it is.** Machines that **print output** instead of accepting or rejecting.
- **Moore machine:** output is written **on each state**. Input of length n gives output of length n + 1 (the start state prints first).
- **Mealy machine:** output is written **on each arrow**, as `input/output` (like `0/1`). Input of length n gives output of length n.

Analogy: a Moore machine is a traffic light (the colour belongs to the state it is in). A Mealy machine is a vending machine (what comes out depends on the coin you just put in and the state it was in).

**How it is asked.** Final S26 Q1 iv (5): a circuit with an XOR gate, a DELAY box and AND/NOT gates; build the Mealy machine. Lecture 24 had the same kind of question. Lecture 23 covered Moore ↔ Mealy conversion.

**Method: circuit → Mealy.**
1. Label **A** = the wire going **into** the DELAY, **B** = the wire coming **out** of the DELAY. A DELAY remembers last step's value, so **new B = old A**.
2. Write three equations from the gates: **new A = …**, **new B = old A**, **output = …** (in terms of the input and old A, old B).
3. States: q0 = (A=0, B=0), q1 = (0,1), q2 = (1,0), q3 = (1,1).
4. Work out all **8 cases** (4 states × input 0 or 1). Write each calculation. This is where the marks are.
5. Draw 4 circles with arrows labelled `input/output`, and give the table.

**Worked answer (Final S26 Q1 iv) — write it like this.**

> **Equations read from the circuit:** new B = old A; new A = input XOR (old A AND old B); output = NOT (input AND old B).
>
> **Calculations** (state = (A, B)):
> - q0 (0,0), in 0: new A = 0 XOR (0·0) = 0, new B = 0 → q0; out = NOT(0·0) = 1.
> - q0 (0,0), in 1: new A = 1 XOR 0 = 1, new B = 0 → q2; out = NOT(1·0) = 1.
> - q1 (0,1), in 0: new A = 0 XOR (0·1) = 0, new B = 0 → q0; out = NOT(0·1) = 1.
> - q1 (0,1), in 1: new A = 1 XOR 0 = 1, new B = 0 → q2; out = NOT(1·1) = 0.
> - q2 (1,0), in 0: new A = 0 XOR (1·0) = 0, new B = 1 → q1; out = NOT(0·0) = 1.
> - q2 (1,0), in 1: new A = 1 XOR 0 = 1, new B = 1 → q3; out = NOT(1·0) = 1.
> - q3 (1,1), in 0: new A = 0 XOR (1·1) = 1, new B = 1 → q3; out = NOT(0·1) = 1.
> - q3 (1,1), in 1: new A = 1 XOR 1 = 0, new B = 1 → q1; out = NOT(1·1) = 0.
>
> | State | input 0 | input 1 |
> |---|---|---|
> | q0 (start) | q0, 1 | q2, 1 |
> | q1 | q0, 1 | q2, 0 |
> | q2 | q1, 1 | q3, 1 |
> | q3 | q3, 1 | q1, 0 |
>
> Arrows: q0 –0/1→ q0, q0 –1/1→ q2, q1 –0/1→ q0, q1 –1/0→ q2, q2 –0/1→ q1, q2 –1/1→ q3, q3 –0/1→ q3, q3 –1/0→ q1.

**Moore → Mealy (easy):** put the output of the state you **enter** on each arrow. States do not change.
**Mealy → Moore:** look at the outputs on arrows **entering** each state. If they differ, **split** the state into copies (q⁰ prints 0, q¹ prints 1). Each copy keeps all the old outgoing arrows. See practice M3.

**Mistakes that lose marks.**
- Mixing up A and B. A is before the DELAY, B is after.
- Computing new B from the gates. new B is always just old A.
- Writing only the table, without the 8 calculations.
- Moore output one letter too short (forgetting the start state's output).

Deeper: [05-moore-mealy.md](05-moore-mealy.md).

---

### 3.8 Definitions with examples (5 marks)

Final S26 Q3 i asked: PDA, CNF, Turing machine, pumping lemma, Mealy machine, "with examples". 5 terms × 1 mark. Each answer: **one clear sentence + one tiny example**. Model answers are in [section 4](#4-definitions-and-short-questions-model-answers). Learn those five first, then the rest.

---

### 3.9 NFA → DFA (4 marks in the mid)

**What it is.** An **NFA** (nondeterministic FA) may have **several** arrows for the same letter, **no** arrow for a letter, or **Λ-arrows** (free jumps). It accepts if **any** path ends in a final state. Every NFA can be turned into a DFA.

Analogy: an NFA is a person exploring a maze who can clone themselves at every fork. The DFA keeps track of **the set of rooms where clones are standing**. Each set is one DFA state.

**How it is asked.** Mid S26 Q2 b: "Convert the following NFA to DFA using the direct method." Her Assignment 4 this term: NFA and DFA for six languages.

**Method (the direct / subset method).**
1. **Λ-closure** of a set = the set plus every state you can reach by Λ-arrows alone.
2. DFA start = Λ-closure of the NFA start.
3. For each DFA state (a set) and each letter: collect where every member goes on that letter, then take the Λ-closure. That set is the next DFA state.
4. Keep going until no new sets appear. The empty set ∅ is a dead state.
5. A DFA state is final if it **contains any** NFA final state.
6. Present as a table. Show the working for at least two rows.

**Worked answer (Mid S26 Q2 b) — write it like this.**

> **NFA over {0, 1}:** start 1. 1 –1→ 1, 1 –0→ 2, 1 –0→ 3; 2 –0→ 2, 2 –1→ 4; 4 –0→ 4, 4 –Λ→ 3; 3 –0→ 5, 3 –1→ 5. Finals: 4, 5.
> Λ-closure(4) = {3, 4}. Every other state's closure is itself.
>
> | DFA state | 0 | 1 | final? |
> |---|---|---|---|
> | → {1} | {2,3} | {1} | |
> | {2,3} | {2,5} | {3,4,5} | |
> | {2,5} | {2} | {3,4} | ✔ |
> | {3,4,5} | {3,4,5} | {5} | ✔ |
> | {2} | {2} | {3,4} | |
> | {3,4} | {3,4,5} | {5} | ✔ |
> | {5} | ∅ | ∅ | ✔ |
> | ∅ | ∅ | ∅ | dead |
>
> Working for {2,3} on 1: 2 –1→ 4, closure {3,4}; 3 –1→ 5. Together {3,4,5}.
> Working for {3,4,5} on 0: 3 –0→ 5; 4 –0→ 4, closure {3,4}; 5 has no 0-arrow. Together {3,4,5}.

**Mistakes that lose marks.**
- Forgetting the Λ-closure after a move (here, missing 3 when you reach 4).
- Marking finals wrongly: any set that **contains** 4 or 5 is final.
- Leaving out the ∅ dead state.

Deeper: [04-nfa-to-dfa.md](04-nfa-to-dfa.md).

---

### 3.10 Writing regular expressions (6 marks in the mid; a tool everywhere)

**What it is.** A formula for a language. Building blocks: letters, Λ, **+** (or), side by side (then), **\*** (repeat 0 or more times).

**How it is asked.** Mid S26 Q2 a (2 marks each): over {a, b, c} with no bb; over {a, b, c} starting with aa or bb and not ending in a double letter; over {a, b} with an even number of b's.

**Method.**
1. List the shortest words in the language, and a few that are not.
2. Find what is **forced** (start, end, a required piece) and what is **free** (anything = (a + b)\*).
3. For "does **not** contain …": build the word from **safe blocks** that can never create the forbidden piece, then add an allowed ending.
4. **Test** on Λ, the shortest word in, and one word out.

**Worked answers (Mid S26 Q2 a).**

> 1. **Over {a, b, c}, no bb.** Safe blocks: a, c, and a b that is followed by a non-b (ba, bc). The word may end in one b.
>    **(a + c + ba + bc)\*(Λ + b)**. Tests: Λ ✔, `cb` ✔, `abba` ✗ (bb cannot be built).
> 2. **Over {a, b, c}, starts with aa or bb, does not end in a double letter.** Length-3 words share letters between start and end, so list them separately.
>    **aa(b + c) + bb(a + c) + (aa + bb)(a + b + c)\*(ab + ac + ba + bc + ca + cb)**.
> 3. **Over {a, b}, even number of b's.** b's come in pairs, with any a's around them.
>    **a\*(ba\*ba\*)\***. Tests: Λ ✔, `aaa` ✔ (zero b's is even), `bab` ✔, `ab` ✗.

**Ten REs worth knowing by heart** (all checked):

| Language over {a, b} | RE |
|---|---|
| contains aa | (a + b)\*aa(a + b)\* |
| no aa | (b + ab)\*(Λ + a) |
| starts and ends with the same letter | a + b + a(a + b)\*a + b(a + b)\*b |
| even length | ((a + b)(a + b))\* |
| exactly one a | b\*ab\* |
| even number of b's | a\*(ba\*ba\*)\* |
| odd number of a's | b\*ab\*(ab\*ab\*)\* |
| second-to-last letter is a | (a + b)\*a(a + b) |
| no substring ab | b\*a\* |
| EVEN-EVEN | (aa + bb + (ab + ba)(aa + bb)\*(ab + ba))\* |

**Mistakes:** forgetting Λ when it belongs; writing x\*xx\* for "odd" (it also makes xx); not testing.

Deeper: [01-languages-recursive-defs-regex.md](01-languages-recursive-defs-regex.md) §1.4.

---

### 3.11 S\* and recursive definitions (5 marks in the mid; if time)

**S\*** = every word you can make by gluing **zero or more** words of S. It always contains Λ.

> **Mid S26 Q1 a (2):** S = {aa, ab}. S\* = {Λ, aa, ab, aaaa, aaab, abaa, abab, …}. In words: all strings of **even length** with an **a in every odd position** (1st, 3rd, 5th …). RE: (aa + ab)\*.

**Recursive definition** = three rules: (1) base words, (2) "if w is in L, then … is in L", (3) nothing else is in L.

> **Mid S26 Q1 b (3):** even-length strings over {a, b}.
> Rule 1: Λ is in L. Rule 2: if w is in L, then waa, wab, wba, wbb are in L. Rule 3: nothing else is in L.
> Example build: Λ → ab → abba.

Deeper: [01-languages-recursive-defs-regex.md](01-languages-recursive-defs-regex.md) §1.2–1.3.

---

### 3.12 Pumping lemma and Turing machine (definitions; a proof if time)

**Pumping lemma (regular languages), plain words:** if an FA with N states accepts a long word (longer than N), the path must visit some state twice, so it has a loop. You can go round that loop 0, 1, 2 … times and every result is still accepted.
Formal: if L is regular and infinite, there is N such that every w in L with length > N can be split w = xyz with y ≠ Λ, length(xy) ≤ N, and xyⁿz in L for every n ≥ 0.

**Use it to prove "not regular" (4 lines):**
> Assume aⁿbⁿ is regular, accepted by an FA with N states. Take w = aᴺbᴺ. Since length(xy) ≤ N, y is only a's: y = aᵏ, k ≥ 1. Then xy²z = aᴺ⁺ᵏbᴺ has more a's than b's, so it is not in the language. Contradiction, so aⁿbⁿ is not regular.

**Turing machine, plain words:** a machine with an endless tape, a head that can **read and write** and move **left or right**, and a HALT state. It can do anything a computer can do (Church–Turing thesis). FA ⊂ PDA ⊂ TM.

Deeper: [07-pda-tm-pumping-lemma.md](07-pda-tm-pumping-lemma.md) §7.2–7.3.

---

### 3.13 Parse trees and ambiguity (if time)

- **Parse (derivation) tree:** S at the top; each rule used draws lines down to the symbols it produced; reading the leaves left to right gives the word.
- **Ambiguous grammar:** some word has **two different trees**. Example: S → SS | a; the word `aaa` has two trees (split as (aa)a or a(aa)). To answer, draw both trees for one word.

Deeper: [06-cfg-trees-ambiguity-cnf.md](06-cfg-trees-ambiguity-cnf.md) §6.5–6.6.

---

## 4. Definitions and short questions (model answers)

Write each as: definition sentence + tiny example. Two or three lines each. The first five came in the Spring 2026 final.

1. **PDA (pushdown automaton).** A finite automaton with an added stack. Each move depends on the state, the input letter (or Λ) and the top of the stack, and can push or pop stack symbols. PDAs accept exactly the context-free languages. Example: push A for each a, pop A for each b, accept when the stack is empty: this accepts aⁿbⁿ.
2. **CNF (Chomsky Normal Form).** A CFG is in CNF if every rule is A → BC (two nonterminals) or A → a (one terminal). Every context-free language without Λ has a CNF grammar. Example: S → AB | AX, X → SB, A → a, B → b generates aⁿbⁿ (n ≥ 1).
3. **Turing machine.** A machine with an infinite tape, a head that reads, writes and moves left or right, a finite set of states and a HALT state; δ(state, symbol) = (new state, symbol to write, L or R). It is the most powerful model: it can compute anything an algorithm can. Example: a TM that marks one a as A and one b as B on each pass accepts aⁿbⁿ.
4. **Pumping lemma.** If L is an infinite regular language accepted by an FA with N states, every word w in L longer than N can be written w = xyz with y ≠ Λ and length(xy) ≤ N, such that xyⁿz is in L for all n ≥ 0. Example use: aⁿbⁿ is not regular, because pumping the a's breaks the balance.
5. **Mealy machine.** A finite machine with output where the output is written on each transition as input/output; it has no final states and an input of length n gives an output of length n. Example: one state with loops 0/1 and 1/0 is the 1's complement machine: 1101 → 0010.
6. **Moore machine.** A finite machine with output where each state has an output letter; the start state prints first, so an input of length n gives an output of length n + 1. Example: states q0/0 and q1/1 with every a going to q1 and every b to q0 prints 1 after each a.
7. **DFA.** Five parts (Q, Σ, δ, q₀, F): states, alphabet, transition function giving exactly one next state for every state and letter, a start state and final states. Example: two states (even ±, odd) swapping on every letter accept even-length words.
8. **NFA.** Like a DFA, but a state may have zero, one or many arrows for a letter, and Λ-arrows; a word is accepted if some path ends in a final state. Every NFA has an equivalent DFA.
9. **Transition graph (TG).** A machine whose arrows may be labelled with strings or Λ, with possibly several start states; a word is accepted if some path spells it and ends in a final state. Example: one arrow − –abb→ + accepts only abb.
10. **GTG.** A TG whose arrows are labelled with regular expressions. Example: − –a\*b→ +.
11. **Regular expression.** Defined by rules: every letter and Λ is an RE; if r₁, r₂ are REs, so are (r₁), r₁r₂, r₁ + r₂ and r₁\*; nothing else is. Example: (a + b)\*aa(a + b)\* = contains aa.
12. **Kleene's theorem.** A language defined by an FA, a TG or a regular expression can be defined by all three. Proof in three parts: FA ⇒ TG (every FA is a TG), TG ⇒ RE (state elimination), RE ⇒ FA (union, concatenation and star constructions).
13. **CFG.** Terminals, nonterminals with a start symbol S, and finite rules N → string of terminals and nonterminals. Its language is every terminal string derivable from S. Example: S → aSb | Λ gives aⁿbⁿ.
14. **Ambiguous grammar.** A CFG where some word has two different derivation trees. Example: S → SS | a, where aaa has two trees.
15. **Regular language.** A language accepted by some FA (equivalently, described by an RE). Example: even number of b's.
16. **Kleene star S\*.** All concatenations of zero or more words of S; it always contains Λ. Example: {a}\* = {Λ, a, aa, …}.
17. **Λ (lambda).** The empty string, length 0. Note ∅ (no words) is not {Λ} (one word, the empty one).
18. **Nullable nonterminal.** One that can derive Λ. Example: with B → Λ and A → B, both A and B are nullable.
19. **Unit production.** A rule with one nonterminal alone on the right, like A → B. CNF removes them.
20. **Dead (trap) state.** A non-final state that loops to itself on every letter; once entered, the word cannot be accepted.

**Short questions that come up**
- *DFA vs NFA?* DFA: exactly one arrow per letter from every state, no Λ-arrows. NFA: any number, Λ allowed. They accept the same languages.
- *Moore vs Mealy?* Moore prints on states (output n + 1 long), Mealy prints on arrows (output n long).
- *FA vs PDA vs TM?* FA has no memory beyond its state; PDA adds a stack; TM adds a read-write tape. Regular ⊂ context-free ⊂ recursively enumerable.
- *Is every regular language context-free?* Yes: turn the DFA into a grammar (P → xQ for each edge, P → Λ for finals).
- *Why can no FA accept aⁿbⁿ?* It would need to remember an unlimited count, but it has finitely many states (pumping lemma).

---

## 5. Study plan

The date sheet was not out on 22 Dec. Use the first 2 hours now, then the day plan. If you have fewer days, keep the order and cut from the bottom.

### If time is short: the first 2 hours

| Time | Do this | Marks it protects |
|---|---|---|
| 0:00–0:20 | Read section 2 and the Mealy circuit method (3.7). Do the worked answer yourself from the equations. | 5 |
| 0:20–0:50 | DFA method (3.3). Draw "does not end in aaa or bbb" and "no aaa or bbb" from memory. | 5–6 |
| 0:50–1:20 | TG → RE (3.4). Redo the final's TG on paper, one line per removal. | 5 |
| 1:20–1:45 | CNF 5 steps (3.5). Redo the final's grammar. | 5 |
| 1:45–2:00 | Learn definitions 1–5 (section 4). | 5 |

That is about 25 marks of method. The two 10-mark questions (PDA, CFG) come next.

### Full plan by day

| Day | Morning | Afternoon | Evening |
|---|---|---|---|
| 1 | Section 2 + DFA design (3.3). Practice D1–D3. | REs (3.10) + S\*/recursive (3.11). Practice R1–R3. | TG → RE (3.4). Practice T1–T2. |
| 2 | Kleene star/union (3.6). Practice K1–K2. | NFA → DFA (3.9). Practice N1–N2. | Mealy circuit + Moore ↔ Mealy (3.7). Practice M1–M3. |
| 3 | CFG writing (3.2). Practice G1–G3. | CNF (3.5). Practice C1–C2. Do each twice. | Definitions 1–20 (section 4). Say them aloud. |
| 4 | PDA (3.1). Draw aⁿbⁿ, then the 3-branch final answer from memory. | Practice P1–P3. | Pumping lemma proof (3.12), parse trees (3.13). Then section 8: every Easy and Medium question. |
| 5 | Sit the Spring 2026 final as a timed paper (3 hours) using [08-past-papers-solved.md](08-past-papers-solved.md) for the questions. | Mark yourself against this guide. Redo every part you lost marks on. Then the section 8 Hard questions: write the trap in one line before you answer. | Extra problems from [09-practice-problems.md](09-practice-problems.md) for your weakest two topics. |
| Night before | Section 6 only. Sleep. | | |

**In the exam hall:** attempt every part, even half. Write the method steps as headings; steps earn marks even if the final answer slips. State any assumption in one line ("answered over {0, 1}").

---

## 6. Last-night revision (one page)

- **Paper:** 3 h, 50 marks. Q1 (20): FA star · TG → RE · 2 DFAs · Mealy circuit. Q2 (15): CNF · CFGs + union/star. Q3 (15): 5 definitions · PDA (10).
- **DFA:** states = what you must remember · one arrow per letter from every state · dead state · "not contain" → dead state; "not end in" → states you can leave · complement = swap finals · test Λ, one in, one out.
- **TG → RE:** new − (no arrows in), new + (no arrows out) · merge parallel with + · remove X: r₁(r₂)\*r₃ for every in/out pair · last label = answer.
- **Star of FA:** sets of old states · start {x₁} is final · when a set has an old final, add x₁ · watch the {x₁}-again trap · describe the language.
- **Union:** pairs, final if either. **Concatenation:** sets, add y₁ when FA₁ is final, final if an FA₂ final is inside.
- **NFA → DFA:** start = Λ-closure · move then close · ∅ = dead · final if it contains an NFA final.
- **Mealy circuit:** A before DELAY, B after · new B = old A · write new A and output equations · 8 calculations · q0=00 q1=01 q2=10 q3=11.
- **Moore → Mealy:** output of entered state on the arrow. **Mealy → Moore:** split states by incoming outputs.
- **CFG:** matched counts → aSb · blocks → S → ABC · DFA → CFG: P → xQ, final P → Λ · rename first · union S → S₁|S₂ · concat S → S₁S₂ · star S → S₁S | Λ.
- **CNF (her order):** S₀ → S · remove Λ (all combinations) · remove units · X → a for terminals in long bodies · split long bodies · check shapes.
- **PDA:** push $ · push per letter of first block · Λ to switch · pop per letter of matching block · skip free blocks · pop $ → final · "or" → one branch each · trace one in, one out.
- **Definitions:** PDA, CNF, TM, pumping lemma, Mealy (+ Moore, NFA, TG, Kleene). One sentence + one example each.
- **REs to know:** no aa (b + ab)\*(Λ + a) · even b's a\*(ba\*ba\*)\* · EVEN-EVEN (aa + bb + (ab + ba)(aa + bb)\*(ab + ba))\*.

---

## 7. Practice questions with answers

Try each one on paper first. Every answer here is checked by the script.

### PDA
**P1.** PDA for aⁱbʲcᵏ where i = k (j is anything).
> q0 –Λ,Λ→$→ q1; q1 –a,Λ→A→ q1; q1 –Λ→ q2; q2 –b,Λ→Λ→ q2 (skip b's); q2 –Λ→ q3; q3 –c,A→Λ→ q3; q3 –Λ,$→Λ→ q4 (final).

**P2.** PDA for aⁿbⁿcᵐdᵐ (n, m ≥ 0).
> q0 –Λ,Λ→$→ q1; q1 –a,Λ→A→ q1; q1 –Λ→ q2; q2 –b,A→Λ→ q2; q2 –Λ,$→$→ q3 (pop $ and push it back: "stack is empty, start again"); q3 –c,Λ→C→ q3; q3 –Λ→ q4; q4 –d,C→Λ→ q4; q4 –Λ,$→Λ→ q5 (final).

**P3.** PDA for aⁱbʲcᵏ where i = j **or** i = k.
> q0 –Λ,Λ→$→ s; s –Λ→ p1 and s –Λ→ t1.
> Branch i = j: p1 –a,Λ→A→ p1; p1 –Λ→ p2; p2 –b,A→Λ→ p2; p2 –Λ,$→Λ→ p3; p3 –c,Λ→Λ→ p3; p3 final.
> Branch i = k: t1 –a,Λ→A→ t1; t1 –Λ→ t2; t2 –b,Λ→Λ→ t2; t2 –Λ→ t3; t3 –c,A→Λ→ t3; t3 –Λ,$→Λ→ t4; t4 final.

### CFG
**G1.** CFG for aⁿbᵐcᵐdⁿ (n, m ≥ 0).
> S → aSd | T ; T → bTc | Λ

**G2.** L₁ = words ending in b, L₂ = aⁿbⁿ. Write CFGs, then L₁ + L₂, L₁L₂ and L₂\*.
> L₁: S₁ → aS₁ | bS₁ | b. L₂: S₂ → aS₂b | Λ.
> Union: S → S₁ | S₂. Concatenation: S → S₁S₂. Star of L₂: S → S₂S | Λ (with S₂ → aS₂b | Λ).

**G3.** Turn the DFA for "even number of b's" (E start and final, O; a stays, b switches) into a CFG.
> S → aS | bO | Λ ; O → aO | bS

### DFA
**D1.** DFA over {a, b} for words containing aba.
> | | a | b |
> |---|---|---|
> | − 0 | 1 | 0 |
> | 1 (ends a) | 1 | 2 |
> | 2 (ends ab) | 3 | 0 |
> | + 3 (seen aba) | 3 | 3 |

**D2.** Even number of a's **and** ends in b.
> States = (parity of a's, ends in b?). E0 = even, does not end in b (start); Eb; O0; Ob. Final: Eb only.
> | | a | b |
> |---|---|---|
> | − E0 | O0 | Eb |
> | + Eb | O0 | Eb |
> | O0 | E0 | Ob |
> | Ob | E0 | Ob |

**D3.** Over {0, 1}: number of 1's divisible by 3.
> States 0 (start, final), 1, 2. On 0 stay. On 1: 0 → 1 → 2 → 0.

### TG → RE
**T1.** FA: x (start) and y (final). x –a→ x, x –b→ y, y –a→ x, y –b→ y. Find the RE.
> New − –Λ→ x and y –Λ→ +. Remove y (loop b): x –bb\*a→ x (new loop) and x –bb\*→ +. x's loop is now a + bb\*a. Remove x: **(a + bb\*a)\*bb\***. (Same language as (a + b)\*b, "ends in b".)

**T2.** TG: − –ab→ 1, 1 has a loop ba, 1 –b→ +, − –aa→ +, + has a loop a. Find the RE.
> + has a loop, so add + –Λ→ F. Remove 1: − –ab(ba)\*b→ +. Merge: − –(ab(ba)\*b + aa)→ +. Remove +: **(ab(ba)\*b + aa)a\***.

### CNF
**C1.** Convert S → AB | aB, A → aAb | Λ, B → bB | b.
> 1. S₀ → S. 2. A nullable: S → AB | B | aB; A → aAb | ab. 3. Units S₀ → S and S → B: S₀ → AB | aB | bB | b (S is no longer used and can be dropped). 4. X → a, Y → b: S₀ → AB | XB | YB | b; A → XAY | XY; B → YB | b. 5. A → XAY becomes A → XZ, Z → AY.
> **Answer:** S₀ → AB | XB | YB | b ; A → XZ | XY ; Z → AY ; B → YB | b ; X → a ; Y → b.

**C2.** Convert S → ABa, A → aab, B → Ac.
> No Λ, no units. Terminals: X → a, Y → b, Z → c: S → ABX, A → XXY, B → AZ. Split: S → AR, R → BX; A → XT, T → XY.
> **Answer:** S → AR ; R → BX ; A → XT ; T → XY ; B → AZ ; X → a ; Y → b ; Z → c. (Language: the single word aabaabca.)

### Kleene constructions
**K1.** FA for "ends in b": x₁ (start) –a→ x₁, x₁ –b→ x₂; x₂ (final) –a→ x₁, x₂ –b→ x₂. Build its star.
> Trap: {x₁} comes back on `a`, but `a` must not be accepted. So use a separate start.
> | z | set | a | b | |
> |---|---|---|---|---|
> | z1 | start ({x₁}, only at the very beginning) | z2 | z3 | ± |
> | z2 | {x₁} | z2 | z3 | not final |
> | z3 | {x₂} + x₁ = {x₁, x₂} | z2 | z3 | + |
> Language: Λ + (a + b)\*b (empty, or ends in b).

**K2.** Union of FA₁ = "starts with a" (x₁ −, x₁ –a→ x₂ +, x₁ –b→ x₃ dead, x₂ and x₃ loop) and FA₂ = "even number of b's" (y₁ ±, y₂; a stays, b switches).
> | z | pair | a | b | final? |
> |---|---|---|---|---|
> | ± z1 | x₁, y₁ | z2 | z3 | yes (y₁) |
> | + z2 | x₂, y₁ | z2 | z4 | yes |
> | z3 | x₃, y₂ | z3 | z5 | no |
> | + z4 | x₂, y₂ | z4 | z2 | yes (x₂) |
> | + z5 | x₃, y₁ | z5 | z3 | yes (y₁) |

### Moore / Mealy
**M1.** Circuit: new A = input XOR old B, new B = old A, output = input AND old A. Build the Mealy machine.
> | State (A,B) | input 0 | input 1 |
> |---|---|---|
> | q0 (0,0) | q0, 0 | q2, 0 |
> | q1 (0,1) | q2, 0 | q0, 0 |
> | q2 (1,0) | q1, 0 | q3, 1 |
> | q3 (1,1) | q3, 0 | q1, 1 |
> Example: q1, input 0: new A = 0 XOR 1 = 1, new B = 0 → (1,0) = q2; output = 0 AND 0 = 0.

**M2.** Moore → Mealy: q0 prints 0, q1 prints 1; from either state, a → q1 and b → q0.
> q0 –a/1→ q1, q0 –b/0→ q0, q1 –a/1→ q1, q1 –b/0→ q0.

**M3.** Mealy → Moore: A: a/0 → A, b/1 → B; B: a/1 → A, b/0 → B (start A).
> Into A: 0 (from A) and 1 (from B) → split A⁰, A¹. Into B: 1 (from A) and 0 (from B) → split B¹, B⁰.
> | Moore state | a | b | prints |
> |---|---|---|---|
> | A⁰ (start) | A⁰ | B¹ | 0 |
> | A¹ | A⁰ | B¹ | 1 |
> | B⁰ | A¹ | B⁰ | 0 |
> | B¹ | A¹ | B⁰ | 1 |

### NFA → DFA
**N1.** NFA over {0, 1}: 1 loops on 0, 1; 1 –0→ 2; 2 –1→ 3 (final). (Ends in 01.)
> | DFA state | 0 | 1 | final? |
> |---|---|---|---|
> | → {1} | {1,2} | {1} | |
> | {1,2} | {1,2} | {1,3} | |
> | {1,3} | {1,2} | {1} | ✔ |

**N2.** NFA over {a, b}: q0 loops on b; q0 –a→ q1; q1 –Λ→ q2; q2 loops on b; q2 –a→ q3 (final). (Language b\*ab\*a.)
> | DFA state | a | b | final? |
> |---|---|---|---|
> | → {q0} | {q1,q2} | {q0} | |
> | {q1,q2} | {q3} | {q2} | |
> | {q2} | {q3} | {q2} | |
> | {q3} | ∅ | ∅ | ✔ |
> | ∅ | ∅ | ∅ | dead |

### Regular expressions
**R1.** Exactly two a's: **b\*ab\*ab\***.
**R2.** Every b is immediately followed by an a: **(a + ba)\***.
**R3.** Over {a, b, c}, starts with c and ends with a: **c(a + b + c)\*a**.

### S\*, recursive definitions, pumping lemma
**S1.** S = {a, bb}. Describe S\*.
> All strings in which every run of b's has even length (b's come in pairs). Λ is included. Example in: abba; out: aba.

**S2.** Recursive definition of strings over {a, b} that start with b.
> Rule 1: b is in L. Rule 2: if w is in L, then wa and wb are in L. Rule 3: nothing else is in L.

**S3.** Prove {aⁿbaⁿ} is not regular.
> Assume an FA with N states accepts it. Take w = aᴺbaᴺ. Since length(xy) ≤ N, y = aᵏ with k ≥ 1, inside the first block. Then xy²z = aᴺ⁺ᵏbaᴺ has unequal blocks, so it is not in the language. Contradiction.

---

## 8. Easy / Medium / Hard ladder (full-marks practice)

Papers are set so that weak, average and top students score differently. **Easy** = the standard method on a standard language (every student who studied gets these). **Medium** = the same method on a language you have not seen. **Hard (tricky)** = a small trap that changes the answer; this is what separates an A from a B. Do all Easy first, then Medium, then Hard. For each Hard question, write the trap in one line before you answer.

**The topper's habit (use it on every question):** before answering, (1) write the shortest 3–4 words that must be **in** and 2 that must be **out**, including Λ; (2) read every word of the question twice, especially **contain / end in / start with, exactly / at least, and / or, ≠**; (3) after answering, run your 3–4 test words through your answer.

### 8.1 PDA

**Easy.** PDA for aⁿcbⁿ (n ≥ 0).
> q0 –Λ,Λ→$→ q1; q1 –a,Λ→A→ q1 (push per a); q1 –c,Λ→Λ→ q2 (the c marks the middle); q2 –b,A→Λ→ q2 (pop per b); q2 –Λ,$→Λ→ q3 (final). Trace `acb`: push A, read c, pop A, $ → accept.

**Medium.** PDA for wcwᴿ, w any string of a's and b's (example: abcba).
> q0 –Λ,Λ→$→ q1; q1 –a,Λ→A→ q1; q1 –b,Λ→B→ q1; q1 –c,Λ→Λ→ q2; q2 –a,A→Λ→ q2; q2 –b,B→Λ→ q2; q2 –Λ,$→Λ→ q3 (final). The second half is popped in reverse order, which is exactly wᴿ.

**Hard (tricky).** PDA for aⁱbʲ where **i ≠ j**.
> **Trap:** "≠" is two cases (more a's, or more b's). Most students build only the "equal" machine, or accept when the counts are equal.
> **How a topper spots it:** test words: `a` in, `b` in, `aab` in, `abb` in, `ab` out, Λ out. Λ out means you cannot accept on an empty stack at the start.
> q0 –Λ,Λ→$→ q1; q1 –a,Λ→A→ q1; q1 –Λ,Λ→Λ→ q2; q2 –b,A→Λ→ q2 (match pairs).
> More a's: q2 –Λ,A→A→ q3 (final): an A is still on the stack at the end (pop it and push it back, just to look).
> More b's: q2 –b,$→$→ q4 (a b arrived with no A left); q4 –b,Λ→Λ→ q4; q4 final.
> Check: `ab` pops to $, but neither exit fits, so rejected ✔. `abb`: second b sees $ → q4 → accepted ✔.

### 8.2 CFG

**Easy.** CFG for words over {a, b} that start with a.
> S → aX ; X → aX | bX | Λ

**Medium.** CFG for aⁿbᵐ with m > n (more b's than a's).
> S → aSb | B ; B → bB | b. (aSb keeps the pairs equal; B adds at least one extra b in the middle.)

**Hard (tricky).** CFG for aⁱbʲ with **i ≠ j**.
> **Trap:** two cases again, and you must not allow the letters to mix (ba is not in the language).
> **How a topper spots it:** test `a` (in), `b` (in), `ab` (out), `ba` (out).
> S → aSb | A | B ; A → aA | a ; B → bB | b. (Build matched pairs, then put at least one extra a, or at least one extra b, in the middle.)

### 8.3 DFA

**Easy.** DFA for words over {a, b} that end in a.
> − 0: a → 1, b → 0. + 1: a → 1, b → 0.

**Medium.** DFA for words in which every a is immediately followed by b.
> ± S: a → A, b → S. A (just read an a, need b): a → D, b → S. D dead (loops on a, b). Final: S only. (So `ab`, `bab`, Λ in; `a`, `aab` out.)

**Hard (tricky).** DFA for words containing **exactly one** aa.
> **Trap:** `aaa` contains aa **twice** (positions 1–2 and 2–3 overlap), so it must be rejected. Students who count "blocks" of aa accept it.
> **How a topper spots it:** test `aa` in, `aab` in, `aaa` out, `aabaa` out, `abab` out.
>
> | State | Meaning | a | b |
> |---|---|---|---|
> | − N0 | no aa yet, last letter not a | A0 | N0 |
> | A0 | no aa yet, last letter a | A1 | N0 |
> | + A1 | one aa, last letter a | D | N1 |
> | + N1 | one aa, last letter b | A1 | N1 |
> | D | two or more aa (dead) | D | D |
>
> (From N1, reading a goes to A1: another a after that would make a second aa, which is exactly what A1 → D says.)

### 8.4 TG → RE

**Easy.** TG: − –a→ 1, 1 has a loop a, 1 –b→ +.
> Remove 1: − –a a\* b→ +. **RE = aa\*b.**

**Medium.** FA: x (start) and y (final); x –a→ y, x –b→ x, y –a→ y, y –b→ x.
> Add − –Λ→ x and y –Λ→ +. Remove y (loop a): x –aa\*b→ x and x –aa\*→ +. x's loop is now b + aa\*b. Remove x: **RE = (b + aa\*b)\*aa\***. (It is "ends in a".)

**Hard (tricky).** q is the start state and a final state; q –a→ r; r has a loop a; r –b→ q; r is also final.
> **Trap:** the start state is final **and** has an arrow coming in, and there are two finals. Skipping the new − and + loses Λ or the words that end in r.
> **How a topper spots it:** "±" on a state with arrows into it → add new − and +. Test words: Λ in, `a` in, `ab` in, `b` out.
> New − –Λ→ q; q –Λ→ +; r –Λ→ +. Remove r (loop a): q –aa\*b→ q (loop), q –aa\*→ +. Now q → + carries (Λ + aa\*). Remove q: **RE = (aa\*b)\*(Λ + aa\*)**.

### 8.5 CNF

**Easy.** Convert S → aS | a.
> No Λ, no units. X → a. **S → XS | a ; X → a.**

**Medium.** Convert S → AB, A → aA | a, B → bB | Λ.
> Step 1: S₀ → S (S is never on a right side, so S₀ just copies S; you may keep S as the start). Step 2: B nullable: S → AB | A ; B → bB | b. Step 3: S → A gives S → aA | a. Step 4: X → a, Y → b.
> **S → AB | XA | a ; A → XA | a ; B → YB | b ; X → a ; Y → b.**

**Hard (tricky).** Convert S → aSb | Λ.
> **Trap:** Λ is **in** the language, so it cannot be removed completely. In CNF it is kept only as S₀ → Λ, and that is why the new start S₀ is needed (S appears on the right in aSb).
> **How a topper spots it:** ask "is Λ in the language?" before step 2.
> Step 1: S₀ → S. Step 2: S nullable: S → aSb | ab, and S₀ → S | Λ. Step 3: S₀ → aSb | ab | Λ. Step 4: X → a, Y → b: S₀ → XSY | XY | Λ ; S → XSY | XY. Step 5: XSY → XZ with Z → SY.
> **S₀ → XZ | XY | Λ ; S → XZ | XY ; Z → SY ; X → a ; Y → b.**

### 8.6 Kleene constructions

**Easy.** Union of FA₁ = "ends in a" (x₁ −, x₂ +; on a go to x₂, on b go to x₁) and FA₂ = "ends in b" (y₁ −, y₂ +; on b go to y₂, on a go to y₁).
> z1 = (x₁, y₁) start, not final: a → z2, b → z3. z2 = (x₂, y₁) +: a → z2, b → z3. z3 = (x₁, y₂) +: a → z2, b → z3. Language: every word except Λ.

**Medium.** Concatenation FA₁ · FA₂, FA₁ = "ends in a" (as above), FA₂ = "starts with b" (y₁ −, y₁ –b→ y₂ +, y₂ loops on a, b; y₁ –a→ dead, which we leave out of the sets because it can never reach a final).
> | z | set | a | b | |
> |---|---|---|---|---|
> | − z1 | {x₁} | z2 | z1 | |
> | z2 | {x₂, y₁} (x₂ final → add y₁) | z2 | z3 | |
> | + z3 | {x₁, y₂} | z4 | z3 | + |
> | + z4 | {x₂, y₂, y₁} | z4 | z3 | + |
> Language: contains ab.

**Hard (tricky).** Find the star of the FA for **odd length** (x₁ −, x₂ +; every letter swaps them) and describe it.
> **Trap:** "odd-length words repeated" sounds like the answer, but every single letter is an odd-length word, so **any** word can be cut into one-letter pieces. The star is **all strings, (a + b)\***, including Λ.
> **How a topper spots it:** check whether the shortest words of L (here `a` and `b`) already generate everything.
> z1 = {x₁} ± : a, b → {x₂} + x₁ = {x₁, x₂} = z2. z2 + : a, b → {x₂, x₁} = z2. Both states final ⇒ (a + b)\*.

### 8.7 Moore / Mealy

**Easy.** Moore → Mealy. q0 prints 1, q1 prints 0; from either state, a → q0 and b → q1.
> q0 –a/1→ q0, q0 –b/0→ q1, q1 –a/1→ q0, q1 –b/0→ q1 (each arrow prints the output of the state it enters).

**Medium.** Mealy → Moore. A (start): 0/0 → A, 1/1 → B. B: 0/1 → A, 1/1 → B.
> Into A: 0 (from A) and 1 (from B) → split A⁰, A¹. Into B: 1 and 1 → B stays one state, printing 1.
> | Moore state | 0 | 1 | prints |
> |---|---|---|---|
> | A⁰ (start) | A⁰ | B | 0 |
> | A¹ | A⁰ | B | 1 |
> | B | A¹ | B | 1 |

**Hard (tricky).** Circuit: new A = input OR old B; new B = old A; output = **new A** AND old B.
> **Trap:** the output uses the **new** A (the value just computed), not the old one. Using old A gives a different table.
> **How a topper spots it:** trace where the output wire comes from: after the OR gate (new A) or after the DELAY (old value)?
> | State (A,B) | input 0 | input 1 |
> |---|---|---|
> | q0 (0,0) | q0, 0 | q2, 0 |
> | q1 (0,1) | q2, 1 | q2, 1 |
> | q2 (1,0) | q1, 0 | q3, 0 |
> | q3 (1,1) | q3, 1 | q3, 1 |
> Example: q1, input 0: new A = 0 OR 1 = 1, new B = 0 → q2; output = 1 AND 1 = 1.

### 8.8 NFA → DFA

**Easy.** NFA: 1 loops on a, b; 1 –b→ 2; 2 –b→ 3; 3 loops on a, b; 3 final (contains bb).
> | DFA state | a | b | final? |
> |---|---|---|---|
> | → {1} | {1} | {1,2} | |
> | {1,2} | {1} | {1,2,3} | |
> | {1,2,3} | {1,3} | {1,2,3} | ✔ |
> | {1,3} | {1,3} | {1,2,3} | ✔ |

**Medium.** NFA: q0 loops on a; q0 –Λ→ q1; q1 –b→ q1 and q1 –b→ q2; q2 final.
> Start = Λ-closure(q0) = {q0, q1}.
> | DFA state | a | b | final? |
> |---|---|---|---|
> | → {q0,q1} | {q0,q1} | {q1,q2} | |
> | {q1,q2} | ∅ | {q1,q2} | ✔ |
> | ∅ | ∅ | ∅ | dead |
> Language: a\*b⁺.

**Hard (tricky).** NFA: q0 –Λ→ q1; q1 –Λ→ q2; q1 –a→ q0; q2 –b→ q1; q2 final.
> **Trap:** the Λ-arrows form a **chain** (q0 → q1 → q2), so the start's closure already contains the final state: the DFA start is final and Λ is accepted. Students who follow only one Λ-hop miss q2.
> **How a topper spots it:** take closures until nothing new is added.
> Start = closure(q0) = {q0, q1, q2} (final). On a: q1 → q0, closure {q0, q1, q2}. On b: q2 → q1, closure {q1, q2} (final). From {q1, q2}: a → {q0, q1, q2}, b → {q1, q2}.
> Both DFA states are final and nothing is dead: **the NFA accepts every string**. Say this in one line; it shows you understood the result.

### 8.9 Regular expressions

**Easy.** Words that start with b: **b(a + b)\***.

**Medium.** Words that contain at least one a and at least one b: **(a + b)\*(ab + ba)(a + b)\***. (Somewhere the letter must change from a to b or b to a.)

**Hard (tricky).** Words that **do not end** in ab.
> **Trap:** the short words Λ, a and b do not end in ab and are easy to forget; (a + b)\*(aa + ba + bb) alone misses them.
> **How a topper spots it:** list words of length 0, 1, 2 first.
> **RE = Λ + a + b + (a + b)\*(aa + ba + bb)**

---

## How this guide was checked

`verify/exam_guide_checks.py` rebuilds every DFA, NFA table, star/union construction, RE, CFG, CNF grammar, PDA and Mealy/Moore table in this file and compares each one with a plain definition of its language on **all** strings up to length 7–10. Run it with `cd verify && python3 exam_guide_checks.py`. What it cannot check: the wording of page 2 of the final (read earlier, not re-read here), drawings, and the proofs in plain words (pumping lemma), which were checked by hand.

Sources: the Spring 2026 final and midterm papers by the same teacher, the teacher's slides (lectures 1–17, 23, 24, 28, 29, 32), her Assignment 4 and RE list, and her CNF steps from the 18 Dec class. Older, more detailed notes are in this folder ([README](README.md)).
