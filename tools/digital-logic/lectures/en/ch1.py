"""Ch 1 · Introduction to digital logic, as a tutor-style lecture deck (English twin of lectures/ch1.py). Built by make_lecture.py.
Every truth table and gate value on a slide is computed here (logic.sim / logic.ones), not typed by hand."""
from blocks import *  # noqa: F401,F403
from logic import sim, check_circuit, ones

CHAPTER = 1
TITLE = "Introduction to digital logic"
SUB = "Analog vs digital, combinational vs sequential, basic gates and truth tables"

GATES = ["AND", "OR", "NAND", "NOR", "XOR", "XNOR"]
OP = {"AND": lambda a, b: a & b, "OR": lambda a, b: a | b, "NAND": lambda a, b: 1 - (a & b), "NOR": lambda a, b: 1 - (a | b),
      "XOR": lambda a, b: a ^ b, "XNOR": lambda a, b: 1 - (a ^ b)}
GATE_TABLE = "| A | B | " + " | ".join(GATES) + " |\n|---|---|" + "---|" * len(GATES) + "\n" + \
    "\n".join(f"| {a} | {b} | " + " | ".join(str(OP[g](a, b)) for g in GATES) + " |" for a in (0, 1) for b in (0, 1))

EX = [("G1", "AND", ["A", "B"], "X"), ("G2", "NOT", ["C"], "Y"), ("G3", "OR", ["X", "Y"], "F")]
EXG = [{"name": n, "type": t, "ins": i, "out": o} for n, t, i, o in EX]
check_circuit(EXG, ["A", "B", "C"], {"F": "AB + C'"})
ROWS = [(a, b, c, sim(EXG, {"A": a, "B": b, "C": c})) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
EX_TABLE = "| A B C | X = AB | Y = C' | **F = X + Y** |\n|---|---|---|---|\n" + \
    "\n".join(f"| {a} {b} {c} | {w['X']} | {w['Y']} | **{w['F']}** |" for a, b, c, w in ROWS)
assert [w["F"] for *_, w in ROWS] == [int(m in ones("AB + C'", ["A", "B", "C"])) for m in range(8)]

T = [("G1", "NAND", ["A", "B"], "X"), ("G2", "XOR", ["X", "C"], "F")]
TW = sim([{"name": n, "type": t, "ins": i, "out": o} for n, t, i, o in T], {"A": 1, "B": 1, "C": 1})
assert (TW["X"], TW["F"]) == (0, 1)
assert len(ones("A'B + C", ["A", "B", "C"])) == 5

SLIDES = [
    section("Introduction to digital logic", "Ch 1. The foundation: a signal has only **two values**, and every circuit is built from **gates**."),

    slide("Goals for this chapter",
        goals("Tell **analog** from **digital** signals",
              "Tell **combinational** from **sequential** circuits (the ones with memory)",
              "Know the 7 **basic gates** and their truth tables by heart",
              "Build a **truth table** from a gate circuit or an expression")),

    slide("Analog vs digital",
        cards(("Analog", "The value can be **anything** in a range: a microphone voltage, a temperature."),
              ("Digital", "Only **two values**: 0 and 1. Same thing as LOW/HIGH or FALSE/TRUE, just different names.")),
        md("**Digital system** = circuits that process signals with only two values. Everything a computer does is built from such circuits."),
        tutor("Why has everything \"gone digital\" (music, phones, cameras)? Because **small noise can't turn a 0 into a 1**. So digital signals resist interference and are easy to copy, store and process by computer.")),

    slide("Combinational vs sequential",
        cards(("Combinational", "Outputs depend only on the **current inputs**. Same inputs → same output, always. **No memory.** Example: an AND gate."),
              ("Sequential", "Outputs depend on the current inputs **and the past sequence of inputs**. **Has memory** (flip-flops that store a 0/1 and change on a clock).")),
        md("A sequential example: the TV channel button. Pressing \"up\" gives a different channel depending on which one was on before."),
        tutor("Quick test: **\"Can the same inputs give different outputs at different times?\"** If yes → sequential, it remembers something. Combinational is Ch 4–6, sequential Ch 7–8.")),

    slide("Check · circuit type",
        quiz("A hallway light circuit: each time the button is pressed, the light **toggles** (on ↔ off). What kind of circuit is it?",
             ["Combinational, because it has only one button", "Sequential, because the output depends on the previous state",
              "Combinational, because the output is only 0 or 1", "It can't be built with digital circuits"],
             1, "Pressing the **same** button can turn the light on **or** off, depending on what it was before. So the circuit **remembers** a state → **sequential**.")),

    slide("Logic levels and notation",
        md("""
        In a real circuit 0 and 1 are **voltage ranges**: a low voltage = **0 (LOW)**, a high voltage = **1 (HIGH)**, the middle is forbidden. In the course we only use the abstract 0 and 1.

        | Written | Means |
        |---|---|
        | A' (or a bar over A) | NOT A (complement) |
        | A·B or AB | A AND B |
        | A + B | A OR B |
        | a signal ending in **_L** (e.g. LD_L) | **active-low**: \"active\" (doing its job) when it is **0** |
        | a small circle on a gate symbol | inversion |
        """),
        trap("**+** in switching algebra is **OR**, not addition. So **1 + 1 = 1**, not 2.")),

    slide("IC sizes",
        md("""
        | Class | Contains | Example |
        |---|---|---|
        | SSI | 1–20 gates | a chip with 4 NAND gates |
        | MSI | 20–200 gates | decoders, counters |
        | LSI | 200–200,000 gates | small memories |
        | VLSI | over 1,000,000 transistors | processors |
        """),
        tutor("Just recognise these. What you'll meet a lot in Ch 6 and 8 are **MSI** chips like the 74x138 (decoder) and 74x163 (counter).")),

    section("Basic gates", "Everything in this course is built from these 7 gates. Learn their rules and truth tables by heart."),

    slide("Seven gates",
        figure("img/lecture/ch1-gates.svg"),
        cards(("NOT", "output = the **opposite** of the input: A'"),
              ("AND", "1 only if **all** inputs are 1"),
              ("OR", "1 if **at least one** input is 1"),
              ("NAND", "AND, then inverted (add a bubble)"),
              ("NOR", "OR, then inverted"),
              ("XOR", "1 when the inputs are **different** (odd number of 1s)"),
              ("XNOR", "1 when the inputs are **equal**")),
        tutor("NAND and NOR are just AND and OR with a **bubble** on the output. So really you only need to learn 4: NOT, AND, OR, XOR.")),

    slide("Truth tables of all the gates",
        md(GATE_TABLE),
        tutor("Memory trick: **AND** has a single 1 (at 1,1). **OR** has a single 0 (at 0,0). NAND and NOR are their exact opposites. XOR = \"A or B, but not both\"."),
        trap("Don't mix up **NOR** (1 only at 0,0) with **XNOR** (1 at 0,0 **and** 1,1).")),

    slide("Check · gates",
        quiz("Which gate outputs **0** only for the inputs A = 1, B = 1?",
             ["AND", "NOR", "NAND", "XNOR"], 2,
             "NAND = the opposite of AND. AND is 1 only at (1,1), so NAND is **0** only at (1,1).")),

    section("Reading a circuit", "From a gate drawing to a truth table: go gate by gate from the inputs to the output."),

    slide("Example: F = AB + C'",
        circuit(["A", "B", "C"], EX, ["F"], {"A": 1, "B": 0, "C": 1}, "X = AB, Y = C', F = X + Y",
                notes={f"{a}{b}{c}": f"X = {a}·{b} = {w['X']}, Y = {c}' = {w['Y']}, F = {w['X']} + {w['Y']} = **{w['F']}**." for a, b, c, w in ROWS}),
        md("Tap A, B, C. Each gate lights up following the signal, exactly the way you'd work it out on paper.")),

    slide("Its truth table",
        md(EX_TABLE),
        md("3 inputs → **2³ = 8 rows**. Every gate output gets a name (X, Y) and its own column."),
        tutor("On the exam: write the **in-between columns** (X, Y). You make fewer mistakes, and if the end is wrong you still get partial credit.")),

    slide("Method: the output for given inputs",
        flow("Write the input values next to their names",
             "Find the gates whose inputs are all known (first level) and evaluate them with their truth tables",
             "Write the result on the wire (name it X, Y, …) and move to the next level",
             "Repeat until you reach the output F",
             "**Check**: did you invert for NAND/NOR/XNOR? AND = 1 only if all 1, OR = 0 only if all 0"),
        steps("X = A NAND B = 1 NAND 1\nF = X XOR C = 0 XOR 1",
              [(1, [["A", 1], ["B", 1]], f"X = {TW['X']}", "First level: NAND(1, 1). The AND is 1, inverted → **0**."),
               (2, [["X", TW["X"]], ["C", 1]], f"F = {TW['F']}", "XOR(0, 1): the inputs differ → **1**.")],
              "F = (A NAND B) XOR C, with A = B = C = 1")),

    slide("Method: truth table from an expression",
        flow("Count the variables n. The table has **2ⁿ rows**",
             "Write the rows in binary order: 000, 001, 010, …, 111 (so none is missed or repeated)",
             "Make one column per part of the expression (C', AB, …)",
             "Fill it **column by column**, not row by row: faster and fewer mistakes",
             "The last column is F. **Check**: there are 2ⁿ rows, and work out one row straight from the expression")),

    slide("Check · truth table",
        quiz("F = A'B + C. **How many rows** of its truth table have F = 1?",
             ["3", "4", "5", "6"], 2,
             "C = 1 → 4 rows (001, 011, 101, 111). Plus A'B = 1 while C = 0 → row 010. Total **5**.")),

    slide("The big picture of the course",
        md("""
        | Part | Chapter |
        |---|---|
        | Number systems | 2 |
        | Switching algebra, K-maps | 4 |
        | VHDL (HDL) | 5 |
        | Decoders, MUXes, PLDs | 6 |
        | Flip-flops, state machines | 7 |
        | Counters, shift registers | 8 |
        """),
        tutor("An **HDL** (VHDL, Verilog) describes hardware as text. **Programmable devices** (PLA, PAL, FPGA) let you \"program\" the logic after the chip is made. Both come back later.")),
]
