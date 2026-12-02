# Rewrites the Indonesian ("id") text of the Mock Guru slides and quiz in a
# casual gw/lu style. Only strings inside "id" fields change; English, code,
# answers and options stay the same (checked at the end).
# Run from the repo root:  python tools/java-programming/casual_id.py
# Note: rerunning the Java Lab generator (tools/make-mock-slides.js) would
# overwrite these texts with the formal version again.
import json, re, copy

SLIDES = "java-programming/slides.json"
QUIZ = "java-programming/quiz.json"
SUMMARY_COUNT = 14  # the "Rangkuman kilat" slides at the front are already casual

# Whole-string replacements (short prompts).
WHOLE = {
    "Jawabanmu?": "Jawaban lu?",
    "Benar atau salah?": "Bener atau salah nih?",
    "Apa yang dicetak? (spasi dihitung)": "Outputnya apa? (spasi diitung)",
    "Tunjukkan output dari kode berikut.": "Tebak output kode di bawah ini.",
    "Field data mana yang bisa diakses langsung oleh method di B?":
        "Field mana aja yang bisa langsung diakses method di B?",
}

# Regex replacements on whole strings.
REGEX = [
    (re.compile(r"^Untuk input (.*), harus mencetak apa\?$"), r"Kalau inputnya \1, outputnya apa?"),
]

# Substring replacements (explanations and notes; the quiz "why" texts reuse them).
PAIRS = [
    ("Contoh jawaban di bawah.", "Contoh jawabannya ada di bawah."),
    ("(dua-duanya benar)", "(dua-duanya bener)"),
    ("[NOTE] Disalin dari mock guru (Java2026-review-1). Kunci dicek dengan menjalankan kode di JDK 21. Di I-3, A dan C sama-sama mencetak 5 kali; di sini C yang ditandai.",
     "[NOTE] Dicopas dari mock guru (Java2026-review-1). Kuncinya udah dicek dengan nge-run kodenya di JDK 21. Di I-3, A sama C dua-duanya nyetak 5 kali; di sini yang ditandain C."),
    # I. Multiple choice
    ("^ adalah exclusive OR (XOR): hasilnya true hanya kalau kedua sisi BERBEDA (satu true, satu false). Dengan x = 4, y = 5: c) x != 4 false, y == 5 true → false ^ true = true.",
     "^ itu exclusive OR (XOR): true cuma kalau dua sisinya BEDA (satu true, satu false). x = 4, y = 5: di c) x != 4 itu false, y == 5 itu true → false ^ true = true."),
    ("javac (huruf kecil) adalah kompiler, dan butuh nama file lengkap DENGAN .java: javac Test.java. Hasilnya Test.class.",
     "javac (huruf kecil) itu kompilernya, dan dia butuh nama file lengkap PAKE .java: javac Test.java. Keluarnya Test.class."),
    ("[NOTE] Soal bilang \"single answer\", padahal A DAN C sama-sama mencetak 5 kali (sudah dicek di Java: A = 5, B = 4, C = 5, D = 6). Di sini A maupun C dihitung benar. Di ujian asli, kemungkinan guru mengharapkan C (atau pilihannya di sana berbeda).",
     "[NOTE] Soalnya bilang \"single answer\", padahal A SAMA C dua-duanya nyetak 5 kali (udah dicek di Java: A = 5, B = 4, C = 5, D = 6). Di sini A atau C sama-sama diitung bener. Di ujian asli kemungkinan guru maunya C (atau pilihannya di sana beda)."),
    ("Hitung nilai count: A berjalan 1,2,3,4,5 (5 kali) dan C 0,1,2,3,4 (5 kali). Rumus cepat: mulai; count < akhir jalan akhir − mulai kali, dan <= menambah satu kali lagi.",
     "Itung aja nilai count-nya: A jalan 1,2,3,4,5 (5 kali), C jalan 0,1,2,3,4 (5 kali). Rumus cepet: mulai; count < akhir → jalan akhir − mulai kali, kalau pake <= tambah sekali lagi."),
    ("Huruf berurutan: 'a' = 97, 'b' = 98, 'c' = 99, 'd' = 100.",
     "Hurufnya urut: 'a' = 97, 'b' = 98, 'c' = 99, 'd' = 100. Tinggal lanjutin aja."),
    ("Indeks mulai dari 0: S=0, t=1, u=2, d=3. substring(1, 3) mengambil indeks 1 sampai SEBELUM 3 → \"tu\" (panjang 3 − 1 = 2).",
     "Indeks mulai dari 0: S=0, t=1, u=2, d=3. substring(1, 3) ambil indeks 1 sampe SEBELUM 3 → \"tu\" (panjangnya 3 − 1 = 2)."),
    ("Hitung nilai di dalam kurung kurawal: 4 nilai → list.length = 4 (indeks 0 … 3).",
     "Itung isi kurung kurawalnya: ada 4 nilai → list.length = 4 (indeksnya 0 … 3)."),
    ("Setiap constructor pertama-tama memanggil super() (Java menambahkannya otomatis). Jadi new B() menjalankan constructor A DULUAN, baru badan constructor B: A, lalu B.",
     "Tiap constructor pasti manggil super() duluan (Java nambahin sendiri, otomatis). Jadi new B() jalanin constructor A DULU, baru isi constructor B: A, terus B."),
    ("h1 + 3 = 6 → lompat ke case 6. TIDAK ada break, jadi eksekusi terus jatuh ke SEMUA case berikutnya: h3 = 0 → h3 = 1 → h3 += 1 → h3 = 2.",
     "h1 + 3 = 6 → loncat ke case 6. NGGAK ada break, jadi dia terus jatuh ke SEMUA case di bawahnya: h3 = 0 → h3 = 1 → h3 += 1 → h3 = 2."),
    ("[NOTE] Pilihan b ditulis \"This\" dengan T besar. Java peka huruf besar/kecil, jadi This.id TIDAK bisa dikompilasi (sudah dicek di Java: \"cannot find symbol\"). Jawaban yang dimaksud jelas this (huruf kecil). Kalau mau ketat, keempat pilihan tidak ada yang bisa dikompilasi.",
     "[NOTE] Pilihan b ditulis \"This\" pake T gede. Java itu case-sensitive, jadi This.id NGGAK bisa dikompilasi (udah dicek di Java: \"cannot find symbol\"). Maksudnya jelas this (huruf kecil). Kalau mau saklek, empat-empatnya nggak ada yang bisa dikompilasi."),
    ("this adalah referensi ke objek saat ini. Di dalam method instance, this.id artinya \"field id milik objek INI\".",
     "this itu nunjuk ke objek yang lagi dipake sekarang. Di dalam method instance, this.id artinya \"field id punya objek INI\"."),
    ("[NOTE] Kalau ketat, h4 instanceof H2 bahkan tidak bisa dikompilasi (Java: \"incompatible types: H4 cannot be converted to H2\"), karena H4 dan H2 adalah class bersaudara. Jawaban yang dimaksud tetap a: H4 bukan H2.",
     "[NOTE] Kalau mau saklek, h4 instanceof H2 malah nggak bisa dikompilasi (Java: \"incompatible types: H4 cannot be converted to H2\"), soalnya H4 sama H2 itu class sodaraan. Jawaban yang dimaksud tetep a: H4 bukan H2."),
    ("x instanceof T bertanya: \"apakah objeknya T atau subclass dari T?\" H4 turunan H1, bukan H2 – mereka bersaudara, jadi a) false. Pilihan lain semuanya true, karena semuanya adalah H1.",
     "x instanceof T itu nanya: \"objeknya T atau subclass dari T bukan?\" H4 turunan H1, bukan H2 – mereka sodaraan, jadi a) false. Pilihan lain true semua, soalnya semuanya H1."),
    ("printPerson() memanggil getInfo() milik objek SAAT INI. Untuk objek Person itu Person.getInfo() → \"Person\". Untuk objek Student, JVM memakai versi override milik Student → \"Student\". (Masing-masing dicetak di baris sendiri.)",
     "printPerson() manggil getInfo() punya objek yang LAGI DIPAKE. Buat objek Person ya Person.getInfo() → \"Person\". Buat objek Student, JVM pake versi override punya Student → \"Student\". (Masing-masing dicetak di barisnya sendiri.)"),
    ("B mengimplementasikan A → b adalah A. B turunan D dan D turunan C → b juga C. Kedua if true, jadi dua baris dicetak. (Urutan deklarasi class di file tidak berpengaruh.)",
     "B implements A → b itu A. B turunan D, D turunan C → b juga C. Dua-duanya if true, jadi keluar dua baris. (Urutan class di file nggak ngaruh.)"),
    ("[NOTE] Pilihan a sebenarnya juga sebagian benar: class Dog extends Animal {} bisa dikompilasi tanpa constructor ASAL Animal punya constructor tanpa argumen (Java menambahkan constructor default). Gagal kalau Animal hanya punya misalnya Animal(int). Karena tidak selalu benar, jawaban yang dimaksud adalah c.",
     "[NOTE] Pilihan a sebenernya setengah bener: class Dog extends Animal {} bisa dikompilasi tanpa constructor ASAL Animal punya constructor tanpa argumen (Java nambahin constructor default). Gagal kalau Animal cuma punya, misalnya, Animal(int). Karena nggak selalu bener, jawaban yang dimaksud c."),
    ("Subclass mewarisi semua member public, protected (dan default dalam package yang sama). Member private ada di dalam objek, tapi tidak bisa diakses langsung oleh Dog.",
     "Subclass dapet warisan semua member public, protected (plus default kalau satu package). Member private tetep ada di objeknya, tapi Dog nggak bisa akses langsung."),
    ("301 > 100 true → blok pertama dijalankan, dan seluruh rantai else-if DILEWATI. Dari rantai if – else if, hanya satu cabang yang bisa jalan.",
     "301 > 100 true → blok pertama jalan, sisa rantai else-if DILEWATIN semua. Di rantai if – else if, cuma satu cabang yang bisa jalan."),
    ("Untuk MENJALANKAN pakai java + nama class TANPA ekstensi .class: java HelloScut.",
     "Buat NGE-RUN pake java + nama class TANPA .class: java HelloScut."),
    ("% memberi sisa pembagian. 37 = 6 × 6 + 1 → 37 % 6 = 1.",
     "% itu ngasih sisa bagi. 37 = 6 × 6 + 1 → 37 % 6 = 1."),
    ("== untuk membandingkan (sama dengan). = tunggal untuk memberi nilai.",
     "== buat ngebandingin (sama dengan). = satu doang buat ngisi nilai."),
    ("<= – tanda < duluan, baru =.", "<= – tanda < duluan, baru =. Jangan kebalik ya."),
    ("0 < 5 true, jadi x = 0 + 1 = 1. if paling banyak jalan SEKALI – if bukan loop.",
     "0 < 5 true, jadi x = 0 + 1 = 1. if itu maksimal jalan SEKALI – if bukan loop."),
    ("Setiap bilangan bulat dibagi 1 tidak bersisa: 25 % 1 = 0.",
     "Angka bulat apa pun dibagi 1 nggak ada sisanya: 25 % 1 = 0."),
    ("6 bukan 4, jadi x != 4 true.", "6 bukan 4, jadi x != 4 true. Udah, gitu doang."),
    ("Class public harus disimpan di file dengan nama yang PERSIS sama + .java: HelloScut.java. (Spasi sebelum titik di pilihan hanya cara pengetikan di dokumen.)",
     "Class public wajib disimpen di file yang namanya PERSIS sama + .java: HelloScut.java. (Spasi sebelum titik di pilihan cuma typo dari dokumennya.)"),
    ("Titik masuk program harus persis public static void main(String[] args).",
     "Pintu masuk program wajib persis public static void main(String[] args). Hafalin."),
    ("[NOTE] h1 dan h2 tidak pernah dideklarasikan di potongan kode. Anggap ada int h1, h2; sebelumnya (sudah dicek di Java: hasilnya h2 = -20).",
     "[NOTE] h1 sama h2 nggak pernah dideklarasiin di potongan kodenya. Anggep aja ada int h1, h2; di atasnya (udah dicek di Java: hasilnya h2 = -20)."),
    ("kondisi ? a : b memberi a kalau kondisi true, selain itu b. 0 > 0 false → h2 = -20.",
     "kondisi ? a : b ngasih a kalau kondisinya true, kalau nggak ya b. 0 > 0 false → h2 = -20."),
    ("char dikurangi char menghasilkan int: 'z' (122) − 'a' (97) = 25.",
     "char dikurang char hasilnya int: 'z' (122) − 'a' (97) = 25."),
    ("Indeks 0 sampai 4 (5 tidak ikut): H e l l o → \"Hello\".",
     "Indeks 0 sampe 4 (5 nggak ikut): H e l l o → \"Hello\"."),
    ("+ dihitung dari KIRI ke KANAN. \"Java\" + 1 sudah jadi String (\"Java1\"), dan String + angka menempelkan teks: \"Java12\" → \"Java123\".",
     "+ diitung dari KIRI ke KANAN. \"Java\" + 1 udah jadi String (\"Java1\"), dan String + angka ya cuma nempel teks: \"Java12\" → \"Java123\"."),
    ("Badan loop jalan untuk count = 0, 1, 2, 3. Setelah cetakan ke-4, count = 4 dan 4 < 4 false → berhenti. 4 kali.",
     "Isi loop jalan buat count = 0, 1, 2, 3. Abis nyetak yang ke-4, count = 4 dan 4 < 4 false → stop. Total 4 kali."),
    ("Java mengirim tipe primitif BY VALUE: n adalah SALINAN k. n berubah 2 → 1 → 0 di dalam method, tapi k di pemanggil tetap 2.",
     "Java ngirim tipe primitif BY VALUE: n itu cuma FOTOKOPI k. n berubah 2 → 1 → 0 di dalam method, tapi k di pemanggil tetep 2."),
    ("5 elemen → indeks 0, 1, 2, 3, 4. Indeks tertinggi = length − 1 = 4.",
     "5 elemen → indeks 0, 1, 2, 3, 4. Indeks paling gede = length − 1 = 4."),
    ("main itu static, jadi tidak punya objek (tidak ada this). main hanya bisa memanggil method lain secara langsung kalau method itu juga static.",
     "main itu static, jadi dia nggak punya objek (nggak ada this). main cuma bisa manggil method lain langsung kalau method itu juga static."),
    ("Variabel yang dideklarasikan di dalam method adalah variabel LOKAL: hanya ada selama method itu berjalan.",
     "Variabel yang dibikin di dalam method itu variabel LOKAL: cuma hidup selama method-nya jalan."),
    ("Kurung dulu: (5 + 6) = 11 (angka). Lalu kiri ke kanan: \"Come\" + 7 = \"Come7\", dan \"Come7\" + 11 = \"Come711\".",
     "Kurung duluan: (5 + 6) = 11 (angka). Terus kiri ke kanan: \"Come\" + 7 = \"Come7\", lalu \"Come7\" + 11 = \"Come711\"."),
    ("Constructor bisa memanggil constructor lain di class yang sama dengan this(...), atau constructor superclass dengan super(...) (sebagai perintah pertama).",
     "Constructor bisa manggil constructor lain di class yang sama pake this(...), atau constructor superclass pake super(...) (harus jadi baris pertama)."),
    ("new B() pertama menjalankan A() (super() implisit). Saat itu i = 7, jadi A mencetak \"i from A is 7\". Baru SETELAH itu badan B memanggil setI(20) – versi override milik B membuat i = 60, tapi tidak ada yang mencetaknya (barisnya komentar).",
     "new B() jalanin A() duluan (super() implisit). Pas itu i = 7, jadi A nyetak \"i from A is 7\". Baru ABIS itu isi B manggil setI(20) – versi override punya B bikin i = 60, tapi nggak ada yang nyetak (barisnya dikomen)."),
    ("x + 1 = 4 → lompat ke case 4: y = 2. Tidak ada break → jatuh ke default: y += 1 → y = 3. case 3 tidak pernah dijalankan.",
     "x + 1 = 4 → loncat ke case 4: y = 2. Nggak ada break → jatuh ke default: y += 1 → y = 3. case 3 nggak pernah kesentuh."),
    ("Tanpa modifier (default / package-private) = hanya terlihat di dalam package yang sama.",
     "Tanpa modifier (default / package-private) = cuma keliatan di package yang sama."),
    ("B bisa memakai field miliknya sendiri, k dan m, serta field protected j yang diwarisi dari A. Field private i milik A tersembunyi dari B (sudah dicek di Java: \"i has private access in A\").",
     "B bisa pake field punya dia sendiri, k sama m, plus field protected j warisan dari A. Field private i punya A ketutup buat B (udah dicek di Java: \"i has private access in A\")."),
    ("Method interface (tanpa default/static) bersifat abstract: diakhiri ; dan TIDAK punya badan { }.",
     "Method interface (yang bukan default/static) itu abstract: ditutup pake ; dan NGGAK punya isi { }."),
    ("printGrade hanya MENCETAK dan tidak pernah mengembalikan nilai (tidak ada return), jadi tipe kembaliannya void. Programnya mencetak \"The grade is C\" dan \"The grade is B\".",
     "printGrade cuma NYETAK, nggak pernah ngembaliin nilai (nggak ada return), jadi return type-nya void. Programnya nyetak \"The grade is C\" sama \"The grade is B\"."),
    # II. True / false
    ("Salah – void hilang. Header yang benar public static void main(String[] args) (tanpa void bahkan tidak bisa dikompilasi).",
     "Salah – void-nya ilang. Header yang bener public static void main(String[] args) (tanpa void malah nggak bisa dikompilasi)."),
    ("Salah – even bernilai false, jadi ?: memilih nilai kedua: yang dicetak \"false\".",
     "Salah – even nilainya false, jadi ?: milih nilai kedua: yang dicetak \"false\"."),
    ("Salah – setiap new membuat objek BARU, jadi s1 dan s2 dua objek berbeda dengan teks sama (s1 == s2 false, s1.equals(s2) true).",
     "Salah – tiap new bikin objek BARU, jadi s1 sama s2 dua objek beda yang teksnya sama (s1 == s2 false, s1.equals(s2) true)."),
    ("Benar – LITERAL string yang identik dipakai bersama (string pool / interning), jadi kedua variabel menunjuk ke satu objek (sudah dicek di Java: s1 == s2 true).",
     "Benar – LITERAL string yang sama persis dipake bareng (string pool / interning), jadi dua variabel itu nunjuk ke satu objek yang sama (udah dicek di Java: s1 == s2 true)."),
    ("Salah – jalankan dengan nama class saja: java ByteCode (tanpa .class).",
     "Salah – run pake nama class doang: java ByteCode (tanpa .class)."),
    ("Salah – new pada abstract class adalah compile error (\"is abstract; cannot be instantiated\"). Constructornya hanya dipakai lewat subclass (super()).",
     "Salah – new ke abstract class itu compile error (\"is abstract; cannot be instantiated\"). Constructornya cuma kepake lewat subclass (super())."),
    ("Benar – memang itu tujuannya: subclass meng-extend-nya dan mengimplementasikan method abstract-nya.",
     "Benar – emang itu gunanya: subclass nge-extend dia terus ngimplementasiin method abstract-nya."),
    ("Benar – public artinya terlihat dari package mana pun (setelah di-import).",
     "Benar – public artinya keliatan dari package mana aja (asal di-import)."),
    ("Benar – protected = package yang sama + subclass di package MANA PUN.",
     "Benar – protected = package yang sama + subclass di package MANA AJA."),
    ("Benar – untuk int, number += 1 artinya number = number + 1.",
     "Benar – buat int, number += 1 ya sama aja kayak number = number + 1."),
    # III. Guess the output
    ("matrix[i][1] adalah kolom 1 (kolom KEDUA) dari setiap baris i: 2, 5, 9, 13. print (bukan println) membuat semuanya di satu baris, dipisah spasi.",
     "matrix[i][1] itu kolom 1 (kolom KEDUA) dari tiap baris i: 2, 5, 9, 13. print (bukan println) bikin semuanya nyambung di satu baris, dipisah spasi."),
    ("Dihitung dari kiri ke kanan. ++j membuat j = 1 DULU dan memberi 1; lalu j * 5 = 5 → i = 6. Berikutnya, j++ memberi nilai LAMA 1 lalu SETELAH ITU j = 2, jadi j * 5 = 10 → i = 11, j = 2.",
     "Itung dari kiri ke kanan. ++j bikin j = 1 DULUAN terus ngasih 1; jadi j * 5 = 5 → i = 6. Abis itu j++ ngasih nilai LAMA 1, BARU j jadi 2, jadi j * 5 = 10 → i = 11, j = 2."),
    ("[,;] adalah regular expression yang artinya \"koma ATAU titik koma\". Setiap , dan ; menjadi pemisah, jadi tokens = {\"A\", \"B\", \"C\", \"D\"}, dicetak dengan spasi setelah masing-masing.",
     "[,;] itu regular expression artinya \"koma ATAU titik koma\". Tiap , dan ; jadi pemisah, jadi tokens = {\"A\", \"B\", \"C\", \"D\"}, dicetak pake spasi di belakang masing-masing."),
    ("values punya 2 baris. m() mengembalikan elemen TERBESAR dari baris yang diterimanya: max dari {3, 4, 5, 1} adalah 5, max dari {33, 6, 1, 2} adalah 33.",
     "values punya 2 baris. m() ngembaliin elemen PALING GEDE dari baris yang dia terima: max {3, 4, 5, 1} = 5, max {33, 6, 1, 2} = 33."),
    ("Kiri ke kanan: x++ memberi 1 dan x LANGSUNG jadi 2, jadi x di kanan sudah 2 → y = 1 + 2 = 3. Kedua kalinya: x++ memberi 2 (x → 3), + 3 → y = 5, x = 3.",
     "Kiri ke kanan: x++ ngasih 1 dan x LANGSUNG jadi 2, jadi x di kanan udah 2 → y = 1 + 2 = 3. Yang kedua: x++ ngasih 2 (x → 3), + 3 → y = 5, x = 3."),
    ("[NOTE] Di dokumen tertulis i&lt;100 – itu sebenarnya i<100 yang rusak karena disalin dari halaman web (&lt; adalah kode HTML untuk <). Tombol ▶ Run memakai <.",
     "[NOTE] Di dokumennya ketulis i&lt;100 – itu sebenernya i<100 yang rusak gara-gara dicopas dari web (&lt; itu kode HTML buat <). Tombol ▶ Run pake <."),
    ("new Count() memakai constructor tanpa argumen → count mulai dari 1. c adalah salinan REFERENSI, jadi c.count++ mengubah objek yang sama 100 kali → 101. times bertipe int: method menerima salinan, jadi times di main tetap 0. (Perhatikan 3 spasi setelah = di output.)",
     "new Count() pake constructor tanpa argumen → count mulai dari 1. c itu fotokopi REFERENSI, jadi c.count++ ngubah objek yang sama 100 kali → 101. times itu int: method cuma dapet fotokopinya, jadi times di main tetep 0. (Awas: ada 3 spasi setelah = di output.)"),
    ("Loop luar membuat baris i = 1 … 5; loop dalam mencetak 1 … i. Spasi hanya dicetak DI ANTARA angka (j < i), jadi tidak ada baris yang diakhiri spasi. println() menutup setiap baris.",
     "Loop luar bikin baris i = 1 … 5; loop dalem nyetak 1 … i. Spasi cuma dicetak DI ANTARA angka (j < i), jadi nggak ada baris yang ujungnya spasi. println() nutup tiap baris."),
    ("i adalah variabel instance: setiap Foo baru punya i sendiri yang mulai dari 0 → selalu 1 setelah i++. s adalah static: SATU variabel yang dipakai bersama semua objek, jadi terus bertambah 1, 2, 3.",
     "i itu variabel instance: tiap Foo baru punya i sendiri, mulai dari 0 → abis i++ selalu 1. s itu static: SATU variabel dipake bareng semua objek, jadi naik terus 1, 2, 3."),
    # IV. Write a program
    ("[NOTE] Dua hal kecil di dokumen: (1) Sample 2 sama persis dengan Sample 1. (2) Dengan 3.25%, printf(\"%.2f\") di Java mencetak 1032.99, bukan 1032.98 – buku teksnya MEMOTONG desimal, bukan membulatkan. Di sini dua-duanya diterima.",
     "[NOTE] Ada dua hal kecil di dokumennya: (1) Sample 2 sama persis kayak Sample 1. (2) Pake 3.25%, printf(\"%.2f\") di Java nyetak 1032.99, bukan 1032.98 – buku teksnya MOTONG desimal, bukan ngebulatin. Di sini dua-duanya diterima."),
    ("Suku bunga tahunan diketik dalam PERSEN (4.25), jadi bunga per bulan = 4.25 / 100 / 12 = annualRate / 1200. Bunga ditambahkan setiap bulan selama tahun × 12 bulan, karena itu pangkatnya numberOfYears * 12. printf(\"%.2f\") mencetak 2 desimal. Kesalahan klasik: lupa / 100, atau pangkatnya pakai tahun, bukan bulan.",
     "Bunga tahunan diketik dalam PERSEN (4.25), jadi bunga per bulan = 4.25 / 100 / 12 = annualRate / 1200. Bunganya nambah tiap bulan selama tahun × 12 bulan, makanya pangkatnya numberOfYears * 12. printf(\"%.2f\") nyetak 2 desimal. Salah klasik: lupa / 100, atau pangkatnya pake tahun, bukan bulan."),
    ("Baca String dengan input.next() lalu ambil char pertamanya dengan charAt(0). Character.toUpperCase membuat huruf kecil juga bisa. Karena huruf punya nilai Unicode berurutan, rentang seperti ch >= 'P' && ch <= 'S' mencakup P, Q, R, S. Hati-hati: 7 (PQRS) dan 9 (WXYZ) punya EMPAT huruf.",
     "Baca String pake input.next() terus ambil char pertamanya pake charAt(0). Character.toUpperCase bikin huruf kecil juga jalan. Karena nilai Unicode huruf itu urut, range kayak ch >= 'P' && ch <= 'S' udah nyakup P, Q, R, S. Awas: 7 (PQRS) sama 9 (WXYZ) punya EMPAT huruf."),
    ("Jarak ke (0, 0) di satu sumbu adalah nilai mutlak: Math.abs(x). Di dalam artinya KEDUANYA |x| <= 5 DAN |y| <= 2.5 (pakai &&). Dua jebakan: tulis 5.0 / 2 (2.5) – 5 / 2 dalam aritmetika int hasilnya 2! Dan baca x, y sebagai double, supaya saat dicetak jadi 2.0 seperti contoh.",
     "Jarak ke (0, 0) di satu sumbu itu nilai mutlak: Math.abs(x). \"Di dalam\" artinya DUA-DUANYA |x| <= 5 DAN |y| <= 2.5 (pake &&). Dua jebakan: tulis 5.0 / 2 (2.5) – 5 / 2 pake int hasilnya 2! Terus baca x, y sebagai double, biar pas dicetak jadi 2.0 kayak contohnya."),
    ("Ini loop sentinel: terus membaca sampai 0. Mulai dengan max = angka pertama dan count = 1 (BUKAN max = 0 – itu salah kalau semua input negatif). Untuk setiap angka berikutnya: lebih besar → max baru, count = 1; sama → count++. Angka 0-nya jangan ikut dihitung.",
     "Ini loop sentinel: baca terus sampe ketemu 0. Mulai dari max = angka pertama dan count = 1 (BUKAN max = 0 – itu salah kalau inputnya negatif semua). Tiap angka berikutnya: lebih gede → max baru, count = 1; sama → count++. Angka 0-nya jangan ikut diitung."),
]

used = {old: 0 for old, _ in PAIRS}


def casual(s):
    if s in WHOLE:
        return WHOLE[s]
    for rx, rep in REGEX:
        if rx.match(s):
            return rx.sub(rep, s)
    for old, new in PAIRS:
        if old in s:
            used[old] += 1
            s = s.replace(old, new)
    return s


def walk_id(node):
    """Apply casual() to every string inside an "id" subtree."""
    if isinstance(node, str):
        return casual(node)
    if isinstance(node, dict):
        return {k: walk_id(v) for k, v in node.items()}
    if isinstance(node, list):
        return [walk_id(v) for v in node]
    return node


def walk(node):
    """Find every "id" key and rewrite only its contents."""
    if isinstance(node, dict):
        return {k: (walk_id(v) if k == "id" else walk(v)) for k, v in node.items()}
    if isinstance(node, list):
        return [walk(v) for v in node]
    return node


def strip_id(node):
    if isinstance(node, dict):
        return {k: strip_id(v) for k, v in node.items() if k != "id"}
    if isinstance(node, list):
        return [strip_id(v) for v in node]
    return node


def load(path):
    raw = open(path, encoding="utf-8", newline="").read()
    return json.loads(raw), raw.endswith("\n")


slides, slides_nl = load(SLIDES)
quiz, quiz_nl = load(QUIZ)

new_slides = slides[:SUMMARY_COUNT] + walk(slides[SUMMARY_COUNT:])
new_quiz = walk(quiz)

# Checks: every pair matched, and nothing outside "id" changed.
missing = [old[:60] for old, n in used.items() if n == 0]
assert not missing, f"pairs not found: {missing}"
assert strip_id(new_slides) == strip_id(slides), "non-id slide text changed"
assert strip_id(new_quiz) == strip_id(quiz), "non-id quiz text changed"
assert new_slides[:SUMMARY_COUNT] == slides[:SUMMARY_COUNT]

for path, data, nl in ((SLIDES, new_slides, slides_nl), (QUIZ, new_quiz, quiz_nl)):
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(json.dumps(data, ensure_ascii=False, indent=2) + ("\n" if nl else ""))

print(f"ok: {len(PAIRS)} paragraph pairs used, non-id text unchanged")
