"""Helpers for Statistics S06–S14 (see build.py).

The slide and question makers are the same as for Data Structure (tools/data-structure/dslib.py), so both
subjects write the same JSON shape. This file adds two small chart makers that use the CSS classes index.html
already styles for figures (.ax axes, .curve .c1… lines, rect.c1 bars, .cell.on shaded area, .t / .m text).
"""
import html
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data-structure"))
from dslib import S, D, Q, F, O  # noqa: E402,F401

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "statistics-probability", "img")


def _t(x, y, s, cls="t", size=13, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" font-size="{size}" text-anchor="{anchor}">{html.escape(str(s))}</text>'


def _save(name, W, H, body):
    os.makedirs(IMG, exist_ok=True)
    with open(os.path.join(IMG, name + ".svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{"".join(body)}</svg>\n')


def bars_svg(name, xs, ps, label="", mark=(), W=320, H=200):
    """A pmf as bars: xs values, ps probabilities. Bars whose x is in `mark` are coloured c4, the rest c1;
    each bar has its probability on top (3 decimals)."""
    L, R, T, Bm = 30, 10, 22, 40
    top = max(ps)
    bw = (W - L - R) / len(xs)
    body = [f'<line x1="{L}" y1="{H - Bm}" x2="{W - R}" y2="{H - Bm}" class="ax"/>']
    for i, (x, p) in enumerate(zip(xs, ps)):
        h = (H - T - Bm) * p / top
        x0 = L + i * bw + bw * 0.15
        body.append(f'<rect x="{x0:.1f}" y="{H - Bm - h:.1f}" width="{bw * 0.7:.1f}" height="{h:.1f}" '
                    f'class="{"c4" if x in mark else "c1"}"/>')
        body.append(_t(x0 + bw * 0.35, H - Bm - h - 5, f"{p:.3f}".lstrip("0"), "m", 11))
        body.append(_t(x0 + bw * 0.35, H - Bm + 16, x))
    if label:
        body.append(_t((W + L) / 2, H - 6, label, "m", 12))
    _save(name, W, H, body)


def curves_svg(name, x0, x1, curves, shade=None, ticks=(), label="", W=320, H=200, ymax=None):
    """Density curves on [x0, x1]. curves: [(f, css_class, legend_or_None)]. shade: (a, b, f) fills the area
    under f between a and b. ticks: [(x, text)] under the axis."""
    L, R, T, Bm = 14, 14, 16, 40
    n = 200
    xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
    top = ymax or max(f(x) for f, _, _ in curves for x in xs)
    X = lambda x: L + (W - L - R) * (x - x0) / (x1 - x0)  # noqa: E731
    Y = lambda y: H - Bm - (H - T - Bm) * min(y, top) / top  # noqa: E731
    body = []
    if shade:
        a, b, f = shade
        pts = [a + (b - a) * i / 80 for i in range(81)]
        d = f"M{X(a):.1f},{Y(0):.1f} " + " ".join(f"L{X(x):.1f},{Y(f(x)):.1f}" for x in pts) + f" L{X(b):.1f},{Y(0):.1f} Z"
        body.append(f'<path d="{d}" class="cell on"/>')
    body.append(f'<line x1="{L}" y1="{Y(0):.1f}" x2="{W - R}" y2="{Y(0):.1f}" class="ax"/>')
    ly = T + 4
    for f, cls, leg in curves:
        d = "M" + " L".join(f"{X(x):.1f},{Y(f(x)):.1f}" for x in xs)
        body.append(f'<path d="{d}" class="curve {cls}"/>')
        if leg:
            body.append(_t(W - R, ly, leg, cls + " lbl", 12, "end"))
            ly += 16
    for i, (x, s) in enumerate(ticks):
        # two labels that would touch (e.g. "median" and "mean 2") lean away from each other
        near = lambda j: 0 <= j < len(ticks) and abs(X(ticks[j][0]) - X(x)) < 3.3 * (len(ticks[j][1]) + len(s)) + 4  # noqa: E731
        lean = "start" if near(i - 1) else "end" if near(i + 1) else "middle"
        dx = {"start": -3, "end": 3, "middle": 0}[lean]
        body.append(f'<line x1="{X(x):.1f}" y1="{Y(0):.1f}" x2="{X(x):.1f}" y2="{Y(0) + 5:.1f}" class="ax"/>')
        body.append(_t(X(x) + dx, Y(0) + 18, s, "t", 12, lean))
    if label:
        body.append(_t((W + L) / 2, H - 6, label, "m", 12))
    _save(name, W, H, body)


def normal_pdf(m=0.0, s=1.0):
    return lambda x: math.exp(-((x - m) / s) ** 2 / 2) / (s * math.sqrt(2 * math.pi))


def gamma_pdf(a, b):
    return lambda x: 0.0 if x <= 0 else x ** (a - 1) * math.exp(-x / b) / (math.gamma(a) * b ** a)
