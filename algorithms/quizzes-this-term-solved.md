# This term's quizzes 1 to 4 (BCS-5D, Fall 2026), solved

These four quizzes were set by this term's teacher and shared in the section's WhatsApp group (19 Dec). They are the best guide to her style for the final: short theory definitions, then one mechanical problem per topic. Every numeric answer below was checked by a script.

| Quiz | Date | Topics |
|---|---|---|
| 1 | 1 Oct | Paradigms, analysis of non-recursive algorithms, input size, correctness vs efficiency, loop counting, Big-O comparisons, loop invariant |
| 2 | 15 Oct | Master theorem (10 recurrences), substitution, recursion trees |
| 3 (retake) | 3 Dec | 0/1 knapsack, LCS, BFS/DFS, topological sort, Huffman |
| 4 | 3 Dec (held 17 Dec) | Activity selection strategies, greedy-choice proof, union-find trace, max flow (Ford–Fulkerson, min cut), modelling, complexity of FF / Edmonds–Karp / Dinic |

---

## Quiz 1 (20 + 15 marks)

**Q1 Design paradigms and problem types (Levitin).** Paradigms: brute force, divide and conquer, decrease and conquer, transform and conquer, greedy, dynamic programming, backtracking, branch and bound (also space–time trade-offs). Problem types: sorting, searching, string processing, graph problems, combinatorial problems, geometric problems, numerical problems.

**Q2 Steps for analysing a non-recursive algorithm.**
1. Choose the input-size parameter $n$.
2. Identify the basic operation (usually in the innermost loop).
3. Check whether its count depends only on $n$; if not, analyse worst, average and best case separately.
4. Write a sum for the number of times the basic operation runs.
5. Simplify the sum (closed form or order of growth).

**Q3 Input size** is the measure of how big an instance is ($n$ elements, $n$ vertices and $m$ edges, number of bits $b = \lfloor\log_2 n\rfloor + 1$ for numeric problems). Running time is expressed as a function of it, so it lets us compare algorithms independently of machine speed and see how they scale.

**Q4 Correctness vs efficiency.** Correctness: the algorithm gives the right output for every valid input and terminates (proved by loop invariants or induction). Efficiency: how much time and memory it uses as $n$ grows (analysed with O, Ω, Θ). A correct algorithm can still be too slow; a fast one is useless if wrong.

**Q5 pesky(n).** The innermost loop runs $k = j \dots i+j$, i.e. $i+1$ times, independent of $j$.
$$r = \sum_{i=1}^{n}\sum_{j=1}^{i}(i+1) = \sum_{i=1}^{n} i(i+1) = \frac{n(n+1)(n+2)}{3}.$$
Check: $n = 1,2,3,4 \to 2, 8, 20, 40$. Worst-case running time **$O(n^3)$**.

**Q6 Big-O comparisons.**

| | $f(n)$ | $g(n)$ | Answer |
|---|---|---|---|
| a | $(n^2-n)/2$ | $6n$ | $g = O(f)$ |
| b | $n + 2\sqrt n$ | $n^2$ | $f = O(g)$ |
| c | $n\log n$ | $n\sqrt n/2$ | $f = O(g)$ ($\log n$ grows slower than $\sqrt n$) |
| d | $n + \log n$ | $\sqrt n$ | $g = O(f)$ |
| e | $2(\log n)^2$ | $\log n + 1$ | $g = O(f)$ |
| f | $4n\log n + n$ | $(n^2-n)/2$ | $f = O(g)$ |

None of the pairs is "both" (none are Θ of each other).

**Q7 SUM(n)** ($s \leftarrow 0$; for $i = 1..n$: $s \leftarrow s + i$).
a) Loop invariant: at the start of iteration $i$, $s = \sum_{k=1}^{i-1} k = \frac{(i-1)i}{2}$. (Holds initially with $s = 0$; each iteration adds $i$; at exit $i = n+1$.)
b) $n$ additions (one per iteration; counting the loop counter increments too gives $2n$).
c) $\Theta(n)$.
d) Returns $\frac{n(n+1)}{2}$.

---

## Quiz 2 (25 marks)

**Q1 Master theorem** for $T(n) = aT(n/b) + f(n)$: compare $f(n)$ with $n^{\log_b a}$.

| # | Recurrence | $n^{\log_b a}$ | Case | Answer |
|---|---|---|---|---|
| 1 | $2T(n/4) + \sqrt n$ | $n^{1/2}$ | 2 (equal) | $\Theta(\sqrt n \log n)$ |
| 2 | $T(n-2) + n^2$ | — | **Master does not apply** (subtracts, not divides) | By iteration: $\Theta(n^3)$ |
| 3 | $2T(n/4) + n\log n$ | $n^{1/2}$ | 3 (regularity: $2\cdot\frac n4\log\frac n4 \le \frac12 n\log n$) | $\Theta(n\log n)$ |
| 4 | $T(n-2) + 4^n$ | — | **Does not apply** | Geometric sum: $\Theta(4^n)$ |
| 5 | $T(n/2) + 4^n$ | $n^0 = 1$ | 3 ($4^{n/2} \le c\,4^n$) | $\Theta(4^n)$ |
| 6 | $6T(n/2) + n^3$ | $n^{2.585}$ | 3 ($6(n/2)^3 = \tfrac34 n^3$) | $\Theta(n^3)$ |
| 7 | $4T(n/3) + \sqrt n + 70$ | $n^{1.26}$ | 1 | $\Theta(n^{\log_3 4})$ |
| 8 | $4T(n/2) + n^2\log n$ | $n^2$ | Basic theorem does not apply (gap); extended case 2 with $k=1$ | $\Theta(n^2\log^2 n)$ |
| 9 | $4T(n/3) + n/2$ | $n^{1.26}$ | 1 | $\Theta(n^{\log_3 4})$ |
| 10 | $12T(n/2) + 10\,n!$ | $n^{3.585}$ | 3 | $\Theta(n!)$ |

In the exam, say "does not apply" with the reason for 2, 4 and (basic form) 8, then solve them another way.

**Q2 Substitution** $X(n) = X(n-1) + 7$, $X(0) = 0$: $X(n) = X(n-2) + 2\cdot7 = \dots = X(n-i) + 7i$; put $i = n$: **$X(n) = 7n$**.

**Q3 Recursion trees.**
- a) $T(n) = 2T(n/2) + n^2$: level $i$ has $2^i$ nodes of cost $(n/2^i)^2$, so work $= n^2/2^i$. Height $\log_2 n$; leaves $2^{\log_2 n} = n$. Total $n^2(1 + \tfrac12 + \tfrac14 + \dots) \le 2n^2$ → **$\Theta(n^2)$** (root dominates).
- b) $T(n) = 3T(n/3) + n$: level $i$ has $3^i$ nodes of cost $n/3^i$, work $= n$ per level. Height $\log_3 n$; leaves $n$. Total $n(\log_3 n + 1)$ → **$\Theta(n\log n)$**.

---

## Quiz 3 retake (40 marks)

**Q1 0/1 knapsack**, capacity 6: I1 (w 1, v 8), I2 (2, 12), I3 (3, 18), I4 (4, 25).
a) Choose a subset of items, each taken whole or not at all (0/1), maximising total value with total weight ≤ capacity.
i) State $V[i][c]$ = best value using items $1..i$ with capacity $c$.
$V[i][c] = V[i-1][c]$ if $w_i > c$, else $\max(V[i-1][c],\ v_i + V[i-1][c-w_i])$; $V[0][c] = V[i][0] = 0$.
ii) Table:

| $i \backslash c$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 8 | 8 | 8 | 8 | 8 | 8 |
| 2 | 0 | 8 | 12 | 20 | 20 | 20 | 20 |
| 3 | 0 | 8 | 12 | 20 | 26 | 30 | 38 |
| 4 | 0 | 8 | 12 | 20 | 26 | 33 | 38 |

**Maximum value 38.**
iii) Backtrack from $V[4][6] = 38 = V[3][6]$ → I4 not taken. $V[3][6] = 38 \ne 20$ → take I3, $c = 3$. $V[2][3] = 20 \ne 8$ → take I2, $c = 1$. $V[1][1] = 8 \ne 0$ → take I1. **Items {I1, I2, I3}** (weight 6, value 38).

**Q2 LCS** of $X$ = ABCBD, $Y$ = BDCAB.
a) A subsequence keeps order but may skip characters (ACD in ABCBD); a substring must be contiguous (BCB). The LCS is the longest sequence that is a subsequence of both.
i) $c[i][j]$ = LCS length of $X_{1..i}$, $Y_{1..j}$: $c[i][j] = c[i-1][j-1] + 1$ if $x_i = y_j$, else $\max(c[i-1][j], c[i][j-1])$; zeros on row/column 0.
ii) Table (rows $X$, columns $Y$ = B D C A B):

| | ∅ | B | D | C | A | B |
|---|---|---|---|---|---|---|
| ∅ | 0 | 0 | 0 | 0 | 0 | 0 |
| A | 0 | 0 | 0 | 0 | 1 | 1 |
| B | 0 | 1 | 1 | 1 | 1 | 2 |
| C | 0 | 1 | 1 | 2 | 2 | 2 |
| B | 0 | 1 | 1 | 2 | 2 | 3 |
| D | 0 | 1 | 2 | 2 | 2 | 3 |

**LCS length 3.**
iii) Backtracking gives **BCB** (B from position 2, C from 3, B from 4 of X). It is the only common subsequence of length 3.

**Q3 Graphs.** Edges A–B, B–C, A–D, A–E, B–E, C–E, D–E, E–F, alphabetical order.
a) Adjacency matrix: $V\times V$ array, $O(V^2)$ memory, $O(1)$ edge test, good for **dense** graphs. Adjacency list: a list of neighbours per vertex, $O(V + E)$ memory, good for **sparse** graphs.
i) **BFS from A: A, B, D, E, C, F** (queue: A → B, D, E → C (from B) → F (from E)).
ii) **DFS from A: A, B, C, E, D, F** (A→B→C→E→D, back to E→F).
iii) A connected component is a maximal set of vertices with a path between every pair. The visited array marks vertices already reached so each is processed once (no infinite loops), and restarting traversal from an unvisited vertex finds the next component. This graph has one component.
c) Topological sort is a linear order of a **directed acyclic graph** where every edge $u \to v$ has $u$ before $v$. It **cannot** be applied to an undirected graph: each undirected edge would need both endpoints before each other.

**Q4 Huffman**, frequencies A 6, B 10, C 15, D 20, E 25, F 44 (total 120).
a) Greedy: take the locally best choice at each step without revisiting it. Huffman's choice: always merge the two lowest-frequency trees.
i) Merges: 6 + 10 = 16; 15 + 16 = 31; 20 + 25 = 45; 31 + 44 = 75; 45 + 75 = 120 (root).
ii) Codes (left 0, right 1): **D 00, E 01, C 100, A 1010, B 1011, F 11**.
iii) Bits $= 6\cdot4 + 10\cdot4 + 15\cdot3 + 20\cdot2 + 25\cdot2 + 44\cdot2 = $ **287 bits** (a fixed 3-bit code would need 360).

---

## Quiz 4 (30 marks)

**Q1 Activities** A1 [1,4), A2 [3,5), A3 [0,6), A4 [5,7), A5 [3,9), A6 [6,10), A7 [8,11).
- Earliest start: A3, then A6 → **{A3, A6}**, 2 activities.
- Shortest duration: A2 (2), A4 (2), then A7 (3); A1 and the rest conflict → **{A2, A4, A7}**, 3.
- Earliest finish: A1 (4), A4 (7), A7 (11) → **{A1, A4, A7}**, 3, which is optimal.
- Least conflicts: no counterexample exists with only 3 or 4 activities (an exhaustive check of small integer intervals found none, even with the worst tie-breaking), so give the standard 11-activity one: top row [0,2), [2,4), [4,6), [6,8) (optimal, 4 activities) plus three copies of [1,3), one [3,5) and three copies of [5,7). The middle activity [3,5) has the fewest conflicts, so the rule picks it first and can then fit only 3 in total.

**Q2 Greedy-choice argument.** Let $A_k$ be an optimal solution for $S_k$ and $a_j$ its first activity (earliest finish in $A_k$). Since $a_m$ finishes earliest in all of $S_k$, $f_m \le f_j$. Replace $a_j$ by $a_m$: every other activity in $A_k$ starts after $f_j \ge f_m$, so none overlaps $a_m$. The new set is compatible and has the same size $|A_k|$, so it is also optimal. Hence some optimal solution contains $a_m$.

**Q3 Union-find** (union by rank, attach the lower-rank root under the higher; on a tie the first argument's root becomes the parent):

| After | parent[1..8] | rank[1..8] |
|---|---|---|
| Union(1,2), (3,4), (5,6), (7,8) | 1 1 3 3 5 5 7 7 | 1 0 1 0 1 0 1 0 |
| Union(1,3), (5,7) | 1 1 1 3 5 5 5 7 | 2 0 1 0 2 0 1 0 |
| Union(1,5) | 1 1 1 3 1 5 5 7 | 3 0 1 0 2 0 1 0 |
| Find(8) with path compression | 1 1 1 3 1 5 **1 1** | unchanged |

Find(8) follows 8 → 7 → 5 → 1 and then points 8 and 7 straight at the root 1 (ranks are not changed by compression). Applications: Kruskal's MST (are two endpoints already connected?), dynamic network connectivity, image segmentation / connected-component labelling.

**Q4 Max flow** (S→A 10, S→B 8, A→B 5, A→C 7, A→D 3, B→D 10, C→T 10, D→C 4, D→T 8), shortest augmenting paths:

| Step | Path | Bottleneck | Residual changes |
|---|---|---|---|
| 1 | S→A→C→T | 7 | S→A 3, A→C 0, C→T 3; backward A→S 7, C→A 7, T→C 7 |
| 2 | S→A→D→T | 3 | S→A 0, A→D 0, D→T 5; backward A→S 10, D→A 3, T→D 3 |
| 3 | S→B→D→T | 5 | S→B 3, B→D 5, D→T 0; backward B→S 5, D→B 5, T→D 8 |
| 4 | S→B→D→C→T | 3 | S→B 0, B→D 2, D→C 1, C→T 0; backward B→S 8, D→B 8, C→D 3, T→C 10 |

No augmenting path remains (both edges out of S are saturated). **Maximum flow = 18.**
Minimum cut: $X = \{S\}$ (only S is reachable in the final residual graph), $Y = \{A, B, C, D, T\}$. Cut capacity $= c(S,A) + c(S,B) = 10 + 8 = 18$ = max flow ✓.

**Q5 Modelling.** Add a super source $S$ with edges $S \to F_1, F_2$ (capacity = factory supply, or ∞) and a super sink $T$ with edges $R_1, R_2, R_3 \to T$ (capacity = hub demand, or ∞). Split each warehouse $W$ into $W_{in} \to W_{out}$ with capacity equal to its daily limit; edges into $W$ go to $W_{in}$ and edges out leave from $W_{out}$. Then run any max-flow algorithm from $S$ to $T$.

**Q6 Complexity.**
- Basic Ford–Fulkerson: $O(|E|\cdot f^*)$, since each augmentation takes $O(E)$ and adds at least 1. Bad example (4 vertices): S→A 1000, S→B 1000, A→T 1000, B→T 1000, A→B 1. Choosing S→A→B→T and S→B→A→T (using the backward edge) alternately adds only 1 each time: 2000 augmentations instead of 2.
- **Edmonds–Karp** picks the **shortest** augmenting path (BFS). Each edge can be critical only $O(V)$ times, so there are $O(VE)$ augmentations of $O(E)$ each: **$O(VE^2)$**, independent of $f^*$.
- Comparison: Ford–Fulkerson (DFS, any path) $O(E f^*)$, fine for small integer capacities; Edmonds–Karp (BFS shortest path) $O(VE^2)$, simple and predictable, good on sparse graphs; Dinic (BFS level graph + blocking flows with DFS) $O(V^2E)$, fastest in practice, especially on dense graphs and unit-capacity networks ($O(E\sqrt V)$ for bipartite matching).
