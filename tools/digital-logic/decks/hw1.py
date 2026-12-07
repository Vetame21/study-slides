"""PR 1 (Sep 4) · Number system conversions, as a tutor-style deck (Indonesian). Built by make_learn.py.
Every step list is computed here from the number itself, and every answer is checked with logic.py."""
from fractions import Fraction
from blocks import *  # noqa: F401,F403
from logic import to_dec, from_dec, dec_text, check_conv, DIGITS

CHAPTER = 1
TITLE = "Konversi sistem bilangan"
SUB = "PR 4 Sep: biner, oktal, desimal, heksa, plus basis 3"

SUBS = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
SUPS = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
def b(s, base): return s + str(base).translate(SUBS)          # "1101011₂"
def pw(base, k): return str(base) + str(k).translate(SUPS)    # "2⁶"


def to_dec_steps(s, base, title):
    """Positional sum, one digit per step: digit × base^position."""
    whole, _, frac = s.partition(".")
    terms = [(d, len(whole) - 1 - k) for k, d in enumerate(whole)] + [(d, -k) for k, d in enumerate(frac, 1)]
    lines, plan, total = [], [], Fraction(0)
    for d, k in terms:
        v = DIGITS.index(d) * Fraction(base) ** k
        lines.append(f"{d} × {pw(base, k)} = {dec_text(v)}")
    for row, (d, k) in enumerate(terms, 1):
        v = DIGITS.index(d) * Fraction(base) ** k
        total += v
        note = (f"Digit **{d}** ada di posisi **{k}**, jadi nilainya {d} × {pw(base, k)}." if row == 1 else
                "Digit 0 nyumbang 0, tapi posisinya tetep dihitung." if d == "0" else
                "Di kanan koma pangkatnya **negatif**: 2⁻¹ = 0.5, 2⁻² = 0.25, dst." if k == -1 else "")
        plan.append((row, [["digit", d], ["posisi", k], ["nilai", dec_text(v)]], f"jumlah = {dec_text(total)}", note))
    assert total == to_dec(s, base)
    plan.append((len(terms), [["jumlah", dec_text(total)]], f"{b(s, base)} = {b(dec_text(total), 10)}", "Jumlahin semua nilainya. Selesai."))
    return steps("\n".join(lines), plan, title)


def division_steps(n, base, title):
    """Decimal integer -> base: divide again and again, read the remainders from the bottom up."""
    lines, rows, x = [], [], n
    while x:
        q, r = divmod(x, base)
        lines.append(f"{x} ÷ {base} = {q}  sisa {DIGITS[r]}")
        rows.append((x, q, DIGITS[r])); x = q
    plan, rem = [], ""
    for k, (x, q, r) in enumerate(rows, 1):
        rem = r + rem
        note = ("Bagi terus sama basisnya. **Sisanya** itu digit paling kanan." if k == 1 else
                "Hasil baginya 0 → berhenti. Sisa terakhir ini digit paling **kiri**." if q == 0 else "")
        plan.append((k, [["dibagi", x], ["hasil", q], ["sisa", r]], f"digit (dibaca dari bawah): {rem}", note))
    assert rem == from_dec(n, base)
    plan.append((len(rows), [["hasil", rem]], f"{b(str(n), 10)} = {b(rem, base)}", "Sisa dibaca dari **bawah ke atas**."))
    return steps("\n".join(lines), plan, title)


def group_steps(s, size, base, title):
    """Binary -> octal (size 3) or hex (size 4): pad, cut into groups from the point, one digit per group."""
    whole, _, frac = s.partition(".")
    pw_ = whole.zfill(-(-len(whole) // size) * size)
    pf = frac.ljust(-(-len(frac) // size) * size, "0") if frac else ""
    groups = [pw_[k:k + size] for k in range(0, len(pw_), size)]
    fgroups = [pf[k:k + size] for k in range(0, len(pf), size)]
    lines = [f"{g} → {DIGITS[int(g, 2)]}" for g in groups] + ([". (titik)"] if fgroups else []) + [f"{g} → {DIGITS[int(g, 2)]}" for g in fgroups]
    plan, res = [], ""
    pad_l, pad_r = len(pw_) - len(whole), len(pf) - len(frac)
    for k, g in enumerate(groups, 1):
        res += DIGITS[int(g, 2)]
        note = (f"Potong per **{size} bit mulai dari titik ke kiri**." + (f" Kurang {pad_l} bit di paling kiri → tambah **0 di kiri**." if pad_l else "")) if k == 1 else ""
        plan.append((k, [["grup", g], ["digit", DIGITS[int(g, 2)]]], res, note))
    if fgroups:
        res += "."
        plan.append((len(groups) + 1, [], res, f"Bagian koma dipotong **dari titik ke kanan**."))
        for k, g in enumerate(fgroups, 1):
            res += DIGITS[int(g, 2)]
            note = (f"Grup terakhir kurang {pad_r} bit → tambah **0 di kanan** (bukan di kiri!)." if k == len(fgroups) and pad_r else "")
            plan.append((len(groups) + 1 + k, [["grup", g], ["digit", DIGITS[int(g, 2)]]], res, note))
    check_conv(s, 2, res, base)
    plan.append((len(lines), [["hasil", res]], f"{b(s, 2)} = {b(res, base)}", "Selesai, gak perlu lewat desimal."))
    return steps("\n".join(lines), plan, title)


def expand_steps(s, base, title):
    """Octal/hex -> binary: each digit becomes 3 or 4 bits."""
    size = 3 if base == 8 else 4
    whole, _, frac = s.partition(".")
    lines = [f"{d} → {DIGITS.index(d):0{size}b}" for d in whole] + ([". (titik)"] if frac else []) + [f"{d} → {DIGITS.index(d):0{size}b}" for d in frac]
    plan, res = [], ""
    for k, d in enumerate(whole, 1):
        res += f"{DIGITS.index(d):0{size}b}"
        note = (f"Tiap digit jadi **tepat {size} bit**, nol di depannya jangan dibuang." if k == 1 else
                f"Digit 0 tetep jadi **{'0' * size}**." if d == "0" else "")
        plan.append((k, [["digit", d], ["bit", f"{DIGITS.index(d):0{size}b}"]], res, note))
    if frac:
        res += "."
        plan.append((len(whole) + 1, [], res, ""))
        for k, d in enumerate(frac, 1):
            res += f"{DIGITS.index(d):0{size}b}"
            plan.append((len(whole) + 1 + k, [["digit", d], ["bit", f"{DIGITS.index(d):0{size}b}"]], res, ""))
    tidy = res.lstrip("0") or "0"
    if "." in tidy: tidy = tidy.rstrip("0").rstrip(".")
    if tidy.startswith("."): tidy = "0" + tidy
    check_conv(s, base, tidy, 2)
    plan.append((len(lines), [["hasil", tidy]], f"{b(s, base)} = {b(tidy, 2)}",
                 "Terakhir: nol di **paling kiri** (dan di paling kanan setelah koma) boleh dibuang."))
    return steps("\n".join(lines), plan, title)


# the homework's answers, all checked
ANS1 = [("1101011", 2, "6B", 16), ("174003", 8, "1111100000000011", 2), ("10100.1101", 2, "14.D", 16),
        ("F3A5", 16, "1111001110100101", 2), ("101111.0111", 2, "57.34", 8), ("15C.38", 16, "101011100.00111", 2)]
ANS2 = [("1101011", 2, "107"), ("174003", 8, "63491"), ("10100.1101", 2, "20.8125"),
        ("F3A5", 16, "62373"), ("12010", 3, "138"), ("15C.38", 16, "348.21875")]
for s, fb, want, tb in ANS1: check_conv(s, fb, want, tb)
for s, fb, want in ANS2: check_conv(s, fb, want, 10)

SLIDES = [
    section("Konversi sistem bilangan", "PR 4 Sep. Semua soal di sini cuma **dua jurus**: *kali posisi* buat ke desimal, *potong per grup* buat biner ↔ oktal/heksa."),

    slide("Soal PR-nya",
        md("""
        **1.** Konversi: (a) 1101011₂ = ?₁₆ (b) 174003₈ = ?₂ (c) 10100.1101₂ = ?₁₆ (d) F3A5₁₆ = ?₂ (e) 101111.0111₂ = ?₈ (f) 15C.38₁₆ = ?₂

        **2.** Ubah ke desimal: (a) 1101011₂ (b) 174003₈ (c) 10100.1101₂ (d) F3A5₁₆ (e) 12010₃ (f) 15C.38₁₆
        """),
        tutor("""
        Guru bilang belajar dari PR. Jadi kita gak ngapalin jawabannya, tapi **jurusnya**: abis deck ini lu bisa ngerjain soal yang sama dengan **angka lain**.
        """)),

    slide("Target PR ini",
        goals("Ubah bilangan **basis berapa pun** ke desimal (termasuk yang ada komanya)",
              "Ubah **biner ↔ oktal** (grup 3 bit) dan **biner ↔ heksa** (grup 4 bit) tanpa lewat desimal",
              "Ubah **desimal → biner** dengan bagi 2 berulang",
              "Hindarin jebakan: **nambah 0 di sisi yang salah**, buang nol di tengah, digit di luar basis")),

    section("Jurus 1: ke desimal", "Tiap digit dikali **basis pangkat posisinya**, terus dijumlah."),

    slide("Nilai posisi",
        md("""
        Di desimal, 345 = 3×10² + 4×10¹ + 5×10⁰. Basis lain **sama persis**, cuma 10-nya diganti basisnya.

        | Basis | Digit yang boleh | Contoh |
        |---|---|---|
        | 2 (biner) | 0 1 | 1101₂ |
        | 3 | 0 1 2 | 12010₃ |
        | 8 (oktal) | 0–7 | 174003₈ |
        | 10 (desimal) | 0–9 | 107₁₀ |
        | 16 (heksa) | 0–9, A=10 B=11 C=12 D=13 E=14 F=15 | F3A5₁₆ |
        """),
        tutor("""
        Posisi dihitung dari **koma ke kiri mulai 0**: posisi 0, 1, 2, … Di kanan koma: −1, −2, −3, …
        """)),

    slide("Biner → desimal (PR 2a)",
        to_dec_steps("1101011", 2, "1101011₂ → desimal"),
        tutor("Biar cepet: hafalin pangkat 2 → **1 2 4 8 16 32 64 128 256**. Tinggal jumlahin yang digitnya 1: 64+32+8+2+1 = **107**.")),

    slide("Ada komanya (PR 2c)",
        to_dec_steps("10100.1101", 2, "10100.1101₂ → desimal"),
        md("Di kanan koma: **0.5  0.25  0.125  0.0625** (dibagi 2 terus)."),
        trap("Di kanan koma pangkatnya mulai dari **−1**, bukan 0. Kalau mulai dari 0, semua nilainya kegedean 2×.")),

    slide("Oktal & heksa → desimal (PR 2b, 2d)",
        to_dec_steps("F3A5", 16, "F3A5₁₆ → desimal"),
        md(f"""
        Yang oktal sama aja, basisnya 8: 174003₈ = 1×8⁵ + 7×8⁴ + 4×8³ + 0 + 0 + 3 = 32768 + 28672 + 2048 + 3 = **63491**.
        """),
        trap("Huruf heksa diganti **nilainya** dulu: F = 15, A = 10. Jangan dihitung kayak digit 1 atau dilewatin.")),

    slide("Heksa pakai koma (PR 2f)",
        to_dec_steps("15C.38", 16, "15C.38₁₆ → desimal"),
        tutor("16⁻¹ = 1/16 = 0.0625 dan 16⁻² = 1/256. Jadi .38₁₆ = 3/16 + 8/256 = 0.1875 + 0.03125 = **0.21875**.")),

    slide("Basis 3 (PR 2e)",
        to_dec_steps("12010", 3, "12010₃ → desimal"),
        trap("Basis 3 cuma punya digit **0, 1, 2**. Kalau di soal ujian ada angka 3 di bilangan basis 3, itu pasti salah ketik atau jebakan.")),

    section("Jurus 2: potong per grup", "Biner ↔ oktal pakai grup **3 bit**, biner ↔ heksa pakai grup **4 bit**. Gak usah lewat desimal."),

    slide("Kenapa bisa dipotong?",
        md("""
        8 = 2³ dan 16 = 2⁴. Jadi **satu digit oktal = pas 3 bit**, **satu digit heksa = pas 4 bit**.

        | Oktal | Biner | | Heksa | Biner | | Heksa | Biner |
        |---|---|---|---|---|---|---|---|
        | 0 | 000 | | 0 | 0000 | | 8 | 1000 |
        | 1 | 001 | | 1 | 0001 | | 9 | 1001 |
        | 2 | 010 | | 2 | 0010 | | A | 1010 |
        | 3 | 011 | | 3 | 0011 | | B | 1011 |
        | 4 | 100 | | 4 | 0100 | | C | 1100 |
        | 5 | 101 | | 5 | 0101 | | D | 1101 |
        | 6 | 110 | | 6 | 0110 | | E | 1110 |
        | 7 | 111 | | 7 | 0111 | | F | 1111 |
        """),
        tutor("Tabel ini gak usah dihafal: tiap baris itu cuma angkanya ditulis dalam biner. **8 4 2 1** → C = 12 = 8+4 = 1100.")),

    slide("Biner → heksa (PR 1a)",
        group_steps("1101011", 4, 16, "1101011₂ → heksa"),
        trap("Potongnya **dari kanan** (dari titik). Kalau dipotong dari kiri: 1101 011 → D3, **salah**. Yang bener 0110 1011 → **6B**.")),

    slide("Biner → heksa pakai koma (PR 1c)",
        group_steps("10100.1101", 4, 16, "10100.1101₂ → heksa")),

    slide("Biner → oktal pakai koma (PR 1e)",
        group_steps("101111.0111", 3, 8, "101111.0111₂ → oktal"),
        trap("""
        Bagian koma: **.011 1** → grup terakhir ditambah nol di **kanan** jadi **100** = 4. Hasilnya **57.34₈**.
        Kalau nolnya ditaruh di kiri (001 = 1) jadi 57.31₈, **salah**: 0 di kanan koma gak ngubah nilai, 0 di kiri ngubah.
        """)),

    slide("Oktal → biner (PR 1b)",
        expand_steps("174003", 8, "174003₈ → biner"),
        trap("Digit **0 di tengah tetep jadi 000**. Kalau 0-nya dibuang, bilangannya geser dan nilainya beda total.")),

    slide("Heksa → biner (PR 1d, 1f)",
        expand_steps("15C.38", 16, "15C.38₁₆ → biner"),
        md("PR 1d sama caranya: F3A5₁₆ → 1111 0011 1010 0101 = **1111001110100101₂**.")),

    section("Bonus: desimal → biner", "Gak ada di PR, tapi ini kebalikannya Jurus 1 dan sering muncul."),

    slide("Bagi 2 berulang",
        division_steps(107, 2, "107₁₀ → biner"),
        tutor("Cek balik: hasilnya **1101011₂**, persis bilangan di PR 2a yang nilainya 107. Jadi dua jurus ini saling kebalikan."),
        md("Mau ke oktal atau heksa? Bagi **8** atau **16** dengan cara yang sama: 107 ÷ 16 = 6 sisa 11 (B) → **6B₁₆**.")),

    slide("Ringkasan",
        cards(("→ desimal", "digit × basis^posisi, jumlahin. Kanan koma: pangkat −1, −2, …"),
              ("biner → oktal / heksa", "potong 3 / 4 bit **dari titik**. Kurang? nol di **kiri** (bulat) atau **kanan** (koma)"),
              ("oktal / heksa → biner", "tiap digit jadi tepat 3 / 4 bit, nol di tengah gak boleh hilang"),
              ("desimal → basis b", "bagi b terus, sisa dibaca dari **bawah ke atas**")),
        md("""
        | Soal PR | Jawaban |
        |---|---|
        | 1101011₂ | 6B₁₆ = 107₁₀ |
        | 174003₈ | 1111100000000011₂ = 63491₁₀ |
        | 10100.1101₂ | 14.D₁₆ = 20.8125₁₀ |
        | F3A5₁₆ | 1111001110100101₂ = 62373₁₀ |
        | 101111.0111₂ | 57.34₈ |
        | 12010₃ | 138₁₀ |
        | 15C.38₁₆ | 101011100.00111₂ = 348.21875₁₀ |
        """)),

    section("Latihan: angkanya diganti", "Soal kayak PR, angkanya beda. Kerjain di kertas dulu, baru pilih."),
]

# Variant quizzes: the right option and the traps are computed, so they can't be wrong.
def conv_quiz(q, s, fb, tb, wrong, why):
    right = from_dec(to_dec(s, fb), tb)
    assert right not in wrong, (s, right, wrong)
    opts = [right] + wrong
    order = sorted(range(len(opts)), key=lambda k: opts[k][::-1])  # stable shuffle, same every build
    return quiz(q, [opts[k] for k in order], order.index(0), why)

SLIDES += [
    slide("Latihan 1 · biner → heksa",
        conv_quiz("**1011101₂ = ?₁₆**", "1011101", 2, 16, ["B5", "5C", "BA"],
                  "Potong dari kanan: **0101 1101** → 5 D → **5D**. B5 itu kalau dipotong dari kiri (1011 101 → B 5)."),
        tutor("Jangan liat jawabannya dulu. Tulis grupnya di kertas: dari mana lu mulai motong?")),

    slide("Latihan 2 · oktal → biner",
        conv_quiz("**3047₈ = ?₂**", "3047", 8, 2, ["1100100111", "11100111", "110001000111"],
                  "Tiap digit 3 bit: 3→011, 0→**000**, 4→100, 7→111 → 011000100111 → buang nol depan: **11000100111**. Yang 11100111 itu kalau 0-nya dibuang.")),

    slide("Latihan 3 · biner pakai koma → oktal",
        conv_quiz("**11010.11₂ = ?₈**", "11010.11", 2, 8, ["32.3", "62.6", "32.03"],
                  "Bulat: 011 010 → 3 2. Koma: .11 → **110** (nol di kanan) → 6. Jadi **32.6₈**. 32.3 itu kalau nolnya ditaruh di kiri (011).")),

    slide("Latihan 4 · ke desimal",
        conv_quiz("**2C.4₁₆ = ?₁₀**", "2C.4", 16, 10, ["44.4", "32.25", "28.4"],
                  "2×16 + 12 = 44. Koma: 4 × 16⁻¹ = 4/16 = **0.25**. Jadi **44.25**. 44.4 itu kalau .4 dikira 0.4 desimal.")),

    slide("Latihan 5 · basis 3",
        conv_quiz("**2102₃ = ?₁₀**", "2102", 3, 10, ["59", "68", "2102"],
                  "2×27 + 1×9 + 0×3 + 2×1 = 54 + 9 + 0 + 2 = **65**.")),
]

# Extra hex practice: worked examples computed by the step functions, every answer by conv_quiz.
SLIDES += [
    section("Khusus heksa", "Heksa paling sering keluar. Tiga contoh lengkap, terus 8 soal dari gampang ke susah."),

    slide("Contoh 1 · heksa → desimal",
        to_dec_steps("2AF.8", 16, "2AF.8₁₆ → desimal"),
        tutor("Pangkat 16 yang perlu diinget: **1, 16, 256, 4096**. Di kanan koma: 16⁻¹ = **1/16 = 0.0625**. Jadi .8₁₆ = 8/16 = **0.5**.")),

    slide("Contoh 2 · heksa → biner",
        expand_steps("2AF.8", 16, "2AF.8₁₆ → biner"),
        trap("Tiap digit heksa **wajib 4 bit**. 2 itu **0010**, bukan 10. Kalau ditulis 10, semua bit di belakangnya geser.")),

    slide("Contoh 3 · desimal → heksa",
        division_steps(687, 16, "687₁₀ → heksa"),
        md("Sisa 10–15 ditulis pakai **huruf**: sisa 15 → **F**, sisa 10 → **A**. Cek balik: 2AF₁₆ = 512 + 160 + 15 = **687**. ✓"),
        trap("Sisa dibaca dari **bawah ke atas**. Dibaca dari atas jadinya FA2, salah.")),

    slide("Oktal ↔ heksa: lewat biner",
        flow("Ubah tiap digit ke biner: oktal → **3 bit**, heksa → **4 bit**",
             "Gabungin jadi satu deret biner",
             "Potong ulang **dari titik**: ke heksa per **4 bit**, ke oktal per **3 bit**. Kurang? tambah 0 di kiri"),
        md("Contoh: 725₈ → 111 010 101 → **1 1101 0101** → 0001 1101 0101 → **1D5₁₆**."),
        tutor("Jangan lewat desimal, kelamaan. Biner itu \"bahasa tengah\" antara oktal sama heksa.")),
]

SLIDES += [
    slide("Soal heksa 1 · ke desimal",
        conv_quiz("**7E₁₆ = ?₁₀**", "7E", 16, 10, ["113", "231", "714"],
                  "7 × 16 + E × 1 = 112 + **14** = **126**. 113 itu kalau E dihitung 1, 231 itu kalau posisinya kebalik, 714 itu kalau angkanya cuma ditempel.")),

    slide("Soal heksa 2 · ke desimal pakai koma",
        conv_quiz("**1A.C₁₆ = ?₁₀**", "1A.C", 16, 10, ["26.12", "17.75", "26.6"],
                  "1 × 16 + 10 = 26. Koma: C × 16⁻¹ = 12/16 = **0.75**. Jadi **26.75**. 26.12 itu kalau C dikira desimal .12.")),

    slide("Soal heksa 3 · desimal → heksa",
        conv_quiz("**250₁₀ = ?₁₆**", "250", 10, 16, ["AF", "1510", "9A"],
                  "250 ÷ 16 = 15 sisa **10 (A)**. 15 ÷ 16 = 0 sisa **15 (F)**. Dibaca dari bawah: **FA**. AF itu kalau dibaca dari atas, 1510 itu kalau 15 dan 10 gak diubah jadi huruf.")),

    slide("Soal heksa 4 · desimal → heksa",
        conv_quiz("**1000₁₀ = ?₁₆**", "1000", 10, 16, ["8E3", "3148", "3E80"],
                  "1000 ÷ 16 = 62 sisa **8**. 62 ÷ 16 = 3 sisa **14 (E)**. 3 ÷ 16 = 0 sisa **3**. Dari bawah: **3E8**. Cek: 3 × 256 + 14 × 16 + 8 = 768 + 224 + 8 = 1000. ✓")),

    slide("Soal heksa 5 · heksa → biner",
        conv_quiz("**9C3₁₆ = ?₂**", "9C3", 16, 2, ["1001110011", "10011100011", "11000011"],
                  "9 → 1001, C → 1100, 3 → **0011** → **100111000011**. 1001110011 itu kalau 3 ditulis 11 aja (nol depannya dibuang).")),

    slide("Soal heksa 6 · biner pakai koma → heksa",
        conv_quiz("**1011011.101₂ = ?₁₆**", "1011011.101", 2, 16, ["B3.A", "5B.5", "5B.101"],
                  "Bulat, potong dari titik ke kiri: 0101 1011 → **5B**. Koma: .101 → **1010** (nol di kanan) → **A**. Jadi **5B.A**. B3 itu kalau dipotong dari kiri, .5 itu kalau nolnya di kiri (0101).")),

    slide("Soal heksa 7 · oktal → heksa",
        conv_quiz("**725₈ = ?₁₆**", "725", 8, 16, ["725", "EA1", "469"],
                  "111 010 101 → potong 4 dari kanan: 1 1101 0101 → **1D5**. 469 itu nilai desimalnya (bukan heksa), EA1 itu kalau dipotong dari kiri.")),

    slide("Soal heksa 8 · heksa → oktal",
        conv_quiz("**3F2₁₆ = ?₈**", "3F2", 16, 8, ["7710", "1010", "3762"],
                  "0011 1111 0010 → 1111110010 → potong 3 dari kanan: 1 111 110 010 → **1762**. 1010 itu nilai desimalnya, 7710 itu kalau dipotong dari kiri.")),
]
