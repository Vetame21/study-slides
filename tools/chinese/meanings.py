"""What a quiz card shows after a fill-in or 改错 question of lessons 7–11 and the final mock is answered:
the answer word's pinyin and meaning, and the translation of the whole sentence.

Sentence translations are in data/quiz_tr.json, keyed by the sentence as the question shows it (blanks kept), or by
the corrected sentence for 改错; punctuation doesn't matter. Word meanings come from the lessons' word boxes; GLOSS has
the words that are not in a box, or that mean something else in these exercises. A missing one stops the build.
"""
import json, os, re

TR_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "quiz_tr.json")
GLOSS = {
    "刮": ("guā", "to blow (wind)", "bertiup (angin)"),
    "而且": ("érqiě", "and also, moreover", "dan juga, lagi pula"),
    "博物馆": ("bówùguǎn", "museum", "museum"),
    "要": ("yào", "about to, going to (要……了)", "akan, sebentar lagi (要……了)"),
    "去": ("qù", "to go (away from the speaker)", "pergi (menjauhi pembicara)"),
    "来": ("lái", "to come (towards the speaker)", "datang (mendekati pembicara)"),
    "拿": ("ná", "to take, to get", "mengambil, membawa"),
    "参观": ("cānguān", "to visit (a place)", "mengunjungi (tempat)"),
    "中药": ("zhōngyào", "Chinese medicine (the medicine itself)", "obat tradisional Tiongkok"),
    "感冒": ("gǎnmào", "a cold; to catch a cold", "flu, masuk angin"),
    "院": ("yuàn", "in 住院 zhù yuàn: to be in hospital", "dalam 住院 zhù yuàn: dirawat di rumah sakit"),
    "就": ("jiù", "soon, already, then", "segera, sudah, langsung"),
    "快": ("kuài", "about to (快……了); quickly", "hampir (快……了); cepat"),
    "次": ("cì", "time(s), counts how often", "kali (menghitung berapa kali)"),
    "遍": ("biàn", "time(s), from start to finish", "kali (dari awal sampai habis)"),
    "了": ("le", "done, or something changed", "sudah selesai, atau ada perubahan"),
    "过": ("guo", "have done before (experience)", "pernah (pengalaman)"),
    "跟": ("gēn", "with; A 跟 B 一样 = A is the same as B", "dengan; A 跟 B 一样 = A sama dengan B"),
    "比": ("bǐ", "than (comparing)", "daripada (membandingkan)"),
    "贵": ("guì", "expensive", "mahal"),
    "重": ("zhòng", "heavy", "berat"),
    "对": ("duì", "after a verb: correctly", "setelah kata kerja: dengan benar"),
    "错": ("cuò", "after a verb: wrongly", "setelah kata kerja: salah"),
    "好": ("hǎo", "after a verb: done and ready", "setelah kata kerja: beres, siap"),
    "完": ("wán", "after a verb: finished", "setelah kata kerja: selesai, habis"),
    "见": ("jiàn", "after 听/看: perceived (heard, seen)", "setelah 听/看: tertangkap (terdengar, terlihat)"),
    "到": ("dào", "after a verb: reached, found, or to a place", "setelah kata kerja: sampai, ketemu, atau ke suatu tempat"),
    "给": ("gěi", "after a verb: to (someone)", "setelah kata kerja: kepada (seseorang)"),
}
HALVES = {"发": "发财", "财": "发财"}  # 发了财: one bank word split over two blanks


def sentence(q):
    """The Chinese sentence of a question: the corrected one for 改错, else the question without its instruction lines."""
    if q["source"].startswith("六"):
        return q["accept"][0]
    text = next(l for l in q["q"]["en"].split("\n") if "____" in l)
    return re.sub(r" \(\d blanks\)$", "", text)


def add_meanings(slides, questions):
    """Give every typed question a `mean` field: the sentence's translation, the answer words, and each word's meaning."""
    norm = lambda s: re.sub(r"_+", "_", re.sub(r"[^\w]", "", s))
    tr = {norm(k): v for k, v in json.load(open(TR_FILE, encoding="utf-8")).items()}
    words = {w["hz"]: {"py": w["py"], **w["mean"]} for s in slides for w in s.get("word", [])}
    words.update({hz: {"py": py, "en": en, "id": id} for hz, (py, en, id) in GLOSS.items()})
    missing = []
    for q in questions:
        if "accept" not in q:
            continue
        s, answer = sentence(q), []
        if not q["source"].startswith("六"):
            parts = [q["accept"][0]]
            if s.count("____") > 1:  # "G. 爱 / G. 爱" → 爱, 爱
                parts = [re.sub(r"^[A-Z]\. ", "", p) for p in q["why"]["en"].split(" / ")]
            answer = list(dict.fromkeys(HALVES.get(p, p) for p in parts))
        shown = list(dict.fromkeys(answer + [re.sub(r"^[A-Z]\.", "", w) for w in q.get("bank", [])]))
        gaps = [f"word {w}" for w in shown if w not in words] + ([] if norm(s) in tr else [f"sentence {s}"])
        missing += gaps
        if not gaps:
            q["mean"] = {"tr": tr[norm(s)], "answer": answer, "words": {w: words[w] for w in shown}}
    assert not missing, "no meaning for:\n" + "\n".join(dict.fromkeys(missing))
