from hwlib import P, part, SET

INTRO = ("The questions and final answers match the lecturer's official solutions (Digital Logic Homework.pdf). "
         "Pictures marked “official” are cut from that file, and lines starting with “Lecturer's solution” copy its steps. "
         "The other step-by-step explanations were added for this site; every result was checked in code (truth tables, an exact K-map minimizer, simulation).")

PS1 = SET("ps1", "PS1 · Number system conversions (Ch 2)", "Digital Logic homework for Sep. 4", [
  P(1, "Perform the following number system conversions.", [
    part("(a)", r"$1101011_2 = ?_{16}$", r"$\mathrm{6B}_{16}$",
      r"Group 4 bits from the right: $110\;1011 \to 0110\;1011 = \mathrm{6\;B}$.", "Binary ↔ hex: groups of 4 bits, because $16 = 2^4$."),
    part("(b)", r"$174003_8 = ?_2$", r"$1111100000000011_2$",
      r"Replace each octal digit by 3 bits: $1 \to 001,\ 7 \to 111,\ 4 \to 100,\ 0 \to 000,\ 0 \to 000,\ 3 \to 011$, giving $001\,111\,100\,000\,000\,011$. Drop the leading zeros.",
      "Octal → binary: one digit = 3 bits, because $8 = 2^3$."),
    part("(c)", r"$10100.1101_2 = ?_{16}$", r"$\mathrm{14.D}_{16}$",
      r"Group outward from the point. Whole part: $1\;0100 \to 0001\;0100 = 14$. Fraction: $1101 = \mathrm{D}$.", "Group from the radix point, padding with zeros at the outer ends."),
    part("(d)", r"$\mathrm{F3A5}_{16} = ?_2$", r"$1111001110100101_2$",
      r"$\mathrm{F} \to 1111,\ 3 \to 0011,\ \mathrm{A} \to 1010,\ 5 \to 0101$.", "Hex → binary: one digit = 4 bits."),
    part("(e)", r"$101111.0111_2 = ?_8$", r"$57.34_8$",
      r"Whole part: $101\;111 = 5\;7$. Fraction: $011\;1\underline{00} = 3\;4$ (pad with zeros on the RIGHT of a fraction). Check: $57.34_8 = 47 + \frac38 + \frac4{64} = 47.4375 = 101111.0111_2$.",
      "Binary → octal: groups of 3 bits from the point."),
    part("(f)", r"$\mathrm{15C.38}_{16} = ?_2$", r"$101011100.00111_2$",
      r"$1 \to 0001,\ 5 \to 0101,\ \mathrm{C} \to 1100\ .\ 3 \to 0011,\ 8 \to 1000$, so $0001\,0101\,1100.0011\,1000$. Drop the leading and trailing zeros.",
      "Hex → binary digit by digit."),
  ]),
  P(2, "Convert the following numbers into decimal.", [
    part("(a)", r"$1101011_2$", r"$107$", r"$64 + 32 + 8 + 2 + 1 = 107$.", "Radix $r$ → decimal: multiply each digit by its weight $r^i$ and add."),
    part("(b)", r"$174003_8$", r"$63491$",
      r"$1\cdot8^5 + 7\cdot8^4 + 4\cdot8^3 + 0 + 0 + 3 = 32768 + 28672 + 2048 + 3 = 63491$.", "Weights are powers of 8."),
    part("(c)", r"$10100.1101_2$", r"$20.8125$",
      r"Whole: $16 + 4 = 20$. Fraction: $\frac12 + \frac14 + \frac1{16} = 0.8125$.", "Digits after the point have weights $2^{-1}, 2^{-2}, \ldots$"),
    part("(d)", r"$\mathrm{F3A5}_{16}$", r"$62373$",
      r"$15\cdot4096 + 3\cdot256 + 10\cdot16 + 5 = 61440 + 768 + 160 + 5 = 62373$.", r"Weights are powers of 16; $\mathrm{A} = 10$, $\mathrm{F} = 15$."),
    part("(e)", r"$12010_3$", r"$138$",
      r"$1\cdot81 + 2\cdot27 + 0\cdot9 + 1\cdot3 + 0 = 81 + 54 + 3 = 138$. (The handout prints this as “120103”: the subscript 3 was lost.)",
      "Same rule for any radix, here $r = 3$."),
    part("(f)", r"$\mathrm{15C.38}_{16}$", r"$348.21875$",
      r"Whole: $1\cdot256 + 5\cdot16 + 12 = 348$. Fraction: $\frac3{16} + \frac8{256} = 0.1875 + 0.03125 = 0.21875$.", "Negative powers of 16 after the point."),
  ]),
], intro=INTRO)

PS2 = SET("ps2", "PS2 · Switching algebra and canonical sums (Ch 4)", "Digital Logic homework for Sep. 11", [
  P(1, "Prove the following equations using switching algebra.", [
    part("(a)", r"$BC + D + D'(B' + C')(AD + B) = B + D$", "Proved: both sides equal $B + D$.",
      r"First, $D'(AD + B) = AD'D + BD' = BD'$ (since $D'D = 0$). The last term becomes $BD'(B' + C') = BB'D' + BC'D' = BC'D'$. "
      r"So the left side is $BC + D + BC'D'$. Now $D + D'(BC') = D + BC'$ (theorem $X + X'Y = X + Y$). "
      r"Then $BC + BC' + D = B(C + C') + D = B + D$. ∎ "
      r"**Lecturer's solution:** $BC + D + (B' + C')BD' = BC + D + BC'D' = B(C + C'D') + D = B(C + D') + D = BC + BD' + D = BC + B + D = B + D$.",
      "Expand the product, kill terms with $XX' = 0$, then combine with $X + X'Y = X + Y$ and $XY + XY' = X$."),
    part("(b)", r"$AB + A'C + (B' + C')D = AB + A'C + D$", "Proved.",
      r"By DeMorgan, $(B' + C') = (BC)'$. By consensus, $AB + A'C = AB + A'C + BC$, so the left side is $AB + A'C + BC + (BC)'D$. "
      r"Since $X + X'D = X + D$ with $X = BC$: $= AB + A'C + BC + D$. Remove the consensus term $BC$ again: $= AB + A'C + D$. ∎ "
      r"**Lecturer's solution:** $= AB + A'C + BC + B'D + C'D = AB + A'C + BC + B'D + CD + C'D = AB + A'C + BC + B'D + D = AB + A'C + D$ (add consensus terms $BC$ and $CD$, then $CD + C'D = D$ swallows $B'D$, and $BC$ is the consensus of $AB, A'C$).",
      "Add a consensus term to create an $X + X'Y$ pattern, then remove it again."),
  ]),
  P(2, "Use switching-algebra theorems to simplify each function.", [
    part("(a)", r"$F = A + ABC + AB'C' + CB + C'B'$", r"$F = A + BC + B'C'$  (that is, $A + (B \oplus C)'$)",
      r"Covering ($X + XY = X$): $A + ABC + AB'C' = A$. What's left is $A + BC + B'C'$, and $BC + B'C'$ is the XNOR of $B$ and $C$. "
      r"**Lecturer's solution:** $F = A(1 + BC + B'C') + CB + C'B' = A + BC + B'C'$.",
      "Covering removes every term that already contains $A$."),
    part("(b)", r"$F = (AB + A'B' + A'B + AB')'$", r"$F = 0$",
      r"$AB + AB' = A$ and $A'B + A'B' = A'$, so the inside is $A + A' = 1$ and $F = 1' = 0$. (The four terms are all four minterms of $A, B$.)",
      "Combining theorem $XY + XY' = X$, then $X + X' = 1$."),
  ]),
  P(3, "Write the canonical sum from the shorthand.", [
    part("(1)", r"$F = \Sigma_{X,Y}(1, 2)$", r"$F = X'Y + XY'$  $(= X \oplus Y)$",
      r"Row 1 = 01 → $X'Y$; row 2 = 10 → $XY'$.", "Write each row number in binary; complement the variables that are 0."),
    part("(2)", r"$F = \Sigma_{A,B,C}(1, 2, 4, 6)$", r"$F = A'B'C + A'BC' + AB'C' + ABC'$",
      r"$1 = 001 \to A'B'C$, $2 = 010 \to A'BC'$, $4 = 100 \to AB'C'$, $6 = 110 \to ABC'$. "
      r"(Not asked, but it simplifies to $A'B'C + BC' + AC'$.)",
      "Canonical sum = OR of the minterms, each containing every variable."),
  ]),
], intro=INTRO)

PS3 = SET("ps3", "PS3 · Karnaugh maps (Ch 4)", "Digital Logic homework for Sep. 18", [
  P(1, "Use Karnaugh maps to find a minimal sum of products.", [
    part("(a)", r"$F = \Sigma_{x,y,z}(1, 3, 5, 6, 7)$", r"$F = z + xy$",
      r"Cells 1, 3, 5, 7 all have $z = 1$: one group of 4 → $z$. Cell 6 (110) pairs with 7 (111) → $xy$. Two groups cover every 1.",
      "Make each group as large as possible (a power of 2), and use as few groups as possible.", fig="homework/img/ps3-1a-official.png"),
    part("(b)", r"$F = \Sigma_{w,x,y,z}(1, 4, 5, 6, 7, 9, 14, 15)$", r"$F = w'x + xy + x'y'z$",
      r"4, 5, 6, 7 (row $w'x$) → $w'x$. 6, 7, 14, 15 (column $xy$) → $xy$. 1 (0001) and 9 (1001) differ only in $w$ → $x'y'z$. "
      r"The exact minimizer confirms this is the only minimal sum (3 terms, 7 literals).",
      "Look for the groups of 4 first; then cover the leftovers with the largest group that contains them.", fig="homework/img/ps3-1b-official.png"),
  ]),
  P(2, "Use Karnaugh maps to find a minimal sum of products; d(…) are don't-cares.", [
    part("(a)", r"$F = \Sigma_{w,x,y,z}(0, 1, 2, 8, 11) + d(3, 9, 15)$", r"$F = x'y' + w'x' + x'z$",
      r"$0, 1, 8, 9_d \to x'y'$ (group of 4 using $d$9). $0, 1, 2, 3_d \to w'x'$. "
      r"$1, 3_d, 9_d, 11 \to x'z$ (the only way to put 11 in a group of 4). $d$15 is not needed.",
      "Use a don't-care only when it makes a group bigger; never cover a group of only d's.", fig="homework/img/ps3-2a-official.png"),
    part("(b)", r"$F = \Sigma_{A,B,C,D}(1, 5, 12, 13, 14, 15) + d(7, 9)$", r"$F = AB + C'D$",
      r"12, 13, 14, 15 → $AB$. $1, 5, 9_d, 13 \to C'D$ (using $d$9). $d$7 is left as 0.",
      "Don't-cares let two groups of 4 replace smaller ones.", fig="homework/img/ps3-2b-official.png"),
  ]),
], intro=INTRO)

PS4_VHDL = r"""library IEEE;
use IEEE.std_logic_1164.all;

entity full_adder is
  port ( X, Y, CIN: in STD_LOGIC;
         S, COUT:   out STD_LOGIC );
end full_adder;

architecture full_adder_s of full_adder is
  signal X_xor_Y, X_CIN, Y_CIN, X_Y: STD_LOGIC;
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
end full_adder_s;"""

PS4 = SET("ps4", "PS4 · Structural VHDL (Ch 5)", "Digital Logic homework for Oct. 9", [
  P(1, "Write a structural VHDL program (entity and architecture) for the full-adder circuit in the figure.", [
    part("", "Write the entity and the structural architecture.",
      "One entity (inputs X, Y, CIN; outputs S, COUT) and an architecture with six component instances U1–U6 matching the figure.",
      "```\n" + PS4_VHDL + "\n```\n"
      "Reading the figure: U1 is an XOR of X and Y (signal X_xor_Y); U2, U3, U4 are ANDs making X_CIN, Y_CIN, X_Y; U5 XORs X_xor_Y with CIN to give S; U6 is a 3-input OR giving COUT. "
      "Each internal wire becomes a signal, and each gate becomes a component instance wired with port map. "
      "XOR2, AND2 and OR3 are library gates (as on the slides with UNISIM); to simulate on your own, give each a one-line entity such as O <= I0 xor I1;. "
      "The code was compiled and simulated for all 8 input rows: S = X ⊕ Y ⊕ CIN and COUT = XY + X·CIN + Y·CIN.",
      "Structural = one component instance per gate in the schematic, one signal per internal wire. The slides' dataflow solution (p60) is the same circuit written with expressions instead.")
  ], fig="homework/img/ps4-p1.png"),
], intro=INTRO)

PS5 = SET("ps5", "PS5 · PLDs and decoders (Ch 6)", "Digital Logic homework for Oct. 23", [
  P(1, r"Simplify and implement with a PLD; draw the circuit in compact representation. $F_1 = A'BCD + AC'D' + B'CD$, $F_2 = A'B + AB' + C'D + CD'$, $F_3 = (A + B + CD)(A' + B + C' + D) + A'B'C'$.", [
    part("(a)", r"Simplify $F_1$.", r"$F_1 = A'CD + B'CD + AC'D'$",
      r"Minterms: $A'BCD = 7$, $AC'D' = 8, 12$, $B'CD = 3, 11$, so $F_1 = \Sigma(3, 7, 8, 11, 12)$. On the K-map, 3 and 7 pair → $A'CD$; 3 and 11 pair → $B'CD$; 8 and 12 pair → $AC'D'$. "
      r"(Algebraically: $A'BCD + B'CD = CD(A'B + B') = CD(A' + B')$, which expands to $A'CD + B'CD$.) "
      r"**Lecturer's solution:** $F_1 = (A'B + B')CD + AC'D' = (A'B + AB' + A'B')CD + AC'D' = (A' + B')CD + AC'D' = A'CD + AC'D' + B'CD$.",
      "K-map on the minterm list; 15 is not in $F_1$, so $CD$ alone can't be used."),
    part("(b)", r"Simplify $F_2$.", r"$F_2 = A'B + AB' + C'D + CD'$  $(= A \oplus B + C \oplus D)$",
      r"It is already minimal: each pair is an XOR, and the K-map (12 ones, zeros only at 0, 3, 12, 15) has no group of 4 or 8, so it needs four groups of 2.",
      "Check minimality with the K-map before 'simplifying' further."),
    part("(c)", r"Simplify $F_3$.", r"$F_3 = B + C' + D$",
      r"Use $(X + B)(Y + B) = B + XY$ with $X = A + CD$, $Y = A' + C' + D$: $XY = AC' + AD + A'CD + CD = AC' + AD + CD$. "
      r"So $F_3 = B + AC' + AD + CD + A'B'C'$. Since $B + B'(A'C') = B + A'C'$: $F_3 = B + AC' + A'C' + AD + CD = B + C' + AD + CD$. "
      r"Then $C' + CD = C' + D$, and $D$ covers $AD$: $F_3 = B + C' + D$. Check: $F_3 = 0$ only for $B = 0, C = 1, D = 0$ (minterms 2 and 10). "
      r"**Lecturer's solution:** multiplying out gives $F_3 = AC' + B + CD + A'B'C'$; then the K-map gives $F_3 = B + C' + D$.",
      "Factor the common $B$ out of the product of sums first, then use $X + X'Y = X + Y$ twice."),
    part("(d)", "Draw the PLA in compact representation.", "4 inputs, 10 product terms, 3 outputs (official figure).",
      r"In the official drawing each vertical line feeding an AND gate is one product term, and a dot on an input line means 'this literal is connected'. Each horizontal line feeding an OR gate is one output, and a dot means 'this term is ORed in'. "
      r"$F_1$ uses $A'CD, B'CD, AC'D'$; $F_2$ uses $A'B, AB', C'D, CD'$; $F_3$ uses the one-literal terms $B, C', D$. No term is shared here, so a PAL would work just as well.",
      "Compact (dot) notation from Ch 6: draw only the connections you keep.", fig="homework/img/ps5-pla-official.png"),
  ]),
  P(2, "Implement each function using a 4-to-16 decoder (active-low outputs, like the 74x154) and NAND gates.", [
    part("(1)", r"$F(A,B,C,D) = \Sigma(0, 4, 5, 8, 12, 13, 14)$", r"One 7-input NAND of $\overline{Y_0}, \overline{Y_4}, \overline{Y_5}, \overline{Y_8}, \overline{Y_{12}}, \overline{Y_{13}}, \overline{Y_{14}}$",
      r"Inputs $A, B, C, D$ drive the decoder's select inputs ($A$ = MSB). Each active-low output $\overline{Y_i}$ is 0 exactly for minterm $i$. "
      r"$F = Y_0 + Y_4 + \cdots + Y_{14} = (\overline{Y_0}\cdot\overline{Y_4}\cdots\overline{Y_{14}})'$ by DeMorgan, which is a NAND of those outputs.",
      "Decoder = minterm generator; OR of active-low lines = NAND.", fig="homework/img/ps5-dec1-official.png"),
    part("(2)", r"$F(A,B,C,D) = A'BCD + AC'D' + B'CD$", r"$F = \Sigma(3, 7, 8, 11, 12)$: a 5-input NAND of $\overline{Y_3}, \overline{Y_7}, \overline{Y_8}, \overline{Y_{11}}, \overline{Y_{12}}$",
      r"First expand to a canonical sum: $A'BCD = 7$; $AC'D' \to 8, 12$; $B'CD \to 3, 11$. Then NAND the matching decoder outputs, exactly as in (1).",
      "Always convert to minterms first; the decoder can't use a simplified form.", fig="homework/img/ps5-dec2-official.png"),
  ]),
], intro=INTRO)

# ---------- PS6–PS8: answers follow the lecturer's official solutions; each one is re-checked below ----------
PS6_F = {0, 4, 5, 8, 12, 13, 14}
def _mux_inputs(sel):
    """For an 8-1 mux with select bits `sel` (indices into ABCD, MSB first), return each data input as 0, 1, v or v'."""
    rest = [k for k in range(4) if k not in sel][0]
    out = []
    for i in range(8):
        vals = []
        for r in (0, 1):
            bits = [0] * 4
            for pos, k in enumerate(sel): bits[k] = i >> (2 - pos) & 1
            bits[rest] = r
            vals.append(int(sum(b << (3 - k) for k, b in enumerate(bits)) in PS6_F))
        v = "ABCD"[rest]
        out.append({(0, 0): "0", (1, 1): "1", (0, 1): v, (1, 0): v + "'"}[tuple(vals)])
    return out
assert _mux_inputs([1, 2, 3]) == ["1", "0", "0", "0", "1", "1", "A", "0"]
assert _mux_inputs([0, 1, 2]) == ["D'", "0", "1", "0", "D'", "0", "1", "D'"]

PS6 = SET("ps6", "PS6 · Multiplexers (Ch 6)", "Digital Logic homework for Oct. 30", [
  P(1, r"Implement the logic function using an 8-1 multiplexer: $F(A,B,C,D) = \Sigma(0, 4, 5, 8, 12, 13, 14)$.", [
    part("(1)", r"Use $B, C, D$ as the address (select) inputs: $A_2A_1A_0 = BCD$.",
      r"$D_0 = D_4 = D_5 = 1$, $D_6 = A$, $D_1 = D_2 = D_3 = D_7 = 0$",
      r"An 8-1 mux gives $Y = \sum_{i=0}^{7} m_i D_i = A_2'A_1'A_0'D_0 + A_2'A_1'A_0D_1 + \cdots + A_2A_1A_0D_7$, where $m_i$ is a minterm of the select inputs. "
      r"With $BCD$ as the address, address $i$ covers two minterms of $F$: $i$ (with $A = 0$) and $i + 8$ (with $A = 1$). "
      r"Address 0: $m_0, m_8$ both in $F$ → $D_0 = 1$. Address 4: $m_4, m_{12}$ → $1$. Address 5: $m_5, m_{13}$ → $1$. "
      r"Address 6: only $m_{14}$ ($A = 1$) → $D_6 = A$. Addresses 1, 2, 3, 7: neither minterm in $F$ → $0$. "
      r"**Lecturer's solution:** $F = B'C'D' + BC'D' + BC'D + ABCD' = B'C'D'\cdot1 + B'C'D\cdot0 + B'CD'\cdot0 + B'CD\cdot0 + BC'D'\cdot1 + BC'D\cdot1 + BCD'\cdot A + BCD\cdot0$; comparing with $Y$ gives the inputs above.",
      "Pick 3 variables as the address. For each address, look at the leftover variable: both minterms in F → 1, neither → 0, only one → that variable or its complement.",
      fig="homework/img/ps6-bcd-official.png"),
    part("(2)", r"(Lecturer's note) Use $A, B, C$ as the address inputs instead.",
      r"$D_0 = D_4 = D_7 = D'$, $D_1 = D_3 = D_5 = 0$, $D_2 = D_6 = 1$",
      r"Now $D$ is the leftover variable, and address $i$ covers minterms $2i$ ($D = 0$) and $2i + 1$ ($D = 1$). "
      r"Address 0: only $m_0$ → $D'$. Address 2: $m_4, m_5$ → $1$. Address 4: only $m_8$ → $D'$. Address 6: $m_{12}, m_{13}$ → $1$. Address 7: only $m_{14}$ → $D'$. The rest → $0$. "
      r"**Lecturer's solution:** $F = A'B'C'\cdot D' + A'B'C\cdot0 + A'BC'\cdot1 + A'BC\cdot0 + AB'C'\cdot D' + AB'C\cdot0 + ABC'\cdot1 + ABC\cdot D'$. "
      r"Both connections are correct: the address choice changes the wiring, not the function.",
      "Same rule; the leftover variable is now D, so the inputs become 0, 1, D or D'.",
      fig="homework/img/ps6-abc-official.png"),
  ]),
], intro=INTRO)

# PS7: D0 = XY, D1 = X', Z = XY·Q0 + Q1. States named by Q0Q1 like the lecturer's table: A = 00, B = 01, C = 10, D = 11.
_NAME = {(0, 0): "A", (0, 1): "B", (1, 0): "C", (1, 1): "D"}
_COLS = [(0, 0), (0, 1), (1, 1), (1, 0)]
_TABLE = {_NAME[(q0, q1)]: [(_NAME[(x & y, 1 - x)], (x & y & q0) | q1) for x, y in _COLS] for q0 in (0, 1) for q1 in (0, 1)}
assert _TABLE == {"A": [("B", 0), ("B", 0), ("C", 0), ("A", 0)], "B": [("B", 1), ("B", 1), ("C", 1), ("A", 1)],
                  "C": [("B", 0), ("B", 0), ("C", 1), ("A", 0)], "D": [("B", 1), ("B", 1), ("C", 1), ("A", 1)]}
assert all(ns != "D" for row in _TABLE.values() for ns, _ in row)   # state D is never entered

PS7 = SET("ps7", "PS7 · State-machine analysis (Ch 7)", "Digital Logic homework for Nov. 6", [
  P(1, "Analyze the state machine. Please write the state table and state diagram.", [
    part("(1)", "Excitation equations (what drives each D input).", r"$D_0 = X \cdot Y$, $D_1 = X'$",
      r"Follow the wires in the figure: the AND gate of $X$ and $Y$ feeds $D_0$; the inverter on $X$ feeds $D_1$.",
      "Analysis always starts by reading the logic in front of each flip-flop."),
    part("(2)", "Transition equations.", r"$Q_0^* = X \cdot Y$, $Q_1^* = X'$",
      r"A D flip-flop's characteristic equation is $Q^* = D$, so $Q_0^* = D_0$ and $Q_1^* = D_1$. Substitute the excitation equations.",
      "Excitation + characteristic equation → transition equation."),
    part("(3)", "Output equation.", r"$Z = X \cdot Y \cdot Q_0 + Q_1$",
      r"The second AND gate takes $Q_0$ and the $X \cdot Y$ line; the OR gate adds $Q_1$. "
      r"$Z$ depends on the inputs $X, Y$ as well as the state, so this is a **Mealy** machine (outputs go on the arrows).",
      "Output depends on inputs → Mealy; only on state → Moore."),
    part("(4)", "Transition/output table.", r"Rows $Q_0Q_1$ = 00, 01, 10, 11; columns $XY$ = 00, 01, 11, 10; each cell is $Q_0^*Q_1^*, Z$ (official table).",
      r"$Q_0^* = XY$ is 1 only in column 11. $Q_1^* = X'$ is 1 in columns 00 and 01. So every row reads 01, 01, 10, 00. "
      r"$Z$: rows with $Q_1 = 1$ (01 and 11) give $Z = 1$ everywhere; row 10 ($Q_0 = 1$) gives $Z = 1$ only in column 11; row 00 gives $Z = 0$ everywhere.",
      "Fill the next-state part one bit at a time, column by column; then fill Z.", fig="homework/img/ps7-transition-official.png"),
    part("(5)", "State/output table.", r"Name the states $A = 00$, $B = 01$, $C = 10$, $D = 11$ (bits $Q_0Q_1$) and replace each code with its name (official table).",
      r"Row A: B,0  B,0  C,0  A,0. Row B: B,1  B,1  C,1  A,1. Row C: B,0  B,0  C,1  A,0. Row D: B,1  B,1  C,1  A,1. "
      r"Note: no cell ever goes to $D$ (that needs $Q_0^* = Q_1^* = 1$, i.e. $XY = 1$ and $X' = 1$ at once), so $D$ is only reachable at power-up. "
      r"The lecturer writes the bits in the order $Q_0Q_1$; if you use $Q_1Q_0$, the names B and C swap, so say which order you use.",
      "Same table, codes replaced by state names.", fig="homework/img/ps7-table-official.png"),
    part("(6)", "State diagram.", "One circle per state, one arrow per table cell, labelled inputs XY / output Z (official diagram).",
      r"From each state draw an arrow to the next state for each input column, and write $XY$ over $Z$ on it. Columns that go to the same place share one arrow (for example 00,01 from A to B with $Z = 0$).",
      "Arc format: inputs on top, Mealy output underneath.", fig="homework/img/ps7-diagram-official.png"),
  ], fig="img/hw/hw7-state-machine.png"),
], intro=INTRO)

def _run163(preset, ld_l, start=0, steps=40):
    """74x163 with ENP = ENT = CLR_L = 1: LD_L = 0 loads the preset on the next clock (synchronous)."""
    q, seen = start, []
    for _ in range(steps):
        seen.append(q)
        q = preset if ld_l(q) == 0 else (q + 1) % 16
    return seen
for _s in range(16):   # from every power-up state the counter falls into a 9-state loop
    assert sorted(set(_run163(0b0111, lambda q: 0 if q == 15 else 1, _s)[20:])) == list(range(7, 16))   # official: LD_L = (RCO)'
    assert sorted(set(_run163(0b0000, lambda q: 1 - (q >> 3 & 1), _s)[20:])) == list(range(0, 9))      # extra: LD_L = QD'

PS8 = SET("ps8", "PS8 · Counter design with the 74x163 (Ch 8)", "Digital Logic homework for Nov. 20", [
  P(1, "Please make a modulo-9 counter using 74x163 with LD_L input, draw the connection line and appropriate gate on the following diagram.", [
    part("", "Connect the 74x163 so it has 9 states.",
      r"RCO → NOT gate → LD_L; data inputs $DCBA = 0111$ ($A = B = C = 1$, $D = 0$); CLR_L, ENP, ENT = 1. It counts 7, 8, …, 15, then loads 7 again: 9 states.",
      r"The 74x163 counts up by 1 each clock. RCO is 1 only at state 15 (with ENT = 1). Through the NOT gate it makes $\overline{LD} = 0$ at 15, so on the next clock the chip **loads** $DCBA$ instead of rolling over to 0. "
      r"To have 9 states that end at 15, start at $16 - 9 = 7 = 0111_2$. LD and CLR on the 74x163 are **synchronous** (they act on the clock edge), so 15 is a full state and the count really is 7…15. "
      r"In the official drawing, CLR_L, ENP, ENT, A, B and C are tied to +5 V through a resistor R, and D goes to ground. "
      r"**Also correct (added, not the official answer):** count 0…8 with preset $DCBA = 0000$ and $\overline{LD} = Q_D'$ (a NOT gate on QD): at 8 = 1000 the next clock loads 0. Both were simulated for every start state.",
      "With LD: count from a preset to the end, then load again. Using RCO means the end is always 15, so the preset is 16 − N.",
      fig="homework/img/ps8-official.png"),
  ], fig="img/hw/hw8-74x163.png"),
], intro=INTRO)
