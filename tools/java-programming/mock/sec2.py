"""Mock Guru I-11 … I-25: the concept behind each question, and why each wrong option is wrong (checked with the JDK)."""

T, F = "true", "false"

L = lambda en, id_: {"en": en, "id": id_}  # a table cell in both languages

ANIMAL = ('class Animal {\n  String sound() { return "..."; }\n  void speak() { System.out.println(sound()); }\n}\n'
          'class Dog extends Animal {\n  String sound() { return "Woof"; }\n}')

COMPARE = dict(head=["operator", L("means", "artinya"), "5 ? 3"],
               rows=[["==", L("equal", "sama"), F], ["!=", L("not equal", "tidak sama"), T], ["<", L("less than", "kurang dari"), F], ["<=", L("less or equal", "kurang dari atau sama"), F],
                     [">", L("greater than", "lebih dari"), T], [">=", L("greater or equal", "lebih dari atau sama"), T]],
               caption={"en": "= (one sign) ASSIGNS a value. == (two) COMPARES. <> and =< don't exist in Java.",
                        "id": "= (satu) itu NGISI nilai. == (dua) itu NGEBANDINGIN. <> sama =< gak ada di Java."})

MOCK = {
    "I-11": dict(
        concept=("When a method calls another method, Java picks the version from the object's REAL class, "
                 "decided while the program runs (dynamic binding). Where the calling code is written doesn't matter.\n"
                 "Watch: speak() is written only in Animal, but it calls sound() on whatever object is running it.",
                 "Kalau satu method manggil method lain, Java milih versi dari class ASLI object-nya, "
                 "ditentuin pas program jalan (dynamic binding). Kode yang manggil ditulis di mana itu gak ngaruh.\n"
                 "Liat: speak() cuma ditulis di Animal, tapi dia manggil sound() punya object yang lagi ngejalanin dia."),
        trace=dict(
            code=ANIMAL + "\n\nnew Animal().speak();   // in main\nnew Dog().speak();",
            steps=[(9, [], "", "An Animal object calls speak().", "Object Animal manggil speak()."),
                   (3, [["this", "an Animal"]], "", "speak() calls sound() on THIS object. this is an Animal → Animal's sound().",
                    "speak() manggil sound() punya object INI. this-nya Animal → sound() punya Animal."),
                   (3, [["this", "an Animal"]], "...\n", "It returns \"...\", which is printed.", "Dia ngasih \"...\", terus dicetak."),
                   (10, [], "...\n", "Now a Dog object. Dog has no speak() of its own, so it uses Animal's.",
                    "Sekarang object Dog. Dog gak punya speak() sendiri, jadi pake punya Animal."),
                   (3, [["this", "a Dog"]], "...\n", "speak() is written in Animal, but this is a Dog → Java picks Dog's sound().",
                    "speak() ditulis di Animal, tapi this-nya Dog → Java milih sound() punya Dog."),
                   (6, [["this", "a Dog"]], "...\n", "Dog's override returns \"Woof\".", "Override punya Dog ngasih \"Woof\"."),
                   (3, [["this", "a Dog"]], "...\nWoof\n", "Printed: Woof.", "Dicetak: Woof.")],
            test=dict(classes=ANIMAL, main="new Animal().speak();\nnew Dog().speak();")),
        answer=["b"],
        why={"a": ("The first object is a plain Person, and Person's getInfo() returns \"Person\".",
                   "Object pertama itu Person biasa, dan getInfo() punya Person ngasih \"Person\"."),
             "c": ("That forgets overriding: for a Student object, Java uses Student's getInfo(), even when Person's code calls it.",
                   "Itu lupa sama override: buat object Student, Java pake getInfo() punya Student, walaupun yang manggil kode Person."),
             "d": ("Backwards: the Person object is printed first.", "Kebalik: object Person yang dicetak duluan.")},
        tests=[dict(full='public class Scut {\n  public static void main(String[] args) {\n    new Person().printPerson();\n'
                         '    new Student().printPerson();\n  }\n}\nclass Student extends Person {\n  @Override\n'
                         '  public String getInfo() {\n    return "Student";\n  }\n}\nclass Person {\n  public String getInfo() {\n'
                         '    return "Person";\n  }\n  public void printPerson() {\n    System.out.println(getInfo());\n  }\n}\n',
                    name="Scut", expect="Person\nStudent\n")]),

    "I-12": dict(
        concept=("An object is an instance of everything above it: its own class, every parent class up the chain, "
                 "and every interface that it (or a parent) implements.\n"
                 "The order the classes are written in the file doesn't matter.",
                 "Object itu instance dari semua yang ada di atasnya: class-nya sendiri, semua parent class ke atas, "
                 "dan semua interface yang di-implement dia (atau parent-nya).\n"
                 "Urutan class ditulis di file itu gak ngaruh."),
        pic="interface Electric {}\nclass Vehicle {}\nclass Car extends Vehicle {}\nclass Tesla extends Car implements Electric {}\n\n"
            "   Vehicle            Electric\n      ▲                   ▲\n      │ extends           │ implements\n     Car                  │\n"
            "      ▲                   │\n      │ extends           │\n    Tesla ────────────────┘",
        table=dict(head=[L("expression", "ekspresi"), L("result", "hasil")],
                   rows=[["tesla instanceof Car", T], ["tesla instanceof Vehicle", T], ["tesla instanceof Electric", T],
                         ["car instanceof Electric", F]],
                   caption={"en": "tesla = new Tesla(), car = new Car()", "id": "tesla = new Tesla(), car = new Car()"}),
        answer=["a"],
        why={"b": ("That misses that B extends D and D extends C, so b is a C too.", "Itu kelewat: B turunan D, D turunan C, jadi b juga C."),
             "c": ("That misses that B implements A, so b is an A too.", "Itu kelewat: B implement A, jadi b juga A."),
             "d": ("Both checks are true, so both lines are printed.", "Dua-duanya true, jadi dua baris kecetak.")},
        tests=[dict(classes="interface Electric {}\nclass Vehicle {}\nclass Car extends Vehicle {}\nclass Tesla extends Car implements Electric {}",
                    main="Tesla tesla = new Tesla();\nCar car = new Car();\nSystem.out.println(tesla instanceof Car);\n"
                         "System.out.println(tesla instanceof Vehicle);\nSystem.out.println(tesla instanceof Electric);\n"
                         "System.out.println(car instanceof Electric);", expect="true\ntrue\ntrue\nfalse\n"),
               dict(full='interface A {\n}\nclass C {\n}\nclass B extends D implements A {\n}\npublic class Test {\n'
                         '  public static void main(String[] args) {\n    B b = new B();\n    if (b instanceof A)\n'
                         '      System.out.println("b is an instance of A");\n    if (b instanceof C)\n'
                         '      System.out.println("b is an instance of C");\n  }\n}\nclass D extends C {\n}\n',
                    name="Test", expect="b is an instance of A\nb is an instance of C\n")]),

    "I-13": dict(
        concept=("class Dog extends Animal {} means Dog gets Animal's members. But not everything can be used directly:",
                 "class Dog extends Animal {} artinya Dog dapet member-member Animal. Tapi gak semuanya bisa dipake langsung:"),
        table=dict(head=[L("in Animal", "di Animal"), L("Dog can use it directly?", "Dog bisa pake langsung?")],
                   rows=[["public void eat()", L("yes", "bisa")], ["protected int age", L("yes", "bisa")], [L("int legs  (no modifier)", "int legs  (tanpa modifier)"), L("yes, in the same package", "bisa, di package yang sama")],
                         ["private String name", L("no (it's there, use a getter)", "nggak (ada, tapi pake getter)")], [L("constructor Animal(int)", "constructor Animal(int)"), L("not inherited: call super(...)", "gak diwarisin: panggil super(...)")]],
                   caption={"en": "And a Dog IS an Animal: Animal a = new Dog(); is fine.",
                            "id": "Terus Dog ITU Animal: Animal a = new Dog(); boleh."}),
        answer=["c"],
        why={"a": ("Not always: if Animal only has e.g. Animal(int), Dog must write a constructor that calls super(...).",
                   "Gak selalu: kalau Animal cuma punya misalnya Animal(int), Dog wajib bikin constructor yang manggil super(...)."),
             "b": ("The opposite: Dog can NOT use Animal's private members directly.", "Kebalikannya: Dog GAK bisa pake member private Animal langsung."),
             "d": ("The opposite: a Dog IS an Animal, so Animal a = new Dog(); works.", "Kebalikannya: Dog ITU Animal, jadi Animal a = new Dog(); bisa.")},
        tests=[dict(classes='class Animal {\n  private String name = "x";\n  protected int age;\n}\nclass Dog extends Animal {\n'
                            '  String get() { return name; }\n}', main="", expect="COMPILE_ERROR"),
               dict(classes='class Animal {\n  protected int age = 3;\n  public String eat() { return "eat"; }\n}\nclass Dog extends Animal {}',
                    main='Animal a = new Dog();\nSystem.out.println(a.eat() + " " + a.age);', expect="eat 3\n"),
               dict(classes="class Animal {\n  Animal(int x) {}\n}\nclass Dog extends Animal {}", main="", expect="COMPILE_ERROR")]),

    "I-14": dict(
        concept=("An if – else if chain checks from the top down. The FIRST test that's true runs, and the rest of the "
                 "chain is skipped, even if they're true too. So only one branch ever runs, and the order matters.",
                 "Rantai if – else if ngecek dari atas ke bawah. Tes PERTAMA yang true itu yang jalan, sisanya dilewatin, "
                 "walaupun sebenernya true juga. Jadi cuma satu cabang yang jalan, dan urutannya ngaruh."),
        trace=dict(
            code='int score = 85;\nif (score >= 60)\n  System.out.println("pass");\nelse if (score >= 80)\n  System.out.println("good");',
            steps=[(1, [["score", "85"]], "", "score = 85.", "score = 85."),
                   (2, [["score", "85"]], "", "85 >= 60 is true → this branch runs.", "85 >= 60 true → cabang ini yang jalan."),
                   (3, [["score", "85"]], "pass\n",
                    "Printed \"pass\", and the chain is DONE. 85 >= 80 is true too, but it's never checked. Put the strictest test first!",
                    "Kecetak \"pass\", dan rantainya SELESAI. 85 >= 80 juga true, tapi gak pernah dicek. Taro tes yang paling ketat di atas!")],
            test=dict(main='int score = 85;\nif (score >= 60)\n  System.out.println("pass");\nelse if (score >= 80)\n  System.out.println("good");')),
        answer=["d"],
        why={"a": ("Two lines would need two separate ifs. In an if – else if chain only ONE branch runs.",
                   "Dua baris itu butuh dua if terpisah. Di rantai if – else if cuma SATU cabang yang jalan."),
             "b": ("301 > 200 is true, but it's never checked: the first test already passed.",
                   "301 > 200 emang true, tapi gak pernah dicek: tes pertama udah lolos duluan."),
             "c": ("Only one branch runs, and the order is top to bottom.", "Cuma satu cabang yang jalan, urutannya dari atas ke bawah.")},
        tests=[dict(main='int income = 301;\nif (income > 100) {\n  System.out.println("Income is greater than 100");\n}\n'
                         'else if (income > 200) {\n  System.out.println("Income is greater than 200");\n}',
                    expect="Income is greater than 100\n")]),

    "I-15": dict(
        concept=("Same idea as I-2:\n• javac compiles a FILE → you type the name WITH .java\n"
                 "• java runs a CLASS → you type the name only, no .class",
                 "Idenya sama kayak I-2:\n• javac ngompilasi FILE → nama-nya pake .java\n"
                 "• java ngejalanin CLASS → nama-nya doang, tanpa .class"),
        pic=" HelloScut.java  ──javac HelloScut.java──▶  HelloScut.class  ──java HelloScut──▶  runs",
        answer=["c"],
        why={"a": ("javac compiles, it doesn't run. (And it would need .java.)", "javac itu ngompilasi, bukan ngejalanin. (Terus dia butuh .java.)"),
             "b": ("JAVAC is the compiler again, in uppercase too.", "JAVAC itu kompiler lagi, pake huruf gede pula."),
             "d": ("java wants the class name only. With .class it looks for a class called \"HelloScut.class\" and fails.",
                   "java maunya nama class doang. Pake .class dia nyari class namanya \"HelloScut.class\" dan gagal."),
             "e": ("That compiles HelloScut.java. It doesn't run anything.", "Itu ngompilasi HelloScut.java. Gak ngejalanin apa-apa.")}),

    "I-16": dict(
        concept=("a % b = the remainder after dividing a by b. Write a = b × (how many fit) + remainder.\n"
                 "The result is always from 0 to b − 1. Handy tricks: n % 2 == 0 means n is even, and anything % 1 is 0.",
                 "a % b = sisa bagi a dibagi b. Tulis a = b × (muat berapa kali) + sisa.\n"
                 "Hasilnya selalu dari 0 sampe b − 1. Trik: n % 2 == 0 artinya n genap, dan apa pun % 1 itu 0."),
        table=dict(head=[L("expression", "ekspresi"), L("division", "pembagian"), L("result", "hasil")],
                   rows=[["17 % 5", "17 = 5 × 3 + 2", "2"], ["20 % 5", "20 = 5 × 4 + 0", "0"],
                         ["7 % 10", "7 = 10 × 0 + 7", "7"], ["9 % 1", "9 = 1 × 9 + 0", "0"]]),
        answer=["b"],
        why={"a": ("15 % 4 = 3, because 15 = 4 × 3 + 3.", "15 % 4 = 3, soalnya 15 = 4 × 3 + 3."),
             "c": ("25 % 5 = 0: 5 divides 25 exactly.", "25 % 5 = 0: 25 habis dibagi 5."),
             "d": ("2 % 1 = 0: anything % 1 is 0.", "2 % 1 = 0: apa pun % 1 itu 0.")},
        tests=[dict(main="System.out.println(17 % 5);\nSystem.out.println(20 % 5);\nSystem.out.println(7 % 10);\nSystem.out.println(9 % 1);\n"
                         "System.out.println(15 % 4);\nSystem.out.println(37 % 6);\nSystem.out.println(25 % 5);\nSystem.out.println(2 % 1);",
                    expect="2\n0\n7\n0\n3\n1\n0\n0\n")]),

    "I-17": dict(
        concept=("Java has 6 comparison operators. Each one gives true or false.\n"
                 "Two-sign operators always put = SECOND: ==, !=, <=, >=.",
                 "Java punya 6 operator pembanding. Hasilnya selalu true atau false.\n"
                 "Operator dua tanda selalu naro = di BELAKANG: ==, !=, <=, >=."),
        table=COMPARE,
        answer=["d"],
        why={"a": ("^= is XOR-and-assign (x = x ^ y). It doesn't compare anything.", "^= itu XOR terus ngisi (x = x ^ y). Gak ngebandingin apa-apa."),
             "b": ("!= means NOT equal.", "!= artinya TIDAK sama."),
             "c": ("<> is \"not equal\" in SQL or Pascal. It doesn't exist in Java.", "<> itu \"tidak sama\" di SQL atau Pascal. Di Java gak ada.")},
        tests=[dict(main="System.out.println(5 == 3);\nSystem.out.println(5 != 3);\nSystem.out.println(5 < 3);\n"
                         "System.out.println(5 <= 3);\nSystem.out.println(5 > 3);\nSystem.out.println(5 >= 3);",
                    expect="false\ntrue\nfalse\nfalse\ntrue\ntrue\n"),
               dict(main="System.out.println(5 <> 3);", expect="COMPILE_ERROR"),
               dict(main="int x = 6;\nx ^= 3;\nSystem.out.println(x);", expect="5\n")]),

    "I-18": dict(
        concept=("Same table as I-17. The trick to remember: in a two-sign operator, the = always comes SECOND.",
                 "Tabelnya sama kayak I-17. Cara ngingetnya: di operator dua tanda, = selalu di BELAKANG."),
        table=COMPARE,
        answer=["a"],
        why={"b": ("=< doesn't exist in Java: the = goes second.", "=< gak ada di Java: = itu di belakang."),
             "c": ("<< is a bit shift (1 << 3 is 8), not a comparison.", "<< itu geser bit (1 << 3 = 8), bukan pembanding."),
             "d": ("!= means not equal.", "!= artinya tidak sama."),
             "e": ("< is strictly less than: equal isn't included.", "< itu kurang dari doang: yang sama gak ikut.")},
        tests=[dict(main="System.out.println(5 =< 3);", expect="COMPILE_ERROR"),
               dict(main="System.out.println(1 << 3);\nSystem.out.println(3 <= 3);\nSystem.out.println(3 < 3);", expect="8\ntrue\nfalse\n")]),

    "I-19": dict(
        concept=("if runs its block at most ONCE. It never goes back to check again. A loop (while, for) is what repeats.",
                 "if ngejalanin blok-nya paling banyak SEKALI. Dia gak pernah balik buat ngecek lagi. Yang ngulang itu loop (while, for)."),
        trace=dict(
            code="int n = 0;\nif (n < 3) n = n + 1;\nSystem.out.println(n);\nwhile (n < 3) n = n + 1;\nSystem.out.println(n);",
            steps=[(1, [["n", "0"]], "", "n = 0.", "n = 0."),
                   (2, [["n", "1"]], "", "0 < 3 is true → n becomes 1. Then the if is finished: it doesn't go back.",
                    "0 < 3 true → n jadi 1. Udah, if-nya selesai: gak balik lagi."),
                   (3, [["n", "1"]], "1\n", "Prints 1.", "Nge-print 1."),
                   (4, [["n", "3"]], "1\n", "while goes back as long as n < 3 is true: 1 → 2 → 3, then 3 < 3 is false.",
                    "while balik terus selama n < 3 true: 1 → 2 → 3, terus 3 < 3 false."),
                   (5, [["n", "3"]], "1\n3\n", "Prints 3. Same test, but if ran once and while ran twice.",
                    "Nge-print 3. Tes-nya sama, tapi if jalan sekali, while jalan dua kali.")],
            test=dict(main="int n = 0;\nif (n < 3) n = n + 1;\nSystem.out.println(n);\nwhile (n < 3) n = n + 1;\nSystem.out.println(n);")),
        answer=["a"],
        why={"b": ("2 would need the block to run twice. An if runs at most once.", "2 berarti blok-nya jalan dua kali. if paling banyak sekali."),
             "c": ("0 < 5 is true, so the block does run once.", "0 < 5 itu true, jadi blok-nya jalan sekali."),
             "d": ("if isn't a loop: it never goes back.", "if itu bukan loop: dia gak pernah balik.")},
        tests=[dict(main='int x = 0;\nif (x < 5) {\n  x = x + 1;\n}\nSystem.out.println("x is " + x);', expect="x is 1\n")]),

    "I-20": dict(
        concept=("Same tool as I-16: a % b is the remainder. Dividing by 1 always fits exactly, so x % 1 is always 0.",
                 "Alatnya sama kayak I-16: a % b itu sisa bagi. Dibagi 1 pasti pas, jadi x % 1 selalu 0."),
        table=dict(head=["x", "x % 1"], rows=[["7", "0"], ["40", "0"], ["123", "0"]],
                   caption={"en": "x = 1 × x + 0: nothing is ever left over.", "id": "x = 1 × x + 0: gak pernah ada sisa."}),
        answer=["e"],
        why={k: ("1 fits into 25 exactly 25 times: 25 = 1 × 25 + 0. Nothing is left over.",
                 "1 muat di 25 pas 25 kali: 25 = 1 × 25 + 0. Gak ada sisa.") for k in "abcd"},
        tests=[dict(main="System.out.println(25 % 1);\nSystem.out.println(7 % 1 + 40 % 1 + 123 % 1);", expect="0\n0\n")]),

    "I-21": dict(
        concept=("Same table as I-17. Plug the value in and read each one as a yes/no question. ! flips true ↔ false.",
                 "Tabelnya sama kayak I-17. Masukin nilainya, terus baca tiap pilihan sebagai pertanyaan ya/nggak. ! ngebalik true ↔ false."),
        table=COMPARE,
        answer=["c"],
        why={"a": ("x is 6, so \"x not equal to 6\" is false.", "x itu 6, jadi \"x tidak sama dengan 6\" itu false."),
             "b": ("6 isn't 4, so x == 4 is false.", "6 bukan 4, jadi x == 4 itu false."),
             "d": ("x == 6 is true, and ! flips it to false.", "x == 6 itu true, terus ! ngebalik jadi false.")},
        tests=[dict(main="int x = 6;\nSystem.out.println(x != 6);\nSystem.out.println(x == 4);\nSystem.out.println(x != 4);\n"
                         "System.out.println(!(x == 6));", expect="false\nfalse\ntrue\nfalse\n")]),

    "I-22": dict(
        concept=("A public class must live in a file with EXACTLY its name + .java (capital letters too). "
                 "So one file can hold only one public class.\n"
                 "javac then makes a .class file for every class.",
                 "Class public harus disimpen di file yang namanya PERSIS nama class + .java (huruf gede-kecilnya juga). "
                 "Jadi satu file cuma boleh punya satu class public.\n"
                 "Abis itu javac bikin file .class buat tiap class."),
        pic="public class Shop { }        →  must be saved as  Shop.java\n"
            "javac Shop.java              →  makes  Shop.class",
        answer=["c"],
        why={"a": (".doc is a Word file. Java source must end in .java.", ".doc itu file Word. Kode Java harus berakhiran .java."),
             "b": (".txt isn't a Java source file.", ".txt bukan file kode Java."),
             "d": (".class is what javac PRODUCES, not what you write.", ".class itu HASIL dari javac, bukan yang lu tulis."),
             "e": ("Not any name: a public class needs a file with its exact name.", "Gak bebas: class public butuh file dengan nama persis class-nya.")},
        tests=[dict(full="public class HelloScut {\n}\n", name="Wrong", expect="COMPILE_ERROR")]),

    "I-23": dict(
        concept=("The JVM starts your program by looking for this exact line. Every word has a job:",
                 "JVM mulai program lu dengan nyari baris yang persis kayak gini. Tiap katanya punya tugas:"),
        table=dict(head=[L("word", "kata"), L("why it's there", "kenapa ada")],
                   rows=[["public", L("the JVM, outside your class, must see it", "JVM, yang ada di luar class lu, harus bisa liat")], ["static", L("runs without making an object first", "jalan tanpa bikin object dulu")],
                         ["void", L("main returns nothing", "main gak ngembaliin apa-apa")], ["main", L("the exact name, lowercase", "nama persis, huruf kecil")], ["String[] args", L("the words typed after java ClassName", "kata-kata yang diketik setelah java NamaClass")]],
                   caption={"en": "public static void main(String[] args)", "id": "public static void main(String[] args)"}),
        answer=["a"],
        why={"b": ("void is missing. A method needs a return type, so this doesn't compile.", "void-nya ilang. Method wajib punya return type, jadi gak bisa dikompilasi."),
             "c": ("static is missing: the JVM calls main without making an object.", "static-nya ilang: JVM manggil main tanpa bikin object."),
             "d": ("string with a small s isn't a type. It's String.", "string pake s kecil itu bukan tipe. Yang bener String."),
             "e": ("Main with a capital M is just another method. The JVM looks for main.", "Main pake M gede cuma method biasa. JVM nyarinya main.")},
        tests=[dict(full="public class Main {\n  public static void main(string[] args) { }\n}\n", expect="COMPILE_ERROR"),
               dict(full="public class Main {\n  public static main(String[] args) { }\n}\n", expect="COMPILE_ERROR")]),

    "I-24": dict(
        concept=("condition ? a : b is a short if-else that gives a VALUE: a if the condition is true, otherwise b.",
                 "kondisi ? a : b itu if-else versi pendek yang ngasih NILAI: a kalau kondisinya true, kalau nggak b."),
        pic={"en": 'int age = 15;\nString s = (age >= 18) ? "adult" : "kid";\n\n   age >= 18 ?\n    15 >= 18 → false\n        └──▶ take the value after :  →  s = "kid"',
             "id": 'int age = 15;\nString s = (age >= 18) ? "adult" : "kid";\n\n   age >= 18 ?\n    15 >= 18 → false\n        └──▶ ambil nilai setelah :  →  s = "kid"'},
        answer=["c"],
        why={"a": ("20 is chosen only when h1 > 0 is true. 0 > 0 is false.", "20 cuma dipilih kalau h1 > 0 true. 0 > 0 itu false."),
             "b": ("0 is h1's value. h2 gets one of the two choices: 20 or -20.", "0 itu nilai h1. h2 dapet salah satu dari dua pilihan: 20 atau -20."),
             "d": ("30 isn't one of the two choices.", "30 bukan salah satu pilihannya."),
             "e": ("It's legal (once h1 and h2 are declared as int).", "Itu sah (asal h1 sama h2 udah dideklarasiin int).")},
        tests=[dict(main='int age = 15;\nString s = (age >= 18) ? "adult" : "kid";\nSystem.out.println(s);', expect="kid\n"),
               dict(main="int h1, h2;\nh1 = 0;\nh2 = (h1 > 0) ? 20 : -20;\nSystem.out.println(h2);", expect="-20\n")]),

    "I-25": dict(
        concept=("In math, a char acts as its number (its Unicode). char − char gives an int: the DISTANCE between them.\n"
                 "⚠️ Distance ≠ how many letters. From 'a' to 'e' is 4 steps (a→b→c→d→e), even though that's 5 letters.\n"
                 "To get a letter back, cast: (char) ('A' + 1) is 'B'.",
                 "Di itungan, char jadi angkanya (Unicode-nya). char − char ngasih int: JARAK di antara mereka.\n"
                 "⚠️ Jarak ≠ jumlah huruf. Dari 'a' ke 'e' itu 4 langkah (a→b→c→d→e), padahal hurufnya ada 5.\n"
                 "Mau dapet hurufnya lagi, cast: (char) ('A' + 1) itu 'B'."),
        table=dict(head=[L("expression", "ekspresi"), L("result", "hasil")], rows=[["'e' - 'a'", "4"], ["'A' + 1", "66"], ["(char) ('A' + 1)", "B"]]),
        answer=["a"],
        why={"b": ("26 is how many letters there are. The distance from a to z is one less: 25 steps.",
                   "26 itu jumlah hurufnya. Jarak dari a ke z kurang satu: 25 langkah."),
             "c": ("char − char gives an int (a number), not a char.", "char − char ngasih int (angka), bukan char."),
             "d": ("That's a letter. char − char is a number.", "Itu huruf. char − char itu angka.")},
        tests=[dict(main="System.out.println('e' - 'a');\nSystem.out.println('A' + 1);\nSystem.out.println((char) ('A' + 1));\n"
                         "System.out.println('z' - 'a');", expect="4\n66\nB\n25\n")]),
}
