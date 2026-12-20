"""S14: the central limit theorem and the road to estimation."""
from statlib import S, D, Q, F, curves_svg, gamma_pdf

CHAPTER = ("S14. The Central Limit Theorem", "S14. Teorema Limit Pusat")
QUIZ_CHAPTER = CHAPTER
P = "S14 summary p. "


def figures():
    # mean of n exponential(1) values is gamma(n, 1/n): skewed for n = 1, close to a bell by n = 30
    curves_svg("s14-clt", 0, 3, [(gamma_pdf(1, 1), "c1", "population (n = 1)"), (gamma_pdf(5, 1 / 5), "c4", "mean of 5"),
                                 (gamma_pdf(30, 1 / 30), "c2", "mean of 30")], ymax=2.3,
               ticks=[(1, "μ")], label="a skewed population; the mean becomes a bell")


SLIDES = [
    D("WHAT", ("The Central Limit Theorem", "Teorema Limit Pusat"),
      ("For a random sample from any population with mean μ and finite σ², if n is large: X̄ ≈ N(μ, σ²/n) and "
       "T₀ ≈ N(nμ, nσ²).",
       "Untuk sampel acak dari populasi apa pun dengan rata-rata μ dan σ² hingga, jika n besar: X̄ ≈ N(μ, σ²/n) dan "
       "T₀ ≈ N(nμ, nσ²)."),
      ("One person's guess of a jar of sweets is wild, but the average of many guesses lands in a tidy bell around the truth.",
       "Tebakan satu orang tentang isi toples permen bisa ngawur, tetapi rata-rata banyak tebakan membentuk lonceng rapi "
       "di sekitar nilai sebenarnya."),
      ("Exponential waiting times are strongly skewed, yet the mean of 30 of them is already close to a bell (see the figure).",
       "Waktu tunggu eksponensial sangat miring, tetapi rata-rata 30 di antaranya sudah mendekati lonceng (lihat gambar)."),
      ("The mean and σ/√n are exact for every n (S13); the theorem adds the shape. The population never changes: a bigger "
       "sample from a skewed population still looks skewed. Only its average behaves normally.",
       "Rata-rata dan σ/√n tepat untuk setiap n (S13); teorema ini menambahkan bentuknya. Populasinya tidak pernah berubah: "
       "sampel lebih besar dari populasi miring tetap terlihat miring. Hanya rata-ratanya yang berperilaku normal."),
      (("What becomes approximately normal for large n?", "The distribution of the sample mean."),
       ("Apa yang mendekati normal untuk n besar?", "Distribusi rata-rata sampel.")),
      formula=["\\bar X\\approx N\\left(\\mu,\\frac{\\sigma^2}{n}\\right),\\quad T_0\\approx N(n\\mu,n\\sigma^2)"],
      images=[("s14-clt.svg", ("Means of 1, 5, 30 exponential values", "Rata-rata 1, 5, 30 nilai eksponensial"))]),
    D("REMEMBER", ("How Large Is Large?", "Seberapa Besar Itu Besar?"),
      ("n > 30 is a guide, not a law. Strong skew slows the theorem down.",
       "n > 30 adalah pedoman, bukan hukum. Kemiringan yang kuat memperlambat teorema."),
      ("Smoothing out a lumpy dough takes longer the lumpier it is.", "Meratakan adonan yang menggumpal butuh lebih lama makin menggumpal adonannya."),
      ("Normal population, n = 4: exactly normal. Uniform, n = 12: enough. Skewed courtship times (μ = 120, σ = 110), "
       "n = 50: approximately; n = 15: not justified.",
       "Populasi normal, n = 4: tepat normal. Uniform, n = 12: cukup. Waktu pendekatan yang miring (μ = 120, σ = 110), "
       "n = 50: kira-kira; n = 15: tidak dibenarkan."),
      ("Two separate reasons allow a normal calculation: a normal population (any n) or the theorem (large n); say which. "
       "Spotting skew: for a quantity that cannot be negative, σ nearly as large as μ means a long right tail.",
       "Dua alasan berbeda membolehkan perhitungan normal: populasi normal (n berapa pun) atau teorema (n besar); sebutkan "
       "yang mana. Mendeteksi kemiringan: untuk besaran yang tidak bisa negatif, σ yang hampir sebesar μ berarti ekor "
       "kanan panjang."),
      (("Population normal, n = 4. Is X̄ normal?", "Yes, exactly."), ("Populasi normal, n = 4. Apakah X̄ normal?", "Ya, tepat."))),
    D("HOW", ("Using the Theorem", "Memakai Teorema"),
      ("Treat X̄ (or T₀) as normal, then standardise with its own σ: σ/√n for the mean, σ√n for the total.",
       "Anggap X̄ (atau T₀) normal, lalu standardisasi dengan σ-nya sendiri: σ/√n untuk rata-rata, σ√n untuk total."),
      ("Use the ruler that fits the object: a mean has a short ruler, a total a long one.",
       "Pakai penggaris yang sesuai bendanya: rata-rata punya penggaris pendek, total penggaris panjang."),
      ("Impurity mean 4.0 g, σ = 1.5. 50 batches, mean 3.5–3.8: σ = .2121, Φ(−.94) − Φ(−2.36) = .1645. 100 batches, total "
       "≤ 425: mean 400, σ = 15, Φ(1.67) = .9525. 36 batches, mean ≥ 4.5: σ = .25, 1 − Φ(2) = .0228.",
       "Kotoran rata-rata 4,0 g, σ = 1,5. 50 batch, rata-rata 3,5–3,8: σ = .2121, Φ(−.94) − Φ(−2,36) = .1645. 100 batch, "
       "total ≤ 425: rata-rata 400, σ = 15, Φ(1,67) = .9525. 36 batch, rata-rata ≥ 4,5: σ = .25, 1 − Φ(2) = .0228."),
      ("Using σ = 1.5 in the last line would give .3707, which answers a question about one batch, not the average. "
       "It works for discrete populations too: texts per day μ = 7, σ = 6, n = 100: P(X̄ > 5) = 1 − Φ(−3.33) = .9996.",
       "Memakai σ = 1,5 di baris terakhir memberi .3707, yang menjawab pertanyaan tentang satu batch, bukan rata-rata. "
       "Ini juga berlaku untuk populasi diskrit: SMS per hari μ = 7, σ = 6, n = 100: P(X̄ > 5) = 1 − Φ(−3,33) = .9996."),
      (("σ = 1.5, n = 36. σ of the mean?", ".25."), ("σ = 1,5, n = 36. σ dari rata-ratanya?", ".25."))),
    D("HOW", ("Counts and Proportions", "Hitungan dan Proporsi"),
      ("A binomial count is a sum of 0s and 1s, so it is approximately normal when np ≥ 10 and n(1 − p) ≥ 10. The "
       "proportion X/n has mean p and σ = √(p(1 − p)/n).",
       "Hitungan binomial adalah jumlah 0 dan 1, jadi kira-kira normal jika np ≥ 10 dan n(1 − p) ≥ 10. Proporsi X/n "
       "punya rata-rata p dan σ = √(p(1 − p)/n)."),
      ("Counting heads is adding up many tiny 0-or-1 coins, and sums of many small pieces become a bell.",
       "Menghitung angka sama dengan menjumlahkan banyak koin 0 atau 1 yang kecil, dan jumlah banyak potongan kecil menjadi lonceng."),
      ("900 bits, error chance .1, at most 12% wrong: X ≤ 108, mean 90, σ = √81 = 9, Φ((108.5 − 90)/9) = Φ(2.06) = .9803. "
       "n = 50, p = .1: np = 5, not normal even though n > 30.",
       "900 bit, peluang salah .1, paling banyak 12% salah: X ≤ 108, rata-rata 90, σ = √81 = 9, Φ((108,5 − 90)/9) = "
       "Φ(2,06) = .9803. n = 50, p = .1: np = 5, tidak normal walaupun n > 30."),
      ("Each bit is one draw of a 0/1 population with mean p and variance p(1 − p), so the CLT applies. A small p is a "
       "very skewed population, so it needs more n. A Poisson count is nearly normal when μ > 20, with σ = √μ.",
       "Setiap bit adalah satu pengambilan dari populasi 0/1 dengan rata-rata p dan varians p(1 − p), jadi CLT berlaku. "
       "p kecil adalah populasi yang sangat miring, jadi butuh n lebih besar. Hitungan Poisson hampir normal jika μ > 20, "
       "dengan σ = √μ."),
      (("n = 50, p = .1. Normal approximation OK?", "No, np = 5 < 10."), ("n = 50, p = .1. Pendekatan normal boleh?", "Tidak, np = 5 < 10.")),
      formula=["\\frac{X}{n}:\\ \\mu=p,\\quad \\sigma=\\sqrt{\\frac{p(1-p)}{n}}"]),
    D("WHAT", ("The Law of Large Numbers", "Hukum Bilangan Besar"),
      ("As n grows, X̄ settles near μ: more and more of its distribution falls inside any fixed window around μ.",
       "Saat n membesar, X̄ menetap di dekat μ: makin banyak distribusinya jatuh di dalam jendela tetap di sekitar μ."),
      ("A casino does not know who wins tonight, but it knows its average take over a year very well.",
       "Kasino tidak tahu siapa yang menang malam ini, tetapi tahu rata-rata pendapatannya selama setahun dengan baik."),
      ("Texting μ = 7, σ = 6, P(6 ≤ X̄ ≤ 8): n = 36, σX̄ = 1, .6826; n = 144, σX̄ = .5, .9544; n = 576, σX̄ = .25, about 1.",
       "SMS μ = 7, σ = 6, P(6 ≤ X̄ ≤ 8): n = 36, σX̄ = 1, .6826; n = 144, σX̄ = .5, .9544; n = 576, σX̄ = .25, hampir 1."),
      ("σ/√n shrinks to 0, so the window covers more and more standard deviations. The law is about averages over many "
       "trials: the next trial never 'makes up' for past results. Totals do the opposite and spread out.",
       "σ/√n menyusut ke 0, jadi jendelanya mencakup makin banyak simpangan baku. Hukum ini tentang rata-rata dari banyak "
       "percobaan: percobaan berikutnya tidak pernah 'menebus' hasil sebelumnya. Total kebalikannya, makin menyebar."),
      (("After 10 losses in a row, is a win now more likely?", "No, the next trial is independent."),
       ("Setelah 10 kali kalah berturut-turut, apakah menang sekarang lebih mungkin?", "Tidak, percobaan berikutnya bebas."))),
    D("HOW", ("Comparing Two Samples", "Membandingkan Dua Sampel"),
      ("Study the difference of the means: E(X̄ − Ȳ) = μ₁ − μ₂ and V(X̄ − Ȳ) = σ₁²/m + σ₂²/n.",
       "Pelajari selisih rata-ratanya: E(X̄ − Ȳ) = μ₁ − μ₂ dan V(X̄ − Ȳ) = σ₁²/m + σ₂²/n."),
      ("To compare two classes, look at the gap between their averages and how much that gap wobbles.",
       "Untuk membandingkan dua kelas, lihat selisih rata-ratanya dan seberapa besar selisih itu bergoyang."),
      ("Steels A: μ 750, σ 60, 40 specimens; B: μ 700, σ 45, 35 specimens. V = 3600/40 + 2025/35 = 90 + 57.9 = 147.9, "
       "σ = 12.16, mean difference 50. P(X̄ − Ȳ ≥ 100): z = 4.11, essentially 0.",
       "Baja A: μ 750, σ 60, 40 spesimen; B: μ 700, σ 45, 35 spesimen. V = 3600/40 + 2025/35 = 90 + 57,9 = 147,9, "
       "σ = 12,16, selisih rata-rata 50. P(X̄ − Ȳ ≥ 100): z = 4,11, praktis 0."),
      ("The two samples are independent, so their variances add, even for a difference. If you did see a difference of "
       "100, you should doubt the claimed 50: that is the logic of a hypothesis test.",
       "Dua sampelnya bebas, jadi variansnya dijumlahkan, walaupun untuk selisih. Kalau kamu benar-benar melihat selisih "
       "100, kamu patut meragukan klaim 50: itulah logika uji hipotesis."),
      (("σ₁ = 60, m = 40; σ₂ = 45, n = 35. V(X̄ − Ȳ)?", "147.9."), ("σ₁ = 60, m = 40; σ₂ = 45, n = 35. V(X̄ − Ȳ)?", "147,9.")),
      formula=["V(\\bar X-\\bar Y)=\\frac{\\sigma_1^2}{m}+\\frac{\\sigma_2^2}{n}"]),
    D("HOW", ("Related Parts Need the Covariance", "Bagian yang Berhubungan Butuh Kovarians"),
      ("Even in a total, correlated parts add 2·Cov to the variance. Negative correlation steadies a total; positive "
       "makes it swing more.",
       "Bahkan dalam total, bagian yang berkorelasi menambah 2·Cov ke varians. Korelasi negatif menstabilkan total; "
       "positif membuatnya makin berayun."),
      ("A big lunch tends to go with a small dinner, so the day's calories even out.",
       "Makan siang besar cenderung diikuti makan malam kecil, jadi kalori sehari jadi rata."),
      ("Calories 500 (σ 50), 900 (σ 100), 2000 (σ 180): total mean 3400. Independent: V = 2500 + 10,000 + 32,400 = 44,900, "
       "σ = 211.9. Lunch and dinner with ρ = −.5: 44,900 + 2(−.5)(100)(180) = 26,900, σ = 164.0.",
       "Kalori 500 (σ 50), 900 (σ 100), 2000 (σ 180): rata-rata total 3400. Bebas: V = 2500 + 10.000 + 32.400 = 44.900, "
       "σ = 211,9. Makan siang dan malam dengan ρ = −.5: 44.900 + 2(−.5)(100)(180) = 26.900, σ = 164,0."),
      ("The mean of a total never needs independence; the simple variance rule does. This is the S12 rule "
       "V(X + Y) = σX² + σY² + 2Cov used inside a total.",
       "Rata-rata total tidak pernah butuh kebebasan; aturan varians sederhana butuh. Ini aturan S12 "
       "V(X + Y) = σX² + σY² + 2Cov yang dipakai di dalam total."),
      (("Negative correlation between parts makes the total's variance…", "smaller."),
       ("Korelasi negatif antar bagian membuat varians total…", "lebih kecil."))),
    D("HOW", ("Towards Estimation", "Menuju Estimasi"),
      ("For a chosen precision, solve for n: P(|X̄ − μ| ≤ d) ≥ .95 needs n ≥ (1.96σ/d)². Parameter (fixed), estimator "
       "(a random rule) and estimate (the number you got) are three different things.",
       "Untuk ketelitian yang dipilih, selesaikan n: P(|X̄ − μ| ≤ d) ≥ .95 butuh n ≥ (1,96σ/d)². Parameter (tetap), "
       "estimator (aturan acak), dan estimasi (angka yang didapat) adalah tiga hal berbeda."),
      ("Probability goes from a known μ to likely data; inference runs it backwards, from the data to believable μ.",
       "Peluang berjalan dari μ yang diketahui ke data yang mungkin; inferensi berjalan mundur, dari data ke μ yang masuk akal."),
      ("pH σ = .1, average within .02: n ≥ (1.96(.1)/.02)² = 9.8² = 96.04, so n = 97. Is μ = 82 believable? 277 men average "
       "86.3, σ = 15: σX̄ = .901, z = 4.77, almost impossible; with μ = 85, P(X̄ ≥ 86.3) = .0749, quite possible.",
       "pH σ = .1, rata-rata dalam .02: n ≥ (1,96(.1)/.02)² = 9,8² = 96,04, jadi n = 97. Apakah μ = 82 masuk akal? 277 pria "
       "rata-rata 86,3, σ = 15: σX̄ = .901, z = 4,77, hampir mustahil; dengan μ = 85, P(X̄ ≥ 86,3) = .0749, cukup mungkin."),
      ("X̄ is a good guess for μ: it is centred on the target, its typical miss σ/√n shrinks, and for large n about 95% "
       "of samples land within 1.96σ/√n of μ.",
       "X̄ adalah tebakan yang baik untuk μ: berpusat di target, meleset khasnya σ/√n menyusut, dan untuk n besar sekitar "
       "95% sampel jatuh dalam 1,96σ/√n dari μ."),
      (("You get n ≥ 96.04. Sample size?", "97."), ("Didapat n ≥ 96,04. Ukuran sampel?", "97.")),
      formula=["n\\ge\\left(\\frac{1.96\\,\\sigma}{d}\\right)^2"]),
    S("REMEMBER", ("S14 Cheat Sheet: Which σ?", "Ringkasan S14: σ yang Mana?"),
      ("One value: σ.\nSample mean: σ/√n.\nTotal: σ√n.\nCount Bin(n, p): √(np(1−p)).\nProportion: √(p(1−p)/n).\n"
       "Difference of means: √(σ₁²/m + σ₂²/n).\nCLT: large n (≈ 30, more if skewed); counts need np, n(1−p) ≥ 10.",
       "Satu nilai: σ.\nRata-rata sampel: σ/√n.\nTotal: σ√n.\nHitungan Bin(n, p): √(np(1−p)).\nProporsi: √(p(1−p)/n).\n"
       "Selisih rata-rata: √(σ₁²/m + σ₂²/n).\nCLT: n besar (≈ 30, lebih jika miring); hitungan butuh np, n(1−p) ≥ 10."),
      (("σ of a sample total of n values?", "σ√n."), ("σ dari total sampel n nilai?", "σ√n."))),
]

QUIZ = [
    Q(P + "2–3", ("A population is strongly skewed. You take larger and larger samples. What becomes approximately normal?",
                  "Sebuah populasi sangat miring. Kamu mengambil sampel yang makin besar. Apa yang mendekati normal?"),
      [("The population", "Populasinya"), ("The data inside each sample", "Data di dalam setiap sampel"),
       ("The distribution of the sample mean", "Distribusi rata-rata sampel")], 2,
      ("The population never changes, and a large sample from it still looks skewed. Only the average behaves normally.",
       "Populasinya tidak berubah, dan sampel besar darinya tetap terlihat miring. Hanya rata-ratanya yang berperilaku normal.")),
    Q(P + "4", ("Skewed population (μ = 120, σ = 110). For which n is a normal X̄ justified?",
                "Populasi miring (μ = 120, σ = 110). Untuk n berapa X̄ normal bisa dibenarkan?"),
      ["n = 4", "n = 15", "n = 50"], 2, ("Strong skew needs n beyond 30; 15 is not justified.", "Kemiringan kuat butuh n di atas 30; 15 tidak dibenarkan.")),
    F(P + "5", ("Mean 4.0 g, σ = 1.5 g, shape unknown. 36 batches. P(X̄ ≥ 4.5)? Φ(2) = .9772.",
                "Rata-rata 4,0 g, σ = 1,5 g, bentuk tidak diketahui. 36 batch. P(X̄ ≥ 4,5)? Φ(2) = .9772."),
      [".0228", "0.0228", "0,0228"], ("σX̄ = 1.5/6 = .25, z = 2, 1 − .9772 = .0228.", "σX̄ = 1,5/6 = .25, z = 2, 1 − .9772 = .0228.")),
    Q(P + "6", ("Which binomial is approximately normal?", "Binomial mana yang kira-kira normal?"),
      ["n = 50, p = .1", "n = 200, p = .1", "n = 20, p = .3"], 1,
      ("Needs np ≥ 10 and n(1 − p) ≥ 10: 200(.1) = 20 ✓. 50(.1) = 5 fails even though n > 30.",
       "Butuh np ≥ 10 dan n(1 − p) ≥ 10: 200(.1) = 20 ✓. 50(.1) = 5 gagal walaupun n > 30.")),
    Q(P + "7", ("μ = 7, σ = 6. P(6 ≤ X̄ ≤ 8) for n = 144?", "μ = 7, σ = 6. P(6 ≤ X̄ ≤ 8) untuk n = 144?"),
      [".6826", ".9544", ".9974", ".3830"], 1, ("σX̄ = 6/12 = .5, so 6 to 8 is ±2σX̄: .9544.", "σX̄ = 6/12 = .5, jadi 6 sampai 8 adalah ±2σX̄: .9544.")),
    F(P + "9", ("A: σ = 60, 40 specimens; B: σ = 45, 35 specimens, independent. V(X̄ − Ȳ)? (1 decimal)",
                "A: σ = 60, 40 spesimen; B: σ = 45, 35 spesimen, bebas. V(X̄ − Ȳ)? (1 desimal)"),
      ["147.9", "147,9"], ("3600/40 + 2025/35 = 90 + 57.86 = 147.9.", "3600/40 + 2025/35 = 90 + 57,86 = 147,9.")),
    F(P + "10", ("σ 100 and 180 for lunch and dinner, ρ = −.5, breakfast σ 50 independent. Variance of the daily total?",
                 "σ 100 dan 180 untuk makan siang dan malam, ρ = −.5, sarapan σ 50 bebas. Varians total harian?"),
      ["26900", "26,900", "26.900"], ("2500 + 10,000 + 32,400 + 2(−.5)(100)(180) = 26,900.", "2500 + 10.000 + 32.400 + 2(−.5)(100)(180) = 26.900.")),
    F(P + "11", ("σ = .1. Smallest n so that the mean is within .02 of μ with probability .95?",
                 "σ = .1. n terkecil supaya rata-rata dalam .02 dari μ dengan peluang .95?"),
      ["97"], ("(1.96 × .1/.02)² = 96.04, round up to 97.", "(1,96 × .1/.02)² = 96,04, bulatkan ke atas jadi 97.")),
    Q(P + "12", ("Batteries: 5.0, 6.4, 5.9 h, and X̄ = (X₁ + X₂ + X₃)/3. Which is the estimator?",
                 "Baterai: 5,0; 6,4; 5,9 jam, dan X̄ = (X₁ + X₂ + X₃)/3. Mana yang estimator?"),
      ["μ", "X̄ = (X₁ + X₂ + X₃)/3", "5.77 h"], 1,
      ("μ is the parameter (fixed), X̄ the estimator (a random rule), 5.77 the estimate (the number you got).",
       "μ adalah parameter (tetap), X̄ estimator (aturan acak), 5,77 estimasi (angka yang didapat).")),
]
