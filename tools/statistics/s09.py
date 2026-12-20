"""S09: the normal distribution."""
from statlib import S, D, Q, F, curves_svg, normal_pdf

CHAPTER = ("S09. The Normal Distribution", "S09. Distribusi Normal")
QUIZ_CHAPTER = CHAPTER
P = "S09 summary p. "


def figures():
    z = normal_pdf()
    curves_svg("s09-95", -3.5, 3.5, [(z, "c1", None)], shade=(-1.96, 1.96, z),
               ticks=[(-1.96, "−1.96"), (0, "0"), (1.96, "1.96")], label="middle 95%: 2.5% left in each tail")
    curves_svg("s09-sigma", -6, 6, [(normal_pdf(0, 1), "c1", "σ = 1"), (normal_pdf(0, 2), "c4", "σ = 2")],
               ticks=[(0, "μ")], label="same μ: larger σ is lower and wider")


SLIDES = [
    D("WHAT", ("The Bell Curve", "Kurva Lonceng"),
      ("X ~ N(μ, σ²): μ slides the curve, σ changes its width. The second number is the variance.",
       "X ~ N(μ, σ²): μ menggeser kurva, σ mengubah lebarnya. Angka kedua adalah varians."),
      ("Heights of many people: most near the middle, fewer and fewer far away, the same on both sides.",
       "Tinggi badan banyak orang: kebanyakan di sekitar tengah, makin jarang makin jauh, sama di kedua sisi."),
      ("N(104, 25) has σ = 5, not 25. It is symmetric, so mean = median = μ, and it bends at μ ± σ.",
       "N(104, 25) punya σ = 5, bukan 25. Simetris, jadi rata-rata = median = μ, dan kurvanya berbelok di μ ± σ."),
      ("A larger σ spreads the same total area of 1 over a wider range, so the peak must be lower. f(μ) is a height, "
       "not P(X = μ), which is 0.",
       "σ yang lebih besar menyebar luas total 1 yang sama ke rentang lebih lebar, jadi puncaknya harus lebih rendah. "
       "f(μ) adalah tinggi, bukan P(X = μ), yang bernilai 0."),
      (("N(104, 25). σ?", "5."), ("N(104, 25). σ?", "5.")),
      formula=["f(x)=\\frac{1}{\\sigma\\sqrt{2\\pi}}e^{-(x-\\mu)^2/(2\\sigma^2)}"],
      images=[("s09-sigma.svg", ("Larger σ: lower and wider", "σ lebih besar: lebih rendah dan lebih lebar"))]),
    D("HOW", ("The Standard Normal Table", "Tabel Normal Standar"),
      ("Z ~ N(0, 1) and Φ(z) = P(Z ≤ z) is always the area to the left. Right: 1 − Φ(z); between: Φ(b) − Φ(a); "
       "mirror: Φ(−z) = 1 − Φ(z).",
       "Z ~ N(0, 1) dan Φ(z) = P(Z ≤ z) selalu luas di kiri. Kanan: 1 − Φ(z); di antara: Φ(b) − Φ(a); "
       "cermin: Φ(−z) = 1 − Φ(z)."),
      ("The table only ever measures from the left wall, like a tape measure fixed at one end.",
       "Tabel selalu mengukur dari dinding kiri, seperti meteran yang ujungnya dipaku di satu sisi."),
      ("P(Z ≤ 1.25) = .8944; P(Z > 1.25) = .1056; P(−.38 ≤ Z ≤ 1.25) = .8944 − .3520 = .5424; Φ(−1.25) = .1056.",
       "P(Z ≤ 1,25) = .8944; P(Z > 1,25) = .1056; P(−.38 ≤ Z ≤ 1,25) = .8944 − .3520 = .5424; Φ(−1,25) = .1056."),
      ("The curve is symmetric about 0, so the area left of −z equals the area right of z. Sanity check: the area right "
       "of a negative z must be more than half. Beyond ±3.49 treat Φ as 1 or 0.",
       "Kurvanya simetris di 0, jadi luas di kiri −z sama dengan luas di kanan z. Cek kewajaran: luas di kanan z negatif "
       "pasti lebih dari setengah. Di luar ±3,49 anggap Φ = 1 atau 0."),
      (("Φ(1.25) = .8944. P(Z > 1.25)?", ".1056."), ("Φ(1,25) = .8944. P(Z > 1,25)?", ".1056.")),
      formula=["\\Phi(-z)=1-\\Phi(z)"]),
    D("HOW", ("Standardising", "Standardisasi"),
      ("Z = (X − μ)/σ counts how many standard deviations x is from the mean. Then P(a ≤ X ≤ b) = Φ((b−μ)/σ) − Φ((a−μ)/σ).",
       "Z = (X − μ)/σ menghitung berapa simpangan baku x dari rata-rata. Lalu P(a ≤ X ≤ b) = Φ((b−μ)/σ) − Φ((a−μ)/σ)."),
      ("Converting any currency to one standard currency so that one price list (the Z table) works for all.",
       "Mengubah mata uang apa pun ke satu mata uang standar supaya satu daftar harga (tabel Z) berlaku untuk semua."),
      ("Brake reaction μ = 1.25 s, σ = .46 s. P(1.00 ≤ X ≤ 1.75): z = −.54 and 1.09, Φ(1.09) − Φ(−.54) = .8621 − .2946 "
       "= .5675. P(X > 2) = 1 − Φ(1.63) = .0516: about 5% of drivers.",
       "Reaksi rem μ = 1,25 s, σ = .46 s. P(1,00 ≤ X ≤ 1,75): z = −.54 dan 1,09, Φ(1,09) − Φ(−.54) = .8621 − .2946 = "
       ".5675. P(X > 2) = 1 − Φ(1,63) = .0516: sekitar 5% pengemudi."),
      ("Subtracting μ and dividing by σ only relabels the axis; the area under the curve stays the same. Divide by σ, "
       "not by the variance.",
       "Mengurangi μ dan membagi σ hanya mengganti label sumbu; luas di bawah kurva tetap. Bagi dengan σ, bukan varians."),
      (("μ = 1.25, σ = .46, x = 2. z?", "1.63."), ("μ = 1,25, σ = .46, x = 2. z?", "1,63.")),
      formula=["Z=\\frac{X-\\mu}{\\sigma}"]),
    D("HOW", ("Backwards: From an Area to a Value", "Mundur: Dari Luas ke Nilai"),
      ("Look up the area first, read z, then return: x = μ + zσ. Right-tail areas .10, .05, .025, .01, .005 give "
       "z = 1.28, 1.645, 1.96, 2.33, 2.58.",
       "Cari luasnya dulu, baca z, lalu kembali: x = μ + zσ. Luas ekor kanan .10, .05, .025, .01, .005 memberi "
       "z = 1,28; 1,645; 1,96; 2,33; 2,58."),
      ("Like asking 'what score puts me in the top 5%?' instead of 'what share beat my score?'",
       "Seperti bertanya 'skor berapa supaya masuk 5% teratas?' alih-alih 'berapa persen yang mengalahkan skorku?'"),
      ("Crack depth μ = 5.496 mm, σ = .067: only .5% are deeper than 5.496 + 2.58(.067) = 5.669 mm. Thermometer with 95% "
       "of readings within .1°: .1/σ = 1.96, so σ = .051°.",
       "Kedalaman retak μ = 5,496 mm, σ = .067: hanya .5% yang lebih dalam dari 5,496 + 2,58(.067) = 5,669 mm. Termometer "
       "dengan 95% bacaan dalam .1°: .1/σ = 1,96, jadi σ = .051°."),
      ("'Middle 95%' leaves 2.5% in each tail, so the right tail is .025 and z = 1.96, not 1.645 (which leaves 5% in one tail).",
       "'95% tengah' menyisakan 2,5% di tiap ekor, jadi ekor kanan .025 dan z = 1,96, bukan 1,645 (yang menyisakan 5% "
       "di satu ekor)."),
      (("Which z holds the middle 95%?", "±1.96."), ("z mana yang memuat 95% tengah?", "±1,96.")),
      formula=["x=\\mu+z\\sigma"],
      images=[("s09-95.svg", ("Middle 95%: z = ±1.96", "95% tengah: z = ±1,96"))]),
    D("HOW", ("[ADDED] Normal Probabilities on the Calculator", "[ADDED] Peluang Normal dengan Kalkulator"),
      ("Casio ClassWiz (fx-991CN X, fx-991EX, fx-991CW): MENU → Distribution. Normal CD gives P(Lower ≤ X ≤ Upper) "
       "straight from μ and σ; Inverse Normal turns a LEFT area back into x. Still write z = (x − μ)/σ on paper.",
       "Casio ClassWiz (fx-991CN X, fx-991EX, fx-991CW): MENU → Distribution (分布). Normal CD memberi "
       "P(Lower ≤ X ≤ Upper) langsung dari μ dan σ; Inverse Normal mengubah luas KIRI kembali jadi x. Tetap tulis "
       "z = (x − μ)/σ di kertas."),
      ("The calculator is the table in your pocket: it does the lookup, but the examiner still wants to see which "
       "area you asked for.",
       "Kalkulator itu tabel di saku: dia yang mencari nilainya, tapi penguji tetap mau melihat luas mana yang kamu minta."),
      ("Brake X ~ N(1.25, .46²), P(1 ≤ X ≤ 2): Normal CD, Lower = 1, Upper = 2, σ = .46, μ = 1.25 gives .6551. The table with z "
       "rounded to −.54 and 1.63 gives .6538; both are accepted. Left tail P(X ≤ 2): Lower −1E99 (or −100σ), Upper 2. "
       "Right tail P(X ≥ 1): Lower 1, Upper 1E99. Top 5% of N(50, 10²): Inverse Normal, Area = .95 (not .05), "
       "σ = 10, μ = 50 gives 66.45.",
       "Rem X ~ N(1,25; .46²), P(1 ≤ X ≤ 2): Normal CD, Lower = 1, Upper = 2, σ = .46, μ = 1,25 memberi .6551. Tabel dengan z "
       "dibulatkan ke −.54 dan 1,63 memberi .6538; keduanya diterima. Ekor kiri P(X ≤ 2): Lower −1E99 (atau −100σ), "
       "Upper 2. Ekor kanan P(X ≥ 1): Lower 1, Upper 1E99. 5% teratas dari N(50, 10²): Inverse Normal, Area = .95 "
       "(bukan .05), σ = 10, μ = 50 memberi 66,45."),
      ("Setup before the exam: SHIFT MENU (SETUP) → Input/Output → MathI/DecimalO so answers come out as decimals; "
       "Number Format → Fix 4 to match the table's four digits. Enter σ, not σ², and watch the order: the screen asks "
       "σ before μ. Inverse Normal always uses the area to the LEFT, so a right tail of .05 is Area .95. Normal PD is "
       "the curve's height f(x), never a probability. Binomial CD (asks x, N and p) and Poisson CD (asks x and λ) give B(x) and F(x) "
       "the same way. An fx-82 or fx-350 has no Distribution menu: use the table. Check that your exam allows the "
       "calculator before relying on it.",
       "Atur sebelum ujian: SHIFT MENU (SETUP) → Input/Output → MathI/DecimalO supaya jawaban keluar desimal; "
       "Number Format → Fix 4 supaya sama dengan empat digit tabel. Masukkan σ, bukan σ², dan perhatikan urutannya: "
       "layar meminta σ sebelum μ. Inverse Normal selalu memakai luas di KIRI, jadi ekor kanan .05 berarti Area .95. "
       "Normal PD adalah tinggi kurva f(x), bukan peluang. Binomial CD (meminta x, N dan p) dan Poisson CD (meminta x dan λ) memberi B(x) "
       "dan F(x) dengan cara sama. fx-82 atau fx-350 tidak punya menu Distribution: pakai tabel. Pastikan ujianmu "
       "mengizinkan kalkulator sebelum mengandalkannya."),
      (("Inverse Normal for the value that cuts off the TOP 10%. Area?", ".90."),
       ("Inverse Normal untuk nilai yang memotong 10% TERATAS. Area?", ".90."))),
    D("REMEMBER", ("The 68-95-99.7 Rule", "Aturan 68-95-99,7"),
      ("For every normal: about 68% within 1σ of μ, 95% within 2σ, 99.7% within 3σ (exactly .6826, .9544, .9974).",
       "Untuk setiap normal: sekitar 68% dalam 1σ dari μ, 95% dalam 2σ, 99,7% dalam 3σ (tepatnya .6826, .9544, .9974)."),
      ("Rings around a target: the first ring catches two thirds of the shots, the second almost all, the third nearly every one.",
       "Lingkaran di papan target: lingkaran pertama menangkap dua pertiga tembakan, yang kedua hampir semua, yang ketiga "
       "nyaris semuanya."),
      ("IQ-like scores μ = 100, σ = 15: about 95% lie between 70 and 130. A value more than 2σ from μ is unusual.",
       "Skor mirip IQ μ = 100, σ = 15: sekitar 95% ada di antara 70 dan 130. Nilai lebih dari 2σ dari μ termasuk tidak biasa."),
      ("Standardising turns every normal into the same Z, so the same areas hold whatever μ and σ are. Chebyshev only "
       "guarantees 75% within 2σ, because it must hold for every distribution.",
       "Standardisasi mengubah setiap normal jadi Z yang sama, jadi luasnya sama berapa pun μ dan σ. Chebyshev hanya "
       "menjamin 75% dalam 2σ, karena harus berlaku untuk semua distribusi."),
      (("Share within 2σ of μ for a normal?", "About 95%."), ("Proporsi dalam 2σ dari μ untuk normal?", "Sekitar 95%."))),
    D("HOW", ("Centred Is Not Always Better", "Tepat di Tengah Belum Tentu Lebih Baik"),
      ("Judge a process by the area inside the limits, not by its mean alone: a small σ can beat a perfectly centred mean.",
       "Nilai sebuah proses dari luas di dalam batas, bukan dari rata-ratanya saja: σ kecil bisa mengalahkan rata-rata "
       "yang tepat di tengah."),
      ("A precise archer slightly off-centre beats a wild archer aimed dead centre.",
       "Pemanah yang presisi tapi sedikit melenceng mengalahkan pemanah liar yang membidik tepat di tengah."),
      ("Corks must be 2.9–3.1 cm. Machine 1: μ = 3.00, σ = .10, z = ±1, .6826. Machine 2: μ = 3.04, σ = .02, z = −7 and 3, "
       ".9987. Machine 2 wins.",
       "Gabus harus 2,9–3,1 cm. Mesin 1: μ = 3,00, σ = .10, z = ±1, .6826. Mesin 2: μ = 3,04, σ = .02, z = −7 dan 3, "
       ".9987. Mesin 2 menang."),
      ("Even off centre, machine 2's nearer limit is still 3 standard deviations away, while machine 1's limits are only 1 away.",
       "Meski tidak di tengah, batas terdekat mesin 2 masih 3 simpangan baku jauhnya, sementara batas mesin 1 hanya 1."),
      (("Corks 2.9–3.1: μ 3.00/σ .10 or μ 3.04/σ .02, which makes more good corks?", "μ 3.04, σ .02."),
       ("Gabus 2,9–3,1: μ 3,00/σ .10 atau μ 3,04/σ .02, mana yang lebih banyak gabus baik?", "μ 3,04, σ .02."))),
    D("HOW", ("Chaining Normal and Binomial", "Merangkai Normal dan Binomial"),
      ("First one item with the normal, then many items with the binomial or a complement.",
       "Pertama satu barang dengan normal, lalu banyak barang dengan binomial atau komplemen."),
      ("Find the chance one seed sprouts, then count how many of the packet sprout.",
       "Cari peluang satu biji tumbuh, lalu hitung berapa biji dalam satu bungkus yang tumbuh."),
      ("Hardness N(70, 3²), 10 specimens, Y = number below 73.84. One: Φ(1.28) ≈ .90; ten: Y ~ Bin(10, .9), "
       "P(Y ≤ 8) = .264. Parachutes N(200, 30²), damaged below 100 m: one Φ(−3.33) = .0004; at least one of five: "
       "1 − .9996⁵ = .002.",
       "Kekerasan N(70, 3²), 10 spesimen, Y = jumlah di bawah 73,84. Satu: Φ(1,28) ≈ .90; sepuluh: Y ~ Bin(10, .9), "
       "P(Y ≤ 8) = .264. Parasut N(200, 30²), rusak di bawah 100 m: satu Φ(−3,33) = .0004; paling sedikit satu dari "
       "lima: 1 − .9996⁵ = .002."),
      ("Each item independently passes or fails with the same normal probability, which is exactly a binomial p.",
       "Setiap barang secara bebas lolos atau gagal dengan peluang normal yang sama, dan itu persis p binomial."),
      (("One item fails with p = .0004. P(at least one of 5 fails)?", "1 − .9996⁵ ≈ .002."),
       ("Satu barang gagal dengan p = .0004. P(paling sedikit satu dari 5 gagal)?", "1 − .9996⁵ ≈ .002."))),
    D("HOW", ("Normal Approximation to the Binomial", "Pendekatan Normal untuk Binomial"),
      ("B(x; n, p) ≈ Φ((x + 0.5 − np)/√(np(1 − p))) when np ≥ 10 and n(1 − p) ≥ 10.",
       "B(x; n, p) ≈ Φ((x + 0,5 − np)/√(np(1 − p))) jika np ≥ 10 dan n(1 − p) ≥ 10."),
      ("Each bar of the histogram is 1 wide, so the bar for 10 reaches from 9.5 to 10.5.",
       "Setiap batang histogram selebar 1, jadi batang untuk 10 membentang dari 9,5 sampai 10,5."),
      ("Financial aid n = 50, p = .25: μ = 12.5, σ = 3.06. P(X ≤ 10) ≈ Φ((10.5 − 12.5)/3.06) = Φ(−.65) = .2578 "
       "(exact .2622). P(5 ≤ X ≤ 15): use 4.5 and 15.5, .8320 (exact .8348).",
       "Bantuan biaya n = 50, p = .25: μ = 12,5, σ = 3,06. P(X ≤ 10) ≈ Φ((10,5 − 12,5)/3,06) = Φ(−.65) = .2578 "
       "(tepat .2622). P(5 ≤ X ≤ 15): pakai 4,5 dan 15,5, .8320 (tepat .8348)."),
      ("The half-unit correction makes the smooth curve cover whole bars. 'At most 30' uses 30.5, but 'fewer than 30' "
       "uses 29.5.",
       "Koreksi setengah satuan membuat kurva mulus menutupi batang yang utuh. 'Paling banyak 30' memakai 30,5, tetapi "
       "'kurang dari 30' memakai 29,5."),
      (("Continuity correction for 'fewer than 30'?", "29.5."), ("Koreksi kontinuitas untuk 'kurang dari 30'?", "29,5.")),
      formula=["B(x;n,p)\\approx\\Phi\\left(\\frac{x+0.5-np}{\\sqrt{np(1-p)}}\\right)"]),
    S("REMEMBER", ("S09 Cheat Sheet", "Ringkasan S09"),
      ("z = (x − μ)/σ; Φ gives the LEFT area.\nRight tail 1 − Φ; between Φ(b) − Φ(a).\nValue: x = μ + zσ.\n"
       "Middle 90, 95, 99%: z = 1.645, 1.96, 2.58.\n68-95-99.7 within 1, 2, 3σ.\n"
       "Count: μ = np, σ = √(np(1−p)), ±0.5, needs np ≥ 10 and n(1−p) ≥ 10.",
       "z = (x − μ)/σ; Φ memberi luas KIRI.\nEkor kanan 1 − Φ; di antara Φ(b) − Φ(a).\nNilai: x = μ + zσ.\n"
       "90, 95, 99% tengah: z = 1,645; 1,96; 2,58.\n68-95-99,7 dalam 1, 2, 3σ.\n"
       "Hitungan: μ = np, σ = √(np(1−p)), ±0,5, butuh np ≥ 10 dan n(1−p) ≥ 10."),
      (("z for the middle 99%?", "2.58."), ("z untuk 99% tengah?", "2,58."))),
]

QUIZ = [
    Q(P + "2", ("X ~ N(104, 25). σ?", "X ~ N(104, 25). σ?"), ["25", "5", "625", "√104"], 1,
      ("The second number is the variance σ² = 25, so σ = 5.", "Angka kedua adalah varians σ² = 25, jadi σ = 5.")),
    F(P + "3", ("Φ(1.25) = .8944 and Φ(−.38) = .3520. P(−.38 ≤ Z ≤ 1.25)?", "Φ(1,25) = .8944 dan Φ(−.38) = .3520. P(−.38 ≤ Z ≤ 1,25)?"),
      [".5424", "0.5424", "0,5424"], (".8944 − .3520 = .5424.", ".8944 − .3520 = .5424.")),
    F(P + "4", ("Brake reaction time N(1.25, .46²), in seconds. P(X > 2)? Φ(1.63) = .9484.",
                "Waktu reaksi rem N(1,25; .46²), dalam detik. P(X > 2)? Φ(1,63) = .9484."),
      [".0516", "0.0516", "0,0516"], ("z = (2 − 1.25)/.46 = 1.63; 1 − .9484 = .0516.", "z = (2 − 1,25)/.46 = 1,63; 1 − .9484 = .0516.")),
    Q(P + "5", ("95% of readings must lie within ±0.1° of the true value (normal, mean on target). σ?",
                "95% bacaan harus dalam ±0,1° dari nilai sebenarnya (normal, rata-rata tepat). σ?"),
      ["0.1/1.645 = .061", "0.1/1.96 = .051", "0.1/2.58 = .039", "0.1 × 1.96 = .196"], 1,
      ("Middle 95% leaves 2.5% per tail, so z = 1.96 and σ = .1/1.96 = .051.",
       "95% tengah menyisakan 2,5% per ekor, jadi z = 1,96 dan σ = .1/1,96 = .051.")),
    Q(P + "6", ("For any normal distribution, about what share lies within 2σ of μ?",
                "Untuk distribusi normal apa pun, kira-kira berapa proporsi dalam 2σ dari μ?"),
      ["68%", "75%", "95%", "99.7%"], 2, ("68-95-99.7: 2σ covers about 95% (.9544). 75% is Chebyshev's guarantee for any shape.",
                                          "68-95-99,7: 2σ mencakup sekitar 95% (.9544). 75% adalah jaminan Chebyshev untuk bentuk apa pun.")),
    Q(P + "8–9", ("Corks must measure 2.9 to 3.1 cm. Machine 1: μ = 3.00, σ = 0.10. Machine 2: μ = 3.04, σ = 0.02. Which makes more good corks?",
                  "Gabus harus 2,9 sampai 3,1 cm. Mesin 1: μ = 3,00, σ = 0,10. Mesin 2: μ = 3,04, σ = 0,02. Mana yang membuat lebih banyak gabus baik?"),
      [("Machine 1: it is on target", "Mesin 1: tepat sasaran"), ("Machine 2: it is more consistent", "Mesin 2: lebih konsisten"),
       ("About the same", "Kurang lebih sama")], 1,
      ("Machine 1: z = ±1, .6826. Machine 2: z = −7 and 3, .9987.", "Mesin 1: z = ±1, .6826. Mesin 2: z = −7 dan 3, .9987.")),
    Q(P + "11", ("X ~ Bin(50, .25), normal approximation of P(X ≤ 10). Which z?",
                 "X ~ Bin(50, .25), pendekatan normal untuk P(X ≤ 10). z yang mana?"),
      ["(10 − 12.5)/3.06", "(10.5 − 12.5)/3.06", "(9.5 − 12.5)/3.06", "(10.5 − 12.5)/9.375"], 1,
      ("Bar 10 reaches 10.5; σ = √(50·.25·.75) = 3.06, not the variance 9.375.",
       "Batang 10 sampai 10,5; σ = √(50·.25·.75) = 3,06, bukan varians 9,375.")),
    F("S09 [ADDED]", ("X ~ N(50, 10²). The 90th percentile? (z = 1.28)", "X ~ N(50, 10²). Persentil ke-90? (z = 1,28)"),
      ["62.8", "62,8"], ("x = μ + zσ = 50 + 1.28(10) = 62.8.", "x = μ + zσ = 50 + 1,28(10) = 62,8.")),
    Q("S09 [ADDED]", ("Calculator: X ~ N(50, 10²). Which Inverse Normal input gives the value that only the top 5% exceed?",
                       "Kalkulator: X ~ N(50, 10²). Input Inverse Normal mana yang memberi nilai yang hanya dilewati 5% teratas?"),
      ["Area .05, σ 10, μ 50", "Area .95, σ 10, μ 50", "Area .95, σ 100, μ 50", "Area .05, σ 100, μ 50"], 1,
      ("Inverse Normal uses the left area: the top 5% has .95 to its left. And σ is 10, not the variance 100. Result 66.45.",
       "Inverse Normal memakai luas kiri: 5% teratas punya .95 di kirinya. Dan σ adalah 10, bukan varians 100. Hasil 66,45.")),
    Q("S09 [ADDED]", ("Which binomial may NOT use the normal approximation?", "Binomial mana yang TIDAK boleh memakai pendekatan normal?"),
      ["Bin(100, 0.5)", "Bin(50, 0.3)", "Bin(40, 0.1)", "Bin(200, 0.1)"], 2,
      ("Bin(40, .1): np = 4 < 10. The others have np and n(1 − p) at least 10.",
       "Bin(40, .1): np = 4 < 10. Yang lain punya np dan n(1 − p) paling sedikit 10.")),
]
