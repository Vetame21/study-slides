"""Builds digital-logic/lecture.json (the Lectures, one tutor-style deck per textbook chapter, shown by learn.js)
from lectures/chN.py, and digital-logic/lecture.en.json (English) from lectures/en/chN.py.

The decks use the same blocks as the homework decks (decks/blocks.py) and may borrow their checked helpers
(decks/hw1.py, decks/common.py, ...); every number, Boolean step and K-map is checked while the deck loads,
so one wrong example stops the build before anything is written.
Run:  python tools/digital-logic/make_lecture.py
"""
import glob, importlib.util, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DECKS = os.path.join(HERE, "decks")
OUT = os.path.join(HERE, "..", "..", "digital-logic", "lecture.json")
OUT_EN = os.path.join(HERE, "..", "..", "digital-logic", "lecture.en.json")
SHARED = ("blocks", "common", "common_en", "hw1", "hw2", "hw3", "hw4", "hw5", "hw6", "hw7", "hw8")


def build(folder, paths, unit, out):
    for m in SHARED: sys.modules.pop(m, None)          # the English decks must get decks/en/hw1.py, not the Indonesian one
    sys.path[:0] = paths
    decks = []
    files = sorted(glob.glob(os.path.join(folder, "ch*.py")), key=lambda f: int(re.search(r"ch(\d+)", f)[1]))
    for f in files:
        spec = importlib.util.spec_from_file_location("lecture_" + os.path.basename(f)[:-3], f)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        decks.append({"chapter": m.CHAPTER, "unit": unit, "title": m.TITLE, "sub": m.SUB, "slides": m.SLIDES})
        print(f"{os.path.relpath(f, HERE)}: {len(m.SLIDES)} slides checked")
    del sys.path[:len(paths)]
    json.dump(decks, open(out, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    print("wrote", os.path.relpath(out), "-", len(decks), "decks")


build(os.path.join(HERE, "lectures"), [HERE, DECKS], "Bab", OUT)
build(os.path.join(HERE, "lectures", "en"), [HERE, os.path.join(DECKS, "en"), DECKS], "Ch", OUT_EN)
