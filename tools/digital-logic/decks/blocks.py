"""Building blocks for the Digital Logic tutor decks (decks/hwN.py). make_learn.py turns them into digital-logic/learn.json.

Same block types as the Java decks (learn.js draws them), plus:
  steps(...)  a step-by-step player (the Java "trace" box): one line lights up per step, with values and the result so far
  kmap(...)   an animated K-map: the 1s fill in, then each group lights up and adds its term
  demo(name)  an interactive widget from demos.js
  circuit / mux / pla / fsm / wave   clickable gate network, multiplexer, PLA, state machine and timing diagram
Text is the lesson Markdown subset (**bold**, `code`, - lists, | tables |).
The numbers and expressions on a slide are checked with logic.py inside the deck file itself.
"""
import os
from textwrap import dedent


def _t(s): return dedent(s).strip("\n")


def slide(title, *blocks): return {"title": title, "blocks": [b for b in blocks if b]}
def section(title, sub): return {"title": title, "kind": "section", "sub": sub, "blocks": []}
def md(s): return {"t": "md", "md": _t(s)}
def tutor(s): return {"t": "tutor", "md": _t(s)}
def trap(s): return {"t": "trap", "md": _t(s)}
def goals(*items): return {"t": "goals", "items": list(items)}
def cards(*items): return {"t": "cards", "items": [{"title": a, "text": b} for a, b in items]}
def flow(*items): return {"t": "flow", "items": list(items)}
def code(src, label=None): return {"t": "code", "code": _t(src), **({"label": label} if label else {})}
def demo(name): return {"t": "demo", "demo": name}


SUBJECT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "digital-logic")


def figure(src, caption=None):
    """An image from the subject folder, e.g. figure("img/hw/hw7-state-machine.png"). The build stops if the file is missing."""
    assert os.path.isfile(os.path.join(SUBJECT_DIR, src)), f"figure not found: digital-logic/{src}"
    return {"t": "figure", "src": src, **({"caption": caption} if caption else {})}


HEADS = {"label": ("▶ Step by step", "▶ Langkah demi langkah"), "vars": ("Values", "Nilai"), "out": ("Result so far", "Hasil sejauh ini")}


def steps(lines, plan, title=None):
    """lines: the text shown on the left, one per row. plan: (row, [[name, value], ...], result so far, note)."""
    rows = _t(lines).split("\n")
    out = []
    for row, vals, res, note in plan:
        assert 1 <= row <= len(rows), f"step points at row {row}, there are {len(rows)}"
        out.append({"line": row, "vars": [[str(a), str(b)] for a, b in vals], "out": res, "note": {"en": note, "id": note}})
    t = {"code": "\n".join(rows), "steps": out, "heads": {k: {"en": v[0], "id": v[1]} for k, v in HEADS.items()}}
    if title: t["title"] = {"en": title, "id": title}
    return {"t": "trace", "trace": t}


def kmap(names, on, dc, groups, title=None, note=None):
    """groups: [(cells, term, note)], already checked with logic.check_kmap."""
    b = {"t": "kmap", "vars": list(names), "on": sorted(on), "dc": sorted(dc),
         "groups": [{"cells": sorted(c), "term": t, "note": n} for c, t, n in groups]}
    if title: b["title"] = title
    if note: b["note"] = note
    return b


def quiz(q, options, answer, why, code=None):
    """answer: an option index, or a list when all listed options must be picked."""
    b = {"t": "quiz", "q": q, "options": list(options), "answer": answer, "why": _t(why)}
    if code: b["code"] = _t(code)
    return b


def circuit(inputs, gates, outputs, start, title=None, notes=None):
    """Clickable gate network (lxCircuit). gates: [(name, type, [ins], out)], checked with logic.check_circuit by the deck."""
    b = {"t": "circuit", "inputs": list(inputs), "outputs": list(outputs), "start": dict(start),
         "gates": [{"name": n, "type": t, "ins": list(i), "out": o} for n, t, i, o in gates]}
    if title: b["title"] = title
    if notes: b["notes"] = notes
    return b


def mux(names, sel, data, on, title=None):
    """Clickable multiplexer (lxMux); on = the function's minterms, so each input shows ✓ when Y = F."""
    return {"t": "mux", "vars": list(names), "sel": list(sel), "data": list(data), "on": sorted(on), **({"title": title} if title else {})}


def pla(inputs, outputs, terms, title=None):
    """PLA, one product term per step (lxPla). terms: (name, text, {var: 1|0}, [outputs], note)."""
    return {"t": "pla", "inputs": list(inputs), "outputs": list(outputs), **({"title": title} if title else {}),
            "terms": [{"name": n, "text": t, "lits": l, "outs": o, "note": nt} for n, t, l, o, nt in terms]}


def fsm(states, input_name, cols, table, start, seq, title=None, notes=None):
    """State machine, one clock per step (lxFsm). table: {state: {input: [next, z]}}."""
    b = {"t": "fsm", "states": [list(s) for s in states], "inputName": input_name, "cols": list(cols), "table": table, "start": start, "seq": list(seq)}
    if title: b["title"] = title
    if notes: b["notes"] = notes
    return b


def wave(cols, signals, notes, title=None):
    """Timing diagram, one clock per step (lxWave). signals: [(name, [values])]."""
    return {"t": "wave", "cols": list(cols), "signals": [{"name": n, "vals": list(v)} for n, v in signals], "notes": list(notes), **({"title": title} if title else {})}
