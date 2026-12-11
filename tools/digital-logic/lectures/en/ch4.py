"""Ch 4 · Combinational logic design principles (switching algebra and K-maps), as a tutor-style lecture deck (English twin of lectures/ch4.py).
Built by make_lecture.py. Every derivation is checked line by line (common.proof), every K-map against the true minimum
(common.km), every canonical form and circuit against the function (logic.ones / logic.check_circuit)."""
from blocks import *  # noqa: F401,F403
from common_en import proof, expr_quiz, km, kmap_quiz
from logic import ones, same, minterm_text, check_circuit, sim

CHAPTER = 4
TITLE = "Switching algebra and K-maps"
SUB = "Theorems T1–T14, proofs and simplification, Σ/Π, NAND-NAND, K-maps"

XYZ, ABC, ABCD, WXYZ = ["X", "Y", "Z"], ["A", "B", "C"], ["A", "B", "C", "D"], ["W", "X", "Y", "Z"]


def maxterm_text(m, names):
    n = len(names)
    return "(" + " + ".join(v + ("'" if m >> (n - 1 - k) & 1 else "") for k, v in enumerate(names)) + ")"


def canon(ms, names): return " + ".join(minterm_text(m, names) for m in ms)
def canon_pos(ms, names): return "".join(maxterm_text(m, names) for m in ms)


NUMBERING = "| # | XYZ | minterm mᵢ | maxterm Mᵢ |\n|---|---|---|---|\n" + \
    "\n".join(f"| {m} | {m:03b} | {minterm_text(m, XYZ)} | {maxterm_text(m, XYZ)[1:-1]} |" for m in range(8))
for m in range(8):
    assert ones(minterm_text(m, XYZ), XYZ) == {m} and ones(maxterm_text(m, XYZ), XYZ) == set(range(8)) - {m}

# slide 40: canonical sum and product of the same function
S40, P40 = [0, 3, 4, 6, 7], [1, 2, 5]
assert ones(canon(S40, XYZ), XYZ) == ones(canon_pos(P40, XYZ), XYZ) == set(S40)
assert ones("A + B'C", ABC) == {1, 4, 5, 6, 7}
assert ones(canon_pos([0, 3, 5, 7], ABC), ABC) == {1, 2, 4, 6}

# analysis example (slides 42-46)
AN = "(X + Y')Z + X'YZ'"
AN_ROWS = [(m, *[(m >> (2 - k)) & 1 for k in range(3)]) for m in range(8)]
AN_TABLE = "| # | X Y Z | X+Y' | (X+Y')Z | X'YZ' | **F** |\n|---|---|---|---|---|---|\n" + "\n".join(
    f"| {m} | {x} {y} {z} | {x | (1 - y)} | {(x | (1 - y)) & z} | {(1 - x) & y & (1 - z)} | **{((x | (1 - y)) & z) | ((1 - x) & y & (1 - z))}** |"
    for m, x, y, z in AN_ROWS)
assert ones(AN, XYZ) == {1, 2, 5, 7} and same(AN, "XZ + Y'Z + X'YZ'", XYZ) and same(AN, "(X + Y' + Z')(X' + Z)(Y + Z)", XYZ)

# two-level circuits for F = AB' + A'C
NAND2 = [("N1", "NOT", ["A"], "A'"), ("N2", "NOT", ["B"], "B'"), ("G1", "NAND", ["A", "B'"], "P"),
         ("G2", "NAND", ["A'", "C"], "Q"), ("G3", "NAND", ["P", "Q"], "F")]
NOR2 = [("N1", "NOT", ["A"], "A'"), ("N2", "NOT", ["B"], "B'"), ("G1", "NOR", ["A", "C"], "P"),
        ("G2", "NOR", ["A'", "B'"], "Q"), ("G3", "NOR", ["P", "Q"], "F")]
for net in (NAND2, NOR2):
    check_circuit([{"name": n, "type": t, "ins": i, "out": o} for n, t, i, o in net], ABC, {"F": "AB' + A'C"})
assert same("(A + C)(A' + B')", "AB' + A'C", ABC)

# alarm (slide 51)
assert same("P + EX'(WDG)'", "P + EX'W' + EX'D' + EX'G'", ["P", "E", "X", "W", "D", "G"])

# K-map grids (minterm numbers in Gray order)
G = [0, 1, 3, 2]
GRID3 = "| Z \\ XY | 00 | 01 | 11 | 10 |\n|---|---|---|---|---|\n" + "\n".join(
    f"| {z} | " + " | ".join(str((c << 1) | z) for c in G) + " |" for z in (0, 1))
GRID4 = "| WX \\ YZ | 00 | 01 | 11 | 10 |\n|---|---|---|---|---|\n" + "\n".join(
    f"| {r:02b} | " + " | ".join(str((r << 2) | c) for c in G) + " |" for r in G)

TABLE40 = "| # | X Y Z | F |\n|---|---|---|\n" + "\n".join(f"| {m} | {m >> 2 & 1} {m >> 1 & 1} {m & 1} | {int(m in S40)} |" for m in range(8))

# design examples (the blood-transfusion K-map on its slide is checked against the true minimum by common.km)
assert ones("A'B'C + A'BC' + AB'C' + ABC", ABC) == {1, 2, 4, 7}      # generator X: the 3-input XOR
assert ones("AB + AC + BC", ABC) == {3, 5, 6, 7}
BLOOD = [0, 2, 5, 6, 10, 12, 13, 14, 15]
XYMN = ["X", "Y", "M", "N"]
assert ones("XY + MN' + X'Y'N' + YM'N", XYMN) == set(BLOOD)

SLIDES = [
    section("Switching algebra and K-maps", "Ch 4. The \"maths\" of digital circuits: prove, simplify, then build the smallest circuit you can."),

    slide("Goals for this chapter",
        goals("Use theorems **T1–T14** and **name** them at every step",
              "**Prove** identities and **simplify** functions algebraically",
              "Write the **canonical sum (Σ)** and **canonical product (Π)**",
              "Turn a SOP into **NAND-NAND** and a POS into **NOR-NOR**",
              "Find a **minimal SOP** with a K-map (don't cares included) and a **minimal POS**")),

    section("Switching algebra", "Every wire is just 0 or 1, and three operations are enough for everything: AND, OR, NOT."),

    slide("Operations and precedence",
        cards(("AND", "X·Y or XY: 1 only if **all** are 1"),
              ("OR", "X + Y: 0 only if **all** are 0"),
              ("NOT", "X': **inverted**")),
        md("**Precedence**: NOT binds strongest, then AND, then OR. So A + BC' means A + (B·(C'))."),
        trap("Want a different order? **Use brackets**: (A + B)C is not A + BC.")),

    slide("Axioms",
        md("""
        | Axiom | Its dual |
        |---|---|
        | A1: X = 0 if X ≠ 1 | A1': X = 1 if X ≠ 0 |
        | A2: if X = 0 then X' = 1 | A2': if X = 1 then X' = 0 |
        | A3: 0·0 = 0 | A3': 1 + 1 = 1 |
        | A4: 1·1 = 1 | A4': 0 + 0 = 0 |
        | A5: 0·1 = 1·0 = 0 | A5': 1 + 0 = 0 + 1 = 1 |
        """),
        tutor("No need to learn the numbers. What matters: AND = 1 only if all are 1, OR = 0 only if all are 0, NOT flips.")),

    slide("Perfect induction",
        md("""
        Every variable has only 2 values, so any theorem can be proved by **trying every combination** (a truth table).

        Example X + 0 = X: X = 0 → 0 + 0 = 0 ✓; X = 1 → 1 + 0 = 1 ✓. A 3-variable theorem needs 8 checks.
        """),
        tutor("It's also your **checking tool**: after simplifying, plug 2–3 input combinations into the original and the result. If they differ, an algebra step went wrong.")),

    slide("Theorems T1–T5: with constants",
        md("""
        | # | OR form | AND form (dual) | Name |
        |---|---|---|---|
        | T1 | X + 0 = X | X · 1 = X | Identities |
        | T2 | X + 1 = 1 | X · 0 = 0 | Null elements |
        | T3 | X + X = X | X · X = X | Idempotency |
        | T4 | (X')' = X | | Involution |
        | T5 | X + X' = 1 | X · X' = 0 | Complements |
        """),
        tutor("The \"easy\" ones: + 0 or · 1 change nothing; + 1 or · 0 swallow everything; X + X is still X (not 2X!).")),

    slide("Theorems T6–T11: used in every problem",
        md("""
        | # | OR form | AND form (dual) | Name |
        |---|---|---|---|
        | T6 | X + Y = Y + X | XY = YX | Commutativity |
        | T7 | (X+Y)+Z = X+(Y+Z) | (XY)Z = X(YZ) | Associativity |
        | T8 | XY + XZ = X(Y+Z) | (X+Y)(X+Z) = X + YZ | Distributivity |
        | T9 | X + XY = X | X(X+Y) = X | Covering |
        | T10 | XY + XY' = X | (X+Y)(X+Y') = X | Combining |
        | T11 | XY + X'Z + YZ = XY + X'Z | (X+Y)(X'+Z)(Y+Z) = (X+Y)(X'+Z) | Consensus |
        """),
        cards(("T8' (X+Y)(X+Z) = X + YZ", "has no twin in ordinary algebra, so it's the one students **forget**. It's the key to turning sums into products."),
              ("T9 covering", "if X is already there on its own, any term **containing X** (XY) is redundant"),
              ("T10 combining", "two terms that differ in **one variable** only (X and X') merge → that variable disappears. The engine of K-maps!"),
              ("T11 consensus", "in XY + X'Z the term YZ is redundant. Find the variable that appears as X and X', drop it, multiply what's left"))),

    slide("T12–T14 and derived rules",
        md("""
        | # | Rule | Name |
        |---|---|---|
        | T12 | X + X + … + X = X | Generalised idempotency |
        | T13 | (X₁·X₂·…)' = X₁' + X₂' + …, (X₁ + X₂ + …)' = X₁'·X₂'·… | DeMorgan |
        | T14 | [F(X₁, …, +, ·)]' = F(X₁', …, ·, +) | Generalised DeMorgan |

        **Derived rules** (used all the time):

        | Rule | Why |
        |---|---|
        | X + X'Y = X + Y | (X + X')(X + Y) = 1·(X + Y), by T8' and T5 |
        | XY' + Y = X + Y | the same rule with the roles swapped |
        | X(X' + Y) = XY | XX' + XY = 0 + XY |
        """),
        tutor("Every theorem still holds if you replace a variable by a whole **expression**. E.g. (AB' + D)(AB' + D)' = 0, by T5' with X = AB' + D.")),

    slide("Algebra traps",
        trap("""
        1. **(X + Y)' = X' + Y'** ← wrong! It is **X'Y'**.
        2. X + X = **X**, not 2X.
        3. (X + Y)(X + Z) = **X + YZ**, not X + Y + Z.
        4. T9/T10/T11 also work on whole expressions: (A + B)C + (A + B)C' = **A + B**.
        """)),

    slide("Check · theorem names",
        quiz("In **AB + A'C + BC** the term BC can be removed. Which theorem allows it?",
             ["Covering (T9)", "Combining (T10)", "Consensus (T11)", "DeMorgan (T13)"], 2,
             "A appears as A and A'. Drop A, what's left is B·C = **BC**: the consensus term, so it can go (T11). Covering needs one term to **contain** another, and BC contains neither AB nor A'C.")),

    section("Duality and DeMorgan", "Every theorem has a twin, and DeMorgan complements an expression."),

    slide("The principle of duality",
        md("""
        Any theorem stays true if you **swap 0 ↔ 1 and · ↔ +** everywhere. The variables are **not** complemented.

        Example: the dual of T8, XY + XZ = X(Y + Z), is (X + Y)(X + Z) = X + YZ, which is T8'.
        """),
        trap("""
        **Keep the order of operations**: the dual of X + X·Y = X is **X·(X + Y) = X**, not X·X + Y.

        **Dual ≠ complement.** The dual swaps operators and constants but keeps the variables. The complement (DeMorgan) swaps the operators **and** complements every variable.
        """)),

    slide("DeMorgan",
        cards(("(XY)' = X' + Y'", "the complement of a product = the sum of the complements (NAND = OR with inverted inputs)"),
              ("(X + Y)' = X'Y'", "the complement of a sum = the product of the complements (NOR = AND with inverted inputs)")),
        md("""
        **Generalised DeMorgan (T14)**, to complement a whole expression:
        1. Swap every + for · and every · for + (keep its grouping)
        2. Complement every variable (X becomes X', X' becomes X)
        3. 0 becomes 1, 1 becomes 0
        """)),

    slide("Example: f = wx(y'z + yz'), find f'",
        proof(["w", "x", "y", "z"], [
            ("(wx(y'z + yz'))'", "", "Start from the complement."),
            ("w' + x' + (y'z + yz')'", "T13", "The complement of the product w·x·(…) = the sum of the complements."),
            ("w' + x' + (y'z)'(yz')'", "T13'", "The complement of a sum = the product of the complements."),
            ("w' + x' + (y + z')(y' + z)", "T13", "DeMorgan again on each product."),
            ("w' + x' + yy' + yz + z'y' + z'z", "T8", "Multiply out."),
            ("w' + x' + yz + y'z'", "T5'", "yy' = 0 and z'z = 0. Done.")],
            "f' step by step"),
        tutor("Sanity check: f = 1 only when w = x = 1 and y ≠ z. So f' = 1 when w = 0, **or** x = 0, **or** y = z. And yz + y'z' is exactly \"y equals z\". ✓")),

    slide("Check · DeMorgan",
        expr_quiz("**(AB' + C)'** equals…", ABC, "(AB' + C)'",
                  ["A'BC'", "(A' + B)C'", "A' + B + C'", "(A + B')C'"],
                  "(P + C)' = P'·C' with P = AB' → P' = A' + B. So **(A' + B)C'**. A'BC' is wrong because (AB')' ≠ A'B.")),

    section("Proving and simplifying", "Two kinds of problem, one skill: apply theorems one at a time and write their names."),

    slide("How to prove, and a strategy",
        cards(("One side to the other", "start from the **more complicated** side and transform it until it matches the other exactly. Usually the best."),
              ("Both sides to a common form", "simplify both to the same expression (e.g. the canonical sum)"),
              ("Perfect induction", "a truth table. Always correct but long; use it as a backup or a check")),
        flow("Look for the **big hammers** first: X + X'Y = X + Y, T9 covering, T10 combining, T11 consensus",
             "Complemented brackets? **DeMorgan** first, so NOT only sits on single variables",
             "A product of sums: multiply out (T8), drop terms with XX' (= 0) and duplicates (T3)",
             "Terms don't quite match? **Duplicate** a term (T3) or multiply by **(A + A') = 1**",
             "Consensus works both ways: **add** a term, then remove another one")),

    slide("Example: simplify F = (AB' + ABC)' + A(B + AB')",
        proof(ABC, [
            ("(AB' + ABC)' + A(B + AB')", "", "The left side, from the lecture slide."),
            ("(AB')'(ABC)' + A(B + AB')", "T13'", "The complement of a sum."),
            ("(A' + B)(A' + B' + C') + AB + AAB'", "T13, T8", "DeMorgan on each product, then multiply A in."),
            ("A' + A'B' + A'C' + A'B + 0 + BC' + AB + AB'", "T8, T5'", "Multiply out. BB' = 0."),
            ("A' + BC' + A(B + B')", "T9", "A' covers A'B', A'C', A'B. Factor AB + AB'."),
            ("A' + BC' + A", "T5, T1'", "B + B' = 1."),
            ("1", "T5, T2", "A' + A = 1, and 1 + anything = 1.")],
            "F = 1"),
        tutor("A constant is a **valid** answer. HW 2 also has a problem that simplifies to 0.")),

    slide("Example: prove ABC + AB'C + ABC' = AB + AC",
        proof(ABC, [
            ("ABC + AB'C + ABC'", "", "The left side. ABC is needed twice, so we duplicate it."),
            ("ABC + AB'C + ABC' + ABC", "T3", "X = X + X: duplicate ABC."),
            ("AC(B + B') + AB(C + C')", "T8", "Factor: ABC + AB'C and ABC' + ABC."),
            ("AC + AB", "T5, T1'", "B + B' = 1 and C + C' = 1. = the right side. ∎")],
            "the proof step by step"),
        trap("""
        **What costs points**: (1) a step with no theorem name; (2) jumping several steps at once; (3) \"proving\" by working on LHS = RHS together using the unproved claim. Start from **one side** only.
        """)),

    slide("Method: prove an identity",
        flow("Write the claim and pick the **more complicated** side. Transform only that side",
             "Remove complemented brackets with **DeMorgan**",
             "**Multiply out** (T8) or **factor**. Drop XX' (= 0) and duplicate terms (T3)",
             "Look for **big simplifications**: X + X'Y = X + Y, T9, T10, T11",
             "A needed term is missing? **Create it**: duplicate (T3), add a consensus term (T11 backwards), or multiply by (V + V')",
             "**One line per step**, the theorem name on the right. Stop when it's literally the other side. Write ∎",
             "**Check**: plug 2–3 input combinations into the first and last line"),
        proof(["A", "B"], [
            ("A'B + AB' + AB", "", "Mini example: prove = A + B."),
            ("A'B + AB + AB' + AB", "T3", "Duplicate AB."),
            ("(A' + A)B + A(B' + B)", "T8", ""),
            ("B + A", "T5, T1'", ""),
            ("A + B", "T6", "= the right side. ∎")],
            "A'B + AB' + AB = A + B")),

    slide("Method: simplify algebraically",
        flow("Look for **gifts** first: a term X on its own swallows every term containing X (T9); X + X'Y → X + Y",
             "Push complements down with **DeMorgan**",
             "Multiply out to a SOP and strike terms with XX'",
             "**Covering (T9)**: delete every term that contains another term",
             "**Combining (T10)**: two terms differing in one variable → one shorter term",
             "**Consensus (T11)**: remove YZ when XY and X'Z are there",
             "Stop when no step reduces terms or literals. Unsure? Check with a **K-map**"),
        proof(["A", "B"], [
            ("A'B' + A'B + AB'", "", "Mini example."),
            ("A'(B' + B) + AB'", "T8", ""),
            ("A' + AB'", "T5, T1'", ""),
            ("A' + B'", "X + X'Y = X + Y", "With X = A'.")],
            "F = A' + B'")),

    slide("Check · simplify",
        expr_quiz("**F = A'B'C + A'BC + AB'C** at its simplest is…", ABC, "A'B'C + A'BC + AB'C",
                  ["A'C + B'C", "C", "A'B' + C", "A'C + AB'"],
                  "A'B'C + A'BC = A'C (T10). A'B'C + AB'C = B'C (T10, with A'B'C used twice, T3). So **A'C + B'C**.")),

    section("Minterms, maxterms, canonical forms", "The standard way to write a function straight from its truth table."),

    slide("Vocabulary",
        cards(("Literal", "a variable or its complement: X, Y'"),
              ("Product term", "a literal or an AND of literals: XY'Z"),
              ("Sum term", "a literal or an OR of literals: X + Y' + Z"),
              ("SOP / POS", "an OR of product terms / an AND of sum terms"),
              ("Minterm", "a product term with **all n** variables. It is **1** in exactly one row"),
              ("Maxterm", "a sum term with **all n** variables. It is **0** in exactly one row"))),

    slide("Numbering (3 variables)",
        md(NUMBERING),
        tutor("Write the row number in binary. **Minterm**: bit 1 → plain variable, bit 0 → add '. **Maxterm**: the opposite, bit 0 → plain, bit 1 → add '. And Mᵢ = (mᵢ)'.")),

    slide("Canonical sum and canonical product",
        md(TABLE40),
        md(f"""
        **Σ** = the OR of the minterms of the rows where F = 1: F = Σ(0, 3, 4, 6, 7) = {canon(S40, XYZ)}

        **Π** = the AND of the maxterms of the rows where F = 0: F = Π(1, 2, 5) = {canon_pos(P40, XYZ)}
        """),
        tutor("The Σ and Π lists **complement each other**: every row number is in exactly one of them.")),

    slide("From an expression to the canonical sum",
        md("""
        Multiply every term that's missing variables by **(V + V')** for each missing V, multiply out, remove duplicates.

        A + B'C = A(B + B')(C + C') + B'C(A + A') = ABC + ABC' + AB'C + AB'C' + A'B'C = **Σ(1, 4, 5, 6, 7)**
        """),
        trap("""
        1. Mixing up the bit rule for minterms and maxterms.
        2. Writing + between the literals of a minterm, or · between the literals of a maxterm.
        3. Using the Σ numbers inside a Π (the Π lists the rows where F = **0**).
        4. Wrong variable order: the **first** variable of the Σ is the leftmost bit (MSB).
        """)),

    slide("Method: Σ / Π from the shorthand",
        flow("Read the **variable list** (e.g. A, B, C): the first is the MSB",
             "Write each number in **n bits** (leading zeros)",
             "**Σ**: each number becomes a product of all the variables: bit 1 → plain, bit 0 → '",
             "**Π**: take the numbers **not** in the Σ. Each becomes a sum: bit 0 → plain, bit 1 → '",
             "**Check**: the Σ terms plus the Π terms = 2ⁿ"),
        md(f"""
        Example: F = Σ(1, 2, 4, 6) = {canon([1, 2, 4, 6], ABC)}

        Its zeros: 0, 3, 5, 7 → F = Π(0, 3, 5, 7) = {canon_pos([0, 3, 5, 7], ABC)}
        """)),

    slide("Check · maxterms",
        quiz("The maxterm **M₅** for the variables X, Y, Z is…", ["X'YZ'", "X' + Y + Z'", "X + Y' + Z", "XY'Z"], 1,
             "5 = 101. Maxterm: bit 0 → plain, bit 1 → add ' → **X' + Y + Z'**. XY'Z is the minterm m₅.")),

    section("Analysis and synthesis", "Circuit → function, and description → circuit."),

    slide("Analysis: circuit → function",
        md(f"The lecture example: F = **{AN}**. Evaluate every signal for all 8 inputs:\n\n" + AN_TABLE),
        md("""
        F = 1 in rows 1, 2, 5, 7 → **F = Σ(1, 2, 5, 7)**.

        Multiplied out: **F = XZ + Y'Z + X'YZ'** (AND-OR). Added out with T8': **F = (X + Y' + Z')(X' + Z)(Y + Z)** (OR-AND).
        """)),

    slide("Synthesis: description → circuit",
        flow("Turn the words into a **truth table** (name the inputs/outputs, decide what 0 and 1 mean)",
             "Write the function: the canonical sum Σ (or a direct expression)",
             "**Minimise** (algebra, or a K-map up to 4 variables)",
             "Draw the gates (AND-OR, NAND-NAND, …) as asked"),
        md("""
        The alarm example: \"ALARM = 1 if PANIC = 1, or if ENABLE = 1, EXITING = 0 and the house is not secure. Secure = WINDOW, DOOR, GARAGE all 1.\"

        ALARM = PANIC + ENABLE·EXITING'·(WINDOW·DOOR·GARAGE)'
        = PANIC + ENABLE·EXITING'·WINDOW' + ENABLE·EXITING'·DOOR' + ENABLE·EXITING'·GARAGE' (DeMorgan)
        """),
        tutor("Translating words: \"and\" = AND, \"or\" = OR, \"not / is 0\" = complement, \"at least two of three\" = the sum of all the pairs.")),

    slide("Two-level circuits",
        md("""
        | Form | Circuit | With one gate type only |
        |---|---|---|
        | SOP | AND-OR | **NAND-NAND** |
        | POS | OR-AND | **NOR-NOR** |
        """),
        proof(ABC, [
            ("AB' + A'C", "", "The SOP."),
            ("((AB' + A'C)')'", "T4", "Complement twice: changes nothing."),
            ("((AB')'(A'C)')'", "T13'", "Push the inner complement in.")],
            "AND-OR → NAND-NAND"),
        figure("img/lecture/ch4-nand-nand.svg"),
        tutor("Each (…)' of a product = one **first-level NAND**. The outermost complement = the **second NAND**. NAND and NOR are faster and smaller than AND/OR in most technologies.")),

    slide("NAND-NAND: tap the inputs",
        circuit(ABC, NAND2, ["F"], {"A": 1, "B": 0, "C": 0}, "F = ((AB')'(A'C)')'",
                notes={f"{a}{b_}{c}": f"AB' + A'C = {int((a and not b_) or (not a and c))} → F = **{sim([{'name': n, 'type': t, 'ins': i, 'out': o} for n, t, i, o in NAND2], {'A': a, 'B': b_, 'C': c})['F']}**."
                       for a in (0, 1) for b_ in (0, 1) for c in (0, 1)}),
        md("Try every combination: F always equals **AB' + A'C**. Two bubbles on one wire cancel, which is why AND-OR = NAND-NAND.")),

    slide("NOR-NOR from a POS",
        md("""
        NOR-NOR needs a **POS** first. F = AB' + A'C = **(A + C)(A' + B')** (check: multiplied out it's AB' + A'C + B'C, and B'C is the consensus term → gone).

        F = ((A + C)' + (A' + B')')' (T13')
        """),
        circuit(ABC, NOR2, ["F"], {"A": 0, "B": 0, "C": 1}, "F = ((A+C)' + (A'+B')')'"),
        trap("(1) Building NOR-NOR straight from the SOP: **wrong**, it needs a POS first. (2) Forgetting the inverters for complemented literals (A', B').")),

    section("Karnaugh maps", "The truth table redrawn so that T10 (XY + XY' = X) becomes something you can see."),

    slide("K-map layout",
        md("3 variables (columns XY, rows Z):\n\n" + GRID3 + "\n\n4 variables (rows WX, columns YZ):\n\n" + GRID4),
        tutor("The headings use **Gray order: 00, 01, 11, 10** (not 00, 01, 10, 11!), so neighbouring cells differ in one bit. And the map **wraps around**: left touches right, top touches bottom, so the 4 corners of a 4-variable map are neighbours.")),

    slide("Grouping rules",
        flow("A group is a rectangle (it may wrap around) of **1, 2, 4, 8 or 16** cells. 3, 5, 6 cells are **not allowed**",
             "Only 1s (and don't cares) inside. **Never a 0**",
             "Make every group **as large as possible**: a group of 2ᵏ cells removes k variables",
             "Use **as few** groups as possible. Groups may overlap",
             "Each group = one product term: keep the variables that **don't change** in the group (0 → ', 1 → plain)"),
        cards(("Prime implicant (PI)", "a group that can't be made bigger"),
              ("Essential PI (EPI)", "a PI that covers a 1 **no other PI covers**: it must be used"),
              ("Minimal SOP", "fewest terms, then fewest literals"))),

    slide("Example 1: Σ(1, 2, 5, 7)",
        km(XYZ, [1, 2, 5, 7], [], [("Y'Z", "Cells 1 and 5: X changes → dropped. **Essential** (only this group covers cell 1)."),
                                   ("XZ", "Cells 5 and 7: Y changes → dropped. Essential for cell 7."),
                                   ("X'YZ'", "Cell 2 alone: its neighbours (0, 3, 6) are all 0.")], "F = Σ(1, 2, 5, 7)")),

    slide("Example 2: wrapping around",
        km(XYZ, [0, 1, 4, 5, 6], [], [("Y'", "Cells 0, 1, 4, 5: the leftmost and rightmost columns **touch**. Y = 0 in all of them → **Y'**."),
                                      ("XZ'", "Cells 4 and 6.")], "F = Σ(0, 1, 4, 5, 6)"),
        tutor("The Y' group is columns 00 and 10, which look apart in the drawing, but on a K-map they're **neighbours**.")),

    slide("Example 3: a prime-number detector",
        km(WXYZ, [1, 2, 3, 5, 7, 11, 13], [], [("W'Z", "Cells 1, 3, 5, 7: a group of 4."),
                                               ("W'X'Y", "Cells 2 and 3."),
                                               ("X'YZ", "Cells 3 and 11: W changes."),
                                               ("XY'Z", "Cells 5 and 13: W changes.")], "F = Σ(1, 2, 3, 5, 7, 11, 13)"),
        md("Input N = N3N2N1N0, output 1 when N is prime. On the lecture slide: F = N3'N0 + N3'N2'N1 + N2'N1N0 + N2N1'N0. From 7 four-input AND gates down to 4 smaller ones.")),

    slide("Try it yourself",
        demo("kmap"),
        tutor("Click cells to fill in 1s, then watch the groups and the result. Try the functions from HW 3.")),

    slide("K-map traps",
        trap("""
        1. Headings in the order 00 01 10 11 (it must be **00 01 11 10**).
        2. Groups of 3 or 6 cells.
        3. Forgetting the wrap-around (corners!).
        4. Stopping at a group that could still be doubled.
        5. A variable that's 0 in the whole group needs a **'**.
        6. A 0 inside a group.
        7. Adding a group that covers no new 1.
        """),
        tutor("When two choices cost the same, there can be **more than one** minimal answer, and all of them are right on the exam.")),

    slide("Check · K-maps",
        kmap_quiz("**F(A,B,C,D) = Σ(0, 2, 8, 10)** as a minimal SOP is…", ABCD, [0, 2, 8, 10], [],
                  ["B'D'", "A'B'D' + AB'D'", "B'C'D' + B'CD'", "D'"],
                  "Cells 0, 2, 8, 10 are the **4 corners** of the map, and they're neighbours. B = 0 and D = 0 in all of them → **B'D'**.")),

    section("Don't cares and POS", "Cells that never happen, and how to get a product of sums."),

    slide("Don't cares",
        md("""
        Sometimes an input **never occurs** (e.g. BCD is never 1010–1111). It's marked **d** and may count as 0 **or** 1, whichever makes a group bigger.

        The lecture example: F = Σ(0, 1, 2, 4) + d(5, 6). With the d's as 0: F = A'B' + A'C' + B'C' (3 terms, 6 literals). Using them:
        """),
        km(ABC, [0, 1, 2, 4], [5, 6], [("C'", "Cells 0, 2, 4, **d6**."), ("B'", "Cells 0, 1, 4, **d5**.")], "F = Σ(0, 1, 2, 4) + d(5, 6)"),
        trap("A d is a **joker**, not a required 1: it needn't be covered. And **never** make a group of only d's.")),

    slide("Minimal POS: group the 0s",
        md("Example: F = Σ(0, 2, 3, 7). Its zeros are at 1, 4, 5, 6. Group the **0**s, which is the same as finding a minimal SOP for F':"),
        km(XYZ, [1, 4, 5, 6], [], [("Y'Z", "Cells 1 and 5 (zeros of F)."), ("XZ'", "Cells 4 and 6.")], "F' = Σ(1, 4, 5, 6)"),
        md("F' = Y'Z + XZ'. Complement with DeMorgan (T14): every product becomes a **sum term** → **F = (Y + Z')(X' + Z)**."),
        tutor("Shortcut: for a 0-group, write each variable that's constant in the group **plain if its value is 0**, **with ' if it's 1**, and join them with +.")),

    section("Design examples", "The full flow: description → truth table → Σ → K-map → circuit. Exam word problems follow it."),

    slide("Generators for 3 workshops",
        md("""
        Workshops A, B, C (1 = working) each need 1 kW. Generator X gives 1 kW, Y gives 2 kW. Working workshops: 0 → all off, 1 → X only, 2 → Y only, 3 → X and Y.

        X = Σ(1, 2, 4, 7), Y = Σ(3, 5, 6, 7)
        """),
        km(ABC, [3, 5, 6, 7], [], [("AB", "Cells 6, 7."), ("AC", "Cells 5, 7."), ("BC", "Cells 3, 7.")], "Y = Σ(3, 5, 6, 7)"),
        tutor("Y = AB + AC + BC = the **majority** function (at least two workshops working). X's map has 4 ones and no two are neighbours, so X can't be simplified: it's the **3-input XOR**.")),

    slide("A blood-transfusion light",
        md("""
        Donor type XY and recipient type MN (00 = A, 01 = B, 10 = AB, 11 = O). The green light F1 = 1 when it's allowed (same type; an AB recipient accepts all; an O donor gives to all).

        F1 = Σ(0, 2, 5, 6, 10, 12, 13, 14, 15)
        """),
        km(XYMN, BLOOD, [], [("XY", "Donor O (cells 12–15) gives to everyone."), ("MN'", "Recipient AB (cells 2, 6, 10, 14) accepts everyone."),
                             ("X'Y'N'", "Donor A to recipient A or AB (cells 0, 2)."), ("YM'N", "Donor B or O to recipient B (cells 5, 13).")],
           "F1 = Σ(0, 2, 5, 6, 10, 12, 13, 14, 15)"),
        md("The red light F2 = F1': just one inverter after F1.")),

    section("K-map methods", "Steps that always work, for 3 variables, 4 variables, don't cares and POS."),

    slide("Method: minimal SOP with a K-map",
        flow("Draw the map: 3 variables = 2×4, 4 variables = 4×4, headings **00 01 11 10**. Pencil in the minterm numbers",
             "Put **1** in the minterms, **d** in the don't cares, 0 elsewhere",
             "Look for groups of **8**, then **4** (2×2 squares, a row/column, the 4 corners, edge columns), then **2**, and single cells last",
             "Take every **EPI**: a 1 covered by only one maximal group",
             "Cover the remaining 1s with as few groups as possible. A tie? Either is fine",
             "Write each group's term: a group of 2ᵏ cells on an n-variable map has n − k literals",
             "**Check**: every 1 covered, no 0 in a group, no group could be bigger"),
        md("Quick literal count (4 variables): group of 1 → 4 literals, 2 → 3, 4 → 2, 8 → 1, 16 → the constant 1.")),

    slide("Method: don't cares, POS, NAND/NOR",
        cards(("Don't cares", "d = a joker: use it when it makes a group bigger. Every group needs at least one real 1. Find EPIs from the real 1s only"),
              ("Minimal POS", "group the **0s**. Each group → a sum term: value 0 → plain, value 1 → '. Join them with ·"),
              ("NAND-NAND", "from a minimal SOP: F = ((term1)'·(term2)'·…)'. One NAND per term, one NAND to combine"),
              ("NOR-NOR", "from a POS: F = ((sum1)' + (sum2)' + …)'. One NOR per sum term, one NOR to combine"))),

    slide("Check · don't cares",
        kmap_quiz("**F(A,B,C,D) = Σ(1, 5, 12, 13, 14, 15) + d(7, 9)** as a minimal SOP is…", ABCD, [1, 5, 12, 13, 14, 15], [7, 9],
                  ["AB + C'D", "AB + A'C'D", "AB + BD + A'C'D", "ABC' + ABC + C'D"],
                  "12, 13, 14, 15 → **AB**. 1, 5, **d9**, 13 → **C'D** (d9 makes it a group of 4). d7 isn't used. A'C'D is what you get without d9: still right, but more literals.")),
]
