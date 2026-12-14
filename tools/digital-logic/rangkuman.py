"""The "⚡ Rangkuman kilat" deck (chapter 0 of the Digital Logic lectures) and its PDF, written once for both languages.

Part 1: one slide per exam topic (rule, example, trap, quick check), aimed at the theory the homework doesn't test.
Part 2: the 8 homeworks with the lecturer's exact questions (as in Latihan PR) and the answers worked the way
Raphael writes them (mux pair tables, decoder NAND, Q0Q1 tables, 74x163 timeline).
Every number, minterm list, K-map, mux wiring, state table and counter loop below is checked when the deck loads.
Used by lectures/ch0.py, lectures/en/ch0.py and make_rangkuman_pdf.py.
"""
from blocks import slide, section, md, tutor, trap, cards, quiz, figure, code, goals
from logic import ones, minimal_sums, mux_ones, counter163, to_dec, from_dec

V4 = list("ABCD")

# ---------- checks: Part 1 examples ----------
assert format(0b1011, "b") == "1011" and from_dec(to_dec("1011.1", 2), 8) == "13.4"
assert from_dec(to_dec("101111.0111", 2), 8) == "57.34"
BCD = lambda n: " ".join(format(int(d), "04b") for d in str(n))
assert BCD(93) == "1001 0011" and BCD(25) == "0010 0101" and BCD(47) == "0100 0111"
XS3 = lambda d: format(d + 3, "04b")
assert XS3(6) == "1001" and XS3(4) == "0111" and XS3(0) == "0011"
assert sorted(set(range(8)) - {0, 2, 5, 7}) == [1, 3, 4, 6]


def shr(bits, new): return new + bits[:-1]          # shift right: new bit in front, last bit drops out
assert shr("1011", "0") == "0101" and shr("0101", "1") == "1010" and shr("0011", "1") == "1001"

# ---------- checks: homework answers ----------
HW1_1 = [("1101011", 2, "6B", 16), ("174003", 8, "1111100000000011", 2), ("10100.1101", 2, "14.D", 16),
         ("F3A5", 16, "1111001110100101", 2), ("101111.0111", 2, "57.34", 8), ("15C.38", 16, "101011100.00111", 2)]
for s, b, want, wb in HW1_1: assert from_dec(to_dec(s, b), wb) == want, (s, want)
HW1_2 = [("1101011", 2, "107"), ("174003", 8, "63491"), ("10100.1101", 2, "20.8125"), ("F3A5", 16, "62373"),
         ("12010", 3, "138"), ("15C.38", 16, "348.21875")]
for s, b, want in HW1_2: assert to_dec(s, b) == float(want), (s, want)

assert ones("BC + D + D'(B' + C')(AD + B)", V4) == ones("B + D", V4)
assert ones("AB + A'C + (B' + C')D", list("ABCD")) == ones("AB + A'C + D", list("ABCD"))
assert ones("A + ABC + AB'C' + CB + C'B'", list("ABC")) == ones("A + BC + B'C'", list("ABC"))
assert ones("(AB + A'B' + A'B + AB')'", list("AB")) == set()
assert ones("A'B'C + A'BC' + AB'C' + ABC'", list("ABC")) == {1, 2, 4, 6}

K3 = [(list("xyz"), {1, 3, 5, 6, 7}, set(), ["z", "xy"]),
      (list("wxyz"), {1, 4, 5, 6, 7, 9, 14, 15}, set(), ["w'x", "xy", "x'y'z"]),
      (list("wxyz"), {0, 1, 2, 8, 11}, {3, 9, 15}, ["x'y'", "w'x'", "x'z"]),
      (V4, {1, 5, 12, 13, 14, 15}, {7, 9}, ["AB", "C'D"])]
for names, on, dc, want in K3:
    assert any(sorted(s) == sorted(want) for s in minimal_sums(names, on, dc)), (want, minimal_sums(names, on, dc))

CHAINS = [  # every line of the HW2 proofs and the HW5 F3 simplification, as printed on the slides
    ["BC + D + D'(B' + C')(AD + B)", "BC + D + (B' + C')BD'", "BC + D + BC'D'", "B(C + C'D') + D", "B(C + D') + D", "BC + BD' + D", "BC + B + D", "B + D"],
    ["AB + A'C + (B' + C')D", "AB + A'C + BC + B'D + CD + C'D", "AB + A'C + BC + B'D + D", "AB + A'C + BC + D", "AB + A'C + D"],
    ["(A + B + CD)(A' + B + C' + D) + A'B'C'", "AB + AC' + AD + A'B + B + BC' + BD + A'CD + BCD + CD + A'B'C'",
     "B + AC' + AD + CD + A'B'C'", "B + C'(A + A'B') + AD + CD", "B + AC' + B'C' + AD + CD", "B + C' + D + AD", "B + C' + D"]]
for chain in CHAINS: assert all(ones(x, V4) == ones(chain[0], V4) for x in chain), chain
F1 = ones("A'BCD + AC'D' + B'CD", V4)
assert F1 == {3, 7, 8, 11, 12} and F1 == ones("A'CD + AC'D' + B'CD", V4)
assert ones("A'B + AB' + C'D + CD'", V4) == set(range(16)) - {0, 3, 12, 15}
assert ones("(A + B + CD)(A' + B + C' + D) + A'B'C'", V4) == ones("B + C' + D", V4)
assert ones("C'D' + BC' + ABD'", V4) == ones("C'D' + BC'D + ABD'", V4) == {0, 4, 5, 8, 12, 13, 14}

HW6 = {0, 4, 5, 8, 12, 13, 14}
MUX_ABC = ["D'", "0", "1", "0", "D'", "0", "1", "D'"]
MUX_BCD = ["1", "0", "0", "0", "1", "1", "A", "0"]
assert mux_ones("ABC", MUX_ABC, V4) == HW6 and mux_ones("BCD", MUX_BCD, V4) == HW6


def pair_rows(sel):
    """Rows of the mux table: input, the two minterms it covers, F at each, and what to wire."""
    rest = [v for v in V4 if v not in sel][0]
    rows = []
    for i in range(8):
        ms = []
        for r in (0, 1):
            bits = {s: i >> (2 - k) & 1 for k, s in enumerate(sel)} | {rest: r}
            ms.append(sum(bits[v] << (3 - k) for k, v in enumerate(V4)))
        f = [int(m in HW6) for m in ms]
        rows.append((i, ms, f, {(0, 0): "0", (1, 1): "1", (0, 1): rest, (1, 0): rest + "'"}[tuple(f)]))
    return rows
assert [r[3] for r in pair_rows("ABC")] == MUX_ABC and [r[3] for r in pair_rows("BCD")] == MUX_BCD

NAME = {(0, 0): "A", (0, 1): "B", (1, 0): "C", (1, 1): "D"}
COLS = [(0, 0), (0, 1), (1, 1), (1, 0)]
NEXT = {(q0, q1): [(x & y, 1 - x) for x, y in COLS] for q0 in (0, 1) for q1 in (0, 1)}
ZOUT = {(q0, q1): [(x & y & q0) | q1 for x, y in COLS] for q0 in (0, 1) for q1 in (0, 1)}
assert all(v == [(0, 1), (0, 1), (1, 0), (0, 0)] for v in NEXT.values())
assert [ZOUT[k] for k in [(0, 0), (0, 1), (1, 0), (1, 1)]] == [[0, 0, 0, 0], [1, 1, 1, 1], [0, 0, 1, 0], [1, 1, 1, 1]]
HW7_TRANS = "| Q0Q1 \\ XY | 00 | 01 | 11 | 10 |\n|---|---|---|---|---|\n" + "\n".join(
    f"| {q0}{q1} | " + " | ".join(f"{a}{b} {z}" for (a, b), z in zip(NEXT[(q0, q1)], ZOUT[(q0, q1)])) + " |"
    for q0, q1 in [(0, 0), (0, 1), (1, 0), (1, 1)])
HW7_STATE = "| State \\ XY | 00 | 01 | 11 | 10 |\n|---|---|---|---|---|\n" + "\n".join(
    f"| {NAME[(q0, q1)]} ({q0}{q1}) | " + " | ".join(f"{NAME[n]} {z}" for n, z in zip(NEXT[(q0, q1)], ZOUT[(q0, q1)])) + " |"
    for q0, q1 in [(0, 0), (0, 1), (1, 0), (1, 1)])
assert all(n != (1, 1) for v in NEXT.values() for n in v)   # D is never entered


def pins163(q): return {"CLR_L": 1, "LD_L": 0 if q == 15 else 1, "ENP": 1, "ENT": 1, "D": 0b0111}   # LD_L = RCO'
for s in range(16): assert set(counter163(pins163, s, 40)[20:]) == set(range(7, 16))
assert counter163(pins163, 7, 9) == [7, 8, 9, 10, 11, 12, 13, 14, 15, 7]
assert set(counter163(lambda q: {"CLR_L": 0 if q == 5 else 1, "LD_L": 1, "ENP": 1, "ENT": 1, "D": 0}, 0, 30)) == set(range(6))


def deck(lang):
    L = (lambda en, id_: en) if lang == "en" else (lambda en, id_: id_)
    S = []

    # ================= Part 1: theory =================
    S.append(section(L("⚡ Exam cram sheet", "⚡ Rangkuman kilat"),
                     L("Part 1: every exam topic on one screen each (rule, example, trap). Part 2: the 8 homeworks, exact questions, answers step by step.",
                       "Bagian 1: tiap topik ujian satu layar (aturan, contoh, jebakan). Bagian 2: 8 HW, soal persis dosen, jawaban step by step.")))
    S.append(slide(L("How to use this", "Cara pakainya"),
        goals(L("Night before: read Part 1 once, do every quick check without looking", "Malam sebelum ujian: baca Bagian 1 sekali, kerjain tiap cek tanpa ngintip"),
              L("Then cover the answers in Part 2 and redo one part of each homework", "Terus tutup jawaban di Bagian 2, kerjain ulang satu soal tiap HW"),
              L("Morning of the exam: only the ⚠️ traps, nothing new", "Pagi ujian: baca ⚠️ jebakannya aja, jangan belajar yang baru")),
        md(L("PDF version (English, printable): **digital-logic/homework/rangkuman-kilat.pdf** (Homework solutions on the site).",
             "Versi PDF (bahasa Inggris, bisa di-print): **digital-logic/homework/rangkuman-kilat.pdf** (di Homework solutions).")),
        tutor(L("The lecturer: knowing all the homework is enough to pass, not for 100. The extra points are class theory, which is what Part 1 covers.",
                "Kata dosen: paham semua HW cukup buat lulus, bukan buat 100. Poin tambahannya dari teori di kelas, itu isi Bagian 1."))))

    S.append(section(L("Part 1 · Theory", "Bagian 1 · Teori"), L("Ch 1, 2, 4, 5, 6, 7, 8 in exam order", "Bab 1, 2, 4, 5, 6, 7, 8")))

    S.append(slide(L("Gates (Ch 1)", "Gerbang (Bab 1)"),
        md("""
        | A | B | AND | OR | NAND | NOR | XOR | XNOR |
        |---|---|---|---|---|---|---|---|
        | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 |
        | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 0 |
        | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 0 |
        | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 1 |
        """),
        md(L("Remember only 4: **AND** has one 1 (at 11), **OR** has one 0 (at 00), **XOR** = 1 when inputs **differ**. An **N** in front = **flip the whole column**.",
             "Cukup inget 4: **AND** cuma satu 1 (di 11), **OR** cuma satu 0 (di 00), **XOR** = 1 kalau input **beda**. Ada **N** di depan = **balik satu kolom**.")),
        trap(L("**NOR** is 1 only at 00; **XNOR** is 1 at 00 **and** 11 (inputs equal).", "**NOR** cuma 1 di 00; **XNOR** 1 di 00 **dan** 11 (input sama).")),
        quiz(L("Which gate outputs 0 **only** when A = B = 1?", "Gerbang mana yang outputnya 0 **cuma** pas A = B = 1?"),
             ["XOR", "NAND", "NOR", "XNOR"], 1,
             L("AND is 1 only at 11; flipped → 0 only at 11 = **NAND**.", "AND cuma 1 di 11; dibalik → 0 cuma di 11 = **NAND**."))))

    S.append(slide(L("Circuit types and notation (Ch 1)", "Jenis rangkaian dan notasi (Bab 1)"),
        cards((L("Combinational", "Kombinasional"), L("Same input → **same output**, always. No memory.", "Input sama → output **selalu sama**. Gak punya memori.")),
              (L("Sequential", "Sekuensial"), L("Output also depends on **previous inputs (state)**. Has memory: flip-flops.", "Output juga tergantung **input sebelumnya (state)**. Punya memori: flip-flop."))),
        md(L("""
        | Notation | Meaning |
        |---|---|
        | A' | NOT A |
        | A + B | A OR B (so **1 + 1 = 1**) |
        | name**_L** | **active-low**: does its job when it is **0** |
        | bubble ○ on a pin | inverted / active-low |
        """, """
        | Notasi | Artinya |
        |---|---|
        | A' | NOT A |
        | A + B | A OR B (jadi **1 + 1 = 1**) |
        | nama**_L** | **active-low**: kerja pas nilainya **0** |
        | bulatan ○ di pin | dibalik / active-low |
        """)),
        trap(L("CLR_L = **0** clears; CLR_L = 1 does nothing. LD_L = **1** means **no load**, the counter just counts up.",
               "CLR_L = **0** baru nge-clear; CLR_L = 1 gak ngapa-ngapain. LD_L = **1** artinya **gak load**, counter naik biasa.")),
        quiz(L("On a 74x163, LD_L = 1 and CLR_L = 1. What happens at the clock edge?", "Di 74x163, LD_L = 1 dan CLR_L = 1. Apa yang terjadi pas clock naik?"),
             [L("loads DCBA", "load DCBA"), L("counts up by 1", "naik 1"), L("clears to 0000", "clear ke 0000")], 1,
             L("Both _L pins are 1 = inactive, so it just counts (ENP = ENT = 1).", "Dua pin _L-nya 1 = gak aktif, jadi cuma ngitung (ENP = ENT = 1)."))))

    S.append(slide(L("Number conversions (Ch 2)", "Konversi bilangan (Bab 2)"),
        md(L("""
        | From → to | Method |
        |---|---|
        | any base → decimal | digit × weight, add (weights rⁱ; after the point r⁻¹, r⁻² …) |
        | decimal → base r (whole) | divide by r again and again, read remainders **bottom → top** |
        | decimal → base r (fraction) | multiply by r, the whole part is the next digit, read **top → bottom** |
        | binary → octal / hex | groups of **3 / 4** bits **starting at the point** |
        | octal / hex → binary | each digit → exactly 3 / 4 bits |
        """, """
        | Dari → ke | Cara |
        |---|---|
        | basis apa pun → desimal | digit × bobot, jumlahin (bobot rⁱ; setelah titik r⁻¹, r⁻² …) |
        | desimal → basis r (bulat) | bagi r berulang, sisa dibaca **bawah → atas** |
        | desimal → basis r (pecahan) | kali r, bagian bulatnya = digit berikutnya, dibaca **atas → bawah** |
        | biner → oktal / heksa | grup **3 / 4** bit **mulai dari titik** |
        | oktal / heksa → biner | tiap digit → tepat 3 / 4 bit |
        """)),
        md(L("Weights to know: 2: 1 2 4 8 16 32 64 128 256 · 8: 1 8 64 512 4096 · 16: 1 16 256 4096. Hex A–F = 10–15.",
             "Bobot yang wajib hafal: 2: 1 2 4 8 16 32 64 128 256 · 8: 1 8 64 512 4096 · 16: 1 16 256 4096. Heksa A–F = 10–15.")),
        trap(L("After the point, pad zeros on the **right**: .1₂ → .100 → 4₈ (not 1).", "Setelah titik, nol ditambah di **kanan**: .1₂ → .100 → 4₈ (bukan 1).")),
        quiz("1011.1₂ = ?₈", ["13.1", "13.4", "B.8", "51.4"], 1,
             L("001 011 . 100 → **13.4₈**.", "001 011 . 100 → **13.4₈**."))))

    S.append(slide(L("Decimal codes: BCD, excess-3, 2421 (Ch 2)", "Kode desimal: BCD, excess-3, 2421 (Bab 2)"),
        md(L("""
        | Code | Rule | Example |
        |---|---|---|
        | **BCD (8421)** | each decimal digit → 4 bits | 93 → 1001 0011 |
        | **Excess-3** | digit **+ 3**, then 4 bits | 6 → 9 → 1001 |
        | **2421** | weights 2 4 2 1; digits 5–9 start with 1 | 8 → 1110 (2+4+2) |
        """, """
        | Kode | Aturan | Contoh |
        |---|---|---|
        | **BCD (8421)** | tiap digit desimal → 4 bit | 93 → 1001 0011 |
        | **Excess-3** | digit **+ 3**, baru 4 bit | 6 → 9 → 1001 |
        | **2421** | bobot 2 4 2 1; digit 5–9 diawali 1 | 8 → 1110 (2+4+2) |
        """)),
        md(L("Excess-3 and 2421 are **self-complementing**: flip all bits of d → code of 9 − d.",
             "Excess-3 dan 2421 itu **self-complementing**: balik semua bit d → kode 9 − d.")),
        trap(L("BCD ≠ binary: 47 in BCD = 0100 0111, in binary = 101111. A BCD group 1010–1111 is **invalid**.",
               "BCD ≠ biner: 47 di BCD = 0100 0111, di biner = 101111. Grup BCD 1010–1111 itu **invalid**.")),
        quiz(L("Is 0110 1100 valid BCD?", "0110 1100 itu BCD yang valid?"), [L("yes, it is 6C", "iya, 6C"), L("no, 1100 = 12 > 9", "gak, 1100 = 12 > 9"), L("yes, it is 108", "iya, 108")], 1,
             L("Each 4-bit group must be 0–9.", "Tiap grup 4 bit harus 0–9."))))

    S.append(slide(L("Switching algebra (Ch 4)", "Aljabar switching (Bab 4)"),
        md(L("""
        | Theorem | Rule |
        |---|---|
        | Covering | X + XY = X |
        | Combining | XY + XY' = X |
        | Simplification | X + X'Y = X + Y |
        | Consensus | XY + X'Z + **YZ** = XY + X'Z |
        | DeMorgan | (X + Y)' = X'·Y' and (XY)' = X' + Y' |
        | Duality | swap + ↔ · and 0 ↔ 1: a true theorem stays true |
        """, """
        | Teorema | Aturan |
        |---|---|
        | Covering | X + XY = X |
        | Combining | XY + XY' = X |
        | Simplification | X + X'Y = X + Y |
        | Consensus | XY + X'Z + **YZ** = XY + X'Z |
        | DeMorgan | (X + Y)' = X'·Y' dan (XY)' = X' + Y' |
        | Dualitas | tukar + ↔ · dan 0 ↔ 1: teorema yang bener tetep bener |
        """)),
        trap(L("DeMorgan: **break the bar, change the sign**. (A + B)' = A'**·**B', not A' + B'.", "DeMorgan: **putus garisnya, ganti tandanya**. (A + B)' = A'**·**B', bukan A' + B'.")),
        quiz("(A·B·C)' = ?", ["A'B'C'", "A' + B' + C'", "A + B + C"], 1,
             L("Each variable gets a ', and every · becomes +.", "Tiap variabel dapet ', terus semua · jadi +."))))

    S.append(slide(L("Minterms, maxterms, Σ and Π (Ch 4)", "Minterm, maxterm, Σ dan Π (Bab 4)"),
        md(L("""
        - **Minterm** = a row where F = **1**, written as a product with every variable: 6 = 110 → ABC'
        - **Maxterm** = a row where F = **0**, written as a sum: 1 = 001 → (A + B + C')
        - Σm lists the 1-rows, ΠM lists **the other rows**. Together they cover all 2ⁿ rows once.
        """, """
        - **Minterm** = baris yang F = **1**, ditulis perkalian semua variabel: 6 = 110 → ABC'
        - **Maxterm** = baris yang F = **0**, ditulis penjumlahan: 1 = 001 → (A + B + C')
        - Σm isinya baris 1, ΠM isinya **baris sisanya**. Dua-duanya bareng nutup semua 2ⁿ baris tepat sekali.
        """)),
        md("F(A,B,C) = Σm(0, 2, 5, 7) = **ΠM(1, 3, 4, 6)**"),
        trap(L("Count the rows: 3 variables = 0…7. Take exactly the **missing** numbers.", "Itung barisnya: 3 variabel = 0…7. Ambil persis angka yang **gak ada**.")),
        quiz("F(A,B,C) = Σm(1, 2, 3) = ΠM(?)", ["(1, 3, 4, 6)", "(0, 4, 5, 6, 7)", "(4, 5, 6)"], 1,
             L("0…7 without 1, 2, 3.", "0…7 tanpa 1, 2, 3."))))

    S.append(slide(L("K-maps (Ch 4)", "K-map (Bab 4)"),
        md(L("""
        1. Put the 1s (and d's) in the map; columns/rows in Gray order 00, 01, 11, 10
        2. Groups: rectangles of 1, 2, 4, 8 cells; edges **wrap around** (top ↔ bottom, left ↔ right, 4 corners)
        3. Each group as **big** as possible, as **few** groups as possible
        4. Read a group: keep only the variables that **don't change** inside it
        """, """
        1. Masukin 1 (dan d) ke peta; baris/kolom urut Gray 00, 01, 11, 10
        2. Grup: persegi 1, 2, 4, 8 sel; pinggir **nyambung** (atas ↔ bawah, kiri ↔ kanan, 4 pojok)
        3. Tiap grup **sebesar** mungkin, jumlah grup **sesedikit** mungkin
        4. Baca grup: ambil cuma variabel yang **gak berubah** di dalamnya
        """)),
        cards((L("Prime implicant", "Prime implicant"), L("A group that can't get any bigger.", "Grup yang gak bisa digedein lagi.")),
              (L("Essential prime implicant", "Essential prime implicant"), L("The **only** group covering some 1: it must be in the answer.", "Grup **satu-satunya** yang nutup suatu 1: wajib masuk jawaban.")),
              (L("Don't care (d)", "Don't care (d)"), L("Use it only if it makes a group bigger; never required.", "Dipakai cuma kalau bikin grup lebih gede; gak wajib ditutup."))),
        trap(L("A group of 4 in a 4-variable map has **2** letters, a group of 2 has **3**. Count before you write.", "Grup 4 di peta 4 variabel = **2** huruf, grup 2 = **3** huruf. Itung dulu sebelum nulis."))))

    S.append(slide(L("VHDL (Ch 5)", "VHDL (Bab 5)"),
        cards(("entity", L("The **outside**: name and **ports** (in / out), like the chip's pins.", "Bagian **luar**: nama dan **port** (in / out), kayak pin chip.")),
              ("architecture", L("The **inside**: how the outputs are made. One entity can have several.", "Bagian **dalam**: gimana output dibikin. Satu entity bisa punya beberapa."))),
        code("""
        library IEEE; use IEEE.std_logic_1164.all;
        entity myand is
          port (A, B : in STD_LOGIC; F : out STD_LOGIC);
        end myand;
        architecture rtl of myand is
        begin
          F <= A and B;        -- <= : signal assignment
        end rtl;
        """),
        md(L("**Structural** = components + `port map` (HW4). **Dataflow** = `<=` with expressions. **Behavioral** = `process` with `if`/`case`.",
             "**Structural** = komponen + `port map` (HW4). **Dataflow** = `<=` pakai ekspresi. **Behavioral** = `process` pakai `if`/`case`.")),
        trap(L("`<=` assigns a signal; inside an `if` condition the same symbol means less-or-equal.", "`<=` itu ngisi sinyal; di dalam kondisi `if` simbol yang sama artinya kurang-dari-sama-dengan."))))

    S.append(slide(L("PLD and decoders (Ch 6)", "PLD dan decoder (Bab 6)"),
        cards(("PLA", L("AND array **and** OR array programmable → product terms can be **shared** by outputs.", "AND array **dan** OR array bisa diprogram → product term bisa **dipakai bareng** beberapa output.")),
              ("PAL", L("Only the **AND** array programmable, OR fixed → no sharing.", "Cuma **AND** array yang bisa diprogram, OR tetap → gak bisa dipakai bareng."))),
        md(L("""
        **n-to-2ⁿ decoder**: reads the input as a number and activates **exactly one** output.
        - Active-low outputs (74x138, 74x154): the chosen output = **0**, all others = 1
        - Disabled (74x138 needs G1 = 1, G2A_L = 0, G2B_L = 0): **all outputs 1**
        - Any function: F = OR of its minterm outputs = **NAND of the active-low outputs** (HW5)
        """, """
        **Decoder n-ke-2ⁿ**: baca input sebagai angka, nyalain **tepat satu** output.
        - Output active-low (74x138, 74x154): output yang kepilih = **0**, sisanya = 1
        - Disabled (74x138 butuh G1 = 1, G2A_L = 0, G2B_L = 0): **semua output 1**
        - Fungsi apa pun: F = OR dari output minterm-nya = **NAND dari output active-low** (HW5)
        """)),
        quiz(L("74x138, CBA = 101, enabled. Which output is 0?", "74x138, CBA = 101, enabled. Output mana yang 0?"),
             [L("all of them", "semuanya"), "Y5_L", "Y2_L"], 1, L("101 = 5 → only Y5_L = 0.", "101 = 5 → cuma Y5_L = 0."))))

    S.append(slide(L("Multiplexers (Ch 6)", "Multiplexer (Bab 6)"),
        md(L("""
        **8-to-1 mux**: Y = the data input whose number is on the select lines S2 S1 S0. Y = Σ mᵢ·Dᵢ.
        - **3-variable F**: variables on the selects, Dᵢ = F at row i (0 or 1)
        - **4-variable F**: 3 variables on the selects, the **leftover** one goes into the data inputs
        """, """
        **Mux 8-ke-1**: Y = input data yang nomornya ada di select S2 S1 S0. Y = Σ mᵢ·Dᵢ.
        - **F 3 variabel**: variabel ke select, Dᵢ = F di baris i (0 atau 1)
        - **F 4 variabel**: 3 variabel ke select, variabel **sisa** masuk ke input data
        """)),
        md(L("""
        | F with leftover = 0 | F with leftover = 1 | wire |
        |---|---|---|
        | 0 | 0 | 0 |
        | 1 | 1 | 1 |
        | 0 | 1 | leftover |
        | 1 | 0 | leftover' |
        """, """
        | F pas sisa = 0 | F pas sisa = 1 | colok |
        |---|---|---|
        | 0 | 0 | 0 |
        | 1 | 1 | 1 |
        | 0 | 1 | sisa |
        | 1 | 0 | sisa' |
        """)),
        md(L("Selects ABC → Dᵢ covers minterms **2i, 2i+1**. Selects BCD → Dᵢ covers **i, i+8**. Any other choice: write the bits, put the leftover in its place, fill 0 then 1.",
             "Select ABC → Dᵢ nyakup minterm **2i, 2i+1**. Select BCD → Dᵢ nyakup **i, i+8**. Select lain: tulis bitnya, taruh variabel sisa di posisinya, isi 0 lalu 1.")),
        trap(L("Always write the select line first: **S2 = A, S1 = B, S0 = C → D is the data variable**. Read pairs in the order (leftover = 0, leftover = 1).",
               "Selalu tulis baris select dulu: **S2 = A, S1 = B, S0 = C → D variabel data**. Baca pasangan urut (sisa = 0, sisa = 1)."))))

    S.append(slide(L("Latches and flip-flops (Ch 7)", "Latch dan flip-flop (Bab 7)"),
        cards(("Latch", L("**Level**-sensitive: while C = 1, Q **follows** D (open door).", "Peka **level**: selama C = 1, Q **ngikutin** D (pintu kebuka).")),
              ("Flip-flop", L("**Edge**-triggered: Q changes **only at the rising edge** (camera snap).", "Dipicu **edge**: Q berubah **cuma pas clock naik** (kamera jepret)."))),
        md(L("""
        | Type | Next state | Note |
        |---|---|---|
        | D | Q∗ = D | |
        | T | Q∗ = T ⊕ Q | T = 1 toggles |
        | JK | Q∗ = JQ' + K'Q | 00 hold, 01 reset, 10 set, **11 toggle** |
        | SR latch | S sets, R resets | **S = R = 1 not allowed** |
        """, """
        | Jenis | Next state | Catatan |
        |---|---|---|
        | D | Q∗ = D | |
        | T | Q∗ = T ⊕ Q | T = 1 → toggle |
        | JK | Q∗ = JQ' + K'Q | 00 tahan, 01 reset, 10 set, **11 toggle** |
        | SR latch | S set, R reset | **S = R = 1 gak boleh** |
        """)),
        quiz(L("C stays at 1 while D goes 0 → 1 → 0. What does Q do?", "C tetep 1 sementara D 0 → 1 → 0. Q ngapain?"),
             [L("latch: follows D · flip-flop: holds", "latch: ngikutin D · flip-flop: tahan"), L("latch: holds · flip-flop: follows D", "latch: tahan · flip-flop: ngikutin D"), L("both hold", "dua-duanya tahan")], 0,
             L("No edge happened, so the flip-flop never snaps.", "Gak ada edge, jadi flip-flop gak pernah jepret."))))

    S.append(slide(L("State-machine analysis (Ch 7)", "Analisis state machine (Bab 7)"),
        md(L("""
        1. **Excitation equations**: read what drives each flip-flop input (D0 = …, D1 = …)
        2. **Transition equations**: D flip-flop → Q∗ = D
        3. **Transition/output table**: rows = current state, columns = inputs (Gray order), cell = Q∗, output
        4. **State table**: name the states (A = 00, B = 01, …) and replace the codes
        5. **State diagram**: one circle per state, one arrow per cell, label input/output
        """, """
        1. **Persamaan eksitasi**: baca apa yang masuk ke tiap flip-flop (D0 = …, D1 = …)
        2. **Persamaan transisi**: flip-flop D → Q∗ = D
        3. **Tabel transisi/output**: baris = state sekarang, kolom = input (urut Gray), sel = Q∗, output
        4. **State table**: kasih nama state (A = 00, B = 01, …) terus ganti kodenya
        5. **Diagram state**: satu lingkaran per state, satu panah per sel, label input/output
        """)),
        cards(("Moore", L("Output depends on the **state only** → written inside the circle.", "Output cuma tergantung **state** → ditulis di dalam lingkaran.")),
              ("Mealy", L("Output depends on **state + input** → written on the arrow (XY/Z).", "Output tergantung **state + input** → ditulis di panah (XY/Z)."))),
        trap(L("Read the row of the state you are **in now**; the cell tells you where you go. Each state needs an arrow for **every** input combination.",
               "Baca baris state **tempat lu sekarang**; isi selnya = tujuan. Tiap state harus punya panah buat **semua** kombinasi input."))))

    S.append(slide(L("Counters: the 74x163 (Ch 8)", "Counter: 74x163 (Bab 8)"),
        md(L("""
        | Pin | Job |
        |---|---|
        | CLR_L | 0 → clear to 0000 at the next clock (**synchronous**) |
        | LD_L | 0 → load D C B A at the next clock (synchronous) |
        | ENP, ENT | both 1 → count |
        | RCO | 1 when the count is **15** (and ENT = 1) |
        | QD QC QB QA | the count, QA = LSB |
        """, """
        | Pin | Tugas |
        |---|---|
        | CLR_L | 0 → clear ke 0000 di clock berikutnya (**sinkron**) |
        | LD_L | 0 → load D C B A di clock berikutnya (sinkron) |
        | ENP, ENT | dua-duanya 1 → ngitung |
        | RCO | 1 pas hitungan **15** (dan ENT = 1) |
        | QD QC QB QA | hasil hitungan, QA = LSB |
        """)),
        md(L("""
        **Mod-N, two ways:**
        - **CLR_L**: count 0 … N−1, decode the **last** number **N − 1** (mod-6 → decode 5)
        - **LD_L = RCO'**: count (16 − N) … 15, preset D C B A = **16 − N** (mod-9 → preset 7 = 0111, HW8)
        """, """
        **Mod-N, dua cara:**
        - **CLR_L**: hitung 0 … N−1, decode angka **terakhir N − 1** (mod-6 → decode 5)
        - **LD_L = RCO'**: hitung (16 − N) … 15, preset D C B A = **16 − N** (mod-9 → preset 7 = 0111, HW8)
        """)),
        trap(L("74x163 clear is **synchronous** (waits for the clock) → decode N − 1. The 74x161 clear is **asynchronous** (instant) → it would decode N.",
               "Clear 74x163 itu **sinkron** (nunggu clock) → decode N − 1. Clear 74x161 itu **asinkron** (langsung) → decode N.")),
        quiz(L("74x163 with CLR_L, mod-10. Which number do you decode?", "74x163 pakai CLR_L, mod-10. Decode angka berapa?"), ["10", "9", "0"], 1,
             L("Count 0…9; the last one, 9 = 1001.", "Hitung 0…9; yang terakhir, 9 = 1001."))))

    S.append(slide(L("Shift registers (Ch 8)", "Shift register (Bab 8)"),
        md(L("""
        **Shift right, one clock**: the serial input enters on the **left**, every bit moves one place right, the rightmost bit **drops out**. The register keeps its size.

        | Before | Serial in | After |
        |---|---|---|
        | 1011 | 0 | 0101 |
        | 0101 | 1 | 1010 |
        | 0011 | 1 | 1001 |
        """, """
        **Shift right, satu clock**: input serial masuk dari **kiri**, tiap bit geser satu ke kanan, bit paling kanan **keluar**. Ukurannya tetep.

        | Sebelum | Serial in | Sesudah |
        |---|---|---|
        | 1011 | 0 | 0101 |
        | 0101 | 1 | 1010 |
        | 0011 | 1 | 1001 |
        """)),
        trap(L("Cross out the last bit **first**, then put the new bit in front. 4 bits in, 4 bits out.", "Coret bit terakhir **dulu**, baru taruh bit baru di depan. Masuk 4 bit, keluar 4 bit.")),
        quiz(L("Shift right 1100 once with serial input 1.", "Shift right 1100 sekali, serial input 1."), ["11100", "1110", "0110"], 1,
             L("Drop the last 0 → 110, add 1 in front → **1110**.", "Buang 0 terakhir → 110, tambah 1 di depan → **1110**."))))

    # ================= Part 2: homework =================
    S.append(section(L("Part 2 · The 8 homeworks", "Bagian 2 · 8 homework"),
                     L("The lecturer's exact questions, then the answer step by step. Cover the answer and try first.",
                       "Soal persis dosen, terus jawaban step by step. Tutup jawabannya, coba dulu.")))

    q = lambda t: md(L("**Question:** ", "**Soal:** ") + t)

    S.append(slide("HW1 · " + L("Number conversions (Sep 4)", "Konversi bilangan (4 Sep)"),
        q("1. Perform the following number system conversions. (a) 1101011₂ = ?₁₆ (b) 174003₈ = ?₂ (c) 10100.1101₂ = ?₁₆ (d) F3A5₁₆ = ?₂ (e) 101111.0111₂ = ?₈ (f) 15C.38₁₆ = ?₂"),
        md(L("""
        | | Work | Answer |
        |---|---|---|
        | (a) | 0110 1011 | **6B₁₆** |
        | (b) | 001 111 100 000 000 011 | **1111100000000011₂** |
        | (c) | 0001 0100 . 1101 | **14.D₁₆** |
        | (d) | 1111 0011 1010 0101 | **1111001110100101₂** |
        | (e) | 101 111 . 011 100 | **57.34₈** |
        | (f) | 0001 0101 1100 . 0011 1000 | **101011100.00111₂** |
        """, """
        | | Cara | Jawaban |
        |---|---|---|
        | (a) | 0110 1011 | **6B₁₆** |
        | (b) | 001 111 100 000 000 011 | **1111100000000011₂** |
        | (c) | 0001 0100 . 1101 | **14.D₁₆** |
        | (d) | 1111 0011 1010 0101 | **1111001110100101₂** |
        | (e) | 101 111 . 011 100 | **57.34₈** |
        | (f) | 0001 0101 1100 . 0011 1000 | **101011100.00111₂** |
        """))))
    S.append(slide("HW1 · " + L("Convert to decimal", "Ubah ke desimal"),
        q("2. Convert the following numbers into decimal. (a) 1101011₂ (b) 174003₈ (c) 10100.1101₂ (d) F3A5₁₆ (e) 12010₃ (f) 15C.38₁₆"),
        md(L("""
        | | Work | Answer |
        |---|---|---|
        | (a) | 64 + 32 + 8 + 2 + 1 | **107** |
        | (b) | 1·8⁵ + 7·8⁴ + 4·8³ + 3 = 32768 + 28672 + 2048 + 3 | **63491** |
        | (c) | 16 + 4 + 0.5 + 0.25 + 0.0625 | **20.8125** |
        | (d) | 15·4096 + 3·256 + 10·16 + 5 | **62373** |
        | (e) | 1·81 + 2·27 + 0·9 + 1·3 + 0 | **138** |
        | (f) | 256 + 5·16 + 12 + 3/16 + 8/256 | **348.21875** |
        """, """
        | | Cara | Jawaban |
        |---|---|---|
        | (a) | 64 + 32 + 8 + 2 + 1 | **107** |
        | (b) | 1·8⁵ + 7·8⁴ + 4·8³ + 3 = 32768 + 28672 + 2048 + 3 | **63491** |
        | (c) | 16 + 4 + 0.5 + 0.25 + 0.0625 | **20.8125** |
        | (d) | 15·4096 + 3·256 + 10·16 + 5 | **62373** |
        | (e) | 1·81 + 2·27 + 0·9 + 1·3 + 0 | **138** |
        | (f) | 256 + 5·16 + 12 + 3/16 + 8/256 | **348.21875** |
        """)),
        tutor(L("Calculator allowed: use it to check (b), (d), (f), but write the weights so the steps get points.",
                "Boleh kalkulator: pakai buat ngecek (b), (d), (f), tapi tulis bobotnya biar langkahnya dapet nilai."))))

    S.append(slide("HW2 · " + L("Proofs (Sep 11)", "Pembuktian (11 Sep)"),
        q("1. Prove the following equations using switching algebra. (a) BC + D + D'(B' + C')(AD + B) = B + D (b) AB + A'C + (B' + C')D = AB + A'C + D"),
        md("""
        **(a)** D'(AD + B) = AD'D + BD' = BD'
        → BC + D + (B' + C')BD' = BC + D + BC'D'
        = B(C + C'D') + D = B(C + D') + D
        = BC + BD' + D = BC + B + D = **B + D** ∎

        **(b)** (B' + C')D = B'D + C'D; add the consensus terms BC (of AB, A'C) and CD (of BC, C'D)
        = AB + A'C + BC + B'D + CD + C'D
        = AB + A'C + BC + B'D + D   (CD + C'D = D)
        = AB + A'C + BC + D   (D covers B'D)
        = **AB + A'C + D** ∎   (BC is the consensus of AB, A'C)
        """),
        trap(L("Write the theorem name on each line (covering, consensus, X + X'Y = X + Y): proofs are graded per step.",
               "Tulis nama teorema tiap baris (covering, consensus, X + X'Y = X + Y): pembuktian dinilai per langkah."))))
    S.append(slide("HW2 · " + L("Simplify and canonical sums", "Sederhanakan dan canonical sum"),
        q("2. Use switching-algebra theorems to simplify each function. (a) F = A + ABC + AB'C' + CB + C'B' (b) F = (AB + A'B' + A'B + AB')'"),
        md("""
        **(a)** A + ABC + AB'C' = A (covering) → **F = A + BC + B'C'**
        **(b)** AB + AB' = A, A'B + A'B' = A' → A + A' = 1 → **F = 1' = 0**
        """),
        q("3. Write the canonical sum. (1) F = Σ_X,Y(1, 2) (2) F = Σ_A,B,C(1, 2, 4, 6)"),
        md("""
        **(1)** 01 → X'Y, 10 → XY' → **F = X'Y + XY'**
        **(2)** 001 → A'B'C, 010 → A'BC', 100 → AB'C', 110 → ABC' → **F = A'B'C + A'BC' + AB'C' + ABC'**
        """),
        trap(L("Canonical = every variable in every term. A 0 bit gets a ' .", "Canonical = semua variabel ada di tiap suku. Bit 0 dapet ' ."))))

    S.append(slide("HW3 · " + L("K-maps (Sep 18)", "K-map (18 Sep)"),
        q("1. Use Karnaugh maps to find a minimal sum of products. (a) F = Σ_x,y,z(1, 3, 5, 6, 7) (b) F = Σ_w,x,y,z(1, 4, 5, 6, 7, 9, 14, 15)"),
        md(L("""
        **(a)** 1, 3, 5, 7 (z = 1) → **z** · 6, 7 → **xy** → **F = z + xy**
        **(b)** 4, 5, 6, 7 → **w'x** · 6, 7, 14, 15 → **xy** · 1, 9 → **x'y'z** → **F = w'x + xy + x'y'z**
        """, """
        **(a)** 1, 3, 5, 7 (z = 1) → **z** · 6, 7 → **xy** → **F = z + xy**
        **(b)** 4, 5, 6, 7 → **w'x** · 6, 7, 14, 15 → **xy** · 1, 9 → **x'y'z** → **F = w'x + xy + x'y'z**
        """)),
        figure("homework/img/ps3-1a-official.png", L("(a), official", "(a), resmi")),
        figure("homework/img/ps3-1b-official.png", L("(b), official", "(b), resmi"))))
    S.append(slide("HW3 · " + L("K-maps with don't-cares", "K-map pakai don't-care"),
        q("2. Use Karnaugh maps to find a minimal sum of products; d(…) are don't-cares. (a) F = Σ_w,x,y,z(0, 1, 2, 8, 11) + d(3, 9, 15) (b) F = Σ_A,B,C,D(1, 5, 12, 13, 14, 15) + d(7, 9)"),
        md("""
        **(a)** 0, 1, 8, 9d → **x'y'** · 0, 1, 2, 3d → **w'x'** · 1, 3d, 9d, 11 → **x'z** → **F = x'y' + w'x' + x'z**
        **(b)** 12, 13, 14, 15 → **AB** · 1, 5, 9d, 13 → **C'D** → **F = AB + C'D**
        """),
        figure("homework/img/ps3-2a-official.png", L("(a), official", "(a), resmi")),
        figure("homework/img/ps3-2b-official.png", L("(b), official", "(b), resmi"))))

    S.append(slide("HW4 · " + L("Structural VHDL (Oct 9)", "VHDL structural (9 Okt)"),
        q("1. Write a structural VHDL program (entity and architecture) for the full-adder circuit in the figure."),
        figure("homework/img/ps4-p1.png"),
        code("""
        library IEEE;
        use IEEE.std_logic_1164.all;
        entity full_adder is
          port ( X, Y, CIN: in STD_LOGIC;
                 S, COUT:   out STD_LOGIC );
        end full_adder;
        architecture full_adder_s of full_adder is
          signal X_xor_Y, X_CIN, Y_CIN, X_Y: STD_LOGIC;
          component XOR2 port (I0, I1: in STD_LOGIC; O: out STD_LOGIC); end component;
          component AND2 port (I0, I1: in STD_LOGIC; O: out STD_LOGIC); end component;
          component OR3  port (I0, I1, I2: in STD_LOGIC; O: out STD_LOGIC); end component;
        begin
          U1: XOR2 port map (X, Y, X_xor_Y);
          U2: AND2 port map (X, CIN, X_CIN);
          U3: AND2 port map (Y, CIN, Y_CIN);
          U4: AND2 port map (X, Y, X_Y);
          U5: XOR2 port map (X_xor_Y, CIN, S);
          U6: OR3  port map (X_CIN, Y_CIN, X_Y, COUT);
        end full_adder_s;
        """),
        tutor(L("Recipe: each **wire inside** → a `signal`, each **gate** → a component instance with `port map` (inputs first, output last).",
                "Resepnya: tiap **kabel di dalam** → `signal`, tiap **gerbang** → instance komponen pakai `port map` (input dulu, output terakhir)."))))

    S.append(slide("HW5 · " + L("Simplify for a PLD (Oct 23)", "Sederhanakan buat PLD (23 Okt)"),
        q("1. Simplify and implement with a PLD; draw the circuit in compact representation. F1 = A'BCD + AC'D' + B'CD, F2 = A'B + AB' + C'D + CD', F3 = (A + B + CD)(A' + B + C' + D) + A'B'C'"),
        md("""
        **F1**: A'BCD = 0111 = 7 · AC'D' = 1B00 → 8, 12 · B'CD = A011 → 3, 11 → K-map: 3, 7 → A'CD · 8, 12 → AC'D' · 3, 11 → B'CD → **F1 = A'CD + AC'D' + B'CD**
        **F2** = **A'B + AB' + C'D + CD'** (already minimal: zeros only at 0, 3, 12, 15)
        **F3** = AB + AC' + AD + A'B + B + BC' + BD + A'CD + BCD + CD + A'B'C'
        = B + AC' + AD + CD + A'B'C'
        = B + C'(A + A'B') + AD + CD = B + AC' + B'C' + AD + CD
        = B + C' + D + AD → **F3 = B + C' + D**
        """),
        md(L("""
        **PLA table (10 product terms):**

        | Term | Product | Output |
        |---|---|---|
        | P1 | A'CD | F1 |
        | P2 | AC'D' | F1 |
        | P3 | B'CD | F1 |
        | P4 | A'B | F2 |
        | P5 | AB' | F2 |
        | P6 | C'D | F2 |
        | P7 | CD' | F2 |
        | P8 | B | F3 |
        | P9 | C' | F3 |
        | P10 | D | F3 |
        """, """
        **Tabel PLA (10 product term):**

        | Term | Product | Output |
        |---|---|---|
        | P1 | A'CD | F1 |
        | P2 | AC'D' | F1 |
        | P3 | B'CD | F1 |
        | P4 | A'B | F2 |
        | P5 | AB' | F2 |
        | P6 | C'D | F2 |
        | P7 | CD' | F2 |
        | P8 | B | F3 |
        | P9 | C' | F3 |
        | P10 | D | F3 |
        """)),
        figure("img/hw/mine/hw5-simplify.jpg", L("your answer sheet", "kertas jawaban lu"))))
    S.append(slide("HW5 · " + L("Decoder + NAND", "Decoder + NAND"),
        q("2. Implement each function using a 4-to-16 decoder (active-low outputs) and NAND gates. (1) F(A,B,C,D) = Σ(0, 4, 5, 8, 12, 13, 14) (2) F(A,B,C,D) = A'BCD + AC'D' + B'CD"),
        md(L("""
        A → A3, B → A2, C → A1, D → A0 (A = MSB).
        **(1)** One **7-input NAND** of Y0', Y4', Y5', Y8', Y12', Y13', Y14' → F
        **(2)** First minterms: A'BCD = 0111 = 7 · AC'D' = 1**B**00 → 1000 = 8, 1100 = 12 · B'CD = **A**011 → 3, 11
        → F = Σ(3, 7, 8, 11, 12) → one **5-input NAND** of Y3', Y7', Y8', Y11', Y12'
        """, """
        A → A3, B → A2, C → A1, D → A0 (A = MSB).
        **(1)** Satu **NAND 7-input** dari Y0', Y4', Y5', Y8', Y12', Y13', Y14' → F
        **(2)** Ubah ke minterm dulu: A'BCD = 0111 = 7 · AC'D' = 1**B**00 → 1000 = 8, 1100 = 12 · B'CD = **A**011 → 3, 11
        → F = Σ(3, 7, 8, 11, 12) → satu **NAND 5-input** dari Y3', Y7', Y8', Y11', Y12'
        """)),
        trap(L("A ' means that bit is **0** (D' → D = 0). Number of NAND inputs = number of minterms.",
               "Tanda ' artinya bit itu **0** (D' → D = 0). Jumlah input NAND = jumlah minterm.")),
        figure("img/hw/mine/hw5-decoder1.jpg", L("(1), your answer sheet", "(1), kertas jawaban lu")),
        figure("homework/img/ps5-dec2-official.png", L("(2), official: NAND of Y3, Y7, Y8, Y11, Y12", "(2), resmi: NAND dari Y3, Y7, Y8, Y11, Y12"))))

    def mux_table(sel):
        rest = [v for v in V4 if v not in sel][0]
        head = L(f"| {sel} | Input | m ({rest}=0), m ({rest}=1) | F | Value |", f"| {sel} | Input | m ({rest}=0), m ({rest}=1) | F | Nilai |")
        rows = "\n".join(f"| {format(i, '03b')} | I{i} | m{a}, m{b} | {fa} {fb} | **{w}** |" for i, (a, b), (fa, fb), w in pair_rows(sel))
        return md(head + "\n|---|---|---|---|---|\n" + rows)

    S.append(slide("HW6 · " + L("8-1 multiplexer (Oct 30)", "Multiplexer 8-1 (30 Okt)"),
        q("Implement the logic function using 8-1 multiplexer: F(A,B,C,D) = Σ(0, 4, 5, 8, 12, 13, 14)"),
        md(L("**Selects: S2 = A, S1 = B, S0 = C → D is the data variable.** Iᵢ covers m(2i), m(2i+1).",
             "**Selects: S2 = A, S1 = B, S0 = C → D variabel data.** Iᵢ nyakup m(2i), m(2i+1).")),
        mux_table("ABC"),
        md("**Connection:** I0 = D', I1 = 0, I2 = 1, I3 = 0, I4 = D', I5 = 0, I6 = 1, I7 = D'"),
        md(L("Check: F = C'D' + BC'D + ABD' → minterms {0, 4, 5, 8, 12, 13, 14} ✓ (BC' instead of BC'D is shorter, same check)",
             "Check: F = C'D' + BC'D + ABD' → minterm {0, 4, 5, 8, 12, 13, 14} ✓ (BC' ganti BC'D lebih pendek, cek-nya sama)")),
        figure("img/hw/mine/hw6-mux.jpg", L("your answer sheet", "kertas jawaban lu"))))
    S.append(slide("HW6 · " + L("Same function, selects BCD (the lecturer's main answer)", "Fungsi sama, select BCD (jawaban utama dosen)"),
        md(L("**Selects: S2 = B, S1 = C, S0 = D → A is the data variable.** Iᵢ covers m(i), m(i+8).",
             "**Selects: S2 = B, S1 = C, S0 = D → A variabel data.** Iᵢ nyakup m(i), m(i+8).")),
        mux_table("BCD"),
        md("**Connection:** I0 = I4 = I5 = 1, I6 = A, I1 = I2 = I3 = I7 = 0"),
        tutor(L("Same F, different wiring. If the question doesn't name the selects, either one is correct: just write which you used.",
                "F-nya sama, sambungannya beda. Kalau soal gak nentuin select, dua-duanya bener: tulis aja lu pakai yang mana.")),
        figure("homework/img/ps6-bcd-official.png", L("BCD as select, official", "select BCD, resmi"))))

    S.append(slide("HW7 · " + L("State-machine analysis (Nov 6)", "Analisis state machine (6 Nov)"),
        q("Analyze the state machine. Please write the state table and state diagram."),
        figure("img/hw/hw7-state-machine.png"),
        md("""
        D0 = XY  D1 = X'
        Q0∗ = XY  Q1∗ = X'
        Z = XY·Q0 + Q1  → **Mealy** (Z uses the inputs)
        """),
        md(HW7_TRANS + "\n\n" + L("Cells: Q0∗Q1∗ Z", "Isi sel: Q0∗Q1∗ Z")),
        figure("img/hw/mine/hw7-tables.jpg", L("your answer sheet", "kertas jawaban lu"))))
    S.append(slide("HW7 · " + L("State table and diagram", "State table dan diagram"),
        md(L("A = 00, B = 01, C = 10, D = 11 (bits Q0Q1, like the lecturer)", "A = 00, B = 01, C = 10, D = 11 (bit Q0Q1, kayak dosen)")),
        md(HW7_STATE),
        md(L("""
        - Every row goes: XY = 00, 01 → **B** · 11 → **C** · 10 → **A**
        - **D is unreachable**: it needs Q0∗ = XY = 1 (X = 1) and Q1∗ = X' = 1 (X = 0) at once
        """, """
        - Tiap baris: XY = 00, 01 → **B** · 11 → **C** · 10 → **A**
        - **D gak kecapai**: butuh Q0∗ = XY = 1 (X = 1) dan Q1∗ = X' = 1 (X = 0) barengan
        """)),
        trap(L("C's self-loop is **11/1** (row C, column 11 = C,1). Check each state has arrows for 00, 01, 11 and 10.",
               "Self-loop C itu **11/1** (baris C, kolom 11 = C,1). Cek tiap state punya panah buat 00, 01, 11, dan 10.")),
        figure("homework/img/ps7-diagram-official.png", L("state diagram, official (arc = XY over Z); on your sheet C's self-loop said 10/1, it is 11/1", "diagram state, resmi (panah = XY di atas Z); di kertas lu self-loop C ditulis 10/1, yang bener 11/1"))))

    S.append(slide("HW8 · " + L("Mod-9 counter with the 74x163 (Nov 20)", "Counter mod-9 pakai 74x163 (20 Nov)"),
        q("Please make a modulo-9 counter using 74x163 with LD_L input, draw the connection line and appropriate gate on the following diagram."),
        md(L("""
        End at 15, 9 states → start at 15 − 9 + 1 = **7 = 0111**.

        | Pin | Connect to |
        |---|---|
        | CLK | clock |
        | CLR_L, ENP, ENT | +5V (1) |
        | A, B, C | +5V (1) |
        | D | GND (0) |
        | LD_L | **RCO → NOT (74x04) → LD_L** |
        | QA, QB, QC, QD | Q0 (LSB), Q1, Q2, Q3 (MSB) |
        """, """
        Berhenti di 15, 9 state → mulai dari 15 − 9 + 1 = **7 = 0111**.

        | Pin | Dicolok ke |
        |---|---|
        | CLK | clock |
        | CLR_L, ENP, ENT | +5V (1) |
        | A, B, C | +5V (1) |
        | D | GND (0) |
        | LD_L | **RCO → NOT (74x04) → LD_L** |
        | QA, QB, QC, QD | Q0 (LSB), Q1, Q2, Q3 (MSB) |
        """)),
        md(L("""
        | Count | RCO | LD_L | Next clock |
        |---|---|---|---|
        | 7 … 14 | 0 | 1 | count up |
        | **15** | **1** | **0** | **load 7** |
        """, """
        | Angka | RCO | LD_L | Clock berikutnya |
        |---|---|---|---|
        | 7 … 14 | 0 | 1 | naik |
        | **15** | **1** | **0** | **load 7** |
        """)),
        md(L("Also correct (not the official answer): count 0 … 8 with preset 0000 and LD_L = QD'.",
             "Juga bener (bukan jawaban dosen): hitung 0 … 8 pakai preset 0000 dan LD_L = QD'.")),
        figure("img/hw/mine/hw8-74x163.jpg", L("your answer sheet", "kertas jawaban lu"))))

    S.append(slide(L("Last check before the exam", "Cek terakhir sebelum ujian"),
        md(L("""
        - Number conversion: group from the **point**; fractions pad on the **right**
        - ' = 0 when turning a term into minterms
        - DeMorgan: break the bar, **change the sign**
        - Mux: write the select line, read pairs (leftover = 0, leftover = 1)
        - Decoder: NAND of the active-low outputs, one input per minterm
        - State machine: Q0Q1 order, read the **current** row, 4 arrows per state
        - 74x163: _L = active at 0, RCO = 1 at 15, CLR decodes N − 1
        - Shift register: drop the last bit, then add the new one
        """, """
        - Konversi: grup dari **titik**; pecahan nol di **kanan**
        - ' = 0 pas ngubah suku ke minterm
        - DeMorgan: putus garis, **ganti tanda**
        - Mux: tulis baris select, baca pasangan (sisa = 0, sisa = 1)
        - Decoder: NAND dari output active-low, satu input per minterm
        - State machine: urutan Q0Q1, baca baris **sekarang**, 4 panah per state
        - 74x163: _L = aktif di 0, RCO = 1 di 15, CLR decode N − 1
        - Shift register: buang bit terakhir, baru tambah yang baru
        """)),
        tutor(L("You need about 44 on the final to pass. Write every step: partial credit is real.",
                "Lu cuma butuh sekitar 44 di ujian buat lulus. Tulis semua langkah: nilai sebagian itu ada."))))
    return S
