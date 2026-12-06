"""Helpers several Digital Logic decks share: a checked derivation, checked K-maps and quizzes whose answer is computed."""
from blocks import steps, kmap, quiz
from logic import check_chain, check_kmap, minimal_sums, ones, same


def proof(names, chain, title):
    """chain: [(expression, theorem, note)]. Shows one line per step; every line is checked against the first."""
    check_chain([e for e, _, _ in chain], names)
    lines = [("   " if k == 0 else " = ") + e for k, (e, _, _) in enumerate(chain)]
    plan = [(k + 1, [["pakai", t]] if t else [], e, n) for k, (e, t, n) in enumerate(chain)]
    return steps("\n".join(lines), plan, title)


def expr_quiz(q, names, target, options, why):
    """The answer is whichever option equals target; exactly one must."""
    hits = [k for k, o in enumerate(options) if same(o, target, names)]
    assert len(hits) == 1, f"{q}: options equal to {target}: {hits}"
    return quiz(q, options, hits[0], why)


def km(names, on, dc, groups, title, note=None):
    """groups: [(term, note)]; the cells come from the term itself, then the whole map is checked."""
    full = [(sorted(ones(t, names)), t, n) for t, n in groups]
    best = check_kmap(names, on, dc, [(c, t) for c, t, _ in full])
    if len(best) > 1 and note is None:
        note = "Ada jawaban minimal lain yang sama bagusnya: " + " atau ".join("F = " + " + ".join(s) for s in best[1:]) + "."
    return kmap(names, on, dc, full, title, note)


def kmap_quiz(q, names, on, dc, options, why):
    """The answer is the one option that is right (same 1s, no 0s) AND minimal; exactly one must be."""
    on, ok = set(on), set(on) | set(dc)
    best = minimal_sums(names, on, dc)
    cost = lambda ts: (len(ts), sum(sum(ch.isalpha() for ch in t) for t in ts))
    good = [k for k, o in enumerate(options)
            if on <= ones(o, names) <= ok and cost(o.split(" + ")) == cost(best[0])]
    assert len(good) == 1, f"{q}: minimal options {good}, minimal is {best}"
    return quiz(q, options, good[0], why)
