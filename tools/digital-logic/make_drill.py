"""Builds digital-logic/drill.json: the real homework questions, one per screen, answered by typing (drill.js).

Every answer key is computed or checked here with logic.py before anything is written,
so a wrong key stops the build. Text is bilingual: {"id": ..., "en": ...}.
Kinds (what drill.js shows and how it checks):
  num    a number in base `base`        compared digit by digit after dropping leading/trailing zeros
  expr   a Boolean expression of `vars` the same function on every input that is not a don't-care;
                                        mode "min" must also be a sum of products no bigger than `cost` [terms, literals],
                                        mode "canon" must be a sum of minterms, mode "any" just the same function
  list   minterm / output numbers       the same set, any order
  cells  a small table of short values  every cell compared after dropping spaces (A' and a' are the same)
  text   one short word or bit string   one of `answer`
  paper  a proof, program or drawing    done on paper; the answer is shown and the student marks it right or wrong
Run:  python tools/digital-logic/make_drill.py
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from logic import DIGITS, to_dec, from_dec, ones, minimal_sums, mux_ones, counter163  # noqa: E402

OUT = os.path.join(HERE, "..", "..", "digital-logic", "drill.json")
SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def T(id_, en): return {"id": id_, "en": en}
def b(s, base): return f"{s}{str(base).translate(SUB)}"


# ---------- number systems ----------
BITS = {2: 1, 8: 3, 16: 4}


def conv_solution(s, fb, tb):
    """The worked steps for s (base fb) -> base tb, in both languages."""
    got = from_dec(to_dec(s, fb), tb)
    if tb == 10:  # positional sum
        whole, _, frac = s.partition(".")
        terms = [(d, len(whole) - 1 - k) for k, d in enumerate(whole)] + [(d, -k) for k, d in enumerate(frac, 1)]
        parts = [f"{DIGITS.index(d)}·{fb}{str(k).translate(SUP)}" for d, k in terms if d != "0"]
        sum_ = " + ".join(parts) + f" = **{got}**"
        return T("Kali posisi: tiap digit × basis pangkat posisinya (kanan titik pangkatnya negatif). " + sum_,
                 "Place values: each digit × the base to the power of its position (negative right of the point). " + sum_)
    if fb == 10:  # repeated division, whole numbers only
        v, rows = int(s), []
        while True:
            q, r = divmod(v, tb)
            rows.append(f"{v} ÷ {tb} = {q} sisa {r}" + (f" ({DIGITS[r]})" if r > 9 else ""))
            v = q
            if not v: break
        rows_en = [r.replace("sisa", "rem") for r in rows]
        return T("Bagi terus sama " + str(tb) + ": " + "; ".join(rows) + f". Baca sisanya **dari bawah**: **{got}**.",
                 "Keep dividing by " + str(tb) + ": " + "; ".join(rows_en) + f". Read the remainders **from the bottom**: **{got}**.")
    # binary in the middle: expand each digit, then cut into groups from the point
    k = BITS[fb]
    whole, _, frac = s.partition(".")
    exp = " ".join(format(DIGITS.index(d), f"0{k}b") for d in whole) + (" . " + " ".join(format(DIGITS.index(d), f"0{k}b") for d in frac) if frac else "")
    binary = from_dec(to_dec(s, fb), 2)
    if tb == 2:
        return T(f"Tiap digit basis {fb} = {k} bit: {exp}. Buang nol di depan (dan nol di ujung koma): **{got}**.",
                 f"Each base-{fb} digit = {k} bits: {exp}. Drop the leading zeros (and the trailing zeros after the point): **{got}**.")
    g = BITS[tb]
    bw, _, bf = binary.partition(".")
    bw = bw.zfill(-(-len(bw) // g) * g); bf = bf.ljust(-(-len(bf) // g) * g, "0") if bf else ""
    cut = " ".join(bw[i:i + g] for i in range(0, len(bw), g)) + (" . " + " ".join(bf[i:i + g] for i in range(0, len(bf), g)) if bf else "")
    pre = T(f"Ubah dulu ke biner: {exp} = {binary}. ", f"First to binary: {exp} = {binary}. ") if fb != 2 else T("", "")
    return T(pre["id"] + f"Potong per {g} bit **dari titik** (tambah nol di kiri bagian bulat, di kanan bagian koma): {cut} → **{got}**.",
             pre["en"] + f"Cut into groups of {g} **from the point** (pad zeros on the left of the whole part, on the right of the fraction): {cut} → **{got}**.")


HINT = {
    "to10": T("Kali posisi: digit × basis^posisi, terus jumlahin. Posisi pertama di kiri titik = 0.",
              "Place values: digit × base^position, then add them up. The first place left of the point is 0."),
    "from10": T("Bagi berulang sama basis tujuan, catat sisanya, baca dari bawah. Sisa 10–15 jadi A–F.",
                "Divide by the target base again and again, note the remainders, read them from the bottom. Remainders 10–15 are A–F."),
    "group": T("Biner ↔ oktal/heksa: 1 digit oktal = 3 bit, 1 digit heksa = 4 bit. Potong **mulai dari titik**, jangan dari ujung kiri.",
               "Binary ↔ octal/hex: 1 octal digit = 3 bits, 1 hex digit = 4 bits. Cut **starting at the point**, not from the left end."),
    "via2": T("Oktal ↔ heksa gak bisa langsung: ubah dulu ke biner, terus potong ulang dari titik.",
              "Octal ↔ hex has no direct route: go to binary first, then cut again from the point."),
}


def num(s, fb, tb, extra_hint=None):
    want = from_dec(to_dec(s, fb), tb)
    kind = "to10" if tb == 10 else "from10" if fb == 10 else "via2" if {fb, tb} == {8, 16} else "group"
    return {"kind": "num", "q": T(f"**{b(s, fb)} = ?{str(tb).translate(SUB)}**", f"**{b(s, fb)} = ?{str(tb).translate(SUB)}**"),
            "base": tb, "answer": want, "show": b(want, tb), "hint": extra_hint or HINT[kind], "sol": conv_solution(s, fb, tb)}


# ---------- Boolean expressions ----------
def sub_ones(expr, names):
    """logic.ones, but variable names may be longer than one letter (Q1, CIN, QD): swap them for single letters first."""
    letters = "abcdefghijklmnopqrstuvwxyz"[:len(names)]
    for name, l in sorted(zip(names, letters), key=lambda p: -len(p[0])): expr = expr.replace(name, l)
    return ones(expr, list(letters))


def lits(term, names):
    """Number of literals in a product term written with names."""
    n, i = 0, 0
    order = sorted(names, key=len, reverse=True)
    while i < len(term):
        hit = next((v for v in order if term.startswith(v, i)), None)
        if hit: n += 1; i += len(hit)
        else: i += 1
    return n


def expr(q, names, on, dc, mode, answer, hint, sol, lhs="F", check=None):
    """answer is shown to the student; check (default: answer) is a sum of products that must be the function."""
    on, dc, n = set(on), set(dc), len(names)
    care = set(range(2 ** n)) - dc
    got = sub_ones(check or answer, names)
    assert got & care == on, f"{lhs} = {answer}: ones {sorted(got & care)}, want {sorted(on)}"
    item = {"kind": "expr", "q": q, "vars": names, "lhs": lhs, "on": sorted(on), "dc": sorted(dc), "mode": mode,
            "show": f"{lhs} = {answer}", "hint": hint, "sol": sol}
    if mode == "min":
        best = minimal_sums(names, on, dc)[0] if all(len(v) == 1 for v in names) else None
        terms = [t.strip() for t in answer.split("+")]
        mine = [0, 0] if answer in ("0", "1") else [len(terms), sum(lits(t, names) for t in terms)]
        if best is not None:
            want = [0, 0] if best in (["0"], ["1"]) else [len(best), sum(lits(t, names) for t in best)]
            assert mine == want, f"{answer} costs {mine}, minimal is {best} {want}"
        item["cost"] = mine
    if mode == "canon":
        assert all(lits(t.strip(), names) == n for t in answer.split("+")), f"{answer} is not a sum of minterms"
    return item


def paper(q, show, sol, hint=None):
    return {"kind": "paper", "q": q, "show": show, "sol": sol, **({"hint": hint} if hint else {})}


# ================= PR 1 · number systems =================
PR1 = [num("1101011", 2, 16), num("174003", 8, 2), num("10100.1101", 2, 16), num("F3A5", 16, 2),
       num("101111.0111", 2, 8), num("15C.38", 16, 2),
       num("1101011", 2, 10), num("174003", 8, 10), num("10100.1101", 2, 10), num("F3A5", 16, 10),
       num("12010", 3, 10, T("Basis 3 sama aja: digit × 3^posisi. 3⁴ = 81, 3³ = 27, 3² = 9.", "Base 3 works the same: digit × 3^position. 3⁴ = 81, 3³ = 27, 3² = 9.")),
       num("15C.38", 16, 10)]
assert [x["answer"] for x in PR1] == ["6B", "1111100000000011", "14.D", "1111001110100101", "57.34", "101011100.00111",
                                     "107", "63491", "20.8125", "62373", "138", "348.21875"]  # = homework.json
BONUS = [num("7E", 16, 10), num("1A.C", 16, 10), num("250", 10, 16), num("1000", 10, 16),
         num("9C3", 16, 2), num("1011011.101", 2, 16), num("725", 8, 16), num("3F2", 16, 8)]
for x in BONUS: x["bonus"] = True
assert [x["answer"] for x in BONUS] == ["126", "26.75", "FA", "3E8", "100111000011", "5B.A", "1D5", "1762"]  # = the hex slides

# ================= PR 2 · switching algebra =================
ABCD, ABC = ["A", "B", "C", "D"], ["A", "B", "C"]
SOP_HINT = T("Tulis dalam bentuk **SOP**: suku-suku AND yang di-OR. Contoh: A'B + CD. Tanda ' = NOT.",
             "Write it as a **sum of products**: AND terms joined by +. Example: A'B + CD. ' means NOT.")
PR2 = [
    paper(T("Buktiin pakai aljabar switching: **BC + D + D'(B'+C')(AD+B) = B + D**", "Prove with switching algebra: **BC + D + D'(B'+C')(AD+B) = B + D**"),
          "B + D",
          T("D'(AD + B) = AD'D + BD' = BD' (karena D'D = 0). Jadi suku terakhir = BD'(B' + C') = BB'D' + BC'D' = BC'D'. Ruas kiri = BC + D + BC'D'. "
            "Pakai X + X'Y = X + Y: D + D'(BC') = D + BC'. Terus BC + BC' + D = B(C + C') + D = **B + D**. ∎",
            "D'(AD + B) = AD'D + BD' = BD' (since D'D = 0). So the last term is BD'(B' + C') = BB'D' + BC'D' = BC'D'. The left side is BC + D + BC'D'. "
            "With X + X'Y = X + Y: D + D'(BC') = D + BC'. Then BC + BC' + D = B(C + C') + D = **B + D**. ∎"),
          T("Kaliin D' masuk dulu, matiin suku yang punya XX' = 0, terus pakai X + X'Y = X + Y.",
            "Multiply D' in first, kill the terms with XX' = 0, then use X + X'Y = X + Y.")),
    paper(T("Buktiin: **AB + A'C + (B'+C')D = AB + A'C + D**", "Prove: **AB + A'C + (B'+C')D = AB + A'C + D**"),
          "AB + A'C + D",
          T("DeMorgan: (B' + C') = (BC)'. Consensus: AB + A'C = AB + A'C + BC. Jadi ruas kiri = AB + A'C + BC + (BC)'D. "
            "X + X'D = X + D dengan X = BC: = AB + A'C + BC + D. Buang lagi consensus BC: = **AB + A'C + D**. ∎",
            "DeMorgan: (B' + C') = (BC)'. Consensus: AB + A'C = AB + A'C + BC. So the left side is AB + A'C + BC + (BC)'D. "
            "X + X'D = X + D with X = BC: = AB + A'C + BC + D. Remove the consensus term BC again: = **AB + A'C + D**. ∎"),
          T("Tambahin consensus BC biar muncul pola X + X'Y, abis itu buang lagi.", "Add the consensus term BC to make an X + X'Y pattern, then remove it again.")),
    expr(T("Sederhanain: **F = A + ABC + AB'C' + CB + C'B'**", "Simplify: **F = A + ABC + AB'C' + CB + C'B'**"),
         ABC, ones("A+ABC+AB'C'+CB+C'B'", ABC), [], "min", "A + BC + B'C'",
         T("Covering: X + XY = X. Suku mana aja yang udah ditelen sama A?", "Covering: X + XY = X. Which terms does A already swallow?"),
         T("Covering: A + ABC + AB'C' = A. Sisanya **A + BC + B'C'** (BC + B'C' itu XNOR dari B dan C).",
           "Covering: A + ABC + AB'C' = A. What's left is **A + BC + B'C'** (BC + B'C' is the XNOR of B and C).")),
    expr(T("Sederhanain: **F = (AB + A'B' + A'B + AB')'**", "Simplify: **F = (AB + A'B' + A'B + AB')'**"),
         ["A", "B"], ones("(AB+A'B'+A'B+AB')'", ["A", "B"]), [], "min", "0",
         T("Isi kurungnya ada 4 suku: semua kombinasi A dan B. Kalau semuanya di-OR, hasilnya apa?",
           "The bracket has 4 terms: every combination of A and B. What do all of them ORed together give?"),
         T("AB + AB' = A dan A'B + A'B' = A', jadi isinya A + A' = 1, dan F = 1' = **0**.",
           "AB + AB' = A and A'B + A'B' = A', so the inside is A + A' = 1 and F = 1' = **0**.")),
    expr(T("Tulis canonical sum: **F(X,Y) = Σ(1, 2)**", "Write the canonical sum: **F(X,Y) = Σ(1, 2)**"),
         ["X", "Y"], [1, 2], [], "canon", "X'Y + XY'",
         T("Tulis nomor minterm dalam biner (2 bit, X duluan). Bit 1 → variabel biasa, bit 0 → pakai '.",
           "Write each minterm number in binary (2 bits, X first). Bit 1 → plain variable, bit 0 → add '."),
         T("1 = 01 → X'Y, 2 = 10 → XY'. Jadi **F = X'Y + XY'** (= X ⊕ Y).", "1 = 01 → X'Y, 2 = 10 → XY'. So **F = X'Y + XY'** (= X ⊕ Y).")),
    expr(T("Tulis canonical sum: **F(A,B,C) = Σ(1, 2, 4, 6)**", "Write the canonical sum: **F(A,B,C) = Σ(1, 2, 4, 6)**"),
         ABC, [1, 2, 4, 6], [], "canon", "A'B'C + A'BC' + AB'C' + ABC'",
         T("Tiap minterm harus punya **semua** variabel (A, B, C). Tulis 1, 2, 4, 6 dalam 3 bit dulu.",
           "Every minterm must contain **all** the variables (A, B, C). Write 1, 2, 4, 6 in 3 bits first."),
         T("1 = 001 → A'B'C, 2 = 010 → A'BC', 4 = 100 → AB'C', 6 = 110 → ABC'. Jadi **F = A'B'C + A'BC' + AB'C' + ABC'**.",
           "1 = 001 → A'B'C, 2 = 010 → A'BC', 4 = 100 → AB'C', 6 = 110 → ABC'. So **F = A'B'C + A'BC' + AB'C' + ABC'**.")),
]

# ================= PR 3 · Karnaugh maps =================
XYZ, WXYZ = ["x", "y", "z"], ["w", "x", "y", "z"]
KHINT = T("Bikin grup sebesar mungkin (1, 2, 4, 8 sel) dan sesedikit mungkin. Grup boleh nyambung lewat pinggir peta.",
          "Make every group as big as possible (1, 2, 4, 8 cells) and use as few groups as possible. Groups may wrap around the edges.")
DHINT = T("Don't care (d) boleh dianggap 1 kalau bikin grup jadi lebih gede. Jangan bikin grup yang isinya d doang.",
          "A don't-care (d) may count as 1 when it makes a group bigger. Never make a group of only d's.")
PR3 = [
    expr(T("K-map, cari minimal sum of products: **F(x,y,z) = Σ(1, 3, 5, 6, 7)**", "K-map, find a minimal sum of products: **F(x,y,z) = Σ(1, 3, 5, 6, 7)**"),
         XYZ, [1, 3, 5, 6, 7], [], "min", "z + xy", KHINT,
         T("Sel 1, 3, 5, 7 semuanya z = 1: satu grup isi 4 → **z**. Sel 6 (110) pasangan sama 7 (111) → **xy**. Jadi **F = z + xy**.",
           "Cells 1, 3, 5, 7 all have z = 1: one group of 4 → **z**. Cell 6 (110) pairs with 7 (111) → **xy**. So **F = z + xy**.")),
    expr(T("K-map: **F(w,x,y,z) = Σ(1, 4, 5, 6, 7, 9, 14, 15)**", "K-map: **F(w,x,y,z) = Σ(1, 4, 5, 6, 7, 9, 14, 15)**"),
         WXYZ, [1, 4, 5, 6, 7, 9, 14, 15], [], "min", "w'x + xy + x'y'z",
         T("Cari grup isi 4 dulu, baru tutup sisanya pakai grup paling gede yang masih muat.", "Look for the groups of 4 first, then cover what's left with the biggest group that fits."),
         T("4, 5, 6, 7 (baris w'x) → **w'x**. 6, 7, 14, 15 → **xy**. 1 (0001) dan 9 (1001) cuma beda di w → **x'y'z**. Jadi **F = w'x + xy + x'y'z**.",
           "4, 5, 6, 7 (row w'x) → **w'x**. 6, 7, 14, 15 → **xy**. 1 (0001) and 9 (1001) differ only in w → **x'y'z**. So **F = w'x + xy + x'y'z**.")),
    expr(T("K-map dengan don't care: **F(w,x,y,z) = Σ(0, 1, 2, 8, 11) + d(3, 9, 15)**", "K-map with don't-cares: **F(w,x,y,z) = Σ(0, 1, 2, 8, 11) + d(3, 9, 15)**"),
         WXYZ, [0, 1, 2, 8, 11], [3, 9, 15], "min", "x'y' + w'x' + x'z", DHINT,
         T("0, 1, 8, d9 → **x'y'**. 0, 1, 2, d3 → **w'x'**. 1, d3, d9, 11 → **x'z** (satu-satunya cara masukin 11 ke grup isi 4). d15 gak kepake. Jadi **F = x'y' + w'x' + x'z**.",
           "0, 1, 8, d9 → **x'y'**. 0, 1, 2, d3 → **w'x'**. 1, d3, d9, 11 → **x'z** (the only way to put 11 in a group of 4). d15 isn't needed. So **F = x'y' + w'x' + x'z**.")),
    expr(T("K-map dengan don't care: **F(A,B,C,D) = Σ(1, 5, 12, 13, 14, 15) + d(7, 9)**", "K-map with don't-cares: **F(A,B,C,D) = Σ(1, 5, 12, 13, 14, 15) + d(7, 9)**"),
         ABCD, [1, 5, 12, 13, 14, 15], [7, 9], "min", "AB + C'D", DHINT,
         T("12, 13, 14, 15 → **AB**. 1, 5, d9, 13 → **C'D** (pakai d9). d7 dibiarin 0. Jadi **F = AB + C'D**.",
           "12, 13, 14, 15 → **AB**. 1, 5, d9, 13 → **C'D** (using d9). d7 stays 0. So **F = AB + C'D**.")),
]

# ================= PR 4 · full adder in structural VHDL =================
XYC = ["X", "Y", "CIN"]
SUM = [m for m in range(8) if bin(m).count("1") % 2]
CARRY = [m for m in range(8) if bin(m).count("1") >= 2]
XOR_NOTE = T(" Boleh pakai ⊕ atau ^ buat XOR.", " You may use ⊕ or ^ for XOR.")
PR4 = [
    expr(T("Full adder (input X, Y, CIN). Output jumlahnya: **S = ?**" + XOR_NOTE["id"], "Full adder (inputs X, Y, CIN). The sum output: **S = ?**" + XOR_NOTE["en"]),
         XYC, SUM, [], "any", "X ⊕ Y ⊕ CIN",
         T("S = 1 kalau jumlah input yang bernilai 1 itu **ganjil**.", "S = 1 when an **odd** number of the inputs are 1."),
         T("Di gambar: U1 = X ⊕ Y, terus U5 = (X ⊕ Y) ⊕ CIN. Jadi **S = X ⊕ Y ⊕ CIN** (SOP-nya X'Y'CIN + X'YCIN' + XY'CIN' + XYCIN).",
           "In the figure: U1 = X ⊕ Y, then U5 = (X ⊕ Y) ⊕ CIN. So **S = X ⊕ Y ⊕ CIN** (as a SOP: X'Y'CIN + X'YCIN' + XY'CIN' + XYCIN)."),
         lhs="S", check="X'Y'CIN + X'YCIN' + XY'CIN' + XYCIN"),
    expr(T("Full adder: output carry-nya, dalam SOP minimal: **COUT = ?**", "Full adder: the carry output, as a minimal sum of products: **COUT = ?**"),
         XYC, CARRY, [], "min", "XY + XCIN + YCIN",
         T("COUT = 1 kalau **paling sedikit dua** input bernilai 1.", "COUT = 1 when **at least two** inputs are 1."),
         T("Tiga gerbang AND (U2–U4) buat tiap pasangan, terus OR3 (U6): **COUT = XY + XCIN + YCIN**.",
           "Three AND gates (U2–U4), one per pair, then an OR3 (U6): **COUT = XY + XCIN + YCIN**."),
         lhs="COUT"),
    {"kind": "num", "q": T("Rangkaian full adder di gambar PR punya berapa gerbang (= berapa component instance di architecture)?",
                           "How many gates does the homework's full-adder figure have (= how many component instances in the architecture)?"),
     "base": 10, "answer": "6", "show": "6",
     "hint": T("Hitung: berapa XOR, berapa AND, berapa OR yang dipakai buat S dan COUT?", "Count them: how many XORs, ANDs and ORs build S and COUT?"),
     "sol": T("2 XOR (U1, U5) + 3 AND (U2–U4) + 1 OR3 (U6) = **6**, jadi U1–U6.", "2 XORs (U1, U5) + 3 ANDs (U2–U4) + 1 OR3 (U6) = **6**, so U1–U6.")},
    paper(T("Tulis program **VHDL struktural** (entity + architecture) buat full adder itu.", "Write the **structural VHDL** program (entity + architecture) for that full adder."),
          "entity full_adder (X, Y, CIN: in; S, COUT: out) + architecture with U1–U6",
          T("""```
library IEEE;
use IEEE.std_logic_1164.all;

entity full_adder is
  port ( X, Y, CIN : in  STD_LOGIC;
         S, COUT   : out STD_LOGIC );
end full_adder;

architecture full_adder_s of full_adder is
  signal X_xor_Y, X_CIN, Y_CIN, X_Y : STD_LOGIC;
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
```
Cek punya lu: tiap gerbang = 1 baris port map, tiap kabel di dalam = 1 signal.""", """```
library IEEE;
use IEEE.std_logic_1164.all;

entity full_adder is
  port ( X, Y, CIN : in  STD_LOGIC;
         S, COUT   : out STD_LOGIC );
end full_adder;

architecture full_adder_s of full_adder is
  signal X_xor_Y, X_CIN, Y_CIN, X_Y : STD_LOGIC;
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
```
Check yours: one port map line per gate, one signal per internal wire."""),
          T("Struktural = satu component instance per gerbang, satu signal per kabel di dalam.", "Structural = one component instance per gate, one signal per internal wire.")),
]

# ================= PR 5 · PLDs and decoders =================
F1, F2, F3 = "A'BCD + AC'D' + B'CD", "A'B + AB' + C'D + CD'", "(A + B + CD)(A' + B + C' + D) + A'B'C'"
PR5 = [
    expr(T(f"Sederhanain: **F1 = {F1}**", f"Simplify: **F1 = {F1}**"), ABCD, ones(F1, ABCD), [], "min", "A'CD + B'CD + AC'D'",
         T("Ubah ke minterm dulu, terus pakai K-map. Hati-hati: 15 gak ada di F1.", "Turn it into minterms first, then use a K-map. Careful: 15 is not in F1."),
         T("A'BCD = 7, AC'D' = 8, 12, B'CD = 3, 11 → F1 = Σ(3, 7, 8, 11, 12). 3+7 → A'CD, 3+11 → B'CD, 8+12 → AC'D'. Jadi **F1 = A'CD + B'CD + AC'D'**.",
           "A'BCD = 7, AC'D' = 8, 12, B'CD = 3, 11 → F1 = Σ(3, 7, 8, 11, 12). 3+7 → A'CD, 3+11 → B'CD, 8+12 → AC'D'. So **F1 = A'CD + B'CD + AC'D'**.")),
    expr(T(f"Sederhanain: **F2 = {F2}**", f"Simplify: **F2 = {F2}**"), ABCD, ones(F2, ABCD), [], "min", F2,
         T("Cek dulu di K-map: ada grup isi 4 gak? Kalau gak ada, mungkin udah minimal.", "Check the K-map first: is there any group of 4? If not, it may already be minimal."),
         T("Udah minimal: nol-nya cuma di 0, 3, 12, 15, jadi gak ada grup isi 4. Butuh 4 grup isi 2: **F2 = A'B + AB' + C'D + CD'** (= A ⊕ B + C ⊕ D).",
           "It's already minimal: the zeros are only at 0, 3, 12, 15, so there is no group of 4. It needs four groups of 2: **F2 = A'B + AB' + C'D + CD'** (= A ⊕ B + C ⊕ D).")),
    expr(T(f"Sederhanain: **F3 = {F3}**", f"Simplify: **F3 = {F3}**"), ABCD, ones(F3, ABCD), [], "min", "B + C' + D",
         T("Gampangnya: cari kapan F3 = 0. Atau keluarin B dulu: (X + B)(Y + B) = B + XY.", "The easy way: find when F3 = 0. Or factor B out first: (X + B)(Y + B) = B + XY."),
         T("(X + B)(Y + B) = B + XY dengan X = A + CD, Y = A' + C' + D → F3 = B + AC' + AD + CD + A'B'C'. B + B'A'C' = B + A'C', terus AC' + A'C' = C', C' + CD = C' + D, D nelen AD. "
           "**F3 = B + C' + D**. Cek: F3 = 0 cuma kalau B = 0, C = 1, D = 0 (minterm 2 dan 10).",
           "(X + B)(Y + B) = B + XY with X = A + CD, Y = A' + C' + D → F3 = B + AC' + AD + CD + A'B'C'. B + B'A'C' = B + A'C', then AC' + A'C' = C', C' + CD = C' + D, and D covers AD. "
           "**F3 = B + C' + D**. Check: F3 = 0 only for B = 0, C = 1, D = 0 (minterms 2 and 10).")),
    {"kind": "num", "q": T("PLA buat F1, F2, F3 yang udah disederhanain: AND array-nya butuh berapa **product term**? (gak ada yang dipakai bareng)",
                           "A PLA for the simplified F1, F2, F3: how many **product terms** does its AND array need? (none are shared)"),
     "base": 10, "answer": "10", "show": "10",
     "hint": T("Hitung suku di tiap fungsi yang udah disederhanain, terus jumlahin.", "Count the terms of each simplified function, then add them up."),
     "sol": T("F1 punya 3 (A'CD, B'CD, AC'D'), F2 punya 4 (A'B, AB', C'D, CD'), F3 punya 3 (B, C', D): **10**. Jadi PLA-nya 4 input, 10 product term, 3 output.",
              "F1 has 3 (A'CD, B'CD, AC'D'), F2 has 4 (A'B, AB', C'D, CD'), F3 has 3 (B, C', D): **10**. So the PLA has 4 inputs, 10 product terms, 3 outputs.")},
    {"kind": "list", "q": T("Decoder 4-ke-16 (output active-low) + NAND buat **F(A,B,C,D) = Σ(0, 4, 5, 8, 12, 13, 14)**. Output decoder **Y berapa aja** yang masuk ke NAND?",
                            "A 4-to-16 decoder (active-low outputs) + a NAND for **F(A,B,C,D) = Σ(0, 4, 5, 8, 12, 13, 14)**. **Which outputs Y** go into the NAND?"),
     "lhs": "Y", "answer": [0, 4, 5, 8, 12, 13, 14], "show": "Y0, Y4, Y5, Y8, Y12, Y13, Y14",
     "hint": T("Decoder = generator minterm: output Yi aktif cuma buat minterm i. Ketik nomornya dipisah koma.",
               "A decoder generates minterms: output Yi is active only for minterm i. Type the numbers separated by commas."),
     "sol": T("Ambil output yang nomornya ada di Σ: **Y0, Y4, Y5, Y8, Y12, Y13, Y14**. Karena active-low, OR dari semuanya = NAND (DeMorgan): satu NAND 7 input.",
              "Take the outputs whose numbers are in Σ: **Y0, Y4, Y5, Y8, Y12, Y13, Y14**. They're active-low, so their OR is a NAND (DeMorgan): one 7-input NAND.")},
    {"kind": "list", "q": T(f"Decoder 4-ke-16 + NAND buat **F(A,B,C,D) = {F1}**. Output Y berapa aja yang masuk ke NAND?",
                            f"A 4-to-16 decoder + a NAND for **F(A,B,C,D) = {F1}**. Which outputs Y go into the NAND?"),
     "lhs": "Y", "answer": sorted(ones(F1, ABCD)), "show": "Y3, Y7, Y8, Y11, Y12",
     "hint": T("Decoder gak bisa pakai bentuk sederhana: ubah dulu tiap suku jadi minterm (suku yang kurang variabel = lebih dari 1 minterm).",
               "A decoder can't use a simplified form: expand every term to minterms first (a term missing a variable covers more than one minterm)."),
     "sol": T("A'BCD = 7, AC'D' → 8 dan 12, B'CD → 3 dan 11. Jadi F = Σ(3, 7, 8, 11, 12): **Y3, Y7, Y8, Y11, Y12** ke NAND 5 input.",
              "A'BCD = 7, AC'D' → 8 and 12, B'CD → 3 and 11. So F = Σ(3, 7, 8, 11, 12): **Y3, Y7, Y8, Y11, Y12** into a 5-input NAND.")},
]
assert sorted(ones(F1, ABCD)) == [3, 7, 8, 11, 12]

# ================= PR 6 · 8-to-1 multiplexer =================
MUX_ON = [0, 4, 5, 8, 12, 13, 14]


def mux_data(sel):
    var = [v for v in ABCD if v not in sel][0]
    data = []
    for s in range(8):
        pair = []
        for bit in (0, 1):
            val = dict(zip(sel, (s >> (2 - k) & 1 for k in range(3)))); val[var] = bit
            pair.append(int(sum(val[v] << (3 - k) for k, v in enumerate(ABCD)) in MUX_ON))
        data.append({(0, 0): "0", (1, 1): "1", (0, 1): var, (1, 0): var + "'"}[tuple(pair)])
    assert mux_ones(sel, data, ABCD) == set(MUX_ON)
    return var, data


MHINT = T("Tiap nilai select punya 2 baris truth table (variabel data = 0 dan = 1). Liat F di dua baris itu: 0,0 → 0; 1,1 → 1; 0,1 → variabelnya; 1,0 → variabelnya pakai '.",
          "Each select value has 2 truth-table rows (the data variable = 0 and = 1). Look at F in those two rows: 0,0 → 0; 1,1 → 1; 0,1 → the variable; 1,0 → the variable with '.")
PR6 = []
for sel in (["B", "C", "D"], ["A", "B", "C"]):
    var, data = mux_data(sel)
    s = "".join(sel)
    rows = "; ".join(f"D{k} = {d}" for k, d in enumerate(data))
    PR6.append({"kind": "cells", "q": T(f"MUX 8-ke-1 buat **F(A,B,C,D) = Σ(0, 4, 5, 8, 12, 13, 14)**. Select = **{s}** ({sel[0]} = MSB), data = **{var}**. Isi D0–D7 (0, 1, {var}, atau {var}').",
                                        f"An 8-to-1 MUX for **F(A,B,C,D) = Σ(0, 4, 5, 8, 12, 13, 14)**. Selects = **{s}** ({sel[0]} = MSB), data = **{var}**. Fill in D0–D7 (0, 1, {var}, or {var}')."),
                "cols": [f"D{k}" for k in range(8)], "answer": [data], "show": ", ".join(f"D{k}={d}" for k, d in enumerate(data)),
                "hint": MHINT, "sol": T(f"Pasangan baris per select {s}: {rows}.", f"Row pairs per select {s}: {rows}.")})
assert PR6[0]["answer"] == [["1", "0", "0", "0", "1", "1", "A", "0"]] and PR6[1]["answer"] == [["D'", "0", "1", "0", "D'", "0", "1", "D'"]]  # the teacher's answers

# ================= PR 7 · state machine analysis =================
COLS = ["00", "01", "11", "10"]
QS = ["00", "01", "10", "11"]   # state codes written Q0Q1, the lecturer's order (A = 00, B = 01, C = 10, D = 11)
FSM = ["Q1", "Q0", "X", "Y"]


def nxt(q1, q0, x, y): return 1 - x, x & y, (x & y & q0) | q1   # D1 = X', D0 = XY, Z = XYQ0 + Q1


NEXT = [[f"{nxt(int(q[1]), int(q[0]), int(c[0]), int(c[1]))[1]}{nxt(int(q[1]), int(q[0]), int(c[0]), int(c[1]))[0]}" for c in COLS] for q in QS]   # Q0*Q1*
ZOUT = [[str(nxt(int(q[1]), int(q[0]), int(c[0]), int(c[1]))[2]) for c in COLS] for q in QS]
CIRCUIT = T("Rangkaian PR: 2 D flip-flop (Q1, Q0), AND X·Y → D0, NOT X → D1, Z = OR dari Q1 dan (XY AND Q0).",
            "The homework circuit: 2 D flip-flops (Q1, Q0), an AND X·Y → D0, a NOT X → D1, Z = the OR of Q1 and (XY AND Q0).")
fsm_on = lambda f: [m for m in range(16) if f(*(m >> (3 - k) & 1 for k in range(4)))]
PR7 = [
    expr(T(CIRCUIT["id"] + " Excitation equation: **D0 = ?**", CIRCUIT["en"] + " Excitation equation: **D0 = ?**"),
         FSM, fsm_on(lambda q1, q0, x, y: x & y), [], "any", "XY",
         T("Liat kabel apa yang masuk ke input D flip-flop Q0.", "Look at what is wired into the D input of flip-flop Q0."),
         T("D0 dapet output AND dari X dan Y: **D0 = XY**.", "D0 gets the AND of X and Y: **D0 = XY**."), lhs="D0"),
    expr(T(CIRCUIT["id"] + " **D1 = ?**", CIRCUIT["en"] + " **D1 = ?**"),
         FSM, fsm_on(lambda q1, q0, x, y: 1 - x), [], "any", "X'",
         T("Apa yang masuk ke D flip-flop Q1?", "What goes into the D input of flip-flop Q1?"),
         T("Inverter dari X: **D1 = X'**.", "An inverter on X: **D1 = X'**."), lhs="D1"),
    expr(T(CIRCUIT["id"] + " Output equation: **Z = ?**", CIRCUIT["en"] + " Output equation: **Z = ?**"),
         FSM, fsm_on(lambda q1, q0, x, y: (x & y & q0) | q1), [], "any", "XYQ0 + Q1",
         T("Z = OR dari dua hal. Tulis dua-duanya.", "Z is an OR of two things. Write both."),
         T("**Z = XYQ0 + Q1**.", "**Z = XYQ0 + Q1**."), lhs="Z"),
    {"kind": "cells", "q": T("Isi transition table: Q0*Q1* (state berikutnya, 2 bit, urutan bit kayak dosen: **Q0 dulu**) buat tiap state Q0Q1 dan input XY. D flip-flop: Q* = D.",
                             "Fill in the transition table: Q0*Q1* (the next state, 2 bits, in the lecturer's bit order: **Q0 first**) for every state Q0Q1 and input XY. D flip-flops: Q* = D."),
     "rows": ["Q0Q1 = " + q for q in QS], "cols": ["XY=" + c for c in COLS], "answer": NEXT,
     "show": "; ".join(f"{q}: " + " ".join(r) for q, r in zip(QS, NEXT)),
     "hint": T("Q1* = D1 = X', Q0* = D0 = XY. Perhatiin: state berikutnya cuma tergantung input, bukan state sekarang.",
               "Q1* = D1 = X', Q0* = D0 = XY. Notice: the next state depends only on the input, not on the current state."),
     "sol": T("Q0* = XY, Q1* = X', jadi tiap baris sama: XY=00 → 01, 01 → 01, 11 → 10, 10 → 00. Sama kayak tabel dosen.",
              "Q0* = XY, Q1* = X', so every row is the same: XY=00 → 01, 01 → 01, 11 → 10, 10 → 00. Same as the lecturer's table.")},
    {"kind": "cells", "q": T("Isi output table: **Z** buat tiap state Q0Q1 dan input XY.", "Fill in the output table: **Z** for every state Q0Q1 and input XY."),
     "rows": ["Q0Q1 = " + q for q in QS], "cols": ["XY=" + c for c in COLS], "answer": ZOUT,
     "show": "; ".join(f"{q}: " + " ".join(r) for q, r in zip(QS, ZOUT)),
     "hint": T("Z = XYQ0 + Q1. Kalau Q1 = 1, Z langsung 1.", "Z = XYQ0 + Q1. When Q1 = 1, Z is 1 straight away."),
     "sol": T("State 01 dan 11 (Q1 = 1): Z = 1 semua. State 10 (Q0 = 1): Z = 1 cuma di XY = 11. State 00: Z = 0 semua.",
              "States 01 and 11 (Q1 = 1): Z = 1 everywhere. State 10 (Q0 = 1): Z = 1 only at XY = 11. State 00: Z = 0 everywhere.")},
    {"kind": "text", "q": T("Dosen namain state-nya A = 00, B = 01, C = 10, D = 11 (Q0Q1). State mana yang **gak pernah bisa dicapai** (gak ada panah masuk)?",
                            "The lecturer names the states A = 00, B = 01, C = 10, D = 11 (Q0Q1). Which state can **never be reached** (no arrow goes into it)?"),
     "lhs": "state", "answer": ["11", "d"], "show": "D (11)",
     "hint": T("Liat transition table: next state apa aja yang pernah muncul?", "Look at the transition table: which next states ever appear?"),
     "sol": T("Next state-nya cuma 01, 10, atau 00 (Q0* = XY dan Q1* = X' gak bisa dua-duanya 1). Jadi **D = 11** gak pernah dicapai.",
              "The next state is only ever 01, 10 or 00 (Q0* = XY and Q1* = X' can't both be 1). So **D = 11** is never reached.")},
    {"kind": "text", "q": T("Mesin ini **Mealy** atau **Moore**?", "Is this a **Mealy** or a **Moore** machine?"),
     "answer": ["mealy"], "show": "Mealy",
     "hint": T("Output Z tergantung state aja, atau juga input X, Y?", "Does output Z depend only on the state, or on the inputs X, Y too?"),
     "sol": T("Z = XYQ0 + Q1 pakai input X dan Y, jadi **Mealy**.", "Z = XYQ0 + Q1 uses the inputs X and Y, so it's **Mealy**.")},
]
assert NEXT == [["01", "01", "10", "00"]] * 4   # the lecturer's transition table
assert ZOUT == [list("0000"), list("1111"), list("0010"), list("1111")]

# ================= PR 8 · modulo-9 counter with a 74x163 =================
QN = ["QD", "QC", "QB", "QA"]


def cycle(pins, start=0):
    seen = counter163(pins, start, 40)[20:]
    loop = seen[:seen.index(seen[0], 1)]
    k = loop.index(start) if start in loop else 0
    return loop[k:] + loop[:k]


bit = lambda q, k: q >> k & 1
assert cycle(lambda q: {"CLR_L": 1, "LD_L": 1 - bit(q, 3), "ENP": 1, "ENT": 1, "D": 0}) == list(range(9))
assert len(cycle(lambda q: {"CLR_L": 1, "LD_L": 0 if bit(q, 3) and bit(q, 0) else 1, "ENP": 1, "ENT": 1, "D": 0})) == 10
assert cycle(lambda q: {"CLR_L": 1, "LD_L": 0 if q == 15 else 1, "ENP": 1, "ENT": 1, "D": 7}, 7) == list(range(7, 16))
PR8 = [
    {"kind": "text", "q": T("PR: counter **modulo 9** pakai 74x163 dengan input **LD_L**. Di jawaban dosen, LD_L dicolok ke apa? (tulis pakai RCO)",
                            "Homework: a **modulo-9** counter with a 74x163 using the **LD_L** input. In the lecturer's answer, what drives LD_L? (write it with RCO)"),
     "lhs": "LD_L", "answer": ["rco'", "rco’", "(rco)'", "notrco"], "show": "RCO'",
     "hint": T("RCO = 1 cuma pas counter di 15. LD_L itu active-low.", "RCO = 1 only when the counter is at 15. LD_L is active-low."),
     "sol": T("**LD_L = RCO'**: RCO lewat satu gerbang NOT. Di 15, RCO = 1 → LD_L = 0 → clock berikutnya load DCBA.",
              "**LD_L = RCO'**: RCO through one NOT gate. At 15, RCO = 1 → LD_L = 0 → the next clock loads DCBA.")},
    {"kind": "text", "q": T("Cara dosen: LD_L = RCO' (RCO lewat NOT, jadi load pas counter di 15). Biar modulo 9, nilai yang di-load **DCBA** = ? (4 bit)",
                            "The lecturer's way: LD_L = RCO' (RCO through a NOT gate, so it loads when the counter is at 15). For modulo 9, which value is loaded? **DCBA** = ? (4 bits)"),
     "lhs": "DCBA", "answer": ["0111"], "show": "0111",
     "hint": T("Hitung mundur dari 15: 9 state yang terakhir mulai dari berapa?", "Count back from 15: the last 9 states start where?"),
     "sol": T("7, 8, …, 15 = 9 state. Jadi load **7 = 0111**.", "7, 8, …, 15 = 9 states. So load **7 = 0111**.")},    {"kind": "cells", "q": T("Pin lain di-set ke berapa biar counter-nya jalan terus?", "What do the other pins get so the counter keeps counting?"),
     "cols": ["CLR_L", "ENP", "ENT"], "answer": [["1", "1", "1"]], "show": "CLR_L=1, ENP=1, ENT=1",
     "hint": T("CLR_L itu active-low (0 = clear). ENP dan ENT harus dua-duanya aktif biar ngitung.", "CLR_L is active-low (0 = clear). ENP and ENT must both be on for it to count."),
     "sol": T("**CLR_L = 1** (gak pernah clear), **ENP = ENT = 1** (selalu ngitung).", "**CLR_L = 1** (never clear), **ENP = ENT = 1** (always count).")},
    expr(T("Cara lain (bukan jawaban dosen, tapi juga bener): counter **modulo 9** pakai 74x163, hitung 0 → 1 → … → 8 → 0, pakai **LD_L** (active-low, load sinkron). **LD_L = ?** (variabel: QD QC QB QA, QD = MSB)",
           "Another way (not the lecturer's answer, but also correct): a **modulo-9** counter with a 74x163, counting 0 → 1 → … → 8 → 0, using **LD_L** (active-low, synchronous load). **LD_L = ?** (variables: QD QC QB QA, QD = MSB)"),
         QN, list(range(8)), list(range(9, 16)), "any", "QD'",
         T("Load-nya **sinkron**: kejadian di clock berikutnya. Jadi decode state **terakhir** (8), bukan 9. Di antara 0–8, bit apa yang cuma 1 di angka 8?",
           "The load is **synchronous**: it happens on the next clock. So decode the **last** state (8), not 9. Among 0–8, which bit is 1 only at 8?"),
         T("LD_L harus 0 cuma di state 8 = 1000. Di 0–8 cuma 8 yang QD-nya 1, jadi **LD_L = QD'** (satu inverter). State 9–15 gak pernah muncul, jadi gak usah dipikirin.",
           "LD_L must be 0 only at state 8 = 1000. Among 0–8 only 8 has QD = 1, so **LD_L = QD'** (one inverter). States 9–15 never happen, so they don't matter."),
         lhs="LD_L"),
    {"kind": "text", "q": T("Cara lain itu (LD_L = QD'): waktu LD_L = 0, nilai apa yang di-load? Input **D C B A** = ? (4 bit)", "In that other way (LD_L = QD'): when LD_L = 0, what value is loaded? Inputs **D C B A** = ? (4 bits)"),
     "lhs": "DCBA", "answer": ["0000"], "show": "0000",
     "hint": T("Abis 8, counter harus balik ke state pertama.", "After 8 the counter must go back to its first state."),
     "sol": T("Abis 8 balik ke 0, jadi **DCBA = 0000** (semua ke ground).", "After 8 it goes back to 0, so **DCBA = 0000** (all tied to ground).")},
    {"kind": "num", "q": T("Jebakan: kalau LD_L di-decode di **9** (LD_L = (QD·QA)') dan load 0000, counternya muter lewat **berapa state**?",
                           "The trap: if LD_L decodes **9** (LD_L = (QD·QA)') and loads 0000, how many **states** does the counter go through?"),
     "base": 10, "answer": "10", "show": "10",
     "hint": T("Load sinkron: di state 9 LD_L = 0, tapi state 9 tetap ada selama 1 clock.", "Synchronous load: at state 9 LD_L = 0, but state 9 still lasts one clock."),
     "sol": T("0 → … → 9 → 0: **10 state**, jadi modulo 10, bukan 9. Makanya decode 8 = N − 1.", "0 → … → 9 → 0: **10 states**, so modulo 10, not 9. That's why you decode 8 = N − 1.")},

]

SETS = [
    (1, T("Konversi sistem bilangan", "Number system conversions"), PR1 + BONUS),
    (2, T("Aljabar switching", "Switching algebra"), PR2),
    (3, T("Karnaugh map", "Karnaugh maps"), PR3),
    (4, T("VHDL struktural: full adder", "Structural VHDL: full adder"), PR4),
    (5, T("PLD dan decoder", "PLDs and decoders"), PR5),
    (6, T("Multiplexer", "Multiplexers"), PR6),
    (7, T("Analisis state machine", "State machine analysis"), PR7),
    (8, T("Counter modulo-N (74x163)", "Modulo-N counters (74x163)"), PR8),
]
FIGS = {4: "img/hw/hw4-full-adder.png", 7: "img/hw/hw7-state-machine.png", 8: "img/hw/hw8-74x163.png"}  # the homework's own drawing, shown above every question
out = [{"pr": n, "title": t, "items": items, **({"fig": FIGS[n]} if n in FIGS else {})} for n, t, items in SETS]
for f in FIGS.values():
    assert os.path.isfile(os.path.join(os.path.dirname(OUT), f)), "figure not found: " + f
for s in out:
    for it in s["items"]:
        assert it["kind"] in ("num", "expr", "list", "cells", "text", "paper") and "id" in it["q"] and "en" in it["sol"], it
json.dump(out, open(OUT, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("wrote", os.path.relpath(OUT), "-", ", ".join(f"PR {s['pr']}: {len(s['items'])}" for s in out))
