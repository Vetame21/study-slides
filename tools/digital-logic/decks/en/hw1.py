"""PR 1 (Sep 4) · Number system conversions, as a tutor-style deck (English twin of decks/hw1.py). Built by make_learn.py.
Every step list is computed here from the number itself, and every answer is checked with logic.py."""
from fractions import Fraction
from blocks import *  # noqa: F401,F403
from logic import to_dec, from_dec, dec_text, check_conv, DIGITS

CHAPTER = 1
TITLE = "Number system conversions"
SUB = "HW Sep 4: binary, octal, decimal, hex, plus base 3"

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
        note = (f"Digit **{d}** is in position **{k}**, so it's worth {d} × {pw(base, k)}." if row == 1 else
                "A 0 digit adds 0, but its position still counts." if d == "0" else
                "Right of the point the powers are **negative**: 2⁻¹ = 0.5, 2⁻² = 0.25, and so on." if k == -1 else "")
        plan.append((row, [["digit", d], ["position", k], ["value", dec_text(v)]], f"sum = {dec_text(total)}", note))
    assert total == to_dec(s, base)
    plan.append((len(terms), [["sum", dec_text(total)]], f"{b(s, base)} = {b(dec_text(total), 10)}", "Add up all the values. Done."))
    return steps("\n".join(lines), plan, title)


def division_steps(n, base, title):
    """Decimal integer -> base: divide again and again, read the remainders from the bottom up."""
    lines, rows, x = [], [], n
    while x:
        q, r = divmod(x, base)
        lines.append(f"{x} ÷ {base} = {q}  rem {DIGITS[r]}")
        rows.append((x, q, DIGITS[r])); x = q
    plan, rem = [], ""
    for k, (x, q, r) in enumerate(rows, 1):
        rem = r + rem
        note = ("Keep dividing by the base. The **remainder** is the rightmost digit." if k == 1 else
                "The quotient is 0 → stop. This last remainder is the **leftmost** digit." if q == 0 else "")
        plan.append((k, [["divided", x], ["quotient", q], ["remainder", r]], f"digits (read from the bottom): {rem}", note))
    assert rem == from_dec(n, base)
    plan.append((len(rows), [["result", rem]], f"{b(str(n), 10)} = {b(rem, base)}", "Remainders are read **from the bottom up**."))
    return steps("\n".join(lines), plan, title)


def group_steps(s, size, base, title):
    """Binary -> octal (size 3) or hex (size 4): pad, cut into groups from the point, one digit per group."""
    whole, _, frac = s.partition(".")
    pw_ = whole.zfill(-(-len(whole) // size) * size)
    pf = frac.ljust(-(-len(frac) // size) * size, "0") if frac else ""
    groups = [pw_[k:k + size] for k in range(0, len(pw_), size)]
    fgroups = [pf[k:k + size] for k in range(0, len(pf), size)]
    lines = [f"{g} → {DIGITS[int(g, 2)]}" for g in groups] + ([". (point)"] if fgroups else []) + [f"{g} → {DIGITS[int(g, 2)]}" for g in fgroups]
    plan, res = [], ""
    pad_l, pad_r = len(pw_) - len(whole), len(pf) - len(frac)
    for k, g in enumerate(groups, 1):
        res += DIGITS[int(g, 2)]
        note = (f"Cut into **{size}-bit groups going left from the point**." + (f" The leftmost one is {pad_l} bit(s) short → add **0s on the left**." if pad_l else "")) if k == 1 else ""
        plan.append((k, [["group", g], ["digit", DIGITS[int(g, 2)]]], res, note))
    if fgroups:
        res += "."
        plan.append((len(groups) + 1, [], res, f"The fraction part is cut **going right from the point**."))
        for k, g in enumerate(fgroups, 1):
            res += DIGITS[int(g, 2)]
            note = (f"The last group is {pad_r} bit(s) short → add **0s on the right** (not the left!)." if k == len(fgroups) and pad_r else "")
            plan.append((len(groups) + 1 + k, [["group", g], ["digit", DIGITS[int(g, 2)]]], res, note))
    check_conv(s, 2, res, base)
    plan.append((len(lines), [["result", res]], f"{b(s, 2)} = {b(res, base)}", "Done, no need to go through decimal."))
    return steps("\n".join(lines), plan, title)


def expand_steps(s, base, title):
    """Octal/hex -> binary: each digit becomes 3 or 4 bits."""
    size = 3 if base == 8 else 4
    whole, _, frac = s.partition(".")
    lines = [f"{d} → {DIGITS.index(d):0{size}b}" for d in whole] + ([". (point)"] if frac else []) + [f"{d} → {DIGITS.index(d):0{size}b}" for d in frac]
    plan, res = [], ""
    for k, d in enumerate(whole, 1):
        res += f"{DIGITS.index(d):0{size}b}"
        note = (f"Each digit becomes **exactly {size} bits**, don't drop its leading zeros." if k == 1 else
                f"A 0 digit still becomes **{'0' * size}**." if d == "0" else "")
        plan.append((k, [["digit", d], ["bits", f"{DIGITS.index(d):0{size}b}"]], res, note))
    if frac:
        res += "."
        plan.append((len(whole) + 1, [], res, ""))
        for k, d in enumerate(frac, 1):
            res += f"{DIGITS.index(d):0{size}b}"
            plan.append((len(whole) + 1 + k, [["digit", d], ["bits", f"{DIGITS.index(d):0{size}b}"]], res, ""))
    tidy = res.lstrip("0") or "0"
    if "." in tidy: tidy = tidy.rstrip("0").rstrip(".")
    if tidy.startswith("."): tidy = "0" + tidy
    check_conv(s, base, tidy, 2)
    plan.append((len(lines), [["result", tidy]], f"{b(s, base)} = {b(tidy, 2)}",
                 "Last: zeros on the **far left** (and on the far right after the point) can be dropped."))
    return steps("\n".join(lines), plan, title)


# the homework's answers, all checked
ANS1 = [("1101011", 2, "6B", 16), ("174003", 8, "1111100000000011", 2), ("10100.1101", 2, "14.D", 16),
        ("F3A5", 16, "1111001110100101", 2), ("101111.0111", 2, "57.34", 8), ("15C.38", 16, "101011100.00111", 2)]
ANS2 = [("1101011", 2, "107"), ("174003", 8, "63491"), ("10100.1101", 2, "20.8125"),
        ("F3A5", 16, "62373"), ("12010", 3, "138"), ("15C.38", 16, "348.21875")]
for s, fb, want, tb in ANS1: check_conv(s, fb, want, tb)
for s, fb, want in ANS2: check_conv(s, fb, want, 10)

SLIDES = [
    section("Number system conversions", "HW Sep 4. Every problem here uses just **two tricks**: *multiply by position* to get to decimal, *cut into groups* for binary ↔ octal/hex."),

    slide("The homework",
        md("""
        **1.** Convert: (a) 1101011₂ = ?₁₆ (b) 174003₈ = ?₂ (c) 10100.1101₂ = ?₁₆ (d) F3A5₁₆ = ?₂ (e) 101111.0111₂ = ?₈ (f) 15C.38₁₆ = ?₂

        **2.** Convert to decimal: (a) 1101011₂ (b) 174003₈ (c) 10100.1101₂ (d) F3A5₁₆ (e) 12010₃ (f) 15C.38₁₆
        """),
        tutor("""
        The teacher said to study from the homework. So we don't memorize the answers, we learn the **tricks**: after this deck you can do the same problems with **other numbers**.
        """)),

    slide("Goals for this homework",
        goals("Convert a number in **any base** to decimal (including ones with a point)",
              "Convert **binary ↔ octal** (3-bit groups) and **binary ↔ hex** (4-bit groups) without going through decimal",
              "Convert **decimal → binary** by dividing by 2 again and again",
              "Avoid the traps: **adding 0s on the wrong side**, dropping zeros in the middle, digits outside the base")),

    section("Trick 1: to decimal", "Each digit is multiplied by **the base to the power of its position**, then everything is added."),

    slide("Place value",
        md("""
        In decimal, 345 = 3×10² + 4×10¹ + 5×10⁰. Other bases work **exactly the same**, just with the base in place of 10.

        | Base | Allowed digits | Example |
        |---|---|---|
        | 2 (binary) | 0 1 | 1101₂ |
        | 3 | 0 1 2 | 12010₃ |
        | 8 (octal) | 0–7 | 174003₈ |
        | 10 (decimal) | 0–9 | 107₁₀ |
        | 16 (hex) | 0–9, A=10 B=11 C=12 D=13 E=14 F=15 | F3A5₁₆ |
        """),
        tutor("""
        Positions are counted **from the point going left, starting at 0**: position 0, 1, 2, … Right of the point: −1, −2, −3, …
        """)),

    slide("Binary → decimal (HW 2a)",
        to_dec_steps("1101011", 2, "1101011₂ → decimal"),
        tutor("To go fast: memorize the powers of 2 → **1 2 4 8 16 32 64 128 256**. Then just add the ones whose digit is 1: 64+32+8+2+1 = **107**.")),

    slide("With a point (HW 2c)",
        to_dec_steps("10100.1101", 2, "10100.1101₂ → decimal"),
        md("Right of the point: **0.5  0.25  0.125  0.0625** (keep halving)."),
        trap("Right of the point the powers start at **−1**, not 0. Start at 0 and every value comes out 2× too big.")),

    slide("Octal & hex → decimal (HW 2b, 2d)",
        to_dec_steps("F3A5", 16, "F3A5₁₆ → decimal"),
        md(f"""
        Octal works the same, with base 8: 174003₈ = 1×8⁵ + 7×8⁴ + 4×8³ + 0 + 0 + 3 = 32768 + 28672 + 2048 + 3 = **63491**.
        """),
        trap("Replace hex letters with their **values** first: F = 15, A = 10. Don't treat them like a digit 1 or skip them.")),

    slide("Hex with a point (HW 2f)",
        to_dec_steps("15C.38", 16, "15C.38₁₆ → decimal"),
        tutor("16⁻¹ = 1/16 = 0.0625 and 16⁻² = 1/256. So .38₁₆ = 3/16 + 8/256 = 0.1875 + 0.03125 = **0.21875**.")),

    slide("Base 3 (HW 2e)",
        to_dec_steps("12010", 3, "12010₃ → decimal"),
        trap("Base 3 only has the digits **0, 1, 2**. If an exam question has a 3 in a base-3 number, it's a typo or a trap.")),

    section("Trick 2: cut into groups", "Binary ↔ octal uses **3-bit** groups, binary ↔ hex uses **4-bit** groups. No need to go through decimal."),

    slide("Why can we cut?",
        md("""
        8 = 2³ and 16 = 2⁴. So **one octal digit = exactly 3 bits**, **one hex digit = exactly 4 bits**.

        | Octal | Binary | | Hex | Binary | | Hex | Binary |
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
        tutor("No need to memorize this table: each row is just the number written in binary. **8 4 2 1** → C = 12 = 8+4 = 1100.")),

    slide("Binary → hex (HW 1a)",
        group_steps("1101011", 4, 16, "1101011₂ → hex"),
        trap("Cut **from the right** (from the point). Cut from the left: 1101 011 → D3, **wrong**. The right way: 0110 1011 → **6B**.")),

    slide("Binary → hex with a point (HW 1c)",
        group_steps("10100.1101", 4, 16, "10100.1101₂ → hex")),

    slide("Binary → octal with a point (HW 1e)",
        group_steps("101111.0111", 3, 8, "101111.0111₂ → octal"),
        trap("""
        The fraction part: **.011 1** → the last group gets a zero on the **right**, making **100** = 4. The result is **57.34₈**.
        Put the zeros on the left (001 = 1) and you get 57.31₈, **wrong**: a 0 on the right of a fraction doesn't change its value, a 0 on the left does.
        """)),

    slide("Octal → binary (HW 1b)",
        expand_steps("174003", 8, "174003₈ → binary"),
        trap("A **0 digit in the middle still becomes 000**. Drop it and the bits shift, and the value is completely different.")),

    slide("Hex → binary (HW 1d, 1f)",
        expand_steps("15C.38", 16, "15C.38₁₆ → binary"),
        md("HW 1d works the same way: F3A5₁₆ → 1111 0011 1010 0101 = **1111001110100101₂**.")),

    section("Bonus: decimal → binary", "Not in the homework, but it's the reverse of Trick 1 and comes up often."),

    slide("Divide by 2 again and again",
        division_steps(107, 2, "107₁₀ → binary"),
        tutor("Check it backwards: the result is **1101011₂**, exactly the number in HW 2a, worth 107. So these two tricks undo each other."),
        md("Want octal or hex? Divide by **8** or **16** the same way: 107 ÷ 16 = 6 rem 11 (B) → **6B₁₆**.")),

    slide("Summary",
        cards(("→ decimal", "digit × base^position, add them up. Right of the point: powers −1, −2, …"),
              ("binary → octal / hex", "cut 3 / 4 bits **from the point**. Short? zeros on the **left** (whole part) or **right** (fraction)"),
              ("octal / hex → binary", "each digit becomes exactly 3 / 4 bits, zeros in the middle must not vanish"),
              ("decimal → base b", "keep dividing by b, read the remainders **from the bottom up**")),
        md("""
        | Homework | Answer |
        |---|---|
        | 1101011₂ | 6B₁₆ = 107₁₀ |
        | 174003₈ | 1111100000000011₂ = 63491₁₀ |
        | 10100.1101₂ | 14.D₁₆ = 20.8125₁₀ |
        | F3A5₁₆ | 1111001110100101₂ = 62373₁₀ |
        | 101111.0111₂ | 57.34₈ |
        | 12010₃ | 138₁₀ |
        | 15C.38₁₆ | 101011100.00111₂ = 348.21875₁₀ |
        """)),

    section("Practice: new numbers", "Problems like the homework, with different numbers. Work them on paper first, then pick."),
]

# Variant quizzes: the right option and the traps are computed, so they can't be wrong.
def conv_quiz(q, s, fb, tb, wrong, why):
    right = from_dec(to_dec(s, fb), tb)
    assert right not in wrong, (s, right, wrong)
    opts = [right] + wrong
    order = sorted(range(len(opts)), key=lambda k: opts[k][::-1])  # stable shuffle, same every build
    return quiz(q, [opts[k] for k in order], order.index(0), why)

SLIDES += [
    slide("Practice 1 · binary → hex",
        conv_quiz("**1011101₂ = ?₁₆**", "1011101", 2, 16, ["B5", "5C", "BA"],
                  "Cut from the right: **0101 1101** → 5 D → **5D**. B5 is what you get cutting from the left (1011 101 → B 5)."),
        tutor("Don't look at the answer yet. Write the groups on paper: where do you start cutting?")),

    slide("Practice 2 · octal → binary",
        conv_quiz("**3047₈ = ?₂**", "3047", 8, 2, ["1100100111", "11100111", "110001000111"],
                  "3 bits per digit: 3→011, 0→**000**, 4→100, 7→111 → 011000100111 → drop the leading zero: **11000100111**. 11100111 is what you get if the 0 is dropped.")),

    slide("Practice 3 · binary with a point → octal",
        conv_quiz("**11010.11₂ = ?₈**", "11010.11", 2, 8, ["32.3", "62.6", "32.03"],
                  "Whole part: 011 010 → 3 2. Fraction: .11 → **110** (zero on the right) → 6. So **32.6₈**. 32.3 is what you get putting the zero on the left (011).")),

    slide("Practice 4 · to decimal",
        conv_quiz("**2C.4₁₆ = ?₁₀**", "2C.4", 16, 10, ["44.4", "32.25", "28.4"],
                  "2×16 + 12 = 44. Fraction: 4 × 16⁻¹ = 4/16 = **0.25**. So **44.25**. 44.4 is what you get reading .4 as decimal 0.4.")),

    slide("Practice 5 · base 3",
        conv_quiz("**2102₃ = ?₁₀**", "2102", 3, 10, ["59", "68", "2102"],
                  "2×27 + 1×9 + 0×3 + 2×1 = 54 + 9 + 0 + 2 = **65**.")),
]

# Extra hex practice: worked examples computed by the step functions, every answer by conv_quiz.
SLIDES += [
    section("Hex special", "Hex comes up the most. Three full examples, then 8 problems from easy to hard."),

    slide("Example 1 · hex → decimal",
        to_dec_steps("2AF.8", 16, "2AF.8₁₆ → decimal"),
        tutor("The powers of 16 to remember: **1, 16, 256, 4096**. Right of the point: 16⁻¹ = **1/16 = 0.0625**. So .8₁₆ = 8/16 = **0.5**.")),

    slide("Example 2 · hex → binary",
        expand_steps("2AF.8", 16, "2AF.8₁₆ → binary"),
        trap("Every hex digit **must be 4 bits**. 2 is **0010**, not 10. Write it as 10 and every bit after it shifts.")),

    slide("Example 3 · decimal → hex",
        division_steps(687, 16, "687₁₀ → hex"),
        md("Remainders 10–15 are written as **letters**: remainder 15 → **F**, remainder 10 → **A**. Check it backwards: 2AF₁₆ = 512 + 160 + 15 = **687**. ✓"),
        trap("Remainders are read **from the bottom up**. Read from the top it becomes FA2, which is wrong.")),

    slide("Octal ↔ hex: through binary",
        flow("Turn each digit into binary: octal → **3 bits**, hex → **4 bits**",
             "Join them into one string of bits",
             "Cut again **from the point**: to hex in **4-bit** groups, to octal in **3-bit** groups. Short? add 0s on the left"),
        md("Example: 725₈ → 111 010 101 → **1 1101 0101** → 0001 1101 0101 → **1D5₁₆**."),
        tutor("Don't go through decimal, it takes too long. Binary is the \"middle language\" between octal and hex.")),
]

SLIDES += [
    slide("Hex problem 1 · to decimal",
        conv_quiz("**7E₁₆ = ?₁₀**", "7E", 16, 10, ["113", "231", "714"],
                  "7 × 16 + E × 1 = 112 + **14** = **126**. 113 is what you get counting E as 1, 231 with the positions swapped, 714 by just gluing the digits together.")),

    slide("Hex problem 2 · to decimal with a point",
        conv_quiz("**1A.C₁₆ = ?₁₀**", "1A.C", 16, 10, ["26.12", "17.75", "26.6"],
                  "1 × 16 + 10 = 26. Fraction: C × 16⁻¹ = 12/16 = **0.75**. So **26.75**. 26.12 is what you get reading C as decimal .12.")),

    slide("Hex problem 3 · decimal → hex",
        conv_quiz("**250₁₀ = ?₁₆**", "250", 10, 16, ["AF", "1510", "9A"],
                  "250 ÷ 16 = 15 rem **10 (A)**. 15 ÷ 16 = 0 rem **15 (F)**. Read from the bottom: **FA**. AF is reading from the top, 1510 is leaving 15 and 10 as numbers instead of letters.")),

    slide("Hex problem 4 · decimal → hex",
        conv_quiz("**1000₁₀ = ?₁₆**", "1000", 10, 16, ["8E3", "3148", "3E80"],
                  "1000 ÷ 16 = 62 rem **8**. 62 ÷ 16 = 3 rem **14 (E)**. 3 ÷ 16 = 0 rem **3**. From the bottom: **3E8**. Check: 3 × 256 + 14 × 16 + 8 = 768 + 224 + 8 = 1000. ✓")),

    slide("Hex problem 5 · hex → binary",
        conv_quiz("**9C3₁₆ = ?₂**", "9C3", 16, 2, ["1001110011", "10011100011", "11000011"],
                  "9 → 1001, C → 1100, 3 → **0011** → **100111000011**. 1001110011 is what you get writing 3 as just 11 (its leading zeros dropped).")),

    slide("Hex problem 6 · binary with a point → hex",
        conv_quiz("**1011011.101₂ = ?₁₆**", "1011011.101", 2, 16, ["B3.A", "5B.5", "5B.101"],
                  "Whole part, cut left from the point: 0101 1011 → **5B**. Fraction: .101 → **1010** (zero on the right) → **A**. So **5B.A**. B3 is cutting from the left, .5 is putting the zero on the left (0101).")),

    slide("Hex problem 7 · octal → hex",
        conv_quiz("**725₈ = ?₁₆**", "725", 8, 16, ["725", "EA1", "469"],
                  "111 010 101 → cut 4 from the right: 1 1101 0101 → **1D5**. 469 is its decimal value (not hex), EA1 is cutting from the left.")),

    slide("Hex problem 8 · hex → octal",
        conv_quiz("**3F2₁₆ = ?₈**", "3F2", 16, 8, ["7710", "1010", "3762"],
                  "0011 1111 0010 → 1111110010 → cut 3 from the right: 1 111 110 010 → **1762**. 1010 is its decimal value, 7710 is cutting from the left.")),
]
