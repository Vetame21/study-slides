"""Prints the English "⚡ Exam cram sheet" deck (rangkuman.py) as digital-logic/homework/rangkuman-kilat.pdf.

Same content as Lectures → Ch 0, laid out for reading on paper: quizzes become "Quick check" lines with the
answer underneath. The Markdown subset is the one the site uses (tables, lists, **bold**, `code`, ```code```).
Run:  python tools/digital-logic/make_rangkuman_pdf.py
"""
import html, os, pathlib, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "decks", "en"), os.path.join(HERE, "decks")]
from rangkuman import deck  # noqa: E402

SUBJECT = os.path.join(HERE, "..", "..", "digital-logic")
OUT = os.path.join(SUBJECT, "homework", "rangkuman-kilat.pdf")
CHROME = next(p for p in ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                          r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                          r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe") if os.path.exists(p))


def inline(t):
    out = []
    for part in re.split(r"(\*\*(?:`[^`]*`|[^*`])+\*\*|`[^`]*`)", t):
        if len(part) > 4 and part.startswith("**") and part.endswith("**"): out.append("<b>" + inline(part[2:-2]) + "</b>")
        elif len(part) > 1 and part[0] == "`" and part.endswith("`"): out.append("<code>" + html.escape(part[1:-1]) + "</code>")
        else: out.append(html.escape(part))
    return "".join(out)


def mdhtml(md):
    lines, out, i = md.split("\n"), [], 0
    while i < len(lines):
        l = lines[i]
        if l.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"): j += 1
            out.append("<pre>" + html.escape("\n".join(lines[i + 1:j])) + "</pre>"); i = j + 1
        elif l.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                if not re.fullmatch(r"\|[\s:|-]+\|", lines[i].strip()):
                    rows.append([c.strip() for c in re.split(r"(?<!\\)\|", lines[i].strip().strip("|"))])
                i += 1
            out.append("<table>" + "".join("<tr>" + "".join(f"<{'td' if k else 'th'}>{inline(c)}</{'td' if k else 'th'}>" for c in r) + "</tr>"
                                           for k, r in enumerate(rows)) + "</table>")
        elif re.match(r"(- |• |\d+\. )", l):
            tag = "ol" if re.match(r"\d+\. ", l) else "ul"
            items = []
            while i < len(lines) and re.match(r"(- |• |\d+\. )", lines[i]):
                items.append("<li>" + inline(re.sub(r"^(- |• |\d+\. )", "", lines[i])) + "</li>"); i += 1
            out.append(f"<{tag}>" + "".join(items) + f"</{tag}>")
        elif not l.strip(): i += 1
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not re.match(r"(```|\||- |• |\d+\. )", lines[i]):
                para.append(inline(lines[i])); i += 1
            out.append("<p>" + "<br>".join(para) + "</p>")
    return "".join(out)


def block(b):
    t = b["t"]
    if t == "md": return mdhtml(b["md"])
    if t == "tutor": return '<div class="tip">💡 ' + mdhtml(b["md"]) + "</div>"
    if t == "trap": return '<div class="trap">⚠️ ' + mdhtml(b["md"]) + "</div>"
    if t == "goals": return "<ul>" + "".join("<li>" + inline(x) + "</li>" for x in b["items"]) + "</ul>"
    if t == "cards": return '<div class="cards">' + "".join(f'<div class="card"><b>{inline(c["title"])}</b><br>{inline(c["text"])}</div>' for c in b["items"]) + "</div>"
    if t == "code": return "<pre>" + html.escape(b["code"]) + "</pre>"
    if t == "figure":
        src = pathlib.Path(os.path.abspath(os.path.join(SUBJECT, b["src"]))).as_uri()
        cap = f'<figcaption>{inline(b["caption"])}</figcaption>' if b.get("caption") else ""
        return f'<figure><img src="{src}">{cap}</figure>'
    if t == "quiz":
        opts = " · ".join(f"{chr(65 + k)}. {inline(o)}" for k, o in enumerate(b["options"]))
        return (f'<div class="quiz"><b>Quick check:</b> {inline(b["q"])}<br>{opts}'
                f'<div class="ans">Answer: {chr(65 + b["answer"])}. {inline(b["why"])}</div></div>')
    raise ValueError("block type not handled in the PDF: " + t)


CSS = """
@page { size: A4; margin: 14mm 14mm 16mm; }
body { font: 10.5pt/1.45 "Segoe UI", Arial, sans-serif; color: #111; }
h1 { font-size: 20pt; margin: 0 0 4pt; } h2 { font-size: 13pt; margin: 14pt 0 4pt; border-bottom: 2px solid #7c5cd6; padding-bottom: 2pt; }
.part { break-before: page; font-size: 16pt; color: #5b3fc4; margin: 0 0 2pt; } .part:first-of-type { break-before: auto; }
.sub { color: #555; margin: 0 0 8pt; }
.slide { break-inside: avoid; }
table { border-collapse: collapse; margin: 4pt 0; } th, td { border: 1px solid #bbb; padding: 2pt 6pt; text-align: left; vertical-align: top; }
th { background: #eee8fb; }
pre { background: #f5f5f5; border: 1px solid #ddd; padding: 6pt; font: 8.5pt/1.35 Consolas, monospace; white-space: pre-wrap; }
code { font-family: Consolas, monospace; background: #f2f2f2; padding: 0 2px; }
.trap { background: #fff4e5; border-left: 4px solid #f59e0b; padding: 3pt 8pt; margin: 4pt 0; }
.tip { background: #eef6ff; border-left: 4px solid #3b82f6; padding: 3pt 8pt; margin: 4pt 0; }
.trap p, .tip p { display: inline; margin: 0; }
.cards { display: flex; gap: 6pt; margin: 4pt 0; } .card { flex: 1; border: 1px solid #ccc; border-radius: 6px; padding: 4pt 8pt; }
.quiz { border: 1px dashed #999; padding: 4pt 8pt; margin: 4pt 0; } .ans { color: #555; font-size: 9pt; margin-top: 2pt; }
figure { margin: 4pt 0; } img { max-width: 100%; max-height: 95mm; } figcaption { font-size: 8.5pt; color: #666; }
p { margin: 3pt 0; } ul, ol { margin: 3pt 0 3pt 18pt; padding: 0; }
"""


def main():
    slides = deck("en")
    body = ['<h1>⚡ Digital Logic · Exam cram sheet</h1><p class="sub">Part 1: every exam topic (rule, example, trap). '
            "Part 2: the 8 homeworks, the lecturer's exact questions, answers step by step. Same content as Lectures → Ch 0 on the site.</p>"]
    for s in slides:
        if s.get("kind") == "section":
            if s["title"].startswith("Part"): body.append(f'<div class="part">{inline(s["title"])}</div><p class="sub">{inline(s["sub"])}</p>')
            continue
        body.append(f'<div class="slide"><h2>{inline(s["title"])}</h2>' + "".join(block(b) for b in s["blocks"]) + "</div>")
    page = os.path.join(tempfile.gettempdir(), "rangkuman-kilat.html")
    open(page, "w", encoding="utf-8").write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>Digital Logic · Exam cram sheet</title><style>{CSS}</style></head><body>{"".join(body)}</body></html>')
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=10000",
                    "--allow-file-access-from-files", f"--print-to-pdf={os.path.abspath(OUT)}", pathlib.Path(page).as_uri()],
                   check=True, capture_output=True)
    print("wrote", os.path.relpath(OUT), os.path.getsize(OUT) // 1024, "KB")


main()
