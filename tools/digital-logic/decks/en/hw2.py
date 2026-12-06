"""PR 2 (Sep 11) · Switching algebra, as a tutor-style deck (English twin of decks/hw2.py). Built by make_learn.py.
Every line of every derivation is checked with a truth table (logic.check_chain): each must equal the first."""
from blocks import *  # noqa: F401,F403
from common_en import *  # noqa: F401,F403
from logic import check_chain, ones, same, minterm_text

CHAPTER = 2
TITLE = "Switching algebra"
SUB = "HW Sep 11: prove identities, simplify functions, write canonical sums"


def canon_steps(names, ms, title):
    """Σ(…) -> canonical sum, one minterm per step."""
    n = len(names)
    lines = [f"{m} = {format(m, f'0{n}b')} → {minterm_text(m, names)}" for m in ms]
    plan, terms = [], []
    for k, m in enumerate(ms, 1):
        terms.append(minterm_text(m, names))
        note = (f"Write {m} in **{n} bits** (variable order {', '.join(names)}). A **1** bit → the plain variable, a **0** bit → add **'**." if k == 1 else "")
        plan.append((k, [["minterm", m], ["bits", format(m, f"0{n}b")]], "F = " + " + ".join(terms), note))
    f = " + ".join(terms)
    assert ones(f, names) == set(ms)
    plan.append((len(ms), [], "F = " + f, "Join all the minterms with **+**. That's the canonical sum."))
    return steps("\n".join(lines), plan, title)


P1 = [("BC + D + D'(B'+C')(AD+B)", "", "The left side. The target is **B + D**. Start with the messiest part: **D'(…)(AD+B)**."),
      ("BC + D + (B'+C')(AD'D + BD')", "distributive", "Multiply D' into (AD + B)."),
      ("BC + D + (B'+C')BD'", "X·X' = 0", "**D'D = 0**, so AD'D disappears."),
      ("BC + D + BB'D' + BC'D'", "distributive", "Multiply (B' + C') by BD'."),
      ("BC + D + BC'D'", "X·X' = 0", "**BB' = 0**."),
      ("B(C + C'D') + D", "factor out B", "BC and BC'D' both have B."),
      ("B(C + D') + D", "X + X'Y = X + Y", "**C + C'D' = C + D'**. This theorem is the key to this homework, memorize it."),
      ("BC + BD' + D", "distributive", ""),
      ("BC + B + D", "X + X'Y = X + Y", "**D + D'B = D + B**. The same theorem again."),
      ("B + D", "X + XY = X (covering)", "**B + BC = B**. Equal to the right side. ∎")]

P2 = [("AB + A'C + (B'+C')D", "", "The left side. The target is **AB + A'C + D**."),
      ("AB + A'C + B'D + C'D", "distributive", ""),
      ("AB + A'C + BC + B'D + C'D", "consensus (add)", "AB and A'C → their consensus is **BC**. It can be **added** without changing the function."),
      ("AB + A'C + BC + B'D + CD + C'D", "consensus (add)", "BC and B'D → their consensus is **CD**, add it too."),
      ("AB + A'C + BC + B'D + D", "XY + XY' = X", "**CD + C'D = D**."),
      ("AB + A'C + BC + D", "X + XY = X (covering)", "**D + B'D = D**."),
      ("AB + A'C + D", "consensus (remove)", "BC is the consensus of AB and A'C, so it can be **removed** again. Equal to the right side. ∎")]

P2_SHORT = [("AB + A'C + (B'+C')D", "", "A shortcut: see **(B' + C')** as **(BC)'** (DeMorgan)."),
            ("AB + A'C + (BC)'D", "DeMorgan", ""),
            ("AB + A'C + BC + (BC)'D", "consensus (add)", "Add the consensus **BC** of AB and A'C."),
            ("AB + A'C + BC + D", "X + X'Y = X + Y", "With X = BC: **BC + (BC)'D = BC + D**."),
            ("AB + A'C + D", "consensus (remove)", "Remove BC again. ∎ Shorter, same result.")]

S1 = [("A + ABC + AB'C' + CB + C'B'", "", "Look at the terms **with A**: A, ABC, AB'C'."),
      ("A(1 + BC + B'C') + BC + B'C'", "factor out A", ""),
      ("A·1 + BC + B'C'", "1 + X = 1", "Anything plus 1 is 1."),
      ("A + BC + B'C'", "X·1 = X", "Done. It's the same as using **covering** directly: A swallows ABC and AB'C'.")]

S2 = [("(AB + A'B' + A'B + AB')'", "", "Inside the brackets are **4 terms**: every combination of A and B."),
      ("(A(B + B') + A'(B' + B))'", "factor", ""),
      ("(A + A')'", "X + X' = 1", "B + B' = 1."),
      ("1'", "X + X' = 1", "A + A' = 1."),
      ("0", "1' = 0", "The result is **0**: this function is always 0.")]

SLIDES = [
    section("Switching algebra", "HW Sep 11. Boolean algebra: the rules look like ordinary algebra, but a few are **completely different**."),

    slide("The homework",
        md("""
        **1.** Prove with switching algebra: (1) BC + D + D'(B'+C')(AD+B) = B + D  (2) AB + A'C + (B'+C')D = AB + A'C + D

        **2.** Simplify: (1) F = A + ABC + AB'C' + CB + C'B'  (2) F = (AB + A'B' + A'B + AB')'

        **3.** Write the canonical sum: (a) F(X,Y) = Σ(1, 2)  (b) F(A,B,C) = Σ(1, 2, 4, 6)
        """),
        tutor("Notation: **'** = NOT, **AB** = A AND B, **+** = OR. So D'(B'+C') means \"not D, AND (not B OR not C)\".")),

    slide("Goals for this homework",
        goals("Know the **theorems** used in the homework (and their names)",
              "**Prove** an identity step by step",
              "**Simplify** functions with covering, combining, X + X'Y",
              "Turn **Σ(…)** into a canonical sum (minterms)")),

    section("Theorems", "The tools first. Every line of a proof later uses one of these."),

    slide("The theorems we use",
        md("""
        | Name | Form | Dual form |
        |---|---|---|
        | Identity | X + 0 = X | X · 1 = X |
        | Null | X + 1 = 1 | X · 0 = 0 |
        | Idempotent | X + X = X | X · X = X |
        | Complement | X + X' = 1 | X · X' = 0 |
        | Involution | (X')' = X | |
        | Distributive | X(Y + Z) = XY + XZ | **X + YZ = (X + Y)(X + Z)** |
        | Covering | **X + XY = X** | X(X + Y) = X |
        | Combining | **XY + XY' = X** | (X + Y)(X + Y') = X |
        | Important | **X + X'Y = X + Y** | X(X' + Y) = XY |
        | Consensus | **XY + X'Z + YZ = XY + X'Z** | |
        | DeMorgan | **(X + Y)' = X'Y'** | **(XY)' = X' + Y'** |
        """),
        tutor("The bold ones are the ones that **show up in the homework**. If you blank in the exam, try the bold ones one by one.")),

    slide("What's different from ordinary algebra",
        cards(("X + X = X", "not 2X. There's no number 2 in Boolean algebra."),
              ("X + 1 = 1", "not X + 1. OR with 1 is always 1."),
              ("X + YZ = (X+Y)(X+Z)", "wrong in ordinary algebra, **true** in Boolean algebra."),
              ("Dual", "swap + ↔ ·, 0 ↔ 1 → a new theorem that's also true.")),
        trap("**(AB)' ≠ A'B'**. The correct one is **(AB)' = A' + B'**. When you \"break the bar\" with DeMorgan, the operator **changes too**.")),

    slide("Why is X + X'Y = X + Y?",
        proof(["X", "Y"], [("X + X'Y", "", "The theorem used most in this homework. Its proof is in the teacher's solution too."),
                           ("(X + X')(X + Y)", "X + YZ = (X+Y)(X+Z)", "The Boolean version of distributive."),
                           ("1·(X + Y)", "X + X' = 1", ""),
                           ("X + Y", "X·1 = X", "∎ Meaning: once X is there, **the X' in another term can be crossed out**.")], "X + X'Y = X + Y"),
        tutor("How to feel it: if X = 1, both sides are 1. If X = 0, X' = 1, and both sides become Y. Same.")),

    section("Problem 1: prove", "Start from the **messier** side, and transform it until it becomes the other side."),

    slide("Proof (1)",
        proof(["A", "B", "C", "D"], P1, "BC + D + D'(B'+C')(AD+B) = B + D"),
        trap("Don't change **both sides at once** and \"meet in the middle\" without writing every step. Take one side from start to finish until it becomes the other, and name the theorem.")),

    slide("Proof (2), the teacher's way",
        proof(["A", "B", "C", "D"], P2, "AB + A'C + (B'+C')D = AB + A'C + D"),
        tutor("The **consensus** trick: sometimes, to simplify, you have to **add** a term first. The consensus of XY and X'Z is YZ: drop the X, join what's left.")),

    slide("Proof (2), the shortcut",
        proof(["A", "B", "C", "D"], P2_SHORT, "DeMorgan first"),
        md("Both are correct. In the exam pick the one you remember; what matters is that **every step has its theorem**.")),

    section("Problem 2: simplify", "Look for terms that can be **swallowed** or **combined**."),

    slide("Simplify (1)",
        proof(["A", "B", "C"], S1, "F = A + ABC + AB'C' + CB + C'B'"),
        trap("BC + B'C' **can't** be simplified further. It's XNOR (B ⊙ C). Don't force it into 1.")),

    slide("Simplify (2)",
        proof(["A", "B"], S2, "F = (AB + A'B' + A'B + AB')'"),
        tutor("Shortcut: AB + A'B' + A'B + AB' is **all 4 combinations** of A, B. The OR of every combination = 1. So the result is 1' = 0.")),

    section("Problem 3: canonical sum", "Σ(…) is the list of truth-table rows where the output is 1."),

    slide("Minterms and Σ",
        md("""
        **Minterm** = an AND term containing **every variable**, each plain or with '. Each minterm is 1 in **exactly one row**.

        | A B C | minterm | number |
        |---|---|---|
        | 0 0 0 | A'B'C' | 0 |
        | 0 0 1 | A'B'C | 1 |
        | 0 1 0 | A'BC' | 2 |
        | … | … | … |
        | 1 1 1 | ABC | 7 |

        **Canonical sum** = the OR of every minterm where the function is 1. F(A,B,C) = Σ(1, 2, 4, 6) means F = 1 in rows 1, 2, 4, 6.
        """)),

    slide("Canonical sum (a)",
        canon_steps(["X", "Y"], [1, 2], "F(X,Y) = Σ(1, 2)"),
        tutor("The result **X'Y + XY'** is XOR (X ⊕ Y): 1 when X and Y differ.")),

    slide("Canonical sum (b)",
        canon_steps(["A", "B", "C"], [1, 2, 4, 6], "F(A,B,C) = Σ(1, 2, 4, 6)"),
        trap("The variable order under Σ **matters**: A = the leftmost (biggest) bit. Reverse it and every minterm changes.")),

    slide("Summary",
        cards(("Proof", "one side, transform it step by step until it becomes the other, every step with its theorem"),
              ("Simplify", "covering X + XY = X, combining XY + XY' = X, X + X'Y = X + Y, consensus"),
              ("DeMorgan", "(X+Y)' = X'Y', (XY)' = X'+Y', the operator changes too"),
              ("Canonical sum", "each number → binary → 0 bits get ', join with +")),
        md("""
        | Homework | Answer |
        |---|---|
        | 2(1) | F = A + BC + B'C' |
        | 2(2) | F = 0 |
        | 3(a) | F = X'Y + XY' |
        | 3(b) | F = A'B'C + A'BC' + AB'C' + ABC' |
        """)),

    section("Practice: new problems", "Same shape as the homework, different contents. Scribble on paper first."),

    slide("Practice 1 · simplify",
        expr_quiz("**F = XY + X'Z + YZ + X** becomes?", ["X", "Y", "Z"], "XY + X'Z + YZ + X",
                  ["X + Z", "X + YZ", "XY + X'Z", "1"],
                  "X swallows XY (covering). That leaves X + X'Z + YZ → X + Z + YZ (X + X'Y = X + Y) → **X + Z** (Z swallows YZ).")),

    slide("Practice 2 · DeMorgan",
        expr_quiz("**(A'B + C)'** equals…", ["A", "B", "C"], "(A'B + C)'",
                  ["AB'C'", "(A + B')C'", "A + B' + C'", "(A' + B)C'"],
                  "(P + C)' = P'·C', with P = A'B → P' = A + B'. So **(A + B')C'**. AB'C' is wrong because (A'B)' ≠ AB'.")),

    slide("Practice 3 · canonical sum",
        expr_quiz("The canonical sum of **F(A,B,C) = Σ(0, 3, 5)** is…", ["A", "B", "C"], "A'B'C' + A'BC + AB'C",
                  ["A'B'C' + A'BC + AB'C", "ABC + AB'C' + A'BC'", "A'B'C' + AB'C + ABC'", "A'B'C + A'BC + AB'C"],
                  "0 = 000 → A'B'C', 3 = 011 → A'BC, 5 = 101 → AB'C.")),

    slide("Practice 4 · consensus",
        expr_quiz("**F = AB' + A'C + B'C** at its simplest is…", ["A", "B", "C"], "AB' + A'C + B'C",
                  ["AB' + A'C", "AB' + B'C", "B'C + A'C", "B' + C"],
                  "XY + X'Z + YZ with X = A, Y = B', Z = C. **B'C** is the consensus → removed. Result: **AB' + A'C**.")),

    slide("Practice 5 · which theorem?",
        quiz("The step **AB'C + AB'C' = AB'** uses which theorem?",
             ["Covering X + XY = X", "Combining XY + XY' = X", "Consensus", "DeMorgan"], 1,
             "X = AB', Y = C: **XY + XY' = X**. Covering is when one term **swallows** another (X + XY); here the two terms only differ in C vs C'.")),
]
