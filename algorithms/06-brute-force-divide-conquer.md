# 06 — Brute Force and Divide & Conquer

Lectures 13 and 16 · Syllabus weeks 15–16 · Exam: short theory questions, "compare D&C with DP", inversion/closest-pair concepts, running-time questions.

## Part A — Brute force

**Brute force:** a straightforward approach that tries every possibility directly from the problem statement. Simple, always applicable, often inefficient. Good for small inputs and as a baseline to compare better algorithms against.

| Problem | Brute-force idea | Time |
|---|---|---|
| Linear search | check each element | O(n) |
| Selection sort | find min of the rest, swap to front | Θ(n²) |
| Bubble sort | swap adjacent out-of-order pairs, n−1 passes | Θ(n²) |
| String matching (naive) | try every shift of the pattern | O(nm) |
| Inversion count | check all pairs i < j | Θ(n²) |
| Closest pair | check all pairs of points | Θ(n²) |
| Convex hull | for each pair, check all other points lie on one side | O(n³) |
| TSP (exhaustive) | try all tours | O(n!) |
| 0/1 knapsack (exhaustive) | try all subsets | O(2ⁿ) |
| Subset sum | all subsets | O(2ⁿ) |
| Assignment problem | all permutations | O(n!) |
| N-queens / Sudoku (naive) | all placements | exponential |

### 1. Selection sort
```
for i = 0 to n−2
    min = i
    for j = i+1 to n−1: if A[j] < A[min]: min = j
    swap A[i], A[min]
```
Comparisons: (n−1) + (n−2) + … + 1 = n(n−1)/2 ⇒ **Θ(n²) always**; swaps n−1.
Trace [64, 25, 12, 22, 11]: → [11, 25, 12, 22, 64] → [11, 12, 25, 22, 64] → [11, 12, 22, 25, 64] → [11, 12, 22, 25, 64].

### 2. Brute-force string matching
```
for i = 0 to n − m              // every shift
    j = 0
    while j < m and P[j] == T[i + j]: j++
    if j == m: return i
return −1
```
- Worst case m(n − m + 1) comparisons ⇒ **O(nm)** (e.g. T = AAAA…AB, P = AAAB). Average on random text ≈ Θ(n).
- Example T = ABABDABACD, P = ABAC:

| shift i | compare | result | comparisons so far |
|---|---|---|---|
| 0 | ABA**B** vs ABA**C** | mismatch at j=3 | 4 |
| 1 | **B** vs A | mismatch j=0 | 5 |
| 2 | AB**D** vs AB**A** | mismatch j=2 | 8 |
| 3 | **B** vs A | mismatch | 9 |
| 4 | **D** vs A | mismatch | 10 |
| 5 | ABAC = ABAC | **match at index 5** | 14 |

### 3. Counting inversions
A pair (i, j) is an **inversion** if i < j and A[i] > A[j]. Sorted array: 0 inversions; reverse-sorted: n(n−1)/2 (the maximum).
- Brute force: check all pairs ⇒ Θ(n²).
  - [5, 2, 6, 3] → (5,2), (5,3), (6,3) ⇒ **3**
  - [1, 20, 6, 4, 5] → (20,6), (20,4), (20,5), (6,4), (6,5) ⇒ **5**
  - [8, 4, 2, 1] ⇒ **6** = 4·3/2
- D&C (modified merge sort): inversions = left inversions + right inversions + **split inversions counted while merging**: whenever an element of the right half is copied before remaining left elements, add (number of remaining left elements). **Θ(n log n)**.

### 4. Closest pair of points
- Brute force: compute the distance for all n(n−1)/2 pairs, keep the minimum ⇒ **Θ(n²)**. (Compare squared distances to avoid √.)
  Example {(2,3), (12,30), (40,50), (5,1), (12,10), (3,4)} ⇒ closest **(2,3)–(3,4)**, d = √2 ≈ 1.414.
- D&C: sort by x, split by the vertical median line, solve both halves recursively (d = min of the two), then check the strip of width 2d around the line, where each point needs to be compared with at most ~7 neighbours sorted by y. T(n) = 2T(n/2) + O(n) ⇒ **Θ(n log n)**.

### 5. Convex hull
Smallest convex polygon containing all points.
- Brute force: for every pair (p, q), the line through them is a hull edge iff all other points are on the same side (sign of ax + by − c is the same, where a = y₂ − y₁, b = x₁ − x₂, c = x₁y₂ − y₁x₂). n² pairs × n checks ⇒ **O(n³)**.
- Better: QuickHull (D&C, average n log n, worst n²), Graham scan O(n log n).

### 6. Exhaustive search
- **TSP:** fix the start city, try all (n−1)! tours (or (n−1)!/2 by symmetry) ⇒ O(n!).
- **0/1 knapsack:** generate all 2ⁿ subsets, discard those over capacity, keep max value ⇒ O(n·2ⁿ).
- **Assignment problem:** try all n! assignments of n people to n jobs.

---

## Part B — Divide and Conquer

**Three steps:**
1. **Divide** the problem into smaller subproblems of the same type.
2. **Conquer** them recursively (solve directly when small enough).
3. **Combine** the sub-solutions into the solution of the original.

General recurrence: T(n) = aT(n/b) + D(n) + C(n) ⇒ solve with the Master theorem.

| Algorithm | Divide | Combine | Recurrence | Time |
|---|---|---|---|---|
| Binary search | compare with middle, keep one half | nothing | T(n/2) + 1 | Θ(log n) |
| Merge sort | split in half | merge Θ(n) | 2T(n/2) + n | Θ(n log n) |
| Quick sort | partition Θ(n) | nothing | 2T(n/2) + n (best) | Θ(n log n) avg |
| Max & min | split in half | 2 comparisons | 2T(n/2) + 2 | 3n/2 − 2 comparisons |
| Counting inversions | split | merge-and-count | 2T(n/2) + n | Θ(n log n) |
| Closest pair | split by x | check strip | 2T(n/2) + n | Θ(n log n) |
| Strassen matrix mult. | 4 blocks, 7 products | additions | 7T(n/2) + n² | Θ(n^2.81) vs n³ |
| Karatsuba integer mult. | 2 halves, 3 products | shifts/adds | 3T(n/2) + n | Θ(n^1.585) vs n² |
| Tree traversal / height | children | +1 | 2T(n/2) + 1 | Θ(n) |

### Binary search (recursive)
```
BinarySearch(A, l, r, key)
  if l > r: return −1
  mid = ⌊(l + r)/2⌋
  if A[mid] == key: return mid
  else if A[mid] < key: return BinarySearch(A, mid+1, r, key)
  else: return BinarySearch(A, l, mid−1, key)
```
(This is "MagicSearch" in the Fall 2024 final.) Example: search 23 in [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]: mid=4 (16) < 23 → [5..9]: mid=7 (56) > 23 → [5..6]: mid=5 (23) found, **3 comparisons**.

### Karatsuba (idea)
x = a·10^(n/2) + b, y = c·10^(n/2) + d. Need ac, bd and (a+b)(c+d) − ac − bd = ad + bc ⇒ 3 multiplications instead of 4.

### Strassen (idea)
2×2 block multiplication normally needs 8 multiplications ⇒ 8T(n/2) + n² = Θ(n³). Strassen uses 7 clever products ⇒ Θ(n^log₂7) = Θ(n^2.81).

### Pros and cons (Lecture 16)
- **Pros:** solves hard problems by splitting, efficient (often n log n), naturally parallel, good cache use, modular.
- **Cons:** recursion overhead (stack), extra memory (merge sort), **inefficient when subproblems overlap** (e.g. Fibonacci recomputes the same values — use DP), combining can be complex.

### D&C vs DP vs Greedy (classic theory question)
| | Divide & Conquer | Dynamic Programming | Greedy |
|---|---|---|---|
| Subproblems | independent (no overlap) | **overlapping** | one subproblem after a choice |
| Approach | top-down recursion | bottom-up table (or memoized top-down) | make the locally best choice, never revisit |
| Reuse of results | none (recomputes) | stores and reuses | none needed |
| Optimality | n/a | always optimal (if optimal substructure) | optimal only if greedy-choice property holds |
| Examples | merge sort, quick sort, binary search | LCS, knapsack, MCM, Floyd | Huffman, activity selection, Dijkstra, Prim, Kruskal |
