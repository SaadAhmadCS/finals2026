"""Checks every machine, grammar and expression in ../EXAM-GUIDE.md.
Run from this folder:  python3 exam_guide_checks.py
Each check compares an answer with a plain definition of its language on all
strings up to a length bound (or compares a table with one rebuilt by code).
"""
import re
import sys
from automata import strings, re_accepts, DFA, NFA, CFG, pda_accepts, run_moore, run_mealy, check as _check, LAMBDA

AB, ABC, ABCD, BIN = "ab", "abc", "abcd", "01"
L = "Λ"
results = []


def check(name, f, g, alphabet, maxlen):
    results.append(_check(name, f, g, alphabet, maxlen))


def same(name, got, expected):
    ok = got == expected
    print(f"{'PASS' if ok else 'FAIL':6} {name}" + ("" if ok else f"\n       got {got}\n  expected {expected}"))
    results.append(ok)


def in_star(pred, w):
    ok = [True] + [False] * len(w)
    for i in range(1, len(w) + 1):
        ok[i] = any(ok[j] and pred(w[j:i]) for j in range(i))
    return ok[len(w)]


def tg(edges, start, finals):
    """Transition graph with string labels -> NFA."""
    d, k = {}, 0
    for (p, label, q) in edges:
        if label in LAMBDA:
            d.setdefault((p, L), set()).add(q)
            continue
        prev = p
        for i, c in enumerate(label):
            nxt = q if i == len(label) - 1 else f"_{k}"
            k += 1
            d.setdefault((prev, c), set()).add(nxt)
            prev = nxt
    return NFA(d, start, finals)


def dfa(rows, start, finals, alphabet):
    return DFA({(q, c): r[i] for q, r in rows.items() for i, c in enumerate(alphabet)}, start, finals)


def blocks(w, letters):
    m = re.fullmatch("".join(f"({c}*)" for c in letters), w)
    return None if not m else [len(g) for g in m.groups()]


def pda(edges):
    """edges: list of (from, read, pop, to, push)."""
    d = {}
    for (p, r, x, q, y) in edges:
        d.setdefault((p, r, x), []).append((q, y))
    return d


def nfa_table(n, alphabet):
    d, order = n.to_dfa(alphabet)
    return [(tuple(sorted(S)), [tuple(sorted(d.delta[(S, c)])) for c in alphabet], bool(S & n.finals)) for S in order]


# ===================== 3.1 PDA =====================
print("== 3.1 PDA ==")
anbn = pda([("q0", L, L, "q1", "$"), ("q1", "a", L, "q1", "A"), ("q1", L, L, "q2", ""),
            ("q2", "b", "A", "q2", ""), ("q2", L, "$", "q3", "")])
check("warm-up a^n b^n", lambda w: pda_accepts(anbn, "q0", {"q3"}, w),
      lambda w: (b := blocks(w, "ab")) is not None and b[0] == b[1], AB, 10)
P = pda([("q0", L, L, "s", "$"), ("s", L, L, "p1", ""), ("s", L, L, "r1", ""), ("s", L, L, "t1", ""),
         ("p1", "a", L, "p1", "A"), ("p1", L, L, "p2", ""), ("p2", "b", "A", "p2", ""), ("p2", L, "$", "p3", ""),
         ("p3", "c", L, "p3", ""), ("p3", L, L, "p4", ""), ("p4", "d", L, "p4", ""),
         ("r1", "a", L, "r1", ""), ("r1", L, L, "r2", ""), ("r2", "b", L, "r2", "B"), ("r2", L, L, "r3", ""),
         ("r3", "c", "B", "r3", ""), ("r3", L, "$", "r4", ""), ("r4", "d", L, "r4", ""),
         ("t1", "a", L, "t1", "A"), ("t1", L, L, "t2", ""), ("t2", "b", L, "t2", ""), ("t2", L, L, "t3", ""),
         ("t3", "c", L, "t3", ""), ("t3", L, L, "t4", ""), ("t4", "d", "A", "t4", ""), ("t4", L, "$", "t5", "")])
fin3 = {"p4", "r4", "t5"}


def abcd_ok(w):
    b = blocks(w, "abcd")
    return b is not None and (b[0] == b[1] or b[1] == b[2] or b[0] == b[3])


check("Final Q3ii: a^i b^j c^k d^l, i=j or j=k or i=l", lambda w: pda_accepts(P, "q0", fin3, w), abcd_ok, ABCD, 7)
same("Final Q3ii traces: abccd yes, aabcd yes, aabccd no",
     [pda_accepts(P, "q0", fin3, w) for w in ("abccd", "aabcd", "aabccd")], [True, True, False])

p1 = pda([("q0", L, L, "q1", "$"), ("q1", "a", L, "q1", "A"), ("q1", L, L, "q2", ""), ("q2", "b", L, "q2", ""),
          ("q2", L, L, "q3", ""), ("q3", "c", "A", "q3", ""), ("q3", L, "$", "q4", "")])
check("P1: a^i b^j c^k, i=k", lambda w: pda_accepts(p1, "q0", {"q4"}, w),
      lambda w: (b := blocks(w, "abc")) is not None and b[0] == b[2], ABC, 8)
p2 = pda([("q0", L, L, "q1", "$"), ("q1", "a", L, "q1", "A"), ("q1", L, L, "q2", ""), ("q2", "b", "A", "q2", ""),
          ("q2", L, "$", "q3", "$"), ("q3", "c", L, "q3", "C"), ("q3", L, L, "q4", ""), ("q4", "d", "C", "q4", ""),
          ("q4", L, "$", "q5", "")])
check("P2: a^n b^n c^m d^m", lambda w: pda_accepts(p2, "q0", {"q5"}, w),
      lambda w: (b := blocks(w, "abcd")) is not None and b[0] == b[1] and b[2] == b[3], ABCD, 8)
p3 = pda([("q0", L, L, "s", "$"), ("s", L, L, "p1", ""), ("s", L, L, "t1", ""),
          ("p1", "a", L, "p1", "A"), ("p1", L, L, "p2", ""), ("p2", "b", "A", "p2", ""), ("p2", L, "$", "p3", ""),
          ("p3", "c", L, "p3", ""),
          ("t1", "a", L, "t1", "A"), ("t1", L, L, "t2", ""), ("t2", "b", L, "t2", ""), ("t2", L, L, "t3", ""),
          ("t3", "c", "A", "t3", ""), ("t3", L, "$", "t4", "")])
check("P3: a^i b^j c^k, i=j or i=k", lambda w: pda_accepts(p3, "q0", {"p3", "t4"}, w),
      lambda w: (b := blocks(w, "abc")) is not None and (b[0] == b[1] or b[0] == b[2]), ABC, 8)

# ===================== 3.2 CFG =====================
print("\n== 3.2 CFGs ==")
g1 = CFG("S -> ABC ; A -> aA | Λ ; B -> bAB | Λ ; C -> bC | Λ")
check("Final Q2ii.1: CFG1 = a*(ba*)*b*", g1.accepts, re_accepts("a*(ba*)*b*"), AB, 8)
check("  ...which is all of (a+b)*", g1.accepts, lambda w: True, AB, 8)
g2 = CFG("S -> bS | aT ; T -> bT | aS | Λ")
check("Final Q2ii.2: odd number of a's", g2.accepts, lambda w: w.count("a") % 2 == 1, AB, 9)
g3 = CFG("S -> XS | Λ ; X -> bX | aT ; T -> bT | aX | Λ")
check("Final Q2ii.3: CFG2*", g3.accepts, lambda w: in_star(lambda u: u.count("a") % 2 == 1, w), AB, 8)
check("  ...= Λ + at least one a", g3.accepts, lambda w: w == "" or "a" in w, AB, 8)
g4 = CFG("S -> S1 | S2 ; S1 -> A1 B1 C1 ; A1 -> aA1 | Λ ; B1 -> bA1B1 | Λ ; C1 -> bC1 | Λ ; "
         "S2 -> bS2 | aT ; T -> bT | aS2 | Λ")
check("Final Q2ii.4: union", g4.accepts, lambda w: g1.accepts(w) or g2.accepts(w), AB, 8)
check("G1: a^n b^m c^m d^n", CFG("S -> aSd | T ; T -> bTc | Λ").accepts,
      lambda w: (b := blocks(w, "abcd")) is not None and b[0] == b[3] and b[1] == b[2], ABCD, 8)
L1 = CFG("S1 -> aS1 | bS1 | b", start="S1")
L2 = CFG("S2 -> aS2b | Λ", start="S2")
check("G2: L1 ends in b", L1.accepts, lambda w: w.endswith("b"), AB, 9)
check("G2: L2 a^n b^n", L2.accepts, lambda w: (b := blocks(w, "ab")) is not None and b[0] == b[1], AB, 9)
check("G2: union", CFG("S -> S1 | S2 ; S1 -> aS1 | bS1 | b ; S2 -> aS2b | Λ").accepts,
      lambda w: L1.accepts(w) or L2.accepts(w), AB, 8)
check("G2: concatenation", CFG("S -> S1 S2 ; S1 -> aS1 | bS1 | b ; S2 -> aS2b | Λ").accepts,
      lambda w: any(L1.accepts(w[:i]) and L2.accepts(w[i:]) for i in range(len(w) + 1)), AB, 8)
check("G2: star of L2", CFG("S -> S2 S | Λ ; S2 -> aS2b | Λ").accepts, lambda w: in_star(L2.accepts, w), AB, 8)
check("G3: DFA -> CFG even number of b's", CFG("S -> aS | bO | Λ ; O -> aO | bS").accepts,
      lambda w: w.count("b") % 2 == 0, AB, 9)
check("Def 13: S -> aSb | Λ is a^n b^n", CFG("S -> aSb | Λ").accepts,
      lambda w: (b := blocks(w, "ab")) is not None and b[0] == b[1], AB, 9)
check("3.13/Def 14: S -> SS | a generates a+", CFG("S -> SS | a").accepts, lambda w: w != "" and "b" not in w, AB, 7)

# ===================== 3.3 DFA =====================
print("\n== 3.3 DFAs ==")
notend = dfa({"S": ["A1", "B1"], "A1": ["A2", "B1"], "A2": ["A3", "B1"], "A3": ["A3", "B1"],
              "B1": ["A1", "B2"], "B2": ["A1", "B3"], "B3": ["A1", "B3"]}, "S", ["S", "A1", "A2", "B1", "B2"], AB)
check("Final Q1iii.2: does not end in aaa or bbb", notend.accepts,
      lambda w: not (w.endswith("aaa") or w.endswith("bbb")), AB, 12)
same("  tests aab yes, baaa no, aaab yes", [notend.accepts(w) for w in ("aab", "baaa", "aaab")], [True, False, True])
noab = dfa({"S": ["A1", "B1"], "A1": ["A2", "B1"], "A2": ["D", "B1"], "B1": ["A1", "B2"], "B2": ["A1", "D"],
            "D": ["D", "D"]}, "S", ["S", "A1", "A2", "B1", "B2"], AB)
check("Mid Q2d.a: no aaa and no bbb anywhere", noab.accepts, lambda w: "aaa" not in w and "bbb" not in w, AB, 12)
re3 = dfa({"q0": ["R", "P"], "P": ["P0", "P1"], "P0": ["X", "P"], "P1": ["P", "X"], "R": ["X", "R1"],
           "R1": ["R", "R"], "X": ["X", "X"]}, "q0", ["P", "R"], BIN)
check("Final Q1iii.1: 1(01+10)*+0(11+10)*", re3.accepts, re_accepts("1(01+10)*+0(11+10)*"), BIN, 12)
same("  tests 1,101,110,011 yes; 00,10 no", [re3.accepts(w) for w in ("1", "101", "110", "011", "00", "10")],
     [True, True, True, True, False, False])
d1 = dfa({"0": ["1", "0"], "1": ["1", "2"], "2": ["3", "0"], "3": ["3", "3"]}, "0", ["3"], AB)
check("D1: contains aba", d1.accepts, lambda w: "aba" in w, AB, 11)
d2 = dfa({"E0": ["O0", "Eb"], "Eb": ["O0", "Eb"], "O0": ["E0", "Ob"], "Ob": ["E0", "Ob"]}, "E0", ["Eb"], AB)
check("D2: even a's AND ends in b", d2.accepts, lambda w: w.count("a") % 2 == 0 and w.endswith("b"), AB, 11)
d3 = dfa({"0": ["0", "1"], "1": ["1", "2"], "2": ["2", "0"]}, "0", ["0"], BIN)
check("D3: number of 1's divisible by 3", d3.accepts, lambda w: w.count("1") % 3 == 0, BIN, 11)
check("Def 7: two states swapping = even length", dfa({"E": ["O", "O"], "O": ["E", "E"]}, "E", ["E"], AB).accepts,
      lambda w: len(w) % 2 == 0, AB, 10)

# ===================== 3.4 TG -> RE =====================
print("\n== 3.4 TG -> RE ==")
tgF = tg([("s", "a", "s"), ("s", "ab", "p"), ("p", "ba", "q"), ("q", L, "f"), ("s", "bb", "r"), ("r", L, "f"),
          ("s", "abb", "f"), ("f", "a", "f"), ("f", "b", "f")], "s", ["f"])
check("Final Q1ii: a*(abba+bb+abb)(a+b)*", tgF.accepts, re_accepts("a*(abba+bb+abb)(a+b)*"), AB, 11)
EE = "(aa+bb+(ab+ba)(aa+bb)*(ab+ba))*"
tgM = tg([("q0", "a", "q1"), ("q1", "a", "q0"), ("q0", "b", "q2"), ("q2", "b", "q0"), ("q1", "b", "q3"),
          ("q3", "b", "q1"), ("q2", "a", "q3"), ("q3", "a", "q2")], "q0", ["q0"])
check("Mid Q2c: EVEN-EVEN", tgM.accepts, re_accepts(EE), AB, 10)
check("  ...is even a's and even b's", re_accepts(EE), lambda w: w.count("a") % 2 == 0 and w.count("b") % 2 == 0, AB, 10)
t1 = tg([("x", "a", "x"), ("x", "b", "y"), ("y", "a", "x"), ("y", "b", "y")], "x", ["y"])
check("T1: FA -> (a+bb*a)*bb*", t1.accepts, re_accepts("(a+bb*a)*bb*"), AB, 11)
check("  ...= ends in b", re_accepts("(a+bb*a)*bb*"), lambda w: w.endswith("b"), AB, 11)
t2 = tg([("s", "ab", "1"), ("1", "ba", "1"), ("1", "b", "f"), ("s", "aa", "f"), ("f", "a", "f")], "s", ["f"])
check("T2: TG -> (ab(ba)*b+aa)a*", t2.accepts, re_accepts("(ab(ba)*b+aa)a*"), AB, 11)

# ===================== 3.5 CNF =====================
print("\n== 3.5 CNF ==")
orig = CFG("S -> ASA | aA | aB ; A -> B | S ; B -> b | Λ")
cnf = CFG("S0 -> AY | SA | AS | XA | XB | a ; S -> AY | SA | AS | XA | XB | a ; "
          "A -> AY | SA | AS | XA | XB | a | b ; Y -> SA ; X -> a ; B -> b", start="S0")
same("Final Q2i: answer is in CNF", cnf.is_cnf(), True)
check("Final Q2i: CNF generates the same words", cnf.accepts, orig.accepts, AB, 8)
step2 = CFG("S0 -> S ; S -> ASA | SA | AS | aA | aB | a ; A -> B | S ; B -> b", start="S0")
check("Final Q2i: after step 2 (Λ removed), same words", step2.accepts, orig.accepts, AB, 8)
step3 = CFG("S0 -> ASA | SA | AS | aA | aB | a ; S -> ASA | SA | AS | aA | aB | a ; "
            "A -> ASA | SA | AS | aA | aB | a | b ; B -> b", start="S0")
check("Final Q2i: after step 3 (units removed), same words", step3.accepts, orig.accepts, AB, 8)
c1o = CFG("S -> AB | aB ; A -> aAb | Λ ; B -> bB | b")
c1 = CFG("S0 -> AB | XB | YB | b ; A -> XZ | XY ; Z -> AY ; B -> YB | b ; X -> a ; Y -> b", start="S0")
same("C1: answer is in CNF", c1.is_cnf(), True)
check("C1: same words as S -> AB | aB ; A -> aAb | Λ ; B -> bB | b", c1.accepts, c1o.accepts, AB, 9)
c2o = CFG("S -> ABa ; A -> aab ; B -> Ac")
c2 = CFG("S -> AR ; R -> BX ; A -> XT ; T -> XY ; B -> AZ ; X -> a ; Y -> b ; Z -> c")
same("C2: answer is in CNF", c2.is_cnf(), True)
check("C2: same words as S -> ABa ; A -> aab ; B -> Ac", c2.accepts, c2o.accepts, ABC, 8)
same("C2: the only word is aabaabca", [w for w in strings(ABC, 8) if c2.accepts(w)], ["aabaabca"])
dc = CFG("S -> AB | AX ; X -> SB ; A -> a ; B -> b")
same("Def 2: CNF example is in CNF", dc.is_cnf(), True)
check("Def 2: CNF example generates a^n b^n (n>=1)", dc.accepts,
      lambda w: (b := blocks(w, "ab")) is not None and b[0] == b[1] >= 1, AB, 10)

# ===================== 3.6 Kleene =====================
print("\n== 3.6 Kleene constructions ==")
fa = dfa({"x1": ["x2", "x4"], "x2": ["x2", "x3"], "x3": ["x4", "x4"], "x4": ["x4", "x4"]}, "x1", ["x1", "x2", "x3"], AB)
check("Final Q1i: FA language Λ + aa* + aa*b", fa.accepts, re_accepts("Λ+aa*+aa*b"), AB, 10)
star = dfa({"z1": ["z2", "z3"], "z2": ["z2", "z4"], "z3": ["z3", "z3"], "z4": ["z5", "z3"], "z5": ["z5", "z4"]},
           "z1", ["z1", "z2", "z4", "z5"], AB)
check("Final Q1i: star table accepts L*", star.accepts, lambda w: in_star(fa.accepts, w), AB, 11)
check("  ...= (a+ab)* = Λ or starts with a and no bb", star.accepts,
      lambda w: w == "" or (w[0] == "a" and "bb" not in w), AB, 11)
same("  tests aab yes, abb no", [star.accepts("aab"), star.accepts("abb")], [True, False])
endb = dfa({"x1": ["x1", "x2"], "x2": ["x1", "x2"]}, "x1", ["x2"], AB)
k1 = dfa({"z1": ["z2", "z3"], "z2": ["z2", "z3"], "z3": ["z2", "z3"]}, "z1", ["z1", "z3"], AB)
check("K1: star of 'ends in b' (with the separate start)", k1.accepts, lambda w: in_star(endb.accepts, w), AB, 11)
check("  ...= Λ or ends in b", k1.accepts, lambda w: w == "" or w.endswith("b"), AB, 11)
wrong = dfa({"z1": ["z1", "z3"], "z3": ["z1", "z3"]}, "z1", ["z1", "z3"], AB)
same("K1 trap: without the split, 'a' is wrongly accepted", wrong.accepts("a") and not in_star(endb.accepts, "a"), True)
k2 = dfa({"z1": ["z2", "z3"], "z2": ["z2", "z4"], "z3": ["z3", "z5"], "z4": ["z4", "z2"], "z5": ["z5", "z3"]},
         "z1", ["z1", "z2", "z4", "z5"], AB)
check("K2: union starts with a OR even b's", k2.accepts,
      lambda w: w.startswith("a") or w.count("b") % 2 == 0, AB, 11)

# ===================== 3.7 Moore / Mealy =====================
print("\n== 3.7 Moore and Mealy ==")


def circuit(newA, out):
    t = {}
    for A in (0, 1):
        for B in (0, 1):
            for x in (0, 1):
                nA, nB = newA(x, A, B), A
                t[(f"q{2*A+B}", str(x))] = (f"q{2*nA+nB}", str(out(x, A, B)))
    return t


fq = circuit(lambda x, A, B: x ^ (A & B), lambda x, A, B: 1 - (x & B))
same("Final Q1iv: Mealy table from the equations", fq,
     {("q0", "0"): ("q0", "1"), ("q0", "1"): ("q2", "1"), ("q1", "0"): ("q0", "1"), ("q1", "1"): ("q2", "0"),
      ("q2", "0"): ("q1", "1"), ("q2", "1"): ("q3", "1"), ("q3", "0"): ("q3", "1"), ("q3", "1"): ("q1", "0")})
m1 = circuit(lambda x, A, B: x ^ B, lambda x, A, B: x & A)
same("M1: Mealy table from the equations", m1,
     {("q0", "0"): ("q0", "0"), ("q0", "1"): ("q2", "0"), ("q1", "0"): ("q2", "0"), ("q1", "1"): ("q0", "0"),
      ("q2", "0"): ("q1", "0"), ("q2", "1"): ("q3", "1"), ("q3", "0"): ("q3", "0"), ("q3", "1"): ("q1", "1")})
moore_d = {("q0", "a"): "q1", ("q0", "b"): "q0", ("q1", "a"): "q1", ("q1", "b"): "q0"}
moore_o = {"q0": "0", "q1": "1"}
m2 = {("q0", "a"): ("q1", "1"), ("q0", "b"): ("q0", "0"), ("q1", "a"): ("q1", "1"), ("q1", "b"): ("q0", "0")}
check("M2 / Def 6: Moore -> Mealy gives the same output (Moore minus first letter)",
      lambda w: run_moore(moore_d, moore_o, "q0", w)[1:] == run_mealy(m2, "q0", w), lambda w: True, AB, 9)
check("Def 6: the Moore machine prints 1 after each a",
      lambda w: run_moore(moore_d, moore_o, "q0", w)[1:] == "".join("1" if c == "a" else "0" for c in w),
      lambda w: True, AB, 9)
mealy3 = {("A", "a"): ("A", "0"), ("A", "b"): ("B", "1"), ("B", "a"): ("A", "1"), ("B", "b"): ("B", "0")}
m3d = {("A0", "a"): "A0", ("A0", "b"): "B1", ("A1", "a"): "A0", ("A1", "b"): "B1",
       ("B0", "a"): "A1", ("B0", "b"): "B0", ("B1", "a"): "A1", ("B1", "b"): "B0"}
m3o = {"A0": "0", "A1": "1", "B0": "0", "B1": "1"}
check("M3: Mealy -> Moore gives the same output", lambda w: run_moore(m3d, m3o, "A0", w)[1:] == run_mealy(mealy3, "A", w),
      lambda w: True, AB, 9)
comp = {("q0", "0"): ("q0", "1"), ("q0", "1"): ("q0", "0")}
same("Def 5: 1's complement Mealy turns 1101 into 0010", run_mealy(comp, "q0", "1101"), "0010")

# ===================== 3.9 NFA -> DFA =====================
print("\n== 3.9 NFA -> DFA ==")
mid = NFA({(1, "1"): {1}, (1, "0"): {2, 3}, (2, "0"): {2}, (2, "1"): {4}, (4, "0"): {4}, (4, L): {3},
           (3, "0"): {5}, (3, "1"): {5}}, 1, {4, 5})
same("Mid Q2b: subset table", nfa_table(mid, BIN), [
    ((1,), [(2, 3), (1,)], False), ((2, 3), [(2, 5), (3, 4, 5)], False), ((2, 5), [(2,), (3, 4)], True),
    ((3, 4, 5), [(3, 4, 5), (5,)], True), ((2,), [(2,), (3, 4)], False), ((3, 4), [(3, 4, 5), (5,)], True),
    ((5,), [(), ()], True), ((), [(), ()], False)])
n1 = NFA({(1, "0"): {1, 2}, (1, "1"): {1}, (2, "1"): {3}}, 1, {3})
same("N1: subset table", nfa_table(n1, BIN),
     [((1,), [(1, 2), (1,)], False), ((1, 2), [(1, 2), (1, 3)], False), ((1, 3), [(1, 2), (1,)], True)])
check("N1: ends in 01", n1.accepts, lambda w: w.endswith("01"), BIN, 11)
n2 = NFA({("q0", "b"): {"q0"}, ("q0", "a"): {"q1"}, ("q1", L): {"q2"}, ("q2", "b"): {"q2"}, ("q2", "a"): {"q3"}},
         "q0", {"q3"})
same("N2: subset table", nfa_table(n2, AB), [
    (("q0",), [("q1", "q2"), ("q0",)], False), (("q1", "q2"), [("q3",), ("q2",)], False),
    (("q3",), [(), ()], True), (("q2",), [("q3",), ("q2",)], False), ((), [(), ()], False)])
check("N2: language b*ab*a", n2.accepts, re_accepts("b*ab*a"), AB, 10)

# ===================== 3.10 / 3.11 REs, S*, recursive =====================
print("\n== 3.10-3.11 REs, S*, recursive definitions ==")
check("Mid Q2a.1: no bb over a,b,c", re_accepts("(a+c+ba+bc)*(Λ+b)"), lambda w: "bb" not in w, ABC, 7)
check("Mid Q2a.2: starts aa/bb, no double letter at the end",
      re_accepts("aa(b+c)+bb(a+c)+(aa+bb)(a+b+c)*(ab+ac+ba+bc+ca+cb)"),
      lambda w: w[:2] in ("aa", "bb") and w[-2:] not in ("aa", "bb", "cc"), ABC, 7)
check("Mid Q2a.3: even b's", re_accepts("a*(ba*ba*)*"), lambda w: w.count("b") % 2 == 0, AB, 10)
table = [("contains aa", "(a+b)*aa(a+b)*", lambda w: "aa" in w),
         ("no aa", "(b+ab)*(Λ+a)", lambda w: "aa" not in w),
         ("same first and last letter", "a+b+a(a+b)*a+b(a+b)*b", lambda w: w != "" and w[0] == w[-1]),
         ("even length", "((a+b)(a+b))*", lambda w: len(w) % 2 == 0),
         ("exactly one a", "b*ab*", lambda w: w.count("a") == 1),
         ("even b's", "a*(ba*ba*)*", lambda w: w.count("b") % 2 == 0),
         ("odd a's", "b*ab*(ab*ab*)*", lambda w: w.count("a") % 2 == 1),
         ("second-to-last is a", "(a+b)*a(a+b)", lambda w: len(w) >= 2 and w[-2] == "a"),
         ("no ab", "b*a*", lambda w: "ab" not in w),
         ("EVEN-EVEN", EE, lambda w: w.count("a") % 2 == 0 and w.count("b") % 2 == 0)]
for name, rx, pred in table:
    check(f"RE table: {name}: {rx}", re_accepts(rx), pred, AB, 10)
check("R1: exactly two a's", re_accepts("b*ab*ab*"), lambda w: w.count("a") == 2, AB, 10)
check("R2: every b followed by a", re_accepts("(a+ba)*"),
      lambda w: all(i + 1 < len(w) and w[i + 1] == "a" for i, c in enumerate(w) if c == "b"), AB, 10)
check("R3: starts with c, ends with a", re_accepts("c(a+b+c)*a"),
      lambda w: len(w) >= 2 and w[0] == "c" and w[-1] == "a", ABC, 7)
check("Mid Q1a: {aa,ab}* = even length, a in odd positions", lambda w: in_star(lambda u: u in ("aa", "ab"), w),
      lambda w: len(w) % 2 == 0 and all(w[i] == "a" for i in range(0, len(w), 2)), AB, 10)


def rec(base, step, n):
    """Words of a recursive definition with length <= n."""
    words, frontier = set(base), set(base)
    while frontier:
        frontier = {v for w in frontier for v in step(w) if len(v) <= n} - words
        words |= frontier
    return words


ev = rec({""}, lambda w: {w + x for x in ("aa", "ab", "ba", "bb")}, 10)
same("Mid Q1b: recursive even-length def gives all even-length words",
     ev, {w for w in strings(AB, 10) if len(w) % 2 == 0})
sb = rec({"b"}, lambda w: {w + "a", w + "b"}, 10)
same("S2: recursive def gives all words starting with b", sb, {w for w in strings(AB, 10) if w.startswith("b")})
check("S1: {a,bb}* = every run of b's has even length", lambda w: in_star(lambda u: u in ("a", "bb"), w),
      lambda w: all(len(r) % 2 == 0 for r in re.findall("b+", w)), AB, 10)
same("S3: pumped word a^(N+k) b a^N is not of the form a^n b a^n (N=5, k=1..5)",
     all(not re.fullmatch(f"a{{{n}}}ba{{{n}}}", "a" * (5 + k) + "b" + "a" * 5) for k in range(1, 6)
         for n in range(12)), True)

# ===================== 8. Easy / Medium / Hard ladder =====================
print("\n== 8. Easy / Medium / Hard ladder ==")
e1 = pda([("q0", L, L, "q1", "$"), ("q1", "a", L, "q1", "A"), ("q1", "c", L, "q2", ""), ("q2", "b", "A", "q2", ""),
          ("q2", L, "$", "q3", "")])
check("8.1 Easy PDA a^n c b^n", lambda w: pda_accepts(e1, "q0", {"q3"}, w),
      lambda w: (m := re.fullmatch("(a*)c(b*)", w)) is not None and len(m.group(1)) == len(m.group(2)), ABC, 9)
m1p = pda([("q0", L, L, "q1", "$"), ("q1", "a", L, "q1", "A"), ("q1", "b", L, "q1", "B"), ("q1", "c", L, "q2", ""),
           ("q2", "a", "A", "q2", ""), ("q2", "b", "B", "q2", ""), ("q2", L, "$", "q3", "")])
check("8.1 Medium PDA w c w^R", lambda w: pda_accepts(m1p, "q0", {"q3"}, w),
      lambda w: w.count("c") == 1 and (lambda u, v: v == u[::-1])(*w.split("c")), ABC, 9)
h1 = pda([("q0", L, L, "q1", "$"), ("q1", "a", L, "q1", "A"), ("q1", L, L, "q2", ""), ("q2", "b", "A", "q2", ""),
          ("q2", L, "A", "q3", "A"), ("q2", "b", "$", "q4", "$"), ("q4", "b", L, "q4", "")])
check("8.1 Hard PDA a^i b^j, i != j", lambda w: pda_accepts(h1, "q0", {"q3", "q4"}, w),
      lambda w: (b := blocks(w, "ab")) is not None and b[0] != b[1], AB, 10)
check("8.2 Easy CFG starts with a", CFG("S -> aX ; X -> aX | bX | Λ").accepts, lambda w: w.startswith("a"), AB, 9)
check("8.2 Medium CFG a^n b^m, m > n", CFG("S -> aSb | B ; B -> bB | b").accepts,
      lambda w: (b := blocks(w, "ab")) is not None and b[1] > b[0], AB, 10)
check("8.2 Hard CFG a^i b^j, i != j", CFG("S -> aSb | A | B ; A -> aA | a ; B -> bB | b").accepts,
      lambda w: (b := blocks(w, "ab")) is not None and b[0] != b[1], AB, 10)
check("8.3 Easy DFA ends in a", dfa({"0": ["1", "0"], "1": ["1", "0"]}, "0", ["1"], AB).accepts,
      lambda w: w.endswith("a"), AB, 10)
check("8.3 Medium DFA every a followed by b", dfa({"S": ["A", "S"], "A": ["D", "S"], "D": ["D", "D"]}, "S", ["S"], AB).accepts,
      lambda w: all(i + 1 < len(w) and w[i + 1] == "b" for i, c in enumerate(w) if c == "a"), AB, 10)
h3 = dfa({"N0": ["A0", "N0"], "A0": ["A1", "N0"], "A1": ["D", "N1"], "N1": ["A1", "N1"], "D": ["D", "D"]},
         "N0", ["A1", "N1"], AB)
check("8.3 Hard DFA exactly one aa (overlaps count)", h3.accepts,
      lambda w: sum(w[i:i + 2] == "aa" for i in range(len(w) - 1)) == 1, AB, 12)
same("  tests aa, aab in; aaa, aabaa, abab out", [h3.accepts(w) for w in ("aa", "aab", "aaa", "aabaa", "abab")],
     [True, True, False, False, False])
check("8.4 Easy TG -> aa*b", tg([("s", "a", "1"), ("1", "a", "1"), ("1", "b", "f")], "s", ["f"]).accepts,
      re_accepts("aa*b"), AB, 10)
check("8.4 Medium FA -> (b+aa*b)*aa*",
      tg([("x", "a", "y"), ("x", "b", "x"), ("y", "a", "y"), ("y", "b", "x")], "x", ["y"]).accepts,
      re_accepts("(b+aa*b)*aa*"), AB, 11)
check("  ...= ends in a", re_accepts("(b+aa*b)*aa*"), lambda w: w.endswith("a"), AB, 11)
check("8.4 Hard TG -> (aa*b)*(Λ+aa*)",
      tg([("q", "a", "r"), ("r", "a", "r"), ("r", "b", "q")], "q", ["q", "r"]).accepts,
      re_accepts("(aa*b)*(Λ+aa*)"), AB, 11)
e5 = CFG("S -> XS | a ; X -> a")
same("8.5 Easy answer is CNF", e5.is_cnf(), True)
check("8.5 Easy same words as S -> aS | a", e5.accepts, CFG("S -> aS | a").accepts, AB, 9)
m5 = CFG("S -> AB | XA | a ; A -> XA | a ; B -> YB | b ; X -> a ; Y -> b")
same("8.5 Medium answer is CNF", m5.is_cnf(), True)
check("8.5 Medium same words", m5.accepts, CFG("S -> AB ; A -> aA | a ; B -> bB | Λ").accepts, AB, 9)
h5 = CFG("S0 -> XZ | XY | Λ ; S -> XZ | XY ; Z -> SY ; X -> a ; Y -> b", start="S0")
h5_rules_ok = all((len(a) == 1 and not h5.is_nt(a[0])) or (len(a) == 2 and all(h5.is_nt(x) for x in a))
                  or (A == "S0" and a == ()) for A, alts in h5.rules.items() for a in alts)
same("8.5 Hard answer is CNF (S0 -> Λ allowed, S0 not on any right side)",
     h5_rules_ok and all("S0" not in a for alts in h5.rules.values() for a in alts), True)
check("8.5 Hard same words as S -> aSb | Λ", h5.accepts, CFG("S -> aSb | Λ").accepts, AB, 10)
check("8.6 Easy union ends in a OR ends in b",
      dfa({"z1": ["z2", "z3"], "z2": ["z2", "z3"], "z3": ["z2", "z3"]}, "z1", ["z2", "z3"], AB).accepts,
      lambda w: w != "", AB, 10)
check("8.6 Medium concatenation (ends in a)(starts with b) = contains ab",
      dfa({"z1": ["z2", "z1"], "z2": ["z2", "z3"], "z3": ["z4", "z3"], "z4": ["z4", "z3"]}, "z1", ["z3", "z4"], AB).accepts,
      lambda w: any(w[:i].endswith("a") and w[i:].startswith("b") for i in range(len(w) + 1)), AB, 10)
odd = dfa({"x1": ["x2", "x2"], "x2": ["x1", "x1"]}, "x1", ["x2"], AB)
check("8.6 Hard star of odd length = all strings",
      dfa({"z1": ["z2", "z2"], "z2": ["z2", "z2"]}, "z1", ["z1", "z2"], AB).accepts,
      lambda w: in_star(odd.accepts, w), AB, 10)
mo_d = {("q0", "a"): "q0", ("q0", "b"): "q1", ("q1", "a"): "q0", ("q1", "b"): "q1"}
mo_o = {"q0": "1", "q1": "0"}
me7 = {("q0", "a"): ("q0", "1"), ("q0", "b"): ("q1", "0"), ("q1", "a"): ("q0", "1"), ("q1", "b"): ("q1", "0")}
check("8.7 Easy Moore -> Mealy", lambda w: run_moore(mo_d, mo_o, "q0", w)[1:] == run_mealy(me7, "q0", w),
      lambda w: True, AB, 9)
mm7 = {("A", "0"): ("A", "0"), ("A", "1"): ("B", "1"), ("B", "0"): ("A", "1"), ("B", "1"): ("B", "1")}
md7 = {("A0", "0"): "A0", ("A0", "1"): "B", ("A1", "0"): "A0", ("A1", "1"): "B", ("B", "0"): "A1", ("B", "1"): "B"}
mo7 = {"A0": "0", "A1": "1", "B": "1"}
check("8.7 Medium Mealy -> Moore", lambda w: run_moore(md7, mo7, "A0", w)[1:] == run_mealy(mm7, "A", w),
      lambda w: True, BIN, 9)
h7 = {}
for A in (0, 1):
    for B in (0, 1):
        for x in (0, 1):
            nA = x | B
            h7[(f"q{2*A+B}", str(x))] = (f"q{2*nA+A}", str(nA & B))
same("8.7 Hard circuit table (output uses new A)", h7,
     {("q0", "0"): ("q0", "0"), ("q0", "1"): ("q2", "0"), ("q1", "0"): ("q2", "1"), ("q1", "1"): ("q2", "1"),
      ("q2", "0"): ("q1", "0"), ("q2", "1"): ("q3", "0"), ("q3", "0"): ("q3", "1"), ("q3", "1"): ("q3", "1")})
e8 = NFA({(1, "a"): {1}, (1, "b"): {1, 2}, (2, "b"): {3}, (3, "a"): {3}, (3, "b"): {3}}, 1, {3})
same("8.8 Easy subset table", nfa_table(e8, AB), [((1,), [(1,), (1, 2)], False), ((1, 2), [(1,), (1, 2, 3)], False),
     ((1, 2, 3), [(1, 3), (1, 2, 3)], True), ((1, 3), [(1, 3), (1, 2, 3)], True)])
m8 = NFA({("q0", "a"): {"q0"}, ("q0", L): {"q1"}, ("q1", "b"): {"q1", "q2"}}, "q0", {"q2"})
same("8.8 Medium subset table", nfa_table(m8, AB), [(("q0", "q1"), [("q0", "q1"), ("q1", "q2")], False),
     (("q1", "q2"), [(), ("q1", "q2")], True), ((), [(), ()], False)])
check("8.8 Medium language a*b+", m8.accepts, re_accepts("a*bb*"), AB, 10)
h8 = NFA({("q0", L): {"q1"}, ("q1", L): {"q2"}, ("q1", "a"): {"q0"}, ("q2", "b"): {"q1"}}, "q0", {"q2"})
same("8.8 Hard subset table", nfa_table(h8, AB), [(("q0", "q1", "q2"), [("q0", "q1", "q2"), ("q1", "q2")], True),
     (("q1", "q2"), [("q0", "q1", "q2"), ("q1", "q2")], True)])
check("8.8 Hard: accepts every string", h8.accepts, lambda w: True, AB, 10)
check("8.9 Easy starts with b", re_accepts("b(a+b)*"), lambda w: w.startswith("b"), AB, 10)
check("8.9 Medium at least one a and one b", re_accepts("(a+b)*(ab+ba)(a+b)*"), lambda w: "a" in w and "b" in w, AB, 10)
check("8.9 Hard does not end in ab", re_accepts("Λ+a+b+(a+b)*(aa+ba+bb)"), lambda w: not w.endswith("ab"), AB, 10)
check("  ...dropping Λ+a+b loses exactly the words Λ, a, b",
      lambda w: re_accepts("(a+b)*(aa+ba+bb)")(w) or w in ("", "a", "b"), lambda w: not w.endswith("ab"), AB, 10)

print(f"\n{sum(results)}/{len(results)} checks passed")
sys.exit(0 if all(results) else 1)
