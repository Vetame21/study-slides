"""Chapter 3 – Selections. Source: the Java app's sections 3.2–3.16 (Liang), in the chat's teaching style.
Same format as ch09.py: tests are run in the JDK, quick checks are fill-ins (question, hint that asks back, answer)."""

CHAPTER = ("Chapter 3 · Selections", "Bab 3 · Percabangan")

SWITCH = "int x = 3, y = 4;\nswitch (x + 3) {\n  case 6:  y = 0;\n  case 7:  y = 1;\n  default: y += 1;\n}\nSystem.out.println(y);"


def QC(q, accept, hint, a, code=None, test=None):
    d = dict(q=q, accept=accept, hint=hint, a=a)
    if code: d["code"] = code
    if test: d["test"] = test
    return d


SLIDES = [
    # 3.2
    dict(tag="WHAT", title=("3.2 boolean and comparisons", "3.2 boolean sama perbandingan"), practice="I-17, I-18, I-21",
         body=("A decision needs a yes/no answer: a boolean, which is only true or false.\n"
               "Six comparison operators: <  <=  >  >=  ==  !=\n"
               "• equality is == (two =). = assigns. =<, =>, <> don't exist.\n"
               "• true/false are NOT 1/0: if (1) doesn't compile in Java.\n"
               "• ints compare exactly. doubles are approximate: 0.1 + 0.2 == 0.3 is false. "
               "Compare doubles with a tolerance: Math.abs(a - b) < 1E-14.",
               "Keputusan butuh jawaban ya/nggak: boolean, isinya cuma true atau false.\n"
               "Enam operator perbandingan: <  <=  >  >=  ==  !=\n"
               "• sama-dengan itu == (dua =). = itu buat ngisi. =<, =>, <> gak ada.\n"
               "• true/false BUKAN 1/0: if (1) gak bisa dikompilasi di Java.\n"
               "• int dibandingin pas. double itu kira-kira: 0.1 + 0.2 == 0.3 hasilnya false. "
               "Bandingin double pake toleransi: Math.abs(a - b) < 1E-14."),
         code="""int radius = 5;
radius < 0      // false
radius <= 5     // true
radius != 5     // false
boolean isAdult = age >= 18;   // a comparison can be stored""",
         tests=[dict(main="System.out.println(0.1 + 0.2 == 0.3);\nSystem.out.println(Math.abs(0.1 + 0.2 - 0.3) < 1E-14);\n"
                          "System.out.println(1 + 1 + 1 + 1 + 1 == 5);", expect="false\ntrue\ntrue\n"),
                dict(main='if (1) System.out.println("x");', expect="COMPILE_ERROR")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["true false"],
               ("radius is 5. Is 5 >= 5? Is 5 != 5?", "radius itu 5. 5 >= 5? 5 != 5?"),
               ("true false. 5 >= 5 is true (equal counts). 5 != 5 is false.", "true false. 5 >= 5 itu true (sama juga keitung). 5 != 5 itu false."),
               code='int radius = 5;\nSystem.out.println((radius >= 5) + " " + (radius != 5));',
               test=dict(main='int radius = 5;\nSystem.out.println((radius >= 5) + " " + (radius != 5));'))),

    # 3.3–3.4
    dict(tag="HOW", title=("3.3–3.4 if and if-else", "3.3–3.4 if sama if-else"),
         body=("• if (condition) { … }: the body runs only when the condition is true. The ( ) are required.\n"
               "• if-else: exactly ONE of the two branches runs.\n"
               "• two separate ifs are checked independently, so BOTH can run.\n"
               "{ } can be skipped for one statement, but keep them: adding a line later won't break anything.\n"
               "Shortest way to store a test: boolean even = number % 2 == 0;",
               "• if (kondisi) { … }: badannya jalan cuma kalau kondisinya true. ( ) wajib.\n"
               "• if-else: tepat SATU dari dua cabang yang jalan.\n"
               "• dua if terpisah dicek sendiri-sendiri, jadi DUA-DUANYA bisa jalan.\n"
               "{ } boleh gak ditulis kalau cuma satu statement, tapi tulis aja: nanti nambah baris gak bikin rusak.\n"
               "Cara paling singkat nyimpen hasil tes: boolean even = number % 2 == 0;"),
         code="""if (radius >= 0) {
  System.out.println("Area: " + radius * radius * 3.14159);
} else {
  System.out.println("Negative input");
}

if (number % 5 == 0) System.out.println("HiFive");   // two separate ifs:
if (number % 2 == 0) System.out.println("HiEven");   // both may print""",
         qc=QC(("number = 10. What does the HiFive / HiEven code print? (2 lines)", "number = 10. Kode HiFive / HiEven itu nge-print apa? (2 baris)"),
               ["HiFive\nHiEven"],
               ("They're two separate ifs, no else. Is 10 divisible by 5? By 2?", "Itu dua if terpisah, gak ada else. 10 habis dibagi 5? Dibagi 2?"),
               ("HiFive, then HiEven. Both conditions are true, and separate ifs don't skip each other.",
                "HiFive, terus HiEven. Dua kondisinya true, dan if terpisah gak saling ngelewatin."),
               test=dict(main='int number = 10;\nif (number % 5 == 0) System.out.println("HiFive");\nif (number % 2 == 0) System.out.println("HiEven");'))),

    # 3.5
    dict(tag="HOW", title=("3.5 Multi-way if: order matters", "3.5 if bertingkat: urutan ngaruh"), practice="I-14, I-19",
         body=("else if chains are tested top to bottom. The FIRST true condition wins, the rest are skipped.\n"
               "So put the strictest condition first. Later conditions don't need to repeat what earlier ones already ruled out.",
               "Rantai else if dicek dari atas ke bawah. Kondisi true PERTAMA yang menang, sisanya dilewatin.\n"
               "Jadi taruh kondisi yang paling ketat duluan. Kondisi berikutnya gak perlu ngulang yang udah disaring sebelumnya."),
         code="""if (score >= 90.0)      grade = 'A';
else if (score >= 80.0) grade = 'B';   // here score < 90 already
else if (score >= 70.0) grade = 'C';
else if (score >= 60.0) grade = 'D';
else                    grade = 'F';""",
         tests=[dict(main="double score = 85;\nchar grade;\nif (score >= 90.0) grade = 'A';\nelse if (score >= 80.0) grade = 'B';\n"
                          "else if (score >= 70.0) grade = 'C';\nelse if (score >= 60.0) grade = 'D';\nelse grade = 'F';\nSystem.out.println(grade);", expect="B\n")],
         qc=QC(("The order is flipped. score = 95. What does it print?", "Urutannya kebalik. score = 95. Nge-print apa?"),
               ["D"],
               ("Test from the top: is 95 >= 60? If yes, does Java even look at the next lines?",
                "Cek dari atas: 95 >= 60? Kalau iya, Java masih ngeliat baris berikutnya gak?"),
               ("D. 95 >= 60 is the first true condition, so D wins and the rest are skipped. Strictest first!",
                "D. 95 >= 60 itu kondisi true pertama, jadi D menang dan sisanya dilewatin. Yang paling ketat duluan!"),
               code='int score = 95;\nif (score >= 60) System.out.println("D");\nelse if (score >= 70) System.out.println("C");\n'
                    'else if (score >= 90) System.out.println("A");',
               test=dict(main='int score = 95;\nif (score >= 60) System.out.println("D");\nelse if (score >= 70) System.out.println("C");\n'
                         'else if (score >= 90) System.out.println("A");'))),

    # 3.6
    dict(tag="REMEMBER", title=("3.6 The dangling else", "3.6 else yang nyasar"),
         body=("An else belongs to the NEAREST if above it that has no else yet. Indentation means nothing to the compiler.\n"
               "To pair it with the outer if, use braces.",
               "else itu punya if TERDEKAT di atasnya yang belum punya else. Indentasi gak ada artinya buat compiler.\n"
               "Biar dia nempel ke if yang luar, pake kurung kurawal."),
         code="""int i = 1, j = 2, k = 3;
if (i > j)
  if (i > k)
    System.out.println("A");
else                          // looks like it belongs to if (i > j)…
  System.out.println("B");    // …but it belongs to if (i > k)
// prints NOTHING

if (i > j) {
  if (i > k) System.out.println("A");
} else
  System.out.println("B");    // with braces: prints B""",
         tests=[dict(main='int i = 1, j = 2, k = 3;\nif (i > j)\n  if (i > k)\n    System.out.println("A");\nelse\n  System.out.println("B");\n'
                          'System.out.println("end");', expect="end\n"),
                dict(main='int i = 1, j = 2, k = 3;\nif (i > j) {\n  if (i > k) System.out.println("A");\n} else\n  System.out.println("B");', expect="B\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["B"],
               ("x > 0 is true, so go inside. The else belongs to if (y > 0). Is y > 0? Then follow the else.",
                "x > 0 itu true, jadi masuk. else-nya punya if (y > 0). y > 0 gak? Terus ikutin else-nya."),
               ("B. The else pairs with if (y > 0). y > 0 is false, so the else runs: z > 0 is true → B.",
                "B. else-nya pasangan if (y > 0). y > 0 false, jadi else-nya jalan: z > 0 true → B."),
               code='int x = 1, y = -1, z = 1;\nif (x > 0)\n  if (y > 0)\n    System.out.println("A");\nelse if (z > 0)\n  System.out.println("B");',
               test=dict(main='int x = 1, y = -1, z = 1;\nif (x > 0)\n  if (y > 0)\n    System.out.println("A");\nelse if (z > 0)\n  System.out.println("B");'))),

    dict(tag="REMEMBER", title=("3.6 Common if mistakes", "3.6 Salah yang sering di if"),
         body=("• a ; right after the condition: if (x > 0);  The body is an empty statement, so the block below ALWAYS runs. "
               "It compiles: it's a logic error.\n"
               "• = instead of ==: if (even = true) compiles and is always true. With an int, if (x = 5) doesn't compile.\n"
               "• if (isPrime == true) works, but if (isPrime) is better. Negation: if (!isPrime).\n"
               "• no ( ): if x > 5 doesn't compile.",
               "• ; langsung abis kondisi: if (x > 0);  Badannya statement kosong, jadi blok di bawahnya SELALU jalan. "
               "Bisa dikompilasi: ini logic error.\n"
               "• = bukannya ==: if (even = true) bisa dikompilasi dan selalu true. Kalau int, if (x = 5) gak bisa dikompilasi.\n"
               "• if (isPrime == true) jalan, tapi if (isPrime) lebih bagus. Kebalikannya: if (!isPrime).\n"
               "• gak pake ( ): if x > 5 gak bisa dikompilasi."),
         tests=[dict(main='boolean even = false;\nif (even = true) System.out.println("It is even");', expect="It is even\n"),
                dict(main='int x = 1;\nif (x = 5) System.out.println("five");', expect="COMPILE_ERROR"),
                dict(main='int x = 1;\nif x > 5 System.out.println("big");', expect="COMPILE_ERROR")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["positive"],
               ("Look right after the ). What's the body of this if?", "Liat persis abis ). Badan if ini apa?"),
               ("positive. The ; ends the if with an empty body, so the println is just the next statement and always runs.",
                "positive. ; nutup if-nya dengan badan kosong, jadi println itu cuma statement berikutnya dan selalu jalan."),
               code='int x = -3;\nif (x > 0);\n  System.out.println("positive");',
               test=dict(main='int x = -3;\nif (x > 0);\n  System.out.println("positive");'))),

    # 3.7
    dict(tag="HOW", title=("3.7 Random numbers", "3.7 Angka acak"),
         body=("Math.random() gives a double with 0.0 <= r < 1.0 (0.0 can come out, 1.0 never).\n"
               "Multiply, then cast to int (the cast cuts the decimals):\n"
               "a + (int)(Math.random() * b)  gives a … a + b - 1  (b different values)",
               "Math.random() ngasih double dengan 0.0 <= r < 1.0 (0.0 bisa keluar, 1.0 gak pernah).\n"
               "Kaliin, terus cast ke int (cast-nya motong desimal):\n"
               "a + (int)(Math.random() * b)  ngasih a … a + b - 1  (b nilai yang beda)"),
         code="""(int)(Math.random() * 10)        // 0 … 9
(int)(Math.random() * 6) + 1     // 1 … 6, a die
(int)Math.random() * 4           // ALWAYS 0 ! the cast hits Math.random() first → 0 * 4
(int)(Math.random() * 4)         // 0 … 3""",
         tests=[dict(main="boolean allZero = true;\nfor (int i = 0; i < 1000; i++) if ((int)Math.random() * 4 != 0) allZero = false;\n"
                          "int lo = 100, hi = 0;\nfor (int i = 0; i < 100000; i++) {\n  int r = 50 + (int)(Math.random() * 50);\n"
                          "  lo = Math.min(lo, r); hi = Math.max(hi, r);\n}\nSystem.out.println(allZero + \" \" + lo + \" \" + hi);",
                     expect="true 50 99\n")],
         qc=QC(("50 + (int)(Math.random() * 50)   What are the smallest and the biggest values it can give?",
                "50 + (int)(Math.random() * 50)   Nilai paling kecil sama paling gede yang bisa keluar berapa?"),
               ["50 99", "50 and 99", "50-99", "50 - 99", "50..99", "50 to 99", "50, 99"],
               ("(int)(Math.random() * 50) gives 0 up to 49. Now add 50 to both ends.",
                "(int)(Math.random() * 50) ngasih 0 sampe 49. Sekarang tambahin 50 ke dua ujungnya."),
               ("50 and 99. The random part is 0 … 49, plus 50. 100 is impossible because Math.random() never reaches 1.0.",
                "50 sama 99. Bagian acaknya 0 … 49, ditambah 50. 100 gak mungkin karena Math.random() gak pernah nyampe 1.0."))),

    # 3.8–3.9
    dict(tag="HOW", title=("3.8–3.9 BMI, tax and System.exit", "3.8–3.9 BMI, pajak sama System.exit"),
         body=("BMI = weight / (height × height). A multi-way if where each step only needs an UPPER bound, "
               "because the lower bound was already ruled out.\n"
               "Tax: pick the filing status with if/else if, compute the brackets inside, and catch a bad status in the last else.\n"
               "System.exit(code) ends the program right away. 0 = normal end, anything else = an error.",
               "BMI = berat / (tinggi × tinggi). if bertingkat yang tiap langkahnya cuma butuh batas ATAS, "
               "karena batas bawahnya udah disaring duluan.\n"
               "Pajak: pilih status pake if/else if, hitung bracket-nya di dalem, terus tangkep status ngaco di else terakhir.\n"
               "System.exit(kode) langsung ngakhirin program. 0 = selesai normal, selain itu = error."),
         code="""if (bmi < 18.5)      System.out.println("Underweight");
else if (bmi < 25)   System.out.println("Normal");
else if (bmi < 30)   System.out.println("Overweight");
else                 System.out.println("Obese");

else {
  System.out.println("Error: invalid status");
  System.exit(1);    // stop, with an error code
}""",
         tests=[dict(main='double weight = 70, height = 1.75;\ndouble bmi = weight / (height * height);\nif (bmi < 18.5) System.out.println("Underweight");\n'
                          'else if (bmi < 25) System.out.println("Normal");\nelse if (bmi < 30) System.out.println("Overweight");\nelse System.out.println("Obese");',
                     expect="Normal\n"),
                dict(main='System.out.println("before");\nSystem.exit(0);\nSystem.out.println("after");', expect="before\n")],
         qc=QC(("Which number do you pass to System.exit(…) for a NORMAL end?", "Angka berapa yang dioper ke System.exit(…) buat selesai NORMAL?"),
               ["0"],
               ("Any non-zero number means something went wrong. So normal is…", "Angka selain nol artinya ada yang salah. Jadi normal itu…"),
               ("0. System.exit(0) = normal end, System.exit(1) = error.", "0. System.exit(0) = selesai normal, System.exit(1) = error."))),

    # 3.10
    dict(tag="HOW", title=("3.10 Logical operators and XOR", "3.10 Operator logika sama XOR"), practice="I-1, IV-3",
         body=("• !  NOT: flips the value\n"
               "• && AND: true only if BOTH are true\n"
               "• || OR: true if AT LEAST ONE is true\n"
               "• ^  XOR: true if they're DIFFERENT (exactly one is true)",
               "• !  NOT: ngebalik nilainya\n"
               "• && AND: true cuma kalau DUA-DUANYA true\n"
               "• || OR: true kalau MINIMAL SATU true\n"
               "• ^  XOR: true kalau dua-duanya BEDA (persis satu yang true)"),
         code="""p1  p2  │ p1 && p2   p1 || p2   p1 ^ p2
T   T   │    T          T          F
T   F   │    F          T          T
F   T   │    F          T          T
F   F   │    F          F          F""",
         tests=[dict(main='int number = 6;\nSystem.out.println(((number % 2 == 0) && (number % 3 == 0)) + " " + ((number % 2 == 0) || (number % 3 == 0)) + " "\n'
                          '  + ((number % 2 == 0) ^ (number % 3 == 0)));', expect="true true false\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["true"],
               ("Is 9 divisible by 2? By 3? XOR is true when exactly one of them is.",
                "9 habis dibagi 2? Dibagi 3? XOR true kalau persis satu yang iya."),
               ("true. 9 % 2 == 0 is false, 9 % 3 == 0 is true. Different → XOR is true.",
                "true. 9 % 2 == 0 false, 9 % 3 == 0 true. Beda → XOR true."),
               code="int n = 9;\nSystem.out.println((n % 2 == 0) ^ (n % 3 == 0));",
               test=dict(main="int n = 9;\nSystem.out.println((n % 2 == 0) ^ (n % 3 == 0));"))),

    dict(tag="REMEMBER", title=("3.10 Ranges and De Morgan", "3.10 Range sama De Morgan"),
         body=("Math's -10 < x < 0 doesn't work: -10 < x becomes a boolean, and a boolean can't be compared with 0.\n"
               "Write (-10 < x) && (x < 0).\n"
               "De Morgan's laws (flip the operator and NOT each side):\n"
               "• !(a && b) = !a || !b\n"
               "• !(a || b) = !a && !b\n"
               "So x != y is the same as !(x == y).",
               "-10 < x < 0 ala matematika gak jalan: -10 < x jadi boolean, dan boolean gak bisa dibandingin sama 0.\n"
               "Tulis (-10 < x) && (x < 0).\n"
               "Hukum De Morgan (balik operatornya terus NOT tiap sisi):\n"
               "• !(a && b) = !a || !b\n"
               "• !(a || b) = !a && !b\n"
               "Jadi x != y itu sama aja kayak !(x == y)."),
         tests=[dict(main="int x = -5;\nboolean b = -10 < x < 0;", expect="COMPILE_ERROR"),
                dict(main="int x = -5;\nSystem.out.println((-10 < x) && (x < 0));", expect="true\n")],
         qc=QC(("Rewrite  !(a && b)  without brackets, using De Morgan.", "Tulis ulang  !(a && b)  tanpa kurung, pake De Morgan."),
               ["!a || !b", "!a||!b", "(!a) || (!b)"],
               ("NOT goes onto each side, and && turns into…?", "NOT pindah ke tiap sisi, terus && berubah jadi…?"),
               ("!a || !b. \"Not both\" means \"at least one is not\".", "!a || !b. \"Gak dua-duanya\" artinya \"minimal satu yang nggak\"."))),

    dict(tag="HOW", title=("3.10 Short-circuit && and ||", "3.10 Short-circuit && sama ||"),
         body=("&& and || stop as soon as the answer is known:\n"
               "• false && … is false → the right side is NOT evaluated\n"
               "• true || … is true → the right side is NOT evaluated\n"
               "Single & and | always evaluate both sides.\n"
               "Use it as a guard: if (y != 0 && x / y > 1) never divides by zero.",
               "&& sama || berhenti begitu jawabannya udah ketauan:\n"
               "• false && … pasti false → sisi kanan GAK dihitung\n"
               "• true || … pasti true → sisi kanan GAK dihitung\n"
               "& sama | tunggal selalu ngitung dua sisinya.\n"
               "Pake buat jaga-jaga: if (y != 0 && x / y > 1) gak bakal pernah bagi nol."),
         code="""int x = 10, y = 10;
boolean b1 = (y > 10) && (x-- > 10);   // left false → x-- skipped, x stays 10
boolean b2 = (y >= 10) || (x++ > 10);  // left true  → x++ skipped, x stays 10

int z = 1;
boolean b3 = (z > 1) & (z++ < 10);     // & runs both sides → z becomes 2""",
         tests=[dict(main="int x = 10, y = 10;\nboolean b1 = (y > 10) && (x-- > 10);\nboolean b2 = (y >= 10) || (x++ > 10);\nint z = 1;\n"
                          'boolean b3 = (z > 1) & (z++ < 10);\nSystem.out.println(x + " " + z);', expect="10 2\n"),
                dict(main="int x = 5, y = 0;\nif (y != 0 & x / y > 1) { }", expect="EXC:ArithmeticException")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["10"],
               ("Is x < 5? If the left side of && is false, does Java still run x++?",
                "x < 5 gak? Kalau sisi kiri && false, Java masih jalanin x++ gak?"),
               ("10. x < 5 is false, so && skips the right side and x++ never happens.",
                "10. x < 5 itu false, jadi && ngelewatin sisi kanan dan x++ gak pernah kejadian."),
               code="int x = 10;\nboolean b = (x < 5) && (x++ > 0);\nSystem.out.println(x);",
               test=dict(main="int x = 10;\nboolean b = (x < 5) && (x++ > 0);\nSystem.out.println(x);"))),

    # 3.11–3.12
    dict(tag="HOW", title=("3.11–3.12 Leap year and lottery", "3.11–3.12 Tahun kabisat sama lotre"),
         body=("Leap year: divisible by 4 but not by 100, OR divisible by 400.\n"
               "Lottery: split a two-digit number into digits with / 10 (tens) and % 10 (ones), "
               "then check the strictest prize first: exact match, then reversed digits, then one matching digit.",
               "Tahun kabisat: habis dibagi 4 tapi gak habis dibagi 100, ATAU habis dibagi 400.\n"
               "Lotre: pecah angka dua digit pake / 10 (puluhan) sama % 10 (satuan), "
               "terus cek hadiah yang paling ketat duluan: persis sama, terus digit kebalik, terus satu digit cocok."),
         code="""boolean isLeapYear = (year % 4 == 0 && year % 100 != 0) || (year % 400 == 0);
// 2000 → true   1900 → false   2024 → true   2023 → false

int lottery = 73;
int digit1 = lottery / 10;   // 7
int digit2 = lottery % 10;   // 3""",
         tests=[dict(main='for (int year : new int[]{2000, 1900, 2024, 2023})\n'
                          '  System.out.print(((year % 4 == 0 && year % 100 != 0) || (year % 400 == 0)) + " ");\nSystem.out.println();',
                     expect="true false true false \n")],
         qc=QC(("Is 2100 a leap year? (true / false)", "2100 tahun kabisat gak? (true / false)"),
               (["false", "no"], ["false", "nggak", "bukan", "tidak", "no"]),
               ("2100 is divisible by 4 and by 100. Is it divisible by 400?", "2100 habis dibagi 4 dan dibagi 100. Habis dibagi 400 gak?"),
               ("false. It's divisible by 100 and not by 400, so neither side of the || is true.",
                "false. Dia habis dibagi 100 dan gak habis dibagi 400, jadi gak ada sisi || yang true."),
               test=dict(main="int year = 2100;\nSystem.out.println((year % 4 == 0 && year % 100 != 0) || (year % 400 == 0));"))),

    # 3.13
    dict(tag="HOW", title=("3.13 switch and fall-through", "3.13 switch sama fall-through"), practice="I-8, I-36",
         body=("switch compares ONE value with constant cases.\n"
               "• the value: byte, short, int, char or String. NOT long, float, double or boolean.\n"
               "• case values: constants, same type, no duplicates. default is optional.\n"
               "• once a case matches, EVERYTHING below runs until a break (or the end). Forgetting break = fall-through.\n"
               "Fall-through on purpose groups cases: case 1: case 2: … case 5: → weekday.",
               "switch ngebandingin SATU nilai sama case-case konstanta.\n"
               "• nilainya: byte, short, int, char atau String. BUKAN long, float, double atau boolean.\n"
               "• nilai case: konstanta, tipe sama, gak boleh dobel. default boleh gak ada.\n"
               "• begitu ada case yang cocok, SEMUA yang di bawahnya jalan sampe ketemu break (atau akhir). Lupa break = fall-through.\n"
               "Fall-through yang disengaja bisa ngelompokin case: case 1: case 2: … case 5: → hari kerja."),
         trace=dict(
             code=SWITCH,
             steps=[(1, [["x", "3"], ["y", "4"]], "", "x + 3 = 6.", "x + 3 = 6."),
                    (3, [["x", "3"], ["y", "0"]], "", "case 6 matches: y = 0. No break…", "case 6 cocok: y = 0. Gak ada break…"),
                    (4, [["x", "3"], ["y", "1"]], "", "…so it FALLS THROUGH into case 7, even though 6 ≠ 7: y = 1.",
                     "…jadi dia JATUH ke case 7, walaupun 6 ≠ 7: y = 1."),
                    (5, [["x", "3"], ["y", "2"]], "", "Still no break: default runs too. y += 1 → 2.", "Masih gak ada break: default ikut jalan. y += 1 → 2."),
                    (7, [["x", "3"], ["y", "2"]], "2\n", "Without the breaks, all three lines ran.", "Tanpa break, tiga barisnya jalan semua.")],
             test=dict(main=SWITCH)),
         tests=[dict(main="double d = 1;\nswitch (d) { case 1: break; }", expect="COMPILE_ERROR")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["bc"],
               ("k = 2 jumps to case 2. Then keep going down until you hit a break.",
                "k = 2 loncat ke case 2. Terus lanjut ke bawah sampe ketemu break."),
               ("bc. It starts at case 2 (b), falls into case 3 (c), then the break stops it before default.",
                "bc. Mulai di case 2 (b), jatuh ke case 3 (c), terus break-nya nahan sebelum default."),
               code='int k = 2;\nswitch (k) {\n  case 1: System.out.print("a");\n  case 2: System.out.print("b");\n'
                    '  case 3: System.out.print("c"); break;\n  default: System.out.print("d");\n}',
               test=dict(main='int k = 2;\nswitch (k) {\n  case 1: System.out.print("a");\n  case 2: System.out.print("b");\n'
                         '  case 3: System.out.print("c"); break;\n  default: System.out.print("d");\n}\nSystem.out.println();'))),

    # 3.14
    dict(tag="HOW", title=("3.14 The conditional operator ? :", "3.14 Operator kondisional ? :"), practice="I-24, II-2",
         body=("condition ? value1 : value2  →  value1 if the condition is true, otherwise value2.\n"
               "It's an EXPRESSION (it has a value), unlike if. The only operator with 3 operands.\n"
               "• y = (x > 0) ? 1 : -1;  is  if (x > 0) y = 1; else y = -1;\n"
               "• it can be nested: x > 10 ? \"big\" : x > 3 ? \"medium\" : \"small\"\n"
               "• mixed int and double → the result is a double",
               "kondisi ? nilai1 : nilai2  →  nilai1 kalau kondisinya true, kalau nggak nilai2.\n"
               "Dia EKSPRESI (punya nilai), beda sama if. Satu-satunya operator yang punya 3 operand.\n"
               "• y = (x > 0) ? 1 : -1;  sama dengan  if (x > 0) y = 1; else y = -1;\n"
               "• bisa ditumpuk: x > 10 ? \"big\" : x > 3 ? \"medium\" : \"small\"\n"
               "• campur int sama double → hasilnya double"),
         tests=[dict(main='int x = 5;\nSystem.out.println(x > 10 ? "big" : x > 3 ? "medium" : "small");\nint num = 7;\n'
                          'System.out.println((num % 2 == 0) ? num + " is even" : num + " is odd");', expect="medium\n7 is odd\n")],
         explain=("⚠️ Storing a boolean? Skip both if and ? : — even = number % 2 == 0; is best.",
                  "⚠️ Mau nyimpen boolean? Gak usah if atau ? : — even = number % 2 == 0; itu yang paling bagus."),
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["1.0"],
               ("The condition is true, so the value is 1… but the other choice is a double. What type is the whole expression?",
                "Kondisinya true, jadi nilainya 1… tapi pilihan satunya double. Tipe seluruh ekspresinya apa?"),
               ("1.0. One side is a double, so the result is promoted to double, even though the int side was picked.",
                "1.0. Satu sisinya double, jadi hasilnya dinaikin ke double, walaupun yang kepilih sisi int."),
               code="System.out.println(true ? 1 : 2.0);",
               test=dict(main="System.out.println(true ? 1 : 2.0);"))),

    # 3.15
    dict(tag="REMEMBER", title=("3.15 Precedence and associativity", "3.15 Urutan operator sama asosiativitas"),
         body=("Highest to lowest:\n"
               "x++ x--  →  ++x --x unary + -  →  (cast)  →  !  →  * / %  →  + -  →  < <= > >=  →  == !=  →  ^  →  &&  →  ||  →  = += -= …\n"
               "For logic: ! before ^ before && before ||. Math and comparisons come before all of them.\n"
               "Same level: left to right, EXCEPT assignments, which go right to left: a = b += c = 5 is a = (b += (c = 5)).\n"
               "When unsure, add brackets.",
               "Dari paling tinggi ke paling rendah:\n"
               "x++ x--  →  ++x --x unary + -  →  (cast)  →  !  →  * / %  →  + -  →  < <= > >=  →  == !=  →  ^  →  &&  →  ||  →  = += -= …\n"
               "Buat logika: ! sebelum ^ sebelum && sebelum ||. Hitungan sama perbandingan dateng sebelum semuanya.\n"
               "Level sama: kiri ke kanan, KECUALI assignment, yang kanan ke kiri: a = b += c = 5 itu a = (b += (c = 5)).\n"
               "Kalau ragu, tambahin kurung."),
         tests=[dict(main="System.out.println(true || true && false);\nSystem.out.println(3 + 4 * 4 > 5 * (4 + 3) - 1);\nint x = 1;\nint y = x = x + 1;\n"
                          "System.out.println(y);", expect="true\nfalse\n2\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["false"],
               ("Order: ! first, then &&, then ||. So it's false || (true && (!true)).",
                "Urutannya: ! duluan, terus &&, terus ||. Jadi false || (true && (!true))."),
               ("false. !true = false, true && false = false, false || false = false.",
                "false. !true = false, true && false = false, false || false = false."),
               code="System.out.println(false || true && !true);",
               test=dict(main="System.out.println(false || true && !true);"))),
]
