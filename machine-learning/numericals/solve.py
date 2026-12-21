"""
Machine Learning (AIC354) - numerical solver / answer checker.

Every hand-worked numerical in the notes is recomputed here, step by step,
so you can check your own working.  Run:

    python solve.py            # everything
    python solve.py kmeans     # only sections whose name contains "kmeans"

Only needs numpy (scipy optional for the dendrogram check).
"""
import sys
import math
from collections import Counter
from itertools import combinations

import numpy as np

SECTIONS = []


def section(fn):
    SECTIONS.append(fn)
    return fn


def h(title):
    print("\n" + "=" * 70 + "\n" + title + "\n" + "=" * 70)


# ---------------------------------------------------------------- entropy / ID3
def entropy(labels):
    n = len(labels)
    return -sum((c / n) * math.log2(c / n) for c in Counter(labels).values())


def gini(labels):
    n = len(labels)
    return 1 - sum((c / n) ** 2 for c in Counter(labels).values())


def info_gain(rows, attr_idx, target_idx=-1, verbose=True, names=None):
    target = [r[target_idx] for r in rows]
    base = entropy(target)
    weighted = 0
    for v in sorted(set(r[attr_idx] for r in rows)):
        sub = [r[target_idx] for r in rows if r[attr_idx] == v]
        e = entropy(sub)
        weighted += len(sub) / len(rows) * e
        if verbose:
            c = Counter(sub)
            print(f"    {v:<10} {len(sub)} rows  {dict(c)}  entropy={e:.3f}")
    g = base - weighted
    if verbose:
        print(f"    weighted entropy = {weighted:.3f}  ->  Gain = {base:.3f} - {weighted:.3f} = {g:.3f}")
    return g


SOCIAL = [  # Terminal Fall 2024 Q2(a) (identical in structure to Play Tennis)
    ("Instagram", "High", "Low", "Weak", "No"),
    ("Instagram", "High", "Low", "Strong", "No"),
    ("Twitter", "High", "Low", "Weak", "Yes"),
    ("Facebook", "Moderate", "Low", "Weak", "Yes"),
    ("Facebook", "Low", "Moderate", "Weak", "Yes"),
    ("Facebook", "Low", "Moderate", "Strong", "No"),
    ("Twitter", "Low", "Moderate", "Strong", "Yes"),
    ("Instagram", "Moderate", "Low", "Weak", "No"),
    ("Instagram", "Low", "Moderate", "Weak", "Yes"),
    ("Facebook", "Moderate", "Moderate", "Weak", "Yes"),
    ("Instagram", "Moderate", "Moderate", "Strong", "Yes"),
    ("Twitter", "Moderate", "Low", "Strong", "Yes"),
    ("Twitter", "High", "Moderate", "Weak", "Yes"),
    ("Facebook", "Moderate", "Low", "Strong", "No"),
]
SOCIAL_ATTRS = ["Platform", "Activity", "Engagement", "Strength"]


@section
def id3_terminal_f24():
    h("ID3 root node - Terminal F24 Q2(a) social-media table")
    t = [r[-1] for r in SOCIAL]
    print(f"Target: {dict(Counter(t))}  Entropy(S) = {entropy(t):.3f}")
    gains = {}
    for i, a in enumerate(SOCIAL_ATTRS):
        print(f"  Attribute {a}:")
        gains[a] = info_gain(SOCIAL, i)
    best = max(gains, key=gains.get)
    print(f"ROOT = {best} (gain {gains[best]:.3f})")
    # second level
    for v in ["Instagram", "Facebook"]:
        sub = [r for r in SOCIAL if r[0] == v]
        print(f"\n  Inside Platform={v}: entropy {entropy([r[-1] for r in sub]):.3f}")
        for i, a in enumerate(SOCIAL_ATTRS[1:], start=1):
            print(f"   {a}:")
            info_gain(sub, i)


@section
def gini_examples():
    h("Gini / entropy quick examples")
    print("Bus4 Car3 Train3: entropy=%.3f gini=%.3f" % (entropy(list("BBBBCCCTTT")), gini(list("BBBBCCCTTT"))))
    s = ["A"] * 6 + ["B"] * 2
    print("6A 2B: entropy=%.3f gini=%.3f" % (entropy(s), gini(s)))
    print("Gini of Platform split:")
    tot = 0
    for v in ["Instagram", "Twitter", "Facebook"]:
        sub = [r[-1] for r in SOCIAL if r[0] == v]
        print(f"  {v}: {dict(Counter(sub))} gini={gini(sub):.3f}")
        tot += len(sub) / 14 * gini(sub)
    print(f"  weighted={tot:.3f}  parent={gini([r[-1] for r in SOCIAL]):.3f}  gain={gini([r[-1] for r in SOCIAL]) - tot:.3f}")


# ---------------------------------------------------------------- metrics
def binary_metrics(actual, pred, positive):
    tp = sum(a == positive and p == positive for a, p in zip(actual, pred))
    fp = sum(a != positive and p == positive for a, p in zip(actual, pred))
    fn = sum(a == positive and p != positive for a, p in zip(actual, pred))
    tn = sum(a != positive and p != positive for a, p in zip(actual, pred))
    acc = (tp + tn) / len(actual)
    prec = tp / (tp + fp) if tp + fp else 0
    rec = tp / (tp + fn) if tp + fn else 0
    f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0
    spec = tn / (tn + fp) if tn + fp else 0
    print(f"  TP={tp} FP={fp} FN={fn} TN={tn}")
    print(f"  Accuracy=(TP+TN)/N={tp + tn}/{len(actual)}={acc:.3f}")
    print(f"  Precision=TP/(TP+FP)={tp}/{tp + fp}={prec:.3f}")
    print(f"  Recall=TP/(TP+FN)={tp}/{tp + fn}={rec:.3f}")
    print(f"  Specificity=TN/(TN+FP)={tn}/{tn + fp}={spec:.3f}")
    print(f"  F1=2PR/(P+R)={f1:.3f}")
    return tp, fp, fn, tn


@section
def metrics_sparrow():
    h("Confusion matrix - Terminal F24 Q2(b) sparrow")
    actual = ["S", "S", "Owl", "S", "Panda", "Owl", "S", "S", "S", "Rabbit"]
    pred = ["N", "S", "S", "S", "S", "S", "S", "S", "N", "N"]
    actual = ["S" if a == "S" else "N" for a in actual]
    binary_metrics(actual, pred, "S")


@section
def metrics_practice():
    h("Practice: TP=40 FP=10 FN=20 TN=30")
    a = ["P"] * 40 + ["N"] * 10 + ["P"] * 20 + ["N"] * 30
    p = ["P"] * 40 + ["P"] * 10 + ["N"] * 20 + ["N"] * 30
    binary_metrics(a, p, "P")
    h("Regression metrics: y=[3,5,2,7] yhat=[2.5,5,4,8]")
    y = np.array([3, 5, 2, 7.0]); yh = np.array([2.5, 5, 4, 8.0])
    e = y - yh
    mae = np.mean(abs(e)); mse = np.mean(e ** 2); rmse = math.sqrt(mse)
    r2 = 1 - np.sum(e ** 2) / np.sum((y - y.mean()) ** 2)
    print(f"  errors={e}  MAE={mae:.3f} MSE={mse:.4f} RMSE={rmse:.3f} R2={r2:.3f}")


# ---------------------------------------------------------------- regression
@section
def linear_regression():
    h("Linear regression - Terminal F24 Q2(d): y = -2125 + 1.08x")
    for x in [2005, 2006, 2007, 2009, 2013]:
        print(f"  x={x}: y = -2125 + 1.08*{x} = {-2125 + 1.08 * x:.2f} gallons")
    h("Least squares fit: hours x=[1..5], marks y=[50,55,65,70,80]")
    x = np.array([1, 2, 3, 4, 5.0]); y = np.array([50, 55, 65, 70, 80.0])
    xm, ym = x.mean(), y.mean()
    sxy = np.sum((x - xm) * (y - ym)); sxx = np.sum((x - xm) ** 2)
    w = sxy / sxx; b = ym - w * xm
    print(f"  xbar={xm}, ybar={ym}, Sxy={sxy}, Sxx={sxx}")
    print(f"  w=Sxy/Sxx={w}, b=ybar-w*xbar={b}  ->  yhat = {b} + {w}x")
    res = y - (b + w * x)
    print(f"  residuals={res}, SSE={np.sum(res ** 2)}, J=SSE/(2m)={np.sum(res ** 2) / 10}")
    print(f"  predict x=6 -> {b + w * 6}")


@section
def gradient_descent():
    h("Gradient descent: x=[1,2,3], y=[3,5,7], w=b=0, alpha=0.01, J=1/(2m)sum(err^2)")
    x = np.array([1, 2, 3.0]); y = np.array([3, 5, 7.0]); w = b = 0.0; a = 0.01
    m = len(x)
    for it in range(1, 4):
        yh = w * x + b
        err = yh - y
        dw = np.sum(err * x) / m; db = np.sum(err) / m
        J = np.sum(err ** 2) / (2 * m)
        w, b = w - a * dw, b - a * db
        print(f"  iter {it}: J(before)={J:.4f} dJ/dw={dw:.4f} dJ/db={db:.4f} -> w={w:.4f} b={b:.4f}")
    for _ in range(20000):
        err = w * x + b - y
        w -= a * np.sum(err * x) / m; b -= a * np.sum(err) / m
    print(f"  after 20000 iters: w={w:.4f}, b={b:.4f} (true line y=2x+1)")


@section
def regularization():
    h("Regularization cost: MSE=1.0, lambda=0.1")
    for name, wv in [("X", [5, -4, 3]), ("Y", [2, -1, 1])]:
        l2 = sum(v * v for v in wv); l1 = sum(abs(v) for v in wv)
        print(f"  Model {name} w={wv}: L2 sum={l2} -> J_ridge={1 + 0.1 * l2:.2f};  L1 sum={l1} -> J_lasso={1 + 0.1 * l1:.2f}")


def sigmoid(z):
    return 1 / (1 + math.exp(-z))


@section
def logistic():
    h("Logistic regression: z = -6 + 0.15*age")
    for age in [20, 40, 60]:
        z = -6 + 0.15 * age
        p = sigmoid(z)
        print(f"  age={age}: z={z:.2f}, p=sigmoid(z)={p:.4f} -> class {int(p >= 0.5)}")
    print("  Decision boundary: z=0 -> age = 6/0.15 = 40")
    for y, p in [(1, 0.9), (1, 0.1), (0, 0.2), (1, 0.6)]:
        L = -(y * math.log(p) + (1 - y) * math.log(1 - p))
        print(f"  BCE y={y} p={p}: L={L:.3f}")
    z = np.array([2, 1, 0.0]); e = np.exp(z)
    print(f"  softmax(2,1,0) = {np.round(e / e.sum(), 3)}")


# ---------------------------------------------------------------- KNN
@section
def knn():
    h("KNN - query (4,4) Manhattan, lecture dataset")
    data = [((3, 3), "A"), ((2, 3), "A"), ((6, 5), "B"), ((7, 5), "B"), ((1, 2), "A"), ((2, 1), "A"), ((7, 7), "B"), ((8, 6), "B")]
    q = (4, 4)
    d = sorted([(abs(p[0] - q[0]) + abs(p[1] - q[1]), p, c) for p, c in data])
    for row in d:
        print("  ", row)
    for k in (1, 3, 5):
        votes = Counter(c for _, _, c in d[:k])
        print(f"  K={k}: {dict(votes)} -> {votes.most_common(1)[0][0]}")
    h("KNN regression query x=5.5, K=3")
    pts = [(5, 6), (6, 7), (4, 4), (7, 8), (3, 5), (8, 9), (2, 3), (9, 10), (1, 2)]
    nn = sorted(pts, key=lambda p: abs(p[0] - 5.5))[:3]
    print("  neighbours", nn, "mean =", round(sum(p[1] for p in nn) / 3, 3))
    w = [1 / abs(p[0] - 5.5) for p in nn]
    print("  weighted (1/d) =", round(sum(wi * p[1] for wi, p in zip(w, nn)) / sum(w), 3))


# ---------------------------------------------------------------- Naive Bayes
@section
def naive_bayes_text():
    h("Naive Bayes text with Laplace smoothing - 'a very close game'")
    docs = [("a great game", "S"), ("the election was over", "E"), ("very clean match", "S"),
            ("a clean but forgettable game", "S"), ("it was a close election", "E")]
    vocab = sorted({w for d, _ in docs for w in d.split()})
    q = "a very close game".split()
    for c in ["S", "E"]:
        words = [w for d, cl in docs if cl == c for w in d.split()]
        prior = sum(cl == c for _, cl in docs) / len(docs)
        score = prior
        parts = []
        for w in q:
            p = (words.count(w) + 1) / (len(words) + len(vocab))
            parts.append(f"P({w})=({words.count(w)}+1)/({len(words)}+{len(vocab)})={p:.3f}")
            score *= p
        print(f"  class {c}: prior={prior}, " + ", ".join(parts))
        print(f"     score = {score:.3e}")


@section
def naive_bayes_buys_computer():
    h("Naive Bayes buys_computer (age<=30, medium, student=yes, fair)")
    yes = 9 / 14 * (2 / 9) * (4 / 9) * (6 / 9) * (6 / 9)
    no = 5 / 14 * (3 / 5) * (2 / 5) * (1 / 5) * (2 / 5)
    print(f"  yes: 9/14*2/9*4/9*6/9*6/9 = {yes:.4f}")
    print(f"  no : 5/14*3/5*2/5*1/5*2/5 = {no:.4f}")
    print(f"  normalised P(yes|X) = {yes / (yes + no):.3f} -> buys_computer = yes")


# ---------------------------------------------------------------- clustering
def kmeans_trace(points, names, cents, iters, metric="euclid"):
    def dist(a, b):
        if metric == "manhattan":
            return np.sum(np.abs(a - b))
        return math.sqrt(np.sum((a - b) ** 2))
    P = np.array(points, float); C = np.array(cents, float)
    for it in range(1, iters + 1):
        print(f"  Iteration {it}: centroids {[tuple(float(v) for v in np.round(c, 3)) for c in C]}")
        assign = []
        for n, p in zip(names, P):
            ds = [dist(p, c) for c in C]
            k = int(np.argmin(ds))  # tie -> lower-numbered centroid (lecture convention)
            assign.append(k)
            print(f"    {n} {tuple(float(v) for v in p)}: " + "  ".join(f"d(C{j + 1})={d:.2f}" for j, d in enumerate(ds)) + f"  -> C{k + 1}")
        newC = np.array([P[np.array(assign) == j].mean(axis=0) for j in range(len(C))])
        groups = [[n for n, a in zip(names, assign) if a == j] for j in range(len(C))]
        sse = sum(np.sum((P[i] - newC[assign[i]]) ** 2) for i in range(len(P)))
        print(f"    clusters {groups}; new centroids {[tuple(float(v) for v in np.round(c, 3)) for c in newC]}; SSE(new)={sse:.3f}")
        if np.allclose(newC, C):
            print("    centroids unchanged -> converged")
            break
        C = newC
    return C


@section
def kmeans_past_paper():
    pts = [(1, 1), (1, 0), (0, 2), (2, 4), (3, 5)]
    names = list("ABCDE")
    h("K-means Terminal F24 Q3(a) - EVEN reg (Manhattan), C1=A, C2=C, 2 iterations")
    kmeans_trace(pts, names, [(1, 1), (0, 2)], 2, "manhattan")
    h("K-means Terminal F24 Q3(a) - ODD reg (Euclidean), C1=A, C2=C, 2 iterations")
    kmeans_trace(pts, names, [(1, 1), (0, 2)], 3, "euclid")


@section
def kmeans_activity():
    h("K-means lecture class activity (7 records, C1=rec1, C2=rec4)")
    pts = [(1, 1), (1.5, 2), (3, 4), (5, 7), (3.5, 5), (4.5, 5), (3.5, 4.5)]
    kmeans_trace(pts, [str(i) for i in range(1, 8)], [(1, 1), (5, 7)], 4)


def agglomerative(points, names, linkage="single", metric="euclid"):
    P = np.array(points, float)
    def d(i, j):
        if metric == "manhattan":
            return float(np.sum(np.abs(P[i] - P[j])))
        return float(math.sqrt(np.sum((P[i] - P[j]) ** 2)))
    n = len(P)
    D = {(i, j): d(i, j) for i in range(n) for j in range(n)}
    print("  Distance matrix:")
    print("       " + "".join(f"{x:>7}" for x in names))
    for i in range(n):
        print(f"  {names[i]:>4} " + "".join(f"{D[i, j]:7.2f}" for j in range(n)))
    clusters = [[i] for i in range(n)]
    agg = min if linkage == "single" else max
    step = 1
    while len(clusters) > 1:
        best = None
        for a, b in combinations(range(len(clusters)), 2):
            dist = agg(D[i, j] for i in clusters[a] for j in clusters[b])
            if best is None or dist < best[0] - 1e-12:
                best = (dist, a, b)
        dist, a, b = best
        lab = lambda c: "{" + ",".join(names[i] for i in c) + "}"
        print(f"  step {step}: merge {lab(clusters[a])} + {lab(clusters[b])} at distance {dist:.2f}")
        clusters[a] = clusters[a] + clusters[b]
        del clusters[b]
        step += 1


@section
def hierarchical_past_paper():
    pts = [(1, 1), (1.5, 1.5), (5, 5), (3, 4), (4, 4), (3, 3.5)]
    names = list("ABCDEF")
    h("Hierarchical Terminal F24 Q3(b) - EVEN reg: COMPLETE linkage (Euclidean)")
    agglomerative(pts, names, "complete")
    h("Hierarchical Terminal F24 Q3(b) - ODD reg: SINGLE linkage (Euclidean)")
    agglomerative(pts, names, "single")
    try:
        from scipy.cluster.hierarchy import linkage
        print("\n  scipy check (complete):\n", np.round(linkage(np.array(pts), "complete"), 3))
        print("  scipy check (single):\n", np.round(linkage(np.array(pts), "single"), 3))
    except ImportError:
        pass


@section
def dbscan_example():
    h("DBSCAN practice: eps=2, MinPts=3 (count includes the point itself)")
    pts = {"P1": (1, 1), "P2": (2, 1), "P3": (1, 2), "P4": (2, 2), "P5": (3, 5), "P6": (8, 8), "P7": (8, 9), "P8": (9, 8), "P9": (5, 5)}
    names = list(pts); P = np.array([pts[n] for n in names], float)
    eps, minpts = 2, 3
    nbrs = {}
    for i, n in enumerate(names):
        nb = [names[j] for j in range(len(P)) if math.dist(P[i], P[j]) <= eps]
        nbrs[n] = nb
    core = [n for n in names if len(nbrs[n]) >= minpts]
    border = [n for n in names if n not in core and any(c in nbrs[n] for c in core)]
    noise = [n for n in names if n not in core and n not in border]
    for n in names:
        print(f"  {n}{pts[n]}: eps-neighbourhood {nbrs[n]} ({len(nbrs[n])})")
    print(f"  core={core}\n  border={border}\n  noise/outliers={noise}")


@section
def distances():
    h("Distances P1(30,70) P2(40,54) P3(80,50)")
    P = {"P1": (30, 70), "P2": (40, 54), "P3": (80, 50)}
    for a, b in combinations(P, 2):
        x, y = np.array(P[a]), np.array(P[b])
        print(f"  {a}-{b}: Euclid={np.linalg.norm(x - y):.2f} Manhattan={np.sum(abs(x - y))} Chebyshev={np.max(abs(x - y))}")


@section
def kmedoids_example():
    h("K-medoids (PAM) cost check: points A..E, medoids A and D (Manhattan)")
    P = {"A": (1, 1), "B": (1, 0), "C": (0, 2), "D": (2, 4), "E": (3, 5)}
    def cost(meds):
        tot = 0; asg = {}
        for n, p in P.items():
            ds = {m: abs(p[0] - P[m][0]) + abs(p[1] - P[m][1]) for m in meds}
            m = min(ds, key=ds.get); asg[n] = m; tot += ds[m]
        return tot, asg
    for meds in [("A", "D"), ("A", "E"), ("B", "D"), ("C", "D")]:
        c, a = cost(meds)
        print(f"  medoids {meds}: total cost={c}, assignment={a}")


# ---------------------------------------------------------------- association rules
@section
def eclat_past_paper():
    h("ECLAT - Terminal F24 Q1(b) / Mid S24 Q1(c), min support = 2")
    tid = {"Bread": {1, 4, 5, 7, 8, 9}, "Butter": {1, 2, 3, 4, 6, 8, 9}, "Milk": {3, 5, 6, 7, 8, 9}, "Coke": {2, 4}, "Jam": {1, 8}}
    level = {(k,): v for k, v in tid.items() if len(v) >= 2}
    k = 1
    while level:
        print(f"  Frequent {k}-itemsets:")
        for items, s in level.items():
            print(f"    {set(items)}: TIDs {sorted(s)} support={len(s)}")
        nxt = {}
        keys = list(level)
        for a, b in combinations(keys, 2):
            if a[:-1] == b[:-1]:
                items = a + (b[-1],)
                s = level[a] & level[b]
                if len(s) >= 2:
                    nxt[items] = s
                else:
                    print(f"    (pruned {set(items)}: TIDs {sorted(s)} support={len(s)})")
        level = nxt; k += 1


@section
def fp_growth_rules():
    h("FP-growth rules - Terminal F24 Q1(a): pairs BE, JC, BJ each support 3; B=4, J=4, C=3, E=3")
    sup = {"B": 4, "J": 4, "C": 3, "E": 3, "M": 3}
    for x, y in [("B", "E"), ("J", "C"), ("B", "J")]:
        for a, c in [(x, y), (y, x)]:
            conf = 3 / sup[a]
            print(f"  {a}->{c}: conf = S({x}{y})/S({a}) = 3/{sup[a]} = {conf:.2f}  "
                  f"{'PASS' if conf > 0.75 else 'fail'} for '>75%'   {'PASS' if conf >= 0.75 else 'fail'} for '>=75%'")


@section
def market_basket_mid():
    h("Market basket - Mid S24 Q1(a)")
    T = [{"Banana", "Mango"}, {"Banana", "Dates", "Plum", "Apricot"}, {"Mango", "Dates", "Plum", "Pear"},
         {"Banana", "Mango", "Dates", "Plum"}, {"Banana", "Mango", "Dates", "Pear"}]
    def s(items):
        return sum(items <= t for t in T)
    for X, Y in [({"Mango", "Plum"}, {"Dates"}), ({"Plum"}, {"Mango", "Dates"}), ({"Apricot"}, {"Pear", "Plum"})]:
        sxy, sx = s(X | Y), s(X)
        lift = (sxy / len(T)) / ((sx / len(T)) * (s(Y) / len(T))) if s(Y) else 0
        print(f"  {sorted(X)} -> {sorted(Y)}: support={sxy}/5={sxy / 5:.2f}, confidence={sxy}/{sx}={sxy / sx if sx else 0:.2f}, lift={lift:.2f}")


@section
def apriori_practice():
    h("Apriori practice: min support 2, min confidence 60%")
    T = [{"A", "B", "C"}, {"A", "C"}, {"A", "D"}, {"B", "E", "F"}, {"A", "B", "C", "E"}]
    items = sorted(set().union(*T))
    freq = {}
    k = 1; cands = [frozenset([i]) for i in items]
    while cands:
        L = {}
        for c in cands:
            sc = sum(c <= t for t in T)
            print(f"  C{k} {sorted(c)}: {sc}" + ("" if sc >= 2 else "  (pruned)"))
            if sc >= 2:
                L[c] = sc
        freq.update(L)
        keys = list(L)
        cands = list({a | b for a in keys for b in keys if len(a | b) == k + 1})
        cands = [c for c in cands if all(frozenset(s) in L for s in combinations(c, k))]
        k += 1
    print("  Rules:")
    for iset, sc in freq.items():
        if len(iset) < 2:
            continue
        for r in range(1, len(iset)):
            for ante in combinations(sorted(iset), r):
                a = frozenset(ante); conf = sc / freq[a]
                print(f"    {sorted(a)} -> {sorted(iset - a)}: conf={sc}/{freq[a]}={conf:.2f} {'KEEP' if conf >= 0.6 else ''}")


# ---------------------------------------------------------------- neural networks
@section
def ann_backprop():
    h("ANN 2-2-1 forward + backprop (ReLU hidden, sigmoid out, BCE), x=(1,2), y=1, alpha=0.5")
    x = np.array([1, 2.0]); y = 1
    W1 = np.array([[0.5, 0.25], [-0.5, 0.5]]); b1 = np.zeros(2)
    w2 = np.array([0.8, -0.4]); b2 = 0.1; a = 0.5
    z1 = W1 @ x + b1; a1 = np.maximum(0, z1)
    z2 = w2 @ a1 + b2; yh = sigmoid(z2)
    print(f"  z1={z1}, a1={a1}, z2={z2:.3f}, yhat={yh:.4f}, L=-ln(yhat)={-math.log(yh):.3f}")
    d2 = yh - y
    gw2 = d2 * a1; gb2 = d2
    d1 = w2 * d2 * (z1 > 0)
    gW1 = np.outer(d1, x); gb1 = d1
    print(f"  delta2={d2:.4f}, dL/dw2={np.round(gw2, 4)}, dL/db2={gb2:.4f}")
    print(f"  delta1={np.round(d1, 4)}, dL/dW1=\n{np.round(gW1, 4)}")
    W1n = W1 - a * gW1; b1n = b1 - a * gb1; w2n = w2 - a * gw2; b2n = b2 - a * gb2
    print(f"  new W1=\n{np.round(W1n, 3)}\n  new b1={np.round(b1n, 3)} new w2={np.round(w2n, 3)} new b2={b2n:.3f}")
    a1n = np.maximum(0, W1n @ x + b1n); yhn = sigmoid(w2n @ a1n + b2n)
    print(f"  new yhat={yhn:.3f}, new loss={-math.log(yhn):.3f}")


@section
def perceptron_or():
    h("Perceptron learning rule on OR, eta=1, start (0,0,0), step(z>=0)=1")
    X = [(0, 0), (0, 1), (1, 0), (1, 1)]; Y = [0, 1, 1, 1]
    w = [0, 0]; b = 0
    for ep in range(1, 10):
        errors = 0
        for (x1, x2), t in zip(X, Y):
            z = w[0] * x1 + w[1] * x2 + b; yh = 1 if z >= 0 else 0
            if yh != t:
                w = [w[0] + (t - yh) * x1, w[1] + (t - yh) * x2]; b += (t - yh); errors += 1
                print(f"  epoch {ep} x={x1, x2}: z={z} yhat={yh} y={t} -> w={w}, b={b}")
        if errors == 0:
            print(f"  epoch {ep}: no errors -> stop. w={w}, b={b}")
            break


@section
def nn_param_count():
    h("Parameter counts")
    for arch in [(2, 2, 1), (3, 4, 1), (784, 128, 10), (4, 8, 3)]:
        n = sum(arch[i] * arch[i + 1] + arch[i + 1] for i in range(len(arch) - 1))
        print(f"  {arch}: {n} parameters")


# ---------------------------------------------------------------- SVM
@section
def svm_lecture():
    h("SVM lecture example 1: S1=(2,1), S2=(2,-1) class -1; S3=(4,0) class +1")
    S = np.array([[2, 1, 1], [2, -1, 1], [4, 0, 1.0]]); yv = np.array([-1, -1, 1.0])
    A = S @ S.T
    alpha = np.linalg.solve(A, yv)
    wt = alpha @ S
    wt = np.round(wt, 6) + 0.0
    print(f"  Gram matrix=\n{A}\n  alphas={alpha}\n  w~={wt} -> w={wt[:2]}, b={wt[2]}  (boundary x1={-wt[2] / wt[0]})")
    print(f"  margin width 2/||w|| = {2 / np.linalg.norm(wt[:2]):.3f}")
    h("SVM class activity: S1=(1,0) class -1; S2=(3,1), S3=(3,-1) class +1")
    S = np.array([[1, 0, 1], [3, 1, 1], [3, -1, 1.0]]); yv = np.array([-1, 1, 1.0])
    alpha = np.linalg.solve(S @ S.T, yv); wt = np.round(alpha @ S, 6) + 0.0
    print(f"  alphas={alpha}, w={wt[:2]}, b={wt[2]}, boundary x1={-wt[2] / wt[0]}")
    h("Nonlinear SVM: phi(x)=(x1^2,x2^2); SVs (1,1)->class -1, (4,0),(0,4)->class +1")
    S = np.array([[1, 1, 1], [4, 0, 1], [0, 4, 1.0]]); yv = np.array([-1, 1, 1.0])
    alpha = np.linalg.solve(S @ S.T, yv); wt = np.round(alpha @ S, 6) + 0.0
    print(f"  alphas={alpha}, w={wt[:2]}, b={wt[2]} -> x1^2+x2^2=3")
    print(f"  kernel (2*3+1)^2 = {(2 * 3 + 1) ** 2}; RBF gamma=1 |2.5-4|^2 -> {math.exp(-2.25):.3f}")


# ---------------------------------------------------------------- RL
@section
def q_learning():
    h("Q-learning: 1-D corridor S1-S2-S3-G, reward +10 entering G, -1 otherwise, alpha=0.5, gamma=0.9")
    states = ["S1", "S2", "S3", "G"]; acts = ["L", "R"]
    Q = {(s, a): 0.0 for s in states for a in acts}
    def step(s, a):
        i = states.index(s); j = max(0, i - 1) if a == "L" else min(3, i + 1)
        s2 = states[j]; r = 10 if s2 == "G" else -1
        return s2, r
    alpha, gamma = 0.5, 0.9
    for ep in range(1, 4):
        s = "S1"; path = []
        while s != "G":
            a = "R"  # greedy-ish episode always moving right, for a clean hand trace
            s2, r = step(s, a)
            mx = 0 if s2 == "G" else max(Q[s2, b] for b in acts)
            target = r + gamma * mx
            old = Q[s, a]; Q[s, a] = old + alpha * (target - old)
            path.append(f"Q({s},{a}) = {old:.3f} + 0.5*[{r} + 0.9*{mx:.3f} - {old:.3f}] = {Q[s, a]:.3f}")
            s = s2
        print(f"  Episode {ep}:")
        for p in path:
            print("    " + p)
    h("Discounted return: rewards 1,0,2,5 with gamma=0.9")
    r = [1, 0, 2, 5]
    print("  G = " + " + ".join(f"0.9^{i}*{v}" for i, v in enumerate(r)) + f" = {sum(0.9 ** i * v for i, v in enumerate(r)):.3f}")
    h("Value iteration one sweep: 2 states")
    # A: stay(+1)->A, go(0)->B ; B: stay(+2)->B, go(0)->A ; gamma 0.9
    V = {"A": 0, "B": 0}
    for k in range(1, 4):
        nv = {"A": max(1 + 0.9 * V["A"], 0 + 0.9 * V["B"]), "B": max(2 + 0.9 * V["B"], 0 + 0.9 * V["A"])}
        print(f"  V{k}: {nv}")
        V = nv


# ---------------------------------------------------------------- PCA
@section
def pca_example():
    h("PCA 2-D example: x=[2,3,4,5,6], y=[1,3,2,5,4]")
    X = np.array([[2, 1], [3, 3], [4, 2], [5, 5], [6, 4.0]])
    Xc = X - X.mean(axis=0)
    C = Xc.T @ Xc / (len(X) - 1)
    vals, vecs = np.linalg.eigh(C)
    order = vals.argsort()[::-1]; vals, vecs = vals[order], vecs[:, order]
    print(f"  mean={X.mean(axis=0)}\n  covariance=\n{C}\n  eigenvalues={np.round(vals, 3)}\n  PC1={np.round(vecs[:, 0], 3)}")
    print(f"  variance explained by PC1 = {vals[0] / vals.sum():.3f}")
    print(f"  projections on PC1 = {np.round(Xc @ vecs[:, 0], 3)}")


@section
def ensemble():
    h("Ensembles: max voting vs averaging")
    votes = ["Yes", "No", "Yes"]
    print(f"  Max voting {votes} -> {Counter(votes).most_common(1)[0][0]}")
    probs = [0.7, 0.4, 0.6]
    print(f"  Soft voting / averaging probs {probs} -> mean {np.mean(probs):.3f} -> Yes")
    preds = [3.2, 3.8, 3.5]
    print(f"  Averaging regression {preds} -> {np.mean(preds):.2f}")
    print(f"  Weighted average (w=0.5,0.3,0.2): {0.5 * 3.2 + 0.3 * 3.8 + 0.2 * 3.5:.2f}")


@section
def cv_counts():
    h("Cross-validation numbers")
    f = [82, 85, 80, 84, 89]
    print(f"  5-fold scores {f} -> mean {np.mean(f)}  std {np.std(f):.2f}")
    print(f"  LOOCV on n=1000 -> 1000 models; 5C2 = {math.comb(5, 2)}; 100C2 = {math.comb(100, 2)}")


if __name__ == "__main__":
    flt = sys.argv[1].lower() if len(sys.argv) > 1 else ""
    for fn in SECTIONS:
        if flt in fn.__name__.lower():
            fn()
