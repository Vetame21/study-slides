"""S06: expected value, variance and the binomial distribution."""
from statlib import S, D, Q, F, bars_svg
from math import comb

CHAPTER = ("S06. Expected Value, Variance, and the Binomial Distribution",
           "S06. Nilai Harapan, Varians, dan Distribusi Binomial")
QUIZ_CHAPTER = CHAPTER
P = "S06 summary p. "


def figures():
    bars_svg("s06-bin-6", list(range(7)), [comb(6, k) / 64 for k in range(7)], "successes x, X ~ Bin(6, 0.5)", mark=(3,))


SLIDES = [
    S("REMEMBER", ("[NOTE] Where S06–S14 Come From", "[NOTE] Sumber S06–S14"),
      ("Lectures S06–S14 are built from condensed summaries of the teacher's slides (Youliang Zhong, based on Devore), "
       "not from the full PPT. Sources say \"S06 summary p. N\": the page in that summary.",
       "Kuliah S06–S14 dibuat dari ringkasan slide dosen (Youliang Zhong, berdasarkan Devore), bukan dari PPT lengkap. "
       "Sumber ditulis \"S06 summary p. N\": halaman di ringkasan itu."),
      (("Where do the S06–S14 slides come from?", "Condensed summaries of the teacher's lecture slides."),
       ("Dari mana slide S06–S14 berasal?", "Ringkasan slide kuliah dosen.")),
      explain=("Every slide has two layers. The top is the core in one or two sentences. The Explain box gives an "
               "analogy, a small worked example and why it works. Quiz questions marked [ADDED] are extra practice "
               "written for this site; all the others come from the summaries.",
               "Setiap slide punya dua lapis. Bagian atas adalah inti dalam satu atau dua kalimat. Kotak Penjelasan "
               "berisi analogi, contoh kecil yang dikerjakan, dan kenapa itu berlaku. Soal kuis bertanda [ADDED] adalah "
               "latihan tambahan untuk situs ini; sisanya berasal dari ringkasan.")),
    D("WHAT", ("Expected Value", "Nilai Harapan"),
      ("E(X) = Σ x·p(x): weight every value by its probability and add. It is the long-run average.",
       "E(X) = Σ x·p(x): bobot setiap nilai dengan peluangnya lalu jumlahkan. Itu rata-rata jangka panjang."),
      ("The balance point of a seesaw: put weight p(x) at each x and find where it balances.",
       "Titik seimbang jungkat-jungkit: taruh beban p(x) di setiap x dan cari titik seimbangnya."),
      ("Courses per student: 1(.01) + 2(.03) + 3(.13) + 4(.25) + 5(.39) + 6(.17) + 7(.02) = 4.57. Not the middle "
       "value 4, and not even a possible value.",
       "Mata kuliah per mahasiswa: 1(.01) + 2(.03) + 3(.13) + 4(.25) + 5(.39) + 6(.17) + 7(.02) = 4,57. Bukan nilai "
       "tengah 4, dan bahkan bukan nilai yang mungkin."),
      ("Over many repetitions, value x shows up a share p(x) of the time, so the average of all results is Σ x·p(x). "
       "A Bernoulli variable (1 with probability p, else 0) has E(X) = 0(1 − p) + 1·p = p.",
       "Setelah banyak pengulangan, nilai x muncul sebanyak proporsi p(x), jadi rata-rata semua hasil adalah Σ x·p(x). "
       "Variabel Bernoulli (1 dengan peluang p, selain itu 0) punya E(X) = 0(1 − p) + 1·p = p."),
      (("Must E(X) be a value X can take?", "No."), ("Apakah E(X) harus nilai yang bisa diambil X?", "Tidak.")),
      formula=["E(X) = \\mu = \\sum_x x\\,p(x)"]),
    D("HOW", ("Expected Value of a Function", "Nilai Harapan dari Suatu Fungsi"),
      ("E[h(X)] = Σ h(x)·p(x): apply h to every value, then average. Plugging in the mean works only for a straight "
       "line: E(aX + b) = aE(X) + b.",
       "E[h(X)] = Σ h(x)·p(x): terapkan h ke setiap nilai, lalu rata-ratakan. Memasukkan rata-rata hanya berlaku untuk "
       "garis lurus: E(aX + b) = aE(X) + b."),
      ("Averaging the prices of the items you bought is not the same as the price of the 'average item'.",
       "Rata-rata harga barang yang dibeli tidak sama dengan harga 'barang rata-rata'."),
      ("Violations Y: P = .60, .25, .10, .05 for y = 0..3, E(Y) = 0.60. Surcharge 100Y²: E = 0(.60) + 100(.25) + "
       "400(.10) + 900(.05) = 110 dollars, not 100(0.60)² = 36. Profit 800X − 900 with E(X) = 2: 800(2) − 900 = 700.",
       "Pelanggaran Y: P = .60, .25, .10, .05 untuk y = 0..3, E(Y) = 0,60. Biaya tambahan 100Y²: E = 0(.60) + "
       "100(.25) + 400(.10) + 900(.05) = 110 dolar, bukan 100(0,60)² = 36. Laba 800X − 900 dengan E(X) = 2: "
       "800(2) − 900 = 700."),
      ("Squaring makes rare large values count far more, so the average of squares is bigger than the square of the "
       "average. A straight line moves every value the same way, so the average moves the same way too.",
       "Pengkuadratan membuat nilai besar yang jarang jauh lebih berpengaruh, jadi rata-rata kuadrat lebih besar dari "
       "kuadrat rata-rata. Garis lurus menggeser semua nilai dengan cara yang sama, jadi rata-ratanya juga."),
      (("E(Y) = 0.6. Is E(100Y²) equal to 36?", "No, compute Σ 100y²·p(y) (= 110)."),
       ("E(Y) = 0,6. Apakah E(100Y²) = 36?", "Tidak, hitung Σ 100y²·p(y) (= 110).")),
      formula=["E[h(X)] = \\sum_x h(x)\\,p(x)", "E(aX+b) = aE(X)+b"]),
    D("WHAT", ("Variance and Standard Deviation", "Varians dan Simpangan Baku"),
      ("V(X) = E[(X − μ)²] = E(X²) − μ². σ = √V(X) is back in the original units.",
       "V(X) = E[(X − μ)²] = E(X²) − μ². σ = √V(X) kembali ke satuan asli."),
      ("How far, on average, the darts land from the bullseye (squared, so misses on both sides count).",
       "Seberapa jauh rata-rata anak panah mendarat dari pusat (dikuadratkan, jadi meleset ke dua arah sama-sama dihitung)."),
      ("Computer store: x = 0, 1, 2, 3 with p = .1, .2, .3, .4, μ = 2. Definition: 4(.1) + 1(.2) + 0(.3) + 1(.4) = 1. "
       "Shortcut: E(X²) = 0 + .2 + 1.2 + 3.6 = 5, so 5 − 2² = 1.",
       "Toko komputer: x = 0, 1, 2, 3 dengan p = .1, .2, .3, .4, μ = 2. Definisi: 4(.1) + 1(.2) + 0(.3) + 1(.4) = 1. "
       "Jalan pintas: E(X²) = 0 + .2 + 1,2 + 3,6 = 5, jadi 5 − 2² = 1."),
      ("Squaring stops positive and negative deviations from cancelling. The shortcut is quicker because you only need "
       "E(X²): square first, then average. μ² is the other order: average first, then square.",
       "Pengkuadratan mencegah simpangan positif dan negatif saling menghapus. Jalan pintas lebih cepat karena cukup "
       "E(X²): kuadratkan dulu, baru rata-ratakan. μ² urutan sebaliknya: rata-ratakan dulu, baru kuadratkan."),
      (("E(X²) = 5 and μ = 2. V(X)?", "1."), ("E(X²) = 5 dan μ = 2. V(X)?", "1.")),
      formula=["V(X) = E(X^2) - \\mu^2"]),
    D("REMEMBER", ("Shifting and Scaling", "Menggeser dan Menskala"),
      ("V(aX + b) = a²V(X) and σ(aX+b) = |a|σ. Adding b changes nothing about the spread.",
       "V(aX + b) = a²V(X) dan σ(aX+b) = |a|σ. Menambah b tidak mengubah sebaran sama sekali."),
      ("Moving a whole class one row back does not change how far apart the students sit.",
       "Memindahkan seluruh kelas satu baris ke belakang tidak mengubah jarak antar mahasiswa."),
      ("V(X) = 1. Profit 800X − 900: variance 800²·1 = 640,000 and σ = 800. For −X and 3 − X: variance still 1.",
       "V(X) = 1. Laba 800X − 900: varians 800²·1 = 640.000 dan σ = 800. Untuk −X dan 3 − X: varians tetap 1."),
      ("Every deviation from the mean is multiplied by a, and the variance squares deviations, so it gets a². A variance is "
       "never negative: if you get one, you forgot to square a or you kept b. Chebyshev: P(|X − μ| ≥ kσ) ≤ 1/k² for "
       "every distribution.",
       "Setiap simpangan dari rata-rata dikali a, dan varians mengkuadratkan simpangan, jadi dapat a². Varians tidak "
       "pernah negatif: kalau dapat negatif, a lupa dikuadratkan atau b masih ikut. Chebyshev: P(|X − μ| ≥ kσ) ≤ 1/k² "
       "untuk semua distribusi."),
      (("V(X) = 1. V(−2X + 5)?", "4."), ("V(X) = 1. V(−2X + 5)?", "4.")),
      formula=["V(aX+b) = a^2 V(X)"]),
    D("WHAT", ("When Is a Count Binomial?", "Kapan Hitungan Itu Binomial?"),
      ("Four conditions: n fixed in advance, each trial success or failure, trials independent, and the same p every time.",
       "Empat syarat: n tetap sejak awal, setiap percobaan sukses atau gagal, percobaan saling bebas, dan p sama setiap kali."),
      ("Flipping the same coin a set number of times and counting heads.",
       "Melempar koin yang sama sebanyak yang sudah ditentukan dan menghitung angka."),
      ("Cars passing an emissions test, next 10: yes, n = 10. Employed people among 6 drawn from 50 without replacement: "
       "no, 6/50 = 12% > 5%. Children up to the first boy: no, n is not fixed.",
       "Mobil lulus uji emisi, 10 berikutnya: ya, n = 10. Orang bekerja di antara 6 yang diambil dari 50 tanpa "
       "pengembalian: tidak, 6/50 = 12% > 5%. Anak sampai anak laki-laki pertama: tidak, n tidak tetap."),
      ("Without replacement, each draw changes what is left, so p changes. If the sample is at most 5% of the population "
       "the change is tiny, and the binomial is still a good approximation.",
       "Tanpa pengembalian, setiap pengambilan mengubah sisa populasi, jadi p berubah. Kalau sampel paling banyak 5% "
       "populasi, perubahannya kecil, dan binomial tetap pendekatan yang baik."),
      (("Can sampling without replacement be treated as binomial?", "Only if the sample is at most 5% of the population."),
       ("Bolehkah pengambilan tanpa pengembalian dianggap binomial?", "Hanya jika sampel paling banyak 5% populasi."))),
    D("HOW", ("The Binomial Formula", "Rumus Binomial"),
      ("b(x; n, p) = C(n, x)·pˣ(1 − p)ⁿ⁻ˣ, with E(X) = np and V(X) = np(1 − p).",
       "b(x; n, p) = C(n, x)·pˣ(1 − p)ⁿ⁻ˣ, dengan E(X) = np dan V(X) = np(1 − p)."),
      ("Count the ways to arrange the successes, times the chance of one arrangement.",
       "Hitung banyak cara menyusun sukses, dikali peluang satu susunan."),
      ("Six tasters guess between two colas, X ~ Bin(6, 0.5): P(X = 3) = C(6, 3)(0.5)⁶ = 20/64 = 0.313. 100 customers "
       "paying by debit card with p = 0.2: mean 20, variance 16, σ = 4.",
       "Enam pencicip menebak di antara dua cola, X ~ Bin(6, 0,5): P(X = 3) = C(6, 3)(0,5)⁶ = 20/64 = 0,313. 100 "
       "pelanggan membayar dengan kartu debit dengan p = 0,2: rata-rata 20, varians 16, σ = 4."),
      ("C(n, x) counts the success/failure sequences with x successes, and each one has probability pˣ(1 − p)ⁿ⁻ˣ because "
       "the trials are independent. X is a sum of n Bernoulli variables, so its mean is np.",
       "C(n, x) menghitung barisan sukses/gagal dengan x sukses, dan masing-masing berpeluang pˣ(1 − p)ⁿ⁻ˣ karena "
       "percobaannya saling bebas. X adalah jumlah n variabel Bernoulli, jadi rata-ratanya np."),
      (("X ~ Bin(100, 0.2). σ?", "4."), ("X ~ Bin(100, 0,2). σ?", "4.")),
      formula=["b(x;n,p)=\\binom{n}{x}p^x(1-p)^{n-x}", "E(X)=np,\\quad V(X)=np(1-p)"],
      images=[("s06-bin-6.svg", ("Bin(6, 0.5): P(X = 3) = 20/64", "Bin(6, 0,5): P(X = 3) = 20/64"))]),
    D("HOW", ("Using the Binomial Table", "Memakai Tabel Binomial"),
      ("The table gives B(x) = P(X ≤ x). Turn the words into an interval, then P(a ≤ X ≤ b) = B(b) − B(a − 1).",
       "Tabel memberi B(x) = P(X ≤ x). Ubah kata-kata jadi interval, lalu P(a ≤ X ≤ b) = B(b) − B(a − 1)."),
      ("Counting the steps from 3 to 7 on a staircase: everything up to 7, minus everything up to 2.",
       "Menghitung anak tangga 3 sampai 7: semua sampai 7, dikurangi semua sampai 2."),
      ("Rackets: 60% want oversize, 10 customers, 7 of each size in stock. Oversize X ≤ 7 and midsize 10 − X ≤ 7, so "
       "X ≥ 3. P(3 ≤ X ≤ 7) = B(7) − B(2) = .833 − .012 = .821.",
       "Raket: 60% ingin ukuran besar, 10 pelanggan, stok 7 untuk tiap ukuran. Besar X ≤ 7 dan sedang 10 − X ≤ 7, jadi "
       "X ≥ 3. P(3 ≤ X ≤ 7) = B(7) − B(2) = .833 − .012 = .821."),
      ("X takes whole numbers, so 'at least 3' leaves out 0, 1, 2: subtract B(2), not B(3). Using only X ≤ 7 would "
       "forget the midsize customers.",
       "X bernilai bilangan bulat, jadi 'paling sedikit 3' membuang 0, 1, 2: kurangi B(2), bukan B(3). Memakai X ≤ 7 "
       "saja berarti melupakan pelanggan ukuran sedang."),
      (("Write P(X ≥ 3) with the table.", "1 − B(2)."), ("Tulis P(X ≥ 3) dengan tabel.", "1 − B(2).")),
      formula=["P(a \\le X \\le b) = B(b) - B(a-1)"]),
    D("HOW", ("Define the Success First", "Tentukan Sukses Dulu"),
      ("Write 'success' in one sentence before you write n and p. A success may need several steps, so p is a product.",
       "Tulis 'sukses' dalam satu kalimat sebelum menulis n dan p. Sukses bisa butuh beberapa langkah, jadi p berupa hasil kali."),
      ("Before counting the goals, agree on what counts as a goal.", "Sebelum menghitung gol, sepakati dulu apa yang dihitung sebagai gol."),
      ("Warranty: 20% of phones are sent in and 40% of those replaced, so p = 0.2·0.4 = 0.08; 10 phones give E(X) = 0.8. "
       "Toll: 25 vehicles, 60% cars paying 1.00, others 2.50: revenue 62.5 − 1.5X, E = 62.5 − 1.5(15) = 40. Peas: "
       "p = .25, P(X ≥ 1) = 1 − .75¹⁰ = .944.",
       "Garansi: 20% ponsel dikirim balik dan 40% di antaranya diganti, jadi p = 0,2·0,4 = 0,08; 10 ponsel memberi "
       "E(X) = 0,8. Tol: 25 kendaraan, 60% mobil bayar 1,00, lainnya 2,50: pendapatan 62,5 − 1,5X, E = 62,5 − 1,5(15) = "
       "40. Kacang: p = 0,25, P(X ≥ 1) = 1 − 0,75¹⁰ = 0,944."),
      ("A clear success makes n and p obvious, and a linear function of X then takes its mean straight from np.",
       "Sukses yang jelas membuat n dan p langsung terlihat, dan fungsi linear dari X lalu mengambil rata-ratanya langsung dari np."),
      (("20% sent in, 40% of those replaced. p for 'replaced'?", "0.08."),
       ("20% dikirim balik, 40% di antaranya diganti. p untuk 'diganti'?", "0,08."))),
    D("HOW", ("Deciding with Probabilities", "Memutuskan dengan Peluang"),
      ("'At least half' is not one fixed chance: it depends on n and p, and the better choice can flip when p changes.",
       "'Paling sedikit setengah' bukan satu peluang tetap: tergantung n dan p, dan pilihan terbaik bisa berbalik saat p berubah."),
      ("With an unreliable bus, needing one bus is safer; with a reliable one, more spare buses help.",
       "Dengan bus yang tidak bisa diandalkan, butuh satu bus lebih aman; dengan bus yang andal, bus cadangan lebih membantu."),
      ("Topic A needs ≥ 1 of 2 books, topic B ≥ 2 of 4, each arrives with p. At p = 0.5: A 1 − .5² = .750, B 11/16 = .688, "
       "so A. At p = 0.9: A .9900, B .9963, so B. The curves cross at p = 2/3.",
       "Topik A butuh ≥ 1 dari 2 buku, topik B ≥ 2 dari 4, masing-masing datang dengan p. Pada p = 0,5: A 1 − 0,5² = "
       ".750, B 11/16 = .688, jadi A. Pada p = 0,9: A .9900, B .9963, jadi B. Kurvanya berpotongan di p = 2/3."),
      ("A larger n gives more spare chances, but also needs more successes. Which effect wins depends on p.",
       "n yang lebih besar memberi lebih banyak kesempatan cadangan, tapi juga butuh lebih banyak sukses. Efek mana yang "
       "menang tergantung p."),
      (("p = 0.5: safer topic, A (1 of 2) or B (2 of 4)?", "A."), ("p = 0,5: topik lebih aman, A (1 dari 2) atau B (2 dari 4)?", "A."))),
    S("REMEMBER", ("S06 Cheat Sheet", "Ringkasan S06"),
      ("E(X) = Σ x p(x); E[h(X)] = Σ h(x) p(x).\nE(aX + b) = aμ + b; V(aX + b) = a²σ².\nV(X) = E(X²) − μ².\n"
       "Binomial: fixed n, two results, independent, same p.\nb(x) = C(n,x) pˣ(1−p)ⁿ⁻ˣ, mean np, variance np(1−p).\n"
       "P(a ≤ X ≤ b) = B(b) − B(a − 1).",
       "E(X) = Σ x p(x); E[h(X)] = Σ h(x) p(x).\nE(aX + b) = aμ + b; V(aX + b) = a²σ².\nV(X) = E(X²) − μ².\n"
       "Binomial: n tetap, dua hasil, saling bebas, p sama.\nb(x) = C(n,x) pˣ(1−p)ⁿ⁻ˣ, rata-rata np, varians np(1−p).\n"
       "P(a ≤ X ≤ b) = B(b) − B(a − 1)."),
      (("Mean and variance of Bin(n, p)?", "np and np(1 − p)."), ("Rata-rata dan varians Bin(n, p)?", "np dan np(1 − p)."))),
]

QUIZ = [
    Q(P + "3–4", ("Violations Y average 0.60 (P = .60, .25, .10, .05 for y = 0, 1, 2, 3). The surcharge is 100Y² dollars. "
                  "Expected surcharge?",
                  "Rata-rata pelanggaran Y = 0,60 (P = .60, .25, .10, .05 untuk y = 0, 1, 2, 3). Biaya tambahan 100Y² dolar. "
                  "Nilai harapan biaya tambahan?"),
      [("36 dollars, from 100 · 0.60²", "36 dolar, dari 100 · 0,60²"), ("60 dollars", "60 dolar"), ("110 dollars", "110 dolar")], 2,
      ("0(.60) + 100(.25) + 400(.10) + 900(.05) = 110. Average the outputs; never plug in the average.",
       "0(.60) + 100(.25) + 400(.10) + 900(.05) = 110. Rata-ratakan hasilnya; jangan memasukkan rata-rata.")),
    F(P + "2", ("Courses per student: P = .01, .03, .13, .25, .39, .17, .02 for x = 1..7. E(X)?",
                "Mata kuliah per mahasiswa: P = .01, .03, .13, .25, .39, .17, .02 untuk x = 1..7. E(X)?"),
      ["4.57", "4,57"], ("Σ x p(x) = .01 + .06 + .39 + 1.00 + 1.95 + 1.02 + .14 = 4.57.",
                         "Σ x p(x) = .01 + .06 + .39 + 1,00 + 1,95 + 1,02 + .14 = 4,57.")),
    F(P + "5", ("x = 0, 1, 2, 3 with p = .1, .2, .3, .4. V(X)?", "x = 0, 1, 2, 3 dengan p = .1, .2, .3, .4. V(X)?"),
      ["1"], ("μ = 2 and E(X²) = 5, so V = 5 − 4 = 1.", "μ = 2 dan E(X²) = 5, jadi V = 5 − 4 = 1.")),
    Q(P + "6", ("V(X) = 1. Variance of the profit 800X − 900?", "V(X) = 1. Varians laba 800X − 900?"),
      ["800", "640,000", "−100", "640,000 − 900"], 1,
      ("V(aX + b) = a²V(X) = 800² = 640,000. The −900 shifts but does not spread.",
       "V(aX + b) = a²V(X) = 800² = 640.000. −900 menggeser tetapi tidak menyebarkan.")),
    Q(P + "7", ("6 people are drawn without replacement from 50, and X counts the employed ones. Binomial?",
                "6 orang diambil tanpa pengembalian dari 50, dan X menghitung yang bekerja. Binomial?"),
      [("Yes, n = 6 is fixed", "Ya, n = 6 tetap"), ("No: 6/50 = 12% is more than 5%, so p changes too much",
                                                    "Tidak: 6/50 = 12% lebih dari 5%, jadi p terlalu berubah"),
       ("No, because there are more than two results", "Tidak, karena ada lebih dari dua hasil")], 1,
      ("Draws without replacement affect each other. The binomial is only acceptable when the sample is at most 5%.",
       "Pengambilan tanpa pengembalian saling memengaruhi. Binomial hanya bisa dipakai jika sampel paling banyak 5%.")),
    F(P + "8", ("X ~ Bin(6, 0.5). P(X = 3)? (3 decimals)", "X ~ Bin(6, 0,5). P(X = 3)? (3 desimal)"),
      ["0.313", ".313", "0,313", ",313", "20/64", "5/16"], ("C(6, 3)(0.5)⁶ = 20/64 = 0.3125.", "C(6, 3)(0,5)⁶ = 20/64 = 0,3125.")),
    Q(P + "9", ("10 customers, 60% want oversize; 7 rackets of each size in stock. Which expression is P(everyone gets their choice)?",
                "10 pelanggan, 60% ingin ukuran besar; stok 7 raket untuk tiap ukuran. Ekspresi mana P(semua dapat pilihannya)?"),
      ["B(7)", "B(7) − B(3)", "B(7) − B(2)", "1 − B(7)"], 2,
      ("Oversize X ≤ 7 and midsize 10 − X ≤ 7 give 3 ≤ X ≤ 7 = B(7) − B(2) = .821. B(7) alone forgets the midsize buyers.",
       "Besar X ≤ 7 dan sedang 10 − X ≤ 7 memberi 3 ≤ X ≤ 7 = B(7) − B(2) = .821. B(7) saja melupakan pembeli ukuran sedang.")),
    F(P + "10", ("20% of phones are sent in under warranty and 40% of those are replaced. A company buys 10. Expected number replaced?",
                 "20% ponsel dikirim balik dengan garansi dan 40% di antaranya diganti. Sebuah perusahaan membeli 10. Nilai harapan yang diganti?"),
      ["0.8", "0,8", ".8"], ("p = 0.2 · 0.4 = 0.08 and E(X) = np = 10(0.08) = 0.8.", "p = 0,2 · 0,4 = 0,08 dan E(X) = np = 10(0,08) = 0,8.")),
    Q(P + "11–12", ("Topic A needs at least 1 of its 2 books; topic B at least 2 of its 4. Each book arrives with probability 1/2. Safer topic?",
                    "Topik A butuh paling sedikit 1 dari 2 bukunya; topik B paling sedikit 2 dari 4. Tiap buku datang dengan peluang 1/2. Topik lebih aman?"),
      [("Topic A", "Topik A"), ("Topic B", "Topik B"), ("Equally safe, both need half", "Sama aman, keduanya butuh setengah")], 0,
      ("A: 1 − (1/2)² = .750. B: 1 − 1/16 − 4/16 = 11/16 = .688. The order flips above p = 2/3.",
       "A: 1 − (1/2)² = .750. B: 1 − 1/16 − 4/16 = 11/16 = .688. Urutannya berbalik di atas p = 2/3.")),
    F("S06 [ADDED]", ("X ~ Bin(20, 0.3). V(X)?", "X ~ Bin(20, 0,3). V(X)?"), ["4.2", "4,2"],
      ("np(1 − p) = 20(0.3)(0.7) = 4.2.", "np(1 − p) = 20(0,3)(0,7) = 4,2.")),
]
