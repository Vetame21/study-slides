"""Ch 7 · Sequential logic design principles (latches, flip-flops, state machines), as a tutor-style lecture deck (English twin of lectures/ch7.py).
Built by make_lecture.py. Every characteristic equation, state table, timing diagram, minimisation and design result is
computed or checked here, so the tables on the slides cannot drift from the circuit's equations."""
from blocks import *  # noqa: F401,F403
from common_en import expr_quiz
from logic import ones, same

CHAPTER = 7
TITLE = "Latches, flip-flops, state machines"
SUB = "S-R/D latch, D/J-K/T flip-flop, timing, Mealy/Moore, state-machine analysis and design"

# ---------- characteristic equations (one-letter names for logic.py) ----------
SRQ, JKQ, TQ = ["S", "R", "Q"], ["J", "K", "Q"], ["T", "Q"]
SR_NEXT = {m for m in range(8) if (m >> 2 & 1) or (not (m >> 1 & 1) and (m & 1))}            # S=1 sets, R=0 holds
assert all((m in ones("S + R'Q", SRQ)) == (m in SR_NEXT) for m in range(8) if not ((m >> 2 & 1) and (m >> 1 & 1)))   # S=R=1 is don't care


def jk(q, j, k): return q if (j, k) == (0, 0) else 0 if (j, k) == (0, 1) else 1 if (j, k) == (1, 0) else 1 - q


assert ones("JQ' + K'Q", JKQ) == {m for m in range(8) if jk(m & 1, m >> 2 & 1, m >> 1 & 1)}
assert ones("TQ' + T'Q", TQ) == {1, 2}

# ---------- J-K timing diagram ----------
J_IN, K_IN = [1, 0, 1, 1, 0, 0], [0, 0, 1, 1, 1, 0]
Q_RUN = [0]
for j, k in zip(J_IN, K_IN): Q_RUN.append(jk(Q_RUN[-1], j, k))
assert Q_RUN == [0, 1, 1, 0, 1, 0, 0]
JK_NAME = {(0, 0): "hold", (0, 1): "reset", (1, 0): "set", (1, 1): "toggle"}
JK_WAVE = wave([f"↑{k}" for k in range(1, 7)],
               [("J", J_IN), ("K", K_IN), ("Q", Q_RUN[1:])],
               [f"Rising edge {k}: J = {j}, K = {kk} → **{JK_NAME[(j, kk)]}**. Old Q {Q_RUN[k - 1]} → new Q **{Q_RUN[k]}**." for k, (j, kk) in enumerate(zip(J_IN, K_IN), 1)],
               "J-K flip-flop, Q starts at 0")

# ---------- analysis example 1: D flip-flops ----------
NAME2 = {"00": "A", "01": "B", "10": "C", "11": "D"}


def ex1(q1, q0, x):
    """D0 = Q1'·x, D1 = Q1·x + Q0·x, y = (Q0 + Q1)·x'. Returns Q1∗, Q0∗, y."""
    return (q1 & x) | (q0 & x), (1 - q1) & x, (q0 | q1) & (1 - x)


EX1 = {NAME2[q]: {str(x): [NAME2["%d%d" % ex1(int(q[0]), int(q[1]), x)[:2]], ex1(int(q[0]), int(q[1]), x)[2]] for x in (0, 1)} for q in NAME2}
assert EX1 == {"A": {"0": ["A", 0], "1": ["B", 0]}, "B": {"0": ["A", 1], "1": ["D", 0]},
               "C": {"0": ["A", 1], "1": ["C", 0]}, "D": {"0": ["A", 1], "1": ["C", 0]}}       # the lecture's table
EX1_RAW = "| Q1Q0 | x = 0 | x = 1 |\n|---|---|---|\n" + "\n".join(
    f"| {q} | " + " | ".join("%d%d, %d" % ex1(int(q[0]), int(q[1]), x) for x in (0, 1)) + " |" for q in NAME2)
EX1_NAMED = "| S | x = 0 | x = 1 |\n|---|---|---|\n" + "\n".join(
    f"| {n} ({q}) | " + " | ".join(f"{EX1[n][str(x)][0]}, {EX1[n][str(x)][1]}" for x in (0, 1)) + " |" for q, n in NAME2.items())
EX1_SEQ = ["1", "1", "1", "0", "1", "0"]
EX1_STEPS = steps("\n".join(f"x = {x}: Q0∗ = Q1'x = {(1 - 0) & x}, Q1∗ = Q1x + Q0x = {x}, y = (Q0+Q1)x' = {1 - x}" for x in (0, 1)),
                  [(1, [["Q1Q0", "01"], ["x", 0]], "01, x=0 → 00, 1", "Take state **01** (Q1 = 0, Q0 = 1). x = 0: Q0∗ = 0, Q1∗ = 0, y = (1 + 0)·1 = **1**."),
                   (2, [["Q1Q0", "01"], ["x", 1]], "01, x=1 → 11, 0", "x = 1: Q0∗ = 1·1 = 1, Q1∗ = 0 + 1 = 1 → **11**, y = 0. The same as the check on the lecture slide.")],
                  "filling in the row of state 01")
assert ex1(0, 1, 0) == (0, 0, 1) and ex1(0, 1, 1) == (1, 1, 0)

# ---------- analysis example 3: J-K flip-flops ----------
COLS = ["00", "01", "11", "10"]


def ex3(q1, q2, x, y):
    """J1 = X, K1 = X·Y, J2 = X', K2 = 0, Z = X·Q1 + Q2."""
    return jk(q1, x, x & y), jk(q2, 1 - x, 0), (x & q1) | q2


EX3 = {q: {c: ex3(int(q[0]), int(q[1]), int(c[0]), int(c[1])) for c in COLS} for q in NAME2}
EX3_WANT = {"00": ["01,0", "01,0", "10,0", "10,0"], "01": ["01,1", "01,1", "11,1", "11,1"],
            "10": ["11,0", "11,0", "00,1", "10,1"], "11": ["11,1", "11,1", "01,1", "11,1"]}
assert {q: ["%d%d,%d" % EX3[q][c] for c in COLS] for q in NAME2} == EX3_WANT                   # the lecture's table
assert same("XQ' + (XY)'Q", "XQ' + X'Q + Y'Q", ["X", "Y", "Q"])                                  # Q1∗ simplification
EX3_RAW = "| Q1Q2 | XY = 00 | 01 | 11 | 10 |\n|---|---|---|---|---|\n" + "\n".join(
    f"| {NAME2[q]} ({q}) | " + " | ".join("%d%d, %d" % EX3[q][c] for c in COLS) + " |" for q in NAME2)

# ---------- 110 sequence detector (Mealy, D flip-flops) ----------
DET = {"A": "00", "B": "10", "C": "11"}
DET_T = {"A": {"0": ["A", 0], "1": ["B", 0]}, "B": {"0": ["A", 0], "1": ["C", 0]}, "C": {"0": ["A", 1], "1": ["C", 0]}}
BY_CODE = {v: k for k, v in DET.items()}
for s, code in DET.items():
    q1, q2 = int(code[0]), int(code[1])
    for x in (0, 1):
        nxt = BY_CODE["%d%d" % (x, q1 & x)]                         # D1 = x, D2 = Q1·x
        assert [nxt, q2 & (1 - x)] == DET_T[s][str(x)], (s, x)       # z = Q2·x'
DET_IN = "1101100"
st, DET_OUT = "A", []
for ch in DET_IN:
    DET_OUT.append(DET_T[st][ch][1]); st = DET_T[st][ch][0]
assert "".join(map(str, DET_OUT)) == "0010010"
st, out = "A", ""
for ch in "0110": out += str(DET_T[st][ch][1]); st = DET_T[st][ch][0]
assert out == "0001"                                                       # the detector quiz

# ---------- design from a state table (lecture 7.4.1), decomposed assignment Q1 Q2 Q3 ----------
AB = ["00", "01", "11", "10"]
T741 = {"INIT": ["A0", "A0", "A1", "A1"], "A0": ["OK0", "OK0", "A1", "A1"], "A1": ["A0", "A0", "OK1", "OK1"],
        "OK0": ["OK0", "OK0", "OK1", "A1"], "OK1": ["A0", "OK0", "OK1", "OK1"]}
Z741 = {"INIT": 0, "A0": 0, "A1": 0, "OK0": 1, "OK1": 1}
CODE741 = {"INIT": "000", "A0": "100", "A1": "101", "OK0": "110", "OK1": "111"}
for s, row in T741.items():
    q1, q2, q3 = map(int, CODE741[s])
    assert Z741[s] == q2                                                                   # Z = Q2
    for ab, nxt in zip(AB, row):
        a, b = int(ab[0]), int(ab[1])
        d = (1, (q3 & a) | (q2 & b) | (q1 & (1 - q3) & (1 - a)), a)                        # D1, D2, D3
        assert "%d%d%d" % d == CODE741[nxt], (s, ab, d, nxt)

# ---------- state minimisation (partition refinement) ----------
MIN_T = {"A": (("B", 0), ("C", 0)), "B": (("A", 0), ("D", 1)), "C": (("A", 0), ("D", 1)), "D": (("D", 0), ("A", 1))}


def refine(t):
    group = {s: tuple(o for _, o in t[s]) for s in t}
    rounds = []
    while True:
        names = {g: k for k, g in enumerate(sorted(set(group.values()), key=str))}
        cls = {s: names[group[s]] for s in t}
        rounds.append(cls)
        new = {s: (cls[s],) + tuple(cls[n] for n, _ in t[s]) for s in t}
        if len(set(new.values())) == len(set(cls.values())): return rounds
        group = new


ROUNDS = refine(MIN_T)
FINAL = ROUNDS[-1]
assert FINAL["B"] == FINAL["C"] and len(set(FINAL.values())) == 3
assert ROUNDS[0]["B"] == ROUNDS[0]["C"] == ROUNDS[0]["D"] != ROUNDS[0]["A"]            # partition 0 on the slide
MIN_TABLE = "| S | x = 0 | x = 1 |\n|---|---|---|\n" + "\n".join(f"| {s} | {a[0]}, {a[1]} | {b[0]}, {b[1]} |" for s, (a, b) in MIN_T.items())

# ---------- T-bird outputs (Q2 Q1 Q0 → one-letter names U V W) ----------
TB = {"IDLE": "000", "L1": "001", "L2": "011", "L3": "010", "R1": "101", "R2": "111", "R3": "110", "LR3": "100"}
LAMPS = {"IDLE": "", "L1": "A", "L2": "AB", "L3": "ABC", "R1": "a", "R2": "ab", "R3": "abc", "LR3": "ABCabc"}
UVW = ["U", "V", "W"]
for lamp, expr in {"A": "U'W + U'V + UV'W'", "B": "U'V + UV'W'", "C": "U'VW' + UV'W'", "a": "U", "b": "UV + UW'", "c": "UW'"}.items():
    assert ones(expr, UVW) == {int(TB[s], 2) for s, l in LAMPS.items() if lamp in l}, lamp

SLIDES = [
    section("Latches, flip-flops, state machines", "Ch 7. Circuits with memory: the output depends on more than the present input."),

    slide("Goals for this chapter",
        goals("Tell **combinational from sequential**, latches from flip-flops",
              "Know the **characteristic equations** of S-R, D, J-K, T",
              "Draw a flip-flop **timing diagram** (setup/hold, metastability)",
              "Tell **Mealy from Moore**",
              "**Analyse** a state machine: equations → table → diagram",
              "**Design** a state machine from words (sequence detector, minimisation, assignment)")),

    section("Sequential circuits", "Combinational logic + memory elements."),

    slide("State and the bistable element",
        md("""
        **Combinational**: the output depends only on the **present** inputs. **Sequential**: it depends on the present inputs **and the past**. The past is stored in **memory elements**.

        **State** = the outputs Q of all memory elements. n flip-flops give at most **2ⁿ states**. State changes usually happen on a **clock** tick.
        """),
        cards(("Bistable element", "two inverters in a loop. Two stable states (Q = 0 or 1) and one **metastable** one (in the middle, around 2.5 V)"),
              ("Metastability", "forced exactly to the threshold, it can hang there for a long time before falling to 0 or 1. That's why setup/hold times exist"),
              ("Latch", "the output can change **any time** the inputs allow it. **Level** sensitive"),
              ("Flip-flop", "the output changes only at a clock **edge** (rising or falling). **Edge** sensitive"))),

    section("Latches", "S-R, S'-R' and the D latch."),

    slide("S-R latch (NOR)",
        md("""
        Two cross-coupled NORs. **S = Set** forces Q = 1, **R = Reset** forces Q = 0.

        | S | R | Q∗ | action |
        |---|---|---|---|
        | 0 | 0 | Q | **hold** (remember) |
        | 0 | 1 | 0 | reset |
        | 1 | 0 | 1 | set |
        | 1 | 1 | 0 (Q and Q' both 0) | **not allowed** |

        Characteristic equation (S = R = 1 as don't care): **Q∗ = S + R'Q**. Q∗ = the **next** value of Q.
        """),
        figure("img/lecture/ch7-sr-latch.svg"),
        tutor("A NOR with any input at 1 outputs 0. So R = 1 \"kills\" Q, S = 1 kills Q'. And S going back to 0 changes nothing: that's **memory**.")),

    slide("S'-R' latch (NAND) and latches with enable",
        md("""
        The same structure with NANDs. **Active-low** inputs (a 0 does the action):

        | S' | R' | Q∗ | action |
        |---|---|---|---|
        | 1 | 1 | Q | hold |
        | 1 | 0 | 0 | reset |
        | 0 | 1 | 1 | set |
        | 0 | 0 | 1 (both 1) | **not allowed** |
        """),
        cards(("S-R latch with enable C", "two extra NANDs in front: S and R matter only while **C = 1**. C = 0 → hold"),
              ("D latch", "S = D, R = D'. The forbidden input is gone. **C = 1**: transparent (Q follows D). **C = 0**: hold. **Q∗ = D**"))),

    section("Flip-flops", "D, J-K, T and their characteristic equations."),

    slide("D flip-flop (edge-triggered)",
        md("""
        Two D latches in series (**master-slave**). Result: Q takes the value of D **at the rising edge** of CLK and holds it for a whole cycle. A bubble on the clock input: active on the **falling edge**. **Q∗ = D**.

        | D | CLK | Q |
        |---|---|---|
        | 0 | rising edge | 0 |
        | 1 | rising edge | 1 |
        | x | no edge | old Q |
        """),
        figure("img/lecture/ch7-d-latch-timing.svg"),
        figure("img/lecture/ch7-d-ff-timing.svg"),
        tutor("**Latch vs flip-flop on a timing diagram**: latch → look at the whole time enable = 1 (Q follows D, glitches pass too). Flip-flop → look **only at the clock edges**: read D just before the edge, Q changes after it and stays until the next edge."),
        md("**D flip-flop with enable**: a MUX in front of D: Din = EN·D + EN'·Q. EN = 0 → keeps its value.")),

    slide("J-K and T flip-flops",
        md("""
        | J | K | Q∗ | name |
        |---|---|---|---|
        | 0 | 0 | Q | **hold** |
        | 0 | 1 | 0 | reset |
        | 1 | 0 | 1 | set |
        | 1 | 1 | Q' | **toggle** |

        **Q∗ = J·Q' + K'·Q**. T flip-flop: T = 1 → flips every clock, T = 0 → hold. **Q∗ = T ⊕ Q = T·Q' + T'·Q**. T = 1 all the time → Q runs at half the clock frequency.
        """),
        trap("J = K = 0 is **HOLD**, not toggle. Toggle is J = K = **1**."),
        tutor("Memory aid: J can only set while Q = 0 (J·Q'), K can only reset while Q = 1, and K' is what **keeps** a 1.")),

    slide("Summary of characteristic equations",
        md("""
        | Device | Equation |
        |---|---|
        | S-R latch | Q∗ = S + R'·Q  (S·R = 0) |
        | D latch / D flip-flop | Q∗ = D |
        | J-K flip-flop | Q∗ = J·Q' + K'·Q |
        | T flip-flop | Q∗ = T ⊕ Q = T·Q' + T'·Q |
        | T with enable | Q∗ = EN·Q' + EN'·Q |

        **Conversions**: J-K as T: J = K = T. J-K as D: J = D, K = D'. D as T: D = T ⊕ Q. D as J-K: D = J·Q' + K'·Q.
        """)),

    slide("Check · J-K",
        expr_quiz("The characteristic equation of a **J-K flip-flop** (variables J, K, Q) is Q∗ = …", JKQ, "JQ' + K'Q",
                  ["JQ' + K'Q", "JQ + KQ'", "J + K'Q", "J'Q + KQ'"],
                  "Hold at 00, reset at 01, set at 10, toggle at 11 → **JQ' + K'Q**. J + K'Q is wrong at J = K = 1 (it should toggle, not give 1).")),

    section("Timing", "Setup, hold, and how to draw a timing diagram."),

    slide("Setup, hold, propagation delay",
        cards(("t_setup", "D must be **stable before** the active clock edge for at least t_setup"),
              ("t_hold", "D must **stay stable after** the edge for at least t_hold"),
              ("clock-to-Q", "the time from the clock edge until Q actually changes")),
        figure("img/lecture/ch7-setup-hold.svg"),
        trap("D changing inside the window [edge − t_setup, edge + t_hold] → the flip-flop may go **metastable**: Q hangs between 0 and 1 for an unpredictable time, then falls to either value.")),

    slide("J-K timing diagram, one edge per step",
        JK_WAVE,
        tutor("At every edge: read J and K **just before** the edge, compute Q∗ from the **old** Q, draw Q changing **just after** the edge. Between edges Q is flat.")),

    slide("Method: flip-flop and latch timing diagrams",
        flow("Identify the device and its **trigger**: rising edge, falling edge, or level (latch)",
             "Write the **characteristic equation** (D: Q∗ = D; J-K: JQ' + K'Q; T: T ⊕ Q; S-R: S + R'Q)",
             "Mark every active edge with a vertical line. Initial Q (assume 0 if not given)",
             "At each edge: take the inputs **just before** it, compute Q∗, draw the change **just after** it. Between edges Q is flat",
             "**Latch**: while enable is active, Q follows the equation continuously (D latch: Q = D); enable off → hold. S'-R' (NAND): active-low inputs",
             "Q' is always the inverse of Q (except in the forbidden S-R state)"),
        md("Mini example: a rising-edge T flip-flop, T = 1 for 3 edges, Q starts at 0 → Q = 1, 0, 1. Q runs at half the clock frequency.")),

    section("State machines", "Mealy vs Moore, tables and diagrams."),

    slide("Structure and Mealy vs Moore",
        md("""
        **Clocked synchronous state machine**: every flip-flop uses the **same** clock. Three blocks: **next-state logic F**, **state memory** (flip-flops), **output logic G**. S∗ = F(S, inputs).

        | | Mealy | Moore |
        |---|---|---|
        | Output | Z = G(**state, inputs**) | Z = G(**state only**) |
        | In the diagram | on the **arcs**: label X/Z | inside the state **circle** |
        | In the table | one output per (state, input) cell | one output per state |
        """),
        figure("img/lecture/ch7-mealy-moore.svg"),
        tutor("How to decide: look at the **output equation**. An input variable (X, Y, …) in it? → **Mealy**. Only Q's? → **Moore**. Say it explicitly in your answer: it earns points.")),

    slide("Ways to describe a state machine",
        cards(("State/output table", "one row per current state, one column per input combination. Cell: next state, output"),
              ("Transition table", "the same, but the state written as flip-flop bits (Q1Q0)"),
              ("State diagram", "a circle per state, an arc per transition with the input condition (and the output for Mealy)"),
              ("Arc rule", "the arcs leaving each state must cover **every input combination exactly once**"))),

    slide("Check · Mealy or Moore",
        quiz("The output equation is **y = (Q0 + Q1)·x'**. Which machine is it?", ["Mealy", "Moore", "Both", "Can't tell"], 0,
             "There's an **x** (input) in the output equation → **Mealy**. Its output is written on the arcs (x/y).")),

    section("Analysis with D flip-flops", "From circuit to table and diagram. Lecture example 1."),

    slide("The analysis flow",
        flow("**Excitation equations**: what feeds each flip-flop input (D0 = …, D1 = …)",
             "The flip-flop's **characteristic equation** (D: Q∗ = D)",
             "**Transition equations**: substitute (Q0∗ = D0, Q1∗ = D1)",
             "**Output equation** (Z = …) → Mealy or Moore",
             "**Transition/output table** → name the states → **state/output table**",
             "**State diagram**"),
        md("""
        **Lecture example 1**: two D flip-flops (Q1, Q0), input x, output y.
        D0 = Q1'·x, D1 = Q1·x + Q0·x, y = (Q0 + Q1)·x'.
        → Q0∗ = Q1'x, Q1∗ = Q1x + Q0x. y contains x → **Mealy**.
        """)),

    slide("Filling in the table",
        EX1_STEPS,
        md(EX1_RAW)),

    slide("State table, and run it",
        md("Names A = 00, B = 01, C = 10, D = 11:\n\n" + EX1_NAMED),
        figure("img/lecture/ch7-example1-diagram.svg"),
        fsm([(n, q) for q, n in NAME2.items()], "x", ["0", "1"], EX1, "A", EX1_SEQ, "starting at A",
            notes=["Start in **A** (00)."] + [""] * len(EX1_SEQ)),
        tutor("The diagram: one circle per state, one arc per cell labelled **x/y**. Row B, for example: B → A labelled 0/1, B → D labelled 1/0. Arcs with the same source and destination may be merged.")),

    slide("Method: analysing a state machine (D flip-flops)",
        flow("**Read the circuit**: write what drives each D (D0 = …, D1 = …) and the output equation Z. Watch AND vs OR; bubbles = inversion",
             "**Transition equations**: Q∗ = D, so Q0∗ = D0, Q1∗ = D1",
             "**Classify**: an input in the output → Mealy. Only Q's → Moore",
             "**Transition/output table**: rows = **every** state (00, 01, 10, 11), columns = every input combination (two inputs: Gray 00, 01, 11, 10). Cell = Q1∗Q0∗, Z",
             "**State table**: name the states (A = 00, …) and replace the codes",
             "**Diagram**: a circle per state, an arc per cell, label X/Z (Mealy) or Z in the circle (Moore). Merge identical arcs",
             "**Check**: every state has an arc for every input combination; mention unreachable states if any"),
        md("Mini example: D0 = X·Q0', D1 = Q0, Z = Q1 → Q0∗ = XQ0', Q1∗ = Q0, **Moore**. 01 → 10 for both values of X (Q0∗ = X·0 = 0, Q1∗ = 1).")),

    section("Analysis with J-K flip-flops", "Only one difference: Q∗ is not equal to the input."),

    slide("Lecture example 3 (J-K)",
        md("""
        Inputs X, Y; flip-flops Q1, Q2; output Z. **J1 = X, K1 = X·Y, J2 = X', K2 = 0**, Z = X·Q1 + Q2.

        Substitute into **Q∗ = J·Q' + K'·Q**:
        - Q1∗ = X·Q1' + (XY)'·Q1 = X·Q1' + X'·Q1 + Y'·Q1 (DeMorgan)
        - Q2∗ = X'·Q2' + 0'·Q2 = X'·Q2' + Q2
        - Z = X·Q1 + Q2 → contains X → **Mealy**
        """),
        md(EX3_RAW),
        figure("img/lecture/ch7-example3-diagram.svg"),
        tutor("A per-cell shortcut without algebra: evaluate J and K in that cell, then 00 = hold, 01 = reset, 10 = set, 11 = toggle (T: 1 = flip, 0 = hold).")),

    slide("Method: analysis with J-K or T",
        flow("Write the **excitation equations** from the circuit: J1, K1, J0, K0 (or T1, T0)",
             "Write the characteristic equation you'll use: J-K: Q∗ = JQ' + K'Q; T: Q∗ = T ⊕ Q",
             "**Substitute** to get each transition equation. Simplify with DeMorgan if K is a product/sum",
             "The rest is the D template: outputs, Mealy/Moore, table, names, diagram"),
        trap("""
        1. Forgetting to complement K (it's **K'·Q**).
        2. Using the **new** Q on the right-hand side. Q∗ is computed only from the current state and inputs.
        3. Swapping the order of Q1Q0 in the table. Always write the most significant flip-flop first, and say which order you use.
        4. Writing Q∗ = J. For J-K and T the next state also depends on the **present Q**.
        """)),

    section("Design with a state diagram", "Lecture example: Thunderbird tail lights, 7 steps."),

    slide("T-bird tail lights",
        md("""
        Three lights per side. Inputs LEFT, RIGHT, HAZ. Left: light 1, 2, 3 lamps in sequence, then back to IDLE. Right likewise. HAZ: alternate IDLE and all 6 on (LR3).

        Flow: **state diagram → verification → assignment → transition table → transition equations → excitation/output equations → circuit**.
        """),
        figure("img/lecture/ch7-tbird-diagram.svg"),
        cards(("8 states", "IDLE, L1, L2, L3, R1, R2, R3, LR3. Outputs depend on the state only → **Moore**"),
              ("Verification", "the arcs out of each state must be **mutually exclusive** and **complete**. The first version fails with LEFT and RIGHT together → give HAZ priority, treat LEFT·RIGHT as hazard"),
              ("Assignment", "8 states → **3 flip-flops** (2ˢ ≥ r). Q2Q1Q0: IDLE 000, L1 001, L2 011, L3 010, R1 101, R2 111, R3 110, LR3 100"))),

    slide("T-bird: equations",
        md("""
        **Transition p-term** = (minterm of the current state) · (transition expression). Q∗ = the OR of the p-terms of every row whose Q∗ is 1. With D flip-flops, D = Q∗:

        D0 = Q2'Q1'Q0'·HAZ'·(LEFT ⊕ RIGHT) + Q1'Q0·HAZ'
        D1 = Q0·HAZ'
        D2 = Q2'Q1'Q0'·(HAZ + RIGHT) + Q2'Q0·HAZ + Q2Q0

        Outputs (Moore, from the state codes): LA = Q2'Q0 + Q2'Q1 + Q2Q1'Q0', LB = Q2'Q1 + Q2Q1'Q0', LC = Q2'Q1Q0' + Q2Q1'Q0', RA = Q2, RB = Q2Q1 + Q2Q0', RC = Q2Q0'.
        """),
        tutor("Check one: LA is on in L1 (001), L2 (011), L3 (010) and LR3 (100). Q2'Q0 covers 001, 011; Q2'Q1 covers 011, 010; Q2Q1'Q0' covers 100. ✓")),

    section("Design with a state table", "From words to a circuit: table, minimisation, assignment, excitation."),

    slide("The design flow from a word description",
        flow("**State/output table**: start at the initial state, add a state for every \"memory\" you need",
             "**State minimisation**: merge equivalent states",
             "**State assignment**: give binary codes (s = ⌈log₂ r⌉ flip-flops)",
             "**Transition/output table** (names → codes)",
             "**Excitation table** (D flip-flops: D = Q∗)",
             "**Excitation/output equations** with K-maps (unused codes = don't cares)",
             "**Circuit**")),

    slide("Lecture example 7.4.1",
        md("""
        Inputs A, B, output Z. Z = 1 if A was the **same** at the last two clock ticks, OR B has been 1 ever since the first condition was last true.

        | Meaning | S | AB=00 | 01 | 11 | 10 | Z |
        |---|---|---|---|---|---|---|
        | Initial | INIT | A0 | A0 | A1 | A1 | 0 |
        | Got a 0 on A | A0 | OK0 | OK0 | A1 | A1 | 0 |
        | Got a 1 on A | A1 | A0 | A0 | OK1 | OK1 | 0 |
        | Two equal, last A = 0 | OK0 | OK0 | OK0 | OK1 | A1 | 1 |
        | Two equal, last A = 1 | OK1 | A0 | OK0 | OK1 | OK1 | 1 |

        **Decomposed** assignment (each bit has a meaning): Q1 = \"not INIT\", Q2 = \"Z condition holds\", Q3 = the previous A. INIT 000, A0 100, A1 101, OK0 110, OK1 111.

        The result: **D1 = 1, D2 = Q3·A + Q2·B + Q1·Q3'·A', D3 = A, Z = Q2**.
        """),
        tutor("A \"clever\" assignment makes the equations short: Z = Q2 directly, D3 = A directly. Other choices: simplest (000, 001, …), one-hot (one flip-flop per state).")),

    slide("State minimisation",
        md("Two states are **equivalent** if (1) their outputs are the same for every input, and (2) their next states are the same or equivalent. An example (Mealy, cell = next, Z):\n\n" + MIN_TABLE),
        md("""
        **Partition 0** (same outputs): {A}, {B, C, D}.
        Replace next states by their group: B → (A, BCD), C → (A, BCD), D → (BCD, A). D differs → split it off.
        **Partition 1**: {A}, {B, C}, {D}. Check again: nothing splits → done. **B ≡ C**, so 4 states become **3**.
        """),
        tutor("Fewer states = fewer flip-flops and simpler logic. The minimised machine must give the same output sequence for every input sequence.")),

    slide("Method: state minimisation",
        flow("Write the state table (Mealy: outputs per input)",
             "**Partition 0**: states with identical output rows go into the same group",
             "In every group, replace each next state by its **group name**. States of one group whose next groups differ → **split**",
             "Repeat until no group splits. The remaining groups = the **equivalence classes**",
             "Rewrite the table with one state per class")),

    section("A full example: the 110 detector", "Mealy, D flip-flops, from words to equations."),

    slide("The 110 sequence detector",
        md("""
        z = 1 when the last three inputs are **1, 1, 0**. States: **A** = nothing useful yet, **B** = last input 1, **C** = last two inputs 1 1.
        Assignment Q1Q2: A = 00, B = 10, C = 11 (01 unused = **don't care**).

        | S (Q1Q2) | x = 0 | x = 1 |
        |---|---|---|
        | A (00) | A, 0 | B, 0 |
        | B (10) | A, 0 | C, 0 |
        | C (11) | A, **1** | C, 0 |

        K-maps with the don't care: **D1 = x, D2 = Q1·x, z = Q2·x'**.
        """),
        figure("img/lecture/ch7-detector-110.svg"),
        fsm([(s, c) for s, c in DET.items()], "x", ["0", "1"], DET_T, "A", list(DET_IN), "input 1101100",
            notes=["Start in **A**."] + [""] * len(DET_IN)),
        tutor(f"Input 1101100 → output **{''.join(map(str, DET_OUT))}**. Notice C → 1 stays in C: \"111\" still waits for a 0. That's **overlap**.")),

    slide("Method: design from words (sequence detectors)",
        flow("**Mealy or Moore** (if not given). Mealy: Z on the arcs, usually fewer states",
             "**State diagram**: the initial state = \"no progress\". Each state remembers how much of the pattern has matched. An arc for **every input value**. On a mismatch go to the state for the longest suffix that still matches (**overlap**)",
             "**State table** from the diagram. **Minimise** if there are equivalent states",
             "**Assignment**: ⌈log₂ r⌉ flip-flops; unused codes = don't cares",
             "**Transition table** (Q1Q0 x → Q1∗Q0∗) and **excitation table** (D = Q∗; T: T = Q ⊕ Q∗)",
             "**K-maps** for each D and for Z (variables: the Q's and inputs, don't cares for unused states)",
             "**Draw the circuit** and **check** by running an input string through the state table"),
        trap("Forgetting a state (every state needs an arc for every input), forgetting overlap, putting Mealy/Moore outputs in the wrong place, and not using don't cares for unused codes.")),

    slide("Check · detector",
        quiz("The 110 detector above, starting in A, input **0110**. Its output?", ["0001", "0010", "0100", "0000"], 0,
             "0: A → A (0). 1: A → B (0). 1: B → C (0). 0: C → A, output **1**. So **0001**.")),
]
