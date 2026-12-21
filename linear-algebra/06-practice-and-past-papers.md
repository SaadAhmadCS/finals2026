# 6. Practice: last year's midterm solved, the true/false bank, 30 problems by type, and a mock final

Work each problem on paper first, then compare. The teacher marks method, not just the answer ("No credit will be given for answers without showing the justified work"), so copy the *layout* of these solutions: state the method, show every row operation, box the answer, and verify.

Every answer here is checked by [`verify/verify.py`](verify/verify.py).

**Contents**

- [Part A: Spring 2026 midterm, fully solved](#part-a-spring-2026-midterm-same-teacher-fully-solved)
- [Part B: True/false bank (28 statements)](#part-b-truefalse-bank)
- [Part C: 30 practice problems by type](#part-c-30-practice-problems-by-type)
- [Part D: Mock final paper](#part-d-mock-final-paper) and [answers](#part-d-answers)

---

## Part A: Spring 2026 midterm (same teacher), fully solved

The paper (25 marks, 120 minutes) had two long questions. Expect the final to look like this, with the post-midterm chapters added.

### Q1. $A = \begin{bmatrix}4&8&4\\3&1&3\\14&4&6\end{bmatrix}$

**(1) Minors (9 marks).**

$M_{11} = \begin{vmatrix}1&3\\4&6\end{vmatrix} = 6-12 = -6$, $M_{12} = \begin{vmatrix}3&3\\14&6\end{vmatrix} = 18-42 = -24$, $M_{13} = \begin{vmatrix}3&1\\14&4\end{vmatrix} = 12-14 = -2$

$M_{21} = \begin{vmatrix}8&4\\4&6\end{vmatrix} = 48-16 = 32$, $M_{22} = \begin{vmatrix}4&4\\14&6\end{vmatrix} = 24-56 = -32$, $M_{23} = \begin{vmatrix}4&8\\14&4\end{vmatrix} = 16-112 = -96$

$M_{31} = \begin{vmatrix}8&4\\1&3\end{vmatrix} = 24-4 = 20$, $M_{32} = \begin{vmatrix}4&4\\3&3\end{vmatrix} = 0$, $M_{33} = \begin{vmatrix}4&8\\3&1\end{vmatrix} = 4-24 = -20$

$$\text{Matrix of minors} = \begin{bmatrix}-6&-24&-2\\32&-32&-96\\20&0&-20\end{bmatrix}$$

**(2) Cofactors (4.5 marks)**, $C_{ij} = (-1)^{i+j}M_{ij}$:
$$\begin{bmatrix}-6&24&-2\\-32&-32&96\\20&0&-20\end{bmatrix}$$

**(3) Determinant (2 marks)**, row 1: $\det A = 4(-6) + 8(24) + 4(-2) = -24+192-8 = 160$.
(Column 2 check: $8(24) + 1(-32) + 4(0) = 160$ ✓.)

**(4) Adjoint (2 marks)** = transpose of the cofactors:
$$\operatorname{adj}A = \begin{bmatrix}-6&-32&20\\24&-32&0\\-2&96&-20\end{bmatrix}$$

**(5) Singular? (1.5 marks)** No: $\det A = 160 \ne 0$, so $A$ is non-singular (invertible).

**(6) $A^{-1}$ by elementary row operations (3 marks).**

$$\left[\begin{array}{ccc|ccc}4&8&4&1&0&0\\3&1&3&0&1&0\\14&4&6&0&0&1\end{array}\right]
\xrightarrow{\frac14R_1}
\left[\begin{array}{ccc|ccc}1&2&1&\frac14&0&0\\3&1&3&0&1&0\\14&4&6&0&0&1\end{array}\right]
\xrightarrow[R_3-14R_1]{R_2-3R_1}
\left[\begin{array}{ccc|ccc}1&2&1&\frac14&0&0\\0&-5&0&-\frac34&1&0\\0&-24&-8&-\frac72&0&1\end{array}\right]$$

$$\xrightarrow{-\frac15R_2}
\left[\begin{array}{ccc|ccc}1&2&1&\frac14&0&0\\0&1&0&\frac{3}{20}&-\frac15&0\\0&-24&-8&-\frac72&0&1\end{array}\right]
\xrightarrow[R_3+24R_2]{R_1-2R_2}
\left[\begin{array}{ccc|ccc}1&0&1&-\frac1{20}&\frac25&0\\0&1&0&\frac{3}{20}&-\frac15&0\\0&0&-8&\frac1{10}&-\frac{24}5&1\end{array}\right]$$

$$\xrightarrow{-\frac18R_3}
\left[\begin{array}{ccc|ccc}1&0&1&-\frac1{20}&\frac25&0\\0&1&0&\frac{3}{20}&-\frac15&0\\0&0&1&-\frac1{80}&\frac35&-\frac18\end{array}\right]
\xrightarrow{R_1-R_3}
\left[\begin{array}{ccc|ccc}1&0&0&-\frac3{80}&-\frac15&\frac18\\0&1&0&\frac{3}{20}&-\frac15&0\\0&0&1&-\frac1{80}&\frac35&-\frac18\end{array}\right]$$

$$A^{-1} = \begin{bmatrix}-\frac{3}{80}&-\frac15&\frac18\\\frac{3}{20}&-\frac15&0\\-\frac1{80}&\frac35&-\frac18\end{bmatrix} = \frac{1}{160}\begin{bmatrix}-6&-32&20\\24&-32&0\\-2&96&-20\end{bmatrix} = \frac{1}{\det A}\operatorname{adj}A\ \checkmark$$

**(7) Verify (3 marks).** Row 1 of $A$ times the columns of $A^{-1}$:
$4(-\tfrac3{80}) + 8(\tfrac3{20}) + 4(-\tfrac1{80}) = -\tfrac{12}{80}+\tfrac{96}{80}-\tfrac4{80} = 1$;
$4(-\tfrac15)+8(-\tfrac15)+4(\tfrac35) = 0$; $4(\tfrac18)+0+4(-\tfrac18) = 0$.
Do the same for rows 2 and 3 to get $AA^{-1} = I$, then $A^{-1}A = I$.

### Q2. $B = \begin{bmatrix}4&6&-1&2\\3&1&4&-5\\5&-1&5&4\end{bmatrix}$

**(1) Row-echelon form (6 marks).** Start by making a 1 in the corner with $R_1 - R_2$ (avoids fractions):

$$\xrightarrow{R_1-R_2}\begin{bmatrix}1&5&-5&7\\3&1&4&-5\\5&-1&5&4\end{bmatrix}
\xrightarrow[R_3-5R_1]{R_2-3R_1}\begin{bmatrix}1&5&-5&7\\0&-14&19&-26\\0&-26&30&-31\end{bmatrix}
\xrightarrow{14R_3-26R_2}\begin{bmatrix}1&5&-5&7\\0&-14&19&-26\\0&0&-74&242\end{bmatrix}$$

With leading 1s ($-\tfrac1{14}R_2$, $-\tfrac1{74}R_3$):
$$\text{REF} = \begin{bmatrix}1&5&-5&7\\0&1&-\frac{19}{14}&\frac{13}{7}\\0&0&1&-\frac{121}{37}\end{bmatrix}$$

**(2) Rank (2 marks):** 3 non-zero rows → $\operatorname{rank}B = 3$.

**(3) Pivots (3 marks):** the leading entries in positions $(1,1),(2,2),(3,3)$; pivot columns are **1, 2, 3**.

**(4) RREF (3 marks):** $R_2 + \tfrac{19}{14}R_3$, $R_1 + 5R_3$, then $R_1 - 5R_2$:
$$\begin{bmatrix}1&0&0&\frac{263}{74}\\0&1&0&-\frac{191}{74}\\0&0&1&-\frac{121}{37}\end{bmatrix}$$

**(5) As an augmented matrix, consistent? (1 mark):** yes. There is no row $[0\ 0\ 0\mid c]$ with $c\ne0$; the last column is not a pivot column ($\operatorname{rank}A = \operatorname{rank}[A\mid\mathbf b] = 3$).

**(6) All solutions (5 marks):** basic variables $x_1,x_2,x_3$; **no free variables**, so the solution is unique:
$$x_1 = \tfrac{263}{74},\quad x_2 = -\tfrac{191}{74},\quad x_3 = -\tfrac{121}{37}.$$

**(7) As a coefficient matrix of $B\mathbf x = \mathbf 0$ (5 marks):** 4 unknowns, pivots in columns 1–3, so $x_4 = t$ is free:
$x_1 = -\tfrac{263}{74}t$, $x_2 = \tfrac{191}{74}t$, $x_3 = \tfrac{121}{37}t$, $x_4 = t$.
Putting $t = 74s$ clears fractions: $\mathbf x = s(-263,\ 191,\ 242,\ 74)$, $s\ne0$ for non-trivial solutions.

---

## Part B: True/false bank

These 28 statements are from a class quiz paper (the photo in the shared folder also shows one student's marks; several of those marks are wrong, so go by this table).

| # | Statement (short) | Answer | Why |
|---|---|---|---|
| 1 | Square matrix with a pivot in every row is invertible | **T** | $n$ pivots in an $n\times n$ matrix |
| 2 | $A+B$ is defined if same number of rows **or** same number of columns | **F** | needs both |
| 3 | $A$ is $m\times n$, $B$ is $n\times p$ ⟹ $AB$ is $m\times p$ | **T** | |
| 4 | $AB$ defined ⟹ $BA$ defined and same size | **F** | $2\times3$ times $3\times4$ |
| 5 | $xy+z=2$ is a linear equation | **F** | product $xy$ |
| 6 | An $n$-tuple that satisfies the equation is a solution | **T** | definition |
| 7 | Free variables may take any real value | **T** | |
| 8 | Consistent ⟺ exactly one solution | **F** | consistent means at least one |
| 9 | Pivot in every column ⟹ $A\mathbf x=\mathbf 0$ has only the trivial solution | **T** | no free variable |
| 10 | Pivot column ↔ basic variable | **T** | |
| 11 | More pivot columns than rows ⟹ inconsistent | **F** | impossible: at most one pivot per row |
| 12 | Two equations whose graphs are parallel lines are consistent | **F** | distinct parallel lines never meet |
| 13 | Row-equivalent = obtainable by finitely many row operations | **T** | definition |
| 14 | Swapping rows changes the solution set | **F** | row operations never do |
| 15 | Multiplying a row by a real number is an elementary row operation | **F** | the number must be **non-zero** (trap) |
| 16 | Gaussian elimination aims for REF | **T** | |
| 17 | Gauss-Jordan goes on to RREF | **T** | |
| 18 | In REF each non-zero row starts with a leading 1 | **T** | in Larson's definition, which this course uses |
| 19 | In RREF entries above a leading 1 may be non-zero | **F** | they must be 0 |
| 20 | A row $[0\ 0\ 0\mid c]$, $c\ne0$ ⟹ inconsistent | **T** | |
| 21 | All-zero solution is called trivial | **T** | |
| 22 | A homogeneous system may be inconsistent | **F** | $\mathbf 0$ is always a solution |
| 23 | A square matrix can have two different inverses | **F** | inverse is unique |
| 24 | Cannot be reduced to $I$ ⟹ singular | **T** | |
| 25 | $(AB)^{-1} = A^{-1}B^{-1}$ | **F** | it is $B^{-1}A^{-1}$ |
| 26 | $AC = BC$ ⟹ $A = B$ | **F** | no cancellation unless $C$ is invertible |
| 27 | $A$ invertible ⟹ $\mathbf x = A^{-1}\mathbf b$ solves $A\mathbf x=\mathbf b$ | **T** | |
| 28 | Invertible coefficient matrix, yet infinitely many solutions | **F** | the solution is unique |

**More true/false for the post-midterm chapters** (write your own reason before reading mine):

| # | Statement | Answer | Why |
|---|---|---|---|
| 29 | Every vector space contains a zero vector | T | axiom 4 |
| 30 | The set of polynomials of degree exactly 3 is a vector space | F | not closed under addition |
| 31 | A set of vectors containing $\mathbf 0$ is linearly independent | F | always dependent |
| 32 | Any 4 vectors in $\mathbb R^3$ are dependent | T | more than $\dim$ |
| 33 | Any 3 vectors in $\mathbb R^3$ form a basis | F | only if independent |
| 34 | $\dim P_3 = 3$ | F | it is 4 |
| 35 | $\dim M_{2,3} = 6$ | T | |
| 36 | $\operatorname{rank}A + \operatorname{nullity}A$ = number of rows | F | number of **columns** |
| 37 | The column space of $A$ equals the column space of its RREF | F | row operations change the column space |
| 38 | $T(\mathbf 0) = \mathbf 0$ for every linear transformation | T | |
| 39 | $T(x) = x + 1$ is a linear transformation of $\mathbb R$ | F | $T(0) = 1$ |
| 40 | The kernel of $T: V\to W$ is a subspace of $W$ | F | it is a subspace of $V$ |
| 41 | $T$ is one-to-one iff $\ker T = \{\mathbf 0\}$ | T | |
| 42 | A linear $T:\mathbb R^4\to\mathbb R^3$ can be one-to-one | F | nullity $\ge 1$ |
| 43 | The standard matrix of $T_2\circ T_1$ is $A_1A_2$ | F | $A_2A_1$ |
| 44 | $0$ can be an eigenvalue | T | exactly when $A$ is singular |
| 45 | $\mathbf 0$ can be an eigenvector | F | eigenvectors are non-zero |
| 46 | Eigenvalues of a triangular matrix are its diagonal entries | T | |
| 47 | A matrix with a repeated eigenvalue is never diagonalizable | F | e.g. $I$, or 5.2 example 3 |
| 48 | $n$ distinct eigenvalues ⟹ diagonalizable | T | |
| 49 | Similar matrices have the same eigenvalues | T | same characteristic polynomial |
| 50 | Sum of eigenvalues = trace, product = determinant | T | |

---

## Part C: 30 practice problems by type

### Type 1. Systems of equations

**P1.** Solve by Gauss-Jordan: $2x+y-z = 8,\ -3x-y+2z=-11,\ -2x+y+2z=-3$.

> **Solution.** $\left[\begin{array}{ccc|c}2&1&-1&8\\-3&-1&2&-11\\-2&1&2&-3\end{array}\right]$. Use $R_1+R_2$ to get a leading $-1$: row 1 becomes $(-1,0,1\mid-3)$; multiply by $-1$: $(1,0,-1\mid3)$. Then $R_2+3R_1$: $(0,-1,-1\mid-2)$; $R_3+2R_1$: $(0,1,0\mid3)$. So $y = 3$, then $-3-z = -2 \Rightarrow z = -1$, then $x = 3+z = 2$.
> **Answer $(x,y,z) = (2, 3, -1)$.** Check equation 3: $-4+3-2 = -3$ ✓.

**P2.** Solve $x_1-x_2+2x_3-x_4=-1,\ 2x_1+x_2-2x_3-2x_4=-2,\ -x_1+2x_2-4x_3+x_4=1,\ 3x_1-3x_4=-3$.

> **Solution.** The RREF of the augmented matrix is $\left[\begin{array}{cccc|c}1&0&0&-1&-1\\0&1&-2&0&0\\0&0&0&0&0\\0&0&0&0&0\end{array}\right]$. Basic $x_1, x_2$; free $x_3 = s$, $x_4 = t$.
> **Answer:** $x_1 = -1+t,\ x_2 = 2s,\ x_3 = s,\ x_4 = t$, i.e. $\mathbf x = (-1,0,0,0)+s(0,2,1,0)+t(1,0,0,1)$.

**P3.** For which $k$ does $x+y-z=2,\ x+2y+z=3,\ x+y+(k^2-5)z=k$ have (a) no solution, (b) infinitely many, (c) exactly one?

> **Solution.** $\det A = \begin{vmatrix}1&1&-1\\1&2&1\\1&1&k^2-5\end{vmatrix}$. $R_3 - R_1$ gives row $(0,0,k^2-4)$, so $\det A = 1\cdot1\cdot(k^2-4) = (k-2)(k+2)$ after $R_2 - R_1$.
> Reduced system: $x+y-z=2,\ y+2z=1,\ (k^2-4)z = k-2$.
> - $k=-2$: last row $0 = -4$ → **(a) no solution**.
> - $k=2$: last row $0 = 0$ → **(b) infinitely many**: $z=t$, $y = 1-2t$, $x = 1+3t$.
> - $k\ne\pm2$: **(c) unique**, $z = \frac{1}{k+2}$.

**P4.** Find $A^{-1}$ by row operations, $A = \begin{bmatrix}2&1&1\\1&2&1\\1&1&2\end{bmatrix}$.

> **Solution.** Swap $R_1\leftrightarrow R_2$ for a leading 1, clear column 1, and continue to RREF on $[A\mid I]$.
> **Answer** $A^{-1} = \tfrac14\begin{bmatrix}3&-1&-1\\-1&3&-1\\-1&-1&3\end{bmatrix}$. Check row 1 of $A$ times column 1: $\tfrac14(6-1-1) = 1$ ✓.

### Type 2. Determinants, adjoint, Cramer

**P5.** For $A = \begin{bmatrix}2&-1&3\\1&0&2\\4&1&-1\end{bmatrix}$ find the matrix of minors, the cofactors, $\det A$, $\operatorname{adj}A$ and $A^{-1}$.

> **Minors** $\begin{bmatrix}-2&-9&1\\-2&-14&6\\-2&1&1\end{bmatrix}$ (e.g. $M_{11} = 0\cdot(-1) - 2\cdot1 = -2$, $M_{12} = 1(-1)-2(4) = -9$).
> **Cofactors** $\begin{bmatrix}-2&9&1\\2&-14&-6\\-2&-1&1\end{bmatrix}$.
> **$\det A$** (row 2, which has a zero): $1\cdot C_{21} + 0 + 2\cdot C_{23} = 2 - 12 = -10$.
> **$\operatorname{adj}A$** $=\begin{bmatrix}-2&2&-2\\9&-14&-1\\1&-6&1\end{bmatrix}$.
> **$A^{-1}$** $= -\tfrac1{10}\operatorname{adj}A = \begin{bmatrix}\tfrac15&-\tfrac15&\tfrac15\\-\tfrac9{10}&\tfrac75&\tfrac1{10}\\-\tfrac1{10}&\tfrac35&-\tfrac1{10}\end{bmatrix}$.

**P6.** Evaluate $\begin{vmatrix}2&1&3&1\\1&0&1&1\\0&2&1&0\\0&1&2&3\end{vmatrix}$ by row reduction.

> **Solution.** $R_1\leftrightarrow R_2$ (sign $-$): rows $(1,0,1,1),(2,1,3,1),(0,2,1,0),(0,1,2,3)$. $R_2-2R_1$: $(0,1,1,-1)$. $R_3-2R_2$: $(0,0,-1,2)$. $R_4-R_2$: $(0,0,1,4)$. $R_4+R_3$: $(0,0,0,6)$.
> Triangular: $1\cdot1\cdot(-1)\cdot6 = -6$; undo the swap: **$\det = 6$**.

**P7.** $A$ is $3\times3$ with $\det A = 5$. Find $\det(2A)$, $\det(A^T)$, $\det(A^{-1})$, $\det(A^3)$, $\det(-A)$, $\det(\operatorname{adj}A)$, and the determinant after swapping two rows.

> $2^3\cdot5 = 40$; $5$; $\tfrac15$; $125$; $(-1)^3\cdot5 = -5$; $(\det A)^{n-1} = 5^2 = 25$; $-5$.

**P8.** Solve by Cramer's rule: $2x-y+z=3,\ x+y-z=0,\ x+2y+3z=8$.

> $\det A = 15$, $\det A_1 = 15$, $\det A_2 = 12$, $\det A_3 = 27$.
> **$x = 1,\ y = \tfrac45,\ z = \tfrac95$.** Check equation 2: $1 + \tfrac45 - \tfrac95 = 0$ ✓.

### Type 3. Vector spaces and subspaces

**P9.** Which are subspaces? Prove or give a counterexample.
(a) $\{(x,y,z): z = 2x-y\}$ in $\mathbb R^3$ (b) $\{(x,y): xy\ge0\}$ in $\mathbb R^2$ (c) upper triangular $2\times2$ matrices (d) $\{p\in P_3: p(0) = 1\}$ (e) $\{(x,y,z): x = |y|\}$

> (a) **Yes.** It is $2x - y - z = 0$, homogeneous linear: $\mathbf 0$ is in it; if $z_1 = 2x_1-y_1$ and $z_2 = 2x_2-y_2$ then $z_1+z_2 = 2(x_1+x_2)-(y_1+y_2)$; and $cz_1 = 2(cx_1)-(cy_1)$.
> (b) **No.** $(1,0)$ and $(0,-1)$ are in it, but the sum $(1,-1)$ has $xy = -1 < 0$.
> (c) **Yes.** The zero matrix is upper triangular; sums and scalar multiples keep the zero below the diagonal.
> (d) **No.** The zero polynomial has $p(0) = 0 \ne 1$.
> (e) **No.** $(1,-1,0)$ is in it but $-1\cdot(1,-1,0) = (-1,1,0)$ has $x = -1 \ne |1|$.

**P10.** Is $\mathbf w$ a linear combination of $\mathbf v_1 = (1,2,-1)$, $\mathbf v_2 = (6,4,2)$? (a) $\mathbf w = (9,2,7)$ (b) $\mathbf w = (4,-1,8)$

> (a) $\left[\begin{array}{cc|c}1&6&9\\2&4&2\\-1&2&7\end{array}\right]\to\left[\begin{array}{cc|c}1&0&-3\\0&1&2\\0&0&0\end{array}\right]$: **yes**, $\mathbf w = -3\mathbf v_1+2\mathbf v_2$.
> (b) the reduction gives a row $[0\ 0\mid 1]$: **no**.

**P11.** Does $S$ span $\mathbb R^3$? (a) $\{(1,1,0),(0,1,1),(1,0,1)\}$ (b) $\{(1,2,3),(2,4,6),(0,0,1)\}$

> (a) Columns give $\det = 2\ne0$: **spans** (and is a basis). (b) $(2,4,6) = 2(1,2,3)$, rank 2: **does not span**; it spans the plane through $(1,2,3)$ and $(0,0,1)$.

**P12.** Independent or dependent? (a) $\{(1,-2,3),(5,6,-1),(3,2,1)\}$ (b) $\{1+x,\ x+x^2,\ 1+x^2\}$ in $P_2$

> (a) $\det\begin{bmatrix}1&5&3\\-2&6&2\\3&-1&1\end{bmatrix} = 0$ → **dependent**. Solving gives $c = t(-1,-1,2)$: $\mathbf v_1+\mathbf v_2 = 2\mathbf v_3$ (indeed $(6,4,2) = 2(3,2,1)$).
> (b) $c_1(1+x)+c_2(x+x^2)+c_3(1+x^2) = 0$ gives $c_1+c_3 = 0,\ c_1+c_2 = 0,\ c_2+c_3 = 0$, determinant $2\ne0$ → only the trivial solution → **independent** (and a basis of $P_2$).

**P13.** Find a basis and the dimension of the solution space of $x_1+2x_2-x_3+3x_4=0,\ 2x_1+4x_2-x_3+x_4=0$.

> RREF $\begin{bmatrix}1&2&0&-2\\0&0&1&-5\end{bmatrix}$; free $x_2 = s$, $x_4 = t$: $x_1 = -2s+2t$, $x_3 = 5t$.
> $\mathbf x = s(-2,1,0,0)+t(2,0,5,1)$. **Basis $\{(-2,1,0,0),(2,0,5,1)\}$, dimension 2.**

**P14.** For $A = \begin{bmatrix}1&2&1&0\\2&4&3&1\\3&6&4&1\end{bmatrix}$ find bases for the row space, column space and null space, and verify rank–nullity.

> RREF $\begin{bmatrix}1&2&0&-1\\0&0&1&1\\0&0&0&0\end{bmatrix}$, pivots in columns 1 and 3, **rank 2**.
> Row space: $\{(1,2,0,-1),(0,0,1,1)\}$. Column space (original columns 1, 3): $\{(1,2,3),(1,3,4)\}$.
> Null space: $x_2 = s$, $x_4 = t$, $x_1 = -2s+t$, $x_3 = -t$ → $\{(-2,1,0,0),(1,0,-1,1)\}$, **nullity 2**. $2+2 = 4$ columns ✓.

### Type 4. Linear transformations

**P15.** Linear or not? (a) $T(x,y,z) = (2x-y,\ 3z)$ (b) $T(x,y) = (x+y,\ xy)$ (c) $T: P_2\to P_3$, $T(p) = x\,p(x)$

> (a) **Linear** (it is $A\mathbf x$ with $A = \begin{bmatrix}2&-1&0\\0&0&3\end{bmatrix}$; or check both rules with general vectors).
> (b) **Not linear:** $T(2(1,1)) = T(2,2) = (4,4)$ but $2T(1,1) = (4,2)$.
> (c) **Linear:** $x(p+q)(x) = xp(x)+xq(x)$ and $x(cp)(x) = c\,xp(x)$.

**P16.** $T:\mathbb R^2\to\mathbb R^2$ is linear with $T(1,2) = (1,0)$ and $T(-1,1) = (0,1)$. Find $T(2,0)$ and $T(0,3)$.

> $(2,0) = a(1,2)+b(-1,1)$: $a-b = 2,\ 2a+b = 0$ → $a = \tfrac23$, $b = -\tfrac43$. So $T(2,0) = \tfrac23(1,0)-\tfrac43(0,1) = (\tfrac23,-\tfrac43)$.
> $(0,3) = 1(1,2)+1(-1,1)$, so $T(0,3) = (1,1)$.

**P17.** Find the standard matrix of $T(x,y,z) = (2x+3y-z,\ 3x-2z,\ 2x-y+z)$ and use it to find $T(1,2,-1)$.

> $A = \begin{bmatrix}2&3&-1\\3&0&-2\\2&-1&1\end{bmatrix}$, $A\begin{bmatrix}1\\2\\-1\end{bmatrix} = \begin{bmatrix}9\\5\\-1\end{bmatrix}$.

**P18.** $T(\mathbf x) = A\mathbf x$ with $A = \begin{bmatrix}1&2&-1&4\\3&7&2&1\\2&5&3&-3\end{bmatrix}$. Find $\ker T$, $\operatorname{range}T$, rank, nullity. Is $T$ one-to-one? Onto?

> RREF $\begin{bmatrix}1&0&-11&26\\0&1&5&-11\\0&0&0&0\end{bmatrix}$.
> $\ker T$ basis $\{(11,-5,1,0),\ (-26,11,0,1)\}$, **nullity 2**. Range basis (columns 1, 2): $\{(1,3,2),(2,7,5)\}$, **rank 2**. $2+2 = 4 = \dim\mathbb R^4$ ✓.
> Not one-to-one (nullity $\ne0$); not onto (rank $2 < 3$).

**P19.** One-to-one? Onto? (a) $T(x,y) = (x+y,\ x-y)$ (b) $T(x,y) = (x,\ y,\ x+y)$ (c) $T(x,y,z) = (x,\ y)$

> (a) $\det\begin{bmatrix}1&1\\1&-1\end{bmatrix} = -2 \ne 0$: **both** (isomorphism). Inverse $T^{-1}(x,y) = (\tfrac{x+y}2,\ \tfrac{x-y}2)$.
> (b) $\ker T = \{\mathbf 0\}$: **one-to-one**; rank $2 < 3$: **not onto**.
> (c) rank $2 = \dim\mathbb R^2$: **onto**; $\ker T$ is the $z$-axis: **not one-to-one**.

**P20.** $T_1(x,y) = (-2x+3y,\ x+y,\ x-2y)$, $T_2(x,y,z) = (x-2y,\ z+2x)$. Find the standard matrices of $T_2\circ T_1$ and $T_1\circ T_2$.

> $A_1 = \begin{bmatrix}-2&3\\1&1\\1&-2\end{bmatrix}$, $A_2 = \begin{bmatrix}1&-2&0\\2&0&1\end{bmatrix}$.
> $T_2\circ T_1$: $A_2A_1 = \begin{bmatrix}-4&1\\-3&4\end{bmatrix}$. $T_1\circ T_2$: $A_1A_2 = \begin{bmatrix}4&4&3\\3&-2&1\\-3&-2&-2\end{bmatrix}$.

**P21.** Find the matrix of $T(x,y,z) = (x-y,\ y-z)$ relative to $B = \{(1,1,1),(1,1,0),(0,1,1)\}$ and $B' = \{(1,1),(2,1)\}$, and use it to find $T(2,4,6)$.

> $T(1,1,1) = (0,0) \to [\,]_{B'} = (0,0)$. $T(1,1,0) = (0,1) = 2(1,1) - 1(2,1) \to (2,-1)$. $T(0,1,1) = (-1,0) = 1(1,1) - 1(2,1) \to (1,-1)$.
> $A = \begin{bmatrix}0&2&1\\0&-1&-1\end{bmatrix}$.
> $[(2,4,6)]_B = (4,-2,2)$ since $4(1,1,1)-2(1,1,0)+2(0,1,1) = (2,4,6)$. $A(4,-2,2)^T = (-2,0)$, so $T(2,4,6) = -2(1,1) = (-2,-2)$. Directly: $(2-4,\ 4-6) = (-2,-2)$ ✓.

### Type 5. Eigenvalues, Cayley–Hamilton, diagonalization

**P22.** Eigenvalues and eigenvectors of $A = \begin{bmatrix}1&4\\2&3\end{bmatrix}$.

> $\lambda^2 - 4\lambda - 5 = (\lambda-5)(\lambda+1)$. $\lambda = 5$: $5I-A = \begin{bmatrix}4&-4\\-2&2\end{bmatrix}$ → $t(1,1)$. $\lambda = -1$: $-I-A = \begin{bmatrix}-2&-4\\-2&-4\end{bmatrix}$ → $x_1 = -2x_2$ → $t(-2,1)$.

**P23.** Diagonalize $A = \begin{bmatrix}4&-1&6\\2&1&6\\2&-1&8\end{bmatrix}$ if possible.

> $\det(\lambda I - A) = (\lambda-2)^2(\lambda-9)$.
> $\lambda = 2$: $2I-A = \begin{bmatrix}-2&1&-6\\-2&1&-6\\-2&1&-6\end{bmatrix}$ → one equation $2x_1 - x_2 + 6x_3 = 0$ → $x_2 = s$, $x_3 = t$, $x_1 = \tfrac s2 - 3t$ → basis $\{(1,2,0),(-3,0,1)\}$ (geometric multiplicity 2 = algebraic).
> $\lambda = 9$: $9I - A = \begin{bmatrix}5&1&-6\\-2&8&-6\\-2&1&1\end{bmatrix}$ → $(1,1,1)$.
> Three independent eigenvectors: **diagonalizable**, $P = \begin{bmatrix}1&-3&1\\2&0&1\\0&1&1\end{bmatrix}$, $D = \operatorname{diag}(2,2,9)$.

**P24.** Is $A = \begin{bmatrix}0&1&0\\0&0&1\\2&-5&4\end{bmatrix}$ diagonalizable?

> $\det(\lambda I - A) = \lambda^3 - 4\lambda^2 + 5\lambda - 2 = (\lambda-1)^2(\lambda-2)$.
> $\lambda = 1$: $I - A = \begin{bmatrix}1&-1&0\\0&1&-1\\-2&5&-3\end{bmatrix}$ has rank 2, so only one free variable → eigenspace $\operatorname{span}\{(1,1,1)\}$, geometric multiplicity $1 <$ algebraic 2. **Not diagonalizable.**

**P25.** Is $A = \begin{bmatrix}1&-2&1\\0&0&1\\0&0&-3\end{bmatrix}$ diagonalizable?

> Triangular: eigenvalues $1, 0, -3$, all distinct → **yes** (Theorem 7.6). No eigenvector computation needed for "yes/no".

**P26.** For $A = \begin{bmatrix}1&2\\2&1\end{bmatrix}$ find a formula for $A^n$ and compute $A^4$.

> Eigenvalues $3$ with $(1,1)$ and $-1$ with $(-1,1)$. $P = \begin{bmatrix}1&-1\\1&1\end{bmatrix}$, $P^{-1} = \tfrac12\begin{bmatrix}1&1\\-1&1\end{bmatrix}$.
> $A^n = PD^nP^{-1} = \tfrac12\begin{bmatrix}3^n+(-1)^n & 3^n-(-1)^n\\3^n-(-1)^n & 3^n+(-1)^n\end{bmatrix}$, so $A^4 = \begin{bmatrix}41&40\\40&41\end{bmatrix}$.

**P27.** Verify Cayley–Hamilton for $A = \begin{bmatrix}1&0&2\\0&2&1\\2&0&3\end{bmatrix}$ and use it to find $A^{-1}$.

> $\det(\lambda I - A) = \lambda^3 - 6\lambda^2 + 7\lambda + 2$ (expand along column 2: $(\lambda-2)\big[(\lambda-1)(\lambda-3)-4\big]$).
> $A^2 = \begin{bmatrix}5&0&8\\2&4&5\\8&0&13\end{bmatrix}$, $A^3 = \begin{bmatrix}21&0&34\\12&8&23\\34&0&55\end{bmatrix}$, and $A^3 - 6A^2 + 7A + 2I = O$ ✓.
> $A(A^2 - 6A + 7I) = -2I$, so $A^{-1} = -\tfrac12(A^2-6A+7I) = -\tfrac12\begin{bmatrix}6&0&-4\\2&-1&-1\\-4&0&2\end{bmatrix} = \begin{bmatrix}-3&0&2\\-1&\tfrac12&\tfrac12\\2&0&-1\end{bmatrix}$.

**P28.** A $3\times3$ matrix $A$ has eigenvalues $2, -1, 3$. Find $\det A$, $\operatorname{tr}A$, the eigenvalues of $A^{-1}$, of $A^2 + I$, and of $A - 3I$. Is $A$ invertible? Is it diagonalizable?

> $\det A = -6$, $\operatorname{tr}A = 4$. $A^{-1}$: $\tfrac12, -1, \tfrac13$. $A^2+I$: $5, 2, 10$. $A - 3I$: $-1, -4, 0$ (so $A - 3I$ is singular). $A$ is invertible (0 is not an eigenvalue) and diagonalizable (distinct eigenvalues).

**P29.** Show that $\mathbf x = (1,1,1)$ is an eigenvector of $A = \begin{bmatrix}4&-1&6\\2&1&6\\2&-1&8\end{bmatrix}$ and give its eigenvalue.

> $A\mathbf x = (4-1+6,\ 2+1+6,\ 2-1+8) = (9,9,9) = 9\mathbf x$, so $\lambda = 9$.

**P30.** Find the eigenvalues of the linear operator $T(x,y) = (x+3y,\ 3x+y)$ and a basis of $\mathbb R^2$ in which the matrix of $T$ is diagonal.

> $A = \begin{bmatrix}1&3\\3&1\end{bmatrix}$, $(\lambda-1)^2-9 = (\lambda-4)(\lambda+2)$. $\lambda=4$: $(1,1)$; $\lambda = -2$: $(-1,1)$. In $B = \{(1,1),(-1,1)\}$ the matrix of $T$ is $\begin{bmatrix}4&0\\0&-2\end{bmatrix}$.

---

## Part D: Mock final paper

Time yourself: **120 minutes**, closed book. Show all work.

**Q1 (systems, determinants, inverse).** $A = \begin{bmatrix}1&1&2\\2&4&-3\\3&6&-5\end{bmatrix}$, $\mathbf b = (9,1,0)$.
1. Write the matrix of minors and the matrix of cofactors of $A$.
2. Find $\det A$ and $\operatorname{adj}A$. Is $A$ singular?
3. Find $A^{-1}$ using the adjoint, and verify $AA^{-1} = I$.
4. Solve $A\mathbf x = \mathbf b$ using $A^{-1}$, and again by Gaussian elimination.

**Q2 (vector spaces).**
1. Show that $W = \{(x,y,z): x - 3y + 2z = 0\}$ is a subspace of $\mathbb R^3$, and that $U = \{(x,y,z): x - 3y + 2z = 1\}$ is not. Give a basis and the dimension of $W$.
2. Are $p_1 = 1+x+x^2$, $p_2 = 1+2x$, $p_3 = x+2x^2$ linearly independent in $P_2$? Do they form a basis of $P_2$?
3. For $B = \begin{bmatrix}1&-2&0&3&-4\\3&2&8&1&4\\2&3&7&2&3\\-1&2&0&4&-3\end{bmatrix}$ find a basis for the row space, the column space and the null space. State the rank and nullity and verify the rank–nullity theorem.

**Q3 (linear transformations).** $T:\mathbb R^3\to\mathbb R^3$, $T(x,y,z) = (x-y+2z,\ 2x+y-z,\ -x-2y+3z)$.
1. Prove that $T$ is linear.
2. Find the standard matrix of $T$ and $T(1,-1,2)$.
3. Find bases for $\ker T$ and $\operatorname{range}T$. State rank and nullity. Is $T$ one-to-one? Onto?
4. Find the matrix of $T$ relative to $B = \{(1,1,0),(0,1,1),(1,0,1)\}$ (same basis for domain and codomain).

**Q4 (eigenvalues).** $A = \begin{bmatrix}3&-2&0\\-2&3&0\\0&0&5\end{bmatrix}$.
1. Find the characteristic polynomial and the eigenvalues, with algebraic multiplicities.
2. Find a basis for each eigenspace and the geometric multiplicities.
3. Is $A$ diagonalizable? If yes, find $P$ and $D$ with $P^{-1}AP = D$.
4. Verify the Cayley–Hamilton theorem and use it to find $A^{-1}$.
5. Find $A^n$.

### Part D answers

**Q1.**
- Minors $\begin{bmatrix}-2&-1&0\\-17&-11&3\\-11&-7&2\end{bmatrix}$, cofactors $\begin{bmatrix}-2&1&0\\17&-11&-3\\-11&7&2\end{bmatrix}$.
- $\det A = 1(-2)+1(1)+2(0) = -1$; $\operatorname{adj}A = \begin{bmatrix}-2&17&-11\\1&-11&7\\0&-3&2\end{bmatrix}$; non-singular.
- $A^{-1} = -\operatorname{adj}A = \begin{bmatrix}2&-17&11\\-1&11&-7\\0&3&-2\end{bmatrix}$.
- $\mathbf x = A^{-1}\mathbf b = (18-17,\ -9+11,\ 3) = (1,2,3)$. Check: $1+2+6 = 9$ ✓, $2+8-9 = 1$ ✓, $3+12-15 = 0$ ✓.

**Q2.**
1. $\mathbf 0$ satisfies $0 - 0 + 0 = 0$; for $\mathbf u,\mathbf v\in W$, $(u_1+v_1)-3(u_2+v_2)+2(u_3+v_3) = 0+0$; $cu_1 - 3cu_2 + 2cu_3 = c\cdot0$. $U$ does not contain $\mathbf 0$. In $W$: $y = s$, $z = t$, $x = 3s - 2t$ → basis $\{(3,1,0),(-2,0,1)\}$, $\dim W = 2$.
2. Coefficient matrix (columns $p_1,p_2,p_3$, rows: constant, $x$, $x^2$) $\begin{bmatrix}1&1&0\\1&2&1\\1&0&2\end{bmatrix}$ has $\det = 3\ne0$ → independent; three independent vectors in the 3-dimensional $P_2$ → **basis**.
3. RREF $\begin{bmatrix}1&0&2&0&1\\0&1&1&0&1\\0&0&0&1&-1\\0&0&0&0&0\end{bmatrix}$, **rank 3**.
   Row space: $\{(1,0,2,0,1),(0,1,1,0,1),(0,0,0,1,-1)\}$. Column space (original columns 1, 2, 4): $\{(1,3,2,-1),(-2,2,3,2),(3,1,2,4)\}$.
   Null space: $x_3 = s$, $x_5 = t$ → $\{(-2,-1,1,0,0),(-1,-1,0,1,1)\}$, **nullity 2**. $3+2 = 5$ ✓.

**Q3.**
1. $T(\mathbf x) = A\mathbf x$ for the matrix below, and matrix multiplication distributes over addition and commutes with scalars; or check both rules with general $\mathbf u,\mathbf v$.
2. $A = \begin{bmatrix}1&-1&2\\2&1&-1\\-1&-2&3\end{bmatrix}$; $T(1,-1,2) = (1+1+4,\ 2-1-2,\ -1+2+6) = (6,-1,7)$.
3. RREF $\begin{bmatrix}1&0&\tfrac13\\0&1&-\tfrac53\\0&0&0\end{bmatrix}$. $\ker T = \operatorname{span}\{(-1,5,3)\}$, nullity 1. Range basis $\{(1,2,-1),(-1,1,-2)\}$, rank 2. $2+1 = 3$ ✓. Neither one-to-one nor onto ($\det A = 0$).
4. $T(1,1,0) = (0,3,-3) = 3(1,1,0)+0(0,1,1)-3(1,0,1)$; $T(0,1,1) = (1,0,1) = 0+0+1(1,0,1)$; $T(1,0,1) = (3,1,2) = 1(1,1,0)+0(0,1,1)+2(1,0,1)$.
   $[T]_B = \begin{bmatrix}3&0&1\\0&0&0\\-3&1&2\end{bmatrix}$.

**Q4.**
1. $\det(\lambda I - A) = (\lambda-5)\big[(\lambda-3)^2-4\big] = (\lambda-5)(\lambda-1)(\lambda-5) = \lambda^3 - 11\lambda^2 + 35\lambda - 25$. Eigenvalues $1$ (multiplicity 1) and $5$ (multiplicity 2).
2. $\lambda=1$: $(1,1,0)$. $\lambda = 5$: $5I-A = \begin{bmatrix}2&2&0\\2&2&0\\0&0&0\end{bmatrix}$ → $x = -y$, $z$ free → $\{(-1,1,0),(0,0,1)\}$, geometric multiplicity 2.
3. Yes. $P = \begin{bmatrix}1&-1&0\\1&1&0\\0&0&1\end{bmatrix}$, $D = \operatorname{diag}(1,5,5)$.
4. $A^2 = \begin{bmatrix}13&-12&0\\-12&13&0\\0&0&25\end{bmatrix}$, $A^3 = \begin{bmatrix}63&-62&0\\-62&63&0\\0&0&125\end{bmatrix}$; $A^3 - 11A^2 + 35A - 25I = O$ (entry $(1,1)$: $63-143+105-25 = 0$). $A^{-1} = \tfrac1{25}(A^2 - 11A + 35I) = \begin{bmatrix}\tfrac35&\tfrac25&0\\\tfrac25&\tfrac35&0\\0&0&\tfrac15\end{bmatrix}$.
5. $A^n = PD^nP^{-1} = \begin{bmatrix}\frac{1+5^n}2&\frac{1-5^n}2&0\\\frac{1-5^n}2&\frac{1+5^n}2&0\\0&0&5^n\end{bmatrix}$ (check $n=1$: $3, -2, 5$ ✓).
