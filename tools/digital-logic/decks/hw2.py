"""PR 2 (Sep 11) · Switching algebra, as a tutor-style deck (Indonesian). Built by make_learn.py.
Every line of every derivation is checked with a truth table (logic.check_chain): each must equal the first."""
from blocks import *  # noqa: F401,F403
from common import *  # noqa: F401,F403
from logic import check_chain, ones, same, minterm_text

CHAPTER = 2
TITLE = "Aljabar switching"
SUB = "PR 11 Sep: buktiin persamaan, sederhanain fungsi, tulis canonical sum"


def canon_steps(names, ms, title):
    """Σ(…) -> canonical sum, one minterm per step."""
    n = len(names)
    lines = [f"{m} = {format(m, f'0{n}b')} → {minterm_text(m, names)}" for m in ms]
    plan, terms = [], []
    for k, m in enumerate(ms, 1):
        terms.append(minterm_text(m, names))
        note = (f"Tulis {m} dalam **{n} bit** (urutan variabel {', '.join(names)}). Bit **1** → variabelnya biasa, bit **0** → pakai **'**." if k == 1 else "")
        plan.append((k, [["minterm", m], ["bit", format(m, f"0{n}b")]], "F = " + " + ".join(terms), note))
    f = " + ".join(terms)
    assert ones(f, names) == set(ms)
    plan.append((len(ms), [], "F = " + f, "Gabungin semua minterm pakai **+**. Itu canonical sum-nya."))
    return steps("\n".join(lines), plan, title)


P1 = [("BC + D + D'(B'+C')(AD+B)", "", "Ruas kiri. Targetnya **B + D**. Mulai dari bagian yang paling ribet: **D'(…)(AD+B)**."),
      ("BC + D + (B'+C')(AD'D + BD')", "distributif", "Kaliin D' masuk ke (AD + B)."),
      ("BC + D + (B'+C')BD'", "X·X' = 0", "**D'D = 0**, jadi AD'D hilang."),
      ("BC + D + BB'D' + BC'D'", "distributif", "Kaliin (B' + C') sama BD'."),
      ("BC + D + BC'D'", "X·X' = 0", "**BB' = 0**."),
      ("B(C + C'D') + D", "faktorin B", "BC dan BC'D' sama-sama punya B."),
      ("B(C + D') + D", "X + X'Y = X + Y", "**C + C'D' = C + D'**. Teorema ini kuncinya PR ini, hafalin."),
      ("BC + BD' + D", "distributif", ""),
      ("BC + B + D", "X + X'Y = X + Y", "**D + D'B = D + B**. Teorema yang sama lagi."),
      ("B + D", "X + XY = X (covering)", "**B + BC = B**. Sama dengan ruas kanan. ∎")]

P2 = [("AB + A'C + (B'+C')D", "", "Ruas kiri. Targetnya **AB + A'C + D**."),
      ("AB + A'C + B'D + C'D", "distributif", ""),
      ("AB + A'C + BC + B'D + C'D", "consensus (tambah)", "AB dan A'C → consensus-nya **BC**. Boleh **ditambah** tanpa ngubah fungsi."),
      ("AB + A'C + BC + B'D + CD + C'D", "consensus (tambah)", "BC dan B'D → consensus-nya **CD**, tambahin juga."),
      ("AB + A'C + BC + B'D + D", "XY + XY' = X", "**CD + C'D = D**."),
      ("AB + A'C + BC + D", "X + XY = X (covering)", "**D + B'D = D**."),
      ("AB + A'C + D", "consensus (buang)", "BC itu consensus dari AB dan A'C, jadi bisa **dibuang** lagi. Sama dengan ruas kanan. ∎")]

P2_SHORT = [("AB + A'C + (B'+C')D", "", "Jalan pintas: liat **(B' + C')** sebagai **(BC)'** (DeMorgan)."),
            ("AB + A'C + (BC)'D", "DeMorgan", ""),
            ("AB + A'C + BC + (BC)'D", "consensus (tambah)", "Tambah consensus **BC** dari AB dan A'C."),
            ("AB + A'C + BC + D", "X + X'Y = X + Y", "Dengan X = BC: **BC + (BC)'D = BC + D**."),
            ("AB + A'C + D", "consensus (buang)", "Buang BC lagi. ∎ Lebih pendek, hasil sama.")]

S1 = [("A + ABC + AB'C' + CB + C'B'", "", "Liat suku yang **punya A**: A, ABC, AB'C'."),
      ("A(1 + BC + B'C') + BC + B'C'", "faktorin A", ""),
      ("A·1 + BC + B'C'", "1 + X = 1", "Apa pun ditambah 1 hasilnya 1."),
      ("A + BC + B'C'", "X·1 = X", "Selesai. Ini sama aja kayak langsung pakai **covering**: A nelen ABC dan AB'C'.")]

S2 = [("(AB + A'B' + A'B + AB')'", "", "Isi kurungnya ada **4 suku**: semua kombinasi A dan B."),
      ("(A(B + B') + A'(B' + B))'", "faktorin", ""),
      ("(A + A')'", "X + X' = 1", "B + B' = 1."),
      ("1'", "X + X' = 1", "A + A' = 1."),
      ("0", "1' = 0", "Hasilnya **0**: fungsi ini selalu 0.")]

SLIDES = [
    section("Aljabar switching", "PR 11 Sep. Aljabar Boolean: aturannya mirip aljabar biasa, tapi ada beberapa yang **beda total**."),

    slide("Soal PR-nya",
        md("""
        **1.** Buktiin pakai aljabar switching: (1) BC + D + D'(B'+C')(AD+B) = B + D  (2) AB + A'C + (B'+C')D = AB + A'C + D

        **2.** Sederhanain: (1) F = A + ABC + AB'C' + CB + C'B'  (2) F = (AB + A'B' + A'B + AB')'

        **3.** Tulis canonical sum: (a) F(X,Y) = Σ(1, 2)  (b) F(A,B,C) = Σ(1, 2, 4, 6)
        """),
        tutor("Notasinya: **'** = NOT, **AB** = A AND B, **+** = OR. Jadi D'(B'+C') artinya \"bukan D, AND (bukan B OR bukan C)\".")),

    slide("Target PR ini",
        goals("Kenal **teorema-teorema** yang dipakai di PR (dan namanya)",
              "**Buktiin** persamaan langkah demi langkah",
              "**Sederhanain** fungsi pakai covering, combining, X + X'Y",
              "Ubah **Σ(…)** jadi canonical sum (minterm)")),

    section("Teorema", "Alat-alatnya dulu. Tiap baris pembuktian nanti pakai salah satu ini."),

    slide("Teorema yang kepake",
        md("""
        | Nama | Bentuk | Bentuk dual |
        |---|---|---|
        | Identitas | X + 0 = X | X · 1 = X |
        | Null | X + 1 = 1 | X · 0 = 0 |
        | Idempoten | X + X = X | X · X = X |
        | Komplemen | X + X' = 1 | X · X' = 0 |
        | Involusi | (X')' = X | |
        | Distributif | X(Y + Z) = XY + XZ | **X + YZ = (X + Y)(X + Z)** |
        | Covering | **X + XY = X** | X(X + Y) = X |
        | Combining | **XY + XY' = X** | (X + Y)(X + Y') = X |
        | Penting | **X + X'Y = X + Y** | X(X' + Y) = XY |
        | Consensus | **XY + X'Z + YZ = XY + X'Z** | |
        | DeMorgan | **(X + Y)' = X'Y'** | **(XY)' = X' + Y'** |
        """),
        tutor("Yang ditebelin itu yang **muncul di PR**. Kalau ngeblank pas ujian, coba satu-satu dari yang ditebelin.")),

    slide("Yang beda dari aljabar biasa",
        cards(("X + X = X", "bukan 2X. Gak ada angka 2 di Boolean."),
              ("X + 1 = 1", "bukan X + 1. OR sama 1 selalu 1."),
              ("X + YZ = (X+Y)(X+Z)", "di aljabar biasa ini salah, di Boolean **bener**."),
              ("Dual", "tukar + ↔ ·, 0 ↔ 1 → teorema baru yang juga bener.")),
        trap("**(AB)' ≠ A'B'**. Yang bener **(AB)' = A' + B'**. Pas \"motong garis\" DeMorgan, operatornya **ikut ganti**.")),

    slide("Kenapa X + X'Y = X + Y?",
        proof(["X", "Y"], [("X + X'Y", "", "Teorema paling sering kepake di PR ini. Buktinya juga ada di solusi guru."),
                           ("(X + X')(X + Y)", "X + YZ = (X+Y)(X+Z)", "Distributif versi Boolean."),
                           ("1·(X + Y)", "X + X' = 1", ""),
                           ("X + Y", "X·1 = X", "∎ Artinya: kalau X udah ada, **X' di suku lain boleh dicoret**.")], "X + X'Y = X + Y"),
        tutor("Cara ngerasainnya: kalau X = 1, dua ruas 1. Kalau X = 0, X' = 1, dua ruas jadi Y. Sama.")),

    section("Soal 1: buktiin", "Mulai dari ruas yang **lebih ribet**, ubah sampai jadi ruas satunya."),

    slide("Bukti (1)",
        proof(["A", "B", "C", "D"], P1, "BC + D + D'(B'+C')(AD+B) = B + D"),
        trap("Jangan ngubah **dua ruas sekaligus** terus \"ketemu di tengah\" tanpa nulis tiap langkah. Tulis satu ruas dari awal sampai jadi ruas satunya, dan sebut teoremanya.")),

    slide("Bukti (2) cara guru",
        proof(["A", "B", "C", "D"], P2, "AB + A'C + (B'+C')D = AB + A'C + D"),
        tutor("Trik **consensus**: kadang biar bisa nyederhanain, lu harus **nambah** suku dulu. Consensus dari XY dan X'Z itu YZ: buang X-nya, gabungin sisanya.")),

    slide("Bukti (2) jalan pintas",
        proof(["A", "B", "C", "D"], P2_SHORT, "pakai DeMorgan dulu"),
        md("Dua-duanya bener. Di ujian pilih yang lu inget, yang penting **tiap langkah ada teoremanya**.")),

    section("Soal 2: sederhanain", "Cari suku yang bisa **ditelen** atau **digabung**."),

    slide("Sederhanain (1)",
        proof(["A", "B", "C"], S1, "F = A + ABC + AB'C' + CB + C'B'"),
        trap("BC + B'C' **gak** bisa disederhanain lagi. Itu XNOR (B ⊙ C). Jangan dipaksa jadi 1.")),

    slide("Sederhanain (2)",
        proof(["A", "B"], S2, "F = (AB + A'B' + A'B + AB')'"),
        tutor("Shortcut: AB + A'B' + A'B + AB' itu **semua 4 kombinasi** A, B. OR dari semua kombinasi = 1. Jadi hasilnya 1' = 0.")),

    section("Soal 3: canonical sum", "Σ(…) itu daftar baris truth table yang hasilnya 1."),

    slide("Minterm dan Σ",
        md("""
        **Minterm** = suku AND yang isinya **semua variabel**, masing-masing biasa atau pakai '. Tiap minterm cuma bernilai 1 di **satu baris**.

        | A B C | minterm | nomor |
        |---|---|---|
        | 0 0 0 | A'B'C' | 0 |
        | 0 0 1 | A'B'C | 1 |
        | 0 1 0 | A'BC' | 2 |
        | … | … | … |
        | 1 1 1 | ABC | 7 |

        **Canonical sum** = OR dari semua minterm yang fungsinya 1. F(A,B,C) = Σ(1, 2, 4, 6) artinya F = 1 di baris 1, 2, 4, 6.
        """)),

    slide("Canonical sum (a)",
        canon_steps(["X", "Y"], [1, 2], "F(X,Y) = Σ(1, 2)"),
        tutor("Hasilnya **X'Y + XY'** itu XOR (X ⊕ Y): 1 kalau X dan Y beda.")),

    slide("Canonical sum (b)",
        canon_steps(["A", "B", "C"], [1, 2, 4, 6], "F(A,B,C) = Σ(1, 2, 4, 6)"),
        trap("Urutan variabel di bawah Σ itu **penting**: A = bit paling kiri (paling gede). Kalau dibalik, minterm-nya beda semua.")),

    slide("Ringkasan",
        cards(("Bukti", "satu ruas, ubah langkah demi langkah sampai jadi ruas satunya, tiap langkah ada teoremanya"),
              ("Sederhanain", "covering X + XY = X, combining XY + XY' = X, X + X'Y = X + Y, consensus"),
              ("DeMorgan", "(X+Y)' = X'Y', (XY)' = X'+Y', operatornya ikut ganti"),
              ("Canonical sum", "tiap nomor → biner → bit 0 dapet ', gabung pakai +")),
        md("""
        | Soal PR | Jawaban |
        |---|---|
        | 2(1) | F = A + BC + B'C' |
        | 2(2) | F = 0 |
        | 3(a) | F = X'Y + XY' |
        | 3(b) | F = A'B'C + A'BC' + AB'C' + ABC' |
        """)),

    section("Latihan: soalnya diganti", "Bentuk kayak PR, isinya beda. Coret-coret dulu di kertas."),

    slide("Latihan 1 · sederhanain",
        expr_quiz("**F = XY + X'Z + YZ + X** jadi apa?", ["X", "Y", "Z"], "XY + X'Z + YZ + X",
                  ["X + Z", "X + YZ", "XY + X'Z", "1"],
                  "X nelen XY (covering). Sisa X + X'Z + YZ → X + Z + YZ (X + X'Y = X + Y) → **X + Z** (Z nelen YZ).")),

    slide("Latihan 2 · DeMorgan",
        expr_quiz("**(A'B + C)'** sama dengan…", ["A", "B", "C"], "(A'B + C)'",
                  ["AB'C'", "(A + B')C'", "A + B' + C'", "(A' + B)C'"],
                  "(P + C)' = P'·C', dengan P = A'B → P' = A + B'. Jadi **(A + B')C'**. AB'C' itu salah karena (A'B)' ≠ AB'.")),

    slide("Latihan 3 · canonical sum",
        expr_quiz("**F(A,B,C) = Σ(0, 3, 5)** canonical sum-nya…", ["A", "B", "C"], "A'B'C' + A'BC + AB'C",
                  ["A'B'C' + A'BC + AB'C", "ABC + AB'C' + A'BC'", "A'B'C' + AB'C + ABC'", "A'B'C + A'BC + AB'C"],
                  "0 = 000 → A'B'C', 3 = 011 → A'BC, 5 = 101 → AB'C.")),

    slide("Latihan 4 · consensus",
        expr_quiz("**F = AB' + A'C + B'C** paling sederhana jadi…", ["A", "B", "C"], "AB' + A'C + B'C",
                  ["AB' + A'C", "AB' + B'C", "B'C + A'C", "B' + C"],
                  "XY + X'Z + YZ dengan X = A, Y = B', Z = C. **B'C** itu consensus-nya → dibuang. Hasil: **AB' + A'C**.")),

    slide("Latihan 5 · teorema mana?",
        quiz("Langkah **AB'C + AB'C' = AB'** pakai teorema apa?",
             ["Covering X + XY = X", "Combining XY + XY' = X", "Consensus", "DeMorgan"], 1,
             "X = AB', Y = C: **XY + XY' = X**. Covering itu kalau satu suku **nelen** suku lain (X + XY), di sini dua suku cuma beda di C vs C'.")),
]
