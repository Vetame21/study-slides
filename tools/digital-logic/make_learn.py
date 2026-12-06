"""Builds digital-logic/learn.json (the "Belajar ala tutor" decks shown by learn.js) from decks/hwN.py, one deck per homework,
and digital-logic/learn.en.json (the English decks) from decks/en/hwN.py.

Each deck file checks its own numbers, Boolean steps and K-maps with logic.py while it loads,
so one wrong answer stops the build before anything is written.
Run:  python tools/digital-logic/make_learn.py
"""
import glob, importlib.util, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "decks"), os.path.join(HERE, "decks", "en")]  # logic.py; blocks.py and common(_en).py for the decks
OUT = os.path.join(HERE, "..", "..", "digital-logic", "learn.json")
OUT_EN = os.path.join(HERE, "..", "..", "digital-logic", "learn.en.json")

def build(folder, unit, out):
    decks = []
    files = sorted(glob.glob(os.path.join(folder, "hw*.py")), key=lambda f: int(re.search(r"hw(\d+)", f)[1]))
    for f in files:
        spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        decks.append({"chapter": m.CHAPTER, "unit": unit, "title": m.TITLE, "sub": m.SUB, "slides": m.SLIDES})
        print(f"{os.path.relpath(f, HERE)}: {len(m.SLIDES)} slides checked")
    json.dump(decks, open(out, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    print("wrote", os.path.relpath(out), "-", len(decks), "decks")


build(os.path.join(HERE, "decks"), "PR", OUT)            # Indonesian, the main decks
build(os.path.join(HERE, "decks", "en"), "HW", OUT_EN)   # English twins; learn.js falls back to Indonesian for homeworks without one
