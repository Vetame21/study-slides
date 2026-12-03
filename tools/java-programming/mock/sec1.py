"""Mock Guru I-1 … I-10: the concept behind each question, and why each wrong option is wrong.
The concept teaches the idea with a DIFFERENT example where it can, so it doesn't just hand over the answer.
Every claim with code is checked in tests (compiled and run with the local JDK by make_mock.py)."""

T, F = "true", "false"
L = lambda en, id_: {"en": en, "id": id_}  # a table cell in both languages

MOCK = {
    "I-1": dict(
        concept=("^ is XOR (exclusive OR): true only when the two sides are DIFFERENT.\n"
                 "Compare it with && and ||, row by row. The only row where || and ^ disagree is true/true.\n"
                 "⚠️ != is worked out before ^, so  x != 5 ^ y != 4  means  (x != 5) ^ (y != 4).\n"
                 "So: work out each side first (true or false), then use the table.",
                 "^ itu XOR (exclusive OR): true cuma kalau dua sisinya BEDA.\n"
                 "Bandingin sama && dan ||, baris per baris. Satu-satunya baris yang bikin || sama ^ beda itu true/true.\n"
                 "⚠️ != dikerjain duluan sebelum ^, jadi  x != 5 ^ y != 4  artinya  (x != 5) ^ (y != 4).\n"
                 "Jadi: itung tiap sisi dulu (true atau false), baru pake tabelnya."),
        table=dict(head=["p", "q", "p && q", "p || q", "p ^ q"],
                   rows=[[T, T, T, T, F], [T, F, F, T, T], [F, T, F, T, T], [F, F, F, F, F]], hl=[1, 2],
                   caption={"en": "Highlighted: the only rows where p ^ q is true (the sides differ).",
                            "id": "Yang di-highlight: satu-satunya baris yang bikin p ^ q true (sisinya beda)."}),
        answer=["c"],
        why={"a": ("x != 5 is true and y != 4 is true: true ^ true = false. Same sides → false.",
                   "x != 5 true, y != 4 juga true: true ^ true = false. Dua sisi sama → false."),
             "b": ("!(x == 4) is false and y != 5 is false: false ^ false = false.",
                   "!(x == 4) false, y != 5 juga false: false ^ false = false."),
             "d": ("x == 5 is false and y == 4 is false: false ^ false = false.",
                   "x == 5 false, y == 4 juga false: false ^ false = false.")},
        tests=[dict(main="System.out.println(true ^ true);\nSystem.out.println(true ^ false);\n"
                         "System.out.println(false ^ true);\nSystem.out.println(false ^ false);",
                    expect="false\ntrue\ntrue\nfalse\n"),
               dict(main="int x = 4, y = 5;\nSystem.out.println(x != 5 ^ y != 4);\nSystem.out.println(!(x == 4) ^ y != 5);\n"
                         "System.out.println(x != 4 ^ y == 5);\nSystem.out.println(x == 5 ^ y == 4);",
                    expect="false\nfalse\ntrue\nfalse\n")]),

    "I-2": dict(
        concept=("Two commands, two jobs:\n"
                 "• javac = the compiler. It reads the source FILE, so you give the full file name with .java. It makes Test.class.\n"
                 "• java = runs a class that's already compiled. You give the class name only, no .java and no .class.\n"
                 "Both are written in lowercase.",
                 "Dua perintah, dua tugas:\n"
                 "• javac = kompilernya. Dia baca FILE kodenya, jadi lu kasih nama file lengkap pake .java. Hasilnya Test.class.\n"
                 "• java = ngejalanin class yang udah dikompilasi. Lu kasih nama class-nya doang, tanpa .java, tanpa .class.\n"
                 "Dua-duanya ditulis huruf kecil."),
        pic=" Test.java  ──javac Test.java──▶  Test.class  ──java Test──▶  the program runs\n"
            " (source)        (compile)         (bytecode)       (run)",
        answer=["b"],
        why={"a": ("The command is javac, all lowercase. Linux and Mac don't know JAVAC (Windows happens to forgive it, the exam doesn't).",
                   "Perintahnya javac, huruf kecil semua. Linux sama Mac gak kenal JAVAC (Windows kebetulan maafin, ujian nggak)."),
             "c": ("java runs a class that's already compiled. It doesn't compile anything.",
                   "java itu ngejalanin class yang udah dikompilasi. Dia gak ngompilasi apa-apa."),
             "d": ("javac needs the FILE name, with .java. javac Test gives an error.",
                   "javac butuh nama FILE-nya, pake .java. javac Test bakal error."),
             "e": ("That's only the file name. There's no command in it.",
                   "Itu cuma nama file-nya. Perintahnya gak ada.")}),

    "I-3": dict(
        concept=("To count how many times a for loop runs, list the values the counter takes.\n"
                 "Quick rule:\n"
                 "• for (i = start; i < end; i++)  → runs end − start times\n"
                 "• for (i = start; i <= end; i++) → one more: end − start + 1 times\n"
                 "Watch a small one run (start 1, end 3, with <=):",
                 "Buat ngitung for loop jalan berapa kali, tulis nilai-nilai yang dilewatin counter-nya.\n"
                 "Rumus cepet:\n"
                 "• for (i = mulai; i < akhir; i++)  → jalan akhir − mulai kali\n"
                 "• for (i = mulai; i <= akhir; i++) → lebih satu: akhir − mulai + 1 kali\n"
                 "Liat contoh kecil jalan (mulai 1, akhir 3, pake <=):"),
        trace=dict(
            code='for (int i = 1; i <= 3; i++)\n  System.out.print(i + " ");',
            steps=[(1, [["i", "1"]], "", "Start: i = 1. Check 1 <= 3 → true, go in.", "Mulai: i = 1. Cek 1 <= 3 → true, masuk."),
                   (2, [["i", "1"]], "1 ", "Round 1: print 1.", "Putaran 1: print 1."),
                   (1, [["i", "2"]], "1 ", "i++ → 2. Check 2 <= 3 → true.", "i++ → 2. Cek 2 <= 3 → true."),
                   (2, [["i", "2"]], "1 2 ", "Round 2: print 2.", "Putaran 2: print 2."),
                   (1, [["i", "3"]], "1 2 ", "i++ → 3. Check 3 <= 3 → true (<= lets the end value in).",
                    "i++ → 3. Cek 3 <= 3 → true (<= ngebolehin nilai akhirnya masuk)."),
                   (2, [["i", "3"]], "1 2 3 ", "Round 3: print 3.", "Putaran 3: print 3."),
                   (1, [["i", "4"]], "1 2 3 ", "i++ → 4. Check 4 <= 3 → false, the loop ends. 3 rounds = 3 − 1 + 1.",
                    "i++ → 4. Cek 4 <= 3 → false, loop-nya selesai. 3 putaran = 3 − 1 + 1.")],
            test=dict(main='for (int i = 1; i <= 3; i++)\n  System.out.print(i + " ");')),
        answer=["a", "c"],
        why={"b": ("count goes 1, 2, 3, 4: that's 4 times (5 − 1). < stops before 5.",
                   "count jalan 1, 2, 3, 4: itu 4 kali (5 − 1). < berhenti sebelum 5."),
             "d": ("count goes 0, 1, 2, 3, 4, 5: that's 6 times (5 − 0 + 1).",
                   "count jalan 0, 1, 2, 3, 4, 5: itu 6 kali (5 − 0 + 1).")},
        tests=[dict(main="int a = 0, b = 0, c = 0, d = 0;\nfor (int count = 1; count <= 5; count++) a++;\n"
                         "for (int count = 1; count < 5; count++) b++;\nfor (int count = 0; count < 5; count++) c++;\n"
                         "for (int count = 0; count <= 5; count++) d++;\n"
                         'System.out.println(a + " " + b + " " + c + " " + d);', expect="5 4 5 6\n")]),

    "I-4": dict(
        concept=("A char is stored as a number: its Unicode. Letters in a row get numbers in a row, "
                 "so you can count: 'a' + 1 is 'b'.\n"
                 "Remember 3 anchors: '0' = 48, 'A' = 65, 'a' = 97. Everything else, count from there.",
                 "char itu disimpen sebagai angka: Unicode-nya. Huruf yang urut dapet angka yang urut juga, "
                 "jadi lu bisa ngitung: 'a' + 1 itu 'b'.\n"
                 "Inget 3 patokan: '0' = 48, 'A' = 65, 'a' = 97. Sisanya, itung dari situ."),
        table=dict(head=["char", "'0'", "'1'", "'A'", "'B'", "'Z'", "'a'", "'b'"],
                   rows=[["code", "48", "49", "65", "66", "90", "97", "98"]],
                   caption={"en": "(char) ('a' + 2) is 'c', and (int) 'B' is 66.", "id": "(char) ('a' + 2) itu 'c', dan (int) 'B' itu 66."}),
        answer=["c"],
        why={"a": ("98 is 'b' ('a' + 1). 'd' is 3 letters after 'a'.", "98 itu 'b' ('a' + 1). 'd' itu 3 huruf setelah 'a'."),
             "b": ("97 is 'a' itself.", "97 itu 'a'-nya sendiri."),
             "d": ("99 is 'c', one short of 'd'.", "99 itu 'c', kurang satu buat 'd'.")},
        tests=[dict(main="System.out.println((int) '0');\nSystem.out.println((int) '1');\nSystem.out.println((int) 'A');\n"
                         "System.out.println((int) 'B');\nSystem.out.println((int) 'Z');\nSystem.out.println((int) 'a');\n"
                         "System.out.println((int) 'b');\nSystem.out.println((char) ('a' + 2));\nSystem.out.println((int) 'd');",
                    expect="48\n49\n65\n66\n90\n97\n98\nc\n100\n")]),

    "I-5": dict(
        concept=("String indexes start at 0. substring(begin, end) takes from begin up to end − 1: "
                 "the end index itself is NOT included.\n"
                 "Quick check: the result's length is always end − begin.",
                 "Indeks String mulai dari 0. substring(begin, end) ngambil dari begin sampe end − 1: "
                 "indeks end-nya sendiri GAK ikut.\n"
                 "Cek cepet: panjang hasilnya selalu end − begin."),
        pic={"en": '"Hello".substring(1, 4)\n\n H   e   l   l   o\n 0   1   2   3   4\n     ↑           ↑\n  begin = 1    end = 4 (NOT taken)\n\n→ "ell"   length = 4 − 1 = 3',
             "id": '"Hello".substring(1, 4)\n\n H   e   l   l   o\n 0   1   2   3   4\n     ↑           ↑\n  begin = 1    end = 4 (GAK diambil)\n\n→ "ell"   panjang = 4 − 1 = 3'},
        answer=["d"],
        why={"a": ('"tud" takes index 3 (d) too, but the end index is NOT included. The length must be 3 − 1 = 2.',
                   '"tud" ikut ngambil indeks 3 (d), padahal indeks end GAK ikut. Panjangnya harus 3 − 1 = 2.'),
             "b": ('"St" starts at index 0, but begin is 1. Index 0 is S, index 1 is t.',
                   '"St" mulai dari indeks 0, padahal begin-nya 1. Indeks 0 itu S, indeks 1 itu t.'),
             "c": ('"Stu" starts at 0 and has 3 letters. Both are off: begin is 1 and the length is 2.',
                   '"Stu" mulai dari 0 dan isinya 3 huruf. Dua-duanya meleset: begin-nya 1, panjangnya 2.')},
        tests=[dict(main='System.out.println("Hello".substring(1, 4));\nSystem.out.println("Study in SCUT".substring(1, 3));',
                    expect="ell\ntu\n")]),

    "I-6": dict(
        concept=("An array's length = how many values it holds. For an array written with { }, just count the values.\n"
                 "Indexes go from 0 to length − 1, so don't mix up \"length\" and \"last index\".",
                 "length array = berapa banyak nilai yang dia simpen. Kalau array-nya ditulis pake { }, tinggal itung nilainya.\n"
                 "Indeksnya dari 0 sampe length − 1, jadi jangan ketuker \"length\" sama \"indeks terakhir\"."),
        pic={"en": "int[] a = {7, 8, 9};\n\n index:  0    1    2\n        [7]  [8]  [9]\n\n a.length = 3            (count the values)\n last index = a.length − 1 = 2",
             "id": "int[] a = {7, 8, 9};\n\n indeks: 0    1    2\n        [7]  [8]  [9]\n\n a.length = 3            (itung nilainya)\n indeks terakhir = a.length − 1 = 2"},
        answer=["d"],
        why={"a": ("5 is one too many. Count the values: 3.4, 2.0, 3.5, 5.5.", "5 itu kelebihan satu. Itung nilainya: 3.4, 2.0, 3.5, 5.5."),
             "b": ("list is one array, but length counts the values inside it.", "list itu satu array, tapi length ngitung nilai di dalemnya."),
             "c": ("3 is the LAST INDEX (length − 1), not the length.", "3 itu INDEKS TERAKHIR (length − 1), bukan length-nya."),
             "e": ("Once an array is made, its length is fixed and known.", "Begitu array-nya dibikin, length-nya udah pasti dan ketauan.")},
        tests=[dict(main="double[] list = {3.4, 2.0, 3.5, 5.5};\nSystem.out.println(list.length);\n"
                         "int[] a = {7, 8, 9};\nSystem.out.println(a.length);\nSystem.out.println(a[a.length - 1]);",
                    expect="4\n3\n9\n")]),

    "I-7": dict(
        concept=("An object of a subclass has its parent's part inside it, and the parent's part is built FIRST.\n"
                 "That's why the first line of every constructor is a call to super(...). If you don't write it, "
                 "Java adds super(); for you.\n"
                 "So the order is always: parent constructor → child constructor.",
                 "Object subclass itu di dalemnya ada bagian punya parent-nya, dan bagian parent itu dibangun DULUAN.\n"
                 "Makanya baris pertama tiap constructor itu manggil super(...). Kalau lu gak nulis, "
                 "Java nambahin super(); sendiri.\n"
                 "Jadi urutannya selalu: constructor parent → constructor anak."),
        trace=dict(
            code='class A {\n  A() { System.out.println("A"); }\n}\nclass B extends A {\n  B() {\n'
                 '    // super();   ← Java puts this here for you\n    System.out.println("B");\n  }\n}\n\nnew B();   // in main',
            steps=[(11, [], "", "new B() → Java goes to B's constructor.", "new B() → Java masuk ke constructor B."),
                   (6, [], "", "Its hidden first line is super(): A's part has to be built before B's own code.",
                    "Baris pertamanya yang gak keliatan itu super(): bagian A harus dibangun dulu sebelum kode B sendiri."),
                   (2, [], "A\n", "A's constructor runs and prints first.", "Constructor A jalan dan nge-print duluan."),
                   (7, [], "A\nB\n", "Back in B's constructor: now its own body runs.",
                    "Balik ke constructor B: sekarang isinya sendiri baru jalan.")],
            test=dict(classes='class A {\n  A() { System.out.println("A"); }\n}\nclass B extends A {\n  B() {\n'
                              '    System.out.println("B");\n  }\n}', main="new B();")),
        answer=["b"],
        why={"a": ("A prints first, but then B's constructor body runs too, so there are two lines.",
                   "A emang nge-print duluan, tapi abis itu isi constructor B juga jalan, jadi ada dua baris."),
             "c": ("That forgets the hidden super(): A's constructor runs before B's body.",
                   "Itu lupa sama super() yang gak keliatan: constructor A jalan sebelum isi B."),
             "d": ("Backwards. super() is the FIRST thing in B's constructor, so A prints first.",
                   "Kebalik. super() itu hal PERTAMA di constructor B, jadi A yang nge-print duluan.")},
        tests=[dict(classes='class A {\n  public A() {\n    System.out.println(\n      "The default constructor of A is invoked");\n  }\n}\n'
                            'class B extends A {\n  public B() {\n    System.out.println(\n      "The default constructor of B is invoked");\n  }\n}',
                    main="B b = new B();",
                    expect="The default constructor of A is invoked\nThe default constructor of B is invoked\n")]),

    "I-8": dict(
        concept=("switch jumps to the case that matches, then keeps running every line BELOW it (fall-through) "
                 "until it hits a break or the end of the switch.\n"
                 "The other case labels don't stop it, and a default below runs too.\n"
                 "Watch it with a different example:",
                 "switch loncat ke case yang cocok, terus lanjut jalanin semua baris DI BAWAHNYA (fall-through) "
                 "sampe ketemu break atau akhir switch.\n"
                 "Label case yang lain gak ngehentiin dia, dan default yang ada di bawah juga ikut jalan.\n"
                 "Liat pake contoh lain:"),
        trace=dict(
            code="int k = 2, r = 0;\nswitch (k) {\n  case 1:  r += 1;\n  case 2:  r += 10;\n  case 3:  r += 100;  break;\n"
                 "  default: r += 1000;\n}\nSystem.out.println(r);",
            steps=[(1, [["k", "2"], ["r", "0"]], "", "Start: k = 2, r = 0.", "Mulai: k = 2, r = 0."),
                   (2, [["k", "2"], ["r", "0"]], "", "switch (k): k is 2 → jump straight to case 2. case 1 is skipped.",
                    "switch (k): k = 2 → langsung loncat ke case 2. case 1 dilewatin."),
                   (4, [["k", "2"], ["r", "10"]], "", "r += 10 → 10. No break here, so it keeps going down.",
                    "r += 10 → 10. Gak ada break di sini, jadi lanjut turun."),
                   (5, [["k", "2"], ["r", "110"]], "", "It falls into case 3: r += 100 → 110. Then break → leave the switch.",
                    "Jatuh ke case 3: r += 100 → 110. Terus break → keluar dari switch."),
                   (8, [["k", "2"], ["r", "110"]], "110\n", "default never ran because break came first. Without that break, r would be 1110.",
                    "default gak jalan karena break duluan. Kalau break-nya gak ada, r bakal jadi 1110.")],
            test=dict(main="int k = 2, r = 0;\nswitch (k) {\n  case 1:  r += 1;\n  case 2:  r += 10;\n  case 3:  r += 100;  break;\n"
                           "  default: r += 1000;\n}\nSystem.out.println(r);")),
        answer=["c"],
        why={"a": ("4 means the switch did nothing, but h1 + 3 = 6 matches case 6.", "4 artinya switch-nya gak ngapa-ngapain, padahal h1 + 3 = 6 cocok sama case 6."),
             "b": ("3 is h1's value. The question asks about h3.", "3 itu nilai h1. Yang ditanya h3."),
             "d": ("1 means it stopped after case 7. With no break it falls into default too: h3 += 1.",
                   "1 artinya dia berhenti abis case 7. Gak ada break, jadi jatuh ke default juga: h3 += 1."),
             "e": ("0 means it stopped after case 6, as if there were a break. There isn't one.",
                   "0 artinya dia berhenti abis case 6, kayak ada break. Padahal gak ada.")},
        tests=[dict(main="int k = 2, r = 0;\nswitch (k) {\n  case 1:  r += 1;\n  case 2:  r += 10;\n  case 3:  r += 100;\n"
                         "  default: r += 1000;\n}\nSystem.out.println(r);", expect="1110\n"),
               dict(main="int h1 = 3; int h3 = 4;\nswitch (h1 + 3) {\n  case 6:  h3 = 0;\n  case 7:  h3 = 1;\n  default: h3 += 1;\n}\n"
                         "System.out.println(h3);", expect="2\n")]),

    "I-9": dict(
        concept=("this = the object the method is running on right now. this.id means \"the id of THIS object\".\n"
                 "Don't mix it up with the others:\n"
                 "• super = the parent-class part (to reach the parent's members)\n"
                 "• ClassName.x only works when x is static\n"
                 "• new makes a new object, it isn't a name for one\n"
                 "And Java is case-sensitive: it's this, not This.",
                 "this = object yang lagi ngejalanin method-nya sekarang. this.id artinya \"id punya object INI\".\n"
                 "Jangan ketuker sama yang lain:\n"
                 "• super = bagian punya parent class (buat ngakses member parent)\n"
                 "• NamaClass.x cuma bisa kalau x-nya static\n"
                 "• new itu bikin object baru, bukan nama buat object\n"
                 "Terus Java itu case-sensitive: this, bukan This."),
        pic={"en": "class Hello {\n  private int id;\n  void m1() {\n    this.id = 45;     // this = the object m1 was called on\n  }\n}\n\n"
                   "Hello h = new Hello();\nh.m1();               // inside m1, this is h → h's id becomes 45",
             "id": "class Hello {\n  private int id;\n  void m1() {\n    this.id = 45;     // this = object yang manggil m1\n  }\n}\n\n"
                   "Hello h = new Hello();\nh.m1();               // di dalam m1, this itu h → id punya h jadi 45"},
        answer=["b"],
        why={"a": ("super is the parent-class part (here Object), and Object has no id field. Compile error.",
                   "super itu bagian parent class (di sini Object), dan Object gak punya field id. Compile error."),
             "c": ("new creates an object, it isn't a reference to one. new.id doesn't compile.",
                   "new itu bikin object, bukan referensi ke object. new.id gak bisa dikompilasi."),
             "d": ("Hello.id only works if id is static. Here id is an instance field.",
                   "Hello.id cuma bisa kalau id-nya static. Di sini id itu field instance.")},
        tests=[dict(classes="class Hello {\n  private int id;\n  public void m1() {\n    this.id = 45;\n  }\n  int get() { return id; }\n}",
                    main="Hello h = new Hello();\nh.m1();\nSystem.out.println(h.get());", expect="45\n")]
              + [dict(classes="class Hello {\n  private int id;\n  public void m1() {\n    " + w + ".id = 45;\n  }\n}",
                      main="", expect="COMPILE_ERROR") for w in ("super", "This", "Hello")]),

    "I-10": dict(
        concept=("x instanceof T asks: \"is this object a T?\"\n"
                 "Start at the object's own class and walk UP the family tree. If you reach T, it's true.\n"
                 "Going down or sideways never counts: a Dog isn't a Puppy, and a Cat isn't a Dog. "
                 "Cat and Dog are siblings, and Java won't even compile that check.",
                 "x instanceof T itu nanya: \"object ini T bukan?\"\n"
                 "Mulai dari class object-nya sendiri, terus jalan NAIK di pohon keluarganya. Kalau nyampe T, true.\n"
                 "Turun atau ke samping gak diitung: Dog bukan Puppy, Cat bukan Dog. "
                 "Cat sama Dog itu sodaraan, dan Java bahkan gak mau ngompilasi cek itu."),
        pic="        Animal\n        /    \\\n      Dog    Cat\n       |\n     Puppy",
        table=dict(head=[L("expression", "ekspresi"), L("result", "hasil")],
                   rows=[["puppy instanceof Dog", T], ["puppy instanceof Animal", T], ["dog instanceof Puppy", F],
                         ["cat instanceof Dog", L("compile error", "compile error")]],
                   caption={"en": "puppy = new Puppy(), dog = new Dog(), cat = new Cat()",
                            "id": "puppy = new Puppy(), dog = new Dog(), cat = new Cat()"}),
        answer=["a"],
        why={"b": ("h1 is an H1 object, and an object is always an instance of its own class: true.",
                   "h1 itu object H1, dan object pasti instance dari class-nya sendiri: true."),
             "c": ("H2 extends H1, so walking up from H2 reaches H1: true.", "H2 turunan H1, jadi jalan naik dari H2 nyampe H1: true."),
             "d": ("H3 → H2 → H1: walking up reaches H1, so true.", "H3 → H2 → H1: jalan naik nyampe H1, jadi true.")},
        tests=[dict(classes="class Animal {}\nclass Dog extends Animal {}\nclass Cat extends Animal {}\nclass Puppy extends Dog {}",
                    main="Puppy puppy = new Puppy();\nDog dog = new Dog();\nSystem.out.println(puppy instanceof Dog);\n"
                         "System.out.println(puppy instanceof Animal);\nSystem.out.println(dog instanceof Puppy);",
                    expect="true\ntrue\nfalse\n"),
               dict(classes="class Animal {}\nclass Dog extends Animal {}\nclass Cat extends Animal {}",
                    main="Cat cat = new Cat();\nSystem.out.println(cat instanceof Dog);", expect="COMPILE_ERROR"),
               dict(classes="class H1 {}\nclass H2 extends H1 { }\nclass H3 extends H2 { }\nclass H4 extends H1 {}",
                    main="H1 h1 = new H1();\nH2 h2 = new H2();\nH3 h3 = new H3();\n"
                         "System.out.println(h1 instanceof H1);\nSystem.out.println(h2 instanceof H1);\nSystem.out.println(h3 instanceof H1);",
                    expect="true\ntrue\ntrue\n")]),
}
