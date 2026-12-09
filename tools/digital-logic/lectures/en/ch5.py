"""Ch 5 · Hardware description languages (VHDL), as a tutor-style lecture deck (English twin of lectures/ch5.py).
Built by make_lecture.py. The logic inside every VHDL example is checked here against the function it claims
(logic.ones / logic.same), and the CONV_INTEGER trace is computed, not typed."""
from blocks import *  # noqa: F401,F403
from logic import ones, same

CHAPTER = 5
TITLE = "Hardware description languages (VHDL)"
SUB = "Entity/architecture, data types, signals vs variables, structural, dataflow and behavioral style"

N4 = ["D", "C", "B", "A"]                 # logic.py takes one-letter names: D = N3, C = N2, B = N1, A = N0
PRIME = {1, 2, 3, 5, 7, 11, 13}
assert ones("D'A + D'C'B + C'BA + CB'A", N4) == PRIME
SELECT = ["0001", "0010", "0011", "0101", "0111", "1011", "1101"]
assert {int(s, 2) for s in SELECT} == PRIME
XYC = ["X", "Y", "C"]                     # C = CIN
assert ones("X'Y'C + X'YC' + XY'C' + XYC", XYC) == {1, 2, 4, 7} and ones("XC + YC + XY", XYC) == {3, 5, 6, 7}
assert ones("XY'", ["X", "Y"]) == {2}                                   # inhibit: X but not Y
assert same("S'A + SB", "A S' + B S", ["S", "A", "B"])                  # 2-to-1 MUX read-back
assert ones("A'B + C", ["A", "B", "C"]) >= {2} and 6 not in ones("A'B + C", ["A", "B", "C"])

# CONV_INTEGER("10011"): RESULT := RESULT*2 (+1 if the bit is '1'), left to right
VEC = "10011"
acc, CONV = 0, []
for k, bit in enumerate(VEC, 1):
    new = acc * 2 + int(bit)
    CONV.append((k, bit, acc, new)); acc = new
assert acc == 19
CONV_STEPS = steps("\n".join(f"bit {k} = '{b}': RESULT := {a}·2{' + 1' if b == '1' else ''} = {n}" for k, b, a, n in CONV),
                   [(k, [["bit", f"'{b}'"], ["RESULT", n]], str(n),
                     ("Start with RESULT = 0. " if k == 1 else "") + (f"Bit '1': times 2, **plus 1** → {n}." if b == "1" else f"Bit '0': just times 2 → {n}."))
                    for k, b, a, n in CONV], "CONV_INTEGER(\"10011\")")

ENTITY = """
library IEEE;
use IEEE.std_logic_1164.all;

entity Inhibit is                    -- "X but not Y"
    port (
        X : in  BIT;
        Y : in  BIT;
        Z : out BIT);                -- NO ; before ")"
end Inhibit;

architecture Inhibit_arch of Inhibit is
begin
    Z <= '1' when X = '1' and Y = '0' else '0';
end Inhibit_arch;
"""

PRIME_STRUCT = """
architecture prime1_arch of prime is
    signal N3_L, N2_L, N1_L : STD_LOGIC;                         -- internal wires
    signal N3L_N0, N3L_N2L_N1, N2L_N1_N0, N2_N1L_N0 : STD_LOGIC;
    component INV  port (I : in STD_LOGIC; O : out STD_LOGIC); end component;
    component AND2 port (I0, I1 : in STD_LOGIC; O : out STD_LOGIC); end component;
    component AND3 port (I0, I1, I2 : in STD_LOGIC; O : out STD_LOGIC); end component;
    component OR4  port (I0, I1, I2, I3 : in STD_LOGIC; O : out STD_LOGIC); end component;
begin
    U1: INV  port map (N(3), N3_L);
    U2: INV  port map (N(2), N2_L);
    U3: INV  port map (N(1), N1_L);
    U4: AND2 port map (N3_L, N(0), N3L_N0);
    U5: AND3 port map (N3_L, N2_L, N(1), N3L_N2L_N1);
    U6: AND3 port map (N2_L, N(1), N(0), N2L_N1_N0);
    U7: AND3 port map (N(2), N1_L, N(0), N2_N1L_N0);
    U8: OR4  port map (N3L_N0, N3L_N2L_N1, N2L_N1_N0, N2_N1L_N0, F);
end prime1_arch;
"""

FA_ENTITY = """
entity full_adder is
    port (
        X, Y, CIN : in  STD_LOGIC;
        S, COUT   : out STD_LOGIC);
end full_adder;
"""

SLIDES = [
    section("Hardware description languages (VHDL)", "Ch 5. Instead of drawing gates you write text, and the tool builds the circuit."),

    slide("Goals for this chapter",
        goals("Know the **HDL design flow** (compile, simulate, synthesise, …)",
              "Write an **entity** and an **architecture** without semicolon mistakes",
              "Tell **signals (<=)** from **variables (:=)**, concurrent from sequential",
              "Write a circuit in **3 styles**: structural, dataflow, behavioral",
              "Read VHDL code and find the **errors**")),

    section("HDLs and the design flow", "Why we use text, and what the tools do."),

    slide("What an HDL is",
        md("""
        An **HDL (hardware description language)** lets you write down **what** a circuit must do. A CAD tool produces the gates.

        Three HDLs from the slides: **ABEL** (for PALs), **VHDL** and **Verilog** (both started as simulation languages). This course uses **VHDL** (VHSIC HDL), so all exam code is VHDL.
        """),
        cards(("Text editor", "you type the `.vhd` program"),
              ("Compiler", "finds **syntax errors**"),
              ("Synthesizer", "turns the HDL into a **netlist** = a list of gates and their wires"),
              ("Simulator", "apply inputs, check outputs. Debugging in simulation is far cheaper than in silicon"))),

    slide("The design flow (slide order)",
        flow("**Hierarchy / block diagram**: split the system into modules, decide their interfaces",
             "**Coding**: write the VHDL for each module",
             "**Compilation**: syntax check",
             "**Simulation / verification**: test bench, compare outputs with expectations",
             "**Synthesis**: HDL becomes gates (netlist)",
             "**Fitting / place and route**: put the gates on the chip (FPGA/CPLD) and wire them",
             "**Timing verification**: check the real delays still meet the requirements"),
        tutor("Learn the **3 styles** of describing a circuit: **structural** (gates + wires), **dataflow** (equations), **behavioral** (an algorithm in a process). Almost every exam question asks for one of them.")),

    section("Program structure", "Entity = the wrapper (its pins), architecture = what's inside."),

    slide("First example: the inhibit gate",
        code(ENTITY, label="inhibit.vhd"),
        md("""
        | X | Y | Z |
        |---|---|---|
        | 0 | 0 | 0 |
        | 0 | 1 | 0 |
        | 1 | 0 | **1** |
        | 1 | 1 | 0 |
        """),
        tutor("The **entity** only says \"X, Y come in, Z goes out\". The **architecture** says Z = XY'. One entity may have several architectures.")),

    slide("Entity syntax and port modes",
        code("""
        entity name is
            port (
                signal-names : mode type;
                signal-names : mode type;
                signal-names : mode type);   -- the last one: ")" then ";"
        end name;
        """, label="entity"),
        md("""
        | Mode | Meaning |
        |---|---|
        | `in` | input, can only be **read** |
        | `out` | output, can only be **written** |
        | `buffer` | output that may also be **read** inside |
        | `inout` | bidirectional (e.g. a tri-state bus) |
        """)),

    slide("Architecture syntax, libraries, packages",
        code("""
        library IEEE;
        use IEEE.std_logic_1164.all;     -- makes STD_LOGIC visible

        architecture arch-name of entity-name is
            -- declarative part: signals, constants, types, components
        begin
            -- concurrent statements (the body)
        end arch-name;
        """, label="architecture"),
        md("A **library** is where the compiler stores results (`work` is automatic). A **package** is a file of definitions (types, functions, components). `use` makes them visible."),
        trap("""
        1. A `;` after the **last** port inside `port ( … )`.
        2. Forgetting `library IEEE; use IEEE.std_logic_1164.all;` when using STD_LOGIC (BIT needs no library).
        3. A name in `end` or in `architecture … of …` that differs from the entity name.
        4. VHDL is **not** case sensitive: CIN, Cin, cin are the same. Comments start with `--`.
        """)),

    slide("Check · entity",
        quiz("What's wrong with this entity?", ["Z must have mode buffer", "A ; after the last port", "BIT must be STD_LOGIC", "Nothing is wrong"], 1,
             "`Z : out BIT;` is followed by `)` → that last semicolon is **not allowed**. It should be `Z : out BIT);`. Mode out is fine for an output.",
             code="""
             entity nor_gate is
                 port (A : in  BIT;
                       B : in  BIT;
                       Z : out BIT;
                      );
             end nor_gate;
             """)),

    section("Data types and operators", "BIT vs STD_LOGIC, vectors, slices, operators and their precedence."),

    slide("BIT vs STD_LOGIC",
        cards(("bit", "only '0' and '1'. Built in, no library needed"),
              ("std_logic", "the standard type of real designs, **9 values**: 'U' uninitialised, 'X' unknown, '0', '1', 'Z' high impedance, 'W', 'L', 'H' (weak), '-' don't care"),
              ("std_logic_vector", "an array of std_logic. You give its range where you use it: `STD_LOGIC_VECTOR (3 downto 0)`")),
        trap("A single bit takes **single quotes** `'1'`, a vector **double quotes** `\"0101\"`. `N = '0101'` or `F <= \"1\"` (for one bit) is **wrong**.")),

    slide("Vectors: index, slice, concatenate",
        code("""
        signal N : STD_LOGIC_VECTOR (3 downto 0);   -- N = "1011"

        x <= N(3);              -- one bit: '1' (the MSB, leftmost)
        y <= N(3 downto 2);     -- a slice: "10"
        z <= '1' & "01";        -- concatenation (&): "101"
        """, label="index and slice"),
        md("With `downto` the **leftmost** bit has the **highest** number (the MSB). So N = \"1011\" → N(3)=1, N(2)=0, N(1)=1, N(0)=1."),
        code("""
        constant BUS_SIZE : integer := 32;
        type state is (reset, stop, ready, go);    -- enumerated: for FSM states
        type byte is array (7 downto 0) of STD_LOGIC;
        """, label="constant, enum, array")),

    slide("Operators and precedence",
        md("""
        | Group | Operators |
        |---|---|
        | Logical | `and or nand nor xor xnor not` |
        | Integer | `+ - * / mod rem abs **` |
        | Relational | `= /= < <= > >=` |
        | Concatenation | `&` |

        `mod` takes the sign of the **right** operand, `rem` the sign of the **left**: 5 mod (-2) = **-1**, 5 rem (-2) = **1**, 7 mod 2 = 1.
        """),
        trap("""
        `not` binds strongest, so `not N(3) and N(0)` = N3'·N0, fine. But **and and or have the same level**: `A and B or C` is a **syntax error**. Write `(A and B) or C`. A chain of the same operator (`A or B or C`) is fine.
        """),
        tutor("\"Not equal\" in VHDL is `/=`, not `!=`.")),

    slide("Check · slices",
        quiz("N : STD_LOGIC_VECTOR (3 downto 0) and N = \"1011\". **N(3 downto 2)** = …", ["\"10\"", "\"11\"", "\"01\"", "\"0\""], 0,
             "With downto the leftmost bit is N(3). N(3) = 1, N(2) = 0 → **\"10\"**. \"11\" is N(1 downto 0).")),

    section("Signals vs variables", "The idea that confuses most students. Learn it as a table."),

    slide("Signal (<=) vs variable (:=)",
        md("""
        | | Signal | Variable |
        |---|---|---|
        | Models | a **wire** in the circuit | a temporary value of an **algorithm** |
        | Assigned with | `<=` | `:=` |
        | Declared in | the architecture's declarative part (or as a port) | **only inside a process** |
        | Visible in | the whole architecture | only its process |
        | New value appears | **later** (after the process finishes) | **instantly**, the next line already sees it |
        """),
        tutor("Outputs and ports are **signals**, so they always use `<=`, even inside a process.")),

    slide("Concurrent vs sequential",
        cards(("Concurrent (architecture body)", "everything runs **at the same time**, like gates. **Line order doesn't matter**. E.g. port maps, `<=`, when-else, with-select, generate"),
              ("Sequential (inside a process)", "runs **top to bottom**, order matters. E.g. if, case, loops, `:=`. The process itself is still one concurrent statement")),
        code("""
        -- inside a process: T is a variable, updated at once
        T := A and B;
        F <= T or C;

        -- outside a process: T must be a signal, any order
        F <= T or C;
        T <= A and B;
        """, label="the same circuit in two places"),
        trap("""
        1. Declaring a **signal inside a process** (not allowed: a process only has variables).
        2. `:=` for a port/signal, or `<=` for a variable.
        3. Declaring a variable in the architecture's declarative part.
        """)),

    slide("Check · variables",
        quiz("A process has `variable T : STD_LOGIC;`. Which assignment is correct?", ["T := A and B;", "T <= A and B;", "T = A and B;", "signal T <= A and B;"], 0,
             "Variables use **:=** and change instantly. `<=` is for signals, `=` is a comparison.")),

    section("Structural style", "The text version of the schematic: which gates, and where the wires go."),

    slide("Three ingredients",
        cards(("Component declaration", "before `begin`: the pin list of one gate **type**. It must match that gate's entity"),
              ("Signals", "one per **internal wire** (not an input/output of the circuit)"),
              ("Component instance", "after `begin`, one line per gate: `U1: AND2 port map (a, b, out);`")),
        code("""
        -- positional: the component's pin order (inputs first, output LAST)
        U2: AND2 port map (X, CIN, X_CIN);
        -- named: any order
        U2: AND2 port map (I0 => X, I1 => CIN, O => X_CIN);
        """, label="two ways to write a port map"),
        tutor("Every instance needs a **unique label** (U1, U2, … as in the figure). Inside `port map ( … )` the separator is a **comma**, not a semicolon.")),

    slide("Example: prime-number detector (structural)",
        md("N = N3N2N1N0, F = 1 when N is prime (1, 2, 3, 5, 7, 11, 13). From the Ch 4 K-map: **F = N3'N0 + N3'N2'N1 + N2'N1N0 + N2N1'N0**. The circuit: 3 inverters, 1 AND2, 3 AND3, 1 OR4."),
        code(PRIME_STRUCT, label="prime1_arch (structural)"),
        tutor("N3_L = N3' (\"_L\" = the inverted version). The ports N(3), F are used directly, since a port **is** already a signal. Only internal wires are declared.")),

    slide("generate and generic",
        code("""
        g1: for b in 1 to 8 generate        -- 8 inverters without copy-paste
            U1: INV port map (X(b), Y(b));
        end generate;
        """, label="for … generate"),
        code("""
        entity businv is
            generic (WIDTH : positive);     -- given when the entity is used
            port (X : in  STD_LOGIC_VECTOR (WIDTH-1 downto 0);
                  Y : out STD_LOGIC_VECTOR (WIDTH-1 downto 0));
        end businv;
        -- use: U1: businv generic map (WIDTH => 8) port map (IN8, OUT8);
        """, label="generic = a parameter"),
        trap("""
        1. A missing component declaration, or one whose pins don't match the gate's entity.
        2. Wrong positional order (output not last).
        3. An internal wire not declared as a signal, or a port declared again.
        4. Two instances with the same label, or no label.
        """)),

    slide("Method: structural from a circuit diagram",
        flow("**List the gates**: label, type, number of inputs (U1 XOR2, U2 AND2, …). One component per **type**, not per gate",
             "**List the wires**: named wires that aren't circuit inputs/outputs → `signal`",
             "**Entity**: port names exactly as in the figure, plus `library IEEE; use …;` on top",
             "**Architecture**: signals first, then every `component … end component;`, then `begin`",
             "**One instance per gate** with the figure's label: inputs first, output **last**",
             "Close with `end arch-name;`",
             "**Check**: gates in the figure = port map lines; every signal is driven once; wire names spelled the same everywhere"),
        code("""
        architecture half_adder_arch of half_adder is
            component XOR2 port (I0, I1 : in STD_LOGIC; O : out STD_LOGIC); end component;
            component AND2 port (I0, I1 : in STD_LOGIC; O : out STD_LOGIC); end component;
        begin
            U1: XOR2 port map (A, B, S);
            U2: AND2 port map (A, B, C);    -- no internal wires → no signals
        end half_adder_arch;
        """, label="mini example: half adder")),

    slide("Check · port maps",
        quiz("U5 is an XOR with inputs **X_xor_Y** and **CIN**, output **S**. XOR2 has pins (I0, I1, O). Which is right?",
             ["U5: XOR2 port map (X_xor_Y, CIN, S);", "U5: XOR2 port map (S, X_xor_Y, CIN);", "U5: XOR2 port map (X_xor_Y; CIN; S);", "XOR2 port map (X_xor_Y, CIN, S);"], 0,
             "Positional: the order I0, I1, O → inputs first, **output last**. Commas as separators, and the label U5 is required.")),

    section("Dataflow style", "The circuit as equations and conditions. Every line is concurrent."),

    slide("1. Plain assignment (equations)",
        code("""
        architecture prime2_arch of prime is
            signal N3L_N0, N3L_N2L_N1, N2L_N1_N0, N2_N1L_N0 : STD_LOGIC;
        begin
            N3L_N0     <= not N(3) and N(0);
            N3L_N2L_N1 <= not N(3) and not N(2) and N(1);
            N2L_N1_N0  <= not N(2) and N(1) and N(0);
            N2_N1L_N0  <= N(2) and not N(1) and N(0);
            F <= N3L_N0 or N3L_N2L_N1 or N2L_N1_N0 or N2_N1L_N0;
        end prime2_arch;
        """, label="prime2_arch (dataflow)"),
        tutor("One line = one gate. `not` needs no brackets because it binds strongest. Mixing and with or in one expression **does** need them.")),

    slide("2. when … else",
        code("""
        signal <= expression when condition else
                  expression when condition else
                  expression;               -- final default

        N3L_N0 <= '1' when N(3)='0' and N(0)='1' else '0';
        """, label="conditional assignment"),
        md("Conditions are tested **top to bottom**; the first true one wins (like if/elsif). Always finish with a default `else`.")),

    slide("3. with … select",
        code("""
        architecture prime4_arch of prime is
        begin
            with N select
                F <= '1' when "0001" | "0010" | "0011" | "0101" | "0111" | "1011" | "1101",
                     '0' when others;      -- REQUIRED
        end prime4_arch;
        """, label="prime4_arch (selected assignment)"),
        md("Like a truth table: the expression is compared with every choice. `|` means \"or\" for several choices with the same result."),
        trap("""
        1. Forgetting `when others`: std_logic has **9 values**, so "00","01","10","11" is **not** complete.
        2. Using with-select / when-else **inside a process** (both are concurrent; in a process use if/case).
        3. Separating with-select branches with `;`. It's **commas**, with one `;` at the end.
        4. Assigning one signal in two concurrent statements (two drivers = conflict).
        """)),

    slide("Method: dataflow from an expression or truth table",
        flow("**Entity** (in/out, buses as `STD_LOGIC_VECTOR (n-1 downto 0)`)",
             "**A figure is given?** A signal per internal wire, **one assignment per gate**: `wire <= in1 op in2;`",
             "**An expression is given?** `F <= expression;` with `not`, and **bracket every mixed and/or**: A'B + C → `(not A and B) or C`",
             "**A truth table is given?** `with sel select F <= … when \"00\", …, … when others;` or a when-else chain ending in a default else",
             "**Check**: two truth-table rows by hand; `others`/`else` is there; quotes are right ('1' bit, \"01\" vector)"),
        code("""
        F <= (not A and B) or C;                                   -- F = A'B + C
        F <= '1' when (A = '0' and B = '1') or C = '1' else '0';   -- the same with when-else
        """, label="mini example")),

    slide("Check · with-select",
        quiz("Why doesn't this compile? (S : STD_LOGIC_VECTOR (1 downto 0))", ["when others is missing", "Branches need ; between them", "S must be an integer", "with-select is only allowed in a process"], 0,
             "with-select must cover **every** value of S. Std_logic has 9 values per bit, so it needs **when others**. The separators really are commas, and with-select is actually not allowed in a process.",
             code="""
             with S select
                 Y <= A when "00",
                      B when "01",
                      C when "10";
             """)),

    section("Behavioral style", "An algorithm inside a process: if, case, loops."),

    slide("Processes and the sensitivity list",
        code("""
        process (signal, signal, …)      -- sensitivity list
            -- declarations: variables, constants (NOT signals)
        begin
            sequential-statement;
        end process;
        """, label="process"),
        flow("A process starts **suspended**",
             "Whenever a signal in its **sensitivity list** changes, it runs from the first line to the last",
             "Then it suspends again. If it changes a signal in its own list, it runs again"),
        tutor("The rule for combinational logic: **every input read** in the process goes in the sensitivity list. Forget one, and the output won't react to that input.")),

    slide("Prime with a process and variables",
        code("""
        architecture prime6_arch of prime is
        begin
            process (N)
                variable N3L_N0, N3L_N2L_N1, N2L_N1_N0, N2_N1L_N0 : STD_LOGIC;
            begin
                N3L_N0     := not N(3) and N(0);
                N3L_N2L_N1 := not N(3) and not N(2) and N(1);
                N2L_N1_N0  := not N(2) and N(1) and N(0);
                N2_N1L_N0  := N(2) and not N(1) and N(0);
                F <= N3L_N0 or N3L_N2L_N1 or N2L_N1_N0 or N2_N1L_N0;
            end process;
        end prime6_arch;
        """, label="prime6_arch (behavioral)"),
        tutor("Compare with prime2_arch: the internal wires are now **variables** (`:=`, declared in the process), the output still uses `<=`.")),

    slide("if and case",
        code("""
        if NI = 1 or NI = 2 then F <= '1';
        elsif NI = 3 or NI = 5 or NI = 7 or NI = 11 or NI = 13 then F <= '1';
        else F <= '0';
        end if;
        """, label="if / elsif / else"),
        code("""
        case CONV_INTEGER(N) is
            when 1 | 2 | 3 | 5 | 7 | 11 | 13 => F <= '1';
            when others                      => F <= '0';
        end case;
        """, label="case"),
        trap("""
        The lecture slide prints \"elseif\", but the real VHDL keyword is **elsif** (one word, no e). Write **elsif** on the exam.

        A `case` must cover every value too → end with `when others =>` (if nothing should happen: `null;`).
        """)),

    slide("Loops",
        code("""
        loop … end loop;                           -- endless, leave it with exit;
        for i in 2 to 253 loop … end loop;         -- i is declared automatically
        while condition loop … end loop;
        """, label="three kinds of loop"),
        md("Slide example: `for i in 2 to 253 loop if NI mod i = 0 and NI /= i then prime := false; exit; end if; end loop;` tests an 8-bit number for primality."),
        tutor("The slide calls it a **good for-loop example** but **bad hardware design**: mod needs a divider, and the loop is replicated 252 times. Very expensive."),
        demo("vhdl-loop")),

    slide("Process traps",
        trap("""
        1. An incomplete sensitivity list.
        2. `elseif` (it's `elsif`), a missing `end if;`, a missing `then`.
        3. `case` without `when others`.
        4. A signal declared inside the process, or `:=` on an output port.
        5. An if branch that **doesn't assign the output**: in hardware it becomes a **latch** (memory). For combinational logic assign the output in every branch (or give it a default at the start of the process).
        """)),

    slide("Method: behavioral with a process",
        flow("The usual **entity** (library, ports + modes)",
             "**Header**: `process (every input that is read)`",
             "**Variables** (if needed) between the header and `begin`. Never signals",
             "**Body, top to bottom**: temporary values with `:=`, outputs with `<=`. if/elsif for priorities or ranges, case for a table of values",
             "**Assign every output in every branch** (or a default at the top) so no latch appears",
             "Close with `end if;` / `end case;`, `end process;`, `end arch-name;`",
             "**Check**: sensitivity list, elsif spelling, then, every end, and trace 1–2 inputs by hand"),
        code("""
        process (A, B)                             -- G = 1 when A > B (2 bits)
        begin
            if unsigned(A) > unsigned(B) then G <= '1';
            else                              G <= '0';
            end if;
        end process;
        """, label="mini example (uses IEEE.numeric_std)")),

    slide("Check · sensitivity list",
        quiz("This process should be an AND gate. What's the problem?", ["B is missing from the sensitivity list", "It must use :=", "F must be a variable", "No problem"], 0,
             "B is read but not listed, so F **doesn't react** when B changes. It should be `process (A, B)`. F is a port, so `<=` is right.",
             code="""
             process (A)
             begin
                 F <= A and B;
             end process;
             """)),

    section("Functions, time, test benches", "The end of the chapter: functions/procedures, after/wait, and how to test a design."),

    slide("Functions and procedures",
        cards(("Function", "takes arguments and **returns a result**. Called where an expression goes"),
              ("Procedure", "returns **no** result, called as a statement, may have out/inout arguments")),
        code("""
        function ButNot (A, B : bit) return bit is
        begin
            if B = '0' then return A;
            else return '0';
            end if;
        end ButNot;
        ...
        Z <= ButNot(X, Y);     -- the inhibit gate again
        """, label="a function in an architecture")),

    slide("Trace: CONV_INTEGER",
        md("CONV_INTEGER turns a std_logic_vector into an integer: start at 0, for each bit from the left: **RESULT := RESULT·2**, plus 1 if the bit is '1'. The same as Horner in Ch 2."),
        CONV_STEPS,
        tutor("The reverse, CONV_STD_LOGIC_VECTOR(19, 5): take **mod 2** as the next bit (from the LSB), then divide by 2. 19 → bits 1, 1, 0, 0, 1 → \"10011\".")),

    slide("Time: after and wait",
        code("""
        Z <= '1' after 4 ns when X = '1' and Y = '0' else '0' after 3 ns;
        wait for 10 ns;     -- suspend the process for 10 ns
        wait;               -- suspend forever (simulation done)
        """, label="delays"),
        md("`after` is a delay in an assignment (an inhibit gate with 4 ns rise, 3 ns fall). `wait` is used in **test benches** to make input waveforms.")),

    slide("Test benches",
        code("""
        entity InhibTBc is            -- a test bench: an entity with NO ports
        end InhibTBc;

        architecture InhibitTB_arch of InhibTBc is
            component Inhibit port (X, Y : in BIT; Z : out BIT); end component;
            signal XT, YT, ZT : BIT;
        begin
            U1: Inhibit port map (XT, YT, ZT);     -- UUT = unit under test
            process                                -- no sensitivity list
            begin
                XT <= '0'; YT <= '0'; wait for 10 ns;
                assert (ZT = '0') report "Failed - 0,0" severity ERROR;
                XT <= '1'; YT <= '0'; wait for 10 ns;
                assert (ZT = '1') report "Failed - 1,0" severity ERROR;
                wait;                              -- done
            end process;
        end InhibitTB_arch;
        """, label="test bench (shortened)"),
        tutor("`assert condition report \"…\"` prints **when the condition is false**. A bare `report \"…\"` always prints.")),

    section("One circuit, three styles", "The same full adder written three ways. The material for HW 4."),

    slide("Full adder: entity and structural",
        code(FA_ENTITY, label="entity (the same for all three styles)"),
        code("""
        architecture full_adder1_arch of full_adder is
            signal X_xor_Y, X_CIN, Y_CIN, X_Y : STD_LOGIC;
            component XOR2 port (I0, I1 : in STD_LOGIC; O : out STD_LOGIC); end component;
            component AND2 port (I0, I1 : in STD_LOGIC; O : out STD_LOGIC); end component;
            component OR3  port (I0, I1, I2 : in STD_LOGIC; O : out STD_LOGIC); end component;
        begin
            U1: XOR2 port map (X, Y, X_xor_Y);
            U2: AND2 port map (X, CIN, X_CIN);
            U3: AND2 port map (Y, CIN, Y_CIN);
            U4: AND2 port map (X, Y, X_Y);
            U5: XOR2 port map (X_xor_Y, CIN, S);
            U6: OR3  port map (X_CIN, Y_CIN, X_Y, COUT);
        end full_adder1_arch;
        """, label="structural")),

    slide("Full adder: dataflow and behavioral",
        code("""
        architecture full_adder2_arch of full_adder is
            signal X_xor_Y, X_CIN, Y_CIN, X_Y : STD_LOGIC;
        begin
            X_xor_Y <= X xor Y;
            X_CIN   <= X and CIN;
            Y_CIN   <= Y and CIN;
            X_Y     <= X and Y;
            S       <= X_xor_Y xor CIN;
            COUT    <= X_CIN or Y_CIN or X_Y;
        end full_adder2_arch;
        """, label="dataflow"),
        code("""
        architecture full_adder3_arch of full_adder is
        begin
            process (X, Y, CIN)
                variable X_xor_Y, X_CIN, Y_CIN, X_Y : STD_LOGIC;
            begin
                X_xor_Y := X xor Y;
                X_CIN   := X and CIN;
                Y_CIN   := Y and CIN;
                X_Y     := X and Y;
                S    <= X_xor_Y xor CIN;
                COUT <= X_CIN or Y_CIN or X_Y;
            end process;
        end full_adder3_arch;
        """, label="behavioral"),
        md("Check: S = X ⊕ Y ⊕ CIN (an odd number of 1s), COUT = X·CIN + Y·CIN + X·Y (at least two 1s).")),

    slide("Which style when",
        md("""
        | Style | You write | Keywords | Use it when |
        |---|---|---|---|
        | Structural | gates + wires (netlist) | component, port map, signal | a **figure** with labelled gates U1, U2, … is given |
        | Dataflow | equations / conditions | <=, when-else, with-select | a **Boolean function** or truth table is given |
        | Behavioral | an algorithm | process, if, case, := | the function is described as a **procedure** / many cases |
        """),
        tutor("On the exam, \"write a dataflow VHDL program for this circuit\" means: a signal per labelled wire, then **one assignment per gate**, exactly like full_adder2_arch.")),

    slide("Method: read code and find errors",
        flow("**Identify the style**: port map = structural; `<=`/when/with in the architecture = dataflow; process = behavioral",
             "**Check the entity**: modes right? no `;` after the last port? names match in `architecture … of …` and `end`?",
             "**Check declarations**: every internal signal declared before `begin`? variables only in processes? a component for every instance?",
             "**Syntax checklist**: elsif, then, end if;, when others, := vs <=, 'x' vs \"xx\", commas in with-select, a complete sensitivity list",
             "**Find the function**: evaluate the output for every input combination (a small truth table). Name the device if you know it (decoder, MUX, comparator, adder)"),
        code("""
        Y <= B when S = '1' else A;    -- S=0 → A, S=1 → B: a 2-to-1 MUX, Y = S'A + SB
        """, label="mini example")),

    slide("Bonus: a D flip-flop (for the sequential chapters)",
        code("""
        process (CLK, RST)
        begin
            if RST = '1' then
                Q <= '0';                  -- asynchronous reset: has priority
            elsif rising_edge(CLK) then
                Q <= D;                    -- capture D on the rising clock edge
            end if;
        end process;
        """, label="DFF with asynchronous reset"),
        tutor("Outside the clock edge nothing is assigned, so Q **keeps** its value. That's exactly the memory behaviour of a flip-flop. The Ch 5 slides don't show it yet, but the sequential chapters use this pattern all the time.")),

    slide("Check · styles",
        quiz("Which style is this architecture?", ["Structural", "Dataflow", "Behavioral", "Test bench"], 0,
             "It has `component` and `port map` = a list of gates and their wires → **structural**.",
             code="""
             architecture a1 of fa is
                 signal t : STD_LOGIC;
                 component XOR2 port (I0, I1 : in STD_LOGIC; O : out STD_LOGIC); end component;
             begin
                 U1: XOR2 port map (X, Y, t);
                 U2: XOR2 port map (t, CIN, S);
             end a1;
             """)),
]
