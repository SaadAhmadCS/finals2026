# 5. Eigenvalues, eigenvectors, Cayley–Hamilton and diagonalization (Lectures 25–27, teacher notes T-23, T-24)

The last part of the course and the topic of the 21 Dec quiz. Expect at least one full long question: find eigenvalues and eigenvectors, decide if the matrix is diagonalizable, find $P$ and $D$, and maybe use Cayley–Hamilton for $A^{-1}$ or a power.

---

## 5.1 Definitions

For a square $n\times n$ matrix $A$: a scalar $\lambda$ is an **eigenvalue** if there is a **non-zero** vector $\mathbf x$ with
$$A\mathbf x = \lambda\mathbf x.$$
Such an $\mathbf x$ is an **eigenvector** for $\lambda$. (An eigenvector can never be $\mathbf 0$; an eigenvalue **can** be $0$.)

Geometrically, $A$ only stretches (or flips) an eigenvector; it does not turn it.

- **Characteristic polynomial:** $p(\lambda) = \det(\lambda I - A)$, degree $n$.
- **Characteristic equation:** $\det(\lambda I - A) = 0$. Its roots are the eigenvalues.
- **Eigenspace** of $\lambda$: $E_\lambda = \{\mathbf x : (\lambda I - A)\mathbf x = \mathbf 0\}$ = null space of $\lambda I - A$ (eigenvectors plus $\mathbf 0$). It is a subspace.
- **Algebraic multiplicity** of $\lambda$: how many times it is a root of $p(\lambda)$.
- **Geometric multiplicity** of $\lambda$: $\dim E_\lambda$ = number of free variables in $(\lambda I - A)\mathbf x = \mathbf 0$.
- Always $1 \le$ geometric $\le$ algebraic.

**Verifying an eigenvector:** just multiply. For $A=\begin{bmatrix}1&-2&1\\0&0&0\\0&1&1\end{bmatrix}$ and $\mathbf x = (-3,-1,1)$: $A\mathbf x = (-3+2+1,\ 0,\ -1+1) = (0,0,0) = 0\cdot\mathbf x$, so $\mathbf x$ is an eigenvector with $\lambda = 0$.

## 5.2 Method

1. Form $\lambda I - A$ and compute $\det(\lambda I - A)$. Factor it.
2. The real roots are the eigenvalues.
3. For each $\lambda_i$, solve $(\lambda_iI - A)\mathbf x = \mathbf 0$ by row reduction. The RREF **must** have at least one zero row; if it does not, your eigenvalue (or your arithmetic) is wrong.
4. Write the eigenvectors as $t\cdot(\dots)$, $t\ne0$, and give a basis of each eigenspace.
5. Check one eigenvector with $A\mathbf x = \lambda\mathbf x$.

**Shortcuts for $2\times2$:** $p(\lambda) = \lambda^2 - (\operatorname{tr}A)\lambda + \det A$.

**Triangular or diagonal matrix:** the eigenvalues are the diagonal entries (no work needed).

### Worked example 1 ($2\times2$)

$A = \begin{bmatrix}2&-12\\1&-5\end{bmatrix}$.
$\det(\lambda I - A) = \begin{vmatrix}\lambda-2&12\\-1&\lambda+5\end{vmatrix} = (\lambda-2)(\lambda+5)+12 = \lambda^2+3\lambda+2 = (\lambda+1)(\lambda+2).$

- $\lambda_1 = -1$: $-I - A = \begin{bmatrix}-3&12\\-1&4\end{bmatrix}\to\begin{bmatrix}1&-4\\0&0\end{bmatrix}$, so $x_1 = 4x_2$: eigenvectors $t(4,1)$.
- $\lambda_2 = -2$: $-2I - A = \begin{bmatrix}-4&12\\-1&3\end{bmatrix}\to\begin{bmatrix}1&-3\\0&0\end{bmatrix}$, so $x_1 = 3x_2$: eigenvectors $t(3,1)$.

Check: $A(4,1) = (8-12,\ 4-5) = (-4,-1) = -1\cdot(4,1)$ ✓.

### Worked example 2 ($3\times3$, distinct eigenvalues)

$A = \begin{bmatrix}1&-1&-1\\1&3&1\\-3&1&-1\end{bmatrix}$, $\lambda I - A = \begin{bmatrix}\lambda-1&1&1\\-1&\lambda-3&-1\\3&-1&\lambda+1\end{bmatrix}$.

Expand along row 1:
$$\begin{aligned}
\det &= (\lambda-1)\big[(\lambda-3)(\lambda+1)-1\big] - 1\big[-(\lambda+1)+3\big] + 1\big[1-3(\lambda-3)\big]\\
&= (\lambda-1)(\lambda^2-2\lambda-4) + (\lambda-2) + (10-3\lambda)\\
&= \lambda^3 - 3\lambda^2 - 4\lambda + 12 = (\lambda-3)(\lambda^2-4) = (\lambda-2)(\lambda+2)(\lambda-3).
\end{aligned}$$

Eigenvalues $2, -2, 3$.

- $\lambda = 2$: $2I-A = \begin{bmatrix}1&1&1\\-1&-1&-1\\3&-1&3\end{bmatrix}$ → $x+y+z=0$ and $3x-y+3z=0$ → $y=0$, $x=-z$ → **$(-1,0,1)$**.
- $\lambda = -2$: $-2I-A = \begin{bmatrix}-3&1&1\\-1&-5&-1\\3&-1&-1\end{bmatrix}$ → adding the first two rows: $-4x-4y=0$, $y=-x$; then $z = 3x-y = 4x$ → **$(1,-1,4)$**.
- $\lambda = 3$: $3I-A = \begin{bmatrix}2&1&1\\-1&0&-1\\3&-1&4\end{bmatrix}$ → $x=-z$, $y = -2x - z = z$ → **$(-1,1,1)$**.

Check: trace $= 1+3-1 = 3 = 2-2+3$ ✓, and $\det A = -12 = 2\cdot(-2)\cdot3$ ✓.

### Worked example 3 (repeated eigenvalue, eigenspace of dimension 2)

$A = \begin{bmatrix}1&3&0\\3&1&0\\0&0&-2\end{bmatrix}$. $\det(\lambda I-A) = (\lambda+2)\big[(\lambda-1)^2 - 9\big] = (\lambda+2)(\lambda-4)(\lambda+2) = (\lambda-4)(\lambda+2)^2$.

- $\lambda = 4$: $4I - A = \begin{bmatrix}3&-3&0\\-3&3&0\\0&0&6\end{bmatrix}$ → $x=y$, $z=0$ → $(1,1,0)$.
- $\lambda = -2$ (algebraic multiplicity 2): $-2I-A = \begin{bmatrix}-3&-3&0\\-3&-3&0\\0&0&0\end{bmatrix}$ → only $x+y=0$; free $y = s$, $z = t$ → $s(-1,1,0)+t(0,0,1)$. **Geometric multiplicity 2.**

### Worked example 4 (repeated eigenvalue, only one eigenvector)

$A = \begin{bmatrix}2&0&0\\1&2&0\\0&0&3\end{bmatrix}$ (triangular → eigenvalues $2,2,3$).
$\lambda=2$: $2I-A = \begin{bmatrix}0&0&0\\-1&0&0\\0&0&-1\end{bmatrix}$ → $x = 0$, $z = 0$, $y$ free → only $t(0,1,0)$. **Geometric multiplicity 1 < algebraic 2.** (So $A$ is not diagonalizable; see 5.5.)

## 5.3 Properties worth memorising (they make quick true/false and short questions)

If $\lambda_1,\dots,\lambda_n$ are the eigenvalues of $A$ (with multiplicity):

| Fact | Formula |
|---|---|
| Sum of eigenvalues | $\operatorname{tr}A$ (sum of the diagonal) |
| Product of eigenvalues | $\det A$ |
| $A$ invertible | iff $0$ is **not** an eigenvalue |
| Eigenvalues of $A^{-1}$ | $1/\lambda_i$ (same eigenvectors) |
| Eigenvalues of $A^k$ | $\lambda_i^k$ (same eigenvectors) |
| Eigenvalues of $cA$ | $c\lambda_i$ |
| Eigenvalues of $A + cI$ | $\lambda_i + c$ |
| Eigenvalues of $A^T$ | same as $A$ (eigenvectors may differ) |
| Similar matrices ($B = P^{-1}AP$) | same characteristic polynomial, same eigenvalues |
| Eigenvectors for **distinct** eigenvalues | linearly independent |
| Real symmetric matrix | all eigenvalues real, always diagonalizable |

Example: if $A$ ($3\times3$) has eigenvalues $1, 2, -3$, then $\det A = -6$, $\operatorname{tr}A = 0$, $A^{-1}$ has eigenvalues $1, \tfrac12, -\tfrac13$, $A^2$ has $1, 4, 9$, and $A + 2I$ has $3, 4, -1$.

## 5.4 Cayley–Hamilton theorem (T-24)

**Every square matrix satisfies its own characteristic equation:** if $p(\lambda) = \lambda^n + c_{n-1}\lambda^{n-1} + \dots + c_1\lambda + c_0$, then
$$p(A) = A^n + c_{n-1}A^{n-1} + \dots + c_1A + c_0I = O.$$

Uses:

1. **Verify** the theorem for a given matrix (compute each power and add).
2. **Find $A^{-1}$** without row reduction: multiply $p(A) = O$ by $A^{-1}$ and solve. Works when $c_0 = \pm\det A \ne 0$.
3. **Find a high power** $A^k$ by repeatedly replacing $A^n$ with lower powers.

### Worked example 1 ($2\times2$)

$A = \begin{bmatrix}1&2\\3&4\end{bmatrix}$. $p(\lambda) = \lambda^2 - 5\lambda - 2$ (trace 5, det $-2$).

- **Verify:** $A^2 = \begin{bmatrix}7&10\\15&22\end{bmatrix}$, and $A^2 - 5A - 2I = \begin{bmatrix}7-5-2&10-10\\15-15&22-20-2\end{bmatrix} = O$ ✓.
- **Inverse:** $A^2 - 5A = 2I \Rightarrow A(A - 5I) = 2I \Rightarrow A^{-1} = \tfrac12(A - 5I) = \tfrac12\begin{bmatrix}-4&2\\3&-1\end{bmatrix} = \begin{bmatrix}-2&1\\\tfrac32&-\tfrac12\end{bmatrix}$.
- **$A^3$:** $A^2 = 5A + 2I$, so $A^3 = 5A^2 + 2A = 5(5A+2I) + 2A = 27A + 10I = \begin{bmatrix}37&54\\81&118\end{bmatrix}$.

### Worked example 2 ($3\times3$)

$A = \begin{bmatrix}2&-1&1\\-1&2&-1\\1&-1&2\end{bmatrix}$.
$\det(\lambda I - A) = \lambda^3 - 6\lambda^2 + 9\lambda - 4 = (\lambda-1)^2(\lambda-4)$.

$A^2 = \begin{bmatrix}6&-5&5\\-5&6&-5\\5&-5&6\end{bmatrix}$, $A^3 = A\cdot A^2 = \begin{bmatrix}22&-21&21\\-21&22&-21\\21&-21&22\end{bmatrix}$.

Verify: $A^3 - 6A^2 + 9A - 4I = O$ (entry $(1,1)$: $22 - 36 + 18 - 4 = 0$; entry $(1,2)$: $-21+30-9 = 0$; and so on).

Inverse: $A^3 - 6A^2 + 9A = 4I \Rightarrow A(A^2 - 6A + 9I) = 4I \Rightarrow$
$$A^{-1} = \tfrac14(A^2 - 6A + 9I) = \tfrac14\begin{bmatrix}3&1&-1\\1&3&1\\-1&1&3\end{bmatrix}.$$

## 5.5 Diagonalization (Lecture 27)

$A$ is **diagonalizable** if there is an invertible $P$ with $P^{-1}AP = D$ diagonal. Then $A = PDP^{-1}$.

**Theorem:** an $n\times n$ matrix is diagonalizable **iff it has $n$ linearly independent eigenvectors**, i.e. iff for every eigenvalue, geometric multiplicity = algebraic multiplicity (the eigenspace dimensions add up to $n$).

**Sufficient condition:** $n$ **distinct** eigenvalues ⟹ diagonalizable. (Not necessary: example 3 above has a repeated eigenvalue and is still diagonalizable.)

**Steps:**

1. Find the eigenvalues and a basis of each eigenspace.
2. If you have fewer than $n$ independent eigenvectors in total, **stop: not diagonalizable**.
3. $P = [\mathbf p_1\ \mathbf p_2\ \cdots\ \mathbf p_n]$ (eigenvectors as **columns**).
4. $D = \operatorname{diag}(\lambda_1,\dots,\lambda_n)$ **in the same order** as the columns of $P$.
5. Check $AP = PD$ (easier than computing $P^{-1}AP$).

### Worked example 1

From 5.2 example 2: $P = \begin{bmatrix}-1&1&-1\\0&-1&1\\1&4&1\end{bmatrix}$ (columns for $\lambda = 2, -2, 3$), $\det P = 5\ne0$, and
$$P^{-1}AP = \begin{bmatrix}2&0&0\\0&-2&0\\0&0&3\end{bmatrix}.$$

### Worked example 2 (repeated eigenvalue, still diagonalizable)

From 5.2 example 3: $P = \begin{bmatrix}1&-1&0\\1&1&0\\0&0&1\end{bmatrix}$, $D = \begin{bmatrix}4&0&0\\0&-2&0\\0&0&-2\end{bmatrix}$.

### Worked example 3 (not diagonalizable)

$A = \begin{bmatrix}1&2\\0&1\end{bmatrix}$: only eigenvalue $1$ (multiplicity 2). $I - A = \begin{bmatrix}0&-2\\0&0\end{bmatrix}$ gives $x_2 = 0$ only, so every eigenvector is $t(1,0)$. Only one independent eigenvector for a $2\times2$ → **not diagonalizable**. The same reasoning applies to 5.2 example 4.

### Powers by diagonalization

$A^k = PD^kP^{-1}$, and $D^k$ just raises each diagonal entry to the $k$-th power.

Example: $A = \begin{bmatrix}4&1\\2&3\end{bmatrix}$. $p(\lambda) = \lambda^2 - 7\lambda + 10 = (\lambda-5)(\lambda-2)$.
$\lambda=5$: $(1,1)$; $\lambda = 2$: $(-1,2)$. $P = \begin{bmatrix}1&-1\\1&2\end{bmatrix}$, $P^{-1} = \tfrac13\begin{bmatrix}2&1\\-1&1\end{bmatrix}$.

$$A^k = \frac13\begin{bmatrix}2\cdot5^k + 2^k & 5^k - 2^k\\ 2\cdot5^k - 2\cdot2^k & 5^k + 2\cdot2^k\end{bmatrix}.$$

Check $k=1$: $\tfrac13\begin{bmatrix}12&3\\6&9\end{bmatrix} = A$ ✓. For $k=5$: $A^5 = \begin{bmatrix}2094&1031\\2062&1063\end{bmatrix}$.

### Linear-transformation view

If $T:V\to V$ and $B$ is a basis of eigenvectors, the matrix of $T$ relative to $B$ is the diagonal matrix $D$. (Chapter 4, section 4.7, example 1 is exactly this.)

## Common mistakes

- Taking $\det(A - \lambda I)$ for some steps and $\det(\lambda I - A)$ for others. Either works, but stay with one.
- Losing a sign in the cofactor expansion of $\lambda I - A$. Check with trace and determinant.
- Reporting $\mathbf 0$ as an eigenvector, or forgetting "$t\ne0$".
- Mismatching the order of eigenvalues in $D$ and eigenvectors in $P$.
- Concluding "repeated eigenvalue ⟹ not diagonalizable". You must find the eigenspace dimension.
