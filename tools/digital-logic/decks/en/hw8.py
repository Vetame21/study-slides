"""PR 8 (Nov 20) · Modulo-N counter with the 74x163, as a tutor-style deck (English twin of decks/hw8.py). Built by make_learn.py.
Every wiring on a slide is run through a 74x163 model (logic.counter163: synchronous clear and load) and must
count the claimed sequence; the timing diagram's values come from that run."""
from blocks import *  # noqa: F401,F403
from logic import counter163

CHAPTER = 8
TITLE = "Modulo-N counters (74x163)"
SUB = "HW Nov 20: a modulo-9 counter using LD_L, plus the gates it needs"


def cycle(pins, start):
    """The states the counter repeats, starting from start."""
    seen = counter163(pins, start, 40)
    loop = seen[20:]
    loop = loop[:loop.index(loop[0], 1)]
    k = loop.index(start) if start in loop else 0
    return loop[k:] + loop[:k]


def bit(q, k): return q >> k & 1


MAIN = lambda q: {"CLR_L": 1, "LD_L": 1 - bit(q, 3), "ENP": 1, "ENT": 1, "D": 0}        # LD_L = QD'
RCO = lambda q: {"CLR_L": 1, "LD_L": 0 if q == 15 else 1, "ENP": 1, "ENT": 1, "D": 7}    # LD_L = RCO', preset 0111
WRONG = lambda q: {"CLR_L": 1, "LD_L": 0 if q == 9 else 1, "ENP": 1, "ENT": 1, "D": 0}   # decoding 9: the common mistake
assert cycle(MAIN, 0) == list(range(9))
assert cycle(RCO, 7) == list(range(7, 16))
assert cycle(WRONG, 0) == list(range(10))

RUN = counter163(MAIN, 0, 10)
WAVE = wave([f"t{k}" for k in range(len(RUN))],
            [("QD", [bit(q, 3) for q in RUN]), ("QC", [bit(q, 2) for q in RUN]), ("QB", [bit(q, 1) for q in RUN]),
             ("QA", [bit(q, 0) for q in RUN]), ("LD_L", [MAIN(q)["LD_L"] for q in RUN]), ("value", RUN)],
            ["Start at **0000**. LD_L = QD' = 1 → the counter **counts**.", "", "", "", "", "", "", "",
             "At **8 = 1000**: QD becomes 1, so **LD_L = 0**. But the load is **synchronous**: nothing happens yet, state 8 lasts one full period.",
             "On the next rising clock edge: since LD_L = 0, the counter **loads 0000** (instead of going on to 9).",
             "Around again: 0 → 1 → … → 8 → 0. A total of **9 states** = modulo 9. ✓"], "LD_L = QD'")


def mod_quiz(q, n, options, why):
    """Options: (label, set of state bits that must all be 1 to load). Exactly one gives a mod-n counter counting 0..n-1."""
    def works(bits):
        pins = lambda s: {"CLR_L": 1, "LD_L": 0 if all(bit(s, k) for k in bits) else 1, "ENP": 1, "ENT": 1, "D": 0}
        return cycle(pins, 0) == list(range(n))
    good = [k for k, (_, bits) in enumerate(options) if works(bits)]
    assert len(good) == 1, (q, good)
    return quiz(q, [lab for lab, _ in options], good[0], why)


SLIDES = [
    section("Modulo-N counters", "HW Nov 20. A 4-bit counter normally counts 0–15. We **cut** its cycle down to just 9 states."),

    slide("The homework",
        figure("img/hw/hw8-74x163.png"),
        md("Design a **modulo-9 counter** using a **74x163** with the **LD_L** input. Draw the connections and the gates needed in the diagram."),
        tutor("Modulo-9 = **9 states**, then it repeats. The lecturer's answer: 7, 8, …, 15, then back to 7. 0, 1, …, 8 works too.")),

    slide("Goals for this homework",
        goals("Know the **74x163**'s pins and what they do",
              "Understand **synchronous** vs **asynchronous** (why you decode 8, not 9)",
              "Design a modulo-N counter using **LD_L**",
              "Draw the connections and check them with the **count sequence**")),

    section("Meet the 74x163", "A 4-bit binary counter that can be cleared, loaded, and enabled."),

    slide("Its pins",
        md("""
        | Pin | What it does |
        |---|---|
        | CLK | the clock, every action happens on the **rising edge** |
        | CLR_L | clear (active-low) → becomes 0000. **Synchronous** on the 74x163 |
        | LD_L | load (active-low) → counter = D C B A. **Synchronous** |
        | ENP, ENT | enables, both must be 1 for it to count |
        | A B C D | the value to load (D = MSB) |
        | QA QB QC QD | the counter's outputs (**QD = MSB**) |
        | RCO | ripple carry out, 1 when the counter = 15 (and ENT = 1) |
        """),
        md("Priority at each clock: **CLR_L = 0** → 0000; otherwise **LD_L = 0** → load DCBA; otherwise **ENP = ENT = 1** → +1; otherwise, hold."),
        trap("**Active-low** (the _L suffix): active when **0**. So CLR_L = 1 means **not** cleared.")),

    slide("Synchronous vs asynchronous",
        cards(("Synchronous (74x163)", "LD_L = 0 **waits for the next clock** before loading. The decoded state stays visible for one period"),
              ("Asynchronous (e.g. CLR on the 74x161)", "becomes 0 **right away**, without waiting for the clock"),
              ("The consequence", "synchronous → decode the **last** state (N−1 = 8). Asynchronous → decode state **N** (9), which only flashes by")),
        tutor("This is the heart of the homework. Almost every wrong answer to this problem decodes 9, when the 74x163 is **synchronous**.")),

    section("Designing modulo-9", "The lecturer's answer first, then another way that is also correct."),

    slide("The lecturer's answer: RCO + preset 7",
        md(f"""
        Let the counter run up to **15**. RCO = 1 only at 15, so **LD_L = RCO'** (RCO through **one NOT gate**).
        At 15 the next clock loads **DCBA = 16 − 9 = 7 = 0111** (A = B = C = 1, D = 0).

        The sequence: **{" → ".join(map(str, cycle(RCO, 7)))} → 7** = {len(cycle(RCO, 7))} states. ✓

        | 74x163 pin | Connected to |
        |---|---|
        | CLK | CLOCK |
        | CLR_L, ENP, ENT | 1 (+5 V through resistor R) |
        | A, B, C | 1 (+5 V through R) |
        | D | 0 (GND) |
        | LD_L | **RCO through a NOT gate** |
        """),
        figure("homework/img/ps8-official.png", "The lecturer's official answer"),
        tutor("This is the answer in the lecturer's file. The other way on the next slides is also correct, but if in doubt, write this one.")),

    slide("Another way: start at 0 (decode 8)",
        flow("**The cycle**: 0 → 1 → … → 8 → 0. The start value is 0, so **A = B = C = D = 0** (to GND)",
             "**When to load?** While the counter is at **8 (1000)** → LD_L = 0, so the next clock loads 0000",
             "**The gate**: among 0–8, **only 8 has QD = 1**. So **LD_L = QD'** is enough → one inverter",
             "**The rest**: CLR_L = 1, ENP = ENT = 1, CLK to the clock, RCO unused"),
        md("""
        Fully decoding 1000 would be LD_L = (QD·QC'·QB'·QA')'. But since states 9–15 **never happen**, QD alone is enough to recognize 8.
        """)),

    slide("Connections for the other way",
        md("""
        | 74x163 pin | Connected to |
        |---|---|
        | CLK | CLOCK |
        | CLR_L | 1 (+5 V) |
        | ENP, ENT | 1 (+5 V) |
        | A, B, C, D | 0 (GND) |
        | LD_L | **QD through an inverter** (QD') |
        | QA–QD | the counter outputs |
        | RCO | unused |
        """),
        tutor("In the exam drawing: run a line from **QD** into an **inverter** (triangle + bubble), and its output to **LD_L**. Write 0 / 1 next to the constant pins.")),

    slide("Timing diagram",
        WAVE,
        tutor("Look at column t8: LD_L is already 0, but the output is still 1000. Only at t9 does it become 0000. That's what a **synchronous load** is.")),

    slide("The classic mistake: decoding 9",
        md(f"""
        If LD_L = 0 when the counter = **9 (1001)**: the counter goes through 0, 1, …, 8, **9**, and only then loads 0.
        The sequence is **{", ".join(map(str, cycle(WRONG, 0)))}** → **{len(cycle(WRONG, 0))} states** = modulo 10, **wrong**.
        """),
        trap("Decoding **N** (9) is for an **asynchronous** clear/load. The 74x163 is **synchronous**, so decode **N−1** (8).")),

    slide("Summary",
        cards(("74x163", "CLR_L and LD_L are **synchronous**, active-low; ENP = ENT = 1 to count"),
              ("Modulo-N (starting at 0)", "load 0000 at state **N−1**"),
              ("Modulo-9 (lecturer)", "LD_L = **RCO'**, DCBA = **0111**, CLR_L = ENP = ENT = 1 → 7…15"),
              ("Modulo-9 (other way)", "LD_L = **QD'**, DCBA = 0000 → 0…8"),
              ("Check", "write the sequence and count: it must be 9 states"))),

    section("Practice", "The modulus changes. Remember: the 74x163 is synchronous."),

    slide("Practice 1 · modulo-6",
        mod_quiz("A **modulo-6** counter (0–5) with a 74x163, loading 0000 through LD_L. **LD_L = ?**", 6,
                 [("(QC·QA)'", {2, 0}), ("(QC·QB)'", {2, 1}), ("QC'", {2}), ("(QB·QA)'", {1, 0})],
                 "The last state = **5 = 0101** → QC = 1, QA = 1. Among 0–5, only 5 has QC **and** QA both 1. (QC·QB) is 6, one too many. QC' alone loads at 4.")),

    slide("Practice 2 · modulo-12",
        mod_quiz("A **modulo-12** counter (0–11), loading 0000 through LD_L. **LD_L = ?**", 12,
                 [("(QD·QB·QA)'", {3, 1, 0}), ("(QD·QC)'", {3, 2}), ("(QD·QA)'", {3, 0}), ("QD'", {3})],
                 "The last state = **11 = 1011**. Among 0–11, only 11 has QD = QB = QA = 1. QD·QA already fires at 9, QD alone at 8.")),

    slide("Practice 3 · synchronous",
        quiz("Why do you decode **8**, not 9, for modulo-9 on the 74x163?",
             ["The load is synchronous: it only happens on the next clock, so 8 is still visible for one period", "Because 9 can't be written in 4 bits",
              "Because RCO is already 1 at 9", "Because it starts at 1"], 0,
             "LD_L = 0 at state 8 → the next clock loads 0. So 8 still counts, for a total of 0–8 = 9 states. Decoding 9 gives 10 states.")),

    slide("Practice 4 · preset",
        quiz("Using the **RCO** method for a **modulo-5** counter. The value to load (DCBA)?",
             ["1011 (11)", "0101 (5)", "0100 (4)", "1010 (10)"], 0,
             "16 − 5 = **11 = 1011**. The sequence 11 → 12 → 13 → 14 → 15 → 11 = 5 states.")),

    slide("Practice 5 · pins",
        quiz("The modulo-9 counter done **the other way** (LD_L = QD'), but **ENT** is accidentally tied to 0. What happens?",
             ["The counter stays at 0 forever", "It's still modulo-9", "It becomes modulo-16", "It loads over and over"], 0,
             "ENP **and** ENT must be 1 for it to count. ENT = 0 → no counting. LD_L = QD' = 1 at state 0, so no load either → **stuck at 0**.")),
]
assert cycle(lambda q: {"CLR_L": 1, "LD_L": 0 if q == 15 else 1, "ENP": 1, "ENT": 1, "D": 11}, 11) == [11, 12, 13, 14, 15]   # practice 4
assert counter163(lambda q: {"CLR_L": 1, "LD_L": 1 - bit(q, 3), "ENP": 1, "ENT": 0, "D": 0}, 0, 5) == [0] * 6           # practice 5
