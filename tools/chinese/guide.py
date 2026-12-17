"""Lessons 7–11, built from a classmate's study guide instead of the teacher's PPT.

Source: kineski-7-12.html, a study page in Serbian for textbook lessons 7–12. Its data (汉字, pinyin,
Serbian notes) is saved as data/lesson7-11.json, so the 汉字 and pinyin are used as they are, not retyped.
Every Serbian text is translated in data/trN.json ({serbian: [en, id]}); lesson(n) builds a lesson's
slides, quiz and stories from the two. To fix a translation, edit trN.json and re-run build.py.

Left out on purpose: lesson 12 (not in the exam) and each grammar point's "r" note, which compares
the grammar with Serbian and does not help an Indonesian or English speaker.
"""
import json, os, random, re

from cclib import L, S, W, F, O, Q, line

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(HERE, "data", "lesson7-11.json"), encoding="utf-8"))
SERBIAN = re.compile(r"[a-zčćšžđ]{2,}", re.I)   # a Latin word: the text needs a translation
SERBIAN_ONLY = re.compile(r"[čćšžđČĆŠŽĐ]")      # letters no English or Indonesian text has

POS = {"im.": ("noun", "kata benda"), "pr.": ("adjective", "kata sifat"), "gl.": ("verb", "kata kerja"),
       "vezn.": ("conjunction", "kata sambung"), "pril.": ("adverb", "kata keterangan"),
       "zam.": ("pronoun", "kata ganti"), "kl.": ("measure word", "kata satuan"),
       "mod.": ("modal verb", "kata kerja bantu"), "predl.": ("preposition", "kata depan"),
       "pref.": ("prefix", "awalan"), "suf.": ("suffix", "akhiran"), "uzv.": ("interjection", "kata seru"),
       "čest.": ("particle", "partikel"), "izraz": ("expression", "ungkapan"), "konstr.": ("pattern", "pola")}

# Words in the guide's exercise and text labels, e.g. "Vežba 4, str. 153–154 (gde su A i B)"
LABEL_WORDS = [("Prepričani tekstovi 2 i 3", "Retold texts 2 & 3", "Teks ringkasan 2 & 3"),
               ("Prepričan tekst", "Retold text", "Teks ringkasan"),
               ("Nov tekst za vežbu", "New practice text (written by the guide's author)",
                "Teks latihan baru (dibuat penulis panduan)"),
               ("Čitanje", "Reading", "Bacaan"), ("Vežba", "Exercise", "Latihan"),
               ("(mogući odgovori)", "(possible answers)", "(jawaban yang mungkin)"),
               ("(redom)", "(in order)", "(berurutan)"), ("(gde su A i B)", "(where A and B are)", "(letak A dan B)"),
               ("(pitanja novinara)", "(the reporter's questions)", "(pertanyaan wartawan)"),
               ("str.", "p.", "hlm.")]

TR = {}
for f in sorted(os.listdir(os.path.join(HERE, "data"))):
    if re.fullmatch(r"tr\w*\.json", f):
        TR.update(json.load(open(os.path.join(HERE, "data", f), encoding="utf-8")))
MISSING = []


def plain(html):
    """The guide's HTML (<br>, <b>, <i>) as plain text."""
    return re.sub(r"<[^>]+>", "", html.replace("<br>", "\n")).strip()


def T(text):
    """(en, id) for a text of the guide. Chinese-only text stays as it is; Serbian needs trN.json."""
    text = plain(text)
    if not SERBIAN.search(re.sub(r"\{.*?\}", "", text)):
        return text, text
    if text not in TR:
        MISSING.append(text)
        return text, text
    return tuple(TR[text])


def label(text):
    en = id_ = plain(text)
    for sr, e, i in LABEL_WORDS:
        en, id_ = en.replace(sr, e), id_.replace(sr, i)
    assert not SERBIAN_ONLY.search(en + id_), text
    return en, id_


def pos(p):
    parts = [POS[x if x.endswith(".") or x == "izraz" else x + "."] for x in p.replace("./", "|").replace("/", "|").split("|")]
    return " / ".join(a for a, _ in parts), " / ".join(b for _, b in parts)


def bare(formula):
    """A formula without the guide's {highlight} braces."""
    return formula.replace("{", "").replace("}", "")


def chunks(items, size):
    return [items[i:i + size] for i in range(0, len(items), size)]


def lesson(n):
    """CHAPTER, SLIDES, QUIZ, QUIZ_NOTE and STORIES of lesson n (7–11)."""
    G = next(l for l in DATA["l"] if l["n"] == n)
    title = T(G["sr"])
    chapter = {"en": f"第{n}课 {G['zh']} ({title[0]})", "id": f"第{n}课 {G['zh']} ({title[1]})"}
    slides = [S("WHAT", ("[ADDED] Where this lesson comes from", "[ADDED] Sumber pelajaran ini"),
                [L(G["zh"], G["p"], *title)], intro=(
        f"Lessons 7–11 come from a classmate's study guide (written in Serbian), not from the teacher's PPT. "
        f"It follows the textbook, pages {G['pg']}. The 汉字 and pinyin are the guide's; every explanation and "
        f"translation was translated for this site. Check anything that looks odd with your teacher or the book.",
        f"Pelajaran 7–11 diambil dari panduan belajar teman sekelas (berbahasa Serbia), bukan dari PPT guru. "
        f"Isinya mengikuti buku, halaman {G['pg']}. 汉字 dan pinyin dari panduan itu; semua penjelasan dan "
        f"terjemahan diterjemahkan untuk situs ini. Cek dengan guru atau buku kalau ada yang terasa aneh."),
        check=((f"Which pages of the textbook does lesson {n} cover?", f"Pages {G['pg']}."),
               (f"Pelajaran {n} mencakup halaman berapa di buku?", f"Halaman {G['pg']}.")))]

    # New words: five per slide, each with the guide's example sentence
    groups = chunks(G["w"], 5)
    for gi, group in enumerate(groups, 1):
        names = " · ".join(w[0] for w in group)
        first = T(group[0][3])
        slides.append(S("WHAT", (f"New words {gi}/{len(groups)}: {names}", f"Kosakata baru {gi}/{len(groups)}: {names}"),
                        [L(w[4], w[5], *T(w[6])) for w in group],
                        word=[W(w[0], w[1], pos(w[2]), T(w[3])) for w in group],
                        check=((f'Which word means "{first[0]}"?', f"{group[0][0]} {group[0][1]}"),
                               (f'Kata mana yang artinya "{first[1]}"?', f"{group[0][0]} {group[0][1]}"))))
    if G["xw"]:
        first = T(G["xw"][0][2])
        slides.append(S("WHAT", ("Extra words from the exercises", "Kosakata tambahan dari latihan"), [],
                        word=[W(w[0], w[1], ("", ""), T(w[2])) for w in G["xw"]],
                        check=((f'Which word means "{first[0]}"?', f"{G['xw'][0][0]} {G['xw'][0][1]}"),
                               (f'Kata mana yang artinya "{first[1]}"?', f"{G['xw'][0][0]} {G['xw'][0][1]}"))))

    # Grammar: the formulas, the explanation, examples, and the guide's common mistakes
    for g in G["g"]:
        name, sub = T(g["t"]), T(g["s"])
        forms = [tuple(bare(x) for x in T(f)) for f in g["f"]]
        body = tuple(f"{sub[k]}\n\n" + "\n".join("• " + f[k] for f in forms) for k in (0, 1))
        explain = T(g["x"])
        mistakes = [(w[0], w[1], T(w[3])) for w in g["w"]]
        if len(mistakes) > 1:
            more = [("\n\nMore mistakes:", "\n\nKesalahan lain:")]
            explain = tuple(explain[k] + more[0][k] + "".join(f"\n✗ {m[0]} → ✓ {m[1]} ({m[2][k]})" for m in mistakes[1:])
                            for k in (0, 1))
        if mistakes:
            check = ((f"Fix: {mistakes[0][0]}", mistakes[0][1]), (f"Perbaiki: {mistakes[0][0]}", mistakes[0][1]))
        else:
            e = T(g["e"][0][2])
            check = ((f"Say in Chinese: {e[0]}", g["e"][0][0]), (f"Katakan dalam bahasa Mandarin: {e[1]}", g["e"][0][0]))
        slides.append(S("HOW", (f"Grammar: {name[0]}", f"Tata bahasa: {name[1]}"),
                        [L(e[0], e[1], *T(e[2])) for e in g["e"]], intro=body, explain=explain,
                        wr=(mistakes[0][0], mistakes[0][1], mistakes[0][2]) if mistakes else None, check=check))

    # The textbook texts, retold by the guide's author, with their true/false and question exercises
    stories, quiz_texts = {}, []
    for ti, t in enumerate(G["t"], 1):
        where = label(t["b"])
        parts = chunks(t["p"], 8)
        for pi, part in enumerate(parts, 1):
            count = f" ({pi}/{len(parts)})" if len(parts) > 1 else ""
            q0 = t["q"][0] if t["q"] else None
            check = (((f"{q0[0]}", q0[2]), (f"{q0[0]}", q0[2])) if q0 else
                     (("Retell the text in one sentence.", t["p"][0][0]), ("Ceritakan teks ini dalam satu kalimat.", t["p"][0][0])))
            slides.append(S("WHAT", (f"Text {ti}: {t['t']}{count}", f"Teks {ti}: {t['t']}{count}"),
                            [L(p[0], p[1], *T(p[2])) for p in part], intro=where, check=check))
        key = f"T{ti}"
        stories[key] = {"title": f"{t['t']} · {where[0]}", "lines": [line(p[0], p[1], *T(p[2])) for p in t["p"]]}
        for tf in t["tf"]:
            q = Q(f"{where[0]} · 判断", (f"True or false? {tf[0]}\n{tf[1]}", f"Benar atau salah? {tf[0]}\n{tf[1]}"),
                  [("✓ true (对)", "✓ benar (对)"), ("✗ false (错)", "✗ salah (错)")], 0 if tf[2] else 1,
                  (f"{tf[3]}\n{tf[4]}", f"{tf[3]}\n{tf[4]}"))
            q["story"] = key
            quiz_texts.append(q)
        for tq in t["q"]:
            q = O(f"{where[0]} · 回答问题", (f"{tq[0]}\n{tq[1]}", f"{tq[0]}\n{tq[1]}"),
                  (f"{tq[2]}\n{tq[3]}", f"{tq[2]}\n{tq[3]}"))
            q["story"] = key
            quiz_texts.append(q)

    # Question-and-answer patterns, then the answers to the textbook exercises
    pairs = [l for s in G["s"] for l in (L("A：" + s[0], "A: " + s[1], *("A: " + x for x in T(s[2]))),
                                          L("B：" + s[3], "B: " + s[4], *("B: " + x for x in T(s[5]))))]
    slides.append(S("HOW", ("Useful questions and answers", "Tanya-jawab yang berguna"), pairs,
                    check=((G["s"][0][0], G["s"][0][3]), (G["s"][0][0], G["s"][0][3]))))
    keys = [(label(k[0]), [T(x) for x in plain(k[1]).split("\n")]) for k in G["k"]]
    first = re.split(r"\s·\s", keys[0][1][0][0])[0]
    slides.append(S("REMEMBER", ("Answers to the textbook exercises", "Kunci latihan buku"), [],
                    intro=tuple("\n\n".join(lab[k] + "".join("\n" + a[k] for a in ans) for lab, ans in keys)
                                for k in (0, 1)),
                    check=((f"{keys[0][0][0]}: answer 1?", first), (f"{keys[0][0][1]}: jawaban 1?", first))))

    # The guide's own exercises
    quiz = []
    for q in G["q"]:
        src = {"m": "选择", "o": "排列", "f": "改错", "p": "翻译"}[q["k"]]
        if q["k"] == "m":
            pairs = list(zip(q["o"], q["op"]))  # the guide puts the right option first; its page shuffles them
            random.Random(q["id"]).shuffle(pairs)
            answer = next(i for i, (o, _) in enumerate(pairs) if q["q"].replace("____", o) == q["z"])
            why = T(q["h"]) if q.get("h") else ("", "")
            note = T(q["note"]) if q.get("note") else None
            ask = f"{q['q']}\n{q['p']}"
            quiz.append(Q(src, ((f"({note[0]}) " if note else "") + ask, (f"({note[1]}) " if note else "") + ask),
                          [f"{o} {p}" for o, p in pairs], answer,
                          tuple(f"{why[k]}\n{q['z']} {q['zp']}".strip() for k in (0, 1))))
        elif q["k"] == "o":
            meaning = T(q["s"])
            mixed = list(q["w"])  # the guide lists the words in the right order; its page shuffles them
            rng = random.Random(q["id"])  # the same order on every build
            while mixed == q["w"] and len(set(q["w"])) > 1:
                rng.shuffle(mixed)
            words = " / ".join(mixed)
            quiz.append(F(src, (f"Put the words in order: {words}\n({meaning[0]})", f"Susun kata-katanya: {words}\n({meaning[1]})"),
                          list(dict.fromkeys([q["z"]] + q.get("ok", []))), (f"{q['z']}\n{q['zp']}", f"{q['z']}\n{q['zp']}")))
        elif q["k"] == "f":
            why = T(q["h"]) if q.get("h") else ("", "")
            quiz.append(F(src, (f"Fix the error: {q['x']}", f"Perbaiki kesalahannya: {q['x']}"), [q["z"]],
                          tuple(f"{why[k]}\n{q['z']} {q['zp']}".strip() for k in (0, 1))))
        else:
            meaning = T(q["s"])
            hint = T(q["h"]) if q.get("h") else None
            quiz.append(O(src, (f"Say it in Chinese: {meaning[0]}", f"Katakan dalam bahasa Mandarin: {meaning[1]}"),
                          tuple(f"{q['z']}\n{q['zp']}" + (f"\n({('Pattern', 'Pola')[k]}: {hint[k]})" if hint else "")
                                for k in (0, 1))))
    note = {"en": "[NOTE] These exercises come from the classmate's study guide, not the teacher's PPT. 选择: pick one. "
                  "排列 and 改错: type the whole sentence; punctuation and spaces don't count. 翻译 and 回答问题 "
                  "show a sample answer and are not scored. True/false and question items come with their text.",
            "id": "[NOTE] Latihan ini dari panduan belajar teman sekelas, bukan dari PPT guru. 选择: pilih satu. "
                  "排列 dan 改错: ketik seluruh kalimat; tanda baca dan spasi tidak dihitung. 翻译 dan 回答问题 "
                  "menampilkan contoh jawaban dan tidak dinilai. Soal benar/salah dan tanya-jawab disertai teksnya."}
    check_done(chapter, slides, quiz + quiz_texts)
    return chapter, slides, quiz + quiz_texts, note, stories


def review():
    """The guide's ten side-by-side comparisons (了 / 过 / 是……的, 的 / 地 / 得 …) as slides."""
    slides = []
    for c in DATA["c"]:
        name, note = T(c["t"]), T(c["n"])
        rows = [(T(r[0]), T(r[1]), r[2], r[3], T(r[4])) for r in c["r"]]
        first = rows[0]
        slides.append(S("REMEMBER", (f"Compare: {name[0]}", f"Bandingkan: {name[1]}"),
                        [L(r[2], r[3], *(f"{r[0][k]} ({r[1][k]}): {r[4][k]}" for k in (0, 1))) for r in rows],
                        intro=note,
                        check=((f'Which pattern: "{first[4][0]}"?', f"{first[2]} ({first[0][0]})"),
                               (f'Pola yang mana: "{first[4][1]}"?', f"{first[2]} ({first[0][1]})"))))
    chapter = {"en": "复习 第7–11课 (Review: patterns side by side)", "id": "复习 第7–11课 (Ringkasan: pola berdampingan)"}
    check_done(chapter, slides, [])
    return chapter, slides


def check_done(chapter, slides, quiz):
    """Stop the build when a translation is missing or Serbian text would reach the site."""
    if MISSING:
        raise SystemExit("Missing translations (add them to data/trN.json):\n" + "\n".join(dict.fromkeys(MISSING)))
    text = json.dumps([chapter, slides, quiz], ensure_ascii=False)
    found = sorted(set(SERBIAN_ONLY.findall(text)))
    assert not found, f"Serbian letters {found} in {chapter['en']}"
