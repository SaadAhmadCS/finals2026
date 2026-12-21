# Past Papers — Fully Solved

Try each paper yourself first (3 hours, closed book), then check. Detailed explanations of each method are in the topic files; links are given per question.

- [Spring 2026 Final (15 June 2026)](#spring-2026-final)
- [Fall 2025 Final (26 Dec 2025)](#fall-2025-final)
- [Fall 2024 Final (13 Jan 2025)](#fall-2024-final)
- [Fall 2025 Mid (29 Oct 2025)](#fall-2025-mid-first-page-only)
- [Quizzes 1 and 2](#quizzes)

---

## Spring 2026 Final
BCS-5-A&B / BSAI-6A / BSE-6A · Prof. Dr. Ehsan Ullah Munir, Dr. Kashif Ayyub · 50 marks · 180 min

### Q1 (2+3+3, C1)
**a) Order by growth (slowest → fastest):** log n, n^0.1, (log n)^10, √n, n/log n, n log n, n², 2ⁿ, n!

**log n < (log n)^10 < n^0.1 < √n < n/log n < n log n < n² < 2ⁿ < n!**

Reason for the tricky pair: any power of log n is o(n^ε) for any ε > 0; comparing logs, 10 log log n < 0.1 log n for large n.

**b) geometric(n)**
| Line | Cost | Times |
|---|---|---|
| total = 0, i = 1 | c₁ | 1 |
| while i < n | c₂ | k + 1, where k = ⌈log₂ n⌉ |
| for j in range(i): total += 1 | c₃ | 1 + 2 + 4 + … + 2^(k−1) = 2^k − 1 |
| i *= 2 | c₄ | k |
| return total | c₅ | 1 |

Since 2^(k−1) < n, 2^k − 1 < 2n. T(n) = c₁ + c₂(k+1) + c₃(2^k − 1) + c₄k + c₅ ≤ c·2n + c'·log n ⇒ **T(n) = O(n)** (in fact Θ(n)). The doubling makes the inner work a geometric series dominated by its last term.

**c) Computer A vs B, n = 10⁷**
- A (bubble sort, 2n², 10¹⁰ instr/s): 2·(10⁷)² / 10¹⁰ = 2×10¹⁴ / 10¹⁰ = **20,000 s ≈ 5.56 h**.
- B (merge sort, 50 n lg n, 10⁷ instr/s): 50·10⁷·lg 10⁷ / 10⁷ = 50 × 23.25 ≈ **1,163 s ≈ 19.4 min**.
- B finishes ≈ 17× sooner despite a 1000× slower machine because n lg n grows far more slowly than n²; for large inputs the algorithm's growth rate dominates hardware speed.

### Q2 (3+3, C2) — see [03](03-recurrences.md)
**a)** T(n) = T(n/2) + c, T(1) = c ⇒ T(n) = T(n/2^k) + kc; n/2^k = 1 ⇒ k = log n ⇒ T(n) = c + c log n = **Θ(log n)**.
T(n) = T(n−1) + n, T(0) = 0 ⇒ T(n) = T(n−k) + (n−k+1) + … + n; k = n ⇒ T(n) = n(n+1)/2 = **Θ(n²)**.

**b)** 9T(n/3) + n²: a=9, b=3, n^(log₃9) = n² = f(n) ⇒ case 2 ⇒ **Θ(n² log n)**.
4T(n/2) + n³: a=4, b=2, n^(log₂4) = n²; f = n³ = Ω(n^(2+1)) ⇒ case 3; regularity 4(n/2)³ = n³/2 ≤ ½n³ ✔ ⇒ **Θ(n³)**.

### Q3 (3+3+2, C2) — quick sort, first element pivot, A = [15, 3, 42, 7, 28, 11, 36, 19, 5, 24] — see [04](04-sorting.md)
**a) Array after each partition (Hoare/Levitin partition):**
1. pivot 15 → [11 3 5 7 **15** 28 36 19 42 24]
2. pivot 11 → [7 3 5 **11** 15 28 36 19 42 24]
3. pivot 7 → [5 3 **7** 11 15 28 36 19 42 24]
4. pivot 5 → [3 **5** 7 11 15 28 36 19 42 24]
5. pivot 28 → [3 5 7 11 15 19 24 **28** 42 36]
6. pivot 19 → [3 5 7 11 15 **19** 24 28 42 36]
7. pivot 42 → [3 5 7 11 15 19 24 28 36 **42**]

**b) Subarray sizes:** 10 → (4, 5); 4 → (3, 0); 3 → (2, 0); 2 → (1, 0); 5 → (2, 2); 2 → (0, 1); 2 → (1, 0).

**c) Worst-case comparisons:** worst case = already-sorted input, each partition peels off one element: (n−1) + (n−2) + … + 1 = n(n−1)/2 = **45** for n = 10 ⇒ Θ(n²).

### Q4 (3+2+2, C3) — heap sort, A = [55, 30, 80, 20, 45, 70, 15] — see [04](04-sorting.md)
1. **Build max heap** (i = 3, 2, 1): i=3 no change; i=2: 30↔45 → [55 45 80 20 30 70 15]; i=1: 55↔80 → [80 45 55 20 30 70 15], then 55↔70 → **[80 45 70 20 30 55 15]**.
2. **Sort:** [70 45 55 20 30 15 | 80] → [55 45 15 20 30 | 70 80] → [45 30 15 20 | 55 70 80] → [30 20 15 | 45 55 70 80] → [20 15 | 30 45 55 70 80] → [15 | 20 30 45 55 70 80].
   Ranking in **descending** order of severity (order of extraction): **80, 70, 55, 45, 30, 20, 15**.
3. **D&C + complexity:** each step divides the array into a heap part and a sorted part, solves one element (the max) and recurses on a heap of size n−1; MAX-HEAPIFY recursively fixes one sub-heap. Build-heap O(n) + (n−1) × O(log n) ⇒ **O(n log n)**.

**OR hashing** (m = 7, keys 23, 41, 14, 66, 29, 7, 52) — see [05](05-hashing.md):
- Chaining: 0: 14→7 · 1: 29 · 2: 23 · 3: 66→52 · 6: 41
- Linear probing: [14, 29, 23, 66, 7, 52, 41]
- Double hashing h'(k) = 5 − (k mod 5): [14, 29, 23, 66, 52, 7, 41]

### Q5 (3+2+2+1, C3) — Huffman A4 B7 C10 D15 E18 F22 G25 — see [07](07-greedy.md)
Merges: 4+7=11 · 10+11=21 · 15+18=33 · 21+22=43 · 25+33=58 · 43+58=101.
Codes: A 0010, B 0011, C 000, D 110, E 111, F 01, G 10.
Total bits = 267; **average = 267/101 ≈ 2.64 bits/char** (vs 3 bits fixed).
Greedy because it always merges the two least frequent nodes (locally optimal), never undoes a merge, and this choice is provably part of an optimal tree.

### Q6 (2+1+2+2, C4) — LCS X = DYNAMIC, Y = DIAGRAM — table in [08](08-dynamic-programming.md)
Length **3**, LCS **"DAM"**. DP is suitable because LCS has optimal substructure and overlapping subproblems; brute force would test all 2⁷ = 128 subsequences of X against Y (exponential in general), DP fills an 8×8 table in O(mn).

### Q7 (3+2+1, C4) — 0/1 knapsack, W = 8 — table in [08](08-dynamic-programming.md)
**Max profit 12**, parcels **{3, 4, 5}** (weights 2 + 5 + 1 = 8).

---

## Fall 2025 Final
BCS-5-B,C / BCS-6-A,C,D · 50 marks · 180 min

### Q1 (3+4, C1)
**a)** log²n < √n < n < n log²n < n^(3/2) < 2ⁿ < nⁿ.

**b) ComplexAlgo:** the while loop doubles j ⇒ ⌊log₂n⌋+1 iterations; for each, the k-loop runs i times ⇒ line 5 runs Σᵢ i(⌊log n⌋+1) = (n(n+1)/2)(⌊log n⌋+1) times. Lines 7–9: Σ m = n(n+1)/2. T(n) = (n(n+1)/2)(log n + 1) + n(n+1)/2 ⇒ **O(n² log n)**. Full step table in [02](02-asymptotic-analysis.md).

### Q2 (3+3, C2)
Same four recurrences as Spring 2026: **Θ(log n), Θ(n²), Θ(n² log n), Θ(n³)**.

### Q3 (4+4, C2) — A = [40, 12, 35, 20, 50, 10, 30, 25]
**1. Quick sort, last element pivot (Lomuto):**
| Partition | Pivot | Array after | Sizes |
|---|---|---|---|
| 1 | 25 | [12 20 10 **25** 50 35 30 40] | 3, 4 |
| 2 | 10 | [**10** 20 12 25 50 35 30 40] | 0, 2 |
| 3 | 12 | [10 **12** 20 25 50 35 30 40] | 0, 1 |
| 4 | 40 | [10 12 20 25 35 30 **40** 50] | 2, 1 |
| 5 | 30 | [10 12 20 25 **30** 35 40 50] | 0, 1 |
Total partition operations: **5**.

**2. Merge sort:** divisions [40 12 35 20 | 50 10 30 25] → [40 12 | 35 20 | 50 10 | 30 25] → singles. Merges: [12 40], [20 35], [12 20 35 40], [10 50], [25 30], [10 25 30 50], [10 12 20 25 30 35 40 50].
Levels of recursion: **3** division levels (log₂ 8), 4 tree levels with the root; merge operations: **7**.

### Q4 (2+2+3, C3)
Heap sort [45, 20, 60, 10, 30, 50, 70]: max heap **[70 30 60 10 20 50 45]**; sorted **[10 20 30 45 50 60 70]**; O(n log n). Steps in [04](04-sorting.md).
OR hashing keys 19, 26, 13, 48, 17: chaining 3: 17 · 5: 19→26 · 6: 13→48; linear probing [13, 48, –, 17, –, 19, 26]; double hashing [–, 48, 26, 17, –, 19, 13].

### Q5 (3+2+2+1, C3) — Huffman A5 B9 C12 D13 E16 F45
Codes F 0, C 100, D 101, A 1100, B 1101, E 111; 224 bits; **average 2.24 bits/char**.

### Q6 (3+1+2+2, C4) — LCS X = ABCD, Y = ACBED
Length **3**; LCS strings **ABD** and **ACD**. Table in [08](08-dynamic-programming.md).
Why DP rather than plain recursion: the recursion LCS(i, j) calls LCS(i−1, j) and LCS(i, j−1), which both call LCS(i−1, j−1) — subproblems overlap and the plain recursion is exponential; DP computes each of the (m+1)(n+1) values once.

### Q7 (3+1+2, C4) — knapsack W = 5, w = (2, 3, 4, 5), p = (3, 4, 5, 6)
**Max profit 7**, parcels **{1, 2}**. Table in [08](08-dynamic-programming.md).

---

## Fall 2024 Final
BCS-6 · Dr. Kashif Ayyub · 50 marks · 3 h

### Q1 (6, C1) — loop invariant for Sum(n)
Invariant: before the iteration with value i, sum = 1 + … + (i−1) = (i−1)i/2.
Initialization: i = 1, sum = 0 ✔. Maintenance: sum + i = i(i+1)/2 ✔. Termination: i = n+1 ⇒ sum = n(n+1)/2 ✔. Full write-up in [01](01-correctness-loop-invariants.md).

### Q2 (4, C2) — running time of fragments
1. MagicSearch (recursive binary search): T(n) = T(n/2) + c ⇒ **O(log n)**.
2. Max(LIMIT) loop: **O(n)**.
3. fun (Hoare partition): **O(n)**.
4. F(n) = F(n−1) + F(n−2): **O(2ⁿ)** (Θ(1.618ⁿ)).

### Q3 (10, C3) — Huffman, Fibonacci frequencies 1, 1, 2, 3, 5, 8, 13, 21, 34
I 0, H 10, G 110, F 1110, E 11110, D 111110, C 1111110, A 11111110, B 11111111 (A and B may be swapped). 220 bits, average 2.5.

### Q4 (10, C3) — MCM 10×20, 20×30, 30×40, 40×50
m[1][4] = **38000**, s[1][4] = 3, s[1][3] = 2, s[1][2] = 1 ⇒ **(((A1A2)A3)A4)**. Full tables in [08](08-dynamic-programming.md).

### Q5 (10, C3) — LCS X = AGGTAB, Y = GXTXAYB
Length **4**, LCS **GTAB**.

### Q6 (10, C4) — BFS
The graph in the scan was cut off, so use the method in [09](09-graphs.md): table of dequeued vertex, neighbours enqueued, queue, visited list.

---

## Fall 2025 Mid (first page only)
**Q1 FIND_MAX** — pre/post-conditions, invariant "max = max of A[1..i−1]", partial correctness, trace on [5, 3, 9, 2, 7] → 9, total correctness. Full answer in [01](01-correctness-loop-invariants.md).
**Q2a** log n < n < n log n < n^1.5 < n² log n < 3ⁿ < n!.

---

## Quizzes
**Quiz 1 (both sections):** write Loop invariant, Variant, Initialization, Invariance, Progress, Boundedness, Exit — see [01 §3 Format B](01-correctness-loop-invariants.md).

**Quiz 2 BCS-5B:**
- Iteration: T(n) = T(n−1) + 3, T(1) = 2 ⇒ **3n − 1**.
- Master: 2T(n/2) + n² ⇒ case 3 ⇒ **Θ(n²)**.
- Levels: subproblems at level i = **aⁱ**.
- T₁ = 2T(n/2) + n = Θ(n log n); T₂ = 3T(n/4) + n = Θ(n) ⇒ **T₂ better**.

**Quiz 2 BCS-6A:**
- T(n) = T(n−1) + 4, T(1) = 1 ⇒ **4n − 3**.
- 3T(n/2) + n ⇒ case 1 ⇒ **Θ(n^(log₂3)) ≈ Θ(n^1.585)**.
- Number of levels ≈ **log_b n**.
- T₁ = 4T(n/2) + n = Θ(n²); T₂ = 2T(n/4) + n = Θ(n) ⇒ **T₂ better**.
