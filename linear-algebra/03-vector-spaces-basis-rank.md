# 3. Vector spaces, subspaces, span, independence, basis, dimension, rank and nullity (Lectures 12–21)

This is the theory-heavy middle of the course. The 11 Dec quiz covered linear combinations, spanning sets, independence and basis, so expect a long question from this chapter in the final.

---

## 3.1 Vectors in $\mathbb R^n$ (T-12)

$\mathbf u = (u_1,\dots,u_n)$. Addition and scalar multiplication are componentwise. $\mathbf u-\mathbf v = \mathbf u + (-1)\mathbf v$. They satisfy the ten properties below, which become the axioms of a vector space.

## 3.2 Vector space (T-13, Lecture 15)

A set $V$ with an addition and a scalar multiplication is a **vector space** if for all $\mathbf u,\mathbf v,\mathbf w\in V$ and scalars $c,d$:

| # | Axiom | Name |
|---|---|---|
| 1 | $\mathbf u+\mathbf v \in V$ | closure under addition |
| 2 | $\mathbf u+\mathbf v=\mathbf v+\mathbf u$ | commutative |
| 3 | $\mathbf u+(\mathbf v+\mathbf w)=(\mathbf u+\mathbf v)+\mathbf w$ | associative |
| 4 | there is $\mathbf 0\in V$ with $\mathbf u+\mathbf 0=\mathbf u$ | additive identity |
| 5 | there is $-\mathbf u\in V$ with $\mathbf u+(-\mathbf u)=\mathbf 0$ | additive inverse |
| 6 | $c\mathbf u\in V$ | closure under scalar multiplication |
| 7 | $c(\mathbf u+\mathbf v)=c\mathbf u+c\mathbf v$ | distributive |
| 8 | $(c+d)\mathbf u=c\mathbf u+d\mathbf u$ | distributive |
| 9 | $c(d\mathbf u)=(cd)\mathbf u$ | associative |
| 10 | $1\mathbf u=\mathbf u$ | scalar identity |

**Standard vector spaces:** $\mathbb R^n$, $M_{m,n}$ (all $m\times n$ matrices), $P_n$ (polynomials of degree $\le n$, plus the zero polynomial), $P$ (all polynomials), $C(-\infty,\infty)$, $C[a,b]$ (continuous functions).

**To show something is NOT a vector space, one failed axiom with a concrete counterexample is enough:**

- Integers $\mathbb Z$: $\tfrac12(1) = \tfrac12 \notin \mathbb Z$ (axiom 6 fails).
- Polynomials of degree **exactly** 2: $x^2 + (1+x-x^2) = 1+x$ has degree 1 (axiom 1 fails).
- $\mathbb R^2$ with $c(x_1,x_2) = (cx_1, 0)$: $1(1,1) = (1,0) \ne (1,1)$ (axiom 10 fails).
- First-quadrant vectors $\{(x,y): x\ge0,\ y\ge0\}$: $-1(1,1) = (-1,-1)$ is outside (axiom 6 fails).

Properties in any vector space: $0\mathbf v = \mathbf 0$, $c\mathbf 0 = \mathbf 0$, $c\mathbf v=\mathbf 0 \Rightarrow c=0$ or $\mathbf v=\mathbf 0$, $(-1)\mathbf v = -\mathbf v$.

## 3.3 Subspaces (Lectures 16–17)

A non-empty subset $W$ of a vector space $V$ is a **subspace** iff it is closed under addition and scalar multiplication. In practice use the **three-step test**:

1. $\mathbf 0 \in W$? (If not, stop: not a subspace.)
2. $\mathbf u,\mathbf v\in W \Rightarrow \mathbf u+\mathbf v\in W$?
3. $\mathbf u\in W,\ c\in\mathbb R \Rightarrow c\mathbf u\in W$?

**Quick rule:** a set defined by **homogeneous linear** equations (right side 0, no squares, no products, no constants) is a subspace. A constant term, a square, a product, $|\cdot|$, or an inequality usually breaks it.

### Worked examples

1. $W = \{(x,y,z): x+2y-z=0\}$ in $\mathbb R^3$. **Subspace.** $\mathbf 0$: $0+0-0=0$ ✓. If $\mathbf u,\mathbf v\in W$ then $(u_1+v_1)+2(u_2+v_2)-(u_3+v_3) = (u_1+2u_2-u_3)+(v_1+2v_2-v_3) = 0+0 = 0$ ✓. And $cu_1+2cu_2-cu_3 = c\cdot 0 = 0$ ✓. (Geometrically: a plane through the origin.)
2. $W = \{(x,y,z): x+y+z=1\}$. **Not a subspace:** $(0,0,0)$ gives $0\ne1$.
3. $W = \{(x, x^2)\}$. **Not a subspace:** $(1,1)\in W$ but $2(1,1) = (2,2)$ and $2 \ne 2^2$.
4. Symmetric $n\times n$ matrices in $M_{n,n}$. **Subspace:** $O^T=O$; $(A+B)^T = A^T+B^T = A+B$; $(cA)^T = cA^T = cA$.
5. Singular $2\times2$ matrices. **Not a subspace:** $\begin{bmatrix}1&0\\0&0\end{bmatrix}+\begin{bmatrix}0&0\\0&1\end{bmatrix} = I$, which is invertible.
6. $W = \{p\in P_2 : p(1) = 0\}$. **Subspace:** zero polynomial gives $0$; $(p+q)(1) = 0+0$; $(cp)(1) = c\cdot 0$.
7. The solution set of $A\mathbf x = \mathbf 0$ is always a subspace of $\mathbb R^n$ (the **null space**). The solution set of $A\mathbf x=\mathbf b$ with $\mathbf b\ne\mathbf 0$ never is (it misses $\mathbf 0$).

Facts: the intersection of two subspaces is a subspace; the union usually is not. The subspaces of $\mathbb R^3$ are: $\{\mathbf 0\}$, lines through the origin, planes through the origin, and $\mathbb R^3$.

## 3.4 Linear combinations and span

$\mathbf w$ is a **linear combination** of $\mathbf v_1,\dots,\mathbf v_k$ if $\mathbf w = c_1\mathbf v_1+\dots+c_k\mathbf v_k$ for some scalars. **Method:** put the $\mathbf v_i$ as **columns**, augment with $\mathbf w$, row reduce. Consistent ↔ yes.

**Worked example.** $\mathbf v_1=(1,2,3)$, $\mathbf v_2=(0,1,2)$, $\mathbf v_3=(-1,0,1)$.

(a) Is $\mathbf w = (1,1,1)$ a linear combination?

$$\left[\begin{array}{ccc|c}1&0&-1&1\\2&1&0&1\\3&2&1&1\end{array}\right]\to\left[\begin{array}{ccc|c}1&0&-1&1\\0&1&2&-1\\0&0&0&0\end{array}\right]$$

Consistent, with $c_3 = t$ free: $c_1 = 1+t$, $c_2 = -1-2t$. Taking $t=0$: $\mathbf w = \mathbf v_1 - \mathbf v_2$. **Yes** (in infinitely many ways).

(b) Is $\mathbf w = (1,-2,2)$? The reduction ends in a row $[0\ 0\ 0\mid 1]$. **No.**

**Span:** $\operatorname{span}(S)$ = the set of all linear combinations of $S$. It is always a subspace (the smallest one containing $S$). $S$ **spans** $V$ if every vector of $V$ is a combination of $S$.

**Test for $n$ vectors in $\mathbb R^n$:** they span $\mathbb R^n$ iff the matrix with them as columns has $\det\ne 0$. For other counts, they span $\mathbb R^m$ iff the matrix has a pivot in **every row** (rank $m$).

- $\{(1,2,3),(0,1,2),(-1,0,1)\}$: $\det = 0$, does **not** span $\mathbb R^3$ (it spans a plane, as part (b) shows).
- $\{(1,2,3),(0,1,2),(-2,0,1)\}$: $\det = -1 \ne 0$, **spans** $\mathbb R^3$.
- Fewer than $n$ vectors can never span $\mathbb R^n$.

## 3.5 Linear independence

$S=\{\mathbf v_1,\dots,\mathbf v_k\}$ is **linearly independent** if $c_1\mathbf v_1+\dots+c_k\mathbf v_k = \mathbf 0$ forces $c_1=\dots=c_k=0$. Otherwise it is **dependent**, and then at least one vector is a combination of the others.

**Method:** solve the homogeneous system with the vectors as columns. Only the trivial solution ↔ independent. A free variable ↔ dependent, and the non-trivial solution gives the dependence relation.

Quick facts:

- Any set containing $\mathbf 0$ is dependent.
- Two vectors are dependent iff one is a multiple of the other.
- More than $n$ vectors in $\mathbb R^n$ are always dependent.
- $n$ vectors in $\mathbb R^n$: independent iff $\det\ne0$.

**Worked example (polynomials).** Is $\{p_1 = 1+x-2x^2,\ p_2 = 2+5x-x^2,\ p_3 = x+x^2\}$ independent in $P_2$?

$c_1p_1+c_2p_2+c_3p_3 = 0$; compare constants, $x$, $x^2$:

$$\begin{cases}c_1+2c_2 = 0\\ c_1+5c_2+c_3=0\\ -2c_1-c_2+c_3=0\end{cases}\quad\to\quad \begin{bmatrix}1&2&0\\1&5&1\\-2&-1&1\end{bmatrix},\ \det = 0.$$

Solving: $c_1 = 2t,\ c_2 = -t,\ c_3 = 3t$. **Dependent:** $2p_1 - p_2 + 3p_3 = 0$. (Check: $2+2x-4x^2-2-5x+x^2+3x+3x^2 = 0$ ✓.)

**Worked example (matrices).** $A_1=\begin{bmatrix}2&1\\0&1\end{bmatrix}, A_2=\begin{bmatrix}3&0\\2&1\end{bmatrix}, A_3=\begin{bmatrix}1&0\\2&0\end{bmatrix}$ in $M_{2,2}$. Comparing the four entries gives the system with coefficient matrix $\begin{bmatrix}2&3&1\\1&0&0\\0&2&2\\1&1&0\end{bmatrix}$, which has rank 3 = number of unknowns, so only $c_1=c_2=c_3=0$. **Independent.**

## 3.6 Basis and dimension (Lecture 20)

A **basis** of $V$ is a set that is (1) linearly independent and (2) spans $V$.

- Every vector has a **unique** representation in a given basis.
- All bases of $V$ have the same number of vectors: that number is $\dim V$.
- Standard dimensions: $\dim\mathbb R^n = n$, $\dim P_n = n+1$, $\dim M_{m,n} = mn$, $\dim\{\mathbf 0\} = 0$.
- **Shortcut (Theorem 4.12):** if $\dim V = n$, then any $n$ independent vectors form a basis, and any $n$ vectors that span form a basis. So for $n$ vectors in $\mathbb R^n$ just check $\det\ne0$.
- If $\dim V = n$: more than $n$ vectors are dependent; fewer than $n$ cannot span.

Standard bases: $\mathbb R^3$: $\{\mathbf e_1,\mathbf e_2,\mathbf e_3\}$; $P_3$: $\{1,x,x^2,x^3\}$; $M_{2,2}$: the four matrices with a single 1.

**Worked example: basis and dimension of a subspace.** $W = \{(a,b,c,d): a-2b+c=0,\ b+d=0\}$.

Solve: $d = s$, $c = t$ free; $b = -s$; $a = 2b - c = -2s - t$. So
$(a,b,c,d) = s(-2,-1,0,1) + t(-1,0,1,0)$.

**Basis** $\{(-2,-1,0,1),\ (-1,0,1,0)\}$, **$\dim W = 2$** (the two vectors are clearly not multiples of each other).

Another: $W=\{(d,\ c-d,\ c)\} = \{c(0,1,1) + d(1,-1,0)\}$: basis $\{(0,1,1),(1,-1,0)\}$, dimension 2.

**Coordinates.** In basis $B = \{(1,0,1),(0,-1,2),(2,3,-5)\}$, the vector $(1,2,-1)$ has $[\mathbf x]_B = (5,-8,-2)$, because $5(1,0,1) - 8(0,-1,2) - 2(2,3,-5) = (1,2,-1)$. Find them by solving the system with the basis vectors as columns.

## 3.7 Row space, column space, null space, rank, nullity (Lecture 21)

For an $m\times n$ matrix $A$:

| Space | Lives in | Basis by |
|---|---|---|
| Row space | $\mathbb R^n$ | non-zero rows of **any echelon form** of $A$ |
| Column space (= range of $\mathbf x\mapsto A\mathbf x$) | $\mathbb R^m$ | the columns of the **original $A$** in the pivot positions |
| Null space $N(A)$ = solutions of $A\mathbf x=\mathbf 0$ | $\mathbb R^n$ | the vectors multiplying the free variables in the general solution |

- $\operatorname{rank}A$ = dim row space = dim column space = number of pivots.
- $\operatorname{nullity}A$ = dim null space = number of free variables.
- **Rank–nullity theorem:** $\operatorname{rank}A + \operatorname{nullity}A = n$ (number of **columns**).
- $\operatorname{rank}A = \operatorname{rank}A^T$; $\operatorname{rank}A \le \min(m,n)$.
- Row operations keep the row space but **change** the column space, which is why you take column-space vectors from the original matrix.

### Worked example (all of it at once)

$A=\begin{bmatrix}1&3&1&3\\0&1&1&0\\-3&0&6&-1\\3&4&-2&1\\2&0&-4&-2\end{bmatrix}\quad\xrightarrow{\text{RREF}}\quad\begin{bmatrix}1&0&-2&0\\0&1&1&0\\0&0&0&1\\0&0&0&0\\0&0&0&0\end{bmatrix}$

- Pivots in columns 1, 2, 4 → **rank 3**.
- **Row space basis:** $\{(1,0,-2,0),(0,1,1,0),(0,0,0,1)\}$.
- **Column space basis** (columns 1, 2, 4 of the original $A$): $\{(1,0,-3,3,2),\ (3,1,0,4,0),\ (3,0,-1,1,-2)\}$.
- **Null space:** $x_3 = t$ free, $x_1 = 2t$, $x_2 = -t$, $x_4 = 0$ → basis $\{(2,-1,1,0)\}$, **nullity 1**.
- Check: $3 + 1 = 4$ columns ✓.

### Rank and systems

For $A\mathbf x = \mathbf b$ with $A$ of size $m\times n$:

- Consistent iff $\mathbf b$ is in the column space of $A$ iff $\operatorname{rank}A = \operatorname{rank}[A\mid\mathbf b]$.
- If $\mathbf x_p$ is one solution, **every** solution is $\mathbf x = \mathbf x_p + \mathbf x_h$ with $\mathbf x_h\in N(A)$.

## Common mistakes

- Proving a subspace with numbers only. A proof must use general $\mathbf u,\mathbf v,c$; a counterexample must use specific numbers.
- Taking the column-space basis from the RREF columns. Use the **original** columns.
- Saying "the null space is $\{\mathbf 0\}$, so its basis is $\{\mathbf 0\}$". The basis of $\{\mathbf 0\}$ is the empty set and its dimension is 0.
- Rank–nullity uses the number of **columns**, not rows.
