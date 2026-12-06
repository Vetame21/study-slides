"""PR 6 (Oct 30) · Implementing a function with an 8-to-1 multiplexer, as a tutor-style deck (Indonesian). Built by make_learn.py.
Every data-input list is built from the truth table here and then checked: the MUX it describes must give the function."""
from blocks import *  # noqa: F401,F403
from logic import mux_ones

CHAPTER = 6
TITLE = "Multiplexer"
SUB = "PR 30 Okt: pasang fungsi 4 variabel pakai MUX 8-ke-1"

N = ["A", "B", "C", "D"]
ON = [0, 4, 5, 8, 12, 13, 14]


def data_inputs(names, sel, on):
    """For each select value, look at the two rows (data variable 0 and 1) and pick 0, 1, x or x'."""
    var = [v for v in names if v not in sel][0]
    n, rows = len(names), []
    for s in range(2 ** len(sel)):
        pair = []
        for b in (0, 1):
            val = dict(zip(sel, (s >> (len(sel) - 1 - k) & 1 for k in range(len(sel))))); val[var] = b
            pair.append(sum(val[v] << (n - 1 - k) for k, v in enumerate(names)))
        f = tuple(int(m in on) for m in pair)
        rows.append((s, pair, f, {(0, 0): "0", (1, 1): "1", (0, 1): var, (1, 0): var + "'"}[f]))
    data = [r[3] for r in rows]
    assert mux_ones(sel, data, names) == set(on), (sel, data)
    return var, rows, data


def pair_steps(names, sel, on, title):
    var, rows, data = data_inputs(names, sel, on)
    s_name = "".join(sel)
    lines = [f"{s_name}={s:0{len(sel)}b}: m{a}, m{b} → F = {fa}, {fb} → D{s} = {d}" for s, (a, b), (fa, fb), d in rows]
    plan = []
    for k, (s, (a, b), (fa, fb), d) in enumerate(rows, 1):
        why = {"0": "dua-duanya 0 → **0**", "1": "dua-duanya 1 → **1**", var: f"ngikutin {var} → **{var}**", var + "'": f"kebalikan {var} → **{var}'**"}[d]
        note = (f"Tiap nilai select punya **dua baris** truth table: {var} = 0 dan {var} = 1. " if k == 1 else "") + f"F = {fa}, {fb}: {why}."
        plan.append((k, [[s_name, f"{s:0{len(sel)}b}"], [f"m ({var}=0, {var}=1)", f"m{a}, m{b}"], ["F", f"{fa}, {fb}"]],
                     ", ".join(f"D{j}={x}" for j, x in enumerate(data[:k])), note))
    return steps("\n".join(lines), plan, title), data


TEACHER_STEPS, TEACHER = pair_steps(N, ["B", "C", "D"], ON, "select = BCD, data = A")
ABC_STEPS, ABC = pair_steps(N, ["A", "B", "C"], ON, "select = ABC, data = D")
assert TEACHER == ["1", "0", "0", "0", "1", "1", "A", "0"]                 # the teacher's answer: D0=D4=D5=1, D6=A, others 0
assert ABC == ["D'", "0", "1", "0", "D'", "0", "1", "D'"]                  # the teacher's second answer


def mux_quiz(q, names, sel, on, options, why):
    """Options are data-input lists; exactly one must make the MUX equal the function."""
    good = [k for k, o in enumerate(options) if mux_ones(sel, o.split(", "), names) == set(on)]
    assert len(good) == 1, (q, good)
    return quiz(q, ["D0..D{} = {}".format(len(o.split(", ")) - 1, o) for o in options], good[0], why)


SLIDES = [
    section("Multiplexer", "PR 30 Okt. MUX = **saklar pilih**: select-nya nentuin input data mana yang diterusin ke output."),

    slide("Soal PR-nya",
        md("""
        Pasang fungsi ini pakai **MUX 8-ke-1**:

        **F(A,B,C,D) = Σ(0, 4, 5, 8, 12, 13, 14)**
        """),
        tutor("Masalahnya: F punya **4** variabel, MUX 8-ke-1 cuma punya **3** select. Jadi 3 variabel masuk select, variabel ke-4 masuk ke **input data**. Itu triknya.")),

    slide("Target PR ini",
        goals("Ngerti cara kerja MUX: **Y = Di** dengan i = nilai select",
              "Bikin **tabel pasangan** buat nentuin D0–D7 (isinya 0, 1, x, atau x')",
              "Pasang fungsi 4 variabel di MUX 3 select",
              "Ngerti kenapa pilihan select **ngaruh** ke rangkaiannya")),

    section("Cara kerja MUX", "Select = alamat. Input data di alamat itu yang keluar."),

    slide("MUX 8-ke-1 (74x151)",
        md("""
        | Select S2 S1 S0 | Output Y |
        |---|---|
        | 000 | D0 |
        | 001 | D1 |
        | … | … |
        | 111 | D7 |

        Rumusnya: **Y = S2'S1'S0'·D0 + S2'S1'S0·D1 + … + S2S1S0·D7**. Tiap Di dikali minterm select-nya.
        """),
        tutor("Kalau fungsinya cuma 3 variabel, gampang: semua masuk select, terus **Di = F di baris i** (0 atau 1). Yang 4 variabel butuh satu langkah lagi.")),

    section("Cara guru: select = BCD", "Solusi guru di PDF pakai B, C, D sebagai select dan A sebagai data."),

    slide("Tabel pasangan (select BCD)",
        TEACHER_STEPS,
        md("Aturannya: **(0, 0) → 0**, **(1, 1) → 1**, **(0, 1) → A**, **(1, 0) → A'**."),
        trap("Kalau A yang jadi data, pasangannya itu **mi dan mi+8** (A = bit paling gede, bobot 8). Bukan dua minterm sebelahan.")),

    slide("Hasil cara guru",
        md("**D0 = D4 = D5 = 1, D6 = A, D1 = D2 = D3 = D7 = 0**. Select S2 S1 S0 = B C D."),
        mux(N, ["B", "C", "D"], TEACHER, ON, "select BCD"),
        tutor("Klik A, B, C, D. Baris D yang kepilih nyala, dan tanda ✓ nunjukin Y sama dengan F. Coba semua 16 kombinasi kalau mau yakin.")),

    section("Cara kedua: select = ABC", "Solusi guru juga nunjukin versi ini. Dua-duanya bener."),

    slide("Tabel pasangan (select ABC)",
        ABC_STEPS,
        md("Di sini D yang jadi data, jadi pasangannya **m2i dan m2i+1** (sebelahan)."),
        trap("D' butuh **inverter** buat D. Versi BCD gak butuh inverter sama sekali (isinya cuma 0, 1, A), jadi lebih murah.")),

    slide("Hasil cara kedua",
        md("**D0 = D4 = D7 = D', D1 = D3 = D5 = 0, D2 = D6 = 1**. Select S2 S1 S0 = A B C."),
        mux(N, ["A", "B", "C"], ABC, ON, "select ABC")),

    slide("Ringkasan",
        flow("Pilih 3 variabel buat select (kalau soal gak nentuin; guru pakai BCD)",
             "Bikin tabel: tiap nilai select → dua minterm (variabel data = 0 dan 1) → nilai F-nya",
             "(0,0) → 0, (1,1) → 1, (0,1) → x, (1,0) → x'",
             "Tulis D0–D7, gambar MUX: select, data, enable EN_L = 0, Y = F"),
        md("""
        | Select | D0 | D1 | D2 | D3 | D4 | D5 | D6 | D7 |
        |---|---|---|---|---|---|---|---|---|
        | BCD (guru) | 1 | 0 | 0 | 0 | 1 | 1 | A | 0 |
        | ABC | D' | 0 | 1 | 0 | D' | 0 | 1 | D' |
        """)),

    section("Latihan", "Fungsi baru, cara yang sama."),

    slide("Latihan 1 · 3 variabel, MUX 4-ke-1",
        mux_quiz("**F(A,B,C) = Σ(1, 3, 6, 7)** pakai MUX 4-ke-1, select = **AB**, data = C. D0..D3 = ?", ["A", "B", "C"], ["A", "B"], [1, 3, 6, 7],
                 ["C, C, 0, 1", "C', C', 0, 1", "C, C, 1, 0", "1, 1, 0, 1"],
                 "AB=00: m0=0, m1=1 → **C**. AB=01: m2=0, m3=1 → **C**. AB=10: m4, m5 = 0, 0 → **0**. AB=11: m6, m7 = 1, 1 → **1**.")),

    slide("Latihan 2 · nilai Y",
        quiz("MUX cara guru (select BCD: D0=1, D1=0, D2=0, D3=0, D4=1, D5=1, D6=A, D7=0). Input **ABCD = 0110**. Y = ?",
             ["0", "1", "A", "D6"], 0,
             "Select BCD = 110 = 6 → Y = D6 = A = **0**. Cek: 0110 = m6, dan m6 gak ada di Σ → F = 0. ✓")),

    slide("Latihan 3 · 4 variabel",
        mux_quiz("**F(A,B,C,D) = Σ(1, 2, 3, 7, 9, 10, 11, 15)** pakai MUX 8-ke-1, select = **ABC**, data = D. D0..D7 = ?", N, ["A", "B", "C"], [1, 2, 3, 7, 9, 10, 11, 15],
                 ["D, 1, 0, D, D, 1, 0, D", "D', 1, 0, D, D', 1, 0, D", "D, 1, 0, 1, D, 1, 0, 1", "1, D, 0, D, 1, D, 0, D"],
                 "ABC=000: m0=0, m1=1 → D. 001: m2, m3 = 1, 1 → 1. 010: m4, m5 = 0 → 0. 011: m6=0, m7=1 → D. Bagian A=1 (100–111) polanya **sama**: D, 1, 0, D.")),

    slide("Latihan 4 · pasangan",
        quiz("F 4 variabel, MUX select = **BCD**, data = **A**. Buat D3, dua minterm yang dilihat itu…",
             ["m3 dan m11", "m6 dan m7", "m3 dan m4", "m6 dan m14"], 0,
             "BCD = 011 dan A = 0 / 1 → 0011 = **m3** dan 1011 = **m11**. A bobotnya 8, jadi pasangannya m3 dan m3+8.")),

    slide("Latihan 5 · aturan",
        quiz("Di tabel pasangan, F = **1 kalau data-nya 0** dan **0 kalau data-nya 1**. Di diisi apa?",
             ["Komplemen variabel data (x')", "Variabel data (x)", "1", "0"], 0,
             "F kebalikan dari variabel data → **x'** (butuh inverter). Kalau F sama dengan data → x. Kalau dua-duanya sama → 0 atau 1.")),
]
