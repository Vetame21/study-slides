"""Bab 2 · Sistem bilangan dan kode, as a tutor-style lecture deck (Indonesian). Built by make_lecture.py.
The step players come from decks/hw1.py (already checked there); every other number on a slide is checked here."""
from fractions import Fraction
from blocks import *  # noqa: F401,F403
from logic import to_dec, from_dec, check_conv, DIGITS
from hw1 import to_dec_steps, division_steps, group_steps, expand_steps, b

CHAPTER = 2
TITLE = "Sistem bilangan dan kode"
SUB = "Basis 2, 8, 10, 16: konversi bulat dan pecahan, plus kode BCD"


def mult_steps(frac, base, digits, title):
    """Decimal fraction -> base: multiply by the base again and again, the whole parts are the digits (read top to bottom)."""
    f, lines, rows = Fraction(frac), [], []
    for _ in range(digits):
        if not f: break
        p = f * base; d = int(p)
        lines.append(f"{float(f):g} × {base} = {float(p):g}  → digit {DIGITS[d]}")
        rows.append((f, p, DIGITS[d])); f = p - d
    plan, res = [], "0."
    for k, (f0, p, d) in enumerate(rows, 1):
        res += d
        note = ("Kaliin pecahannya sama basis. **Bagian bulat** hasilnya = digit berikutnya." if k == 1 else
                "Lanjut cuma pakai **sisa pecahannya**, bagian bulatnya udah dipakai." if k == 2 else "")
        plan.append((k, [["pecahan", f"{float(f0):g}"], ["× basis", f"{float(p):g}"], ["digit", d]], res, note))
    ends = not f
    plan.append((len(rows), [], res + ("" if ends else "…"),
                 "Pecahannya udah **0** → berhenti. Digit dibaca dari **atas ke bawah**." if ends else
                 f"Pecahannya gak pernah 0, jadi berhenti setelah {digits} digit: hasilnya **pendekatan** (≈)."))
    return steps("\n".join(lines), plan, title), res, ends


FR1, R1, E1 = mult_steps("0.7875", 8, 5, "0.7875₁₀ = ?₈")
assert R1 == "0.62314" and not E1                          # the lecture's slide 14 example (it shows 0.623 after 3 digits)
FR2, R2, E2 = mult_steps("0.625", 2, 8, "0.625₁₀ = ?₂")
assert R2 == "0.101" and E2 and to_dec("0.101", 2) == Fraction(5, 8)

# 4-bit table, and the decimal codes (2421 checked by its weights, excess-3 = BCD + 3)
NIB = "| Biner | Oktal | Heksa | Desimal |\n|---|---|---|---|\n" + "\n".join(f"| {v:04b} | {v if v < 8 else '–'} | {DIGITS[v]} | {v} |" for v in range(16))
C2421 = ["0000", "0001", "0010", "0011", "0100", "1011", "1100", "1101", "1110", "1111"]
assert all(sum(w * int(x) for w, x in zip((2, 4, 2, 1), c)) == d for d, c in enumerate(C2421))
CODES = "| Digit | BCD (8421) | 2421 | Excess-3 |\n|---|---|---|---|\n" + "\n".join(f"| {d} | {d:04b} | {C2421[d]} | {d + 3:04b} |" for d in range(10))
for s, fb, want, tb in [("10011", 2, "19", 10), ("101.001", 2, "5.125", 10), ("123", 8, "83", 10), ("FF", 16, "255", 10), ("377", 8, "255", 10),
                        ("1101.01", 2, "13.25", 10), ("2F", 16, "47", 10), ("2F.C", 16, "47.75", 10), ("45", 10, "101101", 2),
                        ("1101101.101", 2, "155.5", 8), ("1101101.101", 2, "6D.A", 16), ("7.34", 8, "7.7", 16), ("6.25", 10, "110.01", 2),
                        ("5C.8", 16, "1011100.1", 2), ("47", 10, "101111", 2)]:
    check_conv(s, fb, want, tb)

SLIDES = [
    section("Sistem bilangan dan kode", "Bab 2. Rangkaian cuma ngerti 0 dan 1, jadi kita perlu cara nyambungin deretan bit sama angka biasa."),

    slide("Target bab ini",
        goals("Ngerti **notasi posisional**: basis, digit, bobot",
              "Ubah basis berapa pun → **desimal** (termasuk yang ada komanya)",
              "Ubah desimal → basis lain: **bagi berulang** (bulat) dan **kali berulang** (pecahan)",
              "Biner ↔ oktal ↔ heksa pakai **potong per grup**",
              "Ngerti kode desimal: **BCD**, 2421, excess-3")),

    section("Notasi posisional", "Sistem yang lu pelajarin di SD, cuma basisnya diganti."),

    slide("Basis, digit, bobot",
        md("""
        Angka = deretan digit. Tiap posisi punya **bobot** = basis (r) pangkat posisinya.

        **nilai = Σ digit × rⁱ**: di kiri titik pangkatnya 0, 1, 2, …; di kanan titik −1, −2, −3, …

        - Desimal: 5185.68₁₀ = 5·10³ + 1·10² + 8·10¹ + 5·10⁰ + 6·10⁻¹ + 8·10⁻²
        - Biner: 10011₂ = 16 + 2 + 1 = **19₁₀**; 101.001₂ = 4 + 1 + 0.125 = **5.125₁₀**
        """),
        cards(("MSB", "most significant bit: digit paling **kiri** (bobot paling gede)"),
              ("LSB", "least significant bit: digit paling **kanan**")),
        tutor("Deretan yang sama artinya beda di basis yang beda: **123₁₀ ≠ 123₈ = 83₁₀**. Makanya basisnya **selalu** ditulis kecil di bawah.")),

    slide("Bobot yang perlu dihafal",
        md("""
        | Basis | Bobot (dari kanan) |
        |---|---|
        | 2 | 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024 |
        | 8 | 1, 8, 64, 512, 4096 |
        | 16 | 1, 16, 256, 4096, 65536 |
        """),
        tutor("Hafalin ini. Semua konversi jadi jauh lebih cepet kalau lu gak perlu ngitung 2⁷ tiap kali.")),

    slide("Basis yang dipakai komputer",
        md("""
        | Nama | Basis | Digit | Contoh (semuanya = 255) |
        |---|---|---|---|
        | Biner | 2 | 0, 1 | 11111111₂ |
        | Oktal | 8 | 0–7 | 377₈ |
        | Desimal | 10 | 0–9 | 255₁₀ |
        | Heksa | 16 | 0–9, A=10, B=11, C=12, D=13, E=14, F=15 | FF₁₆ |
        """),
        tutor("Kenapa ada oktal dan heksa? Biner itu panjang dan susah dibaca. **1 digit oktal = tepat 3 bit**, **1 digit heksa = tepat 4 bit**, jadi ngubahnya cuma potong-potong grup."),
        trap("Digit selalu **lebih kecil dari basisnya**: oktal gak punya 8 dan 9, biner gak punya 2. Kalau lu liat 1982₈, soalnya salah atau basisnya beda.")),

    slide("Tabel 4 bit",
        md(NIB),
        tutor("Tabel ini kepake terus: tiap grup 4 bit langsung jadi satu digit heksa.")),

    section("Basis apa pun → desimal", "Kali tiap digit sama bobotnya, terus jumlahin."),

    slide("Contoh: 1101.01₂",
        to_dec_steps("1101.01", 2, "1101.01₂ = ?₁₀"),
        md("Heksa: ubah hurufnya dulu (A=10 … F=15): 2F₁₆ = 2·16 + 15·1 = **47**. Basis 3 atau 5 caranya sama persis."),
        trap("Digit di kanan titik pangkatnya **negatif** (−1, −2, …), bobotnya 1/r, 1/r², …")),

    slide("Jalan pintas Horner",
        md("""
        Buat bilangan bulat: mulai dari digit pertama, terus ulangi **\"kali basis, tambah digit berikutnya\"**.

        1101₂: 1 → 1·2 + 1 = 3 → 3·2 + 0 = 6 → 6·2 + 1 = **13**
        """),
        tutor("Gak perlu inget bobotnya sama sekali. Enak buat angka panjang.")),

    section("Desimal → basis lain", "Bagian bulat dan bagian pecahan dikerjain **terpisah**, terus disambung pakai titik."),

    slide("Bagian bulat: bagi berulang",
        division_steps(45, 2, "45₁₀ = ?₂"),
        md("Buat heksa, sisa 10–15 ditulis A–F. **Cek**: ubah balik, 101101₂ = 32 + 8 + 4 + 1 = 45. ✓"),
        trap("Sisa dibaca dari **bawah ke atas**. Kalau dibaca dari atas, hasilnya kebalik.")),

    slide("Bagian pecahan: kali berulang",
        FR2,
        md("Kaliin pecahannya, ambil **bagian bulatnya** jadi digit, lanjut pakai sisa pecahannya. Digit dibaca dari **atas ke bawah** (kebalikan dari bagian bulat)."),
        tutor("Ini kebalikan dari pembagian: di sini digit **pertama** yang paling deket sama titik.")),

    slide("Pecahan yang gak pernah habis",
        FR1,
        md("Contoh di slide dosen: 0.7875₁₀ ≈ **0.623₈** (dosen berhenti di 3 digit). Banyak pecahan gak pernah habis, misal 0.1₁₀ = 0.000110011…₂ (berulang)."),
        trap("Kesalahan umum: (1) ngaliin **seluruh** hasil lagi, bukan cuma pecahannya; (2) baca digitnya dari bawah; (3) gak nulis ≈ dan berapa digit yang dihitung.")),

    slide("Cek paham · pecahan",
        quiz("**6.25₁₀ = ?₂**", ["110.01", "110.1", "101.01", "110.001"], 0,
             "6 → 110. Pecahan: 0.25 × 2 = **0**.5, 0.5 × 2 = **1**.0 → .01. Jadi **110.01₂**.")),

    section("Jalan pintas: biner ↔ oktal ↔ heksa", "8 = 2³ dan 16 = 2⁴, jadi gak perlu ngitung apa-apa, cukup potong grup."),

    slide("Biner → oktal / heksa",
        group_steps("1101101.101", 4, 16, "1101101.101₂ = ?₁₆"),
        md("Ke oktal (grup 3): 001 101 101 . 101 → **155.5₈**."),
        trap("Grup dimulai **dari titik**: bagian bulat ke kiri (nol ditambah di **kiri**), bagian koma ke kanan (nol ditambah di **kanan**). Nol di ujung yang salah = nilainya berubah!")),

    slide("Oktal / heksa → biner",
        expand_steps("5C.8", 16, "5C.8₁₆ = ?₂"),
        md("**Oktal ↔ heksa**: lewat biner dulu. 7.34₈ = 111.011100₂ → potong 4: 0111 . 0111 0000 → **7.7₁₆**.")),

    slide("Coba sendiri",
        demo("base-convert"),
        tutor("Ketik angka, pilih basisnya, liat langkah-langkahnya. Coba angka dari PR atau dari soal lu sendiri.")),

    section("Kode desimal", "Bukan konversi basis: **tiap digit desimal** ditulis terpisah jadi 4 bit."),

    slide("BCD, 2421, excess-3",
        md(CODES),
        cards(("BCD (8421)", "biner 4 bit biasa dari tiap digit; 1010–1111 **gak dipakai** (invalid)"),
              ("2421", "bobot 2, 4, 2, 1. Digit 5–9 = kebalikan dari 4–0 (self-complementing). Misal 7 = 1101 = 2+4+1"),
              ("Excess-3", "BCD + 3 (0011). Misal 6 → 0110 + 0011 = **1001**"))),

    slide("BCD itu bukan konversi basis",
        md("""
        **47₁₀ dalam BCD** = 0100 0111 (4 → 0100, 7 → 0111): 8 bit.

        **47₁₀ dalam biner** = 101111₂: hasil yang **beda**.
        """),
        trap("BCD dikerjain **per digit**, jangan pakai bagi/kali berulang. Buat baca BCD: potong 4 bit dari kanan, ubah tiap grup. Ada grup 1010–1111? Berarti BCD-nya invalid.")),

    slide("Cek paham · BCD",
        quiz("**905₁₀ dalam BCD** = ?", ["1001 0000 0101", "1110001001", "1100 0011 1000", "1001 0101"], 0,
             "Per digit: 9 → 1001, 0 → 0000, 5 → 0101. 1110001001 itu biner biasa dari 905, bukan BCD.")),

    section("Jurus soal", "Ringkasan langkah buat tiap tipe soal konversi."),

    slide("Jurus: basis apa pun → desimal",
        flow("Nomorin posisinya: kiri titik 0, 1, 2, … (dari titik ke kiri), kanan titik −1, −2, …",
             "Ganti huruf: A=10, B=11, C=12, D=13, E=14, F=15",
             "Tulis tiap suku: digit × r^posisi (pakai tabel bobot)",
             "Jumlahin. Bagian bulat dan pecahan boleh dijumlah terpisah",
             "**Cek** ukurannya masuk akal: biner 7 bit pasti di bawah 128"),
        md("Contoh mini: 2F.C₁₆ = 2·16 + 15·1 + 12/16 = 32 + 15 + 0.75 = **47.75**")),

    slide("Jurus: desimal → biner / oktal / heksa",
        flow("Pisah di titik: bagian bulat N dan pecahan 0.f",
             "**Bulat**: bagi N terus sama r sampai hasil baginya 0, catat sisanya (10–15 jadi A–F)",
             "Baca sisanya dari **bawah ke atas**",
             "**Pecahan**: kali 0.f sama r, bagian bulatnya = digit, lanjut pakai pecahannya, sampai 0 atau digitnya cukup",
             "Baca digit pecahan dari **atas ke bawah**, taruh setelah titik. **Cek**: ubah balik ke desimal"),
        md("Contoh mini: 6.25₁₀: 6 → 110; 0.25×2 = 0.5 → 0; 0.5×2 = 1.0 → 1; jadi **110.01₂**")),

    slide("Jurus: biner ↔ oktal / heksa",
        flow("Pilih ukuran grup: **3** buat oktal, **4** buat heksa",
             "Bagian bulat: dari titik ke **kiri**, nol tambahan di **kiri**",
             "Bagian koma: dari titik ke **kanan**, nol tambahan di **kanan**",
             "Ganti tiap grup jadi digitnya (pakai tabel 4 bit)",
             "Arah sebaliknya: tiap digit jadi 3/4 bit (nol di dalam grup jangan dibuang), terus buang nol di ujung luar"),
        md("Contoh mini: 10100.1101₂ → 0001 0100 . 1101 → **14.D₁₆**")),

    slide("Cek paham · grup",
        quiz("**1011.1₂ = ?₈**", ["13.4", "13.1", "51.4", "B.8"], 0,
             "Bulat: 001 011 → 13. Koma: .1 → .100 (nol di **kanan**) → 4. Jadi **13.4₈**. 13.1 itu kalau nolnya ditaruh di kiri; B.8 itu heksa.")),
]
check_conv("1011.1", 2, "13.4", 8)
check_conv("6.25", 10, "110.01", 2)
check_conv("905", 10, "1110001001", 2)
