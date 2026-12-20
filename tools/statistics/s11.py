"""S11: joint distributions."""
from statlib import S, D, Q, F
from statlib import _save, _t

CHAPTER = ("S11. Joint Probability Distributions", "S11. Distribusi Peluang Bersama")
QUIZ_CHAPTER = CHAPTER
P = "S11 summary p. "


def figures():
    # the meeting problem: unit square, the band |x − y| ≤ 1/6 shaded
    W = H = 230
    L, T, s = 34, 12, 180
    X = lambda x: L + s * x  # noqa: E731
    Y = lambda y: T + s * (1 - y)  # noqa: E731
    d = 1 / 6
    band = [(0, 0), (d, 0), (1, 1 - d), (1, 1), (1 - d, 1), (0, d)]
    body = [f'<path d="M{" L".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in band)} Z" class="cell on"/>',
            f'<rect x="{X(0)}" y="{Y(1)}" width="{s}" height="{s}" fill="none" class="ax"/>',
            _t(X(0.75), Y(0.25) + 4, "Y first, X late", "m", 11), _t(X(0.25), Y(0.78) + 4, "X first, Y late", "m", 11),
            _t(X(0), Y(0) + 16, "5:00", "t", 11), _t(X(1), Y(0) + 16, "6:00", "t", 11),
            _t(X(0.5), Y(0) + 16, "x", "t", 12), _t(L - 12, Y(0.5), "y", "t", 12)]
    _save("s11-meet", W, H, body)


SLIDES = [
    D("WHAT", ("The Joint PMF", "PMF Bersama"),
      ("p(x, y) = P(X = x and Y = y) gives every pair a probability; the whole table adds to 1, and an event is a set of cells.",
       "p(x, y) = P(X = x dan Y = y) memberi setiap pasangan sebuah peluang; seluruh tabel berjumlah 1, dan sebuah kejadian "
       "adalah sekumpulan sel."),
      ("A seating chart: each seat (row, column) has its own chance of being taken.",
       "Denah tempat duduk: setiap kursi (baris, kolom) punya peluang sendiri untuk ditempati."),
      ("Deductibles X (auto: 100, 500, 1000) and Y (home: 500, 1000, 5000), rows .30 .05 0 / .15 .20 .05 / .10 .10 .05. "
       "P(X = Y) = .15 + .10 = .25; P(X ≥ 500) = bottom two rows = .65.",
       "Potongan X (mobil: 100, 500, 1000) dan Y (rumah: 500, 1000, 5000), baris .30 .05 0 / .15 .20 .05 / .10 .10 .05. "
       "P(X = Y) = .15 + .10 = .25; P(X ≥ 500) = dua baris bawah = .65."),
      ("Each cell is one outcome of the pair, so an event is just the cells where it happens. Shade them first, then add. "
       "Only the whole table adds to 1, not each row.",
       "Setiap sel adalah satu hasil pasangan, jadi kejadian hanyalah sel-sel tempat ia terjadi. Arsir dulu, lalu "
       "jumlahkan. Hanya seluruh tabel yang berjumlah 1, bukan setiap baris."),
      (("Must each row of a joint table add to 1?", "No, only the whole table."),
       ("Apakah setiap baris tabel bersama harus berjumlah 1?", "Tidak, hanya seluruh tabel."))),
    D("HOW", ("Marginal Distributions", "Distribusi Marginal"),
      ("Add across a row to get pX(x), down a column to get pY(y).",
       "Jumlahkan sepanjang baris untuk pX(x), sepanjang kolom untuk pY(y)."),
      ("Totals written in the margin of the table, hence the name.", "Total yang ditulis di pinggir (margin) tabel, karena itu namanya."),
      ("Deductibles: pX = .35, .40, .25 and pY = .55, .35, .10. An event about X alone needs only pX.",
       "Potongan: pX = .35, .40, .25 dan pY = .55, .35, .10. Kejadian tentang X saja hanya butuh pX."),
      ("Summing over all y collects every way X = x can happen. Marginals come from the joint table, but the joint "
       "table cannot be rebuilt from the marginals unless X and Y are independent.",
       "Menjumlahkan semua y mengumpulkan semua cara X = x bisa terjadi. Marginal berasal dari tabel bersama, tetapi tabel "
       "bersama tidak bisa dibangun ulang dari marginal kecuali X dan Y saling bebas."),
      (("How do you get pX from the joint table?", "Add each row."), ("Bagaimana mendapat pX dari tabel bersama?", "Jumlahkan tiap baris.")),
      formula=["p_X(x)=\\sum_y p(x,y)"]),
    D("REMEMBER", ("Independence Needs Every Cell", "Kebebasan Butuh Setiap Sel"),
      ("X and Y are independent only if p(x, y) = pX(x)·pY(y) for every pair. One failing cell proves dependence.",
       "X dan Y saling bebas hanya jika p(x, y) = pX(x)·pY(y) untuk setiap pasangan. Satu sel yang gagal membuktikan ketergantungan."),
      ("One honest answer does not make a witness honest; one lie is enough to doubt them.",
       "Satu jawaban jujur tidak membuat saksi jujur; satu kebohongan cukup untuk meragukannya."),
      ("Rows .10 .10 / .10 .30 / .30 .10, pX = .2, .4, .4, pY = .5, .5. Cell (0, 0): .2·.5 = .10 ✓. Cell (1, 0): "
       ".4·.5 = .20, but the table says .10 ✗, so dependent.",
       "Baris .10 .10 / .10 .30 / .30 .10, pX = .2, .4, .4, pY = .5, .5. Sel (0, 0): .2·.5 = .10 ✓. Sel (1, 0): "
       ".4·.5 = .20, tetapi tabel .10 ✗, jadi bergantung."),
      ("Fast test: a 0 cell whose row and column totals are positive means dependent, because the product cannot be 0. "
       "In the deductible table p(100, 5000) = 0 but (.35)(.10) ≠ 0.",
       "Tes cepat: sel bernilai 0 dengan total baris dan kolom positif berarti bergantung, karena hasil kalinya tidak "
       "mungkin 0. Di tabel potongan p(100, 5000) = 0 tetapi (.35)(.10) ≠ 0."),
      (("One cell matches pX·pY. Are X and Y independent?", "Not enough: check every cell."),
       ("Satu sel cocok dengan pX·pY. Apakah X dan Y saling bebas?", "Belum cukup: cek setiap sel."))),
    D("HOW", ("Building a Table by Multiplying", "Membangun Tabel dengan Mengalikan"),
      ("If X and Y are independent, every cell is pX(x)·pY(y). If Y depends on X, use p(x, y) = pX(x)·p(y | x).",
       "Jika X dan Y saling bebas, setiap sel adalah pX(x)·pY(y). Jika Y bergantung pada X, pakai p(x, y) = pX(x)·p(y | x)."),
      ("Two dice thrown separately: the chance of a pair is just the product of the two chances.",
       "Dua dadu dilempar terpisah: peluang sepasang hasil hanyalah hasil kali dua peluangnya."),
      ("Hospitals, pX = .1, .2, .3, .2, .2 and pY = .1, .3, .4, .2: p(2, 1) = .3·.3 = .09; P(X ≤ 1, Y ≤ 1) = (.3)(.4) = .12; "
       "at least one empty = .1 + .1 − .01 = .19. Cameras: P(X = 4, Y = 2) = .15·C(4,2)(.6)²(.4)² = .0518.",
       "Rumah sakit, pX = .1, .2, .3, .2, .2 dan pY = .1, .3, .4, .2: p(2, 1) = .3·.3 = .09; P(X ≤ 1, Y ≤ 1) = "
       "(.3)(.4) = .12; paling sedikit satu kosong = .1 + .1 − .01 = .19. Kamera: P(X = 4, Y = 2) = .15·C(4,2)(.6)²(.4)² = .0518."),
      ("Independence means knowing X tells you nothing about Y, so you just multiply. Decide first whether the second "
       "variable depends on the first.",
       "Kebebasan berarti mengetahui X tidak memberi tahu apa pun tentang Y, jadi tinggal kalikan. Putuskan dulu apakah "
       "variabel kedua bergantung pada yang pertama."),
      (("Independent, pX(2) = .3, pY(1) = .3. p(2, 1)?", ".09."), ("Bebas, pX(2) = .3, pY(1) = .3. p(2, 1)?", ".09."))),
    D("WHAT", ("Joint Densities: Probability Is Volume", "Densitas Bersama: Peluang adalah Volume"),
      ("For two continuous variables, P[(X, Y) ∈ A] = ∬_A f(x, y) dx dy; a marginal integrates the other variable out.",
       "Untuk dua variabel kontinu, P[(X, Y) ∈ A] = ∬_A f(x, y) dx dy; marginal mengintegralkan variabel lainnya."),
      ("A sheet of dough of uneven thickness: the dough over a region is its volume.",
       "Lembaran adonan yang tebalnya tidak rata: adonan di atas suatu daerah adalah volumenya."),
      ("Bank windows f = (6/5)(x + y²) on the unit square: total 1. Marginal fX(x) = (6/5)x + 2/5. Mixed nuts f = 24xy on "
       "x, y ≥ 0, x + y ≤ 1: fX(x) = ∫₀^(1−x) 24xy dy = 12x(1 − x)², and P(X + Y ≤ .5) = 1/16.",
       "Loket bank f = (6/5)(x + y²) di persegi satuan: total 1. Marginal fX(x) = (6/5)x + 2/5. Kacang campur f = 24xy "
       "di x, y ≥ 0, x + y ≤ 1: fX(x) = ∫₀^(1−x) 24xy dy = 12x(1 − x)², dan P(X + Y ≤ .5) = 1/16."),
      ("Draw the region, write the limits, integrate inside first. On a triangle the inner limit depends on the outer "
       "variable: letting y run 0 to 1 would cover the whole square and give 6, not 1.",
       "Gambar daerahnya, tulis batasnya, integralkan bagian dalam dulu. Di segitiga, batas dalam bergantung pada variabel "
       "luar: membiarkan y dari 0 ke 1 akan menutupi seluruh persegi dan memberi 6, bukan 1."),
      (("f = 24xy on the triangle x + y ≤ 1. Inner limits for y?", "0 to 1 − x."),
       ("f = 24xy di segitiga x + y ≤ 1. Batas dalam untuk y?", "0 sampai 1 − x.")),
      formula=["f_X(x)=\\int f(x,y)\\,dy"]),
    D("REMEMBER", ("Continuous Independence", "Kebebasan untuk Kontinu"),
      ("Continuous X and Y are independent when f(x, y) = g(x)h(y) AND the region is a rectangle.",
       "X dan Y kontinu saling bebas jika f(x, y) = g(x)h(y) DAN daerahnya persegi panjang."),
      ("On a triangle, a large x leaves little room for y, so they are tied together.",
       "Di segitiga, x yang besar menyisakan sedikit ruang untuk y, jadi keduanya terikat."),
      ("(6/5)(x + y²) on the square: no product, dependent. 24xy on the triangle: product but not a rectangle, dependent. "
       "e^(−x−y) on x, y ≥ 0: independent. Two lifetimes with means 1000 and 1200 h: P(both ≥ 1500) = e^(−1.5)e^(−1.25) = .0639.",
       "(6/5)(x + y²) di persegi: bukan hasil kali, bergantung. 24xy di segitiga: hasil kali tetapi bukan persegi panjang, "
       "bergantung. e^(−x−y) di x, y ≥ 0: bebas. Dua umur dengan rata-rata 1000 dan 1200 jam: P(keduanya ≥ 1500) = "
       "e^(−1,5)e^(−1,25) = .0639."),
      ("Knowing X limits which Y are possible on a triangle or disc, and that alone is dependence.",
       "Mengetahui X membatasi Y yang mungkin di segitiga atau cakram, dan itu saja sudah ketergantungan."),
      (("f = 24xy on a triangle. Independent?", "No, the region is not a rectangle."),
       ("f = 24xy di segitiga. Bebas?", "Tidak, daerahnya bukan persegi panjang."))),
    D("HOW", ("Conditional Distributions", "Distribusi Bersyarat"),
      ("p(y | x) = p(x, y)/pX(x): take one row and divide by its total. Same for densities: f(y | x) = f(x, y)/fX(x).",
       "p(y | x) = p(x, y)/pX(x): ambil satu baris dan bagi dengan totalnya. Sama untuk densitas: f(y | x) = f(x, y)/fX(x)."),
      ("Zooming in on one row of the table and treating it as the whole world.",
       "Memperbesar satu baris tabel dan menganggapnya sebagai seluruh dunia."),
      ("Petrol station, row X = 1 is .08 .20 .06 with total .34: given X = 1, Y = 0, 1, 2 has 4/17, 10/17, 3/17. Bank: "
       "P(Y ≤ .5 | X = .8) = .390 against P(Y ≤ .5) = .350.",
       "Pom bensin, baris X = 1 adalah .08 .20 .06 dengan total .34: diketahui X = 1, Y = 0, 1, 2 punya 4/17, 10/17, 3/17. "
       "Bank: P(Y ≤ .5 | X = .8) = .390 dibanding P(Y ≤ .5) = .350."),
      ("Once X = x is known, only that row can happen, so its cells are rescaled to add to 1. If X and Y are independent, "
       "every conditional equals the marginal.",
       "Setelah X = x diketahui, hanya baris itu yang bisa terjadi, jadi selnya diskalakan ulang supaya berjumlah 1. Jika "
       "X dan Y bebas, setiap distribusi bersyarat sama dengan marginalnya."),
      (("Row .08, .20, .06. P(Y = 1 | X = 1)?", "10/17."), ("Baris .08, .20, .06. P(Y = 1 | X = 1)?", "10/17.")),
      formula=["p_{Y|X}(y\\mid x)=\\frac{p(x,y)}{p_X(x)}"]),
    D("HOW", ("Constant Density: Probability Is an Area Ratio", "Densitas Konstan: Peluang adalah Rasio Luas"),
      ("If the joint density is constant, P(A) = area of A ÷ area of the whole region.",
       "Jika densitas bersama konstan, P(A) = luas A ÷ luas seluruh daerah."),
      ("Throwing darts blindly at a board: the chance of a zone is its share of the board.",
       "Melempar anak panah dengan mata tertutup ke papan: peluang suatu zona adalah bagiannya dari papan."),
      ("Two friends arrive uniformly between 5:00 and 6:00 and each waits 10 minutes. They meet when |x − y| ≤ 1/6: "
       "1 − 2·½(5/6)² = 1 − 25/36 = 11/36 ≈ .306.",
       "Dua teman datang uniform antara 5:00 dan 6:00 dan masing-masing menunggu 10 menit. Mereka bertemu jika "
       "|x − y| ≤ 1/6: 1 − 2·½(5/6)² = 1 − 25/36 = 11/36 ≈ .306."),
      ("The band is not a rectangle of width 1/3: its corners are cut off, so 1/3 is slightly too big. The two missing "
       "corners are triangles with legs 5/6.",
       "Pitanya bukan persegi panjang selebar 1/3: sudutnya terpotong, jadi 1/3 sedikit terlalu besar. Dua sudut yang "
       "hilang adalah segitiga dengan kaki 5/6."),
      (("Probability the two friends meet?", "11/36 ≈ .306."), ("Peluang dua teman bertemu?", "11/36 ≈ .306.")),
      images=[("s11-meet.svg", ("They meet in the shaded band |x − y| ≤ 1/6", "Mereka bertemu di pita terarsir |x − y| ≤ 1/6"))]),
    S("REMEMBER", ("S11 Cheat Sheet", "Ringkasan S11"),
      ("Event = set of cells; add them (∬ f for continuous).\nMarginal: row/column total, ∫ f dy.\n"
       "Independent: EVERY cell = pX·pY; continuous: product form on a rectangle.\nConditional: row ÷ row total.\n"
       "Constant density: area ratio.",
       "Kejadian = sekumpulan sel; jumlahkan (∬ f untuk kontinu).\nMarginal: total baris/kolom, ∫ f dy.\n"
       "Bebas: SETIAP sel = pX·pY; kontinu: bentuk hasil kali di persegi panjang.\nBersyarat: baris ÷ total baris.\n"
       "Densitas konstan: rasio luas."),
      (("How do you get a conditional distribution from a joint table?", "Divide the row by its total."),
       ("Bagaimana mendapat distribusi bersyarat dari tabel bersama?", "Bagi baris dengan totalnya."))),
]

QUIZ = [
    F(P + "2", ("Deductibles: rows X = 100: .30 .05 0; X = 500: .15 .20 .05; X = 1000: .10 .10 .05 (columns Y = 500, 1000, 5000). P(X = Y)?",
                "Potongan: baris X = 100: .30 .05 0; X = 500: .15 .20 .05; X = 1000: .10 .10 .05 (kolom Y = 500, 1000, 5000). P(X = Y)?"),
      [".25", "0.25", "0,25"], ("Cells (500, 500) and (1000, 1000): .15 + .10 = .25.", "Sel (500, 500) dan (1000, 1000): .15 + .10 = .25.")),
    F(P + "3", ("Same table. pY(500)? (marginal of Y at 500)", "Tabel yang sama. pY(500)? (marginal Y di 500)"),
      [".55", "0.55", "0,55"], ("Column total: .30 + .15 + .10 = .55.", "Total kolom: .30 + .15 + .10 = .55.")),
    Q(P + "4–5", ("In a joint table, p(0, 0) = 0.10 equals P(X = 0)·P(Y = 0) = 0.20·0.50. Are X and Y independent?",
                  "Dalam tabel bersama, p(0, 0) = 0,10 sama dengan P(X = 0)·P(Y = 0) = 0,20·0,50. Apakah X dan Y saling bebas?"),
      [("Yes, the product rule holds", "Ya, aturan hasil kali berlaku"), ("No, they are dependent", "Tidak, mereka bergantung"),
       ("Not enough information", "Informasi belum cukup")], 2,
      ("One matching cell proves nothing; independence needs every cell.", "Satu sel yang cocok tidak membuktikan apa pun; kebebasan butuh setiap sel.")),
    F(P + "6", ("Independent hospitals: pX = .1, .2, .3, .2, .2 (x = 0..4), pY = .1, .3, .4, .2 (y = 0..3). P(at least one hospital empty)?",
                "Rumah sakit bebas: pX = .1, .2, .3, .2, .2 (x = 0..4), pY = .1, .3, .4, .2 (y = 0..3). P(paling sedikit satu rumah sakit kosong)?"),
      [".19", "0.19", "0,19"], ("P(X = 0) + P(Y = 0) − both = .1 + .1 − .01 = .19.", "P(X = 0) + P(Y = 0) − keduanya = .1 + .1 − .01 = .19.")),
    Q(P + "8", ("f(x, y) = 24xy for x, y ≥ 0, x + y ≤ 1. Marginal fX(x)?", "f(x, y) = 24xy untuk x, y ≥ 0, x + y ≤ 1. Marginal fX(x)?"),
      ["12x", "12x(1 − x)²", "24x(1 − x)", "12x(1 − x)"], 1,
      ("∫₀^(1−x) 24xy dy = 12x(1 − x)². y stops at 1 − x, not at 1.", "∫₀^(1−x) 24xy dy = 12x(1 − x)². y berhenti di 1 − x, bukan di 1.")),
    Q(P + "9", ("Which pair is independent?", "Pasangan mana yang saling bebas?"),
      ["f = (6/5)(x + y²) on the unit square", "f = 24xy on the triangle x + y ≤ 1", "f = e^(−x−y) for x, y ≥ 0",
       "f constant on a disc"], 2,
      ("Needs a product form on a rectangle; only e^(−x−y) = e^(−x)e^(−y) on the quadrant has both.",
       "Butuh bentuk hasil kali di persegi panjang; hanya e^(−x−y) = e^(−x)e^(−y) di kuadran yang punya keduanya.")),
    F(P + "10", ("Row X = 1 of a joint table is .08, .20, .06 for Y = 0, 1, 2. P(Y = 1 | X = 1)? (fraction)",
                 "Baris X = 1 dari tabel bersama adalah .08, .20, .06 untuk Y = 0, 1, 2. P(Y = 1 | X = 1)? (pecahan)"),
      ["10/17", "20/34"], (".20/.34 = 10/17.", ".20/.34 = 10/17.")),
    Q(P + "11–12", ("Two friends each arrive at a random moment between 5:00 and 6:00. Whoever is first waits 10 minutes. How likely are they to meet?",
                    "Dua teman masing-masing datang di saat acak antara 5:00 dan 6:00. Yang datang duluan menunggu 10 menit. Seberapa mungkin mereka bertemu?"),
      [("1/6, about 17%", "1/6, sekitar 17%"), ("About 31%", "Sekitar 31%"), ("1/3, about 33%", "1/3, sekitar 33%")], 1,
      ("1 − (5/6)² = 11/36 ≈ .306. The band's corners are cut off, so 1/3 is too big.",
       "1 − (5/6)² = 11/36 ≈ .306. Sudut pitanya terpotong, jadi 1/3 terlalu besar.")),
    F("S11 [ADDED]", ("X and Y independent with pX(1) = .4 and pY(2) = .25. p(1, 2)?", "X dan Y bebas dengan pX(1) = .4 dan pY(2) = .25. p(1, 2)?"),
      [".1", "0.1", "0,1", ".10"], (".4 × .25 = .10.", ".4 × .25 = .10.")),
]
