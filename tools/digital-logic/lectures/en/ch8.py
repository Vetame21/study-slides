"""Ch 8 · Sequential logic design practices (counters and shift registers), as a tutor-style lecture deck (English twin of lectures/ch8.py).
Built by make_lecture.py. Every counter cycle is simulated with logic.counter163 (synchronous clear/load), the 8-bit cascades
and the shift-register / ring / Johnson sequences are run here, so every sequence on a slide is the real one."""
from blocks import *  # noqa: F401,F403
from logic import counter163
from hw8 import cycle, bit, mod_quiz

CHAPTER = 8
TITLE = "Counters and shift registers"
SUB = "74x163 modulo-N (CLR_L, LD_L, RCO), cascading, 74x194, ring and Johnson"


def nand_on(q, bits): return 0 if all(bit(q, k) for k in bits) else 1   # active-low pin from a NAND of Q bits


def b4(q): return f"{q:04b}"


# ---------- 3-bit synchronous counter with J-K flip-flops (Q1 = LSB) ----------
def jk(q, j, k): return q if (j, k) == (0, 0) else 0 if (j, k) == (0, 1) else 1 if (j, k) == (1, 0) else 1 - q


s, SEQ3 = 0, [0]
for _ in range(8):
    q1, q2, q3 = s & 1, s >> 1 & 1, s >> 2 & 1
    s = jk(q1, 1, 1) | jk(q2, q1, q1) << 1 | jk(q3, q1 & q2, q1 & q2) << 2
    SEQ3.append(s)
assert SEQ3 == [0, 1, 2, 3, 4, 5, 6, 7, 0]

# ---------- 74x163 modulo-N ----------
CLR11 = lambda q: {"CLR_L": nand_on(q, [3, 1]), "LD_L": 1, "ENP": 1, "ENT": 1, "D": 0}       # CLR_L = (QD·QB)'
CLR13 = lambda q: {"CLR_L": nand_on(q, [3, 2]), "LD_L": 1, "ENP": 1, "ENT": 1, "D": 0}       # CLR_L = (QD·QC)'
LD6 = lambda q: {"CLR_L": 1, "LD_L": nand_on(q, [2, 0]), "ENP": 1, "ENT": 1, "D": 0}         # LD_L = (QC·QA)'
CLR12 = lambda q: {"CLR_L": nand_on(q, [3, 1, 0]), "LD_L": 1, "ENP": 1, "ENT": 1, "D": 0}    # CLR_L = (QD·QB·QA)'
RCO11 = lambda q: {"CLR_L": 1, "LD_L": 0 if q == 15 else 1, "ENP": 1, "ENT": 1, "D": 5}      # LD_L = RCO', preset 0101
RCO7 = lambda q: {"CLR_L": 1, "LD_L": 0 if q == 15 else 1, "ENP": 1, "ENT": 1, "D": 9}
WRONG11 = lambda q: {"CLR_L": nand_on(q, [3, 1, 0]), "LD_L": 1, "ENP": 1, "ENT": 1, "D": 0}  # decodes 11 = 1011: the classic mistake
assert cycle(CLR11, 0) == list(range(11)) and cycle(CLR13, 0) == list(range(13))
assert cycle(LD6, 0) == list(range(6)) and cycle(CLR12, 0) == list(range(12))
assert cycle(RCO11, 5) == list(range(5, 16)) and cycle(RCO7, 9) == list(range(9, 16))
assert cycle(WRONG11, 0) == list(range(12))

RUN11 = counter163(CLR11, 0, 13)
WAVE11 = wave([f"t{k}" for k in range(len(RUN11))],
              [("QD", [bit(q, 3) for q in RUN11]), ("QC", [bit(q, 2) for q in RUN11]), ("QB", [bit(q, 1) for q in RUN11]),
               ("QA", [bit(q, 0) for q in RUN11]), ("CLR_L", [CLR11(q)["CLR_L"] for q in RUN11]), ("value", RUN11)],
              ["Start at **0000**. CLR_L = (QD·QB)' = 1 → the counter **counts**."] + [""] * 9 +
              ["At **10 = 1010**: QD = QB = 1 → **CLR_L = 0**. The clear is **synchronous**: state 10 still lasts one full period.",
               "Next clock edge: CLR_L = 0 → the counter becomes **0000**, not 11.",
               "Round again. 0 to 10 = **11 states** = modulo 11. ✓"], "modulo 11, CLR_L = (QD·QB)'")
assert RUN11[10] == 10 and RUN11[11] == 0

# example from the function table
assert counter163(lambda q: {"CLR_L": 1, "LD_L": 0, "ENP": 1, "ENT": 1, "D": 9}, 6, 1) == [6, 9]
assert counter163(lambda q: {"CLR_L": 1, "LD_L": 1, "ENP": 1, "ENT": 0, "D": 9}, 6, 1) == [6, 6]


# ---------- two cascaded 74x163 (8 bits, shared CLR_L) ----------
def cycle8(clear_bits):
    q, seen = 0, [0]
    for _ in range(300):
        q = 0 if all(q >> k & 1 for k in clear_bits) else (q + 1) % 256
        if q == 0: return seen
        seen.append(q)


assert cycle8([5, 4, 3, 1, 0]) == list(range(60))         # mod 60: 59 = 0011 1011
assert cycle8([5, 2, 1, 0]) == list(range(40))            # mod 40: 39 = 0010 0111
assert 59 == 0b00111011 and 39 == 0b00100111


# ---------- 74x194 ----------
def sh194(state, s1, s0, rin=0, lin=0, load="0000"):
    """state as 'QAQBQCQD'."""
    return {(0, 0): state, (0, 1): str(rin) + state[:3], (1, 0): state[1:] + str(lin), (1, 1): load}[(s1, s0)]


assert sh194("1011", 0, 1, rin=0) == "0101" and sh194("1011", 1, 0, lin=1) == "0111"

RING, st = ["1000"], "1000"
for _ in range(4): st = sh194(st, 0, 1, rin=st[3]); RING.append(st)
assert RING == ["1000", "0100", "0010", "0001", "1000"]
JOHN, st = ["0000"], "0000"
for _ in range(8): st = sh194(st, 0, 1, rin=1 - int(st[3])); JOHN.append(st)
assert JOHN == ["0000", "1000", "1100", "1110", "1111", "0111", "0011", "0001", "0000"]
DECODE = ["QA'·QD'", "QA·QB'", "QB·QC'", "QC·QD'", "QA·QD", "QA'·QB", "QB'·QC", "QC'·QD"]
def matches(term, state):
    v = dict(zip(["QA", "QB", "QC", "QD"], map(int, state)))
    return all(v[l[:2]] == (0 if l.endswith("'") else 1) for l in term.split("·"))


for st, term in zip(JOHN[:8], DECODE):
    assert [o for o in JOHN[:8] if matches(term, o)] == [st], term                              # one 2-input gate per state


# self-correcting ring (slide 54): Q3 Q2 Q1 Q0, shift toward Q3, new Q0 = NOR(Q2, Q1, Q0)
def sc(state):
    q3, q2, q1, q0 = map(int, state)
    return f"{q2}{q1}{q0}{int(not (q2 or q1 or q0))}"


for a, b in {"0000": "0001", "1001": "0010", "1100": "1000", "1010": "0100", "0110": "1100", "1110": "1100", "0101": "1010",
             "1101": "1010", "0011": "0110", "1011": "0110", "0111": "1110", "1111": "1110", "0001": "0010", "1000": "0001"}.items():
    assert sc(a) == b, (a, sc(a), b)
NORMAL = {"0001", "0010", "0100", "1000"}
for start in (f"{k:04b}" for k in range(16)):
    st = start
    for _ in range(3): st = sc(st) if st not in NORMAL else st
    assert st in NORMAL, start                                                                  # within n-1 = 3 ticks

T194 = "| tick | QA QB QC QD |\n|---|---|\n"
RING_T = T194 + "\n".join(f"| {k} | {' '.join(st)} |" for k, st in enumerate(RING))
JOHN_T = "| tick | QA QB QC QD | decode |\n|---|---|---|\n" + "\n".join(f"| {k} | {' '.join(st)} | {DECODE[k]} |" for k, st in enumerate(JOHN[:8]))

SLIDES = [
    section("Counters and shift registers", "Ch 8. Instead of drawing flip-flops one by one, use ready-made MSI chips."),

    slide("Goals for this chapter",
        goals("Know **registers**, multibit latches and flip-flop VHDL",
              "Tell **ripple from synchronous** counters, and what **modulus** means",
              "Read the **74x163** function table (CLR_L, LD_L, ENP, ENT, RCO)",
              "Build a **modulo-N** counter with CLR_L, LD_L, or RCO + preset",
              "**Cascade** two 74x163 for a modulus above 16",
              "Use the **74x194**, ring counters and Johnson counters")),

    section("Registers and latches", "The vocabulary at the start of the chapter."),

    slide("Registers, latches and their VHDL",
        cards(("Register", "two or more D flip-flops with a common clock. Stores one word. 74x175 (4 bits), 74x174 (6), 74x374 (8, tri-state), 74x377 (8, clock enable)"),
              ("Multibit latch", "several D latches with a common enable C (74x373). C active: outputs follow the inputs. C off: hold"),
              ("Sequential PLDs", "the GAL16V8 / 22V10 have flip-flops after the AND-OR array. \"Registered\" mode → one chip can be a state machine")),
        code("""
        -- D latch (level sensitive)
        process(C, D, Q)
        begin
          if (C='1') then Q <= D; end if;
        end process;

        -- D flip-flop (rising edge)
        process(CLK)
        begin
          if (CLK'event and CLK='1') then Q <= D; end if;
        end process;
        """, label="VHDL you should recognise"),
        tutor("`CLK'event` is true just as CLK **has changed**. Together with `CLK='1'` it means a **rising edge**. The HW and exam focus on the **74x163 and 74x194**, so those parts matter most.")),

    section("Counters", "The state diagram is a single cycle. Modulus = its number of states."),

    slide("Ripple vs synchronous",
        cards(("Counter", "a sequential circuit whose state diagram is **one cycle**. **Modulus** = the number of states. m states → a **modulo-m** (divide-by-m) counter"),
              ("Ripple (asynchronous)", "each flip-flop is clocked by the previous one's output. Simple, but the outputs don't change together (delays add up) and glitches appear"),
              ("Synchronous", "every flip-flop uses **the same CLK**, so all outputs change together. All MSI counters (74x163) are synchronous")),
        md("""
        **A 3-bit synchronous counter with J-K** (Q1 = LSB): J1 = K1 = 1, J2 = K2 = Q1, J3 = K3 = Q1·Q2, carry Z = Q1·Q2·Q3.
        The sequence: """ + " → ".join(map(str, SEQ3)) + """.

        The general rule: **bit i toggles when all lower bits are 1**. That's what ENP/ENT and RCO of the 74x163 use when chips are cascaded.
        """),
        tutor("A free-running 4-bit counter: QA, QB, QC, QD run at f/2, f/4, f/8, f/16. So it can **divide a frequency**.")),

    slide("74x163: a synchronous 4-bit counter",
        md("""
        Inputs **CLK, CLR_L, LD_L, ENP, ENT**, data **A, B, C, D** (D = MSB). Outputs **QA, QB, QC, QD** (QD = MSB) and **RCO**.

        | CLR_L | LD_L | ENT | ENP | next QD QC QB QA | function |
        |---|---|---|---|---|---|
        | 0 | x | x | x | 0000 | **clear** (synchronous!) |
        | 1 | 0 | x | x | D C B A | **load** (synchronous) |
        | 1 | 1 | 0 | x | unchanged | hold |
        | 1 | 1 | x | 0 | unchanged | hold |
        | 1 | 1 | 1 | 1 | +1 (15 → 0) | **count** |
        """),
        cards(("Everything on the rising edge", "clear and load are **synchronous** too: nothing happens until the next clock edge. (The 74x161 clears asynchronously, the 163 doesn't)"),
              ("Priority", "CLR_L beats LD_L, LD_L beats counting"),
              ("RCO", "= ENT·QA·QB·QC·QD → 1 in state **15** when ENT = 1. A combinational output"),
              ("Normal mode", "CLR_L = LD_L = ENP = ENT = 1 (to +5 V)"))),

    slide("A function-table example and the VHDL",
        md("""
        State 0110, CLR_L = 1, **LD_L = 0**, ENT = ENP = 1, DCBA = 1001 → at the next edge the counter **loads 1001 (9)**, not 0111.
        With LD_L = 1 and **ENT = 0** → it **holds** 0110.
        """),
        code("""
        PROCESS(CLK, ENT, IQ)
        BEGIN
          IF (CLK'EVENT AND CLK='1') THEN
            IF CLR_L='0' THEN IQ <= (OTHERS =>'0');
            ELSIF LD_L='0' THEN IQ <= D;
            ELSIF (ENT AND ENP)='1' THEN IQ <= IQ+1;
            END IF;
          END IF;
          IF (IQ=15) AND (ENT='1') THEN RCO <='1'; ELSE RCO <='0'; END IF;
          Q <= IQ;
        END PROCESS;
        """, label="74x163 (slide 36)"),
        tutor("CLR_L and LD_L are tested **inside** the clock-edge branch, that's why they're synchronous. The IF/ELSIF order = the priority in the function table. And pin **D / QD = MSB**: \"QD QC QB QA = 1000\" is 8.")),

    slide("Check · 74x163",
        quiz("A 74x163 in state 0110, CLR_L = 1, LD_L = 1, **ENT = 0**, ENP = 1. The next clock edge gives?", ["0110 (hold)", "0111", "0000", "load DCBA"], 0,
             "CLR_L and LD_L are inactive, and ENT = 0 → no counting. **Holds 0110**. To count, ENP **and** ENT must be 1.")),

    section("Modulo-N counters", "Cut the 16-cycle short: in the last state, CLR_L or LD_L sends it back to the start."),

    slide("Method A: CLR_L (count 0 … N−1)",
        flow("The last state = **N−1**. Write it in binary (QD QC QB QA)",
             "A gate making **CLR_L = 0 while the counter is in N−1**: a NAND of the Q's that are 1 in N−1 (just enough to be unique among 0..N−1)",
             "At the next edge: N−1 → 0. Cycle 0 … N−1 = **N states**",
             "LD_L = ENP = ENT = 1, A–D don't matter"),
        md("**Slide example**: modulo 11 → last state 10 = **1010** → **CLR_L = (QD·QB)'**. Modulo 13 → 12 = 1100 → CLR_L = (QD·QC)'."),
        figure("img/lecture/ch8-mod11-clr.svg"),
        WAVE11),

    slide("Method B: LD_L (load a start value)",
        flow("Pick a start value S (usually 0 → A = B = C = D = 0) and the last one L = S + N − 1",
             "Connect A–D to S in binary (1 = +5 V, 0 = GND)",
             "Gate: **LD_L = 0 while in state L** (a NAND / inverter of the Q's that are 1 in L)",
             "At the next edge: L → S. Cycle S … L = N states. CLR_L = ENP = ENT = 1"),
        tutor("**Why not decode all 4 bits?** Only states that **actually occur** matter. In the sequence 0..8, QD = 1 only in 8, so **LD_L = QD'** is enough (that's HW 8!). But check: no earlier state of the cycle may match the pattern.")),

    slide("The most common mistake: decoding N",
        trap("""
        The 74x163's clear/load is **synchronous**: the counter sits in the decoded state for **one full period** before it jumps. Decode **N**, and the counter visits N too → the modulus becomes **N+1**.

        Example: modulo 11 but decoding 11 = 1011 (CLR_L = (QD·QB·QA)') → cycle 0..11 = **12 states**. Wrong.

        (Decoding N is right only for an **asynchronous** clear like the 74x161, where the state just flashes for a few ns.)
        """),
        md("**Check the modulus**: write the sequence: start, +1, +1, … up to the decoded state, then the jump. Count every state in the cycle (the first and last included).")),

    slide("Method C: RCO + preset (no decoding gate)",
        flow("Modulus N → preset **S = 16 − N**. Cycle S, S+1, …, 15 (N states)",
             "Connect A–D to S in binary",
             "**RCO → inverter → LD_L** (RCO is active-high, LD_L active-low)",
             "CLR_L = ENP = ENT = 1 (ENT must be 1, or RCO never goes high)"),
        md("**Slide example**: modulo 11 → S = 16 − 11 = **5 = 0101** (A = 1, B = 0, C = 1, D = 0). Cycle " + ", ".join(map(str, cycle(RCO11, 5))) + " = **11 states**."),
        figure("img/lecture/ch8-mod11-rco.svg"),
        trap("Don't mix the two views: with RCO the cycle **ends at 15** and starts at **16 − N**. With a decoding gate on 0..N−1, it starts at 0 and ends at **N − 1**.")),

    slide("Method: modulo-N with a 74x163",
        cards(("LD_L (start S)", "L = S + N − 1 → NAND of the Q's that are 1 in L (unique in S..L) → LD_L. A–D = S. CLR_L = ENP = ENT = 1. Example N = 6: L = 5 = 0101 → **LD_L = (QC·QA)'**"),
              ("CLR_L (start 0)", "L = N − 1 → NAND of the Q's that are 1 in L (check no smaller state matches) → CLR_L. LD_L = ENP = ENT = 1. Example N = 12: L = 11 = 1011 → **CLR_L = (QD·QB·QA)'** (1111 never happens)"),
              ("RCO + preset", "S = 16 − N on A–D, RCO → inverter → LD_L. Example N = 7: S = 9 = 1001 → 9..15 = 7 states"),
              ("Analysing a circuit", "read the constant pins, write the gate feeding LD_L/CLR_L, run from the start state: gate 0 → load/clear, 1 → +1. Repeat until a state repeats. Number of states = modulus")),
        tutor("Always write the full sequence next to your drawing and count its states. That's what proves your answer.")),

    slide("Check · modulo-N",
        mod_quiz("A **modulo-10** counter (0..9) using LD_L with A–D = 0000. LD_L = …", 10,
                 [("NAND(QD, QA)", [3, 0]), ("NAND(QD, QB)", [3, 1]), ("QD'", [3]), ("NAND(QD, QC)", [3, 2])],
                 "The last state 9 = **1001** → QD = QA = 1. In 0..9 only 9 has QD = QA = 1 → **LD_L = (QD·QA)'**. NAND(QD, QB) decodes 10 → modulo 11. QD' decodes 8 → modulo 9.")),

    section("Cascading", "Counting past 16: chain several 74x163."),

    slide("Two 74x163 = an 8-bit counter",
        md("""
        The high nibble may only advance while the low nibble is at **15** = while the **low chip's RCO = 1**.

        | Connection | Low chip | High chip |
        |---|---|---|
        | CLK | CLOCK | CLOCK (the same) |
        | CLR_L, LD_L | tied together | tied together |
        | ENP, ENT | CNTEN (or 1) | **RCO of the low chip** |
        | Data / outputs | D0..D3, Q0..Q3 | D4..D7, Q4..Q7 |

        The result is a **synchronous mod-256** counter. The high chip's RCO (RCO8) is the carry out of the whole counter.
        """),
        figure("img/lecture/ch8-cascade.svg"),
        trap("The high chip's ENT wired to the low chip's **Q** outputs instead of **RCO**: wrong. Likewise ENT/ENP left unconnected.")),

    slide("A modulus other than 2ᵏ",
        md("""
        Treat Q7..Q0 as one big binary number and use the same methods:

        - **A shared CLR_L/LD_L** from a NAND of the Q's that are 1 in N − 1. Mod 60: 59 = **0011 1011** → NAND(Q5, Q4, Q3, Q1, Q0). Mod 40: 39 = 0010 0111 → NAND(Q5, Q2, Q1, Q0).
        - **Preset with RCO8**: S = 256 − N on A–D of both chips, LD_L = RCO8'.
        - **Decimal (BCD)**: two mod-10 counters. The low chip is cleared at 9; the high chip advances only while the low one is at 9 (ENP = ENT = QD·QA of the low chip).
        """),
        trap("If the low chip is limited below 16 (mod 10, mod 6), its RCO **never** becomes 1. Make the next stage's enable yourself (e.g. QD·QA = 1001 for decimal).")),

    slide("Method: cascading two 74x163",
        flow("Bits needed k = ⌈log₂ N⌉. k ≤ 8 → two chips are enough",
             "CLOCK to both CLKs; CLR_L and LD_L of both chips tied together",
             "Low chip ENP = ENT = 1; high chip **ENP = ENT = RCO of the low chip**",
             "Name the bits Q0..Q3 (low) and Q4..Q7 (high)",
             "**Clear/load**: L = N − 1 in 8 bits → NAND of the Q's that are 1 in L (check uniqueness) → the shared CLR_L",
             "**Preset**: S = 256 − N (high nibble to the high chip, low to the low chip), LD_L = RCO8'",
             "**Check**: write the states around the carry (…, 0x0F, 0x10) and around the wrap-around")),

    section("Shift registers", "A chain of D flip-flops: data moves one place per clock."),

    slide("Shift registers and the 74x194",
        md("""
        **SISO** (serial in, serial out): an n-clock delay. **SIPO** (serial in, parallel out): serial-to-parallel conversion.

        The **74x194** is a universal 4-bit shift register. Inputs CLK, CLR (**asynchronous**), **S1 S0** (mode), **RIN**, **LIN**, data A B C D; outputs QA QB QC QD.

        | function | S1 | S0 | QA∗ | QB∗ | QC∗ | QD∗ |
        |---|---|---|---|---|---|---|
        | hold | 0 | 0 | QA | QB | QC | QD |
        | shift right | 0 | 1 | **RIN** | QA | QB | QC |
        | shift left | 1 | 0 | QB | QC | QD | **LIN** |
        | load | 1 | 1 | A | B | C | D |
        """),
        md("Example: QA QB QC QD = 1011. Shift right with RIN = 0 → **0101**. Shift left with LIN = 1 → **0111**. Write states as **QA QB QC QD** left to right, as the register is drawn."),
        tutor("\"Right\" = QA → QB → QC → QD (RIN enters at QA, the old QD is lost). \"Left\" is the opposite (LIN enters at QD).")),

    slide("Ring counters",
        md("Shift right and feed the last output back to the serial input: **RIN = QD**. Load 1000 first (S1S0 = 11), then S1S0 = 01. A single 1 circulates (one-hot):\n\n" + RING_T),
        cards(("Pro", "every state is decoded by **one flip-flop output**, no gates"),
              ("Con", "n flip-flops for only n states, and **not robust**: if noise causes an abnormal state (0000, 1100), it cycles there forever"),
              ("Self-correcting", "serial input = **NOR of every output except the one shifted out**. A 1 enters only when the other n−1 bits are 0. Any abnormal state joins the normal cycle within **n−1 clocks**"))),

    slide("Johnson counters",
        md("Feed back the **complement** of the last output: **RIN = QD'**. From 0000 the register fills with 1s, then with 0s. **8 states from 4 flip-flops**:\n\n" + JOHN_T),
        tutor("Every state is decoded by **one 2-input gate** on two neighbouring bits (last column), whatever n is. Remember: **Ring**: n flip-flops → n states, feedback Q. **Johnson**: n flip-flops → 2n states, feedback Q'.")),

    slide("Method: 74x194, ring, Johnson",
        flow("Write the state as QA QB QC QD (left to right)",
             "For every clock read S1 S0: 00 hold; 01 shift right (new QA = RIN); 10 shift left (new QD = LIN); 11 load ABCD",
             "CLR clears **immediately** (asynchronous), without waiting for the clock",
             "**Ring**: S1S0 = 01, RIN = QD, load 1000 first → 1000, 0100, 0010, 0001",
             "**Johnson**: S1S0 = 01, RIN = QD' (inverter). 0000, 1000, 1100, 1110, 1111, 0111, 0011, 0001",
             "**Check**: the sequence must repeat after n (ring) or 2n (Johnson) clocks")),

    slide("Check · Johnson",
        quiz("A 4-bit Johnson counter (RIN = QD') is in state **1110**. The next state?", ["1111", "0111", "1100", "0001"], 0,
             "Shift right, new QA = QD' = 0' = **1** → 1 + 111 = **1111**. Only from 1111 do the 0s start filling in: 0111.")),

    slide("Checklist before answering",
        flow("Which pins are tied to 1 (CLR_L, ENP, ENT, and LD_L or not)? Unused data inputs: any constant",
             "Does the feedback go to **LD_L** or **CLR_L**? Both are active-low and synchronous",
             "The last state of the cycle = the state that triggers the gate (**N−1** when starting at 0)",
             "Gate polarity: an active-low pin needs the gate output to be **0** in the trigger state (NAND or inverter)",
             "Write the whole sequence and count its states"),
        trap("Decoding N instead of N−1; forgetting the inverter between RCO (active-high) and LD_L (active-low); ENT/ENP left unconnected; mixing up the order D…A; the high chip's ENT on a Q instead of RCO.")),
]
