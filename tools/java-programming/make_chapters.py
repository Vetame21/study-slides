"""Puts the "Bab N" lesson chapters into java-programming/slides.json.

Each chapter lives in chapters/chNN.py (CHAPTER = (en, id) and SLIDES = [...]). The lessons follow the
Java app's chapter sections (Liang), written the way the "Learn Java fundamentals" chat taught them:
one idea per slide, a small example with a picture of what happens, the exam trap, and ONE question.
Every test in a slide is compiled and run with the local JDK, so a wrong output can't reach a slide.
Order in slides.json: Quick summary, then Chapter 1..13 (sorted), then Mock Guru.
Run again after editing: the old lesson chapters are replaced, everything else is untouched.
Run:  python tools/java-programming/make_chapters.py
"""
import glob, importlib.util, json, os, re, sys
from jdk import build_trace, check
import anims

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "..", "..", "java-programming", "slides.json")
SUMMARY_EN = "⚡ Quick summary (Mock Guru)"
IS_LESSON = re.compile(r"^Chapter (\d+) · ")


def load(path):
    spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


lessons, used_anims = [], set()
for f in sorted(glob.glob(os.path.join(HERE, "chapters", "ch*.py"))):
    m = load(f)
    ch_en, ch_id = m.CHAPTER
    assert IS_LESSON.match(ch_en), ch_en
    # lessons/chNN.py: the slide's full lesson, written like the tutor chat (Markdown subset, see lessonText in
    # index.html), keyed by the slide's English title: ID = Indonesian, EN = English. The site shows it in place
    # of body + code; a slide without one keeps its short body.
    lp = os.path.join(HERE, "lessons", os.path.basename(f))
    les = load(lp) if os.path.exists(lp) else None
    les_en, les_id = getattr(les, "EN", {}), getattr(les, "ID", {})
    unknown = (set(les_en) | set(les_id)) - {s["title"][0] for s in m.SLIDES}
    assert not unknown, f"{lp}: no slide with the title {sorted(unknown)}"
    for k, s in enumerate(m.SLIDES, 1):
        where = f"{os.path.basename(f)} slide {k} ({s['title'][0]})"
        for t in s.get("tests", []): check(t, where)
        slide = {"chapter": ch_en, "title": s["title"][0], "tag": s["tag"]}
        if s.get("practice"): slide["practice"] = s["practice"]
        slide["body"] = s["body"][0]
        if s.get("code"): slide["code"] = s["code"]
        if s["title"][0] in les_en: slide["lesson"] = les_en[s["title"][0]].strip()
        idf = {"chapter": ch_id, "title": s["title"][1], "body": s["body"][1]}
        if s["title"][0] in les_id: idf["lesson"] = les_id[s["title"][0]].strip()
        if s.get("explain"):
            slide["explain"], idf["explain"] = s["explain"]
        if s.get("wr"):
            w = s["wr"]
            slide["wrong_right"] = {"wrong": w["wrong"], "right": w["right"], "reason": w["reason"][0]}
            idf["wrong_right_reason"] = w["reason"][1]
        q = s["qc"]
        if isinstance(q, dict):  # fill-in: accept = answers (shared list, or (en list, id list)), hint shown after a wrong try
            acc = q["accept"] if isinstance(q["accept"], tuple) else (q["accept"], q["accept"])
            slide["quick_check"] = {"q": q["q"][0], "accept": acc[0], "hint": q["hint"][0], "a": q["a"][0]}
            idf["quick_check"] = {"q": q["q"][1], "accept": acc[1], "hint": q["hint"][1], "a": q["a"][1]}
            if q.get("code"): slide["quick_check"]["code"] = idf["quick_check"]["code"] = q["code"]
            if q.get("test"):  # "what does this print?": the first accepted answer must be Java's real output
                check(dict(q["test"], expect=acc[0][0] + "\n"), where + " quick check")
        else:
            (q_en, a_en), (q_id, a_id) = q
            slide["quick_check"] = {"q": q_en, "a": a_en}
            idf["quick_check"] = {"q": q_id, "a": a_id}
            if s.get("qc_code"):
                slide["quick_check"]["code"] = idf["quick_check"]["code"] = s["qc_code"]
        if s.get("trace"):  # step-by-step run; the last step's output must be what Java really prints
            slide["trace"] = build_trace(s["trace"], where)
        anim = next((a for a, t in anims.LESSON.items() if t == s["title"][0]), None)
        if anim:  # the Java app's animation for this slide (checked in the JDK the same way)
            assert not s.get("trace"), f"{where} has its own trace, so {anim} would replace it"
            slide["trace"] = build_trace(anims.trace(anim), where + " · app animation " + anim)
            used_anims.add(anim)
        slide["id"] = idf
        lessons.append(slide)
    print(f"ok {ch_en}: {len(m.SLIDES)} slides")

assert used_anims == set(anims.LESSON), f"no slide with that title for {sorted(set(anims.LESSON) - used_anims)}"
lessons.sort(key=lambda x: int(IS_LESSON.match(x["chapter"]).group(1)))  # stable: keeps slide order inside a chapter
old = json.load(open(PATH, encoding="utf-8"))
summary = [x for x in old if x["chapter"] == SUMMARY_EN]
rest = [x for x in old if x["chapter"] != SUMMARY_EN and not IS_LESSON.match(x["chapter"])]
json.dump(summary + lessons + rest, open(PATH, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print(len(summary), "summary +", len(lessons), "lesson +", len(rest), "Mock Guru slides")
