"""Beginner explanations for every Data Structure slide, read from lessons/*.txt and added by build.py.

A slide keeps its title, body, code, formula, quick check and old explanation word for word. This only wraps them in a
"lesson" (the format the Java chapters use): the slide's own text and, right under it in the same section, small steps for
someone who has never seen the topic (marked [ADDED]); then the old explanation and one line to remember. Keep the steps
short: don't repeat the body, the old explanation or the figure. The old "Analogy" is not shown.

    === Slide title (English)
    @img file.svg | English caption | Indonesian caption      (optional)
    @demo name                                               (optional)
    @skip example                                            (optional: hide the old "Example", the steps already do it)
    id:
    small steps
    ~
    one line to remember
    en:
    ...the same two parts in English
"""
import glob
import os

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lessons")
TEXT = {
    "en": dict(idea="The idea, step by step", detail="In detail:", more="Example and why", why="Why", gist="Remember",
               analogy="Analogy: ", labels=("Example: ", "Why: ")),
    "id": dict(idea="Intinya, pelan-pelan", detail="Rinciannya:", more="Contoh dan alasannya", why="Alasannya", gist="Ingat",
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
                elif line.strip() == "@skip example":
                    item["skip"] = True
                elif line.startswith("@img "):
                    src, cen, cid = (p.strip() for p in line[5:].split(" | "))
                    item["images"].append({"src": "img/" + src, "caption": {"en": cen, "id": cid}})
            for lang, part in (("id", idn), ("en", en)):
                parts = [p.strip() for p in ("\n" + part + "\n").split("\n~\n")]
                assert len(parts) == 2 and all(parts), f"{title} ({lang}): need steps ~ remember"
                item[lang] = parts
            assert title not in out, f"written twice: {title}"
            out[title] = item
    return out


def compose(lang, item, s, t):
    """s = the slide (code), t = its text in this language (s itself or s['id'])."""
    x = TEXT[lang]
    steps, gist = item[lang]
    old = t["explain"].split("\n\n") if t.get("explain") else []
    example, why = x["labels"]
    old = [p for p in old if not p.startswith(x["analogy"])]
    if item.get("skip"):
        assert any(p.startswith(example) for p in old), f"{s['title']}: no example to skip"
        old = [p for p in old if not p.startswith(example)]
    out = [f"## {x['idea']}", t["body"]]
    if s.get("code"):
        out.append("```\n" + s["code"] + "\n```")
    # everything after this mark is ours, not the slide's
    listy = steps[0] in "|#" or steps.startswith(("- ", "1. ", "```"))
    out.append(f"**[ADDED] {x['detail']}**\n\n{steps}" if listy else f"**[ADDED]** {steps}")
    if old:
        only_why = all(p.startswith(why) for p in old)
        out.append(f"## {x['why'] if only_why else x['more']}")
        for p in old:
            if only_why:
                p = p[len(why):]
                p = p[0].upper() + p[1:]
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
