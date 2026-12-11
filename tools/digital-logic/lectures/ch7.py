"""Bab 7 · Prinsip desain logika sekuensial (latch, flip-flop, state machine), as a tutor-style lecture deck (Indonesian).
Built by make_lecture.py. Every characteristic equation, state table, timing diagram, minimisation and design result is
computed or checked here, so the tables on the slides cannot drift from the circuit's equations."""
from blocks import *  # noqa: F401,F403
from common import expr_quiz
from logic import ones, same

CHAPTER = 7
TITLE = "Latch, flip-flop, state machine"
SUB = "S-R/D latch, D/J-K/T flip-flop, timing, Mealy/Moore, analisis dan desain state machine"

# ---------- characteristic equations (one-letter names for logic.py) ----------
SRQ, JKQ, TQ = ["S", "R", "Q"], ["J", "K", "Q"], ["T", "Q"]
SR_NEXT = {m for m in range(8) if (m >> 2 & 1) or (not (m >> 1 & 1) and (m & 1))}            # S=1 sets, R=0 holds
assert all((m in ones("S + R'Q", SRQ)) == (m in SR_NEXT) for m in range(8) if not ((m >> 2 & 1) and (m >> 1 & 1)))   # S=R=1 is don't care


def jk(q, j, k): return q if (j, k) == (0, 0) else 0 if (j, k) == (0, 1) else 1 if (j, k) == (1, 0) else 1 - q


assert ones("JQ' + K'Q", JKQ) == {m for m in range(8) if jk(m & 1, m >> 2 & 1, m >> 1 & 1)}
assert ones("TQ' + T'Q", TQ) == {1, 2}

# ---------- J-K timing diagram ----------
J_IN, K_IN = [1, 0, 1, 1, 0, 0], [0, 0, 1, 1, 1, 0]
Q_RUN = [0]
for j, k in zip(J_IN, K_IN): Q_RUN.append(jk(Q_RUN[-1], j, k))
assert Q_RUN == [0, 1, 1, 0, 1, 0, 0]
JK_NAME = {(0, 0): "hold", (0, 1): "reset", (1, 0): "set", (1, 1): "toggle"}
JK_WAVE = wave([f"↑{k}" for k in range(1, 7)],
               [("J", J_IN), ("K", K_IN), ("Q", Q_RUN[1:])],
               [f"Sisi naik {k}: J = {j}, K = {kk} → **{JK_NAME[(j, kk)]}**. Q lama {Q_RUN[k - 1]} → Q baru **{Q_RUN[k]}**." for k, (j, kk) in enumerate(zip(J_IN, K_IN), 1)],
               "J-K flip-flop, Q awal 0")

# ---------- analysis example 1: D flip-flops ----------
NAME2 = {"00": "A", "01": "B", "10": "C", "11": "D"}


def ex1(q1, q0, x):
    """D0 = Q1'·x, D1 = Q1·x + Q0·x, y = (Q0 + Q1)·x'. Returns Q1∗, Q0∗, y."""
    return (q1 & x) | (q0 & x), (1 - q1) & x, (q0 | q1) & (1 - x)


EX1 = {NAME2[q]: {str(x): [NAME2["%d%d" % ex1(int(q[0]), int(q[1]), x)[:2]], ex1(int(q[0]), int(q[1]), x)[2]] for x in (0, 1)} for q in NAME2}
assert EX1 == {"A": {"0": ["A", 0], "1": ["B", 0]}, "B": {"0": ["A", 1], "1": ["D", 0]},
               "C": {"0": ["A", 1], "1": ["C", 0]}, "D": {"0": ["A", 1], "1": ["C", 0]}}       # the lecture's table
EX1_RAW = "| Q1Q0 | x = 0 | x = 1 |\n|---|---|---|\n" + "\n".join(
    f"| {q} | " + " | ".join("%d%d, %d" % ex1(int(q[0]), int(q[1]), x) for x in (0, 1)) + " |" for q in NAME2)
EX1_NAMED = "| S | x = 0 | x = 1 |\n|---|---|---|\n" + "\n".join(
    f"| {n} ({q}) | " + " | ".join(f"{EX1[n][str(x)][0]}, {EX1[n][str(x)][1]}" for x in (0, 1)) + " |" for q, n in NAME2.items())
EX1_SEQ = ["1", "1", "1", "0", "1", "0"]
EX1_STEPS = steps("\n".join(f"x = {x}: Q0∗ = Q1'x = {(1 - 0) & x}, Q1∗ = Q1x + Q0x = {x}, y = (Q0+Q1)x' = {1 - x}" for x in (0, 1)),
                  [(1, [["Q1Q0", "01"], ["x", 0]], "01, x=0 → 00, 1", "Ambil state **01** (Q1 = 0, Q0 = 1). x = 0: Q0∗ = 0, Q1∗ = 0, y = (1 + 0)·1 = **1**."),
                   (2, [["Q1Q0", "01"], ["x", 1]], "01, x=1 → 11, 0", "x = 1: Q0∗ = 1·1 = 1, Q1∗ = 0 + 1 = 1 → **11**, y = 0. Sama kayak cek di slide dosen.")],
                  "isi baris state 01")
assert ex1(0, 1, 0) == (0, 0, 1) and ex1(0, 1, 1) == (1, 1, 0)

# ---------- analysis example 3: J-K flip-flops ----------
COLS = ["00", "01", "11", "10"]


def ex3(q1, q2, x, y):
    """J1 = X, K1 = X·Y, J2 = X', K2 = 0, Z = X·Q1 + Q2."""
    return jk(q1, x, x & y), jk(q2, 1 - x, 0), (x & q1) | q2


EX3 = {q: {c: ex3(int(q[0]), int(q[1]), int(c[0]), int(c[1])) for c in COLS} for q in NAME2}
EX3_WANT = {"00": ["01,0", "01,0", "10,0", "10,0"], "01": ["01,1", "01,1", "11,1", "11,1"],
            "10": ["11,0", "11,0", "00,1", "10,1"], "11": ["11,1", "11,1", "01,1", "11,1"]}
assert {q: ["%d%d,%d" % EX3[q][c] for c in COLS] for q in NAME2} == EX3_WANT                   # the lecture's table
assert same("XQ' + (XY)'Q", "XQ' + X'Q + Y'Q", ["X", "Y", "Q"])                                  # Q1∗ simplification
EX3_RAW = "| Q1Q2 | XY = 00 | 01 | 11 | 10 |\n|---|---|---|---|---|\n" + "\n".join(
    f"| {NAME2[q]} ({q}) | " + " | ".join("%d%d, %d" % EX3[q][c] for c in COLS) + " |" for q in NAME2)

# ---------- 110 sequence detector (Mealy, D flip-flops) ----------
DET = {"A": "00", "B": "10", "C": "11"}
DET_T = {"A": {"0": ["A", 0], "1": ["B", 0]}, "B": {"0": ["A", 0], "1": ["C", 0]}, "C": {"0": ["A", 1], "1": ["C", 0]}}
BY_CODE = {v: k for k, v in DET.items()}
for s, code in DET.items():
    q1, q2 = int(code[0]), int(code[1])
    for x in (0, 1):
        nxt = BY_CODE["%d%d" % (x, q1 & x)]                         # D1 = x, D2 = Q1·x
        assert [nxt, q2 & (1 - x)] == DET_T[s][str(x)], (s, x)       # z = Q2·x'
DET_IN = "1101100"
st, DET_OUT = "A", []
for ch in DET_IN:
    DET_OUT.append(DET_T[st][ch][1]); st = DET_T[st][ch][0]
assert "".join(map(str, DET_OUT)) == "0010010"
st, out = "A", ""
for ch in "0110": out += str(DET_T[st][ch][1]); st = DET_T[st][ch][0]
assert out == "0001"                                                       # the detector quiz

# ---------- design from a state table (lecture 7.4.1), decomposed assignment Q1 Q2 Q3 ----------
AB = ["00", "01", "11", "10"]
T741 = {"INIT": ["A0", "A0", "A1", "A1"], "A0": ["OK0", "OK0", "A1", "A1"], "A1": ["A0", "A0", "OK1", "OK1"],
        "OK0": ["OK0", "OK0", "OK1", "A1"], "OK1": ["A0", "OK0", "OK1", "OK1"]}
Z741 = {"INIT": 0, "A0": 0, "A1": 0, "OK0": 1, "OK1": 1}
CODE741 = {"INIT": "000", "A0": "100", "A1": "101", "OK0": "110", "OK1": "111"}
for s, row in T741.items():
    q1, q2, q3 = map(int, CODE741[s])
    assert Z741[s] == q2                                                                   # Z = Q2
    for ab, nxt in zip(AB, row):
        a, b = int(ab[0]), int(ab[1])
        d = (1, (q3 & a) | (q2 & b) | (q1 & (1 - q3) & (1 - a)), a)                        # D1, D2, D3
        assert "%d%d%d" % d == CODE741[nxt], (s, ab, d, nxt)

# ---------- state minimisation (partition refinement) ----------
MIN_T = {"A": (("B", 0), ("C", 0)), "B": (("A", 0), ("D", 1)), "C": (("A", 0), ("D", 1)), "D": (("D", 0), ("A", 1))}


def refine(t):
    group = {s: tuple(o for _, o in t[s]) for s in t}
    rounds = []
    while True:
        names = {g: k for k, g in enumerate(sorted(set(group.values()), key=str))}
        cls = {s: names[group[s]] for s in t}
        rounds.append(cls)
        new = {s: (cls[s],) + tuple(cls[n] for n, _ in t[s]) for s in t}
        if len(set(new.values())) == len(set(cls.values())): return rounds
        group = new


ROUNDS = refine(MIN_T)
FINAL = ROUNDS[-1]
assert FINAL["B"] == FINAL["C"] and len(set(FINAL.values())) == 3
assert ROUNDS[0]["B"] == ROUNDS[0]["C"] == ROUNDS[0]["D"] != ROUNDS[0]["A"]            # partition 0 on the slide
MIN_TABLE = "| S | x = 0 | x = 1 |\n|---|---|---|\n" + "\n".join(f"| {s} | {a[0]}, {a[1]} | {b[0]}, {b[1]} |" for s, (a, b) in MIN_T.items())

# ---------- T-bird outputs (Q2 Q1 Q0 → one-letter names U V W) ----------
TB = {"IDLE": "000", "L1": "001", "L2": "011", "L3": "010", "R1": "101", "R2": "111", "R3": "110", "LR3": "100"}
LAMPS = {"IDLE": "", "L1": "A", "L2": "AB", "L3": "ABC", "R1": "a", "R2": "ab", "R3": "abc", "LR3": "ABCabc"}
UVW = ["U", "V", "W"]
for lamp, expr in {"A": "U'W + U'V + UV'W'", "B": "U'V + UV'W'", "C": "U'VW' + UV'W'", "a": "U", "b": "UV + UW'", "c": "UW'"}.items():
    assert ones(expr, UVW) == {int(TB[s], 2) for s, l in LAMPS.items() if lamp in l}, lamp

SLIDES = [
    section("Latch, flip-flop, state machine", "Bab 7. Rangkaian yang punya ingatan: outputnya gak cuma tergantung input sekarang."),

    slide("Target bab ini",
        goals("Bedain **kombinasional vs sekuensial**, latch vs flip-flop",
              "Hafal **persamaan karakteristik** S-R, D, J-K, T",
              "Gambar **timing diagram** flip-flop (setup/hold, metastabil)",
              "Bedain **Mealy vs Moore**",
              "**Analisis** state machine: persamaan → tabel → diagram",
              "**Desain** state machine dari kalimat (detektor urutan, minimisasi, assignment)")),

    section("Rangkaian sekuensial", "Logika kombinasional + elemen memori."),

    slide("State dan elemen bistabil",
        md("""
        **Kombinasional**: output cuma tergantung input **sekarang**. **Sekuensial**: output tergantung input sekarang **dan masa lalu**. Masa lalunya disimpen di **elemen memori**.

        **State** = kumpulan output Q semua elemen memori. Dengan n flip-flop ada paling banyak **2ⁿ state**. Pindah state biasanya terjadi tiap tick **clock**.
        """),
        cards(("Elemen bistabil", "dua inverter dalam lingkaran. Dua state stabil (Q = 0 atau 1) dan satu **metastabil** (di tengah, sekitar 2,5 V)"),
              ("Metastabil", "kalau dipaksa pas di tegangan threshold, bisa nyangkut lama sebelum jatuh ke 0 atau 1. Ini alasan ada setup/hold time"),
              ("Latch", "output bisa berubah **kapan aja** selama inputnya ngebolehin. Sensitif **level**"),
              ("Flip-flop", "output cuma berubah di **sisi clock** (naik atau turun). Sensitif **edge**"))),

    section("Latch", "S-R, S'-R', dan D latch."),

    slide("S-R latch (NOR)",
        md("""
        Dua NOR yang saling silang. **S = Set** maksa Q = 1, **R = Reset** maksa Q = 0.

        | S | R | Q∗ | aksi |
        |---|---|---|---|
        | 0 | 0 | Q | **hold** (inget) |
        | 0 | 1 | 0 | reset |
        | 1 | 0 | 1 | set |
        | 1 | 1 | 0 (Q dan Q' dua-duanya 0) | **gak boleh** |

        Persamaan karakteristik (S = R = 1 jadi don't care): **Q∗ = S + R'Q**. Q∗ = nilai Q **berikutnya**.
        """),
        figure("img/lecture/ch7-sr-latch.svg"),
        tutor("NOR dengan satu input 1 pasti ngeluarin 0. Jadi R = 1 \"ngebunuh\" Q, S = 1 ngebunuh Q'. Dan S balik ke 0 gak ngubah apa-apa: itu **ingatan**.")),

    slide("S'-R' latch (NAND) dan latch dengan enable",
        md("""
        Struktur sama pakai NAND. Input **active-low** (0 yang bikin aksi):

        | S' | R' | Q∗ | aksi |
        |---|---|---|---|
        | 1 | 1 | Q | hold |
        | 1 | 0 | 0 | reset |
        | 0 | 1 | 1 | set |
        | 0 | 0 | 1 (dua-duanya 1) | **gak boleh** |
        """),
        cards(("S-R latch dengan enable C", "dua NAND tambahan di depan: S dan R cuma ngaruh waktu **C = 1**. C = 0 → hold"),
              ("D latch", "S = D, R = D'. Input terlarang hilang. **C = 1**: transparan (Q ngikutin D). **C = 0**: hold. **Q∗ = D**"))),

    section("Flip-flop", "D, J-K, T, dan persamaan karakteristiknya."),

    slide("D flip-flop (edge-triggered)",
        md("""
        Dua D latch berurutan (**master-slave**). Hasilnya: Q ngambil nilai D **pas sisi naik** CLK, terus ditahan satu siklus penuh. Kalau ada bulatan di input clock: aktif di **sisi turun**. **Q∗ = D**.

        | D | CLK | Q |
        |---|---|---|
        | 0 | sisi naik | 0 |
        | 1 | sisi naik | 1 |
        | x | gak ada sisi | Q lama |
        """),
        figure("img/lecture/ch7-d-latch-timing.svg"),
        figure("img/lecture/ch7-d-ff-timing.svg"),
        tutor("**Latch vs flip-flop di timing diagram**: latch → liat seluruh waktu enable = 1 (Q ngikutin D, glitch juga lewat). Flip-flop → liat **cuma di sisi clock**: baca D tepat sebelum sisi, Q berubah setelahnya dan diem sampai sisi berikutnya."),
        md("**D flip-flop dengan enable**: MUX di depan D: Din = EN·D + EN'·Q. EN = 0 → nahan nilai.")),

    slide("J-K dan T flip-flop",
        md("""
        | J | K | Q∗ | nama |
        |---|---|---|---|
        | 0 | 0 | Q | **hold** |
        | 0 | 1 | 0 | reset |
        | 1 | 0 | 1 | set |
        | 1 | 1 | Q' | **toggle** |

        **Q∗ = J·Q' + K'·Q**. T flip-flop: T = 1 → balik tiap clock, T = 0 → hold. **Q∗ = T ⊕ Q = T·Q' + T'·Q**. T = 1 terus → frekuensi Q = setengah clock.
        """),
        trap("J = K = 0 itu **HOLD**, bukan toggle. Toggle itu J = K = **1**."),
        tutor("Cara inget: J cuma bisa nge-set waktu Q = 0 (J·Q'), K cuma nge-reset waktu Q = 1, dan K' yang **nahan** angka 1.")),

    slide("Ringkasan persamaan karakteristik",
        md("""
        | Device | Persamaan |
        |---|---|
        | S-R latch | Q∗ = S + R'·Q  (S·R = 0) |
        | D latch / D flip-flop | Q∗ = D |
        | J-K flip-flop | Q∗ = J·Q' + K'·Q |
        | T flip-flop | Q∗ = T ⊕ Q = T·Q' + T'·Q |
        | T dengan enable | Q∗ = EN·Q' + EN'·Q |

        **Konversi**: J-K jadi T: J = K = T. J-K jadi D: J = D, K = D'. D jadi T: D = T ⊕ Q. D jadi J-K: D = J·Q' + K'·Q.
        """)),

    slide("Cek paham · J-K",
        expr_quiz("Persamaan karakteristik **J-K flip-flop** (variabel J, K, Q) adalah Q∗ = …", JKQ, "JQ' + K'Q",
                  ["JQ' + K'Q", "JQ + KQ'", "J + K'Q", "J'Q + KQ'"],
                  "Hold di 00, reset di 01, set di 10, toggle di 11 → **JQ' + K'Q**. J + K'Q salah di J = K = 1 (harusnya toggle, bukan 1).")),

    section("Timing", "Setup, hold, dan cara gambar timing diagram."),

    slide("Setup, hold, propagation delay",
        cards(("t_setup", "D harus **stabil sebelum** sisi clock aktif minimal selama t_setup"),
              ("t_hold", "D harus **tetap stabil setelah** sisi minimal selama t_hold"),
              ("clock-to-Q", "waktu dari sisi clock sampai Q beneran berubah")),
        figure("img/lecture/ch7-setup-hold.svg"),
        trap("D berubah di jendela [sisi − t_setup, sisi + t_hold] → flip-flop bisa **metastabil**: Q gantung di antara 0 dan 1 untuk waktu yang gak bisa ditebak, terus jatuh ke nilai mana aja.")),

    slide("Timing diagram J-K, satu sisi per langkah",
        JK_WAVE,
        tutor("Tiap sisi: baca J dan K **tepat sebelum** sisi, hitung Q∗ pakai Q **lama**, gambar Q berubah **tepat setelah** sisi. Di antara dua sisi Q datar.")),

    slide("Jurus: timing diagram flip-flop dan latch",
        flow("Kenali device-nya dan **trigger**-nya: sisi naik, sisi turun, atau level (latch)",
             "Tulis **persamaan karakteristik** (D: Q∗ = D; J-K: JQ' + K'Q; T: T ⊕ Q; S-R: S + R'Q)",
             "Tandain semua sisi aktif pakai garis vertikal. Q awal (anggap 0 kalau gak dikasih)",
             "Tiap sisi: ambil input **tepat sebelum** sisi, hitung Q∗, gambar perubahan **tepat setelah** sisi. Di antara sisi Q datar",
             "**Latch**: selama enable aktif, Q ngikutin persamaan terus (D latch: Q = D); enable mati → hold. S'-R' (NAND): input active-low",
             "Q' selalu kebalikan Q (kecuali state terlarang S-R)"),
        md("Contoh mini: T flip-flop sisi naik, T = 1 selama 3 sisi, Q awal 0 → Q = 1, 0, 1. Frekuensi Q = setengah clock.")),

    section("State machine", "Mealy vs Moore, tabel, dan diagram."),

    slide("Struktur dan Mealy vs Moore",
        md("""
        **Clocked synchronous state machine**: semua flip-flop pakai clock yang **sama**. Tiga blok: **next-state logic F**, **state memory** (flip-flop), **output logic G**. S∗ = F(S, input).

        | | Mealy | Moore |
        |---|---|---|
        | Output | Z = G(**state, input**) | Z = G(**state aja**) |
        | Di diagram | di **panah**: label X/Z | di dalam **lingkaran** state |
        | Di tabel | satu output per sel (state, input) | satu output per state |
        """),
        figure("img/lecture/ch7-mealy-moore.svg"),
        tutor("Cara nentuin: liat **persamaan output**. Ada variabel input (X, Y, …)? → **Mealy**. Cuma Q? → **Moore**. Tulis jelas di jawaban, ada nilainya.")),

    slide("Cara nulis state machine",
        cards(("State/output table", "satu baris per state sekarang, satu kolom per kombinasi input. Isi sel: next state, output"),
              ("Transition table", "sama, tapi state ditulis sebagai bit flip-flop (Q1Q0)"),
              ("State diagram", "lingkaran per state, panah per transisi dengan kondisi input (dan output buat Mealy)"),
              ("Aturan panah", "dari tiap state, kondisi panahnya harus nutup **tiap kombinasi input tepat sekali**"))),

    slide("Cek paham · Mealy atau Moore",
        quiz("Persamaan outputnya **y = (Q0 + Q1)·x'**. Mesin apa?", ["Mealy", "Moore", "Dua-duanya", "Gak bisa ditentuin"], 0,
             "Ada **x** (input) di persamaan output → **Mealy**. Output-nya ditulis di panah (x/y).")),

    section("Analisis dengan D flip-flop", "Dari rangkaian ke tabel dan diagram. Contoh dosen 1."),

    slide("Alur analisis",
        flow("**Persamaan eksitasi**: apa yang masuk ke input flip-flop (D0 = …, D1 = …)",
             "**Persamaan karakteristik** flip-flop (D: Q∗ = D)",
             "**Persamaan transisi**: substitusi (Q0∗ = D0, Q1∗ = D1)",
             "**Persamaan output** (Z = …) → Mealy atau Moore",
             "**Tabel transisi/output** → kasih nama state → **tabel state/output**",
             "**State diagram**"),
        md("""
        **Contoh dosen 1**: dua D flip-flop (Q1, Q0), input x, output y.
        D0 = Q1'·x, D1 = Q1·x + Q0·x, y = (Q0 + Q1)·x'.
        → Q0∗ = Q1'x, Q1∗ = Q1x + Q0x. y ada x-nya → **Mealy**.
        """)),

    slide("Isi tabelnya",
        EX1_STEPS,
        md(EX1_RAW)),

    slide("Tabel state dan jalanin",
        md("Nama A = 00, B = 01, C = 10, D = 11:\n\n" + EX1_NAMED),
        figure("img/lecture/ch7-example1-diagram.svg"),
        fsm([(n, q) for q, n in NAME2.items()], "x", ["0", "1"], EX1, "A", EX1_SEQ, "mulai dari A",
            notes=["Mulai di **A** (00)."] + [""] * len(EX1_SEQ)),
        tutor("Diagram: satu lingkaran per state, satu panah per sel dengan label **x/y**. Contoh baris B: B → A label 0/1, B → D label 1/0. Panah yang asal dan tujuannya sama boleh digabung.")),

    slide("Jurus: analisis state machine (D flip-flop)",
        flow("**Baca rangkaian**: tulis ekspresi yang masuk ke tiap D (D0 = …, D1 = …) dan persamaan output Z. Hati-hati AND vs OR, bulatan = inversi",
             "**Persamaan transisi**: Q∗ = D, jadi Q0∗ = D0, Q1∗ = D1",
             "**Klasifikasi**: output ada input-nya → Mealy. Cuma Q → Moore",
             "**Tabel transisi/output**: baris = **semua** state (00, 01, 10, 11), kolom = semua kombinasi input (dua input: Gray 00, 01, 11, 10). Sel = Q1∗Q0∗, Z",
             "**Tabel state**: kasih nama (A = 00, …) dan ganti kodenya",
             "**Diagram**: lingkaran per state, panah per sel, label X/Z (Mealy) atau Z di lingkaran (Moore). Gabung panah yang sama",
             "**Cek**: tiap state punya panah buat tiap kombinasi input; sebut state yang gak bisa didatengin kalau ada"),
        md("Contoh mini: D0 = X·Q0', D1 = Q0, Z = Q1 → Q0∗ = XQ0', Q1∗ = Q0, **Moore**. 01 → 10 buat dua nilai X (Q0∗ = X·0 = 0, Q1∗ = 1).")),

    section("Analisis dengan J-K flip-flop", "Bedanya cuma satu: Q∗ bukan sama dengan input."),

    slide("Contoh dosen 3 (J-K)",
        md("""
        Input X, Y; flip-flop Q1, Q2; output Z. **J1 = X, K1 = X·Y, J2 = X', K2 = 0**, Z = X·Q1 + Q2.

        Substitusi ke **Q∗ = J·Q' + K'·Q**:
        - Q1∗ = X·Q1' + (XY)'·Q1 = X·Q1' + X'·Q1 + Y'·Q1 (DeMorgan)
        - Q2∗ = X'·Q2' + 0'·Q2 = X'·Q2' + Q2
        - Z = X·Q1 + Q2 → ada X → **Mealy**
        """),
        md(EX3_RAW),
        figure("img/lecture/ch7-example3-diagram.svg"),
        tutor("Jalan pintas per sel tanpa aljabar: hitung J dan K di sel itu, terus 00 = hold, 01 = reset, 10 = set, 11 = toggle (T: 1 = balik, 0 = hold).")),

    slide("Jurus: analisis dengan J-K atau T",
        flow("Tulis **persamaan eksitasi** dari rangkaian: J1, K1, J0, K0 (atau T1, T0)",
             "Tulis persamaan karakteristik yang dipakai: J-K: Q∗ = JQ' + K'Q; T: Q∗ = T ⊕ Q",
             "**Substitusi** buat tiap persamaan transisi. Sederhanain pakai DeMorgan kalau K itu perkalian/jumlah",
             "Sisanya sama kayak template D: output, Mealy/Moore, tabel, nama, diagram"),
        trap("""
        1. Lupa komplemen K (yang bener **K'·Q**).
        2. Pakai Q **baru** di ruas kanan. Q∗ cuma dihitung dari state sekarang dan input.
        3. Urutan Q1Q0 ketuker di tabel. Selalu tulis flip-flop paling signifikan dulu dan sebut urutannya.
        4. Nulis Q∗ = J. Buat J-K dan T, next state juga tergantung **Q sekarang**.
        """)),

    section("Desain pakai state diagram", "Contoh dosen: lampu sein Thunderbird, 7 langkah."),

    slide("Lampu sein T-bird",
        md("""
        Tiga lampu tiap sisi. Input LEFT, RIGHT, HAZ. Kiri: nyalain 1, 2, 3 lampu berurutan terus balik ke IDLE. Kanan sama. HAZ: gantian IDLE dan semua 6 nyala (LR3).

        Alur: **state diagram → verifikasi → assignment → tabel transisi → persamaan transisi → persamaan eksitasi/output → rangkaian**.
        """),
        figure("img/lecture/ch7-tbird-diagram.svg"),
        cards(("8 state", "IDLE, L1, L2, L3, R1, R2, R3, LR3. Output cuma tergantung state → **Moore**"),
              ("Verifikasi", "panah dari tiap state harus **saling eksklusif** dan **lengkap**. Versi pertama gagal waktu LEFT dan RIGHT bareng → kasih HAZ prioritas, LEFT·RIGHT dianggap hazard"),
              ("Assignment", "8 state → **3 flip-flop** (2ˢ ≥ r). Q2Q1Q0: IDLE 000, L1 001, L2 011, L3 010, R1 101, R2 111, R3 110, LR3 100"))),

    slide("T-bird: persamaan",
        md("""
        **Transition p-term** = (minterm state sekarang) · (ekspresi transisi). Q∗ = OR p-term dari semua baris yang Q∗-nya 1. Pakai D flip-flop, D = Q∗:

        D0 = Q2'Q1'Q0'·HAZ'·(LEFT ⊕ RIGHT) + Q1'Q0·HAZ'
        D1 = Q0·HAZ'
        D2 = Q2'Q1'Q0'·(HAZ + RIGHT) + Q2'Q0·HAZ + Q2Q0

        Output (Moore, dari kode state): LA = Q2'Q0 + Q2'Q1 + Q2Q1'Q0', LB = Q2'Q1 + Q2Q1'Q0', LC = Q2'Q1Q0' + Q2Q1'Q0', RA = Q2, RB = Q2Q1 + Q2Q0', RC = Q2Q0'.
        """),
        tutor("Cek satu: LA nyala di L1 (001), L2 (011), L3 (010), dan LR3 (100). Q2'Q0 nutup 001, 011; Q2'Q1 nutup 011, 010; Q2Q1'Q0' nutup 100. ✓")),

    section("Desain pakai state table", "Dari kalimat ke rangkaian: tabel, minimisasi, assignment, eksitasi."),

    slide("Alur desain dari kalimat",
        flow("**State/output table**: mulai dari state awal, tambah state buat tiap \"ingatan\" yang dibutuhin",
             "**Minimisasi state**: gabung state yang ekuivalen",
             "**State assignment**: kasih kode biner (s = ⌈log₂ r⌉ flip-flop)",
             "**Tabel transisi/output** (nama → kode)",
             "**Tabel eksitasi** (D flip-flop: D = Q∗)",
             "**Persamaan eksitasi/output** pakai K-map (kode yang gak dipakai = don't care)",
             "**Rangkaian**")),

    slide("Contoh dosen 7.4.1",
        md("""
        Input A, B, output Z. Z = 1 kalau A **sama** di dua clock terakhir, ATAU B udah 1 terus sejak kondisi pertama terakhir bener.

        | Arti | S | AB=00 | 01 | 11 | 10 | Z |
        |---|---|---|---|---|---|---|
        | Awal | INIT | A0 | A0 | A1 | A1 | 0 |
        | Dapet 0 di A | A0 | OK0 | OK0 | A1 | A1 | 0 |
        | Dapet 1 di A | A1 | A0 | A0 | OK1 | OK1 | 0 |
        | Dua sama, A terakhir 0 | OK0 | OK0 | OK0 | OK1 | A1 | 1 |
        | Dua sama, A terakhir 1 | OK1 | A0 | OK0 | OK1 | OK1 | 1 |

        Assignment **decomposed** (tiap bit punya arti): Q1 = \"bukan INIT\", Q2 = \"kondisi Z terpenuhi\", Q3 = A sebelumnya. INIT 000, A0 100, A1 101, OK0 110, OK1 111.

        Hasilnya: **D1 = 1, D2 = Q3·A + Q2·B + Q1·Q3'·A', D3 = A, Z = Q2**.
        """),
        tutor("Assignment yang \"pinter\" bikin persamaannya pendek: Z = Q2 langsung, D3 = A langsung. Pilihan lain: simplest (000, 001, …), one-hot (satu flip-flop per state).")),

    slide("Minimisasi state",
        md("Dua state **ekuivalen** kalau (1) outputnya sama buat tiap input, dan (2) next state-nya sama atau ekuivalen. Contoh (Mealy, sel = next, Z):\n\n" + MIN_TABLE),
        md(f"""
        **Partisi 0** (output sama): {{A}}, {{B, C, D}}.
        Ganti next state pakai grupnya: B → (A, BCD), C → (A, BCD), D → (BCD, A). D beda → dipisah.
        **Partisi 1**: {{A}}, {{B, C}}, {{D}}. Cek lagi: gak ada yang pecah → selesai. **B ≡ C**, jadi 4 state jadi **3**.
        """),
        tutor("Lebih sedikit state = lebih sedikit flip-flop dan logika lebih simpel. Mesin hasil minimisasi harus ngasih urutan output yang sama buat input apa aja.")),

    slide("Jurus: minimisasi state",
        flow("Tulis tabel state (Mealy: output per input)",
             "**Partisi 0**: state dengan baris output identik masuk grup yang sama",
             "Tiap grup: ganti tiap next state dengan **nama grupnya**. State satu grup yang next-grup-nya beda → **pecah**",
             "Ulangi sampai gak ada grup yang pecah. Grup sisa = **kelas ekuivalen**",
             "Tulis ulang tabel, satu state per kelas")),

    section("Contoh lengkap: detektor 110", "Mealy, D flip-flop, dari kalimat sampai persamaan."),

    slide("Detektor urutan 110",
        md("""
        z = 1 kalau tiga input terakhir **1, 1, 0**. State: **A** = belum ada yang berguna, **B** = input terakhir 1, **C** = dua input terakhir 1 1.
        Assignment Q1Q2: A = 00, B = 10, C = 11 (01 gak dipakai = **don't care**).

        | S (Q1Q2) | x = 0 | x = 1 |
        |---|---|---|
        | A (00) | A, 0 | B, 0 |
        | B (10) | A, 0 | C, 0 |
        | C (11) | A, **1** | C, 0 |

        K-map dengan don't care: **D1 = x, D2 = Q1·x, z = Q2·x'**.
        """),
        figure("img/lecture/ch7-detector-110.svg"),
        fsm([(s, c) for s, c in DET.items()], "x", ["0", "1"], DET_T, "A", list(DET_IN), "input 1101100",
            notes=["Mulai di **A**."] + [""] * len(DET_IN)),
        tutor(f"Input 1101100 → output **{''.join(map(str, DET_OUT))}**. Perhatiin C → 1 tetap di C: \"111\" tetap nunggu 0. Itu **overlap**.")),

    slide("Jurus: desain dari kalimat (detektor urutan)",
        flow("**Mealy atau Moore** (kalau gak ditentuin). Mealy: Z di panah, biasanya state lebih sedikit",
             "**State diagram**: state awal = \"belum ada progress\". Tiap state inget berapa banyak pola yang udah cocok. Panah buat **tiap nilai input**. Gak cocok → ke state dengan akhiran terpanjang yang masih cocok (**overlap**)",
             "**Tabel state** dari diagram. **Minimalin** kalau ada state ekuivalen",
             "**Assignment**: ⌈log₂ r⌉ flip-flop; kode yang gak dipakai = don't care",
             "**Tabel transisi** (Q1Q0 x → Q1∗Q0∗) dan **tabel eksitasi** (D = Q∗; T: T = Q ⊕ Q∗)",
             "**K-map** tiap D dan Z (variabel: Q dan input, don't care buat state gak dipakai)",
             "**Gambar rangkaian** dan **cek** pakai satu string input lewat tabel state"),
        trap("Lupa state (tiap state butuh panah buat tiap input), lupa overlap, posisi output Mealy/Moore ketuker, dan gak pakai don't care buat kode yang gak dipakai.")),

    slide("Cek paham · detektor",
        quiz("Detektor 110 di atas, mulai di A, input **0110**. Output-nya?", ["0001", "0010", "0100", "0000"], 0,
             "0: A → A (0). 1: A → B (0). 1: B → C (0). 0: C → A, output **1**. Jadi **0001**.")),
]
