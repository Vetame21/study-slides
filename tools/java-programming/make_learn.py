"""Builds java-programming/learn.json (the "Belajar ala tutor" decks shown by learn.js) from decks/chNN.py,
and java-programming/learn.en.json (the English decks) from decks/en/chNN.py.

Every snippet marked with run= is compiled and run with the local JDK first, and must print exactly its shown
output (or its expect=); every trace must end with Java's real output. One wrong snippet stops the build.
Run:  python tools/java-programming/make_learn.py
"""
import glob, importlib.util, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "decks")]  # jdk.py, and blocks.py for the deck files
import jdk  # noqa: E402

OUT = os.path.join(HERE, "..", "..", "java-programming", "learn.json")
OUT_EN = os.path.join(HERE, "..", "..", "java-programming", "learn.en.json")


def test_of(run, src):
    if run is True: return {"main": src}
    if run == "full": return {"full": src}
    return dict(run)


def checked(item, where):
    """Runs an item's _run (if any) and returns the item without it."""
    item = dict(item)
    if "_run" in item:
        run, expect = item.pop("_run")
        if expect is None:
            if "out" not in item: sys.exit(f"{where}: run= needs out= or expect=")
            expect = item["out"] + "\n"
        jdk.check(dict(test_of(run, item["code"]), expect=expect), where)
    return item


def build(folder, out):
    decks = []
    for f in sorted(glob.glob(os.path.join(folder, "ch*.py"))):
        spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        slides = []
        for n, s in enumerate(m.SLIDES, 1):
            blocks = []
            for k, b in enumerate(s["blocks"], 1):
                where = f"{os.path.relpath(f, HERE)} slide {n} ({s['title']}) block {k}"
                if b["t"] == "trace":
                    blocks.append({"t": "trace", "trace": jdk.build_trace(b["_trace"], where)})
                elif b["t"] == "compare":
                    blocks.append({"t": "compare", "items": [checked(x, where + f" side {j}") for j, x in enumerate(b["items"], 1)]})
                else:
                    blocks.append(checked(b, where))
            slides.append(dict(s, blocks=blocks))
        decks.append({"chapter": m.CHAPTER, "title": m.TITLE, "sub": m.SUB, "slides": slides})
        print(f"{os.path.relpath(f, HERE)}: {len(slides)} slides checked")
    json.dump(decks, open(out, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    print("wrote", os.path.relpath(out), "-", len(decks), "chapters")


build(os.path.join(HERE, "decks"), OUT)            # Indonesian, the main decks
build(os.path.join(HERE, "decks", "en"), OUT_EN)   # English twins; learn.js falls back to Indonesian for chapters without one
