"""Building blocks for the tutor-style decks (decks/chNN.py). make_learn.py turns them into java-programming/learn.json.

Text is the lesson Markdown subset (**bold**, `code`, ```code```, - lists, | tables |, > notes).
run = how to check a snippet with the JDK before it reaches a slide:
  True          the code is the body of main
  "full"        the code is a whole file whose public class is Main
  {...}         a jdk.py test dict (main / classes / extra / imports / full / stdin)
expect = what Java must print ("COMPILE_ERROR" or "EXC:Name" also work); it defaults to the shown output.
"""
from textwrap import dedent


def _t(s): return dedent(s).strip("\n")


def slide(title, *blocks): return {"title": title, "blocks": list(blocks)}
def section(title, sub): return {"title": title, "kind": "section", "sub": sub, "blocks": []}
def md(s): return {"t": "md", "md": _t(s)}
def tutor(s): return {"t": "tutor", "md": _t(s)}
def trap(s): return {"t": "trap", "md": _t(s)}
def goals(*items): return {"t": "goals", "items": list(items)}
def cards(*items): return {"t": "cards", "items": [{"title": a, "text": b} for a, b in items]}
def flow(*items): return {"t": "flow", "items": list(items)}


def code(src, out=None, run=None, expect=None, label=None):
    b = {"t": "code", "code": _t(src)}
    if out is not None: b["out"] = _t(out)
    if label: b["label"] = label
    if run: b["_run"] = (run, expect)
    return b


def cmp(label, kind, src, out=None, run=None, expect=None):
    """One side of a compare block: kind is "bad" or "good"."""
    x = {"label": label, "kind": kind, "code": _t(src)}
    if out is not None: x["out"] = _t(out)
    if run: x["_run"] = (run, expect)
    return x


def compare(*items): return {"t": "compare", "items": list(items)}


def trace(src, steps, test, title=None):
    """steps: (line, [[name, value], ...], output so far, note). test: a jdk.py dict; its output must equal the last step's."""
    return {"t": "trace", "_trace": {"code": _t(src), "steps": [(l, v, o, n, n) for l, v, o, n in steps], "test": test,
                                      **({"title": (title, title)} if title else {})}}


def quiz(q, options, answer, why, code=None, run=None, expect=None):
    """answer: an option index, or a list when all listed options must be picked."""
    b = {"t": "quiz", "q": q, "options": list(options), "answer": answer, "why": _t(why)}
    if code: b["code"] = _t(code)
    if run: b["_run"] = (run, expect)
    return b
