"""The Java app's step-by-step animations (java/index.html), as slide traces.

export_anims.js runs the app's own tracer in node; this file turns each animation into the trace format
of make_chapters.py / make_mock.py (code, steps, test) and builds the JDK test that proves the last step's
output is what Java really prints. Used by make_chapters.py (lesson slides without a trace of their own)
and make_mock.py (Mock Guru questions the app animates).
"""
import functools, json, os, re, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))

# Lesson animation → the lesson slide (English title) it goes on. Only slides without a trace of their own;
# the app's other lesson animations (while, for, nested, passval, arrmax, linear, binary, grid, refs, staticvar,
# immut, ctorchain, dynbind) cover what a slide already traces, so they are left out.
LESSON = {
    "pipeline": "1.6 Compile, then run",
    "incdec": "2.10 Augmented assignment: += -= *=",
    "ifelse": "3.5 Multi-way if: order matters",
    "charmath": "4.3 char is a number",
    "strloop": "4.4 String basics",
    "substr": "4.4 Comparing, substring, searching",
    "sentinel": "5.2 Sentinel values",
    "dowhile": "5.3 do-while: at least once",
    "breakcont": "5.9 break and continue",
    "callstack": "6.2 The call stack",
    "foreach": "7.2 The foreach loop",
    "selsort": "7.11 Selection sort",
    "sbuild": "10.10 StringBuilder traps",
    "trycatch": "12.5 finally",
    "abstractshape": "13.2 Abstract classes",
}
CLASS = re.compile(r"^\s*(?:public\s+)?(?:abstract\s+|final\s+)*(?:class|interface)\s+(\w+)", re.M)


@functools.lru_cache(maxsize=None)
def data():
    r = subprocess.run(["node", os.path.join(HERE, "export_anims.js")], capture_output=True, text=True, encoding="utf-8")
    if r.returncode: raise SystemExit("export_anims.js failed:\n" + r.stderr)
    return json.loads(r.stdout)


def test_for(e):
    """How to run the animation's code in the JDK: a main body, members of Main, or whole classes."""
    code = re.sub(r"_{3,}", e["fillWith"], e["code"]) if e.get("fillWith") else e["code"]  # the right word in the blank
    t = {"stdin": e["stdin"]} if e.get("stdin") else {}
    members = not CLASS.search(code) and re.search(r"^(public\s+)?static\s", code, re.M)
    if e.get("wrap") == "class" or members:         # members of class Main, main included
        t["full"] = "import java.util.*;\npublic class Main {\n" + code + "\n}\n"
    elif e.get("wrap") == "main" or not CLASS.search(code):  # the body of main
        t.update(imports="import java.util.*;", main=code)
    elif "static void main" in code:                # a whole file: run the class that has main
        names = [(m.start(), m.group(1)) for m in CLASS.finditer(code)]
        at = code.index("static void main")
        t.update(full="import java.util.*;\n" + code, name=[n for p, n in names if p < at][-1])
    else:                                           # top-level classes, then (maybe) the statements of main
        classes, body, depth = [], [], 0             # depth = open { } of the class being read
        for line in code.split("\n"):
            if depth or CLASS.match(line):
                classes.append(line); depth += line.count("{") - line.count("}")
            else: body.append(line)
        depublic = re.sub(r"^(\s*)public\s+(?=(abstract\s+|final\s+)*(class|interface)\b)", r"\1", "\n".join(classes), flags=re.M)
        t.update(imports="import java.util.*;", classes=depublic, main="\n".join(body).strip("\n"))
    return t


def trace(anim_id):
    """The animation as a make_chapters/make_mock trace dict (build_trace checks it in the JDK)."""
    e = data()["ex"][anim_id]
    return {"title": (e["title"]["en"], e["title"]["id"]), "code": e["code"], "test": test_for(e),
            "steps": [(s["line"], s["vars"], s["out"], s["note"]["en"], s["note"]["id"]) for s in e["steps"]]}
