"""Ch 2 · Number systems and codes, as a tutor-style lecture deck (English twin of lectures/ch2.py). Built by make_lecture.py.
The step players come from decks/en/hw1.py (already checked there); every other number on a slide is checked here."""
from fractions import Fraction
from blocks import *  # noqa: F401,F403
from logic import to_dec, from_dec, check_conv, DIGITS
from hw1 import to_dec_steps, division_steps, group_steps, expand_steps, b

CHAPTER = 2
TITLE = "Number systems and codes"
SUB = "Bases 2, 8, 10, 16: whole and fraction conversions, plus BCD codes"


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
        note = ("Multiply the fraction by the base. The **whole part** of the result is the next digit." if k == 1 else
                "Carry on with **only the fraction left over**; the whole part has been used." if k == 2 else "")
        plan.append((k, [["fraction", f"{float(f0):g}"], ["× base", f"{float(p):g}"], ["digit", d]], res, note))
    ends = not f
    plan.append((len(rows), [], res + ("" if ends else "…"),
                 "The fraction is **0** → stop. Read the digits **top to bottom**." if ends else
                 f"The fraction never reaches 0, so stop after {digits} digits: the result is an **approximation** (≈)."))
    return steps("\n".join(lines), plan, title), res, ends


FR1, R1, E1 = mult_steps("0.7875", 8, 5, "0.7875₁₀ = ?₈")
assert R1 == "0.62314" and not E1                          # the lecture's slide 14 example (it shows 0.623 after 3 digits)
FR2, R2, E2 = mult_steps("0.625", 2, 8, "0.625₁₀ = ?₂")
assert R2 == "0.101" and E2 and to_dec("0.101", 2) == Fraction(5, 8)

# 4-bit table, and the decimal codes (2421 checked by its weights, excess-3 = BCD + 3)
NIB = "| Binary | Octal | Hex | Decimal |\n|---|---|---|---|\n" + "\n".join(f"| {v:04b} | {v if v < 8 else '–'} | {DIGITS[v]} | {v} |" for v in range(16))
C2421 = ["0000", "0001", "0010", "0011", "0100", "1011", "1100", "1101", "1110", "1111"]
assert all(sum(w * int(x) for w, x in zip((2, 4, 2, 1), c)) == d for d, c in enumerate(C2421))
CODES = "| Digit | BCD (8421) | 2421 | Excess-3 |\n|---|---|---|---|\n" + "\n".join(f"| {d} | {d:04b} | {C2421[d]} | {d + 3:04b} |" for d in range(10))
for s, fb, want, tb in [("10011", 2, "19", 10), ("101.001", 2, "5.125", 10), ("123", 8, "83", 10), ("FF", 16, "255", 10), ("377", 8, "255", 10),
                        ("1101.01", 2, "13.25", 10), ("2F", 16, "47", 10), ("2F.C", 16, "47.75", 10), ("45", 10, "101101", 2),
                        ("1101101.101", 2, "155.5", 8), ("1101101.101", 2, "6D.A", 16), ("7.34", 8, "7.7", 16), ("6.25", 10, "110.01", 2),
                        ("5C.8", 16, "1011100.1", 2), ("47", 10, "101111", 2)]:
    check_conv(s, fb, want, tb)

SLIDES = [
    section("Number systems and codes", "Ch 2. Circuits only understand 0 and 1, so we need a way to connect bit strings with ordinary numbers."),

    slide("Goals for this chapter",
        goals("Understand **positional notation**: base, digits, weights",
              "Convert any base → **decimal** (fractions included)",
              "Convert decimal → another base: **repeated division** (whole part) and **repeated multiplication** (fraction)",
              "Binary ↔ octal ↔ hex by **cutting into groups**",
              "Know the decimal codes: **BCD**, 2421, excess-3")),

    section("Positional notation", "The system you learned in primary school, with a different base."),

    slide("Base, digits, weights",
        md("""
        A number is a string of digits. Each position has a **weight** = the base (r) to the power of the position.

        **value = Σ digit × rⁱ**: left of the point the powers are 0, 1, 2, …; right of the point −1, −2, −3, …

        - Decimal: 5185.68₁₀ = 5·10³ + 1·10² + 8·10¹ + 5·10⁰ + 6·10⁻¹ + 8·10⁻²
        - Binary: 10011₂ = 16 + 2 + 1 = **19₁₀**; 101.001₂ = 4 + 1 + 0.125 = **5.125₁₀**
        """),
        cards(("MSB", "most significant bit: the **leftmost** digit (biggest weight)"),
              ("LSB", "least significant bit: the **rightmost** digit")),
        tutor("The same string means different numbers in different bases: **123₁₀ ≠ 123₈ = 83₁₀**. That's why you **always** write the base as a small subscript.")),

    slide("Weights to know by heart",
        md("""
        | Base | Weights (from the right) |
        |---|---|
        | 2 | 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024 |
        | 8 | 1, 8, 64, 512, 4096 |
        | 16 | 1, 16, 256, 4096, 65536 |
        """),
        tutor("Learn these. Every conversion gets much faster when you don't have to work out 2⁷ each time.")),

    slide("The bases computers use",
        md("""
        | Name | Base | Digits | Example (all = 255) |
        |---|---|---|---|
        | Binary | 2 | 0, 1 | 11111111₂ |
        | Octal | 8 | 0–7 | 377₈ |
        | Decimal | 10 | 0–9 | 255₁₀ |
        | Hex | 16 | 0–9, A=10, B=11, C=12, D=13, E=14, F=15 | FF₁₆ |
        """),
        tutor("Why octal and hex? Binary is long and hard to read. **1 octal digit = exactly 3 bits**, **1 hex digit = exactly 4 bits**, so converting is just cutting into groups."),
        trap("A digit is always **smaller than its base**: octal has no 8 or 9, binary has no 2. If you see 1982₈, the problem is wrong or the base is different.")),

    slide("The 4-bit table",
        md(NIB),
        tutor("You'll use this table all the time: every group of 4 bits is one hex digit.")),

    section("Any base → decimal", "Multiply every digit by its weight, then add."),

    slide("Example: 1101.01₂",
        to_dec_steps("1101.01", 2, "1101.01₂ = ?₁₀"),
        md("Hex: convert the letters first (A=10 … F=15): 2F₁₆ = 2·16 + 15·1 = **47**. Base 3 or 5 works exactly the same."),
        trap("Digits right of the point have **negative** powers (−1, −2, …); their weights are 1/r, 1/r², …")),

    slide("Horner's shortcut",
        md("""
        For whole numbers: start with the first digit, then repeat **\"multiply by the base, add the next digit\"**.

        1101₂: 1 → 1·2 + 1 = 3 → 3·2 + 0 = 6 → 6·2 + 1 = **13**
        """),
        tutor("No weights to remember at all. Handy for long numbers.")),

    section("Decimal → another base", "The whole part and the fraction are done **separately**, then joined with the point."),

    slide("Whole part: repeated division",
        division_steps(45, 2, "45₁₀ = ?₂"),
        md("For hex, remainders 10–15 are written A–F. **Check**: convert back, 101101₂ = 32 + 8 + 4 + 1 = 45. ✓"),
        trap("Read the remainders **bottom to top**. Read them top to bottom and the number comes out reversed.")),

    slide("Fraction: repeated multiplication",
        FR2,
        md("Multiply the fraction, take the **whole part** as a digit, carry on with the fraction that's left. Read the digits **top to bottom** (the opposite of the whole part)."),
        tutor("This is the mirror of division: here the **first** digit is the one nearest the point.")),

    slide("Fractions that never end",
        FR1,
        md("The lecturer's slide example: 0.7875₁₀ ≈ **0.623₈** (stopped after 3 digits). Many fractions never end, e.g. 0.1₁₀ = 0.000110011…₂ (repeating)."),
        trap("Common mistakes: (1) multiplying the **whole** product again instead of only its fraction; (2) reading the digits bottom to top; (3) not writing ≈ and how many digits you worked out.")),

    slide("Check · fractions",
        quiz("**6.25₁₀ = ?₂**", ["110.01", "110.1", "101.01", "110.001"], 0,
             "6 → 110. Fraction: 0.25 × 2 = **0**.5, 0.5 × 2 = **1**.0 → .01. So **110.01₂**.")),

    section("Shortcut: binary ↔ octal ↔ hex", "8 = 2³ and 16 = 2⁴, so there's nothing to calculate: just cut into groups."),

    slide("Binary → octal / hex",
        group_steps("1101101.101", 4, 16, "1101101.101₂ = ?₁₆"),
        md("To octal (groups of 3): 001 101 101 . 101 → **155.5₈**."),
        trap("Groups start **at the point**: the whole part goes left (pad zeros on the **left**), the fraction goes right (pad zeros on the **right**). Padding at the wrong end changes the value!")),

    slide("Octal / hex → binary",
        expand_steps("5C.8", 16, "5C.8₁₆ = ?₂"),
        md("**Octal ↔ hex**: go through binary. 7.34₈ = 111.011100₂ → cut into 4s: 0111 . 0111 0000 → **7.7₁₆**.")),

    slide("Try it yourself",
        demo("base-convert"),
        tutor("Type a number, pick the bases, watch the steps. Try numbers from the homework or your own.")),

    section("Decimal codes", "Not a base conversion: **each decimal digit** is written separately as 4 bits."),

    slide("BCD, 2421, excess-3",
        md(CODES),
        cards(("BCD (8421)", "the plain 4-bit binary of each digit; 1010–1111 are **unused** (invalid)"),
              ("2421", "weights 2, 4, 2, 1. Digits 5–9 are the complement of 4–0 (self-complementing). E.g. 7 = 1101 = 2+4+1"),
              ("Excess-3", "BCD + 3 (0011). E.g. 6 → 0110 + 0011 = **1001**"))),

    slide("BCD is not a base conversion",
        md("""
        **47₁₀ in BCD** = 0100 0111 (4 → 0100, 7 → 0111): 8 bits.

        **47₁₀ in binary** = 101111₂: a **different** result.
        """),
        trap("BCD goes **digit by digit**; don't use repeated division/multiplication. To read BCD: cut into 4 bits from the right and convert each group. A group 1010–1111? Then it isn't valid BCD.")),

    slide("Check · BCD",
        quiz("**905₁₀ in BCD** = ?", ["1001 0000 0101", "1110001001", "1100 0011 1000", "1001 0101"], 0,
             "Digit by digit: 9 → 1001, 0 → 0000, 5 → 0101. 1110001001 is the plain binary of 905, not BCD.")),

    section("Exam methods", "A summary of the steps for each type of conversion problem."),

    slide("Method: any base → decimal",
        flow("Number the positions: left of the point 0, 1, 2, … (from the point leftwards), right of it −1, −2, …",
             "Replace letters: A=10, B=11, C=12, D=13, E=14, F=15",
             "Write each term: digit × r^position (use the weight table)",
             "Add them up. The whole part and the fraction may be added separately",
             "**Check** the size makes sense: a 7-bit binary number is always below 128"),
        md("Mini example: 2F.C₁₆ = 2·16 + 15·1 + 12/16 = 32 + 15 + 0.75 = **47.75**")),

    slide("Method: decimal → binary / octal / hex",
        flow("Split at the point: whole part N and fraction 0.f",
             "**Whole**: divide N by r until the quotient is 0, note the remainders (10–15 become A–F)",
             "Read the remainders **bottom to top**",
             "**Fraction**: multiply 0.f by r, the whole part is a digit, carry on with the fraction, until it's 0 or you have enough digits",
             "Read the fraction digits **top to bottom** and put them after the point. **Check**: convert back to decimal"),
        md("Mini example: 6.25₁₀: 6 → 110; 0.25×2 = 0.5 → 0; 0.5×2 = 1.0 → 1; so **110.01₂**")),

    slide("Method: binary ↔ octal / hex",
        flow("Pick the group size: **3** for octal, **4** for hex",
             "Whole part: from the point to the **left**, extra zeros on the **left**",
             "Fraction: from the point to the **right**, extra zeros on the **right**",
             "Replace each group by its digit (use the 4-bit table)",
             "The other way: each digit becomes 3/4 bits (keep the zeros inside a group), then drop the zeros at the outer ends"),
        md("Mini example: 10100.1101₂ → 0001 0100 . 1101 → **14.D₁₆**")),

    slide("Check · groups",
        quiz("**1011.1₂ = ?₈**", ["13.4", "13.1", "51.4", "B.8"], 0,
             "Whole: 001 011 → 13. Fraction: .1 → .100 (zero on the **right**) → 4. So **13.4₈**. 13.1 is padding on the left; B.8 is hex.")),
]
check_conv("1011.1", 2, "13.4", 8)
check_conv("6.25", 10, "110.01", 2)
check_conv("905", 10, "1110001001", 2)
