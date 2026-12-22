# Algorithms (CSC301) — Exam-First Guide: From Zero to Full Marks

This guide is for one goal: **the most marks in the DAA final for the hours you have.**
It assumes you know nothing. Every topic is explained from the exam's point of view: how the question is asked, the exact steps to answer it, and a full answer written the way it should look on your answer sheet.

The other files in this folder go deeper. Use them as reference: [README](README.md) · [past papers solved](past-papers-solved.md) · [this term's quizzes solved](quizzes-this-term-solved.md) · [cheat sheet](cheat-sheet.md) · [practice problems](practice-problems.md).

**Contents**
1. [The paper: what comes, and how many marks](#1-the-paper)
2. [Topics, most marks first](#2-topics-most-marks-first) (15 topics, each with a worked answer)
3. [Definitions and short questions](#3-definitions-and-short-questions)
4. [Study plan](#4-study-plan) (includes [going for 50 out of 50](#going-for-50-out-of-50))
5. [Last-night revision page](#5-last-night-revision-page)
6. [Practice questions with answers](#6-practice-questions-with-answers)
7. [Easy, medium and tricky questions](#7-easy-medium-and-tricky-questions) (how toppers spot the traps)

Question wordings in quotes are paraphrased from the real papers and quizzes; the numbers are exact.

Every number in this guide was checked by a script: [verify/exam_guide_checks.py](verify/exam_guide_checks.py) (104 checks, all pass).

---

## 1. The paper

### 1.1 The pattern

The final is **50 marks, 3 hours, 7 questions**. It is half of your total course marks (quizzes 15 + assignments 10 + midterm 25 + final 50).
Three past finals are available: **Spring 2026, Fall 2025 and Fall 2024**. The first two are almost the same paper with new numbers. Fall 2025 and Spring 2026 even used the *same four recurrences* in Q2.

| Q | Marks | What they ask (Spring 2026 and Fall 2025) |
|---|---|---|
| 1 | 7–8 | Order functions by growth rate; count the steps of a loop and give Big-O; (sometimes) "Computer A vs Computer B" time calculation |
| 2 | 6 | Solve two recurrences by the iterative method and two by the Master theorem |
| 3 | 8 | Quick sort trace (first or last element as pivot) and/or merge sort trace |
| 4 | 7 | Heap sort **OR** hashing (you choose one) |
| 5 | 8 | Huffman coding: tree, codes, average bits, why greedy |
| 6 | 7–8 | LCS: table, length, the LCS string, why DP |
| 7 | 6 | 0/1 knapsack: table, maximum profit, which items |

Fall 2024 was a little different: loop invariant (6), running time of code (4), Huffman (10), matrix chain multiplication (10), LCS (10), BFS (10).

**Time rule:** 180 minutes for 50 marks is about **3.5 minutes per mark**. A 6-mark question gets about 20 minutes. Do the questions you know best first.

### 1.2 An important warning about who sets your paper

The three past papers were set by other teachers for other sections. Your section this term (BCS-5D) has its own teacher. After the midterm she taught **maximum flow (three lectures), Floyd and Warshall, edit distance, greedy scheduling with union-find and Kruskal, and complexity classes**, and she put max flow, union-find and activity selection in her Quiz 4.

So there are two cases:
- **Common paper** for all sections: it will look like the past papers. The ranking below is built for this case.
- **Her own paper**: expect her quiz topics. Huffman, LCS, knapsack, BFS/DFS and the Master theorem are in her quizzes too, so the top of the ranking still holds, but **max flow becomes a must-know**.

The plan in this guide covers both cases. Nobody has posted the real pattern yet (checked up to 22 Dec 2026).

### 1.3 Topics ranked by marks

Marks are counted from the three past finals (Spring 2026 / Fall 2025 / Fall 2024).

| Rank | Topic | Past-final marks | In her quizzes? | Tier | How sure |
|---|---|---|---|---|---|
| 1 | [Huffman coding](#t1-huffman-coding) | 8 / 8 / 10 = **26** | Quiz 3 | Must-know | **Very sure.** In every paper. |
| 2 | [LCS (longest common subsequence)](#t2-lcs-longest-common-subsequence) | 7 / 8 / 10 = **25** | Quiz 3, Home Task 6 | Must-know | **Very sure.** In every paper. |
| 3 | [Recurrences: iterative method + Master theorem](#t3-recurrences) | 6 / 6 / ~2 = **~14** | Quiz 2 | Must-know | **Very sure.** Same questions repeated. |
| 4 | [Quick sort and merge sort traces](#t4-quick-sort-and-merge-sort) | 8 / 8 / 0 = **16** | — | Must-know | Sure (2 of 3 papers). |
| 5 | [Growth rates and step counting](#t5-growth-rates-and-step-counting) | 8 / 7 / ~2 = **~17** | Quiz 1 | Must-know | Sure. |
| 6 | [0/1 knapsack](#t6-01-knapsack) | 6 / 6 / 0 = **12** | Quiz 3, Home Task 6 | Must-know | Sure. |
| 7 | [Heap sort (OR hashing)](#t7-heap-sort-or-hashing) | 7 / 7 / 0 = **14** | — | Must-know | Sure, but it is a choice, so learn one well (heap sort). |
| 8 | [Maximum flow](#t8-maximum-flow) | 0 / 0 / 0 | Quiz 4, 3 lectures, Assignment 4 | Should-know (**must** if she sets the paper) | Medium. Depends on who sets it. |
| 9 | [BFS and DFS](#t9-bfs-and-dfs) | 0 / 0 / 10 = **10** | Quiz 3 | Should-know | Medium. |
| 10 | [Matrix chain multiplication](#t10-matrix-chain-multiplication-mcm) | 0 / 0 / 10 = **10** | — | Should-know | Medium. |
| 11 | [Loop invariants](#t11-loop-invariants) | 0 / 0 / 6 = **6** | Quiz 1 | Should-know | Medium. |
| 12 | [Activity selection and union-find](#t12-activity-selection-and-union-find) | 0 | Quiz 4, her lecture | Should-know | Medium (her topic). |
| 13 | [Floyd and Warshall](#t13-floyd-and-warshall) | 0 | Lecture 24, Home Task 8 | If time | Low-medium. |
| 14 | [Edit distance](#t14-edit-distance) | 0 | Lecture 25, Home Task 9 | If time | Low-medium. |
| 15 | [P, NP and NP-complete](#t15-p-np-and-np-complete) | 0 | Lecture 29 | If time | Low. Definitions only. |

Ranks 3 to 5 are close in marks. Recurrences come first because the **very same four questions** came in two papers in a row.

**The big picture:** ranks 1 to 7 covered **all 50 marks** of both recent papers, and all of them are mechanical. If you can follow the steps, you get the marks. You do not need to be "good at algorithms" for this paper. You need practice with these seven procedures.

### 1.4 How marks are given (applies to every question)

- **Steps earn marks.** A right answer with no working may get half marks. A wrong final number with correct steps usually still gets most of the marks.
- **Draw the full table** for every DP question (LCS, knapsack, MCM). The table itself carries marks.
- **Write the formula first** (the recurrence, the master theorem case, the hash function). It shows the examiner you know the method.
- **Box the final answer** and write its unit (bits, profit, comparisons).
- **"Why" parts are free marks.** "Why greedy?", "Why DP?" and "What is the complexity?" come every time. The model answers are given in each topic below. Learn them word for word.

---

## 2. Topics, most marks first

Each topic has the same parts: what it is, how the exam asks it, the method, a worked answer, and the mistakes that lose marks.

---

### T1. Huffman coding

**Marks:** 8 (Spring 2026), 8 (Fall 2025), 10 (Fall 2024). Also in her Quiz 3. **Every paper.**

#### What it is, in plain words
Computers store each character with bits (0s and 1s). A normal code gives every character the same number of bits (for 7 characters you need 3 bits each). Huffman coding gives **short codes to common characters and long codes to rare characters**, so the whole message uses fewer bits.

**Analogy:** in a text message you write "k" for "okay" because you type it so often, but you write "unfortunately" in full because you rarely use it. Frequent things get short forms.

The codes are **prefix-free**: no code is the start of another code, so a string of bits can be read back without confusion.

#### How the exam asks it
Spring 2026 Q5 (3+2+2+1): *"A message uses characters A, B, C, D, E, F, G with frequencies 4, 7, 10, 15, 18, 22, 25. (a) Construct the Huffman tree. (b) Write the Huffman code of each character. (c) Find the average number of bits per character. (d) Why is Huffman coding called a greedy algorithm?"*
Fall 2025 asked the same with frequencies 5, 9, 12, 13, 16, 45. Fall 2024 used Fibonacci frequencies 1, 1, 2, 3, 5, 8, 13, 21, 34 for 10 marks.

#### Method (memorise these 6 steps)
1. **Sort** the characters by frequency, smallest first.
2. **Take the two smallest.** Join them under a new node whose value is their sum. Put the smaller one on the **left**.
3. **Put the new node back** into the list in sorted order.
4. **Repeat** steps 2 and 3 until one node is left. That node is the root. (n characters need n − 1 merges.)
5. **Label every left edge 0 and every right edge 1.** A character's code is the labels read from the root down to it.
6. **Average bits** = Σ (frequency × code length) ÷ Σ frequencies.

#### Worked answer (Spring 2026 Q5), as it should look on your sheet

**(a) Huffman tree**

Sorted: A:4, B:7, C:10, D:15, E:18, F:22, G:25 (total = 101)

| Step | Two smallest | New node | List after the step |
|---|---|---|---|
| 1 | A:4 + B:7 | 11 | C:10, (11), D:15, E:18, F:22, G:25 |
| 2 | C:10 + (11) | 21 | D:15, E:18, (21), F:22, G:25 |
| 3 | D:15 + E:18 | 33 | (21), F:22, G:25, (33) |
| 4 | (21) + F:22 | 43 | G:25, (33), (43) |
| 5 | G:25 + (33) | 58 | (43), (58) |
| 6 | (43) + (58) | 101 = root | (101) |

```
                  (101)
               0 /     \ 1
             (43)       (58)
           0 /  \ 1   0 /  \ 1
          (21)  F:22  G:25  (33)
        0 /  \ 1          0 /  \ 1
       C:10  (11)        D:15  E:18
           0 /  \ 1
            A:4  B:7
```

**(b) Codes**

| Char | Freq | Code | Length | Freq × length |
|---|---|---|---|---|
| A | 4 | 0010 | 4 | 16 |
| B | 7 | 0011 | 4 | 28 |
| C | 10 | 000 | 3 | 30 |
| D | 15 | 110 | 3 | 45 |
| E | 18 | 111 | 3 | 54 |
| F | 22 | 01 | 2 | 44 |
| G | 25 | 10 | 2 | 50 |
| | **101** | | | **267** |

**(c) Average bits per character** = 267 / 101 = **2.64 bits**.
(A fixed-length code needs 3 bits per character = 303 bits, so Huffman saves 36 bits.)

**(d) Why greedy?** At every step Huffman makes the choice that looks best right now: it merges the **two least frequent** nodes. It never goes back to change a merge. This local choice is proven to give an optimal (minimum total bits) tree. Making the locally best choice at each step without undoing it is what "greedy" means. Time: O(n log n) with a min-heap.

#### Mistakes that lose marks
- Forgetting to put the new node back **in sorted order**, then merging the wrong pair. Re-write the sorted list after every merge, as in the table.
- Adding a new node in the wrong place on a tie. Any tie choice is accepted, because the **total bits stay the same**. But be consistent and keep the smaller node on the left.
- Giving a character a code that is the start of another code. Check: every character must be a **leaf** (no children).
- Dividing by the number of characters (7) instead of the **sum of frequencies** (101) for the average.
- Skipping part (d). It is 1–2 free marks.

Full notes: [07-greedy.md §1](07-greedy.md).

---

### T2. LCS (longest common subsequence)

**Marks:** 7 (Spring 2026), 8 (Fall 2025), 10 (Fall 2024). Also her Quiz 3 and Home Task 6. **Every paper.**

#### What it is, in plain words
A **subsequence** is what you get when you delete some letters from a string but keep the order. From "DYNAMIC" you can get "DAM" (keep D, A, M). The letters do not need to be next to each other.
The **LCS** of two strings is the longest subsequence that **both** strings have.

**Analogy:** two friends write down the shops they visited today, in order. The LCS is the longest list of shops that both of them visited **in the same order**, ignoring the shops only one of them visited.

**Subsequence vs substring** (a common short question): a substring must be continuous ("NAM" in DYNAMIC); a subsequence can skip letters ("DAM").

#### How the exam asks it
Spring 2026 Q6 (2+1+2+2): *"X = DYNAMIC, Y = DIAGRAM. (a) Fill the LCS table. (b) What is the length of the LCS? (c) Find the LCS. (d) Why is dynamic programming suitable for this problem instead of brute force?"*
Fall 2025: X = ABCD, Y = ACBED (answer: length 3, "ABD" or "ACD"). Fall 2024: X = AGGTAB, Y = GXTXAYB (answer: length 4, "GTAB").

#### Method
1. Draw a table with **X down the side** and **Y across the top**. Add an extra row 0 and column 0 filled with **0**.
2. Fill row by row, left to right. For each cell (i, j):
   - If the two letters **match**: cell = **diagonal (up-left) + 1**. Draw ↖.
   - If they **don't match**: cell = **max(cell above, cell to the left)**. Draw ↑ or ←.
3. The **bottom-right cell is the length** of the LCS.
4. **Trace back** from the bottom-right: on a ↖ (letters match), write the letter down and go diagonally. Otherwise move to the bigger of up/left. Stop at row 0 or column 0.
5. Read the letters you wrote **backwards**. That is the LCS.

The formula (write it at the top for marks):
```
c[i][j] = 0                              if i = 0 or j = 0
c[i][j] = c[i-1][j-1] + 1                if X[i] = Y[j]
c[i][j] = max(c[i-1][j], c[i][j-1])      if X[i] ≠ Y[j]
```

#### Worked answer (Spring 2026 Q6)

**(a) Table** (X = DYNAMIC down the side, Y = DIAGRAM across):

| | | D | I | A | G | R | A | M |
|---|---|---|---|---|---|---|---|---|
| | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **D** | 0 | **1** ↖ | 1 ← | 1 ← | 1 ← | 1 ← | 1 ← | 1 ← |
| **Y** | 0 | 1 ↑ | 1 ↑ | 1 ↑ | 1 ↑ | 1 ↑ | 1 ↑ | 1 ↑ |
| **N** | 0 | 1 ↑ | 1 ↑ | 1 ↑ | 1 ↑ | 1 ↑ | 1 ↑ | 1 ↑ |
| **A** | 0 | 1 ↑ | 1 ↑ | **2** ↖ | 2 ← | 2 ← | 2 ↖ | 2 ← |
| **M** | 0 | 1 ↑ | 1 ↑ | 2 ↑ | 2 ↑ | 2 ↑ | 2 ↑ | **3** ↖ |
| **I** | 0 | 1 ↑ | 2 ↖ | 2 ↑ | 2 ↑ | 2 ↑ | 2 ↑ | 3 ↑ |
| **C** | 0 | 1 ↑ | 2 ↑ | 2 ↑ | 2 ↑ | 2 ↑ | 2 ↑ | 3 ↑ |

Two sample cells (write one or two like this to show your working):
- Row A, column A (first A): A = A, so diagonal 1 + 1 = **2**.
- Row M, column M: M = M, so diagonal 2 + 1 = **3**.

**(b) Length** = bottom-right cell = **3**.

**(c) Trace back:** start at (C, M) = 3. C ≠ M, go up. I ≠ M, go up. M = M ↖: take **M**. Now at (A, A) = 2: A = A ↖: take **A**. Now at (N, R) = 1 … move up and left to (D, D) = 1: D = D ↖: take **D**.
Letters collected: M, A, D. Reversed: **LCS = "DAM"**.

**(d) Why DP?**
- **Brute force** would list all 2⁷ = 128 subsequences of X and check each one in Y. In general that is O(n · 2ᵐ), exponential.
- LCS has **optimal substructure**: the LCS of the full strings is built from the LCS of their prefixes.
- It has **overlapping subproblems**: plain recursion solves the same prefix pair many times.
- DP solves each subproblem **once** and stores it in the table, so the time is **O(m × n)** = 7 × 7 cells here.

#### Mistakes that lose marks
- Forgetting row 0 and column 0 of zeros. The table is then one cell off everywhere.
- On a match, taking max(up, left) + 1 instead of **diagonal + 1**.
- Reading the traceback letters forwards instead of **backwards**.
- Writing a substring instead of a subsequence.
- Not drawing arrows. The arrows make the traceback easy and show the examiner your method.
- When two LCS strings exist (Fall 2025: ABD and ACD), the question may ask for "all LCS". Follow both branches when up and left are equal.

Full notes: [08-dynamic-programming.md §2](08-dynamic-programming.md).

---

### T3. Recurrences

**Marks:** 6 (Spring 2026), 6 (Fall 2025), part of Q2 (Fall 2024). Her Quiz 2 was all recurrences. **The same four recurrences were asked in Spring 2026 and Fall 2025.** Learn those four answers by heart.

#### What it is, in plain words
A recursive algorithm calls itself on a smaller input. Its running time T(n) is written in terms of T of a smaller input. That equation is a **recurrence**. Example: binary search does one comparison and then searches half the array, so T(n) = T(n/2) + c. "Solving" the recurrence means finding a normal formula like Θ(log n).

**Analogy:** "How long to eat a pizza of n slices? Eat one slice (1 minute) plus the time for n − 1 slices." Unrolling that gives n minutes.

#### How the exam asks it
*"Solve using the iterative method: (i) T(n) = T(n/2) + c, T(1) = c (ii) T(n) = T(n−1) + n, T(0) = 0."*
*"Solve using the Master theorem: (i) T(n) = 9T(n/3) + n² (ii) T(n) = 4T(n/2) + n³."*
(Exactly this, in both Spring 2026 and Fall 2025.)

#### Method A: iterative method (also called backward substitution)
1. Write the recurrence.
2. **Substitute it into itself** 2 or 3 times. Write each line.
3. Spot the **pattern after k steps**.
4. Choose k so that you reach the **base case** (n/2ᵏ = 1 gives k = log₂ n; n − k = 0 gives k = n).
5. Put k in and simplify. Write the Θ answer.

#### Method B: Master theorem
For T(n) = a·T(n/b) + f(n), with a ≥ 1 and b > 1:
1. Write a, b and f(n).
2. Compute **n^(log_b a)**. Call it the "watershed".
3. Compare f(n) with it:
   - **Case 1:** f(n) is smaller (by a power of n) → **T(n) = Θ(n^(log_b a))**.
   - **Case 2:** f(n) is the same size → **T(n) = Θ(n^(log_b a) · log n)**.
   - **Case 3:** f(n) is bigger (by a power of n) **and** a·f(n/b) ≤ c·f(n) for some c < 1 (the "regularity" check) → **T(n) = Θ(f(n))**.

**Shortcut when f(n) = n^d:** compare a with b^d. a < b^d → Θ(n^d). a = b^d → Θ(n^d log n). a > b^d → Θ(n^(log_b a)).

**When the Master theorem does NOT apply** (her Quiz 2 tested this): the recurrence subtracts instead of divides (T(n−1), T(n−2)), or a < 1, or f(n) is not polynomially smaller/bigger (for example n² log n against n²). Write "Master theorem does not apply because …" and solve by the iterative method instead.

#### Worked answer (Spring 2026 and Fall 2025 Q2)

**(a)(i) T(n) = T(n/2) + c, T(1) = c**
```
T(n) = T(n/2) + c
     = [T(n/4) + c] + c   = T(n/4) + 2c
     = [T(n/8) + c] + 2c  = T(n/8) + 3c
     ...
     = T(n/2^k) + k·c                    (after k steps)
Base case: n/2^k = 1  ⇒  2^k = n  ⇒  k = log₂ n
T(n) = T(1) + c·log₂ n = c + c·log₂ n
```
**T(n) = Θ(log n)**

**(a)(ii) T(n) = T(n−1) + n, T(0) = 0**
```
T(n) = T(n−1) + n
     = T(n−2) + (n−1) + n
     = T(n−3) + (n−2) + (n−1) + n
     ...
     = T(n−k) + (n−k+1) + ... + (n−1) + n     (after k steps)
Base case: n − k = 0  ⇒  k = n
T(n) = T(0) + 1 + 2 + ... + n = 0 + n(n+1)/2
```
**T(n) = n(n+1)/2 = Θ(n²)**

**(b)(i) T(n) = 9T(n/3) + n²**
a = 9, b = 3, f(n) = n².
n^(log_b a) = n^(log₃ 9) = n².
f(n) = n² is the **same** as n² → **Case 2**.
**T(n) = Θ(n² log n)**

**(b)(ii) T(n) = 4T(n/2) + n³**
a = 4, b = 2, f(n) = n³.
n^(log_b a) = n^(log₂ 4) = n².
f(n) = n³ is **bigger** than n² by a factor n¹ → **Case 3** candidate.
Regularity: a·f(n/b) = 4·(n/2)³ = 4n³/8 = ½·n³ ≤ c·n³ with c = ½ < 1. ✓
**T(n) = Θ(n³)**

#### Ten more answers to recognise instantly (from her Quiz 2 and older quizzes)

| Recurrence | Answer | Why |
|---|---|---|
| T(n) = 2T(n/2) + n | Θ(n log n) | Case 2 (merge sort) |
| T(n) = 2T(n/2) + 1 | Θ(n) | Case 1 |
| T(n) = 3T(n/2) + n | Θ(n^1.585) | Case 1, log₂3 ≈ 1.585 |
| T(n) = 2T(n/2) + n² | Θ(n²) | Case 3 |
| T(n) = 2T(n/4) + √n | Θ(√n log n) | Case 2 |
| T(n) = 6T(n/2) + n³ | Θ(n³) | Case 3 |
| T(n) = T(n−1) + 1 | Θ(n) | Iterative; Master doesn't apply |
| T(n) = T(n−1) + c, T(1)=… | linear, e.g. 3n − 1 | Iterative |
| T(n) = 2T(n−1) + 1 | Θ(2ⁿ) | Iterative (Towers of Hanoi) |
| T(n) = T(n−2) + n² | Θ(n³) | Master doesn't apply (subtraction) |

#### Mistakes that lose marks
- Writing only the answer for the iterative method. The **expansion lines** are the marks.
- Forgetting the **regularity check** in Case 3. It is worth a mark.
- Using the Master theorem on T(n−1). It does not apply. Say so.
- log₃ 9 = 2 and log₂ 4 = 2. Many students write 3. Check: 3² = 9, 2² = 4.
- Forgetting the base case value (T(1) = c adds one more c).

Full notes: [03-recurrences.md](03-recurrences.md).

---

### T4. Quick sort and merge sort

**Marks:** 8 (Spring 2026: quick sort), 8 (Fall 2025: 4 quick sort + 4 merge sort).

#### What they are, in plain words
Both are **divide and conquer** sorting methods: split the problem, solve the parts, join the answers.
- **Merge sort:** cut the array in half again and again until each piece has 1 element, then **merge** pieces back together in sorted order. Splitting is easy; the work is in the merging.
- **Quick sort:** pick one element as the **pivot**. Move everything smaller to its left and everything bigger to its right ("partition"). Now the pivot is in its final place. Do the same to the left part and the right part. The work is in the partition; there is no merge step.

**Analogy for merge sort:** two teachers each have a sorted pile of exam papers. To make one sorted pile, they keep taking the smaller top paper from the two piles.
**Analogy for quick sort:** a class lines up. Pick one student (the pivot). Shorter students go to the left, taller to the right. The pivot is now standing in the right spot forever. Repeat in each group.

#### How the exam asks it
Fall 2025 Q3 (4+4): *"A = [40, 12, 35, 20, 50, 10, 30, 25]. (1) Sort with quick sort taking the **last element as pivot**. Show the array after each partition, the subarray sizes, and the total number of partition operations. (2) Sort with merge sort. Show the divisions and merges, the number of levels of recursion and the total number of merge operations."*
Spring 2026 Q3 (3+3+2): *"A = [15, 3, 42, 7, 28, 11, 36, 19, 5, 24]. Quick sort with the **first element as pivot**: (a) array after each partition (b) subarray sizes (c) number of comparisons in the worst case."*

**Read the pivot rule carefully.** "Last element" and "first element" use different partition methods. Write at the top of your answer which one you used.

#### Method 1: quick sort, LAST element as pivot (Lomuto partition)
```
pivot = last element; i = (start − 1)
for j = start to end − 1:
    if A[j] ≤ pivot:  i = i + 1; swap A[i] and A[j]
swap A[i+1] with the pivot          → the pivot is now at position i+1
```
In words: walk from left to right with j. Every time you find an element **≤ pivot**, move it to the "small" zone at the front (swap it to position i+1). At the end, put the pivot just after the small zone.

#### Method 2: quick sort, FIRST element as pivot (Hoare partition, used in the textbook)
In words: **i** moves right and stops at an element **≥ pivot**. **j** moves left and stops at an element **≤ pivot**. If i is still left of j, swap A[i] and A[j] and continue. When they cross, swap the **pivot with A[j]**.

#### Method 3: merge sort
1. Split the array in half (left half gets the extra element if odd), again and again, until every piece has 1 element.
2. Merge pairs back: compare the front elements of the two pieces, take the smaller, repeat.
3. Facts they ask: an array of n elements needs **n − 1 merge operations**; the number of division levels is **⌈log₂ n⌉**.

#### Worked answer (Fall 2025 Q3)

**(1) Quick sort, last element as pivot (Lomuto).**

First partition in detail (pivot = 25, i starts at −1, positions start at 0):

| j | A[j] | ≤ 25? | Action | Array |
|---|---|---|---|---|
| 0 | 40 | no | — | 40 12 35 20 50 10 30 25 |
| 1 | 12 | yes | i = 0, swap A[0]↔A[1] | 12 40 35 20 50 10 30 25 |
| 2 | 35 | no | — | 12 40 35 20 50 10 30 25 |
| 3 | 20 | yes | i = 1, swap A[1]↔A[3] | 12 20 35 40 50 10 30 25 |
| 4 | 50 | no | — | same |
| 5 | 10 | yes | i = 2, swap A[2]↔A[5] | 12 20 10 40 50 35 30 25 |
| 6 | 30 | no | — | same |
| end | | | swap A[3]↔pivot | **12 20 10 [25] 50 35 30 40** |

All partitions:

| # | Subarray | Pivot | Array after this partition | Left / right sizes |
|---|---|---|---|---|
| 1 | 40 12 35 20 50 10 30 25 | 25 | 12 20 10 **25** 50 35 30 40 | 3 / 4 |
| 2 | 12 20 10 | 10 | **10** 20 12 25 50 35 30 40 | 0 / 2 |
| 3 | 20 12 | 12 | 10 **12** 20 25 50 35 30 40 | 0 / 1 |
| 4 | 50 35 30 40 | 40 | 10 12 20 25 35 30 **40** 50 | 2 / 1 |
| 5 | 35 30 | 30 | 10 12 20 25 **30** 35 40 50 | 0 / 1 |

Sorted: **[10, 12, 20, 25, 30, 35, 40, 50]**. Total partition operations: **5**. (Subarrays of size 0 or 1 need no partition.)

**(2) Merge sort.**
```
Divide:   [40 12 35 20 50 10 30 25]
          [40 12 35 20]        [50 10 30 25]
          [40 12] [35 20]      [50 10] [30 25]
          [40][12] [35][20]    [50][10] [30][25]
Merge:    [12 40] [20 35]      [10 50] [25 30]
          [12 20 35 40]        [10 25 30 50]
          [10 12 20 25 30 35 40 50]
```
Levels of division: **3** (= log₂ 8). Merge operations: **7** (= n − 1).

**Spring 2026 version (first element as pivot, Hoare), short form:**

| # | Pivot | Array after partition | Sizes |
|---|---|---|---|
| 1 | 15 | 11 3 5 7 **15** 28 36 19 42 24 | 4 / 5 |
| 2 | 11 | 7 3 5 **11** 15 … | 3 / 0 |
| 3 | 7 | 5 3 **7** 11 15 … | 2 / 0 |
| 4 | 5 | 3 **5** 7 11 15 … | 1 / 0 |
| 5 | 28 | 3 5 7 11 15 19 24 **28** 42 36 | 2 / 2 |
| 6 | 19 | … **19** 24 28 42 36 | 0 / 1 |
| 7 | 42 | 3 5 7 11 15 19 24 28 36 **42** | 1 / 0 |

First partition in detail: i stops at 42, j stops at 5 → swap. i stops at 28, j stops at 11 → swap. i stops at 28, j stops at 11 again, now crossed → swap pivot 15 with 11.
**(c) Worst case comparisons:** the worst case is a sorted array, where every partition removes only the pivot. Comparisons = (n−1) + (n−2) + … + 1 = n(n−1)/2 = 10 × 9 / 2 = **45**. This is Θ(n²).

#### Facts to write when asked "complexity"
| | Best | Average | Worst |
|---|---|---|---|
| Quick sort | n log n | n log n | **n²** (sorted input with first/last pivot) |
| Merge sort | n log n | n log n | n log n |

#### Mistakes that lose marks
- Using the first-element method when the question says last element (or the reverse).
- Showing only the final sorted array. The marks are for the **array after each partition**.
- Counting partitions on subarrays of size 1 (they are not partitioned).
- Saying merge sort needs n merges. It is **n − 1**.

Full notes: [04-sorting.md §1–2](04-sorting.md).

---

### T5. Growth rates and step counting

**Marks:** 8 (Spring 2026 Q1), 7 (Fall 2025 Q1), about 2–4 (Fall 2024 Q2). Her Quiz 1 too.

#### What it is, in plain words
**Big-O** describes how fast the running time grows when the input gets very big. We ignore constants and small terms: 3n² + 5n + 7 is just **O(n²)**, because when n is a million, the n² part is all that matters.
- **O** (big-O) = upper bound ("at most this fast-growing").
- **Ω** (omega) = lower bound ("at least").
- **Θ** (theta) = tight bound ("exactly this order").

**Analogy:** two shops on the way home. One is 2 km away but every extra item doubles your waiting time; the other is 10 km away but the time per item is fixed. For one item the near shop wins; for 50 items the far shop wins by miles. Growth rate beats starting distance.

#### How the exam asks it
1. *"Arrange in increasing order of growth: log n, n^0.1, (log n)^10, √n, n/log n, n log n, n², 2ⁿ, n!"* (Spring 2026, 2 marks)
2. *"Find the number of times each line runs and the Big-O of the algorithm"* with nested loops (Spring 2026: geometric(n); Fall 2025: ComplexAlgo; 3–4 marks).
3. *"Computer A (10¹⁰ instructions/s) runs bubble sort taking 2n² instructions; computer B (10⁷ instructions/s) runs merge sort taking 50 n lg n. Which sorts 10⁷ numbers faster?"* (Spring 2026, 3 marks)

#### Method 1: the growth ladder (learn it like a times table)
```
1 < log log n < log n < (log n)^k < n^0.1 < √n < n/log n < n < n log n < n log² n
  < n^1.5 < n² < n² log n < n³ < 2ⁿ < 3ⁿ < n! < nⁿ
```
Rules: any power of log is smaller than any power of n (even n^0.1). Any polynomial is smaller than any exponential. n! is bigger than any cⁿ.

#### Method 2: step counting for loops
1. Number each line. Give each a cost c₁, c₂, …
2. For each line, write **how many times it runs**.
3. Add (cost × times). Keep the biggest term. Drop constants.

Patterns to recognise:
| Loop | Times |
|---|---|
| `for i = 1 to n` | n |
| `for i = 1 to n; for j = 1 to n` | n² |
| `for i = 1 to n; for j = 1 to i` | n(n+1)/2 → n² |
| `i = i * 2` (or `i = i / 2`) until n | log₂ n |
| outer `i` doubles, inner runs i times | 1 + 2 + 4 + … < 2n → n |
| outer n times, inner doubling | n log n |

#### Method 3: Computer A vs B
Time = (number of instructions) ÷ (instructions per second). Put n in and compute both.

#### Worked answer (Spring 2026 Q1)

**(a)** log n < (log n)^10 < n^0.1 < √n < n/log n < n log n < n² < 2ⁿ < n!
(Reason for the tricky pair: any power of log n grows slower than any power of n, so (log n)^10 < n^0.1 for large n.)

**(b)** geometric(n): `total = 0; i = 1; while i < n: { for j in range(i): total += 1 }; i = i * 2; return total`

| Line | Cost | Times run |
|---|---|---|
| total = 0, i = 1 | c₁ | 1 |
| while i < n | c₂ | k + 1, where k = ⌈log₂ n⌉ |
| for j in range(i): total += 1 | c₃ | 1 + 2 + 4 + … + 2^(k−1) = 2^k − 1 |
| i = i * 2 | c₄ | k |
| return total | c₅ | 1 |

Since 2^(k−1) < n, the inner total 2^k − 1 < 2n.
T(n) ≤ c₁ + c₂(log n + 1) + c₃·2n + c₄·log n + c₅ → the biggest term is 2n.
**T(n) = O(n)** (in fact Θ(n)). The inner loop work doubles each time, so the last round dominates.

**(c)** n = 10⁷.
- Computer A: 2n² / 10¹⁰ = 2 × 10¹⁴ / 10¹⁰ = **20,000 seconds ≈ 5.6 hours**.
- Computer B: 50 n lg n / 10⁷ = 50 × 10⁷ × 23.25 / 10⁷ ≈ **1,163 seconds ≈ 19.4 minutes**.
- **B is about 17 times faster**, even though its machine is 1000 times slower, because n log n grows much more slowly than n². For large inputs, the algorithm matters more than the hardware.

#### Mistakes that lose marks
- Putting n^0.1 below (log n)^10. Remember: **any** n^ε beats any log power.
- lg 10⁷ is 23.25 (because 2^23.25 ≈ 10⁷), not 7. lg means log base 2.
- Writing only "O(n²)" for step counting. The table of **times per line** carries most of the marks.

Full notes: [02-asymptotic-analysis.md](02-asymptotic-analysis.md).

---

### T6. 0/1 knapsack

**Marks:** 6 (Spring 2026), 6 (Fall 2025). Her Quiz 3 and Home Task 6.

#### What it is, in plain words
You have a bag that can carry weight **W**. There are items, each with a weight and a profit (value). Choose items to **maximise total profit** without going over W. "0/1" means each item is taken **whole (1) or not at all (0)**. You cannot take half an item.

**Analogy:** packing a suitcase with a 20 kg airline limit. Each thing has a weight and an importance. You can't take half a laptop.

Greedy (best profit per kg first) does **not** always work here. That is why we use DP.

#### How the exam asks it
Spring 2026 Q7 (3+2+1): *"A courier van can carry 8 kg. Parcels: weights 3, 4, 2, 5, 1 and profits 4, 5, 3, 7, 2. (a) Build the DP table. (b) What is the maximum profit? (c) Which parcels are selected?"*

#### Method
1. Draw a table: **rows = items 0..n**, **columns = capacity 0..W**. Row 0 and column 0 are all 0.
2. For item i (weight wᵢ, profit pᵢ) and capacity c:
   - If wᵢ > c: the item doesn't fit → **copy the cell above**.
   - Else: **K[i][c] = max( above , pᵢ + K[i−1][c − wᵢ] )** (skip it, or take it and use the best of the remaining capacity from the row above).
3. The **bottom-right cell** is the maximum profit.
4. **Which items?** Start at bottom-right. If the cell ≠ the cell above, item i was **taken**: subtract its weight from c. Move up one row. Repeat.

#### Worked answer (Spring 2026 Q7)

Formula: K[i][c] = K[i−1][c] if wᵢ > c, else max(K[i−1][c], pᵢ + K[i−1][c − wᵢ]).

| Item (w, p) \ c | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 (3, 4) | 0 | 0 | 0 | 4 | 4 | 4 | 4 | 4 | 4 |
| 2 (4, 5) | 0 | 0 | 0 | 4 | 5 | 5 | 5 | 9 | 9 |
| 3 (2, 3) | 0 | 0 | 3 | 4 | 5 | 7 | 8 | 9 | 9 |
| 4 (5, 7) | 0 | 0 | 3 | 4 | 5 | 7 | 8 | 10 | 11 |
| 5 (1, 2) | 0 | 2 | 3 | 5 | 6 | 7 | 9 | 10 | **12** |

Sample cells (show 2–3 of these):
- K[2][7] = max(K[1][7] = 4, 5 + K[1][3] = 5 + 4 = 9) = **9**
- K[4][8] = max(K[3][8] = 9, 7 + K[3][3] = 7 + 4 = 11) = **11**
- K[5][8] = max(K[4][8] = 11, 2 + K[4][7] = 2 + 10 = 12) = **12**

**(b) Maximum profit = 12.**

**(c) Traceback:**
- K[5][8] = 12 ≠ K[4][8] = 11 → **take parcel 5**, c = 8 − 1 = 7.
- K[4][7] = 10 ≠ K[3][7] = 9 → **take parcel 4**, c = 7 − 5 = 2.
- K[3][2] = 3 ≠ K[2][2] = 0 → **take parcel 3**, c = 2 − 2 = 0. Stop.

**Selected parcels: {3, 4, 5}.** Check: weight 2 + 5 + 1 = 8 ≤ 8, profit 3 + 7 + 2 = 12. ✓
Time complexity: **Θ(n·W)**. (Brute force tries all 2ⁿ subsets.)

#### Mistakes that lose marks
- Using the **current** row instead of the row above in pᵢ + K[i−1][c − wᵢ]. That would let you take the same item twice.
- Forgetting the traceback (which items). It has its own marks.
- Not checking the final answer: the chosen weights must add up to ≤ W and the profits to the maximum.

Full notes: [08-dynamic-programming.md §3](08-dynamic-programming.md).

---

### T7. Heap sort (OR hashing)

**Marks:** 7 (Spring 2026), 7 (Fall 2025). It is an **either/or** question. **Learn heap sort well**; read hashing once as a backup.

#### What a heap is, in plain words
A **max-heap** is a complete binary tree (filled level by level, left to right) where **every parent is bigger than or equal to its children**. So the biggest element is always at the top (the root).
It is stored in an array. With positions starting at 1: **children of position i are 2i and 2i + 1; parent of i is ⌊i/2⌋.**

**Analogy:** a company where every manager earns more than the people under them. The CEO earns the most. If the CEO leaves, you promote people until the rule holds again.

**Heap sort** = build a max-heap, then repeatedly move the root (the maximum) to the end of the array and fix the heap on the remaining part.

#### How the exam asks it
Spring 2026 Q4 (3+2+2): *"Patients' severity scores [55, 30, 80, 20, 45, 70, 15]. (a) Build a max-heap. (b) Use heap sort to rank them in descending order. (c) Explain how heap sort follows divide and conquer, and give its time complexity."*

#### Method
**Build max-heap:** for i = ⌊n/2⌋ down to 1, "heapify" position i: compare it with its children; if a child is bigger, swap with the **bigger child**, then keep checking down from the new position.
**Sort:** repeat n − 1 times: swap the root with the last element of the heap, shrink the heap by one, heapify the root.

#### Worked answer (Spring 2026 Q4)

**(a) Build max-heap.** n = 7, so heapify i = 3, 2, 1.
```
Start:                                    55 30 80 20 45 70 15
i = 3 (80; children 70, 15): no change    55 30 80 20 45 70 15
i = 2 (30; children 20, 45): swap 30↔45   55 45 80 20 30 70 15
i = 1 (55; children 45, 80): swap 55↔80   80 45 55 20 30 70 15
      55 is now at i = 3 (children 70, 15): swap 55↔70
                                          80 45 70 20 30 55 15
```
```
            80
          /    \
        45      70
       /  \    /  \
      20  30  55   15
```
**Max-heap = [80, 45, 70, 20, 30, 55, 15]**

**(b) Heap sort** (swap root with last, shrink, heapify):
```
swap 80↔15, heapify → 70 45 55 20 30 15 | 80
swap 70↔15, heapify → 55 45 15 20 30 | 70 80
swap 55↔30, heapify → 45 30 15 20 | 55 70 80
swap 45↔20, heapify → 30 20 15 | 45 55 70 80
swap 30↔15, heapify → 20 15 | 30 45 55 70 80
swap 20↔15          → 15 | 20 30 45 55 70 80
```
Descending order (the order the maximums came out): **80, 70, 55, 45, 30, 20, 15**.

**(c) Divide and conquer + complexity.** Each step divides the array into a heap part and a sorted part. It solves one element (the maximum goes to its final place) and reduces the problem to sorting a heap of size n − 1. Heapify itself fixes the problem recursively in one smaller sub-heap. (The textbook also calls this "transform and conquer".)
Building the heap costs O(n). Each of the n − 1 removals costs O(log n) (the height of the tree). Total **T(n) = O(n) + O(n log n) = O(n log n)** in best, average and worst case.

#### Hashing (the OR option), in 5 lines
- **h(k) = k mod m** gives the slot (m = table size, 7 in both papers).
- **Chaining:** each slot holds a list; colliding keys are added to the list.
- **Linear probing:** if slot h is full, try h+1, h+2, … (wrap around with mod m).
- **Double hashing:** try (h(k) + i·h′(k)) mod m for i = 0, 1, 2, … with **h′(k) = 5 − (k mod 5)** in both papers.
- Spring 2026 keys 23, 41, 14, 66, 29, 7, 52 in m = 7: chaining 0: 14→7, 1: 29, 2: 23, 3: 66→52, 6: 41. Linear probing [14, 29, 23, 66, 7, 52, 41]. Double hashing [14, 29, 23, 66, 52, 7, 41].
Show **each probe** you try. Full worked steps: [05-hashing.md](05-hashing.md).

#### Mistakes that lose marks
- Starting heapify from position 1 instead of from ⌊n/2⌋ **down** to 1.
- Swapping with the smaller child. Always the **bigger** child.
- Stopping after one swap. After a swap, keep checking the node's **new** children.
- Forgetting the tree drawing. Draw it once; it helps the examiner.

Full notes: [04-sorting.md §3](04-sorting.md).

---

### T8. Maximum flow

**Marks:** not in the three past finals, but your teacher gave **three lectures, an assignment and Quiz 4** on it. If she sets your paper, expect a full question (about 7–10 marks).

#### What it is, in plain words
A network of one-way pipes. Each pipe has a **capacity** (the most water it can carry). Water enters at the **source s** and leaves at the **sink t**. Question: what is the **most water per second** that can go from s to t?
Rules: a pipe never carries more than its capacity, and at every middle junction **water in = water out**.

**Analogy:** roads from Islamabad to Lahore with a limit on cars per hour on each road. What is the most cars per hour that can reach Lahore?

#### How the exam asks it
Her Quiz 4: *"Find the maximum flow from S to T using Ford–Fulkerson (shortest augmenting paths). Show each augmenting path, its bottleneck and the residual graph. Find the minimum cut and verify max-flow = min-cut."* Also: *"Compare Ford–Fulkerson, Edmonds–Karp and Dinic."*

#### Method (Ford–Fulkerson)
1. Start with flow 0 everywhere.
2. Find a path from s to t where **every pipe still has spare capacity** (an **augmenting path**). Edmonds–Karp chooses the shortest such path (fewest edges, found by BFS).
3. The **bottleneck** = the smallest spare capacity on that path. Push that much flow along the path.
4. Update the **residual graph**: forward spare capacity goes down by the bottleneck; add a **backward edge** of the same amount (so flow can be "undone" later).
5. Repeat until **no path** from s to t has spare capacity.
6. Max flow = the sum of all bottlenecks.
7. **Min cut:** the set S = all nodes you can still reach from s in the final residual graph. The cut capacity = the sum of capacities of original edges going from S to the rest. It must equal the max flow (**max-flow min-cut theorem**).

#### Worked answer (her Lecture 26-C 7-node example)
Source 1, sink 7. Edges: 1→2 (7), 1→3 (10), 2→3 (1), 2→4 (3), 2→5 (5), 3→4 (2), 3→6 (7), 4→5 (3), 4→6 (2), 5→6 (2), 5→7 (10), 6→7 (4).

Upper bound first: capacity out of 1 = 17, into 7 = 14, so the flow is at most 14.

| Iteration | Augmenting path | Bottleneck | Total flow | Pipes now full |
|---|---|---|---|---|
| 1 | 1→2→5→7 | min(7, 5, 10) = 5 | 5 | 2→5 |
| 2 | 1→3→6→7 | min(10, 7, 4) = 4 | 9 | 6→7 |
| 3 | 1→2→4→5→7 | min(2, 3, 3, 5) = 2 | 11 | 1→2 |
| 4 | 1→3→4→5→7 | min(6, 2, 1, 3) = 1 | 12 | 4→5 |

**Why it stops:** 6→7 is full, so any new path must enter 7 through node 5. Both pipes into 5 (2→5 and 4→5) are full. No augmenting path is left.
**Maximum flow = 12.**

**Min cut:** nodes reachable from 1 in the final residual graph: S = {1, 2, 3, 4, 6}, T = {5, 7}. Cut edges: 2→5 (5) + 4→5 (3) + 6→7 (4) = **12 = max flow** ✓.

**Complexity (her table, learn it):** Ford–Fulkerson O(E·|f*|) (depends on the answer size); Edmonds–Karp (BFS shortest path) O(V·E²); Dinic (level graph + blocking flow) O(V²·E).

#### Mistakes that lose marks
- Forgetting the backward edges in the residual graph. Some answers need them.
- Stopping too early. Check that **no** path with spare capacity is left, and say why.
- Counting the backward edges in the cut. Only **original edges going from S to T** count.

Full notes, her 4-node example (answer 14), her Home Task 10 (answer 15) and Quiz 4 (answer 18): [09-graphs.md §9](09-graphs.md), [quizzes-this-term-solved.md](quizzes-this-term-solved.md).

---

### T9. BFS and DFS

**Marks:** 10 (Fall 2024). Her Quiz 3.

#### What they are, in plain words
Two ways to visit every node of a graph.
- **BFS (breadth-first search):** visit all neighbours first, then their neighbours. Uses a **queue** (first in, first out). Gives the shortest path in edges.
- **DFS (depth-first search):** go as deep as possible along one path, then come back and try the next. Uses a **stack** (or recursion).

**Analogy:** BFS is news spreading: you tell all your friends, then they tell all their friends. DFS is exploring a maze: follow one corridor to the end, then come back to the last turn.

#### How the exam asks it
Her Quiz 3: *"Edges A–B, B–C, A–D, A–E, B–E, C–E, D–E, E–F. Visit neighbours in alphabetical order. Give the BFS and DFS order starting from A."* Also: adjacency matrix vs list, what a connected component is, why topological sort needs a DAG.

#### Method
**BFS:** put s in the queue and mark it. Repeat: take the front node out, add each **unvisited** neighbour (alphabetical) to the back and mark it.
**DFS:** visit s. Go to its first unvisited neighbour (alphabetical) and do the same from there. When a node has no unvisited neighbours, go back one step.

#### Worked answer (her Quiz 3 graph)
Neighbour lists: A: B, D, E · B: A, C, E · C: B, E · D: A, E · E: A, B, C, D, F · F: E

**BFS from A:**
| Take out | Add to queue | Queue after | Visited |
|---|---|---|---|
| — | A | A | A |
| A | B, D, E | B D E | A B D E |
| B | C | D E C | A B D E C |
| D | — | E C | |
| E | F | C F | A B D E C F |
| C | — | F | |
| F | — | empty | |

**BFS order: A, B, D, E, C, F**

**DFS from A:** A → B (first neighbour of A) → C (first unvisited of B) → E (first unvisited of C) → D (first unvisited of E) → back to E → F.
**DFS order: A, B, C, E, D, F**

Both run in **O(V + E)** with adjacency lists.

#### Mistakes that lose marks
- Not following alphabetical order when the question says so.
- Adding a node to the queue twice. Mark it as visited **when you add it**.
- Not showing the queue/stack contents.

Full notes (topological sort, SCC too): [09-graphs.md §3–6](09-graphs.md).

---

### T10. Matrix chain multiplication (MCM)

**Marks:** 10 (Fall 2024).

#### What it is, in plain words
Multiplying a (p × q) matrix by a (q × r) matrix costs **p·q·r** scalar multiplications. For a chain A1·A2·A3·A4 the answer is the same whatever brackets you use, but the **cost changes a lot**. MCM finds the bracketing with the **fewest multiplications**.

**Analogy:** adding 1 + 2 + 3 gives 6 either way, but for matrices the order of work changes how many steps you need, like choosing which errands to combine on a trip.

#### How the exam asks it
Fall 2024 Q4: *"A1 = 10×20, A2 = 20×30, A3 = 30×40, A4 = 40×50. Find the minimum number of multiplications and the optimal parenthesisation. Show the m and s tables."*

#### Method
1. Write the dimension list p = ⟨p0, p1, …, pn⟩. Here p = ⟨10, 20, 30, 40, 50⟩.
2. m[i][i] = 0.
3. Fill by chain length 2, then 3, … :
   **m[i][j] = min over k (i ≤ k < j) of m[i][k] + m[k+1][j] + p(i−1)·p(k)·p(j)**; s[i][j] = the best k.
4. Answer = m[1][n]. Read the brackets from s.

#### Worked answer (Fall 2024 Q4)
Length 2:
- m[1][2] = 10·20·30 = **6000**; m[2][3] = 20·30·40 = **24000**; m[3][4] = 30·40·50 = **60000**.

Length 3:
- m[1][3] = min(k=1: 0 + 24000 + 10·20·40 = 32000; k=2: 6000 + 0 + 10·30·40 = **18000**) = 18000, s = 2.
- m[2][4] = min(k=2: 0 + 60000 + 20·30·50 = 90000; k=3: 24000 + 0 + 20·40·50 = **64000**) = 64000, s = 3.

Length 4:
- m[1][4] = min(k=1: 0 + 64000 + 10·20·50 = 74000; k=2: 6000 + 60000 + 10·30·50 = 81000; k=3: 18000 + 0 + 10·40·50 = **38000**) = 38000, s = 3.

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

s[1][4] = 3 → (A1A2A3)(A4); s[1][3] = 2 → ((A1A2)A3); s[1][2] = 1.
**Minimum = 38000 multiplications, order (((A1·A2)·A3)·A4).** Time Θ(n³).

#### Mistakes that lose marks
- Using p(k−1) or p(i) in the product. It is **p(i−1) · p(k) · p(j)**.
- Forgetting the s table. The brackets come from it.

Full notes: [08-dynamic-programming.md §4](08-dynamic-programming.md).

---

### T11. Loop invariants

**Marks:** 6 (Fall 2024 Q1). Her Quiz 1; also asked in the midterm.

#### What it is, in plain words
A **loop invariant** is a sentence that is **true before every iteration** of a loop. We use it to **prove the algorithm is correct**.

**Analogy:** climbing stairs counting "steps done = floors × 20". If it is true at the start, and each step keeps it true, then it is true at the top too.

#### Method (3 parts; write the three headings)
1. **Initialization:** it is true before the first iteration.
2. **Maintenance:** if it is true before an iteration, it is still true before the next.
3. **Termination:** when the loop ends, the invariant gives the answer we want.

(Her lecture format uses five points: Initialization, Invariance, Progress, Boundedness, Exit. They are the same idea with the variant split out. If her paper uses those words, use them.)

#### Worked answer (Fall 2024 Q1): Sum(n): sum = 0; for i = 1 to n: sum = sum + i; return sum
**Invariant:** at the start of the iteration with value i, **sum = 1 + 2 + … + (i − 1) = (i − 1)·i / 2**.
- **Initialization:** i = 1. sum = 0 = (0·1)/2 ✓.
- **Maintenance:** suppose sum = (i − 1)i/2 at the start. The loop adds i: sum = (i − 1)i/2 + i = i(i + 1)/2, which is the invariant for i + 1 ✓.
- **Termination:** the loop stops when i = n + 1. Then sum = n(n + 1)/2, the sum of 1..n. So the algorithm is correct ✓.
Running time: Θ(n).

Full notes: [01-correctness-loop-invariants.md](01-correctness-loop-invariants.md).

---

### T12. Activity selection and union-find

**Marks:** not in past finals, but in her lecture and her **Quiz 4**.

#### Activity selection, in plain words
Many activities each have a start and finish time. One room. Choose the **most activities** that don't overlap.
**Greedy rule that works:** sort by **finish time**; take the first; then always take the next activity that starts at or after the last chosen one finishes.
**Analogy:** to watch the most shows in one day, always pick the show that ends earliest, so you have the most time left.

**Worked answer (her lecture example):** A(0,10) B(1,2) C(2,5) D(5,8) E(8,11) F(11,14) G(4,6).
Sorted by finish: B(2), C(5), G(6), D(8), A(10), E(11), F(14).
Take B. C starts at 2 ≥ 2 → take. G starts 4 < 5 → skip. D starts 5 ≥ 5 → take. A starts 0 → skip. E starts 8 ≥ 8 → take. F starts 11 ≥ 11 → take.
**Answer {B, C, D, E, F}, 5 activities.**
Other rules (earliest start, shortest duration, fewest conflicts) can fail. Her Quiz 4 asked you to show this with a counter-example.

#### Union-find, in plain words
Keeps track of which items are in the same group. **Find(x)** returns the group's leader (root). **Union(x, y)** joins two groups. Tricks: **union by rank** (attach the shorter tree under the taller) and **path compression** (on Find, point every node on the path straight at the root). Used in **Kruskal's MST**: add the cheapest edge if Find(u) ≠ Find(v).
Her full 8-element trace and Kruskal example: [quizzes-this-term-solved.md Quiz 4](quizzes-this-term-solved.md) and [07-greedy.md §4](07-greedy.md).

---

### T13. Floyd and Warshall

**Marks:** not in past finals. Her Lecture 24 and Home Task 8.

- **Warshall** finds **which nodes can reach which** (transitive closure). Matrix of 0/1. For k = 1..n: **R[i][j] = R[i][j] OR (R[i][k] AND R[k][j])**.
- **Floyd** finds the **shortest distance between every pair**. For k = 1..n: **D[i][j] = min(D[i][j], D[i][k] + D[k][j])**.
- In words: for each node k in turn, ask "is going **through k** better?"
- Show one matrix per k (D⁰, D¹, … Dⁿ). Time **Θ(n³)**.
- **Analogy:** for every pair of cities, check if a stop-over in city k makes the trip shorter.

Practice question with answer: [§6, P13](#p13-floyd). Full notes: [09-graphs.md §7–8](09-graphs.md).

---

### T14. Edit distance

**Marks:** not in past finals. Her Lecture 25 and Home Task 9.

- The **minimum number of insert, delete and replace operations** to turn one word into another. Used in spell checkers.
- Table like LCS. Row 0 = 0, 1, 2, …; column 0 = 0, 1, 2, ….
- **D[i][j] = min( D[i−1][j] + 1 (delete), D[i][j−1] + 1 (insert), D[i−1][j−1] + (0 if letters equal else 1) (replace) )**.
- Answer = bottom-right cell. Time **Θ(m·n)**.
- Example: KITTEN → SITTING = **3** (K→S, E→I, insert G).

Full notes with traceback: [08-dynamic-programming.md §6](08-dynamic-programming.md).

---

### T15. P, NP and NP-complete

**Marks:** definitions only (2–4 marks if it comes). Her Lecture 29.

- **P:** problems solvable in polynomial time (like O(n²)). Example: sorting, shortest path.
- **NP:** problems whose answer can be **checked** in polynomial time. Example: given a route, check it visits every city.
- **NP-hard:** at least as hard as every NP problem.
- **NP-complete:** in NP **and** NP-hard. Examples: SAT (the first one, Cook–Levin), 3-SAT, travelling salesman (decision), vertex cover, subset sum, 0/1 knapsack (decision).
- **To prove X is NP-complete:** show X is in NP, then reduce a known NP-complete problem to X in polynomial time.
- **Undecidable:** no algorithm can solve it at all. Example: the halting problem.
- P ⊆ NP. Whether P = NP is unknown.

Full notes, including her tables: [10-np-completeness.md](10-np-completeness.md).

---

## 3. Definitions and short questions

Learn these model answers. Each is 2–3 lines, which is what a 1–2 mark short question needs.

1. **Algorithm:** a finite sequence of clear steps that takes an input and produces the correct output for every valid input, and always stops.
2. **Properties of an algorithm:** input, output, definiteness (each step is clear), finiteness (it stops), correctness, generality, effectiveness.
3. **Time complexity:** how the number of basic steps grows as the input size n grows, written with O, Ω or Θ.
4. **Big-O:** f(n) = O(g(n)) if there are constants c > 0 and n₀ such that f(n) ≤ c·g(n) for all n ≥ n₀ (upper bound).
5. **Big-Omega:** f(n) = Ω(g(n)) if f(n) ≥ c·g(n) for all n ≥ n₀ (lower bound).
6. **Big-Theta:** f(n) = Θ(g(n)) if c₁·g(n) ≤ f(n) ≤ c₂·g(n) for all n ≥ n₀ (tight bound).
7. **Best, worst, average case:** the running time on the easiest input, the hardest input, and the expected time over all inputs of size n. Example: insertion sort is n (best, sorted) and n² (worst, reverse sorted).
8. **Input size:** the measure of how big an instance is (number of elements, or number of vertices and edges). Running time is written as a function of it.
9. **Basic operation:** the most important operation in the innermost loop (for example, a comparison in sorting). We count how many times it runs.
10. **Recurrence relation:** an equation that gives T(n) in terms of T on smaller inputs, used for recursive algorithms.
11. **Divide and conquer:** split the problem into independent smaller subproblems, solve them recursively, combine the answers. Examples: merge sort, quick sort, binary search.
12. **Dynamic programming:** solve each overlapping subproblem once, store the answer in a table, and build the full answer from it. Examples: LCS, knapsack, MCM.
13. **Optimal substructure:** the optimal answer to the problem contains optimal answers to its subproblems.
14. **Overlapping subproblems:** the same smaller subproblems are needed again and again (so storing them saves time).
15. **Greedy algorithm:** builds the answer step by step, each time taking the choice that looks best right now, never going back. Examples: Huffman, activity selection, Kruskal.
16. **DP vs greedy:** DP tries all choices and keeps the best (always optimal if the structure fits). Greedy takes one choice per step (faster, but only correct for some problems). 0/1 knapsack needs DP; fractional knapsack works with greedy.
17. **DP vs divide and conquer:** both split into subproblems. In D&C the subproblems are independent; in DP they overlap, so DP stores their answers.
18. **Brute force:** try every possible solution. Simple but slow (2ⁿ subsets for knapsack, n! orders for TSP).
19. **Stable sort:** keeps equal elements in their original order. Merge sort and insertion sort are stable; quick sort and heap sort are not.
20. **In-place sort:** uses only O(1) extra memory (heap sort, quick sort apart from the stack). Merge sort needs O(n) extra.
21. **Lower bound for comparison sorting:** any sort that only compares elements needs Ω(n log n) comparisons in the worst case (a decision tree with n! leaves has height log₂ n! = Θ(n log n)).
22. **Collision (hashing):** two different keys get the same slot. Fixed by chaining or open addressing (linear probing, double hashing). **Load factor** α = n/m.
23. **Prefix code:** no codeword is the start of another, so the bit string can be decoded without separators. Huffman codes are prefix codes.
24. **Loop invariant:** a condition that is true before every iteration of a loop, used to prove correctness (initialization, maintenance, termination).
25. **Partial vs total correctness:** partial = if the algorithm stops, the answer is right. Total = partial correctness + it always stops.
26. **Graph representations:** adjacency matrix (V×V, O(V²) space, good for dense graphs) and adjacency list (O(V + E) space, good for sparse graphs).
27. **Topological sort:** an order of the vertices of a directed acyclic graph (DAG) where every edge goes from earlier to later. Not possible if there is a cycle.
28. **Flow network rules:** capacity constraint (0 ≤ flow ≤ capacity) and flow conservation (in = out at every node except s and t).
29. **Augmenting path / residual graph:** a path from s to t with spare capacity on every edge; the residual graph shows spare capacity forward and the flow that can be undone backward.
30. **Max-flow min-cut theorem:** the maximum flow from s to t equals the smallest total capacity of edges that, if removed, disconnect s from t.

---

## 4. Study plan

The final date is not out yet. The plan is in "days"; squeeze or stretch it to the days you have. One day here is about 5–6 hours of real study.

### If you have only 2 hours (do this first, in this order)
These six topics alone were worth about **35 of 50 marks** in each recent paper.

| Time | Do | Why |
|---|---|---|
| 0:00–0:25 | **Huffman**: read T1, then do the Spring 2026 question yourself without looking. | 8–10 marks, every paper |
| 0:25–0:50 | **LCS**: read T2, then do DYNAMIC / DIAGRAM yourself. | 7–10 marks, every paper |
| 0:50–1:10 | **Knapsack**: read T6, do the Spring 2026 table yourself. | 6 marks |
| 1:10–1:30 | **The 4 recurrences**: copy the four worked answers in T3 twice from memory. | 6 marks, same questions every time |
| 1:30–1:50 | **Quick sort, last element pivot**: do the Fall 2025 trace yourself. | 4–8 marks |
| 1:50–2:00 | **Growth ladder**: write it out from memory 3 times. | 2–3 marks |

### Full plan by day

| Day | Topics | What to do | Marks covered |
|---|---|---|---|
| **1** | Huffman, LCS, knapsack | Read T1, T2, T6. Do all past-paper versions (3 Huffman, 3 LCS, 2 knapsack) by hand. Then practice P1–P2, P3–P4, P11–P12 in §6. | ~21 |
| **2** | Recurrences, growth, step counting | Read T3, T5. Learn the 4 exam recurrences and the 10-row table. Do P5–P6, P9–P10. | ~14 |
| **3** | Quick sort, merge sort, heap sort (+ hashing once) | Read T4, T7. Do both quick sort methods on the past arrays, then P7–P8, P14–P15. | ~15 |
| **4** | Teacher's topics: max flow, BFS/DFS, activity selection, union-find | Read T8, T9, T12. Do her Quiz 3 and Quiz 4 ([solved here](quizzes-this-term-solved.md)), then P16–P18. | backup 10–20 |
| **5** | MCM, loop invariants, Floyd/Warshall, edit distance, definitions | Read T10, T11, T13, T14, T15 and §3. Do P13, P19, P20. | backup |
| **6** | Full mock | Do the Spring 2026 paper in 3 hours, closed book ([questions and answers](past-papers-solved.md)). Mark it. Re-do every question you lost marks on. Read §5 at night. |

**Every day:** start with 10 minutes re-doing yesterday's hardest question from memory. Studying something once is not enough; doing it again the next day is what makes it stick.

**If you have 3 days:** Day 1 = days 1 + 2 above. Day 2 = day 3 + max flow. Day 3 = mock paper + definitions + §5.

### Going for 50 out of 50

DAA is **theory only**: there is no lab exam and no lab marks in this course. So full marks here means full marks in the theory final. The plan above gets you most of the paper; these 8 extra steps turn 40 into 50.

1. **Cover all 15 topics, not just the top 7.** A paper with one surprise question (max flow, BFS, MCM) costs 6–10 marks if you skipped it. After Day 3, every topic in §2 should be one you have solved by hand at least once.
2. **Solve every past question twice.** All three past finals, her four quizzes and §6. The second time, do it closed book and time yourself (3.5 minutes per mark).
3. **Check every answer before you move on.** Each topic has a quick check: Huffman total bits = Σ(f × length); knapsack weights ≤ W; LCS string really appears in both words; sorted array really sorted; max flow = min cut; MCM brackets match the s table.
4. **Never leave a "why" or "complexity" part blank.** These are the marks most students drop. The model answers in §2 and §3 are short enough to learn word for word.
5. **Write the method name and formula at the top of each answer** (for example, "Lomuto partition, last element as pivot" or "c[i][j] = c[i−1][j−1] + 1 if match"). If you make one arithmetic slip, the examiner can see your method was right.
6. **Learn the "does not apply" cases.** Master theorem on T(n−1), greedy on 0/1 knapsack, topological sort on a graph with a cycle. Her quizzes tested these, and they separate full marks from nearly full.
7. **Practise the tricky versions.** Teachers add one tricky question to find the toppers. Section [7](#7-easy-medium-and-tricky-questions) has an easy, medium and tricky question for each main topic, with the trap explained.
8. **Use the last 15 minutes to re-check tables.** One wrong cell early in a DP table spreads to every cell after it.

### In the exam hall
1. Read the whole paper (5 minutes). Mark the questions you know.
2. Start with Huffman, LCS and knapsack if they are there. They are the safest marks.
3. Spend about 3.5 minutes per mark. Leave a gap and move on if you are stuck.
4. In the last 15 minutes, fill in every "why" and "complexity" part you skipped. They are quick marks.

---

## 5. Last-night revision page

Read this the night before and again in the morning.

**Huffman:** sort → join the two smallest (smaller on the left) → put the sum back in order → repeat n − 1 times → left 0, right 1 → avg = Σ(f × length) / Σf. Greedy because it always merges the two least frequent and never undoes a merge. O(n log n).

**LCS:** table with a 0 row and 0 column. Match → diagonal + 1. No match → max(up, left). Answer = bottom-right. Trace back on matches, read backwards. Why DP: optimal substructure + overlapping subproblems; brute force 2ᵐ, DP O(mn).

**Knapsack 0/1:** K[i][c] = above if wᵢ > c, else max(above, pᵢ + K[i−1][c − wᵢ]). Item taken if cell ≠ cell above → c = c − wᵢ. Θ(nW). Check weights ≤ W.

**4 exam recurrences:** T(n/2) + c → Θ(log n). T(n−1) + n → n(n+1)/2 = Θ(n²). 9T(n/3) + n² → case 2 → Θ(n² log n). 4T(n/2) + n³ → case 3 (+ regularity ½n³) → Θ(n³).

**Master:** compare f(n) with n^(log_b a). Smaller → n^(log_b a). Equal → n^(log_b a)·log n. Bigger + regularity → f(n). Doesn't apply to T(n−1).

**Growth ladder:** 1 < log n < (log n)^k < n^0.1 < √n < n/log n < n < n log n < n² < n² log n < n³ < 2ⁿ < 3ⁿ < n! < nⁿ.

**Loops:** halving/doubling → log n. Nested 1..n, 1..i → n(n+1)/2. Outer doubles + inner i times → < 2n.

**Quick sort, last pivot (Lomuto):** j walks left to right; if A[j] ≤ pivot, i++ and swap; at the end swap pivot into i + 1.
**Quick sort, first pivot (Hoare):** i stops at ≥ pivot, j stops at ≤ pivot, swap if not crossed; when crossed, swap pivot with A[j].
Worst case comparisons n(n−1)/2 (sorted input). Best/avg n log n.

**Merge sort:** n − 1 merges; ⌈log₂ n⌉ levels; always n log n; stable; O(n) extra space.

**Heap sort:** build from ⌊n/2⌋ down to 1, swap with the bigger child, keep going down. Then swap root with last, shrink, heapify. Children 2i, 2i + 1. O(n) build + O(n log n) sort.

**Hashing:** h = k mod m. Linear: h + 1, h + 2, …. Double: h + i·h′, h′ = 5 − (k mod 5).

**MCM:** m[i][j] = min m[i][k] + m[k+1][j] + p(i−1)p(k)p(j). Keep s. Θ(n³).

**Max flow:** find a path with spare capacity → push the bottleneck → update residual (+ backward edges) → repeat. Min cut = nodes reachable from s at the end; cut capacity = max flow. FF O(E·f*), EK O(VE²), Dinic O(V²E).

**BFS** queue, **DFS** stack, both O(V + E). Mark when added.

**Activity selection:** sort by finish time, take whatever starts after the last finish.

**Floyd:** D[i][j] = min(D[i][j], D[i][k] + D[k][j]). **Warshall:** R[i][j] = R[i][j] OR (R[i][k] AND R[k][j]). Θ(n³).

**Edit distance:** min(up + 1, left + 1, diagonal + (0 or 1)). Θ(mn).

**Loop invariant:** Initialization, Maintenance, Termination.

**P / NP:** P = solvable fast. NP = checkable fast. NP-complete = in NP and NP-hard. SAT was first. Halting problem = undecidable.

**Exam habits:** formula first, full table, steps, box the answer, write the complexity, never skip a "why".

---

## 6. Practice questions with answers

Do each one on paper **before** looking at the answer. All answers were checked by script.

### Huffman
**P1.** Frequencies A 3, B 5, C 6, D 8, E 10, F 18. Build the tree, give the codes and the average bits per character.
**P2.** Why is Huffman greedy, and why is the result a prefix code?

### LCS
**P3.** X = STONE, Y = LONGEST. Find the LCS length and string.
**P4.** X = ABAZDC, Y = BACBAD. Find the LCS length and string.

### Recurrences
**P5.** Solve by iteration: T(n) = 2T(n/2) + n, T(1) = 1.
**P6.** Solve by the Master theorem: (a) 8T(n/2) + n² (b) 2T(n/2) + n log n (c) 3T(n/4) + n.

### Sorting
**P7.** Quick sort A = [30, 10, 50, 20, 60, 40], last element as pivot. Show each partition.
**P8.** Quick sort A = [27, 12, 35, 8, 40, 19], first element as pivot. Show each partition.

### Growth and step counting
**P9.** Order: n³, 2ⁿ, log n, n log n, √n, n!, 100, n² log n.
**P10.** How many times does `x = x + 1` run? `for i = 1 to n: for j = i to n: x = x + 1`. Give Big-O.

### Knapsack
**P11.** W = 7. Items (weight, value): (1, 1), (3, 4), (4, 5), (5, 7). Max value and items.
**P12.** W = 6. Items (2, 6), (2, 10), (3, 12). Max value and items.

### Floyd
<a id="p13-floyd"></a>
**P13.** 4 nodes (1–4). Edges: 1→2 (3), 1→4 (7), 2→1 (8), 2→3 (2), 3→1 (5), 3→4 (1), 4→1 (2). Find all shortest distances.

### Heap sort and hashing
**P14.** Build a max-heap from [4, 10, 3, 5, 1] and sort it.
**P15.** m = 7, keys 10, 22, 31, 4, 15, 28 in order. Insert with (a) linear probing (b) double hashing h′(k) = 5 − (k mod 5).

### Max flow, BFS/DFS
**P16.** Edges S→A 8, S→B 6, A→B 3, A→C 5, B→C 2, B→T 6, C→T 7. Find the max flow and a min cut.
**P17.** Undirected edges A–B, A–C, B–D, C–D, C–E, D–F, E–F, alphabetical order. BFS and DFS from A.
**P18.** Merge sort [38, 27, 43, 3, 9, 82, 10]. How many merges?

### MCM and edit distance
**P19.** Dimensions p = ⟨5, 10, 3, 12, 5⟩ (four matrices). Minimum cost and order.
**P20.** Edit distance SUNDAY → SATURDAY.

---

### Answers

**P1.** Merges: 3+5 = 8; 6+8 = 14; 8+10 = 18; 14+18 = 32 (C-D node with F:18); 18+32 = 50.
One valid set of codes: A 000, B 001, E 01, C 100, D 101, F 11.
Total bits = 3·3 + 5·3 + 10·2 + 6·3 + 8·3 + 18·2 = **122**; average = 122 / 50 = **2.44 bits**. (With a different tie choice the codes change, but the total is always 122.)

**P2.** Greedy: at each step it merges the two least frequent nodes, the locally best choice, and never changes it; this is proven optimal. Prefix code: every character is a leaf of the tree, so no code lies on the path to another character, so no code is the start of another.

**P3.** Length **3**, LCS **"ONE"**. Last row of the table (E against L O N G E S T): 0 0 1 2 2 3 3 3.

**P4.** Length **4**, LCS **"ABAD"**.

**P5.** T(n) = 2T(n/2) + n = 4T(n/4) + 2n = 8T(n/8) + 3n = … = 2ᵏT(n/2ᵏ) + k·n. Put 2ᵏ = n, k = log₂ n: T(n) = n·T(1) + n log₂ n = n + n log n = **Θ(n log n)**.

**P6.** (a) a = 8, b = 2, n^(log₂8) = n³ > n² → case 1 → **Θ(n³)**. (b) n^(log₂2) = n; f = n log n is bigger only by log n, not by a power of n → the basic Master theorem **does not apply** (the extended case 2 gives Θ(n log² n)). (c) n^(log₄3) ≈ n^0.79 < n → case 3; regularity 3(n/4) = ¾n ✓ → **Θ(n)**.

**P7.** Pivot 40 → [30 10 20 **40** 60 50] (sizes 3 / 2). Pivot 20 → [10 **20** 30 40 60 50] (1 / 1). Pivot 50 → [10 20 30 40 **50** 60] (0 / 1). 3 partitions.

**P8.** Pivot 27: i stops at 35, j at 19 → swap → 27 12 19 8 40 35; i stops at 40, j at 8, crossed → swap 27 with 8 → [8 12 19 **27** 40 35] (3 / 2). Pivot 8 → [**8** 12 19] (0 / 2). Pivot 12 → [**12** 19] (0 / 1). Pivot 40 → [35 **40**] (1 / 0). Sorted [8 12 19 27 35 40].

**P9.** 100 < log n < √n < n log n < n² log n < n³ < 2ⁿ < n!

**P10.** For i, the inner loop runs n − i + 1 times. Total = n + (n − 1) + … + 1 = **n(n+1)/2** → **O(n²)**. (n = 5 gives 15.)

**P11.** Last row: 0 1 1 4 5 7 8 9. Max value **9**, items **2 and 3** (weights 3 + 4 = 7, values 4 + 5).

**P12.** Max value **22**, items **2 and 3** (weights 2 + 3 = 5, values 10 + 12).

**P13.** Final distance matrix (row = from, column = to):

| | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| 1 | 0 | 3 | 5 | 6 |
| 2 | 5 | 0 | 2 | 3 |
| 3 | 3 | 6 | 0 | 1 |
| 4 | 2 | 5 | 7 | 0 |

**P14.** Build: i = 2 (10; children 5, 1) no change; i = 1 (4; children 10, 3) swap 4↔10, then 4 vs children 5, 1 → swap 4↔5. Heap **[10, 5, 3, 4, 1]**. Sorted **[1, 3, 4, 5, 10]**.

**P15.** h = k mod 7: 10→3, 22→1, 31→3, 4→4, 15→1, 28→0.
(a) Linear probing: slot 0: 28, 1: 22, 2: 15, 3: 10, 4: 31, 5: 4, 6: empty.
(b) Double hashing: 31 collides at 3, h′ = 5 − 1 = 4 → slot 0. 15 collides at 1, h′ = 5 → slot 6. 28 collides at 0, h′ = 2 → slot 2. Table: 0: 31, 1: 22, 2: 28, 3: 10, 4: 4, 5: empty, 6: 15.

**P16.** Paths: S→A→C→T (5), S→B→T (6), S→A→B→C→T (2). **Max flow = 13.** Min cut S = {S, A, B}: A→C 5 + B→C 2 + B→T 6 = 13 ✓.

**P17.** BFS: **A, B, C, D, E, F**. DFS: **A, B, D, C, E, F**.

**P18.** Divide [38 27 43 3] [9 82 10]. Merges: [27 38], [3 43], [3 27 38 43], [9 82], [9 10 82], [3 9 10 27 38 43 82] = **6 merges** (n − 1).

**P19.** m[1][2] = 150, m[2][3] = 360, m[3][4] = 180, m[1][3] = 330, m[2][4] = 330, **m[1][4] = 405**, order **((A1A2)(A3A4))**.

**P20.** **3** (insert A, insert T, replace N with R).

---

*Sources: the three past finals (Spring 2026, Fall 2025, Fall 2024), this term's quizzes 1–4 and the teacher's post-mid lectures, all solved in the files linked above. Rankings are by marks in the past finals; how sure each ranking is depends on whether your section gets a common paper (see §1.2).*

---

## 7. Easy, medium and tricky questions

Teachers build the paper to separate students into groups: an **easy** part that every prepared student gets, a **medium** part that average students get, and one **tricky** part that only toppers get. The tricky part is usually not harder work. It is the **same method with one trap**: an edge case, a tie, a rule that does not apply, or a question that sounds like one topic but is another.

To aim for full marks, do all three levels for each topic. For every hard question below there is a box **"The trap, and how a topper spots it"**. Read those boxes even if you skip the questions; they are the habits that take you from 40 to 50.

All numbers below are checked by the script (104 checks in total).

### 7.1 Huffman coding

**Easy.** Frequencies A 5, B 10, C 15, D 20. Build the Huffman tree and find the average bits per character.
> Merges: 5 + 10 = 15; then C:15 and the new 15 → 30; then D:20 + 30 = 50.
> Codes: D 0, C 10, A 110, B 111.
> Total = 5·3 + 10·3 + 15·2 + 20·1 = 95 bits. **Average = 95 / 50 = 1.9 bits.**

**Medium.** Frequencies are given as percentages: A 30%, B 25%, C 20%, D 15%, E 10%. Find the average code length.
> Treat the percentages as frequencies out of 100.
> Merges: 10 + 15 = 25 (E with D). Now the list is C:20, B:25, (25), A:30. Take the two smallest: C:20 and one of the 25s (B, the older one) → 45. Then (25) + A:30 = 55. Then 45 + 55 = 100.
> Codes: C 00, B 01, E 100, D 101, A 11.
> **Average = (30·2 + 25·2 + 20·2 + 15·3 + 10·3) / 100 = 225 / 100 = 2.25 bits.**

**Hard (tricky).** (a) Frequencies A 1, B 1, C 2, D 4, E 8. What is the longest code, and the average? (b) Eight characters all have frequency 10. How many bits does Huffman save over a fixed-length code? (c) Is {0, 10, 110, 11} a valid Huffman code?
> (a) Every merge produces a node equal to the next frequency (1+1 = 2, 2+2 = 4, 4+4 = 8, 8+8 = 16), so the tree is a **long chain**. Codes: E 0, D 10, C 110, A 1110, B 1111. Longest code = **4 bits** (n − 1 for n = 5 characters). Average = 30 / 16 = **1.875 bits**.
> (b) The tree is perfectly balanced; every code has 3 bits. **Huffman saves nothing** (3 bits = fixed length).
> (c) **No.** 11 is the start of 110, so it is not prefix-free and cannot come from a Huffman tree.

> **The trap, and how a topper spots it.** Students believe "Huffman always saves bits" and "codes have similar lengths". A topper checks the shape: doubling frequencies give a chain (very unequal lengths), equal frequencies give a balanced tree (no saving). For (c), a topper checks every pair of codes for the prefix rule before answering.

### 7.2 LCS

**Easy.** X = ABC, Y = AC. Find the LCS.
> 4 × 3 table. **Length 2, LCS = "AC".**

**Medium.** X = ABCBDAB, Y = BDCABA. Find the length and **all** LCSs.
> Bottom-right cell = **4**. When up and left are equal during traceback, follow **both** branches. **LCSs: BCBA, BCAB, BDAB.**

**Hard (tricky).** X = ABCDGH, Y = AEDFHR. (a) Find the longest common subsequence. (b) Find the longest common **substring**.
> (a) **ADH, length 3.**
> (b) No two letters in a row appear together in both strings, so the longest common substring is **1** (a single letter such as A).

> **The trap, and how a topper spots it.** The word changes from "subsequence" to "substring", and the answer changes from 3 to 1. A topper underlines the key word in the question before starting. In the medium question, the trap is the word "all": a student who follows one path gets 1 of 3 answers.

### 7.3 Recurrences

**Easy.** T(n) = T(n − 1) + 1, T(0) = 0.
> T(n) = T(n − k) + k. Put k = n: **T(n) = n = Θ(n).**

**Medium.** (a) T(n) = T(n/2) + n, T(1) = 1 by iteration. (b) T(n) = 2T(n/2) + √n by the Master theorem.
> (a) T(n) = n + n/2 + n/4 + … + 2 + 1 = **2n − 1 = Θ(n)** (a halving series adds up to less than 2n).
> (b) a = 2, b = 2, n^(log₂2) = n. f(n) = √n is smaller by a power of n → case 1 → **Θ(n).**

**Hard (tricky).** (a) T(n) = 2T(n/2) + n / log n. (b) T(n) = T(√n) + 1. (c) T(n) = 0.5·T(n/2) + n.
> (a) n^(log₂2) = n. f(n) = n / log n is smaller, but only by a log factor, not by a power of n. **The Master theorem does not apply.** (Solved by a recursion tree: level i costs n / (log n − i), which sums to **Θ(n log log n)**.)
> (b) Not of the form T(n/b). Substitute n = 2ᵐ: S(m) = S(m/2) + 1, so S(m) = Θ(log m), and **T(n) = Θ(log log n)**.
> (c) a = 0.5 < 1. **The Master theorem needs a ≥ 1**, so it does not apply. (By iteration T(n) = Θ(n).)

> **The trap, and how a topper spots it.** Before using the Master theorem, a topper checks three things: the form is aT(n/b) + f(n), a ≥ 1, and f(n) differs from n^(log_b a) by a **power** of n (not just a log). If any check fails, writing "does not apply, because …" is already worth marks.

### 7.4 Quick sort and merge sort

**Easy.** Merge sort [5, 2, 4, 1]. How many merges?
> [5 2] [4 1] → [2 5], [1 4] → [1 2 4 5]. **3 merges** (n − 1).

**Medium.** Quick sort [3, 8, 2, 5, 1, 4, 7, 6] with the last element as pivot. Show each partition.
> | # | Pivot | Array after | Sizes |
> |---|---|---|---|
> | 1 | 6 | 3 2 5 1 4 **6** 7 8 | 5 / 2 |
> | 2 | 4 | 3 2 1 **4** 5 6 7 8 | 3 / 1 |
> | 3 | 1 | **1** 2 3 4 5 6 7 8 | 0 / 2 |
> | 4 | 3 | 1 2 **3** 4 5 6 7 8 | 1 / 0 |
> | 5 | 8 | 1 2 3 4 5 6 7 **8** | 1 / 0 |
> 5 partitions.

**Hard (tricky).** (a) Quick sort [10, 20, 30, 40, 50] with the last element as pivot. How many partitions and comparisons? (b) Quick sort [7, 7, 7, 7] (Lomuto). Comparisons? (c) Which input is best for quick sort?
> (a) Every pivot is the largest, so each partition removes only one element: sizes (4, 0), (3, 0), (2, 0), (1, 0). **4 partitions, 4 + 3 + 2 + 1 = 10 comparisons**, the worst case Θ(n²).
> (b) Every element is ≤ the pivot, so again each split is (n − 1, 0): **3 + 2 + 1 = 6 comparisons**, worst case.
> (c) An input where every pivot lands in the **middle** (best case Θ(n log n)). Sorted input is the **worst**, not the best.

> **The trap, and how a topper spots it.** For insertion sort a sorted array is the best case, so students assume the same for quick sort. A topper always asks "where does the pivot land?" If it lands at an end every time, it is the worst case. A topper also knows the fix: a random pivot or median-of-three.

### 7.5 Growth rates

**Easy.** Order: n, n², log n, 1.
> **1 < log n < n < n².**

**Medium.** How many times does the body run? `i = 1; while i ≤ n: (body); i = i * 3`
> i takes the values 1, 3, 9, …, up to n: **⌊log₃ n⌋ + 1 times = Θ(log n).**

**Hard (tricky).** True or false: (a) 2^(n+1) = O(2ⁿ) (b) 2^(2n) = O(2ⁿ) (c) log(n!) = Θ(n log n) (d) n^(log n) grows faster than 2ⁿ.
> (a) **True.** 2^(n+1) = 2 · 2ⁿ, only a constant factor 2.
> (b) **False.** 2^(2n) = 4ⁿ, and 4ⁿ / 2ⁿ = 2ⁿ → ∞.
> (c) **True.** log(n!) = log 1 + … + log n ≤ n log n, and the top half alone gives ≥ (n/2) log(n/2).
> (d) **False.** n^(log n) = 2^((log n)²), and (log n)² < n for large n, so 2ⁿ is bigger.

> **The trap, and how a topper spots it.** (a) and (b) look alike, but a constant **added in the exponent** becomes a constant factor, while a constant **multiplied in the exponent** changes the base. A topper rewrites both sides with the same base (here base 2) and compares the exponents.

### 7.6 0/1 knapsack

**Easy.** W = 4. Items (weight, value): (1, 1), (2, 3), (3, 4).
> **Best value 5, items 1 and 3** (weight 4).

**Medium.** W = 50. Items (10, 60), (20, 100), (30, 120). Compare greedy by value/weight with DP.
> Ratios: 6, 5, 4. Greedy takes item 1 (10 kg) and item 2 (20 kg); item 3 (30 kg) no longer fits → **greedy value 160**.
> DP → **220, items 2 and 3** (weight 50).
> So greedy fails for 0/1 knapsack. (It works for **fractional** knapsack, where you could take 2/3 of item 3 → 240.)

**Hard (tricky).** W = 5. Items (5, 10), (2, 5), (3, 5). Find the best value and the items.
> Table bottom-right = **10**. The traceback rule gives **{item 1}**. But **{items 2, 3}** also has weight 5 and value 10. **Both are optimal.** Write both.

> **The trap, and how a topper spots it.** When the two options in a cell are **equal** (10 = 5 + K[2][2] = 10), the traceback rule picks one, but another optimal set exists. A topper notices the tie in the cell and mentions both answers. For the medium question, the trap is believing greedy works; a topper answers "greedy fails for 0/1, use DP" with the counter-example.

### 7.7 Heap sort

**Easy.** Is [50, 30, 40, 10, 20] a max-heap?
> Children of 50: 30, 40 ✓. Children of 30: 10, 20 ✓. **Yes.**

**Medium.** Build a max-heap from [3, 9, 2, 1, 4, 5].
> i = 3: 2 vs child 5 → swap → [3 9 5 1 4 2]. i = 2: 9 vs 1, 4 ✓. i = 1: 3 vs 9, 5 → swap with 9 → [9 3 5 1 4 2]; 3 vs children 1, 4 → swap with 4 → **[9, 4, 5, 1, 3, 2]**.

**Hard (tricky).** (a) Is [100, 19, 36, 17, 3, 25, 1, 2, 70] a max-heap? (b) Where can the smallest element of a max-heap be? (c) Is an array sorted in descending order always a max-heap?
> (a) **No.** Position 9 (value 70) is a child of position 4 (value 17), and 70 > 17. Everything near the top looks fine; the error is at the bottom.
> (b) Only in a **leaf**: positions ⌊n/2⌋ + 1 to n.
> (c) **Yes.** Every parent comes earlier, so it is bigger or equal.

> **The trap, and how a topper spots it.** Students check only the first two levels. A topper checks **every** parent i from 1 to ⌊n/2⌋ against 2i and 2i + 1, including the last one, where the trap is usually placed.

### 7.8 Maximum flow

**Easy.** s→a capacity 5, a→t capacity 3. Max flow?
> One path; bottleneck = **3**.

**Medium.** s→a 4, s→b 3, a→b 2, a→t 2, b→t 5.
> Paths: s→a→t (2), s→b→t (3), s→a→b→t (2). **Max flow 7.** Min cut {s}: 4 + 3 = 7 ✓.

**Hard (tricky).** s→a 1, s→b 1, a→b 1, a→t 1, b→t 1. Suppose the first path found is s→a→b→t. Find the max flow.
> After s→a→b→t (1): s→a, a→b, b→t are full. s→b still has 1, but b→t is full.
> In the **residual graph** there is a backward edge b→a (capacity 1). Path **s→b→a→t** (1) uses it: it "cancels" the flow on a→b.
> **Max flow = 2.**

> **The trap, and how a topper spots it.** Without backward edges a student stops at 1. A topper always draws the residual graph with backward edges, and checks the answer against a cut ({s}: 1 + 1 = 2). If flow < cut capacity, keep searching.

### 7.9 BFS, DFS and topological sort

**Easy.** Path graph A–B–C–D. BFS from A?
> **A, B, C, D.**

**Medium.** Directed edges A→B, A→C, B→D, C→D, D→E. Give a topological order.
> A has no incoming edge → A. Then B and C → D → E. **A, B, C, D, E** (A, C, B, D, E is also correct).

**Hard (tricky).** (a) Add the edge E→B to the medium graph. Topological order? (b) Undirected edges A–B, C–D. BFS from A visits which vertices?
> (a) B→D→E→B is a **cycle**. A graph with a cycle has **no topological order**. Say so; that is the answer.
> (b) Only **A, B**. C and D are in another component. A full traversal must restart BFS from an unvisited vertex.

> **The trap, and how a topper spots it.** The question expects an order, so students force one. A topper first checks the conditions: topological sort needs a DAG (no cycles), and one BFS covers only one connected component.

### 7.10 Matrix chain multiplication

**Easy.** A1 10×30, A2 30×5, A3 5×60. Which order is cheaper?
> (A1A2)A3 = 10·30·5 + 10·5·60 = 1500 + 3000 = **4500**.
> A1(A2A3) = 30·5·60 + 10·30·60 = 9000 + 18000 = 27000.
> **(A1A2)A3, 4500 multiplications.**

**Medium.** p = ⟨2, 3, 4, 5⟩. Find m[1][3].
> m[1][2] = 24, m[2][3] = 60. m[1][3] = min(0 + 60 + 2·3·5 = 90, 24 + 0 + 2·4·5 = **64**). **64, ((A1A2)A3).**

**Hard (tricky).** (a) Can A (10×20) be multiplied by B (30×40)? (b) In how many ways can 4 matrices be parenthesised? 5 matrices?
> (a) **No.** The inner sizes (20 and 30) must be equal.
> (b) The Catalan numbers: **5 ways** for 4 matrices, **14** for 5. This is why brute force is exponential and DP (Θ(n³)) is used.

> **The trap, and how a topper spots it.** A topper checks that the sizes chain correctly (columns of one = rows of the next) before computing anything, and knows the "number of parenthesisations grows exponentially" line, which is the usual "why DP" answer for MCM.

### 7.11 What makes a question "tricky": the general list

1. **A rule that does not apply:** Master theorem on T(n − 1), a < 1 or a log gap; greedy on 0/1 knapsack; topological sort on a cycle.
2. **Edge cases:** sorted or all-equal input for quick sort; an empty string in LCS (answer 0); an item heavier than W; W = 0.
3. **Ties:** two LCSs, two optimal knapsack sets, equal frequencies in Huffman. Mention all answers.
4. **One changed word:** subsequence vs substring, first vs last pivot, max-heap vs min-heap, ascending vs descending.
5. **Hidden steps:** backward edges in max flow, restarting BFS for other components, the regularity check in Master case 3.
6. **Reverse questions:** "Is this a valid heap?", "Is this a prefix code?", "Which input is the worst case?"

**Topper's habit:** before you start any question, spend 30 seconds asking "Does the method's condition hold here? Is there a tie, an edge case or a changed word?"
