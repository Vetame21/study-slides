"""Builds digital-logic/learn.json (the "Belajar ala tutor" decks shown by learn.js) from decks/hwN.py, one deck per homework.

Each deck file checks its own numbers, Boolean steps and K-maps with logic.py while it loads,
so one wrong answer stops the build before anything is written.
Run:  python tools/digital-logic/make_learn.py
"""
import glob, importlib.util, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "decks")]  # logic.py, and blocks.py for the deck files
OUT = os.path.join(HERE, "..", "..", "digital-logic", "learn.json")

decks = []
files = sorted(glob.glob(os.path.join(HERE, "decks", "hw*.py")), key=lambda f: int(re.search(r"hw(\d+)", f)[1]))
for f in files:
    spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    decks.append({"chapter": m.CHAPTER, "unit": "PR", "title": m.TITLE, "sub": m.SUB, "slides": m.SLIDES})
    print(f"{os.path.basename(f)}: {len(m.SLIDES)} slides checked")

json.dump(decks, open(OUT, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("wrote", os.path.relpath(OUT), "-", len(decks), "decks")
