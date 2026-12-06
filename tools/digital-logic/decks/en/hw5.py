"""PR 5 (Oct 23) · PLDs and decoders, as a tutor-style deck (English twin of decks/hw5.py). Built by make_learn.py.
Every simplification is checked (truth tables, minimal K-maps), the PLA's terms must OR to each function,
and the decoder + NAND networks are simulated for all 16 inputs."""
from blocks import *  # noqa: F401,F403
from common_en import *  # noqa: F401,F403
from logic import ones, same, check_circuit, minterm_text

CHAPTER = 5
TITLE = "PLDs and decoders"
SUB = "HW Oct 23: simplify and build on a PLD, then make functions with a 4-to-16 decoder + NAND"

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
TERM_NOTES = {"P1": "P1 = A'CD: × on **A'**, **C**, **D**. It goes into **F1**'s OR.",
              "P4": "Now F2. P4 = A'B: only 2 literals, so only 2 × in the AND array.",
              "P8": "F3 = B + C' + D: each term is **one literal**, so each column has just **one ×** on the inputs."}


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
        note = ("Write the ABCD pattern: **1** = plain, **0** = with ', **-** = missing (can be 0 or 1)." if k == 1 else "")
        note += (f" {', '.join(miss)} missing → {2 ** len(miss)} minterms." if miss else " Every variable is there → 1 minterm.")
        plan.append((k, [["term", t], ["minterms", ", ".join(map(str, ms))]], "Σm(" + ", ".join(map(str, sorted(set(found)))) + ")", note))
    assert sorted(set(found)) == sorted(ones(expr, N))
    return steps("\n".join(lines), plan, title)


SLIDES = [
    section("PLDs and decoders", "HW Oct 23. Two ways to build a function with a chip: a **PLD** (a programmable AND–OR) and a **decoder** (which outputs every minterm)."),

    slide("The homework",
        md(f"""
        **1.** Simplify, then build on a **PLD**, drawn in compact notation:
        F1 = {F1}  ·  F2 = {F2}  ·  F3 = {F3}

        **2.** Build with a **4-to-16 decoder** and **NAND** gates:
        (1) F(A,B,C,D) = Σ(0, 4, 5, 8, 12, 13, 14)  (2) F(A,B,C,D) = A'BCD + AC'D' + B'CD
        """),
        tutor("Problem 1 is HW 2 + HW 3 (simplifying) plus how to draw a PLD. Problem 2 is the canonical sum (HW 2) plus DeMorgan. So you already have every ingredient.")),

    slide("Goals for this homework",
        goals("Simplify a function (algebra or K-map) before putting it on a PLD",
              "Draw a **PLA** in compact notation: × in the AND array and the OR array",
              "Understand an active-low **decoder** and why **NAND** = OR of minterms",
              "Build any function with a decoder: **turn it into minterms first**")),

    section("Problem 1: simplify", "Fewer product terms means a smaller PLD."),

    slide("F1",
        km(N, sorted(ones(F1, N)), [], [
            ("A'CD", "m7 can only join m3 (m15 = 0) → **A'CD**. So the problem's A'BCD **shrinks** to A'CD."),
            ("B'CD", "m11 can only join m3 → **B'CD**."),
            ("AC'D'", "m8 and m12 → **AC'D'**. No bigger group exists.")], "F1 = Σ(3, 7, 8, 11, 12)"),
        tutor("Result: **F1 = A'CD + B'CD + AC'D'**. Only one term changed (A'BCD → A'CD), but that saves one × on the PLD.")),

    slide("F2",
        km(N, sorted(ones(F2, N)), [], [
            ("A'B", "Four groups of 4 cells. A'B: row AB = 01."),
            ("AB'", "AB': row AB = 10."),
            ("C'D", "C'D: column CD = 01."),
            ("CD'", "CD': column CD = 10. Each group has a cell no other group covers → **all of them are needed**.")], "F2"),
        tutor("F2 = (A ⊕ B) + (C ⊕ D). It turns out it's **already minimal** as given and can't be simplified further. That's a valid answer too.")),

    slide("F3 with algebra",
        proof(N, [("(A+B+CD)(A'+B+C'+D) + A'B'C'", "", "Multiply out the first two brackets. AA' = 0 and CC' = 0 vanish right away."),
                  ("B + AC' + AD + CD + A'B'C'", "distributive + covering", "Every term with B is swallowed by **B**; A'CD and BCD are swallowed by **CD**."),
                  ("B + C'(A + A'B') + AD + CD", "factor out C'", ""),
                  ("B + C'(A + B') + AD + CD", "X + X'Y = X + Y", "A + A'B' = A + B'."),
                  ("B + AC' + B'C' + AD + CD", "distributive", ""),
                  ("B + C' + AD + CD", "X + X'Y = X + Y", "B + B'C' = B + C', then AC' is swallowed by C'."),
                  ("B + C' + D", "X + X'Y = X + Y", "C' + CD = C' + D, then AD is swallowed by D. ∎")], "F3"),
        km(N, sorted(ones(F3, N)), [], [("B", "Check with a K-map: F3 = 0 **only at m2 and m10**. An 8-cell group: **B**."),
                                        ("C'", "An 8-cell group: **C'**."), ("D", "An 8-cell group: **D**. Same result: **B + C' + D**.")], "F3 = everything except m2, m10"),
        tutor("If the algebra gets too long, first find **where F = 0**. Only 2 cells, so the K-map reads fast.")),

    section("Problem 1: build on a PLD", "PLA = an AND array (makes product terms) + an OR array (joins them into outputs). Both are programmable."),

    slide("Compact notation",
        md("""
        Instead of drawing each AND gate, a PLD is drawn as a **grid**:

        - **Top rows** = input lines: A, A', B, B', C, C', D, D' (each input in plain and complemented form)
        - **A column** = one product term (one AND gate)
        - **×** at a crossing = that line is **connected** to the AND gate
        - **Bottom rows** = outputs (OR gates); × means that product term goes into that output
        """),
        tutor("So the drawing is just a table of ×s. One column = one term. The number of × in a column = the number of literals in that term.")),

    slide("A PLA for F1, F2, F3",
        pla(N, ["F1", "F2", "F3"], [(n, t, l, o, TERM_NOTES.get(n, f"{n} = {t} → {', '.join(o)}.")) for n, t, l, o in TERMS], "10 product terms"),
        md("The result needs a PLA with at least **4 inputs, 3 outputs, 10 product terms**. No term is shared, so a PAL (fixed OR array) works too."),
        trap("The × in the AND array must be on the **right** line: A'CD → × on A' (not A), C, D. A literal that's not in the term (B here) **gets no ×**.")),

    section("Problem 2: decoder + NAND", "A 4-to-16 decoder = a machine that makes **all 16 minterms**."),

    slide("The 74x154 decoder",
        cards(("Inputs", "A B C D (A = the biggest bit, weight 8)"),
              ("Outputs", "Y0_L … Y15_L. **Active-low**: Yi_L = 0 only when the input = i"),
              ("Meaning", "Yi_L = **mi'** (minterm i, NOT-ed)"),
              ("Enable", "G1_L and G2_L are tied to **0** so the decoder is active")),
        md("""
        Why NAND? Because of DeMorgan: **(ma' · mb' · mc')' = ma + mb + mc**.
        The NAND of decoder outputs = **the OR of their minterms**. That's exactly the canonical sum.
        """),
        tutor("The recipe: write F as a Σ of minterms → connect the Y outputs whose numbers are in the Σ → all into **one NAND** → out comes F.")),

    slide("Problem 2(1)",
        md("F(A,B,C,D) = Σ(0, 4, 5, 8, 12, 13, 14) is already in minterm form. So directly: **F = NAND(Y0_L, Y4_L, Y5_L, Y8_L, Y12_L, Y13_L, Y14_L)**, a 7-input NAND."),
        circuit(N, NET1, ["F"], {"A": 1, "B": 1, "C": 1, "D": 0}, "decoder + NAND7",
                notes={f"{m:04b}": (f"Input = {m} → **Y{m}_L = 0** and it's connected to the NAND → F = 1." if m in D1 else
                                    f"Input = {m} → Y{m}_L = 0, but Y{m} **isn't connected**. Every NAND input = 1 → F = 0.") for m in range(16)}),
        md("The NOT and Y rows above are the inside of the decoder (so you can see how it works). In the exam just draw a 74x154 box and connect Y0, Y4, Y5, Y8, Y12, Y13, Y14 to the NAND.")),

    slide("Problem 2(2): minterms first",
        expand_steps(F1, "A'BCD + AC'D' + B'CD → minterms"),
        md("So **F = Σ(3, 7, 8, 11, 12)** → **F = NAND(Y3_L, Y7_L, Y8_L, Y11_L, Y12_L)**, a 5-input NAND."),
        trap("Don't simplify first and then try to connect a term like A'CD to the decoder. A decoder **only** gives minterms, so always **break it into minterms**.")),

    slide("Problem 2(2): check",
        circuit(N, NET2, ["F"], {"A": 0, "B": 0, "C": 1, "D": 1}, "decoder + NAND5",
                notes={f"{m:04b}": (f"m{m} is in the Σ → F = 1." if m in D2 else f"m{m} isn't in the Σ → F = 0.") for m in range(16)}),
        tutor("This is the same function as F1 in problem 1. A good check: two ways of building it, and the results must match.")),

    slide("Summary",
        cards(("PLD", "simplify first → each term = 1 column → × on its literals and on its output"),
              ("Decoder", "active-low outputs Yi_L = mi'"),
              ("NAND", "the NAND of Yi_L = the OR of mi (DeMorgan)"),
              ("Decoder recipe", "F → Σ of minterms → connect those Ys to one NAND")),
        md("""
        | Homework | Answer |
        |---|---|
        | F1 | A'CD + B'CD + AC'D' |
        | F2 | A'B + AB' + C'D + CD' (already minimal) |
        | F3 | B + C' + D |
        | 2(1) | F = NAND(Y0, Y4, Y5, Y8, Y12, Y13, Y14) |
        | 2(2) | Σ(3, 7, 8, 11, 12) → F = NAND(Y3, Y7, Y8, Y11, Y12) |
        """)),

    section("Practice", "Problems like the homework, with different functions."),

    slide("Practice 1 · decoder",
        quiz("With a 3-to-8 decoder (active-low) + NAND, which outputs does **F(A,B,C) = AB + C'** need?",
             ["Y0, Y2, Y4, Y6, Y7", "Y6, Y7, Y0", "Y1, Y3, Y5", "Y0, Y2, Y4, Y6"], 0,
             "Break it into minterms: AB = 110, 111 → m6, m7. C' = --0 → m0, m2, m4, m6. Together: **m0, m2, m4, m6, m7**. Y6, Y7, Y0 is what you get if C' is taken as just 1 minterm.")),

    slide("Practice 2 · NAND",
        quiz("Why are the decoder outputs joined with a **NAND**, not an OR?",
             ["Because the outputs are active-low: NAND(m1', m2') = m1 + m2", "Because NAND is cheaper than OR, the result is the same",
              "Because the decoder outputs maxterms", "So the output is active-low too"], 0,
             "Yi_L = mi'. DeMorgan: (m1'·m2')' = m1 + m2. So the NAND of active-low outputs = the **OR** of their minterms. A plain OR would give m1' + m2', which is wrong.")),

    slide("Practice 3 · PLA",
        quiz("In a PLA, the column for the term **AB'D** has × on which lines?",
             ["A, B', D", "A, B, D", "A', B, D'", "A, B', C, D"], 0,
             "One × per literal: A (plain), B' (complemented), D (plain). C isn't in the term → **no ×** on C or C'.")),

    slide("Practice 4 · simplify",
        expr_quiz("**F = AB'C + AB'C' + A'B'C** at its simplest is…", ["A", "B", "C"], "AB'C + AB'C' + A'B'C",
                  ["AB' + B'C", "AB'", "B'", "B'C + A'B'"],
                  "AB'C + AB'C' = AB' (combining). AB'C + A'B'C = B'C. So **AB' + B'C** (AB'C may be used twice).")),

    slide("Practice 5 · into minterms",
        quiz("**F(A,B,C,D) = AB'C + BCD'** broken into minterms is…", ["Σ(10, 11, 6, 14)", "Σ(10, 6)", "Σ(5, 6, 14)", "Σ(10, 11, 14, 15)"], 0,
             "AB'C = 101- → m10, m11. BCD' = -110 → m6, m14. So **Σ(6, 10, 11, 14)**.")),
]
assert sorted(ones("AB'C + BCD'", N)) == [6, 10, 11, 14] and sorted(ones("AB + C'", "ABC")) == [0, 2, 4, 6, 7]
