"""Checks every numerical answer in the Linear Algebra notes with SymPy.

Run:  python3 -m pip install sympy   (once)
      python3 linear-algebra/verify/verify.py
Prints "ALL CHECKS PASSED" or stops at the first wrong answer.
"""
from sympy import Matrix, Rational as R, eye, zeros, symbols, factor, expand, diag, simplify

lam, k, n = symbols('lambda k n')
count = 0


def check(name, got, want):
    global count
    if isinstance(got, Matrix) or isinstance(want, Matrix):
        ok = Matrix(got) == Matrix(want)
    else:
        ok = simplify(got - want) == 0
    assert ok, f"{name}: got {got}, want {want}"
    count += 1


def minors(A):
    return Matrix(A.rows, A.cols, lambda i, j: A.minor(i, j))


def charpoly(A):
    return expand(A.charpoly(lam).as_expr())


def is_eigvec(A, v, ev):
    return Matrix(A) * Matrix(v) == ev * Matrix(v) and any(x != 0 for x in v)


# ---------------- 01 systems and matrices ----------------
A = Matrix([[1, 1, 1], [2, -1, 1], [1, 2, -1]])
check("01 ex1", A.LUsolve(Matrix([6, 3, 2])), Matrix([1, 2, 3]))
aug = Matrix([[1, 2, -1, 1, 3], [2, 4, 1, -1, 0], [3, 6, 0, 0, 3]])
check("01 ex2 rref", aug.rref()[0], Matrix([[1, 2, 0, 0, 1], [0, 0, 1, -1, -2], [0, 0, 0, 0, 0]]))
s, t = symbols('s t')
x = Matrix([1 - 2*s, s, -2 + t, t])
check("01 ex2 sol", aug[:, :4] * x, aug[:, 4])
aug3 = Matrix([[1, 1, 1, 2], [1, 2, 3, 3], [2, 3, 4, 6]])
check("01 ex3 rank", Matrix([aug3[:, :3].rank(), aug3.rank()]), Matrix([2, 3]))
K = Matrix([[1, 1, k], [1, k, 1], [k, 1, 1]])
check("01 ex4 det", factor(K.det()), factor(-(k - 1)**2 * (k + 2)))
check("01 ex4 k=1 rank", K.subs(k, 1).rank(), 1)
check("01 ex4 k=-2 inconsistent", K.subs(k, -2).row_join(Matrix([1, 1, 1])).rank(), 3)
H5 = Matrix([[1, 1, -2], [2, 1, -1], [3, 2, -3]])
check("01 ex5", H5 * Matrix([-1, 3, 1]), zeros(3, 1))
check("01 ex5 nullity", 3 - H5.rank(), 1)
A_, B_ = Matrix([[1, 1], [0, 1]]), Matrix([[1, 0], [1, 1]])
check("01 AB", A_ * B_, Matrix([[2, 1], [1, 1]]))
check("01 BA", B_ * A_, Matrix([[1, 1], [1, 2]]))
A_, B_, C_ = Matrix([[1, 0], [0, 0]]), Matrix([[1, 2], [3, 4]]), Matrix([[1, 2], [0, 0]])
check("01 AB=AC", A_ * B_, A_ * C_)
check("01 zero divisor", Matrix([[1, -1], [1, -1]]) * Matrix([[1, 1], [1, 1]]), zeros(2))
S = Matrix([[1, 2, 3], [4, 5, 6], [7, 8, 10]])
check("01 sym", (S + S.T) / 2, Matrix([[1, 3, 5], [3, 5, 7], [5, 7, 10]]))
check("01 skew", (S - S.T) / 2, Matrix([[0, -1, -2], [1, 0, -1], [2, 1, 0]]))
from sympy import I as i_
Hm = Matrix([[2, 1 + i_, 2 - i_], [1 - i_, 3, 1 + 2*i_], [2 + i_, 1 - 2*i_, 4]])
check("01 hermitian", Hm.H, Hm)
X = Matrix([[1, 2, 2], [2, 1, 2], [2, 2, 1]])
check("01 PP01 Q8 X^2", X**2, Matrix([[9, 8, 8], [8, 9, 8], [8, 8, 9]]))
check("01 PP01 Q8", X**2 - 4*X - 5*eye(3), zeros(3))
A9 = Matrix([[2, 1], [3, -3]])
check("01 PP01 Q9", A9**2 + (-9) * eye(2), (-1) * A9)
Ai = Matrix([[1, 2, 3], [2, 5, 3], [1, 0, 8]])
check("01 inverse", Ai.inv(), Matrix([[-40, 16, 9], [13, -5, -3], [5, -2, -1]]))
check("01 x=A^-1 b", Ai.inv() * Matrix([1, 1, 1]), Matrix([-15, 5, 2]))
check("01 pp02 Q13 singular", Matrix([[1, 2], [2, 4]]).det(), 0)

# ---------------- 02 determinants ----------------
check("02 PP02 Q1", Matrix([[2, -1, 4], [0, 3, 5], [0, 0, -2]]).det(), -12)
check("02 PP02 Q2", Matrix([[1, 2, 3], [4, 5, 6], [7, 8, 9]]).det(), 0)
D = Matrix([[1, 0, 2], [3, -1, 4], [5, 2, 1]])
check("02 PP02 Q3", D.det(), 13)
E = D.copy(); E[1, :] = 3 * E[1, :]
check("02 PP02 Q3 E", E.det(), 39)
F = Matrix([[2, 1, 3], [4, -1, 0], [1, 5, 2]]); G = F.copy(); G[1, :] = G[1, :] + 2 * G[0, :]
check("02 PP02 Q4", Matrix([F.det(), G.det()]), Matrix([51, 51]))
check("02 PP02 Q5", Matrix([[1, 2, 3], [1, 2, 3], [4, 5, 6]]).det(), 0)
J = Matrix([[1, 0, 2], [-1, 3, 1], [0, 2, 4]]); Kk = Matrix([[2, 1, 0], [0, 1, 3], [1, 0, 2]])
check("02 PP02 Q6", Matrix([J.det(), Kk.det(), (J*Kk).det(), (J+Kk).det()]), Matrix([6, 7, 42, 46]))
L = Matrix([[3, 1, 2], [0, -1, 4], [5, 2, 0]])
check("02 PP02 Q7", Matrix([L.det(), L.T.det()]), Matrix([6, 6]))
check("02 PP02 Q8", Matrix([[1, 2, 3], [-1, 4, 6], [1, 1, 1]]).det(), -3)
check("02 PP02 Q9", (4 * D).det(), 832)
Q = Matrix([[2, 1, 0], [1, 1, 1], [0, 1, 1]])
check("02 PP02 Q10", Matrix([Q.det(), Q.inv().det()]), Matrix([-1, -1]))
Ad = Matrix([[-1, 3, 2], [0, -2, 1], [1, 0, -2]])
check("02 ex1 cof", Ad.cofactor_matrix(), Matrix([[4, 1, 2], [6, 0, 3], [7, 1, 2]]))
check("02 ex1 minors", minors(Ad), Matrix([[4, -1, 2], [-6, 0, -3], [7, -1, 2]]))
check("02 ex1 det", Ad.det(), 3)
check("02 ex1 adj", Ad.adjugate(), Matrix([[4, 6, 7], [1, 0, 1], [2, 3, 2]]))
check("02 ex1 inv", Ad.inv(), Ad.adjugate() / 3)
D4 = Matrix([[1, -2, 3, 0], [-1, 1, 0, 2], [0, 2, 0, 3], [3, 4, 0, -2]])
check("02 ex2 3x3", Matrix([[-1, 1, 2], [0, 2, 3], [3, 4, -2]]).det(), 13)
check("02 ex2", D4.det(), 39)
Cr = Matrix([[-1, 2, -3], [2, 0, 1], [3, -4, 4]]); bc = Matrix([1, 0, 2])
dets = []
for c in range(3):
    Ci = Cr.copy(); Ci[:, c] = bc; dets.append(Ci.det())
check("02 cramer dets", Matrix([Cr.det()] + dets), Matrix([10, 8, -15, -16]))
check("02 cramer sol", Cr.LUsolve(bc), Matrix([R(4, 5), R(-3, 2), R(-8, 5)]))
check("02 area", Matrix([[1, 0, 1], [2, 2, 1], [4, 3, 1]]).det(), -3)
check("02 collinear", Matrix([[-2, -2, 1], [1, 1, 1], [7, 5, 1]]).det(), -6)
xx, yy = symbols('x y')
check("02 line", expand(Matrix([[xx, yy, 1], [2, 4, 1], [-1, 3, 1]]).det()), xx - 3*yy + 10)

# ---------------- 03 vector spaces ----------------
V = Matrix([[1, 0, -1], [2, 1, 0], [3, 2, 1]])
check("03 S det", V.det(), 0)
check("03 lin comb", Matrix([1, 2, 3]) - Matrix([0, 1, 2]), Matrix([1, 1, 1]))
check("03 not comb", V.row_join(Matrix([1, -2, 2])).rank(), 3)
check("03 span det", Matrix([[1, 0, -2], [2, 1, 0], [3, 2, 1]]).det(), -1)
P1, P2, P3 = Matrix([1, 1, -2]), Matrix([2, 5, -1]), Matrix([0, 1, 1])
check("03 poly dep", 2*P1 - P2 + 3*P3, zeros(3, 1))
check("03 poly det", Matrix.hstack(P1, P2, P3).det(), 0)
check("03 matrices indep", Matrix([[2, 3, 1], [1, 0, 0], [0, 2, 2], [1, 1, 0]]).rank(), 3)
Wm = Matrix([[1, -2, 1, 0], [0, 1, 0, 1]])
check("03 W basis1", Wm * Matrix([-2, -1, 0, 1]), zeros(2, 1))
check("03 W basis2", Wm * Matrix([-1, 0, 1, 0]), zeros(2, 1))
check("03 W dim", 4 - Wm.rank(), 2)
Bb = Matrix([[1, 0, 2], [0, -1, 3], [1, 2, -5]])
check("03 coords", Bb.LUsolve(Matrix([1, 2, -1])), Matrix([5, -8, -2]))
A5 = Matrix([[1, 3, 1, 3], [0, 1, 1, 0], [-3, 0, 6, -1], [3, 4, -2, 1], [2, 0, -4, -2]])
check("03 rank ex rref", A5.rref()[0][:3, :], Matrix([[1, 0, -2, 0], [0, 1, 1, 0], [0, 0, 0, 1]]))
check("03 rank", A5.rank(), 3)
check("03 pivots", Matrix(A5.rref()[1]), Matrix([0, 1, 3]))
check("03 null", A5 * Matrix([2, -1, 1, 0]), zeros(5, 1))

# ---------------- 04 linear transformations ----------------
T = lambda v: Matrix([v[0] - v[1], v[0] + 2*v[1]])
check("04 image", T([-1, 2]), Matrix([-3, 3]))
check("04 preimage", T([3, 4]), Matrix([-1, 11]))
check("04 std basis", 2*Matrix([2, -1, 4]) + 3*Matrix([1, 5, -2]) - 2*Matrix([0, 3, 1]), Matrix([7, 7, 0]))
Bm = Matrix([[1, 0, 1], [1, -1, 0], [1, 2, 1]])  # columns (1,1,1),(0,-1,2),(1,0,1)
check("04 nonstd coef", Bm.LUsolve(Matrix([3, 3, 1])), Matrix([2, -1, 1]))
check("04 nonstd image", 2*Matrix([2, 0, -1]) - Matrix([-3, 2, -1]) + Matrix([1, 1, 0]), Matrix([8, -1, -1]))
At = Matrix([[1, 2, -1], [2, 1, 1], [3, 3, 0]])
check("04 T(1,1,1)", At * Matrix([1, 1, 1]), Matrix([2, 4, 6]))
check("04 rref", At.rref()[0], Matrix([[1, 0, 1], [0, 1, -1], [0, 0, 0]]))
check("04 ker", At * Matrix([-1, 1, 1]), zeros(3, 1))
check("04 rank", At.rank(), 2)
check("04 range plane", Matrix([[1, 2, 3], [2, 1, 3]]) * Matrix([1, 1, -1]), zeros(2, 1))
A54 = Matrix([[1, 2, 0, 1, -1], [2, 1, 3, 1, 0], [-1, 0, -2, 0, 1], [0, 0, 0, 2, 8]])
check("04 R5 rref", A54.rref()[0], Matrix([[1, 0, 2, 0, -1], [0, 1, -1, 0, -2], [0, 0, 0, 1, 4], [0, 0, 0, 0, 0]]))
check("04 R5 ker1", A54 * Matrix([-2, 1, 1, 0, 0]), zeros(4, 1))
check("04 R5 ker2", A54 * Matrix([1, 2, 0, -4, 1]), zeros(4, 1))
check("04 rot90", Matrix([[0, -1], [1, 0]]) * Matrix([3, 4]), Matrix([-4, 3]))
w = Matrix([3, 1]); Pw = w * w.T / (w.T * w)[0]
check("04 proj", Pw * Matrix([1, 4]), Matrix([R(21, 10), R(7, 10)]))
A1, A2 = Matrix([[1, -2], [2, 3]]), Matrix([[0, 1], [0, 0]])
check("04 T2T1", A2 * A1, Matrix([[2, 3], [0, 0]]))
check("04 T1T2", A1 * A2, Matrix([[0, 1], [0, 2]]))
check("04 Tinv", Matrix([[1, 0, 0], [1, 1, 0], [1, 1, 1]]).inv(), Matrix([[1, 0, 0], [-1, 1, 0], [0, -1, 1]]))
check("04 relB1", Matrix([[1, 1], [2, -1]]) * Matrix([[1, -1], [2, 1]]), Matrix([[3, 0], [0, -3]]))
Bp = Matrix([[1, 0, 1], [1, 1, 0], [0, 1, 1]])
check("04 relB2 col1", Bp.LUsolve(Matrix([0, 1, -1])), Matrix([1, 0, -1]))
check("04 relB2 col2", Bp.LUsolve(Matrix([1, 0, 1])), Matrix([0, 0, 1]))
Arel = Matrix([[1, 0], [0, 0], [-1, 1]])
check("04 relB2 image", Bp * (Arel * Matrix([5, 9])), Matrix([9, 5, 4]))

# ---------------- 05 eigenvalues ----------------
E1 = Matrix([[2, -12], [1, -5]])
check("05 ex1 cp", factor(charpoly(E1)), factor((lam + 1)*(lam + 2)))
assert is_eigvec(E1, [4, 1], -1) and is_eigvec(E1, [3, 1], -2); count += 1
E2 = Matrix([[1, -1, -1], [1, 3, 1], [-3, 1, -1]])
check("05 ex2 cp", charpoly(E2), expand((lam - 2)*(lam + 2)*(lam - 3)))
assert is_eigvec(E2, [-1, 0, 1], 2) and is_eigvec(E2, [1, -1, 4], -2) and is_eigvec(E2, [-1, 1, 1], 3); count += 1
check("05 ex2 det", E2.det(), -12)
E3 = Matrix([[1, 3, 0], [3, 1, 0], [0, 0, -2]])
check("05 ex3 cp", charpoly(E3), expand((lam - 4)*(lam + 2)**2))
assert is_eigvec(E3, [1, 1, 0], 4) and is_eigvec(E3, [-1, 1, 0], -2) and is_eigvec(E3, [0, 0, 1], -2); count += 1
E4 = Matrix([[2, 0, 0], [1, 2, 0], [0, 0, 3]])
check("05 ex4 geo mult", 3 - (2*eye(3) - E4).rank(), 1)
check("05 ex4 not diag", E4.is_diagonalizable(), False)
Ev = Matrix([[1, -2, 1], [0, 0, 0], [0, 1, 1]])
assert is_eigvec(Ev, [-3, -1, 1], 0); count += 1
CH = Matrix([[1, 2], [3, 4]])
check("05 CH2 verify", CH**2 - 5*CH - 2*eye(2), zeros(2))
check("05 CH2 inv", CH.inv(), (CH - 5*eye(2)) / 2)
check("05 CH2 A3", CH**3, 27*CH + 10*eye(2))
check("05 CH2 A3 value", CH**3, Matrix([[37, 54], [81, 118]]))
CH3 = Matrix([[2, -1, 1], [-1, 2, -1], [1, -1, 2]])
check("05 CH3 cp", charpoly(CH3), lam**3 - 6*lam**2 + 9*lam - 4)
check("05 CH3 A2", CH3**2, Matrix([[6, -5, 5], [-5, 6, -5], [5, -5, 6]]))
check("05 CH3 A3", CH3**3, Matrix([[22, -21, 21], [-21, 22, -21], [21, -21, 22]]))
check("05 CH3 verify", CH3**3 - 6*CH3**2 + 9*CH3 - 4*eye(3), zeros(3))
check("05 CH3 inv", CH3.inv(), Matrix([[3, 1, -1], [1, 3, 1], [-1, 1, 3]]) / 4)
P = Matrix([[-1, 1, -1], [0, -1, 1], [1, 4, 1]])
check("05 diag1", P.inv() * E2 * P, diag(2, -2, 3))
check("05 diag1 detP", P.det(), 5)
P = Matrix([[1, -1, 0], [1, 1, 0], [0, 0, 1]])
check("05 diag2", P.inv() * E3 * P, diag(4, -2, -2))
check("05 not diag", Matrix([[1, 2], [0, 1]]).is_diagonalizable(), False)
Ap = Matrix([[4, 1], [2, 3]]); P = Matrix([[1, -1], [1, 2]])
check("05 power P", P.inv() * Ap * P, diag(5, 2))
nn = symbols('nn', integer=True, nonnegative=True)
formula = Matrix([[2*5**nn + 2**nn, 5**nn - 2**nn], [2*5**nn - 2*2**nn, 5**nn + 2*2**nn]]) / 3
for kk in range(1, 7):
    check(f"05 power formula k={kk}", formula.subs(nn, kk), Ap**kk)
check("05 A^5", Ap**5, Matrix([[2094, 1031], [2062, 1063]]))

# ---------------- 06 midterm ----------------
A = Matrix([[4, 8, 4], [3, 1, 3], [14, 4, 6]])
check("06 mid minors", minors(A), Matrix([[-6, -24, -2], [32, -32, -96], [20, 0, -20]]))
check("06 mid cof", A.cofactor_matrix(), Matrix([[-6, 24, -2], [-32, -32, 96], [20, 0, -20]]))
check("06 mid det", A.det(), 160)
check("06 mid adj", A.adjugate(), Matrix([[-6, -32, 20], [24, -32, 0], [-2, 96, -20]]))
check("06 mid inv", A.inv(), Matrix([[R(-3, 80), R(-1, 5), R(1, 8)], [R(3, 20), R(-1, 5), 0], [R(-1, 80), R(3, 5), R(-1, 8)]]))
B = Matrix([[4, 6, -1, 2], [3, 1, 4, -5], [5, -1, 5, 4]])
check("06 mid B rref", B.rref()[0], Matrix([[1, 0, 0, R(263, 74)], [0, 1, 0, R(-191, 74)], [0, 0, 1, R(-121, 37)]]))
check("06 mid B rank", B.rank(), 3)
Bs = B.copy(); Bs[0, :] = Bs[0, :] - Bs[1, :]; Bs[1, :] -= 3*Bs[0, :]; Bs[2, :] -= 5*Bs[0, :]; Bs[2, :] = 14*Bs[2, :] - 26*Bs[1, :]
check("06 mid B REF", Bs, Matrix([[1, 5, -5, 7], [0, -14, 19, -26], [0, 0, -74, 242]]))
check("06 mid homog", B * Matrix([-263, 191, 242, 74]), zeros(3, 1))

# ---------------- 06 practice ----------------
check("P1", Matrix([[2, 1, -1], [-3, -1, 2], [-2, 1, 2]]).LUsolve(Matrix([8, -11, -3])), Matrix([2, 3, -1]))
A = Matrix([[1, -1, 2, -1], [2, 1, -2, -2], [-1, 2, -4, 1], [3, 0, 0, -3]]); b = Matrix([-1, -2, 1, -3])
check("P2", A * Matrix([-1 + t, 2*s, s, t]), b)
check("P2 rank", A.rank(), 2)
K = Matrix([[1, 1, -1], [1, 2, 1], [1, 1, k**2 - 5]])
check("P3 det", factor(K.det()), factor((k - 2)*(k + 2)))
check("P3 k=-2", K.subs(k, -2).row_join(Matrix([2, 3, -2])).rank(), 3)
check("P3 k=2", K.subs(k, 2) * Matrix([1 + 3*t, 1 - 2*t, t]), Matrix([2, 3, 2]))
check("P4", Matrix([[2, 1, 1], [1, 2, 1], [1, 1, 2]]).inv(), Matrix([[3, -1, -1], [-1, 3, -1], [-1, -1, 3]]) / 4)
A5 = Matrix([[2, -1, 3], [1, 0, 2], [4, 1, -1]])
check("P5 minors", minors(A5), Matrix([[-2, -9, 1], [-2, -14, 6], [-2, 1, 1]]))
check("P5 cof", A5.cofactor_matrix(), Matrix([[-2, 9, 1], [2, -14, -6], [-2, -1, 1]]))
check("P5 det", A5.det(), -10)
check("P5 adj", A5.adjugate(), Matrix([[-2, 2, -2], [9, -14, -1], [1, -6, 1]]))
check("P5 inv", A5.inv(), Matrix([[R(1, 5), R(-1, 5), R(1, 5)], [R(-9, 10), R(7, 5), R(1, 10)], [R(-1, 10), R(3, 5), R(-1, 10)]]))
check("P6", Matrix([[2, 1, 3, 1], [1, 0, 1, 1], [0, 2, 1, 0], [0, 1, 2, 3]]).det(), 6)
M7 = Matrix([[1, 2, 0], [0, 1, 0], [3, 1, 5]])  # any matrix with det 5
check("P7 base", M7.det(), 5)
check("P7", Matrix([(2*M7).det(), M7.T.det(), M7.inv().det(), (M7**3).det(), (-M7).det(), M7.adjugate().det()]),
      Matrix([40, 5, R(1, 5), 125, -5, 25]))
A8 = Matrix([[2, -1, 1], [1, 1, -1], [1, 2, 3]]); b8 = Matrix([3, 0, 8])
dets = []
for c in range(3):
    Ci = A8.copy(); Ci[:, c] = b8; dets.append(Ci.det())
check("P8 dets", Matrix([A8.det()] + dets), Matrix([15, 15, 12, 27]))
check("P8 sol", A8.LUsolve(b8), Matrix([1, R(4, 5), R(9, 5)]))
check("P10a", -3*Matrix([1, 2, -1]) + 2*Matrix([6, 4, 2]), Matrix([9, 2, 7]))
check("P10b", Matrix([[1, 6, 4], [2, 4, -1], [-1, 2, 8]]).rank(), 3)
check("P11a", Matrix([[1, 0, 1], [1, 1, 0], [0, 1, 1]]).det(), 2)
check("P11b", Matrix([[1, 2, 0], [2, 4, 0], [3, 6, 1]]).rank(), 2)
check("P12a", Matrix([[1, 5, 3], [-2, 6, 2], [3, -1, 1]]).det(), 0)
check("P12a rel", Matrix([1, -2, 3]) + Matrix([5, 6, -1]), 2*Matrix([3, 2, 1]))
check("P12b", Matrix([[1, 0, 1], [1, 1, 0], [0, 1, 1]]).det(), 2)
A13 = Matrix([[1, 2, -1, 3], [2, 4, -1, 1]])
check("P13 a", A13 * Matrix([-2, 1, 0, 0]), zeros(2, 1))
check("P13 b", A13 * Matrix([2, 0, 5, 1]), zeros(2, 1))
check("P13 dim", 4 - A13.rank(), 2)
A14 = Matrix([[1, 2, 1, 0], [2, 4, 3, 1], [3, 6, 4, 1]])
check("P14 rref", A14.rref()[0], Matrix([[1, 2, 0, -1], [0, 0, 1, 1], [0, 0, 0, 0]]))
check("P14 null1", A14 * Matrix([-2, 1, 0, 0]), zeros(3, 1))
check("P14 null2", A14 * Matrix([1, 0, -1, 1]), zeros(3, 1))
check("P16 a", Matrix([[1, -1], [2, 1]]).LUsolve(Matrix([2, 0])), Matrix([R(2, 3), R(-4, 3)]))
check("P16 b", Matrix([[1, -1], [2, 1]]).LUsolve(Matrix([0, 3])), Matrix([1, 1]))
check("P17", Matrix([[2, 3, -1], [3, 0, -2], [2, -1, 1]]) * Matrix([1, 2, -1]), Matrix([9, 5, -1]))
A18 = Matrix([[1, 2, -1, 4], [3, 7, 2, 1], [2, 5, 3, -3]])
check("P18 rref", A18.rref()[0], Matrix([[1, 0, -11, 26], [0, 1, 5, -11], [0, 0, 0, 0]]))
check("P18 ker1", A18 * Matrix([11, -5, 1, 0]), zeros(3, 1))
check("P18 ker2", A18 * Matrix([-26, 11, 0, 1]), zeros(3, 1))
check("P19 a", Matrix([[1, 1], [1, -1]]).inv(), Matrix([[1, 1], [1, -1]]) / 2)
T1 = Matrix([[-2, 3], [1, 1], [1, -2]]); T2 = Matrix([[1, -2, 0], [2, 0, 1]])
check("P20 a", T2 * T1, Matrix([[-4, 1], [-3, 4]]))
check("P20 b", T1 * T2, Matrix([[4, 4, 3], [3, -2, 1], [-3, -2, -2]]))
Bp = Matrix([[1, 2], [1, 1]])
cols = [Bp.LUsolve(Matrix([v[0] - v[1], v[1] - v[2]])) for v in ([1, 1, 1], [1, 1, 0], [0, 1, 1])]
A21 = Matrix.hstack(*cols)
check("P21 A", A21, Matrix([[0, 2, 1], [0, -1, -1]]))
check("P21 [v]B", Matrix([[1, 1, 0], [1, 1, 1], [1, 0, 1]]).LUsolve(Matrix([2, 4, 6])), Matrix([4, -2, 2]))
check("P21 T(v)", Bp * (A21 * Matrix([4, -2, 2])), Matrix([-2, -2]))
A22 = Matrix([[1, 4], [2, 3]])
assert is_eigvec(A22, [1, 1], 5) and is_eigvec(A22, [-2, 1], -1); count += 1
A23 = Matrix([[4, -1, 6], [2, 1, 6], [2, -1, 8]])
check("P23 cp", charpoly(A23), expand((lam - 2)**2 * (lam - 9)))
P = Matrix([[1, -3, 1], [2, 0, 1], [0, 1, 1]])
check("P23 diag", P.inv() * A23 * P, diag(2, 2, 9))
check("P29", A23 * Matrix([1, 1, 1]), 9 * Matrix([1, 1, 1]))
A24 = Matrix([[0, 1, 0], [0, 0, 1], [2, -5, 4]])
check("P24 cp", charpoly(A24), expand((lam - 1)**2 * (lam - 2)))
check("P24 rank", (eye(3) - A24).rank(), 2)
check("P24 not diag", A24.is_diagonalizable(), False)
check("P25", Matrix([[1, -2, 1], [0, 0, 1], [0, 0, -3]]).is_diagonalizable(), True)
A26 = Matrix([[1, 2], [2, 1]])
f26 = Matrix([[3**nn + (-1)**nn, 3**nn - (-1)**nn], [3**nn - (-1)**nn, 3**nn + (-1)**nn]]) / 2
for kk in range(1, 6):
    check(f"P26 k={kk}", f26.subs(nn, kk), A26**kk)
check("P26 A^4", A26**4, Matrix([[41, 40], [40, 41]]))
A27 = Matrix([[1, 0, 2], [0, 2, 1], [2, 0, 3]])
check("P27 cp", charpoly(A27), lam**3 - 6*lam**2 + 7*lam + 2)
check("P27 A2", A27**2, Matrix([[5, 0, 8], [2, 4, 5], [8, 0, 13]]))
check("P27 A3", A27**3, Matrix([[21, 0, 34], [12, 8, 23], [34, 0, 55]]))
check("P27 verify", A27**3 - 6*A27**2 + 7*A27 + 2*eye(3), zeros(3))
check("P27 inv", A27.inv(), Matrix([[-3, 0, 2], [-1, R(1, 2), R(1, 2)], [2, 0, -1]]))
A30 = Matrix([[1, 3], [3, 1]]); P = Matrix([[1, -1], [1, 1]])
check("P30", P.inv() * A30 * P, diag(4, -2))

# ---------------- 06 mock final ----------------
A = Matrix([[1, 1, 2], [2, 4, -3], [3, 6, -5]])
check("Mock Q1 minors", minors(A), Matrix([[-2, -1, 0], [-17, -11, 3], [-11, -7, 2]]))
check("Mock Q1 cof", A.cofactor_matrix(), Matrix([[-2, 1, 0], [17, -11, -3], [-11, 7, 2]]))
check("Mock Q1 det", A.det(), -1)
check("Mock Q1 inv", A.inv(), Matrix([[2, -17, 11], [-1, 11, -7], [0, 3, -2]]))
check("Mock Q1 x", A.inv() * Matrix([9, 1, 0]), Matrix([1, 2, 3]))
check("Mock Q2 W", Matrix([[1, -3, 2]]) * Matrix([[3, -2], [1, 0], [0, 1]]), zeros(1, 2))
check("Mock Q2 polys", Matrix([[1, 1, 0], [1, 2, 1], [1, 0, 2]]).det(), 3)
Bq = Matrix([[1, -2, 0, 3, -4], [3, 2, 8, 1, 4], [2, 3, 7, 2, 3], [-1, 2, 0, 4, -3]])
check("Mock Q2 rref", Bq.rref()[0], Matrix([[1, 0, 2, 0, 1], [0, 1, 1, 0, 1], [0, 0, 0, 1, -1], [0, 0, 0, 0, 0]]))
check("Mock Q2 null1", Bq * Matrix([-2, -1, 1, 0, 0]), zeros(4, 1))
check("Mock Q2 null2", Bq * Matrix([-1, -1, 0, 1, 1]), zeros(4, 1))
Tq = Matrix([[1, -1, 2], [2, 1, -1], [-1, -2, 3]])
check("Mock Q3 image", Tq * Matrix([1, -1, 2]), Matrix([6, -1, 7]))
check("Mock Q3 ker", Tq * Matrix([-1, 5, 3]), zeros(3, 1))
check("Mock Q3 rank", Tq.rank(), 2)
Pb = Matrix([[1, 0, 1], [1, 1, 0], [0, 1, 1]])
check("Mock Q3 [T]_B", Pb.inv() * Tq * Pb, Matrix([[3, 0, 1], [0, 0, 0], [-3, 1, 2]]))
Aq = Matrix([[3, -2, 0], [-2, 3, 0], [0, 0, 5]])
check("Mock Q4 cp", charpoly(Aq), lam**3 - 11*lam**2 + 35*lam - 25)
P = Matrix([[1, -1, 0], [1, 1, 0], [0, 0, 1]])
check("Mock Q4 diag", P.inv() * Aq * P, diag(1, 5, 5))
check("Mock Q4 A2", Aq**2, Matrix([[13, -12, 0], [-12, 13, 0], [0, 0, 25]]))
check("Mock Q4 A3", Aq**3, Matrix([[63, -62, 0], [-62, 63, 0], [0, 0, 125]]))
check("Mock Q4 CH", Aq**3 - 11*Aq**2 + 35*Aq - 25*eye(3), zeros(3))
check("Mock Q4 inv", Aq.inv(), (Aq**2 - 11*Aq + 35*eye(3)) / 25)
check("Mock Q4 inv value", Aq.inv(), Matrix([[R(3, 5), R(2, 5), 0], [R(2, 5), R(3, 5), 0], [0, 0, R(1, 5)]]))
fq = Matrix([[(1 + 5**nn) / 2, (1 - 5**nn) / 2, 0], [(1 - 5**nn) / 2, (1 + 5**nn) / 2, 0], [0, 0, 5**nn]])
for kk in range(1, 6):
    check(f"Mock Q4 A^{kk}", fq.subs(nn, kk), Aq**kk)

# ---- 08: PP05, PP06, PP07, T-20, T-23, T-24 (WhatsApp sheets) ----
from sympy import sqrt
check("PP05 Q1 rank", Matrix([[-1, 2, 1], [2, -1, 1]]).rank(), 2)
A5, B5 = Matrix([[2, 4], [-3, 1]]), Matrix([[0, 1], [5, -2]])
check("PP05 Q2", 3*A5 - 2*B5, Matrix([[6, 10], [-19, 7]]))
check("PP05 Q4 rank", Matrix([[1, 0, 2], [0, 0, 0], [0, 1, 1]]).rank(), 2)
check("PP05 Q5 det", Matrix([[0, -2, 1, 0], [8, 0, 0, 1], [0, 0, -1, 1], [-4, 0, 1, 0]]).det(), -24)
A6, B6, C6 = Matrix([[2, -3], [0, 1]]), Matrix([[-4, 0], [-1, 5]]), Matrix([[-8, -6], [-3, 17]])
check("PP05 Q6", 2*A6 + 3*B6, C6)
check("PP05 Q7 det", Matrix([[0, -1, 1], [-5, 1, 0], [-5, 0, 1]]).det(), 0)
check("PP05 Q7 rel", Matrix([0, -1, 1]) + Matrix([-5, 1, 0]) - Matrix([-5, 0, 1]), zeros(3, 1))
check("PP05 Q8 rank", Matrix([[2, 1, -2], [-2, -1, 2], [4, 2, -4]]).rank(), 1)
P10 = Matrix([[-1, 0, 0, 1], [0, 0, 2, 0], [3, 1, 0, 0], [5, 2, 2, 1]])
check("PP05 Q10 det", P10.det(), 0)
check("PP05 Q10 rel", P10.row(0) + P10.row(1) + 2*P10.row(2), P10.row(3))
P11 = Matrix([[1, -5, 2, 4], [2, 6, -7, 2], [4, 11, -9, 12], [12, 17, -16, 42]])
check("PP05 Q11 det", P11.det(), 0)
check("PP05 Q11 rel", -2*P11.row(0) + P11.row(1) - 3*P11.row(2) + P11.row(3), zeros(1, 4))
check("PP05 Q12 det", Matrix([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 1], [0, 0, 1, -1]]).det(), -2)
Rot = Matrix([[R(1, 2), -sqrt(3)/2], [sqrt(3)/2, R(1, 2)]])
check("PP06 Q1 image", Rot*Matrix([2, 1]), Matrix([1 - sqrt(3)/2, R(1, 2) + sqrt(3)]))
check("PP06 Q1 pre", Rot*Matrix([sqrt(3), 1]), Matrix([0, 2]))
check("PP06 Q1 C", Rot*Matrix([1, 2]), Matrix([R(1, 2) - sqrt(3), sqrt(3)/2 + 1]))
check("PP06 Q2", diag(3, 2)*Matrix([4, 5]), Matrix([12, 10]))
check("PP06 Q3", diag(1, -1)*Matrix([4, 6]), Matrix([4, -6]))
Sh = Matrix([[1, 2], [0, 1]])
check("PP06 Q4 P", Sh*Matrix([2, 1]), Matrix([4, 1]))
check("PP06 Q4 pre", Sh*Matrix([3, 2]), Matrix([7, 2]))
check("PP06 Q4 C", Sh*Matrix([2, 1]), Matrix([4, 1]))
Cm = Matrix([[0, -2], [2, 0]])
check("PP06 Q5 compose", Matrix([[0, -1], [1, 0]])*diag(2, 2), Cm)
check("PP06 Q5 pre", Cm*Matrix([3, 2]), Matrix([-4, 6]))


def sarea(pts):
    m = len(pts)
    return R(1, 2)*sum(pts[i][0]*pts[(i+1) % m][1] - pts[(i+1) % m][0]*pts[i][1] for i in range(m))


check("PP06 Q3 area", sarea([(1, 1), (4, 1), (2, 4)]), R(9, 2))
check("PP06 Q3 flipped", sarea([(1, -1), (4, -1), (2, -4)]), -R(9, 2))
check("PP06 Q4 area", sarea([(0, 0), (2, 0), (4, 1), (2, 1)]), 2)
Apr = Matrix([[5, 2, 3], [3, 6, 2], [2, 2, 5]]) / 10
check("PP07 Q1 cp", factor(charpoly(Apr)), factor((lam - 1)*(lam - R(3, 10))**2))
check("PP07 Q1 vec", Apr*Matrix([16, 19, 14]), Matrix([16, 19, 14]))
check("PP07 Q1 eig .3", Apr*Matrix([-1, 1, 0]), R(3, 10)*Matrix([-1, 1, 0]))
check("PP07 Q1 not diag", (Apr - R(3, 10)*eye(3)).rank(), 2)
for name, M, cp in [("Q2", Matrix([[5, 2, 0], [2, 5, 0], [0, 0, 2]]), lam**3 - 12*lam**2 + 41*lam - 42),
                    ("Q3", Matrix([[4, 2, 0], [2, 4, 0], [0, 0, 1]]), lam**3 - 9*lam**2 + 20*lam - 12),
                    ("Q4", diag(3, 2, -1), lam**3 - 4*lam**2 + lam + 6),
                    ("Q5", Matrix([[3, 1, 0], [1, 3, 0], [0, 0, 2]]), lam**3 - 8*lam**2 + 20*lam - 16)]:
    check(f"PP07 {name} cp", charpoly(M), cp)
check("PP07 Q2 v7", Matrix([[5, 2, 0], [2, 5, 0], [0, 0, 2]])*Matrix([1, 1, 0]), Matrix([7, 7, 0]))
check("PP07 Q5 v4", Matrix([[3, 1, 0], [1, 3, 0], [0, 0, 2]])*Matrix([1, 1, 0]), Matrix([4, 4, 0]))
check("T-20 Ex4", 2*Matrix([2, -1, 4]) + 3*Matrix([1, 5, -2]) - 2*Matrix([0, 3, 1]), Matrix([7, 7, 0]))
check("T-23 Ex4", Matrix([[2, -12], [1, -5]])*Matrix([4, 1]), -Matrix([4, 1]))
check("T-23 Ex6 cp", factor(charpoly(Matrix([[1, 0, 0, 0], [0, 1, 5, -10], [1, 0, 2, 0], [1, 0, 0, 3]]))), factor((lam - 1)**2*(lam - 2)*(lam - 3)))
At = Matrix([[1, 1, 2], [0, 3, 2], [1, 3, 9]])
check("T-24 Ex9.4", charpoly(At), lam**3 - 13*lam**2 + 31*lam - 17)
A24 = Matrix([[1, -2], [3, -4]])
check("T-24 A^5", A24**5, Matrix([[61, -62], [93, -94]]))
check("T-24 inv", A24.inv(), -(A24 + 3*eye(2))/2)
Ps = Matrix([[70, 15, 15], [20, 80, 15], [10, 5, 70]]) / 100
Ss = Matrix([[7, 0, -2], [10, -1, 1], [4, 1, 1]])
check("T-24 diag", Ss.inv()*Ps*Ss, diag(1, R(13, 20), R(11, 20)))
check("T-24 X1", Ps*Matrix([15, 20, 65])/100, Matrix([R(2325, 10000), R(2875, 10000), R(48, 100)]))
x15 = (Ps**15*Matrix([15, 20, 65])/100).evalf(6)
assert abs(x15[0] - 0.3333) < 1e-3 and abs(x15[1] - 0.4756) < 1e-3 and abs(x15[2] - 0.1911) < 1e-3
count += 1

print(f"ALL CHECKS PASSED ({count} checks)")
