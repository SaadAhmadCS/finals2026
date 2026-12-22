# Design and Analysis of Algorithms (CSC301) — Final Exam Prep

> **New to the subject? Start with the [Exam-First Guide](EXAM-GUIDE.md).** It ranks topics by the marks they carried in past finals, explains each one from zero with a full worked exam answer, and ends with a study plan, a last-night page and practice questions with answers.

Course: CSC301 Design and Analysis of Algorithms, COMSATS Wah, Fall 2026 (BCS-5D, Dr. Sulma Rashid).
Textbook: Levitin, *Introduction to the Design and Analysis of Algorithms*. Reference: CLRS.

## What the final looks like (from 3 real past finals)

Every recent CSC301 final at Wah has been **50 marks, 3 hours, 7 questions**, and the questions barely change between terms.
The Spring 2026 and Fall 2025 papers even reused the *same* recurrences in Q2.

| Q | CLO | Marks | What they ask (Spring 2026 / Fall 2025) | Notes file |
|---|-----|-------|-------------------------------------------|-----------|
| 1 | C1 | 7–8 | (a) order functions by growth rate (b) step-count analysis of nested loops → Big-O (c) sometimes "computer A vs B" running time calculation, or a loop-invariant proof (Fall 2024) | [01](01-correctness-loop-invariants.md), [02](02-asymptotic-analysis.md) |
| 2 | C2 | 6 | (a) **Iterative method**: `T(n)=T(n/2)+c` and `T(n)=T(n-1)+n` (b) **Master theorem**: `9T(n/3)+n²` and `4T(n/2)+n³` | [03](03-recurrences.md) |
| 3 | C2 | 8 | **Quick sort** trace (first or last element pivot): array after each partition, subarray sizes, number of partitions / worst-case comparisons. **Merge sort** trace: divisions, merges, levels, number of merges | [04](04-sorting.md) |
| 4 | C3 | 7 | **Heap sort** (build max heap, sort, why D&C, O(n log n)) **OR** **Hashing** (table size 7, chaining / linear probing / double hashing `h'(k)=5-(k mod 5)`) | [04](04-sorting.md), [05](05-hashing.md) |
| 5 | C3 | 8 | **Huffman coding**: build tree, codes, average bits per char, why greedy | [07](07-greedy.md) |
| 6 | C4 | 7 | **LCS**: DP table, length, LCS string, why DP | [08](08-dynamic-programming.md) |
| 7 | C4 | 6 | **0/1 Knapsack**: DP table, max profit, which items | [08](08-dynamic-programming.md) |

Fall 2024 also had **Matrix Chain Multiplication** (4 matrices, m and s tables) and **BFS on a graph**, so those are next in line.
The syllabus also lists graphs (DFS, topological sort, SCC, Warshall, Floyd, max flow) and NP-completeness for after the mid; they are covered in [09](09-graphs.md) and [10](10-np-completeness.md).

Every past paper is solved in full in **[past-papers-solved.md](past-papers-solved.md)**. Do those first.

### This term's teaching (Dr. Sulma Rashid, BCS-5D, from the class WhatsApp group)
The past papers above were set by other instructors. This term's post-mid lectures and home tasks, shared by the CR in the section's group, put extra weight on:
- **Warshall & Floyd** (Lecture 24 + Home Task 8) → [09 §7–8](09-graphs.md)
- **Edit distance** (Lecture 25 + Home Task 9) → [08 §6](08-dynamic-programming.md)
- **Maximum flow** (Lectures 26-B and 26-C, Home Task 10) → [09 §9-0 and §9a](09-graphs.md) are her own two worked examples (answers 14 and 12), [§9c](09-graphs.md) solves her Home Task 10 network three ways (answer 15), and §9b is one more practice network
- **Greedy scheduling, Union-Find, Kruskal's MST trace** → [07](07-greedy.md); the section "The teacher's own Greedy Scheduling and Union–Find lecture" has her seven-activity example, her 8-element union-find trace and her in-class practice with answers
- **Complexity classes & computability** (Lecture 29) → [10 §6a](10-np-completeness.md) follows her 12 slides, including her difficulty table and problem-classification table
- **LCS & knapsack** (Home Task 6) → [08](08-dynamic-programming.md)

Her own quizzes 1 to 4 are solved in [quizzes-this-term-solved.md](quizzes-this-term-solved.md); do them first, since they show her question style.

So if this section's paper is set by her, expect some of Q4–Q7 to be max flow, Floyd/Warshall, edit distance or Kruskal instead of heap sort or Huffman. All of them are covered with worked examples here.

## Files

1. [01-correctness-loop-invariants.md](01-correctness-loop-invariants.md) — algorithm properties, STAIR, pre/post-conditions, partial vs total correctness, loop invariants, recursive correctness by induction
2. [02-asymptotic-analysis.md](02-asymptotic-analysis.md) — O, Ω, Θ, growth-rate ordering, counting steps in loops, best/worst/average case
3. [03-recurrences.md](03-recurrences.md) — iterative (substitution) method, recursion tree, Master theorem
4. [04-sorting.md](04-sorting.md) — merge sort, quick sort, randomized quick sort, heap sort, lower bound, counting sort, radix sort
5. [05-hashing.md](05-hashing.md) — chaining, linear probing, double hashing (the "OR" in Q4)
6. [06-brute-force-divide-conquer.md](06-brute-force-divide-conquer.md) — brute force (selection sort, string matching, inversions, closest pair, convex hull) and divide & conquer
7. [07-greedy.md](07-greedy.md) — Huffman coding, activity selection, disjoint sets / union-find
8. [08-dynamic-programming.md](08-dynamic-programming.md) — MCM, OBST, 0/1 knapsack, LCS, edit distance
9. [09-graphs.md](09-graphs.md) — representations, BFS, DFS, topological sort, SCC, Warshall, Floyd, max flow
10. [10-np-completeness.md](10-np-completeness.md) — P, NP, NP-complete, NP-hard, reductions, computability
11. [past-papers-solved.md](past-papers-solved.md) — Spring 2026, Fall 2025 and Fall 2024 finals + Fall 2025 mid, fully solved
12. [practice-problems.md](practice-problems.md) — fresh problems of every type with full solutions
13. [cheat-sheet.md](cheat-sheet.md) — one page of formulas and complexities
14. [quizzes-this-term-solved.md](quizzes-this-term-solved.md) — **this term's quizzes 1 to 4 (your teacher's own papers)**, fully solved: Big-O, master theorem, knapsack, LCS, BFS/DFS, Huffman, activity selection, union-find, max flow and min cut

## Study plan (most marks per hour first)

Q2–Q7 are **mechanical**: if you can do the procedure, you get full marks. That's 42 of 50 marks.

1. **Day 1:** Huffman, LCS, 0/1 knapsack (Q5–Q7 = 21 marks). Do the past-paper versions, then the practice ones, by hand, without looking.
2. **Day 2:** Quick sort + merge sort traces, heap sort, hashing (Q3–Q4 = 15 marks).
3. **Day 3:** Recurrences (iterative + Master) and step counting (Q1–Q2 = 14 marks). Memorize the growth ladder.
4. **Day 4:** MCM, BFS/DFS, Floyd/Warshall, loop invariants, NP definitions (backup in case the paper changes).
5. **Night before:** cheat sheet + redo one full past paper in 3 hours.

**Exam technique:** always draw the full table (DP), show every step (marks are for steps), write the final answer clearly in a box, and state the complexity even when not asked.

## Sources

- Course syllabus CSC301 v4.0 (week-wise plan) and Dr. Kashif Ayyub's lecture slides 1–23 (previous offering), quizzes 1–2, assignment 1 (Spring 2026) — classmate's Google Drive.
- Past papers: Final Fall 2024 (13 Jan 2025), Final Fall 2025 (26 Dec 2025), Final Spring 2026 (15 Jun 2026), Mid Fall 2025 (first page) — classmate's Google Drive.
- This semester's portal Learning Resources list (course outline, CDF, Lectures 1, 2, 5, 6, textbook). I couldn't open those PDFs from here, so check the outline yourself for any topic that differs from the syllabus above.
- This term's quizzes 1 to 4 (BCS-5D, Fall 2026), read in full from the section's WhatsApp group on 22 Dec.
- Also read in full from the group on 22 Dec: Greedy Scheduling and Union–Find lecture (27 slides), Lecture 29 Complexity Classes (12), Lecture 26-B Maximum Flow (22), Lecture 26-C 7-node example (6), Kruskal and Union-Find trace (10), Home Task 10 max flow (3).
- **Could not open:** Lecture 24 (Warshall and Floyd), Lecture 25 (edit distance) and Home Task 9. WhatsApp says these older files are no longer on the phone, and they are not in the shared Drive. The Floyd, Warshall and edit-distance sections here are standard textbook versions, so compare them with your own class notes.
- All numeric traces in these notes were checked with a script.
