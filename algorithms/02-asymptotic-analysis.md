# 02 — Asymptotic Analysis & Counting Steps

Lectures 6–8 · Syllabus weeks 6–8 · Exam: Q1 every final (order functions + analyse an algorithm), Fall 2024 Q2 (running time of code fragments).

## 1. Model of computation and assumptions
- **RAM model:** one processor, instructions run one after another, each simple operation (+, −, ×, compare, assign, array access, call/return) takes **one unit of time**; memory access is constant time.
- We measure running time as a function T(n) of **input size n**, count the **basic operation** (the one in the innermost loop), and ignore constants and lower-order terms for large n.
- **Worst case** W(n): max time over all inputs of size n (an upper guarantee — the one we usually give).
- **Best case** B(n): min time (e.g., linear search finds key at position 1 → 1 comparison).
- **Average case** A(n): expected time over a distribution of inputs (linear search, key equally likely anywhere: (n+1)/2 comparisons).
- **Empirical analysis:** run the program on sample inputs, count operations or measure time, plot.
- **Time–space trade-off:** use more memory to save time (hash tables, DP tables, counting sort) or vice-versa.

## 2. The notations (definitions you must write in the exam)

| Notation | Meaning | Definition |
|---|---|---|
| f(n) = **O**(g(n)) | upper bound, "grows no faster than" | ∃ c > 0, n₀ ≥ 1 such that 0 ≤ f(n) ≤ c·g(n) for all n ≥ n₀ |
| f(n) = **Ω**(g(n)) | lower bound, "grows at least as fast" | ∃ c > 0, n₀ such that f(n) ≥ c·g(n) ≥ 0 for all n ≥ n₀ |
| f(n) = **Θ**(g(n)) | tight bound | ∃ c₁, c₂ > 0, n₀ such that c₁g(n) ≤ f(n) ≤ c₂g(n) for all n ≥ n₀ |
| f(n) = **o**(g(n)) | strictly smaller | lim f/g = 0 |
| f(n) = **ω**(g(n)) | strictly larger | lim f/g = ∞ |

**Limit test:** L = lim (n→∞) f(n)/g(n). L = 0 ⇒ f ∈ O(g) (strictly smaller); 0 < L < ∞ ⇒ f ∈ Θ(g); L = ∞ ⇒ f ∈ Ω(g) (strictly larger). Use L'Hôpital for logs.

### Proof examples
1. **Show 3n² + 5n + 2 = O(n²).** For n ≥ 1: 3n² + 5n + 2 ≤ 3n² + 5n² + 2n² = 10n². Take c = 10, n₀ = 1. ✔
2. **Show 3n² + 5n + 2 = Ω(n²).** 3n² + 5n + 2 ≥ 3n² for n ≥ 1. c = 3, n₀ = 1 ✔ ⇒ together **Θ(n²)**.
3. **Show n² ≠ O(n).** Suppose n² ≤ cn for all n ≥ n₀ ⇒ n ≤ c for all large n, impossible. ✔
4. **Show (1/2)n² − 3n = Θ(n²).** Need c₁n² ≤ n²/2 − 3n ≤ c₂n². Divide by n²: c₁ ≤ 1/2 − 3/n ≤ c₂. Take c₂ = 1/2 (any n ≥ 1), and for n ≥ 7: 1/2 − 3/7 = 1/14, so c₁ = 1/14, n₀ = 7. ✔
5. **Show 2ⁿ⁺¹ = O(2ⁿ):** 2ⁿ⁺¹ = 2·2ⁿ, c = 2. But **2²ⁿ ≠ O(2ⁿ)** because 2²ⁿ/2ⁿ = 2ⁿ → ∞.

### Useful rules
- Drop constants and lower-order terms: 7n³ + 100n log n + 5 = Θ(n³).
- Sum rule: O(f) + O(g) = O(max(f, g)). Product rule: O(f)·O(g) = O(f·g).
- logₐ n = Θ(log_b n) for any bases (they differ by a constant), so the base doesn't matter inside O.
- Any polylog is smaller than any polynomial: (log n)^k = o(n^ε) for every k and every ε > 0.
- Any polynomial is smaller than any exponential: n^k = o(aⁿ) for a > 1.
- aⁿ = o(bⁿ) if a < b; aⁿ = o(n!); n! = o(nⁿ). Stirling: log(n!) = Θ(n log n).

## 3. The growth ladder (memorize; Q1a every year)

```
1 < log log n < log n < (log n)^k < n^ε (0<ε<1, e.g. n^0.1, √n) < n/log n < n < n log n
  < n log² n < n^1.5 < n² < n² log n < n³ < … < 2ⁿ < 3ⁿ < n! < nⁿ
```

### Past-paper answers
- **Spring 2026:** log n, n^0.1, (log n)^10, √n, n/log n, n log n, n², 2ⁿ, n!
  Order: **log n < (log n)^10 < n^0.1 < √n < n/log n < n log n < n² < 2ⁿ < n!**
  (Tricky pair: (log n)^10 vs n^0.1. Polylog always loses to a polynomial *eventually* — take logs: 10·log log n vs 0.1·log n, and log n grows faster than log log n.)
- **Fall 2025 final:** log² n, √n, n, n log² n, n^(3/2), 2ⁿ, nⁿ
  Order: **log² n < √n < n < n log² n < n^(3/2) < 2ⁿ < nⁿ** (n log²n vs n^1.5: divide by n ⇒ log² n vs √n ⇒ √n wins.)
- **Fall 2025 mid:** log n, n, n log n, n^1.5, n² log n, 3ⁿ, n!
  Order: **log n < n < n log n < n^1.5 < n² log n < 3ⁿ < n!**

**Trick to compare two functions:** divide them, cancel common factors, or take log of both (compare log f vs log g).

---

## 4. Counting steps in loops — the patterns

| Loop | Iterations | Cost |
|---|---|---|
| `for i=1..n` | n | Θ(n) |
| `for i=1..n; for j=1..n` | n² | Θ(n²) |
| `for i=1..n; for j=1..i` | 1+2+…+n = n(n+1)/2 | Θ(n²) |
| `for i=1..n; for j=i..n` | n + (n−1) + … + 1 | Θ(n²) |
| `i=1; while i ≤ n: i = i*2` | ⌊log₂ n⌋ + 1 | Θ(log n) |
| `i=n; while i ≥ 1: i = i/2` | ⌊log₂ n⌋ + 1 | Θ(log n) |
| `for i=1..n; j=1; while j ≤ n: j*=2` | n(log n + 1) | Θ(n log n) |
| `i=1; while i < n: (inner loop runs i times); i*=2` | 1 + 2 + 4 + … < 2n | Θ(n) (geometric!) |
| `for i=1..n; for j=1..n step i` | n/1 + n/2 + … + n/n = n·Hₙ | Θ(n log n) |
| `i=2; while i ≤ n: i = i*i` | log log n | Θ(log log n) |
| `for i=1; i*i ≤ n; i++` | √n | Θ(√n) |

**Sums to remember:** Σ i = n(n+1)/2 · Σ i² = n(n+1)(2n+1)/6 · Σ 2^i (i=0..k) = 2^(k+1) − 1 · Σ 1/i = Hₙ ≈ ln n · Σ x^i (i=0..∞, |x|<1) = 1/(1−x).

### Worked example 1 — Fall 2025 final Q1(b): ComplexAlgo(n)

```
1. for i = 1 to n do
2.     j = 1
3.     while j ≤ n do
4.         for k = 1 to i do
5.             x = x + 1
6.         j = j * 2
7. for m = 1 to n do
8.     for p = 1 to m do
9.         y = y + 1
```

**Part 1 (lines 1–6).**
- The `while` loop doubles j: j = 1, 2, 4, …, ≤ n ⇒ it runs **⌊log₂ n⌋ + 1** times, independent of i.
- For a fixed i, each while-iteration runs the k-loop **i** times ⇒ line 5 runs i(⌊log₂ n⌋ + 1) times.
- Over all i: Σ_{i=1}^{n} i(⌊log n⌋+1) = (⌊log n⌋+1)·n(n+1)/2.

**Part 2 (lines 7–9).** Line 9 runs Σ_{m=1}^{n} m = n(n+1)/2 times.

**Total:** T(n) = [n(n+1)/2](⌊log₂ n⌋ + 1) + n(n+1)/2 ⇒ the first term dominates ⇒ **T(n) = O(n² log n)**.
(Check: n = 8 ⇒ 36·4 = 144 increments of x and 36 of y. Verified by running it.)

### Worked example 2 — Spring 2026 final Q1(b): geometric(n)

```
total = 0; i = 1
while i < n:
    for j in range(i): total += 1
    i *= 2
return total
```
- i takes values 1, 2, 4, …, 2^(k−1) where 2^(k−1) < n ⇒ k = ⌈log₂ n⌉ iterations of the while loop.
- Inner loop runs i times ⇒ total = 1 + 2 + 4 + … + 2^(k−1) = 2^k − 1.
- Since 2^(k−1) < n, 2^k < 2n ⇒ total < 2n.
- **T(n) = Θ(n)** (not n log n! The geometric series is dominated by its last term). For n = 100, total = 127.

### Worked example 3 — Fall 2024 final Q2 code fragments
1. **MagicSearch(L, R, V):** looks at middle M; returns, or recurses on one half. T(n) = T(n/2) + c ⇒ **Θ(log n)** (it's binary search). Best case Θ(1) (found at first middle).
2. **Max(LIMIT):** reads n numbers in a single loop, one comparison each ⇒ **Θ(n)**.
3. **fun(numbers, lhs, rhs) (Hoare partition with middle pivot):** the two indices move towards each other and together scan the subarray once ⇒ **Θ(n)** per call.
4. **F(n) = F(n−1) + F(n−2), F(0)=0, F(1)=1:** T(n) = T(n−1) + T(n−2) + c ⇒ **O(2ⁿ)** (tight bound Θ(φⁿ), φ ≈ 1.618). The recursion tree has about 2ⁿ nodes because subproblems are recomputed (this is why DP exists).

### Worked example 4 — Computer A vs B (Spring 2026 Q1c; CLRS ch.1)

Sort n = 10⁷ numbers. A runs bubble sort ≈ 2n² instructions at 10¹⁰ instr/s. B runs merge sort ≈ 50 n lg n instructions at 10⁷ instr/s (A is 1000× faster).

- **A:** 2(10⁷)² / 10¹⁰ = 2×10¹⁴ / 10¹⁰ = **20,000 s ≈ 5.6 hours**.
- **B:** 50 × 10⁷ × lg(10⁷) / 10⁷ = 50 × 23.25 ≈ **1,163 s ≈ 19.4 minutes**.
- B is ≈ 17 times faster even though its machine is 1000× slower, because n lg n grows much more slowly than n². For large n, the algorithm matters more than the hardware.

### Worked example 5 — more fragments
```
a) for i=1 to n: for j=1 to n: for k=1 to n: x++      → n³ → Θ(n³)
b) for i=1 to n: for j=1 to i*i: x++                  → Σ i² = n(n+1)(2n+1)/6 → Θ(n³)
c) for (i=n; i>0; i=i/2) for (j=0; j<i; j++) x++      → n + n/2 + n/4 + … < 2n → Θ(n)
d) for (i=1; i<=n; i++) for (j=1; j<=n; j=j*3) x++    → n·log₃ n → Θ(n log n)
e) for (i=1; i<=n; i=i*2) for (j=1; j<=n; j=j*2) x++  → (log n)² → Θ(log² n)
f) i = n; while (i > 1) { i = i - 3 }                   → n/3 → Θ(n)
```

### Constant / linear / quadratic examples (complexity classes)
| Class | Name | Example |
|---|---|---|
| 1 | constant | access A[i], push/pop |
| log n | logarithmic | binary search |
| n | linear | linear search, find max |
| n log n | linearithmic | merge sort, heap sort |
| n² | quadratic | bubble/selection/insertion sort, nested loops |
| n³ | cubic | naive matrix multiplication, Floyd |
| 2ⁿ | exponential | all subsets (brute-force knapsack) |
| n! | factorial | all permutations (brute-force TSP) |

## 5. Best/worst/average for common algorithms
| Algorithm | Best | Average | Worst |
|---|---|---|---|
| Linear search | 1 | (n+1)/2 | n |
| Binary search | 1 | log n | log n |
| Insertion sort | n (sorted) | n² | n² (reverse) |
| Selection sort | n² | n² | n² |
| Bubble sort (with flag) | n | n² | n² |
| Merge sort | n log n | n log n | n log n |
| Quick sort | n log n | n log n | n² (sorted input + first/last pivot) |
| Heap sort | n log n | n log n | n log n |
