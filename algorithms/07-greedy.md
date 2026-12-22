# 07 — Greedy Algorithms: Huffman, Activity Selection, Union-Find

Lectures 14–15 · Syllabus weeks 25–26 · Exam: **Q5 Huffman (8 marks) every final since Fall 2024.**

## Greedy idea
Build the solution step by step, at each step taking the choice that looks **best right now** (locally optimal), and never undo it. Works (gives a global optimum) when the problem has:
1. **Greedy-choice property:** a globally optimal solution can be reached by a locally optimal choice.
2. **Optimal substructure:** after the choice, the remaining problem is a smaller instance whose optimal solution combines with the choice.

---

## 1. Huffman coding

**Goal:** an optimal **prefix code** (no codeword is a prefix of another, so decoding is unambiguous) that minimizes total encoded length Σ f(c)·depth(c).

```
HUFFMAN(C)                       // C = characters with frequencies
  Q = min-priority queue of all characters (by frequency)
  for i = 1 to n − 1
     x = EXTRACT-MIN(Q)          // smallest
     y = EXTRACT-MIN(Q)          // second smallest
     z = new node; z.left = x; z.right = y; z.freq = x.freq + y.freq
     INSERT(Q, z)
  return EXTRACT-MIN(Q)          // root
```
Codes: walk from the root, **left edge = 0, right edge = 1**; a character's code is the path to its leaf.
Time: **O(n log n)** with a binary heap (n−1 merges, each O(log n)).

**How to answer for full marks:**
1. Sort the frequencies. 2. Show each combination step ("combine 4 + 7 = 11"), re-listing the queue each time. 3. Draw the final tree with 0/1 on the edges. 4. Table of codes. 5. Average bits = Σ(f × code length) / Σ f. 6. Compare with fixed-length code. 7. Explain why greedy.

**Ties:** when two nodes have equal frequency, either order is accepted; the codes may differ but the code *lengths*/total bits are the same. State your convention ("smaller goes left").

### ★ Spring 2026 Q5: A=4, B=7, C=10, D=15, E=18, F=22, G=25 (total 101)

**Step-by-step combination (queue shown sorted):**
```
Start:  A4  B7  C10  D15  E18  F22  G25
1) A4 + B7 = 11      → C10  (11)  D15  E18  F22  G25
2) C10 + 11 = 21     → D15  E18  (21)  F22  G25
3) D15 + E18 = 33    → (21)  F22  G25  (33)
4) 21 + F22 = 43     → G25  (33)  (43)
5) G25 + 33 = 58     → (43)  (58)
6) 43 + 58 = 101     → root
```
**Tree:**
```
                   (101)
                0/       \1
            (43)            (58)
          0/    \1        0/    \1
       (21)     F:22    G:25    (33)
      0/  \1                   0/   \1
   C:10   (11)              D:15    E:18
         0/  \1
        A:4  B:7
```
**Codes:**

| Char | Freq | Code | Length | f × len |
|---|---|---|---|---|
| A | 4 | 0010 | 4 | 16 |
| B | 7 | 0011 | 4 | 28 |
| C | 10 | 000 | 3 | 30 |
| D | 15 | 110 | 3 | 45 |
| E | 18 | 111 | 3 | 54 |
| F | 22 | 01 | 2 | 44 |
| G | 25 | 10 | 2 | 50 |
| **Total** | **101** | | | **267** |

**Average bits per character** = 267 / 101 ≈ **2.64 bits**.
A fixed-length code for 7 characters needs ⌈log₂ 7⌉ = 3 bits ⇒ 303 bits, so Huffman saves 36 bits (≈ 12%).

**Why greedy:** at every step Huffman makes the locally optimal choice of merging the two least-frequent nodes, never reconsiders it, and this choice is provably part of an optimal tree (greedy-choice property); the remaining problem (with the merged node) is a smaller instance of the same problem (optimal substructure).

### ★ Fall 2025 Q5: A=5, B=9, C=12, D=13, E=16, F=45 (total 100) — the CLRS example
```
1) A5 + B9 = 14       → C12 D13 (14) E16 F45
2) C12 + D13 = 25     → (14) E16 (25) F45
3) 14 + E16 = 30      → (25) (30) F45
4) 25 + 30 = 55       → F45 (55)
5) F45 + 55 = 100     → root

              (100)
            0/     \1
          F:45     (55)
                 0/     \1
              (25)       (30)
             0/  \1     0/   \1
          C:12  D:13  (14)   E:16
                     0/  \1
                    A:5  B:9
```
| Char | F | C | D | A | B | E |
|---|---|---|---|---|---|---|
| Code | 0 | 100 | 101 | 1100 | 1101 | 111 |
| Bits | 45×1 | 12×3 | 13×3 | 5×4 | 9×4 | 16×3 |

Total = 45 + 36 + 39 + 20 + 36 + 48 = **224 bits**; average = 224/100 = **2.24 bits/char** (fixed length needs 3 bits ⇒ 300 bits).

### ★ Fall 2024 Q3: Fibonacci frequencies A1 B1 C2 D3 E5 F8 G13 H21 I34 (total 88)
Each new node always equals the next frequency, so the tree becomes a "chain":
```
A1+B1=2, C2+2=4, D3+4=7, E5+7=12, F8+12=20, G13+20=33, H21+33=54, I34+54=88
```
Codes: I = 0, H = 10, G = 110, F = 1110, E = 11110, D = 111110, C = 1111110, A = 11111110, B = 11111111.
Total bits = 34·1 + 21·2 + 13·3 + 8·4 + 5·5 + 3·6 + 2·7 + 1·8 + 1·8 = **220**; average = 220/88 = **2.5 bits**. (Fixed would need 4 bits.)

### Decoding
Read bits from the root: go left on 0, right on 1; at a leaf output the character and restart at the root. With the Spring 2026 codes, `0010 01 10` ⇒ A F G.

---

## 2. Activity selection (interval scheduling)

**Problem:** n activities with start sᵢ and finish fᵢ share one resource; pick the **maximum number of non-overlapping** activities.
**Greedy:** sort by **finish time**; pick the first; then repeatedly pick the next activity whose start ≥ finish of the last chosen.
```
GREEDY-ACTIVITY-SELECTOR(s, f)     // sorted by f
  A = {a1}; k = 1
  for m = 2 to n
     if s[m] ≥ f[k]: A = A ∪ {am}; k = m
  return A
```
Time Θ(n log n) (sorting) + Θ(n).

**Example (CLRS):**
| i | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| s | 1 | 3 | 0 | 5 | 3 | 5 | 6 | 8 | 8 | 2 | 12 |
| f | 4 | 5 | 6 | 7 | 9 | 9 | 10 | 11 | 12 | 14 | 16 |

Pick a1 (1–4) → next start ≥ 4: a4 (5–7) → next start ≥ 7: a8 (8–11) → next start ≥ 11: a11 (12–16). **Answer {a1, a4, a8, a11}, 4 activities.**

Why finish-time and not start-time or shortest duration: picking the earliest finish leaves the most time for the rest (greedy-choice proof by exchange argument). Shortest-first or earliest-start can fail.

---

## 3. Fractional knapsack (greedy works) vs 0/1 knapsack (greedy fails)
- **Fractional:** sort by value/weight ratio, take items in that order, take a fraction of the last one. Optimal, O(n log n).
  Example W = 50; items (w, v): (10, 60), (20, 100), (30, 120); ratios 6, 5, 4 ⇒ take 10 + 20 fully (160), then 20/30 of item 3 (80) ⇒ **240**.
- **0/1:** greedy by ratio gives 60 + 100 = 160, but the optimum is items 2 + 3 = **220** ⇒ greedy fails ⇒ use DP ([08](08-dynamic-programming.md)).

---

## 4. Disjoint sets & Union-Find (Lecture 26 in syllabus)

Maintains a partition of elements into disjoint sets. Operations:
- **MAKE-SET(x):** {x}, x is its own parent.
- **FIND(x):** return the representative (root) of x's set.
- **UNION(x, y):** merge the two sets.

Forest representation: each set is a tree; root = representative.
- **Union by rank:** attach the shorter tree under the taller root.
- **Path compression:** during FIND, make every node on the path point directly to the root.
- With both: m operations take O(m α(n)) where α is the inverse Ackermann function (≤ 4 in practice) ⇒ essentially constant per operation.

```
FIND(x): if x ≠ parent[x]: parent[x] = FIND(parent[x]); return parent[x]
UNION(x, y): a = FIND(x); b = FIND(y)
   if a == b: return
   if rank[a] < rank[b]: parent[a] = b
   else if rank[a] > rank[b]: parent[b] = a
   else: parent[b] = a; rank[a]++
```
**Example:** elements 1..6. Union(1,2), Union(3,4), Union(2,4), Union(5,6): sets {1,2,3,4}, {5,6}. Find(3) and Find(1) return the same root ⇒ same set.

**Uses:** Kruskal's minimum spanning tree (skip an edge if both ends have the same FIND — it would form a cycle), connected components, cycle detection in undirected graphs.

### ★ Kruskal's MST with a Union-Find trace (this term had a "Kruskal's MST & Union-Find trace" lecture)
**Kruskal:** sort edges by weight; take the next edge if its endpoints are in different sets (FIND differs), then UNION them; skip it if it would form a cycle. Stop at V − 1 edges. Time **O(E log E)** (sorting dominates).

Graph: A–B 4, A–F 2, F–B 5, B–C 6, C–F 1, F–E 4, C–D 3, D–E 2. Initially every vertex is its own set {A} {B} {C} {D} {E} {F}.

| Edge (sorted) | FIND(u), FIND(v) | Action | Sets after |
|---|---|---|---|
| C–F 1 | C, F | take, union | {C,F} {A} {B} {D} {E} |
| A–F 2 | A, C | take, union | {A,C,F} {B} {D} {E} |
| D–E 2 | D, E | take, union | {A,C,F} {D,E} {B} |
| C–D 3 | A, D | take, union | {A,C,D,E,F} {B} |
| A–B 4 | A, B | take, union | {A,B,C,D,E,F} — 5 edges = V−1, done |
| F–E 4 | same set | skip (cycle) | |
| F–B 5, B–C 6 | same set | skip | |

**MST = {C–F, A–F, D–E, C–D, A–B}, total weight 1 + 2 + 2 + 3 + 4 = 12.**

**The teacher's own Kruskal trace (lecture PDF, 17 Dec).** 8 vertices {1..8}, 9 undirected edges sorted: (1,2) 1, (3,4) 2, (5,6) 3, (7,8) 4, (2,4) 5, (2,5) 6, (1,3) 7, (6,8) 8, (5,7) 9. Start with 8 singleton sets.

| Step | Edge (w) | Roots | Decision | Sets after |
|---|---|---|---|---|
| 1–4 | (1,2) 1, (3,4) 2, (5,6) 3, (7,8) 4 | different | accept all four | {1,2} {3,4} {5,6} {7,8} |
| 5 | (2,4) 5 | 1 ≠ 3 | accept | {1,2,3,4} {5,6} {7,8} |
| 6 | (2,5) 6 | 1 ≠ 5 | accept | {1,2,3,4,5,6} {7,8} |
| 7 | (1,3) 7 | 1 = 1 | **reject** (cycle 1–2–4–3–1) | |
| 8 | (6,8) 8 | 1 ≠ 7 | accept | {1,…,8}, 7 edges = V − 1 |
| 9 | (5,7) 9 | 1 = 1 | **reject** (cycle 5–6–8–7–5) | |

**MST = (1,2) (3,4) (5,6) (7,8) (2,4) (2,5) (6,8), weight 29**, 7 accepted and 2 rejected edges. Her complexity slide: sorting $O(E\log E)$, Make-Set $O(V)$, all Find/Union $O(E\,\alpha(V))$ with union by rank and path compression, so total **$O(E\log V)$** (because $\log E \le 2\log V$); space $O(V + E)$. The trace used 18 Finds (2 per edge) and 7 Unions.

**Prim (for comparison):** grow one tree from a start vertex, always adding the cheapest edge leaving the tree; O(E log V) with a heap. From A: A–F 2, F–C 1, C–D 3, D–E 2, A–B 4 ⇒ same weight 12.

### ★ The teacher's own "Greedy Scheduling and Union–Find" lecture (27 slides, read in full)

This is what the slides actually cover. Learn these two worked examples; they are the most likely trace questions.

**Part I: activity selection.** Assumptions on her slide: one room, touching endpoints are allowed (start ≥ last finish), every activity has equal value, and you **maximize the count, not the total duration**.

Her seven activities: A(0,10), B(1,2), C(2,5), D(5,8), E(8,11), F(11,14), G(4,6).

| Rule | Picks | Count | Why |
|---|---|---|---|
| Earliest start | A → F | 2 | A blocks B, C, D and E |
| Shortest duration | B → G → E → F | 4 | G blocks both C and D |
| **Earliest finish** | **B → C → D → E → F** | **5** | leaves the most room for later jobs |

Earliest-finish dry run (sorted by finish: B, C, G, D, A, E, F; lastFinish starts at −∞):

| Activity | Check | Decision | lastFinish |
|---|---|---|---|
| B (1–2) | 1 ≥ −∞ | select | 2 |
| C (2–5) | 2 ≥ 2 | select | 5 |
| G (4–6) | 4 < 5 | reject | 5 |
| D (5–8) | 5 ≥ 5 | select | 8 |
| A (0–10) | 0 < 8 | reject | 8 |
| E (8–11) | 8 ≥ 8 | select | 11 |
| F (11–14) | 11 ≥ 11 | select | 14 |

**Answer {B, C, D, E, F}, 5 activities.** Running time: sorting O(n log n), scan O(n). Space: O(1) bookkeeping plus O(k) for the k chosen activities.

Her pseudocode, GREEDY-INTERVAL-SCHEDULING(A): sort A by increasing finish time; selected = {}; lastFinish = −∞; for each a in A, if a.start ≥ lastFinish then add a and set lastFinish = a.finish; return selected.

When greedy does **not** apply (her "boundaries" slide): activities with unequal values (weighted interval scheduling needs dynamic programming), several rooms at once, or extra dependencies between activities. Her one-line moral: "a sensible local choice is not necessarily a globally optimal choice", so a greedy rule must be proved (exchange argument: some optimal solution starts with the earliest-finishing activity).

**Part II: Union–Find.** Make-Set(x) sets parent[x] = x, rank[x] = 0. Find(x) follows parents to the root (with path compression: parent[x] = Find(parent[x])). Union(x, y) finds both roots; if equal, stop; otherwise attach the lower-rank root under the higher-rank root, and **only when the ranks are equal** attach the second root under the first and add 1 to the first root's rank. Her warning: do not increase rank on every union. Rank is an upper bound on height, and can be larger than the real height after compression. Union by size (smaller set under larger) is an accepted alternative; her example is Union(1, 5) with root 1 of size 4 and root 5 of size 2, so 5 goes under 1.

Her 8-element dry run (tie rule: second root under first):

| Operation | Sets after | Root update |
|---|---|---|
| Make-Set(1…8) | {1},…,{8} | every rank 0 |
| Union(1,2), (3,4), (5,6), (7,8) | {1,2} {3,4} {5,6} {7,8} | roots 1, 3, 5, 7 get rank 1 |
| Union(1,3) | {1,2,3,4} | root 1, rank 2 |
| Union(5,7) | {5,6,7,8} | root 5, rank 2 |
| Union(1,5) | all eight | root 1, rank 3 |
| Find(8) | returns 1 | path 8 → 7 → 5 → 1 becomes 8 → 1 and 7 → 1 |

Her complexity table: naive parent trees O(n) per Find or Union; union by rank or size alone O(log n); both optimizations O(α(n)) amortized, so m operations cost O(m α(n)), where α is the inverse Ackermann function. Application slide: Kruskal (accept an edge only if its ends have different representatives).

**Her in-class practice, with her solutions:**
1. Activities H(0,3), I(2,4), J(4,6), K(5,7), L(6,9). Sorted by finish: H, I, J, K, L. Choose H, reject I (2 < 3), choose J, reject K (5 < 6), choose L. **Optimal {H, J, L}, count 3.**
2. Make-Set(1…5), Union(1,2), Union(3,4), Union(2,3). Sets {1,2,3,4} and {5}. With "equal rank: second root below first", **Find(4) = 1**, and **1 and 5 are not connected**.

### Other greedy scheduling problems (not in her slides, but standard; learn after the above)

**Job sequencing with deadlines** (each job takes 1 unit; earn profit only if done by its deadline; maximize profit):
Greedy: sort jobs by profit (descending); put each job in the **latest free slot ≤ its deadline**; skip if none. (Union-Find speeds up "find latest free slot" to almost O(1); overall O(n log n).)

| Job | J1 | J2 | J3 | J4 | J5 |
|---|---|---|---|---|---|
| Deadline | 2 | 1 | 2 | 1 | 3 |
| Profit | 100 | 19 | 27 | 25 | 15 |

Order by profit: J1(100) → slot 2; J3(27) → slot 1; J4(25) deadline 1, slot 1 taken → skip; J2(19) → skip; J5(15) → slot 3.
**Schedule: slot 1 J3, slot 2 J1, slot 3 J5; profit 142.**

**Minimizing maximum lateness** (jobs with durations and deadlines, one machine): schedule in order of **earliest deadline first**. Optimal by an exchange argument.

**Interval partitioning** (minimum number of rooms for all lectures): sort by start time; put each lecture in any free room, else open a new room. Number of rooms = maximum number of overlapping intervals.

### Other greedy algorithms to recognize
Dijkstra (shortest paths, non-negative weights), Prim and Kruskal (MST), coin change for canonical coin systems, job sequencing with deadlines.
