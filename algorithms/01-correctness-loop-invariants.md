# 01 — Algorithms, Correctness & Loop Invariants

Lectures 1–5 · Syllabus weeks 1–5 · Exam: Q1 (C1) — Fall 2024 final Q1 (6 marks), Fall 2025 mid Q1 (5 marks), Quiz 1, Assignment 1 Part 4.

## 1. What is an algorithm?

An **algorithm** is a finite sequence of unambiguous instructions for solving a problem, i.e., for obtaining a required output for any legitimate input in a finite amount of time.

### The 7 properties (learn the list — Assignment 1 asked for it)

| Property | Meaning |
|---|---|
| **Input** | zero or more well-defined inputs |
| **Output** | at least one output, related to the input |
| **Precision** | every step is precisely stated |
| **Finiteness** | terminates after a finite number of steps |
| **Definiteness** | each step is unambiguous, only one interpretation |
| **Correctness** | produces the correct output for every valid input |
| **Generality** | works for every input of the stated type, not just one case |

### Why study algorithms / algorithms as a technology
- Hardware gets faster by constant factors; a better algorithm changes the **growth rate**. Example (Spring 2026 Q1c): insertion/bubble sort on a fast computer loses to merge sort on a 1000× slower computer for n = 10⁷ (see [02](02-asymptotic-analysis.md)).
- Real uses: search engines (indexing, ranking), GPS (shortest paths), compression (Huffman), DNA comparison (LCS / edit distance), networks (max flow).

### Representing an algorithm
Natural language · pseudocode · flowchart · programming language.

### STAIR steps for solving problems (Lecture 2)
- **S**tate the problem (inputs, outputs, constraints)
- **T**hink of various solutions (brute force, D&C, greedy, DP…)
- **A**nalyze the complexity (time/space) and choose
- **I**mplement the best solution
- **R**eview and optimize (test edge cases)

Major factors in designing an algorithm: correctness, time efficiency, space efficiency, simplicity, generality, the data structure used.

---

## 2. Pre-condition, post-condition, correctness

- **Pre-condition:** what must be true about the input *before* the algorithm runs.
- **Post-condition:** what must be true about the output *after* it finishes.
- **Partial correctness:** *if* the algorithm terminates, then the post-condition holds (given the pre-condition).
- **Total correctness:** partial correctness **+ termination** (it always terminates).

> Total correctness = Partial correctness + Termination

---

## 3. Loop invariants

A **loop invariant** is a statement about the program variables that is true **before the loop starts, before (and after) every iteration, and when the loop exits**.

### Format A (CLRS) — 3 steps
1. **Initialization:** the invariant is true before the first iteration.
2. **Maintenance:** if it is true before an iteration, it stays true before the next.
3. **Termination:** when the loop ends, the invariant + the reason the loop ended give the post-condition.

### Format B (Lecture 4, Quiz 1) — guard, variant and the 5-point checklist
- **Guard:** the Boolean condition that keeps the loop running (`i < n`).
- **Variant:** a number that measures remaining work and decreases every iteration (`n − i`).
- **Initialization:** invariant true before entering the loop.
- **Invariance:** the loop body preserves the invariant.
- **Progress:** the loop body decreases the variant.
- **Boundedness:** when the variant drops below a threshold, the guard becomes false.
- **Exit:** (NOT guard) AND invariant ⇒ the goal.

> **Quiz 1 asked exactly this:** "Write down the statements for Loop invariant, Variant, Initialization, Invariance, Progress, Boundedness, Exit." Practise writing all 7 for any small loop.

---

## 4. Worked examples (exam style)

### Example 1 — Sum of first n integers (Fall 2024 final Q1, 6 marks)

```
Algorithm Sum(n)
Input: positive integer n
Output: 1 + 2 + … + n
1. sum ← 0
2. for i ← 1 to n do
       sum ← sum + i
3. return sum
```

- **Pre-condition:** n ≥ 1 is an integer. **Post-condition:** sum = n(n+1)/2.
- **Loop invariant:** at the start of the iteration with value i, `sum = 1 + 2 + … + (i−1) = (i−1)i/2`.
- **Initialization:** before the first iteration, i = 1 and sum = 0 = (1−1)·1/2. ✔ (sum of no numbers)
- **Maintenance:** suppose sum = (i−1)i/2 before iteration i. The body adds i: sum = (i−1)i/2 + i = i(i+1)/2, which is exactly the invariant for i+1. ✔
- **Termination:** the loop stops when i = n+1. The invariant gives sum = n(n+1)/2 = 1+…+n. This is the post-condition. ✔
- Terminates because i increases by 1 each time and is bounded by n (variant = n − i + 1 decreases to 0). So the algorithm is **totally correct**.

### Example 2 — FIND_MAX (Fall 2025 mid Q1, 5 marks)

```
Algorithm FIND_MAX(A, n)
max ← A[1]
for i ← 2 to n do
    if A[i] > max then max ← A[i]
return max
```

a) **Pre:** A is an array of n ≥ 1 comparable integers. **Post:** returned max = the largest value in A[1..n] (max ≥ A[k] for all k, and max equals some A[k]).

b) **Invariant:** at the start of each iteration i, `max = maximum of A[1..i−1]`.

c) Partial correctness:
- *Initialization:* i = 2, max = A[1] = maximum of A[1..1]. ✔
- *Maintenance:* if max = max(A[1..i−1]), the body compares A[i]: if A[i] > max it becomes max, else max stays. Either way max = max(A[1..i]) before iteration i+1. ✔
- *Termination:* loop ends with i = n+1 ⇒ max = max(A[1..n]) = post-condition. ✔

d) Trace A = [5, 3, 9, 2, 7]:

| i | A[i] | A[i] > max? | max after |
|---|------|-------------|-----------|
| start | – | – | 5 |
| 2 | 3 | no | 5 |
| 3 | 9 | yes | 9 |
| 4 | 2 | no | 9 |
| 5 | 7 | no | 9 |

Returns **9**.

e) **Totally correct:** partial correctness is shown above, and the loop always terminates because i goes from 2 to n in steps of 1 (exactly n−1 iterations, variant n − i + 1 strictly decreases). Partial + termination = total.

### Example 3 — Product by repeated addition (Assignment 1, Part 4)

```
Product(a, b):  x = a; y = b; result = 0
while y > 0: result = result + x; y = y - 1
return result
```
- **Pre:** a, b are integers with a ≥ 0, b ≥ 0. **Post:** result = a·b.
- **Invariant:** `result + x·y = a·b` (equivalently result = a·(b − y)).
- **Init:** result = 0, x = a, y = b ⇒ 0 + a·b = a·b ✔
- **Maintenance:** new result + x·(new y) = (result + x) + x(y − 1) = result + xy = ab ✔
- **Termination:** loop stops when y = 0 (y ≥ 0 always, decreases by 1) ⇒ result + x·0 = ab ⇒ result = ab ✔
- **Total correctness:** yes for b ≥ 0. If **b is negative**, the loop body never runs and it returns 0 ≠ ab, so the algorithm is not correct for negative b (pre-condition violated). If the guard were `y ≠ 0`, a negative b would loop forever (no termination).

### Example 4 — Power x^y (Lecture 4 example 2)
- Invariant: `result × x^exponent = x^y`. Variant: exponent (decreases by 1). Exit: exponent = 0 ⇒ result = x^y.

### Example 5 — Binary search (Lecture 4 example 4)
- Invariant: if target is in A, it lies in A[left..right]. Variant: right − left + 1 (shrinks each iteration). Exit: found, or left > right ⇒ target absent.

### Example 6 — Factorial
- Invariant: `result × counter! = n!`. Variant: counter. Exit: counter = 0 ⇒ result = n!.

### Example 7 — Insertion sort (CLRS classic)
- Invariant: at the start of iteration j, A[1..j−1] consists of the original elements A[1..j−1] in sorted order.
- Termination at j = n+1 ⇒ A[1..n] sorted.

---

## 5. Correctness of recursive algorithms (Lecture 5) — use induction

Steps:
1. **Base case:** show the function is correct for the smallest input.
2. **Inductive hypothesis:** assume it is correct for all inputs smaller than n (or for k).
3. **Inductive step:** using the recursive definition, prove it for n (or k+1).
4. **Termination:** each call makes the input smaller and reaches the base case.

### Example — recursive sum f(n) = n + f(n−1), f(1) = 1
- Claim: f(n) = n(n+1)/2.
- Base: f(1) = 1 = 1·2/2 ✔
- Hypothesis: f(k) = k(k+1)/2.
- Step: f(k+1) = (k+1) + f(k) = (k+1) + k(k+1)/2 = (k+1)(k+2)/2 ✔
- Terminates: n decreases by 1 each call and stops at 1.

### Example — recursive factorial fact(n) = n·fact(n−1), fact(0)=1
- Base n = 0 → 1 = 0! ✔. Step: fact(k+1) = (k+1)·k! = (k+1)! ✔.

### Example — palindrome check isPal(s) = (s[0]==s[last]) and isPal(s[1..last−1]); base: length ≤ 1 → true
- Base: empty or 1-char string is a palindrome ✔. Step: s is a palindrome ⇔ its ends match and the middle is a palindrome; the middle is shorter, so the hypothesis applies ✔.

### Recursion and memory
Each call pushes a stack frame (LIFO). No base case, or a very deep recursion ⇒ **stack overflow**. Avoid by: correct base case, iterative version, limiting depth.

---

## 6. Quick self-test
1. Define partial and total correctness. Give an algorithm that is partially but not totally correct.
   *Answer:* `while x ≠ 0: x = x − 2` with x odd never terminates, so whenever it does terminate it's right (partial) but not total.
2. Write invariant, variant, and the 5 checklist points for `i=0; s=0; while i<n: s=s+A[i]; i=i+1`.
   *Answer:* invariant s = A[0]+…+A[i−1]; variant n − i; guard i < n; init s=0, i=0; invariance shown by adding A[i]; progress i increases ⇒ variant decreases; boundedness variant reaches 0 ⇒ guard false; exit i = n ⇒ s = sum of all.
