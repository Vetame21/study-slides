"""Chapter 11 – Inheritance and Polymorphism. Source: the Java app's sections 11.1–11.14 (Liang), in the chat's teaching style.
Same format as ch09.py: tests are run in the JDK, quick checks are fill-ins (question, hint that asks back, answer)."""

CHAPTER = ("Chapter 11 · Inheritance and Polymorphism", "Bab 11 · Inheritance dan Polymorphism")

NO = (["no"], ["nggak", "gak", "ga", "enggak", "tidak", "no"])
UTIL = "import java.util.*;"

GEO = """class GeometricObject {
  private String color = "white";
  private boolean filled;
  public String getColor() { return color; }
  public boolean isFilled() { return filled; }
}

class Circle extends GeometricObject {      // Circle IS-A GeometricObject
  private double radius;                    // + a new field
  public Circle(double radius) { this.radius = radius; }
  public double getArea() {                 // + a new method
    return radius * radius * Math.PI;
  }
}"""

CHAIN = """class Person {
  Person() { System.out.println("(1) Person"); }
}
class Employee extends Person {
  Employee() {
    this("(2) Employee(String)");
    System.out.println("(3) Employee()");
  }
  Employee(String s) { System.out.println(s); }
}
class Faculty extends Employee {
  Faculty() { System.out.println("(4) Faculty"); }
}"""

PEOPLE = """class Person {
  public String toString() { return "Person"; }
}
class Student extends Person {
  public String toString() { return "Student"; }
}
class GraduateStudent extends Student { }"""

MYSTACK = """class MyStack {
  private ArrayList<Object> list = new ArrayList<>();   // has-a list
  public boolean isEmpty() { return list.isEmpty(); }
  public int getSize() { return list.size(); }
  public Object peek() { return list.get(getSize() - 1); }
  public Object pop() { return list.remove(getSize() - 1); }
  public void push(Object o) { list.add(o); }
}"""


def QC(q, accept, hint, a, code=None, test=None):
    d = dict(q=q, accept=accept, hint=hint, a=a)
    if code: d["code"] = code
    if test: d["test"] = test
    return d


SLIDES = [
    # 11.2
    dict(tag="WHAT", title=("11.2 Superclass and subclass", "11.2 Superclass sama subclass"), practice="I-13",
         body=("When several classes share things (Circle, Rectangle: color, filled), put those in one superclass (parent) "
               "and let the others extend it. They become subclasses (children).\n"
               "Inheritance means is-a: a circle IS a geometric object.\n"
               "A subclass can: add fields, add methods, and override methods it inherited.",
               "Kalau beberapa class punya hal yang sama (Circle, Rectangle: color, filled), taruh itu di satu superclass (induk) "
               "terus class lain nge-extend dia. Mereka jadi subclass (anak).\n"
               "Inheritance artinya is-a: lingkaran ITU objek geometri.\n"
               "Subclass bisa: nambah field, nambah method, sama nge-override method warisannya."),
         code=GEO,
         tests=[dict(classes=GEO, main='Circle c = new Circle(1);\nSystem.out.println(c.getColor() + " " + c.isFilled());',
                     expect="white false\n"),
                dict(classes="class A { }\nclass B { }\nclass C extends A, B { }", main="", expect="COMPILE_ERROR")],
         explain=("⚠️ Only ONE superclass: class C extends A, B is a compile error. (Several parents is what interfaces are for, Chapter 13.)",
                  "⚠️ Superclass-nya cuma boleh SATU: class C extends A, B itu compile error. (Mau banyak induk? Itu gunanya interface, Bab 13.)"),
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["white false"],
               ("Circle doesn't write getColor or isFilled. Where do they come from, and what are their starting values?",
                "Circle gak nulis getColor atau isFilled. Asalnya dari mana, terus nilai awalnya apa?"),
               ("white false. Circle inherits both methods from GeometricObject: color starts as \"white\", filled is a boolean field, so false.",
                "white false. Circle dapet dua method itu dari GeometricObject: color awalnya \"white\", filled field boolean, jadi false."),
               code='Circle c = new Circle(1);\nSystem.out.println(c.getColor() + " " + c.isFilled());',
               test=dict(classes=GEO, main='Circle c = new Circle(1);\nSystem.out.println(c.getColor() + " " + c.isFilled());'))),

    dict(tag="REMEMBER", title=("11.2 What a subclass gets", "11.2 Subclass dapet apa aja"), practice="I-13, I-38",
         body=("• public and protected members: inherited, use them directly\n"
               "• private fields: they ARE inside the object, but the subclass can't touch them by name. Use the getter/setter.\n"
               "• constructors: NOT inherited. The subclass calls them with super(…).\n"
               "• no extends at all → the superclass is java.lang.Object\n"
               "Use extends only for a real is-a. For has-a (a car has an engine), use a field.",
               "• member public sama protected: diwarisin, langsung pake aja\n"
               "• field private: ADA di dalem object-nya, tapi subclass gak bisa nyebut namanya. Pake getter/setter.\n"
               "• constructor: GAK diwarisin. Subclass manggilnya pake super(…).\n"
               "• gak nulis extends sama sekali → superclass-nya java.lang.Object\n"
               "Pake extends cuma buat is-a beneran. Buat has-a (mobil punya mesin), pake field."),
         code="""class A {
  private int secret = 1;
  public int getSecret() { return secret; }
}
class B extends A {
  int peek1() { return secret; }        // ❌ compile error: secret is private in A
  int peek2() { return getSecret(); }   // ✅ through the public getter
}""",
         tests=[dict(classes="class A {\n  private int secret = 1;\n  public int getSecret() { return secret; }\n}\n"
                             "class B extends A {\n  int peek1() { return secret; }\n}", main="", expect="COMPILE_ERROR"),
                dict(classes="class A {\n  private int secret = 1;\n  public int getSecret() { return secret; }\n}\n"
                             "class B extends A {\n  int peek2() { return getSecret(); }\n}",
                     main="System.out.println(new B().peek2());", expect="1\n"),
                dict(classes="class X { }", main="Object o = new X();\nSystem.out.println(o instanceof Object);", expect="true\n")],
         qc=QC(("A class has no extends. What is its superclass?", "Sebuah class gak nulis extends. Superclass-nya apa?"),
               ["Object", "java.lang.Object"],
               ("Every class in Java has a parent, except one class at the very top. Which one?",
                "Semua class di Java punya induk, kecuali satu class di paling atas. Yang mana?"),
               ("Object (java.lang.Object). That's why every object has toString() and equals().",
                "Object (java.lang.Object). Makanya semua object punya toString() sama equals()."))),

    # 11.3
    dict(tag="HOW", title=("11.3 The super keyword", "11.3 Keyword super"),
         body=("super has two jobs:\n"
               "• super(args): call the superclass constructor. It must be the FIRST line of the constructor.\n"
               "• super.method(): call the superclass version of a method (handy inside an override).\n"
               "You can't call the parent constructor by its name, and you can't use this(…) and super(…) in the same constructor.",
               "super punya dua tugas:\n"
               "• super(args): manggil constructor superclass. Harus jadi baris PERTAMA di constructor.\n"
               "• super.method(): manggil versi superclass dari method itu (berguna di dalem override).\n"
               "Constructor induk gak bisa dipanggil pake namanya, dan this(…) sama super(…) gak bisa barengan di satu constructor."),
         code="""class Shape {
  String color;
  Shape(String color) { this.color = color; }
  String describe() { return "a " + color + " shape"; }
}
class Circle extends Shape {
  double r;
  Circle(double r, String color) {
    super(color);                 // parent constructor, FIRST line
    this.r = r;
  }
  String describe() {
    return super.describe() + " with radius " + r;   // parent's version + more
  }
}

System.out.println(new Circle(2, "red").describe());   // a red shape with radius 2.0""",
         tests=[dict(classes='class Shape {\n  String color;\n  Shape(String color) { this.color = color; }\n'
                             '  String describe() { return "a " + color + " shape"; }\n}\n'
                             'class Circle extends Shape {\n  double r;\n  Circle(double r, String color) {\n    super(color);\n    this.r = r;\n  }\n'
                             '  String describe() {\n    return super.describe() + " with radius " + r;\n  }\n}',
                     main='System.out.println(new Circle(2, "red").describe());', expect="a red shape with radius 2.0\n"),
                dict(classes='class Shape {\n  Shape(String color) { }\n}\n'
                             'class Circle extends Shape {\n  Circle() {\n    Shape("red");\n  }\n}', main="", expect="COMPILE_ERROR"),
                dict(classes='class Shape {\n  Shape(String color) { }\n}\n'
                             'class Circle extends Shape {\n  Circle() {\n    int x = 1;\n    super("red");\n  }\n}', main="", expect="COMPILE_ERROR")],
         qc=QC(("Circle's constructor gets a String color. Write its first line, to pass color to Shape(String color).",
                "Constructor Circle dapet String color. Tulis baris pertamanya, buat ngoper color ke Shape(String color)."),
               ["super(color);", "super(color)"],
               ("Not Shape(color), you can't call a parent constructor by its name. Which keyword calls it?",
                "Bukan Shape(color), constructor induk gak bisa dipanggil pake namanya. Keyword apa yang manggil dia?"),
               ("super(color);  and it has to be the very first statement.", "super(color);  dan harus jadi statement paling pertama."))),

    dict(tag="HOW", title=("11.3 Constructor chaining", "11.3 Constructor chaining"), practice="I-7, I-35",
         body=("Every constructor first runs a parent constructor. If you don't write this(…) or super(…) as the first line, "
               "Java secretly puts super(); there.\n"
               "So new Faculty() runs the constructors from the TOP of the family down: Object, Person, Employee, Faculty.",
               "Tiap constructor jalanin constructor induknya duluan. Kalau lu gak nulis this(…) atau super(…) di baris pertama, "
               "Java diem-diem naruh super(); di situ.\n"
               "Jadi new Faculty() jalanin constructor dari PALING ATAS silsilahnya ke bawah: Object, Person, Employee, Faculty."),
         trace=dict(
             code=CHAIN + "\n\nnew Faculty();        // in main",
             steps=[(15, [], "", "new Faculty() calls Faculty().", "new Faculty() manggil Faculty()."),
                    (12, [], "", "Faculty() has no this/super, so its hidden first line is super(); → Employee() runs first.",
                     "Faculty() gak punya this/super, jadi baris pertama tersembunyinya super(); → Employee() jalan duluan."),
                    (6, [], "", "Employee() starts with this(…), so it jumps to Employee(String). (No hidden super() here: this(…) took the first line.)",
                     "Employee() diawali this(…), jadi loncat ke Employee(String). (Gak ada super() tersembunyi di sini: baris pertamanya udah dipake this(…).)"),
                    (9, [], "", "Employee(String) has a hidden super(); → Person() first.",
                     "Employee(String) punya super(); tersembunyi → Person() duluan."),
                    (2, [], "(1) Person\n", "Person() (after Object()) is the first one to actually print.",
                     "Person() (abis Object()) yang pertama beneran nge-print."),
                    (9, [], "(1) Person\n(2) Employee(String)\n", "Back down one level: Employee(String) prints s.",
                     "Turun satu level: Employee(String) nge-print s."),
                    (7, [], "(1) Person\n(2) Employee(String)\n(3) Employee()\n", "Back in Employee(), after its this(…) line.",
                     "Balik ke Employee(), abis baris this(…)-nya."),
                    (12, [], "(1) Person\n(2) Employee(String)\n(3) Employee()\n(4) Faculty\n", "Finally Faculty's own body.",
                     "Terakhir badan Faculty sendiri.")],
             test=dict(classes=CHAIN, main="new Faculty();")),
         qc=QC(("What does new C() print?", "new C() nge-print apa?"),
               ["ABC"],
               ("Each constructor runs its parent's constructor BEFORE its own body. Who is at the top?",
                "Tiap constructor jalanin constructor induknya SEBELUM badannya sendiri. Siapa yang paling atas?"),
               ("ABC. C() → hidden super() → B() → hidden super() → A() prints A, then B prints B, then C prints C.",
                "ABC. C() → super() tersembunyi → B() → super() tersembunyi → A() nge-print A, terus B nge-print B, terus C nge-print C."),
               code='class A { A() { System.out.print("A"); } }\nclass B extends A { B() { System.out.print("B"); } }\n'
                    'class C extends B { C() { System.out.print("C"); } }\n\nnew C();',
               test=dict(classes='class A { A() { System.out.print("A"); } }\nclass B extends A { B() { System.out.print("B"); } }\n'
                                 'class C extends B { C() { System.out.print("C"); } }', main="new C();\nSystem.out.println();"))),

    dict(tag="REMEMBER", title=("11.3 The hidden super() trap", "11.3 Jebakan super() tersembunyi"),
         body=("The hidden super(); needs a NO-ARG constructor in the parent.\n"
               "If the parent only has Fruit(String name), then class Apple extends Fruit { } does NOT compile: "
               "Apple's free default constructor calls super(), and there is no Fruit().\n"
               "Fix: add Fruit() to the parent, or write Apple() { super(\"apple\"); }.",
               "super(); tersembunyi itu butuh constructor NO-ARG di induknya.\n"
               "Kalau induknya cuma punya Fruit(String name), class Apple extends Fruit { } GAK bisa dikompilasi: "
               "constructor default gratisan si Apple manggil super(), padahal Fruit() gak ada.\n"
               "Benerinnya: tambahin Fruit() di induknya, atau tulis Apple() { super(\"apple\"); }."),
         wr=dict(wrong="class Fruit {\n  Fruit(String name) { }\n}\nclass Apple extends Fruit { }   // ❌",
                 right='class Fruit {\n  Fruit(String name) { }\n}\nclass Apple extends Fruit {\n  Apple() { super("apple"); }   // ✅\n}',
                 reason=("Apple gets a free Apple() { super(); }, but Fruit has no no-arg constructor for that super() to call.",
                         "Apple dapet Apple() { super(); } gratisan, tapi Fruit gak punya constructor no-arg buat dipanggil super() itu.")),
         tests=[dict(classes="class Fruit {\n  Fruit(String name) { }\n}\nclass Apple extends Fruit { }", main="", expect="COMPILE_ERROR"),
                dict(classes='class Fruit {\n  Fruit(String name) { }\n}\nclass Apple extends Fruit {\n  Apple() { super("apple"); }\n}',
                     main="new Apple();", expect=""),
                dict(classes='class A {\n  A(int x) { }\n}\nclass B extends A {\n  B() { System.out.println("B"); }\n}', main="", expect="COMPILE_ERROR")],
         explain=("⚠️ Good habit: always give a superclass a no-arg constructor.",
                  "⚠️ Kebiasaan bagus: selalu kasih superclass constructor no-arg."),
         qc=QC(("Does this compile? (yes / no)", "Ini bisa dikompilasi gak? (ya / nggak)"),
               NO,
               ("B writes a constructor but no super(…). What does Java put on its first line, and does A have that?",
                "B nulis constructor tapi gak ada super(…). Java naruh apa di baris pertamanya, terus A punya itu gak?"),
               ("No. B() gets a hidden super();, but A only has A(int x). Write super(0); or give A a no-arg constructor.",
                "Nggak. B() dapet super(); tersembunyi, tapi A cuma punya A(int x). Tulis super(0); atau kasih A constructor no-arg."),
               code="class A {\n  A(int x) { }\n}\nclass B extends A {\n  B() { System.out.println(\"B\"); }\n}")),

    # 11.4
    dict(tag="HOW", title=("11.4 Overriding methods", "11.4 Override method"), practice="I-35",
         body=("Overriding = the subclass writes its own version of an inherited method, with the SAME signature "
               "(name + parameter types) and the same return type.\n"
               "• put @Override on it: if you didn't really override (typo, wrong parameter), the compiler tells you\n"
               "• you may widen access (protected → public), never narrow it (public → private)\n"
               "• a private method can't be overridden: same name in the subclass = a brand-new method\n"
               "• static methods are hidden, not overridden",
               "Override = subclass nulis versi sendiri dari method warisan, dengan signature YANG SAMA "
               "(nama + tipe parameter) dan return type yang sama.\n"
               "• kasih @Override: kalau ternyata lu gak beneran override (typo, parameternya salah), compiler ngasih tau\n"
               "• akses boleh dilebarin (protected → public), gak boleh disempitin (public → private)\n"
               "• method private gak bisa di-override: nama sama di subclass = method baru\n"
               "• method static itu di-hide, bukan di-override"),
         code="""class Circle extends GeometricObject {
  private double radius = 2;
  @Override
  public String toString() {
    return super.toString() + " radius " + radius;
  }
}

class A { public void f() { } }
class B extends A { void f() { } }        // ❌ weaker access than public
class C extends A { @Override public void F() { } }   // ❌ typo: nothing to override""",
         tests=[dict(classes="class A { public void f() { } }\nclass B extends A { void f() { } }", main="", expect="COMPILE_ERROR"),
                dict(classes="class A { public void f() { } }\nclass C extends A { @Override public void F() { } }", main="", expect="COMPILE_ERROR"),
                dict(classes="class A { protected void f() { System.out.println(\"A\"); } }\n"
                             "class B extends A { @Override public void f() { System.out.println(\"B\"); } }",
                     main="A a = new B();\na.f();", expect="B\n")],
         qc=QC(("The superclass has  public void f().  Can the subclass override it as  protected void f()? (yes / no)",
                "Superclass punya  public void f().  Subclass boleh override jadi  protected void f() gak? (ya / nggak)"),
               NO,
               ("public → protected: is that making the access wider or narrower?", "public → protected: itu ngelebarin atau nyempitin akses?"),
               ("No. That weakens the access, which is a compile error. Wider is fine (protected → public), narrower never.",
                "Nggak. Itu nyempitin akses, jadi compile error. Dilebarin boleh (protected → public), disempitin nggak pernah."))),

    dict(tag="REMEMBER", title=("11.5 Overriding vs overloading", "11.5 Override vs overload"),
         body=("• Overriding: same name, SAME parameters, in a subclass. Chosen while running, by the real object.\n"
               "• Overloading: same name, DIFFERENT parameters. Chosen while compiling, by the declared types.\n"
               "Classic trap: A has f(A a), B extends A has f(B b). Different parameter type → that's an overload, not an override.",
               "• Override: nama sama, parameter SAMA, di subclass. Dipilih pas jalan, berdasarkan object aslinya.\n"
               "• Overload: nama sama, parameter BEDA. Dipilih pas compile, berdasarkan tipe yang dideklarasiin.\n"
               "Jebakan klasik: A punya f(A a), B extends A punya f(B b). Tipe parameternya beda → itu overload, bukan override."),
         code="""                overriding                  overloading
signature       same                        same name, other parameters
where           subclass redefines          same class (or inherited + new)
picked          at run time (real object)   at compile time (declared types)""",
         tests=[dict(classes='class A { void f(A a) { System.out.println("A.f"); } }\nclass B extends A { void f(B b) { System.out.println("B.f"); } }',
                     main="A x = new B();\nx.f(new B());\nB y = new B();\ny.f(new B());", expect="A.f\nB.f\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["A.f"],
               ("x is declared as A. Which f methods does A know about? Is B's f(B) an override of f(A)?",
                "x dideklarasiin sebagai A. A tau method f yang mana aja? f(B) punya B itu override dari f(A) gak?"),
               ("A.f. B.f(B b) has a different parameter, so it doesn't override f(A a). The compiler only sees A's f(A a) for x.",
                "A.f. B.f(B b) parameternya beda, jadi gak nge-override f(A a). Compiler cuma ngeliat f(A a) punya A buat x."),
               code='class A { void f(A a) { System.out.println("A.f"); } }\nclass B extends A { void f(B b) { System.out.println("B.f"); } }\n\n'
                    "A x = new B();\nx.f(new B());",
               test=dict(classes='class A { void f(A a) { System.out.println("A.f"); } }\nclass B extends A { void f(B b) { System.out.println("B.f"); } }',
                         main="A x = new B();\nx.f(new B());"))),

    # 11.6
    dict(tag="HOW", title=("11.6 Object and toString()", "11.6 Object sama toString()"),
         body=("Every class extends Object, so every object has toString(), equals(Object) and hashCode().\n"
               "The default toString() gives ClassName@hexcode, like Loan@15037e5. Override it to get something readable.\n"
               "println(obj) and \"text\" + obj call toString() for you. A null reference prints as null, "
               "but calling q.toString() on null crashes.",
               "Semua class nge-extend Object, jadi semua object punya toString(), equals(Object) sama hashCode().\n"
               "toString() bawaan ngasih NamaClass@kodehex, kayak Loan@15037e5. Override biar kebaca.\n"
               "println(obj) sama \"teks\" + obj manggil toString() otomatis. Referensi null kecetak jadi null, "
               "tapi manggil q.toString() di null bakal crash."),
         code="""class Point {
  int x, y;
  Point(int x, int y) { this.x = x; this.y = y; }
  @Override public String toString() { return "Point(" + x + "," + y + ")"; }
}

Point p = new Point(1, 2);
System.out.println(p);            // Point(1,2)
System.out.println("p = " + p);   // p = Point(1,2)
Point q = null;
q.toString();                     // 💥 NullPointerException""",
         tests=[dict(classes='class Point {\n  int x, y;\n  Point(int x, int y) { this.x = x; this.y = y; }\n'
                             '  @Override public String toString() { return "Point(" + x + "," + y + ")"; }\n}',
                     main='Point p = new Point(1, 2);\nSystem.out.println(p);\nSystem.out.println("p = " + p);', expect="Point(1,2)\np = Point(1,2)\n"),
                dict(classes='class Point { }', main="Point q = null;\nq.toString();", expect="EXC:NullPointerException")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["q = null"],
               ("+ with a String turns q into text. What text does a null reference become? Is any method called ON q?",
                "+ sama String ngubah q jadi teks. Referensi null jadi teks apa? Ada method yang dipanggil DI q gak?"),
               ("q = null. String + null gives the text \"null\", no crash. Only q.toString() would throw NullPointerException.",
                "q = null. String + null jadi teks \"null\", gak crash. Cuma q.toString() yang bakal ngelempar NullPointerException."),
               code='Point q = null;\nSystem.out.println("q = " + q);',
               test=dict(classes="class Point { }", main='Point q = null;\nSystem.out.println("q = " + q);'))),

    # 11.7
    dict(tag="WHAT", title=("11.7 Polymorphism", "11.7 Polymorphism"),
         body=("A variable of a supertype can hold an object of any of its subtypes.\n"
               "A Student is a Person, so a Student can go wherever a Person is expected: Person p = new Student();\n"
               "The other way doesn't work: not every Person is a Student, so Student s = new Person(); is a compile error.\n"
               "A method with an Object parameter accepts ANY object (generic programming).",
               "Variabel bertipe induk bisa nyimpen object dari subtipe mana pun.\n"
               "Student itu Person, jadi Student boleh masuk ke mana pun yang minta Person: Person p = new Student();\n"
               "Kebalikannya gak bisa: gak semua Person itu Student, jadi Student s = new Person(); compile error.\n"
               "Method yang parameternya Object nerima object APA PUN (generic programming)."),
         code="""Person p = new Student();     // ✅ a Student IS a Person
Object o = new Student();     // ✅ everything is an Object
Student s = new Person();     // ❌ compile error: a Person isn't always a Student

static void m(Object x) { … } // accepts a Student, a Person, a String, …""",
         tests=[dict(classes=PEOPLE, main="Person p = new Student();\nObject o = new Student();\nSystem.out.println(p + \" \" + o);",
                     expect="Student Student\n"),
                dict(classes=PEOPLE, main="Student s = new Person();", expect="COMPILE_ERROR")],
         qc=QC(("Student extends Person.  Does  Student s = new Person();  compile? (yes / no)",
                "Student extends Person.  Student s = new Person();  bisa dikompilasi gak? (ya / nggak)"),
               NO,
               ("Is every Person a Student? A Student variable must hold something that IS a Student.",
                "Semua Person itu Student gak? Variabel Student harus nyimpen sesuatu yang BENERAN Student."),
               ("No. A subtype variable can't hold a supertype object. The other way (Person p = new Student()) is fine.",
                "Nggak. Variabel subtipe gak bisa nyimpen object induknya. Kebalikannya (Person p = new Student()) boleh."))),

    # 11.8
    dict(tag="HOW", title=("11.8 Dynamic binding", "11.8 Dynamic binding"), practice="I-11",
         body=("Which version of an overridden method runs? The one of the REAL object, decided while running.\n"
               "The JVM starts at the object's own class and walks up the family (GraduateStudent → Student → Person → Object). "
               "The first class that has the method wins.\n"
               "The declared type of the variable doesn't matter here, only the object.",
               "Versi method override yang mana yang jalan? Punya object ASLINYA, ditentuin pas jalan.\n"
               "JVM mulai dari class object-nya sendiri terus naik ke atas silsilahnya (GraduateStudent → Student → Person → Object). "
               "Class pertama yang punya method itu yang menang.\n"
               "Tipe yang dideklarasiin di variabel gak ngaruh di sini, yang ngaruh cuma object-nya."),
         code=PEOPLE,
         trace=dict(
             code="static void m(Object x) { System.out.println(x.toString()); }\n\nm(new GraduateStudent());\nm(new Student());\nm(new Person());",
             steps=[(3, [["x", "→ GraduateStudent"]], "Student\n",
                     "x is declared Object, but the object is a GraduateStudent. No toString there → go up to Student → found it.",
                     "x dideklarasiin Object, tapi object-nya GraduateStudent. Di situ gak ada toString → naik ke Student → ketemu."),
                    (4, [["x", "→ Student"]], "Student\nStudent\n", "A Student: its own toString runs.",
                     "Student: toString punya dia sendiri yang jalan."),
                    (5, [["x", "→ Person"]], "Student\nStudent\nPerson\n", "A Person: Person's toString. Same line of code, 3 different objects.",
                     "Person: toString punya Person. Baris kodenya sama, object-nya 3 macem.")],
             test=dict(classes=PEOPLE, extra="static void m(Object x) { System.out.println(x.toString()); }",
                       main="m(new GraduateStudent());\nm(new Student());\nm(new Person());")),
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["hi B"],
               ("hi() lives in A, but which object is running it? When hi() calls name(), dynamic binding looks at that object.",
                "hi() ada di A, tapi object mana yang lagi jalanin dia? Pas hi() manggil name(), dynamic binding ngeliat object itu."),
               ("hi B. The object is a B. hi() is inherited from A, but its call to name() still goes to B's override.",
                "hi B. Object-nya B. hi() diwarisin dari A, tapi panggilan name() di dalemnya tetep ke override punya B."),
               code='class A {\n  String name() { return "A"; }\n  String hi() { return "hi " + name(); }\n}\n'
                    'class B extends A {\n  String name() { return "B"; }\n}\n\nSystem.out.println(new B().hi());',
               test=dict(classes='class A {\n  String name() { return "A"; }\n  String hi() { return "hi " + name(); }\n}\n'
                                 'class B extends A {\n  String name() { return "B"; }\n}', main="System.out.println(new B().hi());"))),

    dict(tag="REMEMBER", title=("11.8 Compile time vs run time", "11.8 Waktu compile vs waktu jalan"),
         body=("Two steps, two different types:\n"
               "• compile time: the compiler checks the DECLARED type. The method must exist there.\n"
               "• run time: the JVM runs the version of the REAL object.\n"
               "Only instance methods are dynamic. Fields and static methods follow the declared type.",
               "Dua langkah, dua tipe yang beda:\n"
               "• waktu compile: compiler ngecek tipe yang DIDEKLARASIIN. Method-nya harus ada di situ.\n"
               "• waktu jalan: JVM jalanin versi punya object ASLINYA.\n"
               "Cuma method instance yang dinamis. Field sama method static ngikutin tipe deklarasinya."),
         code="""Object o = new Student();
o.toString();      // ✅ Object has toString → Student's version runs
o.getName();       // ❌ compile error: Object has no getName()

class A { int x = 1; }
class B extends A { int x = 2; }
A a = new B();
System.out.println(a.x);   // 1  (fields aren't polymorphic)""",
         tests=[dict(classes='class Student {\n  String getName() { return "Ana"; }\n}', main="Object o = new Student();\no.getName();",
                     expect="COMPILE_ERROR"),
                dict(classes="class A { int x = 1; }\nclass B extends A { int x = 2; }", main="A a = new B();\nSystem.out.println(a.x);",
                     expect="1\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["1 2"],
               ("Fields aren't dynamic. a.x uses a's declared type. ((B) a).x uses the type B. Which x does each one read?",
                "Field gak dinamis. a.x pake tipe deklarasi a. ((B) a).x pake tipe B. Masing-masing baca x yang mana?"),
               ("1 2. The object has BOTH fields. a is declared A, so a.x is A's x (1). After the cast, the type is B, so it's B's x (2).",
                "1 2. Object-nya punya DUA field itu. a dideklarasiin A, jadi a.x itu x punya A (1). Abis di-cast, tipenya B, jadi x punya B (2)."),
               code='class A { int x = 1; }\nclass B extends A { int x = 2; }\n\nA a = new B();\nSystem.out.println(a.x + " " + ((B) a).x);',
               test=dict(classes="class A { int x = 1; }\nclass B extends A { int x = 2; }",
                         main='A a = new B();\nSystem.out.println(a.x + " " + ((B) a).x);'))),

    # 11.9
    dict(tag="HOW", title=("11.9 Casting objects and instanceof", "11.9 Casting object sama instanceof"), practice="I-10",
         body=("• upcasting (child → parent): automatic and always safe. Object o = new Student();\n"
               "• downcasting (parent → child): needs a cast, and can fail. Student s = (Student) o;\n"
               "If the real object isn't that type → ClassCastException while running.\n"
               "Casting between unrelated classes, like (Integer) \"7\", doesn't even compile.\n"
               "x instanceof T is true if x is a T or a subclass of T. null instanceof anything is false.",
               "• upcasting (anak → induk): otomatis dan selalu aman. Object o = new Student();\n"
               "• downcasting (induk → anak): butuh cast, dan bisa gagal. Student s = (Student) o;\n"
               "Kalau object aslinya bukan tipe itu → ClassCastException pas jalan.\n"
               "Cast antara class yang gak nyambung, kayak (Integer) \"7\", malah gak bisa dikompilasi.\n"
               "x instanceof T true kalau x itu T atau subclass-nya T. null instanceof apa pun itu false."),
         code="""Object o = "hi";
if (o instanceof String) {           // check first
  String s = (String) o;             // then downcast safely
  System.out.println(s.length());    // 2
}
Integer i = (Integer) o;             // compiles, 💥 ClassCastException when it runs
Integer j = (Integer) "7";           // ❌ compile error: String and Integer aren't related""",
         tests=[dict(main='Object o = "hi";\nif (o instanceof String) {\n  String s = (String) o;\n  System.out.println(s.length());\n}\n'
                          "String n = null;\nSystem.out.println(n instanceof String);", expect="2\nfalse\n"),
                dict(main='Object o = "hi";\nInteger i = (Integer) o;', expect="EXC:ClassCastException"),
                dict(main='Integer j = (Integer) "7";', expect="COMPILE_ERROR")],
         explain=("⚠️ ((Circle) obj).getDiameter() needs the extra parentheses: the dot binds tighter than the cast.",
                  "⚠️ ((Circle) obj).getDiameter() butuh kurung tambahan: titik lebih kuat dari cast."),
         qc=QC(("Object o = \"hi\";  Integer i = (Integer) o;   It compiles. Which exception happens when it runs?",
                "Object o = \"hi\";  Integer i = (Integer) o;   Bisa dikompilasi. Pas jalan, exception apa yang muncul?"),
               ["ClassCastException", "java.lang.ClassCastException"],
               ("The compiler allows it (an Object COULD be an Integer). But the real object is a String. What failed?",
                "Compiler ngebolehin (Object BISA aja Integer). Tapi object aslinya String. Apa yang gagal?"),
               ("ClassCastException: the cast failed because the object is really a String. Check with instanceof first.",
                "ClassCastException: cast-nya gagal karena object-nya sebenernya String. Cek pake instanceof dulu."))),

    # 11.10
    dict(tag="HOW", title=("11.10 The equals method", "11.10 Method equals"),
         body=("Object's equals is just return this == obj; (same object?).\n"
               "Override it to compare the contents. The parameter MUST be Object: public boolean equals(Object o).\n"
               "If you write equals(Circle c), that's only an overload. Your own calls may work, "
               "but ArrayList.contains, indexOf and remove call equals(Object) and miss it.",
               "equals punya Object itu cuma return this == obj; (object-nya sama?).\n"
               "Override biar yang dibandingin isinya. Parameternya HARUS Object: public boolean equals(Object o).\n"
               "Kalau lu nulis equals(Circle c), itu cuma overload. Panggilan lu sendiri mungkin jalan, "
               "tapi ArrayList.contains, indexOf sama remove manggil equals(Object) dan gak nemu punya lu."),
         code="""class Circle {
  double radius;
  @Override
  public boolean equals(Object o) {          // parameter MUST be Object
    if (o instanceof Circle)
      return radius == ((Circle) o).radius;
    return false;
  }
}""",
         tests=[dict(imports=UTIL, classes="class Circle {\n  double radius;\n  Circle(double r) { radius = r; }\n  @Override\n"
                     "  public boolean equals(Object o) {\n    if (o instanceof Circle)\n      return radius == ((Circle) o).radius;\n    return false;\n  }\n}",
                     main="ArrayList<Circle> list = new ArrayList<>();\nlist.add(new Circle(1));\nSystem.out.println(list.contains(new Circle(1)));",
                     expect="true\n")],
         qc=QC(("What does this print? (2 lines)", "Ini nge-print apa? (2 baris)"),
               ["true\nfalse"],
               ("Line 1 calls equals with a Circle, so it finds equals(Circle). contains calls equals(Object): does this class override THAT one?",
                "Baris 1 manggil equals pake Circle, jadi ketemu equals(Circle). contains manggil equals(Object): class ini nge-override YANG ITU gak?"),
               ("true, then false. equals(Circle) is an overload. contains uses equals(Object), which is still Object's ==, and the two circles are different objects.",
                "true, terus false. equals(Circle) itu overload. contains pake equals(Object), yang masih == punya Object, dan dua lingkaran itu object yang beda."),
               code="class Circle {\n  double r;\n  Circle(double r) { this.r = r; }\n  public boolean equals(Circle c) { return r == c.r; }\n}\n\n"
                    "ArrayList<Circle> list = new ArrayList<>();\nlist.add(new Circle(1));\n"
                    "System.out.println(new Circle(1).equals(new Circle(1)));\nSystem.out.println(list.contains(new Circle(1)));",
               test=dict(imports=UTIL, classes="class Circle {\n  double r;\n  Circle(double r) { this.r = r; }\n  public boolean equals(Circle c) { return r == c.r; }\n}",
                         main="ArrayList<Circle> list = new ArrayList<>();\nlist.add(new Circle(1));\n"
                              "System.out.println(new Circle(1).equals(new Circle(1)));\nSystem.out.println(list.contains(new Circle(1)));"))),

    # 11.11
    dict(tag="HOW", title=("11.11 ArrayList", "11.11 ArrayList"),
         body=("An array has a fixed size. java.util.ArrayList<E> grows and shrinks.\n"
               "E must be a class: ArrayList<int> is an error, write ArrayList<Integer> (autoboxing does the rest).\n"
               "array → ArrayList:  a[i] → get(i),  a[i] = v → set(i, v),  a.length → size().  "
               "Plus add(x), add(i, x), remove(i), remove(obj), contains, indexOf, clear.",
               "Array ukurannya tetep. java.util.ArrayList<E> bisa nambah dan berkurang.\n"
               "E harus class: ArrayList<int> itu error, tulis ArrayList<Integer> (sisanya diurus autoboxing).\n"
               "array → ArrayList:  a[i] → get(i),  a[i] = v → set(i, v),  a.length → size().  "
               "Plus add(x), add(i, x), remove(i), remove(obj), contains, indexOf, clear."),
         trace=dict(
             code='ArrayList<String> cities = new ArrayList<>();\ncities.add("London");\ncities.add("Paris");\ncities.add(1, "Rome");\n'
                  'cities.set(0, "Oslo");\ncities.remove("Rome");\nSystem.out.println(cities + " " + cities.size());',
             steps=[(1, [["cities", "[]"]], "", "An empty list. <> (diamond) copies the type from the left.",
                     "List kosong. <> (diamond) nyalin tipe dari kiri."),
                    (2, [["cities", "[London]"]], "", "add puts it at the end.", "add naruh di akhir."),
                    (3, [["cities", "[London, Paris]"]], "", "Again at the end.", "Di akhir lagi."),
                    (4, [["cities", "[London, Rome, Paris]"]], "", "add(1, …) inserts at index 1 and pushes Paris right.",
                     "add(1, …) nyelipin di index 1, Paris kegeser ke kanan."),
                    (5, [["cities", "[Oslo, Rome, Paris]"]], "", "set REPLACES index 0. The size doesn't change.",
                     "set NGGANTI index 0. Ukurannya gak berubah."),
                    (6, [["cities", "[Oslo, Paris]"]], "", "remove(\"Rome\") finds it with equals and takes it out.",
                     "remove(\"Rome\") nyari pake equals terus ngeluarin dia."),
                    (7, [["cities", "[Oslo, Paris]"]], "[Oslo, Paris] 2\n", "An ArrayList prints like [a, b].",
                     "ArrayList kecetak kayak [a, b].")],
             test=dict(imports=UTIL, main='ArrayList<String> cities = new ArrayList<>();\ncities.add("London");\ncities.add("Paris");\n'
                       'cities.add(1, "Rome");\ncities.set(0, "Oslo");\ncities.remove("Rome");\nSystem.out.println(cities + " " + cities.size());')),
         tests=[dict(imports=UTIL, main="ArrayList<int> a;", expect="COMPILE_ERROR"),
                dict(imports=UTIL, main="ArrayList<String> a = new ArrayList<>();\na.get(0);", expect="EXC:IndexOutOfBoundsException")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["[a, c] 1", "[a,c] 1"],
               ("Write the list after each line. remove(1) removes the item AT index 1. indexOf gives the position.",
                "Tulis isi list-nya tiap baris. remove(1) ngapus yang ADA DI index 1. indexOf ngasih posisinya."),
               ("[a, c] 1. After the adds: [a, b, c]. remove(1) takes out \"b\". \"c\" is now at index 1.",
                "[a, c] 1. Abis add: [a, b, c]. remove(1) ngeluarin \"b\". \"c\" sekarang di index 1."),
               code='ArrayList<String> list = new ArrayList<>();\nlist.add("a");\nlist.add("b");\nlist.add("c");\nlist.remove(1);\n'
                    'System.out.println(list + " " + list.indexOf("c"));',
               test=dict(imports=UTIL, main='ArrayList<String> list = new ArrayList<>();\nlist.add("a");\nlist.add("b");\nlist.add("c");\n'
                         'list.remove(1);\nSystem.out.println(list + " " + list.indexOf("c"));'))),

    dict(tag="REMEMBER", title=("11.11 remove(int) vs remove(Object)", "11.11 remove(int) vs remove(Object)"),
         body=("With ArrayList<Integer>, remove has two meanings:\n"
               "• list.remove(1): removes the item at INDEX 1\n"
               "• list.remove(Integer.valueOf(1)): removes the item whose VALUE is 1\n"
               "Also: removing inside a forward for loop skips the next item. Loop backwards instead.\n"
               "Handy helpers: Arrays.asList, Collections.max / min / sort / shuffle.",
               "Di ArrayList<Integer>, remove punya dua arti:\n"
               "• list.remove(1): ngapus item di INDEX 1\n"
               "• list.remove(Integer.valueOf(1)): ngapus item yang NILAINYA 1\n"
               "Terus: ngapus di dalem for maju bakal ngelewatin item berikutnya. Loop-nya mundur aja.\n"
               "Helper berguna: Arrays.asList, Collections.max / min / sort / shuffle."),
         code="""ArrayList<Integer> a = new ArrayList<>(Arrays.asList(1, 2, 3));
a.remove(Integer.valueOf(1));      // by value → [2, 3]

ArrayList<String> c = new ArrayList<>(Arrays.asList("red", "green", "blue"));
System.out.println(Collections.max(c));   // red
Collections.sort(c);
System.out.println(c);                    // [blue, green, red]""",
         tests=[dict(imports=UTIL, main="ArrayList<Integer> a = new ArrayList<>(Arrays.asList(1, 2, 3));\na.remove(Integer.valueOf(1));\n"
                     'System.out.println(a);\nArrayList<String> c = new ArrayList<>(Arrays.asList("red", "green", "blue"));\n'
                     "System.out.println(Collections.max(c));\nCollections.sort(c);\nSystem.out.println(c);",
                     expect="[2, 3]\nred\n[blue, green, red]\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["[1, 3]", "[1,3]"],
               ("The argument 1 is an int. Does remove(int) mean index or value?",
                "Argumennya 1 itu int. remove(int) artinya index atau nilai?"),
               ("[1, 3]. An int argument picks remove(int index), so the item at index 1 (the 2) goes. For the value, use remove(Integer.valueOf(1)).",
                "[1, 3]. Argumen int milih remove(int index), jadi item di index 1 (angka 2) yang ilang. Buat nilainya, pake remove(Integer.valueOf(1))."),
               code="ArrayList<Integer> list = new ArrayList<>(Arrays.asList(1, 2, 3));\nlist.remove(1);\nSystem.out.println(list);",
               test=dict(imports=UTIL, main="ArrayList<Integer> list = new ArrayList<>(Arrays.asList(1, 2, 3));\nlist.remove(1);\nSystem.out.println(list);"))),

    # 11.12
    dict(tag="WHAT", title=("11.12 MyStack: has-a, not is-a", "11.12 MyStack: has-a, bukan is-a"),
         body=("A stack built on an ArrayList. The top of the stack = the LAST item of the list.\n"
               "MyStack HAS a list (a private field). It does not extend ArrayList: a stack is not a kind of list, "
               "and extending would let users call add(0, x) and break the LIFO rule.",
               "Stack yang dibangun di atas ArrayList. Puncak stack = item TERAKHIR di list.\n"
               "MyStack PUNYA list (field private). Dia gak nge-extend ArrayList: stack itu bukan sejenis list, "
               "dan kalau extend, user bisa manggil add(0, x) terus aturan LIFO-nya rusak."),
         code=MYSTACK,
         tests=[dict(imports=UTIL, classes=MYSTACK, main='MyStack s = new MyStack();\ns.push("x");\ns.push("y");\n'
                     'System.out.println(s.pop() + " " + s.isEmpty());', expect="y false\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["b 2"],
               ("After 3 pushes the list is [a, b, c] and the top is the end. pop takes one off. What's on top now, and how many are left?",
                "Abis 3 push, list-nya [a, b, c] dan puncaknya di ujung. pop ngambil satu. Sekarang yang paling atas apa, sisa berapa?"),
               ("b 2. pop() removes \"c\" (the last item). peek() shows \"b\" without removing it, so 2 are left.",
                "b 2. pop() ngeluarin \"c\" (item terakhir). peek() nunjukin \"b\" tanpa ngambil, jadi sisa 2."),
               code='MyStack s = new MyStack();\ns.push("a");\ns.push("b");\ns.push("c");\ns.pop();\n'
                    'System.out.println(s.peek() + " " + s.getSize());',
               test=dict(imports=UTIL, classes=MYSTACK, main='MyStack s = new MyStack();\ns.push("a");\ns.push("b");\ns.push("c");\ns.pop();\n'
                         'System.out.println(s.peek() + " " + s.getSize());'))),

    # 11.13
    dict(tag="REMEMBER", title=("11.13 protected", "11.13 protected"), practice="I-37, I-38, II-8, II-9",
         body=("protected = like default (same package) PLUS subclasses in other packages.\n"
               "From tightest to widest: private < default < protected < public.\n"
               "When overriding you may only go wider, never tighter.",
               "protected = kayak default (package yang sama) DITAMBAH subclass di package lain.\n"
               "Dari paling sempit ke paling luas: private < default < protected < public.\n"
               "Pas override, akses cuma boleh dilebarin, gak boleh disempitin."),
         code="""               same     same      subclass in      everyone
               class    package   other package    else
private        ✅       ❌        ❌               ❌
(default)      ✅       ✅        ❌               ❌
protected      ✅       ✅        ✅               ❌
public         ✅       ✅        ✅               ✅""",
         qc=QC(("Which modifier lets subclasses in OTHER packages use a member, but not other classes there?",
                "Modifier apa yang ngebolehin subclass di package LAIN make member-nya, tapi class lain di sana nggak?"),
               ["protected"],
               ("Look at the \"subclass in other package\" column. Which row says ✅ there but ❌ for everyone else?",
                "Liat kolom \"subclass di package lain\". Baris mana yang ✅ di situ tapi ❌ buat yang lain?"),
               ("protected. default stops at the package, public lets everyone in.",
                "protected. default berhenti di package, public ngebolehin semua orang."))),

    # 11.14
    dict(tag="REMEMBER", title=("11.14 final", "11.14 final"),
         body=("• final class: can't be extended (String, Math)\n"
               "• final method: can't be overridden (overloading is still fine)\n"
               "• final variable: a constant, assigned once (also for locals and parameters). "
               "By convention: static final double PI = 3.14159;\n"
               "A final REFERENCE can't point somewhere else, but the object it points to can still change.",
               "• final class: gak bisa di-extend (String, Math)\n"
               "• final method: gak bisa di-override (overload masih boleh)\n"
               "• final variable: konstanta, diisi sekali doang (berlaku juga buat variabel lokal sama parameter). "
               "Kebiasaannya: static final double PI = 3.14159;\n"
               "REFERENSI final gak bisa dipindah ke object lain, tapi object yang ditunjuk masih bisa berubah."),
         code="""final class A { }
class B extends A { }               // ❌ A is final

class C { final void f() { } }
class D extends C { void f() { } }  // ❌ f is final

final int x = 1;
x = 2;                              // ❌ x is final""",
         tests=[dict(classes="final class A { }\nclass B extends A { }", main="", expect="COMPILE_ERROR"),
                dict(classes="class C { final void f() { } }\nclass D extends C { void f() { } }", main="", expect="COMPILE_ERROR"),
                dict(main="final int x = 1;\nx = 2;", expect="COMPILE_ERROR")],
         qc=QC(("It compiles. What does it print?", "Ini bisa dikompilasi. Nge-print apa?"),
               ["1"],
               ("final stops list from pointing to a different list. Does add() move list, or change the list it points to?",
                "final nahan list biar gak nunjuk ke list lain. add() mindahin list, atau ngubah list yang ditunjuk?"),
               ("1. add() changes the object, not the reference, so final doesn't block it. list = new ArrayList<>() would be the error.",
                "1. add() ngubah object-nya, bukan referensinya, jadi final gak ngehalangin. list = new ArrayList<>() baru error."),
               code='final ArrayList<String> list = new ArrayList<>();\nlist.add("x");\nSystem.out.println(list.size());',
               test=dict(imports=UTIL, main='final ArrayList<String> list = new ArrayList<>();\nlist.add("x");\nSystem.out.println(list.size());'))),
]
