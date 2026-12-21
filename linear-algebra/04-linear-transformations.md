# 4. Linear transformations (Lectures 22–24, teacher notes T-20)

Covers: the definition and how to test it, images and preimages, finding $T$ from its action on a basis, the standard matrix, rotations/reflections/projections, kernel and range, rank and nullity of $T$, one-to-one and onto, composition and inverse, and the matrix of $T$ relative to non-standard bases. The 21 Dec quiz was on this chapter and eigenvalues.

---

## 4.1 Definition

$T: V\to W$ is a **linear transformation** if for all $\mathbf u,\mathbf v\in V$ and every scalar $c$:

1. $T(\mathbf u+\mathbf v) = T(\mathbf u)+T(\mathbf v)$ (preserves addition)
2. $T(c\mathbf u) = cT(\mathbf u)$ (preserves scalar multiplication)

(Equivalently, one condition: $T(c\mathbf u+d\mathbf v) = cT(\mathbf u)+dT(\mathbf v)$.) A linear $T:V\to V$ is a **linear operator**.

Vocabulary: $V$ is the **domain**, $W$ the **codomain**; $T(\mathbf v)$ is the **image** of $\mathbf v$; the set of all images is the **range**; $\{\mathbf v: T(\mathbf v) = \mathbf w\}$ is the **preimage** of $\mathbf w$.

**Properties (Theorem 6.1):** $T(\mathbf 0)=\mathbf 0$, $T(-\mathbf v) = -T(\mathbf v)$, $T(\mathbf u-\mathbf v) = T(\mathbf u)-T(\mathbf v)$, and
$T(c_1\mathbf v_1+\dots+c_n\mathbf v_n) = c_1T(\mathbf v_1)+\dots+c_nT(\mathbf v_n)$.

**Fast "NO" test:** if $T(\mathbf 0)\ne\mathbf 0$, it is not linear. If $T(\mathbf 0) = \mathbf 0$ you still have to check both conditions.

### Worked examples: linear or not?

1. $T(v_1,v_2) = (v_1-v_2,\ v_1+2v_2)$ on $\mathbb R^2$. **Linear.** Let $\mathbf u=(u_1,u_2)$, $\mathbf v = (v_1,v_2)$.
   $T(\mathbf u+\mathbf v) = \big((u_1+v_1)-(u_2+v_2),\ (u_1+v_1)+2(u_2+v_2)\big) = (u_1-u_2,\ u_1+2u_2)+(v_1-v_2,\ v_1+2v_2) = T(\mathbf u)+T(\mathbf v)$.
   $T(c\mathbf u) = (cu_1-cu_2,\ cu_1+2cu_2) = c(u_1-u_2,\ u_1+2u_2) = cT(\mathbf u)$.
2. $T(x,y) = (x+1,\ y)$. **Not linear:** $T(0,0) = (1,0)\ne(0,0)$.
3. $T(x,y) = (x^2,\ y)$. **Not linear:** $T(2(1,0)) = T(2,0) = (4,0)$ but $2T(1,0) = (2,0)$.
4. $T(x,y) = (x,\ 1)$. **Not linear:** $T(0,0) = (0,1)$.
5. $T: M_{m,n}\to M_{n,m}$, $T(A) = A^T$. **Linear:** $(A+B)^T = A^T+B^T$, $(cA)^T = cA^T$.
6. $T: M_{2,2}\to\mathbb R$, $T(A) = \det A$. **Not linear:** $\det(2I) = 4 \ne 2 = 2\det I$.
7. $T: M_{2,2}\to\mathbb R$, $T(A) = a+b+c+d$ (sum of entries) or $T(A)=\operatorname{tr}A$. **Linear.**
8. $D: P_n\to P_{n-1}$, $D(p) = p'$ (the differential operator), and $T(p) = \int_a^b p(x)\,dx$. **Both linear** (derivative and integral of a sum is the sum; constants come out).
9. $f(x) = \sin x$, $f(x) = x+1$: **not** linear transformations of $\mathbb R$, even though $x+1$ is a "linear function" in school algebra.
10. $T(\mathbf v) = A\mathbf v$ for any $m\times n$ matrix $A$ is a linear transformation $\mathbb R^n\to\mathbb R^m$ (Theorem 6.2). The size of $A$ tells you the spaces: $3\times2$ means $\mathbb R^2\to\mathbb R^3$.

### Worked example: image and preimage

$T(v_1,v_2) = (v_1-v_2,\ v_1+2v_2)$.

- Image of $(-1,2)$: $(-1-2,\ -1+4) = (-3,\ 3)$.
- Preimage of $(-1,11)$: solve $v_1 - v_2 = -1$, $v_1+2v_2 = 11$. Subtract: $3v_2 = 12$, so $v_2 = 4$, $v_1 = 3$. Preimage $= \{(3,4)\}$.

## 4.2 A linear transformation is fixed by what it does to a basis

**Standard basis (easy):** $T(1,0,0) = (2,-1,4)$, $T(0,1,0) = (1,5,-2)$, $T(0,0,1) = (0,3,1)$. Then
$T(2,3,-2) = 2(2,-1,4)+3(1,5,-2)-2(0,3,1) = (7,\ 7,\ 0)$.

**Non-standard basis (exam favourite):** $T(1,1,1) = (2,0,-1)$, $T(0,-1,2) = (-3,2,-1)$, $T(1,0,1) = (1,1,0)$. Find $T(3,3,1)$.

Step 1, write $(3,3,1) = a(1,1,1)+b(0,-1,2)+c(1,0,1)$:
$a + c = 3,\quad a - b = 3,\quad a + 2b + c = 1.$
Subtract the first from the third: $2b = -2$, so $b = -1$; then $a = 2$, $c = 1$.

Step 2, use linearity:
$T(3,3,1) = 2(2,0,-1) - (-3,2,-1) + (1,1,0) = (4+3+1,\ 0-2+1,\ -2+1+0) = (8,\ -1,\ -1)$.

## 4.3 The standard matrix (Lecture 24)

For $T:\mathbb R^n\to\mathbb R^m$, the **standard matrix** is
$$A = \big[\,T(\mathbf e_1)\ \ T(\mathbf e_2)\ \cdots\ T(\mathbf e_n)\,\big]\quad (m\times n),\qquad T(\mathbf v) = A\mathbf v.$$

**By inspection:** the coefficients of each output component form a **row** of $A$.

$T(x,y,z) = (x+2y-z,\ 2x+y+z,\ 3x+3y)$ ⟹ $A = \begin{bmatrix}1&2&-1\\2&1&1\\3&3&0\end{bmatrix}$, and $T(1,1,1) = A(1,1,1)^T = (2,4,6)$.

$T(x,y,z) = (x-2y,\ 2x+y)$ ⟹ $A = \begin{bmatrix}1&-2&0\\2&1&0\end{bmatrix}$ ($2\times3$, since $\mathbb R^3\to\mathbb R^2$).

### Geometric transformations of the plane

| Transformation | Standard matrix |
|---|---|
| Rotation anticlockwise by $\theta$ | $\begin{bmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{bmatrix}$ (clockwise: use $-\theta$) |
| Reflection in the $x$-axis, $(x,-y)$ | $\begin{bmatrix}1&0\\0&-1\end{bmatrix}$ |
| Reflection in the $y$-axis, $(-x,y)$ | $\begin{bmatrix}-1&0\\0&1\end{bmatrix}$ |
| Reflection in $y=x$, $(y,x)$ | $\begin{bmatrix}0&1\\1&0\end{bmatrix}$ |
| Reflection in the origin, $(-x,-y)$ | $\begin{bmatrix}-1&0\\0&-1\end{bmatrix}$ |
| Projection onto the $x$-axis, $(x,0)$ | $\begin{bmatrix}1&0\\0&0\end{bmatrix}$ |
| Projection onto the line of $\mathbf w$ | $\dfrac{\mathbf w\mathbf w^T}{\mathbf w^T\mathbf w}$ |
| Reflection in the line of $\mathbf w$ | $2\dfrac{\mathbf w\mathbf w^T}{\mathbf w^T\mathbf w} - I$ |

Examples: rotation by $90^\circ$ is $\begin{bmatrix}0&-1\\1&0\end{bmatrix}$, so it sends $(3,4)$ to $(-4,3)$. Projection onto $\mathbf w = (3,1)$: $\frac1{10}\begin{bmatrix}9&3\\3&1\end{bmatrix}$, which sends $(1,4)$ to $(\tfrac{21}{10},\tfrac{7}{10})$. In $\mathbb R^3$, projection onto the $xy$-plane is $\operatorname{diag}(1,1,0)$.

## 4.4 Kernel and range (Lecture 23)

- $\ker T = \{\mathbf v\in V: T(\mathbf v) = \mathbf 0\}$, a **subspace of $V$** (the domain).
- $\operatorname{range}T = \{T(\mathbf v):\mathbf v\in V\}$, a **subspace of $W$** (the codomain).
- For $T(\mathbf x) = A\mathbf x$: $\ker T$ = null space of $A$; $\operatorname{range}T$ = column space of $A$.
- $\operatorname{rank}T = \dim\operatorname{range}T$, $\operatorname{nullity}T = \dim\ker T$.
- **Dimension theorem (rank–nullity):** $\operatorname{rank}T + \operatorname{nullity}T = \dim V$ (the **domain**).

### Worked example 1

$T(x,y,z) = (x+2y-z,\ 2x+y+z,\ 3x+3y)$, $A = \begin{bmatrix}1&2&-1\\2&1&1\\3&3&0\end{bmatrix}\xrightarrow{\text{RREF}}\begin{bmatrix}1&0&1\\0&1&-1\\0&0&0\end{bmatrix}$.

- **Kernel:** $z = t$, $x = -t$, $y = t$ → $\ker T = \operatorname{span}\{(-1,1,1)\}$, **nullity 1**. (Check: $T(-1,1,1) = (-1+2-1,\ -2+1+1,\ -3+3) = \mathbf 0$ ✓.)
- **Range:** pivot columns 1, 2 of $A$ → basis $\{(1,2,3),(2,1,3)\}$, **rank 2**. It is the plane $c = a+b$ in $\mathbb R^3$.
- Check: $2+1 = 3 = \dim\mathbb R^3$ ✓.
- $T$ is **not one-to-one** (kernel is not $\{\mathbf 0\}$) and **not onto** (rank $2 < 3$).

### Worked example 2: $T:\mathbb R^5\to\mathbb R^4$

$A = \begin{bmatrix}1&2&0&1&-1\\2&1&3&1&0\\-1&0&-2&0&1\\0&0&0&2&8\end{bmatrix}\xrightarrow{\text{RREF}}\begin{bmatrix}1&0&2&0&-1\\0&1&-1&0&-2\\0&0&0&1&4\\0&0&0&0&0\end{bmatrix}$

Free $x_3 = s$, $x_5 = t$: $x_1 = -2s+t$, $x_2 = s+2t$, $x_4 = -4t$.

- $\ker T$ basis $\{(-2,1,1,0,0),\ (1,2,0,-4,1)\}$, nullity 2.
- Range basis (columns 1, 2, 4 of $A$): $\{(1,2,-1,0),(2,1,0,0),(1,1,0,2)\}$, rank 3.
- $3+2 = 5$ ✓.

### Kernels you should know by sight

| $T$ | Kernel | Range |
|---|---|---|
| zero transformation $V\to W$ | all of $V$ | $\{\mathbf 0\}$ |
| identity $V\to V$ | $\{\mathbf 0\}$ | $V$ |
| projection $(x,y,z)\mapsto(x,y,0)$ | the $z$-axis | the $xy$-plane |
| $D: P_3\to P_2$, $p\mapsto p'$ | constant polynomials (nullity 1) | all of $P_2$ (rank 3); $3+1 = 4 = \dim P_3$ |
| $A\mapsto A^T$ on $M_{3,2}$ | the zero matrix only | all of $M_{2,3}$ |
| $\operatorname{tr}: M_{2,2}\to\mathbb R$ | matrices with $a+d = 0$ (nullity 3) | $\mathbb R$ (rank 1) |

## 4.5 One-to-one, onto, isomorphism

- **One-to-one** (injective): $T(\mathbf u) = T(\mathbf v)\Rightarrow\mathbf u=\mathbf v$. **Test: $\ker T = \{\mathbf 0\}$** (nullity 0).
- **Onto** (surjective): every $\mathbf w\in W$ is an image. **Test: $\operatorname{rank}T = \dim W$.**
- If $\dim V = \dim W$ (for example $T: V\to V$), then **one-to-one ⟺ onto** (from the teacher's notes in Lecture 23).
- For $T(\mathbf x) = A\mathbf x$ with $A$ square: one-to-one ⟺ onto ⟺ $\det A\ne0$.
- One-to-one **and** onto = **isomorphism**. $V$ and $W$ (finite-dimensional) are isomorphic iff $\dim V = \dim W$; e.g. $P_3\cong M_{2,2}\cong\mathbb R^4$.
- $T:\mathbb R^n\to\mathbb R^m$ with $n > m$ cannot be one-to-one; with $n < m$ cannot be onto.

## 4.6 Composition and inverse

- $(T_2\circ T_1)(\mathbf v) = T_2(T_1(\mathbf v))$ has standard matrix **$A_2A_1$** (apply $T_1$ first, so its matrix is on the right).
  Example: $T_1(x,y) = (x-2y,\ 2x+3y)$, $T_2(x,y) = (y,0)$. $A_1 = \begin{bmatrix}1&-2\\2&3\end{bmatrix}$, $A_2 = \begin{bmatrix}0&1\\0&0\end{bmatrix}$.
  $T_2\circ T_1$: $A_2A_1 = \begin{bmatrix}2&3\\0&0\end{bmatrix}$; $T_1\circ T_2$: $A_1A_2 = \begin{bmatrix}0&1\\0&2\end{bmatrix}$. Different, as expected.
- $T:\mathbb R^n\to\mathbb R^n$ is **invertible** iff its standard matrix $A$ is invertible, and $T^{-1}$ has matrix $A^{-1}$.
  Example: $T(x_1,x_2,x_3) = (x_1,\ x_1+x_2,\ x_1+x_2+x_3)$, $A = \begin{bmatrix}1&0&0\\1&1&0\\1&1&1\end{bmatrix}$, $A^{-1} = \begin{bmatrix}1&0&0\\-1&1&0\\0&-1&1\end{bmatrix}$, so $T^{-1}(x_1,x_2,x_3) = (x_1,\ x_2-x_1,\ x_3-x_2)$.
  $T(x,y) = (x+y,\ 3x+3y)$ is **not** invertible ($\det = 0$).

## 4.7 Matrix of $T$ relative to bases $B$ and $B'$

For $T: V\to W$ with basis $B = \{\mathbf v_1,\dots,\mathbf v_n\}$ of $V$ and $B'$ of $W$:
$$A = \big[\,[T(\mathbf v_1)]_{B'}\ \cdots\ [T(\mathbf v_n)]_{B'}\,\big],\qquad [T(\mathbf v)]_{B'} = A[\mathbf v]_B.$$

**Recipe:** apply $T$ to each vector of $B$, write each result in coordinates of $B'$, use those coordinates as the columns.

### Worked example 1

$T(x,y) = (x+y,\ 2x-y)$, $B = \{(1,2),(-1,1)\}$, $B'$ = standard.
$T(1,2) = (3,0)$, $T(-1,1) = (0,-3)$ → $A = \begin{bmatrix}3&0\\0&-3\end{bmatrix}$. (A diagonal matrix: $B$ consists of eigenvectors, see chapter 5.)

### Worked example 2

$T:\mathbb R^2\to\mathbb R^3$, $T(x,y) = (x+y,\ x,\ y)$, $B = \{(1,-1),(0,1)\}$, $B' = \{(1,1,0),(0,1,1),(1,0,1)\}$.

- $T(1,-1) = (0,1,-1)$. Solve $a(1,1,0)+b(0,1,1)+c(1,0,1) = (0,1,-1)$: $a+c = 0$, $a+b = 1$, $b+c = -1$ → $a = 1, b = 0, c = -1$.
- $T(0,1) = (1,0,1) = 0(1,1,0)+0(0,1,1)+1(1,0,1)$.

$$A = \begin{bmatrix}1&0\\0&0\\-1&1\end{bmatrix}.$$

Check with $\mathbf v = (5,4)$: $[\mathbf v]_B = (5,9)$ because $5(1,-1)+9(0,1) = (5,4)$. Then $A[\mathbf v]_B = (5,\ 0,\ 4)$, so $T(\mathbf v) = 5(1,1,0)+0(0,1,1)+4(1,0,1) = (9,5,4)$. Directly: $T(5,4) = (9,5,4)$ ✓.

## Common mistakes

- Putting $T(\mathbf e_i)$ in **rows**. They are the **columns** of the standard matrix.
- Writing $A_1A_2$ for $T_2\circ T_1$. It is $A_2A_1$.
- Using $\dim W$ instead of $\dim V$ in rank–nullity. It is always the **domain**.
- Showing linearity with one numerical example. A proof needs general vectors; only a "not linear" answer can be a single counterexample.
