"""Ch 6 · Combinational logic design practices (PLDs, decoders, encoders, multiplexers), as a tutor-style lecture deck (English twin of lectures/ch6.py).
Built by make_lecture.py. Every PLA, decoder, encoder and MUX answer is computed here and checked against the function
(logic.ones / logic.mux_ones / hw6.data_inputs), so the tables on the slides cannot drift from the maths."""
from blocks import *  # noqa: F401,F403
from logic import ones, same, minterm_text
from hw6 import pair_steps, data_inputs

CHAPTER = 6
TITLE = "PLDs, decoders, encoders, multiplexers"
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
PLA_NOTES = {"P1": "P1 = a'bd: × on a', b, d. Used by **F1 and F2** (one AND gate, two ORs).",
             "P2": "P2 = abd: used by F1 and F3.", "P3": "P3 = ab'c': used by F1 and F3.",
             "P4": "P4 = b'c: F1 only.", "P5": "P5 = c: a single literal, so a single ×.", "P6": "P6 = bc: F3 only. That makes **6 distinct terms**, exactly what a 4×3 PLA with 6 terms holds."}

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
                  [(1, [["p", 1]], "p = 1", "Start from the first bit: p = 1.")] +
                  [(k, [["I(j)", b], ["p", v]], f"p = {v}", f"Bit '1' → p **flips** to {v}." if b == "1" else f"Bit '0' → p stays {v}.")
                   for k, (j, b, v) in enumerate(PAR_ROWS, 2)], "parity I = \"100110101\"")

SLIDES = [
    section("PLDs, decoders, encoders, multiplexers", "Ch 6. The ready-made blocks used in real designs, and how to build a function on top of them."),

    slide("Goals for this chapter",
        goals("Draw functions on a **PLA** in the compact (×) notation, and tell PLA/PAL/GAL apart",
              "Read a **74x138** and **cascade** decoders into 4-to-16 / 5-to-32",
              "Build a function with a **decoder + NAND**",
              "Read a **74x148** priority encoder",
              "Build a function with a **MUX** using n−1 selects",
              "Know three-state buffers, parity and comparators")),

    section("Programmable logic (PLDs)", "Chips whose logic is \"programmed\" after they're made."),

    slide("PLA: two programmable arrays",
        md("""
        A **PLA (Programmable Logic Array)** is a two-level AND-OR device that can build any SOP, as long as it fits:
        **n** inputs, **m** outputs, **p** product terms (AND gates).

        n inputs (true + complement) → **AND array** (p AND gates, each may take any literal) → **OR array** (m OR gates, each may take any product term) → m outputs.
        """),
        cards(("Compact notation", "horizontal input lines (a and a'), one **vertical** line per product term"),
              ("× in the AND array", "that literal goes into the AND gate. No × = not connected"),
              ("× in the OR array", "that product term goes into that output's OR"))),

    slide("Lecture example: a 4×3 PLA with 6 terms",
        md("F1 = a'bd + abd + ab'c' + b'c, F2 = a'bd + c, F3 = abd + ab'c' + bc."),
        pla(abcd, ["F1", "F2", "F3"], [(n, t, l, o, PLA_NOTES[n]) for n, t, l, o in PLA_TERMS], "PLA, 4 inputs, 3 outputs"),
        tutor("One AND gate may feed **several outputs** (sharing). So a PLA's capacity is counted in **distinct** terms, not total terms.")),

    slide("PAL and GAL",
        md("""
        | | AND array | OR array |
        |---|---|---|
        | PLA | programmable | programmable |
        | **PAL** / PAL16L8 | programmable | **fixed** |
        | GAL16V8 | programmable (erasable) | fixed + a configurable output macrocell |
        """),
        cards(("PAL", "simpler and faster, but terms **can't be shared** between outputs. Every output needs enough terms of its own"),
              ("PAL16L8", "20 pins, 16 array inputs, 8 outputs. Each output has 8 terms: 7 to the OR, 1 for the **tri-state enable**. \"L\" = **active-low** outputs"),
              ("GAL16V8", "like a PAL, but every output has an **OLMC**: choose combinational or registered, active-high or low. Reprogrammable")),
        tutor("A favourite exam question: \"which array is programmable in a PAL?\" → **only the AND array**.")),

    slide("Method: functions on a PLD (compact notation)",
        flow("Turn every function into a **SOP** (multiply out, or make a truth table first)",
             "**Minimise** every output with a K-map. A bad SOP wastes terms",
             "**List the distinct terms** of all outputs. A term used by two outputs counts **once**. Number them P1, P2, …",
             "**Draw**: input lines true + complement, one vertical line per term, an × on every literal (x → true line, x' → complement line, missing variable = no ×)",
             "**OR array**: one row per output, an × at every term that output uses",
             "**Check**: read each column back (right product?) and each output row. State n inputs, m outputs, p terms"),
        figure("img/lecture/ch6-pla-compact.svg"),
        trap("""
        Don't forget to minimise first. A **4-variable odd-parity** function needs **8 terms** (no two minterms are neighbours), so it doesn't fit a 6-term PLA.

        In a **PAL** the OR array is fixed: no sharing, so check every output has enough terms of its own.
        """)),

    slide("Check · PLA",
        quiz("F = A'B + AB' on a PLA. How many × marks in the AND array?", ["2", "4", "3", "8"], 1,
             "Two terms with 2 literals each: P1 = A'B (× on A' and B), P2 = AB' (× on A and B'). **4** in total. It's the XOR, the same as the PAL example on the slides (I1I2' + I1'I2).")),

    section("Decoders", "n inputs → 2ⁿ outputs, exactly one active. Every output is a minterm."),

    slide("n-to-2ⁿ decoders and enables",
        md("""
        A **binary n-to-2ⁿ decoder**: output number k is active when the input value is k. So **every output is a minterm** of the inputs.

        2-to-4: F0 = X'Y', F1 = X'Y, F2 = XY', F3 = XY. With an **enable** EN: F0 = EN·X'Y', etc. With the enable off, no output is active.
        """),
        tutor("A name ending in **_L** (or a bubble on the symbol) = **active-low**: asserted when **0**. \"Y5_L = 0\" means output 5 **is selected**.")),

    slide("74x138: a 3-to-8 decoder",
        md("Selects **C B A** (A = LSB), enables **G1** (active-high), **G2A_L, G2B_L** (active-low). Outputs Y0_L…Y7_L are **active-low**. It works when **G1 = 1, G2A_L = 0, G2B_L = 0**:\n\n" + T138),
        md("As a formula: Yi_L = (mi · G1 · G2A_L' · G2B_L')'. The **74x139** = two 2-to-4 decoders in one chip (enable G_L, active-low outputs). The **74x154** = a 4-to-16 (used in the HW)."),
        demo("decoder-mux")),

    slide("Method: read a 74x138 / 74x151 from pin values",
        flow("**74x138**: check the enables first. G1 = 1 **and** G2A_L = 0 **and** G2B_L = 0?",
             "If not: **every output is 1**. Done",
             "If yes: read C B A as binary k. **Yk_L = 0**, all others 1",
             "**74x151**: if EN_L = 1 → Y = 0. Otherwise read S2 S1 S0 as k, **Y = Dk**",
             "**Decoder as a demux**: output Yk = data when the selects equal k, other outputs 0"),
        quiz("A 74x138 with G1 = 1, G2A_L = 0, G2B_L = 1, CBA = 101. Which output is 0?", ["Y5_L", "Y2_L", "None, all are 1", "Y0_L"], 2,
             "G2B_L = 1 → the chip is **disabled** (G2B_L must be 0). Every output is 1. With the right enables it would be Y5_L.")),

    slide("Cascading: 4-to-16 from two 74x138",
        md("""
        Inputs N3 N2 N1 N0 (N3 = MSB). **N2 N1 N0** go to C B A of **both** chips (in parallel). **N3** chooses which chip is on, through the enables:

        | Chip | Outputs | G1 | G2A_L | G2B_L |
        |---|---|---|---|---|
        | U1 | 0–7 (N3 = 0) | 1 | **N3** | EN_L |
        | U2 | 8–15 (N3 = 1) | **N3** | EN_L | 0 |

        N3 = 1 → U1 is off (G2A_L = 1), so only U2 can output a 0. Output number = 8·N3 + 4·N2 + 2·N1 + N0.
        """),
        figure("img/lecture/ch6-decoder-4to16.svg"),
        tutor("**5-to-32**: four 74x138 for the low bits N2N1N0, plus **half a 74x139** (2-to-4) decoding N4 N3 to switch on exactly one chip. The general rule: **the upper bits drive a small decoder that drives the enables of the lower decoders**.")),

    slide("Method: cascading decoders",
        flow("**Count chips**: a 74x138 has 8 outputs → 2ⁿ/8 chips (4-to-16: 2 chips; 5-to-32: 4 chips + a 2-to-4 decoder)",
             "**The low 3 bits** (N2 N1 N0) go to C B A of **every** chip, in parallel",
             "**The high bits pick the chip**: 1 bit → directly (on G2A_L of one chip, on G1 of the other); 2 bits → a 2-to-4 decoder (74x139) whose active-low outputs go to G2A_L/G2B_L",
             "Set each chip's enables so it's on **only** for its address range. Unused enables go to their active level",
             "Numbering: chip k, output j → DEC(8k + j)_L")),

    slide("A decoder in VHDL",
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
        """, label="74x138 dataflow (Ch 5 in use)"),
        tutor("The with-select is the table of (active-low) output patterns, and the last line \"gates\" it with the enable condition. Y_L is declared **(0 to 7)**, so the leftmost bit is Y0.")),

    section("Functions with a decoder", "Every decoder output is a minterm, so just collect the ones where F = 1."),

    slide("A decoder + one gate",
        flow("Write F as a **canonical sum** Σm(…). Expand product terms first (missing variable = both values)",
             "The MSB variable goes to the MSB select pin",
             "**Active-low** outputs (74x138, 74x154): F = ma + mb + … = (ma'·mb'·…)' → outputs Ya_L, Yb_L, … into a **NAND**",
             "**Active-high** outputs: the same outputs into an **OR**",
             "F has more 1s than 0s? Use the **zeros**: F = the **AND** of the Yi_L of the minterms where F = 0",
             "Tie the enables to their active level"),
        md("""
        **Lecture example**: F(A,B,C,D) = Σ(0, 1, 5, 7, 10) = (m0'·m1'·m5'·m7'·m10')' → outputs **Y0, Y1, Y5, Y7, Y10** of a 74x154 into a **5-input NAND**.

        Several functions of the same variables can share **one decoder**: the full adder's S = Σ(1, 2, 4, 7) and COUT = Σ(3, 5, 6, 7) from one 74x138 + two NANDs.
        """),
        figure("img/lecture/ch6-decoder-nand.svg"),
        trap("**Don't minimise first.** A decoder only gives minterms, not shorter terms. The gate size = the number of minterms of F.")),

    slide("Method: a function with a decoder and NAND",
        flow("**Canonical sum**: F = Σm(…). Expand every product term. Do NOT minimise",
             "**Pick the decoder**: n variables → n-to-2ⁿ (74x154 for 4, 74x138 for 3). MSB to the MSB select. Enables to their active level (G1 = 1, G2_L = 0, …)",
             "**Pick the gate**: active-low + minterms of the 1s → **NAND**; active-high → **OR**; active-low + mostly 1s → the zeros into an **AND**",
             "**Write the algebra**: F = ma + mb + … = (ma'·mb'·…)'",
             "**Draw**: the decoder block (A, B, C, D, Y0..Y15, enables), the used outputs to the gate, output F",
             "**Check**: take one input in F and one not in F, and trace"),
        md("""
        Mini example: F(A,B,C) = Σ(1, 2, 4, 7) with a 74x138 → F = NAND(Y1_L, Y2_L, Y4_L, Y7_L), G1 = 1, G2A_L = G2B_L = 0.

        Product terms given (like HW 5)? Expand first: A'BCD → 0111 = **m7**; AC'D' → 1-00 → **m8, m12**. Write the minterm list explicitly; that's where the marks are.
        """)),

    slide("Check · decoders",
        quiz("F(A,B,C) = Σ(0, 1, 2, 3, 4, 5, 6) with a 74x138 (active-low outputs). The smallest gate?", ["A 7-input NAND", "A 1-input AND (just Y7_L)", "A 7-input OR", "A 1-input NAND"], 1,
             "F is 0 only at m7. So F = m7' = **Y7_L** directly (the AND of the zeros, here just one). A 7-input NAND also works, but is much bigger.")),

    section("Encoders", "The opposite of a decoder: 2ⁿ inputs → an n-bit number."),

    slide("Encoders and priority encoders",
        md(f"""
        A **2ⁿ-to-n binary encoder**: exactly one input is 1, and the output is its number. 8-to-3:
        Y0 = I{' + I'.join(map(str, ENC_Y[0]))}, Y1 = I{' + I'.join(map(str, ENC_Y[1]))}, Y2 = I{' + I'.join(map(str, ENC_Y[2]))}
        (Yk = the OR of the inputs whose number has a 1 in bit k).

        The problems: two inputs at 1 → garbage, and an output of 000 can mean \"I0 active\" or \"nothing active\".
        """),
        md("""
        A **priority encoder**: I7 has the highest priority. Its output is the number of the **highest** active input, plus a \"no request\" signal.
        H7 = I7, H6 = I6·I7', …, H0 = I0·I1'…I7'. A2 = H4+H5+H6+H7, A1 = H2+H3+H6+H7, A0 = H1+H3+H5+H7, IDLE = I0'…I7'.
        """)),

    slide("74x148: an 8-input priority encoder",
        md("""
        Everything is **active-low**. Inputs I0_L…I7_L (I7_L highest), enable **EI_L**. Outputs **A2_L A1_L A0_L** (the number **inverted**), **GS_L** (0 = some input is active), **EO_L** (0 = enabled but no input active; goes to EI_L of a lower-priority chip).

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
        tutor("A2_L A1_L A0_L = 111 happens for **I0_L active** and for **no input**. Tell them apart with **GS_L** (0 = something, 1 = nothing).")),

    slide("Method: reading a 74x148",
        flow("**EI_L = 1**: chip disabled → A = 111, GS_L = 1, EO_L = 1. Done",
             "**EI_L = 0 and no input is 0**: A = 111, GS_L = 1, EO_L = 0",
             "Otherwise: find the **highest-numbered** input that is 0 (priority!), call it k",
             "Write k in binary and **invert every bit** → A2_L A1_L A0_L. GS_L = 0, EO_L = 1"),
        md("Example: I6_L = 0 and I2_L = 0, EI_L = 0 → the highest is 6 = 110 → inverted **001**. GS_L = 0, EO_L = 1."),
        trap("Forgetting the **inversion** (every pin is active-low), or counting lower-numbered inputs too. Lower ones are **ignored**."),
        tutor("**Cascading to 32 inputs**: four 74x148. The EO_L of a higher chip goes to EI_L of the chip below it (a lower chip is on only if every higher one saw nothing). The four GS_L outputs go into a fifth 74x148 for the upper address bits.")),

    slide("Check · 74x148",
        quiz("EI_L = 0, only **I5_L = 0** and **I3_L = 0**, the rest 1. A2_L A1_L A0_L = …", ["010", "101", "100", "011"], 0,
             "The highest is 5 = 101. Inverted → **010**. I3 is ignored because it has lower priority.")),

    section("Three-state buffers", "A third output state: not connected at all."),

    slide("Hi-Z and buses",
        md("""
        A **three-state buffer** has a data input, an enable and an output. Enabled: output = input. Disabled: the output is **Hi-Z** (high impedance, as if the wire were cut).

        Hi-Z lets many devices **share one wire** (a bus): **only one may drive it** at a time, all the others are Hi-Z.
        """),
        cards(("Bus contention", "two enabled buffers driving different values → **a short circuit**, possible damage"),
              ("74x541", "8 buffers with a common enable (G1_L, G2_L active-low). E.g. a CPU input port on data bus DB[0-7]"),
              ("MUX vs tri-state", "a MUX picks one source inside a chip; tri-states do the same on a shared wire, one enable per source (often decoder outputs!)"))),

    section("Multiplexers", "A digital switch: the selects choose which data input goes out."),

    slide("MUXes: 74x151 and 74x153",
        md("""
        A **MUX**: s selects choose one of n = 2ˢ data inputs. **Y = D(select value)**.

        | Chip | Contents | Pins |
        |---|---|---|
        | **74x151** | 8-to-1 MUX | D0..D7, selects C B A = S2 S1 S0 (A = LSB), EN_L, outputs Y and Y_L |
        | **74x153** | two 4-to-1 MUXes | shared selects S1 S0, enables 1G_L, 2G_L, data 1C0..1C3, 2C0..2C3 |

        74x151: Y = S2'S1'S0'·D0 + S2'S1'S0·D1 + … + S2S1S0·D7 (when EN_L = 0). So **Y = Σ mi·Di**.
        """),
        figure("img/lecture/ch6-mux-expand.svg"),
        cards(("Bigger MUXes", "8-to-1 = two 4-to-1 (shared S1 S0, one gets I0–I3, the other I4–I7) + one 2-to-1 controlled by S2"),
              ("Demultiplexers", "the opposite of a MUX: one data input sent to one of n outputs. Built from a decoder whose **enable is the data input**: Y0 = D·S1'S0', …"))),

    slide("Functions with a MUX: selects = all variables",
        md("Variables = selects (e.g. 3 variables, an 8-to-1 MUX): every variable to a select, **Di = 1 if minterm i is in F**, else 0. The majority function Σ(3, 5, 6, 7):"),
        mux(ABC, ["A", "B", "C"], MAJ_D, MAJ, "majority, selects ABC"),
        tutor("Click A, B, C. The selected D row lights up, and ✓ shows Y = F.")),

    slide("Functions with a MUX: n−1 selects",
        md("""
        n variables, a MUX with **n−1 selects**. The leftover variable (call it V) goes to the **data inputs**. Every select value has two rows (V = 0, V = 1):

        | F(V=0) | F(V=1) | Di |
        |---|---|---|
        | 0 | 0 | **0** |
        | 1 | 1 | **1** |
        | 0 | 1 | **V** |
        | 1 | 0 | **V'** |
        """),
        MUX2_STEPS,
        tutor("Every data input is one of **0, 1, V, V'**, so you need at most one inverter.")),

    slide("Lecture example on a 74x153",
        md("F(X,Y,Z) = Σ(1, 2, 3, 4, 5, 6), selects X Y, data Z → **D0 = Z, D1 = 1, D2 = 1, D3 = Z'**, EN_L = 0."),
        figure("img/lecture/ch6-mux-74x153.svg"),
        mux(XYZ, ["X", "Y"], MUX2_D, [1, 2, 3, 4, 5, 6], "74x153 (one half), selects X Y"),
        trap("""
        The select order: **S1 is the MSB**. Swap X and Y and every D swaps too.

        If the data variable **isn't the LSB** (e.g. selects B C D, data A), the pair is **mi and mi+8**, not two neighbouring minterms. Always write the minterm numbers in the table.
        """)),

    slide("Method: a function with a MUX using n−1 selects",
        flow("The **minterm list** of F (expand product terms if needed)",
             "**Choose the selects** (as the question says; otherwise the first n−1 variables, A = MSB). The rest is V",
             "**Table**: one row per select value with the two minterms (V = 0 and V = 1) and the two values of F. If V is the LSB, the pair is m2i, m2i+1",
             "**Data inputs**: (0,0) → 0; (1,1) → 1; (0,1) → V; (1,0) → V'",
             "**Connect**: MSB to S2, Di to its value (0 = ground, 1 = +5 V, V, V' through an inverter), EN_L = 0, Y = F",
             "**Check**: expand Y = Σ mi·Di, it must give back the original minterm list"),
        MINI_STEPS),

    slide("Check · MUX",
        quiz("F(A,B,C) = Σ(0, 1, 6) with a 4-to-1 MUX, selects A B, data C. D0 D1 D2 D3 = …", ["1, 0, 0, C'", "1, 0, 0, C", "C', 0, 0, 1", "1, 0, C', 0"], 0,
             "AB=00: m0, m1 = 1, 1 → **1**. 01: m2, m3 = 0, 0 → **0**. 10: m4, m5 = 0, 0 → **0**. 11: m6, m7 = 1, 0 → **C'**.")),

    section("XOR, parity, comparators", "The last part: blocks for catching errors and comparing numbers."),

    slide("XOR and XNOR",
        md("""
        X ⊕ Y = X'Y + XY' (like OR but 0 when both are 1). XNOR = (X ⊕ Y)' = XY + X'Y'.

        | Identities | |
        |---|---|
        | X ⊕ 0 = X | X ⊕ 1 = X' |
        | X ⊕ X' = 1 | X' ⊕ Y' = X ⊕ Y |
        | (X ⊕ Y)' = X' ⊕ Y = X ⊕ Y' | |
        """),
        tutor("An XOR from **4 NANDs**: N = (XY)', output = ((X·N)'·(Y·N)')' = XY' + X'Y.")),

    slide("Parity",
        md("""
        **Odd parity**: the output is 1 when an **odd** number of inputs is 1 = the XOR of all inputs. It catches any single-bit error. A balanced **XOR tree** is faster than a chain.

        In VHDL (9 inputs): p := I(1); for j from 2 to 9, if I(j) = '1' then p := not p; ODD <= p; EVEN <= not p.
        """),
        PAR_STEPS,
        tutor("Five 1s → odd → **ODD = 1, EVEN = 0**. The sender picks the parity bit so the XOR of all bits is 0 (even) or 1 (odd); the receiver XORs again to check.")),

    slide("Comparators",
        cards(("1 bit", "\"equal\" = **XNOR**; XOR is 1 when the bits differ"),
              ("n bits, iterative", "n identical modules in a chain, each compares one bit pair and passes the result (equal so far / greater / less) to the next"),
              ("MSI", "74x85 (4 bits), **74x682** (8 bits, outputs P=Q and P>Q). For wider words, cascade the lower chip's outputs into the next"))),

    slide("Summary: which block for what",
        md("""
        | Problem | Block | Remember |
        |---|---|---|
        | Several functions, shared terms | **PLA** | minimise first, count **distinct** terms |
        | A function from minterms | **decoder + NAND** | don't minimise, active-low → NAND |
        | Number of the highest input | **74x148** | the number is inverted, GS_L tells \"nothing\" apart |
        | An n-variable function, one chip | **MUX, n−1 selects** | data = 0, 1, V, V' |
        | Sharing a wire | **three-state** | only one driver at a time |
        | Error check | **parity (XOR)** | odd = 1 |
        """)),
]
