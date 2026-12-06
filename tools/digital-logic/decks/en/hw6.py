"""PR 6 (Oct 30) · Implementing a function with an 8-to-1 multiplexer, as a tutor-style deck (English twin of decks/hw6.py). Built by make_learn.py.
Every data-input list is built from the truth table here and then checked: the MUX it describes must give the function."""
from blocks import *  # noqa: F401,F403
from logic import mux_ones

CHAPTER = 6
TITLE = "Multiplexers"
SUB = "HW Oct 30: build a 4-variable function with an 8-to-1 MUX"

N = ["A", "B", "C", "D"]
ON = [0, 4, 5, 8, 12, 13, 14]


def data_inputs(names, sel, on):
    """For each select value, look at the two rows (data variable 0 and 1) and pick 0, 1, x or x'."""
    var = [v for v in names if v not in sel][0]
    n, rows = len(names), []
    for s in range(2 ** len(sel)):
        pair = []
        for b in (0, 1):
            val = dict(zip(sel, (s >> (len(sel) - 1 - k) & 1 for k in range(len(sel))))); val[var] = b
            pair.append(sum(val[v] << (n - 1 - k) for k, v in enumerate(names)))
        f = tuple(int(m in on) for m in pair)
        rows.append((s, pair, f, {(0, 0): "0", (1, 1): "1", (0, 1): var, (1, 0): var + "'"}[f]))
    data = [r[3] for r in rows]
    assert mux_ones(sel, data, names) == set(on), (sel, data)
    return var, rows, data


def pair_steps(names, sel, on, title):
    var, rows, data = data_inputs(names, sel, on)
    s_name = "".join(sel)
    lines = [f"{s_name}={s:0{len(sel)}b}: m{a}, m{b} → F = {fa}, {fb} → D{s} = {d}" for s, (a, b), (fa, fb), d in rows]
    plan = []
    for k, (s, (a, b), (fa, fb), d) in enumerate(rows, 1):
        why = {"0": "both 0 → **0**", "1": "both 1 → **1**", var: f"follows {var} → **{var}**", var + "'": f"the opposite of {var} → **{var}'**"}[d]
        note = (f"Each select value has **two truth-table rows**: {var} = 0 and {var} = 1. " if k == 1 else "") + f"F = {fa}, {fb}: {why}."
        plan.append((k, [[s_name, f"{s:0{len(sel)}b}"], [f"m ({var}=0, {var}=1)", f"m{a}, m{b}"], ["F", f"{fa}, {fb}"]],
                     ", ".join(f"D{j}={x}" for j, x in enumerate(data[:k])), note))
    return steps("\n".join(lines), plan, title), data


TEACHER_STEPS, TEACHER = pair_steps(N, ["B", "C", "D"], ON, "select = BCD, data = A")
ABC_STEPS, ABC = pair_steps(N, ["A", "B", "C"], ON, "select = ABC, data = D")
assert TEACHER == ["1", "0", "0", "0", "1", "1", "A", "0"]                 # the teacher's answer: D0=D4=D5=1, D6=A, others 0
assert ABC == ["D'", "0", "1", "0", "D'", "0", "1", "D'"]                  # the teacher's second answer


def mux_quiz(q, names, sel, on, options, why):
    """Options are data-input lists; exactly one must make the MUX equal the function."""
    good = [k for k, o in enumerate(options) if mux_ones(sel, o.split(", "), names) == set(on)]
    assert len(good) == 1, (q, good)
    return quiz(q, ["D0..D{} = {}".format(len(o.split(", ")) - 1, o) for o in options], good[0], why)


SLIDES = [
    section("Multiplexers", "HW Oct 30. A MUX = a **selector switch**: its select inputs decide which data input is passed to the output."),

    slide("The homework",
        md("""
        Build this function with an **8-to-1 MUX**:

        **F(A,B,C,D) = Σ(0, 4, 5, 8, 12, 13, 14)**
        """),
        tutor("The catch: F has **4** variables, but an 8-to-1 MUX only has **3** selects. So 3 variables go to the selects, and the 4th goes into the **data inputs**. That's the trick.")),

    slide("Goals for this homework",
        goals("Understand how a MUX works: **Y = Di** with i = the select value",
              "Make a **pair table** to find D0–D7 (each is 0, 1, x, or x')",
              "Build a 4-variable function on a 3-select MUX",
              "Understand why the choice of selects **changes** the circuit")),

    section("How a MUX works", "Select = an address. The data input at that address comes out."),

    slide("The 8-to-1 MUX (74x151)",
        md("""
        | Select S2 S1 S0 | Output Y |
        |---|---|
        | 000 | D0 |
        | 001 | D1 |
        | … | … |
        | 111 | D7 |

        The formula: **Y = S2'S1'S0'·D0 + S2'S1'S0·D1 + … + S2S1S0·D7**. Each Di is ANDed with its select minterm.
        """),
        tutor("If the function has only 3 variables, it's easy: they all go to the selects, and **Di = F in row i** (0 or 1). With 4 variables you need one more step.")),

    section("The teacher's way: select = BCD", "The teacher's solution in the PDF uses B, C, D as selects and A as data."),

    slide("Pair table (select BCD)",
        TEACHER_STEPS,
        md("The rule: **(0, 0) → 0**, **(1, 1) → 1**, **(0, 1) → A**, **(1, 0) → A'**."),
        trap("When A is the data input, the pairs are **mi and mi+8** (A = the biggest bit, weight 8). Not two neighboring minterms.")),

    slide("The teacher's result",
        md("**D0 = D4 = D5 = 1, D6 = A, D1 = D2 = D3 = D7 = 0**. Select S2 S1 S0 = B C D."),
        mux(N, ["B", "C", "D"], TEACHER, ON, "select BCD"),
        tutor("Click A, B, C, D. The selected D row lights up, and the ✓ shows Y equals F. Try all 16 combinations if you want to be sure.")),

    section("The second way: select = ABC", "The teacher's solution shows this version too. Both are correct."),

    slide("Pair table (select ABC)",
        ABC_STEPS,
        md("Here D is the data input, so the pairs are **m2i and m2i+1** (neighbors)."),
        trap("D' needs an **inverter** for D. The BCD version needs no inverter at all (it only uses 0, 1, A), so it's cheaper.")),

    slide("The second result",
        md("**D0 = D4 = D7 = D', D1 = D3 = D5 = 0, D2 = D6 = 1**. Select S2 S1 S0 = A B C."),
        mux(N, ["A", "B", "C"], ABC, ON, "select ABC")),

    slide("Summary",
        flow("Pick 3 variables for the selects (if the problem doesn't say; the teacher uses BCD)",
             "Make the table: each select value → two minterms (data variable = 0 and 1) → their F values",
             "(0,0) → 0, (1,1) → 1, (0,1) → x, (1,0) → x'",
             "Write D0–D7, draw the MUX: selects, data, enable EN_L = 0, Y = F"),
        md("""
        | Select | D0 | D1 | D2 | D3 | D4 | D5 | D6 | D7 |
        |---|---|---|---|---|---|---|---|---|
        | BCD (teacher) | 1 | 0 | 0 | 0 | 1 | 1 | A | 0 |
        | ABC | D' | 0 | 1 | 0 | D' | 0 | 1 | D' |
        """)),

    section("Practice", "New functions, same method."),

    slide("Practice 1 · 3 variables, 4-to-1 MUX",
        mux_quiz("**F(A,B,C) = Σ(1, 3, 6, 7)** with a 4-to-1 MUX, select = **AB**, data = C. D0..D3 = ?", ["A", "B", "C"], ["A", "B"], [1, 3, 6, 7],
                 ["C, C, 0, 1", "C', C', 0, 1", "C, C, 1, 0", "1, 1, 0, 1"],
                 "AB=00: m0=0, m1=1 → **C**. AB=01: m2=0, m3=1 → **C**. AB=10: m4, m5 = 0, 0 → **0**. AB=11: m6, m7 = 1, 1 → **1**.")),

    slide("Practice 2 · the value of Y",
        quiz("The teacher's MUX (select BCD: D0=1, D1=0, D2=0, D3=0, D4=1, D5=1, D6=A, D7=0). Input **ABCD = 0110**. Y = ?",
             ["0", "1", "A", "D6"], 0,
             "Select BCD = 110 = 6 → Y = D6 = A = **0**. Check: 0110 = m6, and m6 isn't in the Σ → F = 0. ✓")),

    slide("Practice 3 · 4 variables",
        mux_quiz("**F(A,B,C,D) = Σ(1, 2, 3, 7, 9, 10, 11, 15)** with an 8-to-1 MUX, select = **ABC**, data = D. D0..D7 = ?", N, ["A", "B", "C"], [1, 2, 3, 7, 9, 10, 11, 15],
                 ["D, 1, 0, D, D, 1, 0, D", "D', 1, 0, D, D', 1, 0, D", "D, 1, 0, 1, D, 1, 0, 1", "1, D, 0, D, 1, D, 0, D"],
                 "ABC=000: m0=0, m1=1 → D. 001: m2, m3 = 1, 1 → 1. 010: m4, m5 = 0 → 0. 011: m6=0, m7=1 → D. The A=1 half (100–111) has the **same** pattern: D, 1, 0, D.")),

    slide("Practice 4 · pairs",
        quiz("A 4-variable F, MUX select = **BCD**, data = **A**. For D3, the two minterms you look at are…",
             ["m3 and m11", "m6 and m7", "m3 and m4", "m6 and m14"], 0,
             "BCD = 011 and A = 0 / 1 → 0011 = **m3** and 1011 = **m11**. A has weight 8, so the pair is m3 and m3+8.")),

    slide("Practice 5 · the rule",
        quiz("In the pair table, F = **1 when the data variable is 0** and **0 when it's 1**. What goes into Di?",
             ["The complement of the data variable (x')", "The data variable (x)", "1", "0"], 0,
             "F is the opposite of the data variable → **x'** (needs an inverter). If F equals the data variable → x. If both values are the same → 0 or 1.")),
]
