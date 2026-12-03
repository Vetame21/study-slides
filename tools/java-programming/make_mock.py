"""Turns the Mock Guru slides into mini lessons with a clickable answer.

mock/source.json is the untouched Mock Guru (62 questions, as the teacher's mock gave them). For every question that has
an entry in mock/sec*.py (MOCK = {"I-1": dict(...)}), the slide gets:
  • concept: a short lesson on the idea behind the question, with a truth table / picture / step-by-step run
  • options: the a)–e) lines become buttons; a wrong pick explains why THAT option is wrong
  • the old explanation (and any [NOTE]) stays hidden until you answer
Questions without an entry are copied unchanged. Every test is compiled and run with the local JDK.
Entry keys: concept=(en, id), table / pic / trace (optional), tests=[...], q / body=(en, id) to reword them, and
  I (multiple choice): answer=["c"], why={"a": (en, id), ...} for every wrong option
  II (true/false):     answer=["true"|"false"], why={"tf": (en, id)}
  III (output):        hint=(en, id); the accepted answer is what Java really prints (checked against the documented answer)
  IV (task):           accept=[...], hint=(en, id); the model answer moves into the quick check and opens after answering
Run:  python tools/java-programming/make_mock.py   (re-runnable: it always starts from source.json)
"""
import copy, glob, importlib.util, json, os, re, sys
from jdk import build_trace, check, run
import anims

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "..", "..", "java-programming", "slides.json")
OPT = re.compile(r"^([a-e])\) ?(.*)$")
TF = {"en": ("True", "False"), "id": ("Benar", "Salah")}


def load(path):
    spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def split_options(body):
    """'stem\\na) x\\nb) y' → ('stem', [('a', 'x'), ('b', 'y')])."""
    stem, opts = [], []
    for line in body.split("\n"):
        m = OPT.match(line)
        if m: opts.append((m.group(1), m.group(2).strip()))
        elif opts: sys.exit(f"text after the options: {line!r}")
        else: stem.append(line)
    return "\n".join(stem), opts


def upgrade(s, e, where):
    s = copy.deepcopy(s)
    for t in e.get("tests", []):  # model=True: run the slide's own code (with the test's stdin)
        check(dict({k: v for k, v in t.items() if k != "model"}, full=s["code"]) if t.get("model") else t, where)
    s["concept"] = {"text": e["concept"][0]}
    s["id"]["concept"] = {"text": e["concept"][1]}
    for k in ("table", "pic"):
        if e.get(k): s["concept"][k] = e[k]
    if e.get("trace"): s["concept"]["trace"] = build_trace(e["trace"], where)
    elif where in anims.data()["guru"]:  # no trace of our own: the Java app's animation for this question
        (a,) = anims.data()["guru"][where]  # only I-3 has several (loops A–D), and it has its own trace
        s["concept"]["trace"] = build_trace(anims.trace(a), where + " · app animation " + a)
    for i, t in enumerate((s, s["id"])):
        if e.get("q"): t["quick_check"]["q"] = e["q"][i]
        if e.get("body"): t["body"] = e["body"][i]

    sec = s["chapter"].split("·")[1].split(".")[0].strip()  # "I", "II", "III" or "IV"
    if sec in ("III", "IV"):
        if sec == "III":  # the answer is whatever Java really prints, and it must match the documented answer
            name = re.search(r"public class (\w+)", s["code"]).group(1)
            ok, got, err = run({"full": s["code"], "name": name})
            if not ok: sys.exit(f"{where}: does not compile\n{err}")
            doc = s["quick_check"]["a"].split("\n(· = a space)")[0].replace("·", " ")
            if got.rstrip("\n") != doc: sys.exit(f"{where}: Java prints {got!r}, the answer says {doc!r}")
            accept = [got.rstrip("\n")]
        else:
            accept = e["accept"]
        for i, t in enumerate((s, s["id"])):
            qc = t["quick_check"]
            qc["accept"], qc["hint"] = accept, e["hint"][i]
            if sec == "IV": qc["solution"] = s["code"]  # the model answer opens only after you answer
            if t.get("explain"): qc["a"] += "\n\n" + t.pop("explain")
        if sec == "IV": del s["code"]
        return s

    tf = sec == "II"
    en_keys = [k for k, _ in split_options(s["body"])[1]]
    for lang, t in (("en", s), ("id", s["id"])):
        qc = t["quick_check"]
        if tf:
            keys = [(k, "") for k in TF[lang]]
            want = [TF[lang][0 if e["answer"] == ["true"] else 1]]
        else:
            t["body"], keys = split_options(t.get("body", s["body"]))
            want = e["answer"]
            if [k for k, _ in keys] != en_keys:
                sys.exit(f"{where}: {lang} options differ from en")
        first = qc["a"].split("\n")[0]
        if not (want[0] in first if tf else first.startswith(want[0] + ")")):
            sys.exit(f"{where}: answer {want} but the explanation starts {first!r}")
        i = 0 if lang == "en" else 1
        missing = {k for k, _ in keys if k not in want and (tf or k not in e["why"])}
        if missing and not tf: sys.exit(f"{where}: no reason for wrong option(s) {sorted(missing)}")
        qc["options"] = [{"k": k, "text": txt, "ok": k in want,
                          **({} if k in want else {"why": (e["why"]["tf"] if tf else e["why"][k])[i]})} for k, txt in keys]
        # the [NOTE] boxes give the answer away, so they move into the explanation shown after answering
        if t.get("explain"):
            qc["a"] += "\n\n" + t.pop("explain")
    return s


src = json.load(open(os.path.join(HERE, "mock", "source.json"), encoding="utf-8"))
data = {}
for f in sorted(glob.glob(os.path.join(HERE, "mock", "sec*.py"))):
    data.update(load(f).MOCK)
out, done = [], set()
for s in src:
    key = s["title"].split(" ")[0]
    if key in data:
        out.append(upgrade(s, data[key], key)); done.add(key)
    else:
        out.append(s)
if data.keys() - done: sys.exit(f"no Mock Guru question for {sorted(data.keys() - done)}")

old = json.load(open(PATH, encoding="utf-8"))
k = next(n for n, x in enumerate(old) if x["chapter"].startswith("Mock Guru"))
rest = [x for x in old if not x["chapter"].startswith("Mock Guru")]
json.dump(rest[:k] + out + rest[k:], open(PATH, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print(f"{len(done)} of {len(src)} Mock Guru questions upgraded:", " ".join(sorted(done, key=lambda x: (x.split('-')[0], int(x.split('-')[1])))))
