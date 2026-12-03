"""Chapter 6 – Methods. Source: the Java app's sections 6.1–6.9 (Liang), in the chat's teaching style.
Same format as ch09.py: tests are run in the JDK, quick checks are fill-ins (question, hint that asks back, answer)."""

CHAPTER = ("Chapter 6 · Methods", "Bab 6 · Method")

NO = (["no"], ["nggak", "gak", "ga", "enggak", "tidak", "no"])

SUM = ("public static int sum(int i1, int i2) {\n  int sum = 0;\n  for (int i = i1; i <= i2; i++)\n    sum += i;\n  return sum;\n}")

MAX = ("static int max(int num1, int num2) {\n  int result;\n  if (num1 > num2) result = num1;\n  else             result = num2;\n"
       "  return result;\n}")
MAX_MAIN = 'int i = 5, j = 2;\nint k = max(i, j);\nSystem.out.println("max is " + k);'
MAX_CODE = MAX + "\n\n// in main:\n" + MAX_MAIN

SWAP = "static void swap(int a, int b) {\n  int t = a;\n  a = b;\n  b = t;\n}"
SWAP_MAIN = 'int x = 3, y = 4;\nswap(x, y);\nSystem.out.println(x + " " + y);'
SWAP_CODE = SWAP + "\n\n// in main:\n" + SWAP_MAIN

HEX = ("static int hexCharToDecimal(char ch) {\n  if (ch >= 'A' && ch <= 'F') return 10 + ch - 'A';\n  else return ch - '0';\n}\n"
       "static int hexToDecimal(String hex) {\n  int value = 0;\n  for (int i = 0; i < hex.length(); i++)\n"
       "    value = value * 16 + hexCharToDecimal(hex.charAt(i));\n  return value;\n}")

STACK = ('static void a() { System.out.print("A"); b(); System.out.print("a"); }\n'
         'static void b() { System.out.print("B"); c(); System.out.print("b"); }\n'
         'static void c() { System.out.print("C"); }')


def QC(q, accept, hint, a, code=None, test=None):
    d = dict(q=q, accept=accept, hint=hint, a=a)
    if code: d["code"] = code
    if test: d["test"] = test
    return d


SLIDES = [
    # 6.1
    dict(tag="WHAT", title=("6.1 What a method is", "6.1 Method itu apa"),
         body=("A method is a named group of statements that does one job. Write it once, call it as often as you like.\n"
               "modifier returnType name(parameters) { body }\n"
               "• formal parameters: the variables in the header (i1, i2)\n"
               "• arguments (actual parameters): the values you pass in the call: sum(1, 10)\n"
               "• signature = name + parameter types in order. The return type is NOT part of it.\n"
               "• no value to return → void",
               "Method itu kumpulan statement bernama yang ngerjain satu tugas. Tulis sekali, panggil sesering yang lu mau.\n"
               "modifier tipeReturn nama(parameter) { body }\n"
               "• parameter formal: variabel di header (i1, i2)\n"
               "• argumen (parameter aktual): nilai yang lu kirim pas manggil: sum(1, 10)\n"
               "• signature = nama + tipe parameter sesuai urutan. Tipe return BUKAN bagian dari signature.\n"
               "• gak ada nilai yang dibalikin → void"),
         code=SUM + '\n\n// in main:\nSystem.out.println(sum(1, 10));    // 55\nSystem.out.println(sum(20, 30));   // 275',
         tests=[dict(extra=SUM, main="System.out.println(sum(1, 10));\nSystem.out.println(sum(20, 30));", expect="55\n275\n"),
                dict(extra="static int m(int x) { return x; }\nstatic double m(int x) { return x; }", main="", expect="COMPILE_ERROR")],
         explain=("⚠️ int m(int x) and double m(int x) have the SAME signature (m, int), so they can't both exist: compile error.",
                  "⚠️ int m(int x) sama double m(int x) signature-nya SAMA (m, int), jadi gak bisa dua-duanya ada: compile error."),
         qc=QC(("Is the return type part of a method's signature? (yes/no)", "Tipe return itu bagian dari signature method? (ya/nggak)"),
               NO,
               ("Signature = name + …? Think about which two lines above can't live together.",
                "Signature = nama + …? Pikirin dua baris mana di atas yang gak bisa hidup bareng."),
               ("No. Signature = name + parameter list. That's why two methods that differ only in return type clash.",
                "Nggak. Signature = nama + daftar parameter. Makanya dua method yang bedanya cuma di tipe return bentrok."))),

    # 6.2
    dict(tag="HOW", title=("6.2 Calling a method and return", "6.2 Manggil method sama return"),
         body=("A call copies the argument values into the parameters, runs the body, and return sends ONE value back to the caller.\n"
               "Then the caller continues right after the call.\n"
               "From another class: ClassName.method(…), like Math.max(3, 5).",
               "Pas dipanggil, nilai argumen dicopy ke parameter, body-nya jalan, terus return ngirim SATU nilai balik ke yang manggil.\n"
               "Abis itu yang manggil lanjut tepat abis panggilannya.\n"
               "Dari class lain: NamaClass.method(…), kayak Math.max(3, 5)."),
         trace=dict(
             code=MAX_CODE,
             steps=[(9, [["i", "5"], ["j", "2"]], "", "main has i and j.", "main punya i sama j."),
                    (10, [["i", "5"], ["j", "2"]], "", "Call max(i, j): the VALUES 5 and 2 are copied.",
                     "Panggil max(i, j): NILAI 5 sama 2 dicopy."),
                    (1, [["num1", "5"], ["num2", "2"]], "", "Inside max: num1 = 5, num2 = 2. main's variables wait.",
                     "Di dalem max: num1 = 5, num2 = 2. Variabel main nunggu."),
                    (3, [["num1", "5"], ["num2", "2"], ["result", "5"]], "", "5 > 2 → result = 5.", "5 > 2 → result = 5."),
                    (5, [["num1", "5"], ["num2", "2"], ["result", "5"]], "", "return sends 5 back. max's variables disappear.",
                     "return ngirim 5 balik. Variabel max ilang."),
                    (10, [["i", "5"], ["j", "2"], ["k", "5"]], "", "Back in main: k = 5.", "Balik ke main: k = 5."),
                    (11, [["i", "5"], ["j", "2"], ["k", "5"]], "max is 5\n", "Print.", "Print.")],
             test=dict(extra=MAX, main=MAX_MAIN)),
         tests=[dict(extra="static int sign(int n) {\n  if (n > 0) return 1;\n  else if (n <= 0) return 0;\n}", main="", expect="COMPILE_ERROR"),
                dict(extra="static void v() { }", main="int x = v();", expect="COMPILE_ERROR"),
                dict(main="Math.pow(2, 4);\nSystem.out.println(\"ok\");", expect="ok\n")],
         wr=dict(wrong="static int sign(int n) {\n  if (n > 0) return 1;\n  else if (n <= 0) return 0;\n}   // ❌ missing return",
                 right="static int sign(int n) {\n  if (n > 0) return 1;\n  else return 0;   // ✅\n}",
                 reason=("The compiler doesn't reason about conditions. It only sees that if both tests failed, nothing is returned.",
                         "Compiler-nya gak mikirin logika kondisi. Dia cuma liat: kalau dua cek gagal, gak ada yang di-return.")),
         qc=QC(("static void v() { } … int x = v();  Does this compile? (yes/no)",
                "static void v() { } … int x = v();  Ini ke-compile gak? (ya/nggak)"),
               NO,
               ("What value does a void method give back?", "Method void ngebalikin nilai apa?"),
               ("No. A void method returns nothing, so there's nothing to put in x.",
                "Nggak. Method void gak ngebalikin apa-apa, jadi gak ada yang bisa dimasukin ke x."))),

    # 6.2 stack
    dict(tag="HOW", title=("6.2 The call stack", "6.2 Call stack"),
         body=("Every call gets a frame on the stack with its parameters and local variables.\n"
               "Last in, first out: the method called LAST finishes FIRST, then its frame is removed and the caller continues.",
               "Tiap panggilan dapet satu frame di stack, isinya parameter sama variabel lokalnya.\n"
               "Masuk terakhir, keluar duluan: method yang dipanggil TERAKHIR selesai DULUAN, terus frame-nya dibuang dan yang manggil lanjut."),
         code="""static void a() { System.out.print("a1 "); b(); System.out.print("a2 "); }
static void b() { System.out.print("b "); }
// main calls a():   a1 b a2""",
         tests=[dict(extra='static void a() { System.out.print("a1 "); b(); System.out.print("a2"); }\nstatic void b() { System.out.print("b "); }',
                     main="a();\nSystem.out.println();", expect="a1 b a2\n")],
         qc=QC(("main calls a(). What is printed?", "main manggil a(). Yang ke-print apa?"),
               ["ABCba"],
               ("a prints A, then calls b. b prints B, then calls c… Who finishes first?",
                "a nge-print A, terus manggil b. b nge-print B, terus manggil c… Siapa yang selesai duluan?"),
               ("ABCba. c finishes first, then the rest of b (b), then the rest of a (a).",
                "ABCba. c selesai duluan, terus sisa b (b), terus sisa a (a)."),
               code=STACK,
               test=dict(extra=STACK, main="a();\nSystem.out.println();"))),

    # 6.3
    dict(tag="REMEMBER", title=("6.3 void vs. value-returning", "6.3 void vs. yang ngebalikin nilai"), practice="I-40",
         body=("void method → does something (like printing), returns nothing. Called as a statement.\n"
               "value-returning → computes a result and returns it. Used in an expression.\n"
               "Printing is NOT returning: an int method that only prints → compile error (missing return).\n"
               "You may return an int from a double method, not the other way round.",
               "Method void → ngelakuin sesuatu (misalnya nge-print), gak ngebalikin apa-apa. Dipanggil sebagai statement.\n"
               "Yang ngebalikin nilai → ngitung hasil terus nge-return. Dipake di ekspresi.\n"
               "Nge-print itu BUKAN nge-return: method int yang cuma nge-print → compile error (missing return).\n"
               "Boleh return int dari method double, kebalikannya nggak."),
         code="""print 1..100                    → void
random number 1..100            → int
is a number in a range?         → boolean
uppercase letter → lowercase    → char

static char getGrade(double s) {
  if (s >= 90) return 'A';
  else if (s >= 80) return 'B';
  else return 'F';
}""",
         tests=[dict(extra="static char getGrade(double s) {\n  if (s >= 90) return 'A';\n  else if (s >= 80) return 'B';\n  else return 'F';\n}",
                     main='System.out.println("The grade is " + getGrade(78.5));', expect="The grade is F\n"),
                dict(extra="static int f(int n) { System.out.println(n); }", main="", expect="COMPILE_ERROR"),
                dict(extra="static double f() { return 3; }", main="System.out.println(f());", expect="3.0\n"),
                dict(extra="static int f() { return 3.5; }", main="", expect="COMPILE_ERROR")],
         qc=QC(("A method checks whether a number is between 1 and 10. Best return type?",
                "Method ngecek angka ada di antara 1 sama 10 atau nggak. Tipe return yang paling pas?"),
               ["boolean"],
               ("The answer to the method's question is yes or no. Which type holds that?",
                "Jawaban pertanyaan method-nya ya atau nggak. Tipe apa yang nyimpen itu?"),
               ("boolean. true = in range, false = not.", "boolean. true = ada di range, false = nggak."))),

    # 6.4
    dict(tag="HOW", title=("6.4 Pass by value", "6.4 Pass by value"), practice="I-29, III-6",
         body=("A call COPIES the argument's value into the parameter. Changing the parameter doesn't touch the caller's variable.\n"
               "Arguments must match in number, order and type (or widen: int → long → float → double).\n"
               "Java ALWAYS passes by value. For objects, the copied value is the reference (more in Chapter 7 and 9).",
               "Pas dipanggil, nilai argumen di-COPY ke parameter. Ngubah parameter gak nyentuh variabel punya yang manggil.\n"
               "Argumen harus cocok jumlah, urutan sama tipenya (atau dilebarin: int → long → float → double).\n"
               "Java SELALU pass by value. Buat object, yang dicopy itu reference-nya (lebih lanjut di Bab 7 sama 9)."),
         trace=dict(
             code=SWAP_CODE,
             steps=[(8, [["x", "3"], ["y", "4"]], "", "main: x = 3, y = 4.", "main: x = 3, y = 4."),
                    (9, [["x", "3"], ["y", "4"]], "", "swap(x, y) copies 3 and 4.", "swap(x, y) ngecopy 3 sama 4."),
                    (1, [["a", "3"], ["b", "4"]], "", "a and b are swap's OWN variables.", "a sama b itu variabel PUNYA swap sendiri."),
                    (4, [["a", "4"], ["b", "3"], ["t", "3"]], "", "a and b really are swapped… inside swap.",
                     "a sama b beneran ketuker… di dalem swap."),
                    (5, [["x", "3"], ["y", "4"]], "", "swap ends, the copies are thrown away.", "swap selesai, copy-nya dibuang."),
                    (10, [["x", "3"], ["y", "4"]], "3 4\n", "x and y never changed.", "x sama y gak pernah berubah.")],
             test=dict(extra=SWAP, main=SWAP_MAIN)),
         tests=[dict(extra='static void nPrint(String message, int n) { }', main="nPrint('a', 4);", expect="COMPILE_ERROR"),
                dict(extra='static void nPrint(String message, int n) { }', main='nPrint(15, "Computer Science");', expect="COMPILE_ERROR")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["2"],
               ("n-- changes n. Is n the same box as k?", "n-- ngubah n. n itu kotak yang sama kayak k?"),
               ("2. n got a copy of k's value. Counting n down to 0 leaves k alone.",
                "2. n dapet copy nilai k. Ngurangin n sampe 0 gak ngubah k."),
               code="static void nPrint(String m, int n) {\n  while (n > 0) { System.out.print(m); n--; }\n}\n\n"
                    "// in main:\nint k = 2;\nnPrint(\"\", k);\nSystem.out.println(k);",
               test=dict(extra="static void nPrint(String m, int n) {\n  while (n > 0) { System.out.print(m); n--; }\n}",
                         main='int k = 2;\nnPrint("", k);\nSystem.out.println(k);'))),

    # 6.5
    dict(tag="HOW", title=("6.5 Case study: hex → decimal", "6.5 Studi kasus: hex → desimal"),
         body=("Horner's trick: ABCD = ((A×16 + B)×16 + C)×16 + D. Go left to right: value = value × 16 + digit.\n"
               "Split the job: hexCharToDecimal does ONE character, hexToDecimal loops over the String and uses it.\n"
               "'C' - 'A' is 2 because chars are numbers, so 10 + 'C' - 'A' = 12.",
               "Trik Horner: ABCD = ((A×16 + B)×16 + C)×16 + D. Jalan dari kiri ke kanan: value = value × 16 + digit.\n"
               "Pecah tugasnya: hexCharToDecimal ngurus SATU karakter, hexToDecimal nge-loop String-nya dan pake method itu.\n"
               "'C' - 'A' itu 2 soalnya char itu angka, jadi 10 + 'C' - 'A' = 12."),
         code=HEX + '\n\n// hexToDecimal("ABCD") == 43981',
         tests=[dict(extra=HEX, main='System.out.println(hexToDecimal("ABCD"));', expect="43981\n"),
                dict(extra=HEX, main="System.out.println(hexCharToDecimal('C') + hexCharToDecimal('7'));", expect="19\n")],
         qc=QC(("What is hexToDecimal(\"1F\")?", "hexToDecimal(\"1F\") hasilnya berapa?"),
               ["31"],
               ("value starts at 0. After '1': 0×16 + 1. After 'F': that ×16 + 15.",
                "value mulai dari 0. Abis '1': 0×16 + 1. Abis 'F': itu ×16 + 15."),
               ("31. 1 × 16 + 15 = 31.", "31. 1 × 16 + 15 = 31."),
               test=dict(extra=HEX, main='System.out.println(hexToDecimal("1F"));'))),

    # 6.6
    dict(tag="HOW", title=("6.6 Overloading", "6.6 Overloading"),
         body=("Same name, different parameter lists (number, types or order). The compiler picks by the arguments.\n"
               "• return type alone doesn't count → compile error\n"
               "• the MOST specific match wins: an exact match beats widening (int → double)\n"
               "• long can widen to double, never shrink to int\n"
               "• two equally good matches → \"reference to max is ambiguous\" (compile error)",
               "Nama sama, daftar parameter beda (jumlah, tipe atau urutan). Compiler milih berdasarkan argumennya.\n"
               "• beda tipe return doang gak diitung → compile error\n"
               "• yang PALING spesifik menang: cocok persis ngalahin pelebaran (int → double)\n"
               "• long bisa dilebarin ke double, gak bisa dikecilin ke int\n"
               "• dua-duanya sama cocoknya → \"reference to max is ambiguous\" (compile error)"),
         code="""static int    max(int a, int b)       { … }
static double max(double a, double b) { … }

max(3, 4)       // max(int, int)       → 4
max(3.0, 4.5)   // max(double, double) → 4.5
max(3, 4.5)     // 3 widens to double  → 4.5""",
         tests=[dict(extra="static int max(int a, int b) { return a > b ? a : b; }\nstatic double max(double a, double b) { return a > b ? a : b; }",
                     main='System.out.println(max(3, 4) + " " + max(3.0, 4.5) + " " + max(3, 4.5));', expect="4 4.5 4.5\n"),
                dict(extra="static double max(int a, double b) { return 1; }\nstatic double max(double a, int b) { return 2; }",
                     main="max(1, 2);", expect="COMPILE_ERROR"),
                dict(extra="static double max(int a, double b) { return 1; }\nstatic double max(double a, int b) { return 2; }",
                     main="System.out.println(max(1, 2.0));", expect="1.0\n"),
                dict(extra='static void p(int x) { System.out.println("int"); }\nstatic void p(double x) { System.out.println("double"); }',
                     main="p(5L);", expect="double\n")],
         qc=QC(("What does p('a') print?", "p('a') nge-print apa?"),
               ["int"],
               ("A char can widen to int and to double. Which one is closer, i.e. more specific?",
                "char bisa dilebarin ke int sama ke double. Mana yang lebih deket, alias lebih spesifik?"),
               ("int. char → int is the smallest widening, so p(int) is the most specific.",
                "int. char → int itu pelebaran paling kecil, jadi p(int) yang paling spesifik."),
               code='static void p(int x)    { System.out.println("int"); }\nstatic void p(double x) { System.out.println("double"); }',
               test=dict(extra='static void p(int x) { System.out.println("int"); }\nstatic void p(double x) { System.out.println("double"); }',
                         main="p('a');"))),

    # 6.7
    dict(tag="REMEMBER", title=("6.7 Scope of local variables", "6.7 Scope variabel lokal"), practice="I-32",
         body=("A local variable lives from its declaration to the end of the block { } that holds it.\n"
               "• same name in blocks that DON'T overlap: fine (two for loops each with int i)\n"
               "• same name in a NESTED block: compile error (already defined)\n"
               "• a for-header variable lives in the whole loop\n"
               "• parameters are locals too: you can't redeclare them in the body\n"
               "• x in f() and x in main are unrelated",
               "Variabel lokal hidup dari deklarasinya sampe akhir blok { } yang ngebungkus dia.\n"
               "• nama sama di blok yang GAK tumpang tindih: aman (dua loop for masing-masing pake int i)\n"
               "• nama sama di blok yang BERSARANG: compile error (already defined)\n"
               "• variabel di header for hidup di seluruh loop\n"
               "• parameter juga variabel lokal: gak bisa dideklarasiin ulang di body\n"
               "• x di f() sama x di main gak ada hubungannya"),
         code="""for (int i = 1; i < 10; i++) { x += i; }
for (int i = 1; i < 10; i++) { y += i; }   // ✅ different blocks

int x = 1;
for (int i = 1; i < 10; i++) {
  int x = 0;      // ❌ x is already defined
}""",
         tests=[dict(main="int x = 0, y = 0;\nfor (int i = 1; i < 10; i++) { x += i; }\nfor (int i = 1; i < 10; i++) { y += i; }\n"
                          "System.out.println(x + y);", expect="90\n"),
                dict(main="int x = 1;\nfor (int i = 1; i < 10; i++) {\n  int x = 0;\n}", expect="COMPILE_ERROR"),
                dict(main="{\n  int k = 2;\n}\nSystem.out.println(k);", expect="COMPILE_ERROR"),
                dict(extra="static void f(int n) {\n  int n = 3;\n}", main="", expect="COMPILE_ERROR")],
         qc=QC(("static void f(int n) { int n = 3; }  Does this compile? (yes/no)",
                "static void f(int n) { int n = 3; }  Ini ke-compile gak? (ya/nggak)"),
               NO,
               ("Where does the parameter n live?", "Parameter n hidupnya di mana?"),
               ("No. The parameter n is already a local of f, so int n is a second n in the same scope.",
                "Nggak. Parameter n udah jadi variabel lokal f, jadi int n itu n kedua di scope yang sama."))),

    # 6.8
    dict(tag="HOW", title=("6.8 Random numbers and characters", "6.8 Angka sama karakter acak"),
         body=("Math.random() gives a double in [0, 1): 0 can come out, 1 never does.\n"
               "Whole number from min to max: (int)(Math.random() * (max - min + 1)) + min\n"
               "Random char from ch1 to ch2: (char)(ch1 + Math.random() * (ch2 - ch1 + 1))\n"
               "Forget the (char) cast and you get a number (97..122), not a letter.",
               "Math.random() ngasih double di [0, 1): 0 bisa keluar, 1 gak pernah.\n"
               "Bilangan bulat dari min sampe max: (int)(Math.random() * (max - min + 1)) + min\n"
               "Char acak dari ch1 sampe ch2: (char)(ch1 + Math.random() * (ch2 - ch1 + 1))\n"
               "Lupa cast (char), yang keluar angka (97..122), bukan huruf."),
         code="""(int)(Math.random() * 6) + 5              // 5..10
(int)(Math.random() + 0.5)                // 0 or 1, 50/50
(char)('a' + Math.random() * ('z' - 'a' + 1))   // 'a'..'z'
(int)Math.random()                        // ALWAYS 0""",
         tests=[dict(main="boolean ok = true;\nfor (int i = 0; i < 10000; i++) {\n  int r = (int)(Math.random() * 6) + 5;\n"
                          "  if (r < 5 || r > 10) ok = false;\n}\nSystem.out.println(ok);", expect="true\n"),
                dict(main="boolean ok = true;\nfor (int i = 0; i < 10000; i++) {\n  char c = (char)('a' + Math.random() * ('z' - 'a' + 1));\n"
                          "  if (c < 'a' || c > 'z') ok = false;\n}\nSystem.out.println(ok);", expect="true\n"),
                dict(main="int s = 0;\nfor (int i = 0; i < 1000; i++) s += (int)Math.random();\nSystem.out.println(s);", expect="0\n")],
         qc=QC(("What is (int)Math.random() + 1, every time?", "(int)Math.random() + 1 hasilnya berapa, tiap kali?"),
               ["1"],
               ("The cast happens BEFORE the + 1. What is (int) of a number in [0, 1)?",
                "Cast-nya kejadian SEBELUM + 1. (int) dari angka di [0, 1) itu berapa?"),
               ("1. (int)Math.random() is always 0, so the result is always 1. Not random at all.",
                "1. (int)Math.random() selalu 0, jadi hasilnya selalu 1. Gak acak sama sekali."),
               test=dict(main="int s = 0;\nfor (int i = 0; i < 1000; i++) s = Math.max(s, (int)Math.random() + 1);\nSystem.out.println(s);"))),

    # 6.9
    dict(tag="REMEMBER", title=("6.9 Abstraction and stepwise refinement", "6.9 Abstraksi sama stepwise refinement"),
         body=("Method abstraction: the caller only knows WHAT a method does (signature + description), not HOW. "
               "The body is a black box: information hiding / encapsulation.\n"
               "Stepwise refinement (divide and conquer): split a big problem into smaller ones until each is one method.\n"
               "• top-down: write main first, fill missing methods with stubs (simple, incomplete versions) to test it\n"
               "• bottom-up: write the small methods first, each with its own test\n"
               "Both build the program bit by bit and can be mixed.",
               "Abstraksi method: yang manggil cuma tau method-nya ngapain (signature + deskripsi), bukan GIMANA caranya. "
               "Body-nya itu black box: information hiding / enkapsulasi.\n"
               "Stepwise refinement (divide and conquer): pecah masalah gede jadi kecil-kecil sampe masing-masing jadi satu method.\n"
               "• top-down: tulis main duluan, method yang belum ada diisi stub (versi simpel yang belum lengkap) biar bisa dites\n"
               "• bottom-up: tulis method kecil duluan, masing-masing dites sendiri\n"
               "Dua-duanya ngebangun program sedikit-sedikit dan boleh dicampur."),
         code="""PrintCalendar
├── readInput
└── printMonth
    ├── printMonthTitle
    └── printMonthBody
        ├── getStartDay
        └── getNumberOfDaysInMonth

static int getStartDay(int year, int month) {
  return 1;   // stub: lets you test printMonth now
}""",
         qc=QC(("What is a simple, incomplete version of a method, used to test its caller, called?",
                "Versi method yang simpel dan belum lengkap, dipake buat ngetes yang manggil dia, namanya apa?"),
               ["stub", "a stub", "stubs"],
               ("It's in the top-down bullet. Starts with s.", "Ada di poin top-down. Diawali huruf s."),
               ("A stub.", "Stub."))),
]
