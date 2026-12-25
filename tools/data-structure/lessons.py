"""Beginner explanations for every Data Structure slide, read from lessons/*.txt and added by build.py.

A slide keeps its title, body, code, formula, quick check and old explanation word for word. This only wraps them in a
"lesson" (the format the Java chapters use): an everyday picture, the slide's own text, then small steps for someone
who has never seen the topic, the old explanation, and one line to remember.

    === Slide title (English)
    @img file.svg | English caption | Indonesian caption      (optional)
    @demo name                                               (optional)
    id:
    everyday picture      (empty = use the slide's own "Analogy")
    ~
    small steps
    ~
    one line to remember
    en:
    ...the same three parts in English
"""
import glob
import os

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lessons")
TEXT = {
    "en": dict(picture="Picture this", idea="The idea", steps="Step by step [ADDED]", more="Example and why", gist="Remember",
               analogy="Analogy: ", labels=("Example: ", "Why: ")),
    "id": dict(picture="Bayangin", idea="Intinya", steps="Pelan-pelan [ADDED]", more="Contoh dan alasannya", gist="Ingat",
               analogy="Analogi: ", labels=("Contoh: ", "Kenapa: ")),
}


def load():
    out = {}
    for path in sorted(glob.glob(os.path.join(HERE, "*.txt"))):
        with open(path, encoding="utf-8") as f:
            text = f.read()
        for block in ("\n" + text).split("\n=== ")[1:]:
            title, rest = block.split("\n", 1)
            head, rest = rest.split("id:\n", 1) if not rest.startswith("id:\n") else ("", rest[4:])
            idn, en = rest.split("\nen:\n", 1)
            item = {"images": []}
            for line in head.strip().split("\n"):
                if line.startswith("@demo "):
                    item["demo"] = line[6:].strip()
                elif line.startswith("@img "):
                    src, cen, cid = (p.strip() for p in line[5:].split(" | "))
                    item["images"].append({"src": "img/" + src, "caption": {"en": cen, "id": cid}})
            for lang, part in (("id", idn), ("en", en)):
                parts = [p.strip() for p in ("\n" + part + "\n").split("\n~\n")]
                assert len(parts) == 3 and parts[1] and parts[2], f"{title} ({lang}): need picture ~ steps ~ remember"
                item[lang] = parts
            assert title not in out, f"written twice: {title}"
            out[title] = item
    return out


def compose(lang, item, s, t):
    """s = the slide (code), t = its text in this language (s itself or s['id'])."""
    x = TEXT[lang]
    picture, steps, gist = item[lang]
    old = (t.get("explain") or "").split("\n\n") if t.get("explain") else []
    if not picture:
        assert old and old[0].startswith(x["analogy"]), f"{s['title']}: no picture"
        picture = old.pop(0)[len(x["analogy"]):]
    elif old and old[0].startswith(x["analogy"]):
        raise AssertionError(f"{s['title']}: has its own analogy")
    out = [f"**{x['picture']}:** {picture}", f"## {x['idea']}", t["body"]]
    if s.get("code"):
        out.append("```\n" + s["code"] + "\n```")
    out += [f"## {x['steps']}", steps]
    if old:
        out.append(f"## {x['more']}")
        for p in old:
            for label in x["labels"]:
                if p.startswith(label):
                    p = f"**{label.strip()}** {p[len(label):]}"
            out.append(p)
    out.append(f"> **{x['gist']}:** {gist}")
    return "\n\n".join(out)


def apply(slides):
    items = load()
    missing = [s["title"] for s in slides if s["title"] not in items]
    extra = set(items) - {s["title"] for s in slides}
    assert not missing and not extra, f"no lesson for {missing}; no slide for {extra}"
    for s in slides:
        item = items[s["title"]]
        s["lesson"] = compose("en", item, s, s)
        s["id"]["lesson"] = compose("id", item, s, s["id"])
        if item["images"]:
            have = {i["src"] for i in item["images"]}
            s["images"] = [i for i in s.get("images", []) if i["src"] not in have] + item["images"]
        if "demo" in item:
            s["demo"] = item["demo"]
