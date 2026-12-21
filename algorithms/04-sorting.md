# 04 — Sorting: Merge, Quick, Heap, and Linear-Time Sorts

Lectures 10–12 · Syllabus weeks 12–14 · Exam: **Q3 (8 marks, quick + merge sort traces)** and **Q4 (7 marks, heap sort)** every final.

---

## 1. Merge sort (Divide & Conquer)

```
MERGE-SORT(A, p, r)
  if p < r
     q = ⌊(p + r)/2⌋
     MERGE-SORT(A, p, q)        // divide + conquer left
     MERGE-SORT(A, q+1, r)      // conquer right
     MERGE(A, p, q, r)          // combine: merge two sorted halves in Θ(n)

MERGE(A, p, q, r)
  copy A[p..q] to L, A[q+1..r] to R, add ∞ sentinels
  i = j = 1
  for k = p to r
     if L[i] ≤ R[j]: A[k] = L[i]; i++
     else:           A[k] = R[j]; j++
```
- Recurrence T(n) = 2T(n/2) + Θ(n) ⇒ **Θ(n log n)** in best, average and worst case.
- Space Θ(n) extra (not in-place). **Stable**.
- Number of levels of division = ⌈log₂ n⌉ (the recursion tree has ⌈log₂ n⌉ + 1 levels including the root).
- Number of merge operations = n − 1 (every merge joins two pieces into one: n pieces → 1).
- Merging lists of sizes p and q needs at most p + q − 1 comparisons.

### ★ Trace — Fall 2025 Q3(2): A = [40, 12, 35, 20, 50, 10, 30, 25]

**a) Division steps**
```
Level 0:            [40 12 35 20 50 10 30 25]
Level 1:      [40 12 35 20]          [50 10 30 25]
Level 2:   [40 12]   [35 20]       [50 10]   [30 25]
Level 3:  [40] [12] [35] [20]     [50] [10] [30] [25]
```
**b) Merge steps**
```
merge [40]+[12]          → [12 40]
merge [35]+[20]          → [20 35]
merge [12 40]+[20 35]    → [12 20 35 40]
merge [50]+[10]          → [10 50]
merge [30]+[25]          → [25 30]
merge [10 50]+[25 30]    → [10 25 30 50]
merge [12 20 35 40]+[10 25 30 50] → [10 12 20 25 30 35 40 50]
```
**c)** Levels of recursion: **3** levels of division (log₂ 8 = 3), i.e., 4 levels in the recursion tree counting the root. Total merge operations: **7** (= n − 1).

### Trace — Spring 2026 array A = [15, 3, 42, 7, 28, 11, 36, 19, 5, 24] (n = 10)
```
[15 3 42 7 28 11 36 19 5 24]
[15 3 42 7 28]                    [11 36 19 5 24]
[15 3 42]      [7 28]             [11 36 19]      [5 24]
[15 3] [42]    [7] [28]           [11 36] [19]    [5] [24]
[15] [3]                          [11] [36]
Merges:
[15]+[3] → [3 15];   [3 15]+[42] → [3 15 42];   [7]+[28] → [7 28]
[3 15 42]+[7 28] → [3 7 15 28 42]
[11]+[36] → [11 36]; [11 36]+[19] → [11 19 36]; [5]+[24] → [5 24]
[11 19 36]+[5 24] → [5 11 19 24 36]
[3 7 15 28 42]+[5 11 19 24 36] → [3 5 7 11 15 19 24 28 36 42]
```
Levels of division: ⌈log₂ 10⌉ = **4**; merges: **9**.

---

## 2. Quick sort (Divide & Conquer)

Idea: pick a **pivot**, **partition** so smaller elements go left and larger go right, the pivot lands in its final place, then sort both sides recursively. No combine step.

```
QUICKSORT(A, p, r)
  if p < r
     q = PARTITION(A, p, r)
     QUICKSORT(A, p, q−1)
     QUICKSORT(A, q+1, r)
```

### 2a. Lomuto partition — LAST element as pivot (CLRS) — use for "last element is pivot"
```
PARTITION(A, p, r)
  x = A[r]            // pivot
  i = p − 1
  for j = p to r − 1
     if A[j] ≤ x
        i = i + 1
        swap A[i], A[j]
  swap A[i+1], A[r]
  return i + 1
```
Partitioning n elements makes n − 1 comparisons.

#### ★ Trace — Fall 2025 Q3(1): A = [40, 12, 35, 20, 50, 10, 30, 25], last element pivot

First partition in detail (pivot 25, i = −1, 0-based indices):

| j | A[j] | ≤ 25? | action | array |
|---|------|-------|--------|-------|
| 0 | 40 | no | – | 40 12 35 20 50 10 30 25 |
| 1 | 12 | yes | i=0, swap A0↔A1 | 12 40 35 20 50 10 30 25 |
| 2 | 35 | no | – | 12 40 35 20 50 10 30 25 |
| 3 | 20 | yes | i=1, swap A1↔A3 | 12 20 35 40 50 10 30 25 |
| 4 | 50 | no | – | |
| 5 | 10 | yes | i=2, swap A2↔A5 | 12 20 10 40 50 35 30 25 |
| 6 | 30 | no | – | |
| end | | | swap A3↔A7 (pivot) | **12 20 10 [25] 50 35 30 40** |

**a) Array after each partition**

| # | Subarray | Pivot | Array after partition | Left / right sizes |
|---|----------|-------|----------------------|--------------------|
| 1 | [40 12 35 20 50 10 30 25] | 25 | 12 20 10 **25** 50 35 30 40 | 3 / 4 |
| 2 | [12 20 10] | 10 | **10** 20 12 \| 25 50 35 30 40 | 0 / 2 |
| 3 | [20 12] | 12 | 10 **12** 20 25 50 35 30 40 | 0 / 1 |
| 4 | [50 35 30 40] | 40 | 10 12 20 25 35 30 **40** 50 | 2 / 1 |
| 5 | [35 30] | 30 | 10 12 20 25 **30** 35 40 50 | 0 / 1 |

Final: **[10 12 20 25 30 35 40 50]**

**b) Subarray sizes at each recursive step:** 8 → (3, 4); 3 → (0, 2); 2 → (0, 1); 4 → (2, 1); 2 → (0, 1). Subarrays of size 0 or 1 stop.

**c) Total partition operations = 5.** (Comparisons made: 7 + 2 + 1 + 3 + 1 = 14.)

### 2b. Hoare / Levitin partition — FIRST element as pivot — use for "first element is pivot"
```
HoarePartition(A[l..r])            // Levitin, the course textbook
  p = A[l]
  i = l; j = r + 1
  repeat
     repeat i = i + 1 until A[i] ≥ p      // scan right for big element
     repeat j = j − 1 until A[j] ≤ p      // scan left for small element
     swap A[i], A[j]
  until i ≥ j
  swap A[i], A[j]          // undo last swap when i ≥ j
  swap A[l], A[j]          // put pivot in place
  return j
```
(Simply: i moves right until it finds an element ≥ pivot, j moves left until it finds one ≤ pivot; if they haven't crossed, swap them and continue; once they cross, swap the pivot with A[j].)

#### ★ Trace — Spring 2026 Q3: A = [15, 3, 42, 7, 28, 11, 36, 19, 5, 24], first element pivot

First partition (pivot 15):
```
15 | 3 42 7 28 11 36 19 5 24
i stops at 42, j stops at 5   → swap   15 3 5 7 28 11 36 19 42 24
i stops at 28, j stops at 11  → swap   15 3 5 7 11 28 36 19 42 24
i stops at 28 (idx 5), j stops at 11 (idx 4) → crossed
swap pivot 15 with A[j]=11    →        11 3 5 7 [15] 28 36 19 42 24
```

**a) Array after each partition**

| # | Subarray | Pivot | Result | Sizes (left / right) |
|---|----------|-------|--------|----------------------|
| 1 | [15 3 42 7 28 11 36 19 5 24] | 15 | 11 3 5 7 **15** 28 36 19 42 24 | 4 / 5 |
| 2 | [11 3 5 7] | 11 | 7 3 5 **11** | 3 / 0 |
| 3 | [7 3 5] | 7 | 5 3 **7** | 2 / 0 |
| 4 | [5 3] | 5 | 3 **5** | 1 / 0 |
| 5 | [28 36 19 42 24] | 28 | 19 24 **28** 42 36 | 2 / 2 |
| 6 | [19 24] | 19 | **19** 24 | 0 / 1 |
| 7 | [42 36] | 42 | 36 **42** | 1 / 0 |

Arrays after each step: [11 3 5 7 15 28 36 19 42 24] → [7 3 5 11 15 …] → [5 3 7 11 15 …] → [3 5 7 11 15 28 36 19 42 24] → [3 5 7 11 15 19 24 28 42 36] → (19 24 unchanged) → **[3 5 7 11 15 19 24 28 36 42]**.

**b) Sizes:** 10 → (4, 5); 4 → (3, 0); 3 → (2, 0); 2 → (1, 0); 5 → (2, 2); 2 → (0, 1); 2 → (1, 0). Total 7 partitions.

**c) Worst-case comparisons:** worst case happens when every partition is maximally unbalanced (already sorted array with first/last pivot): (n−1) + (n−2) + … + 1 = **n(n−1)/2 = 10·9/2 = 45 comparisons** for n = 10. T(n) = T(n−1) + (n−1) ⇒ Θ(n²).

> If your teacher used the Lomuto version with the first element as pivot instead, the intermediate arrays differ slightly but the method (pivot placement, sizes, counting) is the same. Write the partition algorithm you used at the top of your answer so the examiner can follow it.

### 2c. Quick sort analysis
| Case | When | Recurrence | Time |
|---|---|---|---|
| Best | pivot always splits in half | T(n) = 2T(n/2) + n | Θ(n log n) |
| Average | random input | ≈ 1.39 n log₂ n comparisons | Θ(n log n) |
| Worst | sorted/reverse-sorted with first/last pivot; all equal (Lomuto) | T(n) = T(n−1) + n | Θ(n²) |

In-place (O(log n) stack on average), **not stable**. In practice fastest comparison sort.

### 2d. Randomized quick sort
Pick the pivot uniformly at random (swap a random element into position r, then Lomuto). Expected time **Θ(n log n) for every input**; the worst case Θ(n²) still exists but has tiny probability and no specific input triggers it. Median-of-three pivot is a cheaper practical alternative.

---

## 3. Heap sort

**Max-heap:** complete binary tree stored in an array where every parent ≥ its children.
1-based indexing: parent(i) = ⌊i/2⌋, left(i) = 2i, right(i) = 2i + 1. Leaves are positions ⌊n/2⌋+1 … n.

```
MAX-HEAPIFY(A, i, n)                 // sift-down, O(log n)
  l = 2i; r = 2i + 1; largest = i
  if l ≤ n and A[l] > A[largest]: largest = l
  if r ≤ n and A[r] > A[largest]: largest = r
  if largest ≠ i: swap A[i], A[largest]; MAX-HEAPIFY(A, largest, n)

BUILD-MAX-HEAP(A, n)                 // O(n), bottom-up
  for i = ⌊n/2⌋ downto 1: MAX-HEAPIFY(A, i, n)

HEAPSORT(A, n)                       // O(n log n)
  BUILD-MAX-HEAP(A, n)
  for i = n downto 2
     swap A[1], A[i]                 // move current max to its final place
     MAX-HEAPIFY(A, 1, i − 1)        // restore heap on the rest
```
- Build heap Θ(n); n−1 deletions × O(log n) each ⇒ **Θ(n log n)** best/average/worst. In-place, **not stable**.
- **How heap sort follows divide & conquer (asked every year):** it repeatedly *divides* the array into a heap part and a sorted part; each step *conquers* one element (removes the max to its final position) and reduces the problem to sorting a heap of size n−1; MAX-HEAPIFY itself works recursively on the sub-heap rooted at a child (a smaller subproblem). The "combine" is trivial because the max is already in place. (Strictly, heap sort is "transform & conquer" in Levitin; say both.)
- Time derivation: T(n) = Θ(n) [build] + Σ_{i=2}^{n} O(log i) [heapify after each delete] = O(n) + O(n log n) = **O(n log n)**.

### ★ Trace — Spring 2026 Q4: A = [55, 30, 80, 20, 45, 70, 15] (descending order requested → build max heap, sort ascending, read backwards; or use a min-heap)

**1. Build max heap** (n = 7, heapify i = 3, 2, 1):
```
start:                       55 30 80 20 45 70 15
i=3 (80; kids 70,15): ok    55 30 80 20 45 70 15
i=2 (30; kids 20,45): swap 30↔45   55 45 80 20 30 70 15
i=1 (55; kids 45,80): swap 55↔80   80 45 55 20 30 70 15
     55 now at i=3 (kids 70,15): swap 55↔70   80 45 70 20 30 55 15
Max heap: [80 45 70 20 30 55 15]
          80
        /    \
      45      70
     /  \    /  \
   20   30  55   15
```
**2. Heap sort** (swap root with last, shrink, heapify):
```
swap 80↔15, heapify →  70 45 55 20 30 15 | 80
swap 70↔15, heapify →  55 45 15 20 30 | 70 80
swap 55↔30, heapify →  45 30 15 20 | 55 70 80
swap 45↔20, heapify →  30 20 15 | 45 55 70 80
swap 30↔15, heapify →  20 15 | 30 45 55 70 80
swap 20↔15          →  15 | 20 30 45 55 70 80
Sorted ascending: 15 20 30 45 55 70 80
```
Descending by severity (as the question wants): **80, 70, 55, 45, 30, 20, 15** (the order in which maxima were extracted).

### ★ Trace — Fall 2025 Q4: A = [45, 20, 60, 10, 30, 50, 70]
```
Build: i=3 (60; kids 50,70): swap 60↔70  → 45 20 70 10 30 50 60
       i=2 (20; kids 10,30): swap 20↔30  → 45 30 70 10 20 50 60
       i=1 (45; kids 30,70): swap 45↔70  → 70 30 45 10 20 50 60
            45 at i=3 (kids 50,60): swap 45↔60 → 70 30 60 10 20 50 45
Max heap: [70 30 60 10 20 50 45]
Sort:
  60 30 50 10 20 45 | 70
  50 30 45 10 20 | 60 70
  45 30 20 10 | 50 60 70
  30 10 20 | 45 50 60 70
  20 10 | 30 45 50 60 70
  10 | 20 30 45 50 60 70
Sorted: [10 20 30 45 50 60 70]
```

---

## 4. Lower bound for comparison sorting
- Any comparison sort can be drawn as a **decision tree**; each leaf is one of the n! orderings.
- A binary tree of height h has ≤ 2^h leaves ⇒ 2^h ≥ n! ⇒ h ≥ log₂(n!) = Θ(n log n).
- So **every comparison sort needs Ω(n log n) comparisons in the worst case**; merge sort and heap sort are asymptotically optimal.
- To beat it you must *not* compare: counting sort, radix sort, bucket sort.

## 5. Counting sort — Θ(n + k), stable, keys in 0..k
```
C[0..k] = 0
for each x in A: C[x]++                 // counts
for i = 1..k: C[i] += C[i−1]            // C[i] = # elements ≤ i
for j = n downto 1: B[C[A[j]]] = A[j]; C[A[j]]--   // place from the right (stable)
```
Example A = [2, 5, 3, 0, 2, 3, 0, 3], k = 5:
- Counts C = [2, 0, 2, 3, 0, 1] → cumulative C = [2, 2, 4, 7, 7, 8]
- Output B = **[0, 0, 2, 2, 3, 3, 3, 5]**

## 6. Radix sort — Θ(d(n + k))
Sort by least significant digit first, using a **stable** sort (counting sort) on each digit.
Example [170, 45, 75, 90, 802, 24, 2, 66]:
```
by 1s:   170 90 802 2 24 45 75 66
by 10s:  802 2 24 45 66 170 75 90
by 100s: 2 24 45 66 75 90 170 802
```

## 7. Summary table
| Sort | Best | Avg | Worst | Space | Stable | In-place | Method |
|---|---|---|---|---|---|---|---|
| Bubble | n | n² | n² | 1 | yes | yes | brute force |
| Selection | n² | n² | n² | 1 | no | yes | brute force |
| Insertion | n | n² | n² | 1 | yes | yes | decrease & conquer |
| Merge | n log n | n log n | n log n | n | yes | no | D&C |
| Quick | n log n | n log n | n² | log n | no | yes | D&C |
| Heap | n log n | n log n | n log n | 1 | no | yes | transform & conquer |
| Counting | n+k | n+k | n+k | n+k | yes | no | non-comparison |
| Radix | d(n+k) | d(n+k) | d(n+k) | n+k | yes | no | non-comparison |
