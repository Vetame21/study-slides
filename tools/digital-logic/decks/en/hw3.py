"""PR 3 (Sep 18) · Karnaugh maps, as a tutor-style deck (English twin of decks/hw3.py). Built by make_learn.py.
Every K-map is checked with logic.check_kmap: each group is exactly its term, covers no 0, all 1s are covered,
and the sum is as small as the true minimum (found by trying every set of prime implicants)."""
from blocks import *  # noqa: F401,F403
from common_en import *  # noqa: F401,F403
from logic import check_kmap, minimal_sums, ones

CHAPTER = 3
TITLE = "Karnaugh maps"
SUB = "HW Sep 18: minimal sum-of-products with K-maps, don't cares included"


SLIDES = [
    section("Karnaugh maps", "HW Sep 18. A truth table drawn as a **grid of boxes**, so the terms that can be combined become **visible**."),

    slide("The homework",
        md("""
        **1.** Use a K-map to find the minimal sum-of-products: (1) F(x,y,z) = Σ(1, 3, 5, 6, 7)  (2) F(w,x,y,z) = Σ(1, 4, 5, 6, 7, 9, 14, 15)

        **2.** The same, but with **don't cares** d(…): (1) F(w,x,y,z) = Σ(0, 1, 2, 8, 11) + d(3, 9, 15)  (2) F(A,B,C,D) = Σ(1, 5, 12, 13, 14, 15) + d(7, 9)
        """),
        tutor("""
        In HW 2 we simplified with theorems, and it's easy to **miss** a step. A K-map is a **visual** way to do all the combining (XY + XY' = X) at once, and the result is guaranteed minimal if the groups are right.
        """)),

    slide("Goals for this homework",
        goals("Draw **3- and 4-variable** K-maps with the right cell numbers",
              "Make **groups** by the rules (1, 2, 4, 8 cells, may wrap around the edges)",
              "Read the **term** of each group",
              "Use **don't cares** to make groups bigger")),

    section("The shape of a K-map", "The key idea: **neighboring** cells differ in only **1 bit**."),

    slide("The order 00, 01, 11, 10",
        md("""
        Rows and columns are ordered in **Gray code**: **00, 01, 11, 10**. Not 00, 01, 10, 11.

        Cell numbers in a 4-variable map (rows = wx, columns = yz):

        | wx \\ yz | 00 | 01 | 11 | 10 |
        |---|---|---|---|---|
        | **00** | 0 | 1 | 3 | 2 |
        | **01** | 4 | 5 | 7 | 6 |
        | **11** | 12 | 13 | 15 | 14 |
        | **10** | 8 | 9 | 11 | 10 |

        A 3-variable map (rows = x, columns = yz): top row **0 1 3 2**, bottom row **4 5 7 6**.
        """),
        trap("The cell numbers are **out of order**: 3 comes before 2, and row 11 (12–15) comes before row 10 (8–11). This is the most common mistake when filling in a map.")),

    slide("Who neighbors whom?",
        cards(("Left-right, up-down", "differ in exactly 1 bit → can be combined"),
              ("The sides wrap", "the leftmost column neighbors the rightmost (0 and 2, 4 and 6, …)"),
              ("Top and bottom wrap", "the top row neighbors the bottom row (0 and 8, 1 and 9, …)"),
              ("Diagonal", "**not** neighbors: they differ in 2 bits")),
        tutor("Picture the map rolled into a **donut**: the left edge touches the right, the top touches the bottom. That's why the 4 corners (0, 2, 8, 10) can form one group.")),

    slide("Group rules",
        flow("A group has **1, 2, 4, 8, or 16** cells, in a **rectangle** (it may wrap around the edges). Groups of 3 or 6 cells are **not allowed**.",
             "It holds only **1s** (and d's if you like). **No** 0s allowed.",
             "Make groups **as big as possible**: the bigger the group, the shorter the term.",
             "Make **as few groups as possible**, but **every 1** must be covered at least once. Groups may overlap.",
             "Start with the 1s that have **only one way** to be grouped. That group is always needed (essential)."),
        tutor("How to read a group's term: see which variables have **the same value** in every cell of the group. The ones that **change** are dropped. A 2-cell group → drop 1 variable, 4 cells → drop 2, 8 cells → drop 3.")),

    section("Problem 1: no don't cares", "Follow the animation: ◀ ▶ or Play."),

    slide("Problem 1(1) · 3 variables",
        km("xyz", [1, 3, 5, 6, 7], [], [
            ("z", "Columns 01 and 11 are all the cells where **z = 1**: 1, 3, 5, 7. A 4-cell group → x and y change, so they're dropped. What's left: **z**."),
            ("xy", "Only cell 6 is left. Join it with 7 (its neighbor): x = 1, y = 1, z changes → **xy**. Cell 7 is used twice, that's fine.")],
           "F(x,y,z) = Σ(1, 3, 5, 6, 7)"),
        tutor("Answer: **F = z + xy**. Check: the term z is 4 minterms at once. The canonical sum needs 5 terms of 3 variables, here it's just 2 terms.")),

    slide("Problem 1(2) · 4 variables",
        km("wxyz", [1, 4, 5, 6, 7, 9, 14, 15], [], [
            ("x'y'z", "Start with the hardest: cell **9**. Its only 1 neighbor is 1 (8, 11, 13 are 0). So the group {1, 9}: x = 0, y = 0, z = 1 → **x'y'z**."),
            ("w'x", "Row **wx = 01** is all 1s: 4, 5, 7, 6. A 4-cell group → **w'x**."),
            ("xy", "Cells 14 and 15 aren't covered yet. Join them with 6 and 7 above: a 2×2 square, x = 1, y = 1 → **xy**.")],
           "F(w,x,y,z) = Σ(1, 4, 5, 6, 7, 9, 14, 15)"),
        trap("Don't make the group {1, 5} for cell 1. Cell 5 is already covered by w'x, and cell 9 still needs its own group. Start with the cell that has **the fewest choices**.")),

    section("Problem 2: with don't cares", "d = an input combination that never happens, so its value is free."),

    slide("What is a don't care?",
        md("""
        **d** means \"whatever\": treat it as **1** if it makes a group bigger, treat it as **0** if it's not needed.

        Example: a BCD input only goes 0–9, so the combinations 10–15 never appear. The output there is up to us.
        """),
        cards(("Allowed", "put a d in a group to make it 4 or 8 cells"),
              ("Not required", "a d doesn't have to be covered. Only the 1s **must** be"),
              ("Don't", "make a group that holds **only d's**. That adds a term for nothing"))),

    slide("Problem 2(1)",
        km("wxyz", [0, 1, 2, 8, 11], [3, 9, 15], [
            ("w'x'", "Row **wx = 00**: 0, 1, 2 are 1, and **3 = d**. Treat d as 1 → a 4-cell group → **w'x'**."),
            ("x'y'", "Cell 8: join it with 0, 1, 9 (**9 = d**). A 2×2 square wrapping top to bottom: x = 0, y = 0 → **x'y'**."),
            ("x'z", "Cell 11: join it with 1, 3, 9 (3 and 9 = d). x = 0, z = 1 → **x'z**. The d at 15 isn't used, that's fine.")],
           "F = Σ(0, 1, 2, 8, 11) + d(3, 9, 15)"),
        tutor("Answer: **F = w'x' + x'y' + x'z**. Without the d's, cell 11 could only be a 1-cell group (wx'yz, 4 literals). With them it's x'z, just 2 literals.")),

    slide("Problem 2(2)",
        km("ABCD", [1, 5, 12, 13, 14, 15], [7, 9], [
            ("AB", "Row **AB = 11**: 12, 13, 15, 14 are all 1 → **AB**."),
            ("C'D", "Column **CD = 01**: 1, 5, 13 are 1, and **9 = d**. Treat 9 as 1 → a full column → **C'D**. The d at 7 isn't needed.")],
           "F = Σ(1, 5, 12, 13, 14, 15) + d(7, 9)"),
        trap("Without the d at 9, cell 1 can only join 5 → A'C'D (3 literals). The answer is still correct, but **not minimal**, and the question asks for minimal.")),

    slide("Try it yourself",
        md("Click a cell to fill it: empty → 1 → d → empty. The map shows its minimal answer right away. Enter a homework or practice problem below to check your work."),
        demo("kmap")),

    slide("Summary",
        cards(("Order", "00, 01, **11, 10**. Cell numbers 0 1 3 2 / 4 5 7 6 / 12 13 15 14 / 8 9 11 10"),
              ("Groups", "1/2/4/8 cells, rectangles, may wrap around the edges, as big as possible, as few as possible"),
              ("Term", "the variables that **stay fixed** in the group. 1 → plain, 0 → with '"),
              ("Don't care", "use it if it makes a group bigger, it doesn't have to be covered")),
        md("""
        | Homework | Minimal answer |
        |---|---|
        | 1(1) | F = z + xy |
        | 1(2) | F = w'x + xy + x'y'z |
        | 2(1) | F = w'x' + x'y' + x'z |
        | 2(2) | F = AB + C'D |
        """)),

    section("Practice: new maps", "Draw the map on paper, make the groups, then pick. You can also check on the \"Try it yourself\" slide."),

    slide("Practice 1 · 3 variables",
        kmap_quiz("The minimal form of **F(x,y,z) = Σ(0, 2, 4, 5, 6)** is…", "xyz", [0, 2, 4, 5, 6], [],
                  ["z' + xy'", "x'z' + xz' + xy'", "z' + xy", "x' + y'z'"],
                  "Cells 0, 2, 4, 6 = every cell with **z = 0** (columns 00 and 10, wrapping around the edge) → **z'**. Cell 5 is left: join it with 4 → x = 1, y = 0 → **xy'**. The second option is the right function but **not minimal**.")),

    slide("Practice 2 · the four corners",
        kmap_quiz("The minimal form of **F(w,x,y,z) = Σ(0, 2, 5, 7, 8, 10, 13, 15)** is…", "wxyz", [0, 2, 5, 7, 8, 10, 13, 15], [],
                  ["x'z' + xz", "w'x'z' + wx'z' + xz", "x'z + xz'", "y'z' + yz"],
                  "The four corners 0, 2, 8, 10 are one group (the map wraps like a donut) → **x'z'**. The middle 5, 7, 13, 15 → **xz**.")),

    slide("Practice 3 · with don't cares",
        kmap_quiz("The minimal form of **F(w,x,y,z) = Σ(2, 3, 7, 9, 11, 13) + d(1, 10, 15)** is…", "wxyz", [2, 3, 7, 9, 11, 13], [1, 10, 15],
                  ["yz + x'y + wz", "w'yz + x'yz' + wx'z + wxy'z", "x'y + wz", "yz + x'z + wz"],
                  "{3, 7, 11, 15} → **yz** (15 = d). {2, 3, 10, 11} → **x'y** (10 = d). {9, 11, 13, 15} → **wz**. The last option is wrong: x'z covers cell 1 (a d, fine) but doesn't cover cell 2.")),

    slide("Practice 4 · edge columns",
        kmap_quiz("The minimal form of **F(A,B,C,D) = Σ(0, 3, 4, 7, 8, 12) + d(11, 15)** is…", "ABCD", [0, 3, 4, 7, 8, 12], [11, 15],
                  ["C'D' + CD", "C'D' + A'CD", "A'C'D' + CD", "D' + CD"],
                  "Column **CD = 00** is full (0, 4, 12, 8) → **C'D'**. Column **CD = 11**: 3, 7 plus the d's 15, 11 → full → **CD**. Without the d's it would be A'CD, longer.")),

    slide("Practice 5 · the rules",
        quiz("Which group is **allowed** in a 4-variable K-map?",
             ["Cells 0, 1, 3 (three in a row)", "Cells 0 and 5 (diagonal)", "Cells 0, 2, 8, 10 (the four corners)", "Cells 1, 2 (neighbors in columns 01 and 10)"], 2,
             "The four corners connect around the left-right **and** top-bottom edges → a 4-cell group, valid (x'z'). 3-cell groups aren't allowed, diagonals aren't neighbors, and columns 01 and 10 aren't next to each other (they differ in 2 bits).")),
]
