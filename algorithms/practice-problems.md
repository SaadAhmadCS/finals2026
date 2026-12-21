# Practice Problems — Every Question Type, with Full Solutions

New numbers (not from past papers), same style as the final. Cover the solution, solve on paper, then check. All numeric answers were verified with a script.

Contents: [1 Growth & loops](#1-growth-rates-and-loop-analysis-q1) · [2 Loop invariants](#2-loop-invariants--correctness-q1) · [3 Recurrences](#3-recurrences-q2) · [4 Quick sort](#4-quick-sort-q3) · [5 Merge sort](#5-merge-sort-q3) · [6 Heap sort](#6-heap-sort-q4) · [7 Hashing](#7-hashing) · [8 Huffman](#8-huffman-q5) · [9 LCS](#9-lcs-q6) · [10 Knapsack](#10-01-knapsack-q7) · [11 MCM](#11-matrix-chain-multiplication) · [12 Edit distance](#12-edit-distance) · [13 Graphs](#13-graphs) · [14 Max flow](#14-max-flow) · [15 Theory](#15-short-theory-questions)

---

## 1. Growth rates and loop analysis (Q1)

**1.1** Order slowest → fastest: n², 2^(log n), n log n, √n log n, (1.5)ⁿ, n^(1/3), log log n, n!, 4ⁿ, n³/log n.
<details><summary>Solution</summary>

2^(log₂ n) = n. Order: **log log n < n^(1/3) < √n log n < n (=2^log n) < n log n < n² < n³/log n < (1.5)ⁿ < 4ⁿ < n!**
(√n log n < n because log n < √n; n³/log n > n² because n/log n → ∞.)
</details>

**1.2** Give the Θ of each:
```
a) for (i = 1; i <= n; i++) for (j = 1; j <= i; j += 2) x++;
b) for (i = n; i >= 1; i /= 3) x++;
c) for (i = 1; i <= n; i++) for (j = 1; j <= n; j *= 2) for (k = 1; k <= j; k++) x++;
d) i = 1; s = 1; while (s <= n) { i++; s = s + i; }
e) for (i = 1; i <= n; i++) for (j = i; j <= n; j += i) x++;
```
<details><summary>Solution</summary>

a) inner ≈ i/2 ⇒ Σ i/2 ≈ n²/4 ⇒ **Θ(n²)**
b) n, n/3, n/9, … ⇒ log₃ n ⇒ **Θ(log n)**
c) for fixed i: Σ_{j=1,2,4,…≤n} j < 2n ⇒ total < 2n² ⇒ **Θ(n²)**
d) s = 1 + 2 + … + i ≈ i²/2 ≤ n ⇒ i ≈ √(2n) ⇒ **Θ(√n)**
e) inner runs about n/i times ⇒ Σ n/i = n·Hₙ ⇒ **Θ(n log n)**
</details>

**1.3** Prove 5n³ + 2n² + 7 = Θ(n³) with constants.
<details><summary>Solution</summary>

Upper: for n ≥ 1, 5n³ + 2n² + 7 ≤ 5n³ + 2n³ + 7n³ = 14n³ (c₂ = 14). Lower: 5n³ + 2n² + 7 ≥ 5n³ (c₁ = 5). n₀ = 1 ⇒ Θ(n³).
</details>

**1.4** An algorithm takes 0.5 ms for n = 100. How long for n = 500 if it is (a) Θ(n), (b) Θ(n²), (c) Θ(n³), (d) Θ(n log n)?
<details><summary>Solution</summary>

Ratio n is 5. (a) 2.5 ms (b) 25 × 0.5 = 12.5 ms (c) 125 × 0.5 = 62.5 ms (d) 0.5 × (500 log 500)/(100 log 100) = 0.5 × 5 × 1.349 ≈ 3.37 ms.
</details>

---

## 2. Loop invariants & correctness (Q1)

**2.1** Linear search:
```
LinearSearch(A[1..n], key)
  i = 1
  while i ≤ n and A[i] ≠ key: i = i + 1
  if i ≤ n return i else return −1
```
Give pre/post-conditions, loop invariant, and prove initialization, maintenance, termination. Also give the variant and the 5 checklist points.
<details><summary>Solution</summary>

- Pre: A has n ≥ 0 elements. Post: returns an index i with A[i] = key, or −1 if key ∉ A.
- Invariant: **key ∉ A[1..i−1]**.
- Init: i = 1 ⇒ A[1..0] is empty ⇒ true.
- Maintenance: the body runs only if A[i] ≠ key; then key ∉ A[1..i], and i becomes i+1 ⇒ invariant holds.
- Termination: loop stops when i = n+1 (then invariant ⇒ key ∉ A[1..n] ⇒ return −1 correct) or A[i] = key (return i correct).
- Variant n − i + 1; guard i ≤ n ∧ A[i] ≠ key; progress i++ decreases the variant; boundedness: when the variant is 0 (i = n+1) the guard is false; exit: ¬guard ∧ invariant ⇒ post-condition. Terminates after ≤ n iterations ⇒ totally correct.
</details>

**2.2** Prove by induction that `pow(x, n) = x · pow(x, n−1), pow(x, 0) = 1` returns xⁿ.
<details><summary>Solution</summary>

Base n = 0: returns 1 = x⁰. Hypothesis: pow(x, k) = x^k. Step: pow(x, k+1) = x · pow(x, k) = x · x^k = x^(k+1). Terminates because n decreases by 1 to 0.
</details>

**2.3** Invariant for `result = 0; for i = 1 to n: result = result + A[i]*A[i]`.
<details><summary>Solution</summary>

At the start of iteration i, result = Σ_{k=1}^{i−1} A[k]². Init 0 ✔; maintenance adds A[i]² ✔; termination i = n+1 ⇒ sum of squares of all elements ✔.
</details>

---

## 3. Recurrences (Q2)

**3.1** Iterative method: (a) T(n) = T(n−1) + 2n, T(1) = 1 (b) T(n) = 3T(n/3) + n, T(1) = 1 (c) T(n) = T(n/3) + 1, T(1) = 1 (d) T(n) = 2T(n−1) + 1, T(0) = 0.
<details><summary>Solution</summary>

(a) T(n) = T(1) + 2(2 + 3 + … + n) = 1 + 2(n(n+1)/2 − 1) = n² + n − 1 ⇒ **Θ(n²)**
(b) T(n) = 3^k T(n/3^k) + kn; k = log₃ n ⇒ n + n log₃ n ⇒ **Θ(n log n)**
(c) T(n) = T(n/3^k) + k; k = log₃ n ⇒ **Θ(log n)**
(d) T(n) = 2^k T(n−k) + 2^k − 1; k = n ⇒ **2ⁿ − 1 = Θ(2ⁿ)**
</details>

**3.2** Master theorem: (a) 8T(n/2) + n² (b) 2T(n/2) + n³ (c) 16T(n/4) + n² (d) 5T(n/2) + n² (e) 27T(n/3) + n³ log n (f) T(n/2) + n (g) 2T(n/2) + √n.
<details><summary>Solution</summary>

| | n^(log_b a) | f(n) | Case | Answer |
|---|---|---|---|---|
| a | n³ | n² | 1 | Θ(n³) |
| b | n | n³ | 3 (2(n/2)³ = n³/4) | Θ(n³) |
| c | n² | n² | 2 | Θ(n² log n) |
| d | n^2.32 | n² | 1 | Θ(n^(log₂5)) |
| e | n³ | n³ log n | ext. 2 | Θ(n³ log² n) |
| f | 1 | n | 3 (n/2 ≤ ½n) | Θ(n) |
| g | n | √n | 1 | Θ(n) |
</details>

**3.3** Recursion tree for T(n) = 2T(n/2) + n²: level sums and total.
<details><summary>Solution</summary>

Level i: 2^i nodes × (n/2^i)² = n²/2^i. Sum = n²(1 + 1/2 + 1/4 + …) ≤ 2n² ⇒ **Θ(n²)** (root dominates; matches Master case 3).
</details>

---

## 4. Quick sort (Q3)

**4.1** A = [9, 4, 7, 1, 8, 2, 6, 3], **last element** as pivot (Lomuto). Show the array after each partition, the subarray sizes, the number of partitions and comparisons.
<details><summary>Solution</summary>

First partition (pivot 3): 1 ≤ 3 → swap with 9 → [1 4 7 9 8 2 6 3]; 2 ≤ 3 → swap with 4 → [1 2 7 9 8 4 6 3]; pivot into place ⇒ [1 2 **3** 9 8 4 6 7].

| # | Pivot | Array after | Sizes |
|---|---|---|---|
| 1 | 3 | [1 2 **3** 9 8 4 6 7] | 2, 5 |
| 2 | 2 | [1 **2** 3 9 8 4 6 7] | 1, 0 |
| 3 | 7 | [1 2 3 4 6 **7** 8 9] | 2, 2 |
| 4 | 6 | [1 2 3 4 **6** 7 8 9] | 1, 0 |
| 5 | 9 | [1 2 3 4 6 7 8 **9**] | 1, 0 |

5 partitions; comparisons 7 + 1 + 4 + 1 + 1 = 14. Sorted [1 2 3 4 6 7 8 9].
</details>

**4.2** A = [35, 10, 50, 5, 40, 20, 45, 25], **first element** as pivot (Hoare/Levitin).
<details><summary>Solution</summary>

Partition 1 (pivot 35): i stops at 50, j at 25 → swap → [35 10 25 5 40 20 45 50]; i stops at 40, j at 20 → swap → [35 10 25 5 20 40 45 50]; i (40) and j (20) cross → swap pivot with 20 ⇒ [20 10 25 5 **35** 40 45 50], sizes 4, 3.

| # | Subarray | Pivot | Result | Sizes |
|---|---|---|---|---|
| 1 | whole | 35 | [20 10 25 5 **35** 40 45 50] | 4, 3 |
| 2 | [20 10 25 5] | 20 | [5 10 **20** 25] | 2, 1 |
| 3 | [5 10] | 5 | [**5** 10] | 0, 1 |
| 4 | [40 45 50] | 40 | [**40** 45 50] | 0, 2 |
| 5 | [45 50] | 45 | [**45** 50] | 0, 1 |

Sorted [5 10 20 25 35 40 45 50]. Note partition 4: already sorted subarray ⇒ worst-case shape (0, n−1).
</details>

**4.3** Why is quick sort Θ(n²) on sorted input with first-element pivot, and how does randomization fix it?
<details><summary>Solution</summary>

Every partition puts the pivot at one end ⇒ sizes 0 and n−1 ⇒ T(n) = T(n−1) + (n−1) ⇒ n(n−1)/2. A random pivot makes the expected split balanced for every input ⇒ expected Θ(n log n).
</details>

---

## 5. Merge sort (Q3)

**5.1** A = [38, 27, 43, 3, 9, 82, 10]. Show divisions, merges, number of levels and merges.
<details><summary>Solution</summary>

```
[38 27 43 3 9 82 10]
[38 27 43 3]            [9 82 10]
[38 27]  [43 3]         [9 82]  [10]
[38] [27] [43] [3]      [9] [82]
merge: [27 38], [3 43], [3 27 38 43], [9 82], [9 10 82], [3 9 10 27 38 43 82]
```
Levels of division ⌈log₂ 7⌉ = **3**; merges = n − 1 = **6**.
</details>

---

## 6. Heap sort (Q4)

**6.1** A = [12, 3, 17, 8, 34, 25, 1]: build max heap, then heap sort.
<details><summary>Solution</summary>

Build (i = 3, 2, 1): i=3: 17↔25 → [12 3 25 8 34 17 1]; i=2: 3↔34 → [12 34 25 8 3 17 1]; i=1: 12↔34 → [34 12 25 8 3 17 1] (12 now has kids 8, 3 — fine). **Max heap [34 12 25 8 3 17 1].**
Sort:
```
[25 12 17 8 3 1 | 34]
[17 12 1 8 3 | 25 34]
[12 8 1 3 | 17 25 34]
[8 3 1 | 12 17 25 34]
[3 1 | 8 12 17 25 34]
[1 | 3 8 12 17 25 34]
```
Sorted [1 3 8 12 17 25 34]. O(n log n).
</details>

---

## 7. Hashing

**7.1** m = 11, h(k) = k mod 11, insert 22, 1, 13, 11, 24, 33, 18, 42, 31 with (1) chaining (2) linear probing (3) double hashing h'(k) = 7 − (k mod 7).
<details><summary>Solution</summary>

h: 22→0, 1→1, 13→2, 11→0, 24→2, 33→0, 18→7, 42→9, 31→9.

(1) Chaining: 0: 22→11→33 · 1: 1 · 2: 13→24 · 7: 18 · 9: 42→31.

(2) Linear probing: 11: 0✗1✗2✗→3 · 24: 2✗3✗→4 · 33: 0✗…4✗→5 · 31: 9✗→10.
Table: [0]22 [1]1 [2]13 [3]11 [4]24 [5]33 [6]– [7]18 [8]– [9]42 [10]31

(3) Double hashing:
| k | h | h' | probes | slot |
|---|---|---|---|---|
| 22 | 0 | 6 | 0 | 0 |
| 1 | 1 | 6 | 1 | 1 |
| 13 | 2 | 1 | 2 | 2 |
| 11 | 0 | 3 | 0✗, 3 | 3 |
| 24 | 2 | 4 | 2✗, 6 | 6 |
| 33 | 0 | 2 | 0✗, 2✗, 4 | 4 |
| 18 | 7 | 3 | 7 | 7 |
| 42 | 9 | 7 | 9 | 9 |
| 31 | 9 | 4 | 9✗, 2✗, 6✗, 10 | 10 |

Table: [0]22 [1]1 [2]13 [3]11 [4]33 [5]– [6]24 [7]18 [8]– [9]42 [10]31
</details>

---

## 8. Huffman (Q5)

**8.1** P = 8, Q = 3, R = 10, S = 4, T = 12, U = 6. Build the tree, codes, average bits; encode "PUT".
<details><summary>Solution</summary>

Merges: Q3 + S4 = 7 · U6 + 7 = 13 · P8 + R10 = 18 · T12 + 13 = 25 · 18 + 25 = 43.
```
              (43)
           0/      \1
        (18)        (25)
       0/  \1      0/   \1
     P:8  R:10   T:12   (13)
                       0/   \1
                     U:6    (7)
                           0/  \1
                          Q:3  S:4
```
Codes: P 00, R 01, T 10, U 110, Q 1110, S 1111.
Bits = 8·2 + 10·2 + 12·2 + 6·3 + 3·4 + 4·4 = 16 + 20 + 24 + 18 + 12 + 16 = 106. Average = 106/43 ≈ **2.47 bits** (fixed: 3 bits ⇒ 129).
"PUT" = 00 110 10.
</details>

---

## 9. LCS (Q6)

**9.1** X = "STONE", Y = "LONGEST".
<details><summary>Solution</summary>

|   |   | L | O | N | G | E | S | T |
|---|---|---|---|---|---|---|---|---|
|   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| T | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 |
| O | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 2 |
| N | 0 | 0 | 1 | 2 | 2 | 2 | 2 | 2 |
| E | 0 | 0 | 1 | 2 | 2 | 3 | 3 | **3** |

Length **3**, LCS **"ONE"**. (Note: "ST" gives only 2.)
</details>

**9.2** X = "ABCBDAB", Y = "BDCABA" — length and all LCSs.
<details><summary>Solution</summary>

Length 4; LCSs **BCBA, BCAB, BDAB** (table in [08](08-dynamic-programming.md)).
</details>

---

## 10. 0/1 knapsack (Q7)

**10.1** W = 7; items (w, v): 1:(1, 1), 2:(3, 4), 3:(4, 5), 4:(5, 7).
<details><summary>Solution</summary>

| i \ c | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 (1,1) | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2 (3,4) | 0 | 1 | 1 | 4 | 5 | 5 | 5 | 5 |
| 3 (4,5) | 0 | 1 | 1 | 4 | 5 | 6 | 6 | 9 |
| 4 (5,7) | 0 | 1 | 1 | 4 | 5 | 7 | 8 | **9** |

Max value **9**. Traceback: K[4][7] = K[3][7] ⇒ skip 4; K[3][7] = 9 ≠ K[2][7] = 5 ⇒ take 3 (c = 3); K[2][3] = 4 ≠ K[1][3] = 1 ⇒ take 2 (c = 0). **Items {2, 3}**, weight 7.
Greedy by ratio (7/5 = 1.4, 4/3 = 1.33, 5/4 = 1.25, 1) would pick item 4 then item 1 ⇒ value 8 < 9 — greedy fails for 0/1.
</details>

**10.2** W = 5; items (w, v): (2, 12), (1, 10), (3, 20), (2, 15).
<details><summary>Solution</summary>

Rows: [0 0 12 12 12 12], [0 10 12 22 22 22], [0 10 12 22 30 32], [0 10 15 25 30 **37**] ⇒ max **37**, items {1, 2, 4} (weights 2 + 1 + 2 = 5).
</details>

---

## 11. Matrix chain multiplication

**11.1** A1 5×10, A2 10×3, A3 3×12, A4 12×5 (p = ⟨5, 10, 3, 12, 5⟩).
<details><summary>Solution</summary>

- m[1][2] = 5·10·3 = 150; m[2][3] = 10·3·12 = 360; m[3][4] = 3·12·5 = 180
- m[1][3] = min(k=1: 0 + 360 + 5·10·12 = 960, k=2: 150 + 0 + 5·3·12 = 330) = **330** (s = 2)
- m[2][4] = min(k=2: 0 + 180 + 10·3·5 = 330, k=3: 360 + 0 + 10·12·5 = 960) = **330** (s = 2)
- m[1][4] = min(k=1: 0 + 330 + 5·10·5 = 580, k=2: 150 + 180 + 5·3·5 = 405, k=3: 330 + 0 + 5·12·5 = 630) = **405** (s = 2)

Optimal: **((A1A2)(A3A4))**, 405 multiplications.
</details>

---

## 12. Edit distance

**12.1** HORSE → ROS. **12.2** INTENTION → EXECUTION.
<details><summary>Solution</summary>

12.1 = **3** (replace H→R, delete R, delete E).

|   | "" | R | O | S |
|---|---|---|---|---|
| "" | 0 | 1 | 2 | 3 |
| H | 1 | 1 | 2 | 3 |
| O | 2 | 2 | 1 | 2 |
| R | 3 | 2 | 2 | 2 |
| S | 4 | 3 | 3 | 2 |
| E | 5 | 4 | 4 | **3** |

12.2 = **5** (e.g. delete I, substitute N→E, substitute T→X, insert C, substitute N→U; with substitution cost 1).
</details>

---

## 13. Graphs

**13.1 BFS and DFS** on A: B C · B: A D E · C: A F · D: B · E: B F · F: C E G · G: F, starting at A (alphabetical neighbours).
<details><summary>Solution</summary>

BFS: A | B C | D E F | G ⇒ **A B C D E F G**; distances A0 B1 C1 D2 E2 F2 G3.
DFS: **A B D E F C G** (A→B→D, back to B→E→F→C, back to F→G).
</details>

**13.2 Topological sort** of edges 1→2, 1→3, 2→4, 3→4, 3→5, 4→6, 5→6.
<details><summary>Solution</summary>

Kahn: 1, 2, 3, 4, 5, 6. DFS (reverse finish order): 1, 3, 5, 2, 4, 6. Both valid.
</details>

**13.3 Floyd** on W = [[0, 3, ∞, 7], [8, 0, 2, ∞], [5, ∞, 0, 1], [2, ∞, ∞, 0]].
<details><summary>Solution</summary>

```
D(1) via 1:            D(2) via 2:            D(3) via 3:            D(4) via 4:
0  3  ∞  7             0  3  5  7             0  3  5  6             0  3  5  6
8  0  2 15             8  0  2 15             7  0  2  3             5  0  2  3
5  8  0  1             5  8  0  1             5  8  0  1             3  6  0  1
2  5  ∞  0             2  5  7  0             2  5  7  0             2  5  7  0
```
</details>

**13.4 Warshall** for edges 1→2, 2→3, 3→4.
<details><summary>Solution</summary>

R(4): row 1 = 0 1 1 1; row 2 = 0 0 1 1; row 3 = 0 0 0 1; row 4 = 0 0 0 0.
</details>

**13.5 Kruskal** on A–B 4, A–F 2, F–B 5, B–C 6, C–F 1, F–E 4, C–D 3, D–E 2.
<details><summary>Solution</summary>

Take C–F 1, A–F 2, D–E 2, C–D 3, A–B 4; skip F–E, F–B, B–C. **Weight 12.** Union-find trace in [07](07-greedy.md).
</details>

---

## 14. Max flow

**14.1** s→A 10, s→B 5, A→B 15, A→C 9, B→D 8, C→D 15, C→t 10, D→t 10, D→A 6. Find the max flow (Edmonds–Karp) and a min cut.
<details><summary>Solution</summary>

s→A→C→t (9), s→B→D→t (5), s→A→B→D→t (1) ⇒ **15**. Min cut {s} | rest = 10 + 5 = 15.
</details>

**14.2** Solve the 7-node network in [09 §9b](09-graphs.md) by all three methods without looking. Answer: **20**, min cut {D→t, E→t}.

---

## 15. Short theory questions
1. Differentiate D&C, DP and greedy with one example each. → [06](06-brute-force-divide-conquer.md) table.
2. Why does greedy fail for 0/1 knapsack but work for fractional? → [07](07-greedy.md) §3 and problem 10.1.
3. State the max-flow min-cut theorem. → [09](09-graphs.md) §9.
4. Define P, NP, NP-complete, NP-hard; is P = NP known? → [10](10-np-completeness.md).
5. What is the lower bound for comparison sorting and why? → [04](04-sorting.md) §4.
6. Why is Huffman coding a prefix code and why does that matter? → no code is a prefix of another (characters are only at leaves), so decoding is unambiguous without separators.
7. When does the Master theorem not apply? Give two examples. → [03](03-recurrences.md) §5.
8. Compare BFS and DFS. → [09](09-graphs.md) §4 table.
