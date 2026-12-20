"""S07: Poisson, hypergeometric and negative binomial."""
from math import exp, factorial
from statlib import S, D, Q, F, bars_svg

CHAPTER = ("S07. Poisson, Hypergeometric, and Negative Binomial", "S07. Poisson, Hipergeometrik, dan Binomial Negatif")
QUIZ_CHAPTER = CHAPTER
P = "S07 summary p. "


def figures():
    bars_svg("s07-pois-2", list(range(7)), [exp(-2) * 2 ** k / factorial(k) for k in range(7)],
             "defects x, X ~ Poisson(2)", mark=(3,))


SLIDES = [
    D("WHAT", ("The Poisson Distribution", "Distribusi Poisson"),
      ("Poisson counts events when there is no list of trials: p(x) = e^(−μ) μˣ / x!, x = 0, 1, 2, …, and E(X) = V(X) = μ.",
       "Poisson menghitung kejadian tanpa daftar percobaan: p(x) = e^(−μ) μˣ / x!, x = 0, 1, 2, …, dan E(X) = V(X) = μ."),
      ("Counting raindrops on a window: you can count what fell, but not the drops that 'did not fall'.",
       "Menghitung tetes hujan di jendela: yang jatuh bisa dihitung, tapi tetes yang 'tidak jatuh' tidak bisa."),
      ("Defects in a transistor, μ = 2: P(X = 3) = e⁻²·8/6 = .135 · 1.333 = .180, and P(X = 0) = e⁻² = .135.",
       "Cacat pada transistor, μ = 2: P(X = 3) = e⁻²·8/6 = .135 · 1,333 = .180, dan P(X = 0) = e⁻² = .135."),
      ("Website visits, accidents and defects have no fixed n, so the binomial cannot be written down. One number μ sets "
       "both the centre and the spread. Since 0! = 1, P(X = 0) = e^(−μ) is never zero.",
       "Kunjungan situs, kecelakaan, dan cacat tidak punya n tetap, jadi binomial tidak bisa ditulis. Satu angka μ "
       "menentukan pusat dan sebaran sekaligus. Karena 0! = 1, P(X = 0) = e^(−μ) tidak pernah nol."),
      (("Poisson with μ = 4. Standard deviation?", "2."), ("Poisson dengan μ = 4. Simpangan baku?", "2.")),
      formula=["p(x;\\mu)=\\frac{e^{-\\mu}\\mu^x}{x!}", "E(X)=V(X)=\\mu"],
      images=[("s07-pois-2.svg", ("Poisson(2): P(X = 3) = .180", "Poisson(2): P(X = 3) = .180"))]),
    D("HOW", ("Poisson Table and 'At Least'", "Tabel Poisson dan 'Paling Sedikit'"),
      ("The table gives F(x) = P(X ≤ x). A Poisson count has no largest value, so 'at least' always needs 1 − F.",
       "Tabel memberi F(x) = P(X ≤ x). Hitungan Poisson tidak punya nilai terbesar, jadi 'paling sedikit' selalu butuh 1 − F."),
      ("The list of possible values never ends, so you count the short part and subtract it from 1.",
       "Daftar nilai yang mungkin tidak pernah habis, jadi hitung bagian yang pendek lalu kurangkan dari 1."),
      ("Turbine anomalies, μ = 4, σ = 2: P(X < 4) = F(3) = .433; P(X ≥ 8) = 1 − F(7) = .051; P(4 ≤ X ≤ 8) = F(8) − F(3) "
       "= .546; above μ by no more than 1σ: X ≤ 6, F(6) = .889.",
       "Anomali turbin, μ = 4, σ = 2: P(X < 4) = F(3) = .433; P(X ≥ 8) = 1 − F(7) = .051; P(4 ≤ X ≤ 8) = F(8) − F(3) "
       "= .546; di atas μ paling banyak 1σ: X ≤ 6, F(6) = .889."),
      ("X is a whole number, so '< 4' is '≤ 3' and '≥ 8' is the complement of '≤ 7'. The same a − 1 rule as the binomial.",
       "X bilangan bulat, jadi '< 4' sama dengan '≤ 3' dan '≥ 8' adalah komplemen '≤ 7'. Aturan a − 1 yang sama dengan binomial."),
      (("Write P(X ≥ 8) with the Poisson table.", "1 − F(7)."), ("Tulis P(X ≥ 8) dengan tabel Poisson.", "1 − F(7)."))),
    D("HOW", ("Poisson as a Shortcut for the Binomial", "Poisson sebagai Jalan Pintas Binomial"),
      ("Many trials with a small p: b(x; n, p) ≈ p(x; μ) with μ = np. Safe when n > 50 and np < 5.",
       "Banyak percobaan dengan p kecil: b(x; n, p) ≈ p(x; μ) dengan μ = np. Aman jika n > 50 dan np < 5."),
      ("Rare typos spread over a long book behave like random events in time.",
       "Salah ketik yang jarang di buku tebal berperilaku seperti kejadian acak dalam waktu."),
      ("600 pages, each with an error with p = .005: μ = 3, P(X = 1) ≈ F(1; 3) − F(0; 3) = .199 − .050 = .149. "
       "Bin(30, .1) also has np = 3, but n = 30 is too small, and its P(X = 0) = .042 instead of .050.",
       "600 halaman, masing-masing ada kesalahan dengan p = .005: μ = 3, P(X = 1) ≈ F(1; 3) − F(0; 3) = .199 − .050 = "
       ".149. Bin(30, .1) juga punya np = 3, tapi n = 30 terlalu kecil, dan P(X = 0)-nya .042, bukan .050."),
      ("When p is tiny, 1 − p ≈ 1 and np(1 − p) ≈ np, so mean and variance agree, just like the Poisson. Check both "
       "conditions, not only np.",
       "Jika p sangat kecil, 1 − p ≈ 1 dan np(1 − p) ≈ np, jadi rata-rata dan varians sama, persis seperti Poisson. Cek "
       "kedua syarat, bukan hanya np."),
      (("Is Bin(30, 0.1) safe to approximate by Poisson(3)?", "No, n = 30 is not more than 50."),
       ("Amankah Bin(30, 0,1) didekati dengan Poisson(3)?", "Tidak, n = 30 tidak lebih dari 50.")),
      formula=["b(x;n,p)\\approx p(x;np)\\quad (n>50,\\ np<5)"]),
    D("HOW", ("The Poisson Process", "Proses Poisson"),
      ("Events at a steady rate α give a Poisson count with μ = αt over time t (or α × area in space).",
       "Kejadian dengan laju tetap α memberi hitungan Poisson dengan μ = αt selama waktu t (atau α × luas di ruang)."),
      ("A tap dripping at a steady rate: twice as long, twice as many drops expected.",
       "Keran menetes dengan laju tetap: dua kali lebih lama, dua kali lebih banyak tetes yang diharapkan."),
      ("Pulses 6 per minute for half a minute: μ = 3, P(X ≥ 1) = 1 − e⁻³ = .950. Aircraft 8 per hour for 90 minutes: "
       "μ = 12, σ = √12 = 3.46. Trees 80 per hectare in a quarter hectare: μ = 20, P(X ≤ 16) = .221.",
       "Pulsa 6 per menit selama setengah menit: μ = 3, P(X ≥ 1) = 1 − e⁻³ = .950. Pesawat 8 per jam selama 90 menit: "
       "μ = 12, σ = √12 = 3,46. Pohon 80 per hektar di seperempat hektar: μ = 20, P(X ≤ 16) = .221."),
      ("It needs a constant rate, no two events at the same instant, and independent counts in separate intervals. Match "
       "the units first: 4 calls per hour and a 30-minute break give μ = 2, not 4 and not 120.",
       "Syaratnya laju konstan, tidak ada dua kejadian di saat yang sama, dan hitungan di interval terpisah saling bebas. "
       "Samakan satuan dulu: 4 panggilan per jam dan istirahat 30 menit memberi μ = 2, bukan 4 dan bukan 120."),
      (("4 calls per hour, 30-minute break. μ?", "2."), ("4 panggilan per jam, istirahat 30 menit. μ?", "2.")),
      formula=["\\mu=\\alpha t"]),
    D("WHAT", ("The Hypergeometric Distribution", "Distribusi Hipergeometrik"),
      ("Drawing n without replacement from N items with M successes: same mean nM/N as the binomial, but a smaller "
       "variance, multiplied by (N − n)/(N − 1).",
       "Mengambil n tanpa pengembalian dari N barang dengan M sukses: rata-rata sama nM/N seperti binomial, tapi variansnya "
       "lebih kecil, dikali (N − n)/(N − 1)."),
      ("Dealing cards from a deck: every card you take changes what is left.",
       "Membagi kartu dari tumpukan: setiap kartu yang diambil mengubah sisanya."),
      ("5 of 25 animals tagged, catch 10. Mean 10·5/25 = 2 either way. Variance with replacement 1.6, without "
       "replacement (15/24)·1.6 = 1.0.",
       "5 dari 25 hewan bertanda, tangkap 10. Rata-rata 10·5/25 = 2 di kedua cara. Varians dengan pengembalian 1,6, "
       "tanpa pengembalian (15/24)·1,6 = 1,0."),
      ("Each catch uses up the population, so extreme counts are harder to reach. Take all 25 and the count is exactly 5, "
       "variance 0.",
       "Setiap tangkapan mengurangi populasi, jadi hitungan ekstrem lebih sulit dicapai. Ambil semua 25 dan hitungannya "
       "tepat 5, varians 0."),
      (("Compared with the binomial, is the hypergeometric variance larger or smaller?", "Smaller."),
       ("Dibanding binomial, varians hipergeometrik lebih besar atau lebih kecil?", "Lebih kecil.")),
      formula=["h(x)=\\frac{\\binom{M}{x}\\binom{N-M}{n-x}}{\\binom{N}{n}}",
               "V(X)=\\frac{N-n}{N-1}\\,n\\frac{M}{N}\\left(1-\\frac{M}{N}\\right)"]),
    D("HOW", ("Possible Values of a Hypergeometric", "Nilai yang Mungkin pada Hipergeometrik"),
      ("Check the possible values first: max(0, n − (N − M)) ≤ x ≤ min(n, M).",
       "Cek nilai yang mungkin dulu: max(0, n − (N − M)) ≤ x ≤ min(n, M)."),
      ("If a bag has only 5 red balls, you cannot draw 6 reds; and if you draw more balls than there are blues, some must be red.",
       "Kalau kantong hanya punya 5 bola merah, tidak bisa mengambil 6 merah; dan kalau mengambil lebih banyak dari jumlah "
       "bola biru, sebagian pasti merah."),
      ("12 returned fridges: 7 bad compressors, 5 fine; examine 6. Only 5 are fine, so x = 1..6. P(X = 4) = C(7,4)C(5,2)/C(12,6) "
       "= 35·10/924 = .379.",
       "12 kulkas dikembalikan: 7 kompresor rusak, 5 baik; periksa 6. Hanya 5 yang baik, jadi x = 1..6. P(X = 4) = "
       "C(7,4)C(5,2)/C(12,6) = 35·10/924 = .379."),
      ("The numerators over all possible x must add up to the denominator, a free check. Jury: 12 people, 4 for "
       "acquittal, 4 interviewed: 70 + 224 + 168 + 32 + 1 = 495 = C(12, 4).",
       "Pembilang untuk semua x yang mungkin harus berjumlah sama dengan penyebut, pengecekan gratis. Juri: 12 orang, 4 "
       "untuk bebas, 4 diwawancarai: 70 + 224 + 168 + 32 + 1 = 495 = C(12, 4)."),
      (("7 bad and 5 good, draw 6. Smallest possible number of bad?", "1."),
       ("7 rusak dan 5 baik, ambil 6. Jumlah rusak terkecil yang mungkin?", "1."))),
    D("WHAT", ("The Negative Binomial", "Binomial Negatif"),
      ("X = failures before the r-th success: nb(x) = C(x + r − 1, r − 1) pʳ(1 − p)ˣ, E(X) = r(1 − p)/p, "
       "V(X) = r(1 − p)/p². With r = 1 it is the geometric.",
       "X = kegagalan sebelum sukses ke-r: nb(x) = C(x + r − 1, r − 1) pʳ(1 − p)ˣ, E(X) = r(1 − p)/p, "
       "V(X) = r(1 − p)/p². Dengan r = 1 itu geometrik."),
      ("Buying cereal boxes until you collect 2 prizes: you stop exactly on a prize.",
       "Membeli kotak sereal sampai dapat 2 hadiah: kamu berhenti tepat pada hadiah."),
      ("p = .2, stop at 2 prizes. 'Four boxes' means x = 2 failures: C(3, 1)(.2)²(.8)² = 3(.04)(.64) = .0768. E(X) = "
       "2(.8)/.2 = 8 failures, so 10 boxes expected.",
       "p = .2, berhenti di 2 hadiah. 'Empat kotak' berarti x = 2 kegagalan: C(3, 1)(.2)²(.8)² = 3(.04)(.64) = .0768. "
       "E(X) = 2(.8)/.2 = 8 kegagalan, jadi 10 kotak yang diharapkan."),
      ("The last trial must be a success, so only the first x + r − 1 trials can be arranged freely: choose where the "
       "other r − 1 successes go. Some books count all trials (X + r); check the convention.",
       "Percobaan terakhir pasti sukses, jadi hanya x + r − 1 percobaan pertama yang bisa disusun bebas: pilih posisi "
       "r − 1 sukses lainnya. Beberapa buku menghitung semua percobaan (X + r); cek konvensinya."),
      (("p = .2, r = 2. Expected number of failures?", "8."), ("p = .2, r = 2. Nilai harapan jumlah kegagalan?", "8.")),
      formula=["nb(x;r,p)=\\binom{x+r-1}{r-1}p^r(1-p)^x"]),
    D("HOW", ("Choosing the Model", "Memilih Model"),
      ("Ask what is fixed and what is counted: n fixed with the same p → binomial; drawn without replacement from a small "
       "group → hypergeometric; keep going until r successes → negative binomial; events in time or space → Poisson.",
       "Tanya apa yang tetap dan apa yang dihitung: n tetap dengan p sama → binomial; diambil tanpa pengembalian dari "
       "kelompok kecil → hipergeometrik; terus sampai r sukses → binomial negatif; kejadian dalam waktu atau ruang → Poisson."),
      ("Choosing a tool: first look at the screw, then pick the screwdriver.",
       "Memilih alat: lihat dulu sekrupnya, baru pilih obengnya."),
      ("15 buyers, 75% choose chain drive: binomial. 6 of 18 candidates, 8 first-timers: hypergeometric. Ask couples "
       "until 5 agree: negative binomial. Aircraft in one hour: Poisson. 5 ill people (p = .9) and 5 healthy (p = .2): "
       "none, p changes.",
       "15 pembeli, 75% memilih rantai: binomial. 6 dari 18 kandidat, 8 pemula: hipergeometrik. Tanya pasangan sampai 5 "
       "setuju: binomial negatif. Pesawat dalam satu jam: Poisson. 5 orang sakit (p = .9) dan 5 sehat (p = .2): tidak "
       "ada, p berubah."),
      ("Models can chain: five operators each get Poisson calls with μ = 2, so P(no call) = e⁻² = .135, and the number "
       "of idle operators is Bin(5, .135).",
       "Model bisa berantai: lima operator masing-masing mendapat panggilan Poisson dengan μ = 2, jadi P(tidak ada "
       "panggilan) = e⁻² = .135, dan jumlah operator yang menganggur adalah Bin(5, .135)."),
      (("Keep asking couples until 5 agree. Which model?", "Negative binomial."),
       ("Terus bertanya ke pasangan sampai 5 setuju. Model apa?", "Binomial negatif."))),
    S("REMEMBER", ("S07 Cheat Sheet", "Ringkasan S07"),
      ("Poisson: e^(−μ)μˣ/x!, mean = variance = μ, μ = αt.\nBinomial ≈ Poisson if n > 50 and np < 5.\n"
       "Hypergeometric: mean nM/N, variance × (N−n)/(N−1).\nBinomial ≈ hypergeometric if n/N ≤ 5%.\n"
       "Negative binomial: failures before r-th success, mean r(1−p)/p.",
       "Poisson: e^(−μ)μˣ/x!, rata-rata = varians = μ, μ = αt.\nBinomial ≈ Poisson jika n > 50 dan np < 5.\n"
       "Hipergeometrik: rata-rata nM/N, varians × (N−n)/(N−1).\nBinomial ≈ hipergeometrik jika n/N ≤ 5%.\n"
       "Binomial negatif: kegagalan sebelum sukses ke-r, rata-rata r(1−p)/p."),
      (("Which model has mean equal to variance?", "Poisson."), ("Model mana yang rata-ratanya sama dengan varians?", "Poisson."))),
]

QUIZ = [
    F(P + "2", ("Defects in a transistor are Poisson with μ = 2. P(X = 3)? (3 decimals)",
                "Cacat pada transistor berdistribusi Poisson dengan μ = 2. P(X = 3)? (3 desimal)"),
      ["0.180", ".180", "0,180", "0.18", "0,18"], ("e⁻² · 2³/3! = .1353 · 8/6 = .180.", "e⁻² · 2³/3! = .1353 · 8/6 = .180.")),
    Q(P + "3", ("Poisson μ = 4, table F(3) = .433, F(4) = .629, F(6) = .889, F(7) = .949, F(8) = .979. P(X ≥ 8)?",
                "Poisson μ = 4, tabel F(3) = .433, F(4) = .629, F(6) = .889, F(7) = .949, F(8) = .979. P(X ≥ 8)?"),
      [".979", ".021", ".051", ".030"], 2, ("1 − F(7) = 1 − .949 = .051. '≥ 8' leaves out 0..7.",
                                           "1 − F(7) = 1 − .949 = .051. '≥ 8' membuang 0..7.")),
    Q(P + "4", ("Which binomial may be approximated by a Poisson?", "Binomial mana yang boleh didekati dengan Poisson?"),
      ["Bin(30, 0.1)", "Bin(300, 0.01)", "Bin(60, 0.2)", "Bin(40, 0.05)"], 1,
      ("Needs n > 50 and np < 5. Bin(300, .01): np = 3 ✓. Bin(30, .1) and Bin(40, .05) have n too small; Bin(60, .2) has np = 12.",
       "Butuh n > 50 dan np < 5. Bin(300, .01): np = 3 ✓. Bin(30, .1) dan Bin(40, .05) n-nya terlalu kecil; Bin(60, .2) np = 12.")),
    F(P + "5", ("Pulses arrive at 6 per minute (Poisson process). P(at least one pulse in half a minute)? (3 decimals)",
                "Pulsa datang 6 per menit (proses Poisson). P(paling sedikit satu pulsa dalam setengah menit)? (3 desimal)"),
      ["0.950", ".950", "0,950", "0.95", "0,95"], ("μ = 6(0.5) = 3, so 1 − e⁻³ = .950.", "μ = 6(0,5) = 3, jadi 1 − e⁻³ = .950.")),
    Q(P + "6–7", ("5 of 25 animals are tagged. You catch 10. Compared with catching and releasing one at a time, the number of tagged animals is…",
                  "5 dari 25 hewan bertanda. Kamu menangkap 10. Dibanding menangkap dan melepas satu per satu, jumlah hewan bertanda…"),
      [("more variable", "lebih bervariasi"), ("equally variable", "sama bervariasinya"), ("less variable", "kurang bervariasi")], 2,
      ("Same mean 2, but variance (15/24)·1.6 = 1.0 instead of 1.6. Each catch uses up the population.",
       "Rata-rata sama 2, tapi varians (15/24)·1,6 = 1,0, bukan 1,6. Setiap tangkapan mengurangi populasi.")),
    F(P + "8", ("12 fridges: 7 bad, 5 fine. 6 are examined. P(exactly 4 bad)? (3 decimals)",
                "12 kulkas: 7 rusak, 5 baik. 6 diperiksa. P(tepat 4 rusak)? (3 desimal)"),
      ["0.379", ".379", "0,379"], ("C(7,4)C(5,2)/C(12,6) = 35·10/924 = .379.", "C(7,4)C(5,2)/C(12,6) = 35·10/924 = .379.")),
    F(P + "9", ("Each cereal box has a prize with p = .2. You stop at the 2nd prize. P(you open exactly 4 boxes)? (4 decimals)",
                "Setiap kotak sereal berhadiah dengan p = .2. Kamu berhenti di hadiah ke-2. P(tepat 4 kotak dibuka)? (4 desimal)"),
      ["0.0768", ".0768", "0,0768"], ("4 boxes = 2 failures, the last box a prize: C(3,1)(.2)²(.8)² = .0768.",
                                      "4 kotak = 2 kegagalan, kotak terakhir berhadiah: C(3,1)(.2)²(.8)² = .0768.")),
    Q(P + "10", ("5 ill people (each tests positive with p = .9) and 5 healthy (p = .2). The number of positives is…",
                 "5 orang sakit (masing-masing positif dengan p = .9) dan 5 sehat (p = .2). Jumlah yang positif adalah…"),
      [("binomial Bin(10, 0.55)", "binomial Bin(10, 0,55)"), ("hypergeometric", "hipergeometrik"),
       ("none of these models, p changes between trials", "bukan model-model ini, p berubah antar percobaan")], 2,
      ("n is fixed but p is not the same every time, so it is not binomial.", "n tetap tetapi p tidak sama setiap kali, jadi bukan binomial.")),
    F("S07 [ADDED]", ("Calls arrive at 4 per hour (Poisson process). Expected number during a 45-minute shift?",
                      "Panggilan datang 4 per jam (proses Poisson). Nilai harapan selama shift 45 menit?"),
      ["3"], ("μ = αt = 4(0.75) = 3. Convert 45 minutes to 0.75 hours first.", "μ = αt = 4(0,75) = 3. Ubah 45 menit jadi 0,75 jam dulu.")),
]
