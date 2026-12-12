"""PR 7 (Nov 6) · State machine analysis, as a tutor-style deck (Indonesian). Built by make_learn.py.
The transition/output table is computed here from the circuit's equations, so every cell on a slide is right."""
from blocks import *  # noqa: F401,F403

CHAPTER = 7
TITLE = "Analisis state machine"
SUB = "PR 6 Nov: dari rangkaian flip-flop ke tabel state dan diagram state"

COLS = ["00", "01", "11", "10"]                       # XY in Gray order, like the teacher's table
NAME = {"00": "A", "01": "B", "10": "C", "11": "D"}   # state Q0Q1 → name (the lecturer writes Q0 first)


def nxt(q1, q0, x, y):
    """The circuit: D0 = X·Y, D1 = X', Z = X·Y·Q0 + Q1 (D flip-flops: Q* = D)."""
    return 1 - x, x & y, (x & y & q0) | q1   # Q1*, Q0*, Z


TABLE, RAW = {}, {}
for q in ["00", "01", "10", "11"]:
    TABLE[NAME[q]], RAW[q] = {}, {}
    for c in COLS:
        q1, q0, z = nxt(int(q[1]), int(q[0]), int(c[0]), int(c[1]))   # q = Q0Q1
        TABLE[NAME[q]][c] = [NAME[f"{q0}{q1}"], z]
        RAW[q][c] = f"{q0}{q1}, {z}"
# the teacher's table
assert {s: [f"{TABLE[s][c][0]},{TABLE[s][c][1]}" for c in COLS] for s in "ABCD"} == {   # the lecturer's state/output table
    "A": ["B,0", "B,0", "C,0", "A,0"], "B": ["B,1", "B,1", "C,1", "A,1"], "C": ["B,0", "B,0", "C,1", "A,0"], "D": ["B,1", "B,1", "C,1", "A,1"]}
assert not any(TABLE[s][c][0] == "D" for s in TABLE for c in COLS)   # D can never be reached

SEQ = ["11", "11", "10", "00", "01", "11"]


def table_md(raw):
    head = "| Q0Q1 | " + " | ".join(f"XY={c}" for c in COLS) + " |\n|---|" + "---|" * len(COLS) + "\n"
    if raw: return head + "\n".join(f"| {q} | " + " | ".join(RAW[q][c] for c in COLS) + " |" for q in RAW)
    head = head.replace("Q0Q1", "State")
    return head + "\n".join(f"| {NAME[q]} ({q}) | " + " | ".join(f"{TABLE[NAME[q]][c][0]}, {TABLE[NAME[q]][c][1]}" for c in COLS) + " |" for q in RAW)


def fill_steps():
    """Filling the transition/output table one cell group at a time, for state C (Q0Q1 = 10)."""
    lines = [f"XY={c}: Q0* = XY = {int(c[0]) & int(c[1])}, Q1* = X' = {1 - int(c[0])}, Z = XYQ0 + Q1 = {nxt(0, 1, int(c[0]), int(c[1]))[2]}" for c in COLS]
    plan = []
    for k, c in enumerate(COLS, 1):
        q1, q0, z = nxt(0, 1, int(c[0]), int(c[1]))   # state C: Q0 = 1, Q1 = 0
        note = ("Ambil satu baris: state **C = 10** (Q0 = 1, Q1 = 0; urutan bit kayak dosen, **Q0 dulu**). Isi tiap kolom XY pakai persamaan." if k == 1 else
                "Cuma di sini **Z = 1** buat state 10: X = Y = 1 **dan** Q0 = 1." if z else "")
        plan.append((k, [["X", c[0]], ["Y", c[1]], ["Q0*Q1*", f"{q0}{q1}"], ["Z", z]],
                     "baris 10: " + " | ".join(RAW["10"][x] for x in COLS[:k]), note))
    return steps("\n".join(lines), plan, "isi baris state 10")


SLIDES = [
    section("Analisis state machine", "PR 6 Nov. Dikasih **rangkaian** (flip-flop + gerbang), disuruh nyari **apa yang dia lakuin**: tabel state dan diagram state."),

    slide("Soal PR-nya",
        figure("img/hw/hw7-state-machine.png"),
        md("""
        Analisis state machine ini. Tulis **state table** dan **state diagram**.

        Isi rangkaiannya:
        - Dua **D flip-flop** dengan clock yang sama, outputnya **Q0** dan **Q1**
        - Gerbang AND: X dan Y → masuk ke **D0**
        - Inverter: X → masuk ke **D1**
        - Output **Z** = OR dari Q1 dan (AND dari XY dengan Q0)
        """),
        tutor("Analisis itu kebalikan dari desain: rangkaiannya udah ada, kita nyari tabelnya. Langkahnya **selalu sama**, tinggal diikutin.")),

    slide("Target PR ini",
        goals("Tulis **persamaan eksitasi, transisi, dan output** dari rangkaian",
              "Isi **tabel transisi/output** (state × input)",
              "Kasih nama state, gambar **diagram state**",
              "Bedain mesin **Mealy** dan **Moore**")),

    section("Langkah 1: persamaan", "Baca rangkaian jadi rumus."),

    slide("Empat langkah analisis",
        flow("**Persamaan eksitasi**: apa yang masuk ke tiap input flip-flop (D0 = …, D1 = …)",
             "**Persamaan karakteristik**: D flip-flop → **Q∗ = D** (state berikutnya = D waktu clock)",
             "**Persamaan transisi**: gabungin dua di atas → Q0* = …, Q1* = …",
             "**Persamaan output**: Z = … , terus isi **tabel** dan gambar **diagram**")),

    slide("Persamaan dari rangkaian",
        steps("""
        D0 = X·Y
        D1 = X'
        Q0* = D0 = X·Y
        Q1* = D1 = X'
        Z = X·Y·Q0 + Q1
        """, [
            (1, [["eksitasi", "D0"]], "D0 = XY", "AND dari X dan Y masuk ke flip-flop atas."),
            (2, [["eksitasi", "D1"]], "D0 = XY, D1 = X'", "Inverter X masuk ke flip-flop bawah."),
            (3, [["karakteristik", "Q* = D"]], "Q0* = XY", "D flip-flop cuma **nyalin D** waktu clock naik."),
            (4, [["karakteristik", "Q* = D"]], "Q0* = XY, Q1* = X'", "Itu persamaan transisinya."),
            (5, [["output", "Z"]], "Z = XYQ0 + Q1", "AND kedua (XY dengan Q0) masuk ke OR bareng Q1."),
        ], "rangkaian → rumus"),
        trap("Q0* dan Q1* di sini **gak bergantung sama state sekarang**, cuma sama X dan Y. Itu bukan salah hitung, rangkaiannya emang gitu.")),

    slide("Mealy atau Moore?",
        cards(("Moore", "output **cuma** bergantung ke state (Z = f(Q))"),
              ("Mealy", "output bergantung ke state **dan input** (Z = f(Q, X, Y))"),
              ("Mesin ini", "Z = XYQ0 + Q1 → ada X, Y → **Mealy**")),
        tutor("Cara cepet: liat rumus output. Ada variabel input di situ? Mealy. Cuma Q doang? Moore.")),

    section("Langkah 2: tabel", "Baris = state sekarang (Q0Q1, urutan bit kayak dosen), kolom = input XY. Isi: state berikutnya, output."),

    slide("Isi satu baris",
        fill_steps(),
        tutor("Tiap sel = **Q0∗Q1∗, Z** (Q0 ditulis duluan, kayak tabel dosen). Q0∗ tinggal liat XY, Q1∗ tinggal liat X, Z liat Q1 dulu: kalau Q1 = 1 langsung Z = 1.")),

    slide("Tabel transisi/output",
        md(table_md(True)),
        md("Polanya: kolom XY = 00 dan 01 → selalu **01**; XY = 11 → **10**; XY = 10 → **00**. Z = 1 di semua baris Q1 = 1 (01 dan 11), plus satu sel (10, XY = 11)."),
        figure("homework/img/ps7-transition-official.png", "Tabel transisi/output dari jawaban dosen")),

    slide("Kasih nama state",
        md("A = 00, B = 01, C = 10, D = 11 (bit Q0Q1):\n\n" + table_md(False)),
        figure("homework/img/ps7-table-official.png", "State/output table dari jawaban dosen"),
        trap("Ikutin dosen: bit ditulis **Q0Q1** dan kolom **00, 01, 11, 10** (Gray, kayak K-map). Kalau lu pakai Q1Q0, isi B dan C ketuker, jadi tulis jelas urutan yang lu pakai.")),

    section("Langkah 3: jalanin", "Liat mesinnya kerja, satu clock per langkah."),

    slide("Mesinnya jalan",
        fsm([(NAME[q], q) for q in ["00", "01", "10", "11"]], "XY", COLS, TABLE, "A", SEQ, "mulai dari A",
            notes=["Mulai di **A**.", "", "XY = 10 → semua state pindah ke **A**.", "", "", ""]),
        tutor("Perhatiin: **state D gak pernah didatengin**. Gak ada panah yang masuk ke D, jadi D cuma mungkin pas baru nyala (power-up).")),

    slide("Diagram state",
        md("""
        Tiap state jadi lingkaran, tiap sel tabel jadi **panah** dengan label **XY / Z**:

| Dari | XY = 00, 01 | XY = 11 | XY = 10 |
        |---|---|---|---|
        | A (00) | → B, Z = 0 | → C, Z = 0 | → A, Z = 0 |
        | B (01) | → B, Z = 1 | → C, Z = 1 | → A, Z = 1 |
        | C (10) | → B, Z = 0 | → C, Z = **1** | → A, Z = 0 |
        | D (11) | → B, Z = 1 | → C, Z = 1 | → A, Z = 1 |

        Jadi dari state mana pun: **X' (00, 01) → B**, **11 → C**, **10 → A**. Gambarnya 4 lingkaran, masing-masing 3 panah keluar. Panah 00 dan 01 boleh digabung jadi satu label "00, 01 / Z".
        """),
        figure("homework/img/ps7-diagram-official.png", "Diagram state dari jawaban dosen (label panah: XY di atas, Z di bawah)"),
        tutor("Mealy: label panah = **input / output** (karena outputnya ikut input). Kalau Moore, outputnya ditulis **di dalam lingkaran**.")),

    slide("Ringkasan",
        cards(("Eksitasi", "D0 = XY, D1 = X'"),
              ("Transisi", "Q0* = XY, Q1* = X' (D flip-flop: Q* = D)"),
              ("Output", "Z = XYQ0 + Q1 → **Mealy**"),
              ("Tabel", "4 state × 4 input, isi Q0*Q1*, Z (Q0 dulu); nama A–D; D gak bisa didatengin"))),

    section("Latihan", "Rangkaian yang sama atau mirip, pertanyaannya beda."),

    slide("Latihan 1 · baca tabel",
        quiz("Mesin PR ini di state **C (Q0Q1 = 10)**, input **XY = 11**. Output dan state berikutnya?",
             ["Z = 1, ke C", "Z = 0, ke C", "Z = 1, ke B", "Z = 0, ke A"], 0,
             "Z = XYQ0 + Q1 = 1·1·1 + 0 = **1**. Q0* = XY = 1, Q1* = X' = 0 → 10 = **C** lagi.")),

    slide("Latihan 2 · Mealy / Moore",
        quiz("Rangkaian lain: Q0* = X ⊕ Q0, Q1* = Q0, output **Z = Q1·Q0'**. Mesin apa?",
             ["Moore", "Mealy", "Dua-duanya", "Bukan state machine"], 0,
             "Rumus output cuma pakai Q1 dan Q0, gak ada X → **Moore**. (Rumus Q* boleh pakai input, yang nentuin cuma rumus output.)")),

    slide("Latihan 3 · urutan",
        quiz("Mesin PR ini mulai di **A**, input berturut-turut **11, 11, 00**. Output Z-nya…",
             ["0, 1, 0", "0, 0, 0", "0, 1, 1", "1, 1, 0"], 0,
             "A --11/0→ C --11/1→ C --00/0→ B. Z = **0, 1, 0**. (Output Mealy diambil **sebelum** clock, dari state sekarang.)")),

    slide("Latihan 4 · persamaan",
        quiz("Rangkaian pakai D flip-flop dengan **D = X + Q**. Persamaan transisinya…",
             ["Q* = X + Q", "Q* = X", "Q* = Q", "Q* = X'Q"], 0,
             "D flip-flop: **Q∗ = D**. Jadi Q∗ tinggal ganti D sama rumusnya: Q∗ = X + Q.")),

    slide("Latihan 5 · state gak kepake",
        quiz("Kenapa state D di mesin PR ini tetep ditulis di tabel?",
             ["Karena itu salah satu dari 4 kombinasi Q0Q1, bisa muncul pas power-up", "Karena ada panah yang masuk ke D", "Karena Z selalu 1 di D", "Gak perlu ditulis"], 0,
             "Dua flip-flop = 4 state (00–11). D gak pernah **didatengin** lewat panah, tapi mesin bisa **mulai** di sana pas nyala, jadi tetep masuk tabel dan diagram.")),
]
assert [TABLE["A"]["11"], TABLE["C"]["11"], TABLE["C"]["00"]] == [["C", 0], ["C", 1], ["B", 0]]   # latihan 3
