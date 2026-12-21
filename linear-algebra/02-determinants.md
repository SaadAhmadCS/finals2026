# 2. Determinants (Lectures 9–12)

Covers: minors and cofactors, cofactor expansion, triangular matrices, the effect of row operations, properties, the adjoint and the inverse, Cramer's rule, and area/collinearity/line equations. Last year's midterm Q1 (13 of 25 marks) was entirely this chapter plus the inverse.

---

## 2.1 Definitions

- $2\times2$: $\begin{vmatrix}a&b\\c&d\end{vmatrix} = ad-bc$.
- **Minor** $M_{ij}$: the determinant left after deleting row $i$ and column $j$.
- **Cofactor** $C_{ij} = (-1)^{i+j}M_{ij}$. The sign pattern is a checkerboard:
  $\begin{bmatrix}+&-&+\\-&+&-\\+&-&+\end{bmatrix}$.
- **Cofactor expansion** along any row $i$: $\det A = \sum_j a_{ij}C_{ij}$; or along any column. Pick the row or column with the most zeros.
- **Triangular (or diagonal) matrix:** $\det$ = product of the diagonal entries. (PP02 Q1: $\det\begin{bmatrix}2&-1&4\\0&3&5\\0&0&-2\end{bmatrix} = 2\cdot3\cdot(-2) = -12$.)

## 2.2 Row operations and properties

| Operation on $A$ | Effect on $\det$ |
|---|---|
| Swap two rows (or columns) | changes sign |
| Multiply one row by $k$ | multiplies $\det$ by $k$ |
| Add a multiple of one row to another | **no change** |

Consequences and properties:

- A zero row or zero column → $\det = 0$.
- Two equal (or proportional) rows or columns → $\det = 0$.
- $\det(A^T) = \det A$.
- $\det(AB) = \det A\cdot\det B$. But $\det(A+B) \ne \det A + \det B$ in general.
- $\det(kA) = k^n\det A$ for an $n\times n$ matrix (every one of the $n$ rows gets multiplied by $k$).
- $\det(A^{-1}) = \dfrac{1}{\det A}$; $\det(A^k) = (\det A)^k$.
- $A$ is invertible $\iff \det A \ne 0$.

**Fast method for big determinants:** use "add a multiple of a row" operations (free) to create zeros, track any swaps (sign) and scalings, then expand or multiply down the diagonal.

### PP02 answers in one table

| Q | Question | Answer |
|---|---|---|
| 1 | upper triangular | $-12$ |
| 2 | $C$ = $B$ with $R_1\leftrightarrow R_3$ | $\det C = -\det B$ (here $\det B = 0$, so both are 0) |
| 3 | $E$ = $D$ with row 2 times 3 | $\det E = 3\det D = 3(13) = 39$ |
| 4 | $G$ = $F$ after $R_2+2R_1$ | $\det G = \det F = 51$ |
| 5 | two equal rows | $0$ |
| 6 | $\det J = 6$, $\det K = 7$ | $\det(JK) = 42 = 6\cdot 7$ ✓; $\det(J+K) = 46 \ne 13$ ✗ |
| 7 | $\det L$ vs $\det L^T$ | both $6$ |
| 8 | $\det M = -3 \ne 0$ | $M$ is invertible |
| 9 | $P = 4N$, $3\times3$ | $\det P = 4^3\det N = 64(13) = 832$ |
| 10 | $\det Q = -1$ | $\det Q^{-1} = 1/\det Q = -1$ |

## 2.3 Worked example 1: cofactors, adjoint and inverse

$A = \begin{bmatrix}-1&3&2\\0&-2&1\\1&0&-2\end{bmatrix}$.

**Cofactors** (sign pattern applied):

- $C_{11} = +\begin{vmatrix}-2&1\\0&-2\end{vmatrix} = 4$, $C_{12} = -\begin{vmatrix}0&1\\1&-2\end{vmatrix} = 1$, $C_{13} = +\begin{vmatrix}0&-2\\1&0\end{vmatrix} = 2$
- $C_{21} = -\begin{vmatrix}3&2\\0&-2\end{vmatrix} = 6$, $C_{22} = +\begin{vmatrix}-1&2\\1&-2\end{vmatrix} = 0$, $C_{23} = -\begin{vmatrix}-1&3\\1&0\end{vmatrix} = 3$
- $C_{31} = +\begin{vmatrix}3&2\\-2&1\end{vmatrix} = 7$, $C_{32} = -\begin{vmatrix}-1&2\\0&1\end{vmatrix} = 1$, $C_{33} = +\begin{vmatrix}-1&3\\0&-2\end{vmatrix} = 2$

Matrix of cofactors $\begin{bmatrix}4&1&2\\6&0&3\\7&1&2\end{bmatrix}$; the **matrix of minors** is the same without the signs: $\begin{bmatrix}4&-1&2\\-6&0&-3\\7&-1&2\end{bmatrix}$.

**Determinant** (row 1): $\det A = (-1)(4) + 3(1) + 2(2) = 3$.

**Adjoint** = transpose of the cofactor matrix: $\operatorname{adj}A = \begin{bmatrix}4&6&7\\1&0&1\\2&3&2\end{bmatrix}$.

**Inverse:** $A^{-1} = \dfrac{1}{\det A}\operatorname{adj}A = \dfrac13\begin{bmatrix}4&6&7\\1&0&1\\2&3&2\end{bmatrix}$.

Useful identity: $A\,\operatorname{adj}(A) = \operatorname{adj}(A)\,A = (\det A)\,I$.

## 2.4 Worked example 2: a $4\times4$ by choosing the best column

$$\det\begin{bmatrix}1&-2&3&0\\-1&1&0&2\\0&2&0&3\\3&4&0&-2\end{bmatrix}$$

Column 3 has only one non-zero entry ($3$ at position $(1,3)$, sign $+$):

$$\det = 3\cdot\begin{vmatrix}-1&1&2\\0&2&3\\3&4&-2\end{vmatrix} = 3\big[-1(-4-12) - 1(0-9) + 2(0-6)\big] = 3(16+9-12) = 3(13) = 39.$$

## 2.5 Cramer's rule

If $\det A \ne 0$, the system $A\mathbf x = \mathbf b$ has $x_i = \dfrac{\det A_i}{\det A}$, where $A_i$ is $A$ with column $i$ replaced by $\mathbf b$.

### Worked example 3

$-x+2y-3z=1,\quad 2x+z=0,\quad 3x-4y+4z=2$.

$\det A = \begin{vmatrix}-1&2&-3\\2&0&1\\3&-4&4\end{vmatrix} = 10$.

$\det A_1 = \begin{vmatrix}1&2&-3\\0&0&1\\2&-4&4\end{vmatrix} = 8,\quad \det A_2 = \begin{vmatrix}-1&1&-3\\2&0&1\\3&2&4\end{vmatrix} = -15,\quad \det A_3 = \begin{vmatrix}-1&2&1\\2&0&0\\3&-4&2\end{vmatrix} = -16.$

$$x = \tfrac{8}{10} = \tfrac45,\qquad y = \tfrac{-15}{10} = -\tfrac32,\qquad z = \tfrac{-16}{10} = -\tfrac85.$$

Check equation 2: $2(\tfrac45) + (-\tfrac85) = 0$ ✓.

## 2.6 Geometry with determinants (Lecture 12)

- **Area of a triangle** with vertices $(x_1,y_1),(x_2,y_2),(x_3,y_3)$:
  $\text{Area} = \pm\tfrac12\begin{vmatrix}x_1&y_1&1\\x_2&y_2&1\\x_3&y_3&1\end{vmatrix}$ (take the sign that makes it positive).
  Example $(1,0),(2,2),(4,3)$: the determinant is $-3$, so the area is $\tfrac32$.
- **Collinear test:** the three points are on one line iff that determinant is $0$.
  Example $(-2,-2),(1,1),(7,5)$: determinant $-6 \ne 0$, **not** collinear.
- **Line through two points:** $\begin{vmatrix}x&y&1\\x_1&y_1&1\\x_2&y_2&1\end{vmatrix} = 0$.
  Example through $(2,4)$ and $(-1,3)$: expanding gives $x - 3y + 10 = 0$.
- **Volume of a tetrahedron** with vertices $(x_i,y_i,z_i)$: $\pm\tfrac16\det$ of the $4\times4$ matrix with rows $(x_i,y_i,z_i,1)$; four points are coplanar iff it is $0$.

## Common mistakes

- Forgetting the sign checkerboard when turning minors into cofactors.
- Forgetting to **transpose** when going from cofactors to the adjoint.
- $\det(3A) = 3\det A$ ✗. For a $3\times3$, it is $27\det A$.
- Scaling a row by $\tfrac14$ during reduction and forgetting to multiply the final answer back by $4$.
