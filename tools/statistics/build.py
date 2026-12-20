"""Build Statistics S06–S14 into statistics-probability/slides.json and quiz.json.

Run: python tools/statistics/build.py

S01–S05 in those files are hand-written and are kept exactly as they are; this script only replaces the chapters
it owns (so running it twice gives the same result). It also draws the SVG figures into statistics-probability/img/.
"""
import importlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.join(HERE, "..", "..", "statistics-probability")
CHAPTERS = [importlib.import_module(f"s{n:02d}") for n in range(6, 15)]


def save(name, data):
    # Same layout as the hand-written S01–S05: {"en": …, "id": …} pairs on one line, and the file keeps its own
    # final newline (or lack of one), so S01–S05 stay byte-identical and git diffs show only S06–S14.
    path = os.path.join(ROOT, name)
    with open(path, encoding="utf-8", newline="") as f:
        ends_nl = f.read().endswith("\n")
    s = json.dumps(data, ensure_ascii=False, indent=2)
    s = PAIR.sub(r"{ \1, \2 }", s)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(s + ("\n" if ends_nl else ""))


PAIR = re.compile(r'\{\n\s*("en": "(?:[^"\\]|\\.)*"),\n\s*("id": "(?:[^"\\]|\\.)*")\n\s*\}')


SUP = dict(zip("⁰¹²³⁴⁵⁶⁷⁸⁹ⁿˣʳ⁻⁺ᵇ", "0123456789nxr-+b"))
SUB = dict(zip("₀₁₂₃₄₅₆₇₈₉ᵢₙₐ", "0123456789ina"))
SYM = {"μ": r"\mu ", "σ": r"\sigma ", "Σ": r"\sum ", "λ": r"\lambda ", "α": r"\alpha ", "β": r"\beta ", "ρ": r"\rho ",
       "η": r"\eta ", "Φ": r"\Phi ", "Γ": r"\Gamma ", "π": r"\pi ", "ν": r"\nu ", "θ": r"\theta ", "∫": r"\int ",
       "≤": r"\le ", "≥": r"\ge ", "≈": r"\approx ", "≠": r"\ne ", "·": r"\cdot ", "×": r"\times ", "−": "-", "∞": r"\infty ",
       "→": r"\to ", "~": r"\sim ", "⇒": r"\Rightarrow ", "∈": r"\in ", "…": r"\dots ", "′": "'", "%": r"\%",
       "x̄": r"\bar x ", "x̃": r"\tilde x ", "X̄": r"\bar X ", "Ȳ": r"\bar Y ", "μ̃": r"\tilde\mu "}


def tex(m):
    """Turn a formula written with Unicode (μ, σ², √n, e^(−λx), C(n, x)) into LaTeX for KaTeX."""
    # μX, σY, σX̄ written next to each other mean a subscript: μ_X
    m = re.sub("([μσpf])(X̄|Ȳ|X|Y)(?![a-z])", lambda g: SYM.get(g.group(1), g.group(1)).strip() + "_{" + SYM.get(g.group(2), g.group(2)).strip() + "}", m)
    for a in ("x̄", "x̃", "X̄", "Ȳ", "μ̃"):
        m = m.replace(a, SYM[a])
    m = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹ⁿˣʳ⁻⁺ᵇ]+", lambda g: "^{" + "".join(SUP[c] for c in g.group()) + "}", m)
    m = re.sub(r"[₀₁₂₃₄₅₆₇₈₉ᵢₙₐ]+", lambda g: "_{" + "".join(SUB[c] for c in g.group()) + "}", m)

    def group(s, i, open_, close):  # s[i] == open_: return (inside, index after the matching close)
        depth = 0
        for j in range(i, len(s)):
            depth += (s[j] == open_) - (s[j] == close)
            if depth == 0:
                return s[i + 1:j], j + 1
        return s[i + 1:], len(s)

    m = re.sub(r"\b(ln|max|min|exp)\b", r"\\\1 ", m)
    m = re.sub(r"\bS(xx|yy|xy)\b", r"S_{\1}", m)
    m = re.sub(r"\b(Bin|Cov|Var|iid)\b", r"\\mathrm{\1}", m)
    out, i = "", 0
    while i < len(m):
        c = m[i]
        if c in "^√" and i + 1 < len(m) and m[i + 1] == "(":
            inner, i = group(m, i + 1, "(", ")")
            out += ("^{" if c == "^" else r"\sqrt{") + tex(inner) + "}"
            continue
        if c == "√":
            g = re.match(r"(?:[0-9.]+|[A-Za-zμσλ])(?:\^\{[^}]*\})?", m[i + 1:])
            if g:
                out += r"\sqrt{" + tex(g.group()) + "}"
                i += 1 + len(g.group())
                continue
        out += SYM.get(c, c)
        i += 1
    return out


# Finding formulas inside running text (EN and ID), so they get the math font without $…$ in the sources.
# A run is made of math characters and short "math words" (x, np, ln, Bin, …); an ordinary word ends it.
MATHCH = "0-9A-Za-z\u0300-\u036f\u0370-\u03ff⁰¹²³⁴⁵⁶⁷⁸⁹ⁿˣʳ⁻⁺ᵇ₀-₉ᵢₙₐ+\\-−×·/=<>≤≥≈≠~^()\\[\\]|!′'.,;_ ∞→⇒∈∫∬Σ√…"
RUN = re.compile("[" + MATHCH + "]+")
WORDS = {"Sxx", "Syy", "Sxy", "ln", "Bin", "Cov", "max", "min", "exp", "Var", "dx", "dy", "nb", "iid"}
STOP = {"of", "is", "to", "if", "or", "by", "at", "in", "on", "as", "an", "be", "it", "no", "so", "up", "we", "do",
        "di", "ke", "ya"}
TRIGGER = re.compile("[=<>≤≥≈≠~^Σ√∫∬\u0370-\u03ff\u0304\u0303⁰¹²³⁴⁵⁶⁷⁸⁹ⁿˣʳ⁻⁺ᵇ₀-₉ᵢₙₐ]|[A-Za-z]\\(")


def _pieces(run):
    """Split a candidate run at ordinary words and at ", " / "; " outside brackets; yield (text, is_math)."""
    out, cur, depth = [], "", 0
    for tok in re.split("(e\\.g\\.|i\\.e\\.|[A-Za-z\u0300-\u036f]+|[,;.] |[()\\[\\]])", run):
        word = re.sub("[\u0300-\u036f]", "", tok)
        depth += tok in "([" and tok != ""
        depth -= tok in ")]" and tok != ""
        if tok in (", ", "; ", ". ") and depth <= 0:
            out += [(cur, True), (tok, False)]
            cur = ""
        elif tok in ("e.g.", "i.e.") or word.isalpha() and not (len(word) == 1 or word in WORDS or (len(word) == 2 and word.lower() not in STOP)):
            out += [(cur, True), (tok, False)]
            cur = ""
        else:
            cur += tok
    return out + [(cur, True)]


def _wrap(seg):
    core = seg.strip(" .,;'′")
    while core and (core[-1] in "( .,;" or core[0] in ") .,;"):  # a bracket that belongs to the words around it
        core = core[:-1] if core[-1] in "( .,;" else core[1:]
    if not core:
        return seg
    lead = seg[:seg.index(core)]
    tail = seg[len(lead) + len(core):]
    ok = (TRIGGER.search(core) and core.count("(") == core.count(")") and core.count("[") == core.count("]"))
    if not ok:
        return seg
    return lead + "$" + decimal_commas(tex(core).strip()) + "$" + tail


def decimal_commas(m):
    """Indonesian 4,57 is one number: write 4{,}57 so KaTeX adds no space. Inside brackets, as in C(7,3), it is a list."""
    out, depth = "", 0
    for i, c in enumerate(m):
        depth += c in "([{" and not (c == "{" and m[i - 1:i] == "^")
        depth -= c in ")]}" and depth > 0
        out += "{,}" if c == "," and depth == 0 and m[i - 1:i].isdigit() and m[i + 1:i + 2].isdigit() else c
    return out


def auto_math(text):
    if "$" in text:  # written by hand: keep it
        return re.sub(r"\$([^$]+)\$", lambda g: "$" + tex(g.group(1)).strip() + "$", text)
    out, last = "", 0
    for m in RUN.finditer(text):
        out += text[last:m.start()] + "".join(_wrap(t) if is_m else t for t, is_m in _pieces(m.group()))
        last = m.end()
    return out + text[last:]


def texify(x):
    """Formulas in slide and quiz text get the math font: the site typesets $…$ (subject has math: true)."""
    if isinstance(x, str):
        return auto_math(x)
    if isinstance(x, list):
        return [texify(v) for v in x]
    if isinstance(x, dict):
        return {k: (v if k in ("formula", "src", "source", "accept", "title", "tag", "images", "chapter") else texify(v))
                for k, v in x.items()}
    return x


def main():
    for m in CHAPTERS:
        if hasattr(m, "figures"):
            m.figures()

    # S01–S05 were written by hand; their text lives in s01-s05.json and gets the same math font here. A slide or
    # question whose text changed keeps its old identity in "key", so bookmarks and progress on the site stay.
    with open(os.path.join(HERE, "s01-s05.json"), encoding="utf-8") as f:
        hand = json.load(f)
    slides = []
    for s in hand["slides"]:
        t = texify(s)
        if t["quick_check"]["q"] != s["quick_check"]["q"]:
            t["key"] = [s["title"], s["quick_check"]["q"]]
        slides.append(t)
    for m in CHAPTERS:
        for s in m.SLIDES:
            s = {"chapter": m.CHAPTER[0], **texify(s)}
            s["id"] = {"chapter": m.CHAPTER[1], **s["id"]}
            slides.append(s)

    new = [{"chapter": {"en": m.QUIZ_CHAPTER[0], "id": m.QUIZ_CHAPTER[1]}, "questions": texify(m.QUIZ)} for m in CHAPTERS]
    quiz = []
    for c in hand["quiz"]:
        qs = []
        for q in c["questions"]:
            t = texify(q)
            old = [q["q"], q.get("code", ""), q.get("options") or q.get("accept") or ""]
            if [t["q"], t.get("code", ""), t.get("options") or t.get("accept") or ""] != old:
                t["key"] = old
            qs.append(t)
        quiz.append({**c, "questions": qs})
    quiz += new

    # the site identifies a slide by title + quick-check question, and a question by its text + options
    ids = [json.dumps(s.get("key") or [s["title"], s["quick_check"]["q"]], ensure_ascii=False) for s in slides]
    dup = {x for x in ids if ids.count(x) > 1}
    assert not dup, f"duplicate slide ids: {dup}"
    qs = [json.dumps(q.get("key") or [q["q"], q.get("code", ""), q.get("options") or q.get("accept") or ""],
                     ensure_ascii=False) for c in quiz for q in c["questions"]]
    assert len(qs) == len(set(qs)), "duplicate quiz questions"
    for c in quiz:
        for q in c["questions"]:
            if "options" in q:
                assert 0 <= q["answer"] < len(q["options"]), q["q"]["en"]
    for s in slides:
        for im in s.get("images", []):
            assert os.path.exists(os.path.join(ROOT, im["src"])), im["src"]

    save("slides.json", slides)
    save("quiz.json", quiz)
    print(f"slides: {len(slides)}  quiz chapters: {len(quiz)}  questions: {sum(len(c['questions']) for c in quiz)}")
    for m in CHAPTERS:
        print(f"  {m.CHAPTER[0]}: {len(m.SLIDES)} slides, {len(m.QUIZ)} questions")


if __name__ == "__main__":
    main()
