"""Bab 1 · Pengantar logika digital, as a tutor-style lecture deck (Indonesian). Built by make_lecture.py.
Every truth table and gate value on a slide is computed here (logic.sim / logic.ones), not typed by hand."""
from blocks import *  # noqa: F401,F403
from logic import sim, check_circuit, ones

CHAPTER = 1
TITLE = "Pengantar logika digital"
SUB = "Analog vs digital, kombinasional vs sekuensial, gerbang dasar dan truth table"

GATES = ["AND", "OR", "NAND", "NOR", "XOR", "XNOR"]
OP = {"AND": lambda a, b: a & b, "OR": lambda a, b: a | b, "NAND": lambda a, b: 1 - (a & b), "NOR": lambda a, b: 1 - (a | b),
      "XOR": lambda a, b: a ^ b, "XNOR": lambda a, b: 1 - (a ^ b)}
GATE_TABLE = "| A | B | " + " | ".join(GATES) + " |\n|---|---|" + "---|" * len(GATES) + "\n" + \
    "\n".join(f"| {a} | {b} | " + " | ".join(str(OP[g](a, b)) for g in GATES) + " |" for a in (0, 1) for b in (0, 1))

# the example circuit: X = AB, Y = C', F = X + Y
EX = [("G1", "AND", ["A", "B"], "X"), ("G2", "NOT", ["C"], "Y"), ("G3", "OR", ["X", "Y"], "F")]
EXG = [{"name": n, "type": t, "ins": i, "out": o} for n, t, i, o in EX]
check_circuit(EXG, ["A", "B", "C"], {"F": "AB + C'"})
ROWS = [(a, b, c, sim(EXG, {"A": a, "B": b, "C": c})) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
EX_TABLE = "| A B C | X = AB | Y = C' | **F = X + Y** |\n|---|---|---|---|\n" + \
    "\n".join(f"| {a} {b} {c} | {w['X']} | {w['Y']} | **{w['F']}** |" for a, b, c, w in ROWS)
assert [w["F"] for *_, w in ROWS] == [int(m in ones("AB + C'", ["A", "B", "C"])) for m in range(8)]

# the template example: F = (A NAND B) XOR C at A = B = C = 1
T = [("G1", "NAND", ["A", "B"], "X"), ("G2", "XOR", ["X", "C"], "F")]
TW = sim([{"name": n, "type": t, "ins": i, "out": o} for n, t, i, o in T], {"A": 1, "B": 1, "C": 1})
assert (TW["X"], TW["F"]) == (0, 1)

SLIDES = [
    section("Pengantar logika digital", "Bab 1. Fondasinya: sinyal cuma punya **dua nilai**, dan semua rangkaian dibangun dari **gerbang**."),

    slide("Target bab ini",
        goals("Bedain sinyal **analog** sama **digital**",
              "Bedain rangkaian **kombinasional** sama **sekuensial** (yang punya memori)",
              "Hafal 7 **gerbang dasar** dan truth table-nya",
              "Bikin **truth table** dari rangkaian gerbang atau dari ekspresi")),

    slide("Analog vs digital",
        cards(("Analog", "Nilainya bisa **berapa aja** dalam satu rentang: tegangan mikrofon, suhu."),
              ("Digital", "Cuma **dua nilai**: 0 dan 1. Sama aja kayak LOW/HIGH atau FALSE/TRUE, cuma beda nama.")),
        md("**Sistem digital** = rangkaian yang ngolah sinyal yang cuma punya dua nilai. Semua yang dikerjain komputer dibangun dari rangkaian kayak gini."),
        tutor("Kenapa semua \"go digital\" (musik, HP, kamera)? Karena **noise kecil gak bisa ngubah 0 jadi 1**. Jadi sinyal digital tahan gangguan, gampang disalin, disimpan, dan diolah komputer.")),

    slide("Kombinasional vs sekuensial",
        cards(("Kombinasional", "Output cuma tergantung **input sekarang**. Input sama → output sama, selalu. **Gak punya memori.** Contoh: gerbang AND."),
              ("Sekuensial", "Output tergantung input sekarang **dan urutan input sebelumnya**. **Punya memori** (flip-flop yang nyimpen 0/1 dan berubah pas clock).")),
        md("Contoh sekuensial: tombol channel TV. Pencet \"up\" hasilnya beda-beda, tergantung channel sebelumnya."),
        tutor("Tes cepat: **\"Input yang sama bisa ngasih output beda di waktu yang beda?\"** Kalau iya → sekuensial, berarti dia ingat sesuatu. Kombinasional itu Bab 4–6, sekuensial Bab 7–8.")),

    slide("Cek paham · jenis rangkaian",
        quiz("Rangkaian lampu lorong: tiap kali tombol dipencet, lampunya **ganti** (nyala ↔ mati). Ini rangkaian apa?",
             ["Kombinasional, karena inputnya cuma satu tombol", "Sekuensial, karena outputnya tergantung keadaan sebelumnya",
              "Kombinasional, karena outputnya cuma 0 atau 1", "Gak bisa dibikin pakai rangkaian digital"],
             1, "Pencet tombol yang **sama** bisa bikin lampu nyala **atau** mati, tergantung keadaan sebelumnya. Berarti rangkaiannya **ingat** keadaan → **sekuensial**.")),

    slide("Level logika dan notasi",
        md("""
        Di rangkaian beneran, 0 dan 1 itu **rentang tegangan**: tegangan rendah = **0 (LOW)**, tegangan tinggi = **1 (HIGH)**, yang di tengah gak boleh dipakai. Di kuliah kita cuma pakai 0 dan 1 abstraknya.

        | Tulisan | Artinya |
        |---|---|
        | A' (atau garis di atas A) | NOT A (complement) |
        | A·B atau AB | A AND B |
        | A + B | A OR B |
        | sinyal berakhiran **_L** (misal LD_L) | **active-low**: \"aktif\" (ngerjain tugasnya) pas nilainya **0** |
        | bulatan kecil di simbol gerbang | inversi (dibalik) |
        """),
        trap("**+** di aljabar switching itu **OR**, bukan tambah. Jadi **1 + 1 = 1**, bukan 2.")),

    slide("Ukuran IC",
        md("""
        | Kelas | Isinya | Contoh |
        |---|---|---|
        | SSI | 1–20 gerbang | chip isi 4 gerbang NAND |
        | MSI | 20–200 gerbang | decoder, counter |
        | LSI | 200–200.000 gerbang | memori kecil |
        | VLSI | lebih dari 1.000.000 transistor | prosesor |
        """),
        tutor("Ini cukup dikenal aja. Yang bakal sering lu ketemu di Bab 6 dan 8 itu chip **MSI** kayak 74x138 (decoder) dan 74x163 (counter).")),

    section("Gerbang dasar", "Semua yang ada di mata kuliah ini dibangun dari 7 gerbang ini. Hafalin aturan sama truth table-nya."),

    slide("Tujuh gerbang",
        figure("img/lecture/ch1-gates.svg"),
        cards(("NOT", "output = **kebalikan** input: A'"),
              ("AND", "1 cuma kalau **semua** input 1"),
              ("OR", "1 kalau **minimal satu** input 1"),
              ("NAND", "AND terus dibalik (tambah bulatan)"),
              ("NOR", "OR terus dibalik"),
              ("XOR", "1 kalau inputnya **beda** (jumlah 1-nya ganjil)"),
              ("XNOR", "1 kalau inputnya **sama**")),
        tutor("NAND dan NOR itu cuma AND dan OR yang dikasih **bulatan** di outputnya. Jadi sebenernya lu cuma perlu hafal 4: NOT, AND, OR, XOR.")),

    slide("Truth table semua gerbang",
        md(GATE_TABLE),
        tutor("Trik hafalan: **AND** cuma punya satu 1 (di 1,1). **OR** cuma punya satu 0 (di 0,0). NAND dan NOR itu kebalikan persisnya. XOR = \"A atau B, tapi jangan dua-duanya\"."),
        trap("Jangan ketuker **NOR** (1 cuma di 0,0) sama **XNOR** (1 di 0,0 **dan** 1,1).")),

    slide("Cek paham · gerbang",
        quiz("Gerbang mana yang outputnya **0** cuma untuk input A = 1, B = 1?",
             ["AND", "NOR", "NAND", "XNOR"], 2,
             "NAND = kebalikan AND. AND cuma 1 di (1,1), jadi NAND cuma **0** di (1,1).")),

    section("Baca rangkaian", "Dari gambar gerbang ke truth table: kerjain gerbang demi gerbang dari input ke output."),

    slide("Contoh: F = AB + C'",
        circuit(["A", "B", "C"], EX, ["F"], {"A": 1, "B": 0, "C": 1}, "X = AB, Y = C', F = X + Y",
                notes={f"{a}{b}{c}": f"X = {a}·{b} = {w['X']}, Y = {c}' = {w['Y']}, F = {w['X']} + {w['Y']} = **{w['F']}**." for a, b, c, w in ROWS}),
        md("Klik A, B, C. Tiap gerbang nyala ngikutin aliran sinyal, persis kayak lu ngerjain di kertas.")),

    slide("Truth table-nya",
        md(EX_TABLE),
        md("3 input → **2³ = 8 baris**. Tiap output gerbang dikasih nama (X, Y) dan dapet kolom sendiri."),
        tutor("Di ujian: tulis **kolom perantara** (X, Y). Lebih jarang salah, dan kalau salah di ujung pun masih dapet nilai sebagian.")),

    slide("Jurus: hitung output buat input tertentu",
        flow("Tulis nilai input di sebelah namanya",
             "Cari gerbang yang inputnya udah ada semua (level pertama), hitung pakai truth table-nya",
             "Tulis hasilnya di kabel (kasih nama X, Y, …), pindah ke level berikutnya",
             "Ulangi sampai ketemu output F",
             "**Cek**: NAND/NOR/XNOR udah dibalik belum? AND = 1 cuma kalau semua 1, OR = 0 cuma kalau semua 0"),
        steps("X = A NAND B = 1 NAND 1\nF = X XOR C = 0 XOR 1",
              [(1, [["A", 1], ["B", 1]], f"X = {TW['X']}", "Level pertama: NAND(1, 1). AND-nya 1, dibalik → **0**."),
               (2, [["X", TW["X"]], ["C", 1]], f"F = {TW['F']}", "XOR(0, 1): inputnya beda → **1**.")],
              "F = (A NAND B) XOR C, dengan A = B = C = 1")),

    slide("Jurus: truth table dari ekspresi",
        flow("Hitung jumlah variabel n. Tabelnya punya **2ⁿ baris**",
             "Tulis barisnya urut biner: 000, 001, 010, …, 111 (biar gak ada yang kelewat atau dobel)",
             "Bikin satu kolom buat tiap bagian ekspresi (C', AB, …)",
             "Isi **per kolom**, bukan per baris: lebih cepet dan lebih jarang salah",
             "Kolom terakhir = F. **Cek**: jumlah barisnya 2ⁿ, dan coba hitung satu baris langsung dari ekspresinya")),

    slide("Cek paham · truth table",
        quiz("F = A'B + C. Ada **berapa baris** di truth table-nya yang F = 1?",
             ["3", "4", "5", "6"], 2,
             "C = 1 → 4 baris (001, 011, 101, 111). Ditambah A'B = 1 waktu C = 0 → baris 010. Total **5**.")),

    slide("Gambaran besar mata kuliah",
        md("""
        | Bagian | Bab |
        |---|---|
        | Sistem bilangan | 2 |
        | Aljabar switching, K-map | 4 |
        | VHDL (HDL) | 5 |
        | Decoder, MUX, PLD | 6 |
        | Flip-flop, state machine | 7 |
        | Counter, shift register | 8 |
        """),
        tutor("**HDL** (VHDL, Verilog) = nulis hardware dalam bentuk teks. **Device programmable** (PLA, PAL, FPGA) = logikanya bisa \"diprogram\" setelah chip-nya jadi. Dua-duanya muncul lagi nanti.")),
]
assert len(ones("A'B + C", ["A", "B", "C"])) == 5
