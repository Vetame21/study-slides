"""Puts the teacher's chapter quizzes (tools/java-programming/bank/chapterN.txt) into java-programming/quiz.json.

The bank files are the class's question bank (Liang test bank), the same questions as the 13 "Class quizzes"
on the class site. One quiz per chapter, English only (in ID mode the site falls back to English).
File format: questions separated by a "#" line; "Section ..." lines name the section; "N. stem",
then option lines "a. ...", then "Key:ab optional explanation".
bank/fixes.json holds the class site's corrected versions of a few questions and keys; it is applied last.
Fields per question: source (section), q, code, options, answer (an index, or a list when ALL listed
options must be picked), why (the bank's explanation, if any).
The Mock Guru I/II quizzes already in quiz.json are kept as they are; Mock Guru III/IV and the chapter quizzes are rebuilt.
Run again after a bank file changes:  python tools/java-programming/make_quiz.py
"""
import glob, importlib.util, json, os, re, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
QUIZ = os.path.join(ROOT, "java-programming", "quiz.json")
BANK = os.path.join(HERE, "bank")
IS_CHAPTER = re.compile(r"^Chapter \d+ · ")
NUM = re.compile(r"^\s*(\d+)\.\s*(.*)$")
OPT = re.compile(r"^ ?([a-hA-H])\.\s*(.*)$")  # not indented: "    a.print();" is code
KEY = re.compile(r"^\s*[Kk]ey:\s*([a-hA-H]+)\b\s*(.*)$")
# a line that looks like Java code (the first stem line never counts: it is the question)
CODE = re.compile(r"[;{}]\s*$|^\s{2,}\S|^\s*(public|private|protected|class|interface|import|int|double|String|"
                  r"for|while|do|if|else|switch|case|System|return|//|/\*|\*|@|[A-Za-z_][\w<>\[\]]* \w+ =)\b")


def chapter_names():  # same chapter names as the lesson slides: {number: (en, id)}
    names = {}
    for f in glob.glob(os.path.join(HERE, "chapters", "ch*.py")):
        spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        names[int(re.match(r"Chapter (\d+)", m.CHAPTER[0]).group(1))] = m.CHAPTER
    return names


def split_stem(lines):
    """Stem lines -> (question text, code). Code is the run from the first to the last code-looking line."""
    code_at = [i for i, l in enumerate(lines) if i > 0 and CODE.search(l) and not l.rstrip().endswith("?")]
    if not code_at:
        return " ".join(l.strip() for l in lines if l.strip()), ""
    a, b = code_at[0], code_at[-1]
    code = textwrap.dedent("\n".join(lines[a:b + 1]).expandtabs(4)).strip("\n")
    q = " ".join(l.strip() for l in lines[:a] + lines[b + 1:] if l.strip())
    return q, code


def parse(path):
    section, out = "", []
    # a few questions miss their "#" line: also start a new block at a numbered line that follows a Key line
    text = re.sub(r"(?m)^(\s*key:.*\n(?:.*\n)*?)(?=\s*\d+\.)", r"\1#\n", open(path, encoding="utf-8").read(), flags=re.I)
    for block in re.split(r"(?m)^\s*#\s*$", text):
        lines = block.split("\n")
        start = next((i for i, l in enumerate(lines) if NUM.match(l)), None)
        for l in lines[:start if start is not None else len(lines)]:
            if l.strip().startswith("Section "): section = l.strip()
        if start is None:
            continue
        stem, opts, key, why, part = [NUM.match(lines[start]).group(2)], [], None, [], "stem"
        for l in lines[start + 1:]:
            k, o = KEY.match(l), OPT.match(l)
            if k:
                key, part = k.group(1).lower(), "key"; why.append(k.group(2))
            elif part == "key":
                why.append(l)
            elif o and len(opts) < 8 and o.group(1).lower() == "abcdefgh"[len(opts)]:
                opts.append(o.group(2).rstrip()); part = "opts"
            elif part == "opts":
                if l.strip(): opts[-1] += "\n" + l.rstrip()  # an option that runs over several lines
            else:
                stem.append(l.rstrip())
        n = NUM.match(lines[start]).group(1)
        assert key and opts, f"{os.path.basename(path)} q{n}: no key or options"
        ans = ["abcdefgh".index(c) for c in key]
        assert all(a < len(opts) for a in ans), f"{os.path.basename(path)} q{n}: key {key} but {len(opts)} options"
        q, code = split_stem(stem)
        item = {"source": section.replace("Section ", "", 1) or "Chapter quiz", "q": q}
        if code: item["code"] = code
        item["options"] = opts
        item["answer"] = ans[0] if len(ans) == 1 else sorted(ans)
        item["why"] = re.sub(r"\s+", " ", " ".join(why)).strip()
        out.append(item)
    return out


names = chapter_names()
made = []
for n in range(1, 14):
    en, idn = names[n]
    made.append({"chapter": {"en": en, "id": idn}, "questions": parse(os.path.join(BANK, f"chapter{n}.txt"))})

# bank/fixes.json: the class site's corrected versions of some questions (typos, broken code, 4 wrong keys).
# "text" is the stem with any code after its first blank line; "answer" is letters like "abd".
for f in json.load(open(os.path.join(BANK, "fixes.json"), encoding="utf-8")):
    q = made[f["c"] - 1]["questions"][f["i"] - 1]
    if "text" in f:
        stem, _, code = f["text"].partition("\n\n")
        q["q"] = stem
        if code: q["code"] = code
        else: q.pop("code", None)
    if "options" in f:
        assert len(f["options"]) == len(q["options"]), f
        q["options"] = f["options"]
    if "answer" in f:
        ans = ["abcdefgh".index(c) for c in f["answer"]]
        q["answer"] = ans[0] if len(ans) == 1 else ans

# Mock Guru III (write the output) and IV (programs) as quizzes too, rebuilt each run from the Mock Guru slides,
# whose accepted answers make_mock.py already checked with the JDK. IV's "plan it above / try it in the editor"
# line only makes sense on the slide, so it is dropped; its model program opens after answering (q["solution"]).
# Each IV task also links to its LeetCode-style page in the Code editor (q["code_ref"]).
IS_MOCK34 = re.compile(r"^Mock Guru · (III|IV)\.")
SLIDE_ONLY = re.compile(r"\n(Plan it with|Rencanain pake).*$")
mock34 = {"III": {"chapter": {"en": "Mock Guru · III. Predict the output", "id": "Mock Guru · III. Tebak output"},
                  "note": {"en": "Type the whole output. Spaces and line breaks don't count here.",
                           "id": "Ketik seluruh outputnya. Spasi sama enter gak diitung di sini."}, "questions": []},
          "IV": {"chapter": {"en": "Mock Guru · IV. Programming tasks", "id": "Mock Guru · IV. Bikin program"},
                 "note": {"en": "Write each program yourself first (paper or IDE), then answer its check. The model program opens after.",
                          "id": "Tulis programnya sendiri dulu (di kertas atau IDE), baru jawab cek-nya. Contoh programnya kebuka setelahnya."},
                 "questions": []}}
for s in json.load(open(os.path.join(ROOT, "java-programming", "slides.json"), encoding="utf-8")):
    part = re.match(r"Mock Guru · (III|IV)\.", str(s.get("chapter")))
    if not part: continue
    qc, i = s["quick_check"], s["id"]
    q = {"source": "Mock " + s["title"].split(" · ")[0],
         "q": {"en": SLIDE_ONLY.sub("", s["body"]) + "\n\n" + qc["q"], "id": SLIDE_ONLY.sub("", i["body"]) + "\n\n" + i["quick_check"]["q"]},
         "accept": qc["accept"], "why": {"en": qc["a"], "id": i["quick_check"]["a"]}}
    if s.get("code"): q["code"] = s["code"]
    if qc.get("solution"): q["solution"] = qc["solution"]
    if part[1] == "IV": q["code_ref"] = s["title"].split(" · ")[0]  # the same task in the Code editor (code.json ref)
    mock34[part[1]]["questions"].append(q)
for m in mock34.values():
    m["chapter"] = {k: f"{v} ({len(m['questions'])})" for k, v in m["chapter"].items()}

old = json.load(open(QUIZ, encoding="utf-8"))
keep = [x for x in old if not IS_CHAPTER.match(x["chapter"]["en"]) and not IS_MOCK34.match(x["chapter"]["en"])]
# III/IV go last: best scores are saved by quiz position (getBest), so the chapter quizzes must keep theirs.
json.dump(keep + made + [mock34["III"], mock34["IV"]], open(QUIZ, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print(len(keep), "kept +", len(made), "chapter quizzes,", sum(len(x["questions"]) for x in made), "questions,",
      sum(isinstance(q["answer"], list) for x in made for q in x["questions"]), "with several answers")
print("per chapter:", [len(x["questions"]) for x in made])
