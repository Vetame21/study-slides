"""Checks for the Digital Logic decks: every number, Boolean step and K-map on a slide goes through here first.

A deck calls these while it is loaded; a wrong answer raises and stops make_learn.py.
Expressions use the homework's notation: ' is NOT, AB is AND, + is OR, 0 and 1 are constants, () group.
"""
from fractions import Fraction
from itertools import combinations, product

DIGITS = "0123456789ABCDEF"


# ---------- number systems ----------
def to_dec(s, base):
    """'10100.1101', 2 -> Fraction(333, 16). Exact, so fractions are never rounded."""
    s = s.upper()
    whole, _, frac = s.partition(".")
    v = Fraction(0)
    for d in whole: v = v * base + DIGITS.index(d)
    for k, d in enumerate(frac, 1): v += Fraction(DIGITS.index(d), base ** k)
    assert all(DIGITS.index(d) < base for d in s.replace(".", "")), f"{s} is not a base-{base} number"
    return v


def from_dec(v, base, max_frac=12):
    """Fraction -> digits in base. Fails if the fraction part does not end within max_frac digits."""
    v = Fraction(v)
    whole, frac = int(v), v - int(v)
    w = ""
    while True:
        w = DIGITS[whole % base] + w; whole //= base
        if not whole: break
    f = ""
    while frac:
        assert len(f) < max_frac, f"{v} does not end in base {base}"
        frac *= base; f += DIGITS[int(frac)]; frac -= int(frac)
    return w + ("." + f if f else "")


def dec_text(v):
    """Fraction -> '20.8125' (only for fractions that end in base 10)."""
    return from_dec(v, 10)


def check_conv(s, base, want, want_base):
    got = from_dec(to_dec(s, base), want_base)
    assert got == want.upper(), f"{s}_{base} = {got}_{want_base}, the slide says {want}"


# ---------- Boolean expressions ----------
class _P:
    def __init__(self, s, names):
        self.s, self.i, self.names = s.replace(" ", "").replace("·", "").replace("’", "'"), 0, names

    def peek(self): return self.s[self.i] if self.i < len(self.s) else ""

    def sum(self):
        terms = [self.prod()]
        while self.peek() == "+":
            self.i += 1; terms.append(self.prod())
        return lambda e: any(t(e) for t in terms)

    def prod(self):
        fs = [self.factor()]
        while self.peek() and self.peek() not in "+)":
            fs.append(self.factor())
        return lambda e: all(f(e) for f in fs)

    def factor(self):
        c = self.peek()
        if c == "(":
            self.i += 1; f = self.sum()
            assert self.peek() == ")", f"missing ) in {self.s}"
            self.i += 1
        elif c in "01":
            self.i += 1; f = (lambda e: True) if c == "1" else (lambda e: False)
        elif c in self.names:
            self.i += 1; f = (lambda e, c=c: e[c])
        else:
            raise AssertionError(f"unexpected {c!r} at {self.i} in {self.s} (variables {self.names})")
        while self.peek() == "'":
            self.i += 1; f = (lambda e, f=f: not f(e))
        return f


def ones(expr, names):
    """Minterm numbers where expr is 1. names: the variables in order, first = most significant bit."""
    p = _P(expr, names); f = p.sum()
    assert p.i == len(p.s), f"could not read all of {expr}"
    n = len(names)
    return {m for m in range(2 ** n) if f({v: bool(m >> (n - 1 - k) & 1) for k, v in enumerate(names)})}


def same(a, b, names, care=None):
    """a == b for every input (or for the inputs in care)."""
    oa, ob = ones(a, names), ones(b, names)
    if care is not None: oa, ob = oa & care, ob & care
    return oa == ob


def check_chain(lines, names):
    """Every step of a derivation must be the same function as the first one."""
    for k, l in enumerate(lines[1:], 2):
        assert same(lines[0], l, names), f"step {k} '{l}' is not equal to '{lines[0]}' (vars {names})"


def minterm_text(m, names):
    n = len(names)
    return "".join(v + ("" if m >> (n - 1 - k) & 1 else "'") for k, v in enumerate(names))


# ---------- K-maps ----------
def _cubes(n):
    """Every product term as (mask of the variables it uses, their values)."""
    for mask in range(2 ** n):
        for val in range(2 ** n):
            if val & ~mask: continue
            yield mask, val


def cube_cells(cube, n):
    mask, val = cube
    return frozenset(m for m in range(2 ** n) if m & mask == val)


def cube_text(cube, names):
    n, (mask, val) = len(names), cube
    t = "".join(v + ("" if val >> (n - 1 - k) & 1 else "'") for k, v in enumerate(names) if mask >> (n - 1 - k) & 1)
    return t or "1"


def minimal_sums(names, on, dc=()):
    """All minimal sums of products: fewest terms, then fewest literals. Returns [[term text, ...], ...]."""
    n, on, ok = len(names), set(on), set(on) | set(dc)
    imps = [c for c in _cubes(n) if cube_cells(c, n) <= ok and cube_cells(c, n) & on]
    primes = [c for c in imps if not any(cube_cells(c, n) < cube_cells(d, n) for d in imps)]
    if not on: return [["0"]]
    best, sols = None, []
    for k in range(1, len(primes) + 1):
        for pick in combinations(primes, k):
            if not on <= set().union(*(cube_cells(c, n) for c in pick)): continue
            cost = (k, sum(bin(c[0]).count("1") for c in pick))
            if best is None or cost < best: best, sols = cost, [pick]
            elif cost == best: sols.append(pick)
        if sols: break
    return [[cube_text(c, names) for c in p] for p in sols]


def check_kmap(names, on, dc, groups):
    """groups: [(cells, term)]. Each group must be exactly its term's cells, only 1s and don't cares,
    the groups must cover every 1, and the sum must be as small as the true minimum."""
    n, ok = len(names), set(on) | set(dc)
    for cells, term in groups:
        got = ones(term, names)
        assert got == set(cells), f"group {sorted(cells)} is not the term {term} (that term is {sorted(got)})"
        assert got <= ok, f"term {term} covers a 0"
    covered = set().union(*(set(c) for c, _ in groups))
    assert set(on) <= covered, f"1s left uncovered: {sorted(set(on) - covered)}"
    best = minimal_sums(names, on, dc)
    lits = lambda ts: sum(sum(ch.isalpha() for ch in t) for t in ts)
    mine = [t for _, t in groups]
    assert (len(mine), lits(mine)) == (len(best[0]), lits(best[0])), f"{mine} is not minimal; minimal is e.g. {best[0]}"
    return best


# ---------- circuits ----------
GATE = {"AND": all, "OR": any, "XOR": lambda a: sum(a) % 2 == 1, "NOT": lambda a: not a[0],
        "NAND": lambda a: not all(a), "NOR": lambda a: not any(a)}


def sim(gates, inputs):
    """gates: [{name, type, ins, out}] in signal order; inputs: {name: 0|1}. Returns every wire's value."""
    w = dict(inputs)
    for g in gates:
        assert all(x in w for x in g["ins"]), f"{g['name']} reads a wire that has no value yet: {g['ins']}"
        w[g["out"]] = int(GATE[g["type"]]([bool(w[x]) for x in g["ins"]]))
    return w


def check_circuit(gates, names, want):
    """want: {output wire: expression}. The network must give the same value for every input combination."""
    n = len(names)
    for m in range(2 ** n):
        inp = {v: m >> (n - 1 - k) & 1 for k, v in enumerate(names)}
        w = sim(gates, inp)
        for o, e in want.items():
            assert w[o] == int(m in ones(e, names)), f"{o} wrong for {inp}: circuit {w[o]}, {e} says {int(m in ones(e, names))}"


def mux_ones(sel, data, names):
    """Minterms where a MUX with selects sel (MSB first) and data inputs data ('0', '1', 'A', "A'") outputs 1."""
    n, out = len(names), set()
    for m in range(2 ** n):
        v = {x: m >> (n - 1 - k) & 1 for k, x in enumerate(names)}
        d = data[int("".join(str(v[s]) for s in sel), 2)]
        bit = 0 if d == "0" else 1 if d == "1" else 1 - v[d[0]] if d.endswith("'") else v[d]
        if bit: out.add(m)
    return out


def counter163(pins, start, ticks):
    """74x163: synchronous clear and load. pins(q) -> dict(CLR_L, LD_L, ENP, ENT, D) for state q (0..15). Returns the states."""
    q, seen = start, [start]
    for _ in range(ticks):
        p = pins(q)
        q = 0 if not p["CLR_L"] else p["D"] if not p["LD_L"] else (q + 1) % 16 if p["ENP"] and p["ENT"] else q
        seen.append(q)
    return seen
