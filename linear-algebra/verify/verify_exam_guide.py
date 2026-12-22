"""Checks every number in linear-algebra/EXAM-GUIDE.md with SymPy.

Run:  python3 -m pip install sympy   (once)
      python3 linear-algebra/verify/verify_exam_guide.py
Prints "ALL CHECKS PASSED" or stops at the first wrong answer.
"""
from sympy import Matrix, Rational as R, eye, zeros, symbols, expand, factor, diag, simplify, sqrt

lam, n, t, s = symbols('lambda n t s')
count = 0


def check(name, got, want):
    global count
    if isinstance(got, Matrix) or isinstance(want, Matrix):
        ok = Matrix(got) == Matrix(want)
    else:
        ok = simplify(got - want) == 0
    assert ok, f"{name}: got {got}, want {want}"
    count += 1


def cp(A):
    return expand(A.charpoly(lam).as_expr())


def minors(A):
    return Matrix(A.rows, A.cols, lambda i, j: A.minor(i, j))


def eig(name, A, v, ev):
    v = Matrix(v)
    assert any(x != 0 for x in v), name
    check(name, A * v, ev * v)


def shoelace(pts):
    return R(1, 2) * sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1]
                         for i in range(len(pts)))


# ---------- Section 2 basic skills ----------
check("skill2", Matrix([[3, 5], [2, 4]]).det(), 2)
check("skill3", Matrix([[1, 2, 3], [0, 1, 4], [5, 6, 0]]).det(), 1)
check("skill5", Matrix([[2, -1], [1, 3]]) * Matrix([1, 2]), Matrix([0, 7]))

# ---------- T1 eigenvalues ----------
A = Matrix([[4, 0, 1], [-2, 1, 0], [-2, 0, 1]])
check("T1 cp", cp(A), lam**3 - 6 * lam**2 + 11 * lam - 6)
check("T1 cp factored", cp(A), expand((lam - 1) * (lam - 2) * (lam - 3)))
check("T1 trace", A.trace(), 6)
check("T1 det", A.det(), 6)
check("T1 I-A", eye(3) - A, Matrix([[-3, 0, -1], [2, 0, 0], [2, 0, 0]]))
check("T1 2I-A", 2 * eye(3) - A, Matrix([[-2, 0, -1], [2, 1, 0], [2, 0, 1]]))
check("T1 3I-A", 3 * eye(3) - A, Matrix([[-1, 0, -1], [2, 2, 0], [2, 0, 2]]))
eig("T1 v1", A, [0, 1, 0], 1)
eig("T1 v2", A, [-1, 2, 2], 2)
eig("T1 v3", A, [-1, 1, 1], 3)
check("T1 Av2", A * Matrix([-1, 2, 2]), Matrix([-2, 4, 4]))
check("T1 Av3", A * Matrix([-1, 1, 1]), Matrix([-3, 3, 3]))
# PageRank normalisation (PP07 Q1)
PR = Matrix([[R(5, 10), R(2, 10), R(3, 10)], [R(3, 10), R(6, 10), R(2, 10)], [R(2, 10), R(2, 10), R(5, 10)]])
eig("PP07 pagerank", PR, [16, 19, 14], 1)
check("PP07 normalised", Matrix([16, 19, 14]) / 49, Matrix([R(16, 49), R(19, 49), R(14, 49)]))
assert abs(float(R(16, 49)) - 0.327) < 5e-4 and abs(float(R(19, 49)) - 0.388) < 5e-4 and abs(float(R(14, 49)) - 0.286) < 5e-4
count += 1
assert Matrix(diag(3, 2, -1)).eigenvals() == {3: 1, 2: 1, -1: 1}; count += 1

# ---------- T2 linear transformations ----------
T = Matrix([[2, -1], [1, 3]])
x1, y1, x2, y2, c = symbols('x1 y1 x2 y2 c')
f = lambda x, y: Matrix([2 * x - y, x + 3 * y])
check("T2 additive", f(x1 + x2, y1 + y2), f(x1, y1) + f(x2, y2))
check("T2 homogeneous", f(c * x1, c * y1), (c * f(x1, y1)).applyfunc(expand))
check("T2 image", T * Matrix([1, 2]), Matrix([0, 7]))
check("T2 preimage", T.solve(Matrix([1, 11])), Matrix([2, 3]))
check("T2 det", T.det(), 7)
tri = [T * Matrix(p) for p in [(0, 0), (2, 0), (0, 1)]]
check("T2 tri", Matrix.hstack(*tri), Matrix([[0, 4, -1], [0, 2, 3]]))
check("T2 area before", shoelace([(0, 0), (2, 0), (0, 1)]), 1)
check("T2 area after", shoelace([(0, 0), (4, 2), (-1, 3)]), 7)
check("T2 length", sqrt(4**2 + 2**2), sqrt(20))

# ---------- T3 determinant, adjoint, inverse ----------
B = Matrix([[1, 2, 3], [0, 1, 4], [5, 6, 0]])
check("T3 minors", minors(B), Matrix([[-24, -20, -5], [-18, -15, -4], [5, 4, 1]]))
check("T3 cofactors", B.cofactor_matrix(), Matrix([[-24, 20, -5], [18, -15, 4], [5, -4, 1]]))
check("T3 det", B.det(), 1)
check("T3 det col1", 1 * (-24) + 0 * 18 + 5 * 5, 1)
check("T3 adj", B.adjugate(), Matrix([[-24, 18, 5], [20, -15, -4], [-5, 4, 1]]))
check("T3 inv", B.inv(), Matrix([[-24, 18, 5], [20, -15, -4], [-5, 4, 1]]))
# row-operation steps
M = Matrix.hstack(B, eye(3))
M[2, :] = M[2, :] - 5 * M[0, :]
check("T3 step1", M, Matrix([[1, 2, 3, 1, 0, 0], [0, 1, 4, 0, 1, 0], [0, -4, -15, -5, 0, 1]]))
M[2, :] = M[2, :] + 4 * M[1, :]
check("T3 step2", M[2, :], Matrix([[0, 0, 1, -5, 4, 1]]))
M[1, :] = M[1, :] - 4 * M[2, :]
M[0, :] = M[0, :] - 3 * M[2, :]
check("T3 step3", M, Matrix([[1, 2, 0, 16, -12, -3], [0, 1, 0, 20, -15, -4], [0, 0, 1, -5, 4, 1]]))
M[0, :] = M[0, :] - 2 * M[1, :]
check("T3 step4", M[:, 3:], B.inv())
check("T3 verify", B * B.inv(), eye(3))
check("T3 verify2", B.inv() * B, eye(3))

# ---------- T4 REF, rank, systems ----------
C = Matrix([[1, 2, -1, 3], [2, 4, 1, 0], [1, 2, 2, -3]])
ref = C.copy()
ref[1, :] = ref[1, :] - 2 * ref[0, :]
ref[2, :] = ref[2, :] - ref[0, :]
check("T4 step1", ref, Matrix([[1, 2, -1, 3], [0, 0, 3, -6], [0, 0, 3, -6]]))
ref[2, :] = ref[2, :] - ref[1, :]
ref[1, :] = ref[1, :] / 3
check("T4 REF", ref, Matrix([[1, 2, -1, 3], [0, 0, 1, -2], [0, 0, 0, 0]]))
rr, piv = C.rref()
check("T4 RREF", rr, Matrix([[1, 2, 0, 1], [0, 0, 1, -2], [0, 0, 0, 0]]))
assert piv == (0, 2); count += 1
check("T4 rank", C.rank(), 2)
Acoef, b = C[:, :3], C[:, 3]
sol = Matrix([1 - 2 * t, t, -2])
check("T4 general sol", Acoef * sol, b)
check("T4 t=0", Acoef * Matrix([1, 0, -2]), b)
check("T4 homog", C * (s * Matrix([-2, 1, 0, 0]) + t * Matrix([-1, 0, 2, 1])), zeros(3, 1))
check("T4 nullity", len(C.nullspace()), 2)

# ---------- T5 span, independence, basis ----------
S = Matrix([[1, 2, 1], [2, 1, -1], [1, 0, 2]])
check("T5 det", S.det(), -9)
check("T5 combo", S.solve(Matrix([1, 2, 4])), Matrix([2, -1, 1]))
aug = Matrix.hstack(S, Matrix([1, 2, 4]))
aug[1, :] = aug[1, :] - 2 * aug[0, :]
aug[2, :] = aug[2, :] - aug[0, :]
check("T5 step1", aug, Matrix([[1, 2, 1, 1], [0, -3, -3, 0], [0, -2, 1, 3]]))
aug[1, :] = -aug[1, :] / 3
aug[2, :] = aug[2, :] + 2 * aug[1, :]
check("T5 step2", aug, Matrix([[1, 2, 1, 1], [0, 1, 1, 0], [0, 0, 3, 3]]))
# polynomials 1+x, x+x^2, 1+2x+x^2 as columns (const, x, x^2)
Pm = Matrix([[1, 0, 1], [1, 1, 2], [0, 1, 1]])
check("T5 poly det", Pm.det(), 0)
check("T5 poly relation", Pm * Matrix([-1, -1, 1]), zeros(3, 1))

# ---------- T6 Cayley-Hamilton ----------
E = Matrix([[1, 2], [3, 4]])
check("T6 cp", cp(E), lam**2 - 5 * lam - 2)
check("T6 A2", E**2, Matrix([[7, 10], [15, 22]]))
check("T6 CH", E**2 - 5 * E - 2 * eye(2), zeros(2, 2))
check("T6 inv", (E - 5 * eye(2)) / 2, E.inv())
check("T6 inv value", E.inv(), Matrix([[-2, 1], [R(3, 2), -R(1, 2)]]))
check("T6 A3", 27 * E + 10 * eye(2), E**3)
check("T6 A3 value", E**3, Matrix([[37, 54], [81, 118]]))
check("T6 3x3 CH", A**3 - 6 * A**2 + 11 * A - 6 * eye(3), zeros(3, 3))
check("T6 3x3 A2", A**2, Matrix([[14, 0, 5], [-10, 1, -2], [-10, 0, -1]]))
check("T6 3x3 inv", (A**2 - 6 * A + 11 * eye(3)) / 6, A.inv())
check("T6 3x3 inv value", A.inv(), Matrix([[R(1, 6), 0, -R(1, 6)], [R(1, 3), 1, -R(1, 3)], [R(1, 3), 0, R(2, 3)]]))

# ---------- T7 diagonalization ----------
P = Matrix([[0, -1, -1], [1, 2, 1], [0, 2, 1]])
D = diag(1, 2, 3)
check("T7 AP", A * P, Matrix([[0, -2, -3], [1, 4, 3], [0, 4, 3]]))
check("T7 AP=PD", A * P, P * D)
check("T7 detP", P.det(), -1)
check("T7 PinvAP", P.inv() * A * P, D)
F = Matrix([[4, 1], [2, 3]])
check("T7 F cp", cp(F), expand((lam - 5) * (lam - 2)))
eig("T7 F v5", F, [1, 1], 5)
eig("T7 F v2", F, [1, -2], 2)
PF = Matrix([[1, 1], [1, -2]])
check("T7 PF inv", PF.inv(), Matrix([[2, 1], [1, -1]]) / 3)
An = PF * diag(5**n, 2**n) * PF.inv()
want = Matrix([[2 * 5**n + 2**n, 5**n - 2**n], [2 * 5**n - 2 * 2**n, 5**n + 2 * 2**n]]) / 3
check("T7 An", An.applyfunc(simplify), want.applyfunc(simplify))
for k in (1, 2, 5):
    check(f"T7 An n={k}", want.subs(n, k), F**k)
J2 = Matrix([[2, 1], [0, 2]])
check("T7 not diag", len((2 * eye(2) - J2).nullspace()), 1)
assert not J2.is_diagonalizable(); count += 1

# ---------- T8 kernel, range ----------
K = Matrix([[1, 2, -1], [2, 4, 1], [3, 6, 0]])
rr, piv = K.rref()
check("T8 rref", rr, Matrix([[1, 2, 0], [0, 0, 1], [0, 0, 0]]))
assert piv == (0, 2); count += 1
check("T8 kernel", K * Matrix([-2, 1, 0]), zeros(3, 1))
check("T8 nullity", len(K.nullspace()), 1)
check("T8 rank", K.rank(), 2)
check("T8 range", Matrix.hstack(K[:, 0], K[:, 2]), Matrix([[1, -1], [2, 1], [3, 0]]))

# ---------- T9 subspace ----------
check("T9 U", 2**2 - 2, 2)  # (2,2): 2 != 4

# ---------- T10 ----------
check("T10 basis images", 2 * Matrix([2, -1, 4]) + 3 * Matrix([1, 5, -2]) - 2 * Matrix([0, 3, 1]), Matrix([7, 7, 0]))

# ---------- Practice answers ----------
P1a = Matrix([[2, 1], [1, 2]])
check("P1a cp", cp(P1a), expand((lam - 3) * (lam - 1)))
eig("P1a v3", P1a, [1, 1], 3)
eig("P1a v1", P1a, [1, -1], 1)
P1b = Matrix([[2, 0, 0], [0, 3, 4], [0, 4, 9]])
check("P1b cp", cp(P1b), expand((lam - 2) * (lam - 1) * (lam - 11)))
check("P1b cp form", cp(P1b), expand((lam - 2) * ((lam - 3) * (lam - 9) - 16)))
eig("P1b v2", P1b, [1, 0, 0], 2)
eig("P1b v1", P1b, [0, -2, 1], 1)
eig("P1b v11", P1b, [0, 1, 2], 11)
eig("P1c", F, [1, 1], 5)

check("P2a", Matrix([0 + 0, 0 + 1]), Matrix([0, 1]))
P2b = Matrix([[1, -1, 0], [0, 1, 1]])
check("P2b rref", P2b.rref()[0], Matrix([[1, 0, 1], [0, 1, 1]]))
check("P2b ker", P2b * Matrix([-1, -1, 1]), zeros(2, 1))
check("P2b rank", P2b.rank(), 2)
P2c = Matrix([[1, 1], [1, -1]])
check("P2c image", P2c * Matrix([2, 3]), Matrix([5, -1]))
check("P2c pre", P2c.solve(Matrix([4, 2])), Matrix([3, 1]))
check("P2c det", P2c.det(), -2)

H = Matrix([[2, 1, 0], [1, 0, 1], [0, 1, 2]])
check("P3 minors", minors(H), Matrix([[-1, 2, 1], [2, 4, 2], [1, 2, -1]]))
check("P3 cof", H.cofactor_matrix(), Matrix([[-1, -2, 1], [-2, 4, -2], [1, -2, -1]]))
check("P3 det", H.det(), -4)
check("P3 adj", H.adjugate(), Matrix([[-1, -2, 1], [-2, 4, -2], [1, -2, -1]]))
check("P3 inv", H.inv(), Matrix([[R(1, 4), R(1, 2), -R(1, 4)], [R(1, 2), -1, R(1, 2)], [-R(1, 4), R(1, 2), R(1, 4)]]))

sysA = Matrix([[1, 2, 1, 4], [2, 5, 3, 9], [1, 3, 2, 5]])
check("P4a rref", sysA.rref()[0], Matrix([[1, 0, -1, 2], [0, 1, 1, 1], [0, 0, 0, 0]]))
check("P4a sol", sysA[:, :3] * Matrix([2 + t, 1 - t, t]), sysA[:, 3])
Kb = Matrix([[1, 1, 1], [2, 3, 1], [3, 4, 0]])
check("P4b det", Kb.det(), -2)

check("P5a det", Matrix([[1, 0, 1], [1, 1, 2], [0, 1, 1]]).det(), 0)
check("P5a rel", Matrix([1, 1, 0]) + Matrix([0, 1, 1]), Matrix([1, 2, 1]))
check("P5b det", Matrix([[1, 1, 0], [1, -1, 0], [0, 0, 1]]).det(), -2)
check("P5c", 2 * Matrix([[1, 1], [0, 1]]) + 3 * Matrix([[0, 1], [1, 0]]), Matrix([[2, 5], [3, 2]]))

J = Matrix([[2, 1], [1, 3]])
check("P6 cp", cp(J), lam**2 - 5 * lam + 5)
check("P6 A2", J**2, Matrix([[5, 5], [5, 10]]))
check("P6 CH", J**2 - 5 * J + 5 * eye(2), zeros(2, 2))
check("P6 inv", (5 * eye(2) - J) / 5, J.inv())
check("P6 inv value", J.inv(), Matrix([[R(3, 5), -R(1, 5)], [-R(1, 5), R(2, 5)]]))
check("P6 A3", 20 * J - 25 * eye(2), J**3)
check("P6 A3 value", J**3, Matrix([[15, 20], [20, 35]]))

P7a = Matrix([[1, 1], [0, 2]])
check("P7a", Matrix([[1, 1], [0, 1]]).inv() * P7a * Matrix([[1, 1], [0, 1]]), diag(1, 2))
assert not Matrix([[2, 1], [0, 2]]).is_diagonalizable(); count += 1

N = Matrix([[1, 1, 1, 1], [1, 2, 3, 4]])
check("P8 rref", N.rref()[0], Matrix([[1, 0, -1, -2], [0, 1, 2, 3]]))
check("P8 null1", N * Matrix([1, -2, 1, 0]), zeros(2, 1))
check("P8 null2", N * Matrix([2, -3, 0, 1]), zeros(2, 1))
check("P8 rank", N.rank(), 2)

check("P9c", (Matrix([[1, 0], [0, 0]]) + Matrix([[0, 0], [0, 1]])).det(), 1)

# ---------- Section 8: easy / medium / hard ----------
k = symbols('k')
assert Matrix([[3, 5, 1], [0, -2, 4], [0, 0, 7]]).eigenvals() == {3: 1, -2: 1, 7: 1}; count += 1
EM = Matrix([[2, 2], [1, 3]])
check("8 T1 med cp", cp(EM), expand((lam - 1) * (lam - 4)))
eig("8 T1 med v4", EM, [1, 1], 4)
eig("8 T1 med v1", EM, [-2, 1], 1)
# hard: eigenvalues 1, 2, 4 -> use a diagonal example (any similar matrix gives the same numbers)
Hm = diag(1, 2, 4)
check("8 T1 hard det", Hm.det(), 8)
check("8 T1 hard tr", Hm.trace(), 7)
assert (Hm.inv()).eigenvals() == {1: 1, R(1, 2): 1, R(1, 4): 1}; count += 1
Q = Hm**2 - 3 * Hm + eye(3)
assert Q.eigenvals() == {-1: 2, 5: 1}; count += 1
check("8 T1 hard detQ", Q.det(), 5)
check("8 T1 hard A-2I", (Hm - 2 * eye(3)).det(), 0)
check("8 T1 rotation", cp(Matrix([[0, -1], [1, 0]])), lam**2 + 1)

check("8 T2 easy", Matrix([[3, 0], [1, -1]]) * Matrix([2, 5]), Matrix([6, -3]))
check("8 T2 med a", Matrix([4, 4]) - 2 * Matrix([2, 1]), Matrix([0, 2]))
check("8 T2 med b", Matrix([[1, 1, 0], [0, 1, 1]]) * Matrix([1 - t, t, 2 - t]), Matrix([1, 2]))
TH = Matrix([[2, 1], [2, -1]])
check("8 T2 hard T11", TH * Matrix([1, 1]), Matrix([3, 1]))
check("8 T2 hard T1-1", TH * Matrix([1, -1]), Matrix([1, 3]))
check("8 T2 hard T42", TH * Matrix([4, 2]), Matrix([10, 6]))
check("8 T2 hard combo", 3 * Matrix([3, 1]) + Matrix([1, 3]), Matrix([10, 6]))

check("8 T3 easy det", Matrix([[2, 3], [1, 4]]).det(), 5)
check("8 T3 easy inv", Matrix([[2, 3], [1, 4]]).inv(), Matrix([[4, -3], [-1, 2]]) / 5)
check("8 T3 med", Matrix([[1, 0, 2, 0], [3, 1, 0, 0], [0, 0, 1, 0], [2, 0, 4, 5]]).det(), 5)
Ad = Matrix([[-2, 0, 0], [0, 1, 0], [0, 0, 1]])  # any 3x3 with det -2
check("8 T3 hard 2A", (2 * Ad).det(), -16)
check("8 T3 hard inv", Ad.inv().det(), -R(1, 2))
check("8 T3 hard adj", Ad.adjugate().det(), 4)
Ad2 = Matrix([[1, 2, 0], [3, 4, 0], [0, 0, 1]])  # det -2, not symmetric
check("8 T3 hard 3ATAinv", (3 * Ad2.T * Ad2.inv()).det(), 27)

check("8 T4 easy", Matrix([[1, 1], [2, -1]]).solve(Matrix([5, 1])), Matrix([2, 3]))
check("8 T4 hard det", factor(Matrix([[1, 1, k], [1, k, 1], [k, 1, 1]]).det()), -(k - 1)**2 * (k + 2))
for kv in (1, -2):
    assert len(Matrix([[1, 1, kv], [1, kv, 1], [kv, 1, 1]]).nullspace()) > 0; count += 1

check("8 T5 med det", Matrix([[1, 0, 1], [1, 2, 0], [0, 1, -1]]).det(), -1)
check("8 T5 hard det", expand(Matrix([[1, 0, k], [k, 1, 0], [0, k, 1]]).det()), 1 + k**3)
check("8 T5 hard factor", expand((k + 1) * (k**2 - k + 1)), 1 + k**3)

CH = Matrix([[3, 1], [2, 2]])
check("8 T6 cp", cp(CH), lam**2 - 5 * lam + 4)
check("8 T6 CH", CH**2 - 5 * CH + 4 * eye(2), zeros(2, 2))
check("8 T6 inv", (5 * eye(2) - CH) / 4, CH.inv())
check("8 T6 inv value", CH.inv(), Matrix([[R(1, 2), -R(1, 4)], [-R(1, 2), R(3, 4)]]))
check("8 T6 A3", 21 * CH - 20 * eye(2), CH**3)
check("8 T6 A4", 85 * CH - 84 * eye(2), CH**4)
check("8 T6 A5", 341 * CH - 340 * eye(2), CH**5)
check("8 T6 A5 value", CH**5, Matrix([[683, 341], [682, 342]]))

DG = Matrix([[5, -2], [-2, 2]])
check("8 T7 cp", cp(DG), expand((lam - 1) * (lam - 6)))
PG = Matrix([[1, -2], [2, 1]])
check("8 T7 AP", DG * PG, Matrix([[1, -12], [2, 6]]))
check("8 T7 AP=PD", DG * PG, PG * diag(1, 6))
GA = Matrix([[2, 0, 0], [1, 2, 0], [0, 0, 3]])
GB = Matrix([[2, 0, 0], [0, 2, 0], [1, 0, 3]])
check("8 T7 rank A-2I", (GA - 2 * eye(3)).rank(), 2)
check("8 T7 rank B-2I", (GB - 2 * eye(3)).rank(), 1)
assert not GA.is_diagonalizable() and GB.is_diagonalizable(); count += 1
eig("8 T7 B v1", GB, [0, 1, 0], 2)
eig("8 T7 B v2", GB, [-1, 0, 1], 2)
eig("8 T7 B v3", GB, [0, 0, 1], 3)

check("8 T9 hard", (Matrix([1, 0]) + Matrix([0, 1]))[0] * (Matrix([1, 0]) + Matrix([0, 1]))[1], 1)

print(f"ALL CHECKS PASSED ({count} checks)")
