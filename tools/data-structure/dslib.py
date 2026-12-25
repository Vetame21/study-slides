"""Helpers for the Data Structure chapters 4–11 and the exam review (see build.py).

Every text is a pair (english, indonesian). S() makes a slide and Q() / F() / O() make quiz questions,
in the same JSON shape as the hand-written chapters 1–3 in data-structure/slides.json and quiz.json.
tree_svg() and table_svg() draw small figures with the CSS classes index.html already styles.
"""
import html
import os

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data-structure", "img")


def S(tag, title, body, check, code=None, explain=None, formula=None, wr=None, images=None):
    """A slide. title/body/explain: (en, id). check: ((q_en, a_en), (q_id, a_id)).
    wr: (wrong, right, (reason_en, reason_id)). images: [(file, (caption_en, caption_id))]."""
    (qe, ae), (qi, ai) = check
    s = {"title": title[0], "tag": tag, "body": body[0], "quick_check": {"q": qe, "a": ae}}
    t = {"title": title[1], "body": body[1], "quick_check": {"q": qi, "a": ai}}
    if code:
        s["code"] = code
    if formula:
        s["formula"] = formula
    if explain:
        s["explain"], t["explain"] = explain
    if wr:
        s["wrong_right"] = {"wrong": wr[0], "right": wr[1], "reason": wr[2][0]}
        t["wrong_right_reason"] = wr[2][1]
    if images:
        s["images"] = [{"src": "img/" + f, "caption": {"en": c[0], "id": c[1]}} for f, c in images]
    s["id"] = t
    return s


def D(tag, title, core, analogy, example, why, check, **kw):
    """A two-layer slide: a 1–2 sentence core as the body, and the depth in the Explain box:
    an everyday analogy, a small worked example, and why it works. Each part is (en, id); analogy may be None."""
    parts = [("Analogy: ", "Analogi: ", analogy), ("Example: ", "Contoh: ", example), ("Why: ", "Kenapa: ", why)]
    en = "\n\n".join(le + p[0] for le, _, p in parts if p)
    ind = "\n\n".join(li + p[1] for _, li, p in parts if p)
    return S(tag, title, core, check, explain=(en, ind), **kw)


def _pair(x):
    return {"en": x[0], "id": x[1]}


def Q(source, q, options, answer, why, code=None):
    """Multiple choice. options: list of (en, id) or plain strings (same in both languages)."""
    opts = [_pair(o) if isinstance(o, tuple) else {"en": o, "id": o} for o in options]
    out = {"source": source, "q": _pair(q), "options": opts, "answer": answer, "why": _pair(why)}
    if code:
        out["code"] = code
    return out


def F(source, q, accept, why, code=None, key=None):
    """Typed answer; spaces and punctuation are ignored when checking. key: the old [q, code, accept] of a reworded
    question, so its saved progress stays."""
    out = {"source": source, "q": _pair(q), "accept": accept, "why": _pair(why)}
    if code:
        out["code"] = code
    if key:
        out["key"] = key
    return out


def O(source, q, model, code=None):
    """Open answer: the student writes freely, then compares with the model answer (not scored)."""
    out = {"source": source, "q": _pair(q), "model": _pair(model)}
    if code:
        out["code"] = code
    return out


# ---------------------------------------------------------------- figures

def _t(x, y, s, cls="t", size=14):
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" font-size="{size}" text-anchor="middle">{html.escape(str(s))}</text>'


def tree_svg(name, tree, box_w=None, dy=64, gap=14):
    """Draw a tree. tree = (label, [children]); a child may be None (an empty slot keeps its place,
    so a binary node with only a right child is drawn on the right). Saves img/<name>.svg."""
    def width(n):
        if n is None:
            return bw
        kids = n[1]
        return max(bw, sum(width(k) for k in kids) + gap * (len(kids) - 1)) if kids else bw

    def labels(n):
        return [] if n is None else [n[0]] + [l for k in n[1] for l in labels(k)]

    bw = box_w or max(34, 9 * max(len(str(l)) for l in labels(tree)) + 14)
    parts, depth = [], [0]

    def place(n, x0, d):
        w = width(n)
        cx, cy = x0 + w / 2, 24 + d * dy
        depth[0] = max(depth[0], d)
        if n is None:
            return None
        x = x0 + (w - (sum(width(k) for k in n[1]) + gap * (len(n[1]) - 1))) / 2 if n[1] else x0
        for k in n[1]:
            kw = width(k)
            if k is not None:
                kx = place(k, x, d + 1)
                parts.append(f'<line x1="{cx:.1f}" y1="{cy + 13:.1f}" x2="{kx:.1f}" y2="{cy + dy - 13:.1f}" class="edge"/>')
            x += kw + gap
        parts.append(f'<rect x="{cx - bw / 2:.1f}" y="{cy - 13:.1f}" width="{bw}" height="26" rx="6" class="box"/>')
        parts.append(_t(cx, cy + 5, n[0]))
        return cx

    W = width(tree) + 16
    place(tree, 8, 0)
    H = 24 + depth[0] * dy + 24
    # edges first so the boxes cover their ends
    body = "".join(p for p in parts if p.startswith("<line")) + "".join(p for p in parts if not p.startswith("<line"))
    _save(name, W, H, body)


def table_svg(name, cells, header=None, cell_w=52, mark=()):
    """A row of cells with index numbers above (a hash table or an array). mark: indexes drawn as 'found'."""
    header = header if header is not None else list(range(len(cells)))
    W, H = 16 + cell_w * len(cells), 74
    body = ""
    for i, c in enumerate(cells):
        x = 8 + i * cell_w
        cls = "box found" if i in mark else ("box empty" if c in ("", None) else "box")
        body += f'<rect x="{x}" y="28" width="{cell_w}" height="34" class="{cls}"/>'
        body += _t(x + cell_w / 2, 20, header[i], "m", 12)
        if c not in ("", None):
            body += _t(x + cell_w / 2, 50, c)
    _save(name, W, H, body)


def _save(name, W, H, body):
    os.makedirs(IMG, exist_ok=True)
    with open(os.path.join(IMG, name + ".svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}">{body}</svg>\n')


def B(n):
    """A binary tree written as nested tuples (label, left, right) → tree_svg format."""
    if n is None:
        return None
    if isinstance(n, str) or isinstance(n, int):
        return (n, [])
    label, l, r = n
    kids = [B(l), B(r)]
    return (label, kids if any(k is not None for k in kids) else [])
