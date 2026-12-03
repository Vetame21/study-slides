"""Puts the chapter quizzes from the Java app (java/index.html, window.DATA) into java-programming/quiz.json.

Each chapter gets two quizzes: "Practice" (the app's lesson questions) and "Mock" (its mock-exam pool).
The questions are English only (the app has no Indonesian for them); in ID mode the site falls back to English.
Fields per question: source (section), q, code, options, answer (an index, or a list when ALL listed
options must be picked), why (explanation), wrong ({option index: why that option is wrong}).
The Mock Guru quizzes already in quiz.json are kept as they are; old chapter quizzes are replaced.
Run again after the app changes:  python tools/java-programming/make_quiz.py
"""
import glob, importlib.util, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
QUIZ = os.path.join(ROOT, "java-programming", "quiz.json")
APP = os.path.join(ROOT, "java", "index.html")
IS_CHAPTER = re.compile(r"^Chapter \d+ · ")


def app_data():
    for line in open(APP, encoding="utf-8"):
        if line.startswith("window.DATA="):
            return json.loads(line[len("window.DATA="):].rstrip().rstrip(";"))
    raise SystemExit("window.DATA not found in java/index.html")


def chapter_names():  # same chapter names as the lesson slides: {number: (en, id)}
    names = {}
    for f in glob.glob(os.path.join(HERE, "chapters", "ch*.py")):
        spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        names[int(re.match(r"Chapter (\d+)", m.CHAPTER[0]).group(1))] = m.CHAPTER
    return names


def convert(q):
    assert q["answer"] and all(0 <= a < len(q["options"]) for a in q["answer"]), q["id"]
    out = {"source": q["section"], "q": q["q"]}
    if q.get("code"): out["code"] = q["code"]
    out["options"] = q["options"]
    out["answer"] = q["answer"][0] if len(q["answer"]) == 1 else sorted(q["answer"])
    out["why"] = q["explain"]
    wrong = {k: v for k, v in q.get("wrong", {}).items() if int(k) not in q["answer"]}
    if wrong: out["wrong"] = wrong
    return out


names = chapter_names()
made = []
for c in sorted(app_data()["chapters"], key=lambda c: c["id"]):
    en, idn = names[c["id"]]
    for pool, label_en, label_id in (("lesson", "Practice", "Latihan"), ("mock", "Mock", "Mock")):
        qs = [convert(q) for q in c["questions"] if (q.get("pool") == "mock") == (pool == "mock")]
        made.append({"chapter": {"en": f"{en} · {label_en}", "id": f"{idn} · {label_id}"}, "questions": qs})

old = json.load(open(QUIZ, encoding="utf-8"))
keep = [x for x in old if not IS_CHAPTER.match(x["chapter"]["en"])]
json.dump(keep + made, open(QUIZ, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print(len(keep), "kept +", len(made), "chapter quizzes,", sum(len(x["questions"]) for x in made), "questions,",
      sum(isinstance(q["answer"], list) for x in made for q in x["questions"]), "with several answers")
