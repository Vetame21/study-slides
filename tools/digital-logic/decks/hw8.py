"""PR 8 (Nov 20) · Modulo-N counter with the 74x163, as a tutor-style deck (Indonesian). Built by make_learn.py.
Every wiring on a slide is run through a 74x163 model (logic.counter163: synchronous clear and load) and must
count the claimed sequence; the timing diagram's values come from that run."""
from blocks import *  # noqa: F401,F403
from logic import counter163

CHAPTER = 8
TITLE = "Counter modulo-N (74x163)"
SUB = "PR 20 Nov: counter modulo-9 pakai LD_L, plus gerbang yang perlu"


def cycle(pins, start):
    """The states the counter repeats, starting from start."""
    seen = counter163(pins, start, 40)
    loop = seen[20:]
    loop = loop[:loop.index(loop[0], 1)]
    k = loop.index(start) if start in loop else 0
    return loop[k:] + loop[:k]


def bit(q, k): return q >> k & 1


MAIN = lambda q: {"CLR_L": 1, "LD_L": 1 - bit(q, 3), "ENP": 1, "ENT": 1, "D": 0}        # LD_L = QD'
RCO = lambda q: {"CLR_L": 1, "LD_L": 0 if q == 15 else 1, "ENP": 1, "ENT": 1, "D": 7}    # LD_L = RCO', preset 0111
WRONG = lambda q: {"CLR_L": 1, "LD_L": 0 if q == 9 else 1, "ENP": 1, "ENT": 1, "D": 0}   # decoding 9: the common mistake
assert cycle(MAIN, 0) == list(range(9))
assert cycle(RCO, 7) == list(range(7, 16))
assert cycle(WRONG, 0) == list(range(10))

RUN = counter163(MAIN, 0, 10)
WAVE = wave([f"t{k}" for k in range(len(RUN))],
            [("QD", [bit(q, 3) for q in RUN]), ("QC", [bit(q, 2) for q in RUN]), ("QB", [bit(q, 1) for q in RUN]),
             ("QA", [bit(q, 0) for q in RUN]), ("LD_L", [MAIN(q)["LD_L"] for q in RUN]), ("nilai", RUN)],
            ["Mulai di **0000**. LD_L = QD' = 1 → counter **ngitung**.", "", "", "", "", "", "", "",
             "Sampai **8 = 1000**: QD jadi 1, jadi **LD_L = 0**. Tapi load-nya **sinkron**: belum ngapa-ngapain, state 8 tetep jalan satu periode penuh.",
             "Clock naik berikutnya: karena LD_L = 0, counter **nge-load 0000** (bukan lanjut ke 9).",
             "Muter lagi: 0 → 1 → … → 8 → 0. Total **9 state** = modulo 9. ✓"], "LD_L = QD'")


def mod_quiz(q, n, options, why):
    """Options: (label, set of state bits that must all be 1 to load). Exactly one gives a mod-n counter counting 0..n-1."""
    def works(bits):
        pins = lambda s: {"CLR_L": 1, "LD_L": 0 if all(bit(s, k) for k in bits) else 1, "ENP": 1, "ENT": 1, "D": 0}
        return cycle(pins, 0) == list(range(n))
    good = [k for k, (_, bits) in enumerate(options) if works(bits)]
    assert len(good) == 1, (q, good)
    return quiz(q, [lab for lab, _ in options], good[0], why)


SLIDES = [
    section("Counter modulo-N", "PR 20 Nov. Counter 4 bit aslinya ngitung 0–15. Kita **potong** siklusnya biar cuma 9 state."),

    slide("Soal PR-nya",
        figure("img/hw/hw8-74x163.png"),
        md("Bikin **counter modulo-9** pakai **74x163** dengan input **LD_L**. Gambar sambungannya dan gerbang yang perlu di diagram."),
        tutor("Modulo-9 = **9 state** terus muter lagi. Jawaban dosen: 7, 8, …, 15, terus balik ke 7. Bisa juga 0, 1, …, 8.")),

    slide("Target PR ini",
        goals("Kenal pin-pin **74x163** dan fungsinya",
              "Ngerti beda **sinkron** dan **asinkron** (kenapa yang di-decode 8, bukan 9)",
              "Rancang counter modulo-N pakai **LD_L**",
              "Gambar sambungannya dan cek pakai **urutan hitungan**")),

    section("Kenalan sama 74x163", "Counter biner 4 bit yang bisa di-clear, di-load, dan di-enable."),

    slide("Pin-pinnya",
        md("""
        | Pin | Fungsi |
        |---|---|
        | CLK | clock, semua aksi terjadi di **tepi naik** |
        | CLR_L | clear (active-low) → jadi 0000. **Sinkron** di 74x163 |
        | LD_L | load (active-low) → isi counter = D C B A. **Sinkron** |
        | ENP, ENT | enable, dua-duanya harus 1 biar ngitung |
        | A B C D | nilai yang di-load (D = MSB) |
        | QA QB QC QD | output counter (**QD = MSB**) |
        | RCO | ripple carry out, 1 pas counter = 15 (dan ENT = 1) |
        """),
        md("Prioritas tiap clock: **CLR_L = 0** → 0000; kalau gak, **LD_L = 0** → load DCBA; kalau gak, **ENP = ENT = 1** → +1; kalau gak, diem."),
        trap("**Active-low** (akhiran _L): aktif kalau **0**. Jadi CLR_L = 1 artinya **gak** di-clear.")),

    slide("Sinkron vs asinkron",
        cards(("Sinkron (74x163)", "LD_L = 0 **nunggu clock berikutnya** baru nge-load. State yang di-decode tetep keliatan satu periode"),
              ("Asinkron (contoh: CLR di 74x161)", "langsung jadi 0 **saat itu juga**, gak nunggu clock"),
              ("Akibatnya", "sinkron → decode state **terakhir** (N−1 = 8). Asinkron → decode state **N** (9), yang cuma muncul sekejap")),
        tutor("Ini inti PR-nya. Hampir semua yang salah di soal ini karena decode 9, padahal 74x163 itu **sinkron**.")),

    section("Rancang modulo-9", "Jawaban dosen dulu, terus satu cara lain yang juga bener."),

    slide("Jawaban dosen: RCO + preset 7",
        md(f"""
        Biarin counter ngitung sampai **15**. RCO = 1 cuma di 15, jadi **LD_L = RCO'** (RCO lewat **satu gerbang NOT**).
        Pas di 15, clock berikutnya nge-load **DCBA = 16 − 9 = 7 = 0111** (A = B = C = 1, D = 0).

        Urutannya: **{" → ".join(map(str, cycle(RCO, 7)))} → 7** = {len(cycle(RCO, 7))} state. ✓

        | Pin 74x163 | Disambung ke |
        |---|---|
        | CLK | CLOCK |
        | CLR_L, ENP, ENT | 1 (+5 V lewat resistor R) |
        | A, B, C | 1 (+5 V lewat R) |
        | D | 0 (GND) |
        | LD_L | **RCO lewat NOT** |
        """),
        figure("homework/img/ps8-official.png", "Jawaban resmi dosen"),
        tutor("Ini jawaban yang ada di file dosen. Cara lain di slide berikutnya juga bener, tapi kalau ragu, tulis yang ini.")),

    slide("Cara lain: mulai dari 0 (decode 8)",
        flow("**Siklus**: 0 → 1 → … → 8 → 0. Nilai awal 0, jadi **A = B = C = D = 0** (ke GND)",
             "**Kapan load?** Selama counter di **8 (1000)** → LD_L = 0, biar clock berikutnya load 0000",
             "**Gerbangnya**: di antara 0–8, **cuma 8 yang QD = 1**. Jadi cukup **LD_L = QD'** → satu inverter",
             "**Sisanya**: CLR_L = 1, ENP = ENT = 1, CLK ke clock, RCO gak dipakai"),
        md("""
        Decode lengkap 1000 itu LD_L = (QD·QC'·QB'·QA')'. Tapi karena state 9–15 **gak pernah kejadian**, QD aja udah cukup buat ngenalin 8.
        """)),

    slide("Sambungan cara lain",
        md("""
        | Pin 74x163 | Disambung ke |
        |---|---|
        | CLK | CLOCK |
        | CLR_L | 1 (+5 V) |
        | ENP, ENT | 1 (+5 V) |
        | A, B, C, D | 0 (GND) |
        | LD_L | **QD lewat inverter** (QD') |
        | QA–QD | output counter |
        | RCO | gak dipakai |
        """),
        tutor("Di gambar ujian: tarik garis dari **QD**, masuk ke **inverter** (segitiga + bulatan), keluarnya ke **LD_L**. Pin konstan ditulis 0 / 1 di sebelahnya.")),

    slide("Timing diagram",
        WAVE,
        tutor("Liat kolom t8: LD_L udah 0, tapi output masih 1000. Baru di t9 jadi 0000. Itu yang namanya **load sinkron**.")),

    slide("Salah klasik: decode 9",
        md(f"""
        Kalau LD_L = 0 pas counter = **9 (1001)**: counter-nya ngelewatin 0, 1, …, 8, **9**, baru load 0.
        Urutannya **{", ".join(map(str, cycle(WRONG, 0)))}** → **{len(cycle(WRONG, 0))} state** = modulo 10, **salah**.
        """),
        trap("Decode **N** (9) itu buat clear/load **asinkron**. 74x163 itu **sinkron**, jadi decode **N−1** (8).")),

    slide("Ringkasan",
        cards(("74x163", "CLR_L dan LD_L **sinkron**, active-low; ENP = ENT = 1 buat ngitung"),
              ("Modulo-N (mulai 0)", "load 0000 pas state **N−1**"),
              ("Modulo-9 (dosen)", "LD_L = **RCO'**, DCBA = **0111**, CLR_L = ENP = ENT = 1 → 7…15"),
              ("Modulo-9 (cara lain)", "LD_L = **QD'**, DCBA = 0000 → 0…8"),
              ("Cek", "tulis urutannya dan hitung: harus 9 state"))),

    section("Latihan", "Modulus-nya diganti. Ingat: 74x163 sinkron."),

    slide("Latihan 1 · modulo-6",
        mod_quiz("Counter **modulo-6** (0–5) pakai 74x163, load 0000 lewat LD_L. **LD_L = ?**", 6,
                 [("(QC·QA)'", {2, 0}), ("(QC·QB)'", {2, 1}), ("QC'", {2}), ("(QB·QA)'", {1, 0})],
                 "State terakhir = **5 = 0101** → QC = 1, QA = 1. Di antara 0–5, cuma 5 yang QC **dan** QA dua-duanya 1. (QC·QB) itu 6, kebanyakan satu. QC' aja bikin load di 4.")),

    slide("Latihan 2 · modulo-12",
        mod_quiz("Counter **modulo-12** (0–11), load 0000 lewat LD_L. **LD_L = ?**", 12,
                 [("(QD·QB·QA)'", {3, 1, 0}), ("(QD·QC)'", {3, 2}), ("(QD·QA)'", {3, 0}), ("QD'", {3})],
                 "State terakhir = **11 = 1011**. Di antara 0–11, yang QD = QB = QA = 1 cuma 11. QD·QA udah kena di 9, QD aja kena di 8.")),

    slide("Latihan 3 · sinkron",
        quiz("Kenapa buat modulo-9 di 74x163 yang di-decode **8**, bukan 9?",
             ["Load-nya sinkron: baru jalan di clock berikutnya, jadi 8 masih keliatan satu periode", "Karena 9 gak bisa ditulis 4 bit",
              "Karena RCO udah 1 di 9", "Karena mulainya dari 1"], 0,
             "LD_L = 0 di state 8 → clock berikutnya load 0. Jadi 8 tetep dihitung, total 0–8 = 9 state. Decode 9 bikin 10 state.")),

    slide("Latihan 4 · preset",
        quiz("Pakai cara **RCO** buat counter **modulo-5**. Nilai yang di-load (DCBA)?",
             ["1011 (11)", "0101 (5)", "0100 (4)", "1010 (10)"], 0,
             "16 − 5 = **11 = 1011**. Urutannya 11 → 12 → 13 → 14 → 15 → 11 = 5 state.")),

    slide("Latihan 5 · pin",
        quiz("Counter modulo-9 **cara lain** (LD_L = QD'), tapi **ENT** gak sengaja disambung ke 0. Apa yang terjadi?",
             ["Counter diem terus di 0", "Counter tetep modulo-9", "Counter jadi modulo-16", "Counter langsung load terus-terusan"], 0,
             "ENP **dan** ENT harus 1 biar ngitung. ENT = 0 → gak nambah. LD_L = QD' = 1 di state 0, jadi gak load juga → **diem di 0**.")),
]
assert cycle(lambda q: {"CLR_L": 1, "LD_L": 0 if q == 15 else 1, "ENP": 1, "ENT": 1, "D": 11}, 11) == [11, 12, 13, 14, 15]   # latihan 4
assert counter163(lambda q: {"CLR_L": 1, "LD_L": 1 - bit(q, 3), "ENP": 1, "ENT": 0, "D": 0}, 0, 5) == [0] * 6           # latihan 5
