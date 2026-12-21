# 1. Systems of linear equations and matrices (Lectures 2–8)

Covers: linear equations, Gaussian and Gauss-Jordan elimination, row-echelon forms, rank and consistency, homogeneous systems, matrix operations and their rules, special matrices (symmetric, skew-symmetric, Hermitian), the inverse by row operations, and solving $A\mathbf{x}=\mathbf{b}$ with $A^{-1}$.

Every number on this page is checked in [`verify/verify.py`](verify/verify.py).

---

## 1.1 Linear equations and systems

A **linear equation** in $n$ variables: $a_1x_1 + a_2x_2 + \dots + a_nx_n = b$. Every variable appears to the first power only, never multiplied by another variable, never inside a function.

- Linear: $3x - 2y + z = 5$, $x_1 = 2x_2 - 7$.
- **Not linear:** $xy + z = 2$ (product), $x^2 + y = 1$, $\sin x + y = 0$, $\sqrt{x} = 3$.

A **solution** is an ordered $n$-tuple that satisfies every equation. A system is

| Type | Meaning | How it shows in the echelon form |
|---|---|---|
| Consistent, unique solution | exactly one solution | a pivot in every variable column |
| Consistent, infinitely many | a free variable exists | fewer pivots than variables, no bad row |
| Inconsistent | no solution | a row $[0\ 0\ \cdots\ 0 \mid c]$ with $c \ne 0$ |

A system has **0, 1 or infinitely many** solutions. Never exactly 2.

**Homogeneous system** $A\mathbf{x}=\mathbf{0}$: always consistent (the trivial solution $\mathbf{x}=\mathbf{0}$ always works). It has non-trivial solutions exactly when there is a free variable, and *always* when there are more unknowns than equations.

## 1.2 Elementary row operations and echelon forms

Three operations, none of which changes the solution set:

1. Swap two rows: $R_i \leftrightarrow R_j$.
2. Multiply a row by a **non-zero** constant: $R_i \to cR_i$, $c \ne 0$.
3. Add a multiple of one row to another: $R_i \to R_i + cR_j$.

**Row-echelon form (REF):** zero rows at the bottom; each leading entry is to the right of the one above it; entries below a leading entry are zero. (Larson also asks leading entries to be 1; the teacher's midterm accepted either, but making them 1 is the safe habit.)

**Reduced row-echelon form (RREF):** REF + every leading entry is 1 + every entry **above and below** a leading 1 is 0. The RREF of a matrix is unique; REF is not.

- **Gaussian elimination:** reduce to REF, then back-substitute.
- **Gauss-Jordan elimination:** reduce all the way to RREF and read the answer off.
- **Pivot positions / pivot columns:** positions of the leading entries. Pivot columns ↔ **basic variables**; the other columns ↔ **free variables**.
- **Rank** = number of non-zero rows in any echelon form = number of pivots.

**Consistency test (rank form):** $A\mathbf{x}=\mathbf{b}$ is consistent iff $\operatorname{rank}(A)=\operatorname{rank}[A\mid\mathbf{b}]$. Then it has a unique solution if the rank equals the number of unknowns $n$, and $n-\text{rank}$ free variables otherwise.

### Worked example 1: Gaussian elimination, unique solution

Solve $x+y+z=6,\quad 2x-y+z=3,\quad x+2y-z=2$.

$$
\left[\begin{array}{ccc|c}1&1&1&6\\2&-1&1&3\\1&2&-1&2\end{array}\right]
\xrightarrow[R_3-R_1]{R_2-2R_1}
\left[\begin{array}{ccc|c}1&1&1&6\\0&-3&-1&-9\\0&1&-2&-4\end{array}\right]
\xrightarrow{R_2\leftrightarrow R_3}
\left[\begin{array}{ccc|c}1&1&1&6\\0&1&-2&-4\\0&-3&-1&-9\end{array}\right]
$$

$$
\xrightarrow{R_3+3R_2}
\left[\begin{array}{ccc|c}1&1&1&6\\0&1&-2&-4\\0&0&-7&-21\end{array}\right]
\xrightarrow{-\frac17 R_3}
\left[\begin{array}{ccc|c}1&1&1&6\\0&1&-2&-4\\0&0&1&3\end{array}\right]
$$

Back-substitute: $z=3$; $y = -4 + 2(3) = 2$; $x = 6 - 2 - 3 = 1$. **Solution $(1, 2, 3)$.** Check in equation 2: $2 - 2 + 3 = 3$ ✓.

### Worked example 2: Gauss-Jordan, infinitely many solutions

Solve $x_1+2x_2-x_3+x_4=3,\quad 2x_1+4x_2+x_3-x_4=0,\quad 3x_1+6x_2=3$.

$$
\left[\begin{array}{cccc|c}1&2&-1&1&3\\2&4&1&-1&0\\3&6&0&0&3\end{array}\right]
\xrightarrow{\text{RREF}}
\left[\begin{array}{cccc|c}1&2&0&0&1\\0&0&1&-1&-2\\0&0&0&0&0\end{array}\right]
$$

(Steps: $R_2-2R_1$, $R_3-3R_1$ give rows $(0,0,3,-3\mid-6)$ twice; $R_3-R_2$ kills row 3; $\tfrac13R_2$; $R_1+R_2$.)

Pivots in columns 1 and 3 → **basic** $x_1, x_3$; **free** $x_2 = s$, $x_4 = t$.

$$x_1 = 1-2s,\quad x_2 = s,\quad x_3 = -2+t,\quad x_4 = t \qquad (s,t\in\mathbb R).$$

Vector form: $\mathbf{x} = (1,0,-2,0) + s(-2,1,0,0) + t(0,0,1,1)$.

### Worked example 3: inconsistent system

$x+y+z=2,\quad x+2y+3z=3,\quad 2x+3y+4z=6$. Row reducing $[A\mid \mathbf b]$:

$$\left[\begin{array}{ccc|c}1&1&1&2\\0&1&2&1\\0&0&0&1\end{array}\right]$$

($R_2-R_1$, $R_3-2R_1$, then $R_3-R_2$.) The last row says $0 = 1$. **No solution.** ($\operatorname{rank}A = 2 \ne 3 = \operatorname{rank}[A\mid\mathbf b]$.)

### Worked example 4: for which $k$? (a favourite exam type)

$x+y+kz=1,\quad x+ky+z=1,\quad kx+y+z=1$.

$$\det A = \begin{vmatrix}1&1&k\\1&k&1\\k&1&1\end{vmatrix} = -(k-1)^2(k+2).$$

- $k \ne 1$ and $k \ne -2$: $\det A \ne 0$ → **unique solution**.
- $k = 1$: all three equations are $x+y+z=1$ → rank 1 → **infinitely many** (two free variables).
- $k = -2$: add all three equations: $0 = 3$ → **no solution**.

### Worked example 5: homogeneous system with non-trivial solutions

$x+y-2z=0,\quad 2x+y-z=0,\quad 3x+2y-3z=0$. RREF of $A$ is $\begin{bmatrix}1&0&1\\0&1&-3\\0&0&0\end{bmatrix}$, so $x=-t$, $y=3t$, $z=t$:

$$\mathbf{x} = t(-1,\,3,\,1).$$

## 1.3 Matrix operations

- $A+B$ needs **the same size** (same rows *and* same columns).
- $AB$ needs (columns of $A$) = (rows of $B$). $(m\times n)(n\times p) = m\times p$. $(AB)_{ij}$ = row $i$ of $A$ · column $j$ of $B$.
- Laws that hold: $A(BC)=(AB)C$, $A(B+C)=AB+AC$, $(A^T)^T=A$, $(A+B)^T=A^T+B^T$, $(cA)^T=cA^T$, **$(AB)^T = B^TA^T$** (order reverses).
- Laws that **fail** (PP02 Q11–15):
  - $AB \ne BA$ in general: $A=\begin{bmatrix}1&1\\0&1\end{bmatrix}, B=\begin{bmatrix}1&0\\1&1\end{bmatrix}$ give $AB=\begin{bmatrix}2&1\\1&1\end{bmatrix}$, $BA=\begin{bmatrix}1&1\\1&2\end{bmatrix}$.
  - No cancellation: $AB = AC$ does not force $B=C$. With $A=\begin{bmatrix}1&0\\0&0\end{bmatrix}$, $B=\begin{bmatrix}1&2\\3&4\end{bmatrix}$, $C=\begin{bmatrix}1&2\\0&0\end{bmatrix}$: $AB = AC = \begin{bmatrix}1&2\\0&0\end{bmatrix}$ but $B\ne C$. (Cancellation **does** work if $A$ is invertible.)
  - Zero divisors: $\begin{bmatrix}1&-1\\1&-1\end{bmatrix}\begin{bmatrix}1&1\\1&1\end{bmatrix} = O$ with neither factor zero.
  - A non-zero matrix can have no inverse: $\begin{bmatrix}1&2\\2&4\end{bmatrix}$ has $\det = 0$.
  - $(A+B)^2 = A^2+AB+BA+B^2$, which equals $A^2+2AB+B^2$ **only if $AB=BA$**.

### Special matrices

| Name | Condition | Example / fact |
|---|---|---|
| Symmetric | $A^T = A$ | $a_{ij}=a_{ji}$ |
| Skew-symmetric | $A^T = -A$ | diagonal entries are 0 |
| Hermitian | $A^* = \overline{A}^T = A$ | diagonal entries are real |
| Skew-Hermitian | $A^* = -A$ | diagonal entries are 0 or purely imaginary |
| Triangular | zeros below (upper) or above (lower) the diagonal | $\det$ = product of diagonal |
| Diagonal, scalar, identity | off-diagonal zero; equal diagonal; $I$ | $AI = IA = A$ |

**Every square matrix splits uniquely:** $A = \underbrace{\tfrac12(A+A^T)}_{\text{symmetric}} + \underbrace{\tfrac12(A-A^T)}_{\text{skew}}$, and for complex matrices $A = \tfrac12(A+A^*) + \tfrac12(A-A^*)$ (Hermitian + skew-Hermitian).

Example: $A=\begin{bmatrix}1&2&3\\4&5&6\\7&8&10\end{bmatrix}$ gives symmetric part $\begin{bmatrix}1&3&5\\3&5&7\\5&7&10\end{bmatrix}$ and skew part $\begin{bmatrix}0&-1&-2\\1&0&-1\\2&1&0\end{bmatrix}$. Add them to check.

**PP01 Q12:** $a_{ij} = i^2 - j^2$ gives $a_{ji} = -a_{ij}$, so $A$ is **skew-symmetric**.

**PP01 Q15:** $A=\begin{bmatrix}2&1+i&2-i\\1-i&3&1+2i\\2+i&1-2i&4\end{bmatrix}$. Taking the conjugate transpose gives back $A$, so $A$ is already **Hermitian**: $H = A$, $K = O$. In general $H = \frac{A+A^*}{2}$, $K=\frac{A-A^*}{2}$.

### Matrix equations (PP01 style)

- **PP01 Q8:** $X=\begin{bmatrix}1&2&2\\2&1&2\\2&2&1\end{bmatrix}$. $X^2 = \begin{bmatrix}9&8&8\\8&9&8\\8&8&9\end{bmatrix}$, and $X^2 - 4X - 5I = O$ ✓.
- **PP01 Q9:** $A=\begin{bmatrix}2&1\\3&-3\end{bmatrix}$, find $\alpha,\beta$ with $A^2+\alpha I=\beta A$. $A^2=\begin{bmatrix}7&-1\\-3&12\end{bmatrix}$. Compare entry $(1,2)$: $-1=\beta$. Entry $(1,1)$: $7+\alpha = 2\beta = -2 \Rightarrow \alpha=-9$. Entry $(2,2)$ checks: $12-9 = 3 = -3\beta$ ✓. **$\alpha=-9,\ \beta=-1$.** (This is Cayley-Hamilton in disguise: the characteristic polynomial of $A$ is $\lambda^2+\lambda-9$.)

## 1.4 The inverse of a square matrix

$A$ ($n\times n$) is **invertible (non-singular)** if some $B$ has $AB = BA = I$; then $B = A^{-1}$ is unique.

**Method (Gauss-Jordan on $[A \mid I]$):** row reduce $[A\mid I]$. If the left side becomes $I$, the right side is $A^{-1}$. If a zero row appears on the left, $A$ is singular.

**Rules:** $(AB)^{-1} = B^{-1}A^{-1}$ (order reverses), $(A^{-1})^{-1}=A$, $(A^T)^{-1} = (A^{-1})^T$, $(cA)^{-1} = \tfrac1c A^{-1}$, $(A^k)^{-1} = (A^{-1})^k$.

For $2\times 2$: $\begin{bmatrix}a&b\\c&d\end{bmatrix}^{-1} = \dfrac{1}{ad-bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix}$.

### Worked example 6: inverse by row operations

$A=\begin{bmatrix}1&2&3\\2&5&3\\1&0&8\end{bmatrix}$.

$$
\left[\begin{array}{ccc|ccc}1&2&3&1&0&0\\2&5&3&0&1&0\\1&0&8&0&0&1\end{array}\right]
\xrightarrow[R_3-R_1]{R_2-2R_1}
\left[\begin{array}{ccc|ccc}1&2&3&1&0&0\\0&1&-3&-2&1&0\\0&-2&5&-1&0&1\end{array}\right]
\xrightarrow{R_3+2R_2}
\left[\begin{array}{ccc|ccc}1&2&3&1&0&0\\0&1&-3&-2&1&0\\0&0&-1&-5&2&1\end{array}\right]
$$

$$
\xrightarrow{-R_3}
\left[\begin{array}{ccc|ccc}1&2&3&1&0&0\\0&1&-3&-2&1&0\\0&0&1&5&-2&-1\end{array}\right]
\xrightarrow[R_2+3R_3]{R_1-2R_2}
\left[\begin{array}{ccc|ccc}1&0&9&5&-2&0\\0&1&0&13&-5&-3\\0&0&1&5&-2&-1\end{array}\right]
\xrightarrow{R_1-9R_3}
\left[\begin{array}{ccc|ccc}1&0&0&-40&16&9\\0&1&0&13&-5&-3\\0&0&1&5&-2&-1\end{array}\right]
$$

$$A^{-1}=\begin{bmatrix}-40&16&9\\13&-5&-3\\5&-2&-1\end{bmatrix}.$$

**Always verify** (the midterm gave 3 marks for it): row 1 of $A$ times column 1 of $A^{-1}$ is $-40+26+15 = 1$ ✓, row 1 times column 2 is $16-10-6=0$ ✓, and so on.

### Applications of invertible matrices (Lecture 8)

If $A$ is invertible, $A\mathbf{x}=\mathbf{b}$ has the **unique** solution $\mathbf{x} = A^{-1}\mathbf{b}$. Useful when you must solve several systems with the same $A$.

Example: with the $A$ above and $\mathbf b = (1,1,1)$: $\mathbf x = A^{-1}\mathbf b = (-40+16+9,\ 13-5-3,\ 5-2-1) = (-15,\ 5,\ 2)$. Check: $-15+10+6=1$ ✓.

### The Invertible Matrix Theorem (memorise; it answers many true/false questions)

For an $n\times n$ matrix $A$, these are all equivalent:

1. $A$ is invertible.
2. $\det A \ne 0$.
3. $A$ is row-equivalent to $I_n$ (RREF is $I$).
4. $A$ has $n$ pivots (a pivot in every row **and** every column).
5. $\operatorname{rank} A = n$, nullity $= 0$.
6. $A\mathbf x=\mathbf 0$ has only the trivial solution.
7. $A\mathbf x=\mathbf b$ has exactly one solution for every $\mathbf b$.
8. The columns (and rows) of $A$ are linearly independent, span $\mathbb R^n$, form a basis.
9. $0$ is **not** an eigenvalue of $A$.
10. $T(\mathbf x) = A\mathbf x$ is one-to-one and onto.

## Common mistakes

- Writing $R_2 \to 0\cdot R_2$ (not allowed: the constant must be non-zero).
- Doing two operations that both change the same row in one step from an already-changed row. Write one arrow per step if unsure.
- Forgetting to apply the row operation to the right side of $[A\mid I]$ or $[A\mid\mathbf b]$.
- Calling a system with a zero row "inconsistent". A zero row $[0\ 0\ 0\mid 0]$ is harmless; only $[0\ 0\ 0\mid c\ne0]$ is inconsistent.
- $(AB)^{-1} = A^{-1}B^{-1}$ ✗. It is $B^{-1}A^{-1}$.
