"""Small toolkit to check Theory of Automata answers by brute force.

Run `python3 checks.py` in this folder: every construction in the notes is
tested on all strings up to a length bound against a plain-English predicate.
Notation: '+' means union (Cohen style), '*' star, 'L' or 'Λ' is the empty word.
"""
from itertools import product
import re

LAMBDA = ("Λ", "λ", "ε")


def strings(alphabet, maxlen):
    """All strings over alphabet with length 0..maxlen, shortest first."""
    for n in range(maxlen + 1):
        for t in product(alphabet, repeat=n):
            yield "".join(t)


# ---------- regular expressions (Cohen notation) ----------
def regex(rx):
    """Compile a Cohen-style RE: + is union, Λ is empty word."""
    py = rx.replace(" ", "")
    for l in LAMBDA:
        py = py.replace(l, "(?:)")
    py = py.replace("+", "|")
    return re.compile("(?:" + py + ")")


def re_accepts(rx):
    r = regex(rx)
    return lambda w: r.fullmatch(w) is not None


# ---------- DFA ----------
class DFA:
    def __init__(self, delta, start, finals):
        self.delta, self.start, self.finals = delta, start, set(finals)

    def accepts(self, w):
        q = self.start
        for c in w:
            q = self.delta.get((q, c))
            if q is None:          # missing edge = crash = reject
                return False
        return q in self.finals

    def table(self, alphabet):
        states = []
        for (q, _c) in self.delta:
            if q not in states:
                states.append(q)
        rows = []
        for q in states:
            mark = ("-" if q == self.start else "") + ("+" if q in self.finals else "")
            rows.append((mark + str(q), [self.delta.get((q, c)) for c in alphabet]))
        return rows


# ---------- NFA with Λ ----------
class NFA:
    def __init__(self, delta, start, finals):
        # delta: dict (state, symbol or 'Λ') -> set of states
        self.delta, self.start, self.finals = delta, start, set(finals)

    def closure(self, S):
        stack, seen = list(S), set(S)
        while stack:
            q = stack.pop()
            for r in self.delta.get((q, "Λ"), ()):
                if r not in seen:
                    seen.add(r)
                    stack.append(r)
        return frozenset(seen)

    def move(self, S, c):
        out = set()
        for q in S:
            out |= set(self.delta.get((q, c), ()))
        return self.closure(out)

    def accepts(self, w):
        S = self.closure({self.start})
        for c in w:
            S = self.move(S, c)
        return bool(S & self.finals)

    def to_dfa(self, alphabet):
        """Subset construction. Returns (DFA, list of subsets in discovery order)."""
        s0 = self.closure({self.start})
        order, todo, delta = [s0], [s0], {}
        while todo:
            S = todo.pop(0)
            for c in alphabet:
                T = self.move(S, c)
                delta[(S, c)] = T
                if T not in order:
                    order.append(T)
                    todo.append(T)
        finals = [S for S in order if S & self.finals]
        return DFA(delta, s0, finals), order


def minimize(dfa, alphabet):
    """Table-filling (Moore) minimization; returns list of equivalence classes."""
    states = sorted({q for (q, _c) in dfa.delta} | set(dfa.delta.values()), key=str)
    part = {q: (q in dfa.finals) for q in states}
    while True:
        sig = {q: (part[q],) + tuple(part.get(dfa.delta.get((q, c))) for c in alphabet) for q in states}
        ids = {}
        new = {q: ids.setdefault(sig[q], len(ids)) for q in states}
        if len(set(new.values())) == len(set(part.values())):
            break
        part = new
    classes = {}
    for q in states:
        classes.setdefault(part[q], []).append(q)
    return list(classes.values())


# ---------- machines with output ----------
def run_moore(delta, out, start, w):
    q, o = start, [out[start]]
    for c in w:
        q = delta[(q, c)]
        o.append(out[q])
    return "".join(o)


def run_mealy(delta, start, w):
    """delta: (state, input) -> (next_state, output)."""
    q, o = start, []
    for c in w:
        q, x = delta[(q, c)]
        o.append(x)
    return "".join(o)


# ---------- CFG membership (Earley parser, handles Λ-productions) ----------
class CFG:
    def __init__(self, text, start="S"):
        """text like 'S -> aSb | Λ ; A -> ...' (newlines or ';' separate rules).
        Nonterminals are uppercase letters, optionally followed by digits or '
        (S1, X', ...). Everything else is a terminal."""
        self.rules, self.start = {}, start
        for line in re.split(r"[;\n]", text):
            if not line.strip():
                continue
            lhs, rhs = line.split("->")
            lhs = lhs.strip()
            for alt in rhs.split("|"):
                alt = alt.strip()
                syms = [] if alt in LAMBDA or alt == "" else re.findall(r"[A-Z][0-9']*|.", alt.replace(" ", ""))
                self.rules.setdefault(lhs, []).append(tuple(syms))
        self.nullable = set()
        changed = True
        while changed:
            changed = False
            for A, alts in self.rules.items():
                if A not in self.nullable and any(all(s in self.nullable for s in a) for a in alts):
                    self.nullable.add(A)
                    changed = True

    def is_nt(self, s):
        return s in self.rules

    def accepts(self, w):
        n = len(w)
        chart = [set() for _ in range(n + 1)]
        for alt in self.rules[self.start]:
            chart[0].add((self.start, alt, 0, 0))
        for i in range(n + 1):
            agenda = list(chart[i])
            while agenda:
                A, alt, dot, org = agenda.pop()
                if dot < len(alt):
                    X = alt[dot]
                    if self.is_nt(X):
                        for b in self.rules[X]:
                            it = (X, b, 0, i)
                            if it not in chart[i]:
                                chart[i].add(it); agenda.append(it)
                        if X in self.nullable:          # Aycock-Horspool
                            it = (A, alt, dot + 1, org)
                            if it not in chart[i]:
                                chart[i].add(it); agenda.append(it)
                    elif i < n and w[i] == X:
                        chart[i + 1].add((A, alt, dot + 1, org))
                else:
                    for (B, balt, bdot, borg) in list(chart[org]):
                        if bdot < len(balt) and balt[bdot] == A:
                            it = (B, balt, bdot + 1, borg)
                            if it not in chart[i]:
                                chart[i].add(it); agenda.append(it)
        return any(A == self.start and dot == len(alt) and org == 0
                   for (A, alt, dot, org) in chart[n])

    def is_cnf(self):
        for A, alts in self.rules.items():
            for a in alts:
                ok = (len(a) == 1 and not self.is_nt(a[0])) or \
                     (len(a) == 2 and all(self.is_nt(s) for s in a))
                if not ok:
                    return False
        return True


# ---------- PDA (nondeterministic, accept by final state; '$' = bottom marker) ----------
def pda_accepts(delta, start, finals, w, max_steps=10_000):
    """delta: (state, input or 'Λ', top-of-stack or 'Λ') -> list of (state, push string).
    push string is written top-first ('Λ' or '' = push nothing)."""
    from collections import deque
    seen = set()
    q = deque([(start, 0, "")])
    steps = 0
    while q and steps < max_steps:
        steps += 1
        st, i, stack = q.popleft()
        if (st, i, stack) in seen or len(stack) > len(w) + 3:
            continue
        seen.add((st, i, stack))
        if i == len(w) and st in finals:
            return True
        top = stack[:1]
        for inp in ([w[i]] if i < len(w) else []) + ["Λ"]:
            for pop in ([top] if top else []) + ["Λ"]:
                for (nst, push) in delta.get((st, inp, pop), []):
                    rest = stack[1:] if pop != "Λ" else stack
                    push = "" if push in LAMBDA else push
                    q.append((nst, i + (inp != "Λ"), push + rest))
    return False


def check(name, f, g, alphabet, maxlen):
    """Assert f and g agree on all strings up to maxlen; print a one-line result."""
    bad = [w for w in strings(alphabet, maxlen) if bool(f(w)) != bool(g(w))]
    status = "PASS" if not bad else f"FAIL e.g. {bad[:5]}"
    print(f"{status:6} {name}  (all strings up to length {maxlen})")
    return not bad
