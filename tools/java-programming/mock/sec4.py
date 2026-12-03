"""Mock Guru II (true/false), III (predict the output) and IV (programming tasks).
II:  answer=["true"|"false"], why={"tf": (en, id)} = what to say when you pick the wrong side.
III: the accepted answer is Java's real output (make_mock runs the slide's code); hint = a question back, not the answer.
IV:  accept = the answers for the quick check; tests with model=True run the slide's model answer with that stdin.
     The model answer opens only after the quick check, so the concept gives the plan and the traps instead."""

T, F = "true", "false"
L = lambda en, id_: {"en": en, "id": id_}  # a table cell in both languages
Y, N = "✅", "❌"

VIS = dict(head=["", L("class", "class"), L("package", "package"),
                 L("subclass elsewhere", "subclass di luar"), L("all", "semua")],
           rows=[["private", Y, N, N, N], ["default", Y, Y, N, N],
                 ["protected", Y, Y, Y, N], ["public", Y, Y, Y, Y]])
RUN_PIC = " Test.java  ──javac Test.java──▶  Test.class  ──java Test──▶  the program runs"
ABSTRACT = ('abstract class Shape {\n  Shape() { System.out.println("Shape part built"); }\n  abstract double area();\n}\n'
            'class Square extends Shape {\n  double area() { return 4; }\n}')
Q1 = ("What does it print?", "Outputnya apa?")
QN = ("What does it print? One output line per line (Ctrl+Enter to check).", "Outputnya apa? Satu baris output satu baris (Ctrl+Enter buat ngecek).")


def task_body(en, id_):
    return (en + "\nPlan it with the concept above, try it in the editor, then answer the check. The model answer opens after.",
            id_ + "\nRencanain pake konsep di atas, coba di editor, terus jawab cek-nya. Contoh jawabannya kebuka setelahnya.")


MOCK = {
    # ---------- II. True / False ----------
    "II-1": dict(concept=("Recall I-23: the header must be exactly  public static void main(String[] args). Every word is required, void included.",
                          "Inget I-23: header-nya harus persis  public static void main(String[] args). Semua katanya wajib, termasuk void."),
                 answer=["false"], why={"tf": ("void is missing. Without a return type it isn't even a valid method.",
                                               "void-nya ilang. Tanpa return type itu bahkan bukan method yang sah.")},
                 tests=[dict(full="public class Main {\n  public static main(String[] args) { }\n}\n", expect="COMPILE_ERROR")]),
    "II-2": dict(concept=("Recall I-24: cond ? a : b gives a when cond is true, otherwise b.",
                          "Inget I-24: kondisi ? a : b ngasih a kalau kondisinya true, kalau nggak b."),
                 pic='boolean even = false;\neven ? "true" : "false"\n  └─ false → take the value after :',
                 answer=["false"], why={"tf": ('even is false, so ?: picks the value after the colon: it prints "false".',
                                               'even itu false, jadi ?: milih nilai setelah titik dua: yang kecetak "false".')},
                 tests=[dict(main='boolean even = false;\nSystem.out.println((even ? "true" : "false"));', expect="false\n")]),
    "II-3": dict(concept=("new ALWAYS makes a brand-new object. So two new String(\"…\") calls give two objects, even with the same text.\n"
                          "== asks \"same object?\" and equals() asks \"same text?\".",
                          "new SELALU bikin object baru. Jadi dua kali new String(\"…\") ngasih dua object, walaupun teksnya sama.\n"
                          "== nanya \"object-nya sama?\" dan equals() nanya \"teksnya sama?\"."),
                 pic='s1 ──→ [ "Hi" ]      s1 == s2       → false (two objects)\ns2 ──→ [ "Hi" ]      s1.equals(s2)  → true  (same text)',
                 answer=["false"], why={"tf": ("Each new makes its own object: same text, two objects. s1 == s2 is false.",
                                               "Tiap new bikin object sendiri: teksnya sama, object-nya dua. s1 == s2 itu false.")},
                 tests=[dict(main='String s1 = new String("Welcome to Java!");\nString s2 = new String("Welcome to Java!");\n'
                                  'System.out.println(s1 == s2);\nSystem.out.println(s1.equals(s2));', expect="false\ntrue\n")]),
    "II-4": dict(concept=("A string LITERAL (text in quotes, no new) goes into the string pool. Identical literals share ONE object there.\n"
                          "So two variables set to the same literal point to the same object. (To compare text, still use equals().)",
                          "String LITERAL (teks dalam kutip, tanpa new) masuk ke string pool. Literal yang sama dipake bareng, SATU object di sana.\n"
                          "Jadi dua variabel yang diisi literal yang sama nunjuk ke object yang sama. (Buat ngebandingin teks, tetep pake equals().)"),
                 pic='s1 ─┐\n    ├──→ [ "Hi" ]   (one object in the string pool)\ns2 ─┘\ns1 == s2  → true',
                 answer=["true"], why={"tf": ("Identical literals are shared from the string pool, so both point to one object: s1 == s2 is true.",
                                              "Literal yang sama dipake bareng dari string pool, jadi dua-duanya nunjuk satu object: s1 == s2 itu true.")},
                 tests=[dict(main='String s1 = "Welcome to Java!";\nString s2 = "Welcome to Java!";\nSystem.out.println(s1 == s2);', expect="true\n")]),
    "II-5": dict(concept=("Recall I-2 and I-15: java runs a CLASS, so you type the class name only.",
                          "Inget I-2 sama I-15: java ngejalanin CLASS, jadi lu ketik nama class-nya doang."),
                 pic=RUN_PIC,
                 answer=["false"], why={"tf": ("java wants the class name only: java ByteCode, no .class.",
                                               "java maunya nama class doang: java ByteCode, tanpa .class.")}),
    "II-6": dict(concept=("An abstract class is an unfinished blueprint:\n• you can't do new on it\n• it CAN have constructors, "
                          "but they only run through a subclass (super())\n• it's made to be extended",
                          "Abstract class itu cetakan yang belum jadi:\n• gak bisa di-new\n• BOLEH punya constructor, "
                          "tapi cuma jalan lewat subclass (super())\n• memang dibikin buat diturunin"),
                 pic=ABSTRACT + "\n\nnew Shape();    // ❌ compile error\nnew Square();   // ✅ prints \"Shape part built\"",
                 answer=["false"], why={"tf": ("new on an abstract class is a compile error. Its constructor runs only through a subclass's super().",
                                               "new ke abstract class itu compile error. Constructor-nya cuma jalan lewat super() punya subclass.")},
                 tests=[dict(classes=ABSTRACT, main="new Shape();", expect="COMPILE_ERROR"),
                        dict(classes=ABSTRACT, main="Shape s = new Square();\nSystem.out.println(s.area());", expect="Shape part built\n4.0\n")]),
    "II-7": dict(concept=("Same picture as II-6: an abstract class exists TO BE extended. The subclass fills in the abstract methods.",
                          "Gambarnya sama kayak II-6: abstract class ada BUAT diturunin. Subclass-nya yang ngisi method abstract-nya."),
                 pic=ABSTRACT,
                 answer=["true"], why={"tf": ("Extending is the whole point of an abstract class: subclasses fill in its abstract methods.",
                                              "Diturunin itu tujuan utama abstract class: subclass yang ngisi method abstract-nya.")},
                 tests=[dict(classes=ABSTRACT, main="System.out.println(new Square().area());", expect="Shape part built\n4.0\n")]),
    "II-8": dict(concept=("Recall the table from I-37.", "Inget tabel dari I-37."), table=dict(VIS, hl=[3]),
                 answer=["true"], why={"tf": ("public = visible from every package (you import it).", "public = keliatan dari semua package (tinggal di-import).")}),
    "II-9": dict(concept=("Recall the table from I-37.", "Inget tabel dari I-37."), table=dict(VIS, hl=[2]),
                 answer=["true"], why={"tf": ("protected = same package + subclasses in ANY package.", "protected = package sama + subclass di package MANA PUN.")}),
    "II-10": dict(concept=("x op= y is short for x = x op y. For an int they do exactly the same thing.",
                           "x op= y itu singkatan dari x = x op y. Buat int hasilnya persis sama."),
                  table=dict(head=[L("short", "singkat"), L("long", "panjang"), L("x = 10 → x", "x = 10 → x")],
                             rows=[["x += 3", "x = x + 3", "13"], ["x -= 3", "x = x - 3", "7"], ["x *= 3", "x = x * 3", "30"],
                                   ["x /= 3", "x = x / 3", "3"], ["x %= 3", "x = x % 3", "1"]]),
                  answer=["true"], why={"tf": ("For an int, number += 1 and number = number + 1 both add 1.",
                                               "Buat int, number += 1 sama number = number + 1 dua-duanya nambah 1.")},
                  tests=[dict(main='int a = 10, b = 10, c = 10, d = 10, e = 10;\na += 3; b -= 3; c *= 3; d /= 3; e %= 3;\n'
                                   'System.out.println(a + " " + b + " " + c + " " + d + " " + e);', expect="13 7 30 3 1\n")]),

    # ---------- III. Predict the output ----------
    "III-1": dict(concept=("A 2D array is a grid: matrix[row][column], both starting at 0. "
                           "A loop that changes only the row (matrix[i][1]) walks DOWN one column.",
                           "Array 2D itu kayak tabel: matrix[baris][kolom], dua-duanya mulai dari 0. "
                           "Loop yang cuma ngubah baris (matrix[i][1]) jalan TURUN di satu kolom."),
                  pic={"en": "int[][] g = {{1, 2},\n             {3, 4},\n             {5, 6}};\n\n          col 0  col 1\n row 0  [  1  ,  2  ]\n row 1  [  3  ,  4  ]\n row 2  [  5  ,  6  ]\n\n"
                             "g[2][0] = 5\nfor (i = 0; i < 3; i++) print(g[i][0] + \" \")  →  1 3 5",
                       "id": "int[][] g = {{1, 2},\n             {3, 4},\n             {5, 6}};\n\n         kolom 0 kolom 1\n baris 0 [  1  ,  2  ]\n baris 1 [  3  ,  4  ]\n baris 2 [  5  ,  6  ]\n\n"
                             "g[2][0] = 5\nfor (i = 0; i < 3; i++) print(g[i][0] + \" \")  →  1 3 5"},
                  q=Q1, hint=("matrix[i][1]: is the 1 the row or the column? Which number sits in that column in each row?",
                              "matrix[i][1]: angka 1-nya itu baris atau kolom? Angka apa yang ada di kolom itu di tiap baris?"),
                  tests=[dict(main='int[][] g = {{1, 2}, {3, 4}, {5, 6}};\nSystem.out.println(g[2][0]);\nfor (int i = 0; i < 3; i++)\n  System.out.print(g[i][0] + " ");',
                              expect="5\n1 3 5 ")]),
    "III-2": dict(concept=("++j and j++ both add 1 to j. The difference is WHAT VALUE they hand to the expression:\n"
                           "• ++j: add first, then use the new value\n• j++: use the old value, then add\n"
                           "And the expression is worked out left to right, so j may already be changed for the next part.",
                           "++j sama j++ dua-duanya nambah 1 ke j. Bedanya NILAI APA yang mereka kasih ke ekspresi:\n"
                           "• ++j: tambah dulu, baru pake nilai baru\n• j++: pake nilai lama, baru ditambah\n"
                           "Terus ekspresinya dikerjain kiri ke kanan, jadi j bisa udah berubah buat bagian berikutnya."),
                  trace=dict(code='int a = 5;\nint b = a++ + 10;\nint c = ++a + 10;\nSystem.out.println(a + " " + b + " " + c);',
                             steps=[(1, [["a", "5"]], "", "a = 5.", "a = 5."),
                                    (2, [["a", "6"], ["b", "15"]], "", "a++ hands the OLD 5 to the sum, then a becomes 6. b = 5 + 10 = 15.",
                                     "a++ ngasih nilai LAMA 5 ke penjumlahan, baru a jadi 6. b = 5 + 10 = 15."),
                                    (3, [["a", "7"], ["b", "15"], ["c", "17"]], "", "++a adds FIRST: a = 7, then 7 + 10 = 17.",
                                     "++a nambah DULUAN: a = 7, baru 7 + 10 = 17."),
                                    (4, [["a", "7"], ["b", "15"], ["c", "17"]], "7 15 17\n", "Prints a, b, c.", "Nge-print a, b, c.")],
                             test=dict(main='int a = 5;\nint b = a++ + 10;\nint c = ++a + 10;\nSystem.out.println(a + " " + b + " " + c);')),
                  q=QN, hint=("In ++j + j * 5: what is j right after ++j, before j * 5 is worked out? And j++ hands over which value?",
                              "Di ++j + j * 5: j berapa abis ++j, sebelum j * 5 diitung? Terus j++ ngasih nilai yang mana?")),
    "III-3": dict(concept=("split(regex) cuts a String at every match and gives back an array of the pieces.\n"
                           "[…] in a regex means \"any ONE of these characters\". So [,;] matches a comma OR a semicolon.",
                           "split(regex) motong String di tiap yang cocok dan ngasih balik array potongannya.\n"
                           "[…] di regex artinya \"salah SATU dari karakter ini\". Jadi [,;] cocok sama koma ATAU titik koma."),
                  table=dict(head=[L("code", "kode"), L("pieces", "potongan")],
                             rows=[['"a-b-c".split("-")', "[a, b, c]"], ['"1:2,3".split("[:,]")', "[1, 2, 3]"]]),
                  q=Q1, hint=("What does [,;] match? Cut \"A,B;C;D\" at each of those characters. How many pieces?",
                              "[,;] itu cocok sama apa? Potong \"A,B;C;D\" di tiap karakter itu. Jadi berapa potong?"),
                  tests=[dict(imports="import java.util.Arrays;",
                              main='System.out.println(Arrays.toString("a-b-c".split("-")));\nSystem.out.println(Arrays.toString("1:2,3".split("[:,]")));',
                              expect="[a, b, c]\n[1, 2, 3]\n")]),
    "III-4": dict(concept=("A 2D array is an array of rows, and each row is a normal 1D array. So values[row] can be passed to a method that takes int[].\n"
                           "m() is the classic \"largest so far\" loop. Watch it on one small row:",
                           "Array 2D itu array isi baris, dan tiap baris itu array 1D biasa. Jadi values[row] bisa dikirim ke method yang nerima int[].\n"
                           "m() itu loop klasik \"terbesar sejauh ini\". Liat dia jalan di satu baris kecil:"),
                  trace=dict(code="int[] list = {4, 9, 2};\nint v = list[0];\nfor (int i = 1; i < list.length; i++)\n  if (v < list[i])\n    v = list[i];\nSystem.out.println(v);",
                             steps=[(2, [["v", "4"]], "", "Start: the first value is the largest so far.", "Mulai: nilai pertama dianggap terbesar dulu."),
                                    (4, [["v", "4"], ["i", "1"]], "", "i = 1: is 4 < 9? Yes, a bigger one.", "i = 1: 4 < 9? Iya, ketemu yang lebih gede."),
                                    (5, [["v", "9"], ["i", "1"]], "", "v = 9.", "v = 9."),
                                    (4, [["v", "9"], ["i", "2"]], "", "i = 2: is 9 < 2? No, keep 9.", "i = 2: 9 < 2? Nggak, tetep 9."),
                                    (6, [["v", "9"]], "9\n", "The loop ends: 9 is the largest.", "Loop selesai: 9 yang terbesar.")],
                             test=dict(main="int[] list = {4, 9, 2};\nint v = list[0];\nfor (int i = 1; i < list.length; i++)\n  if (v < list[i])\n    v = list[i];\nSystem.out.println(v);")),
                  q=Q1, hint=("m() gives back the largest value of the row it gets. What's the largest in each of the 2 rows?",
                              "m() ngasih balik nilai terbesar dari baris yang dia terima. Yang terbesar di tiap 2 baris itu berapa?")),
    "III-5": dict(concept=("Same rule as III-2, and one more thing: x++ changes x IMMEDIATELY, in the middle of the expression. "
                           "So an x read later in the same line already sees the new value.",
                           "Aturannya sama kayak III-2, tambah satu: x++ ngubah x SAAT ITU JUGA, di tengah ekspresi. "
                           "Jadi x yang dibaca belakangan di baris yang sama udah ngeliat nilai baru."),
                  trace=dict(code='int a = 3;\nint b = a++ + a;\nSystem.out.println(a + " " + b);',
                             steps=[(1, [["a", "3"]], "", "a = 3.", "a = 3."),
                                    (2, [["a", "4"], ["b", "7"]], "", "a++ hands 3 to the sum and a becomes 4 right away. The right a is already 4: 3 + 4 = 7.",
                                     "a++ ngasih 3 ke penjumlahan dan a langsung jadi 4. a yang kanan udah 4: 3 + 4 = 7."),
                                    (3, [["a", "4"], ["b", "7"]], "4 7\n", "Prints a and b.", "Nge-print a sama b.")],
                             test=dict(main='int a = 3;\nint b = a++ + a;\nSystem.out.println(a + " " + b);')),
                  q=QN, hint=("After x++ hands over its old value, what is x when the right-hand x is read?",
                              "Abis x++ ngasih nilai lamanya, x berapa pas x yang kanan dibaca?")),
    "III-6": dict(concept=("Recall Bab 9.8: a method gets a COPY of what you pass.\n• object or array → a copy of the address → same object, changes show outside\n"
                           "• primitive → a copy of the value → the caller's variable never changes",
                           "Inget Bab 9.8: method dapet FOTOKOPI dari yang lu kirim.\n• object atau array → fotokopi alamat → object yang sama, perubahannya keliatan di luar\n"
                           "• primitif → fotokopi nilai → variabel si pemanggil gak pernah berubah"),
                  trace=dict(code='static void bump(int[] arr, int n) {\n  arr[0]++;\n  n++;\n}\n\nint[] box = {0};     // in main\nint n = 0;\n'
                                  'bump(box, n);\nbump(box, n);\nSystem.out.println(box[0] + " " + n);',
                             steps=[(6, [["box", "→ [0]"]], "", "box points to an array holding 0.", "box nunjuk ke array isi 0."),
                                    (7, [["box", "→ [0]"], ["n", "0"]], "", "n = 0.", "n = 0."),
                                    (2, [["box", "→ [1]"], ["n", "0"], ["arr", "→ same array"]], "",
                                     "1st call: arr is a copy of the ADDRESS → the same array. arr[0]++ → box sees 1.",
                                     "Panggilan 1: arr itu fotokopi ALAMAT → array yang sama. arr[0]++ → box ngeliat 1."),
                                    (3, [["box", "→ [1]"], ["n", "0"], ["bump's n", "1"]], "", "n++ changes only bump's copy.", "n++ cuma ngubah fotokopi punya bump."),
                                    (9, [["box", "→ [2]"], ["n", "0"]], "", "2nd call: the same again → box[0] = 2, main's n is still 0.",
                                     "Panggilan 2: sama lagi → box[0] = 2, n punya main tetep 0."),
                                    (10, [["box", "→ [2]"], ["n", "0"]], "2 0\n", "Prints 2 0.", "Nge-print 2 0.")],
                             test=dict(extra="static void bump(int[] arr, int n) {\n  arr[0]++;\n  n++;\n}",
                                       main='int[] box = {0};\nint n = 0;\nbump(box, n);\nbump(box, n);\nSystem.out.println(box[0] + " " + n);')),
                  q=QN, hint=("Which constructor does new Count() use, so what does count start at? c.count++ changes which object? times++ changes whose times?",
                              "new Count() pake constructor yang mana, jadi count mulai dari berapa? c.count++ ngubah object yang mana? times++ ngubah times punya siapa?")),
    "III-7": dict(concept=("Nested loops: the outer loop makes the ROWS, the inner loop fills ONE row. "
                           "The inner loop starts over (j = 1) on every row.",
                           "Loop bersarang: loop luar bikin BARIS-nya, loop dalam ngisi SATU baris. "
                           "Loop dalam mulai ulang (j = 1) di tiap baris."),
                  trace=dict(code='int i = 1;\nwhile (i <= 2) {\n  int j = 1;\n  while (j <= i) {\n    System.out.print("*");\n    j++;\n  }\n'
                                  '  System.out.println();\n  i++;\n}',
                             steps=[(1, [["i", "1"]], "", "Row counter i = 1.", "Penghitung baris i = 1."),
                                    (3, [["i", "1"], ["j", "1"]], "", "Row 1: j starts at 1.", "Baris 1: j mulai dari 1."),
                                    (5, [["i", "1"], ["j", "1"]], "*", "1 <= 1 → print *.", "1 <= 1 → print *."),
                                    (6, [["i", "1"], ["j", "2"]], "*", "j = 2. 2 <= 1 is false → the row is done.", "j = 2. 2 <= 1 false → barisnya selesai."),
                                    (8, [["i", "1"], ["j", "2"]], "*\n", "println() ends row 1.", "println() nutup baris 1."),
                                    (3, [["i", "2"], ["j", "1"]], "*\n", "i = 2. Row 2: j starts over at 1.", "i = 2. Baris 2: j mulai ulang dari 1."),
                                    (5, [["i", "2"], ["j", "1"]], "*\n*", "Print *.", "Print *."),
                                    (5, [["i", "2"], ["j", "2"]], "*\n**", "j = 2, 2 <= 2 → print * again.", "j = 2, 2 <= 2 → print * lagi."),
                                    (8, [["i", "2"], ["j", "3"]], "*\n**\n", "j = 3 > 2 → row done, println(). Then i = 3 > 2 → all done.",
                                     "j = 3 > 2 → baris selesai, println(). Terus i = 3 > 2 → semua selesai.")],
                             test=dict(main='int i = 1;\nwhile (i <= 2) {\n  int j = 1;\n  while (j <= i) {\n    System.out.print("*");\n    j++;\n  }\n'
                                            '  System.out.println();\n  i++;\n}')),
                  q=QN, hint=("Row i prints the numbers 1 to i. Is the space printed after every number, or only between them?",
                              "Baris i nge-print angka 1 sampe i. Spasinya dicetak abis tiap angka, atau cuma di antara angka?")),
    "III-8": dict(concept=("Recall Bab 9.6: an instance field gives EVERY object its own copy. A static field is ONE copy shared by all objects.",
                           "Inget Bab 9.6: field instance ngasih TIAP object salinan sendiri. Field static itu SATU salinan buat semua object."),
                  table=dict(head=[L("after", "setelah"), L("cup1.mine", "cup1.mine"), L("cup2.mine", "cup2.mine"), "Cup.all"],
                             rows=[["new Cup() #1", "1", "-", "1"], ["new Cup() #2", "1", "1", "2"]],
                             caption={"en": "class Cup { int mine; static int all; Cup() { mine++; all++; } }",
                                      "id": "class Cup { int mine; static int all; Cup() { mine++; all++; } }"}),
                  q=QN, hint=("i: each new Foo gets its own i, starting at 0. s: one shared by all. What's s after the 1st, 2nd and 3rd new?",
                              "i: tiap new Foo dapet i sendiri, mulai dari 0. s: satu buat semua. s berapa abis new ke-1, ke-2, ke-3?"),
                  tests=[dict(classes="class Cup {\n  int mine;\n  static int all;\n  Cup() { mine++; all++; }\n}",
                              main='Cup c1 = new Cup();\nCup c2 = new Cup();\nSystem.out.println(c1.mine + " " + c2.mine + " " + Cup.all);', expect="1 1 2\n")]),

    # ---------- IV. Programming tasks ----------
    "IV-1": dict(body=task_body("Task: read the investment amount, the annual interest rate (in %) and the number of years, then print the future value.\n"
                                "Teacher's sample: 1000 / 4.25 / 1 → Accumulated value is 1043.34",
                                "Soal: baca jumlah investasi, bunga tahunan (dalam %) sama jumlah tahun, terus print nilai masa depannya.\n"
                                "Contoh dari guru: 1000 / 4.25 / 1 → Accumulated value is 1043.34"),
                 concept=("Formula:  futureValue = amount × (1 + monthlyRate) ^ (years × 12)\n"
                          "Plan:\n1. Read amount (double), annual rate (double), years (int) with a Scanner\n"
                          "2. monthlyRate = annualRate / 1200   (÷ 100 for the %, ÷ 12 for one month)\n"
                          "3. Use Math.pow(1 + monthlyRate, years * 12)\n4. Print with printf(\"%.2f\")\n"
                          "⚠️ Traps: forgetting ÷ 100, or using years instead of months as the power.",
                          "Rumus:  nilaiNanti = jumlah × (1 + bungaBulanan) ^ (tahun × 12)\n"
                          "Rencana:\n1. Baca jumlah (double), bunga tahunan (double), tahun (int) pake Scanner\n"
                          "2. bungaBulanan = bungaTahunan / 1200   (÷ 100 buat persennya, ÷ 12 buat sebulan)\n"
                          "3. Pake Math.pow(1 + bungaBulanan, tahun * 12)\n4. Print pake printf(\"%.2f\")\n"
                          "⚠️ Jebakan: lupa ÷ 100, atau pangkatnya pake tahun, bukan bulan."),
                 q=("For the input 1000 / 3.25 / 1, what value does it print?", "Kalau inputnya 1000 / 3.25 / 1, nilai yang kecetak berapa?"),
                 accept=["1032.99", "1032.98", "Accumulated value is 1032.99", "Accumulated value is 1032.98"],
                 hint=("monthlyRate = 3.25 / 1200 and there are 12 months. Work out 1000 × (1 + monthlyRate)^12, to 2 decimals.",
                       "bungaBulanan = 3.25 / 1200 dan ada 12 bulan. Itung 1000 × (1 + bungaBulanan)^12, 2 desimal."),
                 tests=[dict(model=True, stdin="1000\n3.25\n1\n",
                             expect="Enter investment amount: Enter annual interest rate: Enter number of years: Accumulated value is 1032.99\n"),
                        dict(model=True, stdin="1000\n4.25\n1\n",
                             expect="Enter investment amount: Enter annual interest rate: Enter number of years: Accumulated value is 1043.34\n")]),
    "IV-2": dict(body=task_body("Task: read one letter and print the number on a phone keypad that has it.\nTeacher's sample: A → The corresponding number is 2",
                                "Soal: baca satu huruf terus print angka di keypad telepon yang ada huruf itu.\nContoh dari guru: A → The corresponding number is 2"),
                 concept=("Plan:\n1. Read a String with input.next() and take the first char: charAt(0)\n"
                          "2. Character.toUpperCase(...) so lowercase works too\n"
                          "3. Letters are consecutive numbers (I-4), so a range check covers a whole key: ch >= 'P' && ch <= 'S'\n"
                          "4. Anything else → \"… is an invalid input\"\n"
                          "⚠️ Trap: 7 (PQRS) and 9 (WXYZ) have FOUR letters, the others have three.",
                          "Rencana:\n1. Baca String pake input.next() terus ambil char pertama: charAt(0)\n"
                          "2. Character.toUpperCase(...) biar huruf kecil juga jalan\n"
                          "3. Huruf itu angka yang urut (I-4), jadi cek rentang bisa nyakup satu tombol: ch >= 'P' && ch <= 'S'\n"
                          "4. Selain itu → \"… is an invalid input\"\n"
                          "⚠️ Jebakan: 7 (PQRS) sama 9 (WXYZ) isinya EMPAT huruf, yang lain tiga."),
                 table=dict(head=[L("key", "tombol"), L("letters", "huruf")],
                            rows=[[k, v] for k, v in zip("23456789", ("ABC", "DEF", "GHI", "JKL", "MNO", "PQRS", "TUV", "WXYZ"))], hl=[5, 7]),
                 q=("For the input D, what number does it print?", "Kalau inputnya D, angka yang kecetak berapa?"),
                 accept=["3", "The corresponding number is 3"],
                 hint=("Which key has D on it? Look at the keypad table.", "Tombol mana yang ada huruf D? Liat tabel keypad-nya."),
                 tests=[dict(model=True, stdin="D\n", expect="Enter a letter: The corresponding number is 3\n"),
                        dict(model=True, stdin="s\n", expect="Enter a letter: The corresponding number is 7\n"),
                        dict(model=True, stdin="+\n", expect="Enter a letter: + is an invalid input\n")]),
    "IV-3": dict(body=task_body("Task: a rectangle is centred at (0, 0), 10 wide and 5 high. Read a point (x, y) and say whether it's inside.\n"
                                "Teacher's sample: 2 2 → Point (2.0, 2.0) is in the rectangle",
                                "Soal: persegi panjang di tengah (0, 0), lebar 10, tinggi 5. Baca titik (x, y) terus bilang dia di dalam atau nggak.\n"
                                "Contoh dari guru: 2 2 → Point (2.0, 2.0) is in the rectangle"),
                 concept=("Inside means the point is close enough to the centre on BOTH axes:\n"
                          "   |x| <= 10 / 2   AND   |y| <= 5 / 2\n"
                          "Plan:\n1. Read x and y as double\n2. Math.abs(x) gives the distance on one axis\n3. Combine both tests with &&\n"
                          "⚠️ Traps: 5 / 2 in int math is 2, so write 5.0 / 2. Reading doubles makes 2 print as 2.0, like the sample.",
                          "Di dalam artinya titiknya cukup deket ke tengah di DUA sumbu:\n"
                          "   |x| <= 10 / 2   DAN   |y| <= 5 / 2\n"
                          "Rencana:\n1. Baca x sama y sebagai double\n2. Math.abs(x) ngasih jarak di satu sumbu\n3. Gabungin dua tes pake &&\n"
                          "⚠️ Jebakan: 5 / 2 di itungan int itu 2, jadi tulis 5.0 / 2. Baca pake double biar 2 kecetak 2.0, kayak contohnya."),
                 pic=" (-5, 2.5) ┌───────────────────┐ (5, 2.5)\n           │                   │\n           │       (0,0)       │\n"
                     "           │                   │\n(-5, -2.5) └───────────────────┘ (5, -2.5)",
                 q=("For the input 6 4, is the point in the rectangle? (in / not in)", "Kalau inputnya 6 4, titiknya di dalam persegi panjang? (in / not in)"),
                 accept=["not in", "Point (6.0, 4.0) is not in the rectangle", "not in the rectangle"],
                 hint=("Is |6| <= 5? Is |4| <= 2.5? Inside needs BOTH to be true.", "|6| <= 5? |4| <= 2.5? Di dalam itu butuh DUA-DUANYA true."),
                 tests=[dict(model=True, stdin="6 4\n", expect="Enter a point with two coordinates: Point (6.0, 4.0) is not in the rectangle\n"),
                        dict(model=True, stdin="2 2\n", expect="Enter a point with two coordinates: Point (2.0, 2.0) is in the rectangle\n"),
                        dict(main="System.out.println(5 / 2);\nSystem.out.println(5.0 / 2);", expect="2\n2.5\n")]),
    "IV-4": dict(body=task_body("Task: read integers until 0. Print the largest one and how many times it appears (the 0 doesn't count).\n"
                                "Teacher's sample: 3 5 2 5 5 5 0 → largest 5, count 4",
                                "Soal: baca bilangan bulat sampe ketemu 0. Print yang terbesar dan berapa kali dia muncul (0-nya gak diitung).\n"
                                "Contoh dari guru: 3 5 2 5 5 5 0 → terbesar 5, muncul 4 kali"),
                 concept=("Two ideas together:\n• a sentinel loop: keep reading until the special value 0, and don't process the 0\n"
                          "• a running max with a counter: bigger → new max, count = 1; equal → count++\n"
                          "Start with max = the FIRST number (not 0, or all-negative input breaks). Watch it on 3 5 5 2 0:",
                          "Dua ide sekaligus:\n• loop sentinel: baca terus sampe ketemu nilai khusus 0, dan 0-nya gak diproses\n"
                          "• max berjalan plus penghitung: lebih gede → max baru, count = 1; sama → count++\n"
                          "Mulai dengan max = angka PERTAMA (bukan 0, nanti input negatif semua jadi rusak). Liat dia jalan di 3 5 5 2 0:"),
                 trace=dict(code='int[] in = {3, 5, 5, 2, 0};\nint max = in[0], count = 1;\nfor (int k = 1; in[k] != 0; k++) {\n'
                                 '  if (in[k] > max) { max = in[k]; count = 1; }\n  else if (in[k] == max) count++;\n}\nSystem.out.println(max + " " + count);',
                            steps=[(2, [["max", "3"], ["count", "1"]], "", "The first number is the largest so far, seen once.", "Angka pertama dianggap terbesar, keliatan sekali."),
                                   (4, [["max", "5"], ["count", "1"], ["k", "1"]], "", "5 > 3 → new max, start counting again: count = 1.",
                                    "5 > 3 → max baru, ngitung ulang: count = 1."),
                                   (5, [["max", "5"], ["count", "2"], ["k", "2"]], "", "5 == max → count++.", "5 == max → count++."),
                                   (5, [["max", "5"], ["count", "2"], ["k", "3"]], "", "2 is smaller → nothing changes.", "2 lebih kecil → gak ada yang berubah."),
                                   (3, [["max", "5"], ["count", "2"], ["k", "4"]], "", "in[4] is 0, the sentinel → stop. The 0 isn't counted.",
                                    "in[4] itu 0, sentinel-nya → berhenti. 0-nya gak diitung."),
                                   (7, [["max", "5"], ["count", "2"]], "5 2\n", "Largest 5, seen 2 times.", "Terbesar 5, muncul 2 kali.")],
                            test=dict(main='int[] in = {3, 5, 5, 2, 0};\nint max = in[0], count = 1;\nfor (int k = 1; in[k] != 0; k++) {\n'
                                           '  if (in[k] > max) { max = in[k]; count = 1; }\n  else if (in[k] == max) count++;\n}\nSystem.out.println(max + " " + count);')),
                 q=("For the input 3 6 5 4 2 4 5 4 5 5 0: the largest number and its count? (two numbers, like 5 4)",
                    "Kalau inputnya 3 6 5 4 2 4 5 4 5 5 0: angka terbesar sama jumlah munculnya? (dua angka, kayak 5 4)"),
                 accept=["6 1", "6, 1", "largest 6, count 1"],
                 hint=("Is anything bigger than 6 in the list? How many 6s are there?", "Ada yang lebih gede dari 6 di daftarnya? 6-nya ada berapa?"),
                 tests=[dict(model=True, stdin="3 6 5 4 2 4 5 4 5 5 0\n",
                             expect="Enter numbers: The largest number is 6\nThe occurrence count of the largest number is 1\n"),
                        dict(model=True, stdin="3 5 2 5 5 5 0\n",
                             expect="Enter numbers: The largest number is 5\nThe occurrence count of the largest number is 4\n")]),
}
