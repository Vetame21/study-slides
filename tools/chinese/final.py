"""Lessons 7–11, built from the teacher's final review PPT (A班期末复习PPT.pptx) and the final mock paper.

Each lesson's content lives in fN.py (f7.py … f11.py) as plain data: the PPT's word exercise, the 课文 (retyped
from the textbook pages in the PPT), the grammar slides, the drills and the 改错 sentences. lesson(n) turns one
into slides, a quiz in the mock paper's format and the 课文 stories the quiz shows.

The word boxes still come from guide.py (the classmate's guide): they are the textbook's own word lists with
pinyin and meanings, so they are reused instead of retyped.

Pinyin of the Chinese lines is kept in data/pinyin_final.json. A line that is not there yet gets its pinyin from
pypinyin and jieba (pip install pypinyin jieba) and is added; fix a wrong reading in the JSON and re-run build.py.
"""
import json, os, re

from cclib import S, F, O

HERE = os.path.dirname(os.path.abspath(__file__))
PY_FILE = os.path.join(HERE, "data", "pinyin_final.json")
PY = json.load(open(PY_FILE, encoding="utf-8")) if os.path.exists(PY_FILE) else {}
PY_NEW = []
PUNCT = {"，": ",", "。": ".", "？": "?", "！": "!", "、": ",", "：": ":", "；": ";", "“": "“", "”": "”",
         "《": "«", "》": "»", "（": "(", "）": ")", "…": "…", "/": "/"}
FOURTH = "àèìòùǜ"
# Names and places, written as the textbook writes them
PROPER = {"罗兰": "Luólán", "麦克": "Màikè", "玛丽": "Mǎlì", "山本": "Shānběn", "张东": "Zhāng Dōng", "田芳": "Tián Fāng",
          "爱德华": "Àidéhuá", "丹尼丝": "Dānnísī", "小林": "Xiǎo Lín", "小赵": "Xiǎo Zhào", "林老师": "Lín lǎoshī",
          "王老师": "Wáng lǎoshī", "李老师": "Lǐ lǎoshī", "小红": "Xiǎohóng", "小明": "Xiǎomíng", "大山": "Dàshān", "安娜": "Ānnà",
          "北京": "Běijīng", "中国": "Zhōngguó", "香港": "Xiānggǎng", "台湾": "Táiwān", "美国": "Měiguó", "加拿大": "Jiānádà",
          "哈尔滨": "Hā'ěrbīn", "海南岛": "Hǎinán Dǎo", "泰山": "Tài Shān", "西安": "Xī'ān", "敦煌": "Dūnhuáng",
          "颐和园": "Yíhé Yuán", "故宫": "Gùgōng", "长城": "Chángchéng", "深圳": "Shēnzhèn", "上海": "Shànghǎi",
          "孔子": "Kǒngzǐ", "意大利": "Yìdàlì", "广东": "Guǎngdōng", "黄河": "Huánghé", "梁祝": "Liáng Zhù", "英国": "Yīngguó",
          "英汉词典": "Yīng-Hàn Cídiǎn"}
# Words pypinyin reads with a full tone where the textbook has a neutral one, and other fixes
WORDS = {"衣服": "yīfu", "喜欢": "xǐhuan", "东西": "dōngxi", "哥哥": "gēge", "姐姐": "jiějie", "妈妈": "māma", "爸爸": "bàba",
         "时候": "shíhou", "知道": "zhīdao", "朋友": "péngyou", "认识": "rènshi", "漂亮": "piàoliang", "麻烦": "máfan",
         "舒服": "shūfu", "告诉": "gàosu", "热闹": "rènao", "意思": "yìsi", "事儿": "shìr", "那儿": "nàr", "这儿": "zhèr",
         "哪儿": "nǎr", "玩儿": "wánr", "一点儿": "yìdiǎnr", "一会儿": "yíhuìr", "一下儿": "yíxiàr", "一半儿": "yíbànr",
         "慢慢儿": "mànmānr", "花儿": "huār", "冬天": "dōngtiān", "夏天": "xiàtiān", "春天": "chūntiān", "秋天": "qiūtiān",
         "颜色": "yánsè", "历史": "lìshǐ", "小时": "xiǎoshí", "博物馆": "bówùguǎn", "介绍": "jièshào", "以后": "yǐhòu",
         "以前": "yǐqián", "季节": "jìjié", "气候": "qìhòu", "考试": "kǎoshì", "听力": "tīnglì", "听写": "tīngxiě",
         "周末": "zhōumò", "出去": "chūqu", "最近": "zuìjìn", "产生": "chǎnshēng", "画册": "huàcè", "书店": "shūdiàn",
         "改革": "gǎigé", "开放": "kāifàng", "京剧": "jīngjù", "汉字": "Hànzì", "汉语": "Hànyǔ", "英语": "Yīngyǔ",
         "法语": "Fǎyǔ", "中医": "zhōngyī", "中药": "zhōngyào", "中餐": "zhōngcān", "西瓜": "xīguā", "年龄": "niánlíng",
         "左边": "zuǒbian", "右边": "yòubian", "后边": "hòubian", "下边": "xiàbian", "外边": "wàibian", "两边": "liǎngbiān",
         "北边": "běibian", "南边": "nánbian", "东边": "dōngbian", "西边": "xībian", "什么": "shénme", "怎么": "zěnme",
         "为什么": "wèi shénme", "地方": "dìfang", "先生": "xiānsheng", "觉得": "juéde", "关系": "guānxi", "事情": "shìqing",
         "学生": "xuésheng", "葫芦": "húlu", "师傅": "shīfu", "便": "biàn", "顺便": "shùnbiàn", "暖和": "nuǎnhuo",
         "看看": "kànkan", "听听": "tīngting", "坐坐": "zuòzuo", "学学": "xuéxue", "摸一摸": "mō yi mō", "练练": "liànlian",
         "送送": "sòngsong", "说一声": "shuō yì shēng", "肚子": "dùzi", "清楚": "qīngchu", "头发": "tóufa",
         "眼睛": "yǎnjing", "咳嗽": "késou", "名字": "míngzi", "亲耳": "qīn'ěr", "一起": "yìqǐ", "的话": "de huà",
         "着什么急": "zháo shénme jí", "鼻子": "bízi", "一趟": "yí tàng", "一遍": "yí biàn", "一次": "yí cì",
         "地": "de", "感兴趣": "gǎn xìngqù", "不感兴趣": "bù gǎn xìngqù", "一起来": "yìqǐ lái", "是从": "shì cóng",
         "哪国": "nǎ guó", "好了吗": "hǎo le ma", "去一趟": "qù yí tàng", "小赵家": "Xiǎo Zhào jiā"}


def _auto(hz):
    """Pinyin for a new line: jieba cuts it into words, pypinyin reads each word, then the textbook's habits:
    一/不 tone changes, 儿 joined to the syllable before it, 得 as de after a verb, names capitalised."""
    import jieba
    from pypinyin import lazy_pinyin, Style
    for w in list(PROPER) + list(WORDS):
        jieba.add_word(w)
    toks = [t for t in jieba.cut(hz, HMM=False) if t.strip()]  # HMM off: no made-up words like 他来
    read = []  # (token, pinyin) for each token
    for t in toks:
        if t in PROPER:
            read.append((t, PROPER[t]))
        elif t in WORDS:
            read.append((t, WORDS[t]))
        elif all(c in PUNCT or not ("\u4e00" <= c <= "\u9fff") for c in t):
            read.append((t, None))
        else:
            syl = lazy_pinyin(t, style=Style.TONE)
            for i, c in enumerate(t):
                if c == "得" and i == len(t) - 1 and len(t) > 1:
                    syl[i] = "de"
            if t == "得":
                syl = ["de"]
            if t.endswith("的") and len(t) > 1:  # 高高的, 有的: the particle de stands apart
                syl = syl[:-1] + [" de"]
            if t.endswith("儿") and len(t) > 1 and t not in ("女儿", "儿子"):
                syl = syl[:-2] + [syl[-2] + "r"]
            read.append((t, "".join(syl)))
    # 得 + 了/过/到 is the verb dé (得了80分, 得过感冒)
    for i, (t, p) in enumerate(read):
        nxt = read[i + 1][0] if i + 1 < len(read) else ""
        if t == "得" and nxt[:1] in "了过到":
            read[i] = (t, "dé")
    # 一 and 不 change tone before the next syllable
    out = []
    for i, (t, p) in enumerate(read):
        if p is None:
            out.append((t, None))
            continue
        nxt = next((q for _, q in read[i + 1:] if q), "")
        prev = read[i - 1][0] if i else ""
        if t[0] in "一不" and len(t) >= 1:
            first = t[0]
            rest_py = lazy_pinyin(t[1:], style=Style.TONE)[0] if len(t) > 1 else nxt.split(" ")[0]
            if t in WORDS or t in PROPER:
                pass
            elif first == "不" and any(ch in rest_py for ch in FOURTH):
                p = "bú" + p[2:]
            elif first == "一" and not prev.endswith(("第", "十")) and not re.match(r"^(yuè|hào|èr|sān)", rest_py) and rest_py:
                p = ("yí" if any(ch in rest_py for ch in FOURTH) else "yì") + p[2:]
        out.append((t, p))
    # join: words with spaces, punctuation stuck to the word before it
    text = ""
    for t, p in out:
        if p is None:
            s = "".join(PUNCT.get(c, c) for c in t)
            if s in (",", ".", "?", "!", ":", ";", "»", ")", "…", "”"):
                text += s
            elif s in ("«", "(", "“"):
                text += " " + s
            else:
                text += " " + s
        else:
            text += ("" if text.endswith(("«", "(", "“")) else " ") + p
    text = re.sub(r"\s+", " ", text).strip()
    text = re.sub(r'(^|[.?!:)]\s|\()([a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ])', lambda m: m.group(1) + m.group(2).upper(), text)
    return text


def py(hz):
    if hz not in PY:
        PY[hz] = _auto(hz)
        PY_NEW.append(hz)
    return PY[hz]


def save_pinyin():
    if PY_NEW:
        with open(PY_FILE, "w", encoding="utf-8", newline="\n") as f:
            json.dump(PY, f, ensure_ascii=False, indent=1, sort_keys=True)
            f.write("\n")
        print(len(PY_NEW), "new pinyin lines added to data/pinyin_final.json: check them")


def zl(hz, en, id, sp=None):
    """One Chinese line for a slide or a story."""
    d = {"hz": hz, "py": py(hz), "tr": {"en": en, "id": id}}
    return {"sp": sp, **d} if sp else d


def dialogue(lines):
    """("田芳", "汉字", "en", "id"), or (None, …) for a scene note in brackets."""
    return [zl(hz, en, id, sp) for sp, hz, en, id in lines]


def numbered(items, fmt=lambda s: s):
    return "\n".join(f"({i}) {fmt(s)}" for i, s in enumerate(items, 1))


def answers(items):
    return "  ".join(f"({i}) {a}" for i, a in enumerate(items, 1))


def slide(tag, title, lines=None, check=None, intro=None, explain=None, wr=None, word=None, images=None):
    check = check or (("", ""), ("", ""))
    s = S(tag, title, [], check, intro=intro, explain=explain, wr=wr, word=word)
    s.pop("zh", None)
    if lines:
        s["zh"] = lines
    if images:
        s["images"] = [{"src": "img/" + src + ".jpg", "caption": {"en": cap[0], "id": cap[1]}} for src, cap in images]
    if not check[0][0]:
        s.pop("quick_check"), s["id"].pop("quick_check")
    return s


def blanks(n):
    return ("", "") if n == 1 else (f" ({n} blanks)", f" ({n} titik)")


def drill_slide(dr):
    """A drill as word cards. `alt` = {(item, blank): [other right words]}, both counted from 1."""
    alt = dr.get("alt", {})
    items = [{"s": s, "a": [[w] + alt.get((i, k), []) for k, w in enumerate(a, 1)]}
             for i, (s, a) in enumerate(dr["items"], 1)]
    words = [o.split()[0] for o in dr.get("pair", [])]
    words = words or list(dict.fromkeys(w for it in items for slot in it["a"] for w in slot))
    how = ("Drag a word onto its line (or tap a word, then a line). A wrong word bounces back out.",
           "Tarik kata ke garisnya (atau ketuk kata, lalu garisnya). Kata yang salah langsung ditolak.")
    s = slide("HOW", dr["title"], images=dr.get("images"),
              intro=tuple((dr["intro"][k] + "\n\n" if dr.get("intro") else "") + how[k] for k in (0, 1)))
    s["bank"] = {"words": words, "items": items, "reuse": True}  # reuse: cards never fade, each is used many times
    return s


def lesson(n):
    import importlib
    import guide
    d = importlib.import_module(f"f{n}")
    hz, en, id = d.TITLE
    chapter = {"en": f"第{n}课 {hz} ({en})", "id": f"第{n}课 {hz} ({id})"}
    slides, quiz, stories = [], [], {}

    # 1. Opening slide: what's in this lesson
    slides.append(slide("WHAT", (f"{d.EMOJI} 第{n}课 · Final review", f"{d.EMOJI} 第{n}课 · Review final"),
                        [zl(hz, en, id)], intro=d.INTRO,
                        explain=("Everything here follows the teacher's final review PPT: 生词 → 课文 → 语法 → 练习 → 改错. "
                                 "Exercise answers are hidden: think first, then tap Show. The quiz uses the final mock paper's format.",
                                 "Semua isi di sini mengikuti PPT review final dari guru: 生词 → 课文 → 语法 → 练习 → 改错. "
                                 "Jawaban latihan disembunyikan: pikir dulu, lalu ketuk Tampilkan. Kuisnya memakai format simulasi ujian final.")))

    # 2. Word boxes (the textbook's word list, from the guide)
    _, gslides, _, _, _ = guide.lesson(n)
    for s in gslides:
        if s["title"].startswith(("New words", "Extra words")):
            slides.append(s)

    # 3. The PPT's word exercise: 选词填空 with its word bank
    b = d.BANK
    letters = "ABCDEFGHIJKLMN"
    bank = "  ".join(f"{letters[i]}.{w}" for i, w in enumerate(b["words"].split()))
    split = b.get("words_split", {})  # 发 + 了 + 财: two blanks for one bank word
    words = b["words"].split()
    # The site draws a drag-and-drop exercise from `bank`: the words as cards, each ____ as a slot.
    s_bank = slide("WHAT", ("🧩 选词填空: warm-up", "🧩 选词填空: pemanasan"),
                   intro=("Drag each word onto its line (or tap a word, then a line). A wrong word bounces back out. A word can be used again.",
                          "Tarik tiap kata ke garisnya (atau ketuk kata, lalu garisnya). Kata yang salah langsung ditolak. Kata boleh dipakai lagi."))
    s_bank["bank"] = {"words": [f"{letters[i]}.{w}" for i, w in enumerate(words)],
                      "items": [{"s": s, "a": [f"{letters[words.index(split.get(w, w))]}.{split.get(w, w)}" for w in a]}
                                for s, a in b["items"]]}
    slides.append(s_bank)
    letter_of = lambda w: letters[b["words"].split().index(split.get(w, w))]
    for i, (s, a) in enumerate(b["items"], 1):
        letter = letter_of(a[0]) if all(w in split for w in a) else "".join(letter_of(w) for w in a)
        h = blanks(len(a))
        item = F(f"一、选词填空 · {i}", (f"{s}{h[0]}", f"{s}{h[1]}"),
                 ["".join(a), letter], (" / ".join(f"{letter_of(w)}. {w}" for w in a),) * 2)
        item["bank"] = [f"{letters[k]}.{w}" for k, w in enumerate(words)]  # word cards under the answer box
        quiz.append(item)

    # 4. 课文: the dialogue in slides of a few lines, then the PPT's questions
    for t in d.TEXTS:
        lines = dialogue(t["lines"])
        size = 7
        parts = [lines[i:i + size] for i in range(0, len(lines), size)]
        for k, part in enumerate(parts, 1):
            slides.append(slide("WHAT", (f"📖 {t['label']} {t['title']} ({k}/{len(parts)})", f"📖 {t['label']} {t['title']} ({k}/{len(parts)})"),
                                part, intro=t.get("intro") if k == 1 else None,
                                images=t.get("images") if k == 1 else None))
        qs = t["qs"]
        slides.append(slide("WHAT", (f"❓ {t['label']}: questions", f"❓ {t['label']}: pertanyaan"),
                            intro=(numbered([q for q, _ in qs]),) * 2,
                            check=(("Answer each one in Chinese, then check.", "\n".join(f"({i}) {a}" for i, (_, a) in enumerate(qs, 1))),
                                   ("Jawab tiap soal dalam bahasa Mandarin, lalu cek.", "\n".join(f"({i}) {a}" for i, (_, a) in enumerate(qs, 1))))))
        stories[t["key"]] = {"title": f"{t['label']} {t['title']}", "lines": lines}
        for i, (q, a) in enumerate(qs, 1):
            item = O(f"七、阅读理解 · {t['label']} {i}", (q, q), (a + (t.get("note_en", "") if i == t.get("note_q") else ""),
                                                            a + (t.get("note_id", "") if i == t.get("note_q") else "")))
            item["story"] = t["key"]
            quiz.append(item)

    # 5. Grammar, as in the PPT
    for g in d.GRAMMAR:
        lines = [zl(*x) for x in g.get("ex", [])]
        slides.append(slide("HOW", g["title"], lines, check=g.get("check"), intro=g.get("intro"),
                            explain=g.get("explain"), wr=g.get("wr"), images=g.get("images")))

    # 6. Drills: two-word choices (part 二) and fill-ins (part 三) as word cards; 完成句子 with hidden samples
    for dr in d.DRILLS:
        items = dr["items"]
        if not dr.get("open"):
            slides.append(drill_slide(dr))
        else:
            slides.append(slide("HOW", dr["title"],
                                intro=((dr["intro"][0] + "\n\n" if dr.get("intro") else "") + numbered([s for s, _ in items]),
                                       (dr["intro"][1] + "\n\n" if dr.get("intro") else "") + numbered([s for s, _ in items])),
                                images=dr.get("images"),
                                check=(("Fill them in, then check.", answers(["、".join(a) for _, a in items])),
                                       ("Isi dulu, lalu cek.", answers(["、".join(a) for _, a in items])))))
        for i, (s, a) in enumerate(items, 1):
            if dr.get("pair"):  # a word box of two: typed fill-in with that box, as the README asks
                pick = " / ".join(o.split()[0] for o in dr["pair"])
                quiz.append(F(f"二、选词填空 ({pick}) · {i}", (f"{s}\n(Choose: {pick})", f"{s}\n(Pilih: {pick})"), [a[0]],
                              (f"{a[0]}: {dr['why'][a[0]][0]}", f"{a[0]}: {dr['why'][a[0]][1]}")))
                quiz[-1]["bank"] = pick.split(" / ")
            elif dr.get("open"):
                quiz.append(O(f"四、完成句子 · {i}", (s, s), (a[0] + "  [sample from the PPT]", a[0] + "  [contoh dari PPT]")))
            else:
                h = blanks(len(a))
                quiz.append(F(f"三、{dr['part']} · {i}", (f"{dr['ask'][0]}{h[0]}\n{s}", f"{dr['ask'][1]}{h[1]}\n{s}"),
                              ["".join(a)] + dr.get("also", {}).get(i, []), (" / ".join(a),) * 2))
                if "来" in dr["part"]:  # the instruction names the two words; the other fill-ins have no word box
                    quiz[-1]["bank"] = ["来", "去"]

    # 7. Real-life questions (part 五): open, with the PPT's sample when it has one
    for i, (q, a) in enumerate(getattr(d, "ANSWER", []), 1):
        quiz.append(O(f"五、根据实际情况回答问题 · {i}", (q, q), a))

    # 8. 改错句: one slide with all wrong → right, and part 六 of the quiz
    wrong = "\n".join(f"({i}) {w}" for i, (w, _, _) in enumerate(d.FIX, 1))
    right = "\n".join(f"({i}) {r[0]}" for i, (_, r, _) in enumerate(d.FIX, 1))
    slides.append(slide("REMEMBER", ("🛠️ 改错句: spot the mistake", "🛠️ 改错句: temukan kesalahannya"),
                        intro=("Cover the right column and fix each sentence yourself first.",
                               "Tutup kolom kanan dan perbaiki sendiri tiap kalimat dulu."),
                        wr=(wrong, right, ("\n".join(f"({i}) {why[0]}" for i, (_, _, why) in enumerate(d.FIX, 1)),
                                           "\n".join(f"({i}) {why[1]}" for i, (_, _, why) in enumerate(d.FIX, 1))))))
    for i, (w, r, why) in enumerate(d.FIX, 1):
        quiz.append(F(f"六、改错句 · {i}", (f"Correct the sentence: {w}", f"Perbaiki kalimatnya: {w}"), list(r),
                      (f"{r[0]}\n{why[0]}", f"{r[0]}\n{why[1]}")))

    # The quiz in the mock paper's order: 一 二 三 四 五 六 七
    order = "一二三四五六七"
    quiz.sort(key=lambda q: order.index(q["source"][0]))
    note = {"en": "[NOTE] Questions in the final mock paper's format, all taken from the textbook exercises and the teacher's "
                  "review PPT. Typed answers: punctuation and spaces don't count; for a word bank you may type the word or its letter. "
                  "完成句子, 回答问题 and 阅读理解 show a sample answer and are not scored.",
            "id": "[NOTE] Soal dalam format simulasi ujian final, semuanya diambil dari latihan buku dan PPT review guru. "
                  "Jawaban ketik: tanda baca dan spasi tidak dihitung; untuk bank kata boleh ketik katanya atau hurufnya. "
                  "完成句子, 回答问题 dan 阅读理解 menampilkan contoh jawaban dan tidak dinilai."}
    for s in slides:
        s.setdefault("id", {})
    return chapter, slides, quiz, note, stories


def mock():
    """The final mock paper as one quiz: CHAPTER, QUIZ, QUIZ_NOTE, STORIES. Its reading is 第7课 课文（二）."""
    import fmock, f7, f8, f10
    quiz = []
    for i, (s, w, letter) in enumerate(fmock.P1, 1):
        item = F(f"一、选词填空 · {i}", (s, s), [w, letter], (f"{letter}. {w}",) * 2)
        item["bank"] = fmock.BANK1.split()
        quiz.append(item)
    why = {}
    for dr in f8.DRILLS + f10.DRILLS:
        why.update(dr.get("why", {}))
    n = 0
    for opts, items in fmock.P2:
        for s, a in items:
            n += 1
            pick = " / ".join(o.split()[0] for o in opts)
            quiz.append(F(f"二、选词填空 ({pick}) · {n}", (f"{s}\n(Choose: {pick})", f"{s}\n(Pilih: {pick})"), [a],
                          (f"{a}: {why[a][0]}", f"{a}: {why[a][1]}")))
            quiz[-1]["bank"] = pick.split(" / ")
    for i, (part, s, a) in enumerate(fmock.P3, 1):
        h = blanks(len(a))
        quiz.append(F(f"三、{part} · {i}", (f"Fill in{h[0]}\n{s}", f"Isi{h[1]}\n{s}"), ["".join(a)], (" / ".join(a),) * 2))
        if "来" in part:
            quiz[-1]["bank"] = ["来", "去"]
    for i, (s, a) in enumerate(fmock.P4, 1):
        quiz.append(O(f"四、完成句子 · {i}", (s, s), (a, a.replace("sample from the PPT", "contoh dari PPT").replace("ADDED sample", "contoh ADDED"))))
    for i, (s, a) in enumerate(fmock.P5, 1):
        quiz.append(O(f"五、根据实际情况回答问题 · {i}", (s, s), (a, a.replace("sample from the PPT", "contoh dari PPT").replace("ADDED sample", "contoh ADDED"))))
    for i, (w, r, y) in enumerate(fmock.P6, 1):
        quiz.append(F(f"六、改错句 · {i}", (f"Correct the sentence: {w}", f"Perbaiki kalimatnya: {w}"), r, (f"{r[0]}\n{y[0]}", f"{r[0]}\n{y[1]}")))
    t = f7.TEXTS[1]
    story = {"阅读": {"title": "阅读理解 · 我跟你不一样", "lines": dialogue(t["lines"])}}
    for i, (q, a) in enumerate(fmock.P7, 1):
        item = O(f"七、阅读理解 · {i}", (q, q), (a, a))
        item["story"] = "阅读"
        quiz.append(item)
    note = {"en": "[NOTE] The final mock paper (综合汉语三-A), all 7 parts in its order. It has no answer key: the answers come from the "
                  "same questions in the teacher's review PPT, and answers marked [ADDED] were written for this site. "
                  "Parts 四, 五 and 七 show a sample answer and are not scored.",
            "id": "[NOTE] Simulasi ujian final (综合汉语三-A), ketujuh bagian sesuai urutannya. Tidak ada kunci jawaban: jawabannya diambil "
                  "dari soal yang sama di PPT review guru, dan jawaban bertanda [ADDED] dibuat untuk situs ini. "
                  "Bagian 四, 五 dan 七 menampilkan contoh jawaban dan tidak dinilai."}
    return fmock.CHAPTER, quiz, note, story
