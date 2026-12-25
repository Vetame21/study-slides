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


def tree_svg(name, tree, dy=64, gap=7):
    """Draw a tree. tree = (label, [children]); a child may be None (an empty slot keeps its place,
    so a binary node with only a right child is drawn on the right). Subtrees sit as close together as their boxes
    allow, so the drawing fits a phone (keep it at most 340 wide). Saves img/<name>.svg."""
    def width(n):
        return 34 if n is None else max(34, 8 * len(str(n[0])) + 10)

    def place(n):
        """→ boxes [(x, depth, node, parent index)] with n at x = 0, and the outline [(left, right)] per depth."""
        w, kids = width(n), [place(k) for k in (n[1] if n else [])]
        at, right = [], []
        for _, outline in kids:
            x = max((right[d] + gap - l for d, (l, _) in enumerate(outline) if d < len(right)), default=0)
            at.append(x)
            for d, (_, r) in enumerate(outline):
                right[d:d + 1] = [x + r]
        mid = (at[0] + at[-1]) / 2 if at else 0
        boxes, outline = [(0, 0, n, None)], [(-w / 2, w / 2)]
        for x, (sub, sub_outline) in zip(at, kids):
            base = len(boxes)
            boxes += [(x - mid + bx, d + 1, k, 0 if p is None else base + p) for bx, d, k, p in sub]
            for d, (l, r) in enumerate(sub_outline, 1):
                l, r = x - mid + l, x - mid + r
                outline[d:d + 1] = [(min(l, outline[d][0]), max(r, outline[d][1])) if d < len(outline) else (l, r)]
        return boxes, outline

    boxes = place(tree)[0]
    real = [(x, width(n)) for x, _, n, _ in boxes if n is not None]
    left, right = min(x - w / 2 for x, w in real), max(x + w / 2 for x, w in real)
    X, Y = lambda x: x - left + 8, lambda d: 24 + d * dy
    lines = rects = ""  # lines first so the boxes cover their ends
    for x, d, n, p in boxes:
        if n is None:
            continue
        if p is not None:
            lines += f'<line x1="{X(boxes[p][0]):.1f}" y1="{Y(d - 1) + 13}" x2="{X(x):.1f}" y2="{Y(d) - 13}" class="edge"/>'
        w = width(n)
        rects += f'<rect x="{X(x) - w / 2:.1f}" y="{Y(d) - 13}" width="{w}" height="26" rx="6" class="box"/>' + _t(X(x), Y(d) + 5, n[0])
    _save(name, right - left + 16, Y(max(b[1] for b in boxes)) + 24, lines + rects)


def table_svg(name, cells, header=None, cell_w=32, mark=()):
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
