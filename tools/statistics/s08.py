"""S08: continuous random variables."""
from statlib import S, D, Q, F, curves_svg

CHAPTER = ("S08. Continuous Random Variables and Density Functions", "S08. Variabel Acak Kontinu dan Fungsi Densitas")
QUIZ_CHAPTER = CHAPTER
P = "S08 summary p. "


def figures():
    f = lambda x: 3 * x * x / 8  # noqa: E731
    curves_svg("s08-kx2", 0, 2, [(f, "c1", None)], shade=(1, 1.5, f), ticks=[(0, "0"), (1, "1"), (1.5, "1.5"), (2, "2")],
               label="f(x) = 3x²/8, shaded area = 19/64")


SLIDES = [
    D("WHAT", ("Probability Is Area", "Peluang adalah Luas"),
      ("For a continuous X, P(a ≤ X ≤ b) = ∫ₐᵇ f(x) dx. A density needs f(x) ≥ 0 and total area 1.",
       "Untuk X kontinu, P(a ≤ X ≤ b) = ∫ₐᵇ f(x) dx. Densitas butuh f(x) ≥ 0 dan luas total 1."),
      ("A histogram with finer and finer bars: the total area stays 1 while the top becomes a smooth curve.",
       "Histogram dengan batang yang makin tipis: luas totalnya tetap 1, sementara puncaknya jadi kurva mulus."),
      ("Uniform on [0, 0.5] has height f(x) = 2. That is fine: a height is not a probability, only areas are.",
       "Uniform di [0; 0,5] punya tinggi f(x) = 2. Itu tidak masalah: tinggi bukan peluang, hanya luas yang peluang."),
      ("Between any two values there are infinitely many others, so we cannot list values and add probabilities. "
       "Instead we spread probability over the line, and an area collects it.",
       "Di antara dua nilai ada tak hingga nilai lain, jadi kita tidak bisa mendaftar nilai dan menjumlahkan peluang. "
       "Peluang disebar di sepanjang garis, dan luas mengumpulkannya."),
      (("Can a density f(x) be larger than 1?", "Yes, a height is not a probability."),
       ("Bisakah densitas f(x) lebih dari 1?", "Bisa, tinggi bukan peluang.")),
      formula=["P(a\\le X\\le b)=\\int_a^b f(x)\\,dx", "f(x)\\ge 0,\\quad \\int_{-\\infty}^{\\infty} f(x)\\,dx=1"]),
    D("HOW", ("Finding the Constant k", "Mencari Konstanta k"),
      ("An unknown constant is fixed by 'total area = 1'.", "Konstanta yang belum diketahui ditentukan oleh 'luas total = 1'."),
      ("Resizing a photo until it exactly fills the frame.", "Mengubah ukuran foto sampai pas memenuhi bingkai."),
      ("Lecture end, f(x) = kx² on [0, 2]: ∫ kx² dx = 8k/3 = 1, so k = 3/8. Then P(1 ≤ X ≤ 1.5) = (1.5³ − 1)/8 = "
       "2.375/8 = 19/64 = .297. Headway f(x) = k/x⁴ for x > 1: k/3 = 1, so k = 3.",
       "Akhir kuliah, f(x) = kx² di [0, 2]: ∫ kx² dx = 8k/3 = 1, jadi k = 3/8. Lalu P(1 ≤ X ≤ 1,5) = (1,5³ − 1)/8 = "
       "2,375/8 = 19/64 = .297. Jarak antar kendaraan f(x) = k/x⁴ untuk x > 1: k/3 = 1, jadi k = 3."),
      ("Every legal density has total area 1, so that single equation pins down one unknown. Integrate only where f is "
       "positive, and keep one unit: 90 seconds must become 1.5 minutes.",
       "Setiap densitas sah punya luas total 1, jadi satu persamaan itu menentukan satu konstanta. Integralkan hanya di "
       "tempat f positif, dan pakai satu satuan: 90 detik harus jadi 1,5 menit."),
      (("f(x) = kx² on [0, 2]. k?", "3/8."), ("f(x) = kx² di [0, 2]. k?", "3/8.")),
      images=[("s08-kx2.svg", ("P(1 ≤ X ≤ 1.5) = 19/64 = .297", "P(1 ≤ X ≤ 1,5) = 19/64 = .297"))]),
    D("REMEMBER", ("A Single Point Has Probability Zero", "Satu Titik Berpeluang Nol"),
      ("P(X = c) = 0 for a continuous X, so < and ≤ are interchangeable: P(a ≤ X ≤ b) = F(b) − F(a).",
       "P(X = c) = 0 untuk X kontinu, jadi < dan ≤ bisa saling ganti: P(a ≤ X ≤ b) = F(b) − F(a)."),
      ("A line drawn with a perfect pen has no width, so it covers no area of the page.",
       "Garis yang digambar dengan pena sempurna tidak punya lebar, jadi tidak menutupi luas halaman."),
      ("Current f(x) = .075x + .2 on [3, 5]: P(X ≤ 4) = [.0375x² + .2x] from 3 to 4 = 1.4 − .9375 = .4625, and P(X < 4) "
       "is exactly the same.",
       "Arus f(x) = .075x + .2 di [3, 5]: P(X ≤ 4) = [.0375x² + .2x] dari 3 ke 4 = 1,4 − .9375 = .4625, dan P(X < 4) "
       "persis sama."),
      ("An area over an interval of width 0 is 0. The 'a − 1' habit belongs to whole-number variables only. Some "
       "variables are mixed: a haircut wait can be exactly 0 with positive probability.",
       "Luas di atas interval selebar 0 adalah 0. Kebiasaan 'a − 1' hanya untuk variabel bilangan bulat. Ada variabel "
       "campuran: waktu tunggu potong rambut bisa tepat 0 dengan peluang positif."),
      (("X continuous, P(X ≤ 4) = .4625. P(X < 4)?", ".4625."), ("X kontinu, P(X ≤ 4) = .4625. P(X < 4)?", ".4625."))),
    D("HOW", ("The CDF of a Continuous Variable", "CDF Variabel Kontinu"),
      ("F(x) = P(X ≤ x) = ∫ f(y) dy up to x, and F′(x) = f(x): integrate f to get F, differentiate F to get f.",
       "F(x) = P(X ≤ x) = ∫ f(y) dy sampai x, dan F′(x) = f(x): integralkan f untuk F, turunkan F untuk f."),
      ("F is the odometer, f is the speedometer: the odometer adds up the speed, and the speed is how fast the odometer turns.",
       "F adalah odometer, f adalah spidometer: odometer menjumlahkan kecepatan, dan kecepatan adalah seberapa cepat odometer berputar."),
      ("Bridge load f(x) = 1/8 + 3x/8 on [0, 2]: F(x) = x/8 + 3x²/16. P(1 ≤ X ≤ 1.5) = F(1.5) − F(1) = 39/64 − 20/64 = "
       "19/64, and P(X > 1) = 1 − 20/64 = 44/64 = 11/16.",
       "Beban jembatan f(x) = 1/8 + 3x/8 di [0, 2]: F(x) = x/8 + 3x²/16. P(1 ≤ X ≤ 1,5) = F(1,5) − F(1) = 39/64 − 20/64 = "
       "19/64, dan P(X > 1) = 1 − 20/64 = 44/64 = 11/16."),
      ("The shaded area under f between a and b equals how much F rises over the same interval (the fundamental theorem "
       "of calculus).",
       "Luas di bawah f antara a dan b sama dengan kenaikan F di interval yang sama (teorema dasar kalkulus)."),
      (("How do you get f from F?", "Differentiate: f(x) = F′(x)."), ("Bagaimana mendapat f dari F?", "Turunkan: f(x) = F′(x).")),
      formula=["F(x)=\\int_{-\\infty}^{x} f(y)\\,dy,\\quad F'(x)=f(x)"]),
    D("HOW", ("Median and Percentiles", "Median dan Persentil"),
      ("The p-th percentile η(p) solves F(η(p)) = p; the median solves F(μ̃) = 0.5.",
       "Persentil ke-p η(p) memenuhi F(η(p)) = p; median memenuhi F(μ̃) = 0,5."),
      ("The median is where you cut the area under the curve into two equal halves.",
       "Median adalah tempat memotong luas di bawah kurva jadi dua bagian sama besar."),
      ("Library loan F(x) = x²/4 on [0, 2]: μ̃²/4 = .5, so μ̃ = √2 ≈ 1.41 hours, not the middle value 1. Uniform on "
       "[A, B]: η(p) = A + (B − A)p.",
       "Pinjaman perpustakaan F(x) = x²/4 di [0, 2]: μ̃²/4 = .5, jadi μ̃ = √2 ≈ 1,41 jam, bukan nilai tengah 1. Uniform "
       "di [A, B]: η(p) = A + (B − A)p."),
      ("More area sits on the right of this density, so the cut point moves right. For a symmetric density the median is "
       "the centre of symmetry. A percentile is a value of x, with units; p is an area, without units.",
       "Densitas ini punya lebih banyak luas di kanan, jadi titik potongnya bergeser ke kanan. Untuk densitas simetris, "
       "median adalah pusat simetri. Persentil adalah nilai x, bersatuan; p adalah luas, tanpa satuan."),
      (("F(x) = x²/4 on [0, 2]. Median?", "√2 ≈ 1.41."), ("F(x) = x²/4 di [0, 2]. Median?", "√2 ≈ 1,41."))),
    D("HOW", ("Expected Value by Integration", "Nilai Harapan dengan Integral"),
      ("Replace the sum by an integral: E[h(X)] = ∫ h(x) f(x) dx and V(X) = E(X²) − μ². Every rule from S06 stays.",
       "Ganti jumlah dengan integral: E[h(X)] = ∫ h(x) f(x) dx dan V(X) = E(X²) − μ². Semua aturan dari S06 tetap berlaku."),
      ("Same recipe, finer ingredients: instead of weighting a few values, weight every point by its density.",
       "Resep yang sama, bahan yang lebih halus: alih-alih membobot beberapa nilai, bobot setiap titik dengan densitasnya."),
      ("Break a 1 m stick at a uniform point; longer piece h(x) = max(x, 1 − x): ∫₀^½ (1 − x) dx + ∫_½¹ x dx = 3/8 + 3/8 "
       "= 3/4 m. Gravel f(x) = (3/2)(1 − x²) on [0, 1]: E(X) = 3/8, E(X²) = 1/5, V = 1/5 − 9/64 = 19/320, σ ≈ .244 ton.",
       "Patahkan tongkat 1 m di titik uniform; potongan lebih panjang h(x) = max(x, 1 − x): ∫₀^½ (1 − x) dx + ∫_½¹ x dx "
       "= 3/8 + 3/8 = 3/4 m. Kerikil f(x) = (3/2)(1 − x²) di [0, 1]: E(X) = 3/8, E(X²) = 1/5, V = 1/5 − 9/64 = 19/320, "
       "σ ≈ .244 ton."),
      ("h(E(X)) = max(½, ½) = ½ m is wrong for the same reason as in S06: average the outputs, never plug in the average.",
       "h(E(X)) = max(½, ½) = ½ m salah karena alasan yang sama dengan S06: rata-ratakan hasilnya, jangan memasukkan rata-rata."),
      (("Average length of the longer piece of a 1 m stick broken at random?", "3/4 m."),
       ("Rata-rata panjang potongan lebih panjang dari tongkat 1 m yang dipatahkan acak?", "3/4 m.")),
      formula=["E[h(X)]=\\int h(x)\\,f(x)\\,dx"]),
    D("REMEMBER", ("Changing Units", "Mengubah Satuan"),
      ("E(aX + b) = aμ + b, but σ(aX+b) = |a|σ: the mean shifts and scales, the standard deviation only scales.",
       "E(aX + b) = aμ + b, tetapi σ(aX+b) = |a|σ: rata-rata bergeser dan berskala, simpangan baku hanya berskala."),
      ("Repainting a ruler in Fahrenheit: the marks move, but the gaps between two objects only stretch.",
       "Mengecat ulang penggaris dalam Fahrenheit: tandanya bergeser, tapi jarak antar dua benda hanya meregang."),
      ("Melting point μ = 120 °C, σ = 2 °C, °F = 1.8·°C + 32: mean 1.8(120) + 32 = 248 °F, σ = 1.8(2) = 3.6 °F, not 35.6.",
       "Titik leleh μ = 120 °C, σ = 2 °C, °F = 1,8·°C + 32: rata-rata 1,8(120) + 32 = 248 °F, σ = 1,8(2) = 3,6 °F, bukan 35,6."),
      ("Adding 32 moves every value equally, so the distances between values, and the spread, do not change.",
       "Menambah 32 menggeser semua nilai sama besar, jadi jarak antar nilai, dan sebarannya, tidak berubah."),
      (("σ = 2 °C. σ in °F?", "3.6 °F."), ("σ = 2 °C. σ dalam °F?", "3,6 °F."))),
    D("WHAT", ("The Uniform Distribution", "Distribusi Uniform"),
      ("Uniform on [A, B]: f = 1/(B − A), probability = ratio of widths, mean (A + B)/2, variance (B − A)²/12.",
       "Uniform di [A, B]: f = 1/(B − A), peluang = rasio lebar, rata-rata (A + B)/2, varians (B − A)²/12."),
      ("A spinner with no favourite spot: every equal-width slice is equally likely.",
       "Pemutar tanpa posisi favorit: setiap irisan selebar sama sama mungkinnya."),
      ("Disk search uniform on [0, 25] ms: P(10 ≤ X ≤ 20) = 10/25 = .4; 90th percentile 22.5 ms; mean 12.5 ms; "
       "σ = 25/√12 = 7.22 ms.",
       "Pencarian disk uniform di [0, 25] ms: P(10 ≤ X ≤ 20) = 10/25 = .4; persentil ke-90 22,5 ms; rata-rata 12,5 ms; "
       "σ = 25/√12 = 7,22 ms."),
      ("A flat density makes each area a rectangle, width × height, and the height is 1/(B − A). Within one σ of the "
       "mean lies 2/√12 = 57.7% for every uniform; within two σ, 100%.",
       "Densitas datar membuat setiap luas berupa persegi panjang, lebar × tinggi, dan tingginya 1/(B − A). Dalam satu σ "
       "dari rata-rata ada 2/√12 = 57,7% untuk setiap uniform; dalam dua σ, 100%."),
      (("Uniform on [0, 25]. 90th percentile?", "22.5."), ("Uniform di [0, 25]. Persentil ke-90?", "22,5.")),
      formula=["f(x)=\\frac{1}{B-A},\\quad E(X)=\\frac{A+B}{2},\\quad V(X)=\\frac{(B-A)^2}{12}"]),
    S("REMEMBER", ("S08 Cheat Sheet", "Ringkasan S08"),
      ("Probability = area; f is a height, can be > 1.\nTotal area 1 fixes a constant.\nP(X = c) = 0, so < = ≤.\n"
       "F = ∫ f, f = F′; P(a ≤ X ≤ b) = F(b) − F(a).\nPercentile: F(η) = p.\nE[h(X)] = ∫ h f; V = E(X²) − μ².\n"
       "Uniform: mean (A+B)/2, variance (B−A)²/12.",
       "Peluang = luas; f adalah tinggi, bisa > 1.\nLuas total 1 menentukan konstanta.\nP(X = c) = 0, jadi < = ≤.\n"
       "F = ∫ f, f = F′; P(a ≤ X ≤ b) = F(b) − F(a).\nPersentil: F(η) = p.\nE[h(X)] = ∫ h f; V = E(X²) − μ².\n"
       "Uniform: rata-rata (A+B)/2, varians (B−A)²/12."),
      (("Variance of a uniform on [A, B]?", "(B − A)²/12."), ("Varians uniform di [A, B]?", "(B − A)²/12."))),
]

QUIZ = [
    F(P + "3", ("f(x) = kx² on [0, 2] is a density. k? (fraction)", "f(x) = kx² di [0, 2] adalah densitas. k? (pecahan)"),
      ["3/8", "0.375", "0,375"], ("∫₀² kx² dx = 8k/3 = 1, so k = 3/8.", "∫₀² kx² dx = 8k/3 = 1, jadi k = 3/8.")),
    Q(P + "4–5", ("X is continuous and P(X ≤ 4) = 0.4625. P(X < 4)?", "X kontinu dan P(X ≤ 4) = 0,4625. P(X < 4)?"),
      [("Smaller, because 4 is left out", "Lebih kecil, karena 4 tidak ikut"), ("Exactly the same", "Persis sama"),
       ("You need F(3) to know", "Perlu F(3) untuk tahu")], 1,
      ("A single point has no width, so P(X = 4) = 0.", "Satu titik tidak punya lebar, jadi P(X = 4) = 0.")),
    Q(P + "6", ("F(x) = x/8 + 3x²/16 on [0, 2]. P(1 ≤ X ≤ 1.5)?", "F(x) = x/8 + 3x²/16 di [0, 2]. P(1 ≤ X ≤ 1,5)?"),
      ["19/64", "39/64", "20/64", "11/16"], 0, ("F(1.5) − F(1) = 39/64 − 20/64 = 19/64.", "F(1,5) − F(1) = 39/64 − 20/64 = 19/64.")),
    F(P + "7", ("F(x) = x²/4 on [0, 2]. Median? (2 decimals)", "F(x) = x²/4 di [0, 2]. Median? (2 desimal)"),
      ["1.41", "1,41", "√2"], ("x²/4 = 0.5 gives x = √2 ≈ 1.41.", "x²/4 = 0,5 memberi x = √2 ≈ 1,41.")),
    Q(P + "8–9", ("Break a 1-metre stick at a random point. On average, how long is the longer piece?",
                  "Patahkan tongkat 1 meter di titik acak. Rata-rata, berapa panjang potongan yang lebih panjang?"),
      ["½ m", "⅔ m", "¾ m"], 2,
      ("E[max(X, 1 − X)] = 3/8 + 3/8 = 3/4. Plugging in E(X) = ½ gives ½, the trap.",
       "E[max(X, 1 − X)] = 3/8 + 3/8 = 3/4. Memasukkan E(X) = ½ memberi ½, jebakannya.")),
    Q(P + "10", ("Melting point: μ = 120 °C, σ = 2 °C. In °F (= 1.8·°C + 32), σ is…",
                 "Titik leleh: μ = 120 °C, σ = 2 °C. Dalam °F (= 1,8·°C + 32), σ adalah…"),
      ["3.6 °F", "35.6 °F", "2 °F", "6.48 °F"], 0, ("σ(aX+b) = |a|σ = 1.8(2) = 3.6. Adding 32 does not spread.",
                                                    "σ(aX+b) = |a|σ = 1,8(2) = 3,6. Menambah 32 tidak menyebarkan.")),
    F(P + "11", ("Uniform on [0, 25] ms. P(10 ≤ X ≤ 20)?", "Uniform di [0, 25] ms. P(10 ≤ X ≤ 20)?"),
      ["0.4", ".4", "0,4", "2/5"], ("Width 10 out of 25: 10/25 = 0.4.", "Lebar 10 dari 25: 10/25 = 0,4.")),
    F("S08 [ADDED]", ("Uniform on [2, 8]. V(X)?", "Uniform di [2, 8]. V(X)?"), ["3"], ("(8 − 2)²/12 = 36/12 = 3.", "(8 − 2)²/12 = 36/12 = 3.")),
    Q("S08 [ADDED]", ("f(x) = 2x on [0, 1]. E(X)?", "f(x) = 2x di [0, 1]. E(X)?"), ["1/2", "2/3", "1", "1/3"], 1,
      ("∫₀¹ x·2x dx = 2/3. More area sits on the right, so the mean is above ½.",
       "∫₀¹ x·2x dx = 2/3. Lebih banyak luas di kanan, jadi rata-rata di atas ½.")),
]
