"""Figures for the beginner explanations in lessons/*.txt (see lessons.py). Colours come from index.html's classes."""
import math
from dslib import _save, _t


class Fig:
    def __init__(self, w, h):
        self.w, self.h, self.back, self.front = w, h, [], []

    def text(self, x, y, s, cls="t", size=14):
        self.front.append(_t(x, y, s, cls, size))

    def box(self, x, y, w, h, s="", cls="box", size=14, rx=0):
        self.front.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="{cls}"/>')
        if s != "":
            self.text(x + w / 2, y + h / 2 + 5, s, size=size)

    def row(self, x, y, cells, w=40, h=34, mark=(), idx=False):
        for i, c in enumerate(cells):
            self.box(x + i * w, y, w, h, c, "box found" if i in mark else "box empty" if c == "" else "box")
            if idx:
                self.text(x + i * w + w / 2, y - 6, i, "m", 12)

    def line(self, x1, y1, x2, y2, cls="edge"):
        self.back.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="{cls}"/>')

    def arrow(self, x1, y1, x2, y2):
        a = math.atan2(y2 - y1, x2 - x1)
        bx, by = x2 - 8 * math.cos(a), y2 - 8 * math.sin(a)
        self.line(x1, y1, bx, by, "hl")
        dx, dy = 4.5 * math.sin(a), -4.5 * math.cos(a)
        self.back.append(f'<path d="M{x2:.1f},{y2:.1f} L{bx + dx:.1f},{by + dy:.1f} L{bx - dx:.1f},{by - dy:.1f} z" class="ahead"/>')

    def node(self, x, y, s, r=16, cls="node"):
        if cls == "leaf":
            self.front.append(f'<circle cx="{x}" cy="{y}" r="{r}" class="box found"/>')
        else:
            self.front.append(f'<circle cx="{x}" cy="{y}" r="{r}" class="{cls}"/>')
        self.text(x, y + 5, s)

    def link(self, a, b, arrow=False, r=17):
        """An edge between two node centres, stopping at the circles."""
        d = math.hypot(b[0] - a[0], b[1] - a[1])
        ux, uy = (b[0] - a[0]) / d, (b[1] - a[1]) / d
        p = (a[0] + ux * r, a[1] + uy * r, b[0] - ux * r, b[1] - uy * r)
        self.arrow(*p) if arrow else self.line(*p)

    def tree(self, pos, edges, leaves=()):
        for a, b in edges:
            self.link(pos[a], pos[b])
        for k, (x, y) in pos.items():
            self.node(x, y, k, cls="leaf" if k in leaves else "node")

    def save(self, name):
        _save(name, self.w, self.h, "".join(self.back + self.front))


# Keep every figure at most 340 wide: index.html shows a figure at no less than 0.85× its width, so 340 still fits a
# 360 px phone without scrolling sideways. Too much for one row? Stack it.
def figures():
    f = Fig(337, 200)
    un = ["Eka", "Budi", "Gita", "Ani", "Dewi", "Fajar", "Citra"]
    f.row(11, 34, un, w=45, mark=(6,))
    for i in range(7):
        f.text(11 + 45 * i + 22, 88, i + 1, "m", 13)
    f.row(11, 134, sorted(un), w=45, mark=(2,))
    for i, k in ((3, 1), (1, 2), (2, 3)):
        f.text(11 + 45 * i + 22, 188, k, "m", 13)
    f.save("contacts")

    f = Fig(340, 176)
    f.box(50, 12, 240, 40, "List: insert, remove, next", rx=8)
    f.line(110, 52, 74, 104); f.line(230, 52, 262, 104)
    f.row(8, 104, ["A", "B", "C", ""], w=32)
    f.text(72, 162, "AList (array)", "m", 13)
    for i, c in enumerate("ABC"):
        f.box(188 + i * 56, 104, 32, 34, c)
        if i < 2:
            f.arrow(220 + i * 56, 121, 244 + i * 56, 121)
    f.text(260, 162, "LList (linked list)", "m", 13)
    f.save("adt")

    f = Fig(340, 196)
    for i, (l, r) in enumerate((("4! = 4 × 3!", "= 24"), ("3! = 3 × 2!", "= 6"), ("2! = 2 × 1!", "= 2"), ("1!", "= 1"))):
        f.box(8 + i * 38, 10 + i * 46, 150, 32, l, "box found" if i == 3 else "box", rx=6)
        f.text(8 + i * 38 + 180, 31 + i * 46, r)
        if i:
            f.arrow(28 + i * 38 - 8, 42 + (i - 1) * 46, 28 + i * 38 - 8, 56 + (i - 1) * 46)
    f.save("recursion")

    f = Fig(230, 212)
    for i in range(5):
        f.text(60 + i * 32, 20, f"j={i + 1}", "m", 12)
        f.text(22, 49 + i * 32, f"i={i + 1}", "m", 12)
        for j in range(5):
            f.box(44 + j * 32, 28 + i * 32, 32, 32, cls="cell on")
    f.text(124, 206, "5 × 5 = 25", "t", 14)
    f.save("nested-grid")

    f = Fig(330, 170)
    f.row(20, 26, ["K", 8, 3, 9, 1, 6, 4], mark=(0,), idx=True)
    f.text(316, 48, 1)
    f.row(20, 110, [5, 8, 3, 9, 1, 6, "K"], mark=(6,), idx=True)
    f.text(316, 132, 7)
    f.save("search-cases")

    f = Fig(330, 190)
    f.row(30, 26, [10, 20, 30, 40, ""], w=54, idx=True)
    for k, i in ((3, 1), (2, 2), (1, 3)):
        x = 30 + 54 * i + 27
        f.arrow(x, 62, x + 54, 120)
        f.text(x + 14, 98, k, "m", 13)
    f.row(30, 122, [10, 15, 20, 30, 40], w=54, mark=(1,))
    f.save("alist-shift")

    def lnode(f, x, y, s, null=False, cls="box"):
        f.box(x, y, 34, 32, s, cls)
        f.box(x + 34, y, 22, 32, cls=cls)
        if null:
            f.front.append(f'<line x1="{x + 34}" y1="{y + 32}" x2="{x + 56}" y2="{y}" class="edge"/>')

    f = Fig(300, 150)
    f.text(34, 36, "head", "m", 13); f.arrow(54, 31, 84, 31); lnode(f, 84, 15, "H", True)
    f.text(34, 111, "head", "m", 13); f.arrow(54, 106, 84, 106); lnode(f, 84, 90, "H")
    f.arrow(129, 106, 178, 106); lnode(f, 178, 90, 7, True, "box found")
    f.save("linked-header")

    f = Fig(340, 134)
    f.row(20, 16, ["A", "B", "C", "", "", "", "", ""], w=38)
    for i, c in enumerate("ABC"):
        lnode(f, 20 + i * 92, 84, c, i == 2)
        if i < 2:
            f.arrow(65 + i * 92, 100, 112 + i * 92, 100)
    f.save("array-vs-linked")

    f = Fig(320, 176)
    f.text(44, 36, "list", "m", 13); lnode(f, 80, 15, "A"); lnode(f, 230, 15, "C", True)
    f.arrow(125, 31, 230, 31)
    lnode(f, 155, 106, "B", True, "box found"); f.text(52, 127, "freelist", "m", 13); f.arrow(80, 122, 155, 122)
    f.arrow(183, 40, 183, 104); f.text(221, 84, "remove", "m", 13)
    f.save("freelist")

    f = Fig(340, 196)
    f.box(12, 24, 60, 40, "A", rx=6); f.box(268, 24, 60, 40, "B", rx=6); f.box(140, 130, 60, 40, "N", "box found", rx=6)
    f.line(72, 44, 268, 44, "edge"); f.text(170, 36, "A → B", "m", 12)
    f.arrow(286, 64, 200, 142); f.text(230, 98, 1)
    f.arrow(200, 162, 312, 64); f.text(276, 122, 2)
    f.arrow(140, 162, 28, 64); f.text(64, 122, 3)
    f.arrow(54, 64, 140, 142); f.text(110, 98, 4)
    f.save("doubly")

    f = Fig(330, 116)
    for x0, cells, rear in ((8, ["", "", "", ""], 3), (178, ["A", "B", "C", ""], 2)):
        f.row(x0, 30, cells, w=36, idx=True)
        f.text(x0 + 18, 82, "front", "m", 12)
        f.text(x0 + 36 * rear + 18, 98, "rear", "m", 12)
    f.save("queue-full")

    f = Fig(330, 190)
    f.tree({"A": (130, 26), "B": (70, 90), "C": (190, 90), "D": (34, 154)}, ("AB", "AC", "BD"), "CD")
    for i in range(3):
        f.text(286, 31 + 64 * i, f"level {i}", "m", 13)
    f.save("tree-terms")

    f = Fig(340, 150)
    P = [(52, 20), (25, 72), (79, 72), (12, 124), (38, 124), (66, 124), (92, 124)]
    for x0, use in ((0, (0, 1, 2, 5, 6)), (118, (0, 1, 2, 3, 4, 5)), (236, range(7))):
        pos = {i: (P[i][0] + x0, P[i][1]) for i in use}
        for i in use:
            if i:
                f.link(pos[(i - 1) // 2], pos[i], r=12)
        for n, i in enumerate(use):
            f.node(*pos[i], "ABCDEFG"[n], r=11.5)
    f.save("full-complete")

    f = Fig(230, 180)
    f.tree({"A": (130, 24), "B": (80, 84), "C": (180, 84), "D": (40, 144), "E": (120, 144)}, ("AB", "AC", "BD", "BE"), "CDE")
    f.save("n0n2")

    f = Fig(300, 262)
    pos = {"A": (150, 30), "B": (80, 94), "C": (220, 94), "D": (45, 158), "E": (115, 158), "F": (185, 158)}
    f.tree(pos, ("AB", "AC", "BD", "BE", "CF"))
    for i, (x, y) in enumerate(pos.values()):
        f.text(x + 26, y - 8, i, "m", 12)
    f.row(30, 216, "ABCDEF", idx=True)
    f.save("tree-array")

    f = Fig(230, 240)
    f.tree({"A": (140, 24), "B": (80, 84), "F": (200, 84), "D": (40, 144), "C": (120, 144), "E": (160, 206)},
           ("AB", "AF", "BD", "BC", "CE"))
    f.save("rebuild")

    f = Fig(230, 262)
    f.row(35, 26, ["−1", 0, 0, 1], idx=True)
    f.tree({"0": (115, 100), "1": (70, 162), "2": (160, 162), "3": (40, 224)}, ("01", "02", "13"))
    f.save("parent-array")

    f = Fig(330, 330)
    f.tree({"0": (52, 40), "1": (22, 100), "2": (82, 100), "3": (130, 40), "4": (130, 100)}, ("01", "02", "34"))
    f.tree({"0": (258, 40), "1": (210, 100), "2": (258, 100), "3": (306, 100), "4": (306, 160)}, ("01", "02", "03", "34"))
    f.tree({"0": (165, 226), "1": (90, 290), "2": (140, 290), "3": (190, 290), "4": (240, 290)}, ("01", "02", "03", "04"))
    for x, y, k in ((91, 18, 1), (258, 18, 2), (165, 202, 3)):
        f.text(x, y, k, "m", 13)
    f.save("union-find")

    f = Fig(300, 180)
    f.tree({"R": (160, 24), "A": (100, 84), "B": (230, 84), "C": (50, 144), "D": (100, 144), "E": (150, 144), "F": (230, 144)},
           ("RA", "RB", "AC", "AD", "AE", "BF"))
    f.save("seq-tree")

    f = Fig(340, 290)
    f.row(90, 12, [38, 27, 43, 3])
    f.row(40, 72, [38, 27]); f.row(220, 72, [43, 3])
    for x, v in ((25, 38), (105, 27), (205, 43), (285, 3)):
        f.box(x, 132, 40, 34, v)
    f.row(40, 192, [27, 38]); f.row(220, 192, [3, 43])
    f.row(90, 250, [3, 27, 38, 43], mark=range(4))
    for p in ((130, 46, 80, 72), (210, 46, 260, 72), (62, 106, 45, 132), (98, 106, 125, 132), (242, 106, 225, 132), (278, 106, 305, 132),
              (45, 166, 62, 192), (125, 166, 98, 192), (225, 166, 242, 192), (305, 166, 278, 192), (80, 226, 130, 250), (260, 226, 210, 250)):
        f.line(*p)
    f.save("merge-tree")

    f = Fig(336, 316)
    for y0, title, w, bins, slots, order in (
            (0, "1", 40, {2: "22", 3: "13", 5: "15", 7: "27"}, 8, "22  13  15  27"),
            (164, "2", 80, {1: "13 15", 2: "22 27"}, 3, "13  15  22  27")):
        x0 = 168 - w * slots / 2
        for b in range(slots):
            f.box(x0 + b * w, y0 + 30, w, 44, bins.get(b, ""), "box" if b in bins else "box empty")
            f.text(x0 + b * w + w / 2, y0 + 92, b, "m", 12)
        f.text(168, y0 + 18, title, "m", 14)
        f.text(168, y0 + 124, "→  " + order, "t", 15)
    f.save("radix")

    f = Fig(340, 270)
    q = {"a<b?": (164, 26), "b<c?": (76, 94), " a<c?": (242, 94), "a<c? ": (117, 162), "b<c? ": (278, 162)}
    lv = {"abc": (33, 162), "acb": (88, 232), "cab": (147, 232), "bac": (207, 162), "bca": (248, 232), "cba": (307, 232)}
    al = {**q, **lv}
    for p, y, n in (("a<b?", "b<c?", " a<c?"), ("b<c?", "abc", "a<c? "), ("a<c? ", "acb", "cab"), (" a<c?", "bac", "b<c? "), ("b<c? ", "bca", "cba")):
        for c, s in ((y, "✓"), (n, "✗")):
            f.line(al[p][0], al[p][1] + 14, al[c][0], al[c][1] - 14)
            f.text((al[p][0] + al[c][0]) / 2 + (-11 if c == y else 11), (al[p][1] + al[c][1]) / 2 + 2, s, "m", 13)
    for k, (x, y) in al.items():
        leaf = k in lv
        f.box(x - 27, y - 14, 54, 28, "<".join(k) if leaf else k.strip(), "box found" if leaf else "box", 12, 6)
    f.save("decision-tree")

    f = Fig(338, 282)
    A, B = "0011010100010100", "0101010101010101"
    C = "".join("1" if x == y == "1" else "0" for x, y in zip(A, B))
    assert C == "0001010100010100"
    for i in range(16):
        x, y = 66 + i % 8 * 33, 24 + i // 8 * 142
        f.text(x + 16.5, y - 6, i, "m", 12)
        for r, bits in enumerate((A, B, C)):
            on = bits[i] == "1"
            f.box(x, y + r * 38, 33, 30, bits[i], ("box found" if r == 2 else "cell on") if on else "box")
            if i % 8 == 0:
                f.text(32, y + 20 + r * 38, ("prime", "odd", "AND")[r], "m", 13)
    f.save("bitvec")

    f = Fig(340, 90)
    f.box(6, 24, 52, 38, 2024, rx=6); f.arrow(58, 43, 80, 43)
    f.box(80, 24, 106, 38, "h: 2024 % 128", rx=18, size=13); f.arrow(186, 43, 208, 43)
    f.row(208, 26, ["", 2024, ""], w=42, mark=(1,))
    for i, s in enumerate((103, 104, 105)):
        f.text(229 + i * 42, 80, s, "m", 12)
    f.save("hash-idea")

    f = Fig(320, 176)
    for i in range(5):
        y = 14 + i * 30
        f.text(20, y + 20, i, "m", 12); f.text(212, y + 20, i, "m", 12)
        f.box(34, y, 44, 30, "", "box" if i == 2 else "box empty")
        v = {2: 12, 3: 22}.get(i, "")
        f.box(226, y, 60, 30, v, "box found" if v == 22 else "box" if v else "box empty")
    f.arrow(56, 89, 94, 89); f.box(94, 75, 36, 28, 12); f.arrow(130, 89, 152, 89); f.box(152, 75, 36, 28, 22, "box found")
    f.front.append('<path d="M290,89 C318,92 318,116 298,119" fill="none" class="hl"/><path d="M289,119 L299,114 L299,124 z" class="ahead"/>')
    f.save("open-closed")

    f = Fig(340, 160)
    rec = [("R1", "2024001  CS"), ("R2", "2024002  Math"), ("R3", "2024003  CS")]
    for i, (r, s) in enumerate(rec):
        y = 24 + i * 40
        f.box(4, y, 60, 30, 2024001 + i, size=12); f.arrow(64, y + 15, 86, y + 15)
        f.text(97, y + 20, r, "m", 12); f.box(109, y, 104, 30, s, size=13)
    f.box(282, 24, 54, 30, "CS", size=13); f.box(282, 84, 54, 30, "Math", size=13)
    f.arrow(282, 36, 215, 36); f.arrow(282, 48, 215, 116); f.arrow(282, 98, 215, 80)
    f.text(34, 14, "ID", "m", 12); f.text(309, 14, "major", "m", 12)
    f.save("index-idea")

    f = Fig(340, 272)
    f.tree({str(i + 1): (20 + i * 34, 26 + i * 54) for i in range(5)}, ("12", "23", "34", "45"))
    f.tree({"3": (252, 26), "1": (208, 86), "4": (296, 86), "2 ": (234, 146), "5 ": (318, 146)},
           (("3", "1"), ("3", "4"), ("1", "2 "), ("4", "5 ")))
    f.save("bst-chain")

    f = Fig(340, 150)
    f.box(120, 14, 50, 34, 23); f.box(170, 14, 50, 34, 30)
    for x, x2, s in ((124, 56, "K < 23"), (170, 170, "23 < K < 30"), (216, 284, "K > 30")):
        f.line(x, 48, x2, 100); f.box(x2 - 52, 100, 104, 34, s, "box found" if "<" in s and s.count("<") == 2 else "box", 13, 6)
    f.save("tt-node")

    f = Fig(340, 150)
    for i, k in enumerate((18, 33, 52)):
        f.box(104 + i * 44, 14, 44, 32, k)
    x = 4
    for i, leaf in enumerate(([10, 12, 15], [18, 21, 30], [33, 45, 48, 50], [52, 60, 72])):
        f.line(104 + i * 44, 46, x + 11 * len(leaf), 94)
        for j, k in enumerate(leaf):
            f.box(x + j * 22, 94, 22, 32, k, "box found" if 30 <= k <= 50 else "box", 12)
        x += 22 * len(leaf)
        if i < 3:
            f.arrow(x, 110, x + 15, 110)
        x += 15
    f.save("bplus-idea")

    f = Fig(340, 150)
    p = {"A": (18, 110), "B": (55, 34), "C": (92, 110)}
    f.tree(p, ("AB", "BC"))
    q = {k: (x + 115, y) for k, (x, y) in p.items()}
    for a, b in ("AB", "BC", "CA"):
        f.link(q[a], q[b], True)
    f.tree(q, ())
    r = {k: (x + 230, y) for k, (x, y) in p.items()}
    f.tree(r, ("AB", "BC", "AC"))
    for x, y, s in ((256, 68, 5), (314, 68, 8), (285, 130, 3)):
        f.text(x, y, s, "t", 15)
    f.save("graph-terms")

    f = Fig(320, 356)
    f.tree({"A": (34, 60), "B": (100, 24), "C": (100, 100), "D": (34, 140)}, ("AB", "AC"))
    adj = {"A": "BC", "B": "A", "C": "A", "D": ""}
    for i, r in enumerate("ABCD"):
        f.text(202 + i * 32, 22, r, "m", 13); f.text(174, 49 + i * 32, r, "m", 13)
        for j, c in enumerate("ABCD"):
            on = c in adj[r]
            f.box(186 + j * 32, 28 + i * 32, 32, 32, 1 if on else 0, "box found" if on else "box", 13)
        f.box(80, 196 + i * 38, 32, 30, r)
        for k, c in enumerate(adj[r]):
            f.arrow(112 + k * 58, 211 + i * 38, 138 + k * 58, 211 + i * 38)
            f.box(138 + k * 58, 196 + i * 38, 32, 30, c, "box found")
    f.save("adjacency")

    f = Fig(300, 160)
    p = {"a": (34, 80), "b": (140, 30), "c": (140, 130), "d": (250, 80)}
    for a, b in ("ab", "ac", "bd", "cd"):
        f.link(p[a], p[b], True)
    f.tree(p, ())
    f.save("topo")
