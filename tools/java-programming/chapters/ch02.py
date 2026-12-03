"""Chapter 2 – Elementary Programming. Source: the Java app's sections 2.1–2.13 (Liang), in the chat's teaching style.
Same format as ch09.py: tests are run in the JDK, quick checks are fill-ins (question, hint that asks back, answer)."""

CHAPTER = ("Chapter 2 · Elementary Programming", "Bab 2 · Dasar Pemrograman")

SCAN = "import java.util.Scanner;"

AREA = ('double radius;\ndouble area;\nradius = 20;\narea = radius * radius * 3.14159;\n'
        'System.out.println("The area for the circle of radius " + radius + " is " + area);')

CHANGE = ("int remaining = 1156;            // $11.56 in cents\nint dollars = remaining / 100;\nremaining %= 100;\n"
          "int quarters = remaining / 25;\nremaining %= 25;\nint dimes = remaining / 10;\nremaining %= 10;\n"
          "int nickels = remaining / 5;\nremaining %= 5;\n"
          'System.out.println(dollars + " " + quarters + " " + dimes + " " + nickels + " " + remaining);')


def QC(q, accept, hint, a, code=None, test=None):
    d = dict(q=q, accept=accept, hint=hint, a=a)
    if code: d["code"] = code
    if test: d["test"] = test
    return d


SLIDES = [
    # 2.1
    dict(tag="HOW", title=("2.1 Your first calculation", "2.1 Hitungan pertama lu"),
         body=("Most programs go: declare variables → give them values → compute → print.\n"
               "A declaration reserves memory. The variable has no value until you assign one.\n"
               "+ with a String glues text and values together. \"area\" (in quotes) is the word area. "
               "area (no quotes) is the variable's value.",
               "Kebanyakan program alurnya: deklarasi variabel → kasih nilai → hitung → print.\n"
               "Deklarasi itu nyiapin tempat di memori. Variabelnya belum punya nilai sampe lu isi.\n"
               "+ sama String nyambungin teks sama nilai. \"area\" (pake kutip) itu kata area. "
               "area (tanpa kutip) itu nilai variabelnya."),
         trace=dict(
             code=AREA,
             steps=[(1, [["radius", "(no value)"]], "", "Memory is reserved for a double named radius. No value yet.",
                     "Memori disiapin buat double namanya radius. Belum ada nilainya."),
                    (2, [["radius", "(no value)"], ["area", "(no value)"]], "", "Same for area.", "Sama buat area."),
                    (3, [["radius", "20.0"], ["area", "(no value)"]], "", "radius gets 20. It's a double, so it's stored as 20.0.",
                     "radius diisi 20. Tipenya double, jadi disimpen jadi 20.0."),
                    (4, [["radius", "20.0"], ["area", "1256.636"]], "", "20.0 × 20.0 × 3.14159 is computed, then stored in area.",
                     "20.0 × 20.0 × 3.14159 dihitung, terus disimpen di area."),
                    (5, [["radius", "20.0"], ["area", "1256.636"]], "The area for the circle of radius 20.0 is 1256.636\n",
                     "+ glues the text and the two values into one String.", "+ nyambungin teks sama dua nilai itu jadi satu String.")],
             test=dict(main=AREA)),
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["area3.5"],
               ("The first print has quotes, the second doesn't. And print adds no space or new line…",
                "print pertama pake kutip, yang kedua nggak. Terus print gak nambahin spasi atau baris baru…"),
               ("area3.5. \"area\" prints the word, area prints the value 3.5, with nothing in between.",
                "area3.5. \"area\" nge-print katanya, area nge-print nilainya 3.5, tanpa apa-apa di tengahnya."),
               code='double area = 3.5;\nSystem.out.print("area");\nSystem.out.print(area);',
               test=dict(main='double area = 3.5;\nSystem.out.print("area");\nSystem.out.print(area);\nSystem.out.println();'))),

    # 2.2
    dict(tag="HOW", title=("2.2 Reading input with Scanner", "2.2 Baca input pake Scanner"),
         body=("1. import java.util.Scanner;  (or import java.util.*;, same speed)\n"
               "2. Scanner input = new Scanner(System.in);  ONE Scanner for the whole program\n"
               "3. call the method for the type: nextInt(), nextDouble(), nextLong(), next() (one word)…\n"
               "The numbers can be split by spaces or Enter. Typing 3.5 when nextInt() waits → InputMismatchException.",
               "1. import java.util.Scanner;  (atau import java.util.*;, kecepatannya sama)\n"
               "2. Scanner input = new Scanner(System.in);  SATU Scanner buat seluruh program\n"
               "3. panggil method sesuai tipenya: nextInt(), nextDouble(), nextLong(), next() (satu kata)…\n"
               "Angkanya boleh dipisah spasi atau Enter. Ngetik 3.5 pas nextInt() lagi nunggu → InputMismatchException."),
         code="""import java.util.Scanner;

Scanner input = new Scanner(System.in);
System.out.print("Enter three numbers: ");
double n1 = input.nextDouble();
double n2 = input.nextDouble();
double n3 = input.nextDouble();
System.out.println((n1 + n2 + n3) / 3);
// type: 1 2 3   →   2.0""",
         tests=[dict(imports=SCAN, stdin="1 2\n3\n", main="Scanner input = new Scanner(System.in);\ndouble n1 = input.nextDouble();\n"
                     "double n2 = input.nextDouble();\ndouble n3 = input.nextDouble();\nSystem.out.println((n1 + n2 + n3) / 3);", expect="2.0\n"),
                dict(imports=SCAN, stdin="3.5\n", main="new Scanner(System.in).nextInt();", expect="EXC:InputMismatchException")],
         qc=QC(("The program calls input.nextInt() and the user types 3.5. Which exception happens?",
                "Program-nya manggil input.nextInt() terus user ngetik 3.5. Exception apa yang muncul?"),
               ["InputMismatchException", "java.util.InputMismatchException"],
               ("nextInt wants an int and got something else: the input doesn't MATCH…",
                "nextInt mau int tapi dapetnya yang lain: input-nya gak COCOK (mismatch)…"),
               ("InputMismatchException. 3.5 isn't an int.", "InputMismatchException. 3.5 bukan int."))),

    # 2.3
    dict(tag="REMEMBER", title=("2.3 Identifiers", "2.3 Identifier"),
         body=("An identifier is a name for a variable, constant, method or class.\n"
               "• letters, digits, _ and $ only\n"
               "• must NOT start with a digit\n"
               "• can't be a keyword (class, int, public…) or true, false, null\n"
               "• any length, and case-sensitive: radius ≠ Radius",
               "Identifier itu nama buat variabel, konstanta, method atau class.\n"
               "• cuma huruf, angka, _ sama $\n"
               "• GAK boleh diawali angka\n"
               "• gak boleh keyword (class, int, public…) atau true, false, null\n"
               "• panjangnya bebas, dan huruf besar/kecil ngaruh: radius ≠ Radius"),
         code="""valid:     $343   _x   radius   area2
invalid:   9X        (starts with a digit)
           class     (keyword)
           my-var    (- isn't allowed)
           a b       (no spaces)""",
         tests=[dict(main="int $343 = 1, _x = 2, area2 = 3;\nSystem.out.println($343 + _x + area2);", expect="6\n"),
                dict(main="int 9X = 1;", expect="COMPILE_ERROR"),
                dict(main="int class = 1;", expect="COMPILE_ERROR"),
                dict(main="int my-var = 1;", expect="COMPILE_ERROR")],
         qc=QC(("Only one of these is a valid identifier:  9X   my-var   $343   class.  Which?",
                "Cuma satu yang identifier valid:  9X   my-var   $343   class.  Yang mana?"),
               ["$343"],
               ("Cross out: the one starting with a digit, the one with -, and the keyword.",
                "Coret: yang diawali angka, yang ada -, sama yang keyword."),
               ("$343. It starts with $, which is allowed. 9X starts with a digit, my-var has -, class is a keyword.",
                "$343. Diawali $, itu boleh. 9X diawali angka, my-var ada -, class itu keyword."))),

    # 2.4
    dict(tag="HOW", title=("2.4 Variables and assignment", "2.4 Variabel sama assignment"),
         body=("A variable is a named spot in memory that holds a value of one type. The value can change.\n"
               "• = assigns: the right side is computed, then stored in the variable on the left. 1 = x; is an error.\n"
               "• int length, width;  declares two (write the type once)\n"
               "• i = j = k = 1;  works, it goes right to left\n"
               "• a variable must be declared AND given a value before you read it",
               "Variabel itu tempat bernama di memori yang nyimpen nilai satu tipe. Nilainya bisa berubah.\n"
               "• = buat ngisi: sisi kanan dihitung, terus disimpen di variabel kiri. 1 = x; itu error.\n"
               "• int length, width;  ngedeklarasiin dua (tipenya ditulis sekali)\n"
               "• i = j = k = 1;  boleh, jalannya dari kanan ke kiri\n"
               "• variabel harus dideklarasiin DAN dikasih nilai sebelum dibaca"),
         code="""int x;                 // declare
x = 1;                 // assign
double d = 1.4;        // both at once
int length, width;     // ✅ two ints
int a, int b;          // ❌
System.out.println(x = 5);   // 5 (an assignment has a value)""",
         tests=[dict(main="int x;\nx = 1;\nSystem.out.println(x = 5);", expect="5\n"),
                dict(main="int a, int b;", expect="COMPILE_ERROR"),
                dict(main="int x = 1;\n1 = x;", expect="COMPILE_ERROR"),
                dict(main="double interestRate = 0.05;\ndouble interest = interestrate * 45;", expect="COMPILE_ERROR")],
         explain=("⚠️ Java is case-sensitive: if you declared interestRate, then interestrate is an undeclared variable → compile error.",
                  "⚠️ Java ngebedain huruf besar/kecil: kalau yang dideklarasiin interestRate, berarti interestrate itu variabel yang gak ada → compile error."),
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["15"],
               ("k = 5 happens first, then j gets that, then i. So what's in each one?",
                "k = 5 duluan, terus j dapet nilai itu, terus i. Jadi isi masing-masing berapa?"),
               ("15. Right to left: k = 5, j = 5, i = 5, and 5 + 5 + 5 = 15.", "15. Dari kanan ke kiri: k = 5, j = 5, i = 5, terus 5 + 5 + 5 = 15."),
               code="int i, j, k;\ni = j = k = 5;\nSystem.out.println(i + j + k);",
               test=dict(main="int i, j, k;\ni = j = k = 5;\nSystem.out.println(i + j + k);"))),

    # 2.5
    dict(tag="REMEMBER", title=("2.5 Constants and naming conventions", "2.5 Konstanta sama aturan penamaan"),
         body=("final makes a named constant: its value can't change once set. final double PI = 3.14159;\n"
               "Why: no repeated magic numbers, change it in one place, easier to read.\n"
               "Conventions (the compiler doesn't care, the exam does):",
               "final bikin konstanta bernama: nilainya gak bisa diubah lagi. final double PI = 3.14159;\n"
               "Kenapa: gak ada angka ajaib yang diulang-ulang, ngubahnya di satu tempat, lebih gampang dibaca.\n"
               "Aturan penamaan (compiler gak peduli, ujian peduli):"),
         code="""what                  style                     example
variables, methods    camelCase                 radius, computeArea
classes               EachWordCapitalized       ComputeArea
constants             ALL_CAPS_WITH_UNDERSCORE  PI, MAX_VALUE""",
         tests=[dict(main="final double PI = 3.14159;\nPI = 3.0;", expect="COMPILE_ERROR")],
         qc=QC(("By convention, which name is a constant:  MaxValue,  maxValue  or  MAX_VALUE?",
                "Menurut aturan penamaan, nama mana yang konstanta:  MaxValue,  maxValue  atau  MAX_VALUE?"),
               ["MAX_VALUE"],
               ("One of them looks like a class, one like a variable. Constants are written how?",
                "Satu kayak nama class, satu kayak nama variabel. Konstanta ditulisnya gimana?"),
               ("MAX_VALUE. MaxValue would be a class name, maxValue a variable or method.",
                "MAX_VALUE. MaxValue itu nama class, maxValue nama variabel atau method."))),

    # 2.6
    dict(tag="HOW", title=("2.6 Number types, / and %", "2.6 Tipe angka, / sama %"), practice="I-16, I-20",
         body=("byte (1 byte) < short (2) < int (4) < long (8) < float (4) < double (8).  double is the most precise.\n"
               "• int / int gives an int: the fraction is CUT OFF, not rounded. 5 / 2 = 2, -7 / 2 = -3. "
               "With a decimal on either side: 5.0 / 2 = 2.5.\n"
               "• % is the remainder. Its sign follows the LEFT number: -24 % 5 = -4, 24 % -5 = 4.\n"
               "• int ÷ 0 → ArithmeticException.  5.0 / 0 = Infinity,  0.0 / 0 = NaN.",
               "byte (1 byte) < short (2) < int (4) < long (8) < float (4) < double (8).  double paling presisi.\n"
               "• int / int hasilnya int: desimalnya DIPOTONG, bukan dibulatin. 5 / 2 = 2, -7 / 2 = -3. "
               "Kalau salah satunya desimal: 5.0 / 2 = 2.5.\n"
               "• % itu sisa bagi. Tandanya ngikutin angka KIRI: -24 % 5 = -4, 24 % -5 = 4.\n"
               "• int ÷ 0 → ArithmeticException.  5.0 / 0 = Infinity,  0.0 / 0 = NaN."),
         code="""type     size      range
byte     1 byte    -128 … 127
short    2 bytes   -32768 … 32767
int      4 bytes   about ±2.1 billion
long     8 bytes   about ±9.2 × 10^18
float    4 bytes   ~7 digits
double   8 bytes   ~15 digits

(6 + 10) % 7 = 2  → Saturday (6) + 10 days = Tuesday (2)""",
         tests=[dict(main='System.out.println(5 / 2 + " " + -7 / 2 + " " + 5.0 / 2);\nSystem.out.println(-24 % 5 + " " + 24 % -5 + " " + (6 + 10) % 7);\n'
                          'System.out.println(5.0 / 0 + " " + 0.0 / 0);', expect="2 -3 2.5\n-4 4 2\nInfinity NaN\n"),
                dict(main="int z = 0;\nSystem.out.println(5 % z);", expect="EXC:ArithmeticException")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["-3 -1"],
               ("int division cuts toward zero: -3.5 → ? The remainder takes the sign of the left number (-7).",
                "Pembagian int motong ke arah nol: -3.5 → ? Sisanya ngikutin tanda angka kiri (-7)."),
               ("-3 -1. -7 / 2 = -3.5 cut to -3. -7 = 2 × (-3) + (-1), so the remainder is -1.",
                "-3 -1. -7 / 2 = -3.5 dipotong jadi -3. -7 = 2 × (-3) + (-1), jadi sisanya -1."),
               code='System.out.println(-7 / 2 + " " + -7 % 2);',
               test=dict(main='System.out.println(-7 / 2 + " " + -7 % 2);'))),

    dict(tag="REMEMBER", title=("2.6 Math.pow and round-off", "2.6 Math.pow sama pembulatan"),
         body=("Java has no ^ for powers (^ is XOR) and no **. Use Math.pow(a, b). It ALWAYS returns a double.\n"
               "Decimal numbers are stored approximately, so tiny errors appear: 1.0 - 0.9 isn't exactly 0.1. "
               "Never compare doubles with ==. Integers are exact.",
               "Java gak punya ^ buat pangkat (^ itu XOR) dan gak ada **. Pake Math.pow(a, b). Hasilnya SELALU double.\n"
               "Angka desimal disimpen kira-kira, jadi muncul error kecil: 1.0 - 0.9 gak persis 0.1. "
               "Jangan pernah bandingin double pake ==. Bilangan bulat itu pas."),
         code="""Math.pow(2, 3)      // 8.0  (a double!)
Math.pow(4, 0.5)    // 2.0
Math.pow(2.5, -2)   // 0.16
1.0 - 0.9           // 0.09999999999999998
1.0 / 3.0           // 0.3333333333333333   (double)
1.0F / 3.0F         // 0.33333334           (float: fewer digits)""",
         tests=[dict(main="System.out.println(Math.pow(2, 3));\nSystem.out.println(Math.pow(4, 0.5));\nSystem.out.println(Math.pow(2.5, -2));\n"
                          "System.out.println(1.0 - 0.9);\nSystem.out.println(1.0 / 3.0);\nSystem.out.println(1.0F / 3.0F);",
                     expect="8.0\n2.0\n0.16\n0.09999999999999998\n0.3333333333333333\n0.33333334\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["1.0"],
               ("Work out 1 / 2 first. Both are ints…", "Hitung 1 / 2 dulu. Dua-duanya int…"),
               ("1.0. 1 / 2 is int division = 0, so it's Math.pow(4, 0) = 1.0. For a square root write 1.0 / 2.",
                "1.0. 1 / 2 itu pembagian int = 0, jadi Math.pow(4, 0) = 1.0. Buat akar, tulis 1.0 / 2."),
               code="System.out.println(Math.pow(4, 1 / 2));",
               test=dict(main="System.out.println(Math.pow(4, 1 / 2));"))),

    # 2.7
    dict(tag="REMEMBER", title=("2.7 Number literals", "2.7 Literal angka"),
         body=("A literal is a value typed straight into the code.\n"
               "• a whole number is an int. Bigger? add L: 3000000000L\n"
               "• a decimal is a double. For a float add F: float x = 1.0F;  (float x = 1.0; doesn't compile)\n"
               "• 1.23e+2 = 123.0,  1.23e-2 = 0.0123\n"
               "• _ between digits is allowed: 1_200_229\n"
               "• prefixes: 0 = octal (010 is 8!), 0x = hex (0xFF = 255), 0b = binary (0b101 = 5)",
               "Literal itu nilai yang langsung diketik di kode.\n"
               "• bilangan bulat itu int. Lebih gede? tambahin L: 3000000000L\n"
               "• desimal itu double. Buat float tambahin F: float x = 1.0F;  (float x = 1.0; gak bisa dikompilasi)\n"
               "• 1.23e+2 = 123.0,  1.23e-2 = 0.0123\n"
               "• _ di antara angka boleh: 1_200_229\n"
               "• awalan: 0 = oktal (010 itu 8!), 0x = hex (0xFF = 255), 0b = biner (0b101 = 5)"),
         code="""byte b = 1000;      // ❌ byte stops at 127
float f = 1.0;      // ❌ 1.0 is a double
int month = 09;     // ❌ leading 0 = octal, and 9 isn't an octal digit
long x = 3000000000L;      // ✅
System.out.println(0xFF + " " + 0b101 + " " + 1.23e+2);   // 255 5 123.0""",
         tests=[dict(main="byte b = 1000;", expect="COMPILE_ERROR"),
                dict(main="float f = 1.0;", expect="COMPILE_ERROR"),
                dict(main="int month = 09;", expect="COMPILE_ERROR"),
                dict(main='long x = 3000000000L;\nfloat g = -34;\nSystem.out.println(0xFF + " " + 0b101 + " " + 1.23e+2 + " " + 1_200_229);',
                     expect="255 5 123.0 1200229\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["8"],
               ("A leading 0 changes the base. Which base, and what is 10 in that base?",
                "Angka 0 di depan ngubah basisnya. Basis berapa, terus 10 di basis itu berapa?"),
               ("8. 010 is octal: 1 × 8 + 0 = 8.", "8. 010 itu oktal: 1 × 8 + 0 = 8."),
               code="System.out.println(010);",
               test=dict(main="System.out.println(010);"))),

    # 2.8
    dict(tag="HOW", title=("2.8 Operator precedence", "2.8 Urutan operator"),
         body=("Same as math:\n"
               "1. ( )\n"
               "2. unary: ++ -- + - and casts\n"
               "3. * / %   (left to right)\n"
               "4. + -     (left to right)\n"
               "5. = += -= …   (right to left)",
               "Sama kayak matematika:\n"
               "1. ( )\n"
               "2. unary: ++ -- + - sama cast\n"
               "3. * / %   (kiri ke kanan)\n"
               "4. + -     (kiri ke kanan)\n"
               "5. = += -= …   (kanan ke kiri)"),
         code="""4 + 20 / (3 - 1) * 2     // 4 + (20 / 2) * 2 = 24
10 / 3 * 3               // (10 / 3) * 3 = 9, not 10
2 + 3 * 4 % 5            // 2 + (12 % 5) = 4
5 / 9 * (100 - 32)       // 0 !  (5 / 9 is int division)
(5.0 / 9) * (100 - 32)   // 37.77777777777778""",
         tests=[dict(main="System.out.println(4 + 20 / (3 - 1) * 2);\nSystem.out.println(10 / 3 * 3);\nSystem.out.println(2 + 3 * 4 % 5);\n"
                          "System.out.println(5 / 9 * (100 - 32));\nSystem.out.println((5.0 / 9) * (100 - 32));",
                     expect="24\n9\n4\n0\n37.77777777777778\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["8"],
               ("* / % go first, left to right: 4 / 3, then × 2, then % 3. Only then the minus.",
                "* / % duluan, dari kiri ke kanan: 4 / 3, terus × 2, terus % 3. Baru abis itu kurangnya."),
               ("8. 4 / 3 = 1, 1 * 2 = 2, 2 % 3 = 2, then 10 - 2 = 8.", "8. 4 / 3 = 1, 1 * 2 = 2, 2 % 3 = 2, terus 10 - 2 = 8."),
               code="System.out.println(10 - 4 / 3 * 2 % 3);",
               test=dict(main="System.out.println(10 - 4 / 3 * 2 % 3);"))),

    # 2.9
    dict(tag="HOW", title=("2.9 Splitting time with / and %", "2.9 Mecah waktu pake / sama %"),
         body=("/ gives how many whole units, % gives what's left over.\n"
               "System.currentTimeMillis() = milliseconds since Jan 1, 1970 (UTC). Turn it into a clock:\n"
               "seconds = total / 1000 % 60,  minutes = total / 1000 / 60 % 60,  hours = total / 1000 / 60 / 60 % 24.",
               "/ ngasih berapa satuan utuh, % ngasih sisanya.\n"
               "System.currentTimeMillis() = milidetik sejak 1 Jan 1970 (UTC). Ubah jadi jam:\n"
               "detik = total / 1000 % 60,  menit = total / 1000 / 60 % 60,  jam = total / 1000 / 60 / 60 % 24."),
         code="""int seconds = 4000;
int minutes = seconds / 60;            // 66 whole minutes
int remainingSeconds = seconds % 60;   // 40 left over
System.out.println(minutes + ":" + remainingSeconds);   // 66:40""",
         tests=[dict(main='int seconds = 4000;\nint minutes = seconds / 60;\nint remainingSeconds = seconds % 60;\n'
                          'System.out.println(minutes + ":" + remainingSeconds);', expect="66:40\n")],
         qc=QC(("seconds = 500. What does  minutes + \":\" + remainingSeconds  print?",
                "seconds = 500. minutes + \":\" + remainingSeconds  nge-print apa?"),
               ["8:20"],
               ("How many whole 60s fit in 500? And how much is left?", "60 masuk berapa kali utuh ke 500? Terus sisanya berapa?"),
               ("8:20. 500 / 60 = 8, 500 % 60 = 20.", "8:20. 500 / 60 = 8, 500 % 60 = 20."),
               code='int seconds = 500;\nSystem.out.println(seconds / 60 + ":" + seconds % 60);',
               test=dict(main='int seconds = 500;\nSystem.out.println(seconds / 60 + ":" + seconds % 60);'))),

    # 2.10
    dict(tag="HOW", title=("2.10 Augmented assignment: += -= *=", "2.10 Augmented assignment: += -= *="), practice="II-10",
         body=("x op= y  means  x = (type of x)(x op (y)).  The WHOLE right side is computed first.\n"
               "• x *= y + 1  is  x = x * (y + 1)\n"
               "• x -= x + 4  is  x = x - (x + 4), not x - x + 4\n"
               "• it casts for you: int sum = 0; sum += 4.5;  is legal, sum becomes 4.\n"
               "  That's why short s = 10; s += 1; works but s = s + 1; doesn't (s + 1 is an int).",
               "x op= y  artinya  x = (tipe x)(x op (y)).  SELURUH sisi kanan dihitung duluan.\n"
               "• x *= y + 1  itu  x = x * (y + 1)\n"
               "• x -= x + 4  itu  x = x - (x + 4), bukan x - x + 4\n"
               "• dia nge-cast sendiri: int sum = 0; sum += 4.5;  itu legal, sum jadi 4.\n"
               "  Makanya short s = 10; s += 1; jalan tapi s = s + 1; nggak (s + 1 itu int)."),
         tests=[dict(main="int x = 2, y = 1;\nx *= y + 1;\nint sum = 0;\nsum += 4.5;\nshort s = 10;\ns += 1;\nint z = 5;\nz -= z + 4;\n"
                          'System.out.println(x + " " + sum + " " + s + " " + z);', expect="4 4 11 -4\n"),
                dict(main="short s = 10;\ns = s + 1;", expect="COMPILE_ERROR")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["15"],
               ("Put brackets around the right side first: a = a * (…).", "Kurungin sisi kanannya dulu: a = a * (…)."),
               ("15. a *= a + 2 is a = 3 * (3 + 2) = 15, not 3 * 3 + 2.", "15. a *= a + 2 itu a = 3 * (3 + 2) = 15, bukan 3 * 3 + 2."),
               code="int a = 3;\na *= a + 2;\nSystem.out.println(a);",
               test=dict(main="int a = 3;\na *= a + 2;\nSystem.out.println(a);"))),

    dict(tag="HOW", title=("2.10 ++ and --", "2.10 ++ sama --"), practice="III-2, III-5",
         body=("• ++x (pre): add 1 FIRST, then use the new value\n"
               "• x++ (post): use the OLD value, then add 1\n"
               "Java works left to right: the left side of + is finished (including its ++) before the right side is read.\n"
               "On its own line, x++; and ++x; do the same thing.",
               "• ++x (pre): tambah 1 DULUAN, baru pake nilai barunya\n"
               "• x++ (post): pake nilai LAMA-nya, baru tambah 1\n"
               "Java jalan dari kiri ke kanan: sisi kiri + diberesin dulu (termasuk ++-nya) sebelum sisi kanan dibaca.\n"
               "Kalau sendirian di satu baris, x++; sama ++x; hasilnya sama."),
         trace=dict(
             code='int j = 0;\nint i = j++ + j * 5;\nSystem.out.println(i + " " + j);\nint x = 3;\nx = x++;\nSystem.out.println(x);',
             steps=[(1, [["j", "0"]], "", "j starts at 0.", "j mulai dari 0."),
                    (2, [["j", "1"], ["i", "5"]], "", "j++ gives the OLD value 0, then j becomes 1. The right side j * 5 now reads 1 → 0 + 5 = 5.",
                     "j++ ngasih nilai LAMA 0, terus j jadi 1. Sisi kanan j * 5 sekarang baca 1 → 0 + 5 = 5."),
                    (3, [["j", "1"], ["i", "5"]], "5 1\n", "So i = 5 and j = 1.", "Jadi i = 5 dan j = 1."),
                    (4, [["j", "1"], ["i", "5"], ["x", "3"]], "5 1\n", "Now the famous trap.", "Sekarang jebakan terkenal."),
                    (5, [["j", "1"], ["i", "5"], ["x", "3"]], "5 1\n", "x++ gives 3 and bumps x to 4… then = stores that old 3 back into x.",
                     "x++ ngasih 3 terus naikin x jadi 4… abis itu = nyimpen 3 yang lama itu balik ke x."),
                    (6, [["j", "1"], ["i", "5"], ["x", "3"]], "5 1\n3\n", "x = x++ leaves x unchanged.", "x = x++ bikin x gak berubah.")],
             test=dict(main='int j = 0;\nint i = j++ + j * 5;\nSystem.out.println(i + " " + j);\nint x = 3;\nx = x++;\nSystem.out.println(x);')),
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["2 2"],
               ("Left side first: x is 1. Then x++ gives its old value and bumps x. What's y, and what's x after?",
                "Sisi kiri duluan: x itu 1. Terus x++ ngasih nilai lama terus naikin x. y berapa, terus x abis itu berapa?"),
               ("2 2. y = 1 + 1 (x++ gives the old 1), and then x is 2.", "2 2. y = 1 + 1 (x++ ngasih 1 yang lama), terus abis itu x jadi 2."),
               code='int x = 1;\nint y = x + x++;\nSystem.out.println(y + " " + x);',
               test=dict(main='int x = 1;\nint y = x + x++;\nSystem.out.println(y + " " + x);'))),

    # 2.11
    dict(tag="HOW", title=("2.11 Type conversion and casting", "2.11 Konversi tipe sama casting"),
         body=("Mixing types in one operation: the smaller one is promoted. double wins over float, float over long, "
               "long over int, and byte/short become int.\n"
               "• widening (byte → short → int → long → float → double): automatic\n"
               "• narrowing: needs a cast, and the fraction is CUT (toward zero, no rounding): (int) 3.9 = 3, (int) -3.9 = -3\n"
               "• a cast is stronger than /: (double) 5 / 2 = 2.5, but (double) (5 / 2) = 2.0\n"
               "• the cast doesn't change the original variable. boolean can't be cast to a number.",
               "Nyampur tipe di satu operasi: yang kecil dinaikin. double menang lawan float, float lawan long, "
               "long lawan int, terus byte/short jadi int.\n"
               "• widening (byte → short → int → long → float → double): otomatis\n"
               "• narrowing: butuh cast, dan desimalnya DIPOTONG (ke arah nol, gak dibulatin): (int) 3.9 = 3, (int) -3.9 = -3\n"
               "• cast lebih kuat dari /: (double) 5 / 2 = 2.5, tapi (double) (5 / 2) = 2.0\n"
               "• cast gak ngubah variabel aslinya. boolean gak bisa di-cast ke angka."),
         code="""double d = 3;              // ✅ widening → 3.0
int i = (int) 3.9;         // 3
int x = 5 / 2.0;           // ❌ a double can't go into an int
int y = (int) (5 / 2.0);   // ✅ 2
(int) (tax * 100) / 100.0  // keep 2 decimals: 11.853 → 11.85""",
         tests=[dict(main='double d = 3;\nint i = (int) 3.9;\nint j = (int) -3.9;\nint y = (int) (5 / 2.0);\ndouble tax = 197.55 * 0.06;\n'
                          'System.out.println(d + " " + i + " " + j + " " + y + " " + (int) (tax * 100) / 100.0);', expect="3.0 3 -3 2 11.85\n"),
                dict(main="int x = 5 / 2.0;", expect="COMPILE_ERROR"),
                dict(main="int t = (int) false;", expect="COMPILE_ERROR")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["2.5 2.0"],
               ("Left: the cast hits 5 first, then / 2. Right: the brackets do 5 / 2 first. Which one divides two ints?",
                "Kiri: cast-nya kena 5 duluan, baru / 2. Kanan: kurungnya ngerjain 5 / 2 duluan. Yang mana yang ngebagi dua int?"),
               ("2.5 2.0. (double) 5 / 2 = 5.0 / 2 = 2.5. (double) (5 / 2) = (double) 2 = 2.0.",
                "2.5 2.0. (double) 5 / 2 = 5.0 / 2 = 2.5. (double) (5 / 2) = (double) 2 = 2.0."),
               code='System.out.println((double) 5 / 2 + " " + (double) (5 / 2));',
               test=dict(main='System.out.println((double) 5 / 2 + " " + (double) (5 / 2));'))),

    # 2.12
    dict(tag="HOW", title=("2.12 From problem to program: making change", "2.12 Dari masalah ke program: ngitung kembalian"),
         body=("The software life cycle: requirements → analysis → design → implementation → testing → deployment → maintenance.\n"
               "Analysis and design boil down to IPO: Input, Process, Output.\n"
               "Example: split an amount into dollars, quarters (25¢), dimes (10¢), nickels (5¢), pennies, using / then %.",
               "Siklus hidup software: requirements → analisis → desain → implementasi → testing → deployment → maintenance.\n"
               "Analisis sama desain intinya IPO: Input, Process, Output.\n"
               "Contoh: pecah jumlah uang jadi dollar, quarter (25¢), dime (10¢), nickel (5¢), penny, pake / terus %."),
         trace=dict(
             code=CHANGE,
             steps=[(1, [["remaining", "1156"]], "", "Work in whole cents: no decimals, no round-off.", "Kerja pake sen bulat: gak ada desimal, gak ada error pembulatan."),
                    (3, [["remaining", "56"], ["dollars", "11"]], "", "1156 / 100 = 11 dollars, 1156 % 100 = 56 cents left.",
                     "1156 / 100 = 11 dollar, 1156 % 100 = sisa 56 sen."),
                    (5, [["remaining", "6"], ["dollars", "11"], ["quarters", "2"]], "", "56 / 25 = 2 quarters, 6 left.", "56 / 25 = 2 quarter, sisa 6."),
                    (7, [["remaining", "6"], ["dollars", "11"], ["quarters", "2"], ["dimes", "0"]], "", "6 / 10 = 0 dimes, still 6.",
                     "6 / 10 = 0 dime, masih 6."),
                    (9, [["remaining", "1"], ["dollars", "11"], ["quarters", "2"], ["dimes", "0"], ["nickels", "1"]], "", "6 / 5 = 1 nickel, 1 left = 1 penny.",
                     "6 / 5 = 1 nickel, sisa 1 = 1 penny."),
                    (10, [["remaining", "1"], ["dollars", "11"], ["quarters", "2"], ["dimes", "0"], ["nickels", "1"]], "11 2 0 1 1\n",
                     "$11.56 = 11 dollars, 2 quarters, 0 dimes, 1 nickel, 1 penny.", "$11.56 = 11 dollar, 2 quarter, 0 dime, 1 nickel, 1 penny.")],
             test=dict(main=CHANGE)),
         qc=QC(("Start with remaining = 87 cents. What does this print?", "Mulai dari remaining = 87 sen. Ini nge-print apa?"),
               ["3 1"],
               ("87 / 25 = ? Then what's left after %= 25, and how many 10s fit in it?",
                "87 / 25 = ? Terus sisanya abis %= 25 berapa, dan 10 masuk berapa kali ke situ?"),
               ("3 1. 87 / 25 = 3 quarters, 87 % 25 = 12 left, 12 / 10 = 1 dime.", "3 1. 87 / 25 = 3 quarter, 87 % 25 = sisa 12, 12 / 10 = 1 dime."),
               code='int remaining = 87;\nint quarters = remaining / 25;\nremaining %= 25;\nint dimes = remaining / 10;\nSystem.out.println(quarters + " " + dimes);',
               test=dict(main='int remaining = 87;\nint quarters = remaining / 25;\nremaining %= 25;\nint dimes = remaining / 10;\nSystem.out.println(quarters + " " + dimes);'))),

    # 2.13
    dict(tag="REMEMBER", title=("2.13 Overflow and other pitfalls", "2.13 Overflow sama jebakan lain"),
         body=("• overflow: past the max, an int WRAPS AROUND to the other end. No error, no exception.\n"
               "• the math happens in int BEFORE it's stored: long big = 2147483647 + 1; is still negative. Write 2147483647L + 1.\n"
               "• unintended int division: 1 / 2 is 0\n"
               "• don't compare doubles with ==\n"
               "• one Scanner is enough",
               "• overflow: lewat dari maksimum, int MUTER BALIK ke ujung satunya. Gak ada error, gak ada exception.\n"
               "• hitungannya jalan di int SEBELUM disimpen: long big = 2147483647 + 1; tetep negatif. Tulis 2147483647L + 1.\n"
               "• pembagian int yang gak disengaja: 1 / 2 itu 0\n"
               "• jangan bandingin double pake ==\n"
               "• satu Scanner udah cukup"),
         code="""int value = 2147483647 + 1;      // -2147483648
long big = 2147483647 + 1;       // -2147483648 (int math first!)
long ok = 2147483647L + 1;       // 2147483648""",
         tests=[dict(main='int value = 2147483647 + 1;\nlong big = 2147483647 + 1;\nlong ok = 2147483647L + 1;\n'
                          'System.out.println(value + " " + big + " " + ok);', expect="-2147483648 -2147483648 2147483648\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["-128"],
               ("A byte goes from -128 to 127. One step past the top goes where?",
                "byte itu dari -128 sampe 127. Satu langkah lewat paling atas jadinya ke mana?"),
               ("-128. 127 + 1 overflows and wraps around to the smallest byte.", "-128. 127 + 1 overflow terus muter balik ke byte paling kecil."),
               code="byte b = 127;\nb++;\nSystem.out.println(b);",
               test=dict(main="byte b = 127;\nb++;\nSystem.out.println(b);"))),
]
