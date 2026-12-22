# 10 — Complexity Classes, NP-Completeness and Computability

Syllabus weeks 31–32 (last two lectures) · CLO-5 "Explain the concept of various complexity classes with examples" · Exam: short definitions / explain-with-examples (usually theory marks inside a question).

## 1. Tractable vs intractable
- **Tractable:** solvable in polynomial time O(n^k). **Intractable:** no polynomial algorithm known/possible (e.g., exponential).
- **Decision problem:** answer is yes/no ("Is there a path of length ≤ k?"). **Optimization problem:** find the best value. Complexity classes are defined for decision problems; an optimization problem is at least as hard as its decision version.

## 2. The classes

| Class | Definition | Examples |
|---|---|---|
| **P** | decision problems **solvable** in polynomial time by a deterministic algorithm | sorting, searching, shortest path (Dijkstra), MST, LCS, matrix multiplication, 2-SAT, primality |
| **NP** | decision problems whose "yes" answers can be **verified** in polynomial time given a certificate (equivalently: solvable in polynomial time by a non-deterministic machine) | SAT, Hamiltonian cycle, TSP (decision), subset sum, graph coloring, vertex cover, clique, 0/1 knapsack (decision) |
| **NP-hard** | every problem in NP reduces to it in polynomial time (at least as hard as everything in NP); need not be in NP | halting problem, TSP optimization |
| **NP-complete (NPC)** | in NP **and** NP-hard — the hardest problems in NP | SAT, 3-SAT, CLIQUE, VERTEX-COVER, HAM-CYCLE, TSP (decision), SUBSET-SUM, 3-coloring |

- **P ⊆ NP** (if you can solve it fast you can verify it fast). Whether **P = NP** is the most famous open problem in CS.
- If **any** NP-complete problem had a polynomial algorithm, then P = NP.

```
        NP-hard
   ┌───────────────┐
   │  NP-complete  │   ← overlap of NP and NP-hard
┌──┼──────┐        │
│  │      │        │
│ P│  NP  │        │
└──┴──────┘────────┘
(assuming P ≠ NP)
```

## 3. Polynomial-time reduction
A ≤ₚ B (A reduces to B) if there is a polynomial-time function f with: x is a yes-instance of A ⇔ f(x) is a yes-instance of B.
Meaning: B is at least as hard as A. If B ∈ P then A ∈ P.

**To prove a problem X is NP-complete:**
1. Show X ∈ NP (give a certificate and a polynomial verifier).
2. Pick a known NP-complete problem Y and show **Y ≤ₚ X**.

**Cook–Levin theorem:** SAT is NP-complete (the first one). Chain: SAT → 3-SAT → CLIQUE → VERTEX-COVER → … ; 3-SAT → HAM-CYCLE → TSP; 3-SAT → SUBSET-SUM.

**Example reduction (CLIQUE ≤ₚ VERTEX-COVER):** G has a clique of size k ⇔ the complement graph Ḡ has a vertex cover of size |V| − k. Building Ḡ takes O(V²) ⇒ polynomial.

**Example verification (HAM-CYCLE ∈ NP):** certificate = an ordering of the vertices; check each appears once and consecutive vertices (and last–first) are adjacent ⇒ O(V) / O(V²).

## 4. The famous problems (one line each)
- **SAT:** is there an assignment making a Boolean formula true?
- **3-SAT:** SAT where the formula is an AND of clauses with exactly 3 literals.
- **CLIQUE:** does G contain k vertices that are all pairwise adjacent?
- **VERTEX COVER:** k vertices touching every edge?
- **HAMILTONIAN CYCLE:** a cycle visiting every vertex exactly once?
- **TSP (decision):** a tour of total cost ≤ k?
- **SUBSET SUM:** a subset adding up to exactly t?
- **GRAPH COLORING:** color with k colors, no edge with same-colored ends?
- Note: 0/1 knapsack DP is Θ(nW) — **pseudo-polynomial** (polynomial in the value W, exponential in the number of bits of W), so it doesn't contradict knapsack being NP-complete.

## 5. Computability
- **Decidable problem:** some algorithm always halts with the correct yes/no answer.
- **Undecidable:** no algorithm can exist, however much time is allowed. **Halting problem** (Turing): given a program and an input, decide whether it halts. Proof idea: assume a decider H exists; build D that runs H on itself and does the opposite ⇒ contradiction.
- Hierarchy: decidable problems ⊃ NP ⊇ P; undecidable problems lie outside all of them.

## 6. Dealing with NP-hard problems in practice
Approximation algorithms (e.g., 2-approximation for vertex cover, TSP with triangle inequality), heuristics (greedy, local search, genetic algorithms), backtracking and branch-and-bound, special cases solvable in polynomial time, and exponential algorithms for small n.

## 6a. ★ The teacher's Lecture 29, "Complexity Classes and Computability" (12 slides, read in full)

Her slides are mostly definitions and lists, so these are the points to write back in her words.

- **Why complexity classes:** they group problems by the time and memory any correct solver needs. Her three reasons: hardware independence (difficulty of the problem itself, not one machine or language), a structural lens for comparing routing, logic and scheduling problems, and a shared vocabulary (P, NP, PSPACE, EXPTIME).
- **Resources:** time = number of elementary steps as a function of n; space = working memory beyond the input, which can be reused, so a time-bounded class always fits inside the matching space-bounded class. Classes use **worst-case** bounds; average case needs assumptions about the input distribution.
- **Time–space trade-off:** spend space for speed (lookup tables, memoization, hash tables with O(1) lookup) or spend time to save memory (recompute; binary search on a sorted array).

Her difficulty table:

| Tier | Growth | At n = 100 | Examples |
|---|---|---|---|
| Tractable (polynomial) | O(n), O(n log n), O(n²), O(n³) | microseconds to milliseconds | sorting, shortest path, matrix multiplication |
| Intractable (exponential) | O(2ⁿ), O(n!), O(nⁿ) | 2¹⁰⁰ ≈ 1.26 × 10³⁰ steps, longer than the age of the universe | exact TSP, subset sum, SAT |
| Undecidable | no finite bound | impossible for all inputs | halting problem, Post Correspondence Problem |

- **Cobham–Edmonds thesis:** problems solvable in polynomial time O(nᵏ) count as feasible; O(2ⁿ) overwhelms even supercomputers.
- **Church–Turing thesis:** any function computable by an algorithm can be computed by a Turing machine. Computability assumes unlimited time and memory and asks only whether a mechanical procedure exists.
- **Halting problem (Turing, 1936):** given program P and input I, decide whether P halts. Proof by contradiction: assume a universal halting detector H, build a program that does the opposite of H's prediction about itself. Consequence: no compiler, static analyzer or AI tool can detect every infinite loop. Undecidability is a logical limit, not a lack of faster hardware.
- **Solvable is not practical:** enumerating all n! routes of a 50-city tour is decidable, but 50! ≈ 3 × 10⁶⁴ operations. Her "two-step check": first is there an algorithm (computability), then does it scale (complexity).
- **P vs NP:** P = decision problems solvable deterministically in O(nᵏ); NP = decision problems whose "yes" certificate can be verified in O(nᵏ); P ⊆ NP. Most believe P ≠ NP. NP-complete problems are the hardest in NP; a polynomial algorithm for any one would prove P = NP. Her picture: P inside NP, NP-complete as a separate region inside NP.
- **How complexity guides algorithm choice:** avoid chasing an impossible exact fast solver; small inputs (n ≤ 25) can use O(2ⁿ) backtracking or branch-and-bound, massive inputs (n ≥ 10,000) need O(n log n), approximation or heuristics; restricting inputs to trees or DAGs can make NP-hard graph problems O(n).
- **Real-world links:** compilers (halting ⇒ linters over-approximate), cryptography (RSA and elliptic curves rely on factoring and discrete log being hard), logistics (routing, crew scheduling, chip layout are NP-hard), database join ordering (NP-hard; planners use DP for small joins, greedy for large).

Her worked classification table:

| Problem | Solvable? | Class | Practical strategy |
|---|---|---|---|
| Shortest path (Dijkstra) | decidable | P, O(E + V log V) | GPS routing at global scale |
| SAT | decidable | NP-complete | checking an assignment is O(n); CDCL SAT solvers in practice |
| TSP (optimization) | decidable | NP-hard | exact for small n; Christofides approximation or heuristics for large |
| General halting problem | undecidable | non-computable | tools restrict scope (bounded model checking) |

**When a problem is NP-hard** you cannot have fast runtime, exact optimality and unrestricted inputs all at once, so relax one: approximation algorithms (give up exactness, keep a proven factor, e.g. 2× for vertex cover), heuristics and metaheuristics (simulated annealing, genetic algorithms, tabu search, A*), or restricted-input solutions (trees, planar graphs, bounded treewidth, parameterized FPT algorithms).

Her four takeaways: computability asks whether any algorithm can solve a problem, complexity measures how time and space scale; solvable does not mean practical; P vs NP separates fast solving from fast checking; hardness tells you to reach for approximation, heuristics or restricted inputs.

## 7. Likely exam phrasing and model answers
- *"Differentiate P, NP, NP-complete and NP-hard with examples."* → use the table in §2 + diagram.
- *"Why is NP-completeness important?"* → if you prove a problem is NPC, stop looking for an exact fast algorithm; use approximation/heuristics. One polynomial NPC algorithm would solve all of NP.
- *"Is every NP-hard problem in NP?"* → No: the halting problem is NP-hard but undecidable, so not in NP.
