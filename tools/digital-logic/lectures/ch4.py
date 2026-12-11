"""Bab 4 · Prinsip desain logika kombinasional (aljabar switching dan K-map), as a tutor-style lecture deck (Indonesian).
Built by make_lecture.py. Every derivation is checked line by line (common.proof), every K-map against the true minimum
(common.km), every canonical form and circuit against the function (logic.ones / logic.check_circuit)."""
from blocks import *  # noqa: F401,F403
from common import proof, expr_quiz, km, kmap_quiz
from logic import ones, same, minterm_text, check_circuit, sim

CHAPTER = 4
TITLE = "Aljabar switching dan K-map"
SUB = "Teorema T1–T14, bukti dan penyederhanaan, Σ/Π, NAND-NAND, K-map"

XYZ, ABC, ABCD, WXYZ = ["X", "Y", "Z"], ["A", "B", "C"], ["A", "B", "C", "D"], ["W", "X", "Y", "Z"]


def maxterm_text(m, names):
    n = len(names)
    return "(" + " + ".join(v + ("'" if m >> (n - 1 - k) & 1 else "") for k, v in enumerate(names)) + ")"


def canon(ms, names): return " + ".join(minterm_text(m, names) for m in ms)
def canon_pos(ms, names): return "".join(maxterm_text(m, names) for m in ms)


NUMBERING = "| # | XYZ | minterm mᵢ | maxterm Mᵢ |\n|---|---|---|---|\n" + \
    "\n".join(f"| {m} | {m:03b} | {minterm_text(m, XYZ)} | {maxterm_text(m, XYZ)[1:-1]} |" for m in range(8))
for m in range(8):
    assert ones(minterm_text(m, XYZ), XYZ) == {m} and ones(maxterm_text(m, XYZ), XYZ) == set(range(8)) - {m}

# slide 40: canonical sum and product of the same function
S40, P40 = [0, 3, 4, 6, 7], [1, 2, 5]
assert ones(canon(S40, XYZ), XYZ) == ones(canon_pos(P40, XYZ), XYZ) == set(S40)
assert ones("A + B'C", ABC) == {1, 4, 5, 6, 7}
assert ones(canon_pos([0, 3, 5, 7], ABC), ABC) == {1, 2, 4, 6}

# analysis example (slides 42-46)
AN = "(X + Y')Z + X'YZ'"
AN_ROWS = [(m, *[(m >> (2 - k)) & 1 for k in range(3)]) for m in range(8)]
AN_TABLE = "| # | X Y Z | X+Y' | (X+Y')Z | X'YZ' | **F** |\n|---|---|---|---|---|---|\n" + "\n".join(
    f"| {m} | {x} {y} {z} | {x | (1 - y)} | {(x | (1 - y)) & z} | {(1 - x) & y & (1 - z)} | **{((x | (1 - y)) & z) | ((1 - x) & y & (1 - z))}** |"
    for m, x, y, z in AN_ROWS)
assert ones(AN, XYZ) == {1, 2, 5, 7} and same(AN, "XZ + Y'Z + X'YZ'", XYZ) and same(AN, "(X + Y' + Z')(X' + Z)(Y + Z)", XYZ)

# two-level circuits for F = AB' + A'C
NAND2 = [("N1", "NOT", ["A"], "A'"), ("N2", "NOT", ["B"], "B'"), ("G1", "NAND", ["A", "B'"], "P"),
         ("G2", "NAND", ["A'", "C"], "Q"), ("G3", "NAND", ["P", "Q"], "F")]
NOR2 = [("N1", "NOT", ["A"], "A'"), ("N2", "NOT", ["B"], "B'"), ("G1", "NOR", ["A", "C"], "P"),
        ("G2", "NOR", ["A'", "B'"], "Q"), ("G3", "NOR", ["P", "Q"], "F")]
for net in (NAND2, NOR2):
    check_circuit([{"name": n, "type": t, "ins": i, "out": o} for n, t, i, o in net], ABC, {"F": "AB' + A'C"})
assert same("(A + C)(A' + B')", "AB' + A'C", ABC)

# alarm (slide 51)
assert same("P + EX'(WDG)'", "P + EX'W' + EX'D' + EX'G'", ["P", "E", "X", "W", "D", "G"])

# K-map grids (minterm numbers in Gray order)
G = [0, 1, 3, 2]
GRID3 = "| Z \\ XY | 00 | 01 | 11 | 10 |\n|---|---|---|---|---|\n" + "\n".join(
    f"| {z} | " + " | ".join(str((c << 1) | z) for c in G) + " |" for z in (0, 1))
GRID4 = "| WX \\ YZ | 00 | 01 | 11 | 10 |\n|---|---|---|---|---|\n" + "\n".join(
    f"| {r:02b} | " + " | ".join(str((r << 2) | c) for c in G) + " |" for r in G)

TABLE40 = "| # | X Y Z | F |\n|---|---|---|\n" + "\n".join(f"| {m} | {m >> 2 & 1} {m >> 1 & 1} {m & 1} | {int(m in S40)} |" for m in range(8))

# design examples (the blood-transfusion K-map on its slide is checked against the true minimum by common.km)
assert ones("A'B'C + A'BC' + AB'C' + ABC", ABC) == {1, 2, 4, 7}      # generator X: the 3-input XOR
assert ones("AB + AC + BC", ABC) == {3, 5, 6, 7}
BLOOD = [0, 2, 5, 6, 10, 12, 13, 14, 15]
XYMN = ["X", "Y", "M", "N"]
assert ones("XY + MN' + X'Y'N' + YM'N", XYMN) == set(BLOOD)

SLIDES = [
    section("Aljabar switching dan K-map", "Bab 4. \"Matematika\"-nya rangkaian digital: buktiin, sederhanain, terus jadiin rangkaian sekecil mungkin."),

    slide("Target bab ini",
        goals("Pakai teorema **T1–T14** dan sebut **namanya** di tiap langkah",
              "**Buktiin** persamaan dan **sederhanain** fungsi secara aljabar",
              "Tulis **canonical sum (Σ)** dan **canonical product (Π)**",
              "Ubah SOP jadi **NAND-NAND** dan POS jadi **NOR-NOR**",
              "Cari **minimal SOP** pakai K-map (termasuk don't care) dan **minimal POS**")),

    section("Aljabar switching", "Tiap kabel cuma 0 atau 1, dan tiga operasi udah cukup buat semuanya: AND, OR, NOT."),

    slide("Operasi dan urutannya",
        cards(("AND", "X·Y atau XY: 1 cuma kalau **semua** 1"),
              ("OR", "X + Y: 0 cuma kalau **semua** 0"),
              ("NOT", "X': **dibalik**")),
        md("**Urutan**: NOT paling kuat, terus AND, terus OR. Jadi A + BC' artinya A + (B·(C'))."),
        trap("Mau urutan lain? **Pakai kurung**: (A + B)C beda sama A + BC.")),

    slide("Aksioma",
        md("""
        | Aksioma | Dual-nya |
        |---|---|
        | A1: X = 0 kalau X ≠ 1 | A1': X = 1 kalau X ≠ 0 |
        | A2: kalau X = 0 maka X' = 1 | A2': kalau X = 1 maka X' = 0 |
        | A3: 0·0 = 0 | A3': 1 + 1 = 1 |
        | A4: 1·1 = 1 | A4': 0 + 0 = 0 |
        | A5: 0·1 = 1·0 = 0 | A5': 1 + 0 = 0 + 1 = 1 |
        """),
        tutor("Nomor aksiomanya gak perlu dihafal. Yang penting: AND = 1 cuma kalau semua 1, OR = 0 cuma kalau semua 0, NOT ngebalik.")),

    slide("Perfect induction",
        md("""
        Tiap variabel cuma punya 2 nilai, jadi teorema apa pun bisa dibuktiin dengan **nyobain semua kombinasi** (truth table).

        Contoh X + 0 = X: X = 0 → 0 + 0 = 0 ✓; X = 1 → 1 + 0 = 1 ✓. Teorema 3 variabel butuh 8 cek.
        """),
        tutor("Ini juga **alat cek** lu: abis nyederhanain, masukin 2–3 kombinasi input ke ekspresi awal dan hasil akhir. Kalau beda, ada langkah aljabar yang salah.")),

    slide("Teorema T1–T5: sama konstanta",
        md("""
        | # | Bentuk OR | Bentuk AND (dual) | Nama |
        |---|---|---|---|
        | T1 | X + 0 = X | X · 1 = X | Identities |
        | T2 | X + 1 = 1 | X · 0 = 0 | Null elements |
        | T3 | X + X = X | X · X = X | Idempotency |
        | T4 | (X')' = X | | Involution |
        | T5 | X + X' = 1 | X · X' = 0 | Complements |
        """),
        tutor("Yang \"gampang\": tambah 0 / kali 1 gak ngubah apa-apa; tambah 1 / kali 0 nelen semuanya; X + X tetep X (bukan 2X!).")),

    slide("Teorema T6–T11: yang dipakai tiap soal",
        md("""
        | # | Bentuk OR | Bentuk AND (dual) | Nama |
        |---|---|---|---|
        | T6 | X + Y = Y + X | XY = YX | Commutativity |
        | T7 | (X+Y)+Z = X+(Y+Z) | (XY)Z = X(YZ) | Associativity |
        | T8 | XY + XZ = X(Y+Z) | (X+Y)(X+Z) = X + YZ | Distributivity |
        | T9 | X + XY = X | X(X+Y) = X | Covering |
        | T10 | XY + XY' = X | (X+Y)(X+Y') = X | Combining |
        | T11 | XY + X'Z + YZ = XY + X'Z | (X+Y)(X'+Z)(Y+Z) = (X+Y)(X'+Z) | Consensus |
        """),
        cards(("T8' (X+Y)(X+Z) = X + YZ", "gak ada di aljabar biasa, makanya sering **dilupain**. Ini kunci ngubah jumlah jadi perkalian."),
              ("T9 covering", "kalau X udah sendirian, suku yang **ngandung X** (XY) jadi gak perlu"),
              ("T10 combining", "dua suku yang cuma beda **satu variabel** (X dan X') gabung → variabel itu hilang. Mesinnya K-map!"),
              ("T11 consensus", "di XY + X'Z, suku YZ gak perlu. Cari variabel yang muncul X dan X', buang, kaliin sisanya"))),

    slide("T12–T14 dan aturan turunan",
        md("""
        | # | Rumus | Nama |
        |---|---|---|
        | T12 | X + X + … + X = X | Generalised idempotency |
        | T13 | (X₁·X₂·…)' = X₁' + X₂' + …, (X₁ + X₂ + …)' = X₁'·X₂'·… | DeMorgan |
        | T14 | [F(X₁, …, +, ·)]' = F(X₁', …, ·, +) | Generalised DeMorgan |

        **Aturan turunan** (dipakai terus):

        | Aturan | Kenapa |
        |---|---|
        | X + X'Y = X + Y | (X + X')(X + Y) = 1·(X + Y), pakai T8' dan T5 |
        | XY' + Y = X + Y | aturan yang sama, perannya dituker |
        | X(X' + Y) = XY | XX' + XY = 0 + XY |
        """),
        tutor("Semua teorema tetap berlaku kalau variabelnya diganti **ekspresi**. Misal (AB' + D)(AB' + D)' = 0, pakai T5' dengan X = AB' + D.")),

    slide("Jebakan aljabar",
        trap("""
        1. **(X + Y)' = X' + Y'** ← salah! Yang bener **X'Y'**.
        2. X + X = **X**, bukan 2X.
        3. (X + Y)(X + Z) = **X + YZ**, bukan X + Y + Z.
        4. T9/T10/T11 juga jalan buat ekspresi utuh: (A + B)C + (A + B)C' = **A + B**.
        """)),

    slide("Cek paham · nama teorema",
        quiz("Di **AB + A'C + BC**, suku BC boleh dibuang. Teorema apa yang ngebolehin?",
             ["Covering (T9)", "Combining (T10)", "Consensus (T11)", "DeMorgan (T13)"], 2,
             "A muncul sebagai A dan A'. Buang A, sisanya B·C = **BC**: itu suku consensus, jadi boleh dibuang (T11). Covering butuh satu suku **ngandung** suku lain, dan BC gak ngandung AB atau A'C.")),

    section("Dualitas dan DeMorgan", "Tiap teorema punya pasangan, dan DeMorgan ngebalik ekspresi."),

    slide("Prinsip dualitas",
        md("""
        Teorema apa pun tetap bener kalau lu **tuker 0 ↔ 1 dan · ↔ +** di mana-mana. Variabelnya **gak** dibalik.

        Contoh: dual dari T8, XY + XZ = X(Y + Z), adalah (X + Y)(X + Z) = X + YZ, yaitu T8'.
        """),
        trap("""
        **Urutan operasi harus dijaga**: dual dari X + X·Y = X adalah **X·(X + Y) = X**, bukan X·X + Y.

        **Dual ≠ complement.** Dual nuker operator dan konstanta tapi variabelnya tetap. Complement (DeMorgan) nuker operator **dan** ngebalik tiap variabel.
        """)),

    slide("DeMorgan",
        cards(("(XY)' = X' + Y'", "complement dari perkalian = jumlah complement-nya (NAND = OR dengan input dibalik)"),
              ("(X + Y)' = X'Y'", "complement dari jumlah = perkalian complement-nya (NOR = AND dengan input dibalik)")),
        md("""
        **Generalised DeMorgan (T14)**, buat ngebalik satu ekspresi utuh:
        1. Tuker tiap + jadi · dan · jadi + (pertahanin kurungnya)
        2. Balik tiap variabel (X jadi X', X' jadi X)
        3. 0 jadi 1, 1 jadi 0
        """)),

    slide("Contoh: f = wx(y'z + yz'), cari f'",
        proof(["w", "x", "y", "z"], [
            ("(wx(y'z + yz'))'", "", "Mulai dari complement-nya."),
            ("w' + x' + (y'z + yz')'", "T13", "Complement dari perkalian w·x·(…) = jumlah complement-nya."),
            ("w' + x' + (y'z)'(yz')'", "T13'", "Complement dari jumlah = perkalian complement-nya."),
            ("w' + x' + (y + z')(y' + z)", "T13", "DeMorgan lagi di tiap perkalian."),
            ("w' + x' + yy' + yz + z'y' + z'z", "T8", "Kaliin keluar."),
            ("w' + x' + yz + y'z'", "T5'", "yy' = 0 dan z'z = 0. Selesai.")],
            "f' langkah demi langkah"),
        tutor("Cek akal sehat: f = 1 cuma kalau w = x = 1 dan y ≠ z. Jadi f' = 1 kalau w = 0, **atau** x = 0, **atau** y = z. Dan yz + y'z' itu persis \"y sama dengan z\". ✓")),

    slide("Cek paham · DeMorgan",
        expr_quiz("**(AB' + C)'** sama dengan…", ABC, "(AB' + C)'",
                  ["A'BC'", "(A' + B)C'", "A' + B + C'", "(A + B')C'"],
                  "(P + C)' = P'·C' dengan P = AB' → P' = A' + B. Jadi **(A' + B)C'**. A'BC' salah karena (AB')' ≠ A'B.")),

    section("Buktiin dan sederhanain", "Dua tipe soal, satu skill: pakai teorema satu-satu dan tulis namanya."),

    slide("Cara buktiin dan strateginya",
        cards(("Satu ruas ke ruas lain", "mulai dari ruas yang **lebih ribet**, ubah sampai sama persis dengan ruas satunya. Biasanya paling enak."),
              ("Dua ruas ke bentuk yang sama", "sederhanain dua-duanya ke ekspresi yang sama (misal canonical sum)"),
              ("Perfect induction", "truth table. Selalu bener tapi panjang, pakai buat cadangan atau cek")),
        flow("Cari **palu gede** dulu: X + X'Y = X + Y, T9 covering, T10 combining, T11 consensus",
             "Ada kurung yang di-complement? **DeMorgan** dulu biar NOT cuma nempel di variabel",
             "Perkalian jumlah: kaliin keluar (T8), buang yang ada XX' (= 0) dan yang dobel (T3)",
             "Suku belum pas buat digabung? **Duplikat** suku (T3) atau kali **(A + A') = 1**",
             "Consensus bisa dipakai dua arah: **tambahin** suku, terus buang suku lain")),

    slide("Contoh: sederhanain F = (AB' + ABC)' + A(B + AB')",
        proof(ABC, [
            ("(AB' + ABC)' + A(B + AB')", "", "Ruas kiri, dari slide dosen."),
            ("(AB')'(ABC)' + A(B + AB')", "T13'", "Complement dari jumlah."),
            ("(A' + B)(A' + B' + C') + AB + AAB'", "T13, T8", "DeMorgan di tiap perkalian, terus kaliin A masuk."),
            ("A' + A'B' + A'C' + A'B + 0 + BC' + AB + AB'", "T8, T5'", "Kaliin keluar. BB' = 0."),
            ("A' + BC' + A(B + B')", "T9", "A' nelen A'B', A'C', A'B (covering). AB + AB' difaktorin."),
            ("A' + BC' + A", "T5, T1'", "B + B' = 1."),
            ("1", "T5, T2", "A' + A = 1, dan 1 + apa pun = 1.")],
            "F = 1"),
        tutor("Jawaban konstanta itu **sah**. PR 2 juga punya soal yang hasilnya 0.")),

    slide("Contoh: buktiin ABC + AB'C + ABC' = AB + AC",
        proof(ABC, [
            ("ABC + AB'C + ABC'", "", "Ruas kiri. ABC kepake dua kali, jadi kita duplikat."),
            ("ABC + AB'C + ABC' + ABC", "T3", "X = X + X: duplikat ABC."),
            ("AC(B + B') + AB(C + C')", "T8", "Faktorin: ABC + AB'C dan ABC' + ABC."),
            ("AC + AB", "T5, T1'", "B + B' = 1 dan C + C' = 1. = ruas kanan. ∎")],
            "bukti langkah demi langkah"),
        trap("""
        **Yang bikin nilai dipotong**: (1) langkah tanpa nama teorema; (2) loncat beberapa langkah sekaligus; (3) \"buktiin\" dengan ngolah LHS = RHS dua-duanya sekaligus pakai klaim yang belum terbukti. Mulai dari **satu ruas** aja.
        """)),

    slide("Jurus: buktiin identitas",
        flow("Tulis klaimnya, pilih ruas yang **lebih ribet**. Ruas itu aja yang diubah",
             "Hapus kurung ber-complement pakai **DeMorgan**",
             "**Kaliin keluar** (T8) atau **faktorin**. Buang XX' (= 0) dan suku dobel (T3)",
             "Cari **penyederhanaan gede**: X + X'Y = X + Y, T9, T10, T11",
             "Suku yang dibutuhin belum ada? **Bikin**: duplikat (T3), tambah consensus (T11 kebalik), atau kali (V + V')",
             "**Satu baris per langkah**, nama teorema di kanan. Stop kalau udah sama persis. Tulis ∎",
             "**Cek**: masukin 2–3 kombinasi input ke baris pertama dan terakhir"),
        proof(["A", "B"], [
            ("A'B + AB' + AB", "", "Contoh mini: buktiin = A + B."),
            ("A'B + AB + AB' + AB", "T3", "Duplikat AB."),
            ("(A' + A)B + A(B' + B)", "T8", ""),
            ("B + A", "T5, T1'", ""),
            ("A + B", "T6", "= ruas kanan. ∎")],
            "A'B + AB' + AB = A + B")),

    slide("Jurus: sederhanain secara aljabar",
        flow("Cari **hadiah** dulu: suku X sendirian nelen semua suku yang ngandung X (T9); X + X'Y → X + Y",
             "Dorong complement ke bawah pakai **DeMorgan**",
             "Kaliin keluar jadi SOP, coret yang ada XX'",
             "**Covering (T9)**: hapus suku yang ngandung suku lain",
             "**Combining (T10)**: dua suku beda satu variabel → satu suku lebih pendek",
             "**Consensus (T11)**: buang YZ kalau ada XY dan X'Z",
             "Berhenti kalau gak ada langkah yang ngurangin suku/literal. Ragu? Cek pakai **K-map**"),
        proof(["A", "B"], [
            ("A'B' + A'B + AB'", "", "Contoh mini."),
            ("A'(B' + B) + AB'", "T8", ""),
            ("A' + AB'", "T5, T1'", ""),
            ("A' + B'", "X + X'Y = X + Y", "Dengan X = A'.")],
            "F = A' + B'")),

    slide("Cek paham · sederhanain",
        expr_quiz("**F = A'B'C + A'BC + AB'C** paling sederhana jadi…", ABC, "A'B'C + A'BC + AB'C",
                  ["A'C + B'C", "C", "A'B' + C", "A'C + AB'"],
                  "A'B'C + A'BC = A'C (T10). A'B'C + AB'C = B'C (T10, A'B'C dipakai dua kali, T3). Jadi **A'C + B'C**.")),

    section("Minterm, maxterm, bentuk canonical", "Cara standar nulis fungsi langsung dari truth table."),

    slide("Kosakata",
        cards(("Literal", "variabel atau complement-nya: X, Y'"),
              ("Product term", "literal atau AND dari literal: XY'Z"),
              ("Sum term", "literal atau OR dari literal: X + Y' + Z"),
              ("SOP / POS", "OR dari product term / AND dari sum term"),
              ("Minterm", "product term berisi **semua n** variabel. Bernilai **1** cuma di satu baris"),
              ("Maxterm", "sum term berisi **semua n** variabel. Bernilai **0** cuma di satu baris"))),

    slide("Penomoran (3 variabel)",
        md(NUMBERING),
        tutor("Tulis nomor barisnya dalam biner. **Minterm**: bit 1 → variabel biasa, bit 0 → pakai '. **Maxterm**: kebalikannya, bit 0 → biasa, bit 1 → pakai '. Dan Mᵢ = (mᵢ)'.")),

    slide("Canonical sum dan canonical product",
        md(TABLE40),
        md(f"""
        **Σ** = OR dari minterm di baris yang F = 1: F = Σ(0, 3, 4, 6, 7) = {canon(S40, XYZ)}

        **Π** = AND dari maxterm di baris yang F = 0: F = Π(1, 2, 5) = {canon_pos(P40, XYZ)}
        """),
        tutor("Daftar Σ dan Π itu **saling melengkapi**: tiap nomor baris masuk ke salah satunya.")),

    slide("Dari ekspresi ke canonical sum",
        md("""
        Kaliin tiap suku yang kurang variabel dengan **(V + V')** buat tiap variabel V yang hilang, kaliin keluar, buang yang dobel.

        A + B'C = A(B + B')(C + C') + B'C(A + A') = ABC + ABC' + AB'C + AB'C' + A'B'C = **Σ(1, 4, 5, 6, 7)**
        """),
        trap("""
        1. Aturan bit minterm dan maxterm ketuker.
        2. Nulis + di antara literal minterm, atau · di antara literal maxterm.
        3. Pakai nomor Σ di dalam Π (Π isinya baris yang F = **0**).
        4. Urutan variabel salah: variabel **pertama** di Σ itu bit paling kiri (MSB).
        """)),

    slide("Jurus: Σ / Π dari singkatan",
        flow("Baca **daftar variabelnya** (misal A, B, C): yang pertama = MSB",
             "Tulis tiap nomor dalam **n bit** (tambah nol di depan)",
             "**Σ**: tiap nomor jadi product dari semua variabel: bit 1 → biasa, bit 0 → '",
             "**Π**: ambil nomor yang **gak** ada di Σ. Tiap nomor jadi sum: bit 0 → biasa, bit 1 → '",
             "**Cek**: jumlah suku Σ + jumlah suku Π = 2ⁿ"),
        md(f"""
        Contoh: F = Σ(1, 2, 4, 6) = {canon([1, 2, 4, 6], ABC)}

        Nol-nya: 0, 3, 5, 7 → F = Π(0, 3, 5, 7) = {canon_pos([0, 3, 5, 7], ABC)}
        """)),

    slide("Cek paham · maxterm",
        quiz("Maxterm **M₅** untuk variabel X, Y, Z adalah…", ["X'YZ'", "X' + Y + Z'", "X + Y' + Z", "XY'Z"], 1,
             "5 = 101. Maxterm: bit 0 → biasa, bit 1 → pakai ' → **X' + Y + Z'**. XY'Z itu minterm m₅.")),

    section("Analisis dan sintesis", "Rangkaian → fungsi, dan deskripsi → rangkaian."),

    slide("Analisis: rangkaian → fungsi",
        md(f"Contoh dosen: F = **{AN}**. Hitung tiap sinyal di semua 8 input:\n\n" + AN_TABLE),
        md("""
        F = 1 di baris 1, 2, 5, 7 → **F = Σ(1, 2, 5, 7)**.

        Dikali keluar: **F = XZ + Y'Z + X'YZ'** (AND-OR). Dijumlah keluar pakai T8': **F = (X + Y' + Z')(X' + Z)(Y + Z)** (OR-AND).
        """)),

    slide("Sintesis: deskripsi → rangkaian",
        flow("Ubah kalimat jadi **truth table** (namain input/output, tentuin arti 0 dan 1)",
             "Tulis fungsinya: canonical sum Σ (atau ekspresi langsung)",
             "**Minimalin** (aljabar, atau K-map sampai 4 variabel)",
             "Gambar gerbangnya (AND-OR, NAND-NAND, …) sesuai yang diminta"),
        md("""
        Contoh alarm: \"ALARM = 1 kalau PANIC = 1, atau ENABLE = 1, EXITING = 0, dan rumahnya gak aman. Aman = WINDOW, DOOR, GARAGE semua 1.\"

        ALARM = PANIC + ENABLE·EXITING'·(WINDOW·DOOR·GARAGE)'
        = PANIC + ENABLE·EXITING'·WINDOW' + ENABLE·EXITING'·DOOR' + ENABLE·EXITING'·GARAGE' (DeMorgan)
        """),
        tutor("Terjemahan kata: \"dan\" = AND, \"atau\" = OR, \"bukan / bernilai 0\" = complement, \"minimal dua dari tiga\" = jumlah semua pasangan.")),

    slide("Rangkaian dua level",
        md("""
        | Bentuk | Rangkaian | Pakai satu jenis gerbang aja |
        |---|---|---|
        | SOP | AND-OR | **NAND-NAND** |
        | POS | OR-AND | **NOR-NOR** |
        """),
        proof(ABC, [
            ("AB' + A'C", "", "SOP-nya."),
            ("((AB' + A'C)')'", "T4", "Complement dua kali, gak ngubah apa-apa."),
            ("((AB')'(A'C)')'", "T13'", "Complement di dalam didorong masuk.")],
            "AND-OR → NAND-NAND"),
        figure("img/lecture/ch4-nand-nand.svg"),
        tutor("Tiap (…)' dari perkalian = satu **NAND level pertama**. Complement paling luar = **NAND kedua**. NAND dan NOR lebih cepet dan kecil dari AND/OR di kebanyakan teknologi.")),

    slide("NAND-NAND: klik inputnya",
        circuit(ABC, NAND2, ["F"], {"A": 1, "B": 0, "C": 0}, "F = ((AB')'(A'C)')'",
                notes={f"{a}{b_}{c}": f"AB' + A'C = {int((a and not b_) or (not a and c))} → F = **{sim([{'name': n, 'type': t, 'ins': i, 'out': o} for n, t, i, o in NAND2], {'A': a, 'B': b_, 'C': c})['F']}**."
                       for a in (0, 1) for b_ in (0, 1) for c in (0, 1)}),
        md("Coba semua kombinasi: F selalu sama dengan **AB' + A'C**. Dua bulatan di satu kabel saling ngebatalin, makanya AND-OR = NAND-NAND.")),

    slide("NOR-NOR dari POS",
        md("""
        NOR-NOR butuh **POS** dulu. F = AB' + A'C = **(A + C)(A' + B')** (cek: dikali keluar = AB' + A'C + B'C, dan B'C itu consensus → hilang).

        F = ((A + C)' + (A' + B')')' (T13')
        """),
        circuit(ABC, NOR2, ["F"], {"A": 0, "B": 0, "C": 1}, "F = ((A+C)' + (A'+B')')'"),
        trap("(1) Bikin NOR-NOR langsung dari SOP: **salah**, butuh POS dulu. (2) Lupa inverter buat literal ber-complement (A', B').")),

    section("Karnaugh map", "Truth table yang digambar ulang biar T10 (XY + XY' = X) bisa diliat pakai mata."),

    slide("Tata letak K-map",
        md("3 variabel (kolom XY, baris Z):\n\n" + GRID3 + "\n\n4 variabel (baris WX, kolom YZ):\n\n" + GRID4),
        tutor("Judulnya pakai **urutan Gray: 00, 01, 11, 10** (bukan 00, 01, 10, 11!), biar sel tetangga cuma beda 1 bit. Dan petanya **nyambung di pinggir**: kiri nempel kanan, atas nempel bawah, jadi 4 pojok peta 4 variabel itu tetanggaan.")),

    slide("Aturan grup",
        flow("Grup = persegi panjang (boleh lewat pinggir) isi **1, 2, 4, 8, atau 16** sel. 3, 5, 6 sel **gak boleh**",
             "Isinya cuma 1 (dan don't care). **Gak boleh ada 0**",
             "Bikin tiap grup **sebesar mungkin**: grup 2ᵏ sel ngilangin k variabel",
             "Pakai **sesedikit mungkin** grup. Grup boleh tumpang tindih",
             "Tiap grup = satu product term: ambil variabel yang **gak berubah** di grup (0 → pakai ', 1 → biasa)"),
        cards(("Prime implicant (PI)", "grup yang gak bisa digedein lagi"),
              ("Essential PI (EPI)", "PI yang nutup sebuah 1 yang **gak ditutup PI lain**: wajib dipakai"),
              ("Minimal SOP", "suku paling sedikit, terus literal paling sedikit"))),

    slide("Contoh 1: Σ(1, 2, 5, 7)",
        km(XYZ, [1, 2, 5, 7], [], [("Y'Z", "Sel 1 dan 5: X berubah → dibuang. **Essential** (cuma grup ini yang nutup sel 1)."),
                                   ("XZ", "Sel 5 dan 7: Y berubah → dibuang. Essential buat sel 7."),
                                   ("X'YZ'", "Sel 2 sendirian: tetangganya (0, 3, 6) semuanya 0.")], "F = Σ(1, 2, 5, 7)")),

    slide("Contoh 2: nyambung lewat pinggir",
        km(XYZ, [0, 1, 4, 5, 6], [], [("Y'", "Sel 0, 1, 4, 5: kolom paling kiri dan paling kanan **nyambung**. Y = 0 di semuanya → **Y'**."),
                                      ("XZ'", "Sel 4 dan 6.")], "F = Σ(0, 1, 4, 5, 6)"),
        tutor("Grup Y' itu isinya kolom 00 dan kolom 10, yang di gambar kepisah, tapi di K-map mereka **tetangga**.")),

    slide("Contoh 3: pendeteksi bilangan prima",
        km(WXYZ, [1, 2, 3, 5, 7, 11, 13], [], [("W'Z", "Sel 1, 3, 5, 7: grup isi 4."),
                                               ("W'X'Y", "Sel 2 dan 3."),
                                               ("X'YZ", "Sel 3 dan 11: W berubah."),
                                               ("XY'Z", "Sel 5 dan 13: W berubah.")], "F = Σ(1, 2, 3, 5, 7, 11, 13)"),
        md("Input N = N3N2N1N0, output 1 kalau N prima. Di slide dosen: F = N3'N0 + N3'N2'N1 + N2'N1N0 + N2N1'N0. Dari 7 gerbang AND 4-input jadi 4 gerbang AND yang lebih kecil.")),

    slide("Coba sendiri",
        demo("kmap"),
        tutor("Klik sel buat isi 1, terus liat grup dan hasilnya. Coba fungsi dari PR 3.")),

    slide("Jebakan K-map",
        trap("""
        1. Urutan judul 00 01 10 11 (harusnya **00 01 11 10**).
        2. Grup isi 3 atau 6 sel.
        3. Lupa nyambung lewat pinggir (pojok!).
        4. Berhenti di grup yang masih bisa dilipatgandain.
        5. Variabel yang 0 di seluruh grup harusnya pakai **'**.
        6. Ada 0 di dalam grup.
        7. Nambah grup yang gak nutup 1 baru.
        """),
        tutor("Kalau ada dua pilihan dengan biaya sama, jawaban minimalnya bisa **lebih dari satu**, dan semuanya bener di ujian.")),

    slide("Cek paham · K-map",
        kmap_quiz("**F(A,B,C,D) = Σ(0, 2, 8, 10)** minimal SOP-nya…", ABCD, [0, 2, 8, 10], [],
                  ["B'D'", "A'B'D' + AB'D'", "B'C'D' + B'CD'", "D'"],
                  "Sel 0, 2, 8, 10 itu **4 pojok** peta, dan mereka tetanggaan. B = 0 dan D = 0 di semuanya → **B'D'**.")),

    section("Don't care dan POS", "Sel yang gak pernah kejadian, dan cara dapet product of sums."),

    slide("Don't care",
        md("""
        Kadang ada input yang **gak pernah muncul** (misal BCD gak pernah 1010–1111). Ditandai **d**, dan boleh dianggap 0 **atau** 1, mana yang bikin grup lebih gede.

        Contoh dosen: F = Σ(0, 1, 2, 4) + d(5, 6). Kalau d dianggap 0: F = A'B' + A'C' + B'C' (3 suku, 6 literal). Kalau dipakai:
        """),
        km(ABC, [0, 1, 2, 4], [5, 6], [("C'", "Sel 0, 2, 4, **d6**."), ("B'", "Sel 0, 1, 4, **d5**.")], "F = Σ(0, 1, 2, 4) + d(5, 6)"),
        trap("d itu **joker**, bukan 1 wajib: gak harus ditutup. Dan **jangan** bikin grup yang isinya d doang.")),

    slide("Minimal POS: kelompokin 0-nya",
        md("Contoh: F = Σ(0, 2, 3, 7). Nol-nya di 1, 4, 5, 6. Kelompokin **0**-nya, sama aja kayak nyari minimal SOP buat F':"),
        km(XYZ, [1, 4, 5, 6], [], [("Y'Z", "Sel 1 dan 5 (nol-nya F)."), ("XZ'", "Sel 4 dan 6.")], "F' = Σ(1, 4, 5, 6)"),
        md("F' = Y'Z + XZ'. Balik pakai DeMorgan (T14): tiap product jadi **sum term** → **F = (Y + Z')(X' + Z)**."),
        tutor("Jalan pintas: buat grup 0, variabel yang tetap di grup ditulis **biasa kalau nilainya 0**, pakai **' kalau 1**, terus disambung pakai +.")),

    section("Contoh desain", "Alur lengkap: deskripsi → truth table → Σ → K-map → rangkaian. Soal cerita di ujian ngikutin alur ini."),

    slide("Generator buat 3 bengkel",
        md("""
        Bengkel A, B, C (1 = kerja) masing-masing butuh 1 kW. Generator X ngasih 1 kW, Y ngasih 2 kW. Jumlah bengkel kerja: 0 → mati semua, 1 → X aja, 2 → Y aja, 3 → X dan Y.

        X = Σ(1, 2, 4, 7), Y = Σ(3, 5, 6, 7)
        """),
        km(ABC, [3, 5, 6, 7], [], [("AB", "Sel 6, 7."), ("AC", "Sel 5, 7."), ("BC", "Sel 3, 7.")], "Y = Σ(3, 5, 6, 7)"),
        tutor("Y = AB + AC + BC = fungsi **mayoritas** (minimal dua bengkel kerja). Peta X punya 4 sel 1 yang gak ada yang tetanggaan, jadi X gak bisa disederhanain: itu **XOR 3 input**.")),

    slide("Lampu transfusi darah",
        md("""
        Golongan donor XY dan penerima MN (00 = A, 01 = B, 10 = AB, 11 = O). Lampu hijau F1 = 1 kalau boleh (golongan sama; penerima AB nerima semua; donor O ngasih ke semua).

        F1 = Σ(0, 2, 5, 6, 10, 12, 13, 14, 15)
        """),
        km(XYMN, BLOOD, [], [("XY", "Donor O (sel 12–15) ngasih ke semua."), ("MN'", "Penerima AB (sel 2, 6, 10, 14) nerima semua."),
                             ("X'Y'N'", "Donor A ke penerima A atau AB (sel 0, 2)."), ("YM'N", "Donor B atau O ke penerima B (sel 5, 13).")],
           "F1 = Σ(0, 2, 5, 6, 10, 12, 13, 14, 15)"),
        md("Lampu merah F2 = F1': cukup satu inverter setelah F1.")),

    section("Jurus K-map", "Langkah yang selalu jalan, buat 3 variabel, 4 variabel, don't care, dan POS."),

    slide("Jurus: K-map minimal SOP",
        flow("Gambar petanya: 3 variabel = 2×4, 4 variabel = 4×4, judul **00 01 11 10**. Tulis nomor minterm tipis-tipis",
             "Isi **1** di minterm, **d** di don't care, 0 sisanya",
             "Cari grup **8**, terus **4** (kotak 2×2, satu baris/kolom, 4 pojok, kolom pinggir), terus **2**, terakhir sel sendirian",
             "Ambil semua **EPI**: 1 yang cuma ditutup satu grup maksimal",
             "Tutup sisa 1 pakai grup sesedikit mungkin. Seri? Dua-duanya boleh",
             "Tulis suku tiap grup: grup 2ᵏ sel di peta n variabel punya n − k literal",
             "**Cek**: semua 1 ketutup, gak ada 0 di grup, gak ada grup yang bisa digedein"),
        md("Hitung literal cepet (4 variabel): grup 1 → 4 literal, 2 → 3, 4 → 2, 8 → 1, 16 → konstanta 1.")),

    slide("Jurus: don't care, POS, NAND/NOR",
        cards(("Don't care", "d = joker: pakai kalau bikin grup lebih gede. Tiap grup harus punya minimal satu 1 asli. EPI dicari dari 1 asli aja"),
              ("Minimal POS", "kelompokin **0**. Tiap grup → sum term: nilai 0 → biasa, nilai 1 → pakai '. Sambung pakai ·"),
              ("NAND-NAND", "dari minimal SOP: F = ((suku1)'·(suku2)'·…)'. Satu NAND per suku, satu NAND penggabung"),
              ("NOR-NOR", "dari POS: F = ((jumlah1)' + (jumlah2)' + …)'. Satu NOR per sum term, satu NOR penggabung"))),

    slide("Cek paham · don't care",
        kmap_quiz("**F(A,B,C,D) = Σ(1, 5, 12, 13, 14, 15) + d(7, 9)** minimal SOP-nya…", ABCD, [1, 5, 12, 13, 14, 15], [7, 9],
                  ["AB + C'D", "AB + A'C'D", "AB + BD + A'C'D", "ABC' + ABC + C'D"],
                  "12, 13, 14, 15 → **AB**. 1, 5, **d9**, 13 → **C'D** (d9 bikin grupnya jadi isi 4). d7 gak dipakai. A'C'D itu kalau d9 gak dipakai: masih bener, tapi literalnya lebih banyak.")),
]
