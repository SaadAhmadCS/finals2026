# 6. Context-free grammars: derivations, trees, ambiguity, closure, CNF

Cohen ch. 12–13 · Lectures 25–31 · Final S26 Q2 (15 marks) and part of Q3 i.

## 6.1 Definition
A **context-free grammar** has:
1. an alphabet Σ of **terminals** (lowercase letters, they appear in words);
2. a set of **nonterminals** (capital letters), one of which is the **start symbol S**;
3. a finite set of **productions** N → (string of terminals and nonterminals, or Λ).

The **language generated** is every string of terminals that can be derived from S. A language is **context-free (CFL)** if some CFG generates it.

**Derivation:** S ⇒ aSb ⇒ aaSbb ⇒ aabb. A **leftmost derivation** always replaces the leftmost nonterminal.

## 6.2 Writing CFGs — patterns that cover almost every question (✅ = checked by script)

| Language | CFG |
|---|---|
| aⁿbⁿ, n ≥ 0 | S → aSb \| Λ ✅ |
| aⁿbⁿ, n ≥ 1 | S → aSb \| ab |
| aⁿb²ⁿ | S → aSbb \| Λ ✅ |
| aⁿbᵐ, n > m | S → aS \| aT ; T → aTb \| Λ ✅ |
| PALINDROME | S → aSa \| bSb \| a \| b \| Λ ✅ |
| EVENPALINDROME | S → aSa \| bSb \| Λ |
| ODDPALINDROME | S → aSa \| bSb \| a \| b |
| Equal a's and b's (incl. Λ) | S → aSbS \| bSaS \| Λ ✅ |
| Equal a's and b's (non-empty, Cohen's) | S → aB \| bA ; A → a \| aS \| bAA ; B → b \| bS \| aBB ✅ |
| (a + b)\* | S → aS \| bS \| Λ |
| Contains aa | S → aS \| bS \| aaT ; T → aT \| bT \| Λ ✅ |
| Any regular language | build the DFA, then convert DFA → CFG (6.3) |

Method: **recursion builds matching pairs** (put the matched letters on both sides of a nonterminal), **separate nonterminals handle separate blocks** (S → AB with A for the a-part and B for the b-part), and **Λ-productions end the recursion**.

## 6.3 DFA → CFG (Lecture 29) — every regular language is context-free
1. Make a nonterminal Rᵢ for each state qᵢ (R₀ = start symbol).
2. For each edge qᵢ –x→ qⱼ add Rᵢ → xRⱼ.
3. For each final state qᵢ add Rᵢ → Λ.

EVEN-EVEN (states S, P, Q, R from the DFA): S → aP \| bQ \| Λ ; P → aS \| bR ; Q → aR \| bS ; R → aQ \| bP ✅.

## 6.4 Closure of CFLs (Lecture 29) — Final Q2 ii parts 3–4
Rename nonterminals so the two grammars share none (S₁, S₂, …), then:
- **Union** L₁ + L₂: new start S → S₁ \| S₂.
- **Concatenation** L₁L₂: S → S₁S₂.
- **Kleene star** L₁\*: S → S₁S \| Λ.

Example: PALINDROME = EVENPALINDROME + ODDPALINDROME ⇒ S → S₁ \| S₂, S₁ → aS₁a \| bS₁b \| Λ, S₂ → aS₂a \| bS₂b \| a \| b.

### Final S26 Q2 ii solved (10 marks)
1. **CFG1 for a\*(ba\*)\*b\*.** Structure: block of a's, then repeated (b followed by a's), then b's.
   S → ABC ; A → aA \| Λ ; B → bAB \| Λ ; C → bC \| Λ ✅
   (Notice a\*(ba\*)\* is already every string, so this language is all of (a + b)\*. Saying so earns a bonus line; S → aS \| bS \| Λ is also correct.)
2. **CFG2 for an odd number of a's.** From the 2-state DFA (even/odd):
   S → bS \| aT ; T → bT \| aS \| Λ ✅  (S = "even so far", T = "odd so far", T is final)
3. **CFG2\*.** Rename CFG2's start to X: S → XS \| Λ ; X → bX \| aT ; T → bT \| aX \| Λ ✅
   (Language: Λ plus every string with at least one a.)
4. **Union of CFG1 and CFG2.** S → S₁ \| S₂ ; S₁ → A₁B₁C₁ ; A₁ → aA₁ \| Λ ; B₁ → bA₁B₁ \| Λ ; C₁ → bC₁ \| Λ ; S₂ → bS₂ \| aT ; T → bT \| aS₂ \| Λ ✅

## 6.5 Derivation (parse) trees — Lecture 28
- Root = S. Each time a production N → X₁X₂…Xₖ is used, draw lines from N down to X₁ … Xₖ.
- Internal nodes are nonterminals; leaves are terminals (or Λ). Reading the leaves left to right gives the word.

Example: S → AA, A → AAA \| bA \| Ab \| a. Tree for `bbaaaab`:
```
            S
          /   \
         A     A
        / \   /|\
       b   A A A A
          /|  | | |\
         b A  a a A b
           |      |
           a      a
```
Leaves left to right: b b a a a a b. (Draw any one valid tree; check the leaf string.)

## 6.6 Ambiguity
**Definition:** a CFG is **ambiguous** if some word has **two different derivation trees** (equivalently, two different leftmost derivations). Two derivations that only change the order of independent steps (S → AB, A → a, B → b in either order) give the **same** tree and do not make a grammar ambiguous.

- S → aS \| Sa \| a is ambiguous: `aa` has trees S(a, S(a)) and S(S(a), a).
- S → aS \| a generates the same language and is unambiguous ✅.
- PALINDROME's grammar is unambiguous: the word grows from the centre, one way only.
- Arithmetic: E → E + E \| E \* E \| (E) \| id is ambiguous (`id + id * id` has two trees). Fix: E → E + T \| T ; T → T \* F \| F ; F → (E) \| id (precedence by levels).

**Total language tree:** root S; children of a node = the result of applying every possible production (to the leftmost nonterminal). Terminal leaves are the words. A word appearing at two leaves does not by itself mean ambiguity (the trees may be the same).

## 6.7 Chomsky Normal Form (CNF) — Final S26 Q2 i (5 marks) and Q3 i (define)

**Definition:** every production is either **A → BC** (exactly two nonterminals) or **A → a** (exactly one terminal). (If Λ is in the language, S → Λ is also allowed, with S not on any right side.)

**Theorem:** every CFL without Λ has a CNF grammar.

### Conversion steps (in this order)
1. **Remove Λ-productions.** Find the nullable nonterminals (those that can derive Λ). For every production, add every version with any subset of nullable symbols deleted (don't add an empty right side). Delete the N → Λ rules.
2. **Remove unit productions** (A → B). For each A ⇒\* B through unit steps, give A all of B's non-unit productions. Drop the unit rules and useless self-units (S → S).
3. **Terminals in long right sides:** replace each terminal a inside a body of length ≥ 2 by a new nonterminal (X → a).
4. **Break long bodies:** A → BCD becomes A → BY, Y → CD (one new nonterminal per extra symbol).

**This term's class (whiteboard, 18 Dec, shared in the section group): the teacher used Sipser's five-step order, so write it that way:**
1. **New start variable:** add S₀ → S (so the start symbol never appears on a right side).
2. **Remove A → ε** where A is not the start variable (as step 1 above).
3. **Remove unit rules** A → D: if D → t, add A → t (as step 2 above).
4. **Terminals in long bodies:** A → aB becomes A → UB with U → a.
5. **Bodies of length k ≥ 3:** A → BCDE becomes A → BA₁, A₁ → CA₂, A₂ → DE.
If the grammar's start symbol is never on a right side, step 1 changes nothing, but writing S₀ → S first costs nothing and matches her method.

### Final S26 Q2 i solved
Given: S → ASA \| aA, S → aB, A → B \| S, B → b \| Λ.

**Step 1 (Λ).** B → Λ, so B is nullable; A → B, so A is nullable. S is not (every S rule has S or a).
Delete nullable symbols in all combinations:
- S → ASA \| SA \| AS \| aA \| a \| aB \| a  (S → S dropped)
- A → B \| S
- B → b

**Step 2 (units).** A → B gives A → b. A → S gives A all S rules.
- S → ASA \| SA \| AS \| aA \| aB \| a
- A → ASA \| SA \| AS \| aA \| aB \| a \| b
- B → b

**Step 3 (terminals).** X → a; aA → XA, aB → XB.

**Step 4 (long).** ASA → AY with Y → SA.

**CNF:**
```
S → AY | SA | AS | XA | XB | a
A → AY | SA | AS | XA | XB | a | b
Y → SA
X → a
B → b
```
✅ The script checks it is in CNF and generates exactly the same words as the original grammar (all strings up to length 8). If the paper meant only S → ASA \| aB (Sipser's version), just delete the XA alternatives — also ✅.

### Two more short CNF conversions ✅
- aⁿbⁿ (n ≥ 1), S → aSb \| ab ⇒ S → AB \| AX ; X → SB ; A → a ; B → b.
- PALINDROME − {Λ} ⇒ S → AR \| BT \| AA \| BB \| a \| b ; R → SA ; T → SB ; A → a ; B → b.

### Model answer: "Define CNF with example"
A CFG is in Chomsky Normal Form if every production has the form A → BC (two nonterminals) or A → a (one terminal). Example: S → AB \| AX, X → SB, A → a, B → b generates aⁿbⁿ (n ≥ 1). Every context-free language without Λ has a grammar in CNF; CNF is used by the CYK membership algorithm and in the proof of the pumping lemma for CFLs.

## 6.8 Other normal form (if asked)
**Greibach Normal Form (GNF):** every production is A → a X₁X₂…Xₖ (one terminal followed by zero or more nonterminals). Useful because each step reads exactly one terminal, like a PDA.
