"""Bab 8 · Praktik desain logika sekuensial (counter dan shift register), as a tutor-style lecture deck (Indonesian).
Built by make_lecture.py. Every counter cycle is simulated with logic.counter163 (synchronous clear/load), the 8-bit cascades
and the shift-register / ring / Johnson sequences are run here, so every sequence on a slide is the real one."""
from blocks import *  # noqa: F401,F403
from logic import counter163
from hw8 import cycle, bit, mod_quiz

CHAPTER = 8
TITLE = "Counter dan shift register"
SUB = "74x163 modulo-N (CLR_L, LD_L, RCO), cascade, 74x194, ring dan Johnson"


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
               ("QA", [bit(q, 0) for q in RUN11]), ("CLR_L", [CLR11(q)["CLR_L"] for q in RUN11]), ("nilai", RUN11)],
              ["Mulai di **0000**. CLR_L = (QD·QB)' = 1 → counter **ngitung**."] + [""] * 9 +
              ["Sampai **10 = 1010**: QD = QB = 1 → **CLR_L = 0**. Clear-nya **sinkron**: state 10 tetap jalan satu periode penuh.",
               "Sisi clock berikutnya: CLR_L = 0 → counter jadi **0000**, bukan 11.",
               "Muter lagi. 0 sampai 10 = **11 state** = modulo 11. ✓"], "modulo 11, CLR_L = (QD·QB)'")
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
    section("Counter dan shift register", "Bab 8. Daripada gambar flip-flop satu-satu, pakai chip MSI siap jadi."),

    slide("Target bab ini",
        goals("Tau **register**, multibit latch, dan VHDL flip-flop",
              "Bedain counter **ripple vs sinkron**, dan arti **modulus**",
              "Baca tabel fungsi **74x163** (CLR_L, LD_L, ENP, ENT, RCO)",
              "Bikin counter **modulo-N** pakai CLR_L, LD_L, atau RCO + preset",
              "**Cascade** dua 74x163 buat modulus > 16",
              "Pakai **74x194**, ring counter, dan Johnson counter")),

    section("Register dan latch", "Kosakata awal bab."),

    slide("Register, latch, dan VHDL-nya",
        cards(("Register", "dua atau lebih D flip-flop dengan clock bareng. Nyimpen satu word. 74x175 (4 bit), 74x174 (6), 74x374 (8, tri-state), 74x377 (8, clock enable)"),
              ("Multibit latch", "beberapa D latch dengan enable C bareng (74x373). C aktif: output ngikutin input. C mati: hold"),
              ("PLD sekuensial", "GAL16V8 / 22V10 punya flip-flop setelah AND-OR array. Mode \"registered\" → satu chip bisa jadi state machine")),
        code("""
        -- D latch (sensitif level)
        process(C, D, Q)
        begin
          if (C='1') then Q <= D; end if;
        end process;

        -- D flip-flop (sisi naik)
        process(CLK)
        begin
          if (CLK'event and CLK='1') then Q <= D; end if;
        end process;
        """, label="VHDL yang perlu lu kenalin"),
        tutor("`CLK'event` bener pas CLK **baru berubah**. Bareng `CLK='1'` artinya **sisi naik**. PR dan ujian fokus ke **74x163 dan 74x194**, jadi bagian itu yang paling penting.")),

    section("Counter", "State diagram-nya satu lingkaran. Modulus = jumlah state-nya."),

    slide("Ripple vs sinkron",
        cards(("Counter", "rangkaian sekuensial yang state diagram-nya **satu siklus**. **Modulus** = jumlah state. m state → counter **modulo-m** (divide-by-m)"),
              ("Ripple (asinkron)", "tiap flip-flop di-clock sama output flip-flop sebelumnya. Simpel, tapi output gak berubah bareng (delay numpuk) dan ada glitch"),
              ("Sinkron", "semua flip-flop pakai **CLK yang sama**, semua output berubah bareng. Semua counter MSI (74x163) sinkron")),
        md("""
        **Counter 3 bit sinkron pakai J-K** (Q1 = LSB): J1 = K1 = 1, J2 = K2 = Q1, J3 = K3 = Q1·Q2, carry Z = Q1·Q2·Q3.
        Urutannya """ + " → ".join(map(str, SEQ3)) + """.

        Aturan umum: **bit i toggle kalau semua bit di bawahnya 1**. Ini yang dipakai ENP/ENT dan RCO 74x163 waktu di-cascade.
        """),
        tutor("Counter 4 bit yang jalan terus: QA, QB, QC, QD punya frekuensi f/2, f/4, f/8, f/16. Jadi bisa dipakai buat **bagi frekuensi**.")),

    slide("74x163: counter sinkron 4 bit",
        md("""
        Input **CLK, CLR_L, LD_L, ENP, ENT**, data **A, B, C, D** (D = MSB). Output **QA, QB, QC, QD** (QD = MSB) dan **RCO**.

        | CLR_L | LD_L | ENT | ENP | next QD QC QB QA | fungsi |
        |---|---|---|---|---|---|
        | 0 | x | x | x | 0000 | **clear** (sinkron!) |
        | 1 | 0 | x | x | D C B A | **load** (sinkron) |
        | 1 | 1 | 0 | x | sama | hold |
        | 1 | 1 | x | 0 | sama | hold |
        | 1 | 1 | 1 | 1 | +1 (15 → 0) | **count** |
        """),
        cards(("Semua di sisi naik", "clear dan load juga **sinkron**: gak ngapa-ngapain sampai sisi clock berikutnya. (74x161 clear-nya asinkron, 163 gak)"),
              ("Prioritas", "CLR_L menang dari LD_L, LD_L menang dari count"),
              ("RCO", "= ENT·QA·QB·QC·QD → 1 di state **15** kalau ENT = 1. Output kombinasional"),
              ("Mode normal", "CLR_L = LD_L = ENP = ENT = 1 (ke +5 V)"))),

    slide("Contoh tabel fungsi dan VHDL-nya",
        md("""
        State 0110, CLR_L = 1, **LD_L = 0**, ENT = ENP = 1, DCBA = 1001 → sisi berikutnya counter **load 1001 (9)**, bukan 0111.
        Kalau LD_L = 1 dan **ENT = 0** → **hold** di 0110.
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
        tutor("CLR_L dan LD_L dicek **di dalam** cabang sisi clock, makanya sinkron. Urutan IF/ELSIF = prioritas di tabel fungsi. Dan pin **D / QD = MSB**: \"QD QC QB QA = 1000\" itu 8.")),

    slide("Cek paham · 74x163",
        quiz("74x163 di state 0110, CLR_L = 1, LD_L = 1, **ENT = 0**, ENP = 1. Sisi clock berikutnya?", ["0110 (hold)", "0111", "0000", "load DCBA"], 0,
             "CLR_L dan LD_L gak aktif, dan ENT = 0 → gak ngitung. **Hold di 0110**. Buat ngitung, ENP **dan** ENT harus 1.")),

    section("Counter modulo-N", "Potong siklus 16: di state terakhir, CLR_L atau LD_L bikin balik ke awal."),

    slide("Cara A: CLR_L (ngitung 0 … N−1)",
        flow("State terakhir = **N−1**. Tulis biner (QD QC QB QA)",
             "Gerbang yang bikin **CLR_L = 0 waktu counter di N−1**: NAND dari Q yang 1 di N−1 (secukupnya biar unik di antara 0..N−1)",
             "Sisi berikutnya: N−1 → 0. Siklus 0 … N−1 = **N state**",
             "LD_L = ENP = ENT = 1, A–D bebas"),
        md("**Contoh slide**: modulo 11 → state terakhir 10 = **1010** → **CLR_L = (QD·QB)'**. Modulo 13 → 12 = 1100 → CLR_L = (QD·QC)'."),
        figure("img/lecture/ch8-mod11-clr.svg"),
        WAVE11),

    slide("Cara B: LD_L (load nilai awal)",
        flow("Pilih nilai awal S (biasanya 0 → A = B = C = D = 0) dan terakhir L = S + N − 1",
             "Sambung A–D ke biner S (1 = +5 V, 0 = GND)",
             "Gerbang: **LD_L = 0 waktu di state L** (NAND / inverter dari Q yang 1 di L)",
             "Sisi berikutnya: L → S. Siklus S … L = N state. CLR_L = ENP = ENT = 1"),
        tutor("**Kenapa gak decode 4 bit semua?** Yang penting cuma state yang **beneran muncul**. Di urutan 0..8, QD = 1 cuma di 8, jadi **LD_L = QD'** cukup (itu PR 8!). Tapi cek: gak ada state lebih awal di siklus yang cocok sama polanya.")),

    slide("Kesalahan paling sering: decode N",
        trap("""
        Clear/load 74x163 **sinkron**: counter diem di state yang di-decode **satu periode penuh** sebelum lompat. Kalau lu decode **N**, counter ngunjungin N juga → modulus jadi **N+1**.

        Contoh: modulo 11 tapi decode 11 = 1011 (CLR_L = (QD·QB·QA)') → siklus 0..11 = **12 state**. Salah.

        (Decode N cuma bener buat clear **asinkron** kayak 74x161, yang state-nya cuma kedip beberapa ns.)
        """),
        md("**Cek modulus**: tulis urutannya: awal, +1, +1, … sampai state yang di-decode, terus lompat. Hitung semua state di siklus (awal dan akhir ikut dihitung).")),

    slide("Cara C: RCO + preset (tanpa gerbang decode)",
        flow("Modulus N → preset **S = 16 − N**. Siklus S, S+1, …, 15 (N state)",
             "Sambung A–D ke biner S",
             "**RCO → inverter → LD_L** (RCO active-high, LD_L active-low)",
             "CLR_L = ENP = ENT = 1 (ENT harus 1, kalau gak RCO gak pernah naik)"),
        md("**Contoh slide**: modulo 11 → S = 16 − 11 = **5 = 0101** (A = 1, B = 0, C = 1, D = 0). Siklus " + ", ".join(map(str, cycle(RCO11, 5))) + " = **11 state**."),
        figure("img/lecture/ch8-mod11-rco.svg"),
        trap("Jangan campur: pakai RCO, siklus **berakhir di 15** dan mulai dari **16 − N**. Pakai gerbang decode di 0..N−1, mulai dari 0 dan berakhir di **N − 1**.")),

    slide("Jurus: modulo-N pakai 74x163",
        cards(("LD_L (mulai S)", "L = S + N − 1 → NAND Q yang 1 di L (unik di S..L) → LD_L. A–D = S. CLR_L = ENP = ENT = 1. Contoh N = 6: L = 5 = 0101 → **LD_L = (QC·QA)'**"),
              ("CLR_L (mulai 0)", "L = N − 1 → NAND Q yang 1 di L (cek gak ada state lebih kecil yang sama) → CLR_L. LD_L = ENP = ENT = 1. Contoh N = 12: L = 11 = 1011 → **CLR_L = (QD·QB·QA)'** (1111 gak pernah kejadian)"),
              ("RCO + preset", "S = 16 − N ke A–D, RCO → inverter → LD_L. Contoh N = 7: S = 9 = 1001 → 9..15 = 7 state"),
              ("Analisis rangkaian", "baca pin konstan, tulis gerbang ke LD_L/CLR_L, jalanin dari state awal: gerbang 0 → load/clear, 1 → +1. Ulangi sampai berulang. Jumlah state = modulus")),
        tutor("Selalu tulis urutan lengkapnya di sebelah gambar dan hitung state-nya. Itu yang ngebuktiin jawaban lu.")),

    slide("Cek paham · modulo-N",
        mod_quiz("Counter **modulo 10** (0..9) pakai LD_L dan A–D = 0000. LD_L = …", 10,
                 [("NAND(QD, QA)", [3, 0]), ("NAND(QD, QB)", [3, 1]), ("QD'", [3]), ("NAND(QD, QC)", [3, 2])],
                 "State terakhir 9 = **1001** → QD = QA = 1. Di 0..9 cuma 9 yang punya QD = QA = 1 → **LD_L = (QD·QA)'**. NAND(QD, QB) decode 10 → modulo 11. QD' decode 8 → modulo 9.")),

    section("Cascade", "Ngitung lebih dari 16: rantai beberapa 74x163."),

    slide("Dua 74x163 = counter 8 bit",
        md("""
        Nibble atas cuma boleh maju waktu nibble bawah di **15** = waktu **RCO chip bawah = 1**.

        | Sambungan | Chip bawah | Chip atas |
        |---|---|---|
        | CLK | CLOCK | CLOCK (sama) |
        | CLR_L, LD_L | disambung bareng | disambung bareng |
        | ENP, ENT | CNTEN (atau 1) | **RCO chip bawah** |
        | Data / output | D0..D3, Q0..Q3 | D4..D7, Q4..Q7 |

        Hasilnya counter **sinkron mod 256**. RCO chip atas (RCO8) = carry out seluruh counter.
        """),
        figure("img/lecture/ch8-cascade.svg"),
        trap("ENT chip atas disambung ke **Q** chip bawah, bukan ke **RCO**: salah. Dan ENT/ENP yang dibiarin gak disambung.")),

    slide("Modulus selain 2ᵏ",
        md("""
        Anggap Q7..Q0 satu bilangan biner besar, terus pakai cara yang sama:

        - **CLR_L/LD_L bareng** dari NAND Q yang 1 di N − 1. Mod 60: 59 = **0011 1011** → NAND(Q5, Q4, Q3, Q1, Q0). Mod 40: 39 = 0010 0111 → NAND(Q5, Q2, Q1, Q0).
        - **Preset dengan RCO8**: S = 256 − N ke A–D dua chip, LD_L = RCO8'.
        - **Desimal (BCD)**: dua counter mod 10. Chip bawah di-clear di 9; chip atas maju cuma waktu bawah di 9 (ENP = ENT = QD·QA chip bawah).
        """),
        trap("Kalau chip bawah dibatasi di bawah 16 (mod 10, mod 6), RCO-nya **gak pernah** 1. Bikin enable buat tahap berikutnya sendiri (misal QD·QA = 1001 buat desimal).")),

    slide("Jurus: cascade dua 74x163",
        flow("Bit yang dibutuhin k = ⌈log₂ N⌉. k ≤ 8 → dua chip cukup",
             "CLOCK ke dua CLK; CLR_L dan LD_L dua chip disambung bareng",
             "Chip bawah ENP = ENT = 1; chip atas **ENP = ENT = RCO chip bawah**",
             "Nama bit Q0..Q3 (bawah) dan Q4..Q7 (atas)",
             "**Clear/load**: L = N − 1 dalam 8 bit → NAND Q yang 1 di L (cek unik) → CLR_L bareng",
             "**Preset**: S = 256 − N (nibble atas ke chip atas, bawah ke chip bawah), LD_L = RCO8'",
             "**Cek**: tulis state di sekitar carry (…, 0x0F, 0x10) dan di sekitar wrap-around")),

    section("Shift register", "Rantai D flip-flop: data geser satu posisi tiap clock."),

    slide("Shift register dan 74x194",
        md("""
        **SISO** (serial in, serial out): delay n clock. **SIPO** (serial in, parallel out): konversi serial ke paralel.

        **74x194** = shift register universal 4 bit. Input CLK, CLR (**asinkron**), **S1 S0** (mode), **RIN**, **LIN**, data A B C D; output QA QB QC QD.

        | fungsi | S1 | S0 | QA∗ | QB∗ | QC∗ | QD∗ |
        |---|---|---|---|---|---|---|
        | hold | 0 | 0 | QA | QB | QC | QD |
        | geser kanan | 0 | 1 | **RIN** | QA | QB | QC |
        | geser kiri | 1 | 0 | QB | QC | QD | **LIN** |
        | load | 1 | 1 | A | B | C | D |
        """),
        md("Contoh: QA QB QC QD = 1011. Geser kanan dengan RIN = 0 → **0101**. Geser kiri dengan LIN = 1 → **0111**. Tulis state sebagai **QA QB QC QD** kiri ke kanan, kayak gambarnya."),
        tutor("\"Kanan\" = QA → QB → QC → QD (RIN masuk di QA, QD lama hilang). \"Kiri\" kebalikannya (LIN masuk di QD).")),

    slide("Ring counter",
        md("Geser kanan, output terakhir balik ke input serial: **RIN = QD**. Load 1000 dulu (S1S0 = 11), terus S1S0 = 01. Satu angka 1 muter (one-hot):\n\n" + RING_T),
        cards(("Kelebihan", "tiap state di-decode cuma pakai **satu output** flip-flop, tanpa gerbang"),
              ("Kekurangan", "n flip-flop cuma buat n state, dan **gak robust**: kalau noise bikin state aneh (0000, 1100), dia muter di siklus aneh selamanya"),
              ("Self-correcting", "input serial = **NOR semua output kecuali yang digeser keluar**. Angka 1 cuma masuk kalau n−1 bit lain 0. State aneh apa pun masuk siklus normal dalam **n−1 clock**"))),

    slide("Johnson counter",
        md("Balikin **komplemen** output terakhir: **RIN = QD'**. Mulai 0000: register keisi 1, terus keisi 0. **8 state dari 4 flip-flop**:\n\n" + JOHN_T),
        tutor("Tiap state di-decode pakai **satu gerbang 2 input** dari dua bit tetanggaan (kolom terakhir), berapa pun n-nya. Inget: **Ring**: n flip-flop → n state, feedback Q. **Johnson**: n flip-flop → 2n state, feedback Q'.")),

    slide("Jurus: 74x194, ring, Johnson",
        flow("Tulis state sebagai QA QB QC QD (kiri ke kanan)",
             "Tiap clock baca S1 S0: 00 hold; 01 geser kanan (QA baru = RIN); 10 geser kiri (QD baru = LIN); 11 load ABCD",
             "CLR nge-clear **langsung** (asinkron), gak nunggu clock",
             "**Ring**: S1S0 = 01, RIN = QD, load 1000 dulu → 1000, 0100, 0010, 0001",
             "**Johnson**: S1S0 = 01, RIN = QD' (inverter). 0000, 1000, 1100, 1110, 1111, 0111, 0011, 0001",
             "**Cek**: urutannya harus berulang setelah n (ring) atau 2n (Johnson) clock")),

    slide("Cek paham · Johnson",
        quiz("Johnson counter 4 bit (RIN = QD'), state sekarang **1110**. State berikutnya?", ["1111", "0111", "1100", "0001"], 0,
             "Geser kanan, QA baru = QD' = 0' = **1** → 1 + 111 = **1111**. Dari 1111 baru mulai keisi 0: 0111.")),

    slide("Checklist sebelum jawab soal",
        flow("Pin mana yang diikat ke 1 (CLR_L, ENP, ENT, dan LD_L atau gak)? Data input yang gak dipakai: konstan apa aja",
             "Feedback-nya ke **LD_L** atau **CLR_L**? Dua-duanya active-low dan sinkron",
             "State terakhir siklus = state yang memicu gerbang (**N−1** kalau mulai dari 0)",
             "Polaritas gerbang: pin active-low butuh output gerbang **0** di state pemicu (NAND atau inverter)",
             "Tulis seluruh urutan dan hitung state-nya"),
        trap("Decode N bukan N−1; lupa inverter antara RCO (active-high) dan LD_L (active-low); ENT/ENP gak disambung; urutan D…A ketuker; ENT chip atas ke Q bukan RCO.")),
]
