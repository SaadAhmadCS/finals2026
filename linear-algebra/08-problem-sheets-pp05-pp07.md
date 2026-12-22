# 08. Problem sheets PP05, PP06, PP07 and teacher notes T-20, T-23, T-24

These came from the class WhatsApp group, not the Drive. Every numeric answer here is checked in [verify/verify.py](verify/verify.py). PP06 and PP07 were the sheets the teacher asked to be handed in on the register, so expect questions in exactly this style on the final.

PP03 and PP04 could not be opened (WhatsApp says the files are no longer on the phone that received them). If someone has them, add them and they can be solved the same way.

---

## PP05: span, linear independence, basis

**Recipe for every question here:** write each vector, polynomial or matrix as a column of coefficients, put the columns side by side, and look at the rank (or the determinant when the matrix is square).

- rank = dimension of the space → the set **spans**.
- rank = number of vectors → the set is **independent**.
- both → **basis**. A square coefficient matrix with $\det \ne 0$ means basis; $\det = 0$ means not.

| Q | Set | Coefficient matrix | Result |
|---|---|---|---|
| 1 | $\{(-1,2),(2,-1),(1,1)\}$ in $\mathbb R^2$ | $\begin{bmatrix}-1&2&1\\2&-1&1\end{bmatrix}$, rank 2 | **Spans** $\mathbb R^2$ (rank 2 = dim). It is dependent (3 vectors in a 2-dim space), so not a basis. |
| 2 | Is $\begin{bmatrix}6&10\\-19&7\end{bmatrix} = aA + bB$? | $2a = 6,\ 4a + b = 10,\ -3a + 5b = -19,\ a - 2b = 7$ | **Yes:** $a = 3,\ b = -2$ (all four equations hold). |
| 3 | $f = 3 + 2e^x - 4\sin x + 5\cos x$ | read off directly | **Yes:** $f = 3f_1 + 2f_2 - 4f_3 + 5f_4$. |
| 4 | $\{1,\ x^2,\ 2+x^2\}$ in $P_2$ | rank 2 | **Does not span** $P_2$ ($\dim P_2 = 3$). No combination gives $x$. Also dependent: $2+x^2 = 2\cdot1 + 1\cdot x^2$. |
| 5 | $\{-2x+x^2,\ 8+x^3,\ -x^2+x^3,\ -4+x^2\}$ in $P_3$ | $4\times4$, $\det = -24$ | **Spans** $P_3$ (and is a basis). |
| 6 | $A,B,C$ in $M_{2,2}$ | $c_1A + c_2B + c_3C = O$ has $c_1 = -2t,\ c_2 = -3t,\ c_3 = t$ | **Dependent:** $C = 2A + 3B$. Check: $2A + 3B = \begin{bmatrix}4-12&-6\\-3&2+15\end{bmatrix} = C$ ✓. |
| 7 | $\{-x+x^2,\ -5+x,\ -5+x^2\}$ in $P_2$ | $\det = 0$ | **Dependent:** $(-x+x^2) + (-5+x) - (-5+x^2) = 0$. |
| 8 | $\{(2,1,-2),(-2,-1,2),(4,2,-4)\}$ | rank 1 | **Not a basis:** $v_2 = -v_1$ and $v_3 = 2v_1$, so the set is dependent and only spans a line. |
| 9 | $\{1,\ x,\ e^x,\ 1+x+e^x\}$ | — | **Dependent:** $c = (1,1,1,-1)$ works, because $1 + x + e^x - (1+x+e^x) = 0$ for every $x$. |
| 10 | $\{-1+t^3,\ 2t^2,\ 3+t,\ 5+2t+2t^2+t^3\}$ in $P_3$ | $\det = 0$ | **Not a basis:** $5+2t+2t^2+t^3 = (-1+t^3) + 2t^2 + 2(3+t)$. |
| 11 | four $2\times2$ matrices | $4\times4$, $\det = 0$, rank 3 | **Not a basis:** $-2M_1 + M_2 - 3M_3 + M_4 = O$. Check entry $(1,1)$: $-2+2-12+12 = 0$. |
| 12 | $\{1,\ e^x,\ \sin x+\cos x,\ \sin x-\cos x\}$ in $W = \operatorname{span}\{1,e^x,\sin x,\cos x\}$ | in the basis $1, e^x, \sin x, \cos x$: $\det = -2$ | **Basis for $W$.** Independent ($\det \ne 0$). Spans, because $\sin x = \tfrac12[(\sin x+\cos x)+(\sin x-\cos x)]$ and $\cos x = \tfrac12[(\sin x+\cos x)-(\sin x-\cos x)]$, so every generator of $W$ is a combination of $S$. |

How to write Q2 in the exam: set $aA + bB$ equal to the matrix, compare entries to get four equations, solve two of them ($a = 3$ from the first, then $b = -2$), and **show the other two also hold**. If one failed, the answer would be "no".

How to write Q9: put $x = 0$, $x = 1$, $x = -1$ into $c_1 + c_2x + c_3e^x + c_4(1+x+e^x) = 0$ only if you want to prove independence. Here a nonzero solution exists, so showing it ($c_1=c_2=c_3=1,\ c_4=-1$) is the whole proof of dependence.

---

## PP06: linear transformations in graphics

All six maps are linear because each is $T(\mathbf x) = A\mathbf x$ for a matrix $A$ (Theorem 6.2 in T-20). In the exam, still verify both properties once: $T(\mathbf u + \mathbf v) = A(\mathbf u+\mathbf v) = A\mathbf u + A\mathbf v$ and $T(c\mathbf u) = A(c\mathbf u) = cA\mathbf u$.

The determinant tells you most of the geometry at once: **area scales by $|\det A|$, and orientation flips when $\det A < 0$.** Use the shoelace formula for signed area: $\tfrac12\sum (x_iy_{i+1} - x_{i+1}y_i)$, vertices taken in order.

### 1. Rotation by 60° (counterclockwise)

$A = \begin{bmatrix}\tfrac12&-\tfrac{\sqrt3}2\\\tfrac{\sqrt3}2&\tfrac12\end{bmatrix}$, $\det A = 1$.

- Image of $v = (2,1)$: $\left(1 - \tfrac{\sqrt3}{2},\ \tfrac12 + \sqrt3\right) \approx (0.134,\ 2.232)$.
- Pre-image of $w = (0,2)$: $A^{-1} = A^T$, so $A^Tw = (\sqrt3,\ 1)$. It exists and is unique.
- Triangle $(0,0),(2,0),(1,2)$ → $(0,0)$, $(1,\sqrt3)$, $\left(\tfrac12 - \sqrt3,\ \tfrac{\sqrt3}2 + 1\right)$.
- Effect: a rigid turn. Side lengths, angles and area (2) are all preserved, and orientation too (signed area stays $+2$ because $\det A = 1$).

### 2. Scaling $T(x,y) = (3x, 2y)$

$A = \operatorname{diag}(3,2)$, $\det A = 6$.

- $T(2,3) = (6,6)$. Pre-image of $(12,10)$: $(4,5)$.
- Rectangle $(0,0),(2,0),(2,1),(0,1)$ → $(0,0),(6,0),(6,2),(0,2)$.
- Width $2 \to 6$, height $1 \to 2$, perimeter $6 \to 16$, area $2 \to 12$ ($= 6 \times 2$).
- Distances are **not** preserved. Angles are **not** preserved in general (non-uniform scaling): the right angles of this axis-aligned rectangle stay right, but the diagonal's angle changes from $\tan^{-1}(1/2)$ to $\tan^{-1}(1/3)$.

### 3. Reflection in the $x$-axis $T(x,y) = (x,-y)$

$A = \operatorname{diag}(1,-1)$, $\det A = -1$.

- $P(3,4) \to (3,-4)$, $Q(-2,5) \to (-2,-5)$. Pre-image of $R(4,-6)$: $(4,6)$.
- Triangle $(1,1),(4,1),(2,4)$ → $(1,-1),(4,-1),(2,-4)$.
- Side lengths, angles and area ($\tfrac92$) preserved. **Orientation reversed**: signed area $+\tfrac92 \to -\tfrac92$ (counterclockwise becomes clockwise).
- Graphics use: draw half of a symmetric object, reflect it to get the other half (mirror images, symmetric sprites and models).

### 4. Shear $T(x,y) = (x+2y,\ y)$

$A = \begin{bmatrix}1&2\\0&1\end{bmatrix}$, $\det A = 1$.

- $P(2,1) \to (4,1)$, $Q(3,2) \to (7,2)$. Pre-image of $R(7,2)$: $y = 2$, $x = 7 - 4 = 3$, so $(3,2)$.
- Rectangle $(0,0),(2,0),(2,1),(0,1)$ → $(0,0),(2,0),(4,1),(2,1)$: a **parallelogram**.
- Preserved: parallelism, area ($2$, since $\det = 1$), orientation. Not preserved: side lengths (the side from $(0,0)$ to $(0,1)$, length 1, becomes length $\sqrt5$) and interior angles (no longer 90°).

### 5. Scale by 2 then rotate 90°: $T(x,y) = (-2y,\ 2x)$

$A = \begin{bmatrix}0&-2\\2&0\end{bmatrix}$, $\det A = 4$.

- $T(3,2) = (-4,6)$. Pre-image of $(-4,6)$: $-2y = -4$, $2x = 6$, so $(3,2)$.
- Square $(0,0),(1,0),(1,1),(0,1)$ → $(0,0),(0,2),(-2,2),(-2,0)$.
- Sides $1 \to 2$, area $1 \to 4$, orientation kept ($\det > 0$), angles kept.
- Order does not matter here: uniform scaling is $2I$, and $2I$ commutes with every matrix, so rotate-then-scale gives the same $A$. (With non-uniform scaling the order would matter.)

### 6. Orthographic projection $T(x,y,z) = (x,y)$

$A = \begin{bmatrix}1&0&0\\0&1&0\end{bmatrix}$ ($2\times3$).

- $T(3,4,5) = (3,4)$.
- Pre-images of $(2,6)$: **every** $(2,6,z)$, $z \in \mathbb R$, a whole line parallel to the $z$-axis.
- Cube: $A,E \to (0,0)$; $B,F \to (1,0)$; $C,G \to (1,1)$; $D,H \to (0,1)$. The cube becomes the unit square.
- Vertices that differ only in $z$ land on the same point because $z$ is discarded (the kernel is the $z$-axis, so $T$ is not one-to-one).
- Lost: depth, so which face is in front, the length of edges along $z$, and volume.

---

## PP07: eigenvalue applications

(The sheet is transcribed in full in the project's sources folder; answers below.)

| Q | Matrix | Characteristic polynomial | Eigenvalues → eigenvectors |
|---|---|---|---|
| 1 PageRank | $\begin{bmatrix}0.5&0.2&0.3\\0.3&0.6&0.2\\0.2&0.2&0.5\end{bmatrix}$ | $(\lambda-1)(\lambda-0.3)^2$ | $1 \to (16,19,14)$; $0.3$ (double) $\to (-1,1,0)$ only |
| 2 PCA | $\begin{bmatrix}5&2&0\\2&5&0\\0&0&2\end{bmatrix}$ | $\lambda^3 - 12\lambda^2 + 41\lambda - 42 = (\lambda-7)(\lambda-3)(\lambda-2)$ | $7 \to (1,1,0)$; $3 \to (-1,1,0)$; $2 \to (0,0,1)$ |
| 3 Spam features | $\begin{bmatrix}4&2&0\\2&4&0\\0&0&1\end{bmatrix}$ | $\lambda^3 - 9\lambda^2 + 20\lambda - 12 = (\lambda-6)(\lambda-2)(\lambda-1)$ | $6 \to (1,1,0)$; $2 \to (-1,1,0)$; $1 \to (0,0,1)$ |
| 4 Graphics | $\operatorname{diag}(3,2,-1)$ | $(\lambda-3)(\lambda-2)(\lambda+1)$ | $3 \to e_1$; $2 \to e_2$; $-1 \to e_3$ |
| 5 Network spread | $\begin{bmatrix}3&1&0\\1&3&0\\0&0&2\end{bmatrix}$ | $\lambda^3 - 8\lambda^2 + 20\lambda - 16 = (\lambda-4)(\lambda-2)^2$ | $4 \to (1,1,0)$; $2$ (double) $\to (-1,1,0),\ (0,0,1)$ |

- **Q1 normalised:** divide $(16,19,14)$ by $16+19+14 = 49$: page ranks $\left(\tfrac{16}{49}, \tfrac{19}{49}, \tfrac{14}{49}\right) \approx (0.327, 0.388, 0.286)$. Page 2 ranks highest. The columns of $A$ each sum to 1 (column-stochastic), which is why 1 is an eigenvalue. Note that $0.3$ is a double root with a one-dimensional eigenspace, so this $A$ is **not diagonalizable** (the sheet only asks for the dominant eigenvector, so this does not block the answer).
- **Q2 meaning:** the largest eigenvalue 7 has direction $(1,1,0)$: features 1 and 2 vary together and carry most of the variance; feature 3 is independent of them.
- **Q3 part 4:** largest eigenvalue 6, direction $(1,1,0)$, i.e. features 1 and 2 increase together; that combined direction best separates the data.
- **Q4:** a diagonal matrix's eigenvalues are its diagonal entries (Theorem 7.3), eigenvectors the coordinate axes. $-1$ means the $z$-direction is flipped.
- **Q5 dominant:** $\lambda = 4$ with $(1,1,0)$. Over time $X_n \approx c\,4^n(1,1,0)$: systems 1 and 2 grow together by a factor of 4 each step and dominate; system 3 grows only by 2.

---

## Teacher notes T-20, T-23, T-24: what they add to files 04 and 05

The notes are Larson textbook pages (sections 6.1 and 7.1, and the Cayley–Hamilton project). Files 04 and 05 already cover the theory. These are the extra examples worth knowing:

- **T-20, Example 4:** $T(1,0,0)=(2,-1,4)$, $T(0,1,0)=(1,5,-2)$, $T(0,0,1)=(0,3,1)$ gives $T(2,3,-2) = 2(2,-1,4)+3(1,5,-2)-2(0,3,1) = (7,7,0)$.
- **T-20, Examples 3, 10, 11:** $\sin x$, $x^2$ and $x+1$ are not linear transformations ($x+1$ fails because $T(0) \ne 0$); the derivative $D_x$ and the definite integral $\int_a^b p(x)\,dx$ are linear.
- **T-23, triangular matrices (Theorem 7.3):** eigenvalues are the diagonal entries, e.g. $\begin{bmatrix}2&0&0\\-1&1&0\\5&3&-3\end{bmatrix}$ has $2, 1, -3$.
- **T-23, multiplicity vs eigenspace:** $\begin{bmatrix}2&1&0\\0&2&0\\0&0&2\end{bmatrix}$ has $\lambda = 2$ with multiplicity 3 but eigenspace dimension 2. In general multiplicity $\ge$ eigenspace dimension.
- **T-24, quick characteristic polynomial for $3\times3$:** $\Delta(t) = t^3 - \operatorname{tr}(A)\,t^2 + (A_{11}+A_{22}+A_{33})\,t - \det A$, where $A_{ii}$ are the cofactors of the diagonal entries. Example: $A = \begin{bmatrix}1&1&2\\0&3&2\\1&3&9\end{bmatrix}$: trace 13, cofactors $21+7+3 = 31$, $\det = 17$, so $t^3 - 13t^2 + 31t - 17$.
- **T-24, powers and inverse:** $A = \begin{bmatrix}1&-2\\3&-4\end{bmatrix}$, $p(\lambda) = \lambda^2+3\lambda+2$. Replace $A^2$ by $-3A-2I$ repeatedly: $A^5 = 31A + 30I = \begin{bmatrix}61&-62\\93&-94\end{bmatrix}$, and $A^{-1} = -\tfrac12(A+3I) = \begin{bmatrix}-2&1\\-\tfrac32&\tfrac12\end{bmatrix}$.
- **T-24, stochastic matrix:** $P = \begin{bmatrix}0.70&0.15&0.15\\0.20&0.80&0.15\\0.10&0.05&0.70\end{bmatrix}$ has eigenvalues $1, 0.65, 0.55$ with eigenvectors $(7,10,4), (0,-1,1), (-2,1,1)$; with $S$ their columns, $S^{-1}PS = \operatorname{diag}(1, 0.65, 0.55)$ and $P^n = SD^nS^{-1}$. From $X_0 = (0.15, 0.20, 0.65)$: $X_1 = (0.2325, 0.2875, 0.48)$ and $X_{15} \approx (0.3333, 0.4756, 0.1911)$, close to the steady state $\tfrac1{21}(7,10,4)$.
- One typo in T-24 Example 9.3(a): it prints "$\Delta(t) + t^2 - 15t + 44$"; it should read $\Delta(t) = t^2 - 15t + 44$.
