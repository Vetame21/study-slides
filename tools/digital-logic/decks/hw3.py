"""PR 3 (Sep 18) · Karnaugh maps, as a tutor-style deck (Indonesian). Built by make_learn.py.
Every K-map is checked with logic.check_kmap: each group is exactly its term, covers no 0, all 1s are covered,
and the sum is as small as the true minimum (found by trying every set of prime implicants)."""
from blocks import *  # noqa: F401,F403
from common import *  # noqa: F401,F403
from logic import check_kmap, minimal_sums, ones

CHAPTER = 3
TITLE = "Karnaugh map"
SUB = "PR 18 Sep: sum-of-products minimal pakai K-map, termasuk don't care"


SLIDES = [
    section("Karnaugh map", "PR 18 Sep. Truth table yang digambar jadi **kotak-kotak**, biar suku yang bisa digabung **keliatan**."),

    slide("Soal PR-nya",
        md("""
        **1.** Pakai K-map, cari sum-of-products minimal: (1) F(x,y,z) = Σ(1, 3, 5, 6, 7)  (2) F(w,x,y,z) = Σ(1, 4, 5, 6, 7, 9, 14, 15)

        **2.** Sama, tapi ada **don't care** d(…): (1) F(w,x,y,z) = Σ(0, 1, 2, 8, 11) + d(3, 9, 15)  (2) F(A,B,C,D) = Σ(1, 5, 12, 13, 14, 15) + d(7, 9)
        """),
        tutor("""
        Di PR 2 kita nyederhanain pakai teorema, dan itu gampang **kelewat** satu langkah. K-map itu cara **visual** buat ngelakuin combining (XY + XY' = X) sekaligus, dan hasilnya pasti minimal kalau grupnya bener.
        """)),

    slide("Target PR ini",
        goals("Gambar K-map **3 dan 4 variabel** dengan nomor sel yang bener",
              "Bikin **grup** sesuai aturan (1, 2, 4, 8 sel, boleh nyambung lewat pinggir)",
              "Baca **suku** dari tiap grup",
              "Pakai **don't care** biar grupnya lebih gede")),

    section("Bentuk K-map", "Kunci utamanya: sel yang **sebelahan** cuma beda **1 bit**."),

    slide("Urutan 00, 01, 11, 10",
        md("""
        Baris dan kolom diurutkan pakai **kode Gray**: **00, 01, 11, 10**. Bukan 00, 01, 10, 11.

        Nomor sel di peta 4 variabel (baris = wx, kolom = yz):

        | wx \\ yz | 00 | 01 | 11 | 10 |
        |---|---|---|---|---|
        | **00** | 0 | 1 | 3 | 2 |
        | **01** | 4 | 5 | 7 | 6 |
        | **11** | 12 | 13 | 15 | 14 |
        | **10** | 8 | 9 | 11 | 10 |

        Peta 3 variabel (baris = x, kolom = yz): baris atas **0 1 3 2**, baris bawah **4 5 7 6**.
        """),
        trap("Nomor selnya **gak urut**: 3 sebelum 2, dan baris 11 (12–15) sebelum baris 10 (8–11). Ini yang paling sering salah pas ngisi peta.")),

    slide("Siapa tetangga siapa?",
        cards(("Kiri-kanan, atas-bawah", "beda tepat 1 bit → bisa digabung"),
              ("Pinggir nyambung", "kolom paling kiri tetangga kolom paling kanan (0 dan 2, 4 dan 6, …)"),
              ("Atas-bawah nyambung", "baris paling atas tetangga baris paling bawah (0 dan 8, 1 dan 9, …)"),
              ("Diagonal", "**bukan** tetangga: beda 2 bit")),
        tutor("Bayangin petanya digulung jadi **donat**: pinggir kiri nempel kanan, atas nempel bawah. Makanya 4 pojok (0, 2, 8, 10) bisa jadi satu grup.")),

    slide("Aturan grup",
        flow("Grup isinya **1, 2, 4, 8, atau 16** sel, bentuk **persegi panjang** (boleh lewat pinggir). Grup 3 atau 6 sel **gak boleh**.",
             "Isinya cuma **1** (dan d kalau mau). **Gak boleh** ada 0.",
             "Bikin grup **segede mungkin**: makin gede grupnya, makin pendek sukunya.",
             "Bikin grup **sesedikit mungkin**, tapi **semua 1** harus kena minimal sekali. Grup boleh tumpang tindih.",
             "Mulai dari 1 yang **cuma punya satu cara** buat digabung. Grup itu pasti kepake (essential)."),
        tutor("Cara baca suku dari grup: liat variabel mana yang **nilainya sama** di semua sel grup. Yang **berubah-ubah**, dibuang. Grup 2 sel → buang 1 variabel, 4 sel → buang 2, 8 sel → buang 3.")),

    section("Soal 1: tanpa don't care", "Ikutin animasinya: ◀ ▶ atau Putar."),

    slide("Soal 1(1) · 3 variabel",
        km("xyz", [1, 3, 5, 6, 7], [], [
            ("z", "Kolom 01 dan 11 itu semua sel yang **z = 1**: 1, 3, 5, 7. Grup 4 sel → x dan y berubah-ubah, dibuang. Sisa: **z**."),
            ("xy", "Tinggal sel 6. Gabung sama 7 (tetangganya): x = 1, y = 1, z berubah → **xy**. Sel 7 kepake dua kali, gak apa-apa.")],
           "F(x,y,z) = Σ(1, 3, 5, 6, 7)"),
        tutor("Jawaban: **F = z + xy**. Cek: suku z itu 4 minterm sekaligus. Di canonical sum butuh 5 suku 3 variabel, di sini cuma 2 suku.")),

    slide("Soal 1(2) · 4 variabel",
        km("wxyz", [1, 4, 5, 6, 7, 9, 14, 15], [], [
            ("x'y'z", "Mulai dari yang paling susah: sel **9**. Tetangganya cuma 1 (8, 11, 13 nol). Jadi grup {1, 9}: x = 0, y = 0, z = 1 → **x'y'z**."),
            ("w'x", "Baris **wx = 01** isinya 1 semua: 4, 5, 7, 6. Grup 4 sel → **w'x**."),
            ("xy", "Sel 14 dan 15 belum kena. Gabung sama 6 dan 7 di atasnya: kotak 2×2, x = 1, y = 1 → **xy**.")],
           "F(w,x,y,z) = Σ(1, 4, 5, 6, 7, 9, 14, 15)"),
        trap("Jangan bikin grup {1, 5} buat sel 1. Sel 5 udah kena w'x, dan sel 9 tetep butuh grup sendiri. Mulai dari sel yang pilihannya **paling sedikit**.")),

    section("Soal 2: pakai don't care", "d = kombinasi input yang gak pernah kejadian, jadi nilainya bebas."),

    slide("Don't care itu apa?",
        md("""
        **d** artinya \"terserah\": boleh dianggap **1** kalau bikin grup lebih gede, boleh dianggap **0** kalau gak kepake.

        Contoh: input BCD cuma 0–9, jadi kombinasi 10–15 gak pernah muncul. Output-nya di situ terserah kita.
        """),
        cards(("Boleh", "masukin d ke grup biar grupnya jadi 4 atau 8 sel"),
              ("Gak wajib", "d gak harus kena grup. Yang **wajib** kena cuma 1"),
              ("Jangan", "bikin grup yang isinya **cuma d**. Itu nambah suku tanpa guna"))),

    slide("Soal 2(1)",
        km("wxyz", [0, 1, 2, 8, 11], [3, 9, 15], [
            ("w'x'", "Baris **wx = 00**: 0, 1, 2 itu 1, dan **3 = d**. Anggap d = 1 → grup 4 sel → **w'x'**."),
            ("x'y'", "Sel 8: gabung sama 0, 1, 9 (**9 = d**). Kotak 2×2 lewat pinggir atas-bawah: x = 0, y = 0 → **x'y'**."),
            ("x'z", "Sel 11: gabung sama 1, 3, 9 (3 dan 9 = d). x = 0, z = 1 → **x'z**. d 15 gak dipakai, gak apa-apa.")],
           "F = Σ(0, 1, 2, 8, 11) + d(3, 9, 15)"),
        tutor("Jawaban: **F = w'x' + x'y' + x'z**. Tanpa d, sel 11 cuma bisa grup 1 sel (wx'yz, 4 literal). Dengan d jadi x'z, cuma 2 literal.")),

    slide("Soal 2(2)",
        km("ABCD", [1, 5, 12, 13, 14, 15], [7, 9], [
            ("AB", "Baris **AB = 11**: 12, 13, 15, 14 semuanya 1 → **AB**."),
            ("C'D", "Kolom **CD = 01**: 1, 5, 13 itu 1, dan **9 = d**. Anggap 9 = 1 → satu kolom penuh → **C'D**. d 7 gak perlu.")],
           "F = Σ(1, 5, 12, 13, 14, 15) + d(7, 9)"),
        trap("Kalau d 9 gak dipakai, sel 1 cuma bisa digabung sama 5 → A'C'D (3 literal). Hasilnya masih bener, tapi **bukan minimal**, dan soalnya minta minimal.")),

    slide("Coba sendiri",
        md("Klik sel buat ngisi: kosong → 1 → d → kosong. Peta ini langsung nunjukin jawaban minimalnya. Masukin soal PR atau latihan di bawah buat ngecek kerjaan lu."),
        demo("kmap")),

    slide("Ringkasan",
        cards(("Urutan", "00, 01, **11, 10**. Nomor sel 0 1 3 2 / 4 5 7 6 / 12 13 15 14 / 8 9 11 10"),
              ("Grup", "1/2/4/8 sel, persegi panjang, boleh lewat pinggir, segede mungkin, sesedikit mungkin"),
              ("Suku", "variabel yang **tetap** di grup. 1 → biasa, 0 → pakai '"),
              ("Don't care", "pakai kalau bikin grup lebih gede, gak wajib kena")),
        md("""
        | Soal PR | Jawaban minimal |
        |---|---|
        | 1(1) | F = z + xy |
        | 1(2) | F = w'x + xy + x'y'z |
        | 2(1) | F = w'x' + x'y' + x'z |
        | 2(2) | F = AB + C'D |
        """)),

    section("Latihan: peta baru", "Gambar petanya di kertas, bikin grupnya, baru pilih. Bisa juga dicek di slide \"Coba sendiri\"."),

    slide("Latihan 1 · 3 variabel",
        kmap_quiz("**F(x,y,z) = Σ(0, 2, 4, 5, 6)** minimalnya…", "xyz", [0, 2, 4, 5, 6], [],
                  ["z' + xy'", "x'z' + xz' + xy'", "z' + xy", "x' + y'z'"],
                  "Sel 0, 2, 4, 6 = semua **z = 0** (kolom 00 dan 10, nyambung lewat pinggir) → **z'**. Sisa sel 5: gabung sama 4 → x = 1, y = 0 → **xy'**. Pilihan kedua bener fungsinya tapi **gak minimal**.")),

    slide("Latihan 2 · empat pojok",
        kmap_quiz("**F(w,x,y,z) = Σ(0, 2, 5, 7, 8, 10, 13, 15)** minimalnya…", "wxyz", [0, 2, 5, 7, 8, 10, 13, 15], [],
                  ["x'z' + xz", "w'x'z' + wx'z' + xz", "x'z + xz'", "y'z' + yz"],
                  "Empat pojok 0, 2, 8, 10 itu satu grup (petanya nyambung kayak donat) → **x'z'**. Tengah 5, 7, 13, 15 → **xz**.")),

    slide("Latihan 3 · pakai don't care",
        kmap_quiz("**F(w,x,y,z) = Σ(2, 3, 7, 9, 11, 13) + d(1, 10, 15)** minimalnya…", "wxyz", [2, 3, 7, 9, 11, 13], [1, 10, 15],
                  ["yz + x'y + wz", "w'yz + x'yz' + wx'z + wxy'z", "x'y + wz", "yz + x'z + wz"],
                  "{3, 7, 11, 15} → **yz** (15 = d). {2, 3, 10, 11} → **x'y** (10 = d). {9, 11, 13, 15} → **wz**. Pilihan terakhir salah: x'z kena sel 1 (d, boleh) tapi gak nutup sel 2.")),

    slide("Latihan 4 · kolom pinggir",
        kmap_quiz("**F(A,B,C,D) = Σ(0, 3, 4, 7, 8, 12) + d(11, 15)** minimalnya…", "ABCD", [0, 3, 4, 7, 8, 12], [11, 15],
                  ["C'D' + CD", "C'D' + A'CD", "A'C'D' + CD", "D' + CD"],
                  "Kolom **CD = 00** penuh (0, 4, 12, 8) → **C'D'**. Kolom **CD = 11**: 3, 7 plus d 15, 11 → penuh → **CD**. Tanpa d jadi A'CD, lebih panjang.")),

    slide("Latihan 5 · aturan",
        quiz("Grup mana yang **boleh** di K-map 4 variabel?",
             ["Sel 0, 1, 3 (tiga sel sebaris)", "Sel 0 dan 5 (diagonal)", "Sel 0, 2, 8, 10 (empat pojok)", "Sel 1, 2 (tetangga di kolom 01 dan 10)"], 2,
             "Empat pojok nyambung lewat pinggir kiri-kanan **dan** atas-bawah → grup 4 sel, sah (x'z'). Grup 3 sel gak boleh, diagonal bukan tetangga, dan kolom 01 sama 10 gak sebelahan (beda 2 bit).")),
]
