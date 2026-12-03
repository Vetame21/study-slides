"""Puts the Java app's projects (java/index.html) into the site: java-programming/projects.json + the PDFs.

From window.DATA.projects: the 27 projects (19 textbook exercises, 8 practice projects) with their hints,
and the guide (Analysis, Design, Coding, Testing). The Indonesian hints and guide come from window.I18N_ID.
From window.PDF_B64: each project's solution PDF, plus the practice projects' task sheet (the full task text
lives only there). The two combined solution PDFs are left out: they repeat the per-project files.
Run again after the app changes:  python tools/java-programming/make_projects.py
"""
import base64, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
OUT = os.path.join(ROOT, "java-programming")
TASKS = "pdf/practice-projects-tasks.pdf"


def app_json(prefix):
    for line in open(os.path.join(ROOT, "java", "index.html"), encoding="utf-8"):
        if line.startswith(prefix):
            return json.loads(line[len(prefix):].rstrip().rstrip(";"))
    raise SystemExit(prefix + " not found in java/index.html")


data, ind, pdfs = app_json("window.DATA="), app_json("window.I18N_ID = "), app_json("window.PDF_B64=")
os.makedirs(os.path.join(OUT, "projects"), exist_ok=True)


def save_pdf(key):  # "pdf/X.pdf" → java-programming/projects/X.pdf; returns the path the site links to
    name = "projects/" + key.split("/")[-1]
    with open(os.path.join(OUT, name), "wb") as f: f.write(base64.b64decode(pdfs[key]))
    return "java-programming/" + name


projects = []
for p in data["projects"]["projects"]:
    hints_id = ind["hints"].get(p["id"])
    assert hints_id and len(hints_id) == len(p["hints"]["en"]), p["id"]
    projects.append({"id": p["id"], "kind": p["kind"], "chapter": p["chapter"], "title": p["title"], "summary": p["summary"],
                     "hints": {"en": p["hints"]["en"], "id": hints_id}, "pdf": save_pdf(p["pdf"])})

out = {"guide": {"en": data["projects"]["guide"]["en"].strip(), "id": ind["guide"].strip()}, "tasks": save_pdf(TASKS), "projects": projects}
json.dump(out, open(os.path.join(OUT, "projects.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print(len(projects), "projects,", len(projects) + 1, "PDFs in java-programming/projects/")
