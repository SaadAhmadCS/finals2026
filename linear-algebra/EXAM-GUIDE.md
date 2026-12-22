# Linear Algebra (MTH231): exam-first guide for the final

This guide is for one goal: **the most marks in the final for the hours you have.** It assumes you know nothing. Read a topic, copy the worked answer by hand once, then do the practice questions at the end without looking.

The other files in this folder go deeper. This file tells you what to study first, how each question is asked, and exactly what to write.

Every number in this file is checked by a script: [`verify/verify_exam_guide.py`](verify/verify_exam_guide.py).

**Contents**

1. [The paper and the topic ranking](#1-the-paper-and-the-topic-ranking)
2. [Five basic skills you need for everything](#2-five-basic-skills-you-need-for-everything)
3. [The topics, most marks first](#3-the-topics-most-marks-first)
4. [Definitions and short questions](#4-definitions-and-short-questions)
5. [Study plan](#5-study-plan)
6. [Last-night revision page](#6-last-night-revision-page)
7. [Practice questions with answers](#7-practice-questions-with-answers)
8. [Easy, medium and hard questions by topic](#8-easy-medium-and-hard-questions-by-topic)
9. [What this guide could not check](#9-what-this-guide-could-not-check)

---

## 1. The paper and the topic ranking

### What we know about the paper

There is **no past final** from this teacher in the class Drive or the WhatsApp group (checked again on 22 Dec 2026). The evidence we have:

| Source | What it shows |
|---|---|
| Spring 2026 midterm, same teacher | 2 long questions, 120 minutes. Each question had 7 parts with marks printed beside them, adding up to 25 per question. |
| Problem sheets PP05, PP06, PP07 | The teacher's own questions on span/basis, linear transformations and eigenvalues. PP06 and PP07 had to be solved on the register and handed in. |
| Quizzes | 14 Dec: span, independence, basis. 21 Dec: linear transformations, eigenvalues, eigenvectors. One quiz was 28 true/false statements. |
| Lectures 2–27 | The course ends at diagonalization. |

**Expected pattern of the final (a guess, not confirmed):** a few long questions, each split into many small parts (like the midterm), probably one question per big area. The final usually covers the whole course, with more weight on the work after the midterm. Possibly some true/false or short questions. Check the paper header for time and marks on the day.

**How the midterm gave marks (this tells you how the final will be marked):**

| Midterm Q1 (one 3×3 matrix) | Marks | Midterm Q2 (one 3×4 matrix) | Marks |
|---|---|---|---|
| All 9 minors | 9 | Row-echelon form | 6 |
| Cofactors | 4.5 | Rank | 2 |
| Determinant | 2 | Pivots and pivot columns | 3 |
| Adjoint | 2 | Reduced row-echelon form | 3 |
| Singular or not | 1.5 | Consistent? (as augmented matrix) | 1 |
| Inverse by row operations | 3 | All solutions, basic and free variables | 5 |
| Verify $AA^{-1}=I$ | 3 | Non-trivial solutions (as coefficient matrix) | 5 |

Two lessons from this table:

- **The long, boring steps carry the marks.** Nine minors were worth 9 marks; the yes/no question was worth 1.5. Never skip working.
- **The paper said "no credit for answers without justified work" and "if asked to do it a specific way, no credit for another way".** If it says "by row operations", do not use the adjoint.

### Topic ranking

"Past-paper marks" means marks in the only past paper (the midterm). The post-midterm topics have no past paper, so they are ranked by how much the teacher set on them (sheets, quizzes, lecture time). **How sure** says how confident the ranking is.

| Rank | Topic | Evidence | Band | How sure |
|---|---|---|---|---|
| 1 | [Eigenvalues and eigenvectors](#t1-eigenvalues-and-eigenvectors) | All 5 questions of PP07, notes T-23, quiz 21 Dec, 3 lectures | Must-know | High |
| 2 | [Linear transformations: linear or not, image, pre-image, geometry](#t2-linear-transformations) | All 6 questions of PP06, notes T-20, quiz 21 Dec | Must-know | High |
| 3 | [Determinant, minors, cofactors, adjoint, inverse](#t3-determinant-minors-cofactors-adjoint-inverse) | Midterm Q1, **25 marks** | Must-know | Medium (it was the midterm; the final may still repeat it) |
| 4 | [Row-echelon form, rank, solving systems](#t4-row-echelon-form-rank-and-solving-systems) | Midterm Q2, **25 marks**; used inside every other topic | Must-know | High (you need it for topics 1, 2, 5, 8 anyway) |
| 5 | [Span, linear independence, basis](#t5-span-linear-independence-basis) | All 12 questions of PP05, quiz 14 Dec | Must-know | High |
| 6 | [Cayley–Hamilton theorem](#t6-cayleyhamilton-theorem) | Notes T-24 (a whole set of notes), lecture | Should-know | Medium |
| 7 | [Diagonalization and powers $A^n$](#t7-diagonalization-and-powers) | Lecture 27, T-24 examples | Should-know | Medium |
| 8 | [Kernel, range, rank–nullity, row/column/null space](#t8-kernel-range-and-ranknullity) | Lectures 21 and 23 | Should-know | Medium |
| 9 | [Subspace test](#t9-subspace-test) | Lectures 16–17 | If time | Low–medium |
| 10 | [Matrix of $T$ relative to bases, composition, one-to-one/onto](#t10-extras-matrix-relative-to-bases-composition-one-to-oneonto) | Lectures 23–24 | If time | Low |
| 11 | [Cramer's rule and determinant properties](#t11-cramers-rule-and-determinant-properties) | Lectures 10–12 | If time | Low |

If you only have a few hours: topics 1, 2, 3, 4, 5, in that order. Topics 1–5 are roughly three-quarters of the likely marks.

**Aiming for full marks:** each long question will likely mix easy, medium and hard parts. Section 8 has an easy, a medium and a hard (tricky) question for every major topic, with the trap in each hard one explained.

---

## 2. Five basic skills you need for everything

If you are weak, learn these five first. Everything else is built from them.

**Skill 1: a matrix and its size.** A matrix is a table of numbers. Size is rows × columns. $\begin{bmatrix}1&2&3\\4&5&6\end{bmatrix}$ is $2\times3$ (2 rows, 3 columns). $a_{23}$ means row 2, column 3 (here 6).

**Skill 2: a 2×2 determinant.** Cross-multiply: main diagonal minus the other diagonal.
$$\begin{vmatrix}a&b\\c&d\end{vmatrix} = ad - bc,\qquad \begin{vmatrix}3&5\\2&4\end{vmatrix} = 12 - 10 = 2.$$

**Skill 3: a 3×3 determinant.** Go along the first row. Each entry times the 2×2 determinant left when you cover its row and column. Signs go $+\,-\,+$.
$$\begin{vmatrix}1&2&3\\0&1&4\\5&6&0\end{vmatrix} = 1\begin{vmatrix}1&4\\6&0\end{vmatrix} - 2\begin{vmatrix}0&4\\5&0\end{vmatrix} + 3\begin{vmatrix}0&1\\5&6\end{vmatrix} = 1(-24) - 2(-20) + 3(-5) = 1.$$
Tip: if a row or column has zeros, expand along it instead. Less work.

**Skill 4: row operations.** You may do only three things to the rows of a matrix:
1. Swap two rows ($R_1\leftrightarrow R_2$).
2. Multiply a row by a **non-zero** number ($\tfrac12R_1$).
3. Add a multiple of one row to another ($R_2 - 3R_1$ means "new row 2 = row 2 minus 3 times row 1").

Always write the operation on the arrow. It earns marks and lets the checker follow you.

**Skill 5: matrix times vector.** Each answer entry = one row of the matrix "dotted" with the vector (multiply matching entries, add).
$$\begin{bmatrix}2&-1\\1&3\end{bmatrix}\begin{bmatrix}1\\2\end{bmatrix} = \begin{bmatrix}2(1)+(-1)(2)\\1(1)+3(2)\end{bmatrix} = \begin{bmatrix}0\\7\end{bmatrix}.$$

---

## 3. The topics, most marks first

Each topic has the same parts: **what it is**, **how it is asked**, **the method**, **a worked exam answer**, and **mistakes that lose marks**. The worked answer is written the way it should look on your answer sheet.

---

### T1. Eigenvalues and eigenvectors

**What it is.** Most vectors change direction when you multiply them by a matrix $A$. A few special vectors only get **stretched** (or shrunk or flipped), not turned. Those are **eigenvectors**. The stretch factor is the **eigenvalue** $\lambda$.
$$A\mathbf x = \lambda\mathbf x,\qquad \mathbf x \ne \mathbf 0.$$
*Analogy:* push a door on its hinge side and it does not turn, it only moves straight. The eigenvector is that "straight" direction; the eigenvalue is how far it moves.

**How it is asked** (PP07, all five questions):
- "Find the eigenvalues of $A$." "Find the eigenvector corresponding to each eigenvalue."
- "Find the characteristic polynomial / characteristic equation."
- "Find the eigenvector of the dominant eigenvalue (the largest one) and normalize it so its components sum to 1" (PageRank question).
- "Show that $\mathbf x$ is an eigenvector of $A$ and find its eigenvalue."
- Application wording (PageRank, PCA, spam features, network infection). **Ignore the story.** The maths is always the same.

**Method.**
1. Write $\lambda I - A$ (put $\lambda$ minus each diagonal entry; change the sign of every other entry).
2. Find $\det(\lambda I - A)$. This is the **characteristic polynomial**. Setting it to 0 gives the **characteristic equation**.
3. Solve it. The roots are the eigenvalues.
4. For each eigenvalue, put the number into $\lambda I - A$, row-reduce, and solve $(\lambda I - A)\mathbf x = \mathbf 0$. The free variable gives the eigenvector.
5. **Check:** $A\mathbf x = \lambda\mathbf x$. Also: sum of eigenvalues = trace (sum of diagonal); product = $\det A$.

**Worked exam answer.** *Find the characteristic polynomial, the eigenvalues and an eigenvector for each eigenvalue of* $A = \begin{bmatrix}4&0&1\\-2&1&0\\-2&0&1\end{bmatrix}$.

> **Characteristic polynomial.**
> $$\lambda I - A = \begin{bmatrix}\lambda-4&0&-1\\2&\lambda-1&0\\2&0&\lambda-1\end{bmatrix}$$
> Expand along column 2 (it has two zeros). Only the $(2,2)$ entry is non-zero, and its sign is $+$:
> $$\det(\lambda I - A) = (\lambda-1)\begin{vmatrix}\lambda-4&-1\\2&\lambda-1\end{vmatrix} = (\lambda-1)\big[(\lambda-4)(\lambda-1)+2\big] = (\lambda-1)(\lambda^2-5\lambda+6)$$
> $$= (\lambda-1)(\lambda-2)(\lambda-3) = \lambda^3 - 6\lambda^2 + 11\lambda - 6.$$
> **Eigenvalues:** $\lambda = 1,\ 2,\ 3$.
> *Check:* sum $1+2+3 = 6 = \operatorname{tr}A = 4+1+1$ ✓; product $6 = \det A$ ✓.
>
> **$\lambda = 1$:** $I - A = \begin{bmatrix}-3&0&-1\\2&0&0\\2&0&0\end{bmatrix}$. Row 2 gives $2x_1 = 0$, so $x_1 = 0$. Row 1 gives $-3x_1 - x_3 = 0$, so $x_3 = 0$. $x_2$ is free.
> Eigenvector $\mathbf x_1 = (0,1,0)$.
>
> **$\lambda = 2$:** $2I - A = \begin{bmatrix}-2&0&-1\\2&1&0\\2&0&1\end{bmatrix}\xrightarrow[R_3+R_1]{R_2+R_1}\begin{bmatrix}-2&0&-1\\0&1&-1\\0&0&0\end{bmatrix}$
> So $-2x_1 - x_3 = 0$ and $x_2 - x_3 = 0$. Let $x_3 = t$: $x_2 = t$, $x_1 = -\tfrac t2$. Take $t = 2$:
> Eigenvector $\mathbf x_2 = (-1,2,2)$.
>
> **$\lambda = 3$:** $3I - A = \begin{bmatrix}-1&0&-1\\2&2&0\\2&0&2\end{bmatrix}\xrightarrow[R_3+2R_1]{R_2+2R_1}\begin{bmatrix}-1&0&-1\\0&2&-2\\0&0&0\end{bmatrix}$
> So $x_1 = -x_3$ and $x_2 = x_3$. Let $x_3 = t = 1$:
> Eigenvector $\mathbf x_3 = (-1,1,1)$.
>
> **Check:** $A(-1,2,2) = (-4+2,\ 2+2,\ 2+2) = (-2,4,4) = 2(-1,2,2)$ ✓. $A(-1,1,1) = (-3,3,3) = 3(-1,1,1)$ ✓.

**The PageRank add-on (PP07 Q1).** If asked to "normalize so components sum to 1", divide the eigenvector by the sum of its entries. Example from PP07: $(16,19,14)$, sum 49, gives $\left(\tfrac{16}{49},\tfrac{19}{49},\tfrac{14}{49}\right)\approx(0.327,0.388,0.286)$. The biggest component is the highest-ranked page. All five PP07 answers are in [file 08](08-problem-sheets-pp05-pp07.md#pp07-eigenvalue-applications).

**Mistakes that lose marks.**
- Using $A - \lambda I$ for the polynomial and $\lambda I - A$ for the vectors, then mixing up signs. Pick one and stay with it. (Both give the same eigenvalues and eigenvectors.)
- Giving $\mathbf 0$ as an eigenvector. It is never allowed.
- Stopping at "$x_1 = -x_3$, $x_2 = x_3$". Write the actual vector.
- Not checking $A\mathbf x = \lambda\mathbf x$. It takes 30 seconds and catches most errors.
- For a triangular or diagonal matrix, doing the full determinant. The eigenvalues are just the diagonal entries (PP07 Q4: $\operatorname{diag}(3,2,-1)$ has eigenvalues $3,2,-1$).

More: [file 05, sections 5.1–5.3](05-eigenvalues-diagonalization.md).

---

### T2. Linear transformations

**What it is.** A transformation $T$ is a rule that takes a vector in and gives a vector out, like a function. It is **linear** if it respects adding and scaling:
1. $T(\mathbf u + \mathbf v) = T(\mathbf u) + T(\mathbf v)$
2. $T(c\mathbf u) = cT(\mathbf u)$

*Analogy:* a photocopier set to 200%. Copy two drawings separately and stick them together, or stick them together and copy once: same result. That is linearity. A copier that also adds a logo in the corner is **not** linear, because a blank page does not come out blank.

The **image** of $\mathbf v$ is $T(\mathbf v)$ (what comes out). A **pre-image** of $\mathbf w$ is a $\mathbf v$ with $T(\mathbf v) = \mathbf w$ (what you put in to get $\mathbf w$).

**How it is asked** (PP06, all six questions follow this pattern):
- "Is $T$ linear? Verify the properties."
- "Find the image of $\mathbf v = (2,1)$." "Find the pre-image of $\mathbf w$, if it exists."
- "Find the images of the vertices of the triangle / rectangle / square."
- "Are side lengths, angles, area and orientation preserved?"
- Named maps: rotation by $\theta$, scaling, reflection in the $x$-axis, shear, projection.

**Method.**
1. **Linear?** Take general vectors $\mathbf u = (x_1,y_1)$, $\mathbf v = (x_2,y_2)$ and a scalar $c$. Work out both sides of rule 1 and rule 2 and show they match. If you suspect "not linear", find **one** counterexample with numbers. Quick test: if $T(\mathbf 0) \ne \mathbf 0$, it is not linear.
2. **Image:** put the numbers in, or multiply by the standard matrix.
3. **Pre-image:** set $T(x,y)$ equal to $\mathbf w$ and solve the equations.
4. **Standard matrix:** the coefficients of $x, y, (z)$ in each output line, row by row.
5. **Geometry:** area is multiplied by $|\det A|$. If $\det A < 0$, orientation flips (counterclockwise becomes clockwise). Rotations and reflections keep lengths and angles; scaling and shear do not.

**Worked exam answer.** *$T:\mathbb R^2\to\mathbb R^2$, $T(x,y) = (2x - y,\ x + 3y)$. (1) Show $T$ is linear. (2) Find the image of $(1,2)$. (3) Find the pre-image of $(1,11)$. (4) Find the image of the triangle with vertices $(0,0), (2,0), (0,1)$ and say how its area and orientation change.*

> **(1) Linear.** Let $\mathbf u = (x_1,y_1)$, $\mathbf v = (x_2,y_2)$, $c\in\mathbb R$.
> $T(\mathbf u + \mathbf v) = T(x_1+x_2,\ y_1+y_2) = \big(2(x_1+x_2) - (y_1+y_2),\ (x_1+x_2) + 3(y_1+y_2)\big)$
> $= (2x_1 - y_1,\ x_1 + 3y_1) + (2x_2 - y_2,\ x_2 + 3y_2) = T(\mathbf u) + T(\mathbf v)$ ✓
> $T(c\mathbf u) = (2cx_1 - cy_1,\ cx_1 + 3cy_1) = c(2x_1 - y_1,\ x_1 + 3y_1) = cT(\mathbf u)$ ✓
> Both properties hold, so $T$ is linear. Its standard matrix is $A = \begin{bmatrix}2&-1\\1&3\end{bmatrix}$.
>
> **(2) Image.** $T(1,2) = (2-2,\ 1+6) = (0,7)$.
>
> **(3) Pre-image of $(1,11)$.** Solve $2x - y = 1$ and $x + 3y = 11$. From the first, $y = 2x - 1$. Then $x + 6x - 3 = 11$, so $x = 2$, $y = 3$.
> Pre-image $= (2,3)$. *Check:* $T(2,3) = (4-3,\ 2+9) = (1,11)$ ✓. It is unique because $\det A = 7 \ne 0$.
>
> **(4) Triangle.** $T(0,0) = (0,0)$, $T(2,0) = (4,2)$, $T(0,1) = (-1,3)$.
> Area before $= \tfrac12\cdot2\cdot1 = 1$. Area after (shoelace) $= \tfrac12\,|4\cdot3 - 2\cdot(-1)| = \tfrac12\cdot14 = 7$.
> So the area is multiplied by $|\det A| = 7$. Since $\det A = 7 > 0$, **orientation is preserved**. Side lengths are **not** preserved: the side from $(0,0)$ to $(2,0)$ has length 2 and becomes length $\sqrt{4^2+2^2} = \sqrt{20}$.

**Standard matrices to memorise (PP06):**

| Map | Matrix | det | Keeps lengths? | Orientation |
|---|---|---|---|---|
| Rotation by $\theta$ (counterclockwise) | $\begin{bmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{bmatrix}$ | 1 | yes | kept |
| Scaling $(kx, my)$ | $\begin{bmatrix}k&0\\0&m\end{bmatrix}$ | $km$ | no | kept if $km>0$ |
| Reflection in $x$-axis $(x,-y)$ | $\begin{bmatrix}1&0\\0&-1\end{bmatrix}$ | $-1$ | yes | **flipped** |
| Horizontal shear $(x+ky, y)$ | $\begin{bmatrix}1&k\\0&1\end{bmatrix}$ | 1 | no (area kept) | kept |
| Projection $(x,y,z)\to(x,y)$ | $\begin{bmatrix}1&0&0\\0&1&0\end{bmatrix}$ | — | no, depth lost | — |

All six PP06 questions are solved in [file 08](08-problem-sheets-pp05-pp07.md#pp06-linear-transformations-in-graphics).

**Mistakes that lose marks.**
- Checking linearity with one numeric example and calling it proved. **Proof needs general vectors.** (A numeric example is enough only to prove "not linear".)
- Writing $T(\mathbf u + \mathbf v) = T(\mathbf u) + T(\mathbf v)$ without the middle steps.
- Forgetting that a pre-image may not exist, or may not be unique (projection: every $(2,6,z)$ maps to $(2,6)$).
- Saying "area preserved" for scaling. Only $|\det A| = 1$ keeps area.

More: [file 04, sections 4.1–4.3](04-linear-transformations.md).

---

### T3. Determinant, minors, cofactors, adjoint, inverse

**What it is.**
- The **minor** $M_{ij}$ is the determinant left when you delete row $i$ and column $j$.
- The **cofactor** is the minor with a sign: $C_{ij} = (-1)^{i+j}M_{ij}$. The signs follow a chessboard: $\begin{bmatrix}+&-&+\\-&+&-\\+&-&+\end{bmatrix}$.
- The **determinant** is one row times its cofactors, added up.
- The **adjoint** is the cofactor matrix **transposed** (rows become columns).
- The **inverse** is $A^{-1} = \dfrac{1}{\det A}\operatorname{adj}A$. It exists only if $\det A \ne 0$ (then $A$ is **non-singular**).

*Analogy:* the inverse is the "undo" button. If $A$ scrambles a vector, $A^{-1}$ unscrambles it. A determinant of 0 means $A$ squashed some information flat, so there is no undo.

**How it is asked** (midterm Q1, word for word in spirit): "For $A$ find (1) all minors (2) the cofactors (3) the determinant (4) the adjoint (5) is $A$ singular? (6) $A^{-1}$ **using elementary row operations** (7) verify $AA^{-1} = A^{-1}A = I$."

**Method.**
1. Write all 9 minors, each as a small 2×2 with its value.
2. Apply the chessboard signs to get the cofactors.
3. $\det A$ = row 1 entries times row 1 cofactors. Check with another row or column.
4. Transpose the cofactor matrix to get the adjoint.
5. Inverse by row operations: write $[A\mid I]$ and row-reduce until the left side is $I$. The right side is $A^{-1}$.
6. Compare with $\tfrac1{\det A}\operatorname{adj}A$; they must match. Then multiply $AA^{-1}$.

**Worked exam answer.** *$A = \begin{bmatrix}1&2&3\\0&1&4\\5&6&0\end{bmatrix}$. Find all minors, cofactors, $\det A$, $\operatorname{adj}A$, decide whether $A$ is singular, find $A^{-1}$ by elementary row operations and verify.*

> **(1) Minors.**
> $M_{11} = \begin{vmatrix}1&4\\6&0\end{vmatrix} = 0-24 = -24$, $M_{12} = \begin{vmatrix}0&4\\5&0\end{vmatrix} = 0-20 = -20$, $M_{13} = \begin{vmatrix}0&1\\5&6\end{vmatrix} = 0-5 = -5$
> $M_{21} = \begin{vmatrix}2&3\\6&0\end{vmatrix} = 0-18 = -18$, $M_{22} = \begin{vmatrix}1&3\\5&0\end{vmatrix} = 0-15 = -15$, $M_{23} = \begin{vmatrix}1&2\\5&6\end{vmatrix} = 6-10 = -4$
> $M_{31} = \begin{vmatrix}2&3\\1&4\end{vmatrix} = 8-3 = 5$, $M_{32} = \begin{vmatrix}1&3\\0&4\end{vmatrix} = 4-0 = 4$, $M_{33} = \begin{vmatrix}1&2\\0&1\end{vmatrix} = 1-0 = 1$
> $$\text{Matrix of minors} = \begin{bmatrix}-24&-20&-5\\-18&-15&-4\\5&4&1\end{bmatrix}$$
>
> **(2) Cofactors** (chessboard signs):
> $$C = \begin{bmatrix}-24&20&-5\\18&-15&4\\5&-4&1\end{bmatrix}$$
>
> **(3) Determinant** along row 1: $\det A = 1(-24) + 2(20) + 3(-5) = -24 + 40 - 15 = 1$.
> *Check along column 1:* $1(-24) + 0(18) + 5(5) = 1$ ✓.
>
> **(4) Adjoint** = $C^T$:
> $$\operatorname{adj}A = \begin{bmatrix}-24&18&5\\20&-15&-4\\-5&4&1\end{bmatrix}$$
>
> **(5)** $\det A = 1 \ne 0$, so $A$ is **non-singular** (invertible).
>
> **(6) Inverse by row operations.**
> $$\left[\begin{array}{ccc|ccc}1&2&3&1&0&0\\0&1&4&0&1&0\\5&6&0&0&0&1\end{array}\right]
> \xrightarrow{R_3-5R_1}
> \left[\begin{array}{ccc|ccc}1&2&3&1&0&0\\0&1&4&0&1&0\\0&-4&-15&-5&0&1\end{array}\right]
> \xrightarrow{R_3+4R_2}
> \left[\begin{array}{ccc|ccc}1&2&3&1&0&0\\0&1&4&0&1&0\\0&0&1&-5&4&1\end{array}\right]$$
> $$\xrightarrow[R_1-3R_3]{R_2-4R_3}
> \left[\begin{array}{ccc|ccc}1&2&0&16&-12&-3\\0&1&0&20&-15&-4\\0&0&1&-5&4&1\end{array}\right]
> \xrightarrow{R_1-2R_2}
> \left[\begin{array}{ccc|ccc}1&0&0&-24&18&5\\0&1&0&20&-15&-4\\0&0&1&-5&4&1\end{array}\right]$$
> $$A^{-1} = \begin{bmatrix}-24&18&5\\20&-15&-4\\-5&4&1\end{bmatrix} = \frac{1}{\det A}\operatorname{adj}A\ \checkmark$$
>
> **(7) Verify.** Row 1 of $A$ times each column of $A^{-1}$: $1(-24)+2(20)+3(-5) = 1$; $1(18)+2(-15)+3(4) = 0$; $1(5)+2(-4)+3(1) = 0$. Rows 2 and 3 the same way give $(0,1,0)$ and $(0,0,1)$. So $AA^{-1} = I$. Doing $A^{-1}A$ the same way also gives $I$ ✓.

**Mistakes that lose marks.**
- Forgetting the chessboard signs, or putting them on the minors table.
- Forgetting to **transpose** for the adjoint. This is the most common error.
- Using the adjoint formula when the question says "by row operations" (zero marks for that part).
- Doing two row operations on the same row at once and losing track. Write one operation per arrow when unsure.
- Skipping the verify part. It was 3 marks in the midterm.

The full midterm Q1 (a harder matrix with fractions) is solved in [file 06, Part A](06-practice-and-past-papers.md#part-a-spring-2026-midterm-same-teacher-fully-solved). More: [file 02](02-determinants.md) and [file 01, section 1.4](01-systems-and-matrices.md#14-the-inverse-of-a-square-matrix).

---

### T4. Row-echelon form, rank and solving systems

**What it is.**
- A **system** is several equations with the same unknowns. Write the numbers in an **augmented matrix** $[A\mid\mathbf b]$.
- **Row-echelon form (REF):** a staircase. Each non-zero row starts with a leading 1 (the **pivot**), each pivot is to the right of the one above, and zero rows are at the bottom.
- **Reduced row-echelon form (RREF):** REF plus zeros **above** every pivot too.
- **Rank** = number of non-zero rows in REF = number of pivots.
- **Pivot columns** give **basic variables**. The other columns give **free variables** (they can be any number).

*Analogy:* REF is tidying a messy room into a staircase of shelves. Once tidy, you can read the answer off from the bottom shelf up.

**How it is asked** (midterm Q2): "For the $3\times4$ matrix $B$ find (1) a row-echelon form (2) the rank (3) the pivots and pivot columns (4) the RREF (5) treating $B$ as an augmented matrix, is the system consistent? (6) find all solutions, naming basic and free variables (7) treating $B$ as the coefficient matrix of a homogeneous system, find the non-trivial solutions."

**Method.**
1. Get a 1 in the top-left (swap rows or subtract rows to avoid fractions).
2. Make zeros below it. Move to the next column and repeat. That is REF.
3. Make zeros above each pivot. That is RREF.
4. **Consistent?** Inconsistent only if a row reads $[0\ 0\ \dots\ 0\mid c]$ with $c\ne0$.
5. **Solutions:** write each RREF row as an equation. Set each free variable to a letter ($s$, $t$). Solve for the basic variables.
6. **Homogeneous** ($A\mathbf x = \mathbf 0$): always consistent. Non-trivial solutions exist exactly when there is a free variable (more unknowns than pivots).

**Worked exam answer.** *$B = \begin{bmatrix}1&2&-1&3\\2&4&1&0\\1&2&2&-3\end{bmatrix}$. Find REF, rank, pivot columns and RREF. Then (a) as an augmented matrix, is the system consistent? Find all solutions. (b) As a coefficient matrix of $B\mathbf x = \mathbf 0$, find the non-trivial solutions.*

> **REF.**
> $$\begin{bmatrix}1&2&-1&3\\2&4&1&0\\1&2&2&-3\end{bmatrix}
> \xrightarrow[R_3-R_1]{R_2-2R_1}
> \begin{bmatrix}1&2&-1&3\\0&0&3&-6\\0&0&3&-6\end{bmatrix}
> \xrightarrow{R_3-R_2}
> \begin{bmatrix}1&2&-1&3\\0&0&3&-6\\0&0&0&0\end{bmatrix}
> \xrightarrow{\frac13R_2}
> \begin{bmatrix}1&2&-1&3\\0&0&1&-2\\0&0&0&0\end{bmatrix} = \text{REF}$$
> **Rank** = 2 (two non-zero rows). **Pivots** at positions $(1,1)$ and $(2,3)$, so **pivot columns are 1 and 3**.
>
> **RREF** ($R_1 + R_2$ clears the $-1$ above the second pivot):
> $$\begin{bmatrix}1&2&0&1\\0&0&1&-2\\0&0&0&0\end{bmatrix}$$
>
> **(a) As an augmented matrix** (unknowns $x_1, x_2, x_3$; last column is $\mathbf b$).
> No row of the form $[0\ 0\ 0\mid c]$ with $c\ne0$ (the last row is all zeros), so the system is **consistent**. Rank of $A$ = rank of $[A\mid\mathbf b]$ = 2 < 3 unknowns, so there are **infinitely many solutions**.
> Basic variables $x_1, x_3$; free variable $x_2 = t$.
> $x_1 + 2x_2 = 1 \Rightarrow x_1 = 1 - 2t$, and $x_3 = -2$.
> $$\mathbf x = (1-2t,\ t,\ -2),\quad t\in\mathbb R.$$
> *Check with $t=0$:* $(1,0,-2)$: $1+0+2 = 3$ ✓, $2+0-2 = 0$ ✓, $1+0-4 = -3$ ✓.
>
> **(b) As a coefficient matrix** (unknowns $x_1,\dots,x_4$, right side $\mathbf 0$).
> Pivot columns 1 and 3, so $x_2 = s$ and $x_4 = t$ are free. From the RREF:
> $x_1 + 2x_2 + x_4 = 0 \Rightarrow x_1 = -2s - t$; $x_3 - 2x_4 = 0 \Rightarrow x_3 = 2t$.
> $$\mathbf x = s(-2,1,0,0) + t(-1,0,2,1),$$ non-trivial whenever $s$ or $t \ne 0$.
> *Check $(-1,0,2,1)$ in row 1 of $B$:* $-1+0-2+3 = 0$ ✓.

**Mistakes that lose marks.**
- Calling the system inconsistent because of a zero row. A **full** zero row is harmless; only $[0\ \dots\ 0\mid c\ne0]$ is a problem.
- In (a), forgetting the last column is $\mathbf b$, not an unknown. In (b), it **is** an unknown ($x_4$).
- Reading the column space or pivot columns from the wrong place (pivot positions come from REF; for a column-space basis use the **original** columns).
- Arithmetic slips in row operations. Re-check each new row before going on.

The midterm Q2 itself (harder numbers) is solved in [file 06, Part A](06-practice-and-past-papers.md#part-a-spring-2026-midterm-same-teacher-fully-solved). The "for which $k$" type is in [file 01, worked example 4](01-systems-and-matrices.md#worked-example-4-for-which-k-a-favourite-exam-type).

---

### T5. Span, linear independence, basis

**What it is.**
- A **linear combination** of $\mathbf v_1,\mathbf v_2$ is $c_1\mathbf v_1 + c_2\mathbf v_2$ (scale and add).
- A set **spans** a space if every vector in the space is some combination of the set.
- A set is **linearly independent** if the only way to make $\mathbf 0$ is with all $c$'s zero. Otherwise it is **dependent** (one vector is a combination of the others).
- A **basis** is a set that is independent **and** spans. The number of vectors in a basis is the **dimension**: $\dim\mathbb R^n = n$, $\dim P_n = n+1$, $\dim M_{2,2} = 4$.

*Analogy:* ingredients. A basis is the smallest set of ingredients that can cook every dish. "Spans" = you can make every dish. "Independent" = no ingredient is just a mix of the others (no waste).

**How it is asked** (PP05, quiz 14 Dec):
- "Does $S = \{(-1,2),(2,-1),(1,1)\}$ span $\mathbb R^2$? Justify."
- "Is $\begin{bmatrix}6&10\\-19&7\end{bmatrix}$ a linear combination of $A$ and $B$?"
- "Is $S = \{-x+x^2,\ -5+x,\ -5+x^2\}$ linearly independent or dependent in $P_2$? Show steps."
- "Explain why $S$ is not a basis for $\mathbb R^3$." "Is $S$ a basis for $P_3$ / $M_{2,2}$?"

**Method (one recipe for all of these).**
1. Turn each object into a column of numbers. A polynomial $a + bx + cx^2$ becomes $(a,b,c)$. A matrix $\begin{bmatrix}a&b\\c&d\end{bmatrix}$ becomes $(a,b,c,d)$.
2. Put the columns side by side in a matrix $M$.
3. If $M$ is square: $\det M \ne 0$ means independent **and** spanning, so a **basis**. $\det M = 0$ means dependent and not a basis.
4. If not square: row-reduce. Rank = number of vectors → independent. Rank = dimension of the space → spans.
5. Quick facts: more vectors than the dimension → dependent. Fewer than the dimension → cannot span. A set containing $\mathbf 0$ is dependent.
6. **To write $\mathbf w$ as a combination:** solve $M\mathbf c = \mathbf w$ with $[M\mid\mathbf w]$. A row $[0\ \dots\ 0\mid c\ne0]$ means "not a combination".

**Worked exam answer 1.** *Is $S = \{(1,2,1),\ (2,1,0),\ (1,-1,2)\}$ a basis for $\mathbb R^3$? If yes, write $\mathbf w = (1,2,4)$ as a linear combination of $S$.*

> Put the vectors as columns: $M = \begin{bmatrix}1&2&1\\2&1&-1\\1&0&2\end{bmatrix}$.
> $\det M = 1(1\cdot2 - (-1)\cdot0) - 2(2\cdot2 - (-1)\cdot1) + 1(2\cdot0 - 1\cdot1) = 2 - 10 - 1 = -9 \ne 0$.
> So the only solution of $c_1\mathbf v_1 + c_2\mathbf v_2 + c_3\mathbf v_3 = \mathbf 0$ is $c = \mathbf 0$: **independent**. Three independent vectors in $\mathbb R^3$ (dimension 3) also **span** $\mathbb R^3$. Hence $S$ **is a basis**.
>
> Solve $c_1(1,2,1) + c_2(2,1,0) + c_3(1,-1,2) = (1,2,4)$:
> $$\left[\begin{array}{ccc|c}1&2&1&1\\2&1&-1&2\\1&0&2&4\end{array}\right]
> \xrightarrow[R_3-R_1]{R_2-2R_1}
> \left[\begin{array}{ccc|c}1&2&1&1\\0&-3&-3&0\\0&-2&1&3\end{array}\right]
> \xrightarrow{-\frac13R_2}
> \left[\begin{array}{ccc|c}1&2&1&1\\0&1&1&0\\0&-2&1&3\end{array}\right]
> \xrightarrow{R_3+2R_2}
> \left[\begin{array}{ccc|c}1&2&1&1\\0&1&1&0\\0&0&3&3\end{array}\right]$$
> Back-substitute: $c_3 = 1$, $c_2 = -c_3 = -1$, $c_1 = 1 - 2c_2 - c_3 = 1 + 2 - 1 = 2$.
> $$\mathbf w = 2(1,2,1) - (2,1,0) + (1,-1,2).$$ *Check:* $(2-2+1,\ 4-1-1,\ 2-0+2) = (1,2,4)$ ✓.

**Worked exam answer 2.** *Is $S = \{1+x,\ x+x^2,\ 1+2x+x^2\}$ linearly independent in $P_2$?*

> Set $c_1(1+x) + c_2(x+x^2) + c_3(1+2x+x^2) = 0$ and compare coefficients:
> constant: $c_1 + c_3 = 0$; $\ x$: $c_1 + c_2 + 2c_3 = 0$; $\ x^2$: $c_2 + c_3 = 0$.
> Let $c_3 = t$. Then $c_1 = -t$, $c_2 = -t$, and the $x$ equation gives $-t - t + 2t = 0$ ✓ for every $t$.
> A non-zero solution exists ($t = 1$: $c = (-1,-1,1)$), so $S$ is **linearly dependent**. Indeed $(1+x) + (x+x^2) = 1+2x+x^2$.

**Mistakes that lose marks.**
- Saying "independent" or "dependent" with no calculation. PP05 says "show calculations".
- Forgetting the constant term of a polynomial is a coefficient too ($x^2$ alone is $(0,0,1)$).
- Saying a set of 3 vectors in $\mathbb R^2$ is a basis because it spans. It is dependent, so no.
- For "is $\mathbf w$ a combination?": solving only two of the equations. **Show every equation holds** (PP05 Q2 has 4 equations in 2 unknowns).

All 12 PP05 answers: [file 08](08-problem-sheets-pp05-pp07.md#pp05-span-linear-independence-basis). More: [file 03, sections 3.4–3.6](03-vector-spaces-basis-rank.md#34-linear-combinations-and-span).

---

### T6. Cayley–Hamilton theorem

**What it is.** Every square matrix satisfies its own characteristic equation. If $\det(\lambda I - A) = \lambda^2 - 5\lambda - 2$, then $A^2 - 5A - 2I = O$ (the zero matrix).

*Analogy:* the matrix "obeys its own rule". That rule lets you replace a big power like $A^3$ with small ones, and get $A^{-1}$ without row operations.

**How it is asked** (T-24 notes, lectures): "Verify the Cayley–Hamilton theorem for $A$." "Use it to find $A^{-1}$." "Use it to find $A^3$ / $A^4$ / $A^5$."

**Method.**
1. Find the characteristic polynomial $p(\lambda)$ (as in T1). Shortcuts: for $2\times2$, $p(\lambda) = \lambda^2 - (\operatorname{tr}A)\lambda + \det A$. For $3\times3$, $p(\lambda) = \lambda^3 - (\operatorname{tr}A)\lambda^2 + (C_{11}+C_{22}+C_{33})\lambda - \det A$.
2. **Verify:** compute $A^2$ (and $A^3$), substitute $A$ for $\lambda$ (the constant $c$ becomes $cI$), and show you get $O$.
3. **Inverse:** move the constant to one side, factor out $A$, divide.
4. **Powers:** use $A^2 = \dots$ again and again.

**Worked exam answer.** *Verify Cayley–Hamilton for $A = \begin{bmatrix}1&2\\3&4\end{bmatrix}$ and use it to find $A^{-1}$ and $A^3$.*

> $\det(\lambda I - A) = \begin{vmatrix}\lambda-1&-2\\-3&\lambda-4\end{vmatrix} = (\lambda-1)(\lambda-4) - 6 = \lambda^2 - 5\lambda - 2$.
>
> **Verify.** $A^2 = \begin{bmatrix}1&2\\3&4\end{bmatrix}\begin{bmatrix}1&2\\3&4\end{bmatrix} = \begin{bmatrix}7&10\\15&22\end{bmatrix}$.
> $$A^2 - 5A - 2I = \begin{bmatrix}7&10\\15&22\end{bmatrix} - \begin{bmatrix}5&10\\15&20\end{bmatrix} - \begin{bmatrix}2&0\\0&2\end{bmatrix} = \begin{bmatrix}0&0\\0&0\end{bmatrix}\ \checkmark$$
>
> **Inverse.** $A^2 - 5A = 2I \Rightarrow A(A - 5I) = 2I \Rightarrow A^{-1} = \tfrac12(A - 5I)$:
> $$A^{-1} = \frac12\begin{bmatrix}-4&2\\3&-1\end{bmatrix} = \begin{bmatrix}-2&1\\\tfrac32&-\tfrac12\end{bmatrix}.$$
> *Check:* $\det A = -2$ and $\tfrac1{-2}\begin{bmatrix}4&-2\\-3&1\end{bmatrix}$ gives the same ✓.
>
> **$A^3$.** $A^2 = 5A + 2I$, so $A^3 = 5A^2 + 2A = 5(5A + 2I) + 2A = 27A + 10I = \begin{bmatrix}37&54\\81&118\end{bmatrix}$.

**For a $3\times3$:** with the T1 matrix, $p(\lambda) = \lambda^3 - 6\lambda^2 + 11\lambda - 6$, so $A^3 - 6A^2 + 11A - 6I = O$ and $A^{-1} = \tfrac16(A^2 - 6A + 11I) = \begin{bmatrix}\tfrac16&0&-\tfrac16\\\tfrac13&1&-\tfrac13\\\tfrac13&0&\tfrac23\end{bmatrix}$, using $A^2 = \begin{bmatrix}14&0&5\\-10&1&-2\\-10&0&-1\end{bmatrix}$.

**Mistakes that lose marks.**
- Writing $-2$ instead of $-2I$. A number cannot be subtracted from a matrix.
- Only showing the formula, not the actual $A^2$ and the zero matrix. "Verify" means show the arithmetic.
- Sign errors when moving terms: write each step on its own line.

More: [file 05, section 5.4](05-eigenvalues-diagonalization.md#54-cayleyhamilton-theorem-t-24) and the T-24 notes summary in [file 08](08-problem-sheets-pp05-pp07.md#teacher-notes-t-20-t-23-t-24-what-they-add-to-files-04-and-05).

---

### T7. Diagonalization and powers

**What it is.** $A$ is **diagonalizable** if you can find an invertible $P$ with $P^{-1}AP = D$, a diagonal matrix. The columns of $P$ are eigenvectors; the diagonal of $D$ holds the matching eigenvalues, **in the same order**.

*Analogy:* changing to the "natural" directions of the matrix. In those directions $A$ only stretches, so it looks like a simple diagonal list of stretch factors.

**When is it possible?** An $n\times n$ matrix is diagonalizable exactly when it has $n$ independent eigenvectors. Two quick rules:
- $n$ **distinct** eigenvalues → always diagonalizable.
- A repeated eigenvalue → count its independent eigenvectors. If fewer than its multiplicity, **not** diagonalizable.

**How it is asked:** "Is $A$ diagonalizable? If yes, find $P$ and $D$ such that $P^{-1}AP = D$." "Use it to find $A^n$ (or $A^{10}$)."

**Method.**
1. Eigenvalues and eigenvectors (T1).
2. Decide: enough independent eigenvectors?
3. $P$ = eigenvectors as columns; $D$ = eigenvalues on the diagonal, same order.
4. **Check without finding $P^{-1}$:** show $AP = PD$ (much less work).
5. Powers: $A^n = PD^nP^{-1}$, where $D^n$ just raises each diagonal entry to the power $n$.

**Worked exam answer 1.** *Is the T1 matrix $A = \begin{bmatrix}4&0&1\\-2&1&0\\-2&0&1\end{bmatrix}$ diagonalizable? Find $P$ and $D$.*

> From T1 the eigenvalues $1, 2, 3$ are **distinct**, so $A$ has 3 independent eigenvectors and **is diagonalizable**.
> $$P = \begin{bmatrix}0&-1&-1\\1&2&1\\0&2&1\end{bmatrix},\qquad D = \begin{bmatrix}1&0&0\\0&2&0\\0&0&3\end{bmatrix}.$$
> *Check $AP = PD$:* $AP = \begin{bmatrix}0&-2&-3\\1&4&3\\0&4&3\end{bmatrix}$ and $PD$ multiplies the columns of $P$ by $1, 2, 3$: $\begin{bmatrix}0&-2&-3\\1&4&3\\0&4&3\end{bmatrix}$ ✓. ($\det P = -1 \ne 0$, so $P$ is invertible.)

**Worked exam answer 2.** *Find $A^n$ for $A = \begin{bmatrix}4&1\\2&3\end{bmatrix}$.*

> $\det(\lambda I - A) = (\lambda-4)(\lambda-3) - 2 = \lambda^2 - 7\lambda + 10 = (\lambda-5)(\lambda-2)$.
> $\lambda = 5$: $5I - A = \begin{bmatrix}1&-1\\-2&2\end{bmatrix}$ → $x_1 = x_2$ → $(1,1)$.
> $\lambda = 2$: $2I - A = \begin{bmatrix}-2&-1\\-2&-1\end{bmatrix}$ → $x_2 = -2x_1$ → $(1,-2)$.
> $P = \begin{bmatrix}1&1\\1&-2\end{bmatrix}$, $D = \begin{bmatrix}5&0\\0&2\end{bmatrix}$, $P^{-1} = \frac{1}{-3}\begin{bmatrix}-2&-1\\-1&1\end{bmatrix} = \frac13\begin{bmatrix}2&1\\1&-1\end{bmatrix}$.
> $$A^n = PD^nP^{-1} = \frac13\begin{bmatrix}2\cdot5^n + 2^n & 5^n - 2^n\\ 2\cdot5^n - 2\cdot2^n & 5^n + 2\cdot2^n\end{bmatrix}.$$
> *Check $n = 1$:* $\tfrac13\begin{bmatrix}12&3\\6&9\end{bmatrix} = \begin{bmatrix}4&1\\2&3\end{bmatrix}$ ✓.

**Not diagonalizable example:** $\begin{bmatrix}2&1\\0&2\end{bmatrix}$ has $\lambda = 2$ twice, but $2I - A = \begin{bmatrix}0&-1\\0&0\end{bmatrix}$ gives only $x_2 = 0$, one eigenvector $(1,0)$. One is fewer than two, so **not diagonalizable**.

**Mistakes that lose marks.**
- Putting the eigenvalues in $D$ in a different order from the columns of $P$.
- Saying "repeated eigenvalue, so not diagonalizable" without counting eigenvectors. Sometimes it still is (mock final Q4 in file 06).
- Forgetting $P^{-1}$ in $A^n = PD^nP^{-1}$.

More: [file 05, section 5.5](05-eigenvalues-diagonalization.md#55-diagonalization-lecture-27).

---

### T8. Kernel, range and rank–nullity

**What it is.** For $T(\mathbf x) = A\mathbf x$:
- **Kernel** (null space) = all inputs that $T$ sends to $\mathbf 0$. Find it by solving $A\mathbf x = \mathbf 0$.
- **Range** (column space) = all possible outputs. A basis is the **original** columns of $A$ that become pivot columns.
- **Rank** = dimension of the range = number of pivots. **Nullity** = dimension of the kernel = number of free variables.
- **Rank–nullity theorem:** rank + nullity = number of **columns** (= dimension of the input space).
- $T$ is **one-to-one** iff kernel $= \{\mathbf 0\}$ (nullity 0). $T$ is **onto** iff rank = dimension of the output space.

*Analogy:* a vending machine. The kernel is every coin combination that gives you nothing. The range is every snack you can actually get.

**How it is asked:** "Find a basis for $\ker T$ and $\operatorname{range}T$. Find rank and nullity. Verify the rank–nullity theorem. Is $T$ one-to-one? Onto?" Also: "find bases for the row space, column space and null space of $A$".

**Worked exam answer.** *$T(x,y,z) = (x+2y-z,\ 2x+4y+z,\ 3x+6y)$. Find the standard matrix, bases for the kernel and range, rank and nullity. Is $T$ one-to-one or onto?*

> Standard matrix $A = \begin{bmatrix}1&2&-1\\2&4&1\\3&6&0\end{bmatrix}$.
> $$\xrightarrow[R_3-3R_1]{R_2-2R_1}\begin{bmatrix}1&2&-1\\0&0&3\\0&0&3\end{bmatrix}\xrightarrow[\frac13R_2]{R_3-R_2}\begin{bmatrix}1&2&-1\\0&0&1\\0&0&0\end{bmatrix}\xrightarrow{R_1+R_2}\begin{bmatrix}1&2&0\\0&0&1\\0&0&0\end{bmatrix}$$
> Pivot columns 1 and 3; $y = t$ is free.
> **Kernel:** $x = -2t$, $z = 0$, so $\ker T = \operatorname{span}\{(-2,1,0)\}$. **Nullity 1.**
> **Range:** original columns 1 and 3: basis $\{(1,2,3),\ (-1,1,0)\}$. **Rank 2.**
> **Rank–nullity:** $2 + 1 = 3$ = number of columns ✓.
> Not one-to-one (nullity $\ne 0$). Not onto (rank $2 < 3$).

**Mistakes that lose marks.**
- Taking range basis vectors from the RREF columns instead of the original matrix.
- Saying the kernel is a subspace of the output space. It is in the **input** space.
- rank + nullity = number of **rows**. Wrong: it is columns.

More: [file 04, section 4.4](04-linear-transformations.md#44-kernel-and-range-lecture-23) and [file 03, section 3.7](03-vector-spaces-basis-rank.md#37-row-space-column-space-null-space-rank-nullity-lecture-21).

---

### T9. Subspace test

**What it is.** A **subspace** is a smaller vector space inside a bigger one. To prove $W$ is a subspace, check three things:
1. $\mathbf 0$ is in $W$.
2. Closed under addition: $\mathbf u, \mathbf v\in W \Rightarrow \mathbf u + \mathbf v\in W$.
3. Closed under scalar multiplication: $\mathbf u\in W \Rightarrow c\mathbf u\in W$.

*Analogy:* a room inside a house where you can never walk out by adding or stretching. A plane through the origin is a subspace; a plane that misses the origin is not.

**How it is asked:** "Show that $W$ is a subspace of $\mathbb R^3$." "Which of these are subspaces? Prove or give a counterexample."

**Worked exam answer.** *Show $W = \{(x,y,z): x + y - 2z = 0\}$ is a subspace of $\mathbb R^3$, and that $U = \{(x,y): y = x^2\}$ is not a subspace of $\mathbb R^2$.*

> **$W$.** (1) $(0,0,0)$: $0 + 0 - 0 = 0$, so $\mathbf 0\in W$.
> (2) Let $\mathbf u = (x_1,y_1,z_1)$, $\mathbf v = (x_2,y_2,z_2)$ in $W$, so $x_1 + y_1 - 2z_1 = 0$ and $x_2 + y_2 - 2z_2 = 0$. Then $(x_1+x_2) + (y_1+y_2) - 2(z_1+z_2) = 0 + 0 = 0$, so $\mathbf u + \mathbf v\in W$.
> (3) $cx_1 + cy_1 - 2cz_1 = c(0) = 0$, so $c\mathbf u\in W$.
> All three hold: $W$ **is a subspace**.
>
> **$U$.** $(1,1)\in U$ since $1 = 1^2$. But $2(1,1) = (2,2)$ and $2 \ne 2^2 = 4$, so $(2,2)\notin U$. Not closed under scalar multiplication: $U$ **is not a subspace**.

**Mistakes:** proving "yes" with numbers (you need general vectors); forgetting the zero-vector check (fastest way to say "no").

More: [file 03, section 3.3](03-vector-spaces-basis-rank.md#33-subspaces-lectures-1617).

---

### T10. Extras: matrix relative to bases, composition, one-to-one/onto

These are less likely, so only learn the rules:
- **Composition:** the standard matrix of $T_2\circ T_1$ ("first $T_1$, then $T_2$") is $A_2A_1$ (**reverse order**).
- **Inverse transformation:** if $\det A \ne 0$, $T^{-1}$ has matrix $A^{-1}$.
- **$T$ from images of a basis:** write the input as a combination of the basis, then use linearity. Example (T-20): $T(1,0,0)=(2,-1,4)$, $T(0,1,0)=(1,5,-2)$, $T(0,0,1)=(0,3,1)$ give $T(2,3,-2) = 2(2,-1,4) + 3(1,5,-2) - 2(0,3,1) = (7,7,0)$.
- **Matrix relative to bases $B, B'$:** apply $T$ to each vector of $B$, write each result in $B'$ coordinates, and put those coordinates as columns. Worked in [file 06, P21](06-practice-and-past-papers.md#type-4-linear-transformations) and [file 04, section 4.7](04-linear-transformations.md#47-matrix-of-t-relative-to-bases-b-and-b).
- **$T:\mathbb R^n\to\mathbb R^m$:** if $n > m$ it cannot be one-to-one; if $n < m$ it cannot be onto.

### T11. Cramer's rule and determinant properties

- **Cramer:** $x_i = \dfrac{\det A_i}{\det A}$, where $A_i$ is $A$ with column $i$ replaced by $\mathbf b$. Only when $\det A \ne 0$. Worked in [file 02, section 2.5](02-determinants.md#25-cramers-rule).
- **Properties** ($A$ is $n\times n$): swap two rows → sign changes; multiply one row by $k$ → det times $k$; add a multiple of a row → no change; $\det(kA) = k^n\det A$; $\det(AB) = \det A\det B$; $\det A^T = \det A$; $\det A^{-1} = 1/\det A$; two equal rows or a zero row → $\det = 0$; triangular → product of the diagonal.

---

## 4. Definitions and short questions

Write these as 2–3 lines. Learn the words in **bold**.

**Q. What is a linear transformation?**
A function $T: V\to W$ between vector spaces is linear if $T(\mathbf u+\mathbf v) = T(\mathbf u) + T(\mathbf v)$ and $T(c\mathbf u) = cT(\mathbf u)$ for all vectors $\mathbf u,\mathbf v$ and scalars $c$. Consequence: $T(\mathbf 0) = \mathbf 0$.

**Q. Define eigenvalue and eigenvector.**
A scalar $\lambda$ is an eigenvalue of a square matrix $A$ if there is a **non-zero** vector $\mathbf x$ with $A\mathbf x = \lambda\mathbf x$. Such an $\mathbf x$ is an eigenvector for $\lambda$. Eigenvalues are the roots of $\det(\lambda I - A) = 0$.

**Q. What is the characteristic polynomial / equation?**
The characteristic polynomial of $A$ is $\det(\lambda I - A)$. Setting it equal to zero gives the characteristic equation, whose roots are the eigenvalues.

**Q. What is an eigenspace?**
For an eigenvalue $\lambda$, the eigenspace is the set of all eigenvectors for $\lambda$ together with $\mathbf 0$. It is the null space of $\lambda I - A$, a subspace.

**Q. Algebraic vs geometric multiplicity.**
Algebraic multiplicity is how many times $\lambda$ is a root of the characteristic polynomial. Geometric multiplicity is the dimension of its eigenspace. Always geometric ≤ algebraic; $A$ is diagonalizable iff they are equal for every eigenvalue.

**Q. State the Cayley–Hamilton theorem.**
Every square matrix satisfies its own characteristic equation: if $p(\lambda) = \det(\lambda I - A)$, then $p(A) = O$.

**Q. When is a matrix diagonalizable?**
An $n\times n$ matrix $A$ is diagonalizable if there is an invertible $P$ with $P^{-1}AP = D$ diagonal. This happens iff $A$ has $n$ linearly independent eigenvectors; $n$ distinct eigenvalues is enough.

**Q. Define span.**
The span of $S = \{\mathbf v_1,\dots,\mathbf v_k\}$ is the set of all linear combinations $c_1\mathbf v_1 + \dots + c_k\mathbf v_k$. $S$ spans $V$ if every vector of $V$ is such a combination.

**Q. Define linear independence.**
$S$ is linearly independent if $c_1\mathbf v_1 + \dots + c_k\mathbf v_k = \mathbf 0$ has only the solution $c_1 = \dots = c_k = 0$. Otherwise it is dependent, and one vector is a combination of the others.

**Q. Define basis and dimension.**
A basis of $V$ is a linearly independent set that spans $V$. Every basis has the same number of vectors; that number is the dimension of $V$ (e.g. $\dim\mathbb R^3 = 3$, $\dim P_2 = 3$, $\dim M_{2,2} = 4$).

**Q. What is a subspace?**
A non-empty subset $W$ of a vector space $V$ that is itself a vector space under the same operations. Test: contains $\mathbf 0$, closed under addition, closed under scalar multiplication.

**Q. Define kernel and range.**
For $T: V\to W$, $\ker T = \{\mathbf v\in V: T(\mathbf v) = \mathbf 0\}$ (a subspace of $V$) and $\operatorname{range}T = \{T(\mathbf v): \mathbf v\in V\}$ (a subspace of $W$).

**Q. State the rank–nullity theorem.**
For an $m\times n$ matrix $A$ (or linear $T$ with $\dim V = n$): $\operatorname{rank} + \operatorname{nullity} = n$, the number of columns.

**Q. Define rank of a matrix.**
The number of non-zero rows in a row-echelon form of $A$, which equals the number of pivots and the dimension of the row space and of the column space.

**Q. What is a singular matrix?**
A square matrix with $\det A = 0$. It has no inverse.

**Q. Define minor, cofactor and adjoint.**
$M_{ij}$ is the determinant after deleting row $i$ and column $j$. The cofactor is $C_{ij} = (-1)^{i+j}M_{ij}$. The adjoint is the transpose of the matrix of cofactors, and $A^{-1} = \frac{1}{\det A}\operatorname{adj}A$.

**Q. When is a system consistent? Homogeneous?**
Consistent means it has at least one solution, i.e. $\operatorname{rank}A = \operatorname{rank}[A\mid\mathbf b]$. A homogeneous system $A\mathbf x = \mathbf 0$ is always consistent (the trivial solution $\mathbf x = \mathbf 0$); it has non-trivial solutions iff there is a free variable.

**Q. Basic vs free variable.**
A basic variable matches a pivot column; a free variable matches a column with no pivot and can take any real value.

**Q. One-to-one and onto.**
$T$ is one-to-one if different inputs give different outputs, equivalently $\ker T = \{\mathbf 0\}$. $T$ is onto if every vector of $W$ is an output, equivalently $\operatorname{rank} = \dim W$. Both together: an **isomorphism**.

**True/false rules that came up in quizzes** (the full bank of 50 with reasons is in [file 06, Part B](06-practice-and-past-papers.md#part-b-truefalse-bank)):
- Multiplying a row by **any** real number is a row operation → **False** (must be non-zero).
- $(AB)^{-1} = A^{-1}B^{-1}$ → **False** (it is $B^{-1}A^{-1}$).
- A homogeneous system can be inconsistent → **False**.
- $\mathbf 0$ can be an eigenvector → **False**. $0$ can be an eigenvalue → **True** (when $A$ is singular).
- Any 4 vectors in $\mathbb R^3$ are dependent → **True**. $\dim P_3 = 3$ → **False** (4).
- A set containing $\mathbf 0$ is independent → **False**.
- Rank + nullity = number of rows → **False** (columns).

---

## 5. Study plan

The finals date sheet was not out on 22 Dec 2026. Use the plan that fits the days you have. Work on paper, with a pen, every time. Reading alone will not get marks.

### If you only have 2 hours

| Time | Do this |
|---|---|
| 0:00–0:15 | Section 2 (five basic skills). Do one 3×3 determinant yourself. |
| 0:15–0:45 | **T1 eigenvalues.** Copy the worked answer by hand, then do Practice 1(a) and 1(b) without looking. |
| 0:45–1:10 | **T2 linear transformations.** Copy the linearity proof once. Learn the table of rotation/reflection/scaling/shear. Do Practice 2(a) and 2(c). |
| 1:10–1:35 | **T3 determinant/adjoint/inverse.** Copy the worked answer, especially the inverse by row operations. |
| 1:35–1:55 | **T4 REF and solutions.** Copy the worked answer. |
| 1:55–2:00 | Read the last-night page (section 6). |

### Full plan (5 days, about 4 hours a day)

| Day | Morning (2 h) | Evening (2 h) |
|---|---|---|
| 1 | Section 2 skills + T4 (REF, rank, systems). Then the midterm Q2 in [file 06](06-practice-and-past-papers.md) on paper with a timer. | T3 (minors to inverse). Midterm Q1 in file 06 on paper. Mark both against the solutions. |
| 2 | T5 span/independence/basis. Then PP05 Q1, 2, 6, 7, 8, 10 yourself; check with [file 08](08-problem-sheets-pp05-pp07.md). | T9 subspaces and T8 kernel/range. Practice 5, 8, 9 at the end of this file. |
| 3 | T2 linear transformations. Then PP06 Q1–Q4 yourself; check with file 08. | T1 eigenvalues. Then PP07 Q2, Q3, Q5 yourself; check with file 08. |
| 4 | T6 Cayley–Hamilton and T7 diagonalization. Practice 6 and 7. | All **hard (tricky)** questions in section 8, then anything in section 7 you got wrong. Then the 50 true/false in file 06 Part B. |
| 5 | The **mock final** in [file 06, Part D](06-practice-and-past-papers.md#part-d-mock-final-paper): 120 minutes, closed book. | Mark it. Redo every part you lost marks on. Read section 4 (definitions) and section 6 before you sleep. |

**3 days instead of 5:** Day 1 = days 1 and 2 above (skip T9). Day 2 = day 3 plus T6. Day 3 = mock final in the morning, mistakes and section 6 at night.

**Exam day:** read the whole paper first. Start with the question you are surest about (for most students, the eigenvalue or determinant question). Write every step. Leave 10 minutes at the end to check with $A\mathbf x = \lambda\mathbf x$, $AA^{-1} = I$, trace = sum of eigenvalues.

---

## 6. Last-night revision page

**Determinants and inverse**
- $2\times2$: $ad - bc$. Inverse $\frac1{ad-bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix}$.
- $C_{ij} = (-1)^{i+j}M_{ij}$, chessboard $+-+$. adj = cofactors **transposed**. $A^{-1} = \frac{\operatorname{adj}A}{\det A}$.
- Inverse by row operations: $[A\mid I]\to[I\mid A^{-1}]$. Always verify $AA^{-1} = I$.
- $\det A = 0$ ⟺ singular ⟺ no inverse ⟺ rows dependent.

**Systems and rank**
- REF: staircase of leading 1s. RREF: zeros above pivots too. Rank = number of pivots.
- Inconsistent ⟺ a row $[0\ \dots\ 0\mid c]$, $c\ne0$. Free variable ⟹ infinitely many solutions (if consistent).
- Homogeneous: always consistent; non-trivial solutions ⟺ free variable ⟺ $\det A = 0$ (square case).

**Span, independence, basis**
- Vectors (or coefficients of polynomials/matrices) as columns. Square: $\det\ne0$ ⟹ basis.
- More vectors than dimension ⟹ dependent. Fewer ⟹ cannot span.
- $\dim\mathbb R^n = n$, $\dim P_n = n+1$, $\dim M_{m,n} = mn$.

**Linear transformations**
- Linear: $T(\mathbf u+\mathbf v) = T\mathbf u + T\mathbf v$, $T(c\mathbf u) = cT\mathbf u$. Prove with general vectors. $T(\mathbf 0)\ne\mathbf 0$ ⟹ not linear.
- Standard matrix: columns are $T(\mathbf e_1), T(\mathbf e_2), \dots$.
- Area × $|\det A|$; $\det A < 0$ ⟹ orientation flips.
- Rotation $\begin{bmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{bmatrix}$; reflection in $x$-axis $\operatorname{diag}(1,-1)$; shear $\begin{bmatrix}1&k\\0&1\end{bmatrix}$.
- Kernel: solve $A\mathbf x = \mathbf 0$. Range: original pivot columns. rank + nullity = columns.
- One-to-one ⟺ kernel $=\{\mathbf 0\}$. Onto ⟺ rank = dim of output space. $T_2\circ T_1 \to A_2A_1$.

**Eigenvalues**
- Solve $\det(\lambda I - A) = 0$. For each $\lambda$, solve $(\lambda I - A)\mathbf x = \mathbf 0$. Eigenvector $\ne\mathbf 0$.
- Check: $A\mathbf x = \lambda\mathbf x$; sum of eigenvalues = trace; product = $\det A$.
- Triangular/diagonal: eigenvalues = diagonal entries.
- Eigenvalues of $A^k$: $\lambda^k$; of $A^{-1}$: $1/\lambda$; of $A + cI$: $\lambda + c$.

**Cayley–Hamilton**
- $2\times2$: $p(\lambda) = \lambda^2 - (\operatorname{tr}A)\lambda + \det A$, and $A^2 - (\operatorname{tr}A)A + (\det A)I = O$.
- Inverse: isolate the $I$ term, factor out $A$. Powers: replace $A^2$ repeatedly.

**Diagonalization**
- $P$ = eigenvectors as columns, $D$ = eigenvalues in the same order, $P^{-1}AP = D$. Check with $AP = PD$.
- Distinct eigenvalues ⟹ diagonalizable. Repeated ⟹ count eigenvectors.
- $A^n = PD^nP^{-1}$.

**On the paper:** write every row operation on the arrow. Use the method the question names. Box each final answer. Verify at the end.

---

## 7. Practice questions with answers

Do these on paper first. Answers are under each topic's questions.

**Practice 1 (eigenvalues, T1).**
(a) Find the eigenvalues and eigenvectors of $\begin{bmatrix}2&1\\1&2\end{bmatrix}$.
(b) Find the characteristic polynomial, eigenvalues and eigenvectors of $\begin{bmatrix}2&0&0\\0&3&4\\0&4&9\end{bmatrix}$.
(c) Show that $(1,1)$ is an eigenvector of $\begin{bmatrix}4&1\\2&3\end{bmatrix}$ and give its eigenvalue.

> (a) $\lambda^2 - 4\lambda + 3 = (\lambda-3)(\lambda-1)$. $\lambda = 3$: $(1,1)$. $\lambda = 1$: $(1,-1)$.
> (b) $(\lambda-2)\big[(\lambda-3)(\lambda-9) - 16\big] = (\lambda-2)(\lambda-1)(\lambda-11)$. $\lambda = 2$: $(1,0,0)$. $\lambda = 1$: $(0,-2,1)$. $\lambda = 11$: $(0,1,2)$.
> (c) $A(1,1) = (5,5) = 5(1,1)$, so $\lambda = 5$.

**Practice 2 (linear transformations, T2).**
(a) Is $T(x,y) = (x+y,\ y+1)$ linear?
(b) $T(x,y,z) = (x-y,\ y+z)$. Find the standard matrix, a basis for $\ker T$, the rank and nullity. Is $T$ one-to-one? Onto?
(c) $T(x,y) = (x+y,\ x-y)$. Find the image of $(2,3)$ and the pre-image of $(4,2)$. What happens to the area of a shape?

> (a) **Not linear:** $T(0,0) = (0,1) \ne (0,0)$.
> (b) $A = \begin{bmatrix}1&-1&0\\0&1&1\end{bmatrix}$, RREF $\begin{bmatrix}1&0&1\\0&1&1\end{bmatrix}$. $\ker T = \operatorname{span}\{(-1,-1,1)\}$, nullity 1, rank 2. Rank–nullity $2+1 = 3$ ✓. Onto (rank $2 = \dim\mathbb R^2$), not one-to-one.
> (c) $T(2,3) = (5,-1)$. Pre-image: $x + y = 4$, $x - y = 2$ → $(3,1)$. $\det = -2$: area doubles and orientation flips.

**Practice 3 (determinant, adjoint, inverse, T3).** For $A = \begin{bmatrix}2&1&0\\1&0&1\\0&1&2\end{bmatrix}$ find the minors, cofactors, $\det A$, $\operatorname{adj}A$ and $A^{-1}$.

> Minors $\begin{bmatrix}-1&2&1\\2&4&2\\1&2&-1\end{bmatrix}$; cofactors $\begin{bmatrix}-1&-2&1\\-2&4&-2\\1&-2&-1\end{bmatrix}$.
> $\det A = 2(-1) + 1(-2) + 0(1) = -4$. $\operatorname{adj}A = \begin{bmatrix}-1&-2&1\\-2&4&-2\\1&-2&-1\end{bmatrix}$ (symmetric, so the transpose looks the same).
> $A^{-1} = -\tfrac14\operatorname{adj}A = \begin{bmatrix}\tfrac14&\tfrac12&-\tfrac14\\\tfrac12&-1&\tfrac12\\-\tfrac14&\tfrac12&\tfrac14\end{bmatrix}$.

**Practice 4 (systems, T4).**
(a) Solve $x + 2y + z = 4$, $2x + 5y + 3z = 9$, $x + 3y + 2z = 5$.
(b) Does $\begin{bmatrix}1&1&1\\2&3&1\\3&4&0\end{bmatrix}\mathbf x = \mathbf 0$ have non-trivial solutions?

> (a) RREF $\left[\begin{array}{ccc|c}1&0&-1&2\\0&1&1&1\\0&0&0&0\end{array}\right]$. Consistent, $z = t$ free: $x = 2 + t$, $y = 1 - t$, $z = t$ (infinitely many).
> (b) $\det = -2 \ne 0$, rank 3, no free variable: **only the trivial solution**.

**Practice 5 (span, independence, basis, T5).**
(a) Is $\{(1,1,0),\ (0,1,1),\ (1,2,1)\}$ independent?
(b) Is $\{1+x,\ 1-x,\ x^2\}$ a basis for $P_2$?
(c) Is $\begin{bmatrix}2&5\\3&2\end{bmatrix}$ a linear combination of $A = \begin{bmatrix}1&1\\0&1\end{bmatrix}$ and $B = \begin{bmatrix}0&1\\1&0\end{bmatrix}$?

> (a) **Dependent:** $(1,2,1) = (1,1,0) + (0,1,1)$ (the $3\times3$ determinant is 0).
> (b) Coefficient columns $(1,1,0), (1,-1,0), (0,0,1)$: $\det = -2 \ne 0$ → independent, 3 vectors in a 3-dimensional space → **basis**.
> (c) $aA + bB$: entry $(1,1)$ gives $a = 2$; entry $(2,1)$ gives $b = 3$; entry $(1,2)$: $a + b = 5$ ✓; entry $(2,2)$: $a = 2$ ✓. **Yes**, $2A + 3B$.

**Practice 6 (Cayley–Hamilton, T6).** For $A = \begin{bmatrix}2&1\\1&3\end{bmatrix}$, verify Cayley–Hamilton and find $A^{-1}$ and $A^3$.

> $p(\lambda) = \lambda^2 - 5\lambda + 5$. $A^2 = \begin{bmatrix}5&5\\5&10\end{bmatrix}$ and $A^2 - 5A + 5I = O$ ✓.
> $A^{-1} = \tfrac15(5I - A) = \begin{bmatrix}\tfrac35&-\tfrac15\\-\tfrac15&\tfrac25\end{bmatrix}$. $A^3 = 5A^2 - 5A = 20A - 25I = \begin{bmatrix}15&20\\20&35\end{bmatrix}$.

**Practice 7 (diagonalization, T7).** Which are diagonalizable? (a) $\begin{bmatrix}1&1\\0&2\end{bmatrix}$ (b) $\begin{bmatrix}2&1\\0&2\end{bmatrix}$

> (a) **Yes:** triangular, eigenvalues $1, 2$ distinct. $P = \begin{bmatrix}1&1\\0&1\end{bmatrix}$, $D = \operatorname{diag}(1,2)$.
> (b) **No:** $\lambda = 2$ twice, only one independent eigenvector $(1,0)$.

**Practice 8 (rank–nullity, T8).** For $A = \begin{bmatrix}1&1&1&1\\1&2&3&4\end{bmatrix}$ find bases for the row space, column space and null space, and verify rank–nullity.

> RREF $\begin{bmatrix}1&0&-1&-2\\0&1&2&3\end{bmatrix}$, rank 2. Row space $\{(1,0,-1,-2),(0,1,2,3)\}$. Column space (original columns 1, 2) $\{(1,1),(1,2)\}$, which is all of $\mathbb R^2$. Null space $\{(1,-2,1,0),(2,-3,0,1)\}$, nullity 2. $2 + 2 = 4$ ✓.

**Practice 9 (subspaces, T9).** Which are subspaces? (a) $\{(x,y): y = 3x\}$ (b) $\{(x,y): y = 3x + 1\}$ (c) all $2\times2$ matrices with determinant 0.

> (a) **Yes** (a line through the origin; check the three conditions with general vectors).
> (b) **No:** $(0,0)$ is not in it.
> (c) **No:** $\begin{bmatrix}1&0\\0&0\end{bmatrix}$ and $\begin{bmatrix}0&0\\0&1\end{bmatrix}$ both have determinant 0, but their sum $I$ has determinant 1.

More practice: 30 problems in [file 06, Part C](06-practice-and-past-papers.md#part-c-30-practice-problems-by-type) and the [mock final](06-practice-and-past-papers.md#part-d-mock-final-paper).

## 8. Easy, medium and hard questions by topic

Teachers set papers so that marks spread students out: **easy** parts that every prepared student gets, **medium** parts that average students get, and **hard or tricky** parts that only toppers get. To score full marks you need all three. The easy and medium parts are most of the paper, so secure them first. Then practise the hard ones, because each one hides a trap that is easy to spot once you have seen it.

For every hard question below, **"The trap"** says what most students get wrong, and **"How a topper spots it"** says the habit that catches it.

Try each question on paper before reading the answer.

### Eigenvalues and eigenvectors (T1)

**Easy.** Find the eigenvalues of $A = \begin{bmatrix}3&5&1\\0&-2&4\\0&0&7\end{bmatrix}$.

> $A$ is upper triangular, so its eigenvalues are the diagonal entries: $3,\ -2,\ 7$. (No determinant needed: $\det(\lambda I - A) = (\lambda-3)(\lambda+2)(\lambda-7)$.)

**Medium.** Find the eigenvalues and eigenvectors of $A = \begin{bmatrix}2&2\\1&3\end{bmatrix}$.

> $\det(\lambda I - A) = (\lambda-2)(\lambda-3) - 2 = \lambda^2 - 5\lambda + 4 = (\lambda-1)(\lambda-4)$.
> $\lambda = 4$: $4I - A = \begin{bmatrix}2&-2\\-1&1\end{bmatrix}$ → $x_1 = x_2$ → $(1,1)$.
> $\lambda = 1$: $I - A = \begin{bmatrix}-1&-2\\-1&-2\end{bmatrix}$ → $x_1 = -2x_2$ → $(-2,1)$.
> Check: $A(1,1) = (4,4)$ ✓, $A(-2,1) = (-2,1)$ ✓.

**Hard (tricky).** A $3\times3$ matrix $A$ has eigenvalues $1, 2, 4$. Find (a) $\det A$ and $\operatorname{tr}A$, (b) the eigenvalues of $A^{-1}$ and of $A^2 - 3A + I$, (c) $\det(A^2 - 3A + I)$. (d) Is $A - 2I$ invertible?

> (a) $\det A = 1\cdot2\cdot4 = 8$, $\operatorname{tr}A = 1+2+4 = 7$.
> (b) If $A\mathbf x = \lambda\mathbf x$ then $A^{-1}\mathbf x = \tfrac1\lambda\mathbf x$ and $(A^2 - 3A + I)\mathbf x = (\lambda^2 - 3\lambda + 1)\mathbf x$.
> $A^{-1}$: $1,\ \tfrac12,\ \tfrac14$. $\ A^2 - 3A + I$: $1-3+1 = -1$, $4-6+1 = -1$, $16-12+1 = 5$, so $-1,\ -1,\ 5$.
> (c) The determinant is the product of the eigenvalues: $(-1)(-1)(5) = 5$.
> (d) **No.** $2$ is an eigenvalue of $A$, so $0$ is an eigenvalue of $A - 2I$, so $\det(A - 2I) = 0$.

**The trap:** students try to find $A$ itself. You can't, and you don't need to. **How a topper spots it:** whenever a question gives eigenvalues but no matrix, the answer comes from the rules "same eigenvector, apply the same formula to $\lambda$", "det = product", "trace = sum".

**Second trap to know:** $\begin{bmatrix}0&-1\\1&0\end{bmatrix}$ gives $\lambda^2 + 1 = 0$, which has **no real eigenvalues**. Write "no real eigenvalues" rather than forcing an answer. (It is a 90° rotation: no direction stays the same.)

### Linear transformations (T2)

**Easy.** $T(x,y) = (3x,\ x - y)$. Write its standard matrix and find $T(2,5)$.

> $A = \begin{bmatrix}3&0\\1&-1\end{bmatrix}$, $T(2,5) = (6,\ 2-5) = (6,-3)$.

**Medium.** (a) Is $T(x,y) = (x+y,\ xy)$ linear? (b) For $T(x,y,z) = (x+y,\ y+z)$, find all pre-images of $(1,2)$.

> (a) **Not linear.** Counterexample: $T(2(1,1)) = T(2,2) = (4,4)$, but $2T(1,1) = 2(2,1) = (4,2)$. They differ.
> (b) $x + y = 1$, $y + z = 2$. Let $y = t$: $x = 1 - t$, $z = 2 - t$. Pre-images: $(1-t,\ t,\ 2-t)$ for every $t$, infinitely many (a whole line).

**Hard (tricky).** $T:\mathbb R^2\to\mathbb R^2$ is linear with $T(1,1) = (3,1)$ and $T(1,-1) = (1,3)$. Find $T(4,2)$ and the standard matrix of $T$.

> Write $(4,2) = a(1,1) + b(1,-1)$: $a + b = 4$, $a - b = 2$, so $a = 3$, $b = 1$.
> By linearity, $T(4,2) = 3T(1,1) + 1\cdot T(1,-1) = 3(3,1) + (1,3) = (10,6)$.
> For the standard matrix you need $T(1,0)$ and $T(0,1)$: $(1,0) = \tfrac12(1,1) + \tfrac12(1,-1)$, so $T(1,0) = \tfrac12(3,1) + \tfrac12(1,3) = (2,2)$. $\ (0,1) = \tfrac12(1,1) - \tfrac12(1,-1)$, so $T(0,1) = \tfrac12(3,1) - \tfrac12(1,3) = (1,-1)$.
> $$A = \begin{bmatrix}2&1\\2&-1\end{bmatrix}.$$ Check: $A(4,2) = (8+2,\ 8-2) = (10,6)$ ✓, $A(1,1) = (3,1)$ ✓.

**The trap:** putting $(3,1)$ and $(1,3)$ straight in as the columns. Columns are the images of $(1,0)$ and $(0,1)$ only. **How a topper spots it:** the inputs given are not $(1,0)$ and $(0,1)$, so first write the input you want as a combination of the given inputs.

**Second trap:** $T(x,y) = (x,\ |y|)$ looks linear but is not: $T(-1\cdot(0,1)) = (0,1)$ while $-T(0,1) = (0,-1)$. Absolute values, squares, products of variables and added constants all break linearity.

### Determinant, adjoint, inverse (T3)

**Easy.** Find $\det A$ and $A^{-1}$ for $A = \begin{bmatrix}2&3\\1&4\end{bmatrix}$.

> $\det A = 8 - 3 = 5$. $A^{-1} = \frac15\begin{bmatrix}4&-3\\-1&2\end{bmatrix}$ (swap the diagonal, change the sign of the other two, divide by det).

**Medium.** Evaluate $\begin{vmatrix}1&0&2&0\\3&1&0&0\\0&0&1&0\\2&0&4&5\end{vmatrix}$.

> Column 4 has only one non-zero entry, the $5$ in position $(4,4)$ (sign $+$). So $\det = 5\begin{vmatrix}1&0&2\\3&1&0\\0&0&1\end{vmatrix}$. Expand that along row 3: $1\cdot\begin{vmatrix}1&0\\3&1\end{vmatrix} = 1$. Answer: $\det = 5\cdot1 = 5$.

**Hard (tricky).** $A$ is $3\times3$ with $\det A = -2$. Find $\det(2A)$, $\det(A^{-1})$, $\det(\operatorname{adj}A)$ and $\det(3A^TA^{-1})$.

> $\det(2A) = 2^3\det A = -16$. $\ \det(A^{-1}) = \tfrac1{-2} = -\tfrac12$. $\ \det(\operatorname{adj}A) = (\det A)^{n-1} = (-2)^2 = 4$.
> $\det(3A^TA^{-1}) = 3^3\cdot\det A^T\cdot\det A^{-1} = 27\cdot(-2)\cdot(-\tfrac12) = 27$.

**The trap:** writing $\det(2A) = 2\det A = -4$. Multiplying the whole matrix by 2 multiplies **every row** by 2, so the determinant gets $2\times2\times2$. **How a topper spots it:** a number in front of a whole matrix always becomes (number)$^n$, where $n$ is the size.

### Systems, REF and rank (T4)

**Easy.** Solve $x + y = 5$, $2x - y = 1$.

> Add the equations: $3x = 6$, $x = 2$, then $y = 3$. Check: $4 - 3 = 1$ ✓.

**Medium.** A system reduces to $\left[\begin{array}{ccc|c}1&2&3&4\\0&1&2&5\\0&0&0&c\end{array}\right]$. How many solutions are there when $c = 0$ and when $c = 3$?

> $c = 3$: the last row says $0 = 3$, so **no solution** (inconsistent).
> $c = 0$: consistent, 2 pivots but 3 unknowns, so one free variable and **infinitely many** solutions.

**Hard (tricky).** For which $k$ does the system $x + y + kz = 0$, $x + ky + z = 0$, $kx + y + z = 0$ have non-trivial solutions?

> It is homogeneous with a square coefficient matrix, so it has non-trivial solutions exactly when $\det = 0$.
> $$\begin{vmatrix}1&1&k\\1&k&1\\k&1&1\end{vmatrix} = 1(k-1) - 1(1-k) + k(1-k^2) = 2(k-1) - k(k-1)(k+1) = -(k-1)^2(k+2).$$
> So $\det = 0$ when **$k = 1$ or $k = -2$**. For any other $k$ only the trivial solution exists.

**The traps:** (1) answering "for some $k$ there is no solution". A homogeneous system **always** has the trivial solution, so it is never inconsistent. (2) Expanding and getting a cubic you cannot solve. **How a topper spots it:** take out the common factor $(k-1)$ before multiplying out, and always test the obvious values ($k = 1$ makes all rows equal).

### Span, independence, basis (T5)

**Easy.** Is $\{(1,2),\ (3,6)\}$ a basis of $\mathbb R^2$?

> **No.** $(3,6) = 3(1,2)$, so the set is dependent and only spans a line.

**Medium.** Is $\{1 + x,\ 2x + x^2,\ 1 - x^2\}$ a basis of $P_2$?

> Coefficient columns (constant, $x$, $x^2$): $(1,1,0)$, $(0,2,1)$, $(1,0,-1)$.
> $\det\begin{bmatrix}1&0&1\\1&2&0\\0&1&-1\end{bmatrix} = 1(-2-0) - 0 + 1(1-0) = -1 \ne 0$. Independent, 3 vectors in a 3-dimensional space: **basis**.

**Hard (tricky).** For which real $k$ is $\{(1,k,0),\ (0,1,k),\ (k,0,1)\}$ a basis of $\mathbb R^3$?

> Columns: $\det\begin{bmatrix}1&0&k\\k&1&0\\0&k&1\end{bmatrix} = 1(1 - 0) - 0 + k(k^2 - 0) = 1 + k^3$.
> Basis $\iff 1 + k^3 \ne 0 \iff k \ne -1$. ($1 + k^3 = (k+1)(k^2 - k + 1)$, and $k^2 - k + 1$ has no real roots.)
> So it is a basis for **every real $k$ except $k = -1$**.

**The trap:** stopping at "$k^3 = -1$" without the real answer, or listing complex roots. **How a topper spots it:** the question says "real $k$", so solve only over the reals, and factor $1 + k^3$ to prove nothing else works.

**Second trap:** "Are these 4 vectors in $\mathbb R^3$ independent?" Answer **no** immediately: more vectors than the dimension are always dependent. No calculation needed, but write the reason.

### Cayley–Hamilton (T6)

**Easy.** Write the characteristic equation of $A = \begin{bmatrix}3&1\\2&2\end{bmatrix}$ and state what Cayley–Hamilton says.

> $\lambda^2 - (\operatorname{tr}A)\lambda + \det A = \lambda^2 - 5\lambda + 4 = 0$. Cayley–Hamilton: $A^2 - 5A + 4I = O$.

**Medium.** Use it to find $A^{-1}$.

> $A^2 - 5A = -4I \Rightarrow A(A - 5I) = -4I \Rightarrow A^{-1} = \tfrac14(5I - A) = \tfrac14\begin{bmatrix}2&-1\\-2&3\end{bmatrix} = \begin{bmatrix}\tfrac12&-\tfrac14\\-\tfrac12&\tfrac34\end{bmatrix}$.

**Hard (tricky).** Use Cayley–Hamilton to find $A^5$ without multiplying $A$ by itself five times.

> $A^2 = 5A - 4I$.
> $A^3 = 5A^2 - 4A = 5(5A - 4I) - 4A = 21A - 20I$.
> $A^4 = 21A^2 - 20A = 21(5A - 4I) - 20A = 85A - 84I$.
> $A^5 = 85A^2 - 84A = 85(5A - 4I) - 84A = 341A - 340I = \begin{bmatrix}683&341\\682&342\end{bmatrix}$.

**The trap:** replacing $A^2$ once and then multiplying matrices anyway, which takes long and invites slips. **How a topper spots it:** every power reduces to "number × $A$ + number × $I$"; only the last line needs the actual matrix.

### Diagonalization (T7)

**Easy.** Is $\begin{bmatrix}1&2\\0&3\end{bmatrix}$ diagonalizable?

> **Yes.** Triangular, eigenvalues $1$ and $3$ are distinct.

**Medium.** Diagonalize $A = \begin{bmatrix}5&-2\\-2&2\end{bmatrix}$.

> $\lambda^2 - 7\lambda + 6 = (\lambda-1)(\lambda-6)$.
> $\lambda = 1$: $I - A = \begin{bmatrix}-4&2\\2&-1\end{bmatrix}$ → $x_2 = 2x_1$ → $(1,2)$.
> $\lambda = 6$: $6I - A = \begin{bmatrix}1&2\\2&4\end{bmatrix}$ → $x_1 = -2x_2$ → $(-2,1)$.
> $P = \begin{bmatrix}1&-2\\2&1\end{bmatrix}$, $D = \begin{bmatrix}1&0\\0&6\end{bmatrix}$. Check $AP = \begin{bmatrix}1&-12\\2&6\end{bmatrix} = PD$ ✓.

**Hard (tricky).** Which of these is diagonalizable? $A = \begin{bmatrix}2&0&0\\1&2&0\\0&0&3\end{bmatrix}$, $\ B = \begin{bmatrix}2&0&0\\0&2&0\\1&0&3\end{bmatrix}$.

> Both are triangular with eigenvalues $2, 2, 3$, so you must count eigenvectors for $\lambda = 2$.
> $A$: $A - 2I = \begin{bmatrix}0&0&0\\1&0&0\\0&0&1\end{bmatrix}$ has rank 2, so only $3 - 2 = 1$ eigenvector for $\lambda = 2$. **Not diagonalizable.**
> $B$: $B - 2I = \begin{bmatrix}0&0&0\\0&0&0\\1&0&1\end{bmatrix}$ has rank 1, so $3 - 1 = 2$ eigenvectors, $(0,1,0)$ and $(-1,0,1)$. With $(0,0,1)$ for $\lambda = 3$ that makes 3. **Diagonalizable.**

**The trap:** "triangular, so diagonalizable" (wrong when an eigenvalue repeats), or "repeated eigenvalue, so not diagonalizable" (wrong for $B$). **How a topper spots it:** for each repeated eigenvalue, number of eigenvectors $= n - \operatorname{rank}(A - \lambda I)$. Compare it with how many times the eigenvalue repeats.

### Kernel, range, rank–nullity (T8)

**Easy.** $T(x,y) = (x, 0)$. Describe the kernel and the range.

> Kernel: all $(0,y)$, the $y$-axis (nullity 1). Range: all $(x,0)$, the $x$-axis (rank 1). $1 + 1 = 2$ ✓.

**Medium.** $A$ is a $4\times6$ matrix of rank 3. What is the nullity? How many free variables does $A\mathbf x = \mathbf 0$ have?

> Nullity $= 6 - 3 = 3$ (columns minus rank), so **3 free variables**.

**Hard (tricky).** (a) Can a linear $T:\mathbb R^4\to\mathbb R^2$ be one-to-one? (b) Can a linear $T:\mathbb R^2\to\mathbb R^3$ be onto? (c) $A$ is $5\times7$ and $A\mathbf x = \mathbf 0$ has 3 free variables. Does $A\mathbf x = \mathbf b$ have a solution for every $\mathbf b$ in $\mathbb R^5$?

> (a) **No.** Rank $\le 2$, so nullity $\ge 4 - 2 = 2 > 0$; the kernel is not just $\{\mathbf 0\}$.
> (b) **No.** Rank $\le 2 < 3$, so the range cannot be all of $\mathbb R^3$.
> (c) Rank $= 7 - 3 = 4 < 5$, so the column space is not all of $\mathbb R^5$: **no**, some $\mathbf b$ have no solution.

**The trap:** using rows in rank–nullity ($5 - 3 = 2$ in (c)). **How a topper spots it:** nullity counts free variables, and variables match **columns**, so rank + nullity = columns, every time.

### Subspaces (T9)

**Easy.** Is $\{(x,y): y = 3x\}$ a subspace of $\mathbb R^2$? **Yes**: a line through the origin (show the three conditions).

**Medium.** Is $\{(x,y,z): x + y + z = 1\}$ a subspace? **No**: $(0,0,0)$ gives $0 \ne 1$.

**Hard (tricky).** Is $W = \{(x,y): xy = 0\}$ (the two axes) a subspace of $\mathbb R^2$?

> It contains $\mathbf 0$, and $c(x,y)$ still has $(cx)(cy) = c^2xy = 0$, so it passes two tests. But $(1,0)$ and $(0,1)$ are in $W$ while $(1,0) + (0,1) = (1,1)$ has $1\cdot1 = 1 \ne 0$. **Not a subspace.**

**The trap:** checking only the zero vector and scalar multiples. **How a topper spots it:** test all three conditions, and for addition pick two vectors from *different* parts of the set.

---

## 9. What this guide could not check

- **The final's pattern and marks are not known.** No past final from this teacher was found. The ranking uses last year's midterm (the only past paper), the problem sheets PP05–PP07, the quiz topics and the lecture list.
- **Problem sheets PP03 and PP04 were never seen** (no longer available in the WhatsApp group). They probably covered vector spaces and subspaces (topics between PP02 and PP05), so T9 may matter more than ranked here.
- **Lectures 18–19** (span and independence) were not in the Drive; PP05 covers the same topics.
- Orthogonality, Gram–Schmidt and least squares are **not** in the lecture list, so they are left out. If the teacher mentions them before the final, ask in the class group.
