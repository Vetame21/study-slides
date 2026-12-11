"""PR 4 (Oct 9) · Structural VHDL of the full adder, as a tutor-style deck (Indonesian). Built by make_learn.py.
No VHDL compiler here, so the program is checked another way: its port map lines are read back into a gate
network, simulated for all 8 inputs, and must add like a full adder (S = sum bit, COUT = carry)."""
import re
from blocks import *  # noqa: F401,F403
from logic import sim

CHAPTER = 4
TITLE = "VHDL struktural: full adder"
SUB = "PR 9 Okt: tulis entity dan architecture dari gambar rangkaian"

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
    notes = {"U1": "Gerbang pertama: X XOR Y. Hasilnya ditaruh di **signal** X_xor_Y.",
             "U2": "Tiga AND ini nyari pasangan input yang **dua-duanya 1**.",
             "U5": "S = (X ⊕ Y) ⊕ CIN: **1 kalau jumlah input yang 1 ganjil**.",
             "U6": "COUT = 1 kalau **minimal dua** input 1 (salah satu AND nyala)."}
    plan = []
    for k, g in enumerate(GATES, 1):
        ins = ", ".join(f"{p}={w[p]}" for p in g["ins"])
        plan.append((k, [[p, w[p]] for p in g["ins"]] + [[g["out"], w[g["out"]]]], f"{g['out']} = {w[g['out']]}",
                     notes.get(g["name"], "") + f" ({g['comp']} dari {ins})"))
    plan.append((6, [["S", w["S"]], ["COUT", w["COUT"]]], f"S = {w['S']}, COUT = {w['COUT']}",
                 f"Cek: {x} + {y} + {c} = {x + y + c} = **{w['COUT']}{w['S']}₂** → carry {w['COUT']}, sum {w['S']}. Bener."))
    return steps("\n".join(lines), plan, f"X={x}, Y={y}, CIN={c}")


SLIDES = [
    section("VHDL struktural: full adder", "PR 9 Okt. Ubah **gambar rangkaian** jadi **program VHDL**: tiap gerbang di gambar jadi satu baris `port map`."),

    slide("Soal PR-nya",
        figure("img/hw/hw4-full-adder.png"),
        md("""
        Tulis program VHDL **struktural** (entity dan architecture) buat rangkaian full adder di gambar.

        Isi gambarnya (dibaca dari kiri ke kanan):

        | Gerbang | Jenis | Input | Output |
        |---|---|---|---|
        | U1 | XOR2 | X, Y | X_xor_Y |
        | U2 | AND2 | X, CIN | X_CIN |
        | U3 | AND2 | Y, CIN | Y_CIN |
        | U4 | AND2 | X, Y | X_Y |
        | U5 | XOR2 | X_xor_Y, CIN | **S** |
        | U6 | OR3 | X_CIN, Y_CIN, X_Y | **COUT** |
        """),
        tutor("Langkah pertama di soal kayak gini **selalu** sama: bikin tabel ini dulu dari gambar. Abis itu programnya tinggal disalin dari tabel.")),

    slide("Target PR ini",
        goals("Tau bagian-bagian program VHDL: **entity, architecture, signal, component, port map**",
              "Baca gambar rangkaian jadi **tabel gerbang**",
              "Tulis **port map** dengan urutan pin yang bener",
              "Cek programnya pakai **truth table** full adder")),

    section("Bagian-bagian program", "Mirip class di Java: ada \"kulit luar\" (pin) dan \"isi dalem\" (rangkaian)."),

    slide("Lima kata kunci",
        cards(("`entity`", "**kulit luar**: nama rangkaian dan pin-pinnya (input `in`, output `out`)"),
              ("`architecture`", "**isi dalemnya**: rangkaiannya kayak apa"),
              ("`signal`", "**kabel dalem**: kabel yang bukan input/output rangkaian"),
              ("`component`", "**jenis gerbang** yang dipakai (sekali per jenis, bukan per gerbang)"),
              ("`port map`", "**satu gerbang** yang dipasang: kabel mana nyambung ke pin mana")),
        tutor("Analogi Java: `component` itu kayak **class**, baris `U1: XOR2 port map (...)` itu kayak **`new XOR2(...)`**. Satu class bisa di-`new` berkali-kali (XOR2 dipakai U1 dan U5).")),

    slide("Program lengkapnya",
        code(PROGRAM, label="full_adder.vhd"),
        md(f"""
        Hitung dari tabel: **{len(COMP)} component** (XOR2, AND2, OR3), **{len(SIGNALS)} signal** ({", ".join(SIGNALS)}), **{len(GATES)} port map** (U1–U6).
        """),
        tutor("Solusi guru nambahin `library UNISIM; use UNISIM.VComponents.all;` (library gerbang Xilinx). Isinya selain itu sama persis.")),

    slide("Mana yang perlu `signal`?",
        md("""
        Cek tiap kabel di gambar:

        | Kabel | Dari | Ke | Perlu `signal`? |
        |---|---|---|---|
        | X, Y, CIN | luar | gerbang | ✗ udah ada di `entity` (in) |
        | X_xor_Y | U1 | U5 | **✓** kabel dalem |
        | X_CIN, Y_CIN, X_Y | U2, U3, U4 | U6 | **✓** kabel dalem |
        | S, COUT | U5, U6 | luar | ✗ udah ada di `entity` (out) |
        """),
        trap("Dua salah paling sering: **lupa** bikin signal buat kabel dalem (compile error: kabelnya gak dikenal), atau **nulis lagi** S dan COUT sebagai signal (udah jadi port).")),

    section("Port map", "Urutannya ngikutin urutan pin di `component`: **input dulu, output terakhir**."),

    slide("Urutan pin",
        md("""
        `component AND2 port (I0, I1: in …; O: out …)` → urutannya **I0, I1, O**.

        Jadi `U2: AND2 port map (X, CIN, X_CIN);` artinya I0 = X, I1 = CIN, **O = X_CIN**.
        """),
        code("""
        -- positional: ngikutin urutan pin
        U2: AND2 port map (X, CIN, X_CIN);

        -- named: urutan bebas, pin ditulis jelas
        U2: AND2 port map (I0 => X, I1 => CIN, O => X_CIN);
        """, label="dua cara nulis port map, artinya sama"),
        trap("Kalau outputnya ditaruh **di depan** (`port map (X_CIN, X, CIN)`), compiler gak protes, tapi rangkaiannya salah: X_CIN malah jadi input."),
        tutor("Ragu sama urutan? Pakai **named** (`=>`). Lebih panjang, tapi gak mungkin ketuker.")),

    slide("Programnya jalan: X=1, Y=0, CIN=1",
        run_steps(1, 0, 1),
        tutor("Semua gerbang di VHDL kerja **barengan** (concurrent), urutan barisnya gak ngaruh. Di sini kita jalanin urut biar gampang diikutin, ngikutin arah sinyal.")),

    slide("Coba semua input",
        circuit(["X", "Y", "CIN"], [(g["name"], g["type"], g["ins"], g["out"]) for g in GATES], ["S", "COUT"], {"X": 1, "Y": 1, "CIN": 0},
                "full adder U1–U6",
                notes={f"{x}{y}{c}": f"{x} + {y} + {c} = {x + y + c} → COUT S = **{w['COUT']}{w['S']}**." for x, y, c, w in TABLE}),
        md("Klik X, Y, CIN. Gerbang nyala satu-satu ngikutin aliran sinyal, terus S dan COUT keluar.")),

    slide("Cek pakai truth table",
        md("| X Y CIN | X_xor_Y | X_CIN | Y_CIN | X_Y | **S** | **COUT** |\n|---|---|---|---|---|---|---|\n" +
           "\n".join(f"| {x} {y} {c} | {w['X_xor_Y']} | {w['X_CIN']} | {w['Y_CIN']} | {w['X_Y']} | **{w['S']}** | **{w['COUT']}** |" for x, y, c, w in TABLE)),
        cards(("S", "X ⊕ Y ⊕ CIN: 1 kalau jumlah 1-nya **ganjil**"),
              ("COUT", "X·CIN + Y·CIN + X·Y: 1 kalau **minimal dua** input 1 (fungsi mayoritas)"))),

    slide("Salah-salah yang sering",
        flow("Lupa `signal X_xor_Y, X_CIN, Y_CIN, X_Y : STD_LOGIC;`",
             "Nulis S atau COUT sebagai signal lagi",
             "Output ditaruh di depan port map",
             "Pakai OR2 buat U6, padahal inputnya **3** → harus **OR3** (dan component-nya 3 input)",
             "U5 dikasih (X, Y, S), padahal inputnya **(X_xor_Y, CIN, S)**",
             "Nulis `component` dua kali buat AND2 karena dipakai 3 gerbang. Cukup **sekali per jenis**")),

    slide("Ringkasan",
        cards(("Langkah 1", "gambar → tabel gerbang (jenis, input, output)"),
              ("Langkah 2", "`entity`: semua pin luar, in / out"),
              ("Langkah 3", "`signal`: semua kabel dalem; `component`: sekali per jenis gerbang"),
              ("Langkah 4", "satu `port map` per gerbang, **input dulu, output terakhir**"))),

    section("Latihan", "Soal kayak PR, rangkaiannya diganti."),

    slide("Latihan 1 · signal",
        quiz("Half adder: **U1: XOR2 (A, B) → SUM**, **U2: AND2 (A, B) → CARRY**. SUM dan CARRY itu output rangkaian. Berapa `signal` yang perlu dideklarasiin?",
             ["0", "1", "2", "4"], 0,
             "Semua kabel itu input (A, B) atau output (SUM, CARRY) rangkaian, jadi udah ada di `entity`. **Gak ada kabel dalem**, jadi gak perlu signal sama sekali.")),

    slide("Latihan 2 · cari yang salah",
        quiz("Mana baris yang **salah** buat gerbang \"U5 XOR2, input X_xor_Y dan CIN, output S\"?",
             ["U5: XOR2 port map (X_xor_Y, CIN, S);", "U5: XOR2 port map (I0 => X_xor_Y, I1 => CIN, O => S);",
              "U5: XOR2 port map (S, X_xor_Y, CIN);", "U5: XOR2 port map (O => S, I0 => X_xor_Y, I1 => CIN);"], 2,
             "Positional harus **input dulu, output terakhir**: (S, X_xor_Y, CIN) bikin S jadi I0. Yang named (`=>`) boleh urutan apa aja.")),

    slide("Latihan 3 · component",
        quiz("Rangkaian pakai **4 gerbang AND2** dan **2 gerbang OR2**. Berapa deklarasi `component` yang ditulis?",
             ["2", "4", "6", "1"], 0,
             "`component` itu per **jenis** gerbang: AND2 sekali, OR2 sekali = **2**. Jumlah gerbangnya keliatan dari jumlah baris port map (6).")),

    slide("Latihan 4 · baca port map",
        quiz("`U7: OR3 port map (P, Q, R, Z);` artinya…",
             ["Z = P + Q + R", "P = Q + R + Z", "Z = P · Q · R", "R = P + Q, Z keluaran kedua"], 0,
             "OR3 punya pin (I0, I1, I2, O). Tiga pertama input, yang terakhir output: **Z = P + Q + R**.")),

    slide("Latihan 5 · hitung",
        quiz("Full adder dikasih **X=1, Y=1, CIN=1**. S dan COUT berapa?",
             ["S=1, COUT=1", "S=0, COUT=1", "S=1, COUT=0", "S=0, COUT=0"], 0,
             "1 + 1 + 1 = 3 = **11₂** → S = 1, COUT = 1. Dari gerbang: X_xor_Y = 0, S = 0 ⊕ 1 = 1; semua AND nyala, COUT = 1.")),
]
