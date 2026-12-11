"""PR 4 (Oct 9) · Structural VHDL of the full adder, as a tutor-style deck (English twin of decks/hw4.py). Built by make_learn.py.
No VHDL compiler here, so the program is checked another way: its port map lines are read back into a gate
network, simulated for all 8 inputs, and must add like a full adder (S = sum bit, COUT = carry)."""
import re
from blocks import *  # noqa: F401,F403
from logic import sim

CHAPTER = 4
TITLE = "Structural VHDL: full adder"
SUB = "HW Oct 9: write the entity and architecture from a circuit drawing"

PROGRAM = """library IEEE;
use IEEE.std_logic_1164.all;

entity full_adder is
  port ( X, Y, CIN : in  STD_LOGIC;
         S, COUT   : out STD_LOGIC );
end full_adder;

architecture full_adder_arch of full_adder is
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
end full_adder_arch;"""

# Read the program back: components (how many pins), signals, and every port map as a gate.
COMP = {m[1]: len(m[2].split(",")) + 1 for m in re.finditer(r"component (\w+)\s+port \(([^:]*):", PROGRAM)}
SIGNALS = re.search(r"signal ([\w, ]+) :", PROGRAM)[1].replace(" ", "").split(",")
GATES = []
for m in re.finditer(r"(U\d): (\w+)\s+port map \(([^)]*)\);", PROGRAM):
    pins = [p.strip() for p in m[3].split(",")]
    assert len(pins) == COMP[m[2]], f"{m[1]} has {len(pins)} pins, {m[2]} has {COMP[m[2]]}"
    GATES.append({"name": m[1], "type": re.match(r"[A-Z]+", m[2])[0], "ins": pins[:-1], "out": pins[-1], "comp": m[2]})
assert len(GATES) == 6 and set(SIGNALS) == {g["out"] for g in GATES} - {"S", "COUT"}, "every internal wire needs a signal"
TABLE = []
for m in range(8):
    x, y, c = m >> 2 & 1, m >> 1 & 1, m & 1
    w = sim(GATES, {"X": x, "Y": y, "CIN": c})
    assert (w["COUT"], w["S"]) == divmod(x + y + c, 2), f"not a full adder at {x}{y}{c}"
    TABLE.append((x, y, c, w))


def run_steps(x, y, c):
    """The six port map lines run for one input: one gate per step."""
    w = sim(GATES, {"X": x, "Y": y, "CIN": c})
    lines = [l.strip() for l in PROGRAM.split("\n") if "port map" in l]
    notes = {"U1": "The first gate: X XOR Y. Its result goes into the **signal** X_xor_Y.",
             "U2": "These three ANDs look for pairs of inputs that are **both 1**.",
             "U5": "S = (X ⊕ Y) ⊕ CIN: **1 when an odd number of inputs are 1**.",
             "U6": "COUT = 1 when **at least two** inputs are 1 (one of the ANDs is on)."}
    plan = []
    for k, g in enumerate(GATES, 1):
        ins = ", ".join(f"{p}={w[p]}" for p in g["ins"])
        plan.append((k, [[p, w[p]] for p in g["ins"]] + [[g["out"], w[g["out"]]]], f"{g['out']} = {w[g['out']]}",
                     notes.get(g["name"], "") + f" ({g['comp']} of {ins})"))
    plan.append((6, [["S", w["S"]], ["COUT", w["COUT"]]], f"S = {w['S']}, COUT = {w['COUT']}",
                 f"Check: {x} + {y} + {c} = {x + y + c} = **{w['COUT']}{w['S']}₂** → carry {w['COUT']}, sum {w['S']}. Correct."))
    return steps("\n".join(lines), plan, f"X={x}, Y={y}, CIN={c}")


SLIDES = [
    section("Structural VHDL: full adder", "HW Oct 9. Turn a **circuit drawing** into a **VHDL program**: every gate in the drawing becomes one `port map` line."),

    slide("The homework",
        figure("img/hw/hw4-full-adder.png"),
        md("""
        Write a **structural** VHDL program (entity and architecture) for the full adder circuit in the drawing.

        What's in the drawing (read left to right):

        | Gate | Type | Inputs | Output |
        |---|---|---|---|
        | U1 | XOR2 | X, Y | X_xor_Y |
        | U2 | AND2 | X, CIN | X_CIN |
        | U3 | AND2 | Y, CIN | Y_CIN |
        | U4 | AND2 | X, Y | X_Y |
        | U5 | XOR2 | X_xor_Y, CIN | **S** |
        | U6 | OR3 | X_CIN, Y_CIN, X_Y | **COUT** |
        """),
        tutor("The first step in a problem like this is **always** the same: make this table from the drawing first. After that, the program is just copied out of the table.")),

    slide("Goals for this homework",
        goals("Know the parts of a VHDL program: **entity, architecture, signal, component, port map**",
              "Read a circuit drawing into a **gate table**",
              "Write **port maps** with the pins in the right order",
              "Check the program with the full adder **truth table**")),

    section("The parts of a program", "Like a class in Java: there's an \"outside\" (the pins) and an \"inside\" (the circuit)."),

    slide("Five keywords",
        cards(("`entity`", "**the outside**: the circuit's name and its pins (inputs `in`, outputs `out`)"),
              ("`architecture`", "**the inside**: what the circuit looks like"),
              ("`signal`", "**internal wires**: wires that aren't inputs/outputs of the circuit"),
              ("`component`", "**a gate type** that's used (once per type, not per gate)"),
              ("`port map`", "**one gate** placed in the circuit: which wire connects to which pin")),
        tutor("A Java analogy: a `component` is like a **class**, and the line `U1: XOR2 port map (...)` is like **`new XOR2(...)`**. One class can be `new`-ed many times (XOR2 is used by U1 and U5).")),

    slide("The complete program",
        code(PROGRAM, label="full_adder.vhd"),
        md(f"""
        Counted from the table: **{len(COMP)} components** (XOR2, AND2, OR3), **{len(SIGNALS)} signals** ({", ".join(SIGNALS)}), **{len(GATES)} port maps** (U1–U6).
        """),
        tutor("The teacher's solution adds `library UNISIM; use UNISIM.VComponents.all;` (Xilinx's gate library). Apart from that it's exactly the same.")),

    slide("Which wires need a `signal`?",
        md("""
        Check every wire in the drawing:

        | Wire | From | To | Needs a `signal`? |
        |---|---|---|---|
        | X, Y, CIN | outside | gates | ✗ already in the `entity` (in) |
        | X_xor_Y | U1 | U5 | **✓** internal wire |
        | X_CIN, Y_CIN, X_Y | U2, U3, U4 | U6 | **✓** internal wires |
        | S, COUT | U5, U6 | outside | ✗ already in the `entity` (out) |
        """),
        trap("The two most common mistakes: **forgetting** a signal for an internal wire (compile error: unknown wire), or **declaring** S and COUT as signals again (they're already ports).")),

    section("Port map", "The order follows the pin order in the `component`: **inputs first, output last**."),

    slide("Pin order",
        md("""
        `component AND2 port (I0, I1: in …; O: out …)` → the order is **I0, I1, O**.

        So `U2: AND2 port map (X, CIN, X_CIN);` means I0 = X, I1 = CIN, **O = X_CIN**.
        """),
        code("""
        -- positional: follows the pin order
        U2: AND2 port map (X, CIN, X_CIN);

        -- named: any order, the pins are spelled out
        U2: AND2 port map (I0 => X, I1 => CIN, O => X_CIN);
        """, label="two ways to write a port map, same meaning"),
        trap("Put the output **first** (`port map (X_CIN, X, CIN)`) and the compiler won't complain, but the circuit is wrong: X_CIN becomes an input."),
        tutor("Unsure about the order? Use **named** (`=>`). Longer, but it can't get mixed up.")),

    slide("The program running: X=1, Y=0, CIN=1",
        run_steps(1, 0, 1),
        tutor("All gates in VHDL work **at the same time** (concurrently), so the line order doesn't matter. Here we run them in order to make it easy to follow, along the signal flow.")),

    slide("Try every input",
        circuit(["X", "Y", "CIN"], [(g["name"], g["type"], g["ins"], g["out"]) for g in GATES], ["S", "COUT"], {"X": 1, "Y": 1, "CIN": 0},
                "full adder U1–U6",
                notes={f"{x}{y}{c}": f"{x} + {y} + {c} = {x + y + c} → COUT S = **{w['COUT']}{w['S']}**." for x, y, c, w in TABLE}),
        md("Click X, Y, CIN. The gates light up one by one along the signal flow, then S and COUT come out.")),

    slide("Check with the truth table",
        md("| X Y CIN | X_xor_Y | X_CIN | Y_CIN | X_Y | **S** | **COUT** |\n|---|---|---|---|---|---|---|\n" +
           "\n".join(f"| {x} {y} {c} | {w['X_xor_Y']} | {w['X_CIN']} | {w['Y_CIN']} | {w['X_Y']} | **{w['S']}** | **{w['COUT']}** |" for x, y, c, w in TABLE)),
        cards(("S", "X ⊕ Y ⊕ CIN: 1 when the number of 1s is **odd**"),
              ("COUT", "X·CIN + Y·CIN + X·Y: 1 when **at least two** inputs are 1 (the majority function)"))),

    slide("Common mistakes",
        flow("Forgetting `signal X_xor_Y, X_CIN, Y_CIN, X_Y : STD_LOGIC;`",
             "Declaring S or COUT as a signal again",
             "Putting the output first in a port map",
             "Using OR2 for U6, when it has **3** inputs → it must be **OR3** (with a 3-input component)",
             "Giving U5 (X, Y, S), when its inputs are **(X_xor_Y, CIN, S)**",
             "Writing `component` three times for AND2 because 3 gates use it. **Once per type** is enough")),

    slide("Summary",
        cards(("Step 1", "drawing → gate table (type, inputs, output)"),
              ("Step 2", "`entity`: every outside pin, in / out"),
              ("Step 3", "`signal`: every internal wire; `component`: once per gate type"),
              ("Step 4", "one `port map` per gate, **inputs first, output last**"))),

    section("Practice", "Problems like the homework, with a different circuit."),

    slide("Practice 1 · signals",
        quiz("Half adder: **U1: XOR2 (A, B) → SUM**, **U2: AND2 (A, B) → CARRY**. SUM and CARRY are the circuit's outputs. How many `signal`s must be declared?",
             ["0", "1", "2", "4"], 0,
             "Every wire is an input (A, B) or an output (SUM, CARRY) of the circuit, so it's already in the `entity`. **No internal wires**, so no signals at all.")),

    slide("Practice 2 · spot the mistake",
        quiz("Which line is **wrong** for the gate \"U5 XOR2, inputs X_xor_Y and CIN, output S\"?",
             ["U5: XOR2 port map (X_xor_Y, CIN, S);", "U5: XOR2 port map (I0 => X_xor_Y, I1 => CIN, O => S);",
              "U5: XOR2 port map (S, X_xor_Y, CIN);", "U5: XOR2 port map (O => S, I0 => X_xor_Y, I1 => CIN);"], 2,
             "Positional must be **inputs first, output last**: (S, X_xor_Y, CIN) makes S into I0. The named ones (`=>`) may be in any order.")),

    slide("Practice 3 · components",
        quiz("A circuit uses **4 AND2 gates** and **2 OR2 gates**. How many `component` declarations are written?",
             ["2", "4", "6", "1"], 0,
             "A `component` is per gate **type**: AND2 once, OR2 once = **2**. The number of gates shows in the number of port map lines (6).")),

    slide("Practice 4 · read a port map",
        quiz("`U7: OR3 port map (P, Q, R, Z);` means…",
             ["Z = P + Q + R", "P = Q + R + Z", "Z = P · Q · R", "R = P + Q, Z is a second output"], 0,
             "OR3 has the pins (I0, I1, I2, O). The first three are inputs, the last is the output: **Z = P + Q + R**.")),

    slide("Practice 5 · compute",
        quiz("A full adder gets **X=1, Y=1, CIN=1**. What are S and COUT?",
             ["S=1, COUT=1", "S=0, COUT=1", "S=1, COUT=0", "S=0, COUT=0"], 0,
             "1 + 1 + 1 = 3 = **11₂** → S = 1, COUT = 1. From the gates: X_xor_Y = 0, S = 0 ⊕ 1 = 1; every AND is on, COUT = 1.")),
]
