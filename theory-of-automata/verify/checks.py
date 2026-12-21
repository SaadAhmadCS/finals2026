"""Brute-force checks for every construction in the Theory of Automata notes.
Run from this folder:  python3 checks.py
"""
from automata import *

AB, AB3, BIN = "ab", "abc", "01"


def in_star(S, w):
    """Is w a concatenation of zero or more words from the finite set S (or a predicate)?"""
    ok = [True] + [False] * len(w)
    for i in range(1, len(w) + 1):
        ok[i] = any(ok[j] and (w[j:i] in S if isinstance(S, (set, frozenset)) else S(w[j:i]))
                    for j in range(i) )
    return ok[len(w)]


def tg(edges, start, finals):
    """Transition graph with string labels -> NFA (each multi-letter edge becomes a chain)."""
    d, k = {}, 0
    for (p, label, q) in edges:
        if label in LAMBDA:
            d.setdefault((p, "Λ"), set()).add(q)
            continue
        prev = p
        for i, c in enumerate(label):
            nxt = q if i == len(label) - 1 else f"_{k}"
            k += 1
            d.setdefault((prev, c), set()).add(nxt)
            prev = nxt
    return NFA(d, start, finals)


def dfa(rows, start, finals, alphabet):
    """rows: {state: [next on alphabet[0], next on alphabet[1], ...]}"""
    return DFA({(q, c): r[i] for q, r in rows.items() for i, c in enumerate(alphabet)}, start, finals)


print("== 1. Languages, S*, recursive definitions, REs ==")
check("Mid Q1a: S={aa,ab}, S* = even length with 'a' in every odd position",
      lambda w: in_star({"aa", "ab"}, w),
      lambda w: len(w) % 2 == 0 and all(w[i] == "a" for i in range(0, len(w), 2)), AB, 10)
check("Mid Q1a: RE for S* is (aa+ab)* = (a(a+b))*", re_accepts("(aa+ab)*"), re_accepts("(a(a+b))*"), AB, 10)
check("Recursive EVEN-LENGTH (Λ; w -> waa,wab,wba,wbb) = (aa+ab+ba+bb)*",
      re_accepts("(aa+ab+ba+bb)*"), lambda w: len(w) % 2 == 0, AB, 10)
check("Mid Q2a.1: over a,b,c no bb: (a+c+ba+bc)*(Λ+b)",
      re_accepts("(a+c+ba+bc)*(Λ+b)"), lambda w: "bb" not in w, AB3, 7)
dbl = ("aa", "bb", "cc")
check("Mid Q2a.2: starts aa or bb, not ending in a double letter",
      re_accepts("aa(b+c)+bb(a+c)+(aa+bb)(a+b+c)*(ab+ac+ba+bc+ca+cb)"),
      lambda w: w[:2] in ("aa", "bb") and w[-2:] not in dbl, AB3, 7)
check("Mid Q2a.3: even number of b's: a*(ba*ba*)*",
      re_accepts("a*(ba*ba*)*"), lambda w: w.count("b") % 2 == 0, AB, 10)
check("  ...same language as (a+ba*b)*", re_accepts("(a+ba*b)*"), lambda w: w.count("b") % 2 == 0, AB, 10)
check("Contains aa: (a+b)*aa(a+b)*", re_accepts("(a+b)*aa(a+b)*"), lambda w: "aa" in w, AB, 10)
check("No aa: (b+ab)*(Λ+a)", re_accepts("(b+ab)*(Λ+a)"), lambda w: "aa" not in w, AB, 10)
check("Begin and end with the same letter: a(a+b)*a+b(a+b)*b+a+b",
      re_accepts("a(a+b)*a+b(a+b)*b+a+b"), lambda w: len(w) > 0 and w[0] == w[-1], AB, 10)
check("Both a and b present: (a+b)*(ab+ba)(a+b)*",
      re_accepts("(a+b)*(ab+ba)(a+b)*"), lambda w: "a" in w and "b" in w, AB, 10)
check("Odd length: (a+b)((a+b)(a+b))*", re_accepts("(a+b)((a+b)(a+b))*"), lambda w: len(w) % 2 == 1, AB, 10)
check("Second letter b: (a+b)b(a+b)*", re_accepts("(a+b)b(a+b)*"), lambda w: len(w) >= 2 and w[1] == "b", AB, 9)
check("Next-to-last letter a: (a+b)*a(a+b)", re_accepts("(a+b)*a(a+b)"), lambda w: len(w) >= 2 and w[-2] == "a", AB, 9)
check("Do not end in ba: Λ+a+b+(a+b)*(aa+ab+bb)", re_accepts("Λ+a+b+(a+b)*(aa+ab+bb)"), lambda w: not w.endswith("ba"), AB, 9)
check("Exactly one a: b*ab*", re_accepts("b*ab*"), lambda w: w.count("a") == 1, AB, 9)
check("At most one a: b*(Λ+a)b*", re_accepts("b*(Λ+a)b*"), lambda w: w.count("a") <= 1, AB, 9)
check("Number of a's divisible by 3: (b*ab*ab*ab*)*b* ", re_accepts("(b*ab*ab*ab*)*b*"), lambda w: w.count("a") % 3 == 0, AB, 10)
EVENEVEN = "(aa+bb+(ab+ba)(aa+bb)*(ab+ba))*"
check("EVEN-EVEN RE", re_accepts(EVENEVEN), lambda w: w.count("a") % 2 == 0 and w.count("b") % 2 == 0, AB, 10)
check("Identity (a*b)*a* = a*(ba*)* = (a+b)*", re_accepts("(a*b)*a*"), re_accepts("a*(ba*)*"), AB, 9)
check("Identity (R*S)*R* = R*(SR*)* with R=a+bb, S=ba*",
      re_accepts("((a+bb)*(ba*))*(a+bb)*"), re_accepts("(a+bb)*((ba*)(a+bb)*)*"), AB, 9)
check("Ch2: S={a,ab,ba}: S* != 'no bbb'  (ex: abba is not in S*)",
      lambda w: in_star({"a", "ab", "ba"}, w), re_accepts("(a+ab+ba)*"), AB, 9)

print("\n== 2. DFAs ==")
noaaabbb = dfa({"S": ["A1", "B1"], "A1": ["A2", "B1"], "A2": ["D", "B1"], "B1": ["A1", "B2"],
                "B2": ["A1", "D"], "D": ["D", "D"]}, "S", ["S", "A1", "A2", "B1", "B2"], AB)
check("Mid Q2d.a / Final: DFA, no aaa and no bbb as substring", noaaabbb.accepts,
      lambda w: "aaa" not in w and "bbb" not in w, AB, 12)
notend = dfa({"S": ["A1", "B1"], "A1": ["A2", "B1"], "A2": ["A3", "B1"], "A3": ["A3", "B1"],
              "B1": ["A1", "B2"], "B2": ["A1", "B3"], "B3": ["A1", "B3"]},
             "S", ["S", "A1", "A2", "B1", "B2"], AB)
check("Final Q1iii.2: DFA, does not END in aaa or bbb", notend.accepts,
      lambda w: not (w.endswith("aaa") or w.endswith("bbb")), AB, 12)
check("  ...= complement of (a+b)*(aaa+bbb)", notend.accepts,
      lambda w: not re_accepts("(a+b)*(aaa+bbb)")(w), AB, 12)
f1 = dfa({"q0": ["R", "P"], "P": ["P0", "P1"], "P0": ["X", "P"], "P1": ["P", "X"],
          "R": ["X", "R1"], "R1": ["R", "R"], "X": ["X", "X"]}, "q0", ["P", "R"], BIN)
check("Final Q1iii.1: DFA for 1(01+10)*+0(11+10)*", f1.accepts, re_accepts("1(01+10)*+0(11+10)*"), BIN, 12)
# even 0s OR exactly two 1s: product construction
rows, fin = {}, []
for par in "EO":
    for k in "0123":
        q = par + k
        rows[q] = [("O" if par == "E" else "E") + k, par + str(min(int(k) + 1, 3))]
        if par == "E" or k == "2":
            fin.append(q)
eo = dfa(rows, "E0", fin, BIN)
check("Mid Q2d.b: even number of 0s OR exactly two 1s (8-state product DFA)", eo.accepts,
      lambda w: w.count("0") % 2 == 0 or w.count("1") == 2, BIN, 12)
print("        minimized classes:", minimize(eo, BIN))
ee = dfa({"q0": ["q1", "q2"], "q1": ["q0", "q3"], "q2": ["q3", "q0"], "q3": ["q2", "q1"]}, "q0", ["q0"], AB)
check("EVEN-EVEN DFA", ee.accepts, lambda w: w.count("a") % 2 == 0 and w.count("b") % 2 == 0, AB, 10)
check("Even number of ab substrings", dfa({"E": ["Ea", "E"], "Ea": ["Ea", "O"], "O": ["Oa", "O"], "Oa": ["Oa", "E"]},
                                          "E", ["E", "Ea"], AB).accepts,
      lambda w: sum(w[i:i+2] == "ab" for i in range(len(w))) % 2 == 0, AB, 11)
check("Begin or end with a double letter",
      dfa({"s": ["a", "b"], "a": ["Y", "mb"], "b": ["ma", "Y"], "Y": ["Y", "Y"],
           "ma": ["maa", "mb"], "mb": ["ma", "mbb"], "maa": ["maa", "mb"], "mbb": ["ma", "mbb"]},
          "s", ["Y", "maa", "mbb"], AB).accepts,
      lambda w: len(w) >= 2 and (w[0] == w[1] or w[-1] == w[-2]), AB, 10)
check("Ch5 #15: even length that is not divisible by 6",
      dfa({str(i): [str((i + 1) % 6)] * 2 for i in range(6)}, "0", ["2", "4"], AB).accepts,
      lambda w: len(w) % 2 == 0 and len(w) % 6 != 0, AB, 13)
contains_aa = dfa({"s": ["a", "s"], "a": ["F", "s"], "F": ["F", "F"]}, "s", ["F"], AB)
check("Contains aa", contains_aa.accepts, lambda w: "aa" in w, AB, 10)
comp = DFA(contains_aa.delta, "s", ["s", "a"])
check("Complement (swap finals): no aa", comp.accepts, lambda w: "aa" not in w, AB, 10)

print("\n== 3. Kleene: TG -> RE, star of an FA, union/concat ==")
fin_fa = dfa({"x1": ["x2", "x4"], "x2": ["x2", "x3"], "x3": ["x4", "x4"], "x4": ["x4", "x4"]},
             "x1", ["x1", "x2", "x3"], AB)
check("Final Q1i: language of the FA is Λ + aa* + aa*b", fin_fa.accepts, re_accepts("Λ+aa*+aa*b"), AB, 10)
star = dfa({"z1": ["z2", "z3"], "z2": ["z2", "z4"], "z3": ["z3", "z3"], "z4": ["z5", "z3"], "z5": ["z5", "z4"]},
           "z1", ["z1", "z2", "z4", "z5"], AB)
check("Final Q1i: closure-algorithm DFA accepts L*", star.accepts, lambda w: in_star(fin_fa.accepts, w), AB, 11)
check("  ...and L* = (a+ab)*", star.accepts, re_accepts("(a+ab)*"), AB, 11)
print("        minimized classes:", minimize(star, AB))
tgF = tg([("s", "a", "s"), ("s", "ab", "p"), ("p", "ba", "q"), ("q", "Λ", "f"), ("s", "bb", "r"),
          ("r", "Λ", "f"), ("s", "abb", "f"), ("f", "a", "f"), ("f", "b", "f")], "s", ["f"])
check("Final Q1ii: TG -> RE  a*(abba+bb+abb)(a+b)*", tgF.accepts, re_accepts("a*(abba+bb+abb)(a+b)*"), AB, 11)
tgM = tg([("q0", "a", "q1"), ("q1", "a", "q0"), ("q0", "b", "q2"), ("q2", "b", "q0"),
          ("q1", "b", "q3"), ("q3", "b", "q1"), ("q2", "a", "q3"), ("q3", "a", "q2")], "q0", ["q0"])
check("Mid Q2c: TG (EVEN-EVEN machine) -> RE", tgM.accepts, re_accepts(EVENEVEN), AB, 10)
gtg = tg([("s", "Λ", "1"), ("1", "aa", "1"), ("1", "bb", "1"), ("1", "ab", "2"), ("1", "ba", "2"),
          ("2", "aa", "2"), ("2", "bb", "2"), ("2", "ab", "1"), ("2", "ba", "1"), ("1", "Λ", "f")], "s", ["f"])
check("State elimination worked example (EVEN-EVEN via GTG)", gtg.accepts, re_accepts(EVENEVEN), AB, 10)
# union of two FAs by product (Kleene part 3): ends in a  OR  even length
u = dfa({"Ee": ["Oa", "Ob"], "Oa": ["Ea", "Eb"], "Ob": ["Ea", "Eb"], "Ea": ["Oa", "Ob"], "Eb": ["Oa", "Ob"]},
        "Ee", ["Ee", "Ea", "Eb", "Oa"], AB)
u = dfa({"z1": ["z2", "z3"], "z2": ["z4", "z1"], "z3": ["z4", "z1"], "z4": ["z2", "z3"]}, "z1", ["z1", "z2", "z4"], AB)
check("Union FA1(ends in a) + FA2(even length) via z-states", u.accepts,
      lambda w: w.endswith("a") or len(w) % 2 == 0, AB, 10)
conc = dfa({"z1": ["z2", "z1"], "z2": ["z3", "z1"], "z3": ["z3", "z4"], "z4": ["z3", "z4"]}, "z1", ["z3", "z4"], AB)
check("Concatenation FA1(ends in a) . FA2(starts with a) = (a+b)*aa(a+b)* via z-states", conc.accepts,
      re_accepts("(a+b)*aa(a+b)*"), AB, 10)

print("\n== 4. NFA -> DFA ==")
mid = NFA({("1", "1"): {"1"}, ("1", "0"): {"2", "3"}, ("2", "0"): {"2"}, ("2", "1"): {"4"},
           ("4", "0"): {"4"}, ("4", "Λ"): {"3"}, ("3", "0"): {"5"}, ("3", "1"): {"5"}}, "1", ["4", "5"])
D, order = mid.to_dfa(BIN)
print("        Mid Q2b subset table (state: on 0, on 1):")
name = lambda S: "{" + ",".join(sorted(S)) + "}" if S else "∅"
for S in order:
    mark = ("→" if S == D.start else " ") + ("*" if S in D.finals else " ")
    print(f"          {mark} {name(S):10} 0: {name(D.delta[(S,'0')]):10} 1: {name(D.delta[(S,'1')])}")
check("Mid Q2b: DFA from subset construction = NFA", D.accepts, mid.accepts, BIN, 12)
n2 = NFA({("p", "a"): {"p", "q"}, ("p", "b"): {"p"}, ("q", "a"): {"r"}, ("q", "b"): {"r"}}, "p", ["r"])
D2, o2 = n2.to_dfa(AB)
check("NFA 'second-to-last letter a' -> 4-state DFA", D2.accepts, lambda w: len(w) >= 2 and w[-2] == "a", AB, 11)
print("        subsets:", [name(S) for S in o2])
n3 = NFA({("1", "a"): {"1", "2"}, ("1", "b"): {"1"}, ("2", "a"): {"3"}, ("3", "a"): {"3"}, ("3", "b"): {"3"}}, "1", ["3"])
D3, o3 = n3.to_dfa(AB)
check("NFA 'contains aa' -> DFA", D3.accepts, lambda w: "aa" in w, AB, 10)
print("        subsets:", [name(S) for S in o3])

print("\n== 5. Machines with output ==")
# Final Q1iv circuit: newB = oldA ; newA = in XOR (oldA AND oldB) ; out = NOT(in AND oldB)
mealy = {}
for A in (0, 1):
    for B in (0, 1):
        for x in (0, 1):
            nA, nB, out = x ^ (A & B), A, 1 - (x & B)
            mealy[(f"q{2*A+B}", str(x))] = (f"q{2*nA+nB}", str(out))
print("        Final Q1iv Mealy table (state=AB): ")
for q in ("q0", "q1", "q2", "q3"):
    print(f"          {q}: in 0 -> {mealy[(q,'0')]}, in 1 -> {mealy[(q,'1')]}")
# Cohen lecture 24 circuit: newB = oldA, newA = in NAND (A OR B), out = in OR B
m24 = {}
for A in (0, 1):
    for B in (0, 1):
        for x in (0, 1):
            nA, nB, out = 1 - (x & (A | B)), A, x | B
            m24[(f"q{2*A+B}", str(x))] = (f"q{2*nA+nB}", str(out))
out24 = run_mealy(m24, "q3", "011011")
print(f"        Lecture 24 circuit from q3 on 011011 -> {out24} (Cohen: 111011)",
      "PASS" if out24 == "111011" else "FAIL")
# Moore -> Mealy and Mealy -> Moore on an example (count 'aab' style machine: output 1 after 'ab')
moore_d = {("q0", "a"): "q1", ("q0", "b"): "q0", ("q1", "a"): "q1", ("q1", "b"): "q2", ("q2", "a"): "q1", ("q2", "b"): "q0"}
moore_o = {"q0": "0", "q1": "0", "q2": "1"}
mealy_from = {(q, c): (r, moore_o[r]) for (q, c), r in moore_d.items()}
okm = all(run_moore(moore_d, moore_o, "q0", w)[1:] == run_mealy(mealy_from, "q0", w) for w in strings(AB, 9))
print(("PASS  " if okm else "FAIL  ") + " Moore -> Mealy: same output (ignoring Moore's first symbol)")
# Mealy -> Moore: split each state by the output on its incoming edges
me = {("A", "a"): ("B", "1"), ("A", "b"): ("A", "0"), ("B", "a"): ("B", "0"), ("B", "b"): ("A", "1")}
mo_d, mo_o = {}, {"A0": "0"}
for (q, c), (r, o) in me.items():
    for qo in [q + "0", q + "1"]:
        mo_d[(qo, c)] = r + o
    mo_o[r + o] = o
mo_o.setdefault("A1", "1"); mo_o.setdefault("B0", "0"); mo_o.setdefault("B1", "1")
okm2 = all(run_moore(mo_d, mo_o, "A0", w)[1:] == run_mealy(me, "A", w) for w in strings(AB, 9))
print(("PASS  " if okm2 else "FAIL  ") + " Mealy (edge detector) -> Moore with states A0,A1,B0,B1")
# Increment machine (Cohen): reads binary number right-to-left, adds 1
inc = {("c", "0"): ("n", "1"), ("c", "1"): ("c", "0"), ("n", "0"): ("n", "0"), ("n", "1"): ("n", "1")}
okinc = all(int(run_mealy(inc, "c", w[::-1])[::-1], 2) == (int(w, 2) + 1) % (2 ** len(w))
            for w in strings(BIN, 9) if w)
print(("PASS  " if okinc else "FAIL  ") + " Increment Mealy machine (overflow wraps)")

print("\n== 6. CFGs and CNF ==")
orig = CFG("S -> ASA | aA | aB ; A -> B | S ; B -> b | Λ")
cnf = CFG("S -> AY | SA | AS | XA | XB | a ; A -> AY | SA | AS | XA | XB | a | b ; Y -> SA ; X -> a ; B -> b")
print("        CNF form valid:", cnf.is_cnf())
check("Final Q2i: CNF grammar generates the same language", orig.accepts, cnf.accepts, AB, 8)
orig2 = CFG("S -> ASA | aB ; A -> B | S ; B -> b | Λ")
cnf2 = CFG("S -> AY | SA | AS | XB | a ; A -> AY | SA | AS | XB | a | b ; Y -> SA ; X -> a ; B -> b")
check("  variant without S->aA (Sipser's textbook grammar)", orig2.accepts, cnf2.accepts, AB, 8)
g1 = CFG("S -> ABC ; A -> aA | Λ ; B -> bAB | Λ ; C -> bC | Λ")
check("Final Q2ii.1: CFG1 for a*(ba*)*b*", g1.accepts, re_accepts("a*(ba*)*b*"), AB, 8)
check("  ...a*(ba*)*b* is really (a+b)*", re_accepts("a*(ba*)*b*"), lambda w: True, AB, 10)
g2 = CFG("S -> bS | aT ; T -> bT | aS | Λ")
check("Final Q2ii.2: CFG2 odd number of a's (from the 2-state DFA)", g2.accepts, lambda w: w.count("a") % 2 == 1, AB, 9)
g3 = CFG("S -> XS | Λ ; X -> bX | aT ; T -> bT | aX | Λ")
check("Final Q2ii.3: CFG2* (star)", g3.accepts, lambda w: in_star(lambda u: u.count("a") % 2 == 1, w), AB, 8)
check("  ...CFG2* = Λ + strings with at least one a", g3.accepts, lambda w: w == "" or "a" in w, AB, 8)
g4 = CFG("S -> S1 | S2 ; S1 -> A1 B1 C1 ; A1 -> aA1 | Λ ; B1 -> bA1B1 | Λ ; C1 -> bC1 | Λ ; S2 -> bS2 | aT ; T -> bT | aS2 | Λ")
check("Final Q2ii.4: union CFG1 + CFG2", g4.accepts, lambda w: True, AB, 8)
check("a^n b^n (n>=0): S -> aSb | Λ", CFG("S -> aSb | Λ").accepts,
      lambda w: re.fullmatch("a*b*", w) and w.count("a") == w.count("b"), AB, 10)
check("PALINDROME: S -> aSa | bSb | a | b | Λ", CFG("S -> aSa | bSb | a | b | Λ").accepts, lambda w: w == w[::-1], AB, 10)
check("EQUAL a's and b's (non-empty): S -> aB | bA ; A -> a | aS | bAA ; B -> b | bS | aBB",
      CFG("S -> aB | bA ; A -> a | aS | bAA ; B -> b | bS | aBB").accepts,
      lambda w: w != "" and w.count("a") == w.count("b"), AB, 10)
check("EQUAL incl. Λ: S -> aSbS | bSaS | Λ", CFG("S -> aSbS | bSaS | Λ").accepts,
      lambda w: w.count("a") == w.count("b"), AB, 10)
check("a^n b^m, n>m: S -> aS | aSb ... (S -> aS | aT ; T -> aTb | Λ)", CFG("S -> aS | aT ; T -> aTb | Λ").accepts,
      lambda w: re.fullmatch("a*b*", w) and w.count("a") > w.count("b"), AB, 10)
check("a^n b^2n: S -> aSbb | Λ", CFG("S -> aSbb | Λ").accepts,
      lambda w: re.fullmatch("a*b*", w) and 2 * w.count("a") == w.count("b"), AB, 10)
check("DFA -> CFG for EVEN-EVEN (R0 -> aR1 | bR2 | Λ ...)",
      CFG("S -> aP | bQ | Λ ; P -> aS | bR ; Q -> aR | bS ; R -> aQ | bP").accepts,
      lambda w: w.count("a") % 2 == 0 and w.count("b") % 2 == 0, AB, 9)
check("Contains aa (regular grammar)", CFG("S -> aS | bS | aaT ; T -> aT | bT | Λ").accepts, lambda w: "aa" in w, AB, 9)
check("Unambiguous a+ : S -> aS | a", CFG("S -> aS | a").accepts, lambda w: w != "" and "b" not in w, AB, 8)
check("CNF of a^n b^n (n>=1): S -> AB | AX ; X -> SB ; A -> a ; B -> b",
      CFG("S -> AB | AX ; X -> SB ; A -> a ; B -> b").accepts,
      lambda w: re.fullmatch("a+b+", w) and w.count("a") == w.count("b"), AB, 10)
check("CNF of PALINDROME minus Λ",
      CFG("S -> AR | BT | AA | BB | a | b ; R -> SA ; T -> SB ; A -> a ; B -> b").accepts,
      lambda w: w != "" and w == w[::-1], AB, 10)

print("\n== 7. PDAs ==")
ABCD = "abcd"
L = "Λ"
P = {("q0", L, L): [("s", "$")],
     ("s", L, L): [("p1", ""), ("r1", ""), ("t1", "")],
     # branch 1: i = j
     ("p1", "a", L): [("p1", "A")], ("p1", L, L): [("p2", "")],
     ("p2", "b", "A"): [("p2", "")], ("p2", L, "$"): [("p3", "")],
     ("p3", "c", L): [("p3", "")], ("p3", L, L): [("p4", "")], ("p4", "d", L): [("p4", "")],
     # branch 2: j = k
     ("r1", "a", L): [("r1", "")], ("r1", L, L): [("r2", "")],
     ("r2", "b", L): [("r2", "B")], ("r2", L, L): [("r3", "")],
     ("r3", "c", "B"): [("r3", "")], ("r3", L, "$"): [("r4", "")], ("r4", "d", L): [("r4", "")],
     # branch 3: i = l
     ("t1", "a", L): [("t1", "A")], ("t1", L, L): [("t2", "")],
     ("t2", "b", L): [("t2", "")], ("t2", L, L): [("t3", "")],
     ("t3", "c", L): [("t3", "")], ("t3", L, L): [("t4", "")],
     ("t4", "d", "A"): [("t4", "")], ("t4", L, "$"): [("t5", "")]}


def abcd_ok(w):
    m = re.fullmatch("(a*)(b*)(c*)(d*)", w)
    if not m:
        return False
    i, j, k, l = (len(g) for g in m.groups())
    return i == j or j == k or i == l


check("Final Q3ii: PDA for a^i b^j c^k d^l with i=j or j=k or i=l",
      lambda w: pda_accepts(P, "q0", {"p4", "r4", "t5"}, w), abcd_ok, ABCD, 7)
anbn = {("q0", L, L): [("q1", "$")], ("q1", "a", L): [("q1", "A")], ("q1", L, L): [("q2", "")],
        ("q2", "b", "A"): [("q2", "")], ("q2", L, "$"): [("acc", "")]}
check("PDA a^n b^n", lambda w: pda_accepts(anbn, "q0", {"acc"}, w),
      lambda w: re.fullmatch("a*b*", w) and w.count("a") == w.count("b"), AB, 10)
evp = {("q0", L, L): [("q1", "$")], ("q1", "a", L): [("q1", "A")], ("q1", "b", L): [("q1", "B")],
       ("q1", L, L): [("q2", "")], ("q2", "a", "A"): [("q2", "")], ("q2", "b", "B"): [("q2", "")],
       ("q2", L, "$"): [("acc", "")]}
check("PDA EVENPALINDROME ww^R (nondeterministic middle guess)", lambda w: pda_accepts(evp, "q0", {"acc"}, w),
      lambda w: len(w) % 2 == 0 and w == w[::-1], AB, 10)
eq = {("q0", L, L): [("q1", "$")],
      ("q1", "a", "$"): [("q1", "A$")], ("q1", "a", "A"): [("q1", "AA")], ("q1", "a", "B"): [("q1", "")],
      ("q1", "b", "$"): [("q1", "B$")], ("q1", "b", "B"): [("q1", "BB")], ("q1", "b", "A"): [("q1", "")],
      ("q1", L, "$"): [("acc", "")]}
check("PDA equal number of a's and b's (deterministic counter)", lambda w: pda_accepts(eq, "q0", {"acc"}, w),
      lambda w: w.count("a") == w.count("b"), AB, 10)
ai_bj = {("q0", L, L): [("q1", "$")], ("q1", "a", L): [("q1", "AA")], ("q1", L, L): [("q2", "")],
         ("q2", "b", "A"): [("q2", "")], ("q2", L, "$"): [("acc", "")]}
check("PDA a^n b^2n (push two per a)", lambda w: pda_accepts(ai_bj, "q0", {"acc"}, w),
      lambda w: re.fullmatch("a*b*", w) and 2 * w.count("a") == w.count("b"), AB, 10)

print("\n== 8. Turing machine a^n b^n (n>=1) ==")
TM = {("q1", "a"): ("q2", "A", +1), ("q2", "a"): ("q2", "a", +1), ("q2", "B"): ("q2", "B", +1),
      ("q2", "b"): ("q3", "B", -1), ("q3", "B"): ("q3", "B", -1), ("q3", "a"): ("q4", "a", -1),
      ("q3", "A"): ("q5", "A", +1), ("q4", "a"): ("q4", "a", -1), ("q4", "A"): ("q1", "A", +1),
      ("q5", "B"): ("q5", "B", +1), ("q5", "Δ"): ("HALT", "Δ", +1)}


def tm_accepts(w, steps=2000):
    tape, h, q = list(w) + ["Δ"], 0, "q1"
    for _ in range(steps):
        if q == "HALT":
            return True
        sym = tape[h] if h < len(tape) else "Δ"
        if (q, sym) not in TM:
            return False
        q, wr, mv = TM[(q, sym)]
        if h >= len(tape):
            tape.append("Δ")
        tape[h] = wr
        h += mv
        if h < 0:
            return False
    return False


check("TM a^n b^n (n>=1), mark A/B method", tm_accepts,
      lambda w: re.fullmatch("a+b+", w) and w.count("a") == w.count("b"), AB, 10)

print("\n== 9. Practice problems (09-practice-problems.md) ==")
cnt = sum(1 for w in strings(AB, 6) if len(w) == 6 and in_star({"b", "aa"}, w))
print(("PASS  " if cnt == 13 else "FAIL  ") + f" P1: S={{b,aa}} has {cnt} words of length 6 (expect 13)")
check("P3: recursive 'contains aa' (aa; w->aw,bw,wa,wb)", re_accepts("(a+b)*aa(a+b)*"), lambda w: "aa" in w, AB, 9)
check("P4a: exactly two b's: a*ba*ba*", re_accepts("a*ba*ba*"), lambda w: w.count("b") == 2, AB, 10)
check("P4b: at least two a's", re_accepts("(a+b)*a(a+b)*a(a+b)*"), lambda w: w.count("a") >= 2, AB, 10)
check("P4c: no substring ab: b*a*", re_accepts("b*a*"), lambda w: "ab" not in w, AB, 10)
check("P4d: every a is followed by bb: (b+abb)*", re_accepts("(b+abb)*"),
      lambda w: all(w[i+1:i+3] == "bb" for i, c in enumerate(w) if c == "a"), AB, 10)
check("P4e: over a,b,c exactly one c: (a+b)*c(a+b)*", re_accepts("(a+b)*c(a+b)*"), lambda w: w.count("c") == 1, AB3, 7)
check("P4f: ends in a double letter: (a+b)*(aa+bb)", re_accepts("(a+b)*(aa+bb)"), lambda w: w[-2:] in ("aa", "bb"), AB, 10)
check("P4g: no bbb: (a+ba+bba)*(Λ+b+bb)", re_accepts("(a+ba+bba)*(Λ+b+bb)"), lambda w: "bbb" not in w, AB, 11)
p5a = dfa({"0": ["1", "0"], "1": ["1", "2"], "2": ["1", "3"], "3": ["1", "0"]}, "0", ["3"], AB)
check("P5a: DFA ends in abb", p5a.accepts, lambda w: w.endswith("abb"), AB, 11)
p5b = dfa({"0": ["1", "0"], "1": ["1", "2"], "2": ["1", "3"], "3": ["3", "3"]}, "0", ["3"], AB)
check("P5b: DFA contains abb", p5b.accepts, lambda w: "abb" in w, AB, 11)
p5c = dfa({"0": ["1", "1"], "1": ["2", "2"], "2": ["0", "0"]}, "0", ["1"], AB)
check("P5c: DFA length mod 3 = 1", p5c.accepts, lambda w: len(w) % 3 == 1, AB, 11)
p5d = dfa({"EE": ["OE", "EO"], "OE": ["EE", "OO"], "EO": ["OO", "EE"], "OO": ["EO", "OE"]}, "EE", ["OE"], AB)
check("P5d: DFA odd a's AND even b's", p5d.accepts, lambda w: w.count("a") % 2 == 1 and w.count("b") % 2 == 0, AB, 10)
p5e = dfa({"0": ["0", "1"], "1": ["2", "0"], "2": ["1", "2"]}, "0", ["0"], BIN)
check("P5e: DFA binary numbers divisible by 3 (Λ counted as 0)", p5e.accepts, lambda w: int(w or "0", 2) % 3 == 0, BIN, 12)
check("P6: FA 'ends in ab' -> RE by elimination: (b+a(a+ba)*bb)*a(a+ba)*b",
      re_accepts("(b+a(a+ba)*bb)*a(a+ba)*b"), lambda w: w.endswith("ab"), AB, 11)
p7 = dfa({"z1": ["z2", "z3"], "z2": ["z4", "z3"], "z3": ["z2", "z3"], "z4": ["z4", "z5"], "z5": ["z4", "z5"]},
         "z1", ["z3", "z4", "z5"], AB)
check("P7: union (contains aa) + (ends in b) via z-states", p7.accepts, lambda w: "aa" in w or w.endswith("b"), AB, 10)
n8 = NFA({("1", "a"): {"1", "2"}, ("1", "b"): {"1"}, ("2", "b"): {"3"}}, "1", ["3"])
check("P8a: NFA ends in ab -> DFA", n8.to_dfa(AB)[0].accepts, lambda w: w.endswith("ab"), AB, 10)
n8b = NFA({("q0", "a"): {"q0"}, ("q0", "Λ"): {"q1"}, ("q1", "b"): {"q1"}, ("q1", "a"): {"q2"}}, "q0", ["q2"])
D8, o8 = n8b.to_dfa(AB)
check("P8b: NFA-Λ for a*b*a -> DFA", D8.accepts, re_accepts("a*b*a"), AB, 10)
print("        P8b subsets:", [name(S) for S in o8])
me9 = {("A", "a"): ("A", "0"), ("A", "b"): ("B", "0"), ("B", "a"): ("A", "0"), ("B", "b"): ("B", "1")}
mo9d = {("A", "a"): "A", ("A", "b"): "B0", ("B0", "a"): "A", ("B0", "b"): "B1", ("B1", "a"): "A", ("B1", "b"): "B1"}
mo9o = {"A": "0", "B0": "0", "B1": "1"}
ok9 = all(run_moore(mo9d, mo9o, "A", w)[1:] == run_mealy(me9, "A", w) for w in strings(AB, 9))
print(("PASS  " if ok9 else "FAIL  ") + " P9b: bb-detector Mealy -> Moore (A, B0, B1)")
p10 = {}
for A in (0, 1):
    for B in (0, 1):
        for x in (0, 1):
            nA, nB, out = x | B, A, x ^ A
            p10[(f"q{2*A+B}", str(x))] = (f"q{2*nA+nB}", str(out))
print("        P10 circuit Mealy table:", {k: v for k, v in sorted(p10.items())})
check("P11a: a^n b^m c^n: S -> aSc | B ; B -> bB | Λ", CFG("S -> aSc | B ; B -> bB | Λ").accepts,
      lambda w: re.fullmatch("a*b*c*", w) and w.count("a") == w.count("c"), AB3, 7)
check("P11b: a^n b^m, m >= n: S -> aSb | B ; B -> bB | Λ", CFG("S -> aSb | B ; B -> bB | Λ").accepts,
      lambda w: re.fullmatch("a*b*", w) and w.count("b") >= w.count("a"), AB, 10)
check("P11c: a^i b^j, i != j: S -> aSb | aA | bB ; A -> aA | Λ ; B -> bB | Λ",
      CFG("S -> aSb | aA | bB ; A -> aA | Λ ; B -> bB | Λ").accepts,
      lambda w: re.fullmatch("a*b*", w) and w.count("a") != w.count("b"), AB, 10)
check("P11d: w c w^R: S -> aSa | bSb | c", CFG("S -> aSa | bSb | c").accepts,
      lambda w: w.count("c") == 1 and w.split("c")[0] == w.split("c")[1][::-1], AB3, 7)
g13 = CFG("S -> aAb | B ; A -> aA | Λ ; B -> bB | b")
c13 = CFG("S -> XZ | XY | YB | b ; Z -> AY ; A -> XA | a ; B -> YB | b ; X -> a ; Y -> b")
print("        P13 CNF valid:", c13.is_cnf())
check("P13: CNF conversion of S -> aAb | B ; A -> aA | Λ ; B -> bB | b", g13.accepts, c13.accepts, AB, 9)
p14 = {("q0", L, L): [("q1", "$")], ("q1", "a", L): [("q1", "A")], ("q1", L, L): [("q2", "")],
       ("q2", "b", L): [("q2", "")], ("q2", L, L): [("q3", "")], ("q3", "c", "A"): [("q3", "")],
       ("q3", L, "$"): [("acc", "")]}
check("P14a: PDA a^n b^m c^n", lambda w: pda_accepts(p14, "q0", {"acc"}, w),
      lambda w: re.fullmatch("a*b*c*", w) and w.count("a") == w.count("c"), AB3, 7)
p14b = {("q0", L, L): [("s", "$")], ("s", L, L): [("p1", ""), ("r1", "")],
        ("p1", "a", L): [("p1", "A")], ("p1", L, L): [("p2", "")], ("p2", "b", "A"): [("p2", "")],
        ("p2", L, "$"): [("p3", "")], ("p3", "c", L): [("p3", "")],
        ("r1", "a", L): [("r1", "")], ("r1", L, L): [("r2", "")], ("r2", "b", L): [("r2", "B")],
        ("r2", L, L): [("r3", "")], ("r3", "c", "B"): [("r3", "")], ("r3", L, "$"): [("r4", "")]}
check("P14b: PDA a^i b^j c^k, i=j or j=k", lambda w: pda_accepts(p14b, "q0", {"p3", "r4"}, w),
      lambda w: bool(re.fullmatch("a*b*c*", w)) and (w.count("a") == w.count("b") or w.count("b") == w.count("c")), AB3, 7)
