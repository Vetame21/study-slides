"""Bab 5 · Hardware description languages (VHDL), as a tutor-style lecture deck (Indonesian).
Built by make_lecture.py. The logic inside every VHDL example is checked here against the function it claims
(logic.ones / logic.same), and the CONV_INTEGER trace is computed, not typed."""
from blocks import *  # noqa: F401,F403
from logic import ones, same

CHAPTER = 5
TITLE = "Bahasa deskripsi hardware (VHDL)"
SUB = "Entity/architecture, tipe data, signal vs variable, gaya structural, dataflow, behavioral"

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
                     ("Mulai RESULT = 0. " if k == 1 else "") + (f"Bit '1': kali 2, **tambah 1** → {n}." if b == "1" else f"Bit '0': cuma kali 2 → {n}."))
                    for k, b, a, n in CONV], "CONV_INTEGER(\"10011\")")

ENTITY = """
library IEEE;
use IEEE.std_logic_1164.all;

entity Inhibit is                    -- "X tapi bukan Y"
    port (
        X : in  BIT;
        Y : in  BIT;
        Z : out BIT);                -- GAK ada ; sebelum ")"
end Inhibit;

architecture Inhibit_arch of Inhibit is
begin
    Z <= '1' when X = '1' and Y = '0' else '0';
end Inhibit_arch;
"""

PRIME_STRUCT = """
architecture prime1_arch of prime is
    signal N3_L, N2_L, N1_L : STD_LOGIC;                         -- kabel dalam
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
    section("Bahasa deskripsi hardware (VHDL)", "Bab 5. Daripada gambar gerbang, lu nulis teks, dan tool-nya yang bikin rangkaian."),

    slide("Target bab ini",
        goals("Tau **alur desain** pakai HDL (compile, simulasi, sintesis, …)",
              "Nulis **entity** dan **architecture** tanpa salah titik koma",
              "Bedain **signal (<=)** dan **variable (:=)**, concurrent dan sequential",
              "Nulis rangkaian dalam **3 gaya**: structural, dataflow, behavioral",
              "Baca kode VHDL dan cari **error**-nya")),

    section("HDL dan alur desain", "Kenapa pakai teks, dan apa aja yang dikerjain tool-nya."),

    slide("Apa itu HDL",
        md("""
        **HDL (hardware description language)** = bahasa buat nulis **apa** yang harus dikerjain rangkaian. Tool CAD yang bikin gerbangnya.

        Tiga HDL dari slide: **ABEL** (buat PAL), **VHDL** dan **Verilog** (awalnya buat simulasi). Kelas ini pakai **VHDL** (VHSIC HDL), jadi semua kode di ujian VHDL.
        """),
        cards(("Text editor", "nulis program `.vhd`"),
              ("Compiler", "cek **syntax error**"),
              ("Synthesizer", "ubah HDL jadi **netlist** = daftar gerbang + kabelnya"),
              ("Simulator", "kasih input, cek output. Debug di simulasi jauh lebih murah daripada di chip"))),

    slide("Alur desain (urutan slide)",
        flow("**Hierarki / block diagram**: pecah sistem jadi modul, tentuin interface-nya",
             "**Coding**: tulis VHDL tiap modul",
             "**Compile**: cek syntax",
             "**Simulasi / verifikasi**: test bench, bandingin output sama yang diharapkan",
             "**Sintesis**: HDL jadi gerbang (netlist)",
             "**Fitting / place and route**: taruh gerbangnya di chip (FPGA/CPLD) dan sambungin",
             "**Timing verification**: cek delay aslinya masih memenuhi syarat"),
        tutor("Hafalin **3 gaya** nulis rangkaian: **structural** (daftar gerbang + kabel), **dataflow** (persamaan), **behavioral** (algoritma di process). Hampir tiap soal ujian minta salah satunya.")),

    section("Struktur program", "Entity = bungkus luar (pin-nya), architecture = isinya."),

    slide("Contoh pertama: gerbang inhibit",
        code(ENTITY, label="inhibit.vhd"),
        md("""
        | X | Y | Z |
        |---|---|---|
        | 0 | 0 | 0 |
        | 0 | 1 | 0 |
        | 1 | 0 | **1** |
        | 1 | 1 | 0 |
        """),
        tutor("**Entity** cuma bilang \"ada X, Y masuk, Z keluar\". **Architecture** bilang Z = XY'. Satu entity boleh punya beberapa architecture.")),

    slide("Sintaks entity dan mode port",
        code("""
        entity nama is
            port (
                nama-sinyal : mode tipe;
                nama-sinyal : mode tipe;
                nama-sinyal : mode tipe);   -- yang terakhir: ")" lalu ";"
        end nama;
        """, label="entity"),
        md("""
        | Mode | Artinya |
        |---|---|
        | `in` | input, cuma bisa **dibaca** |
        | `out` | output, cuma bisa **ditulis** |
        | `buffer` | output yang juga boleh **dibaca** di dalam |
        | `inout` | dua arah (misal bus tri-state) |
        """)),

    slide("Sintaks architecture, library, package",
        code("""
        library IEEE;
        use IEEE.std_logic_1164.all;     -- biar STD_LOGIC kebaca

        architecture nama-arch of nama-entity is
            -- bagian deklarasi: signal, constant, type, component
        begin
            -- statement concurrent (isinya)
        end nama-arch;
        """, label="architecture"),
        md("**Library** = tempat compiler nyimpen hasil (`work` otomatis). **Package** = file berisi definisi (tipe, fungsi, component). `use` bikin isinya kepake."),
        trap("""
        1. Ada `;` setelah port **terakhir** di dalam `port ( … )`.
        2. Lupa `library IEEE; use IEEE.std_logic_1164.all;` padahal pakai STD_LOGIC (BIT gak butuh library).
        3. Nama di `end` atau di `architecture … of …` beda sama nama entity.
        4. VHDL **gak** case sensitive: CIN, Cin, cin itu sama. Komentar pakai `--`.
        """)),

    slide("Cek paham · entity",
        quiz("Apa yang salah di entity ini?", ["Z harus mode buffer", "Ada ; setelah port terakhir", "BIT harus STD_LOGIC", "Gak ada yang salah"], 1,
             "`Z : out BIT;` diikuti `)` → titik koma terakhir itu **gak boleh**. Yang bener `Z : out BIT);`. Mode out udah pas buat output.",
             code="""
             entity nor_gate is
                 port (A : in  BIT;
                       B : in  BIT;
                       Z : out BIT;
                      );
             end nor_gate;
             """)),

    section("Tipe data dan operator", "BIT vs STD_LOGIC, vector, slice, operator, dan urutannya."),

    slide("BIT vs STD_LOGIC",
        cards(("bit", "cuma '0' dan '1'. Bawaan, gak butuh library"),
              ("std_logic", "tipe standar desain beneran, **9 nilai**: 'U' belum diisi, 'X' unknown, '0', '1', 'Z' high impedance, 'W', 'L', 'H' (lemah), '-' don't care"),
              ("std_logic_vector", "array std_logic. Range-nya ditulis waktu dipakai: `STD_LOGIC_VECTOR (3 downto 0)`")),
        trap("Satu bit pakai **kutip satu** `'1'`, vector pakai **kutip dua** `\"0101\"`. `N = '0101'` atau `F <= \"1\"` (buat 1 bit) itu **salah**.")),

    slide("Vector: index, slice, gabung",
        code("""
        signal N : STD_LOGIC_VECTOR (3 downto 0);   -- N = "1011"

        x <= N(3);              -- satu bit: '1' (MSB, paling kiri)
        y <= N(3 downto 2);     -- slice: "10"
        z <= '1' & "01";        -- gabung (&): "101"
        """, label="index dan slice"),
        md("Dengan `downto`, bit paling **kiri** itu nomor paling **gede** (MSB). Jadi N = \"1011\" → N(3)=1, N(2)=0, N(1)=1, N(0)=1."),
        code("""
        constant BUS_SIZE : integer := 32;
        type state is (reset, stop, ready, go);    -- enumerated: buat state FSM
        type byte is array (7 downto 0) of STD_LOGIC;
        """, label="constant, enum, array")),

    slide("Operator dan urutannya",
        md("""
        | Grup | Operator |
        |---|---|
        | Logika | `and or nand nor xor xnor not` |
        | Integer | `+ - * / mod rem abs **` |
        | Relasi | `= /= < <= > >=` |
        | Gabung | `&` |

        `mod` ngikutin tanda **kanan**, `rem` ngikutin tanda **kiri**: 5 mod (-2) = **-1**, 5 rem (-2) = **1**, 7 mod 2 = 1.
        """),
        trap("""
        `not` paling kuat, jadi `not N(3) and N(0)` = N3'·N0, aman. Tapi **and dan or levelnya sama**: `A and B or C` itu **syntax error**. Tulis `(A and B) or C`. Rantai operator yang sama (`A or B or C`) boleh.
        """),
        tutor("Tanda \"gak sama dengan\" di VHDL itu `/=`, bukan `!=`.")),

    slide("Cek paham · slice",
        quiz("N : STD_LOGIC_VECTOR (3 downto 0) dan N = \"1011\". **N(3 downto 2)** = …", ["\"10\"", "\"11\"", "\"01\"", "\"0\""], 0,
             "Dengan downto, bit kiri = N(3). N(3) = 1, N(2) = 0 → **\"10\"**. \"11\" itu N(1 downto 0).")),

    section("Signal vs variable", "Konsep yang paling bikin bingung. Belajar sebagai tabel."),

    slide("Signal (<=) vs variable (:=)",
        md("""
        | | Signal | Variable |
        |---|---|---|
        | Model-nya | **kabel** di rangkaian | nilai sementara **algoritma** |
        | Assign pakai | `<=` | `:=` |
        | Dideklarasiin di | bagian deklarasi architecture (atau port) | **cuma di dalam process** |
        | Keliatan di | seluruh architecture | cuma process-nya |
        | Nilai baru muncul | **nanti** (setelah process selesai) | **langsung**, baris berikutnya udah liat |
        """),
        tutor("Output dan port itu **signal**, jadi selalu pakai `<=`, bahkan di dalam process.")),

    slide("Concurrent vs sequential",
        cards(("Concurrent (badan architecture)", "semua jalan **barengan** kayak gerbang. **Urutan baris gak ngaruh**. Contoh: port map, `<=`, when-else, with-select, generate"),
              ("Sequential (di dalam process)", "dijalanin **atas ke bawah**, urutan ngaruh. Contoh: if, case, loop, `:=`. Process-nya sendiri tetap satu statement concurrent")),
        code("""
        -- di dalam process: T variable, langsung ke-update
        T := A and B;
        F <= T or C;

        -- di luar process: T harus signal, urutan bebas
        F <= T or C;
        T <= A and B;
        """, label="rangkaian yang sama, dua tempat"),
        trap("""
        1. Deklarasi **signal di dalam process** (gak boleh, process cuma punya variable).
        2. `:=` buat port/signal, atau `<=` buat variable.
        3. Deklarasi variable di bagian deklarasi architecture.
        """)),

    slide("Cek paham · variable",
        quiz("Di dalam process ada `variable T : STD_LOGIC;`. Assignment yang bener?", ["T := A and B;", "T <= A and B;", "T = A and B;", "signal T <= A and B;"], 0,
             "Variable pakai **:=** dan langsung berubah. `<=` itu buat signal, `=` itu perbandingan.")),

    section("Gaya structural", "Teks versi gambar rangkaian: gerbang apa aja, kabelnya ke mana."),

    slide("Tiga bahan structural",
        cards(("Component declaration", "sebelum `begin`: daftar pin satu **jenis** gerbang. Harus sama dengan entity gerbangnya"),
              ("Signal", "satu buat tiap **kabel dalam** (bukan input/output rangkaian)"),
              ("Component instance", "sesudah `begin`, satu baris per gerbang: `U1: AND2 port map (a, b, keluar);`")),
        code("""
        -- positional: urutan pin component (input dulu, output TERAKHIR)
        U2: AND2 port map (X, CIN, X_CIN);
        -- named: urutan bebas
        U2: AND2 port map (I0 => X, I1 => CIN, O => X_CIN);
        """, label="dua cara port map"),
        tutor("Tiap instance butuh **label unik** (U1, U2, … sesuai gambar). Di dalam `port map ( … )` pemisahnya **koma**, bukan titik koma.")),

    slide("Contoh: pendeteksi bilangan prima (structural)",
        md("N = N3N2N1N0, F = 1 kalau N prima (1, 2, 3, 5, 7, 11, 13). Dari K-map Bab 4: **F = N3'N0 + N3'N2'N1 + N2'N1N0 + N2N1'N0**. Rangkaiannya: 3 inverter, 1 AND2, 3 AND3, 1 OR4."),
        code(PRIME_STRUCT, label="prime1_arch (structural)"),
        tutor("N3_L = N3' (\"_L\" = versi kebalik). Port N(3), F dipakai langsung, karena port **udah** signal. Cuma kabel dalam yang dideklarasiin.")),

    slide("generate dan generic",
        code("""
        g1: for b in 1 to 8 generate        -- 8 inverter tanpa copy-paste
            U1: INV port map (X(b), Y(b));
        end generate;
        """, label="for … generate"),
        code("""
        entity businv is
            generic (WIDTH : positive);     -- diisi waktu dipakai
            port (X : in  STD_LOGIC_VECTOR (WIDTH-1 downto 0);
                  Y : out STD_LOGIC_VECTOR (WIDTH-1 downto 0));
        end businv;
        -- pemakaian: U1: businv generic map (WIDTH => 8) port map (IN8, OUT8);
        """, label="generic = parameter"),
        trap("""
        1. Component declaration gak ada, atau pin-nya beda sama entity gerbang.
        2. Urutan positional salah (output gak di akhir).
        3. Kabel dalam gak dideklarasiin sebagai signal, atau port dideklarasiin lagi.
        4. Dua instance labelnya sama, atau gak ada label.
        """)),

    slide("Jurus: structural dari gambar rangkaian",
        flow("**Daftar gerbang**: label, jenis, jumlah input (U1 XOR2, U2 AND2, …). Satu component per **jenis**, bukan per gerbang",
             "**Daftar kabel**: kabel bernama yang bukan input/output rangkaian → `signal`",
             "**Entity**: nama port persis kayak di gambar, tambah `library IEEE; use …;` di atas",
             "**Architecture**: signal dulu, terus semua `component … end component;`, terus `begin`",
             "**Satu instance per gerbang** pakai label gambar: input dulu, output **terakhir**",
             "Tutup `end nama-arch;`",
             "**Cek**: jumlah gerbang = jumlah baris port map; tiap signal muncul sekali sebagai output; ejaan kabel sama di mana-mana"),
        code("""
        architecture half_adder_arch of half_adder is
            component XOR2 port (I0, I1 : in STD_LOGIC; O : out STD_LOGIC); end component;
            component AND2 port (I0, I1 : in STD_LOGIC; O : out STD_LOGIC); end component;
        begin
            U1: XOR2 port map (A, B, S);
            U2: AND2 port map (A, B, C);    -- gak ada kabel dalam → gak ada signal
        end half_adder_arch;
        """, label="contoh mini: half adder")),

    slide("Cek paham · port map",
        quiz("U5 itu XOR dengan input **X_xor_Y** dan **CIN**, output **S**. XOR2 punya pin (I0, I1, O). Mana yang bener?",
             ["U5: XOR2 port map (X_xor_Y, CIN, S);", "U5: XOR2 port map (S, X_xor_Y, CIN);", "U5: XOR2 port map (X_xor_Y; CIN; S);", "XOR2 port map (X_xor_Y, CIN, S);"], 0,
             "Positional: urutan I0, I1, O → input dulu, **output terakhir**. Pemisahnya koma, dan label U5 wajib.")),

    section("Gaya dataflow", "Rangkaian ditulis sebagai persamaan dan kondisi. Semua baris concurrent."),

    slide("1. Assignment biasa (persamaan)",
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
        tutor("Satu baris = satu gerbang. `not` gak butuh kurung karena paling kuat. Campur and dengan or di satu ekspresi **butuh** kurung.")),

    slide("2. when … else",
        code("""
        sinyal <= ekspresi when kondisi else
                  ekspresi when kondisi else
                  ekspresi;                 -- default terakhir

        N3L_N0 <= '1' when N(3)='0' and N(0)='1' else '0';
        """, label="conditional assignment"),
        md("Kondisi dicek **atas ke bawah**, yang pertama bener menang (kayak if/elsif). Selalu tutup pakai `else` default.")),

    slide("3. with … select",
        code("""
        architecture prime4_arch of prime is
        begin
            with N select
                F <= '1' when "0001" | "0010" | "0011" | "0101" | "0111" | "1011" | "1101",
                     '0' when others;      -- WAJIB
        end prime4_arch;
        """, label="prime4_arch (selected assignment)"),
        md("Kayak truth table: ekspresinya dibandingin sama tiap pilihan. `|` = \"atau\" buat beberapa pilihan dengan hasil sama."),
        trap("""
        1. Lupa `when others`: std_logic punya **9 nilai**, jadi "00","01","10","11" itu **belum lengkap**.
        2. Pakai with-select / when-else **di dalam process** (dua-duanya concurrent; di process pakai if/case).
        3. Cabang with-select dipisah pakai `;`. Yang bener **koma**, `;` cuma di akhir.
        4. Satu signal di-assign di dua statement concurrent (dua driver = konflik).
        """)),

    slide("Jurus: dataflow dari ekspresi atau truth table",
        flow("**Entity** (in/out, bus pakai `STD_LOGIC_VECTOR (n-1 downto 0)`)",
             "**Ada gambar?** Signal buat tiap kabel dalam, **satu assignment per gerbang**: `kabel <= in1 op in2;`",
             "**Ada ekspresi?** `F <= ekspresi;` pakai `not`, dan **kurung tiap campuran and/or**: A'B + C → `(not A and B) or C`",
             "**Ada truth table?** `with sel select F <= … when \"00\", …, … when others;` atau rantai when-else dengan else default",
             "**Cek**: 2 baris truth table dihitung manual; `others`/`else` ada; kutipnya bener ('1' bit, \"01\" vector)"),
        code("""
        F <= (not A and B) or C;                                   -- F = A'B + C
        F <= '1' when (A = '0' and B = '1') or C = '1' else '0';   -- sama, pakai when-else
        """, label="contoh mini")),

    slide("Cek paham · with-select",
        quiz("Kenapa ini gak bisa di-compile? (S : STD_LOGIC_VECTOR (1 downto 0))", ["Kurang when others", "Harus pakai ; antar cabang", "S harus integer", "with-select cuma boleh di process"], 0,
             "with-select harus nutup **semua** nilai S. Std_logic punya 9 nilai per bit, jadi butuh **when others**. Pemisahnya memang koma, dan with-select justru gak boleh di process.",
             code="""
             with S select
                 Y <= A when "00",
                      B when "01",
                      C when "10";
             """)),

    section("Gaya behavioral", "Algoritma di dalam process: if, case, loop."),

    slide("Process dan sensitivity list",
        code("""
        process (sinyal, sinyal, …)      -- sensitivity list
            -- deklarasi: variable, constant (BUKAN signal)
        begin
            statement-sequential;
        end process;
        """, label="process"),
        flow("Awalnya process **tidur** (suspended)",
             "Begitu sinyal di **sensitivity list** berubah, dia jalan dari baris pertama sampai akhir",
             "Terus tidur lagi. Kalau dia ngubah sinyal di list-nya sendiri, jalan lagi"),
        tutor("Aturan buat logika kombinasional: **semua input yang dibaca** di process harus masuk sensitivity list. Kelupaan satu = output gak bereaksi sama input itu.")),

    slide("Prime pakai process dan variable",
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
        tutor("Bandingin sama prime2_arch: kabel dalamnya sekarang **variable** (`:=`, dideklarasiin di process), outputnya tetap `<=`.")),

    slide("if dan case",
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
        Slide dosen nulis \"elseif\", tapi keyword VHDL yang bener **elsif** (satu kata, tanpa e). Di ujian tulis **elsif**.

        `case` juga harus nutup semua nilai → akhiri pakai `when others =>` (kalau gak ngapa-ngapain: `null;`).
        """)),

    slide("Loop",
        code("""
        loop … end loop;                           -- tanpa akhir, keluar pakai exit;
        for i in 2 to 253 loop … end loop;         -- variabel i otomatis
        while kondisi loop … end loop;
        """, label="tiga jenis loop"),
        md("Contoh slide: `for i in 2 to 253 loop if NI mod i = 0 and NI /= i then prime := false; exit; end if; end loop;` ngecek prima buat angka 8 bit."),
        tutor("Slide-nya bilang ini contoh **for loop yang bagus** tapi **desain hardware yang jelek**: mod butuh pembagi, dan loop-nya digandain 252 kali. Mahal banget."),
        demo("vhdl-loop")),

    slide("Jebakan process",
        trap("""
        1. Sensitivity list gak lengkap.
        2. `elseif` (harusnya `elsif`), lupa `end if;`, lupa `then`.
        3. `case` tanpa `when others`.
        4. Deklarasi signal di dalam process, atau `:=` buat port output.
        5. Ada cabang if yang **gak ngisi output**: di hardware jadi **latch** (memori). Buat kombinasional, isi output di tiap cabang (atau kasih nilai default di awal process).
        """)),

    slide("Jurus: behavioral pakai process",
        flow("**Entity** biasa (library, port + mode)",
             "**Header**: `process (semua input yang dibaca)`",
             "**Variable** (kalau perlu) antara header dan `begin`. Bukan signal",
             "**Isi, atas ke bawah**: nilai sementara pakai `:=`, output pakai `<=`. if/elsif buat prioritas atau range, case buat tabel nilai",
             "**Isi tiap output di tiap cabang** (atau default di atas) biar gak jadi latch",
             "Tutup `end if;` / `end case;`, `end process;`, `end nama-arch;`",
             "**Cek**: sensitivity list, ejaan elsif, then, semua end, dan trace 1–2 input manual"),
        code("""
        process (A, B)                             -- G = 1 kalau A > B (2 bit)
        begin
            if unsigned(A) > unsigned(B) then G <= '1';
            else                              G <= '0';
            end if;
        end process;
        """, label="contoh mini (pakai IEEE.numeric_std)")),

    slide("Cek paham · sensitivity list",
        quiz("Process ini harusnya gerbang AND. Masalahnya apa?", ["B gak ada di sensitivity list", "Harus pakai :=", "F harus variable", "Gak ada masalah"], 0,
             "B dibaca tapi gak ada di list, jadi F **gak bereaksi** waktu B berubah. Yang bener `process (A, B)`. F itu port, jadi `<=` udah pas.",
             code="""
             process (A)
             begin
                 F <= A and B;
             end process;
             """)),

    section("Fungsi, waktu, test bench", "Bagian akhir bab: function/procedure, after/wait, dan cara nge-tes desain."),

    slide("Function dan procedure",
        cards(("Function", "terima argumen, **balikin hasil**. Dipanggil di tempat ekspresi"),
              ("Procedure", "**gak balikin** hasil, dipanggil sebagai statement, boleh punya argumen out/inout")),
        code("""
        function ButNot (A, B : bit) return bit is
        begin
            if B = '0' then return A;
            else return '0';
            end if;
        end ButNot;
        ...
        Z <= ButNot(X, Y);     -- inhibit lagi
        """, label="function di architecture")),

    slide("Trace: CONV_INTEGER",
        md("CONV_INTEGER ubah std_logic_vector jadi integer: mulai 0, tiap bit dari kiri: **RESULT := RESULT·2**, tambah 1 kalau bitnya '1'. Sama kayak Horner di Bab 2."),
        CONV_STEPS,
        tutor("Kebalikannya, CONV_STD_LOGIC_VECTOR(19, 5): ambil **mod 2** jadi bit berikutnya (dari LSB), terus bagi 2. 19 → bit 1, 1, 0, 0, 1 → \"10011\".")),

    slide("Waktu: after dan wait",
        code("""
        Z <= '1' after 4 ns when X = '1' and Y = '0' else '0' after 3 ns;
        wait for 10 ns;     -- tidurin process 10 ns
        wait;               -- tidur selamanya (simulasi selesai)
        """, label="delay"),
        md("`after` = delay di assignment (gerbang inhibit dengan delay 4 ns naik, 3 ns turun). `wait` dipakai di **test bench** buat bikin gelombang input.")),

    slide("Test bench",
        code("""
        entity InhibTBc is            -- test bench: entity TANPA port
        end InhibTBc;

        architecture InhibitTB_arch of InhibTBc is
            component Inhibit port (X, Y : in BIT; Z : out BIT); end component;
            signal XT, YT, ZT : BIT;
        begin
            U1: Inhibit port map (XT, YT, ZT);     -- UUT = unit under test
            process                                -- tanpa sensitivity list
            begin
                XT <= '0'; YT <= '0'; wait for 10 ns;
                assert (ZT = '0') report "Failed - 0,0" severity ERROR;
                XT <= '1'; YT <= '0'; wait for 10 ns;
                assert (ZT = '1') report "Failed - 1,0" severity ERROR;
                wait;                              -- selesai
            end process;
        end InhibitTB_arch;
        """, label="test bench (dipendekin)"),
        tutor("`assert kondisi report \"…\"` nge-print **kalau kondisinya salah**. `report \"…\"` aja selalu nge-print.")),

    section("Satu rangkaian, tiga gaya", "Full adder yang sama ditulis tiga cara. Bahan PR 4."),

    slide("Full adder: entity dan structural",
        code(FA_ENTITY, label="entity (sama buat tiga gaya)"),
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

    slide("Full adder: dataflow dan behavioral",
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
        md("Cek: S = X ⊕ Y ⊕ CIN (jumlah 1-nya ganjil), COUT = X·CIN + Y·CIN + X·Y (minimal dua 1).")),

    slide("Gaya mana kapan",
        md("""
        | Gaya | Lu nulis | Keyword | Pakai kalau |
        |---|---|---|---|
        | Structural | gerbang + kabel (netlist) | component, port map, signal | ada **gambar** dengan gerbang berlabel U1, U2, … |
        | Dataflow | persamaan / kondisi | <=, when-else, with-select | ada **fungsi Boolean** atau truth table |
        | Behavioral | algoritma | process, if, case, := | fungsinya dijelasin sebagai **prosedur** / banyak kasus |
        """),
        tutor("Di ujian, \"tulis program VHDL dataflow buat rangkaian ini\" artinya: signal buat tiap kabel berlabel, terus **satu assignment per gerbang**, persis kayak full_adder2_arch.")),

    slide("Jurus: baca kode dan cari error",
        flow("**Kenali gayanya**: port map = structural; `<=`/when/with di architecture = dataflow; process = behavioral",
             "**Cek entity**: mode bener? gak ada `;` setelah port terakhir? nama sama di `architecture … of …` dan `end`?",
             "**Cek deklarasi**: tiap signal dalam dideklarasiin sebelum `begin`? variable cuma di process? component ada buat tiap instance?",
             "**Checklist syntax**: elsif, then, end if;, when others, := vs <=, 'x' vs \"xx\", koma di with-select, sensitivity list lengkap",
             "**Cari fungsinya**: hitung output tiap kombinasi input (truth table kecil). Sebut nama devicenya kalau kenal (decoder, MUX, comparator, adder)"),
        code("""
        Y <= B when S = '1' else A;    -- S=0 → A, S=1 → B: MUX 2-ke-1, Y = S'A + SB
        """, label="contoh mini")),

    slide("Bonus: flip-flop D (buat bab sekuensial)",
        code("""
        process (CLK, RST)
        begin
            if RST = '1' then
                Q <= '0';                  -- reset asinkron: prioritas
            elsif rising_edge(CLK) then
                Q <= D;                    -- tangkep D di sisi naik clock
            end if;
        end process;
        """, label="DFF dengan reset asinkron"),
        tutor("Di luar sisi clock gak ada yang di-assign, jadi Q **nyimpen** nilainya. Itu persis sifat memori flip-flop. Slide Bab 5 belum nunjukin ini, tapi bab sekuensial pakai pola ini terus.")),

    slide("Cek paham · gaya",
        quiz("Gaya apa architecture ini?", ["Structural", "Dataflow", "Behavioral", "Test bench"], 0,
             "Ada `component` dan `port map` = daftar gerbang dan kabelnya → **structural**.",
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
