# 7. One-page formula and method sheet (MTH231 Linear Algebra)

**Systems.** Row ops: swap; scale by $c\ne0$; $R_i + cR_j$. REF → back-substitute (Gauss); RREF (Gauss-Jordan). Pivot columns = basic variables, others free. Inconsistent iff a row $[0\cdots0\mid c\ne0]$. $\operatorname{rank}A = \operatorname{rank}[A\mid\mathbf b]$: consistent; $=n$ unique, $<n$ infinitely many ($n-\operatorname{rank}$ free). Homogeneous: always consistent; more unknowns than equations ⟹ non-trivial solutions.

**Matrices.** $(AB)^T = B^TA^T$, $(AB)^{-1} = B^{-1}A^{-1}$, $(A^T)^{-1} = (A^{-1})^T$. $AB\ne BA$; no cancellation; $AB = O$ possible with $A,B\ne O$. $A = \tfrac12(A+A^T)+\tfrac12(A-A^T)$; Hermitian $A^* = A$. $\begin{bmatrix}a&b\\c&d\end{bmatrix}^{-1} = \frac1{ad-bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix}$. Inverse: $[A\mid I]\to[I\mid A^{-1}]$.

**Determinants.** $C_{ij} = (-1)^{i+j}M_{ij}$; expand along the row/column with most zeros. Triangular: product of diagonal. Swap: $\times(-1)$; scale a row by $k$: $\times k$; $R_i + cR_j$: no change. $\det A^T = \det A$, $\det(AB) = \det A\det B$, $\det(kA) = k^n\det A$, $\det A^{-1} = 1/\det A$, $\det(\operatorname{adj}A) = (\det A)^{n-1}$. $\operatorname{adj}A = [C_{ij}]^T$, $A^{-1} = \frac{\operatorname{adj}A}{\det A}$, $A\operatorname{adj}A = (\det A)I$. Cramer: $x_i = \det A_i/\det A$. Triangle area $\pm\frac12\left|\begin{smallmatrix}x_1&y_1&1\\x_2&y_2&1\\x_3&y_3&1\end{smallmatrix}\right|$; $=0$ ⟺ collinear.

**Invertible Matrix Theorem** ($n\times n$): invertible ⟺ $\det\ne0$ ⟺ RREF $=I$ ⟺ rank $n$ ⟺ $A\mathbf x=\mathbf 0$ only trivial ⟺ columns independent / span / basis ⟺ $0$ not an eigenvalue ⟺ $\mathbf x\mapsto A\mathbf x$ one-to-one and onto.

**Vector spaces.** 10 axioms (closure +, closure ·, comm., assoc., $\mathbf 0$, $-\mathbf u$, two distributive, assoc. ·, $1\mathbf u = \mathbf u$). Not a space: one failed axiom with numbers. **Subspace test:** $\mathbf 0\in W$, closed under $+$, closed under scalar ·. Homogeneous linear conditions ⟹ subspace; constants, squares, products, $|\ |$, inequalities ⟹ usually not.

**Span / independence.** Vectors as **columns**, row reduce. $\mathbf w$ in span ⟺ $[V\mid\mathbf w]$ consistent. Independent ⟺ $V\mathbf c=\mathbf 0$ only trivial. $n$ vectors in $\mathbb R^n$: $\det\ne0$ ⟺ independent ⟺ span ⟺ basis. $>n$ vectors: dependent; $<n$: cannot span. Contains $\mathbf 0$ ⟹ dependent.

**Basis / dimension.** Basis = independent + spanning. $\dim\mathbb R^n = n$, $\dim P_n = n+1$, $\dim M_{m,n} = mn$. Basis of a subspace: solve its equations, write the general vector as $s\mathbf v_1 + t\mathbf v_2+\dots$.

**Rank / nullity.** Row space basis: non-zero rows of REF. Column space basis: **original** pivot columns. Null space basis: vectors of the free variables. $\operatorname{rank} + \operatorname{nullity} = $ number of **columns**. rank $A$ = rank $A^T$.

**Linear transformations.** $T(\mathbf u+\mathbf v) = T\mathbf u + T\mathbf v$, $T(c\mathbf u) = cT\mathbf u$; $T(\mathbf 0)\ne\mathbf 0$ ⟹ not linear. Standard matrix $A = [T\mathbf e_1\cdots T\mathbf e_n]$ (coefficients of each output = a row). Given images of a non-standard basis: write $\mathbf v$ in that basis, then apply linearity. $\ker T$ = null space (subspace of domain); range = column space (subspace of codomain). $\operatorname{rank}T + \operatorname{nullity}T = \dim(\text{domain})$. One-to-one ⟺ $\ker T = \{\mathbf 0\}$; onto ⟺ rank $=\dim W$; equal dimensions ⟹ one-to-one ⟺ onto. $T_2\circ T_1 \leftrightarrow A_2A_1$; $T^{-1}\leftrightarrow A^{-1}$. Rotation $\begin{bmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{bmatrix}$; projection on $\mathbf w$: $\frac{\mathbf w\mathbf w^T}{\mathbf w^T\mathbf w}$. Matrix relative to $B,B'$: columns $[T(\mathbf v_i)]_{B'}$; $[T\mathbf v]_{B'} = A[\mathbf v]_B$.

**Eigenvalues.** $A\mathbf x=\lambda\mathbf x$, $\mathbf x\ne\mathbf 0$. Solve $\det(\lambda I-A) = 0$; eigenvectors: null space of $\lambda I - A$ (RREF must have a zero row). $2\times2$: $\lambda^2 - (\operatorname{tr})\lambda + \det = 0$. Triangular: diagonal entries. $\sum\lambda = \operatorname{tr}A$, $\prod\lambda = \det A$. $A^{-1}$: $1/\lambda$; $A^k$: $\lambda^k$; $cA$: $c\lambda$; $A+cI$: $\lambda+c$; $A^T$: same. $1\le$ geometric mult. $\le$ algebraic mult.

**Cayley–Hamilton.** $p(\lambda) = \det(\lambda I - A)$ ⟹ $p(A) = O$. $A^{-1}$: from $A^n + \dots + c_1A + c_0I = O$, $A^{-1} = -\frac1{c_0}(A^{n-1}+\dots+c_1I)$. Powers: replace $A^n$ by lower powers repeatedly. $2\times2$: $A^2 = (\operatorname{tr}A)A - (\det A)I$.

**Diagonalization.** Diagonalizable ⟺ $n$ independent eigenvectors ⟺ geometric = algebraic for every $\lambda$. $n$ distinct eigenvalues ⟹ diagonalizable. $P = [\mathbf p_1\cdots\mathbf p_n]$ (eigenvector columns), $D = \operatorname{diag}(\lambda_1,\dots,\lambda_n)$ same order, $P^{-1}AP = D$; check $AP = PD$. $A^k = PD^kP^{-1}$. Symmetric real ⟹ always diagonalizable.

**Exam habits.** Name each row operation on the arrow. Box answers. Verify: $AA^{-1} = I$, plug the solution back, $A\mathbf x = \lambda\mathbf x$, trace and det for eigenvalues, rank + nullity.
