# 08 — Dynamic Programming: MCM, OBST, 0/1 Knapsack, LCS, Edit Distance

Lectures 17–21 · Syllabus weeks 19–24 · Exam: **Q6 LCS (7 marks) and Q7 0/1 knapsack (6 marks) every final; MCM in Fall 2024 (10 marks).**

## 1. What DP is
Dynamic programming solves a problem by combining solutions of **overlapping subproblems**, solving each subproblem **once** and storing it in a table.

**Elements of DP (write these when asked "why DP?"):**
1. **Optimal substructure:** an optimal solution contains optimal solutions to subproblems.
2. **Overlapping subproblems:** a naive recursion solves the same subproblems again and again (exponential). DP stores them ⇒ polynomial time.
3. **Memoization (top-down)** or **tabulation (bottom-up)**.

**4 steps to design a DP algorithm:** (1) characterize the structure of an optimal solution, (2) define its value recursively (recurrence), (3) compute values bottom-up in a table, (4) construct the actual solution by tracing back.

**DP vs D&C:** both split into subproblems; D&C subproblems are independent (merge sort), DP subproblems overlap (Fibonacci, LCS). D&C on overlapping problems recomputes ⇒ exponential.

---

## 2. Longest Common Subsequence (LCS) — Q6

A **subsequence** keeps order but may skip characters ("ACE" is a subsequence of "ABCDE"); a substring must be contiguous.

**Recurrence** (c[i][j] = LCS length of X[1..i] and Y[1..j]):
```
c[i][j] = 0                              if i = 0 or j = 0
        = c[i−1][j−1] + 1                if X[i] = Y[j]          (diagonal ↖)
        = max(c[i−1][j], c[i][j−1])      if X[i] ≠ Y[j]          (↑ or ←)
```
Time and space **Θ(mn)**. Brute force checks all 2^m subsequences of X against Y ⇒ O(n·2^m).

**Traceback:** start at c[m][n]. If X[i] = Y[j], that character is in the LCS, go diagonally ↖. Otherwise move to the larger of up/left (on a tie, pick up; the other choice may give a different LCS of the same length). Collect characters in reverse.

**Why DP for LCS (asked every time):** the problem has optimal substructure (LCS of prefixes builds the LCS of the strings) and overlapping subproblems (the naive recursion calls LCS(i−1, j−1) from many places, giving exponential time). DP fills an m×n table once ⇒ O(mn) instead of O(2^m). Brute force would enumerate all 2^m subsequences.

### ★ Spring 2026 Q6: X = "DYNAMIC" (7), Y = "DIAGRAM" (7)

|   |   | D | I | A | G | R | A | M |
|---|---|---|---|---|---|---|---|---|
|   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **D** | 0 | **1**↖ | 1 | 1 | 1 | 1 | 1 | 1 |
| **Y** | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| **N** | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| **A** | 0 | 1 | 1 | **2**↖ | 2 | 2 | 2 | 2 |
| **M** | 0 | 1 | 1 | 2 | 2 | 2 | 2 | **3**↖ |
| **I** | 0 | 1 | 2 | 2 | 2 | 2 | 2 | 3 |
| **C** | 0 | 1 | 2 | 2 | 2 | 2 | 2 | 3 |

- **Length = 3.** Traceback from c[7][7]=3: C≠M ↑, I≠M ↑, M=M ↖ (take M) → c[4][6]: A=A ↖ (take A) → c[3][5] … up/left to c[1][1]: D=D ↖ (take D).
- **LCS = "DAM"** (the only LCS here).

### ★ Fall 2025 Q6: X = "ABCD" (4), Y = "ACBED" (5)

|   |   | A | C | B | E | D |
|---|---|---|---|---|---|---|
|   | 0 | 0 | 0 | 0 | 0 | 0 |
| **A** | 0 | 1↖ | 1 | 1 | 1 | 1 |
| **B** | 0 | 1 | 1 | 2↖ | 2 | 2 |
| **C** | 0 | 1 | 2↖ | 2 | 2 | 2 |
| **D** | 0 | 1 | 2 | 2 | 2 | 3↖ |

- **Length = 3.** Two LCS strings: **"ABD"** (A, B, D) and **"ACD"** (A, C, D).

### ★ Fall 2024 Q5: X = "AGGTAB" (6), Y = "GXTXAYB" (7)

|   |   | G | X | T | X | A | Y | B |
|---|---|---|---|---|---|---|---|---|
|   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **A** | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| **G** | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| **G** | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| **T** | 0 | 1 | 1 | 2 | 2 | 2 | 2 | 2 |
| **A** | 0 | 1 | 1 | 2 | 2 | 3 | 3 | 3 |
| **B** | 0 | 1 | 1 | 2 | 2 | 3 | 3 | 4 |

**Length 4, LCS = "GTAB".**

### CLRS classic: X = "ABCBDAB", Y = "BDCABA" ⇒ length 4; LCSs: BCBA, BCAB, BDAB.

---

## 3. 0/1 Knapsack — Q7

n items, weight wᵢ, value (profit) vᵢ, capacity W. Take each item whole or not at all; maximize value.

**Recurrence** (K[i][c] = best value using items 1..i with capacity c):
```
K[0][c] = 0, K[i][0] = 0
K[i][c] = K[i−1][c]                                   if wᵢ > c       (can't take item i)
        = max( K[i−1][c],  vᵢ + K[i−1][c − wᵢ] )      if wᵢ ≤ c       (skip it, or take it)
```
Time/space **Θ(nW)** (pseudo-polynomial). Brute force: 2ⁿ subsets.

**Which items?** Trace back from K[n][W]: if K[i][c] ≠ K[i−1][c], item i was taken ⇒ c = c − wᵢ; then go to row i−1.

### ★ Spring 2026 Q7: W = 8

| Parcel | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Weight | 3 | 4 | 2 | 5 | 1 |
| Profit | 4 | 5 | 3 | 7 | 2 |

| i \ c | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 (w3,p4) | 0 | 0 | 0 | 4 | 4 | 4 | 4 | 4 | 4 |
| 2 (w4,p5) | 0 | 0 | 0 | 4 | 5 | 5 | 5 | 9 | 9 |
| 3 (w2,p3) | 0 | 0 | 3 | 4 | 5 | 7 | 8 | 9 | 9 |
| 4 (w5,p7) | 0 | 0 | 3 | 4 | 5 | 7 | 8 | 10 | 11 |
| 5 (w1,p2) | 0 | 2 | 3 | 5 | 6 | 7 | 9 | 10 | **12** |

Sample cell computations:
- K[2][7] = max(K[1][7]=4, 5 + K[1][3]=4 → 9) = 9
- K[3][5] = max(K[2][5]=5, 3 + K[2][3]=4 → 7) = 7
- K[4][8] = max(K[3][8]=9, 7 + K[3][3]=4 → 11) = 11
- K[5][8] = max(K[4][8]=11, 2 + K[4][7]=10 → 12) = 12

**Maximum profit = 12.**
Traceback: K[5][8]=12 ≠ K[4][8]=11 ⇒ take parcel 5, c = 7. K[4][7]=10 ≠ K[3][7]=9 ⇒ take parcel 4, c = 2. K[3][2]=3 ≠ K[2][2]=0 ⇒ take parcel 3, c = 0. Stop.
**Parcels {3, 4, 5}:** weight 2 + 5 + 1 = 8, profit 3 + 7 + 2 = 12.

### ★ Fall 2025 Q7: W = 5, weights (2, 3, 4, 5), profits (3, 4, 5, 6)

| i \ c | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 (2,3) | 0 | 0 | 3 | 3 | 3 | 3 |
| 2 (3,4) | 0 | 0 | 3 | 4 | 4 | 7 |
| 3 (4,5) | 0 | 0 | 3 | 4 | 5 | 7 |
| 4 (5,6) | 0 | 0 | 3 | 4 | 5 | **7** |

**Max profit 7**; traceback: K[4][5]=K[3][5] (skip 4), K[3][5]=K[2][5] (skip 3), K[2][5]=7≠K[1][5]=3 ⇒ take 2, c = 2; K[1][2]=3≠0 ⇒ take 1. **Parcels {1, 2}** (weight 5, profit 7).

---

## 4. Matrix Chain Multiplication (MCM)

Multiply A₁A₂…Aₙ where Aᵢ is p_{i−1} × pᵢ. Multiplying a p×q by a q×r matrix costs **p·q·r** scalar multiplications. Find the parenthesization with minimum cost. (Number of parenthesizations is the Catalan number — exponential — so brute force is bad.)

**Recurrence:**
```
m[i][i] = 0
m[i][j] = min over i ≤ k < j of { m[i][k] + m[k+1][j] + p_{i−1}·p_k·p_j }
s[i][j] = the k that gave the minimum
```
Fill by chain length L = 2, 3, …, n. Time **Θ(n³)**, space Θ(n²).

### ★ Fall 2024 Q4: A1 10×20, A2 20×30, A3 30×40, A4 40×50 ⇒ p = ⟨10, 20, 30, 40, 50⟩

**L = 2**
- m[1][2] = 10·20·30 = 6000 (k=1)
- m[2][3] = 20·30·40 = 24000 (k=2)
- m[3][4] = 30·40·50 = 60000 (k=3)

**L = 3**
- m[1][3]: k=1: 0 + 24000 + 10·20·40 = 32000; k=2: 6000 + 0 + 10·30·40 = 18000 ⇒ **18000, s=2**
- m[2][4]: k=2: 0 + 60000 + 20·30·50 = 90000; k=3: 24000 + 0 + 20·40·50 = 64000 ⇒ **64000, s=3**

**L = 4**
- m[1][4]: k=1: 0 + 64000 + 10·20·50 = 74000; k=2: 6000 + 60000 + 10·30·50 = 81000; k=3: 18000 + 0 + 10·40·50 = 38000 ⇒ **38000, s=3**

| m | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| 1 | 0 | 6000 | 18000 | **38000** |
| 2 | | 0 | 24000 | 64000 |
| 3 | | | 0 | 60000 |
| 4 | | | | 0 |

| s | 2 | 3 | 4 |
|---|---|---|---|
| 1 | 1 | 2 | 3 |
| 2 | | 2 | 3 |
| 3 | | | 3 |

**Parenthesization** from s: s[1][4] = 3 ⇒ (A1..A3)(A4); s[1][3] = 2 ⇒ (A1A2)A3; s[1][2] = 1 ⇒ (A1)(A2).
**Optimal: (((A1 A2) A3) A4), cost 38,000 multiplications.**
```
PRINT-PARENS(s, i, j)
  if i == j: print "A"i
  else: print "("; PRINT-PARENS(s, i, s[i][j]); PRINT-PARENS(s, s[i][j]+1, j); print ")"
```
Applications: compilers/optimizers ordering matrix products, graphics transformations, query optimization (join order) — same DP structure.

### Second example: p = ⟨30, 35, 15, 5, 10⟩ ⇒ m[1][4] = 9375, ((A1(A2A3))A4).

---

## 5. Optimal Binary Search Tree (OBST)

Keys k₁ < … < kₙ with search probabilities pᵢ. Build a BST minimizing expected number of comparisons Σ pᵢ·(depth(kᵢ)+1).

**Recurrence (Levitin):**
```
C[i][i−1] = 0,  C[i][i] = pᵢ
C[i][j] = min over i ≤ k ≤ j of { C[i][k−1] + C[k+1][j] } + Σ_{s=i}^{j} p_s
R[i][j] = the k (root) that gives the minimum
```
Time Θ(n³) (Θ(n²) with Knuth's optimization).

**Example (Levitin):** keys A, B, C, D with p = 0.1, 0.2, 0.4, 0.3.

| C | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| 1 | 0 | 0.1 | 0.4 | 1.1 | **1.7** |
| 2 | | 0 | 0.2 | 0.8 | 1.4 |
| 3 | | | 0 | 0.4 | 1.0 |
| 4 | | | | 0 | 0.3 |
| 5 | | | | | 0 |

Roots R: R[1][2]=B, R[1][3]=C, R[1][4]=C, R[2][4]=C, R[3][4]=C.
e.g. C[1][2] = min(k=1: 0 + C[2][2]=0.2, k=2: C[1][1]=0.1 + 0) + (0.1+0.2) = 0.1 + 0.3 = 0.4 (root B).
**Optimal tree:** root **C**; left subtree {A, B} with root B (A is B's left child); right child D. Expected comparisons = **1.7**.

---

## 6. Edit distance

Minimum number of insertions, deletions and substitutions to turn string A into B.
```
D[i][0] = i, D[0][j] = j
D[i][j] = min( D[i−1][j] + 1,                 // delete A[i]
               D[i][j−1] + 1,                 // insert B[j]
               D[i−1][j−1] + (A[i] ≠ B[j]) )  // substitute (0 if equal)
```
Time Θ(mn). Uses: spell checkers, DNA alignment, diff tools, plagiarism detection.

**Example KITTEN → SITTING = 3** (substitute K→S, substitute E→I, insert G):

|   | "" | S | I | T | T | I | N | G |
|---|---|---|---|---|---|---|---|---|
| "" | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| K | 1 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| I | 2 | 2 | 1 | 2 | 3 | 4 | 5 | 6 |
| T | 3 | 3 | 2 | 1 | 2 | 3 | 4 | 5 |
| T | 4 | 4 | 3 | 2 | 1 | 2 | 3 | 4 |
| E | 5 | 5 | 4 | 3 | 2 | 2 | 3 | 4 |
| N | 6 | 6 | 5 | 4 | 3 | 3 | 2 | **3** |

**Traceback (which operations?)** Start at the bottom-right cell and move to the neighbour that produced the value:
- diagonal with equal letters ⇒ **match** (cost 0); diagonal with +1 ⇒ **substitute**;
- up (+1) ⇒ **delete** A[i]; left (+1) ⇒ **insert** B[j].

KITTEN → SITTING path: (N,G)=3 ← left (insert G) ← (N,N)=2 ↖ match ← (E,I)=2 ↖ substitute E→I ← (T,T)=1 ↖ match ← (T,T)=1 ↖ match ← (I,I)=1 ↖ match ← (K,S)=1 ↖ substitute K→S. ⇒ **2 substitutions + 1 insertion = 3**.

SUNDAY → SATURDAY = 3 (insert A, insert T, substitute N→R):

|   | "" | S | A | T | U | R | D | A | Y |
|---|---|---|---|---|---|---|---|---|---|
| "" | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| S | 1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| U | 2 | 1 | 1 | 2 | 2 | 3 | 4 | 5 | 6 |
| N | 3 | 2 | 2 | 2 | 3 | 3 | 4 | 5 | 6 |
| D | 4 | 3 | 3 | 3 | 3 | 4 | 3 | 4 | 5 |
| A | 5 | 4 | 3 | 4 | 4 | 4 | 4 | 3 | 4 |
| Y | 6 | 5 | 4 | 4 | 5 | 5 | 5 | 4 | **3** |

Complexity: Θ(mn) time; Θ(mn) space (Θ(min(m, n)) if you keep only two rows and don't need the operations). Brute force (try all edit sequences) is exponential.

---

## 7. Fibonacci — the simplest DP example
- Naive recursion: T(n) = T(n−1) + T(n−2) + 1 ⇒ exponential; F(n−2) is computed twice, F(n−3) three times, …
- Memoized or bottom-up: F[0]=0, F[1]=1, F[i] = F[i−1] + F[i−2] ⇒ **Θ(n)** time.

## 8. Summary
| Problem | Table | Recurrence core | Time |
|---|---|---|---|
| LCS | (m+1)×(n+1) | match ⇒ diag+1, else max(up, left) | Θ(mn) |
| 0/1 knapsack | (n+1)×(W+1) | max(skip, vᵢ + K[i−1][c−wᵢ]) | Θ(nW) |
| MCM | n×n upper triangle | min over k of m[i][k]+m[k+1][j]+p_{i−1}p_kp_j | Θ(n³) |
| OBST | (n+1)×(n+1) | min over root k + sum of probabilities | Θ(n³) |
| Edit distance | (m+1)×(n+1) | min(del, ins, sub) | Θ(mn) |
| Floyd (APSP) | n×n, n times | min(d_ij, d_ik + d_kj) | Θ(n³) |
