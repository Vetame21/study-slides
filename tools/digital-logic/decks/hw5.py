"""PR 5 (Oct 23) · PLDs and decoders, as a tutor-style deck (Indonesian). Built by make_learn.py.
Every simplification is checked (truth tables, minimal K-maps), the PLA's terms must OR to each function,
and the decoder + NAND networks are simulated for all 16 inputs."""
from blocks import *  # noqa: F401,F403
from common import *  # noqa: F401,F403
from logic import ones, same, check_circuit, minterm_text

CHAPTER = 5
TITLE = "PLD dan decoder"
SUB = "PR 23 Okt: sederhanain lalu pasang di PLD, terus bikin fungsi pakai decoder 4-ke-16 + NAND"

N = ["A", "B", "C", "D"]
F1 = "A'BCD + AC'D' + B'CD"
F2 = "A'B + AB' + C'D + CD'"
F3 = "(A+B+CD)(A'+B+C'+D) + A'B'C'"
S1, S2, S3 = "A'CD + B'CD + AC'D'", "A'B + AB' + C'D + CD'", "B + C' + D"
for a, b in ((F1, S1), (F2, S2), (F3, S3)): assert same(a, b, N), (a, b)

# PLA: 10 product terms, none shared. Each output's terms must OR to its function.
TERMS = [("P1", "A'CD", {"A": 0, "C": 1, "D": 1}, ["F1"]), ("P2", "B'CD", {"B": 0, "C": 1, "D": 1}, ["F1"]),
         ("P3", "AC'D'", {"A": 1, "C": 0, "D": 0}, ["F1"]), ("P4", "A'B", {"A": 0, "B": 1}, ["F2"]),
         ("P5", "AB'", {"A": 1, "B": 0}, ["F2"]), ("P6", "C'D", {"C": 0, "D": 1}, ["F2"]),
         ("P7", "CD'", {"C": 1, "D": 0}, ["F2"]), ("P8", "B", {"B": 1}, ["F3"]),
         ("P9", "C'", {"C": 0}, ["F3"]), ("P10", "D", {"D": 1}, ["F3"])]
for name, text, lits, _ in TERMS:
    assert text == "".join(v + ("" if lits[v] else "'") for v in N if v in lits), name
for f, want in (("F1", S1), ("F2", S2), ("F3", S3)):
    assert same(" + ".join(t for _, t, _, o in TERMS if f in o), want, N), f
TERM_NOTES = {"P1": "P1 = A'CD: × di **A'**, **C**, **D**. Masuk ke OR-nya **F1**.",
              "P4": "Sekarang F2. P4 = A'B: cuma 2 literal, jadi cuma 2 × di AND array.",
              "P8": "F3 = B + C' + D: tiap suku **satu literal**, jadi tiap kolom cuma **satu ×** di input."}


def decoder_net(ms):
    """74x154 (active-low outputs) + NAND, as gates: Yi_L = NAND of minterm i's literals, F = NAND of the used outputs."""
    nots = [(f"N{v}", "NOT", [v], v + "'") for v in N]
    outs = [(f"Y{m}", "NAND", [v if m >> (3 - k) & 1 else v + "'" for k, v in enumerate(N)], f"Y{m}_L") for m in ms]
    return nots + outs + [("NAND", "NAND", [f"Y{m}_L" for m in ms], "F")]


def check_net(gates, ms):
    check_circuit([{"name": n, "type": t, "ins": i, "out": o} for n, t, i, o in gates], N, {"F": " + ".join(minterm_text(m, N) for m in ms)})


D1 = [0, 4, 5, 8, 12, 13, 14]
D2 = sorted(ones(F1, N))
assert D2 == [3, 7, 8, 11, 12]
NET1, NET2 = decoder_net(D1), decoder_net(D2)
check_net(NET1, D1); check_net(NET2, D2)


def expand_steps(expr, title):
    """Product terms -> minterms: every missing variable takes both values."""
    terms = [t.strip() for t in expr.split("+")]
    lines, plan, found = [], [], []
    for t in terms:
        ms = sorted(ones(t, N))
        pat = "".join("1" if v in t and v + "'" not in t else "0" if v + "'" in t else "-" for v in N)
        lines.append(f"{t} = {pat} → " + ", ".join(f"m{m}" for m in ms))
    for k, t in enumerate(terms, 1):
        ms = sorted(ones(t, N)); found += ms
        miss = [v for v in N if v not in t]
        note = ("Tulis pola ABCD: **1** = biasa, **0** = pakai ', **-** = gak ada (bisa 0 atau 1)." if k == 1 else "")
        note += (f" {', '.join(miss)} gak ada → {2 ** len(miss)} minterm." if miss else " Semua variabel ada → 1 minterm.")
        plan.append((k, [["suku", t], ["minterm", ", ".join(map(str, ms))]], "Σm(" + ", ".join(map(str, sorted(set(found)))) + ")", note))
    assert sorted(set(found)) == sorted(ones(expr, N))
    return steps("\n".join(lines), plan, title)


SLIDES = [
    section("PLD dan decoder", "PR 23 Okt. Dua cara masang fungsi pakai chip: **PLD** (AND–OR yang bisa diprogram) dan **decoder** (yang ngeluarin semua minterm)."),

    slide("Soal PR-nya",
        md(f"""
        **1.** Sederhanain lalu pasang di **PLD**, gambar pakai notasi ringkas (compact):
        F1 = {F1}  ·  F2 = {F2}  ·  F3 = {F3}

        **2.** Pasang pakai **decoder 4-ke-16** dan gerbang **NAND**:
        (1) F(A,B,C,D) = Σ(0, 4, 5, 8, 12, 13, 14)  (2) F(A,B,C,D) = A'BCD + AC'D' + B'CD
        """),
        tutor("Soal 1 itu PR 2 + PR 3 (sederhanain) ditambah cara gambar PLD. Soal 2 itu canonical sum (PR 2) ditambah DeMorgan. Jadi bahannya udah lu punya semua.")),

    slide("Target PR ini",
        goals("Sederhanain fungsi (aljabar atau K-map) sebelum dipasang di PLD",
              "Gambar **PLA** pakai notasi ringkas: × di AND array dan OR array",
              "Ngerti **decoder** active-low dan kenapa **NAND** = OR dari minterm",
              "Pasang fungsi apa pun pakai decoder: **ubah ke minterm dulu**")),

    section("Soal 1: sederhanain", "Makin sedikit product term, makin kecil PLD yang kepake."),

    slide("F1",
        km(N, sorted(ones(F1, N)), [], [
            ("A'CD", "m7 cuma bisa digabung sama m3 (m15 = 0) → **A'CD**. Jadi A'BCD dari soal **nyusut** jadi A'CD."),
            ("B'CD", "m11 cuma bisa digabung sama m3 → **B'CD**."),
            ("AC'D'", "m8 dan m12 → **AC'D'**. Gak ada grup yang lebih gede.")], "F1 = Σ(3, 7, 8, 11, 12)"),
        tutor("Hasil: **F1 = A'CD + B'CD + AC'D'**. Cuma satu suku yang berubah (A'BCD → A'CD), tapi itu ngirit satu × di PLD.")),

    slide("F2",
        km(N, sorted(ones(F2, N)), [], [
            ("A'B", "Empat grup isi 4 sel. A'B: baris AB = 01."),
            ("AB'", "AB': baris AB = 10."),
            ("C'D", "C'D: kolom CD = 01."),
            ("CD'", "CD': kolom CD = 10. Tiap grup punya sel yang gak ditutup grup lain → **semuanya wajib**.")], "F2"),
        tutor("F2 = (A ⊕ B) + (C ⊕ D). Ternyata dari soalnya **udah minimal**, gak bisa disederhanain lagi. Itu juga jawaban yang sah.")),

    slide("F3 pakai aljabar",
        proof(N, [("(A+B+CD)(A'+B+C'+D) + A'B'C'", "", "Kaliin dua kurung pertama. AA' = 0 dan CC' = 0 langsung hilang."),
                  ("B + AC' + AD + CD + A'B'C'", "distributif + covering", "Semua suku yang ada B ditelen **B**; A'CD dan BCD ditelen **CD**."),
                  ("B + C'(A + A'B') + AD + CD", "faktorin C'", ""),
                  ("B + C'(A + B') + AD + CD", "X + X'Y = X + Y", "A + A'B' = A + B'."),
                  ("B + AC' + B'C' + AD + CD", "distributif", ""),
                  ("B + C' + AD + CD", "X + X'Y = X + Y", "B + B'C' = B + C', terus AC' ditelen C'."),
                  ("B + C' + D", "X + X'Y = X + Y", "C' + CD = C' + D, terus AD ditelen D. ∎")], "F3"),
        km(N, sorted(ones(F3, N)), [], [("B", "Cek pakai K-map: F3 = 0 **cuma di m2 dan m10**. Grup 8 sel: **B**."),
                                        ("C'", "Grup 8 sel: **C'**."), ("D", "Grup 8 sel: **D**. Hasilnya sama: **B + C' + D**.")], "F3 = semua kecuali m2, m10"),
        tutor("Kalau aljabarnya kepanjangan, cari dulu **di mana F = 0**. Cuma 2 sel, jadi K-map-nya kebaca cepet.")),

    section("Soal 1: pasang di PLD", "PLA = AND array (bikin product term) + OR array (gabungin jadi output). Dua-duanya bisa diprogram."),

    slide("Notasi ringkas (compact)",
        md("""
        Daripada gambar gerbang AND satu-satu, PLD digambar sebagai **kisi-kisi**:

        - **Baris atas** = garis input: A, A', B, B', C, C', D, D' (tiap input ada versi biasa dan komplemen)
        - **Kolom** = satu product term (satu gerbang AND)
        - **×** di persilangan = garis itu **nyambung** ke gerbang AND-nya
        - **Baris bawah** = output (gerbang OR); × artinya product term itu masuk ke output itu
        """),
        tutor("Jadi gambarnya cuma tabel ×. Satu kolom = satu suku. Jumlah × di kolom = jumlah literal suku itu.")),

    slide("PLA buat F1, F2, F3",
        pla(N, ["F1", "F2", "F3"], [(n, t, l, o, TERM_NOTES.get(n, f"{n} = {t} → {', '.join(o)}.")) for n, t, l, o in TERMS], "10 product term"),
        md("Hasilnya butuh PLA minimal **4 input, 3 output, 10 product term**. Gak ada suku yang dipakai bareng, jadi PAL (OR array tetap) juga bisa."),
        trap("× di AND array harus di garis yang **pas**: A'CD → × di A' (bukan A), C, D. Literal yang gak ada di suku (B di sini) **gak dikasih ×**.")),

    section("Soal 2: decoder + NAND", "Decoder 4-ke-16 = mesin pembuat **semua 16 minterm**."),

    slide("Decoder 74x154",
        cards(("Input", "A B C D (A = bit paling gede, bobot 8)"),
              ("Output", "Y0_L … Y15_L. **Active-low**: Yi_L = 0 cuma kalau inputnya = i"),
              ("Artinya", "Yi_L = **mi'** (minterm i yang di-NOT)"),
              ("Enable", "G1_L dan G2_L disambung ke **0** biar decoder-nya aktif")),
        md("""
        Kenapa NAND? Karena DeMorgan: **(ma' · mb' · mc')' = ma + mb + mc**.
        NAND dari output decoder = **OR dari minterm-minterm**-nya. Itu persis canonical sum.
        """),
        tutor("Resepnya: tulis F sebagai Σ minterm → sambung output Y yang nomornya ada di Σ → semua masuk ke **satu NAND** → keluar F.")),

    slide("Soal 2(1)",
        md("F(A,B,C,D) = Σ(0, 4, 5, 8, 12, 13, 14) udah dalam bentuk minterm. Jadi langsung: **F = NAND(Y0_L, Y4_L, Y5_L, Y8_L, Y12_L, Y13_L, Y14_L)**, NAND 7 input."),
        circuit(N, NET1, ["F"], {"A": 1, "B": 1, "C": 1, "D": 0}, "decoder + NAND7",
                notes={f"{m:04b}": (f"Input = {m} → **Y{m}_L = 0** dan nyambung ke NAND → F = 1." if m in D1 else
                                    f"Input = {m} → Y{m}_L = 0, tapi Y{m} **gak disambung**. Semua input NAND = 1 → F = 0.") for m in range(16)}),
        md("Baris NOT dan Y di atas itu isi decoder-nya (biar keliatan cara kerjanya). Di jawaban ujian cukup gambar kotak 74x154, sambung Y0, Y4, Y5, Y8, Y12, Y13, Y14 ke NAND.")),

    slide("Soal 2(2): ubah ke minterm dulu",
        expand_steps(F1, "A'BCD + AC'D' + B'CD → minterm"),
        md("Jadi **F = Σ(3, 7, 8, 11, 12)** → **F = NAND(Y3_L, Y7_L, Y8_L, Y11_L, Y12_L)**, NAND 5 input."),
        trap("Jangan disederhanain dulu terus nyoba masang suku kayak A'CD ke decoder. Decoder **cuma** ngasih minterm, jadi selalu **pecah ke minterm**.")),

    slide("Soal 2(2): cek",
        circuit(N, NET2, ["F"], {"A": 0, "B": 0, "C": 1, "D": 1}, "decoder + NAND5",
                notes={f"{m:04b}": (f"m{m} ada di Σ → F = 1." if m in D2 else f"m{m} gak ada di Σ → F = 0.") for m in range(16)}),
        tutor("Fungsinya sama kayak F1 di soal 1. Bagus buat ngecek: dua cara masang, hasilnya harus sama.")),

    slide("Ringkasan",
        cards(("PLD", "sederhanain dulu → tiap suku = 1 kolom → × di literalnya dan di output-nya"),
              ("Decoder", "output active-low Yi_L = mi'"),
              ("NAND", "NAND dari Yi_L = OR dari mi (DeMorgan)"),
              ("Resep decoder", "F → Σ minterm → sambung Y-nya ke satu NAND")),
        md("""
        | Soal PR | Jawaban |
        |---|---|
        | F1 | A'CD + B'CD + AC'D' |
        | F2 | A'B + AB' + C'D + CD' (udah minimal) |
        | F3 | B + C' + D |
        | 2(1) | F = NAND(Y0, Y4, Y5, Y8, Y12, Y13, Y14) |
        | 2(2) | Σ(3, 7, 8, 11, 12) → F = NAND(Y3, Y7, Y8, Y11, Y12) |
        """)),

    section("Latihan", "Soal kayak PR, fungsinya diganti."),

    slide("Latihan 1 · decoder",
        quiz("Pakai decoder 3-ke-8 (active-low) + NAND, **F(A,B,C) = AB + C'** butuh output mana aja?",
             ["Y0, Y2, Y4, Y6, Y7", "Y6, Y7, Y0", "Y1, Y3, Y5", "Y0, Y2, Y4, Y6"], 0,
             "Pecah ke minterm: AB = 110, 111 → m6, m7. C' = --0 → m0, m2, m4, m6. Gabung: **m0, m2, m4, m6, m7**. Yang Y6, Y7, Y0 itu kalau C' dikira 1 minterm doang.")),

    slide("Latihan 2 · NAND",
        quiz("Kenapa output decoder digabung pakai **NAND**, bukan OR?",
             ["Karena outputnya active-low: NAND(m1', m2') = m1 + m2", "Karena NAND lebih murah dari OR, hasilnya sama aja",
              "Karena decoder ngeluarin maxterm", "Biar outputnya active-low juga"], 0,
             "Yi_L = mi'. DeMorgan: (m1'·m2')' = m1 + m2. Jadi NAND dari output active-low = **OR** dari minterm-nya. Pakai OR biasa malah dapet m1' + m2', salah.")),

    slide("Latihan 3 · PLA",
        quiz("Di PLA, kolom buat suku **AB'D** punya × di garis mana?",
             ["A, B', D", "A, B, D", "A', B, D'", "A, B', C, D"], 0,
             "Tiap literal = satu ×: A (biasa), B' (komplemen), D (biasa). C gak ada di suku → **gak ada ×** di C maupun C'.")),

    slide("Latihan 4 · sederhanain",
        expr_quiz("**F = AB'C + AB'C' + A'B'C** paling sederhana jadi…", ["A", "B", "C"], "AB'C + AB'C' + A'B'C",
                  ["AB' + B'C", "AB'", "B'", "B'C + A'B'"],
                  "AB'C + AB'C' = AB' (combining). AB'C + A'B'C = B'C. Jadi **AB' + B'C** (AB'C boleh dipakai dua kali).")),

    slide("Latihan 5 · ubah ke minterm",
        quiz("**F(A,B,C,D) = AB'C + BCD'** kalau dipecah ke minterm…", ["Σ(10, 11, 6, 14)", "Σ(10, 6)", "Σ(5, 6, 14)", "Σ(10, 11, 14, 15)"], 0,
             "AB'C = 101- → m10, m11. BCD' = -110 → m6, m14. Jadi **Σ(6, 10, 11, 14)**.")),
]
assert sorted(ones("AB'C + BCD'", N)) == [6, 10, 11, 14] and sorted(ones("AB + C'", "ABC")) == [0, 2, 4, 6, 7]
