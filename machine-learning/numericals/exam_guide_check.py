"""
Checks every number in machine-learning/EXAM-GUIDE.md.

Run:  python exam_guide_check.py
Plain Python 3, no extra libraries needed.
"""
import math
from collections import Counter
from itertools import combinations

R = lambda x, d=3: round(x + 0.0, d)


def h(t):
    print("\n" + "=" * 66 + "\n" + t + "\n" + "=" * 66)


def manh(p, q):
    return sum(abs(a - b) for a, b in zip(p, q))


def eucl(p, q):
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(p, q)))


def mean(pts):
    return tuple(sum(c) / len(pts) for c in zip(*pts))


# ------------------------------------------------------------------ K-means
def kmeans(points, c1, c2, dist, iters=2, tie_to=1, label=""):
    cents = [c1, c2]
    print(f"\n-- K-means {label}")
    for it in range(1, iters + 1):
        print(f" iteration {it}: C1={tuple(R(v,2) for v in cents[0])} C2={tuple(R(v,2) for v in cents[1])}")
        groups = {1: [], 2: []}
        for name, p in points.items():
            d1, d2 = dist(p, cents[0]), dist(p, cents[1])
            if abs(d1 - d2) < 1e-9:
                k, note = tie_to, " (tie)"
            else:
                k, note = (1 if d1 < d2 else 2), ""
            groups[k].append(name)
            print(f"   {name}: d1={R(d1,2):<6} d2={R(d2,2):<6} -> C{k}{note}")
        cents = [mean([points[n] for n in groups[1]]), mean([points[n] for n in groups[2]])]
        print(f"   clusters {groups[1]} {groups[2]} -> new C1={tuple(R(v,2) for v in cents[0])} C2={tuple(R(v,2) for v in cents[1])}")
    return groups


def kmeans_1d(values, c1, c2, iters=10):
    cents = [c1, c2]
    for it in range(1, iters + 1):
        g1 = [v for v in values if abs(v - cents[0]) <= abs(v - cents[1])]
        g2 = [v for v in values if abs(v - cents[0]) > abs(v - cents[1])]
        new = [sum(g1) / len(g1), sum(g2) / len(g2)]
        print(f" iter {it}: C={cents} -> {g1} {g2} -> new {[R(c,2) for c in new]}")
        if new == cents:
            break
        cents = new


# ------------------------------------------------------------- hierarchical
def agglomerative(names, D, link):
    clusters = [frozenset([n]) for n in names]
    def cd(a, b):
        ds = [D[frozenset([x, y])] for x in a for y in b]
        return link(ds)
    out = []
    while len(clusters) > 1:
        best = min(combinations(clusters, 2), key=lambda ab: (cd(*ab), sorted(ab[0] | ab[1])))
        d = cd(*best)
        merged = best[0] | best[1]
        out.append(("".join(sorted(merged)), R(d, 2)))
        clusters = [c for c in clusters if c not in best] + [merged]
        rest = ", ".join(f"{''.join(sorted(c))}:{R(cd(merged, c),2)}" for c in clusters if c != merged)
        print(f"   merge {''.join(sorted(best[0]))}+{''.join(sorted(best[1]))} at {R(d,2)}; new distances from {''.join(sorted(merged))}: {rest}")
    return out


def matrix_from_points(pts):
    return {frozenset([a, b]): eucl(pts[a], pts[b]) for a, b in combinations(pts, 2)}


def matrix_from_dict(d):
    return {frozenset([k[0], k[1]]): v for k, v in d.items()}


# ------------------------------------------------------------------- DBSCAN
def dbscan(names, D, eps, minpts):
    nb = {}
    for a in names:
        nb[a] = [a] + [b for b in names if b != a and D[frozenset([a, b])] <= eps]
    core = {a for a in names if len(nb[a]) >= minpts}
    for a in names:
        if a in core:
            t = "core"
        elif any(b in core for b in nb[a] if b != a):
            t = "border"
        else:
            t = "noise (outlier)"
        print(f"   {a}: within eps {nb[a]} count={len(nb[a])} -> {t}")


# ---------------------------------------------------------------- entropy
def entropy_counts(counts):
    n = sum(counts)
    return -sum(c / n * math.log2(c / n) for c in counts if c)


def gini_counts(counts):
    n = sum(counts)
    return 1 - sum((c / n) ** 2 for c in counts)


def id3_gains(rows, attrs):
    target = [r[-1] for r in rows]
    base = entropy_counts(list(Counter(target).values()))
    print(f"   E(S) = {R(base)}  counts {dict(Counter(target))}")
    gains = {}
    for i, a in enumerate(attrs):
        w = 0
        parts = []
        for v in sorted(set(r[i] for r in rows)):
            sub = [r[-1] for r in rows if r[i] == v]
            e = entropy_counts(list(Counter(sub).values()))
            w += len(sub) / len(rows) * e
            parts.append(f"{v}:{dict(Counter(sub))} E={R(e)}")
        gains[a] = base - w
        print(f"   {a}: {'; '.join(parts)} | weighted={R(w)} Gain={R(base - w)}")
    return gains


# ------------------------------------------------------------- association
def support_conf(trans, X, Y):
    X, Y = set(X), set(Y)
    n_xy = sum(1 for t in trans if X | Y <= t)
    n_x = sum(1 for t in trans if X <= t)
    return n_xy / len(trans), (n_xy / n_x if n_x else 0), n_xy, n_x


def eclat(tidsets, minsup):
    items = sorted(tidsets)
    level = {(i,): set(tidsets[i]) for i in items}
    k = 1
    while level:
        kept = {s: t for s, t in level.items() if len(t) >= minsup}
        for s, t in level.items():
            print(f"   {k}-itemset {s} TIDs {sorted(t)} sup {len(t)} {'keep' if len(t) >= minsup else 'drop'}")
        nxt = {}
        keys = sorted(kept)
        for a, b in combinations(keys, 2):
            if a[:-1] == b[:-1]:
                nxt[a + (b[-1],)] = kept[a] & kept[b]
        level = nxt
        k += 1


# ---------------------------------------------------------------- metrics
def metrics(tp, fp, fn, tn):
    acc = (tp + tn) / (tp + fp + fn + tn)
    p = tp / (tp + fp)
    r = tp / (tp + fn)
    f1 = 2 * p * r / (p + r)
    print(f"   TP={tp} FP={fp} FN={fn} TN={tn}: accuracy={R(acc)} precision={R(p)} recall={R(r)} F1={R(f1)} specificity={R(tn/(tn+fp))}")


# ---------------------------------------------------------------- naive bayes
def naive_bayes(rows, cols, query):
    classes = Counter(r[-1] for r in rows)
    n = len(rows)
    scores = {}
    for c, nc in classes.items():
        s = nc / n
        terms = [f"P({c})={nc}/{n}"]
        for col, val in query.items():
            i = cols.index(col)
            k = sum(1 for r in rows if r[-1] == c and r[i] == val)
            s *= k / nc
            terms.append(f"P({col}={val}|{c})={k}/{nc}")
        scores[c] = s
        print(f"   {c}: " + " x ".join(terms) + f" = {s:.4f}")
    tot = sum(scores.values())
    print("   normalised: " + ", ".join(f"{c} {R(v/tot)}" for c, v in scores.items()))


# ================================================================== RUN
h("1. K-means, Terminal F24 Q3(a)")
T = {"A": (1, 1), "B": (1, 0), "C": (0, 2), "D": (2, 4), "E": (3, 5)}
kmeans(T, T["A"], T["C"], manh, label="EVEN: Manhattan, tie -> C1")
kmeans(T, T["A"], T["C"], manh, tie_to=2, label="EVEN: Manhattan, tie -> C2")
kmeans(T, T["A"], T["C"], eucl, label="ODD: Euclidean")

h("1p. K-means practice")
P = {"A": (2, 3), "B": (3, 3), "C": (6, 7), "D": (7, 8), "E": (3, 5), "F": (8, 6)}
kmeans(P, P["A"], P["C"], manh, label="practice 1 Manhattan")
kmeans(P, P["A"], P["C"], eucl, label="practice 1 Euclidean")
print("\n-- practice 2 (1-D)")
kmeans_1d([2, 5, 6, 12, 14, 15], 2, 5)

h("2. Hierarchical, Terminal F24 Q3(b)")
H = {"A": (1, 1), "B": (1.5, 1.5), "C": (5, 5), "D": (3, 4), "E": (4, 4), "F": (3, 3.5)}
DH = matrix_from_points(H)
for a, b in combinations(H, 2):
    print(f"   d({a},{b}) = {R(DH[frozenset([a,b])],2)}")
print(" complete linkage (EVEN):")
agglomerative(list(H), DH, max)
print(" single linkage (ODD):")
agglomerative(list(H), DH, min)

h("2m. Hierarchical, Terminal F24 Q3(b) with MANHATTAN (Q3 note: even uses Manhattan)")
DM = {frozenset([a, b]): manh(H[a], H[b]) for a, b in combinations(H, 2)}
for a, b in combinations(H, 2):
    print(f"   d({a},{b}) = {R(DM[frozenset([a,b])],2)}")
print(" complete linkage, Manhattan (EVEN):")
agglomerative(list(H), DM, max)
print(" single linkage, Manhattan:")
agglomerative(list(H), DM, min)

h("2p. Hierarchical practice (distance matrix)")
DP = matrix_from_dict({("1","2"): 2, ("1","3"): 6, ("1","4"): 10, ("1","5"): 9,
                       ("2","3"): 5, ("2","4"): 9, ("2","5"): 8,
                       ("3","4"): 4, ("3","5"): 5, ("4","5"): 3})
print(" single:")
agglomerative(["1", "2", "3", "4", "5"], DP, min)
print(" complete:")
agglomerative(["1", "2", "3", "4", "5"], DP, max)

h("3. DBSCAN, Terminal F24 Q3(c) visible matrix, eps 2.5, MinPts 3")
dbscan(["A", "B", "C"], matrix_from_dict({("A","B"): 2.82, ("A","C"): 3.12, ("B","C"): 1.5}), 2.5, 3)
h("3p. DBSCAN practice, eps 2, MinPts 3")
DD = matrix_from_dict({("P1","P2"): 1.0, ("P1","P3"): 1.5, ("P1","P4"): 4.0, ("P1","P5"): 5.0, ("P1","P6"): 2.5,
                       ("P2","P3"): 2.0, ("P2","P4"): 3.5, ("P2","P5"): 4.5, ("P2","P6"): 3.0,
                       ("P3","P4"): 2.0, ("P3","P5"): 6.0, ("P3","P6"): 3.5,
                       ("P4","P5"): 5.5, ("P4","P6"): 6.0, ("P5","P6"): 7.0})
dbscan(["P1", "P2", "P3", "P4", "P5", "P6"], DD, 2, 3)

h("4. ID3, Terminal F24 Q2(a)")
SOC = [r.split() for r in """Instagram High Low Weak No
Instagram High Low Strong No
Twitter High Low Weak Yes
Facebook Moderate Low Weak Yes
Facebook Low Moderate Weak Yes
Facebook Low Moderate Strong No
Twitter Low Moderate Strong Yes
Instagram Moderate Low Weak No
Instagram Low Moderate Weak Yes
Facebook Moderate Moderate Weak Yes
Instagram Moderate Moderate Strong Yes
Twitter Moderate Low Strong Yes
Twitter High Moderate Weak Yes
Facebook Moderate Low Strong No""".splitlines()]
g = id3_gains(SOC, ["Platform", "Activity", "Engagement", "Strength"])
print("   root =", max(g, key=g.get))
print("   terms: 9/14 term", R(-(9/14)*math.log2(9/14)), " 5/14 term", R(-(5/14)*math.log2(5/14)))

h("4b. Gini & entropy, Mid S24 Q2(a): dogs 12, cats 18, monkeys 0, sparrows 5")
cnt = [12, 18, 0, 5]
for name, c in zip(["dogs", "cats", "monkeys", "sparrows"], cnt):
    p = c / 35
    term = -p * math.log2(p) if p else 0
    print(f"   {name}: p={c}/35={R(p)}  -p log2 p={R(term)}  p^2={R(p*p,4)}")
print("   entropy =", R(entropy_counts(cnt)), " gini =", R(gini_counts(cnt)))

h("4p. ID3 practice")
PR = [r.split() for r in """Sunny Weak No
Sunny Strong No
Rainy Weak Yes
Rainy Strong No
Cloudy Weak Yes
Cloudy Strong Yes
Sunny Weak Yes
Rainy Weak Yes""".splitlines()]
g = id3_gains(PR, ["Weather", "Wind"])
print("   root =", max(g, key=g.get))
print("   practice gini/entropy counts 6,3,1: entropy", R(entropy_counts([6, 3, 1])), " gini", R(gini_counts([6, 3, 1])))

h("5. Association rules")
FPsup = {"B": 4, "J": 4, "C": 3, "E": 3, "M": 3}
for x, y, s in [("B","E",3), ("E","B",3), ("J","C",3), ("C","J",3), ("B","J",3), ("J","B",3)]:
    c = s / FPsup[x]
    print(f"   {x}->{y}: {s}/{FPsup[x]} = {R(c,2)}  over 75%? {c > 0.75}")
MB = [{"Banana","Mango"}, {"Banana","Dates","Plum","Apricot"}, {"Mango","Dates","Plum","Pear"},
      {"Banana","Mango","Dates","Plum"}, {"Banana","Mango","Dates","Pear"}]
for X, Y in [({"Mango","Plum"}, {"Dates"}), ({"Plum"}, {"Mango","Dates"}), ({"Apricot"}, {"Pear","Plum"})]:
    s, c, a, b = support_conf(MB, X, Y)
    print(f"   {sorted(X)}->{sorted(Y)}: support {a}/5={R(s,2)} confidence {a}/{b}={R(c,2)}")
print(" ECLAT terminal, minsup 2")
eclat({"Bread": {1,4,5,7,8,9}, "Butter": {1,2,3,4,6,8,9}, "Milk": {3,5,6,7,8,9}, "Coke": {2,4}, "Jam": {1,8}}, 2)

h("5p. Association practice")
PT = [{"Milk","Bread"}, {"Bread","Eggs"}, {"Milk","Bread","Eggs"}, {"Milk","Eggs"}, {"Milk","Bread","Eggs","Butter"}]
for X, Y in [({"Milk"}, {"Bread"}), ({"Bread"}, {"Milk"}), ({"Milk","Bread"}, {"Eggs"}), ({"Eggs"}, {"Milk","Bread"}), ({"Butter"}, {"Milk"})]:
    s, c, a, b = support_conf(PT, X, Y)
    print(f"   {sorted(X)}->{sorted(Y)}: support {a}/5={R(s,2)} confidence {a}/{b}={R(c,3)}  over 60%? {c > 0.6}")
tids = {}
for i, t in enumerate(PT, 1):
    for it in t:
        tids.setdefault(it, set()).add(i)
print(" ECLAT practice minsup 2")
eclat(tids, 2)

h("6. Confusion-matrix metrics")
print(" Terminal F24 sparrow:")
metrics(4, 3, 2, 1)
print(" Mid S24 patients (50 sick, 40 found; 150 healthy, 120 found):")
metrics(40, 30, 10, 120)
print(" practice 1:")
metrics(30, 10, 20, 40)
act = ["Cat","Cat","Dog","Cat","Dog","Dog","Cat","Dog"]
pre = ["Cat","Dog","Dog","Cat","Cat","Dog","Cat","Dog"]
tp = sum(a == "Cat" and p == "Cat" for a, p in zip(act, pre))
fp = sum(a != "Cat" and p == "Cat" for a, p in zip(act, pre))
fn = sum(a == "Cat" and p != "Cat" for a, p in zip(act, pre))
tn = sum(a != "Cat" and p != "Cat" for a, p in zip(act, pre))
print(" practice 2 (cat table):")
metrics(tp, fp, fn, tn)

h("7. Linear regression")
for yr in [2005, 2006, 2007, 2009, 2013]:
    print(f"   y({yr}) = -2125 + 1.08*{yr} = {R(-2125 + 1.08*yr, 2)}")
for x in [2, 5, 10]:
    print(f"   practice y = 50 + 4x, x={x}: {50 + 4*x}")
xs, ys = [1, 2, 3, 4, 5], [3, 5, 7, 10, 11]
mx, my = sum(xs)/5, sum(ys)/5
sxy = sum((x-mx)*(y-my) for x, y in zip(xs, ys)); sxx = sum((x-mx)**2 for x in xs)
w = sxy / sxx; b = my - w*mx
print(f"   fit: mean x={mx} mean y={my} Sxy={sxy} Sxx={sxx} w={R(w)} b={R(b)}  predict x=6: {R(w*6+b)}")
# one GD step from w=b=0, alpha 0.01 on x=[1,2,3], y=[3,5,7]
X3, Y3, a = [1, 2, 3], [3, 5, 7], 0.01
dw = sum((0 - y) * x for x, y in zip(X3, Y3)) / 3
db = sum((0 - y) for y in Y3) / 3
print(f"   GD step: dw={R(dw)} db={R(db)} -> w={R(-a*dw)} b={R(-a*db)}")

h("8. Naive Bayes, Mid S24 Q3(b)")
COLS = ["age", "income", "student", "credit"]
BC = [r.split() for r in """<=30 High No Fair No
<=30 High No Excellent No
31-40 High No Fair Yes
>40 Medium No Fair Yes
>40 Low Yes Fair Yes
>40 Low Yes Excellent No
31-40 Low Yes Excellent Yes
<=30 Medium No Fair No
<=30 Low Yes Fair Yes
>40 Medium Yes Fair Yes
<=30 Medium Yes Excellent Yes
31-40 Medium Yes Excellent Yes
31-40 High Yes Fair Yes
>40 Medium No Excellent No""".splitlines()]
print(" AMISH (age>40, income Medium, student No, credit Fair):")
naive_bayes(BC, COLS, {"age": ">40", "income": "Medium", "student": "No", "credit": "Fair"})
print(" practice (age<=30, income Medium, student Yes, credit Fair):")
naive_bayes(BC, COLS, {"age": "<=30", "income": "Medium", "student": "Yes", "credit": "Fair"})
print(" practice (age<=30, income High, student No, credit Excellent):")
naive_bayes(BC, COLS, {"age": "<=30", "income": "High", "student": "No", "credit": "Excellent"})

h("9. Ensembles")
print("   averaging 3.2,3.8,3.5 ->", R((3.2+3.8+3.5)/3, 2))
print("   soft vote 0.7,0.4,0.6 ->", R((0.7+0.4+0.6)/3))
print("   weighted 0.5*3.2+0.3*3.8+0.2*3.5 ->", R(0.5*3.2+0.3*3.8+0.2*3.5, 2))
print("   practice soft 0.9,0.3,0.4 ->", R((0.9+0.3+0.4)/3), " hard votes Yes,No,No -> No")
print("   practice averaging 70,74,78,80 ->", (70+74+78+80)/4)

h("10. KNN")
KP = [((1, 2), "A"), ((2, 3), "A"), ((3, 1), "A"), ((5, 5), "B"), ((6, 4), "B"), ((7, 7), "B")]
q = (4, 4)
for dist, nm in [(eucl, "Euclidean"), (manh, "Manhattan")]:
    ds = sorted((R(dist(p, q), 2), c, p) for p, c in KP)
    print(f"   {nm}: {ds}")
    for k in (1, 3, 5):
        votes = Counter(c for _, c, _ in ds[:k])
        print(f"     K={k}: {dict(votes)}")
KR = [((1,), 10), ((2,), 12), ((4,), 20), ((5,), 22), ((8,), 40)]
qd = sorted((abs(x[0] - 3.5), y) for x, y in KR)[:3]
print("   KNN regression q=3.5 K=3:", qd, "->", R(sum(y for _, y in qd)/3, 2))

h("11. Q-learning")
def qup(q, r, mx, a, g):
    v = q + a * (r + g * mx - q)
    print(f"   Q = {q} + {a}[{r} + {g}*{mx} - {q}] = {R(v, 3)}")
    return v
qup(0, -1, 0, 0.5, 0.9)
qup(0, 10, 0, 0.5, 0.9)
qup(2, 5, 8, 0.1, 0.9)
qup(4, 0, 10, 0.5, 0.8)
qup(0, -2, 6, 0.2, 0.9)
print("   return -1,-1,-1,+10 gamma .9:", R(-1 - 0.9 - 0.81 + 10 * 0.729, 2))
print("   eps-greedy 0.2, 4 actions: greedy", 0.8 + 0.2/4, "other", 0.2/4)

h("12. Logistic regression, perceptron, ANN, SVM")
for x in (3, 5, 7):
    z = -4 + 0.8 * x
    print(f"   z=-4+0.8*{x}={R(z,2)} sigma={R(1/(1+math.exp(-z)))}")
print("   boundary x =", 4 / 0.8)
# 2-2-1 forward pass (sigmoid): x=(1,0), hidden w: h1(0.5,-0.4,b 0.1), h2(0.3,0.8,b -0.2), out (1.0,-1.0,b 0.2)
s = lambda z: 1 / (1 + math.exp(-z))
z1 = 0.5*1 + (-0.4)*0 + 0.1; z2 = 0.3*1 + 0.8*0 - 0.2
a1, a2 = s(z1), s(z2)
zo = 1.0*a1 - 1.0*a2 + 0.2
print(f"   forward: z1={R(z1)} a1={R(a1)} z2={R(z2)} a2={R(a2)} zo={R(zo)} yhat={R(s(zo))}")
yh = s(zo)
print(f"   BCE for y=1: {R(-math.log(yh))}, delta_out = yhat - y = {R(yh-1)}")
print("   params 4-5-3:", 4*5+5 + 5*3+3)
w = (1, 1)
for pt in [(3, 2), (1, 1), (2, 1)]:
    v = pt[0] + pt[1] - 3
    print(f"   SVM w=(1,1) b=-3 point {pt}: w.x+b = {v} -> class {1 if v > 0 else -1 if v < 0 else 0}")
print("   SVM margin w=(1,1):", R(2 / math.hypot(*w)), " w=(3,4):", 2 / 5)

# ======================================================= HARD (tricky) set
h("H1. K-means: has it converged after iteration 2? (terminal data)")
for nm, dist in [("Manhattan", manh), ("Euclidean", eucl)]:
    c1, c2 = (2/3, 1), (2.5, 4.5)
    for n, p in T.items():
        print(f"   {nm} {n}: d1={R(dist(p,c1),2)} d2={R(dist(p,c2),2)}")
sse = sum(eucl(T[n], (2/3, 1))**2 for n in "ABC") + sum(eucl(T[n], (2.5, 4.5))**2 for n in "DE")
print("   SSE (squared Euclidean) =", R(sse))

h("H2. Hierarchical 1-D A=0 B=1 C=2.2 D=4: single vs complete")
L = {"A": (0,), "B": (1,), "C": (2.2,), "D": (4,)}
DL = matrix_from_points(L)
print(" single:"); agglomerative(list(L), DL, min)
print(" complete:"); agglomerative(list(L), DL, max)

h("H3. DBSCAN eps 2 MinPts 4 (exact-eps and border-of-border traps)")
DH3 = matrix_from_dict({("P1","P2"): 2.0, ("P1","P3"): 1.0, ("P1","P4"): 3.6, ("P1","P5"): 1.5, ("P1","P6"): 6,
                        ("P2","P3"): 2.8, ("P2","P4"): 1.8, ("P2","P5"): 3.0, ("P2","P6"): 7,
                        ("P3","P4"): 4.5, ("P3","P5"): 1.2, ("P3","P6"): 5.5,
                        ("P4","P5"): 4.6, ("P4","P6"): 8, ("P5","P6"): 5})
dbscan(["P1","P2","P3","P4","P5","P6"], DH3, 2, 4)
print(" if a student uses < eps instead of <= eps:")
dbscan(["P1","P2","P3","P4","P5","P6"], DH3, 1.999, 4)

h("H4. Association: lift and min-support traps (practice transactions)")
for X, Y in [({"Milk"}, {"Bread"}), ({"Butter"}, {"Milk"}), ({"Bread"}, {"Eggs"})]:
    s, c, a, b = support_conf(PT, X, Y)
    sy = sum(1 for t in PT if Y <= t) / len(PT)
    print(f"   {sorted(X)}->{sorted(Y)}: support {R(s,2)} conf {R(c,3)} support(Y) {R(sy,2)} lift {R(c/sy,4)}")

h("H5. Tree: gain of a unique Day-number column")
SOCD = [[str(i)] + r for i, r in enumerate(SOC, 1)]
g = id3_gains([[r[0], r[-1]] for r in SOCD], ["Day"])

h("H6. Metrics with Not-Sparrow as positive; imbalanced always-negative model")
metrics(1, 2, 3, 4)
print("   always-healthy on 990 healthy/10 sick: accuracy", 990/1000, "recall", 0/10)

h("H7. Linear regression extrapolation")
print("   2025:", R(-2125 + 1.08*2025, 2), " year 0:", -2125)

h("H8. Naive Bayes zero count + Laplace: (31-40, High, No, Fair)")
q = {"age": "31-40", "income": "High", "student": "No", "credit": "Fair"}
naive_bayes(BC, COLS, q)
nvals = {"age": 3, "income": 3, "student": 2, "credit": 2}
for c, nc in [("Yes", 9), ("No", 5)]:
    s = (nc + 1) / (14 + 2)
    parts = [f"P({c})=({nc}+1)/(14+2)"]
    for col, val in q.items():
        i = COLS.index(col)
        k = sum(1 for r in BC if r[-1] == c and r[i] == val)
        s *= (k + 1) / (nc + nvals[col])
        parts.append(f"({k}+1)/({nc}+{nvals[col]})")
    print(f"   Laplace {c}: " + " x ".join(parts) + f" = {s:.5f}")
for c, nc in [("Yes", 9), ("No", 5)]:
    s = nc / 14
    for col, val in q.items():
        i = COLS.index(col)
        k = sum(1 for r in BC if r[-1] == c and r[i] == val)
        s *= (k + 1) / (nc + nvals[col])
    print(f"   Laplace on likelihoods only (prior unsmoothed) {c}: {s:.5f}")

h("H9. KNN scaling trap")
Pp, Qq, qq = (50000, 2), (51500, 9), (51000, 3)
print("   raw: d(P)", R(eucl(Pp, qq), 4), " d(Q)", R(eucl(Qq, qq), 4))
sc = lambda p: ((p[0]-50000)/2000, p[1]/10)
print("   min-max (salary 50k-52k, exp 0-10): d(P)", R(eucl(sc(Pp), sc(qq)), 3), " d(Q)", R(eucl(sc(Qq), sc(qq)), 3))

h("H10. Q-learning terminal-state trap")
qup(5, 10, 0, 0.5, 0.9)
print("   wrong (adds gamma*maxQ of a terminal state worth 8):", R(5 + 0.5*(10 + 0.9*8 - 5), 2))

h("E. Easy extras")
E1 = {"P1": (1,), "P2": (2,), "P3": (3,), "P4": (10,)}
dbscan(list(E1), matrix_from_points(E1), 3, 3)
print("   NB easy: P(Yes)=9/14", R(9/14), " P(student=Yes|Yes)=7/9", R(7/9))
print("   params 4-5-3 without biases (wrong):", 4*5 + 5*3)
print("   10-fold on 1000 rows: 10 models, train", 900, "test", 100, "; LOOCV on 50 rows: 50 models")
