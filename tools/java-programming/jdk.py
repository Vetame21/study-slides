"""Shared by make_chapters.py and make_mock.py: compile and run Java with the local JDK, so a wrong output can't reach a slide."""
import os, subprocess, sys, tempfile


def program(t):
    """t: dict with classes (top-level, shown as written), main (body of main), extra (Main members), imports."""
    ind = lambda s, n: "\n".join((" " * n + l) if l.strip() else "" for l in s.split("\n"))
    return (t.get("imports", "") + "\n" + t.get("classes", "") + "\npublic class Main {\n" + ind(t.get("extra", ""), 2)
            + "\n  public static void main(String[] args) {\n" + ind(t.get("main", ""), 4) + "\n  }\n}\n")


def run(t):
    """Compiles and runs. Returns (compiled?, stdout, stderr).
    t["full"] = a whole file whose public class is t["name"] (default Main); t["stdin"] = what the user types."""
    src = t["full"] if "full" in t else program(t)
    name = t.get("name", "Main")
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, name + ".java"), "w", encoding="utf-8").write(src)
        c = subprocess.run(["javac", "-encoding", "UTF-8", name + ".java"], cwd=d, capture_output=True, text=True)
        if c.returncode: return False, "", c.stderr
        r = subprocess.run(["java", "-cp", d, name], input=t.get("stdin", ""), capture_output=True, text=True, encoding="utf-8")
        return True, r.stdout.replace("\r\n", "\n"), r.stderr


def check(t, where):
    """expect = exact stdout, "COMPILE_ERROR", or "EXC:Name" (an exception in stderr)."""
    src = t["full"] if "full" in t else program(t)
    want = t["expect"]
    ok, got, err = run(t)
    if want == "COMPILE_ERROR":
        if ok: sys.exit(f"{where}: expected a compile error, but it compiled:\n{src}")
        return
    if not ok: sys.exit(f"{where}: compile error:\n{src}\n{err}")
    if want.startswith("EXC:"):
        if want[4:] not in err: sys.exit(f"{where}: expected {want[4:]}, got stderr {err!r}")
        return
    if got != want: sys.exit(f"{where}: expected {want!r}, Java printed {got!r}\n{src}")


def build_trace(tr, where):
    """Step-by-step run: (line, vars, out, note_en, note_id). Every line must exist; the last output must be Java's real output."""
    n_lines = len(tr["code"].split("\n"))
    steps = []
    for line, vars_, out_, note_en, note_id in tr["steps"]:
        if not 1 <= line <= n_lines: sys.exit(f"{where}: trace step points at line {line}, code has {n_lines}")
        steps.append({"line": line, "vars": vars_, "out": out_, "note": {"en": note_en, "id": note_id}})
    check(dict(tr["test"], expect=steps[-1]["out"]), where + " trace")
    out = {"code": tr["code"], "steps": steps}
    if tr.get("title"): out["title"] = {"en": tr["title"][0], "id": tr["title"][1]}  # shown next to "Watch it run"
    return out
