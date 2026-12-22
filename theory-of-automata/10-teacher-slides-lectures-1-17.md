# 10. The teacher's own slides for lectures 1–17, read in full (and her exercise lists solved)

The first pass could not open these slide files (old .ppt format), so lectures 4–19 were covered from Cohen. They have now been converted and read page by page: lectures 1, 2, 3, 4–5, 8, 10, 12, 13–14, 15 (TG & GTG), 16 and 17. Lecture 6, 7, 9 and 11 files were not in the shared folder. This page lists what her slides contain that the other notes did not, solves every exercise list she set on a slide, and points out two mistakes on her slides. Every DFA and regular expression below was checked by a script against all strings up to length 10.

## Lecture 2 — basics of languages

- **Valid vs invalid alphabet.** An alphabet may have letters made of several symbols, but **no letter may be a prefix of another** (a suffix is fine), otherwise a string can be split two ways. Her example: Σ₁ = {B, aB, bab, d} is **valid**; Σ₂ = {B, Ba, bab, d} is **invalid**, because BababB tokenizes both as (Ba)(bab)(B) and as (B)(abab)(B)… and the lexical analyser cannot decide.
- **Length counts letters, not symbols:** over Σ₁, s = BaBbabBd tokenizes as (B)(aB)(bab)(B)(d), so |s| = 5, and Rev(s) = dBbabaBB (reverse the letters, not the characters).
- Words vs strings: all words are strings, not all strings are words.
- Four ways to define a language: descriptive, recursive, regular expression, finite automaton.
- Her named languages (learn the names): EQUAL (#a = #b), EVEN-EVEN, INTEGER, EVEN, {aⁿbⁿ}, {aⁿbⁿaⁿ}, FACTORIAL {a^(n!)} = {a, aa, aaaaaa, …}, DOUBLEFACTORIAL {a^(n!) b^(n!)}, SQUARE {a^(n²)} = {a, aaaa, a⁹, …}, DOUBLESQUARE {a^(n²) b^(n²)}, PRIME {a^p}, PALINDROME {Λ, a, b, aa, bb, aaa, aba, bab, bbb, …}.

## Lecture 3 — Kleene star and plus

- L = {a, ab}: L* = Λ plus all strings that **do not start with b and do not contain bb**. abaaababa factors as ab|a|a|ab|ab|a.
- L = {xx, xxx}: L* = {Λ} ∪ {xⁿ : n ≥ 2} (every length except 1). xxxxxxx = xx|xx|xxx = xx|xxx|xx = xxx|xx|xx (factoring need not be unique).
- If L = ∅ then L* = {Λ}; L* is infinite unless L is ∅ or {Λ}.
- **S = {a, b, ab} and T = {a, b, bb} give S* = T*** (both are all strings of a and b) although S ≠ T.
- **Theorem S* = S\*\*** (she proves it, so learn the two cases): (1) S** ⊆ S*: every word of S** is made of factors from S*, each of which is made of factors from S, so it is in S*. (2) S* ⊆ S**: for any set A, A ⊆ A*; take A = S*. Both inclusions ⇒ equal.

## Lectures 4–5 — recursive definitions and REs

Her recursive definitions (three steps each: base words, rule, "nothing else"):
- Strings ending in a: (1) a ∈ L; (2) if x ∈ L then s x ∈ L for s ∈ Σ*.
- Begin and end with the same letter: (1) a, b ∈ L; (2) a s a and b s b ∈ L for s ∈ Σ*.
- Containing aa or bb: (1) aa, bb ∈ L; (2) s(aa)s and s(bb)s ∈ L.
- Exactly one a: (1) a ∈ L; (2) s a s ∈ L for s ∈ b*.

RE facts on her slides: r⁺ = r r*; {x, xx, …} = xx* = x⁺ = xx*x* = x*xx* = x⁺x* = x*x⁺ = x*x*xx*; S-ODD = x(xx)* = (xx)*x but **not** x*xx* (that gives xx too); language(a*b*) ≠ language((ab)*); (a+b)* = (a+b)*a(a+b)* + b*; at least two a's = (a+b)*a(a+b)*a(a+b)* = b*ab*a(a+b)* = (a+b)*ab*ab* = b*a(a+b)*ab*; exactly two a's = b*ab*ab*; at least one a and one b = (a+b)*a(a+b)*b(a+b)* + bb*aa*; words without both letters = a* + b*; b* + ab* = (Λ + a)b*; concatenation distributes over +.

Her two "define the language" questions: **a(a+b)\*** = all words starting with a; **a(a+b)\*b** = all words starting with a and ending with b.

## Lecture 8 — her RE exercise list, solved (Σ = {a, b})

| Language | Regular expression |
|---|---|
| Even number of a's | (b\*ab\*a)\*b\* |
| Odd number of a's | b\*ab\*(ab\*ab\*)\* |
| All words of length 4 | (a+b)(a+b)(a+b)(a+b) |
| a never doubled (no aa) | (b + ab)\*(a + Λ) |
| Do not contain ab | b\*a\* |
| Contain aab or baa | (a+b)\*(aab + baa)(a+b)\* |
| Length 3 or more | (a+b)(a+b)(a+b)(a+b)\* |
| Length 5 or less | (a+b+Λ)(a+b+Λ)(a+b+Λ)(a+b+Λ)(a+b+Λ) |

Also on the slide: EVEN-EVEN = [aa + bb + (ab+ba)(aa+bb)\*(ab+ba)]\*; the formal DFA 5-tuple (Q, Σ, δ, q₀, F); her table example Q = {a, b, c}, start a, F = {c}, δ: a →(0) a, (1) b; b →(0) c, (1) a; c →(0) b, (1) c; and the DFA for "no two consecutive 1's" (states A+, B+, C dead: A –0→ A, A –1→ B, B –0→ A, B –1→ C, C –0,1→ C).

## Lecture 10 — FA examples

- Her x, y, z machine (start x, final z; x –a→ y, x –b→ z, y –a→ x, y –b→ z, z –a,b→ z) accepts (a+b)\*b(a+b)\*: aaa ends in y (rejected), aaba ends in z (accepted).
- (a+b)(a+b)\* = (a+b)⁺; one ± state with an a,b loop = (a+b)\*; a machine with no final state, or whose final state can't be reached, accepts no words.
- Even length: two states 1± and 2, every letter swaps them.
- FAs are not unique (two different machines for a(a+b)\*).
- Triple letter (aaa or bbb): build a path for aaa, a path for bbb, then add the loops.
- **Third letter is b:** (a+b)(a+b)b(a+b)\*; the same language is (aab + abb + bab + bbb)(a+b)\*, showing REs aren't unique.

## Lecture 12 — NFA, and her Assignment 4 solved

Her NFA rules: one letter may go to more than one state, no dead state is needed, Λ (null) moves are allowed, and they are easier to build than DFAs. Examples on her slides: substring 01, substring 101 or 11, ending in a, ending in 00, containing aa.

**Assignment 4** (NFA and DFA for each):

1. **Contains 00 or 11.** NFA: q₀ loops on 0,1; q₀ –0→ p –0→ F and q₀ –1→ r –1→ F; F loops on 0,1. DFA: S –0→ A, S –1→ B; A –0→ F, A –1→ B; B –0→ A, B –1→ F; F+ loops on 0,1.
2. **Ends with 101.** NFA: q₀ loops on 0,1; q₀ –1→ q₁ –0→ q₂ –1→ q₃+. DFA (states = how much of 101 has been matched): 0 –0→ 0, 0 –1→ 1; 1 –0→ 2, 1 –1→ 1; 2 –0→ 0, 2 –1→ 3; 3+ –0→ 2, 3+ –1→ 1.
3. **a\* + (ab)\*.** NFA: start –Λ→ A+ (A loops on a) and start –Λ→ B+, B –a→ C, C –b→ B. DFA: S+ –a→ P+, S –b→ D; P+ –a→ A+, P –b→ B+; A+ –a→ A, A –b→ D; B+ –a→ C, B –b→ D; C –a→ D, C –b→ B; D dead.
4. **Last symbol is 0, or only 1's** ((0+1)\*0 + 1\*, which includes Λ). DFA: S+ (only 1's so far) –1→ S, –0→ Z; Z+ (ends in 0) –0→ Z, –1→ O; O (ends in 1 after a 0) –0→ Z, –1→ O. NFA: two branches from a Λ-start: one state q+ looping on 1 (for 1\*), and p looping on 0,1 with p –0→ f+ (for (0+1)\*0).
5. **Ends in 00 or 11** (01010100 yes, 000111010 no). NFA: q₀ loops on 0,1; q₀ –0→ p –0→ F₁+ and q₀ –1→ r –1→ F₂+. DFA: S –0→ A, S –1→ B; A –0→ A₂+, A –1→ B; B –0→ A, B –1→ B₂+; A₂ –0→ A₂, A₂ –1→ B; B₂ –0→ A, B₂ –1→ B₂.
6. **a\*b\*c\*.** NFA: q₀+ (loop a) –Λ→ q₁+ (loop b) –Λ→ q₂+ (loop c). Without Λ: q₀ –b→ q₁, q₀ –c→ q₂, q₁ –c→ q₂, all three final.

## Lectures 13–14 — NFA → DFA

- A language is **regular** if some FA recognizes it. Her two examples: M₁ = {w : at least one 1 and an even number of 0's after the last 1} = (0+1)\*1(00)\*; M₂ = {w : ends in 1}.
- NFA δ : Q × Σ_ε → P(Q); a DFA is automatically an NFA; an NFA with k states gives a DFA with at most 2ᵏ states. Running an NFA: clone a machine for each choice; a machine with no move dies; accept if any copy accepts.
- "1 in the third position from the back" = (0+1)\*1(0+1)(0+1).
- **Her worked example (Sipser's N₄):** states 1, 2, 3; start 1; F = {1}; 1 –Λ→ 3, 1 –b→ 2, 2 –a→ {2, 3}, 2 –b→ 3, 3 –a→ 1. Start state E({1}) = {1, 3}. Final DFA states are those containing 1. Transitions: {1,3} –a→ {1,3}, –b→ {2}; {2} –a→ {2,3}, –b→ {3}; {2,3} –a→ {1,2,3}, –b→ {3}; {3} –a→ {1,3}, –b→ ∅; {1,2,3} –a→ {1,2,3}, –b→ {2,3}; ∅ loops. Accepting: {1,3} and {1,2,3}. ({1} and {1,2} are unreachable and removed.)
- **Her second example (step-by-step table method):** q₀ –a→ {q₀, q₁}, q₀ –b→ q₀, q₁ –b→ q₂, F = {q₂}. DFA states q₀, {q₀,q₁}, {q₀,q₂}; {q₀,q₁} –a→ {q₀,q₁}, –b→ {q₀,q₂}; {q₀,q₂} –a→ {q₀,q₁}, –b→ q₀; final {q₀,q₂}. Language: strings ending in ab.
- Her MCQ: the minimal DFA for (0+1)\*10 has **3 states**.

## Lecture 15 — TG and GTG

TG rules on her slide: more than one start or final state allowed, no dead state needed, one letter may go to several states, edges may read substrings or Λ. Her TG examples: (a+b)\*(aaa+bab)(a+b)\*; {a, b, aba}; substring 00; different first and last letter over {p, q}: p(p+q)\*q + q(p+q)\*p; EVEN-EVEN. GTG = edges labelled with REs. GTG examples: no double b a\*(ba+a)\*(b+Λ)a\* (correct); double letter (a+b)\*(aa+bb)(a+b)\*; different first/last a(a+b)\*b + b(a+b)\*a; triple letter (a+b)\*(aaa+bbb)(a+b)\*. Home task: Cohen chapter 6 exercises.

**Two slips on her slides (write the corrected versions):**
- "Begin and end with the same letter" is printed as (a+b)⁺a(a+b)\*a + b(a+b)\*b. It should be **a + b + a(a+b)\*a + b(a+b)\*b**.
- "Even number of a's and ending in at least three b's" is printed as (b\*(aa)\*)\*b\*(bbb). That only allows a's in adjacent pairs, so it misses ababbb. Correct: **(b\*ab\*a)\*b\*bbb**.

## Lecture 16 — Kleene's theorem, TG → RE

Proof method: A ⊆ B ⊆ C ⊆ A ⇒ A = B = C, with FA ⊆ TG (every FA is a TG) ⊆ RE (state-elimination algorithm) ⊆ FA (constructions). Her algorithm: (1) add a single start state with no incoming edges and a single final state with no outgoing edges, using Λ edges; (2) bypass and eliminate each other state (r₁ r₂\* r₃ for a path through a state with loop r₂); (3) combine parallel edges with +; (4) the label on the last edge is the RE (∅ if none). Her examples: (aa+bb)(a+b)\*(aa+bb); EVEN-EVEN → [(aa+bb)+(ab+ba)(aa+bb)\*(ab+ba)]\*; bypassing state 2 in the Λ/ab/ba/bbb/b graph gives edges aba\*ba, aba\*b, bbba\*ba, bbba\*b.

## Lecture 17 — Kleene part 3, RE → FA

Build machines for a letter and for Λ, then union, concatenation, closure. Her build order for (a+b)\*(aa+bb)(a+b)\*: the letters a and b (rule 1), the words aa and bb (rule 3), aa+bb and a+b (rule 2), (a+b)\* (rule 4), then (a+b)\*(aa+bb) and (a+b)\*(aa+bb)(a+b)\* (rule 3).

**Union example worked on her slide:** FA₁ = ends in a (x₁−, x₂+), FA₂ = odd length (y₁−, y₂+).

| State | a | b |
|---|---|---|
| x₁ or y₁ (start) | x₂ or y₂ | x₁ or y₂ |
| x₂ or y₂ + | x₂ or y₁ | x₁ or y₁ |
| x₁ or y₂ + | x₂ or y₁ | x₁ or y₁ |
| x₂ or y₁ + | x₂ or y₂ | x₁ or y₂ |

Accepts words that end in a **or** have odd length.

**Concatenation algorithm (her summary):** (1) a z-state for each state of FA₁ reached before any final state; (2) for each final state of FA₁ add z = (x or y₁), since you may jump to FA₂'s start; (3) from these, add states "x (keep going in FA₁) or y (already in FA₂)"; (4) any z containing a final state of FA₂ is final. Her examples: second letter b · odd number of a's; all with aa · ending in b; no double a · odd length; starting with b · ending in b (and r₂r₁).
