# DAA Cheat Sheet (one page)

**Growth ladder:** 1 < log log n < log n < (log n)^k < n^ε < √n < n/log n < n < n log n < n log² n < n^1.5 < n² < n² log n < n³ < 2ⁿ < 3ⁿ < n! < nⁿ

**Notation:** O: f ≤ c·g (n ≥ n₀) · Ω: f ≥ c·g · Θ: c₁g ≤ f ≤ c₂g · lim f/g = 0 ⇒ f ≺ g; = const ⇒ Θ; = ∞ ⇒ f ≻ g

**Sums:** Σi = n(n+1)/2 · Σi² = n(n+1)(2n+1)/6 · Σ2^i (0..k) = 2^(k+1) − 1 · Σ1/i ≈ ln n · log(n!) = Θ(n log n)

**Loops:** halving/doubling ⇒ log n · i=1..n, j=1..i ⇒ n²/2 · inner runs i with i doubling ⇒ < 2n (Θ(n)) · j += i ⇒ n log n

**Iterative method:** expand 3 times → k-th term → set base (n/2^k = 1 ⇒ k = log n; n − k = 0 ⇒ k = n) → sum
- T(n/2) + c ⇒ log n · T(n−1) + c ⇒ n · T(n−1) + n ⇒ n(n+1)/2 · 2T(n/2) + n ⇒ n log n · 2T(n−1) + 1 ⇒ 2ⁿ − 1 · T(n/2) + n ⇒ 2n

**Master** T = aT(n/b) + f, compare f with n^(log_b a):
f smaller (poly) ⇒ Θ(n^(log_b a)) · equal ⇒ Θ(n^(log_b a) log n) · bigger + a·f(n/b) ≤ c·f(n), c<1 ⇒ Θ(f)
f = n^d: a < b^d ⇒ n^d · a = b^d ⇒ n^d log n · a > b^d ⇒ n^(log_b a)
**Exam:** 9T(n/3)+n² ⇒ n² log n · 4T(n/2)+n³ ⇒ n³ · 2T(n/2)+n ⇒ n log n · 3T(n/2)+n ⇒ n^1.585 · 3T(n/4)+n ⇒ n

**Loop invariant:** Initialization · Maintenance · Termination. Lecture checklist: Initialization, Invariance, Progress (variant ↓), Boundedness, Exit (¬guard ∧ inv ⇒ goal). Total = partial + termination.

**Sorting**
| | Best | Avg | Worst | Space | Stable |
|---|---|---|---|---|---|
| Insertion | n | n² | n² | 1 | Y |
| Selection | n² | n² | n² | 1 | N |
| Merge | n log n | n log n | n log n | n | Y |
| Quick | n log n | n log n | n² | log n | N |
| Heap | n log n | n log n | n log n | 1 | N |
| Counting | n+k | | n+k | n+k | Y |
| Radix | d(n+k) | | d(n+k) | n+k | Y |
- Comparison-sort lower bound: log₂(n!) = Ω(n log n) (decision tree).
- Merge sort: n − 1 merges; ⌈log₂ n⌉ division levels.
- Quick sort worst comparisons: n(n−1)/2. Lomuto (last pivot): i = p−1; for j: if A[j] ≤ x swap A[++i], A[j]; swap A[i+1], A[r]. Hoare (first pivot): i→ until ≥ p, j← until ≤ p, swap if i < j, else swap pivot with A[j].
- Heap (1-based): parent ⌊i/2⌋, left 2i, right 2i+1; build from ⌊n/2⌋ down to 1 (O(n)); n−1 extractions × log n.

**Hashing:** h = k mod m · linear (h + i) mod m · double (h + i·h'(k)) mod m, h' = 5 − (k mod 5) · α = n/m

**Huffman:** repeatedly merge two smallest; left 0 / right 1; avg bits = Σ f·len / Σ f; O(n log n); greedy

**Activity selection:** sort by finish, take compatible. **Fractional knapsack:** by v/w. **Job sequencing:** by profit, latest free slot ≤ deadline.
**Kruskal:** sort edges, add if FIND(u) ≠ FIND(v), UNION; O(E log E). **Prim:** grow tree by cheapest leaving edge.
**Union-Find:** union by rank + path compression ⇒ O(α(n)) per op.

**DP recurrences**
- LCS: match ⇒ c[i−1][j−1] + 1 else max(up, left) · Θ(mn)
- 0/1 knapsack: K[i][c] = max(K[i−1][c], vᵢ + K[i−1][c−wᵢ]) · Θ(nW) · item i taken if K[i][c] ≠ K[i−1][c]
- MCM: m[i][j] = min_k m[i][k] + m[k+1][j] + p_{i−1}p_k p_j · Θ(n³)
- OBST: C[i][j] = min_k (C[i][k−1] + C[k+1][j]) + Σp · Θ(n³)
- Edit distance: min(up+1 del, left+1 ins, diag + (a≠b) sub) · Θ(mn)
- Floyd: d = min(d_ij, d_ik + d_kj) · Θ(n³) · Warshall: r = r_ij ∨ (r_ik ∧ r_kj)

**Graphs:** matrix Θ(V²) space · list Θ(V+E) · BFS queue O(V+E), shortest unweighted · DFS stack O(V+E), topo sort = reverse finish order · SCC: DFS, transpose, DFS by decreasing finish · Dijkstra O((V+E)log V) · Bellman-Ford O(VE)
**Max flow:** capacity + conservation; residual = c − f forward, f backward; augment by bottleneck; Ford–Fulkerson O(E·f*), Edmonds–Karp (BFS) O(VE²), Dinic O(V²E); **max flow = min cut**

**Techniques:** D&C (independent subproblems) · DP (overlapping, optimal substructure) · Greedy (greedy-choice + optimal substructure) · Brute force (try all)

**Complexity:** P ⊆ NP · NPC = NP ∩ NP-hard · prove NPC: in NP + known NPC ≤ₚ X · SAT first NPC (Cook–Levin) · halting problem undecidable, NP-hard, not in NP

**Brute force:** string match O(nm) · closest pair n² (D&C n log n) · convex hull n³ · TSP n! · knapsack/subset 2ⁿ · inversions n² (merge-count n log n)

**Algorithm properties:** Input, Output, Precision, Finiteness, Definiteness, Correctness, Generality · **STAIR:** State, Think, Analyze, Implement, Review
