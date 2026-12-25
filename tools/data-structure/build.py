"""Build Data Structure chapters 4–7, 9–11 and the exam review into data-structure/slides.json and quiz.json.

Run: python tools/data-structure/build.py

Chapters 1–3 in those files are hand-written and are kept exactly as they are; this script only replaces the
chapters it owns (so running it twice gives the same result). The beginner explanations of ALL chapters (1–3 too) are
added from lessons/*.txt by lessons.py. It also writes the SVG figures those chapters use.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ch04, ch05, ch06, ch07, ch09, ch10, ch11, exams, lessonfigs, lessons  # noqa: E402

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data-structure")
CHAPTERS = [ch04, ch05, ch06, ch07, ch09, ch10, ch11]


def load(name):
    with open(os.path.join(ROOT, name), encoding="utf-8") as f:
        return json.load(f)


def save(name, data):
    with open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")


def main():
    for m in CHAPTERS:
        if hasattr(m, "figures"):
            m.figures()
    lessonfigs.figures()

    # slides: keep the hand-written chapters, then append ours
    owned = {m.CHAPTER[0] for m in CHAPTERS}
    slides = [s for s in load("slides.json") if s["chapter"] not in owned]
    for m in CHAPTERS:
        for s in m.SLIDES:
            s = {"chapter": m.CHAPTER[0], **s}
            s["id"] = {"chapter": m.CHAPTER[1], **s["id"]}
            slides.append(s)
    lessons.apply(slides)  # the beginner explanations, for all chapters

    # quiz: same idea, chapters matched by their English name
    new = [{"chapter": {"en": m.QUIZ_CHAPTER[0], "id": m.QUIZ_CHAPTER[1]}, "questions": m.QUIZ} for m in CHAPTERS]
    new += exams.QUIZZES
    owned_q = {c["chapter"]["en"] for c in new}
    quiz = [c for c in load("quiz.json") if c["chapter"]["en"] not in owned_q] + new

    # the site identifies a slide by title + quick-check question, and a question by its text + options
    ids = [(s["title"], s["quick_check"]["q"]) for s in slides]
    dup = {x for x in ids if ids.count(x) > 1}
    assert not dup, f"duplicate slide ids: {dup}"
    qs = [json.dumps([q["q"], q.get("code", ""), q.get("options") or q.get("accept") or ""], ensure_ascii=False)
          for c in quiz for q in c["questions"]]
    assert len(qs) == len(set(qs)), "duplicate quiz questions"
    for c in quiz:
        for q in c["questions"]:
            if "options" in q:
                assert 0 <= q["answer"] < len(q["options"]), q["q"]["en"]

    save("slides.json", slides)
    save("quiz.json", quiz)
    print(f"slides: {len(slides)}  quiz chapters: {len(quiz)}  questions: {sum(len(c['questions']) for c in quiz)}")
    for m in CHAPTERS:
        print(f"  {m.CHAPTER[0]}: {len(m.SLIDES)} slides, {len(m.QUIZ)} questions")
    for c in exams.QUIZZES:
        print(f"  {c['chapter']['en']}: {len(c['questions'])} questions")


if __name__ == "__main__":
    main()
