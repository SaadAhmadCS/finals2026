# 03 — Recurrences: Iterative/Substitution, Recursion Tree, Master Theorem

Lecture 9 · Syllabus weeks 9–11 · Exam: **Q2 (6 marks) every final**, Quiz 2. Spring 2026 and Fall 2025 asked the exact same four recurrences — they are solved below.

## 1. Writing the recurrence of a recursive algorithm
T(n) = (number of recursive calls) × T(size of each) + (work outside the calls).

| Algorithm | Recurrence | Solution |
|---|---|---|
| Binary search | T(n) = T(n/2) + c | Θ(log n) |
| Factorial / sum recursion | T(n) = T(n−1) + c | Θ(n) |
| Selection/insertion sort (recursive) | T(n) = T(n−1) + n | Θ(n²) |
| Merge sort | T(n) = 2T(n/2) + n | Θ(n log n) |
| Quick sort best | T(n) = 2T(n/2) + n | Θ(n log n) |
| Quick sort worst | T(n) = T(n−1) + n | Θ(n²) |
| Tree traversal | T(n) = 2T(n/2) + c | Θ(n) |
| Naive Fibonacci | T(n) = T(n−1) + T(n−2) + c | Θ(φⁿ) ⊂ O(2ⁿ) |
| Strassen | T(n) = 7T(n/2) + n² | Θ(n^2.81) |
| Karatsuba | T(n) = 3T(n/2) + n | Θ(n^1.585) |
| Towers of Hanoi | T(n) = 2T(n−1) + 1 | 2ⁿ − 1 |

## 2. Iterative method (backward substitution) — the way they want it

Recipe: (1) write T(n), (2) substitute T(smaller) using the recurrence again, 2–3 times, (3) spot the pattern after **k** steps, (4) choose k so you hit the base case, (5) simplify.

### ★ Exam recurrence 1: T(n) = T(n/2) + c, T(1) = c  (Spring 2026 & Fall 2025 Q2a)
```
T(n) = T(n/2) + c
     = [T(n/4) + c] + c          = T(n/2²) + 2c
     = [T(n/8) + c] + 2c         = T(n/2³) + 3c
     …
     = T(n/2^k) + k·c
```
Base case when n/2^k = 1 ⇒ 2^k = n ⇒ k = log₂ n.
T(n) = T(1) + c·log₂ n = c + c·log₂ n ⇒ **T(n) = Θ(log n)**.

### ★ Exam recurrence 2: T(n) = T(n−1) + n, T(0) = 0  (Spring 2026 & Fall 2025 Q2a)
```
T(n) = T(n−1) + n
     = T(n−2) + (n−1) + n
     = T(n−3) + (n−2) + (n−1) + n
     …
     = T(n−k) + (n−k+1) + … + (n−1) + n
```
Base case when n − k = 0 ⇒ k = n:
T(n) = T(0) + 1 + 2 + … + n = 0 + n(n+1)/2 ⇒ **T(n) = Θ(n²)**.

### More iterative examples
**T(n) = T(n−1) + 3, T(1) = 2** (Quiz 2, 5B): T(n) = T(n−k) + 3k; n − k = 1 ⇒ k = n−1 ⇒ T(n) = 2 + 3(n−1) = **3n − 1 = Θ(n)**.

**T(n) = T(n−1) + 4, T(1) = 1** (Quiz 2, 6A): T(n) = 1 + 4(n−1) = **4n − 3 = Θ(n)**.

**T(n) = 2T(n/2) + n, T(1) = 1** (merge sort):
```
T(n) = 2T(n/2) + n
     = 2[2T(n/4) + n/2] + n = 4T(n/4) + 2n
     = 4[2T(n/8) + n/4] + 2n = 8T(n/8) + 3n
     = 2^k T(n/2^k) + k·n
```
n/2^k = 1 ⇒ k = log n ⇒ T(n) = n·T(1) + n log n = n + n log n = **Θ(n log n)**.

**T(n) = 2T(n−1) + 1, T(1) = 1** (Hanoi): T(n) = 2^k T(n−k) + (2^(k−1) + … + 2 + 1) = 2^k T(n−k) + 2^k − 1; k = n−1 ⇒ 2^(n−1) + 2^(n−1) − 1 = **2ⁿ − 1 = Θ(2ⁿ)**.

**T(n) = T(n/2) + n, T(1)=1:** n + n/2 + n/4 + … + 1 < 2n ⇒ **Θ(n)**.

**T(n) = 2T(n/2) + c:** 2^k T(n/2^k) + c(1 + 2 + … + 2^(k−1)) = n·T(1) + c(n − 1) ⇒ **Θ(n)**.

**T(n) = 4T(n/2) + n:** 4^k T(n/2^k) + n(1 + 2 + 4 + … + 2^(k−1)) = n²T(1) + n(n−1) ⇒ **Θ(n²)**.

## 3. Substitution method (guess and prove by induction)
Example: show T(n) = 2T(⌊n/2⌋) + n is O(n log n).
- Guess T(n) ≤ c·n log n. Assume it holds for n/2: T(n/2) ≤ c(n/2)log(n/2).
- T(n) ≤ 2·c(n/2)log(n/2) + n = cn log n − cn log 2 + n = cn log n − cn + n ≤ cn log n when c ≥ 1. ✔
- Base: choose n₀ = 2 (T(2) = 4 ≤ c·2·1 for c ≥ 2). So c = 2, n₀ = 2.

## 4. Recursion-tree method
Draw the tree of costs: root = work at top, children = work of subproblems; sum each level; add all levels.

**Example: T(n) = 3T(n/4) + cn².**
- Level 0: cn². Level 1: 3 nodes × c(n/4)² = (3/16)cn². Level i: (3/16)^i cn².
- Height: n/4^i = 1 ⇒ i = log₄ n. Leaves: 3^(log₄ n) = n^(log₄ 3) ≈ n^0.79.
- Sum ≤ cn² Σ (3/16)^i = cn² · 1/(1 − 3/16) = (16/13)cn² ⇒ **Θ(n²)**.

**Example: T(n) = 2T(n/2) + n:** each level costs n, there are log n + 1 levels ⇒ **Θ(n log n)**.

**Example: T(n) = T(n/3) + T(2n/3) + n:** every level costs ≤ n; the longest path is n → (2/3)n → … , height log_{3/2} n ⇒ **Θ(n log n)**.

**Quiz 2 fill-in-the-blanks:** for T(n) = aT(n/b) + f(n):
- number of subproblems at level i = **a^i** (each of size n/b^i)
- number of levels ≈ **log_b n** (+1 counting the root level)
- number of leaves = a^(log_b n) = **n^(log_b a)**

## 5. Master theorem

For T(n) = a·T(n/b) + f(n), with a ≥ 1, b > 1. Compute **n^(log_b a)** (the "watershed") and compare with f(n):

| Case | Condition | Answer |
|---|---|---|
| 1 | f(n) = O(n^(log_b a − ε)) for some ε > 0 (f is polynomially **smaller**) | T(n) = Θ(n^(log_b a)) |
| 2 | f(n) = Θ(n^(log_b a)) (same size) | T(n) = Θ(n^(log_b a) · log n) |
| 3 | f(n) = Ω(n^(log_b a + ε)) (f polynomially **bigger**) **and** regularity a·f(n/b) ≤ c·f(n) for some c < 1 | T(n) = Θ(f(n)) |

Extended case 2: if f(n) = Θ(n^(log_b a) log^k n) with k ≥ 0 then T(n) = Θ(n^(log_b a) log^(k+1) n).

**Simple version when f(n) = n^d:** compare d with log_b a (or a with b^d):
- a < b^d ⇒ Θ(n^d) · a = b^d ⇒ Θ(n^d log n) · a > b^d ⇒ Θ(n^(log_b a)).

**When it does NOT apply:** a < 1; b ≤ 1; f(n) not polynomially comparable (e.g. 2T(n/2) + n/log n — gap is only a log factor, not polynomial); subtract-and-conquer like T(n−1); non-constant a (e.g. 2ⁿT(n/2)); f negative.

### ★ Exam recurrence 3: T(n) = 9T(n/3) + n²  (Spring 2026 & Fall 2025 Q2b)
a = 9, b = 3, f(n) = n². n^(log₃ 9) = n². f(n) = Θ(n²) ⇒ **Case 2** ⇒ **T(n) = Θ(n² log n)**.

### ★ Exam recurrence 4: T(n) = 4T(n/2) + n³  (Spring 2026 & Fall 2025 Q2b)
a = 4, b = 2, f(n) = n³. n^(log₂ 4) = n². f(n) = n³ = Ω(n^(2+ε)) with ε = 1 ⇒ **Case 3**.
Regularity: a f(n/b) = 4(n/2)³ = n³/2 ≤ c·n³ with c = 1/2 < 1 ✔ ⇒ **T(n) = Θ(n³)**.

### More Master examples
| Recurrence | a, b, n^(log_b a) | f(n) | Case | Answer |
|---|---|---|---|---|
| 2T(n/2) + n | 2, 2, n | n | 2 | Θ(n log n) |
| 2T(n/2) + n² (Quiz 2) | 2, 2, n | n² | 3 (2(n/2)² = n²/2 ≤ ½n²) | Θ(n²) |
| 3T(n/2) + n (Quiz 2) | 3, 2, n^1.585 | n | 1 | Θ(n^(log₂ 3)) = Θ(n^1.585) |
| 9T(n/3) + n | 9, 3, n² | n | 1 | Θ(n²) |
| T(2n/3) + 1 | 1, 3/2, n⁰ = 1 | 1 | 2 | Θ(log n) |
| 3T(n/4) + n log n | 3, 4, n^0.793 | n log n | 3 (3(n/4)log(n/4) ≤ ¾ n log n) | Θ(n log n) |
| 8T(n/2) + n² | 8, 2, n³ | n² | 1 | Θ(n³) |
| 7T(n/2) + n² (Strassen) | 7, 2, n^2.81 | n² | 1 | Θ(n^2.81) |
| 2T(n/4) + √n | 2, 4, n^0.5 | √n | 2 | Θ(√n log n) |
| 2T(n/4) + n | 2, 4, n^0.5 | n | 3 | Θ(n) |
| 4T(n/2) + n² log n | 4, 2, n² | n² log n | ext. 2 (k=1) | Θ(n² log² n) |
| 16T(n/4) + n | 16, 4, n² | n | 1 | Θ(n²) |
| T(n/2) + 2ⁿ | 1, 2, 1 | 2ⁿ | 3 | Θ(2ⁿ) |
| 2T(n/2) + n/log n | — | — | none (gap only log n) | Θ(n log log n) by other methods |

### Quiz 2 comparison question
"Two algorithms: T₁(n) = 2T₁(n/2) + n and T₂(n) = 3T₂(n/4) + n. Which is better?"
- T₁: a=2, b=2 ⇒ n^1 = f ⇒ Case 2 ⇒ Θ(n log n).
- T₂: a=3, b=4 ⇒ n^(log₄ 3) = n^0.79; f = n is bigger ⇒ Case 3 (3(n/4) = ¾n ≤ ¾ n) ⇒ Θ(n).
- **T₂ is asymptotically better** (Θ(n) vs Θ(n log n)).

6A version: T₁ = 4T(n/2) + n ⇒ n^2 vs n ⇒ Case 1 ⇒ Θ(n²); T₂ = 2T(n/4) + n ⇒ n^0.5 vs n ⇒ Case 3 ⇒ Θ(n). **T₂ better.**

## 6. Checklist for full marks in Q2
1. Write a, b, f(n) explicitly.
2. Compute n^(log_b a) and show the comparison.
3. Name the case.
4. For case 3, **write the regularity check**.
5. Box the final Θ answer.
6. For the iterative method show at least 3 expansions, the general k-th term, the value of k, and the final sum.
