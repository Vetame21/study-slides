"""PR 7 (Nov 6) · State machine analysis, as a tutor-style deck (English twin of decks/hw7.py). Built by make_learn.py.
The transition/output table is computed here from the circuit's equations, so every cell on a slide is right."""
from blocks import *  # noqa: F401,F403

CHAPTER = 7
TITLE = "State machine analysis"
SUB = "HW Nov 6: from a flip-flop circuit to a state table and state diagram"

COLS = ["00", "01", "11", "10"]                       # XY in Gray order, like the teacher's table
NAME = {"00": "A", "01": "B", "10": "C", "11": "D"}   # state Q0Q1 → name (the lecturer writes Q0 first)


def nxt(q1, q0, x, y):
    """The circuit: D0 = X·Y, D1 = X', Z = X·Y·Q0 + Q1 (D flip-flops: Q* = D)."""
    return 1 - x, x & y, (x & y & q0) | q1   # Q1*, Q0*, Z


TABLE, RAW = {}, {}
for q in ["00", "01", "10", "11"]:
    TABLE[NAME[q]], RAW[q] = {}, {}
    for c in COLS:
        q1, q0, z = nxt(int(q[1]), int(q[0]), int(c[0]), int(c[1]))   # q = Q0Q1
        TABLE[NAME[q]][c] = [NAME[f"{q0}{q1}"], z]
        RAW[q][c] = f"{q0}{q1}, {z}"
# the teacher's table
assert {s: [f"{TABLE[s][c][0]},{TABLE[s][c][1]}" for c in COLS] for s in "ABCD"} == {   # the lecturer's state/output table
    "A": ["B,0", "B,0", "C,0", "A,0"], "B": ["B,1", "B,1", "C,1", "A,1"], "C": ["B,0", "B,0", "C,1", "A,0"], "D": ["B,1", "B,1", "C,1", "A,1"]}
assert not any(TABLE[s][c][0] == "D" for s in TABLE for c in COLS)   # D can never be reached

SEQ = ["11", "11", "10", "00", "01", "11"]


def table_md(raw):
    head = "| Q0Q1 | " + " | ".join(f"XY={c}" for c in COLS) + " |\n|---|" + "---|" * len(COLS) + "\n"
    if raw: return head + "\n".join(f"| {q} | " + " | ".join(RAW[q][c] for c in COLS) + " |" for q in RAW)
    head = head.replace("Q0Q1", "State")
    return head + "\n".join(f"| {NAME[q]} ({q}) | " + " | ".join(f"{TABLE[NAME[q]][c][0]}, {TABLE[NAME[q]][c][1]}" for c in COLS) + " |" for q in RAW)


def fill_steps():
    """Filling the transition/output table one cell group at a time, for state C (Q0Q1 = 10)."""
    lines = [f"XY={c}: Q0* = XY = {int(c[0]) & int(c[1])}, Q1* = X' = {1 - int(c[0])}, Z = XYQ0 + Q1 = {nxt(0, 1, int(c[0]), int(c[1]))[2]}" for c in COLS]
    plan = []
    for k, c in enumerate(COLS, 1):
        q1, q0, z = nxt(0, 1, int(c[0]), int(c[1]))   # state C: Q0 = 1, Q1 = 0
        note = ("Take one row: state **C = 10** (Q0 = 1, Q1 = 0; the lecturer's bit order, **Q0 first**). Fill each XY column using the equations." if k == 1 else
                "Only here is **Z = 1** for state 10: X = Y = 1 **and** Q0 = 1." if z else "")
        plan.append((k, [["X", c[0]], ["Y", c[1]], ["Q0*Q1*", f"{q0}{q1}"], ["Z", z]],
                     "row 10: " + " | ".join(RAW["10"][x] for x in COLS[:k]), note))
    return steps("\n".join(lines), plan, "fill in the row for state 10")


SLIDES = [
    section("State machine analysis", "HW Nov 6. You're given a **circuit** (flip-flops + gates) and asked to find **what it does**: the state table and state diagram."),

    slide("The homework",
        figure("img/hw/hw7-state-machine.png"),
        md("""
        Analyze this state machine. Write the **state table** and the **state diagram**.

        What's in the circuit:
        - Two **D flip-flops** on the same clock, with outputs **Q0** and **Q1**
        - An AND gate: X and Y → into **D0**
        - An inverter: X → into **D1**
        - Output **Z** = the OR of Q1 and (the AND of XY with Q0)
        """),
        tutor("Analysis is the reverse of design: the circuit already exists and we're looking for its table. The steps are **always the same**, just follow them.")),

    slide("Goals for this homework",
        goals("Write the **excitation, transition, and output equations** from the circuit",
              "Fill in the **transition/output table** (state × input)",
              "Name the states and draw the **state diagram**",
              "Tell **Mealy** from **Moore** machines")),

    section("Step 1: equations", "Read the circuit into formulas."),

    slide("Four analysis steps",
        flow("**Excitation equations**: what goes into each flip-flop input (D0 = …, D1 = …)",
             "**Characteristic equation**: D flip-flop → **Q∗ = D** (the next state = D at the clock)",
             "**Transition equations**: combine the two above → Q0* = …, Q1* = …",
             "**Output equation**: Z = … , then fill in the **table** and draw the **diagram**")),

    slide("Equations from the circuit",
        steps("""
        D0 = X·Y
        D1 = X'
        Q0* = D0 = X·Y
        Q1* = D1 = X'
        Z = X·Y·Q0 + Q1
        """, [
            (1, [["excitation", "D0"]], "D0 = XY", "The AND of X and Y goes into the top flip-flop."),
            (2, [["excitation", "D1"]], "D0 = XY, D1 = X'", "The inverted X goes into the bottom flip-flop."),
            (3, [["characteristic", "Q* = D"]], "Q0* = XY", "A D flip-flop just **copies D** on the rising clock edge."),
            (4, [["characteristic", "Q* = D"]], "Q0* = XY, Q1* = X'", "Those are the transition equations."),
            (5, [["output", "Z"]], "Z = XYQ0 + Q1", "The second AND (XY with Q0) goes into the OR along with Q1."),
        ], "circuit → formulas"),
        trap("Q0* and Q1* here **don't depend on the current state**, only on X and Y. That's not a calculation mistake, the circuit really is like that.")),

    slide("Mealy or Moore?",
        cards(("Moore", "the output depends **only** on the state (Z = f(Q))"),
              ("Mealy", "the output depends on the state **and the inputs** (Z = f(Q, X, Y))"),
              ("This machine", "Z = XYQ0 + Q1 → it has X, Y → **Mealy**")),
        tutor("The quick way: look at the output formula. Any input variable in it? Mealy. Only Qs? Moore.")),

    section("Step 2: the table", "Rows = the current state (Q0Q1, the lecturer's bit order), columns = the input XY. Each cell: next state, output."),

    slide("Fill in one row",
        fill_steps(),
        tutor("Each cell = **Q0∗Q1∗, Z** (Q0 written first, like the lecturer's table). For Q0∗ just look at XY, for Q1∗ look at X, and for Z look at Q1 first: if Q1 = 1, then Z = 1 right away.")),

    slide("The transition/output table",
        md(table_md(True)),
        md("The pattern: columns XY = 00 and 01 → always **01**; XY = 11 → **10**; XY = 10 → **00**. Z = 1 in every row with Q1 = 1 (01 and 11), plus one cell (10, XY = 11)."),
        figure("homework/img/ps7-transition-official.png", "The transition/output table from the lecturer's solution")),

    slide("Name the states",
        md("A = 00, B = 01, C = 10, D = 11 (bits Q0Q1):\n\n" + table_md(False)),
        figure("homework/img/ps7-table-official.png", "The state/output table from the lecturer's solution"),
        trap("Follow the lecturer: bits written **Q0Q1** and columns **00, 01, 11, 10** (Gray, like a K-map). If you use Q1Q0, B and C swap, so say clearly which order you use.")),

    section("Step 3: run it", "Watch the machine work, one clock per step."),

    slide("The machine running",
        fsm([(NAME[q], q) for q in ["00", "01", "10", "11"]], "XY", COLS, TABLE, "A", SEQ, "starting at A",
            notes=["Start at **A**.", "", "XY = 10 → every state goes to **A**.", "", "", ""]),
        tutor("Notice: **state D is never visited**. No arrow goes into D, so D can only happen right at power-up.")),

    slide("The state diagram",
        md("""
        Each state becomes a circle, each table cell becomes an **arrow** labeled **XY / Z**:

| From | XY = 00, 01 | XY = 11 | XY = 10 |
        |---|---|---|---|
        | A (00) | → B, Z = 0 | → C, Z = 0 | → A, Z = 0 |
        | B (01) | → B, Z = 1 | → C, Z = 1 | → A, Z = 1 |
        | C (10) | → B, Z = 0 | → C, Z = **1** | → A, Z = 0 |
        | D (11) | → B, Z = 1 | → C, Z = 1 | → A, Z = 1 |

        So from any state: **X' (00, 01) → B**, **11 → C**, **10 → A**. The drawing has 4 circles, each with 3 arrows going out. The 00 and 01 arrows may share one label "00, 01 / Z".
        """),
        figure("homework/img/ps7-diagram-official.png", "The state diagram from the lecturer's solution (arrow labels: XY on top, Z below)"),
        tutor("Mealy: an arrow's label = **input / output** (because the output follows the input). For Moore, the output is written **inside the circle**.")),

    slide("Summary",
        cards(("Excitation", "D0 = XY, D1 = X'"),
              ("Transition", "Q0* = XY, Q1* = X' (D flip-flop: Q* = D)"),
              ("Output", "Z = XYQ0 + Q1 → **Mealy**"),
              ("Table", "4 states × 4 inputs, each cell Q0*Q1*, Z (Q0 first); named A–D; D can't be reached"))),

    section("Practice", "The same or a similar circuit, different questions."),

    slide("Practice 1 · read the table",
        quiz("This homework's machine is in state **C (Q0Q1 = 10)**, input **XY = 11**. The output and the next state?",
             ["Z = 1, to C", "Z = 0, to C", "Z = 1, to B", "Z = 0, to A"], 0,
             "Z = XYQ0 + Q1 = 1·1·1 + 0 = **1**. Q0* = XY = 1, Q1* = X' = 0 → 10 = **C** again.")),

    slide("Practice 2 · Mealy / Moore",
        quiz("Another circuit: Q0* = X ⊕ Q0, Q1* = Q0, output **Z = Q1·Q0'**. What kind of machine?",
             ["Moore", "Mealy", "Both", "Not a state machine"], 0,
             "The output formula only uses Q1 and Q0, no X → **Moore**. (The Q* formulas may use inputs; only the output formula decides.)")),

    slide("Practice 3 · a sequence",
        quiz("This homework's machine starts at **A** with the inputs **11, 11, 00** in a row. Its Z outputs are…",
             ["0, 1, 0", "0, 0, 0", "0, 1, 1", "1, 1, 0"], 0,
             "A --11/0→ C --11/1→ C --00/0→ B. Z = **0, 1, 0**. (A Mealy output is taken **before** the clock, from the current state.)")),

    slide("Practice 4 · equations",
        quiz("A circuit uses a D flip-flop with **D = X + Q**. Its transition equation is…",
             ["Q* = X + Q", "Q* = X", "Q* = Q", "Q* = X'Q"], 0,
             "D flip-flop: **Q∗ = D**. So Q∗ just takes D's formula: Q∗ = X + Q.")),

    slide("Practice 5 · an unused state",
        quiz("Why is state D still written in this homework's table?",
             ["Because it's one of the 4 Q0Q1 combinations and can appear at power-up", "Because an arrow goes into D", "Because Z is always 1 in D", "It doesn't need to be written"], 0,
             "Two flip-flops = 4 states (00–11). D is never **reached** by an arrow, but the machine can **start** there at power-up, so it still goes in the table and diagram.")),
]
assert [TABLE["A"]["11"], TABLE["C"]["11"], TABLE["C"]["00"]] == [["C", 0], ["C", 1], ["B", 0]]   # practice 3
