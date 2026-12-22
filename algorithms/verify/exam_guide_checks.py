"""Checks every numeric answer in algorithms/EXAM-GUIDE.md.
Run: python3 algorithms/verify/exam_guide_checks.py   (prints results; asserts stop on a mismatch)"""
import heapq, itertools, math
from collections import deque

# ---------- Huffman (smaller node goes LEFT = 0; ties: the node made earlier goes first) ----------
def huffman(freqs):
    cnt = itertools.count()
    h = [(f, next(cnt), ch) for ch, f in freqs.items()]
    heapq.heapify(h); merges = []
    while len(h) > 1:
        f1, _, a = heapq.heappop(h); f2, _, b = heapq.heappop(h)
        merges.append((f1, f2, f1 + f2)); heapq.heappush(h, (f1 + f2, next(cnt), (a, b)))
    codes = {}
    def walk(t, c):
        if isinstance(t, str): codes[t] = c or "0"; return
        walk(t[0], c + "0"); walk(t[1], c + "1")
    walk(h[0][2], "")
    total = sum(freqs[c] * len(codes[c]) for c in freqs)
    return merges, codes, total

# ---------- LCS ----------
def lcs(X, Y):
    m, n = len(X), len(Y); c = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            c[i][j] = c[i-1][j-1] + 1 if X[i-1] == Y[j-1] else max(c[i-1][j], c[i][j-1])
    def all_lcs(i, j):
        if i == 0 or j == 0: return {""}
        if X[i-1] == Y[j-1]: return {s + X[i-1] for s in all_lcs(i-1, j-1)}
        r = set()
        if c[i-1][j] == c[i][j]: r |= all_lcs(i-1, j)
        if c[i][j-1] == c[i][j]: r |= all_lcs(i, j-1)
        return r
    return c, c[m][n], sorted(all_lcs(m, n))

# ---------- 0/1 knapsack ----------
def knapsack(W, items):
    n = len(items); K = [[0] * (W + 1) for _ in range(n + 1)]
    for i, (w, v) in enumerate(items, 1):
        for cap in range(W + 1):
            K[i][cap] = K[i-1][cap] if w > cap else max(K[i-1][cap], v + K[i-1][cap - w])
    take, cap = [], W
    for i in range(n, 0, -1):
        if K[i][cap] != K[i-1][cap]: take.append(i); cap -= items[i-1][0]
    return K, K[n][W], sorted(take)

# ---------- quick sort ----------
def quick_lomuto(A):
    A = A[:]; steps = []
    def part(p, r):
        x = A[r]; i = p - 1; comps = 0
        for j in range(p, r):
            comps += 1
            if A[j] <= x: i += 1; A[i], A[j] = A[j], A[i]
        A[i+1], A[r] = A[r], A[i+1]; return i + 1, comps
    def qs(p, r):
        if p < r:
            q, comps = part(p, r); steps.append((A[q], A[:], q - p, r - q, comps)); qs(p, q - 1); qs(q + 1, r)
    qs(0, len(A) - 1); return A, steps

def quick_hoare_first(A):
    A = A[:]; steps = []
    def part(l, r):
        p = A[l]; i, j = l, r + 1
        while True:
            i += 1
            while i < r and A[i] < p: i += 1
            j -= 1
            while A[j] > p: j -= 1
            if i >= j: break
            A[i], A[j] = A[j], A[i]
        A[l], A[j] = A[j], A[l]; return j
    def qs(l, r):
        if l < r:
            s = part(l, r); steps.append((A[s], A[:], s - l, r - s)); qs(l, s - 1); qs(s + 1, r)
    qs(0, len(A) - 1); return A, steps

# ---------- merge sort ----------
def merge_sort(A):
    merges = []
    def ms(a):
        if len(a) <= 1: return a
        m = (len(a) + 1) // 2   # left half gets the extra element
        L, R = ms(a[:m]), ms(a[m:]); out = sorted(L + R); merges.append(out); return out
    return ms(A), merges

# ---------- heap ----------
def heapify(A, i, n):  # 1-based on list with dummy A[0]
    l, r, big = 2*i, 2*i+1, i
    if l <= n and A[l] > A[big]: big = l
    if r <= n and A[r] > A[big]: big = r
    if big != i: A[i], A[big] = A[big], A[i]; heapify(A, big, n)
def heap_sort(arr):
    A = [None] + arr[:]; n = len(arr)
    for i in range(n // 2, 0, -1): heapify(A, i, n)
    built = A[1:]; rounds = []
    for i in range(n, 1, -1):
        A[1], A[i] = A[i], A[1]; heapify(A, 1, i - 1); rounds.append(A[1:])
    return built, rounds, A[1:]

# ---------- hashing ----------
def chaining(keys, m):
    t = {i: [] for i in range(m)}
    for k in keys: t[k % m].append(k)
    return t
def linear(keys, m):
    t = [None] * m
    for k in keys:
        i = 0
        while t[(k + i) % m] is not None: i += 1
        t[(k + i) % m] = k
    return t
def double(keys, m, h2):
    t = [None] * m
    for k in keys:
        i = 0
        while t[(k % m + i * h2(k)) % m] is not None: i += 1
        t[(k % m + i * h2(k)) % m] = k
    return t

# ---------- max flow (Edmonds-Karp) ----------
def max_flow(edges, s, t):
    cap = {}; adj = {}
    for u, v, c in edges:
        cap[(u, v)] = cap.get((u, v), 0) + c; cap.setdefault((v, u), 0)
        adj.setdefault(u, set()).add(v); adj.setdefault(v, set()).add(u)
    flow = 0; paths = []
    while True:
        par = {s: None}; q = deque([s])
        while q and t not in par:
            u = q.popleft()
            for v in sorted(adj[u], key=str):
                if v not in par and cap[(u, v)] > 0: par[v] = u; q.append(v)
        if t not in par: break
        path = [t]
        while par[path[-1]] is not None: path.append(par[path[-1]])
        path.reverse(); b = min(cap[(path[k], path[k+1])] for k in range(len(path) - 1))
        for k in range(len(path) - 1): cap[(path[k], path[k+1])] -= b; cap[(path[k+1], path[k])] += b
        flow += b; paths.append(("".join(map(str, path)), b))
    reach = {s}; q = deque([s])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in reach and cap[(u, v)] > 0: reach.add(v); q.append(v)
    cut = sum(c for u, v, c in edges if u in reach and v not in reach)
    return flow, paths, reach, cut

# ---------- MCM ----------
def mcm(p):
    n = len(p) - 1; m = [[0] * (n + 1) for _ in range(n + 1)]; s = [[0] * (n + 1) for _ in range(n + 1)]
    for L in range(2, n + 1):
        for i in range(1, n - L + 2):
            j = i + L - 1; m[i][j] = math.inf
            for k in range(i, j):
                q = m[i][k] + m[k+1][j] + p[i-1] * p[k] * p[j]
                if q < m[i][j]: m[i][j], s[i][j] = q, k
    def par(i, j): return f"A{i}" if i == j else "(" + par(i, s[i][j]) + par(s[i][j] + 1, j) + ")"
    return m, s, m[1][n], par(1, n)

# ---------- edit distance ----------
def edit(a, b):
    D = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) + 1): D[i][0] = i
    for j in range(len(b) + 1): D[0][j] = j
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            D[i][j] = min(D[i-1][j] + 1, D[i][j-1] + 1, D[i-1][j-1] + (a[i-1] != b[j-1]))
    return D, D[-1][-1]

# ---------- Floyd ----------
def floyd(n, edges):
    INF = math.inf; D = [[0 if i == j else INF for j in range(n)] for i in range(n)]
    for u, v, w in edges: D[u][v] = w
    for k in range(n):
        for i in range(n):
            for j in range(n): D[i][j] = min(D[i][j], D[i][k] + D[k][j])
    return D

# ---------- BFS / DFS on undirected graph, alphabetical neighbours ----------
def graph(edge_list):
    g = {}
    for u, v in edge_list: g.setdefault(u, set()).add(v); g.setdefault(v, set()).add(u)
    return {u: sorted(n) for u, n in g.items()}
def bfs(g, s):
    seen = [s]; q = deque([s])
    while q:
        u = q.popleft()
        for v in g[u]:
            if v not in seen: seen.append(v); q.append(v)
    return seen
def dfs(g, s, seen=None):
    seen = seen if seen is not None else []
    seen.append(s)
    for v in g[s]:
        if v not in seen: dfs(g, v, seen)
    return seen

ok = 0
def check(name, got, want):
    global ok
    assert got == want, f"{name}: got {got}, want {want}"
    ok += 1; print(f"PASS {name}: {got}")

# ================= WORKED ANSWERS (past papers) =================
mg, codes, tot = huffman(dict(A=4, B=7, C=10, D=15, E=18, F=22, G=25))
check("S26 Huffman merges", [x[2] for x in mg], [11, 21, 33, 43, 58, 101])
check("S26 Huffman codes", codes, dict(A="0010", B="0011", C="000", D="110", E="111", F="01", G="10"))
check("S26 Huffman total bits", tot, 267); check("S26 Huffman avg", round(tot / 101, 2), 2.64)
check("S26 fixed-length bits", 3 * 101, 303)
mg, codes, tot = huffman(dict(A=5, B=9, C=12, D=13, E=16, F=45)); check("F25 Huffman total", tot, 224)
check("F25 Huffman codes", codes, dict(F="0", C="100", D="101", A="1100", B="1101", E="111"))
_, L, S = lcs("DYNAMIC", "DIAGRAM"); check("S26 LCS", (L, S), (3, ["DAM"]))
_, L, S = lcs("ABCD", "ACBED"); check("F25 LCS", (L, S), (3, ["ABD", "ACD"]))
_, L, S = lcs("AGGTAB", "GXTXAYB"); check("F24 LCS", (L, S), (4, ["GTAB"]))
c, _, _ = lcs("DYNAMIC", "DIAGRAM"); check("S26 LCS last row", c[7], [0, 1, 2, 2, 2, 2, 2, 3])
_, best, take = knapsack(8, [(3, 4), (4, 5), (2, 3), (5, 7), (1, 2)]); check("S26 knapsack", (best, take), (12, [3, 4, 5]))
K, best, take = knapsack(5, [(2, 3), (3, 4), (4, 5), (5, 6)]); check("F25 knapsack", (best, take), (7, [1, 2]))
A, st = quick_hoare_first([15, 3, 42, 7, 28, 11, 36, 19, 5, 24])
check("S26 quick first partition", st[0][1], [11, 3, 5, 7, 15, 28, 36, 19, 42, 24])
check("S26 quick pivots/sizes", [(x[0], x[2], x[3]) for x in st], [(15, 4, 5), (11, 3, 0), (7, 2, 0), (5, 1, 0), (28, 2, 2), (19, 0, 1), (42, 1, 0)])
check("S26 quick sorted", A, sorted(A)); check("worst comparisons n=10", 10 * 9 // 2, 45)
A, st = quick_lomuto([40, 12, 35, 20, 50, 10, 30, 25])
check("F25 quick last-pivot", [(x[0], x[1], x[2], x[3]) for x in st],
      [(25, [12, 20, 10, 25, 50, 35, 30, 40], 3, 4), (10, [10, 20, 12, 25, 50, 35, 30, 40], 0, 2),
       (12, [10, 12, 20, 25, 50, 35, 30, 40], 0, 1), (40, [10, 12, 20, 25, 35, 30, 40, 50], 2, 1),
       (30, [10, 12, 20, 25, 30, 35, 40, 50], 0, 1)])
check("F25 quick comparisons", sum(x[4] for x in st), 14)
A, mg = merge_sort([40, 12, 35, 20, 50, 10, 30, 25]); check("F25 merges", len(mg), 7)
check("F25 merge list", mg, [[12, 40], [20, 35], [12, 20, 35, 40], [10, 50], [25, 30], [10, 25, 30, 50], [10, 12, 20, 25, 30, 35, 40, 50]])
b, r, s = heap_sort([55, 30, 80, 20, 45, 70, 15]); check("S26 heap built", b, [80, 45, 70, 20, 30, 55, 15])
check("S26 heap rounds", r[:3], [[70, 45, 55, 20, 30, 15, 80], [55, 45, 15, 20, 30, 70, 80], [45, 30, 15, 20, 55, 70, 80]])
b, r, s = heap_sort([45, 20, 60, 10, 30, 50, 70]); check("F25 heap built", b, [70, 30, 60, 10, 20, 50, 45])
keys = [23, 41, 14, 66, 29, 7, 52]
check("S26 chaining", {k: v for k, v in chaining(keys, 7).items() if v}, {0: [14, 7], 1: [29], 2: [23], 3: [66, 52], 6: [41]})
check("S26 linear", linear(keys, 7), [14, 29, 23, 66, 7, 52, 41])
check("S26 double", double(keys, 7, lambda k: 5 - k % 5), [14, 29, 23, 66, 52, 7, 41])
check("S26 A vs B (A secs)", 2 * (10**7)**2 / 10**10, 20000.0)
check("S26 A vs B (B secs)", round(50 * 10**7 * math.log2(10**7) / 10**7), 1163)
check("geometric(n) inner count n=16", sum(2**k for k in range(4)), 15)   # i = 1,2,4,8 -> 15 < 2n
_, _, best, par = mcm([10, 20, 30, 40, 50]); check("F24 MCM", (best, par), (38000, "(((A1A2)A3)A4)"))
m, s, _, _ = mcm([10, 20, 30, 40, 50]); check("F24 MCM m12,m23,m34,m13,m24", (m[1][2], m[2][3], m[3][4], m[1][3], m[2][4]), (6000, 24000, 60000, 18000, 64000))
f, p, reach, cut = max_flow([(1,2,7),(1,3,10),(2,3,1),(2,4,3),(2,5,5),(3,4,2),(3,6,7),(4,5,3),(4,6,2),(5,6,2),(5,7,10),(6,7,4)], 1, 7)
check("teacher 7-node max flow", (f, cut, sorted(reach)), (12, 12, [1, 2, 3, 4, 6]))
f, p, reach, cut = max_flow([("S","A",10),("S","B",8),("A","B",5),("A","C",7),("A","D",3),("B","D",10),("C","T",10),("D","C",4),("D","T",8)], "S", "T")
check("Quiz 4 max flow", (f, cut), (18, 18))
f, p, reach, cut = max_flow([("s","A",10),("s","B",10),("A","B",2),("A","t",4),("B","t",10)], "s", "t"); check("26-B 4-node", f, 14)
# recurrences: iterate numerically
def it(T0, step, n):
    v = T0
    for k in range(1, n + 1): v = step(v, k)
    return v
check("T(n)=T(n-1)+n, T(0)=0, n=10", it(0, lambda v, k: v + k, 10), 55)
def Thalf(n): return 1 if n == 1 else Thalf(n // 2) + 1
check("T(n)=T(n/2)+c, n=1024 (c=1)", Thalf(1024), 11)  # c + c log n = 1 + 10
check("log_3 9", round(math.log(9, 3), 6), 2.0); check("log_2 4", math.log2(4), 2.0)


g = graph([("A","B"),("B","C"),("A","D"),("A","E"),("B","E"),("C","E"),("D","E"),("E","F")])
check("Quiz 3 BFS", bfs(g, "A"), list("ABDECF")); check("Quiz 3 DFS", dfs(g, "A"), list("ABCEDF"))
acts = dict(A=(0,10), B=(1,2), C=(2,5), D=(5,8), E=(8,11), F=(11,14), G=(4,6)); chosen, last = [], -1
for name, (st, fi) in sorted(acts.items(), key=lambda x: x[1][1]):
    if st >= last: chosen.append(name); last = fi
check("teacher activity selection", chosen, list("BCDEF"))
p = [10, 20, 30, 40, 50]
check("F24 MCM m14 choices k=1,2,3", [0 + 64000 + p[0]*p[1]*p[4], 6000 + 60000 + p[0]*p[2]*p[4], 18000 + 0 + p[0]*p[3]*p[4]], [74000, 81000, 38000])
check("F24 MCM m13 choices", [0 + 24000 + p[0]*p[1]*p[3], 6000 + 0 + p[0]*p[2]*p[3]], [32000, 18000])
check("F24 MCM m24 choices", [0 + 60000 + p[1]*p[2]*p[4], 24000 + 0 + p[1]*p[3]*p[4]], [90000, 64000])
_, codes, tot = huffman(dict(A=6, B=10, C=15, D=20, E=25, F=44)); check("Quiz 3 Huffman bits", tot, 287)
check("F24 Huffman Fibonacci total", huffman(dict(A=1,B=1,C=2,D=3,E=5,F=8,G=13,H=21,I=34))[2], 220)

# ================= PRACTICE ANSWERS =================
mg, codes, tot = huffman(dict(A=3, B=5, C=6, D=8, E=10, F=18))
check("P Huffman merges", [x[2] for x in mg], [8, 14, 18, 32, 50]); check("P Huffman codes", codes, dict(A="000", B="001", E="01", C="100", D="101", F="11"))
check("P Huffman total/avg", (tot, tot / 50), (122, 2.44))
mg, codes, tot = huffman(dict(a=45, b=13, c=12, d=16, e=9, f=5)); check("P2 Huffman total", tot, 224)
_, L, S = lcs("STONE", "LONGEST"); check("P LCS STONE/LONGEST", (L, S), (3, ["ONE"]))
_, L, S = lcs("ABAZDC", "BACBAD"); check("P LCS ABAZDC/BACBAD", (L, S), (4, ["ABAD"]))
K, best, take = knapsack(7, [(1, 1), (3, 4), (4, 5), (5, 7)]); check("P knapsack W=7", (best, take), (9, [2, 3]))
check("P knapsack last row", K[4], [0, 1, 1, 4, 5, 7, 8, 9])
K, best, take = knapsack(6, [(2, 6), (2, 10), (3, 12)]); check("P knapsack W=6", (best, take), (22, [2, 3]))
A, st = quick_lomuto([30, 10, 50, 20, 60, 40]); check("P quick last", [(x[0], x[1]) for x in st],
      [(40, [30, 10, 20, 40, 60, 50]), (20, [10, 20, 30, 40, 60, 50]), (50, [10, 20, 30, 40, 50, 60])])
A, st = quick_hoare_first([27, 12, 35, 8, 40, 19]); check("P quick first", [(x[0], x[1]) for x in st],
      [(27, [8, 12, 19, 27, 40, 35]), (8, [8, 12, 19, 27, 40, 35]), (12, [8, 12, 19, 27, 40, 35]), (40, [8, 12, 19, 27, 35, 40])])
A, mg = merge_sort([38, 27, 43, 3, 9, 82, 10]); check("P merge sort merges", len(mg), 6)
check("P merge list", mg, [[27, 38], [3, 43], [3, 27, 38, 43], [9, 82], [9, 10, 82], [3, 9, 10, 27, 38, 43, 82]])
b, r, s = heap_sort([4, 10, 3, 5, 1]); check("P heap built", b, [10, 5, 3, 4, 1]); check("P heap sorted", s, [1, 3, 4, 5, 10])
b, r, s = heap_sort([12, 25, 7, 30, 18, 40]); check("P heap2 built", b, [40, 30, 12, 25, 18, 7])
keys = [10, 22, 31, 4, 15, 28]
check("P linear", linear(keys, 7), [28, 22, 15, 10, 31, 4, None])
check("P double", double(keys, 7, lambda k: 5 - k % 5), [31, 22, 28, 10, 4, None, 15])
f, p, reach, cut = max_flow([("S","A",8),("S","B",6),("A","B",3),("A","C",5),("B","C",2),("B","T",6),("C","T",7)], "S", "T")
check("P max flow", (f, cut, sorted(reach)), (13, 13, ["A", "B", "S"]))
check("P max flow paths (bottlenecks)", sorted(b for _, b in p), [2, 5, 6])
g = graph([("A","B"),("A","C"),("B","D"),("C","D"),("C","E"),("D","F"),("E","F")])
check("P BFS", bfs(g, "A"), ["A", "B", "C", "D", "E", "F"]); check("P DFS", dfs(g, "A"), ["A", "B", "D", "C", "E", "F"])
_, _, best, par = mcm([5, 10, 3, 12, 5]); check("P MCM", (best, par), (405, "((A1A2)(A3A4))"))
_, _, best, par = mcm([4, 10, 3, 12, 20, 7]); check("P MCM2", (best, par), (1344, "((A1A2)((A3A4)A5))"))
_, d = edit("SUNDAY", "SATURDAY"); check("P edit SUNDAY", d, 3)
_, d = edit("KITTEN", "SITTING"); check("P edit KITTEN", d, 3)
D = floyd(4, [(0,1,3),(0,3,7),(1,0,8),(1,2,2),(2,0,5),(2,3,1),(3,0,2)])
check("P Floyd", D, [[0,3,5,6],[5,0,2,3],[3,6,0,1],[2,5,7,0]])
check("P step count n=5", sum(1 for i in range(1, 6) for j in range(i, 6)), 15)
check("P computer A vs B n=10^6 (A s, B s)", (2 * (10**6)**2 / 10**10, round(50 * 10**6 * math.log2(10**6) / 10**7, 1)), (200.0, 99.7))

# ================= GRADED (easy / medium / hard) =================
check("G Huffman easy", huffman(dict(A=5, B=10, C=15, D=20))[1:], ({"D": "0", "C": "10", "A": "110", "B": "111"}, 95))
check("G Huffman medium avg", huffman(dict(A=30, B=25, C=20, D=15, E=10))[2] / 100, 2.25)
check("G Huffman hard skewed", huffman(dict(A=1, B=1, C=2, D=4, E=8))[1:], ({"E": "0", "D": "10", "C": "110", "A": "1110", "B": "1111"}, 30))
check("G Huffman hard equal freq avg", huffman({c: 10 for c in "ABCDEFGH"})[2] / 80, 3.0)
check("G LCS easy", lcs("ABC", "AC")[1:], (2, ["AC"]))
check("G LCS medium", lcs("ABCBDAB", "BDCABA")[1:], (4, ["BCAB", "BCBA", "BDAB"]))
check("G LCS hard", lcs("ABCDGH", "AEDFHR")[1:], (3, ["ADH"]))
def longest_common_substring(a, b):
    return max((len(a[i:j]) for i in range(len(a)) for j in range(i + 1, len(a) + 1) if a[i:j] in b), default=0)
check("G LCS hard substring", longest_common_substring("ABCDGH", "AEDFHR"), 1)
check("G knapsack easy", knapsack(4, [(1, 1), (2, 3), (3, 4)])[1:], (5, [1, 3]))
check("G knapsack medium DP", knapsack(50, [(10, 60), (20, 100), (30, 120)])[1:], (220, [2, 3]))
check("G knapsack medium greedy-by-ratio", 60 + 100, 160)
check("G knapsack hard", knapsack(5, [(5, 10), (2, 5), (3, 5)])[1:], (10, [1]))
st = quick_lomuto([3, 8, 2, 5, 1, 4, 7, 6])[1]
check("G quick medium", [(x[0], x[1], x[2], x[3]) for x in st], [(6, [3, 2, 5, 1, 4, 6, 7, 8], 5, 2), (4, [3, 2, 1, 4, 5, 6, 7, 8], 3, 1), (1, [1, 2, 3, 4, 5, 6, 7, 8], 0, 2), (3, [1, 2, 3, 4, 5, 6, 7, 8], 1, 0), (8, [1, 2, 3, 4, 5, 6, 7, 8], 1, 0)])
st = quick_lomuto([10, 20, 30, 40, 50])[1]; check("G quick hard sorted (partitions, comparisons)", (len(st), sum(x[4] for x in st)), (4, 10))
st = quick_lomuto([7, 7, 7, 7])[1]; check("G quick hard all-equal", (len(st), sum(x[4] for x in st)), (3, 6))
check("G merge easy", len(merge_sort([5, 2, 4, 1])[1]), 3)
check("G heap medium", heap_sort([3, 9, 2, 1, 4, 5])[0], [9, 4, 5, 1, 3, 2])
def is_max_heap(a): return all(a[(i - 1) // 2] >= a[i] for i in range(1, len(a)))
check("G heap easy", is_max_heap([50, 30, 40, 10, 20]), True)
check("G heap hard valid", is_max_heap([100, 19, 36, 17, 3, 25, 1, 2, 7]), True)
check("G heap hard invalid", is_max_heap([100, 19, 36, 17, 3, 25, 1, 2, 70]), False)
f, paths, reach, cut = max_flow([("s","a",4),("s","b",3),("a","b",2),("a","t",2),("b","t",5)], "s", "t"); check("G flow medium", (f, cut), (7, 7))
check("G flow hard (needs backward edge)", max_flow([("s","a",1),("s","b",1),("a","b",1),("a","t",1),("b","t",1)], "s", "t")[0], 2)
check("G MCM easy", mcm([10, 30, 5, 60])[2:], (4500, "((A1A2)A3)")); check("G MCM easy other order", 30*5*60 + 10*30*60, 27000)
check("G MCM medium", mcm([2, 3, 4, 5])[2:], (64, "((A1A2)A3)"))
cat = lambda n: math.comb(2 * n, n) // (n + 1); check("G MCM hard Catalan(3), Catalan(4)", (cat(3), cat(4)), (5, 14))
def T(n): return 1 if n == 1 else T(n // 2) + n
check("G recurrence medium T(n/2)+n = 2n-1", [T(2**k) for k in range(5)], [2 * 2**k - 1 for k in range(5)])
def R(n): return 1 if n <= 2 else R(int(round(math.sqrt(n)))) + 1
check("G recurrence hard T(sqrt n)+1, n=2^16", R(2**16), int(math.log2(math.log2(2**16))) + 1)
print(f"\nAll {ok} checks passed.")
