"""S13: sampling distributions."""
from statlib import S, D, Q, F, bars_svg

CHAPTER = ("S13. Statistics and Their Sampling Distributions", "S13. Statistik dan Distribusi Samplingnya")
QUIZ_CHAPTER = CHAPTER
P = "S13 summary p. "


def figures():
    bars_svg("s13-xbar", [80, 90, 100, 110, 120], [.04, .12, .29, .30, .25], "x̄ for n = 2 sales, mean 106")


SLIDES = [
    D("WHAT", ("Statistics Are Random", "Statistik Itu Acak"),
      ("A new sample gives a new mean, so a statistic like X̄ has its own distribution: its sampling distribution. "
       "The parameter μ stays fixed.",
       "Sampel baru memberi rata-rata baru, jadi statistik seperti X̄ punya distribusinya sendiri: distribusi sampling. "
       "Parameter μ tetap."),
      ("Scooping soup with a ladle: every scoop tastes a little different, but the pot does not change.",
       "Menyendok sup dengan sendok sayur: setiap sendokan rasanya sedikit beda, tapi isi pancinya tidak berubah."),
      ("Six samples of 10 from a population with μ = 4.43 gave means 4.40, 4.23, 4.13, 3.62, 5.93, 5.76: none equals μ.",
       "Enam sampel berukuran 10 dari populasi dengan μ = 4,43 memberi rata-rata 4,40; 4,23; 4,13; 3,62; 5,93; 5,76: "
       "tidak ada yang sama dengan μ."),
      ("Before sampling, X̄ and S² (capitals) are random variables; after sampling, x̄ and s² (small) are just numbers. "
       "μ and σ are fixed and usually unknown.",
       "Sebelum sampling, X̄ dan S² (huruf besar) adalah variabel acak; setelah sampling, x̄ dan s² (huruf kecil) hanya "
       "angka. μ dan σ tetap dan biasanya tidak diketahui."),
      (("Which is random: μ or X̄?", "X̄."), ("Mana yang acak: μ atau X̄?", "X̄."))),
    D("REMEMBER", ("What Counts as a Random Sample", "Apa Itu Sampel Acak"),
      ("A random sample means X₁, …, Xₙ are independent and from the same distribution (iid).",
       "Sampel acak berarti X₁, …, Xₙ saling bebas dan dari distribusi yang sama (iid)."),
      ("Drawing from a well-shuffled deck and putting each card back every time.",
       "Mengambil dari tumpukan kartu yang dikocok rata dan mengembalikan setiap kartu tiap kali."),
      ("With replacement, or from an endless process: exactly iid. Without replacement with n ≤ 5% of N: approximately "
       "iid (50 of 10,000 is 0.5%). 4 from a box of 10 without replacement: not iid.",
       "Dengan pengembalian, atau dari proses tanpa akhir: tepat iid. Tanpa pengembalian dengan n ≤ 5% dari N: kira-kira "
       "iid (50 dari 10.000 adalah 0,5%). 4 dari kotak berisi 10 tanpa pengembalian: tidak iid."),
      ("Three things shape a sampling distribution: the population, n and the sampling method. When listing is too hard, "
       "simulate: state the statistic, population, n and repetitions k, then histogram the k values.",
       "Tiga hal membentuk distribusi sampling: populasi, n, dan cara sampling. Jika terlalu sulit didaftar, simulasikan: "
       "sebutkan statistik, populasi, n, dan pengulangan k, lalu buat histogram k nilai itu."),
      (("4 drawn from a box of 10 without replacement. Random sample (iid)?", "No."),
       ("4 diambil dari kotak berisi 10 tanpa pengembalian. Sampel acak (iid)?", "Tidak."))),
    D("HOW", ("Listing a Sampling Distribution", "Mendaftar Distribusi Sampling"),
      ("For a small case, list every ordered sample, compute the statistic, and collect equal values.",
       "Untuk kasus kecil, daftar setiap sampel berurutan, hitung statistiknya, dan kumpulkan nilai yang sama."),
      ("Rolling two dice and tallying every possible average.", "Melempar dua dadu dan mencatat setiap rata-rata yang mungkin."),
      ("Two sales, each 80, 100, 120 with p = .2, .3, .5: x̄ = 80, 90, 100, 110, 120 with p = .04, .12, .29, .30, .25. "
       "(80, 100) and (100, 80) both give 90: .06 + .06 = .12. μ = 106, σ² = 244: E(X̄) = 106, V(X̄) = 122 = 244/2, "
       "E(S²) = 244.",
       "Dua penjualan, masing-masing 80, 100, 120 dengan p = .2, .3, .5: x̄ = 80, 90, 100, 110, 120 dengan p = .04, .12, "
       ".29, .30, .25. (80, 100) dan (100, 80) sama-sama memberi 90: .06 + .06 = .12. μ = 106, σ² = 244: E(X̄) = 106, "
       "V(X̄) = 122 = 244/2, E(S²) = 244."),
      ("Same centre, narrower with larger n. Dividing by n − 1 makes S² hit σ² on average.",
       "Pusat sama, makin sempit dengan n lebih besar. Membagi dengan n − 1 membuat S² rata-rata tepat σ²."),
      (("σ² = 244, n = 2. V(X̄)?", "122."), ("σ² = 244, n = 2. V(X̄)?", "122.")),
      images=[("s13-xbar.svg", ("Sampling distribution of x̄ for n = 2", "Distribusi sampling x̄ untuk n = 2"))]),
    D("HOW", ("The Largest of n", "Yang Terbesar dari n"),
      ("For a maximum M, work with 'all of them are at most c': P(M ≤ c) = [P(X ≤ c)]ⁿ, then subtract.",
       "Untuk maksimum M, pakai 'semuanya paling besar c': P(M ≤ c) = [P(X ≤ c)]ⁿ, lalu kurangkan."),
      ("The tallest in a group is at most 180 cm exactly when everyone is at most 180 cm.",
       "Yang tertinggi di kelompok paling tinggi 180 cm tepat jika semua orang paling tinggi 180 cm."),
      ("Envelopes 0, 5, 10 with p = .5, .3, .2, three drawn: P(M = 0) = .5³ = .125; P(M = 5) = .8³ − .5³ = .512 − .125 = "
       ".387; P(M = 10) = 1 − .8³ = .488.",
       "Amplop 0, 5, 10 dengan p = .5, .3, .2, tiga diambil: P(M = 0) = .5³ = .125; P(M = 5) = .8³ − .5³ = .512 − .125 = "
       ".387; P(M = 10) = 1 − .8³ = .488."),
      ("'All at most c' is an AND of independent events, so it multiplies. P(M = 5) is not .3³: only one envelope needs "
       "5, as long as none has 10.",
       "'Semua paling besar c' adalah DAN dari kejadian bebas, jadi dikalikan. P(M = 5) bukan .3³: cukup satu amplop "
       "berisi 5, asalkan tidak ada yang berisi 10."),
      (("P(X ≤ 5) = .8, three draws. P(max ≤ 5)?", ".512."), ("P(X ≤ 5) = .8, tiga pengambilan. P(maks ≤ 5)?", ".512.")),
      formula=["P(M\\le c)=[P(X\\le c)]^n"]),
    D("REMEMBER", ("Mean and Spread of X̄ and the Total", "Rata-rata dan Sebaran X̄ dan Total"),
      ("E(X̄) = μ and σX̄ = σ/√n; the total T₀ has mean nμ and σ√n. True for any population and any n.",
       "E(X̄) = μ dan σX̄ = σ/√n; total T₀ punya rata-rata nμ dan σ√n. Berlaku untuk populasi apa pun dan n berapa pun."),
      ("Averages calm down like a crowd's opinion; totals pile up like a stack of bricks.",
       "Rata-rata menjadi tenang seperti pendapat orang banyak; total menumpuk seperti tumpukan bata."),
      ("Fatigue cycles μ = 28,000, σ = 5000, n = 25: σX̄ = 5000/5 = 1000 and σT₀ = 5(5000) = 25,000. With n = 100: σX̄ = 500.",
       "Siklus kelelahan μ = 28.000, σ = 5000, n = 25: σX̄ = 5000/5 = 1000 dan σT₀ = 5(5000) = 25.000. Dengan n = 100: σX̄ = 500."),
      ("Variances of independent values add: V(T₀) = nσ², and X̄ = T₀/n divides that by n². To halve σX̄ you need 4 times "
       "the data; for a tenth, 100 times.",
       "Varians nilai-nilai bebas dijumlahkan: V(T₀) = nσ², dan X̄ = T₀/n membaginya dengan n². Untuk membagi dua σX̄ "
       "butuh 4 kali data; untuk sepersepuluh, 100 kali."),
      (("How much larger must n be to halve σX̄?", "4 times."), ("Berapa kali n harus diperbesar untuk membagi dua σX̄?", "4 kali.")),
      formula=["E(\\bar X)=\\mu,\\quad \\sigma_{\\bar X}=\\frac{\\sigma}{\\sqrt n}", "E(T_0)=n\\mu,\\quad \\sigma_{T_0}=\\sqrt n\\,\\sigma"]),
    D("HOW", ("Sampling from a Normal Population", "Sampling dari Populasi Normal"),
      ("If the population is normal, X̄ and T₀ are exactly normal for every n: Z = (X̄ − μ)/(σ/√n).",
       "Jika populasinya normal, X̄ dan T₀ tepat normal untuk n berapa pun: Z = (X̄ − μ)/(σ/√n)."),
      ("Ask who the question is about, one item or an average, before choosing σ or σ/√n.",
       "Tanya pertanyaannya tentang siapa, satu barang atau rata-rata, sebelum memilih σ atau σ/√n."),
      ("Garbage trucks N(13, 4²) min, between 12 and 15. One truck: z = −.25 and .50, .2902. Mean of 16: σ = 4/4 = 1, "
       "z = −1 and 2, .8185. Eggs N(53, .3²), a dozen: total mean 636, σ = √12(.3) = 1.039.",
       "Truk sampah N(13, 4²) menit, antara 12 dan 15. Satu truk: z = −.25 dan .50, .2902. Rata-rata 16: σ = 4/4 = 1, "
       "z = −1 dan 2, .8185. Telur N(53; .3²), selusin: rata-rata total 636, σ = √12(.3) = 1,039."),
      ("A sum of independent normals is normal (S12), and X̄ is a sum divided by n.",
       "Jumlah normal-normal yang bebas tetap normal (S12), dan X̄ adalah jumlah dibagi n."),
      (("N(13, 4²), mean of 16. σ of the mean?", "1."), ("N(13, 4²), rata-rata 16. σ dari rata-ratanya?", "1.")),
      formula=["Z=\\frac{\\bar X-\\mu}{\\sigma/\\sqrt n}"]),
    D("HOW", ("How Large Must n Be?", "Seberapa Besar n Harus?"),
      ("Set the condition with σ/√n, solve for n, and always round up.",
       "Tulis syaratnya dengan σ/√n, selesaikan untuk n, dan selalu bulatkan ke atas."),
      ("Buying enough paint: 15.96 cans means you buy 16.", "Membeli cat secukupnya: 15,96 kaleng berarti beli 16."),
      ("Density N(2.65, .85²), want P(X̄ ≤ 3.00) ≥ .95: .35 ≥ 1.645(.85/√n), √n ≥ 3.995, n ≥ 15.96, so n = 16. "
       "Pack of 4 batteries N(10, 1) each: total N(40, 2²), exceeded by only 5%: 40 + 1.645(2) = 43.29 h.",
       "Densitas N(2,65; .85²), ingin P(X̄ ≤ 3,00) ≥ .95: .35 ≥ 1,645(.85/√n), √n ≥ 3,995, n ≥ 15,96, jadi n = 16. "
       "Paket 4 baterai N(10, 1) masing-masing: total N(40, 2²), dilampaui hanya 5%: 40 + 1,645(2) = 43,29 jam."),
      ("A larger n shrinks σ/√n, so the condition holds from some n on. Rounding down (15) would miss the target.",
       "n yang lebih besar mengecilkan σ/√n, jadi syaratnya terpenuhi mulai n tertentu. Membulatkan ke bawah (15) akan "
       "meleset dari target."),
      (("You get n ≥ 15.96. Which n?", "16."), ("Didapat n ≥ 15,96. n berapa?", "16."))),
    S("REMEMBER", ("S13 Cheat Sheet", "Ringkasan S13"),
      ("Statistic = random; parameter = fixed.\nRandom sample = iid.\nE(X̄) = μ, σX̄ = σ/√n.\nT₀: mean nμ, σ√n.\n"
       "Normal population ⇒ X̄ normal for every n.\nMax: P(M ≤ c) = [P(X ≤ c)]ⁿ.\nSample size: round up.",
       "Statistik = acak; parameter = tetap.\nSampel acak = iid.\nE(X̄) = μ, σX̄ = σ/√n.\nT₀: rata-rata nμ, σ√n.\n"
       "Populasi normal ⇒ X̄ normal untuk setiap n.\nMaks: P(M ≤ c) = [P(X ≤ c)]ⁿ.\nUkuran sampel: bulatkan ke atas."),
      (("σX̄ for σ = 10 and n = 25?", "2."), ("σX̄ untuk σ = 10 dan n = 25?", "2."))),
]

QUIZ = [
    Q(P + "2", ("Which is a random variable?", "Mana yang merupakan variabel acak?"),
      ["μ", "σ", "X̄ (before sampling)", "x̄ = 4.40 (after sampling)"], 2,
      ("X̄ changes from sample to sample. μ and σ are fixed; x̄ is one observed number.",
       "X̄ berubah dari sampel ke sampel. μ dan σ tetap; x̄ adalah satu angka yang teramati.")),
    Q(P + "3", ("Which is NOT (even approximately) a random sample?", "Mana yang BUKAN (bahkan kira-kira) sampel acak?"),
      [("With replacement from a box", "Dengan pengembalian dari kotak"), ("50 students from 10,000", "50 mahasiswa dari 10.000"),
       ("4 drawn without replacement from a box of 10", "4 diambil tanpa pengembalian dari kotak berisi 10")], 2,
      ("4/10 = 40% > 5%: later draws depend on earlier ones.", "4/10 = 40% > 5%: pengambilan berikutnya bergantung pada sebelumnya.")),
    F(P + "4", ("Two sales, each 80, 100 or 120 with p = .2, .3, .5. P(x̄ = 90)?", "Dua penjualan, masing-masing 80, 100, atau 120 dengan p = .2, .3, .5. P(x̄ = 90)?"),
      [".12", "0.12", "0,12"], ("(80, 100) and (100, 80): 2(.2)(.3) = .12.", "(80, 100) dan (100, 80): 2(.2)(.3) = .12.")),
    F(P + "5", ("Envelopes hold 0, 5, 10 with p = .5, .3, .2. Three drawn with replacement. P(largest = 5)? (3 decimals)",
                "Amplop berisi 0, 5, 10 dengan p = .5, .3, .2. Tiga diambil dengan pengembalian. P(terbesar = 5)? (3 desimal)"),
      [".387", "0.387", "0,387"], (".8³ − .5³ = .512 − .125 = .387.", ".8³ − .5³ = .512 − .125 = .387.")),
    Q(P + "6–7", ("You want to halve the standard deviation of your sample mean. How much larger must the sample be?",
                  "Kamu ingin membagi dua simpangan baku rata-rata sampel. Berapa kali sampel harus diperbesar?"),
      ["√2 times", "2 times", "4 times"], 2, ("σ/√n halves when √n doubles, i.e. n × 4.", "σ/√n jadi setengah saat √n dua kali lipat, yaitu n × 4.")),
    Q(P + "8", ("Truck times N(13, 4²). P(12 ≤ X̄ ≤ 15) for the mean of 16 trucks uses which σ?",
                "Waktu truk N(13, 4²). P(12 ≤ X̄ ≤ 15) untuk rata-rata 16 truk memakai σ yang mana?"),
      ["4", "1", "16", "0.25"], 1, ("σ/√n = 4/√16 = 1, giving z = −1 and 2, .8185.", "σ/√n = 4/√16 = 1, memberi z = −1 dan 2, .8185.")),
    F(P + "9", ("Batteries N(10, 1²) h each, pack of 4. The total exceeded by only 5% of packs? (2 decimals)",
                "Baterai N(10, 1²) jam masing-masing, paket isi 4. Total yang hanya dilampaui 5% paket? (2 desimal)"),
      ["43.29", "43,29"], ("Total N(40, 2²): 40 + 1.645(2) = 43.29.", "Total N(40, 2²): 40 + 1,645(2) = 43,29.")),
    F(P + "9", ("σ = .85, want P(X̄ ≤ μ + .35) ≥ .95. Smallest n?", "σ = .85, ingin P(X̄ ≤ μ + .35) ≥ .95. n terkecil?"),
      ["16"], ("1.645(.85)/√n ≤ .35 gives n ≥ 15.96; round up to 16.", "1,645(.85)/√n ≤ .35 memberi n ≥ 15,96; bulatkan ke atas jadi 16.")),
    F("S13 [ADDED]", ("Population σ = 12, sample of n = 36. σX̄?", "σ populasi = 12, sampel n = 36. σX̄?"), ["2"],
      ("12/√36 = 2.", "12/√36 = 2.")),
]
