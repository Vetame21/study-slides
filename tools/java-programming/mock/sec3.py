"""Mock Guru I-26 … I-40: the concept behind each question, and why each wrong option is wrong (checked with the JDK)."""

T, F = "true", "false"
L = lambda en, id_: {"en": en, "id": id_}  # a table cell in both languages
Y, N = "✅", "❌"

GRADE = ('public class SHello{\n  public static void main(String[] args) {\n    System.out.print("The grade is ");\n'
         '    printGrade(76.4);\n\n    System.out.print("The grade is ");\n    printGrade(89.9);\n  }\n\n'
         '  public static RET printGrade(double score) {\n    if (score >= 90.0) {\n      System.out.println(\'A\');\n    }\n'
         '    else if (score >= 80.0) {\n      System.out.println(\'B\');\n    }\n    else if (score >= 70.0) {\n'
         '      System.out.println(\'C\');\n    }\n    else if (score >= 60.0) {\n      System.out.println(\'D\');\n    }\n'
         '    else {\n      System.out.println(\'F\');\n    }\n  }\n}\n')

MOCK = {
    "I-26": dict(
        concept=("Same rule as I-5: substring(begin, end) takes begin up to end − 1.\n"
                 "Starting at 0 is a handy pattern: s.substring(0, n) = the first n characters.",
                 "Aturannya sama kayak I-5: substring(begin, end) ngambil begin sampe end − 1.\n"
                 "Mulai dari 0 itu pola yang sering kepake: s.substring(0, n) = n karakter pertama."),
        pic={"en": '"Java".substring(0, 2)\n\n J   a   v   a\n 0   1   2   3\n ↑       ↑\n begin   end (NOT taken)\n→ "Ja"  = the first 2 characters',
             "id": '"Java".substring(0, 2)\n\n J   a   v   a\n 0   1   2   3\n ↑       ↑\n begin   end (GAK diambil)\n→ "Ja"  = 2 karakter pertama'},
        answer=["a"],
        why={"b": ('"HelloSc" has 7 letters, but the length must be 5 − 0 = 5.', '"HelloSc" isinya 7 huruf, padahal panjangnya harus 5 − 0 = 5.'),
             "c": ('"elloS" starts at index 1, but begin is 0.', '"elloS" mulai dari indeks 1, padahal begin-nya 0.'),
             "d": ('"HelloS" takes index 5 too, but end is NOT included.', '"HelloS" ikut ngambil indeks 5, padahal end GAK ikut.')},
        tests=[dict(main='System.out.println("Java".substring(0, 2));\nSystem.out.println("HelloScut".substring(0, 5));', expect="Ja\nHello\n")]),

    "I-27": dict(
        concept=("+ is worked out LEFT to RIGHT, two things at a time.\n"
                 "• number + number = adding\n"
                 "• as soon as one side is a String, + glues text, and the result is a String\n"
                 "So where the String sits changes everything:",
                 "+ dikerjain dari KIRI ke KANAN, dua-dua.\n"
                 "• angka + angka = dijumlah\n"
                 "• begitu salah satu sisinya String, + nempelin teks, dan hasilnya String\n"
                 "Jadi posisi String-nya ngubah semuanya:"),
        table=dict(head=[L("expression", "ekspresi"), L("step by step", "langkah demi langkah"), L("result", "hasil")],
                   rows=[['1 + 2 + "A"', '3 + "A"', "3A"], ['"A" + 1 + 2', '"A1" + 2', "A12"], ['"A" + (1 + 2)', '"A" + 3', "A3"]]),
        answer=["a"],
        why={"b": ('Java6 would need 1 + 2 + 3 added as numbers first, but "Java" comes first, so everything is glued.',
                   'Java6 berarti 1 + 2 + 3 dijumlah dulu, padahal "Java" ada di depan, jadi semuanya ditempel.'),
             "c": ("There's no way to get 15: no numbers are ever added here, the digits are glued one by one.",
                   "Gak ada cara dapet 15: gak ada angka yang dijumlah di sini, digitnya ditempel satu-satu."),
             "d": ('Java33 would mean 1 + 2 was added first. But "Java" + 1 comes first and is already text.',
                   'Java33 berarti 1 + 2 dijumlah duluan. Padahal "Java" + 1 duluan dan udah jadi teks.'),
             "e": ("String + number is legal: the number turns into text.", "String + angka itu sah: angkanya jadi teks.")},
        tests=[dict(main='System.out.println(1 + 2 + "A");\nSystem.out.println("A" + 1 + 2);\nSystem.out.println("A" + (1 + 2));\n'
                         'System.out.println("Java" + 1 + 2 + 3);', expect="3A\nA12\nA3\nJava123\n")]),

    "I-28": dict(
        concept=("do { … } while (test); runs the body FIRST and checks AFTER. So it always runs at least once.\n"
                 "A plain while checks first and might run 0 times. Watch a do-while whose test is false from the start:",
                 "do { … } while (tes); ngejalanin isinya DULU, ngeceknya BELAKANGAN. Jadi minimal jalan sekali.\n"
                 "while biasa ngecek duluan, jadi bisa jalan 0 kali. Liat do-while yang tes-nya udah false dari awal:"),
        trace=dict(
            code='int count = 5;\ndo {\n  System.out.println("hi");\n  count++;\n} while (count < 3);',
            steps=[(1, [["count", "5"]], "", "count = 5. Already, 5 < 3 is false.", "count = 5. Dari awal, 5 < 3 udah false."),
                   (3, [["count", "5"]], "hi\n", "But do-while doesn't check yet: the body runs first.", "Tapi do-while belum ngecek: isinya jalan dulu."),
                   (4, [["count", "6"]], "hi\n", "count++ → 6.", "count++ → 6."),
                   (5, [["count", "6"]], "hi\n", "Now the check: 6 < 3 is false → stop. It still ran once. A plain while would print nothing.",
                    "Baru dicek: 6 < 3 false → berhenti. Tetep jalan sekali. while biasa gak bakal nge-print apa-apa.")],
            test=dict(main='int count = 5;\ndo {\n  System.out.println("hi");\n  count++;\n} while (count < 3);')),
        answer=["a"],
        why={"b": ("3 misses one. It prints while count is 0, 1, 2 and 3: that's 4 times.", "3 kurang satu. Dia nge-print pas count 0, 1, 2, dan 3: itu 4 kali."),
             "c": ("Too few: list the values of count when it prints: 0, 1, 2, 3.", "Kekurangan: tulis nilai count pas nge-print: 0, 1, 2, 3."),
             "d": ("It doesn't stop after one: count < 4 stays true until count is 4.", "Dia gak berhenti abis sekali: count < 4 tetep true sampe count 4."),
             "e": ("A do-while always runs at least once.", "do-while pasti jalan minimal sekali.")},
        tests=[dict(main='int count = 0;\ndo {\n  System.out.println("Welcome to Java");\n  count++;\n} while (count < 4);',
                    expect="Welcome to Java\n" * 4)]),

    "I-29": dict(
        concept=("Java passes a primitive (int, double…) BY VALUE: the method gets a COPY. "
                 "Whatever the method does to its copy, the caller's variable doesn't change.",
                 "Java ngirim primitif (int, double…) BY VALUE: method-nya dapet FOTOKOPI-nya. "
                 "Mau diapain juga fotokopinya di dalam method, variabel si pemanggil gak berubah."),
        trace=dict(
            code="static void twice(int x) {\n  x = x * 2;\n}\n\nint a = 5;          // in main\ntwice(a);\nSystem.out.println(a);",
            steps=[(5, [["a", "5"]], "", "a = 5.", "a = 5."),
                   (6, [["a", "5"]], "", "twice(a): the method gets a COPY of the value 5.", "twice(a): method-nya dapet FOTOKOPI nilai 5."),
                   (1, [["a", "5"], ["x", "5"]], "", "x is the copy. a and x are two different boxes.", "x itu fotokopinya. a sama x itu dua kotak yang beda."),
                   (2, [["a", "5"], ["x", "10"]], "", "Only the copy changes: x = 10.", "Yang berubah cuma fotokopinya: x = 10."),
                   (7, [["a", "5"]], "5\n", "Back in main, x is gone and a is still 5.", "Balik ke main, x udah ilang, a tetep 5.")],
            test=dict(extra="static void twice(int x) {\n  x = x * 2;\n}", main="int a = 5;\ntwice(a);\nSystem.out.println(a);")),
        answer=["c"],
        why={"a": ("0 is n at the end, inside the method. n is a copy, k is a different variable.", "0 itu n di akhir, di dalam method. n itu fotokopi, k variabel lain."),
             "b": ("n counts down 2 → 1 → 0, but that's the copy. k never changes.", "n ngitung mundur 2 → 1 → 0, tapi itu fotokopinya. k gak pernah berubah."),
             "d": ("Nothing ever adds to k.", "Gak ada yang pernah nambahin k.")},
        tests=[dict(extra="static void nPrint(String message, int n) {\n  while (n > 0) {\n    System.out.print(message);\n    n--;\n  }\n}",
                    main='int k = 2;\nnPrint("A message", k);\nSystem.out.println(k);', expect="A messageA message2\n")]),

    "I-30": dict(
        concept=("Same picture as I-6: indexes go from 0 to length − 1. So the highest index is ALWAYS length − 1.\n"
                 "Asking for index length crashes with ArrayIndexOutOfBoundsException.",
                 "Gambarnya sama kayak I-6: indeks dari 0 sampe length − 1. Jadi indeks paling gede SELALU length − 1.\n"
                 "Minta indeks length bakal crash: ArrayIndexOutOfBoundsException."),
        pic={"en": "char[] c = {'x', 'y', 'z'};\n\n index:   0     1     2\n        ['x'] ['y'] ['z']\n\n c.length = 3     highest index = 3 − 1 = 2     c[3] → crash",
             "id": "char[] c = {'x', 'y', 'z'};\n\n indeks:  0     1     2\n        ['x'] ['y'] ['z']\n\n c.length = 3     indeks terbesar = 3 − 1 = 2     c[3] → crash"},
        answer=["c"],
        why={"a": ("6 is the last VALUE, not an index.", "6 itu NILAI terakhir, bukan indeks."),
             "b": ("5 is the LENGTH. Indexes stop one before it.", "5 itu LENGTH-nya. Indeks berhenti satu sebelumnya."),
             "d": ("One short: 5 values → indexes 0, 1, 2, 3, 4.", "Kurang satu: 5 nilai → indeks 0, 1, 2, 3, 4."),
             "e": ("2 is the first value.", "2 itu nilai pertama.")},
        tests=[dict(main="double[] list = {2, 3, 4, 5, 6};\nSystem.out.println(list[list.length - 1]);\nSystem.out.println(list.length - 1);", expect="6.0\n4\n"),
               dict(main="double[] list = {2, 3, 4, 5, 6};\nSystem.out.println(list[5]);", expect="EXC:ArrayIndexOutOfBoundsException")]),

    "I-31": dict(
        concept=("main is static: it runs without any object, so there's no this.\n"
                 "That decides what main can call directly:",
                 "main itu static: dia jalan tanpa object, jadi gak ada this.\n"
                 "Itu yang nentuin main bisa langsung manggil apa:"),
        table=dict(head=[L("from static main", "dari main (static)"), L("compiles?", "bisa dikompilasi?")],
                   rows=[["staticMethod();", Y], ["instanceMethod();", N], ["new Main().instanceMethod();", Y]],
                   caption={"en": "An instance method needs an object to run on. Make one first, then call it through the dot.",
                            "id": "Method instance butuh object buat dijalanin. Bikin object-nya dulu, terus panggil pake titik."}),
        answer=["b"],
        why={"a": ("An instance method needs an object, and static main has none. Calling it directly is a compile error.",
                   "Method instance butuh object, padahal main yang static gak punya. Manggil langsung = compile error."),
             "c": ("Not both: the instance version doesn't compile.", "Gak dua-duanya: versi instance gak bisa dikompilasi.")},
        tests=[dict(extra='static void staticMethod() { System.out.println("s"); }\nvoid instanceMethod() { System.out.println("i"); }',
                    main="staticMethod();\nnew Main().instanceMethod();", expect="s\ni\n"),
               dict(extra='void instanceMethod() { System.out.println("i"); }', main="instanceMethod();", expect="COMPILE_ERROR")]),

    "I-32": dict(
        concept=("Where you declare a variable decides what it's called:",
                 "Tempat lu deklarasiin variabel nentuin namanya:"),
        table=dict(head=[L("declared…", "dideklarasiin…"), L("name", "namanya"), L("default value?", "ada nilai default?")],
                   rows=[[L("inside a method (or its block)", "di dalam method (atau blok-nya)"), "local variable", L("no: give it a value first", "nggak: kasih nilai dulu")],
                         [L("in the class, outside methods", "di class, di luar method"), "field (instance / static)", L("yes: 0, false, null…", "ada: 0, false, null…")]],
                   caption={"en": "Java has no \"global\" variables. A local variable exists only while its method runs.",
                            "id": "Java gak punya variabel \"global\". Variabel lokal cuma ada selama method-nya jalan."}),
        answer=["a"],
        why={"b": ("Java has no global variables. The closest thing is a static field.", "Java gak punya variabel global. Yang paling mirip itu field static."),
             "c": ("\"Method variable\" isn't a Java term.", "\"Method variable\" bukan istilah Java."),
             "d": ("\"Block variable\" isn't the term either: a variable in a block is still called local.",
                   "\"Block variable\" juga bukan istilahnya: variabel di dalam blok tetep disebut lokal.")},
        tests=[dict(main="int x;\nSystem.out.println(x);", expect="COMPILE_ERROR")]),

    "I-33": dict(
        concept=("Same rule as I-27 (left to right), plus one more: parentheses are worked out FIRST, "
                 "and inside them it's plain number math.",
                 "Aturannya sama kayak I-27 (kiri ke kanan), tambah satu: kurung dikerjain DULUAN, "
                 "dan di dalam kurung itu itungan angka biasa."),
        table=dict(head=[L("expression", "ekspresi"), L("step by step", "langkah demi langkah"), L("result", "hasil")],
                   rows=[['"Go" + 7 + 5', '"Go7" + 5', "Go75"], ['"Go" + (7 + 5)', '"Go" + 12', "Go12"], ['7 + 5 + "Go"', '12 + "Go"', "12Go"]]),
        answer=["a"],
        why={"b": ('Come718 would need 7 + 11 = 18 as numbers, but "Come" + 7 is already text.', 'Come718 berarti 7 + 11 = 18 dijumlah, padahal "Come" + 7 udah jadi teks.'),
             "c": ("Come756 ignores the parentheses: (5 + 6) is worked out first, as numbers → 11.", "Come756 itu nyuekin kurung: (5 + 6) dikerjain duluan sebagai angka → 11."),
             "d": ('Come18 would add 7 to 11, but 7 is glued to "Come" first.', 'Come18 berarti 7 dijumlah sama 11, padahal 7 udah ditempel ke "Come" duluan.')},
        tests=[dict(main='System.out.println("Go" + 7 + 5);\nSystem.out.println("Go" + (7 + 5));\nSystem.out.println(7 + 5 + "Go");\n'
                         'System.out.println("Come" + 7 + (5 + 6));', expect="Go75\nGo12\n12Go\nCome711\n")]),

    "I-34": dict(
        concept=("A constructor CAN call another constructor, as its first line:\n"
                 "• this(...) → another constructor of the same class\n"
                 "• super(...) → a constructor of the parent class\n"
                 "And a constructor never has a return type.",
                 "Constructor BISA manggil constructor lain, di baris pertamanya:\n"
                 "• this(...) → constructor lain di class yang sama\n"
                 "• super(...) → constructor punya parent class\n"
                 "Terus constructor gak pernah punya return type."),
        pic="class Box {\n  int size;\n  Box()         { this(10); }          // calls Box(int)\n  Box(int size) { this.size = size; }\n}\n\nnew Box().size  →  10",
        answer=["d"],
        why={"a": ("The opposite: this(...) and super(...) do exactly that.", "Kebalikannya: this(...) sama super(...) emang buat itu."),
             "b": ("A constructor has NO return type and returns nothing.", "Constructor GAK punya return type dan gak ngembaliin apa-apa."),
             "c": ("A class can have one constructor, or none written (Java adds a default one).",
                   "Class boleh punya satu constructor, atau gak nulis sama sekali (Java nambahin yang default).")},
        tests=[dict(classes="class Box {\n  int size;\n  Box()         { this(10); }\n  Box(int size) { this.size = size; }\n}",
                    main="System.out.println(new Box().size);", expect="10\n")]),

    "I-35": dict(
        concept=("new B() runs the PARENT's constructor first (the hidden super()), and only then B's own constructor body.\n"
                 "So anything B's constructor changes happens AFTER A's constructor already printed.",
                 "new B() ngejalanin constructor PARENT-nya dulu (super() yang gak keliatan), baru isi constructor B sendiri.\n"
                 "Jadi apa pun yang diubah constructor B kejadiannya SETELAH constructor A udah nge-print."),
        trace=dict(
            code='class A {\n  int i = 7;\n  A() { System.out.println("A sees " + i); }\n}\nclass B extends A {\n  B() {\n'
                 '    // super();   ← runs A() first\n    i = 60;\n    System.out.println("B sees " + i);\n  }\n}\n\nnew B();   // in main',
            steps=[(13, [], "", "new B() → B's constructor.", "new B() → constructor B."),
                   (7, [], "", "Its hidden first line: super() → A's part is built first.", "Baris pertamanya yang gak keliatan: super() → bagian A dibangun dulu."),
                   (2, [["i", "7"]], "", "A's field starts at 7.", "Field punya A mulai dari 7."),
                   (3, [["i", "7"]], "A sees 7\n", "A's constructor prints: i is still 7.", "Constructor A nge-print: i masih 7."),
                   (8, [["i", "60"]], "A sees 7\n", "NOW B's body runs and changes i to 60. Too late for A's print.",
                    "BARU isi constructor B jalan dan ngubah i jadi 60. Telat buat print-nya A."),
                   (9, [["i", "60"]], "A sees 7\nB sees 60\n", "B sees the new value.", "B ngeliat nilai yang baru.")],
            test=dict(classes='class A {\n  int i = 7;\n  A() { System.out.println("A sees " + i); }\n}\nclass B extends A {\n'
                              '  B() {\n    i = 60;\n    System.out.println("B sees " + i);\n  }\n}', main="new B();")),
        answer=["a"],
        why={"b": ("40 would be A's setI(20) (2 × 20). But setI runs only AFTER A's constructor printed, and B overrides it anyway.",
                   "40 itu kalau setI(20) punya A (2 × 20). Tapi setI baru jalan SETELAH constructor A nge-print, terus B juga nge-override."),
             "c": ("60 is i at the very end (B's setI: 3 × 20), but A printed before that.", "60 itu i di paling akhir (setI punya B: 3 × 20), tapi A udah nge-print sebelumnya."),
             "d": ("A's constructor always runs: new B() calls super() first.", "Constructor A pasti jalan: new B() manggil super() duluan.")},
        tests=[dict(full='public class HelloScut{\n  public static void main(String[] args) {\n    new B();\n  }\n}\nclass A {\n  int i = 7;\n'
                         '  public A() {\n    System.out.println("i from A is " + i);\n  }\n  public void setI(int i) {\n    this.i = 2 * i;\n  }\n}\n'
                         'class B extends A {\n  public B() {\n    setI(20);\n  }\n  @Override\n  public void setI(int i) {\n    this.i = 3 * i;\n  }\n}\n',
                    name="HelloScut", expect="i from A is 7\n")]),

    "I-36": dict(
        concept=("Same idea as I-8: switch jumps to the matching case and falls through everything below it until a break.",
                 "Idenya sama kayak I-8: switch loncat ke case yang cocok terus jatuh ke semua yang di bawahnya sampe ketemu break."),
        pic={"en": "switch (2) {\n  case 1:  …   ← skipped (above the match)\n  case 2:  …   ← START here\n  case 3:  …   ← falls in (no break)\n  default: …   ← falls in too\n}",
             "id": "switch (2) {\n  case 1:  …   ← dilewatin (di atas yang cocok)\n  case 2:  …   ← MULAI di sini\n  case 3:  …   ← ikut jatuh (gak ada break)\n  default: …   ← ikut jatuh juga\n}"},
        answer=["c"],
        why={"a": ("No path adds up to 5. Only y = 2 and then y += 1 run.", "Gak ada jalur yang hasilnya 5. Yang jalan cuma y = 2 terus y += 1."),
             "b": ("No path adds up to 6. Only y = 2 and then y += 1 run.", "Gak ada jalur yang hasilnya 6. Yang jalan cuma y = 2 terus y += 1."),
             "d": ("2 means it stopped after case 4. There's no break, so default runs too: y += 1.", "2 berarti berhenti abis case 4. Gak ada break, jadi default ikut jalan: y += 1."),
             "e": ("1 is case 3's line, but x + 1 = 4, so case 3 is skipped.", "1 itu baris case 3, padahal x + 1 = 4, jadi case 3 dilewatin.")},
        tests=[dict(main="int x = 3; int y = 0;\nswitch (x + 1) {\n  case 3:  y = 1;\n  case 4:  y = 2;\n  default: y += 1;\n}\nSystem.out.println(y);", expect="3\n")]),

    "I-37": dict(
        concept=("4 levels of who can see something, from closed to open:",
                 "4 tingkat siapa yang bisa liat, dari paling tertutup ke paling terbuka:"),
        table=dict(head=["", L("class", "class"), L("package", "package"),
                         L("subclass elsewhere", "subclass di luar"), L("all", "semua")],
                   rows=[["private", Y, N, N, N], ["default", Y, Y, N, N],
                         ["protected", Y, Y, Y, N], ["public", Y, Y, Y, Y]],
                   caption={"en": "default = no modifier. A top-level class can only be public or default.",
                            "id": "default = tanpa modifier. Class top-level cuma boleh public atau default."}),
        answer=["d"],
        why={"a": ("private means only the class itself. And a top-level class can't even be private.", "private artinya cuma class itu sendiri. Lagian class top-level gak boleh private."),
             "b": ("protected also lets subclasses in other packages in.", "protected juga ngebolehin subclass di package lain."),
             "c": ("public opens it to every package.", "public ngebuka buat semua package.")},
        tests=[dict(classes="private class Secret {}", main="", expect="COMPILE_ERROR")]),

    "I-38": dict(
        concept=("A subclass can use its own fields, plus the protected (and public) fields it inherits. "
                 "The parent's private fields are inside the object, but the subclass can't touch them directly.",
                 "Subclass bisa pake field-nya sendiri, ditambah field protected (dan public) yang dia warisin. "
                 "Field private punya parent ada di dalam object-nya, tapi subclass gak bisa nyentuh langsung."),
        pic={"en": "class Parent {\n  private   int a;   // ❌ Child can't use it\n  protected int b;   // ✅ Child can\n}\nclass Child extends Parent {\n"
                   "  int c;              // ✅ its own\n  void m() { b = 1; c = 2; }   // a = 3; would not compile\n}",
             "id": "class Parent {\n  private   int a;   // ❌ Child gak bisa pake\n  protected int b;   // ✅ Child bisa\n}\nclass Child extends Parent {\n"
                   "  int c;              // ✅ punya sendiri\n  void m() { b = 1; c = 2; }   // a = 3; gak bisa dikompilasi\n}"},
        answer=["d"],
        why={"a": ("i is private in A, so B can't use it directly.", "i itu private di A, jadi B gak bisa pake langsung."),
             "b": ("That misses j: protected fields ARE visible to subclasses.", "Itu kelewat j: field protected KELIATAN sama subclass."),
             "c": ("i is private in A, so B can't use it directly.", "i itu private di A, jadi B gak bisa pake langsung.")},
        tests=[dict(classes="class A {\n  private int i;\n  protected int j;\n}\nclass B extends A {\n  private int k;\n  protected int m;\n"
                            "  int sum() { return j + k + m; }\n}", main="System.out.println(new B().sum());", expect="0\n"),
               dict(classes="class A {\n  private int i;\n}\nclass B extends A {\n  int get() { return i; }\n}", main="", expect="COMPILE_ERROR")]),

    "I-39": dict(
        concept=("An interface method is a promise with NO body: just the header and a semicolon. "
                 "The class that implements the interface writes the body.\n"
                 "(Only default and static methods inside an interface may have a body.)",
                 "Method di interface itu janji TANPA isi: cuma header plus titik koma. "
                 "Class yang implement interface-nya yang nulis isinya.\n"
                 "(Cuma method default sama static di dalam interface yang boleh punya isi.)"),
        pic="interface Shape {\n  double area();                      // ✅ no body, ends with ;\n"
            "  default String name() { return \"shape\"; }   // ✅ default may have a body\n}\n"
            "class Square implements Shape {\n  public double area() { return 4; }  // the class writes the body\n}",
        answer=["b"],
        why={"a": ("An abstract method can't have a body { }.", "Method abstract gak boleh punya isi { }."),
             "c": ("void print() { } has a body. A plain interface method can't.", "void print() { } punya isi. Method interface biasa gak boleh."),
             "d": ("print(); has no return type: void is missing.", "print(); gak punya return type: void-nya ilang.")},
        tests=[dict(classes="interface A { void print();}", main="", expect=""),
               dict(classes="abstract interface A { abstract void print() { };}", main="", expect="COMPILE_ERROR"),
               dict(classes="interface A { void print() { }; }", main="", expect="COMPILE_ERROR"),
               dict(classes="abstract interface A { print(); }", main="", expect="COMPILE_ERROR"),
               dict(classes='interface Shape {\n  double area();\n  default String name() { return "shape"; }\n}\n'
                            'class Square implements Shape {\n  public double area() { return 4; }\n}',
                    main='Shape s = new Square();\nSystem.out.println(s.name() + " " + s.area());', expect="shape 4.0\n")]),

    "I-40": dict(
        concept=("The return type says what a method GIVES BACK to the caller. "
                 "If a method gives nothing back, its type is void. Printing is not giving back.",
                 "Return type itu nunjukin method-nya NGASIH BALIK apa ke yang manggil. "
                 "Kalau gak ngasih balik apa-apa, tipenya void. Nge-print itu bukan ngasih balik."),
        table=dict(head=[L("method", "method"), L("gives back", "ngasih balik"), L("return type", "return type")],
                   rows=[["Math.max(3, 5)", "5", "int"], ['"hi".length()', "2", "int"], ['"hi".charAt(0)', "'h'", "char"],
                         ['System.out.println("hi")', L("nothing (it only prints)", "gak ada (cuma nge-print)"), "void"]],
                   caption={"en": "A non-void method MUST end with return value; or it won't compile.",
                            "id": "Method yang bukan void WAJIB punya return nilai; kalau nggak, gak bisa dikompilasi."}),
        answer=["b"],
        why={k: (f"{k_t} would mean printGrade must give back a {k_t} with return. It has no return, it only prints, so it won't compile.",
                 f"{k_t} berarti printGrade wajib ngasih balik {k_t} pake return. Dia gak punya return, cuma nge-print, jadi gak bisa dikompilasi.")
             for k, k_t in (("a", "char"), ("c", "int"), ("d", "double"), ("e", "boolean"))},
        tests=[dict(full=GRADE.replace("RET", "void"), name="SHello", expect="The grade is C\nThe grade is B\n"),
               dict(full=GRADE.replace("RET", "int"), name="SHello", expect="COMPILE_ERROR")]),
}
