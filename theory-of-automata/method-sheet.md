# Theory of Automata — one-page method sheet

**S\*:** list by number of factors (0, 1, 2 …) → spot the pattern → describe in words + give an RE. Λ is always in S\*.

**Recursive definition:** Rule 1 base words · Rule 2 "if w ∈ L then …" · Rule 3 nothing else. Show one build.

**RE:** list short words → find forced parts → put (a+b)\* in the free gaps → for "NOT contain", use safe blocks + safe tail → test Λ, shortest in, one out.
Must-know: no aa (b+ab)\*(Λ+a) · even b's a\*(ba\*ba\*)\* · EVEN-EVEN (aa+bb+(ab+ba)(aa+bb)\*(ab+ba))\* · second-to-last a (a+b)\*a(a+b).

**DFA:** states = what you must remember · one edge per letter from every state · add dead state · complement = swap finals · AND/OR = product (pairs), finals by both/either · test it.
- substring/suffix → "how much of the pattern is matched"; counts → mod k; exact counts → 0,1,2,3+.
- "no aaa/bbb" → S,A1,A2,B1,B2 + dead. "not END in aaa/bbb" → replace dead by A3, B3 (non-final, can leave).

**TG → RE (state elimination):** new − with no in-edges, new + with no out-edges (Λ-edges) → merge parallel edges with + → remove each middle state X: p –r₁ r₂\* r₃→ q (r₂ = X's loop) → read the last edge.

**Kleene part 3 (z-states):**
- Union: pairs; final if either part final. Intersection: both final.
- Concatenation: sets; when FA₁ hits a final, add FA₂'s start; final if it contains an FA₂ final.
- Star: sets; start made final; when a set contains a final, add the old start.

**NFA → DFA (direct method):** start = Λ-closure(start) → for each set and letter: move then Λ-close → ∅ = dead → final if the set contains any NFA final. Show the table.

**Moore ↔ Mealy:** Moore→Mealy: put the entered state's output on each edge. Mealy→Moore: split each state by the outputs on its incoming edges (q⁰, q¹). Moore output is 1 longer (ignore the first letter when comparing).

**Circuit → Mealy:** label A (before DELAY) and B (after DELAY) → write new A, new B, output equations → 4 states q0=00, q1=01, q2=10, q3=11 → compute all 8 (state, input) cases → draw with input/output labels.

**CFG:** recursion makes matched pairs (aSb) · separate nonterminals for separate blocks (S→AB) · Λ ends recursion · DFA→CFG: Rᵢ → xRⱼ for each edge, Rᵢ → Λ for finals.
Union S→S₁|S₂ · Concatenation S→S₁S₂ · Star S→S₁S|Λ (rename nonterminals first).

**Ambiguous:** one word, two different trees (not just two orders of the same steps). Show both trees.

**CNF (A→BC or A→a):** ① remove Λ (nullables, all combinations) ② remove units (copy bodies) ③ X→a for terminals in long bodies ④ break long bodies with new variables. Check every rule fits.

**PDA:** push $ first · push per letter you must count · Λ-move to switch phase · pop per matching letter · accept when $ is on top at the end · "or" conditions → nondeterministic branches · palindromes → guess the middle.

**Pumping lemma (not regular):** assume N states → pick w = aᴺbᴺ-type word → |xy| ≤ N so y = aᵏ → pump to xy²z ∉ L → contradiction.

**Definitions (Q3 i):** one line + tiny example each: PDA, CNF, TM, pumping lemma, Mealy, Moore, NFA, TG, GTG, ambiguity, Kleene's theorem.

**Exam pattern (same teacher, S26):** Q1 ≈45% FA/TG/RE/Kleene/Mealy · Q2 ≈27% CNF + CFG building/closure · Q3 ≈28% definitions + one PDA.
