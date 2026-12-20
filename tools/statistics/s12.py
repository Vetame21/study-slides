"""S12: covariance, correlation and linear combinations."""
from statlib import S, D, Q, F
from statlib import _save, _t

CHAPTER = ("S12. Covariance, Correlation, and Linear Combinations", "S12. Kovarians, Korelasi, dan Kombinasi Linear")
QUIZ_CHAPTER = CHAPTER
P = "S12 summary p. "


def figures():
    # four points with correlation 0 but y fully determined by x
    W, H = 260, 200
    X = lambda x: 130 + 25 * x  # noqa: E731
    Y = lambda y: 100 - 30 * y  # noqa: E731
    body = [f'<line x1="20" y1="{Y(0)}" x2="240" y2="{Y(0)}" class="ax"/>',
            f'<line x1="{X(0)}" y1="12" x2="{X(0)}" y2="188" class="ax"/>']
    for x, y in [(-4, 1), (-2, -2), (2, 2), (4, -1)]:
        body.append(f'<circle cx="{X(x)}" cy="{Y(y)}" r="5" class="dot"/>')
        body.append(_t(X(x), Y(y) + (-10 if y > 0 else 20), f"({x}, {y})", "t", 11))
    _save("s12-rho0", W, H, body)


SLIDES = [
    D("HOW", ("Expected Value of h(X, Y)", "Nilai Harapan h(X, Y)"),
      ("E[h(X, Y)] = Σ h(x, y)·p(x, y): compute h in every cell, weight by the cell, add.",
       "E[h(X, Y)] = Σ h(x, y)·p(x, y): hitung h di setiap sel, bobot dengan selnya, jumlahkan."),
      ("Grading every possible pair of exam parts and averaging the grades with their chances.",
       "Menilai setiap kemungkinan pasangan bagian ujian dan merata-ratakan nilainya dengan peluangnya."),
      ("Two quiz parts: E(X) = 5.55, E(Y) = 8.55, so E(X + Y) = 14.10. The best part: E[max(X, Y)] = 9.60, not "
       "max(5.55, 8.55) = 8.55.",
       "Dua bagian kuis: E(X) = 5,55, E(Y) = 8,55, jadi E(X + Y) = 14,10. Bagian terbaik: E[max(X, Y)] = 9,60, bukan "
       "max(5,55; 8,55) = 8,55."),
      ("Only linear functions may be applied to the means. max picks the better part in each cell, which is often not "
       "the part with the better mean.",
       "Hanya fungsi linear yang boleh diterapkan ke rata-rata. max memilih bagian yang lebih baik di setiap sel, yang "
       "sering bukan bagian dengan rata-rata lebih baik."),
      (("E(X) = 5.55, E(Y) = 8.55. E(X + Y)?", "14.10."), ("E(X) = 5,55, E(Y) = 8,55. E(X + Y)?", "14,10.")),
      formula=["E[h(X,Y)]=\\sum_x\\sum_y h(x,y)\\,p(x,y)"]),
    D("WHAT", ("Covariance", "Kovarians"),
      ("Cov(X, Y) = E[(X − μX)(Y − μY)] = E(XY) − μXμY: positive when both tend to be large together, negative when one "
       "goes up as the other goes down.",
       "Cov(X, Y) = E[(X − μX)(Y − μY)] = E(XY) − μXμY: positif jika keduanya cenderung besar bersama, negatif jika yang "
       "satu naik saat yang lain turun."),
      ("Ice cream sales and temperature rise together; coat sales and temperature move in opposite directions.",
       "Penjualan es krim dan suhu naik bersama; penjualan jaket dan suhu bergerak berlawanan."),
      ("Deductibles: E(XY) = 682,500, μX = 485, μY = 1125, Cov = 682,500 − 545,625 = 136,875 (positive). Quiz parts: "
       "44.25 − (5.55)(8.55) = −3.20 (negative).",
       "Potongan: E(XY) = 682.500, μX = 485, μY = 1125, Cov = 682.500 − 545.625 = 136.875 (positif). Bagian kuis: "
       "44,25 − (5,55)(8,55) = −3,20 (negatif)."),
      ("When both are above their means (or both below), the product of deviations is positive. Cov(X, X) = V(X). But "
       "Cov(aX + b, cY + d) = ac·Cov(X, Y): in cents instead of dollars it is 10,000 times larger, so its size says "
       "nothing about strength.",
       "Jika keduanya di atas rata-ratanya (atau keduanya di bawah), hasil kali simpangannya positif. Cov(X, X) = V(X). "
       "Tetapi Cov(aX + b, cY + d) = ac·Cov(X, Y): dalam sen bukan dolar nilainya 10.000 kali lebih besar, jadi "
       "besarnya tidak mengatakan apa pun tentang kekuatan."),
      (("Cov(X, X)?", "V(X)."), ("Cov(X, X)?", "V(X).")),
      formula=["\\mathrm{Cov}(X,Y)=E(XY)-\\mu_X\\mu_Y"]),
    D("WHAT", ("Correlation", "Korelasi"),
      ("ρ = Cov(X, Y)/(σXσY) is unit-free and lies between −1 and 1. |ρ| ≤ .5 weak, .5–.8 moderate, ≥ .8 strong.",
       "ρ = Cov(X, Y)/(σXσY) tanpa satuan dan berada di antara −1 dan 1. |ρ| ≤ .5 lemah, .5–.8 sedang, ≥ .8 kuat."),
      ("Covariance in a standard currency: divide out the units and only the strength of the link is left.",
       "Kovarians dalam mata uang standar: bagi satuannya, dan yang tersisa hanya kekuatan hubungannya."),
      ("Deductibles: ρ = 136,875/((343.9)(1312.2)) = .303: a huge covariance, yet a weak link. Quiz: ρ = −3.2025/((3.528)"
       "(4.376)) = −.207: weak and negative.",
       "Potongan: ρ = 136.875/((343,9)(1312,2)) = .303: kovarians besar, tapi hubungan lemah. Kuis: ρ = −3,2025/((3,528)"
       "(4,376)) = −.207: lemah dan negatif."),
      ("Dividing by both σ cancels the units, so changing units leaves ρ alone; a negative factor flips its sign. The sign "
       "gives the direction and |ρ| the strength, so −0.9 is stronger than 0.5.",
       "Membagi dengan kedua σ menghapus satuan, jadi mengganti satuan tidak mengubah ρ; faktor negatif membalik tandanya. "
       "Tanda memberi arah dan |ρ| kekuatan, jadi −0,9 lebih kuat dari 0,5."),
      (("Which is stronger, ρ = −0.9 or ρ = 0.5?", "−0.9."), ("Mana yang lebih kuat, ρ = −0,9 atau ρ = 0,5?", "−0,9.")),
      formula=["\\rho=\\frac{\\mathrm{Cov}(X,Y)}{\\sigma_X\\sigma_Y}"]),
    D("REMEMBER", ("ρ = 0 Does Not Mean Independent", "ρ = 0 Tidak Berarti Bebas"),
      ("ρ measures straight-line links only. Independent ⇒ ρ = 0, but not the reverse.",
       "ρ hanya mengukur hubungan garis lurus. Bebas ⇒ ρ = 0, tetapi tidak sebaliknya."),
      ("A ruler measures straight distances; it cannot see how curved a road is.",
       "Penggaris mengukur jarak lurus; ia tidak bisa melihat seberapa berkelok sebuah jalan."),
      ("Points (−4, 1), (−2, −2), (2, 2), (4, −1), each ¼: E(XY) = ¼(−4 − 4 + 4 + 4) = 0 = μXμY, so ρ = 0, yet each x "
       "tells you y exactly.",
       "Titik (−4, 1), (−2, −2), (2, 2), (4, −1), masing-masing ¼: E(XY) = ¼(−4 − 4 + 4 + 4) = 0 = μXμY, jadi ρ = 0, "
       "padahal setiap x memberi tahu y dengan pasti."),
      ("If X and Y are independent then E(XY) = E(X)E(Y), so the covariance vanishes; but a curved or symmetric pattern "
       "can also cancel out. ρ = ±1 exactly when Y = aX + b. And correlation is not causation: vocabulary and cavities "
       "both grow with age.",
       "Jika X dan Y bebas maka E(XY) = E(X)E(Y), jadi kovariansnya hilang; tetapi pola melengkung atau simetris juga bisa "
       "saling menghapus. ρ = ±1 tepat jika Y = aX + b. Dan korelasi bukan sebab-akibat: kosakata dan gigi berlubang "
       "sama-sama bertambah dengan usia."),
      (("ρ = 0. Are X and Y independent?", "Not necessarily."), ("ρ = 0. Apakah X dan Y bebas?", "Belum tentu.")),
      images=[("s12-rho0.svg", ("ρ = 0, yet y is fixed by x", "ρ = 0, tetapi y ditentukan oleh x"))]),
    D("HOW", ("Linear Combinations of Independent Variables", "Kombinasi Linear Variabel Bebas"),
      ("E(Σ aᵢXᵢ) = Σ aᵢμᵢ always; V(Σ aᵢXᵢ) = Σ aᵢ²σᵢ² if independent. Standard deviations never add.",
       "E(Σ aᵢXᵢ) = Σ aᵢμᵢ selalu; V(Σ aᵢXᵢ) = Σ aᵢ²σᵢ² jika bebas. Simpangan baku tidak pernah dijumlahkan."),
      ("Two shaky hands: whether you add or subtract their positions, the wobbles pile up.",
       "Dua tangan yang gemetar: mau posisinya dijumlah atau dikurang, goyangannya tetap menumpuk."),
      ("σ = 1.2 and 1.5, independent: V(X₁ − X₂) = 1.44 + 2.25 = 3.69, σ = 1.92. Petrol revenue Y = .80X₁ + .85X₂ + .90X₃, "
       "means 1000, 500, 300, σ = 100, 80, 50: E(Y) = 1495, V(Y) = 6400 + 4624 + 2025 = 13,049, σ = 114.2.",
       "σ = 1,2 dan 1,5, bebas: V(X₁ − X₂) = 1,44 + 2,25 = 3,69, σ = 1,92. Pendapatan bensin Y = .80X₁ + .85X₂ + .90X₃, "
       "rata-rata 1000, 500, 300, σ = 100, 80, 50: E(Y) = 1495, V(Y) = 6400 + 4624 + 2025 = 13.049, σ = 114,2."),
      ("Each coefficient is squared, so −1 becomes +1: a difference is more variable than either part. Add variances, "
       "then take the root last.",
       "Setiap koefisien dikuadratkan, jadi −1 menjadi +1: selisih lebih bervariasi dari masing-masing bagian. Jumlahkan "
       "varians, lalu ambil akarnya paling akhir."),
      (("Independent, σ = 1.2 and 1.5. σ of the difference?", "√3.69 = 1.92."),
       ("Bebas, σ = 1,2 dan 1,5. σ dari selisihnya?", "√3,69 = 1,92.")),
      formula=["V\\left(\\sum a_iX_i\\right)=\\sum a_i^2\\sigma_i^2\\ \\text{(independent)}"]),
    D("HOW", ("When the Variables Are Related", "Saat Variabel Saling Berhubungan"),
      ("V(aX + bY) = a²σX² + b²σY² + 2ab·Cov(X, Y). Given ρ, first compute Cov = ρσXσY.",
       "V(aX + bY) = a²σX² + b²σY² + 2ab·Cov(X, Y). Jika diketahui ρ, hitung dulu Cov = ρσXσY."),
      ("Two friends who always arrive late together make the group's total delay swing more.",
       "Dua teman yang selalu telat bersamaan membuat total keterlambatan kelompok makin berayun."),
      ("Queues, variances 1.59 and 1.0875, Cov = .695: V(X + Y) = 2.6775 + 1.39 = 4.07; V(X − Y) = 2.6775 − 1.39 = 1.29. "
       "Beam X₁ + 2X₂, σ = 2 and 4, ρ = .5: Cov = 4, V = 4 + 64 + 2(1)(2)(4) = 84, σ = 9.17.",
       "Antrean, varians 1,59 dan 1,0875, Cov = .695: V(X + Y) = 2,6775 + 1,39 = 4,07; V(X − Y) = 2,6775 − 1,39 = 1,29. "
       "Balok X₁ + 2X₂, σ = 2 dan 4, ρ = .5: Cov = 4, V = 4 + 64 + 2(1)(2)(4) = 84, σ = 9,17."),
      ("Expanding (aX + bY − mean)² gives the cross term 2ab(X − μX)(Y − μY), whose average is 2ab·Cov. Long lines that "
       "come together add up; differences partly cancel.",
       "Menjabarkan (aX + bY − rata-rata)² memberi suku silang 2ab(X − μX)(Y − μY), yang rata-ratanya 2ab·Cov. Antrean "
       "panjang yang datang bersamaan saling menambah; selisihnya sebagian saling menghapus."),
      (("σ = 2 and 4, ρ = .5. Cov?", "4."), ("σ = 2 dan 4, ρ = .5. Cov?", "4.")),
      formula=["V(aX+bY)=a^2\\sigma_X^2+b^2\\sigma_Y^2+2ab\\,\\mathrm{Cov}(X,Y)"]),
    D("HOW", ("Sums of Independent Normals", "Jumlah Normal yang Bebas"),
      ("A linear combination of independent normal variables is normal. Route: mean → variance → standardise → Φ.",
       "Kombinasi linear dari variabel normal yang bebas tetap normal. Jalurnya: rata-rata → varians → standardisasi → Φ."),
      ("Adding bell curves gives another bell curve, just wider.", "Menjumlahkan kurva lonceng memberi kurva lonceng lagi, hanya lebih lebar."),
      ("Repair tasks, means 40, 50, 60, variances 10, 12, 14. Total T: mean 150, variance 36, σ = 6, P(T ≤ 160) = Φ(1.67) "
       "= .9525. D = X₁ + X₂ − 2X₃: mean −30, variance 10 + 12 + 4(14) = 78, P(D ≥ 0) = 1 − Φ(3.40) = .0003.",
       "Tugas perbaikan, rata-rata 40, 50, 60, varians 10, 12, 14. Total T: rata-rata 150, varians 36, σ = 6, P(T ≤ 160) = "
       "Φ(1,67) = .9525. D = X₁ + X₂ − 2X₃: rata-rata −30, varians 10 + 12 + 4(14) = 78, P(D ≥ 0) = 1 − Φ(3,40) = .0003."),
      ("To compare two quantities, move everything to one side and study the single variable D. For −2X the variance "
       "factor is (−2)² = 4.",
       "Untuk membandingkan dua besaran, pindahkan semua ke satu sisi dan pelajari satu variabel D. Untuk −2X faktor "
       "variansnya (−2)² = 4."),
      (("Variance of X₁ + X₂ − 2X₃ with variances 10, 12, 14?", "78."), ("Varians X₁ + X₂ − 2X₃ dengan varians 10, 12, 14?", "78."))),
    S("REMEMBER", ("S12 Cheat Sheet", "Ringkasan S12"),
      ("E[h] = ΣΣ h p.\nCov = E(XY) − μXμY; ρ = Cov/(σXσY), −1 to 1.\nIndependent ⇒ ρ = 0 (not the reverse).\n"
       "E(aX + bY) = aμX + bμY always.\nV(aX + bY) = a²σX² + b²σY² + 2ab Cov.\nIndependent normals combine to a normal.",
       "E[h] = ΣΣ h p.\nCov = E(XY) − μXμY; ρ = Cov/(σXσY), −1 sampai 1.\nBebas ⇒ ρ = 0 (tidak sebaliknya).\n"
       "E(aX + bY) = aμX + bμY selalu.\nV(aX + bY) = a²σX² + b²σY² + 2ab Cov.\nNormal-normal yang bebas tetap normal."),
      (("Does the mean rule E(aX + bY) need independence?", "No."), ("Apakah aturan rata-rata E(aX + bY) butuh kebebasan?", "Tidak."))),
]

QUIZ = [
    Q(P + "2", ("E(X) = 5.55 and E(Y) = 8.55. Which is always true?", "E(X) = 5,55 dan E(Y) = 8,55. Mana yang selalu benar?"),
      ["E[max(X, Y)] = 8.55", "E(X + Y) = 14.10", "E(XY) = 5.55 × 8.55", "V(X + Y) = V(X) + V(Y)"], 1,
      ("The mean of a sum needs no independence. max is not linear (here E[max] = 9.60).",
       "Rata-rata jumlah tidak butuh kebebasan. max bukan linear (di sini E[max] = 9,60).")),
    F(P + "3", ("E(XY) = 44.25, E(X) = 5.55, E(Y) = 8.55. Cov(X, Y)? (2 decimals)", "E(XY) = 44,25, E(X) = 5,55, E(Y) = 8,55. Cov(X, Y)? (2 desimal)"),
      ["−3.20", "-3.20", "−3,20", "-3,20", "−3.2", "-3.2", "−3,2", "-3,2"],
      ("44.25 − 47.4525 = −3.2025, negative.", "44,25 − 47,4525 = −3,2025, negatif.")),
    Q(P + "4", ("Cov(X, Y) = 136,875, a huge number. What does that say about the strength of the link?",
                "Cov(X, Y) = 136.875, angka yang besar. Apa artinya bagi kekuatan hubungannya?"),
      [("Very strong", "Sangat kuat"), ("Nothing: the size depends on units; compute ρ (here .303, weak)",
                                         "Tidak ada: besarnya tergantung satuan; hitung ρ (di sini .303, lemah)"),
       ("Perfect positive", "Positif sempurna")], 1,
      ("Covariance scales with units. ρ divides them out.", "Kovarians berskala dengan satuan. ρ menghapus satuannya.")),
    Q(P + "5–6", ("Four points (−4, 1), (−2, −2), (2, 2), (4, −1), each with probability ¼, have correlation exactly 0. Are X and Y independent?",
                  "Empat titik (−4, 1), (−2, −2), (2, 2), (4, −1), masing-masing berpeluang ¼, punya korelasi tepat 0. Apakah X dan Y bebas?"),
      [("Yes, ρ = 0 means independent", "Ya, ρ = 0 berarti bebas"), ("No, they are completely dependent", "Tidak, mereka sepenuhnya bergantung"),
       ("Only if both are normal", "Hanya jika keduanya normal")], 1,
      ("Each x fixes y exactly. ρ sees straight lines only.", "Setiap x menentukan y dengan pasti. ρ hanya melihat garis lurus.")),
    Q(P + "7–8", ("Two independent measurements have σ = 1.2 and σ = 1.5. How variable is their difference?",
                  "Dua pengukuran bebas punya σ = 1,2 dan σ = 1,5. Seberapa bervariasi selisihnya?"),
      [("Less variable than either", "Kurang bervariasi dari keduanya"), ("In between the two", "Di antara keduanya"),
       ("More variable than either", "Lebih bervariasi dari keduanya")], 2,
      ("V = 1.44 + 2.25 = 3.69, σ = 1.92 > 1.5. The −1 is squared.", "V = 1,44 + 2,25 = 3,69, σ = 1,92 > 1,5. −1 dikuadratkan.")),
    F(P + "9", ("σ₁ = 2, σ₂ = 4, ρ = .5. V(X₁ + 2X₂)?", "σ₁ = 2, σ₂ = 4, ρ = .5. V(X₁ + 2X₂)?"),
      ["84"], ("Cov = .5(2)(4) = 4; V = 4 + 4(16) + 2(1)(2)(4) = 84.", "Cov = .5(2)(4) = 4; V = 4 + 4(16) + 2(1)(2)(4) = 84.")),
    Q(P + "10", ("Independent normals, means 40, 50, 60 and variances 10, 12, 14. Variance of X₁ + X₂ − 2X₃?",
                 "Normal bebas, rata-rata 40, 50, 60 dan varians 10, 12, 14. Varians X₁ + X₂ − 2X₃?"),
      ["8", "50", "78", "36"], 2, ("10 + 12 + (−2)²·14 = 78.", "10 + 12 + (−2)²·14 = 78.")),
    F("S12 [ADDED]", ("X, Y independent, V(X) = 4, V(Y) = 9. V(3X − 2Y)?", "X, Y bebas, V(X) = 4, V(Y) = 9. V(3X − 2Y)?"),
      ["72"], ("9(4) + 4(9) = 72.", "9(4) + 4(9) = 72.")),
    Q("S12 [ADDED]", ("Changing X from dollars to cents (×100) does what to ρ(X, Y)?", "Mengubah X dari dolar ke sen (×100) berpengaruh apa ke ρ(X, Y)?"),
      [("Multiplies it by 100", "Mengalikannya dengan 100"), ("Multiplies it by 10,000", "Mengalikannya dengan 10.000"),
       ("Nothing", "Tidak ada")], 2, ("Cov grows 100 times and so does σX; the ratio is unchanged.",
                                      "Cov naik 100 kali dan σX juga; rasionya tidak berubah.")),
]
