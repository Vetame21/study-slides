"""Bab 6 · Praktik desain logika kombinasional (PLD, decoder, encoder, multiplexer), as a tutor-style lecture deck (Indonesian).
Built by make_lecture.py. Every PLA, decoder, encoder and MUX answer is computed here and checked against the function
(logic.ones / logic.mux_ones / hw6.data_inputs), so the tables on the slides cannot drift from the maths."""
from blocks import *  # noqa: F401,F403
from logic import ones, same, minterm_text
from hw6 import pair_steps, data_inputs

CHAPTER = 6
TITLE = "PLD, decoder, encoder, multiplexer"
SUB = "PLA/PAL, 74x138, decoder + NAND, 74x148, MUX 74x151/153, parity"

abcd, ABC, ABCD, XYZ = ["a", "b", "c", "d"], ["A", "B", "C"], ["A", "B", "C", "D"], ["X", "Y", "Z"]

# ---------- PLA from the lecture: 4 inputs, 3 outputs, 6 distinct product terms ----------
PLA_TERMS = [("P1", "a'bd", {"a": 0, "b": 1, "d": 1}, ["F1", "F2"]), ("P2", "abd", {"a": 1, "b": 1, "d": 1}, ["F1", "F3"]),
             ("P3", "ab'c'", {"a": 1, "b": 0, "c": 0}, ["F1", "F3"]), ("P4", "b'c", {"b": 0, "c": 1}, ["F1"]),
             ("P5", "c", {"c": 1}, ["F2"]), ("P6", "bc", {"b": 1, "c": 1}, ["F3"])]
PLA_F = {"F1": "a'bd + abd + ab'c' + b'c", "F2": "a'bd + c", "F3": "abd + ab'c' + bc"}
for n, t, lits, _ in PLA_TERMS:
    assert t == "".join(v + ("" if lits[v] else "'") for v in abcd if v in lits), n
for f, e in PLA_F.items():
    assert same(" + ".join(t for _, t, _, o in PLA_TERMS if f in o), e, abcd), f
PLA_NOTES = {"P1": "P1 = a'bd: × di a', b, d. Dipakai **F1 dan F2** (satu gerbang AND, dua OR).",
             "P2": "P2 = abd: dipakai F1 dan F3.", "P3": "P3 = ab'c': dipakai F1 dan F3.",
             "P4": "P4 = b'c: cuma F1.", "P5": "P5 = c: satu literal aja, cuma satu ×.", "P6": "P6 = bc: cuma F3. Total **6 suku beda**, pas buat PLA 4×3 dengan 6 suku."}

# ---------- 74x138 truth table ----------
def dec138(g1, g2a, g2b, c, b, a):
    on = g1 == 1 and g2a == 0 and g2b == 0
    k = 4 * c + 2 * b + a
    return [0 if on and i == k else 1 for i in range(8)]
T138 = "| G1 | G2A_L | G2B_L | C B A | Y0_L … Y7_L |\n|---|---|---|---|---|\n" + "\n".join(
    f"| 1 | 0 | 0 | {k:03b} | {''.join(map(str, dec138(1, 0, 0, k >> 2, k >> 1 & 1, k & 1)))} |" for k in range(8)) + \
    "\n| 0 | x | x | xxx | 11111111 |\n| x | 1 | x | xxx | 11111111 |\n| x | x | 1 | xxx | 11111111 |"
assert dec138(1, 0, 0, 1, 0, 1) == [1, 1, 1, 1, 1, 0, 1, 1] and dec138(0, 0, 0, 1, 0, 1) == [1] * 8

# ---------- decoder + NAND ----------
DEC_ON = [0, 1, 5, 7, 10]
assert ones(" + ".join(minterm_text(m, ABCD) for m in DEC_ON), ABCD) == set(DEC_ON)
FA_S, FA_C = [1, 2, 4, 7], [3, 5, 6, 7]
# product terms to minterms (template example): A'BCD → m7, AC'D' → m8, m12
assert ones("A'BCD", ABCD) == {7} and ones("AC'D'", ABCD) == {8, 12}

# ---------- 74x148 priority encoder (all active-low) ----------
def enc148(ei_l, i_l):
    """i_l: dict input number -> pin value (missing = 1). Returns (A2_L A1_L A0_L, GS_L, EO_L)."""
    if ei_l == 1: return "111", 1, 1
    low = [k for k in range(8) if i_l.get(k, 1) == 0]
    if not low: return "111", 1, 0
    k = max(low)
    return "".join("1" if c == "0" else "0" for c in f"{k:03b}"), 0, 1
assert enc148(0, {5: 0}) == ("010", 0, 1) and enc148(0, {6: 0, 2: 0}) == ("001", 0, 1)
assert enc148(0, {0: 0}) == ("111", 0, 1) and enc148(0, {}) == ("111", 1, 0) and enc148(1, {3: 0}) == ("111", 1, 1)
ENC_Y = {k: [i for i in range(8) if i >> k & 1] for k in range(3)}
assert ENC_Y == {0: [1, 3, 5, 7], 1: [2, 3, 6, 7], 2: [4, 5, 6, 7]}

# ---------- MUX ----------
MAJ = [3, 5, 6, 7]
MAJ_D = ["1" if i in MAJ else "0" for i in range(8)]
MUX2_STEPS, MUX2_D = pair_steps(XYZ, ["X", "Y"], [1, 2, 3, 4, 5, 6], "F = Σ(1,2,3,4,5,6), select X Y")
assert MUX2_D == ["Z", "1", "1", "Z'"]
MINI_STEPS, MINI_D = pair_steps(ABC, ["A", "B"], [1, 2, 4, 7], "F = Σ(1,2,4,7), select A B")
assert MINI_D == ["C", "C'", "C'", "C"]
assert data_inputs(ABC, ["A", "B"], [0, 1, 6])[2] == ["1", "0", "0", "C'"]            # the MUX quiz
assert ones(" + ".join(minterm_text(m, ABC) for m in range(7)), ABC) == set(range(7))  # decoder quiz: only m7 is 0

# ---------- parity trace ----------
PAR = "100110101"
p, PAR_ROWS = int(PAR[0]), []
for j in range(2, 10):
    if PAR[j - 1] == "1": p = 1 - p
    PAR_ROWS.append((j, PAR[j - 1], p))
assert p == PAR.count("1") % 2 == 1
PAR_STEPS = steps("p := I(1) = '1'\n" + "\n".join(f"j = {j}: I({j}) = '{b}' → p = {v}" for j, b, v in PAR_ROWS),
                  [(1, [["p", 1]], "p = 1", "Mulai dari bit pertama: p = 1.")] +
                  [(k, [["I(j)", b], ["p", v]], f"p = {v}", f"Bit '1' → p **dibalik** jadi {v}." if b == "1" else f"Bit '0' → p tetap {v}.")
                   for k, (j, b, v) in enumerate(PAR_ROWS, 2)], "parity I = \"100110101\"")

SLIDES = [
    section("PLD, decoder, encoder, multiplexer", "Bab 6. Blok-blok siap pakai yang dipakai di desain beneran, dan cara masang fungsi di atasnya."),

    slide("Target bab ini",
        goals("Gambar fungsi di **PLA** pakai notasi ringkas (×) dan bedain PLA/PAL/GAL",
              "Baca **74x138** dan **cascade** decoder jadi 4-ke-16 / 5-ke-32",
              "Pasang fungsi pakai **decoder + NAND**",
              "Baca **74x148** priority encoder",
              "Pasang fungsi pakai **MUX** dengan n−1 select",
              "Tau three-state buffer, parity, dan comparator")),

    section("Programmable logic (PLD)", "Chip yang logikanya \"diprogram\" setelah jadi."),

    slide("PLA: dua array yang bisa diprogram",
        md("""
        **PLA (Programmable Logic Array)** = AND-OR dua level yang bisa bikin SOP apa aja, asal muat:
        **n** input, **m** output, **p** product term (gerbang AND).

        n input (biasa + komplemen) → **AND array** (p gerbang AND, tiap AND boleh ambil literal mana aja) → **OR array** (m gerbang OR, tiap OR boleh ambil product term mana aja) → m output.
        """),
        cards(("Notasi ringkas", "garis input horizontal (a dan a'), satu garis **vertikal** per product term"),
              ("× di AND array", "literal itu masuk ke gerbang AND-nya. Gak ada × = gak nyambung"),
              ("× di OR array", "product term itu masuk ke OR output itu"))),

    slide("Contoh dosen: PLA 4×3 dengan 6 suku",
        md("F1 = a'bd + abd + ab'c' + b'c, F2 = a'bd + c, F3 = abd + ab'c' + bc."),
        pla(abcd, ["F1", "F2", "F3"], [(n, t, l, o, PLA_NOTES[n]) for n, t, l, o in PLA_TERMS], "PLA 4 input, 3 output"),
        tutor("Satu gerbang AND boleh dipakai **beberapa output** (sharing). Jadi kapasitas PLA diukur dari jumlah suku yang **beda**, bukan total suku.")),

    slide("PAL dan GAL",
        md("""
        | | AND array | OR array |
        |---|---|---|
        | PLA | bisa diprogram | bisa diprogram |
        | **PAL** / PAL16L8 | bisa diprogram | **tetap** |
        | GAL16V8 | bisa diprogram (bisa dihapus) | tetap + output macrocell yang bisa diatur |
        """),
        cards(("PAL", "lebih simpel dan cepet, tapi suku **gak bisa dibagi** antar output. Tiap output harus punya suku sendiri yang cukup"),
              ("PAL16L8", "20 pin, 16 input array, 8 output. Tiap output 8 suku: 7 ke OR, 1 buat **enable tri-state**. \"L\" = output **active-low**"),
              ("GAL16V8", "kayak PAL tapi tiap output punya **OLMC**: pilih kombinasional atau register, active-high atau low. Bisa diprogram ulang")),
        tutor("Soal ujian favorit: \"array mana yang bisa diprogram di PAL?\" → **AND aja**.")),

    slide("Jurus: fungsi di PLD (notasi ringkas)",
        flow("Ubah tiap fungsi jadi **SOP** (kali keluar, atau bikin truth table dulu)",
             "**Minimalin** tiap output pakai K-map. SOP yang jelek buang-buang suku",
             "**Daftar suku yang beda** dari semua output. Suku yang dipakai dua output dihitung **sekali**. Kasih nomor P1, P2, …",
             "**Gambar**: garis input biasa + komplemen, satu garis vertikal per suku, × di tiap literal (x → garis biasa, x' → garis komplemen, variabel gak ada = gak ada ×)",
             "**OR array**: satu baris per output, × di suku yang dipakai output itu",
             "**Cek**: baca tiap kolom (bener product-nya?) dan tiap baris output. Sebut n input, m output, p suku"),
        figure("img/lecture/ch6-pla-compact.svg"),
        trap("""
        Jangan lupa minimalin dulu. Fungsi **odd parity 4 variabel** butuh **8 suku** (gak ada minterm yang tetanggaan), jadi gak muat di PLA 6 suku.

        Di **PAL** OR array-nya tetap: gak ada sharing, cek tiap output punya suku sendiri yang cukup.
        """)),

    slide("Cek paham · PLA",
        quiz("F = A'B + AB' di PLA. Berapa × di AND array?", ["2", "4", "3", "8"], 1,
             "Dua suku, masing-masing 2 literal: P1 = A'B (× di A' dan B), P2 = AB' (× di A dan B'). Total **4**. Ini XOR, sama kayak contoh PAL di slide (I1I2' + I1'I2).")),

    section("Decoder", "n input → 2ⁿ output, tepat satu yang aktif. Tiap output = satu minterm."),

    slide("Decoder n-ke-2ⁿ dan enable",
        md("""
        **Decoder biner n-ke-2ⁿ**: output nomor k aktif kalau inputnya bernilai k. Jadi **tiap output itu minterm** dari inputnya.

        2-ke-4: F0 = X'Y', F1 = X'Y, F2 = XY', F3 = XY. Dengan **enable** EN: F0 = EN·X'Y', dst. Kalau enable mati, semua output gak aktif.
        """),
        tutor("Nama berakhiran **_L** (atau ada bulatan di simbol) = **active-low**: aktifnya waktu **0**. \"Y5_L = 0\" artinya output 5 **lagi kepilih**.")),

    slide("74x138: decoder 3-ke-8",
        md("Select **C B A** (A = LSB), enable **G1** (active-high), **G2A_L, G2B_L** (active-low). Output Y0_L…Y7_L **active-low**. Nyala kalau **G1 = 1, G2A_L = 0, G2B_L = 0**:\n\n" + T138),
        md("Rumusnya: Yi_L = (mi · G1 · G2A_L' · G2B_L')'. **74x139** = dua decoder 2-ke-4 dalam satu chip (enable G_L, output active-low). **74x154** = 4-ke-16 (dipakai di PR)."),
        demo("decoder-mux")),

    slide("Jurus: baca 74x138 / 74x151 dari nilai pin",
        flow("**74x138**: cek enable dulu. G1 = 1 **dan** G2A_L = 0 **dan** G2B_L = 0?",
             "Kalau gak: **semua output 1**. Selesai",
             "Kalau iya: baca C B A sebagai biner k. **Yk_L = 0**, sisanya 1",
             "**74x151**: kalau EN_L = 1 → Y = 0. Kalau gak, baca S2 S1 S0 sebagai k, **Y = Dk**",
             "**Decoder sebagai demux**: output Yk = data kalau select = k, output lain 0"),
        quiz("74x138 dengan G1 = 1, G2A_L = 0, G2B_L = 1, CBA = 101. Output mana yang 0?", ["Y5_L", "Y2_L", "Gak ada, semua 1", "Y0_L"], 2,
             "G2B_L = 1 → chip **mati** (G2B_L harus 0). Semua output 1. Kalau enable-nya bener, yang 0 itu Y5_L.")),

    slide("Cascade: 4-ke-16 dari dua 74x138",
        md("""
        Input N3 N2 N1 N0 (N3 = MSB). **N2 N1 N0** masuk ke C B A **dua-duanya** (paralel). **N3** milih chip mana yang nyala lewat enable:

        | Chip | Output | G1 | G2A_L | G2B_L |
        |---|---|---|---|---|
        | U1 | 0–7 (N3 = 0) | 1 | **N3** | EN_L |
        | U2 | 8–15 (N3 = 1) | **N3** | EN_L | 0 |

        N3 = 1 → U1 mati (G2A_L = 1), cuma U2 yang bisa ngeluarin 0. Nomor output = 8·N3 + 4·N2 + 2·N1 + N0.
        """),
        figure("img/lecture/ch6-decoder-4to16.svg"),
        tutor("**5-ke-32**: empat 74x138 buat bit bawah N2N1N0, plus **setengah 74x139** (2-ke-4) yang decode N4 N3 buat nyalain tepat satu chip. Aturan umumnya: **bit atas masuk decoder kecil yang ngatur enable decoder bawah**.")),

    slide("Jurus: cascade decoder",
        flow("**Hitung chip**: 74x138 punya 8 output → 2ⁿ/8 chip (4-ke-16: 2 chip; 5-ke-32: 4 chip + decoder 2-ke-4)",
             "**3 bit bawah** (N2 N1 N0) ke C B A **semua** chip, paralel",
             "**Bit atas milih chip**: 1 bit → langsung (bit-nya di G2A_L satu chip, di G1 chip lain); 2 bit → decoder 2-ke-4 (74x139), output active-low-nya ke G2A_L/G2B_L",
             "Atur enable tiap chip biar nyala **cuma** di range alamatnya. Enable yang gak kepake → ke level aktifnya",
             "Penomoran: chip k, output j → DEC(8k + j)_L")),

    slide("Decoder di VHDL",
        code("""
        architecture V74x138_a of V74x138 is
          signal Y_L_i: STD_LOGIC_VECTOR (0 to 7);
        begin
          with A select Y_L_i <=
            "01111111" when "000", "10111111" when "001",
            "11011111" when "010", "11101111" when "011",
            "11110111" when "100", "11111011" when "101",
            "11111101" when "110", "11111110" when "111",
            "11111111" when others;
          Y_L <= Y_L_i when (G1 and not G2A_L and not G2B_L) = '1'
                 else "11111111";
        end V74x138_a;
        """, label="74x138 dataflow (Bab 5 kepake di sini)"),
        tutor("with-select = tabel pola output (active-low), baris terakhir \"nyaring\" pakai kondisi enable. Y_L dideklarasiin **(0 to 7)**, jadi bit paling kiri itu Y0.")),

    section("Fungsi pakai decoder", "Tiap output decoder itu minterm, jadi tinggal kumpulin yang F = 1."),

    slide("Decoder + satu gerbang",
        flow("Tulis F sebagai **canonical sum** Σm(…). Product term dikembangin dulu (variabel hilang = dua nilai)",
             "Variabel MSB ke pin select MSB",
             "Output **active-low** (74x138, 74x154): F = ma + mb + … = (ma'·mb'·…)' → output Ya_L, Yb_L, … masuk **NAND**",
             "Output **active-high**: output yang sama masuk **OR**",
             "F banyak 1-nya? Pakai **nol**-nya: F = **AND** dari Yi_L minterm yang F = 0",
             "Enable diikat ke level aktifnya"),
        md("""
        **Contoh dosen**: F(A,B,C,D) = Σ(0, 1, 5, 7, 10) = (m0'·m1'·m5'·m7'·m10')' → output **Y0, Y1, Y5, Y7, Y10** dari 74x154 masuk **NAND 5 input**.

        Beberapa fungsi dengan variabel yang sama boleh **satu decoder**: full adder S = Σ(1, 2, 4, 7) dan COUT = Σ(3, 5, 6, 7) dari satu 74x138 + dua NAND.
        """),
        figure("img/lecture/ch6-decoder-nand.svg"),
        trap("**Jangan diminimalin dulu.** Decoder cuma ngasih minterm, bukan suku pendek. Ukuran gerbangnya = jumlah minterm F.")),

    slide("Jurus: fungsi pakai decoder dan NAND",
        flow("**Canonical sum**: F = Σm(…). Kembangin tiap product term. JANGAN minimalin",
             "**Pilih decoder**: n variabel → n-ke-2ⁿ (74x154 buat 4, 74x138 buat 3). MSB ke select MSB. Enable ke level aktif (G1 = 1, G2_L = 0, …)",
             "**Pilih gerbang**: active-low + minterm 1 → **NAND**; active-high → **OR**; active-low + kebanyakan 1 → nol-nya ke **AND**",
             "**Tulis aljabarnya**: F = ma + mb + … = (ma'·mb'·…)'",
             "**Gambar**: blok decoder (A, B, C, D, Y0..Y15, enable), output yang dipakai ke gerbang, output F",
             "**Cek**: ambil satu input di F dan satu yang gak, trace"),
        md("""
        Contoh mini: F(A,B,C) = Σ(1, 2, 4, 7) pakai 74x138 → F = NAND(Y1_L, Y2_L, Y4_L, Y7_L), G1 = 1, G2A_L = G2B_L = 0.

        Soalnya ngasih product term (kayak PR 5)? Kembangin dulu: A'BCD → 0111 = **m7**; AC'D' → 1-00 → **m8, m12**. Tulis daftar mintermnya jelas, nilainya di situ.
        """)),

    slide("Cek paham · decoder",
        quiz("F(A,B,C) = Σ(0, 1, 2, 3, 4, 5, 6) pakai 74x138 (output active-low). Gerbang paling kecil?", ["NAND 7 input", "AND 1 input (cukup Y7_L)", "OR 7 input", "NAND 1 input"], 1,
             "F cuma 0 di m7. Jadi F = m7' = **Y7_L** langsung (AND dari nol-nya, di sini cuma satu). NAND 7 input juga bener, tapi jauh lebih gede.")),

    section("Encoder", "Kebalikan decoder: 2ⁿ input → nomor n bit."),

    slide("Encoder dan priority encoder",
        md(f"""
        **Encoder biner 2ⁿ-ke-n**: tepat satu input 1, outputnya nomor input itu. 8-ke-3:
        Y0 = I{' + I'.join(map(str, ENC_Y[0]))}, Y1 = I{' + I'.join(map(str, ENC_Y[1]))}, Y2 = I{' + I'.join(map(str, ENC_Y[2]))}
        (Yk = OR input yang nomornya punya bit 1 di posisi k).

        Masalahnya: dua input 1 → output ngaco, dan output 000 bisa \"I0 aktif\" atau \"gak ada yang aktif\".
        """),
        md("""
        **Priority encoder**: I7 prioritas tertinggi. Outputnya nomor input **tertinggi** yang aktif, plus sinyal \"gak ada request\".
        H7 = I7, H6 = I6·I7', …, H0 = I0·I1'…I7'. A2 = H4+H5+H6+H7, A1 = H2+H3+H6+H7, A0 = H1+H3+H5+H7, IDLE = I0'…I7'.
        """)),

    slide("74x148: priority encoder 8 input",
        md("""
        Semua **active-low**. Input I0_L…I7_L (I7_L tertinggi), enable **EI_L**. Output **A2_L A1_L A0_L** (nomornya **dibalik**), **GS_L** (0 = ada input aktif), **EO_L** (0 = enabled tapi gak ada input aktif; ke EI_L chip prioritas lebih rendah).

        | EI_L | I7_L … I0_L | A2_L A1_L A0_L | GS_L | EO_L |
        |---|---|---|---|---|
        | 1 | x x x x x x x x | 1 1 1 | 1 | 1 |
        | 0 | 0 x x x x x x x | 0 0 0 | 0 | 1 |
        | 0 | 1 0 x x x x x x | 0 0 1 | 0 | 1 |
        | 0 | 1 1 0 x x x x x | 0 1 0 | 0 | 1 |
        | 0 | 1 1 1 0 x x x x | 0 1 1 | 0 | 1 |
        | 0 | 1 1 1 1 0 x x x | 1 0 0 | 0 | 1 |
        | 0 | 1 1 1 1 1 0 x x | 1 0 1 | 0 | 1 |
        | 0 | 1 1 1 1 1 1 0 x | 1 1 0 | 0 | 1 |
        | 0 | 1 1 1 1 1 1 1 0 | 1 1 1 | 0 | 1 |
        | 0 | 1 1 1 1 1 1 1 1 | 1 1 1 | 1 | 0 |
        """),
        tutor("A2_L A1_L A0_L = 111 muncul buat **I0_L aktif** dan buat **gak ada input**. Bedainnya pakai **GS_L** (0 = ada, 1 = gak ada).")),

    slide("Jurus: baca 74x148",
        flow("**EI_L = 1**: chip mati → A = 111, GS_L = 1, EO_L = 1. Selesai",
             "**EI_L = 0 dan gak ada input 0**: A = 111, GS_L = 1, EO_L = 0",
             "Selain itu: cari input bernomor **paling gede** yang 0 (prioritas!), sebut k",
             "Tulis k dalam biner, **balik tiap bit** → A2_L A1_L A0_L. GS_L = 0, EO_L = 1"),
        md("Contoh: I6_L = 0 dan I2_L = 0, EI_L = 0 → tertinggi 6 = 110 → dibalik **001**. GS_L = 0, EO_L = 1."),
        trap("Lupa **dibalik** (semua pin active-low), atau ikut ngitung input yang nomornya lebih kecil. Yang kecil **diabaikan**."),
        tutor("**Cascade 32 input**: empat 74x148. EO_L chip atas ke EI_L chip di bawahnya (chip bawah cuma nyala kalau semua di atasnya kosong). GS_L keempatnya masuk 74x148 kelima buat bit alamat atas.")),

    slide("Cek paham · 74x148",
        quiz("EI_L = 0, cuma **I5_L = 0** dan **I3_L = 0**, sisanya 1. A2_L A1_L A0_L = …", ["010", "101", "100", "011"], 0,
             "Yang tertinggi 5 = 101. Dibalik → **010**. I3 diabaikan karena prioritasnya lebih rendah.")),

    section("Three-state buffer", "Output ketiga: gak nyambung sama sekali."),

    slide("Hi-Z dan bus",
        md("""
        **Three-state buffer** punya input data, enable, dan output. Enable nyala: output = input. Enable mati: output **Hi-Z** (high impedance, kayak kabelnya diputus).

        Hi-Z bikin banyak device bisa **berbagi satu kabel** (bus): **cuma satu yang boleh nge-drive** di satu waktu, sisanya Hi-Z.
        """),
        cards(("Bus contention", "dua buffer nyala dan nge-drive nilai beda → **korslet**, bisa rusak"),
              ("74x541", "8 buffer dengan enable bareng (G1_L, G2_L active-low). Contoh: port input CPU ke data bus DB[0-7]"),
              ("MUX vs tri-state", "MUX milih satu sumber di dalam chip; tri-state ngelakuin hal yang sama di kabel bersama, satu enable per sumber (sering dari output decoder!)"))),

    section("Multiplexer", "Saklar digital: select milih data mana yang keluar."),

    slide("MUX: 74x151 dan 74x153",
        md("""
        **MUX**: s select milih satu dari n = 2ˢ data. **Y = D(nilai select)**.

        | Chip | Isi | Pin |
        |---|---|---|
        | **74x151** | MUX 8-ke-1 | D0..D7, select C B A = S2 S1 S0 (A = LSB), EN_L, output Y dan Y_L |
        | **74x153** | dua MUX 4-ke-1 | select S1 S0 bareng, enable 1G_L, 2G_L, data 1C0..1C3, 2C0..2C3 |

        74x151: Y = S2'S1'S0'·D0 + S2'S1'S0·D1 + … + S2S1S0·D7 (kalau EN_L = 0). Jadi **Y = Σ mi·Di**.
        """),
        figure("img/lecture/ch6-mux-expand.svg"),
        cards(("Gedein MUX", "8-ke-1 = dua 4-ke-1 (S1 S0 bareng, satu dapet I0–I3, satu I4–I7) + satu 2-ke-1 dikontrol S2"),
              ("Demultiplexer", "kebalikan MUX: satu data dikirim ke salah satu dari n output. Dibuat dari decoder yang **enable-nya jadi input data**: Y0 = D·S1'S0', …"))),

    slide("Fungsi pakai MUX: select = semua variabel",
        md("Variabel = jumlah select (misal 3 variabel, MUX 8-ke-1): semua variabel ke select, **Di = 1 kalau minterm i ada di F**, selain itu 0. Contoh fungsi mayoritas Σ(3, 5, 6, 7):"),
        mux(ABC, ["A", "B", "C"], MAJ_D, MAJ, "mayoritas, select ABC"),
        tutor("Klik A, B, C. Baris D yang kepilih nyala, dan ✓ nunjukin Y = F.")),

    slide("Fungsi pakai MUX: n−1 select",
        md("""
        n variabel, MUX dengan **n−1 select**. Variabel sisa (sebut V) masuk ke **data**. Tiap nilai select punya dua baris (V = 0, V = 1):

        | F(V=0) | F(V=1) | Di |
        |---|---|---|
        | 0 | 0 | **0** |
        | 1 | 1 | **1** |
        | 0 | 1 | **V** |
        | 1 | 0 | **V'** |
        """),
        MUX2_STEPS,
        tutor("Tiap data input cuma salah satu dari **0, 1, V, V'**, jadi paling banyak butuh satu inverter.")),

    slide("Contoh dosen di 74x153",
        md("F(X,Y,Z) = Σ(1, 2, 3, 4, 5, 6), select X Y, data Z → **D0 = Z, D1 = 1, D2 = 1, D3 = Z'**, EN_L = 0."),
        figure("img/lecture/ch6-mux-74x153.svg"),
        mux(XYZ, ["X", "Y"], MUX2_D, [1, 2, 3, 4, 5, 6], "74x153 (setengah), select X Y"),
        trap("""
        Urutan pin select: **S1 itu MSB**. Kalau X dan Y ketuker, semua D-nya ikut ketuker.

        Kalau variabel data **bukan LSB** (misal select B C D, data A), pasangannya **mi dan mi+8**, bukan dua minterm sebelahan. Selalu tulis nomor mintermnya di tabel.
        """)),

    slide("Jurus: fungsi pakai MUX dengan n−1 select",
        flow("**Daftar minterm** F (kembangin product term kalau perlu)",
             "**Pilih select** (sesuai soal; kalau gak ditentuin, n−1 variabel pertama, A = MSB). Sisanya = V",
             "**Tabel**: satu baris per nilai select, tulis dua minterm (V = 0 dan V = 1) dan dua nilai F. Kalau V itu LSB, pasangannya m2i, m2i+1",
             "**Data input**: (0,0) → 0; (1,1) → 1; (0,1) → V; (1,0) → V'",
             "**Sambung**: MSB ke S2, Di ke nilainya (0 = ground, 1 = +5 V, V, V' lewat inverter), EN_L = 0, Y = F",
             "**Cek**: kembangin Y = Σ mi·Di, harus balik ke daftar minterm awal"),
        MINI_STEPS),

    slide("Cek paham · MUX",
        quiz("F(A,B,C) = Σ(0, 1, 6) pakai MUX 4-ke-1, select A B, data C. D0 D1 D2 D3 = …", ["1, 0, 0, C'", "1, 0, 0, C", "C', 0, 0, 1", "1, 0, C', 0"], 0,
             "AB=00: m0, m1 = 1, 1 → **1**. 01: m2, m3 = 0, 0 → **0**. 10: m4, m5 = 0, 0 → **0**. 11: m6, m7 = 1, 0 → **C'**.")),

    section("XOR, parity, comparator", "Bagian terakhir: blok buat ngecek error dan ngebandingin angka."),

    slide("XOR dan XNOR",
        md("""
        X ⊕ Y = X'Y + XY' (kayak OR tapi 0 kalau dua-duanya 1). XNOR = (X ⊕ Y)' = XY + X'Y'.

        | Identitas | |
        |---|---|
        | X ⊕ 0 = X | X ⊕ 1 = X' |
        | X ⊕ X' = 1 | X' ⊕ Y' = X ⊕ Y |
        | (X ⊕ Y)' = X' ⊕ Y = X ⊕ Y' | |
        """),
        tutor("XOR dari **4 NAND**: N = (XY)', output = ((X·N)'·(Y·N)')' = XY' + X'Y.")),

    slide("Parity",
        md("""
        **Odd parity**: output 1 kalau jumlah input 1-nya **ganjil** = XOR semua input. Bisa nangkep error 1 bit. **Pohon XOR** (seimbang) lebih cepet daripada rantai.

        Di VHDL (9 input): p := I(1); untuk j dari 2 sampai 9, kalau I(j) = '1' maka p := not p; ODD <= p; EVEN <= not p.
        """),
        PAR_STEPS,
        tutor("Lima 1 → ganjil → **ODD = 1, EVEN = 0**. Pengirim milih bit parity biar XOR semua bit = 0 (even) atau 1 (odd); penerima XOR lagi buat ngecek.")),

    slide("Comparator",
        cards(("1 bit", "\"sama\" = **XNOR**; XOR = 1 kalau bitnya beda"),
              ("n bit, iteratif", "n modul sama dirantai, tiap modul ngebandingin satu pasang bit dan ngoper hasil (sama sejauh ini / lebih gede / lebih kecil) ke modul berikutnya"),
              ("MSI", "74x85 (4 bit), **74x682** (8 bit, output P=Q dan P>Q). Buat lebih lebar, output chip bawah di-cascade ke chip berikutnya"))),

    slide("Ringkasan: blok mana buat apa",
        md("""
        | Soal | Blok | Ingat |
        |---|---|---|
        | Banyak fungsi, suku dibagi | **PLA** | minimalin dulu, hitung suku **beda** |
        | Fungsi dari minterm | **decoder + NAND** | jangan minimalin, active-low → NAND |
        | Nomor input tertinggi | **74x148** | nomor dibalik, GS_L bedain \"gak ada\" |
        | Fungsi n variabel, satu chip | **MUX n−1 select** | data = 0, 1, V, V' |
        | Berbagi kabel | **three-state** | cuma satu yang nge-drive |
        | Cek error | **parity (XOR)** | ganjil = 1 |
        """)),
]
