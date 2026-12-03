"""Chapter 9 – Objects and Classes. Source: the Java app's sections 9.1–9.10 (Liang), in the chat's teaching style.
Each "tests" entry is compiled and run by make_chapters.py (expect = exact stdout, COMPILE_ERROR or EXC:Name).
Quick checks are fill-ins: one short exact question, a hint that is a question back (not the answer), then the answer.
Traces are step-by-step runs: (line, [[var, value]], output so far, note EN, note ID); the last output is checked in the JDK."""

CHAPTER = ("Chapter 9 · Objects and Classes", "Bab 9 · Object dan Class")

CIRCLE = """class Circle {
  double radius = 1;                 // data field = state
  Circle() { }                       // constructor (no-arg)
  Circle(double newRadius) {         // constructor
    radius = newRadius;
  }
  double getArea() {                 // method = behavior
    return radius * radius * Math.PI;
  }
}"""

NO = (["no"], ["nggak", "gak", "ga", "enggak", "tidak", "no"])  # yes/no answers, per language
STUDENT = 'class Student {\n  String name;\n  int age;\n  Student() { name = "?"; }\n  Student(String n, int a) {\n    name = n;\n    age = a;\n  }\n}'


def uml(name, fields, methods):
    rows = [name] + fields + methods
    w = max(map(len, rows)) + 2
    line = lambda s: "│ " + s.ljust(w - 1) + "│"
    bar = lambda a, b: a + "─" * w + b
    return "\n".join([bar("┌", "┐"), line(name), bar("├", "┤")] + [line(f) for f in fields]
                     + [bar("├", "┤")] + [line(m) for m in methods] + [bar("└", "┘")])


def QC(q, accept, hint, a, code=None, test=None):
    d = dict(q=q, accept=accept, hint=hint, a=a)
    if code: d["code"] = code
    if test: d["test"] = test
    return d


SLIDES = [
    # 9.1
    dict(tag="WHAT", title=("9.1 Class vs object", "9.1 Class vs object"),
         body=("A class is the blueprint. An object is the thing built from it (an instance). "
               "One class can make as many objects as you want.\n"
               "Every object has 3 things:\n"
               "• identity: it is its own object, even if the data is the same\n"
               "• state: its data fields and their current values\n"
               "• behavior: its methods",
               "Class itu cetakannya. Object itu barang jadinya (instance). "
               "Satu class bisa bikin object sebanyak yang lu mau.\n"
               "Tiap object punya 3 hal:\n"
               "• identity: dia object sendiri, walaupun datanya sama\n"
               "• state: data field-nya sama nilainya sekarang\n"
               "• behavior: method-nya"),
         code=CIRCLE,
         tests=[dict(classes=CIRCLE, main="Circle a = new Circle();\nCircle b = new Circle(2);\n"
                     "System.out.println(a.radius);\nSystem.out.println(b.radius);", expect="1.0\n2.0\n")],
         explain=("⚠️ Exam favourite: \"the state of an object\" = the CURRENT VALUES of its data fields. Behavior = its methods.",
                  "⚠️ Soal favorit: \"state of an object\" = NILAI field-nya sekarang. Behavior = method-nya."),
         qc=QC(("Check you've got it: Circle a = new Circle();  What is a.radius now?",
                "Cek lu udah nangkep belum: Circle a = new Circle();  a.radius sekarang berapa?"),
               ["1.0"],
               ("Look at the field line: double radius = 1;  Does the no-arg constructor change it? And it's a double…",
                "Liat baris field-nya: double radius = 1;  Constructor no-arg ngubah dia gak? Terus tipenya double…"),
               ("1.0. The no-arg constructor is empty, so radius keeps its starting value 1, printed as a double: 1.0. That value is a's state.",
                "1.0. Constructor no-arg-nya kosong, jadi radius tetep nilai awalnya 1, dicetak sebagai double: 1.0. Nilai itu state-nya a."),
               test=dict(classes=CIRCLE, main="System.out.println(new Circle().radius);"))),

    dict(tag="WHAT", title=("9.1 Reading a UML class diagram", "9.1 Baca diagram UML"),
         body=("UML draws a class as a box with 3 parts: the name, the data fields, then the constructors and methods.\n"
               "+ = public, - = private, # = protected. Static members are underlined.",
               "UML gambar class jadi kotak 3 bagian: nama, data field, terus constructor sama method.\n"
               "+ = public, - = private, # = protected. Member static dikasih garis bawah."),
         code=uml("Circle", ["-radius: double"], ["+Circle()", "+Circle(newRadius: double)", "+getArea(): double"])
              + "\n  ↑ name / fields (name: type) / methods(params): return type",
         qc=QC(("Which sign in UML means private?", "Di UML, tanda apa yang artinya private?"),
               ["-"],
               ("+ is public and # is protected. Which sign is left?", "+ itu public, # itu protected. Sisa tanda yang mana?"),
               ("-, like  -radius: double  (a private field radius of type double).",
                "-, kayak  -radius: double  (field private namanya radius, tipenya double)."))),

    # 9.2
    dict(tag="HOW", title=("9.2 Constructors", "9.2 Constructor"), practice="I-34",
         body=("A constructor builds a new object and gives it its starting values. It only runs through new.\n"
               "• its name = the class name, exactly (case-sensitive)\n"
               "• NO return type, not even void\n"
               "• it can be overloaded (several parameter lists)\n"
               "• no parameters = a no-arg constructor",
               "Constructor itu yang bikin object baru sekaligus ngisi nilai awalnya. Dia cuma jalan lewat new.\n"
               "• namanya = nama class, persis (huruf besar/kecil ngaruh)\n"
               "• GAK ada return type, void pun nggak\n"
               "• bisa di-overload (parameter beda-beda)\n"
               "• tanpa parameter = no-arg constructor"),
         code=STUDENT.replace('Student() { name = "?"; }', 'Student() { name = "?"; }          // no-arg')
                     .replace("Student(String n, int a) {", "Student(String n, int a) {         // overloaded"),
         trace=dict(
             code='Student s1 = new Student();\nStudent s2 = new Student("Ana", 19);\n'
                  'System.out.println(s1.name + " " + s1.age);\nSystem.out.println(s2.name + " " + s2.age);',
             steps=[(1, [["s1", '→ Student#1 {name "?", age 0}']], "",
                     'No arguments → the no-arg constructor runs: name = "?". age isn\'t touched, so it keeps its default 0.',
                     'Gak ada argumen → constructor no-arg yang jalan: name = "?". age gak disentuh, jadi tetep default-nya 0.'),
                    (2, [["s1", '→ Student#1 {name "?", age 0}'], ["s2", '→ Student#2 {name "Ana", age 19}']], "",
                     'A String and an int → Java picks Student(String n, int a). n = "Ana", a = 19 go into the fields.',
                     'Ada String sama int → Java milih Student(String n, int a). n = "Ana", a = 19 masuk ke field-nya.'),
                    (3, [["s1", '→ Student#1 {name "?", age 0}'], ["s2", '→ Student#2 {name "Ana", age 19}']], "? 0\n",
                     "Two separate objects, so each one has its own name and age.",
                     "Dua object terpisah, jadi masing-masing punya name sama age sendiri."),
                    (4, [["s1", '→ Student#1 {name "?", age 0}'], ["s2", '→ Student#2 {name "Ana", age 19}']], "? 0\nAna 19\n",
                     "Done: one class, two objects, two different states.",
                     "Beres: satu class, dua object, state-nya beda.")],
             test=dict(classes=STUDENT, main='Student s1 = new Student();\nStudent s2 = new Student("Ana", 19);\n'
                       'System.out.println(s1.name + " " + s1.age);\nSystem.out.println(s2.name + " " + s2.age);')),
         tests=[dict(classes='class Student {\n  String name;\n  void Student() { name = "?"; }\n}',
                     main="System.out.println(new Student().name);", expect="null\n")],
         wr=dict(wrong='void Student() { name = "?"; }', right='Student() { name = "?"; }',
                 reason=("With void it's just a normal method that happens to have the class name. It compiles, but new Student() never runs it.",
                         "Pake void, dia cuma method biasa yang namanya kebetulan sama. Bisa dikompilasi, tapi new Student() gak bakal jalanin dia.")),
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["null"],
               ("Is  void Student()  a constructor? If not, does anything set name when new Student() runs?",
                "void Student()  itu constructor bukan? Kalau bukan, ada yang ngisi name gak pas new Student() jalan?"),
               ("null. void Student() is a normal method, so Java adds its own empty no-arg constructor, and name keeps its default null.",
                "null. void Student() itu method biasa, jadi Java nambahin constructor no-arg kosong sendiri, dan name tetep default-nya, null."),
               code='class Student {\n  String name;\n  void Student() { name = "?"; }\n}\n\nSystem.out.println(new Student().name);',
               test=dict(classes='class Student {\n  String name;\n  void Student() { name = "?"; }\n}',
                         main="System.out.println(new Student().name);"))),

    dict(tag="REMEMBER", title=("9.2 The free constructor disappears", "9.2 Constructor gratisan bisa ilang"),
         body=("If you write NO constructor at all, Java adds an empty no-arg one for you (the default constructor).\n"
               "The moment you write ANY constructor, that free one is gone.",
               "Kalau lu GAK nulis constructor sama sekali, Java nambahin satu no-arg kosong buat lu (default constructor).\n"
               "Begitu lu nulis constructor APA PUN, yang gratisan itu ilang."),
         code="""class Circle {
  double radius;
  Circle(double r) { radius = r; }
}

new Circle(5.0);   // ✅ OK
new Circle();      // ❌ compile error: there is no no-arg constructor""",
         tests=[dict(classes="class Circle {\n  double radius;\n  Circle(double r) { radius = r; }\n}",
                     main="System.out.println(new Circle(5.0).radius);", expect="5.0\n"),
                dict(classes="class Circle {\n  double radius;\n  Circle(double r) { radius = r; }\n}",
                     main="new Circle();", expect="COMPILE_ERROR"),
                dict(classes="class A {\n  A(int x) { }\n}", main="new A();", expect="COMPILE_ERROR")],
         explain=("⚠️ Trap: the question shows a class with only Circle(double r), then calls new Circle(). Answer: compile error.",
                  "⚠️ Jebakan: soalnya kasih class yang cuma punya Circle(double r), terus manggil new Circle(). Jawabannya: compile error."),
         qc=QC(("Does  new A()  compile? (yes / no)", "new A()  bisa dikompilasi gak? (ya / nggak)"),
               NO,
               ("Does A already have a constructor? If so, does Java still add the free no-arg one?",
                "A udah punya constructor belum? Kalau udah, Java masih nambahin yang no-arg gratisan gak?"),
               ("No. A already has A(int x), so Java doesn't add the free no-arg constructor.",
                "Nggak. A udah punya A(int x), jadi Java gak nambahin constructor no-arg gratisan."),
               code="class A {\n  A(int x) { }\n}")),

    # 9.3
    dict(tag="HOW", title=("9.3 Reference variables and the dot", "9.3 Variabel referensi sama titik"),
         body=("A variable never holds the object itself. It holds a reference: the address of the object.\n"
               "Use the dot to reach members: c.radius (field), c.getArea() (method).\n"
               "Instance members need an object, so Circle.getArea() does NOT compile. "
               "Only static members work with the class name, like Math.pow().",
               "Variabel gak pernah nyimpen object-nya langsung. Dia nyimpen referensi: alamat object-nya.\n"
               "Pake titik buat ngakses member: c.radius (field), c.getArea() (method).\n"
               "Member instance butuh object, jadi Circle.getArea() GAK bisa dikompilasi. "
               "Cuma member static yang bisa lewat nama class, kayak Math.pow()."),
         code="""Circle c;                     // declared, no object yet
c = new Circle(5.0);          // create the object, store its address

  c ───→ [ Circle | radius = 5.0 ]

System.out.println(c.radius);      // 5.0
System.out.println(c.getArea());   // 78.53981633974483""",
         tests=[dict(classes=CIRCLE, main="Circle c;\nc = new Circle(5.0);\nSystem.out.println(c.radius);\n"
                     "System.out.println(c.getArea());", expect="5.0\n78.53981633974483\n"),
                dict(classes=CIRCLE, main="Circle.getArea();", expect="COMPILE_ERROR")],
         qc=QC(("Fill the blank to call getArea on the object c:   double area = ____;",
                "Isi titik-titiknya buat manggil getArea di object c:   double area = ____;"),
               ["c.getArea()", "c.getArea();"],
               ("Object name, then a dot, then the method name with ().", "Nama object, terus titik, terus nama method pake ()."),
               ("c.getArea(). Circle.getArea() wouldn't compile, because getArea is an instance method and needs an object.",
                "c.getArea(). Circle.getArea() gak bakal bisa dikompilasi, soalnya getArea itu method instance, butuh object."))),

    dict(tag="REMEMBER", title=("9.3 Default values and null", "9.3 Nilai default sama null"), practice="I-32",
         body=("Data fields get a default value. Local variables (inside a method) get NONE.\n"
               "A reference that points to no object is null. Using a field or method through null "
               "crashes with NullPointerException when the program runs.",
               "Data field dapet nilai default. Variabel lokal (di dalam method) GAK dapet.\n"
               "Referensi yang gak nunjuk ke object apa-apa itu null. Kalau lu pake field atau method lewat null, "
               "programnya crash pas jalan: NullPointerException."),
         code="""field type                  default
String, Circle, arrays…     null
int, long, short, byte      0
float, double               0.0
boolean                     false
char                        '\\u0000'""",
         tests=[dict(main="int x;\nSystem.out.println(x);", expect="COMPILE_ERROR"),
                dict(classes="class Student {\n  int age;\n}", main="Student s = null;\ns.age = 5;",
                     expect="EXC:NullPointerException")],
         explain=("⚠️ int x; System.out.println(x); inside a method → compile error (local, no default).\n"
                  "⚠️ Student s = null; s.age = 5; → compiles, then NullPointerException when it runs.",
                  "⚠️ int x; System.out.println(x); di dalam method → compile error (lokal, gak ada default).\n"
                  "⚠️ Student s = null; s.age = 5; → bisa dikompilasi, terus NullPointerException pas jalan."),
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["0 false null"],
               ("All 3 are fields, so they get defaults. Check the table: int → ?, boolean → ?, String → ?",
                "Tiga-tiganya field, jadi dapet default. Cek tabelnya: int → ?, boolean → ?, String → ?"),
               ("0 false null. Fields get defaults: int 0, boolean false, a reference (String) null.",
                "0 false null. Field dapet default: int 0, boolean false, referensi (String) null."),
               code='class T {\n  int n;\n  boolean ok;\n  String s;\n}\n\nT t = new T();\nSystem.out.println(t.n + " " + t.ok + " " + t.s);',
               test=dict(classes='class T {\n  int n;\n  boolean ok;\n  String s;\n}',
                         main='T t = new T();\nSystem.out.println(t.n + " " + t.ok + " " + t.s);'))),

    # 9.4
    dict(tag="WHAT", title=("9.4 Copying: value vs address", "9.4 Copy: nilai vs alamat"),
         body=("A primitive variable holds the value itself. A reference variable holds an address.\n"
               "So = copies different things: for an int it copies the number. "
               "For an object it copies only the address, and no new object is made.",
               "Variabel primitif nyimpen nilainya langsung. Variabel referensi nyimpen alamat.\n"
               "Jadi = nyalin hal yang beda: buat int dia nyalin angkanya. "
               "Buat object dia cuma nyalin alamatnya, gak ada object baru."),
         code="""int i = 1, j = 2;
i = j;            // i = 2, still two separate numbers

before:  c1 ──→ [radius 5]     after c1 = c2:   [radius 5]  ← garbage
         c2 ──→ [radius 9]                c1 ─┐
                                          c2 ─┴─→ [radius 9]""",
         trace=dict(
             code="Circle c1 = new Circle(5);\nCircle c2 = new Circle(9);\nc1 = c2;\nc1.radius = 100;\nSystem.out.println(c2.radius);",
             steps=[(1, [["c1", "→ Circle#1 (radius 5.0)"]], "",
                     "new makes object #1. c1 holds its address, not the object.",
                     "new bikin object #1. c1 nyimpen alamatnya, bukan object-nya."),
                    (2, [["c1", "→ Circle#1 (radius 5.0)"], ["c2", "→ Circle#2 (radius 9.0)"]], "",
                     "A second object, #2, with its address in c2.",
                     "Object kedua, #2, alamatnya di c2."),
                    (3, [["c1", "→ Circle#2 (radius 9.0)"], ["c2", "→ Circle#2 (radius 9.0)"]], "",
                     "Only the ADDRESS is copied. Now both point to #2. Nobody points to #1 anymore → garbage.",
                     "Yang dicopy cuma ALAMAT-nya. Sekarang dua-duanya nunjuk ke #2. #1 udah gak ditunjuk siapa-siapa → garbage."),
                    (4, [["c1", "→ Circle#2 (radius 100.0)"], ["c2", "→ Circle#2 (radius 100.0)"]], "",
                     "One object, two names. Changing it through c1 changes what c2 sees too.",
                     "Satu object, dua nama. Diubah lewat c1, c2 juga ngeliat perubahannya."),
                    (5, [["c1", "→ Circle#2 (radius 100.0)"], ["c2", "→ Circle#2 (radius 100.0)"]], "100.0\n",
                     "So c2.radius is 100.0.", "Jadi c2.radius = 100.0.")],
             test=dict(classes=CIRCLE, main="Circle c1 = new Circle(5);\nCircle c2 = new Circle(9);\nc1 = c2;\n"
                       "c1.radius = 100;\nSystem.out.println(c2.radius);")),
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["7.0"],
               ("After b = a, how many Circle objects are there: 1 or 2? Then b.radius = 7 changes which one?",
                "Abis b = a, object Circle-nya ada berapa: 1 atau 2? Terus b.radius = 7 ngubah yang mana?"),
               ("7.0. b = a copies the address, so a and b point to the same object.",
                "7.0. b = a nyalin alamatnya, jadi a sama b nunjuk ke object yang sama."),
               code="Circle a = new Circle(1);\nCircle b = a;\nb.radius = 7;\nSystem.out.println(a.radius);",
               test=dict(classes=CIRCLE, main="Circle a = new Circle(1);\nCircle b = a;\nb.radius = 7;\nSystem.out.println(a.radius);"))),

    dict(tag="REMEMBER", title=("9.4 Garbage and ==", "9.4 Garbage sama =="),
         body=("An object that no variable points to anymore is garbage. The JVM frees it by itself "
               "(garbage collection). Setting a variable to null drops its link.\n"
               "== on objects compares addresses: is it the SAME object? It does not compare the contents.",
               "Object yang udah gak ditunjuk variabel mana pun itu garbage. JVM ngebuangnya sendiri "
               "(garbage collection). Ngisi variabel pake null = mutusin link-nya.\n"
               "== di object ngebandingin alamat: object-nya SAMA gak? Isinya gak dibandingin."),
         code="""Circle a = new Circle(3);
Circle b = new Circle(3);
Circle c = a;
System.out.println(a == b);   // false (two objects)
System.out.println(a == c);   // true  (same object)""",
         tests=[dict(classes=CIRCLE, main="Circle a = new Circle(3);\nCircle b = new Circle(3);\nCircle c = a;\n"
                     "System.out.println(a == b);\nSystem.out.println(a == c);", expect="false\ntrue\n")],
         explain=("⚠️ Counting garbage: follow each object. It's garbage only when it has lost its LAST reference.",
                  "⚠️ Ngitung garbage: ikutin tiap object. Dia garbage cuma kalau referensi TERAKHIR-nya udah ilang."),
         qc=QC(("How many objects are garbage after these 4 lines?", "Abis 4 baris ini, berapa object yang jadi garbage?"),
               ["1"],
               ("Follow object A: after x = y, does any variable still point to it? Now follow B: does x point to it?",
                "Ikutin object A: abis x = y, masih ada variabel yang nunjuk dia gak? Sekarang ikutin B: x nunjuk ke dia gak?"),
               ("1, object A. B lost y, but x still points to it, so B is not garbage.",
                "1, object A. B kehilangan y, tapi x masih nunjuk ke dia, jadi B bukan garbage."),
               code="Circle x = new Circle(1);   // object A\nCircle y = new Circle(2);   // object B\nx = y;\ny = null;")),

    # 9.5
    dict(tag="HOW", title=("9.5 Library classes: Date, Random, Point2D", "9.5 Class bawaan: Date, Random, Point2D"),
         body=("Library classes work like your own: create them with new, use them with the dot.\n"
               "• java.util.Date: new Date() is the current time, toString() gives text like Sun Mar 09 13:50:19 EST 2003\n"
               "• java.util.Random: nextInt(n) gives 0…n-1, nextDouble() gives [0.0, 1.0), nextBoolean()\n"
               "• Point2D: new Point2D(x, y), distance(p), midpoint(p), getX(), getY()",
               "Class bawaan cara pakainya sama kayak class lu sendiri: bikin pake new, pake lewat titik.\n"
               "• java.util.Date: new Date() = waktu sekarang, toString() ngasih teks kayak Sun Mar 09 13:50:19 EST 2003\n"
               "• java.util.Random: nextInt(n) ngasih 0…n-1, nextDouble() ngasih [0.0, 1.0), nextBoolean()\n"
               "• Point2D: new Point2D(x, y), distance(p), midpoint(p), getX(), getY()"),
         code="""Random r1 = new Random(3);
Random r2 = new Random(3);
for (int i = 0; i < 5; i++)
  System.out.print(r1.nextInt(1000) + " ");   // 734 660 210 581 128
System.out.println();
for (int i = 0; i < 5; i++)
  System.out.print(r2.nextInt(1000) + " ");   // the same 5 numbers""",
         tests=[dict(imports="import java.util.Random;",
                     main='Random r1 = new Random(3);\nRandom r2 = new Random(3);\nfor (int i = 0; i < 5; i++)\n'
                          '  System.out.print(r1.nextInt(1000) + " ");\nSystem.out.println();\nfor (int i = 0; i < 5; i++)\n'
                          '  System.out.print(r2.nextInt(1000) + " ");',
                     expect="734 660 210 581 128 \n734 660 210 581 128 ")],
         explain=("⚠️ Same seed = same sequence, on every run. new Random() with no seed uses the clock, so it changes each run.",
                  "⚠️ Seed sama = urutan angkanya sama, tiap kali di-run. new Random() tanpa seed pake jam, jadi berubah tiap run."),
         qc=QC(("new Random().nextInt(6)  — what's the BIGGEST number it can return?",
                "new Random().nextInt(6)  — angka PALING GEDE yang bisa keluar berapa?"),
               ["5"],
               ("nextInt(n) gives 0 up to n-1. What's 6 - 1?", "nextInt(n) ngasih 0 sampe n-1. 6 - 1 berapa?"),
               ("5. nextInt(6) gives 0, 1, 2, 3, 4 or 5, never 6.", "5. nextInt(6) ngasih 0, 1, 2, 3, 4 atau 5, gak pernah 6."))),

    # 9.6
    dict(tag="WHAT", title=("9.6 static vs instance", "9.6 static vs instance"), practice="III-8",
         body=("An instance field belongs to ONE object: every object has its own copy.\n"
               "A static field belongs to the CLASS: one copy shared by every object. "
               "If one object changes it, they all see the change.\n"
               "static final = a shared constant, like Math.PI.",
               "Field instance punya SATU object: tiap object punya salinan sendiri.\n"
               "Field static punya CLASS-nya: cuma satu, dipake bareng semua object. "
               "Kalau satu object ngubah, semuanya kena.\n"
               "static final = konstanta bareng, kayak Math.PI."),
         code="""class Circle {
  double radius;                     // instance: each circle has its own
  static int numberOfObjects = 0;    // static: one shared counter
  Circle(double r) {
    radius = r;
    numberOfObjects++;
  }
}""",
         trace=dict(
             code='Circle a = new Circle(1);\nCircle b = new Circle(2);\n'
                  'System.out.println(a.radius + " " + b.radius);\nSystem.out.println(Circle.numberOfObjects);',
             steps=[(1, [["a", "→ Circle#1 (radius 1.0)"], ["Circle.numberOfObjects", "1"]], "",
                     "The constructor sets a's own radius, then numberOfObjects++ bumps the ONE shared counter: 0 → 1.",
                     "Constructor ngisi radius punya a sendiri, terus numberOfObjects++ naikin SATU-SATUNYA counter bareng: 0 → 1."),
                    (2, [["a", "→ Circle#1 (radius 1.0)"], ["b", "→ Circle#2 (radius 2.0)"], ["Circle.numberOfObjects", "2"]], "",
                     "b gets its own radius. The counter is the same box as before, so it goes 1 → 2.",
                     "b dapet radius sendiri. Counter-nya kotak yang sama kayak tadi, jadi naik 1 → 2."),
                    (3, [["a", "→ Circle#1 (radius 1.0)"], ["b", "→ Circle#2 (radius 2.0)"], ["Circle.numberOfObjects", "2"]], "1.0 2.0\n",
                     "Instance fields: each object prints its own radius.",
                     "Field instance: tiap object nge-print radius-nya sendiri."),
                    (4, [["a", "→ Circle#1 (radius 1.0)"], ["b", "→ Circle#2 (radius 2.0)"], ["Circle.numberOfObjects", "2"]], "1.0 2.0\n2\n",
                     "Static field: one value for the whole class, read through the class name.",
                     "Field static: satu nilai buat seluruh class, dibaca lewat nama class-nya.")],
             test=dict(classes="class Circle {\n  double radius;\n  static int numberOfObjects = 0;\n"
                               "  Circle(double r) {\n    radius = r;\n    numberOfObjects++;\n  }\n}",
                       main='Circle a = new Circle(1);\nCircle b = new Circle(2);\n'
                            'System.out.println(a.radius + " " + b.radius);\nSystem.out.println(Circle.numberOfObjects);')),
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["1 2"],
               ("i: each Foo has its own, starting at 0. s: one for everyone. How many times did a constructor run?",
                "i: tiap Foo punya sendiri, mulai dari 0. s: satu buat semua. Constructor-nya jalan berapa kali?"),
               ("1 2. f2's own i went 0 → 1. s is shared, so both new calls counted it: 2.",
                "1 2. i punya f2 cuma 0 → 1. s dipake bareng, jadi dua kali new dua-duanya keitung: 2."),
               code='class Foo {\n  int i;\n  static int s;\n  Foo() { i++; s++; }\n}\n\nFoo f1 = new Foo();\nFoo f2 = new Foo();\nSystem.out.println(f2.i + " " + f2.s);',
               test=dict(classes="class Foo {\n  int i;\n  static int s;\n  Foo() { i++; s++; }\n}",
                         main='Foo f1 = new Foo();\nFoo f2 = new Foo();\nSystem.out.println(f2.i + " " + f2.s);'))),

    dict(tag="REMEMBER", title=("9.6 What static code may use", "9.6 Kode static boleh pake apa"), practice="I-31",
         body=("• A static method has no object, so it can't use instance fields or instance methods directly. There's no this either.\n"
               "• An instance method can use both instance and static members.\n"
               "• main is static, so it can't call a non-static method of its own class directly.",
               "• Method static gak punya object, jadi gak bisa langsung pake field atau method instance. this juga gak ada.\n"
               "• Method instance boleh pake member instance DAN static.\n"
               "• main itu static, jadi gak bisa langsung manggil method non-static di class-nya sendiri."),
         tests=[dict(full="public class Main {\n  int count = 0;\n  public static void main(String[] args) {\n    count++;\n  }\n}\n",
                     expect="COMPILE_ERROR"),
                dict(full="public class Main {\n  static int count = 0;\n  public static void main(String[] args) {\n"
                          "    count++;\n    System.out.println(count);\n  }\n}\n", expect="1\n")],
         wr=dict(wrong="public class Main {\n  int count = 0;\n  public static void main(String[] args) {\n    count++;   // ❌ no object\n  }\n}",
                 right="public class Main {\n  static int count = 0;\n  public static void main(String[] args) {\n    count++;   // ✅ static\n  }\n}",
                 reason=("main is static, so it only reaches static members directly. Make count static, or make an object first: new Main().count++.",
                         "main itu static, jadi dia cuma bisa langsung pake member static. Bikin count jadi static, atau bikin object dulu: new Main().count++.")),
         qc=QC(("Can an INSTANCE method use a static field? (yes / no)", "Method INSTANCE boleh pake field static gak? (ya / nggak)"),
               (["yes"], ["ya", "iya", "boleh", "bisa", "yes"]),
               ("The problem is static code that has no object. Does an instance method have an object?",
                "Masalahnya itu kode static yang gak punya object. Method instance punya object gak?"),
               ("Yes. Instance methods can use instance AND static members. Only static → instance is the problem.",
                "Boleh. Method instance bisa pake member instance DAN static. Yang gak boleh cuma static → instance."))),

    # 9.7
    dict(tag="HOW", title=("9.7 private, getters and setters", "9.7 private, getter, setter"),
         body=("Who can see a member:\n"
               "• public: every class, every package\n"
               "• no modifier: classes in the same package\n"
               "• private: only its own class\n"
               "(protected comes with inheritance.)\n"
               "Encapsulation = make the fields private and give access through methods. "
               "Getter: getRadius() (for a boolean: isXxx()). Setter: setRadius(…), which can reject bad values.",
               "Siapa yang bisa liat member-nya:\n"
               "• public: semua class, semua package\n"
               "• tanpa modifier: class di package yang sama\n"
               "• private: cuma class-nya sendiri\n"
               "(protected nanti di bab inheritance.)\n"
               "Encapsulation = field-nya dibikin private, aksesnya lewat method. "
               "Getter: getRadius() (buat boolean: isXxx()). Setter: setRadius(…), yang bisa nolak nilai ngaco."),
         code="""class Circle {
  private double radius = 1;
  public double getRadius() { return radius; }
  public void setRadius(double radius) {
    this.radius = (radius >= 0) ? radius : 0;   // validation
  }
}

Circle c = new Circle();
c.setRadius(-5);
System.out.println(c.getRadius());   // 0.0
// c.radius = 3;   ❌ compile error: radius has private access""",
         tests=[dict(classes="class Circle {\n  private double radius = 1;\n  public double getRadius() { return radius; }\n"
                             "  public void setRadius(double radius) {\n    this.radius = (radius >= 0) ? radius : 0;\n  }\n}",
                     main="Circle c = new Circle();\nc.setRadius(-5);\nSystem.out.println(c.getRadius());", expect="0.0\n"),
                dict(classes="class Circle {\n  private double radius = 1;\n}", main="Circle c = new Circle();\nc.radius = 3;",
                     expect="COMPILE_ERROR")],
         explain=("⚠️ private works per CLASS, not per object: a Circle method may read another Circle's private radius.",
                  "⚠️ private itu per CLASS, bukan per object: method di Circle boleh baca radius private punya Circle lain."),
         qc=QC(("Write the getter's name for  private boolean done;", "Tulis nama getter buat  private boolean done;"),
               ["isDone()", "isDone"],
               ("A boolean getter doesn't start with get. What does it start with?", "Getter boolean gak diawali get. Diawali apa?"),
               ("isDone(). Boolean getters use is…, all other getters use get….",
                "isDone(). Getter boolean pake is…, getter lain pake get…."))),

    # 9.8
    dict(tag="HOW", title=("9.8 Passing objects to methods", "9.8 Ngirim object ke method"), practice="I-29, III-6",
         body=("Java is ALWAYS pass-by-value.\n"
               "• primitive: the method gets a copy of the value, so the caller's variable never changes\n"
               "• object: the method gets a copy of the ADDRESS. It points to the same object, so changing the object's "
               "fields shows outside. But c = new …() inside the method only moves the local copy.",
               "Java SELALU pass-by-value.\n"
               "• primitif: method dapet fotokopi nilainya, jadi variabel si pemanggil gak pernah berubah\n"
               "• object: method dapet fotokopi ALAMAT-nya. Dia nunjuk ke object yang sama, jadi kalau field-nya diubah, "
               "keliatan di luar. Tapi c = new …() di dalam method cuma mindahin fotokopinya."),
         trace=dict(
             code="static void change(Circle c) { c.radius = 20; }\nstatic void reset(Circle c)  { c = new Circle(1); }\n"
                  "static void inc(int x)       { x++; }\n\nCircle c = new Circle(5);\nint n = 5;\nchange(c);\nreset(c);\ninc(n);\n"
                  'System.out.println(c.radius + " " + n);',
             steps=[(5, [["c", "→ Circle#1 (radius 5.0)"]], "",
                     "main's c holds the address of Circle#1.", "c punya main nyimpen alamat Circle#1."),
                    (6, [["c", "→ Circle#1 (radius 5.0)"], ["n", "5"]], "", "n holds the number 5 itself.", "n nyimpen angka 5-nya langsung."),
                    (1, [["c", "→ Circle#1 (radius 20.0)"], ["n", "5"], ["change's c", "→ Circle#1"]], "",
                     "change(c) gets a COPY of the address → the same Circle#1. Its radius becomes 20, and main sees it.",
                     "change(c) dapet FOTOKOPI alamatnya → Circle#1 yang sama. radius-nya jadi 20, dan main ngeliat itu."),
                    (2, [["c", "→ Circle#1 (radius 20.0)"], ["n", "5"], ["reset's c", "→ Circle#2 (radius 1.0)"]], "",
                     "reset moves only ITS OWN copy to a new object. main's c still points to Circle#1.",
                     "reset cuma mindahin fotokopi PUNYA DIA ke object baru. c punya main masih nunjuk Circle#1."),
                    (3, [["c", "→ Circle#1 (radius 20.0)"], ["n", "5"], ["inc's x", "6"]], "",
                     "x is a copy of n. x becomes 6, n stays 5.", "x itu fotokopi n. x jadi 6, n tetep 5."),
                    (10, [["c", "→ Circle#1 (radius 20.0)"], ["n", "5"]], "20.0 5\n",
                     "Only change() had an effect you can see outside.", "Cuma change() yang efeknya keliatan di luar.")],
             test=dict(classes=CIRCLE,
                       extra="static void change(Circle c) { c.radius = 20; }\nstatic void reset(Circle c)  { c = new Circle(1); }\n"
                             "static void inc(int x)       { x++; }",
                       main='Circle c = new Circle(5);\nint n = 5;\nchange(c);\nreset(c);\ninc(n);\nSystem.out.println(c.radius + " " + n);')),
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["1.0"],
               ("swap gets copies of the two addresses. Swapping the copies… does that move main's x?",
                "swap dapet fotokopi dua alamatnya. Nuker fotokopinya… itu mindahin x punya main gak?"),
               ("1.0. swap only swaps its own copies of the addresses. x still points to the radius-1 circle.",
                "1.0. swap cuma nuker fotokopi alamatnya sendiri. x masih nunjuk ke circle radius 1."),
               code="static void swap(Circle a, Circle b) { Circle t = a; a = b; b = t; }\n\nCircle x = new Circle(1), y = new Circle(2);\nswap(x, y);\nSystem.out.println(x.radius);",
               test=dict(classes=CIRCLE, extra="static void swap(Circle a, Circle b) { Circle t = a; a = b; b = t; }",
                         main="Circle x = new Circle(1), y = new Circle(2);\nswap(x, y);\nSystem.out.println(x.radius);"))),

    dict(tag="REMEMBER", title=("9.8 Arrays of objects", "9.8 Array of object"),
         body=("An array of objects is an array of ADDRESSES. new Circle[3] makes 3 null slots and zero Circle objects. "
               "Create each object yourself, or you get a NullPointerException.",
               "Array of object itu array isi ALAMAT. new Circle[3] bikin 3 slot null, object Circle-nya nol. "
               "Bikin tiap object-nya sendiri, kalau nggak kena NullPointerException."),
         code="""Circle[] arr = new Circle[3];        // [null, null, null]
System.out.println(arr[0]);          // null
for (int i = 0; i < arr.length; i++)
  arr[i] = new Circle(i);            // now 3 objects
System.out.println(arr[2].radius);   // 2.0

  arr ──→ [ • | • | • ]
            ↓   ↓   ↓
          [0] [1] [2]   ← Circle objects (radius)""",
         tests=[dict(classes=CIRCLE, main="Circle[] arr = new Circle[3];\nSystem.out.println(arr[0]);\n"
                     "for (int i = 0; i < arr.length; i++)\n  arr[i] = new Circle(i);\nSystem.out.println(arr[2].radius);",
                     expect="null\n2.0\n"),
                dict(classes=CIRCLE, main="Circle[] arr = new Circle[3];\narr[0].getArea();", expect="EXC:NullPointerException")],
         qc=QC(("Circle[] a = new Circle[5];   How many Circle objects exist now?", "Circle[] a = new Circle[5];   Sekarang ada berapa object Circle?"),
               ["0"],
               ("new Circle[5] makes the array. Did anything call new Circle(…) yet?",
                "new Circle[5] cuma bikin array-nya. Udah ada yang manggil new Circle(…) belum?"),
               ("0. Only 5 null references. Each Circle needs its own new Circle(…).",
                "0. Cuma 5 referensi null. Tiap Circle butuh new Circle(…) sendiri."))),

    # 9.9
    dict(tag="REMEMBER", title=("9.9 Immutable objects", "9.9 Object immutable"),
         body=("Immutable = its contents can never change after it's created (String, Integer…).\n"
               "A class is immutable only if:\n"
               "• all fields are private\n"
               "• there are no setters\n"
               "• no getter returns a reference to a mutable object (like an array or a Date)",
               "Immutable = isinya gak bisa diubah lagi setelah dibikin (String, Integer…).\n"
               "Class baru immutable kalau:\n"
               "• semua field-nya private\n"
               "• gak ada setter\n"
               "• gak ada getter yang ngasih referensi ke object yang bisa diubah (kayak array atau Date)"),
         code="""class Student {
  private int[] scores = {90, 80};
  public int[] getScores() { return scores; }   // leaks the array!
}

Student s = new Student();
s.getScores()[0] = 0;                  // changes the student's data
System.out.println(s.getScores()[0]);  // 0""",
         tests=[dict(classes="class Student {\n  private int[] scores = {90, 80};\n  public int[] getScores() { return scores; }\n}",
                     main="Student s = new Student();\ns.getScores()[0] = 0;\nSystem.out.println(s.getScores()[0]);", expect="0\n"),
                dict(classes="class Student {\n  private int[] scores = {90, 80};\n  public int[] getScores() { return scores.clone(); }\n}",
                     main="Student s = new Student();\ns.getScores()[0] = 0;\nSystem.out.println(s.getScores()[0]);", expect="90\n")],
         explain=("⚠️ private fields + no setters is NOT enough. Fix: return a copy, like scores.clone().",
                  "⚠️ Field private + gak ada setter itu BELUM cukup. Solusinya: balikin salinannya, kayak scores.clone()."),
         qc=QC(("Make the getter safe:   public int[] getScores() { return scores.____(); }",
                "Bikin getter-nya aman:   public int[] getScores() { return scores.____(); }"),
               ["clone"],
               ("You need the array method that makes a copy (from 7.5 Copying Arrays).",
                "Lu butuh method array yang bikin salinan (dari 7.5 Copying Arrays)."),
               ("clone. scores.clone() returns a NEW array, so changing it can't touch the student's real scores.",
                "clone. scores.clone() ngasih array BARU, jadi diubah pun gak nyentuh scores asli si student."))),

    # 9.10
    dict(tag="HOW", title=("9.10 Scope and this", "9.10 Scope sama this"), practice="I-9",
         body=("Scope:\n"
               "• a field (instance or static) works in the whole class\n"
               "• a local variable lives from its declaration to the end of its block, and needs a value first\n"
               "• a local variable with the same name as a field hides the field\n"
               "this = the object running the method right now. this.radius reaches the hidden field.",
               "Scope:\n"
               "• field (instance atau static) berlaku di seluruh class\n"
               "• variabel lokal hidup dari dia dideklarasiin sampe akhir blok-nya, dan harus dikasih nilai dulu\n"
               "• variabel lokal yang namanya sama kayak field bakal nutupin field-nya\n"
               "this = object yang lagi jalanin method-nya sekarang. this.radius buat ngakses field yang ketutup."),
         tests=[dict(classes="class Circle {\n  double radius;\n  Circle(double radius) {\n    radius = radius;\n  }\n}",
                     main="System.out.println(new Circle(5).radius);", expect="0.0\n"),
                dict(classes="class Circle {\n  double radius;\n  Circle(double radius) {\n    this.radius = radius;\n  }\n}",
                     main="System.out.println(new Circle(5).radius);", expect="5.0\n")],
         wr=dict(wrong="Circle(double radius) {\n  radius = radius;        // parameter = itself\n}",
                 right="Circle(double radius) {\n  this.radius = radius;   // field = parameter\n}",
                 reason=("Without this, both names mean the parameter, so the field stays 0.0. It compiles, so it's a sneaky logic bug.",
                         "Tanpa this, dua-duanya artinya parameter, jadi field-nya tetep 0.0. Bisa dikompilasi, jadi bug-nya diem-diem.")),
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["1"],
               ("Inside set, which size does  size = size  mean: the field or the parameter? Then did the field change?",
                "Di dalam set,  size = size  itu size yang mana: field atau parameter? Terus field-nya berubah gak?"),
               ("1. size = size assigns the parameter to itself, so the field never changes. Fix: this.size = size.",
                "1. size = size ngisi parameter ke dirinya sendiri, jadi field-nya gak pernah berubah. Benerinnya: this.size = size."),
               code="class Box {\n  int size = 1;\n  void set(int size) { size = size; }\n}\n\nBox b = new Box();\nb.set(9);\nSystem.out.println(b.size);",
               test=dict(classes="class Box {\n  int size = 1;\n  void set(int size) { size = size; }\n}",
                         main="Box b = new Box();\nb.set(9);\nSystem.out.println(b.size);"))),

    dict(tag="REMEMBER", title=("9.10 this(...) calls another constructor", "9.10 this(...) manggil constructor lain"), practice="I-34",
         body=("this(...) calls another constructor of the same class. It must be the FIRST statement, "
               "and that other constructor runs first. this can't be used in a static method.",
               "this(...) manggil constructor lain di class yang sama. Dia harus jadi baris PERTAMA, "
               "dan constructor yang dipanggil itu jalan duluan. this gak bisa dipake di method static."),
         trace=dict(
             code='class Circle {\n  double radius;\n  Circle(double radius) { this.radius = radius; }\n  Circle() {\n'
                  '    this(1.0);            // must be the first line\n    System.out.println("made " + radius);\n  }\n}\n\n'
                  "new Circle();             // in main",
             steps=[(10, [], "", "new Circle() with no arguments → Java picks the no-arg constructor (line 4).",
                     "new Circle() tanpa argumen → Java milih constructor no-arg (baris 4)."),
                    (5, [["this.radius", "0.0"]], "", "Its first line, this(1.0), jumps to the OTHER constructor first.",
                     "Baris pertamanya, this(1.0), loncat ke constructor YANG LAIN dulu."),
                    (3, [["this.radius", "1.0"]], "", "The 1-arg constructor sets the field: this.radius = 1.0.",
                     "Constructor 1-argumen ngisi field-nya: this.radius = 1.0."),
                    (6, [["this.radius", "1.0"]], "made 1.0\n", "Back in the no-arg constructor, which now prints.",
                     "Balik lagi ke constructor no-arg, yang sekarang nge-print.")],
             test=dict(classes='class Circle {\n  double radius;\n  Circle(double radius) { this.radius = radius; }\n'
                               '  Circle() {\n    this(1.0);\n    System.out.println("made " + radius);\n  }\n}',
                       main="new Circle();")),
         tests=[dict(classes='class Circle {\n  double radius;\n  Circle(double radius) { this.radius = radius; }\n'
                             '  Circle() {\n    System.out.println("hi");\n    this(1.0);\n  }\n}',
                     main="new Circle();", expect="COMPILE_ERROR")],
         qc=QC(("A constructor body is  System.out.println(\"hi\"); this(1.0);   Does it compile? (yes / no)",
                "Isi constructor-nya  System.out.println(\"hi\"); this(1.0);   Bisa dikompilasi gak? (ya / nggak)"),
               NO,
               ("Where must this(...) be inside a constructor?", "this(...) harus ada di mana di dalam constructor?"),
               ("No. this(...) must be the first statement of the constructor.", "Nggak. this(...) harus jadi baris pertama di constructor."))),
]
