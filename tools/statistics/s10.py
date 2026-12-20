"""S10: exponential, gamma and other continuous families."""
from math import exp
from statlib import S, D, Q, F, curves_svg, gamma_pdf

CHAPTER = ("S10. Exponential, Gamma, and Other Continuous Distributions",
           "S10. Eksponensial, Gamma, dan Distribusi Kontinu Lainnya")
QUIZ_CHAPTER = CHAPTER
P = "S10 summary p. "


def figures():
    curves_svg("s10-gamma", 0, 10, [(gamma_pdf(1, 1), "c1", "α = 1 (exponential)"), (gamma_pdf(2, 1), "c4", "α = 2"),
                                    (gamma_pdf(4, 1), "c2", "α = 4")], ymax=1.0, label="gamma densities, β = 1")
    e = lambda x: 0.5 * exp(-0.5 * x)  # noqa: E731
    curves_svg("s10-exp", 0, 8, [(e, "c1", None)], shade=(2, 8, e), ticks=[(0, "0"), (1.386, "median"), (2, "mean 2")],
               label="exponential, mean 2: P(X > mean) = e⁻¹ = .368")


SLIDES = [
    D("WHAT", ("The Exponential Distribution", "Distribusi Eksponensial"),
      ("f(x) = λe^(−λx) for x ≥ 0, P(X > x) = e^(−λx), mean = σ = 1/λ. λ is a rate, not the mean.",
       "f(x) = λe^(−λx) untuk x ≥ 0, P(X > x) = e^(−λx), rata-rata = σ = 1/λ. λ adalah laju, bukan rata-rata."),
      ("The wait for the next bus when buses come at random: short waits are the most common.",
       "Menunggu bus berikutnya saat bus datang acak: tunggu yang singkat paling sering."),
      ("Stress range with mean 6 MPa, so λ = 1/6: P(X ≤ 10) = 1 − e^(−10/6) = .811; P(5 ≤ X ≤ 10) = e^(−5/6) − e^(−5/3) "
       "= .435 − .189 = .246.",
       "Rentang tegangan dengan rata-rata 6 MPa, jadi λ = 1/6: P(X ≤ 10) = 1 − e^(−10/6) = .811; P(5 ≤ X ≤ 10) = "
       "e^(−5/6) − e^(−5/3) = .435 − .189 = .246."),
      ("The right tail is one power of e, so every probability is a difference of two exponentials. A large λ means "
       "events come often, so waits are short.",
       "Ekor kanannya satu pangkat e, jadi setiap peluang adalah selisih dua eksponensial. λ besar berarti kejadian sering "
       "datang, jadi tunggunya singkat."),
      (("Mean 6. λ?", "1/6."), ("Rata-rata 6. λ?", "1/6.")),
      formula=["f(x)=\\lambda e^{-\\lambda x},\\quad P(X>x)=e^{-\\lambda x},\\quad \\mu=\\sigma=1/\\lambda"]),
    D("REMEMBER", ("Most Waits Are Shorter Than the Mean", "Kebanyakan Tunggu Lebih Singkat dari Rata-rata"),
      ("Median = ln 2/λ ≈ .693/λ, below the mean 1/λ, and P(X > μ) = e⁻¹ = .368 for every exponential.",
       "Median = ln 2/λ ≈ .693/λ, di bawah rata-rata 1/λ, dan P(X > μ) = e⁻¹ = .368 untuk setiap eksponensial."),
      ("A few very long waits pull the average up, like one billionaire raising a town's average income.",
       "Beberapa tunggu yang sangat lama menarik rata-rata ke atas, seperti satu miliarder yang menaikkan rata-rata "
       "pendapatan satu kota."),
      ("Calls every 2 days on average (λ = .5): median 1.386 days; 75th percentile 2 ln 4 = 2.77 days, from η(p) = "
       "−ln(1 − p)/λ.",
       "Panggilan rata-rata tiap 2 hari (λ = .5): median 1,386 hari; persentil ke-75 2 ln 4 = 2,77 hari, dari η(p) = "
       "−ln(1 − p)/λ."),
      ("The long right tail pulls the mean above the median. 'Half the values lie above the mean' holds only for "
       "symmetric models.",
       "Ekor kanan yang panjang menarik rata-rata di atas median. 'Setengah nilai di atas rata-rata' hanya berlaku untuk "
       "model simetris."),
      (("Exponential: P(X > mean)?", "e⁻¹ = .368."), ("Eksponensial: P(X > rata-rata)?", "e⁻¹ = .368.")),
      formula=["\\eta(p)=-\\frac{\\ln(1-p)}{\\lambda}"],
      images=[("s10-exp.svg", ("Exponential: median below the mean", "Eksponensial: median di bawah rata-rata"))]),
    D("HOW", ("Exponential and Poisson Are One Process", "Eksponensial dan Poisson Satu Proses"),
      ("In a Poisson process with rate α, the count in time t is Poisson(αt) and the wait for the next event is "
       "exponential with λ = α.",
       "Dalam proses Poisson dengan laju α, hitungan dalam waktu t adalah Poisson(αt) dan tunggu untuk kejadian berikutnya "
       "eksponensial dengan λ = α."),
      ("Two questions about the same rain: how many drops in a minute, and how long until the next drop.",
       "Dua pertanyaan tentang hujan yang sama: berapa tetes dalam semenit, dan berapa lama sampai tetes berikutnya."),
      ("Pulses at 6 per minute, no pulse in half a minute. Waiting: e^(−6·0.5) = .050. Counting: Poisson(3) gives "
       "p(0) = e⁻³ = .050.",
       "Pulsa 6 per menit, tidak ada pulsa dalam setengah menit. Menunggu: e^(−6·0,5) = .050. Menghitung: Poisson(3) "
       "memberi p(0) = e⁻³ = .050."),
      ("'The wait exceeds t' and 'zero events by time t' are the same event, so they must have the same probability.",
       "'Tunggu lebih dari t' dan 'nol kejadian sampai waktu t' adalah kejadian yang sama, jadi peluangnya pasti sama."),
      (("Rate α. Distribution of the wait for the next event?", "Exponential with λ = α."),
       ("Laju α. Distribusi tunggu sampai kejadian berikutnya?", "Eksponensial dengan λ = α."))),
    D("REMEMBER", ("No Memory", "Tanpa Ingatan"),
      ("P(X ≥ t₀ + t | X ≥ t₀) = e^(−λt) = P(X ≥ t): a used exponential component is as good as new.",
       "P(X ≥ t₀ + t | X ≥ t₀) = e^(−λt) = P(X ≥ t): komponen eksponensial bekas sama bagusnya dengan yang baru."),
      ("A lottery ticket does not 'get due' after many losing draws; every draw starts fresh.",
       "Tiket lotre tidak jadi 'waktunya menang' setelah banyak kali kalah; setiap undian mulai dari nol."),
      ("λ = .01 per hour, 50 more hours. Used (already 100 h): P(X ≥ 150 | X ≥ 100) = e^(−.5) = .607. New: "
       "P(X ≥ 50) = e^(−.5) = .607. Expected remaining life is still 100 hours.",
       "λ = .01 per jam, 50 jam lagi. Bekas (sudah 100 jam): P(X ≥ 150 | X ≥ 100) = e^(−.5) = .607. Baru: P(X ≥ 50) = "
       "e^(−.5) = .607. Sisa umur harapan tetap 100 jam."),
      ("Dividing e^(−λ(t₀+t)) by e^(−λt₀) leaves e^(−λt): t₀ cancels. Real parts that wear out are not exponential; "
       "then use a Weibull, gamma or lognormal model.",
       "Membagi e^(−λ(t₀+t)) dengan e^(−λt₀) menyisakan e^(−λt): t₀ saling menghapus. Komponen nyata yang aus bukan "
       "eksponensial; gunakan model Weibull, gamma, atau lognormal."),
      (("An exponential part has worked 100 h. Is it more likely to fail in the next 50 h than a new one?", "No, equally likely."),
       ("Komponen eksponensial sudah bekerja 100 jam. Lebih mungkin rusak dalam 50 jam berikutnya dibanding yang baru?",
        "Tidak, sama mungkinnya."))),
    D("HOW", ("Components in Series", "Komponen Seri"),
      ("n independent exponential parts in series, each with rate λ: the system is exponential with rate nλ.",
       "n komponen eksponensial bebas yang dirangkai seri, masing-masing laju λ: sistemnya eksponensial dengan laju nλ."),
      ("A chain breaks at its weakest link, and more links mean more chances to break.",
       "Rantai putus di mata rantai terlemah, dan makin banyak mata rantai makin banyak peluang putus."),
      ("Five parts with λ = .01: P(system ≥ t) = (e^(−.01t))⁵ = e^(−.05t). One part lasts 100 h on average, the system "
       "only 1/.05 = 20 h, and P(X ≥ 20) = e⁻¹ = .368.",
       "Lima komponen dengan λ = .01: P(sistem ≥ t) = (e^(−.01t))⁵ = e^(−.05t). Satu komponen rata-rata tahan 100 jam, "
       "sistemnya hanya 1/.05 = 20 jam, dan P(X ≥ 20) = e⁻¹ = .368."),
      ("The system works only while all parts work, so its survival is the product of their survivals; multiplying "
       "powers of e adds the rates.",
       "Sistem bekerja hanya selama semua komponen bekerja, jadi ketahanannya adalah hasil kali ketahanan mereka; mengalikan "
       "pangkat e menjumlahkan lajunya."),
      (("5 exponential parts in series, each mean 100 h. System mean?", "20 h."),
       ("5 komponen eksponensial seri, masing-masing rata-rata 100 jam. Rata-rata sistem?", "20 jam."))),
    D("WHAT", ("The Gamma Distribution", "Distribusi Gamma"),
      ("Gamma(α, β): a flexible skewed shape with E(X) = αβ and V(X) = αβ². α = 1 gives the exponential with λ = 1/β.",
       "Gamma(α, β): bentuk miring yang fleksibel dengan E(X) = αβ dan V(X) = αβ². α = 1 memberi eksponensial dengan λ = 1/β."),
      ("α sets the shape like the mould of a cake, β stretches it like the size of the oven tray.",
       "α menentukan bentuk seperti cetakan kue, β meregangkannya seperti ukuran loyang."),
      ("Transistor life mean 24, σ = 12: β = σ²/μ = 144/24 = 6 and α = μ/β = 4. With the table: P(12 ≤ X ≤ 24) = "
       "F(4; 4) − F(2; 4) = .567 − .143 = .424.",
       "Umur transistor rata-rata 24, σ = 12: β = σ²/μ = 144/24 = 6 dan α = μ/β = 4. Dengan tabel: P(12 ≤ X ≤ 24) = "
       "F(4; 4) − F(2; 4) = .567 − .143 = .424."),
      ("The table is for β = 1, so divide x by β first, just as standardising does for the normal. Γ(n) = (n − 1)! and "
       "Γ(½) = √π.",
       "Tabel untuk β = 1, jadi bagi x dengan β dulu, sama seperti standardisasi untuk normal. Γ(n) = (n − 1)! dan Γ(½) = √π."),
      (("Gamma with mean 24 and σ = 12. α and β?", "α = 4, β = 6."), ("Gamma dengan rata-rata 24 dan σ = 12. α dan β?", "α = 4, β = 6.")),
      formula=["f(x)=\\frac{x^{\\alpha-1}e^{-x/\\beta}}{\\beta^\\alpha\\Gamma(\\alpha)}", "E(X)=\\alpha\\beta,\\quad V(X)=\\alpha\\beta^2",
               "P(X\\le x)=F(x/\\beta;\\alpha)"],
      images=[("s10-gamma.svg", ("Gamma shapes for α = 1, 2, 4", "Bentuk gamma untuk α = 1, 2, 4"))]),
    D("HOW", ("Waiting for the n-th Event", "Menunggu Kejadian ke-n"),
      ("The time to the n-th event of a Poisson process with rate λ is gamma with α = n, β = 1/λ (Erlang), mean n/λ.",
       "Waktu sampai kejadian ke-n dari proses Poisson dengan laju λ adalah gamma dengan α = n, β = 1/λ (Erlang), "
       "rata-rata n/λ."),
      ("Waiting for the 10th customer is ten exponential waits stacked one after another.",
       "Menunggu pelanggan ke-10 adalah sepuluh tunggu eksponensial yang ditumpuk berurutan."),
      ("λ = .5 per minute, 10th customer: mean 20 min. P(X ≤ 30) = F(15; 10) = .930. Same as Poisson(15): at least 10 "
       "customers by minute 30 = 1 − F(9; 15) = 1 − .070 = .930.",
       "λ = .5 per menit, pelanggan ke-10: rata-rata 20 menit. P(X ≤ 30) = F(15; 10) = .930. Sama dengan Poisson(15): "
       "paling sedikit 10 pelanggan sampai menit 30 = 1 − F(9; 15) = 1 − .070 = .930."),
      ("'The n-th event by time t' means 'at least n events in time t'. One rate λ, three questions: how many (Poisson), "
       "the next one (exponential), the n-th one (gamma).",
       "'Kejadian ke-n sampai waktu t' berarti 'paling sedikit n kejadian dalam waktu t'. Satu laju λ, tiga pertanyaan: "
       "berapa banyak (Poisson), yang berikutnya (eksponensial), yang ke-n (gamma)."),
      (("λ = .5 per minute. Mean time to the 10th customer?", "20 minutes."),
       ("λ = .5 per menit. Rata-rata waktu sampai pelanggan ke-10?", "20 menit."))),
    D("WHAT", ("Weibull, Lognormal, Beta, Chi-squared", "Weibull, Lognormal, Beta, Chi-kuadrat"),
      ("Know each family's values and its cdf route: Weibull F = 1 − e^(−(x/β)^α); lognormal F = Φ((ln x − μ)/σ); beta on "
       "[A, B], mean A + (B − A)α/(α + β); chi-squared ν = gamma with α = ν/2, β = 2.",
       "Kenali nilai dan jalur cdf tiap keluarga: Weibull F = 1 − e^(−(x/β)^α); lognormal F = Φ((ln x − μ)/σ); beta di "
       "[A, B], rata-rata A + (B − A)α/(α + β); chi-kuadrat ν = gamma dengan α = ν/2, β = 2."),
      ("Specialised tools: Weibull for wear, lognormal for sizes, beta for proportions, chi-squared for inference.",
       "Alat khusus: Weibull untuk keausan, lognormal untuk ukuran, beta untuk proporsi, chi-kuadrat untuk inferensi."),
      ("Weibull α = 2, β = 10: P(X ≤ 10) = 1 − e⁻¹ = .632. Lognormal pit depth μ = .353, σ = .754: P(1 ≤ X ≤ 2) = "
       "Φ(.45) − Φ(−.47) = .354; median e^.353 = 1.42, mean 1.89. Beta on [2, 5], α = 2, β = 3: mean 2 + 3(2/5) = 3.2 days.",
       "Weibull α = 2, β = 10: P(X ≤ 10) = 1 − e⁻¹ = .632. Kedalaman lubang lognormal μ = .353, σ = .754: P(1 ≤ X ≤ 2) = "
       "Φ(.45) − Φ(−.47) = .354; median e^.353 = 1,42, rata-rata 1,89. Beta di [2, 5], α = 2, β = 3: rata-rata 2 + 3(2/5) "
       "= 3,2 hari."),
      ("In the lognormal, μ and σ describe ln X, not X, so take logs first. Write (x/β)^α carefully: divide first, then "
       "raise to the power.",
       "Pada lognormal, μ dan σ menggambarkan ln X, bukan X, jadi ambil log dulu. Tulis (x/β)^α dengan hati-hati: bagi "
       "dulu, baru pangkatkan."),
      (("Lognormal: do μ and σ describe X or ln X?", "ln X."), ("Lognormal: μ dan σ menggambarkan X atau ln X?", "ln X."))),
    D("HOW", ("The Mean Alone Does Not Fix a Probability", "Rata-rata Saja Tidak Menentukan Peluang"),
      ("Three models with mean 1 hour give different P(X ≤ 1): uniform [0, 2] .500, exponential .632, gamma (α = 2, β = .5) .594.",
       "Tiga model dengan rata-rata 1 jam memberi P(X ≤ 1) yang berbeda: uniform [0, 2] .500, eksponensial .632, gamma "
       "(α = 2, β = .5) .594."),
      ("Two classes can share the same average grade and still have very different shares of passes.",
       "Dua kelas bisa punya rata-rata nilai yang sama tetapi proporsi lulus yang sangat berbeda."),
      ("To choose a family, ask: which values are possible (all reals, x ≥ 0, or an interval)? Symmetric or skewed? Does "
       "the story mention a Poisson process, a proportion or a normal logarithm?",
       "Untuk memilih keluarga, tanya: nilai apa yang mungkin (semua real, x ≥ 0, atau interval)? Simetris atau miring? "
       "Apakah ceritanya menyebut proses Poisson, proporsi, atau logaritma normal?"),
      ("The longer the right tail, the more the mean is pulled up, and the more values sit below it.",
       "Makin panjang ekor kanan, makin tertarik rata-rata ke atas, dan makin banyak nilai di bawahnya."),
      (("Uniform [0, 2], exponential, gamma, all mean 1. Largest P(X ≤ 1)?", "Exponential (.632)."),
       ("Uniform [0, 2], eksponensial, gamma, semua rata-rata 1. P(X ≤ 1) terbesar?", "Eksponensial (.632)."))),
    S("REMEMBER", ("S10 Cheat Sheet", "Ringkasan S10"),
      ("Exponential: P(X > x) = e^(−λx), mean 1/λ, median .693/λ, no memory.\nSeries of n: rate nλ.\n"
       "Gamma: mean αβ, variance αβ²; P(X ≤ x) = F(x/β; α).\nn-th event: gamma α = n, β = 1/λ.\n"
       "Weibull 1 − e^(−(x/β)^α); lognormal Φ((ln x − μ)/σ).",
       "Eksponensial: P(X > x) = e^(−λx), rata-rata 1/λ, median .693/λ, tanpa ingatan.\nSeri n komponen: laju nλ.\n"
       "Gamma: rata-rata αβ, varians αβ²; P(X ≤ x) = F(x/β; α).\nKejadian ke-n: gamma α = n, β = 1/λ.\n"
       "Weibull 1 − e^(−(x/β)^α); lognormal Φ((ln x − μ)/σ)."),
      (("Gamma mean and variance?", "αβ and αβ²."), ("Rata-rata dan varians gamma?", "αβ dan αβ²."))),
]

QUIZ = [
    F(P + "2", ("Exponential with mean 6. P(X ≤ 10)? (3 decimals)", "Eksponensial dengan rata-rata 6. P(X ≤ 10)? (3 desimal)"),
      ["0.811", ".811", "0,811"], ("λ = 1/6: 1 − e^(−10/6) = 1 − .189 = .811.", "λ = 1/6: 1 − e^(−10/6) = 1 − .189 = .811.")),
    Q(P + "3", ("For every exponential distribution, P(X > mean) is…", "Untuk setiap distribusi eksponensial, P(X > rata-rata) adalah…"),
      [".5", ".368", ".632", "it depends on λ"], 1, ("P(X > 1/λ) = e^(−λ·1/λ) = e⁻¹ = .368. The long tail pulls the mean up.",
                                                     "P(X > 1/λ) = e^(−λ·1/λ) = e⁻¹ = .368. Ekor panjang menarik rata-rata ke atas.")),
    Q(P + "5–6", ("An exponential component has already worked 100 hours. Is it more likely to fail in the next 50 hours than a new one?",
                  "Komponen eksponensial sudah bekerja 100 jam. Apakah lebih mungkin rusak dalam 50 jam berikutnya dibanding yang baru?"),
      [("Yes, it is old", "Ya, sudah tua"), ("No, exactly as likely", "Tidak, persis sama mungkinnya"),
       ("No, it has proved itself strong", "Tidak, sudah terbukti kuat")], 1,
      ("No memory: P(X ≥ 150 | X ≥ 100) = e^(−50λ) = P(X ≥ 50).", "Tanpa ingatan: P(X ≥ 150 | X ≥ 100) = e^(−50λ) = P(X ≥ 50).")),
    F(P + "7", ("Five independent exponential parts in series, each with λ = .01 per hour. Mean life of the system (hours)?",
                "Lima komponen eksponensial bebas dirangkai seri, masing-masing λ = .01 per jam. Rata-rata umur sistem (jam)?"),
      ["20"], ("Rates add: 5(.01) = .05, so the mean is 1/.05 = 20.", "Laju dijumlahkan: 5(.01) = .05, jadi rata-ratanya 1/.05 = 20.")),
    Q(P + "9", ("A gamma variable has mean 24 and standard deviation 12. (α, β)?", "Variabel gamma punya rata-rata 24 dan simpangan baku 12. (α, β)?"),
      ["(2, 12)", "(4, 6)", "(6, 4)", "(24, 1)"], 1, ("β = σ²/μ = 144/24 = 6, α = μ/β = 4.", "β = σ²/μ = 144/24 = 6, α = μ/β = 4.")),
    Q(P + "10", ("Customers arrive at λ = .5 per minute. The time until the 10th customer is…",
                 "Pelanggan datang dengan λ = .5 per menit. Waktu sampai pelanggan ke-10 adalah…"),
      [("exponential with mean 20", "eksponensial dengan rata-rata 20"), ("gamma with α = 10, β = 2", "gamma dengan α = 10, β = 2"),
       ("Poisson with μ = 5", "Poisson dengan μ = 5"), ("gamma with α = 10, β = .5", "gamma dengan α = 10, β = .5")], 1,
      ("The n-th event is gamma with α = n = 10 and β = 1/λ = 2, mean 20.", "Kejadian ke-n adalah gamma dengan α = n = 10 dan β = 1/λ = 2, rata-rata 20.")),
    F(P + "13", ("Weibull with α = 2, β = 10. P(X ≤ 10)? (3 decimals)", "Weibull dengan α = 2, β = 10. P(X ≤ 10)? (3 desimal)"),
      ["0.632", ".632", "0,632"], ("1 − e^(−(10/10)²) = 1 − e⁻¹ = .632.", "1 − e^(−(10/10)²) = 1 − e⁻¹ = .632.")),
    Q(P + "14–15", ("Three waiting-time models all have mean 1 hour: uniform on [0, 2], exponential, gamma. Which gives the best chance of waiting at most 1 hour?",
                    "Tiga model waktu tunggu semuanya rata-rata 1 jam: uniform di [0, 2], eksponensial, gamma. Mana yang memberi peluang terbesar menunggu paling lama 1 jam?"),
      [("Uniform", "Uniform"), ("Exponential", "Eksponensial"), ("All equal, the means agree", "Semua sama, rata-ratanya sama")], 1,
      ("Uniform .500, exponential .632, gamma (α = 2) .594. Shape, not the mean, fixes the probability.",
       "Uniform .500, eksponensial .632, gamma (α = 2) .594. Bentuk, bukan rata-rata, yang menentukan peluang.")),
    F(P + "3", ("Calls come every 2 days on average (exponential). Median wait in days? (3 decimals)",
                      "Panggilan datang rata-rata tiap 2 hari (eksponensial). Median tunggu dalam hari? (3 desimal)"),
      ["1.386", "1,386"], ("λ = .5, median = ln 2/λ = .693/.5 = 1.386.", "λ = .5, median = ln 2/λ = .693/.5 = 1,386.")),
]
