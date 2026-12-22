# Linear Algebra (MTH231) final exam prep

> **Start here: [EXAM-GUIDE.md](EXAM-GUIDE.md).** One exam-first guide for beginners: the topics ranked by likely marks, a worked answer-sheet solution for each question type, definitions with model answers, a 2-hour and a 5-day study plan, and a last-night page. Its numbers are checked by `python3 linear-algebra/verify/verify_exam_guide.py`.

Complete prep for the MTH231 theory final (Fall 2026, Prof. Dr. Muhammad Kamran). The finals date sheet is not out yet (as of 21 Dec 2026).

The course follows Larson, *Elementary Linear Algebra*, chapters 1–7.2, with Lay and Schaum as references. Every worked example and every answer in these files was checked with SymPy: run `python3 linear-algebra/verify/verify.py` (210 checks).

## Files

| File | What it covers | Lectures |
|---|---|---|
| [01-systems-and-matrices.md](01-systems-and-matrices.md) | Linear systems, Gauss and Gauss-Jordan, REF/RREF, rank and consistency, homogeneous systems, matrix algebra, symmetric/skew/Hermitian, inverse by row operations, the Invertible Matrix Theorem | 2–8 |
| [02-determinants.md](02-determinants.md) | Minors, cofactors, expansion, row-operation rules, properties, adjoint, inverse by adjoint, Cramer's rule, area/collinearity/line equations, PP02 answers | 9–12 |
| [03-vector-spaces-basis-rank.md](03-vector-spaces-basis-rank.md) | Vectors in $\mathbb R^n$, vector space axioms, subspaces, linear combinations, span, independence, basis, dimension, coordinates, row/column/null space, rank–nullity | 12–21 |
| [04-linear-transformations.md](04-linear-transformations.md) | Definition and tests, image/preimage, $T$ from a basis, standard matrix, rotations/reflections/projections, kernel and range, one-to-one/onto, composition, inverse, matrix relative to bases | 22–24 |
| [05-eigenvalues-diagonalization.md](05-eigenvalues-diagonalization.md) | Eigenvalues/eigenvectors, eigenspaces, multiplicities, properties, Cayley–Hamilton (verify, inverse, powers), diagonalization, $A^n$ | 25–27 |
| [06-practice-and-past-papers.md](06-practice-and-past-papers.md) | Spring 2026 midterm fully solved, 50 true/false with reasons, 30 practice problems by type with full solutions, a mock final with answers | all |
| [07-formula-sheet.md](07-formula-sheet.md) | One-page formula and method sheet | all |
| [08-problem-sheets-pp05-pp07.md](08-problem-sheets-pp05-pp07.md) | PP05 (span, independence, basis), PP06 (graphics transformations), PP07 (eigenvalue applications) fully solved, plus what teacher notes T-20, T-23, T-24 add | 18–27 |

## What the exam looks like

Last year's midterm from the same teacher (Spring 2026, 25 marks, 120 minutes) had **two long multi-part questions**:

1. One $3\times3$ matrix: all minors, all cofactors, determinant, adjoint, singular or not, inverse **by elementary row operations**, and verify $AA^{-1} = A^{-1}A = I$.
2. One $3\times4$ matrix: REF, rank, pivots and pivot columns, RREF, treat it as an augmented matrix (consistent? all solutions with basic/free variables), then as a coefficient matrix of a homogeneous system (non-trivial solutions).

Class quizzes also used **true/false** statements (28 of them are answered in file 06).

The paper's instructions stress: *show all work*, *if asked to do it a specific way, no credit for another way*, *no credit for answers without justified work*. So:

- Write every row operation on the arrow ($R_2 - 3R_1$).
- Use the method the question names (row operations vs adjoint vs Cramer).
- Verify at the end (multiply back, plug in, check trace and determinant).

For the final, expect the same style with the post-midterm chapters added: a vector-space question (subspace / span / independence / basis / rank–nullity), a linear-transformation question (linearity, standard matrix, kernel and range), and an eigenvalue question (eigenvectors, diagonalization, Cayley–Hamilton). The mock final in file 06 is built that way.

## How to use this in the days you have

The teacher said problem sets must be solved by hand on the register, and warned against copying from AI. These notes are for understanding and self-testing; do the problems yourself on paper first.

1. **Day 1, the weak spots.** Chapters 1–2 are the base for everything else, so start there. Do file 06 Part A (last year's midterm) on paper with a timer, then compare line by line. Redo anything you lost marks on. Then the true/false bank.
2. **Day 2, vector spaces.** Read file 03, then do P9–P14. Focus on writing subspace proofs with general vectors and on the row/column/null space recipe.
3. **Day 3, transformations and eigenvalues.** Files 04 and 05, then P15–P30. Practise one full $3\times3$ eigen + diagonalization + Cayley–Hamilton problem end to end.
4. **Last day.** The mock final in 120 minutes, closed book, then mark it. Read file 07 before you sleep.

## Not in this course

Orthogonality, Gram–Schmidt, least squares, inner product spaces and change-of-basis transition matrices are **not** in the lecture list (Lectures 2–27 end at diagonalization). The "Additional Reading Material" PDF mentions some of them, but no lecture, problem sheet or quiz did. Skip them unless the teacher says otherwise.

## Sources and gaps

Built from the lecture PDFs (Lec 2–27), the teacher's notes T-12 and T-13, problem sheets PP01 and PP02, Assignment 3, a photo of the Spring 2026 midterm, and a photo of a true/false quiz, all from the shared class Drive. Course outline and teacher messages are in [the course page](../courses/linear-algebra.md).

Added on 22 Dec from the class WhatsApp group: problem sheets PP05, PP06 and PP07 and the teacher notes T-20, T-23 and T-24, all read in full and solved in [file 08](08-problem-sheets-pp05-pp07.md). PP06 and PP07 are the sheets the teacher collected on registers, so they show the expected question style.

Still not seen: PP03 and PP04. WhatsApp says both files are no longer on the phone that received them, so they would have to come from a classmate. Lectures 18–19 (linear combinations, span, independence) were not in the Drive; PP05 now covers those topics with worked answers.
