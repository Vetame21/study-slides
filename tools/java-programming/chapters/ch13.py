"""Chapter 13 – Abstract Classes and Interfaces. Source: the Java app's sections 13.2–13.10 (Liang), in the chat's teaching style.
Same format as ch09.py: tests are run in the JDK, quick checks are fill-ins (question, hint that asks back, answer)."""

CHAPTER = ("Chapter 13 · Abstract Classes and Interfaces", "Bab 13 · Abstract Class dan Interface")

NO = (["no"], ["nggak", "gak", "ga", "enggak", "tidak", "no"])
YES = (["yes"], ["ya", "iya", "bisa", "boleh", "yes"])
UTIL = "import java.util.*;"

GEO = """abstract class GeometricObject {
  private String color;
  protected GeometricObject(String color) { this.color = color; }   // allowed
  public String getColor() { return color; }                         // a normal method
  public abstract double getArea();                                  // no body!
}

class Circle extends GeometricObject {
  private double radius;
  public Circle(double radius) { super("red"); this.radius = radius; }
  @Override public double getArea() { return Math.PI * radius * radius; }
}"""

EDIBLE = """interface Edible {
  String howToEat();                 // = public abstract String howToEat();
}
class Chicken implements Edible {
  @Override public String howToEat() { return "Fry it"; }    // MUST be public
}
class Apple implements Edible {
  @Override public String howToEat() { return "Bake it"; }
}"""

STUDENT = """class Student implements Comparable<Student> {
  private String name;
  private int score;
  Student(String name, int score) { this.name = name; this.score = score; }
  @Override
  public int compareTo(Student o) {
    if (score > o.score) return 1;          // this one is "bigger"
    else if (score < o.score) return -1;    // this one is "smaller"
    else return 0;
  }
  @Override public String toString() { return name; }
}"""

RATIONAL = """class Rational extends Number implements Comparable<Rational> {
  private long numerator = 0;
  private long denominator = 1;

  public Rational() { this(0, 1); }
  public Rational(long numerator, long denominator) {
    long gcd = gcd(numerator, denominator);
    this.numerator = (denominator > 0 ? 1 : -1) * numerator / gcd;   // the sign lives in the numerator
    this.denominator = Math.abs(denominator) / gcd;
  }
  private static long gcd(long n, long d) {                          // private: an internal helper
    long n1 = Math.abs(n), n2 = Math.abs(d), g = 1;
    for (long k = 1; k <= n1 && k <= n2; k++)
      if (n1 % k == 0 && n2 % k == 0) g = k;
    return g;
  }
  public Rational add(Rational r) {                                  // returns a NEW object
    return new Rational(numerator * r.denominator + denominator * r.numerator, denominator * r.denominator);
  }
  @Override public int compareTo(Rational o) {
    long diff = numerator * o.denominator - denominator * o.numerator;
    return diff > 0 ? 1 : diff < 0 ? -1 : 0;
  }
  @Override public boolean equals(Object o) { return o instanceof Rational r && compareTo(r) == 0; }
  @Override public String toString() { return denominator == 1 ? numerator + "" : numerator + "/" + denominator; }
  @Override public int intValue()       { return (int) doubleValue(); }
  @Override public long longValue()     { return (long) doubleValue(); }
  @Override public float floatValue()   { return (float) doubleValue(); }
  @Override public double doubleValue() { return (double) numerator / denominator; }
}"""

SHALLOW = """class H implements Cloneable {
  int[] a = {1, 2};
  int x = 1;
  public Object clone() throws CloneNotSupportedException { return super.clone(); }
}"""


def full(classes, body):
    """A whole file whose main may throw (clone() throws a checked exception)."""
    ind = "\n".join("    " + l if l.strip() else "" for l in body.split("\n"))
    return classes + "\npublic class Main {\n  public static void main(String[] args) throws Exception {\n" + ind + "\n  }\n}\n"


def QC(q, accept, hint, a, code=None, test=None):
    d = dict(q=q, accept=accept, hint=hint, a=a)
    if code: d["code"] = code
    if test: d["test"] = test
    return d


SLIDES = [
    # 13.2
    dict(tag="WHAT", title=("13.2 Abstract classes", "13.2 Abstract class"), practice="II-6, II-7",
         body=("Some classes are too general to exist as a real object. A circle exists, a rectangle exists, "
               "but \"a geometric object\" by itself? So you mark it abstract.\n"
               "An abstract class says WHAT every subclass must have (getArea()), not HOW. "
               "An abstract method has no body, just a ; at the end.\n"
               "You can't new an abstract class, but you can use it as a TYPE.",
               "Ada class yang terlalu umum buat jadi object beneran. Lingkaran ada, persegi panjang ada, "
               "tapi \"objek geometri\" doang? Makanya dia ditandain abstract.\n"
               "Abstract class nyebutin APA yang wajib dipunya tiap subclass (getArea()), bukan GIMANA-nya. "
               "Abstract method gak punya badan, cuma ; di akhir.\n"
               "Abstract class gak bisa di-new, tapi bisa dipake sebagai TIPE."),
         code=GEO + """

GeometricObject g1 = new GeometricObject("x");   // ❌ abstract: can't be created
GeometricObject g2 = new Circle(2);              // ✅ used as a TYPE""",
         tests=[dict(classes=GEO, main='GeometricObject g2 = new Circle(2);\nSystem.out.println(g2.getColor() + " " + g2.getArea());',
                     expect="red 12.566370614359172\n"),
                dict(classes=GEO, main='GeometricObject g1 = new GeometricObject("x");', expect="COMPILE_ERROR")],
         qc=QC(("Does  GeometricObject g = new GeometricObject(\"x\");  compile? (yes / no)",
                "GeometricObject g = new GeometricObject(\"x\");  bisa dikompilasi gak? (ya / nggak)"),
               NO,
               ("GeometricObject is abstract. Can you build an object straight from an abstract class?",
                "GeometricObject itu abstract. Bisa bikin object langsung dari abstract class gak?"),
               ("No. An abstract class can't be instantiated, even though it has a constructor. new Circle(2) is fine.",
                "Nggak. Abstract class gak bisa di-instansiasi, walaupun dia punya constructor. new Circle(2) baru boleh."))),

    dict(tag="REMEMBER", title=("13.2 The abstract rules", "13.2 Aturan abstract"), practice="II-6, II-7",
         body=("• a class with an abstract method MUST be abstract\n"
               "• but an abstract class doesn't need any abstract method\n"
               "• a normal (concrete) subclass must implement EVERY inherited abstract method, or be abstract itself\n"
               "• an abstract method can't be private, final or static (it has to be overridden)\n"
               "• an abstract class can still have constructors, fields, normal and static methods\n"
               "• new GeometricObject[10] is LEGAL: it makes 10 null references, not 10 objects",
               "• class yang punya abstract method WAJIB abstract\n"
               "• tapi abstract class gak wajib punya abstract method\n"
               "• subclass biasa (concrete) wajib ngimplementasi SEMUA abstract method warisannya, atau ikut jadi abstract\n"
               "• abstract method gak boleh private, final atau static (dia harus di-override)\n"
               "• abstract class tetep boleh punya constructor, field, method biasa sama static\n"
               "• new GeometricObject[10] itu LEGAL: dia bikin 10 referensi null, bukan 10 object"),
         code="""class A { abstract void f(); }                 // ❌ A must be abstract
abstract class B { void g() { } }              // ✅ no abstract method is fine
abstract class C { abstract void f(); }
class D extends C { }                          // ❌ D doesn't implement f()
abstract class E { private abstract void f(); }   // ❌ private + abstract
GeometricObject[] geo = new GeometricObject[10];  // ✅ just references""",
         tests=[dict(classes="class A { abstract void f(); }", main="", expect="COMPILE_ERROR"),
                dict(classes="abstract class B { void g() { } }", main="", expect=""),
                dict(classes="abstract class C { abstract void f(); }\nclass D extends C { }", main="", expect="COMPILE_ERROR"),
                dict(classes="abstract class E { private abstract void f(); }", main="", expect="COMPILE_ERROR"),
                dict(classes=GEO, main="GeometricObject[] geo = new GeometricObject[10];\nSystem.out.println(geo[0]);", expect="null\n")],
         qc=QC(("Does  GeometricObject[] geo = new GeometricObject[10];  compile? (yes / no)",
                "GeometricObject[] geo = new GeometricObject[10];  bisa dikompilasi gak? (ya / nggak)"),
               YES,
               ("Does new GeometricObject[10] create any GeometricObject objects, or just an array of empty slots?",
                "new GeometricObject[10] bikin object GeometricObject gak, atau cuma array isi slot kosong?"),
               ("Yes. It creates an array of 10 null references. No abstract object is made, so it's allowed.",
                "Bisa. Dia bikin array isi 10 referensi null. Gak ada object abstract yang dibikin, jadi boleh."))),

    dict(tag="HOW", title=("13.2 Why an abstract class has a constructor", "13.2 Kenapa abstract class punya constructor"),
         body=("You can't call it with new, but its subclasses do, through super(…). "
               "So new Square(3) runs Shape() first, then Square's own constructor.\n"
               "Trap: if the parent constructor calls an overridden method, the CHILD's version runs, "
               "before the child's fields got their values.",
               "Lu gak bisa manggil dia pake new, tapi subclass-nya manggil lewat super(…). "
               "Jadi new Square(3) jalanin Shape() duluan, baru constructor Square sendiri.\n"
               "Jebakan: kalau constructor induk manggil method yang di-override, versi si ANAK yang jalan, "
               "padahal field si anak belum dapet nilainya."),
         trace=dict(
             code='abstract class Shape {\n  Shape() { System.out.println("Shape() runs"); }\n  abstract double area();\n}\n'
                  'class Square extends Shape {\n  double side;\n  Square(double s) {\n    side = s;\n    System.out.println("Square(" + s + ")");\n  }\n'
                  "  double area() { return side * side; }\n}\n\nShape sh = new Square(3);\nSystem.out.println(sh.area());",
             steps=[(14, [], "", "new Square(3). Shape is abstract, but it's only the TYPE of sh here.",
                     "new Square(3). Shape itu abstract, tapi di sini dia cuma jadi TIPE si sh."),
                    (7, [["side", "0.0"]], "", "Square(3.0) starts with a hidden super(); → Shape() first.",
                     "Square(3.0) diawali super(); tersembunyi → Shape() duluan."),
                    (2, [["side", "0.0"]], "Shape() runs\n", "The abstract class's constructor runs for this Square object.",
                     "Constructor si abstract class jalan buat object Square ini."),
                    (8, [["side", "3.0"]], "Shape() runs\n", "Back in Square: now side gets its value.", "Balik ke Square: sekarang side dapet nilainya."),
                    (9, [["side", "3.0"]], "Shape() runs\nSquare(3.0)\n", "Square's own line.", "Baris punya Square sendiri."),
                    (15, [["sh", "→ Square (side 3.0)"]], "Shape() runs\nSquare(3.0)\n9.0\n", "area() is Square's version: 3 × 3.",
                     "area() pake versi Square: 3 × 3.")],
             test=dict(classes='abstract class Shape {\n  Shape() { System.out.println("Shape() runs"); }\n  abstract double area();\n}\n'
                               'class Square extends Shape {\n  double side;\n  Square(double s) {\n    side = s;\n    System.out.println("Square(" + s + ")");\n  }\n'
                               "  double area() { return side * side; }\n}",
                       main="Shape sh = new Square(3);\nSystem.out.println(sh.area());")),
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["0.0"],
               ("Shape() runs BEFORE Square's field gets = 3. When Shape() calls area(), whose area() runs, and what is side at that moment?",
                "Shape() jalan SEBELUM field Square dapet = 3. Pas Shape() manggil area(), area() punya siapa yang jalan, terus side waktu itu berapa?"),
               ("0.0. area() is Square's version (dynamic binding), but side = 3 hasn't happened yet, so side is still 0.0.",
                "0.0. area() itu versi Square (dynamic binding), tapi side = 3 belum kejadian, jadi side masih 0.0."),
               code="abstract class Shape {\n  Shape() { System.out.println(area()); }\n  abstract double area();\n}\n"
                    "class Square extends Shape {\n  double side = 3;\n  double area() { return side * side; }\n}\n\nnew Square();",
               test=dict(classes="abstract class Shape {\n  Shape() { System.out.println(area()); }\n  abstract double area();\n}\n"
                                 "class Square extends Shape {\n  double side = 3;\n  double area() { return side * side; }\n}",
                         main="new Square();"))),

    # 13.3
    dict(tag="HOW", title=("13.3 The abstract Number class", "13.3 Abstract class Number"),
         body=("java.lang.Number is the abstract parent of Byte, Short, Integer, Long, Float, Double, BigInteger and BigDecimal. "
               "(Character and Boolean are NOT numbers.)\n"
               "Its abstract methods intValue(), longValue(), floatValue(), doubleValue() are implemented by every subclass.\n"
               "So one method can work with ANY kind of number through a Number variable.",
               "java.lang.Number itu induk abstract dari Byte, Short, Integer, Long, Float, Double, BigInteger sama BigDecimal. "
               "(Character sama Boolean BUKAN angka.)\n"
               "Abstract method-nya, intValue(), longValue(), floatValue(), doubleValue(), diimplementasi semua subclass-nya.\n"
               "Jadi satu method bisa ngurus angka JENIS APA PUN lewat variabel Number."),
         code="""Number[] arr = {1, 2.5, 3L};          // Integer, Double, Long (autoboxing)
double sum = 0;
for (Number x : arr) sum += x.doubleValue();
System.out.println(sum);              // 6.5

Number n = new Number();              // ❌ Number is abstract""",
         tests=[dict(main="Number[] arr = {1, 2.5, 3L};\ndouble sum = 0;\nfor (Number x : arr) sum += x.doubleValue();\nSystem.out.println(sum);",
                     expect="6.5\n"),
                dict(main="Number n = new Number();", expect="COMPILE_ERROR"),
                dict(main="Object c = 'a';\nSystem.out.println(c instanceof Number);", expect="false\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["7.0"],
               ("n holds an Integer 7. doubleValue() gives that number as a double. How does Java print a double 7?",
                "n nyimpen Integer 7. doubleValue() ngasih angka itu sebagai double. Java nge-print double 7 gimana?"),
               ("7.0. The Integer object answers doubleValue() with 7.0.", "7.0. Object Integer-nya ngejawab doubleValue() pake 7.0."),
               code="Number n = 7;\nSystem.out.println(n.doubleValue());",
               test=dict(main="Number n = 7;\nSystem.out.println(n.doubleValue());"))),

    # 13.4
    dict(tag="HOW", title=("13.4 Calendar and GregorianCalendar", "13.4 Calendar sama GregorianCalendar"),
         body=("Calendar is abstract (new Calendar() fails). Use the concrete GregorianCalendar.\n"
               "• new GregorianCalendar(): now.  new GregorianCalendar(year, month, day): a set date\n"
               "• get(Calendar.YEAR / MONTH / DAY_OF_MONTH / DAY_OF_WEEK / …)\n"
               "• add(field, amount) rolls over months and years. getActualMaximum(DAY_OF_MONTH) = days in that month\n"
               "MONTH starts at 0 (0 = January, 11 = December). DAY_OF_WEEK: Sunday = 1 … Saturday = 7.",
               "Calendar itu abstract (new Calendar() gagal). Pake GregorianCalendar yang concrete.\n"
               "• new GregorianCalendar(): sekarang.  new GregorianCalendar(tahun, bulan, tanggal): tanggal tertentu\n"
               "• get(Calendar.YEAR / MONTH / DAY_OF_MONTH / DAY_OF_WEEK / …)\n"
               "• add(field, jumlah) otomatis nyebrang bulan sama tahun. getActualMaximum(DAY_OF_MONTH) = jumlah hari di bulan itu\n"
               "MONTH mulai dari 0 (0 = Januari, 11 = Desember). DAY_OF_WEEK: Minggu = 1 … Sabtu = 7."),
         code="""Calendar c = new GregorianCalendar(2020, 0, 15);   // 0 = JANUARY!
System.out.println(c.get(Calendar.YEAR));            // 2020
System.out.println(c.get(Calendar.MONTH));           // 0
System.out.println(c.get(Calendar.DAY_OF_WEEK));     // 4 (Wednesday)
System.out.println(c.getActualMaximum(Calendar.DAY_OF_MONTH));   // 31
c.add(Calendar.DAY_OF_MONTH, 20);                    // Feb 4
System.out.println(c.get(Calendar.MONTH));           // 1""",
         tests=[dict(imports=UTIL, main="Calendar c = new GregorianCalendar(2020, 0, 15);\nSystem.out.println(c.get(Calendar.YEAR));\n"
                     "System.out.println(c.get(Calendar.MONTH));\nSystem.out.println(c.get(Calendar.DAY_OF_WEEK));\n"
                     "System.out.println(c.getActualMaximum(Calendar.DAY_OF_MONTH));\nc.add(Calendar.DAY_OF_MONTH, 20);\n"
                     "System.out.println(c.get(Calendar.MONTH));", expect="2020\n0\n4\n31\n1\n"),
                dict(imports=UTIL, main="Calendar c = new Calendar();", expect="COMPILE_ERROR")],
         explain=("⚠️ new GregorianCalendar(2020, 1, 1) is FEBRUARY 1st. Writing Calendar.JANUARY avoids the mistake.",
                  "⚠️ new GregorianCalendar(2020, 1, 1) itu 1 FEBRUARI. Nulis Calendar.JANUARY biar gak salah."),
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["2025 0"],
               ("Month 11 is December. One day after December 31st is…? And which number is that month?",
                "Bulan 11 itu Desember. Sehari abis 31 Desember itu…? Terus bulan itu nomornya berapa?"),
               ("2025 0. Month 11 is December, so the date is Dec 31, 2024. Adding one day rolls over to January 1, 2025, and January is month 0.",
                "2025 0. Bulan 11 itu Desember, jadi tanggalnya 31 Des 2024. Ditambah sehari nyebrang ke 1 Januari 2025, dan Januari itu bulan 0."),
               code='Calendar c = new GregorianCalendar(2024, 11, 31);\nc.add(Calendar.DAY_OF_MONTH, 1);\n'
                    'System.out.println(c.get(Calendar.YEAR) + " " + c.get(Calendar.MONTH));',
               test=dict(imports=UTIL, main='Calendar c = new GregorianCalendar(2024, 11, 31);\nc.add(Calendar.DAY_OF_MONTH, 1);\n'
                         'System.out.println(c.get(Calendar.YEAR) + " " + c.get(Calendar.MONTH));'))),

    # 13.5
    dict(tag="WHAT", title=("13.5 Interfaces", "13.5 Interface"), practice="I-12, I-39",
         body=("An interface describes a common BEHAVIOR that even unrelated classes can share: "
               "\"can be eaten\" (Edible), \"can be compared\" (Comparable), \"can be cloned\" (Cloneable).\n"
               "In the textbook model it has only constants and abstract methods.\n"
               "A class signs up with implements, and must write every method of it, as public.\n"
               "Like an abstract class, you can't new it, but it works as a type.",
               "Interface itu nyebutin PERILAKU bareng yang bisa dipunya class yang gak nyambung sekalipun: "
               "\"bisa dimakan\" (Edible), \"bisa dibandingin\" (Comparable), \"bisa dikloning\" (Cloneable).\n"
               "Di model buku, isinya cuma konstanta sama abstract method.\n"
               "Class daftar pake implements, terus wajib nulis semua method-nya, dan harus public.\n"
               "Kayak abstract class, dia gak bisa di-new, tapi bisa jadi tipe."),
         code=EDIBLE + """

Edible[] food = {new Chicken(), new Apple()};
for (Edible e : food) System.out.println(e.howToEat());   // Fry it / Bake it""",
         tests=[dict(classes=EDIBLE, main="Edible[] food = {new Chicken(), new Apple()};\nfor (Edible e : food) System.out.println(e.howToEat());",
                     expect="Fry it\nBake it\n"),
                dict(classes=EDIBLE, main="Edible e = new Edible();", expect="COMPILE_ERROR")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["Ding Woof"],
               ("Both variables are of type Sound, but each points to a different object. Whose make() runs for each?",
                "Dua variabelnya bertipe Sound, tapi masing-masing nunjuk object yang beda. make() punya siapa yang jalan?"),
               ("Ding Woof. all[0] is a Bell and all[1] is a Dog. Each object runs its own make().",
                "Ding Woof. all[0] itu Bell dan all[1] itu Dog. Tiap object jalanin make() punya dia sendiri."),
               code='interface Sound { String make(); }\nclass Dog implements Sound { public String make() { return "Woof"; } }\n'
                    'class Bell implements Sound { public String make() { return "Ding"; } }\n\n'
                    'Sound[] all = { new Bell(), new Dog() };\nSystem.out.println(all[0].make() + " " + all[1].make());',
               test=dict(classes='interface Sound { String make(); }\nclass Dog implements Sound { public String make() { return "Woof"; } }\n'
                                 'class Bell implements Sound { public String make() { return "Ding"; } }',
                         main='Sound[] all = { new Bell(), new Dog() };\nSystem.out.println(all[0].make() + " " + all[1].make());'))),

    dict(tag="REMEMBER", title=("13.5 Interface rules", "13.5 Aturan interface"), practice="I-39",
         body=("• every field is automatically public static final (a constant)\n"
               "• every method is automatically public abstract\n"
               "So you may leave those words out. But the class that implements the method MUST write public.\n"
               "• a class: extends at most ONE class, implements MANY interfaces\n"
               "• an interface can extend MANY interfaces\n"
               "• each interface compiles to its own .class file",
               "• semua field otomatis public static final (konstanta)\n"
               "• semua method otomatis public abstract\n"
               "Jadi kata-kata itu boleh gak ditulis. Tapi class yang ngimplementasi method-nya WAJIB nulis public.\n"
               "• class: extends maksimal SATU class, implements BANYAK interface\n"
               "• interface boleh extends BANYAK interface\n"
               "• tiap interface dikompilasi jadi file .class sendiri"),
         code="""interface T1 {
  int K = 1;                  // = public static final int K = 1;
  void p();                   // = public abstract void p();
}
T1.K = 5;                     // ❌ K is final

interface A { void a(); }
interface B { void b(); }
interface C extends A, B { }               // ✅ many parents for an interface
class Impl extends Object implements C {   // one class + interfaces
  public void a() { }
  public void b() { }
}""",
         tests=[dict(classes="interface T1 {\n  int K = 1;\n  void p();\n}", main="T1.K = 5;", expect="COMPILE_ERROR"),
                dict(classes="interface A { void a(); }\ninterface B { void b(); }\ninterface C extends A, B { }\n"
                             "class Impl extends Object implements C {\n  public void a() { }\n  public void b() { }\n}",
                     main="C c = new Impl();\nSystem.out.println(c instanceof A);", expect="true\n"),
                dict(classes='interface Edible { String howToEat(); }\nclass Apple implements Edible {\n  String howToEat() { return "Bake it"; }\n}',
                     main="", expect="COMPILE_ERROR")],
         wr=dict(wrong='class Apple implements Edible {\n  String howToEat() { return "Bake it"; }          // ❌',
                 right='class Apple implements Edible {\n  public String howToEat() { return "Bake it"; }   // ✅',
                 reason=("howToEat is public in the interface. Leaving out public makes it package access, which is weaker: compile error.",
                         "howToEat di interface-nya itu public. Kalau gak ditulis public, aksesnya jadi package, lebih sempit: compile error.")),
         qc=QC(("interface T { int K = 1; }   Then somewhere:  T.K = 5;   Does it compile? (yes / no)",
                "interface T { int K = 1; }   Terus di tempat lain:  T.K = 5;   Bisa dikompilasi gak? (ya / nggak)"),
               NO,
               ("A field in an interface is automatically public static… and what else?",
                "Field di interface otomatis public static… sama apa lagi?"),
               ("No. Interface fields are public static FINAL, so K is a constant and can't be changed.",
                "Nggak. Field interface itu public static FINAL, jadi K konstanta dan gak bisa diubah."))),

    # 13.6
    dict(tag="HOW", title=("13.6 The Comparable interface", "13.6 Interface Comparable"),
         body=("public interface Comparable<E> { public int compareTo(E o); }\n"
               "a.compareTo(b) is NEGATIVE if a < b, 0 if equal, POSITIVE if a > b.\n"
               "Don't expect exactly -1 or 1: for Strings it's the difference of the first different characters "
               "(or of the lengths).\n"
               "Integer, Double…, Character, String, Date, BigInteger and BigDecimal all implement Comparable.",
               "public interface Comparable<E> { public int compareTo(E o); }\n"
               "a.compareTo(b) itu NEGATIF kalau a < b, 0 kalau sama, POSITIF kalau a > b.\n"
               "Jangan ngarep persis -1 atau 1: buat String hasilnya selisih karakter pertama yang beda "
               "(atau selisih panjangnya).\n"
               "Integer, Double…, Character, String, Date, BigInteger sama BigDecimal semuanya implements Comparable."),
         code="""Integer.valueOf(3).compareTo(5)   // -1
"ABC".compareTo("ABE")            // -2   ('C' - 'E')
"banana".compareTo("apple")       // 1    ('b' - 'a')
"ab".compareTo("abcd")            // -2   (length 2 - 4)
"hi" instanceof Comparable        // true""",
         tests=[dict(main='System.out.println(Integer.valueOf(3).compareTo(5));\nSystem.out.println("ABC".compareTo("ABE"));\n'
                          'System.out.println("banana".compareTo("apple"));\nSystem.out.println("ab".compareTo("abcd"));\n'
                          'Object s = "hi";\nSystem.out.println(s instanceof Comparable);', expect="-1\n-2\n1\n-2\ntrue\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["-2"],
               ("Compare letter by letter: a = a, p = p, then p vs r. What's 'p' - 'r'? (they're 2 apart in the alphabet)",
                "Bandingin huruf per huruf: a = a, p = p, terus p vs r. 'p' - 'r' berapa? (jaraknya 2 di alfabet)"),
               ("-2. The first difference is at index 2: 'p' (112) - 'r' (114) = -2. Negative, so \"apple\" comes first.",
                "-2. Beda pertama ada di index 2: 'p' (112) - 'r' (114) = -2. Negatif, jadi \"apple\" duluan."),
               code='System.out.println("apple".compareTo("apricot"));',
               test=dict(main='System.out.println("apple".compareTo("apricot"));'))),

    dict(tag="HOW", title=("13.6 Your own Comparable and sorting", "13.6 Comparable buatan sendiri sama sorting"),
         body=("Arrays.sort(array) sorts by compareTo, so the elements must be Comparable.\n"
               "Implement Comparable<Student> and write public int compareTo(Student o), and your objects can be sorted.\n"
               "A class that isn't Comparable crashes Arrays.sort with ClassCastException.\n"
               "Strings sort by Unicode: uppercase comes before lowercase.",
               "Arrays.sort(array) ngurutin pake compareTo, jadi element-nya harus Comparable.\n"
               "Implements Comparable<Student> terus tulis public int compareTo(Student o), dan object lu bisa diurutin.\n"
               "Class yang bukan Comparable bikin Arrays.sort crash dengan ClassCastException.\n"
               "String diurutin pake Unicode: huruf besar duluan sebelum huruf kecil."),
         code=STUDENT + """

Student[] st = { new Student("Ann", 90), new Student("Bob", 70), new Student("Cy", 80) };
Arrays.sort(st);                              // uses compareTo
System.out.println(Arrays.toString(st));      // [Bob, Cy, Ann]""",
         tests=[dict(imports=UTIL, classes=STUDENT,
                     main='Student[] st = { new Student("Ann", 90), new Student("Bob", 70), new Student("Cy", 80) };\nArrays.sort(st);\n'
                          "System.out.println(Arrays.toString(st));", expect="[Bob, Cy, Ann]\n"),
                dict(imports=UTIL, classes="class P { }", main="Arrays.sort(new P[]{ new P(), new P() });", expect="EXC:ClassCastException")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["[Apple, banana, pear]", "[Apple,banana,pear]"],
               ("Unicode order: is 'A' (uppercase) before or after 'b' and 'p' (lowercase)?",
                "Urutan Unicode: 'A' (huruf besar) itu sebelum atau sesudah 'b' sama 'p' (huruf kecil)?"),
               ("[Apple, banana, pear]. 'A' is 65, 'b' is 98, 'p' is 112. Every uppercase letter comes before every lowercase one.",
                "[Apple, banana, pear]. 'A' itu 65, 'b' 98, 'p' 112. Semua huruf besar dateng sebelum semua huruf kecil."),
               code='String[] a = {"pear", "Apple", "banana"};\nArrays.sort(a);\nSystem.out.println(Arrays.toString(a));',
               test=dict(imports=UTIL, main='String[] a = {"pear", "Apple", "banana"};\nArrays.sort(a);\nSystem.out.println(Arrays.toString(a));'))),

    # 13.7
    dict(tag="HOW", title=("13.7 The Cloneable interface", "13.7 Interface Cloneable"),
         body=("Cloneable is a MARKER interface: completely empty. It only says \"objects of this class may be cloned\".\n"
               "• clone() is defined in Object as protected. Override it as public, usually return super.clone();\n"
               "• no implements Cloneable → super.clone() throws CloneNotSupportedException (checked)\n"
               "• clone() returns Object, so you cast: (House) h.clone()\n"
               "• the clone is a new object: == is false, equals (when overridden) is true",
               "Cloneable itu interface PENANDA (marker): kosong melompong. Dia cuma bilang \"object class ini boleh dikloning\".\n"
               "• clone() ada di Object, sifatnya protected. Override jadi public, biasanya return super.clone();\n"
               "• gak implements Cloneable → super.clone() ngelempar CloneNotSupportedException (checked)\n"
               "• clone() ngebalikin Object, jadi harus di-cast: (House) h.clone()\n"
               "• hasil kloning itu object baru: == false, equals (kalau di-override) true"),
         code="""package java.lang;
public interface Cloneable { }        // that's all of it

Calendar calendar = new GregorianCalendar(2003, 2, 1);
Calendar copy = (Calendar) calendar.clone();
System.out.println(calendar == copy);        // false
System.out.println(calendar.equals(copy));   // true""",
         tests=[dict(imports=UTIL, main="Calendar calendar = new GregorianCalendar(2003, 2, 1);\nCalendar copy = (Calendar) calendar.clone();\n"
                     "System.out.println(calendar == copy);\nSystem.out.println(calendar.equals(copy));", expect="false\ntrue\n"),
                dict(classes="class P {\n  public Object clone() throws CloneNotSupportedException { return super.clone(); }\n}",
                     main='try { new P().clone(); }\ncatch (CloneNotSupportedException e) { System.out.println("not cloneable"); }',
                     expect="not cloneable\n")],
         qc=QC(("How many methods does the Cloneable interface declare?", "Interface Cloneable ngedeklarasiin berapa method?"),
               (["0", "zero", "none"], ["0", "nol", "gak ada", "tidak ada"]),
               ("It's a marker interface. Look at its whole source: public interface Cloneable { }",
                "Dia interface penanda. Liat seluruh isinya: public interface Cloneable { }"),
               ("0. It's empty. clone() itself lives in Object, not in Cloneable.",
                "0. Kosong. clone()-nya sendiri ada di Object, bukan di Cloneable."))),

    dict(tag="REMEMBER", title=("13.7 Shallow vs deep copy", "13.7 Shallow vs deep copy"),
         body=("super.clone() makes a SHALLOW copy:\n"
               "• primitive fields: the value is copied\n"
               "• reference fields (arrays, Dates…): only the ADDRESS is copied, so the original and the clone share that object\n"
               "For a fully separate (DEEP) copy, also clone the referenced objects yourself.",
               "super.clone() bikin salinan DANGKAL (shallow):\n"
               "• field primitif: nilainya disalin\n"
               "• field referensi (array, Date…): cuma ALAMAT-nya yang disalin, jadi aslinya sama kloningannya make object itu bareng\n"
               "Buat salinan yang beneran pisah (DEEP), kloning juga object yang ditunjuk itu sendiri."),
         trace=dict(
             code=SHALLOW + "\n\nH h1 = new H();\nH h2 = (H) h1.clone();\nh2.a[0] = 9;\nh2.x = 7;\nSystem.out.println(h1.a[0] + \" \" + h1.x);",
             steps=[(7, [["h1", "→ H#1 {x 1, a → [1, 2]}"]], "", "One H object with its own array.", "Satu object H sama array-nya sendiri."),
                    (8, [["h1", "→ H#1 {x 1, a → [1, 2]}"], ["h2", "→ H#2 {x 1, a → the SAME [1, 2]}"]], "",
                     "clone() makes a new H. x is copied as a value, but a only copies the address: both point to one array.",
                     "clone() bikin H baru. x disalin nilainya, tapi a cuma disalin alamatnya: dua-duanya nunjuk satu array."),
                    (9, [["h1", "→ H#1 {x 1, a → [9, 2]}"], ["h2", "→ H#2 {x 1, a → the SAME [9, 2]}"]], "",
                     "Changing the shared array through h2 changes what h1 sees too.",
                     "Ngubah array bareng lewat h2 bikin h1 ikut ngeliat perubahannya."),
                    (10, [["h1", "→ H#1 {x 1, a → [9, 2]}"], ["h2", "→ H#2 {x 7, a → the SAME [9, 2]}"]], "",
                     "x is h2's own copy, so h1.x stays 1.", "x itu salinan punya h2 sendiri, jadi h1.x tetep 1."),
                    (11, [["h1", "→ H#1 {x 1, a → [9, 2]}"], ["h2", "→ H#2 {x 7, a → the SAME [9, 2]}"]], "9 1\n",
                     "Shared array → 9. Own primitive → 1.", "Array bareng → 9. Primitif sendiri → 1.")],
             test=dict(full=full(SHALLOW, "H h1 = new H();\nH h2 = (H) h1.clone();\nh2.a[0] = 9;\nh2.x = 7;\nSystem.out.println(h1.a[0] + \" \" + h1.x);"))),
         qc=QC(("Now clone() also copies the array. What does this print?", "Sekarang clone() juga nyalin array-nya. Ini nge-print apa?"),
               ["1"],
               ("copy.a = a.clone() gives the copy its OWN array. Does h2.a[0] = 9 still reach h1's array?",
                "copy.a = a.clone() ngasih kloningannya array SENDIRI. h2.a[0] = 9 masih nyampe ke array punya h1 gak?"),
               ("1. That's a deep copy: h2 has its own array, so h1.a[0] stays 1.",
                "1. Itu deep copy: h2 punya array sendiri, jadi h1.a[0] tetep 1."),
               code="class H implements Cloneable {\n  int[] a = {1, 2};\n  public Object clone() throws CloneNotSupportedException {\n"
                    "    H copy = (H) super.clone();\n    copy.a = a.clone();       // deep: its own array\n    return copy;\n  }\n}\n\n"
                    "H h1 = new H();\nH h2 = (H) h1.clone();\nh2.a[0] = 9;\nSystem.out.println(h1.a[0]);",
               test=dict(full=full("class H implements Cloneable {\n  int[] a = {1, 2};\n  public Object clone() throws CloneNotSupportedException {\n"
                                   "    H copy = (H) super.clone();\n    copy.a = a.clone();\n    return copy;\n  }\n}",
                                   "H h1 = new H();\nH h2 = (H) h1.clone();\nh2.a[0] = 9;\nSystem.out.println(h1.a[0]);")))),

    # 13.8
    dict(tag="REMEMBER", title=("13.8 Interface vs abstract class", "13.8 Interface vs abstract class"), practice="II-6, II-7",
         body=("The quick test: \"can it have a constructor / instance variables?\" Yes → abstract class. "
               "\"Can a class have two parents?\" Only if the extra ones are interfaces.",
               "Tes cepetnya: \"bisa punya constructor / variabel instance?\" Bisa → abstract class. "
               "\"Class bisa punya dua induk?\" Cuma kalau induk tambahannya interface."),
         code="""              abstract class              interface
variables     any kind                    only constants (public static final)
constructors  yes (called by subclasses)  no
methods       normal and abstract         abstract (just signatures)
inheritance   a class extends ONE         a class implements MANY
root          everything under Object     no single root""",
         tests=[dict(classes="interface I { I() { } }", main="", expect="COMPILE_ERROR"),
                dict(classes="abstract class A { int n; A() { n = 1; } }\nclass B extends A { }", main="System.out.println(new B().n);", expect="1\n")],
         qc=QC(("Which one can have a constructor: an abstract class or an interface?", "Yang bisa punya constructor yang mana: abstract class atau interface?"),
               (["abstract class", "abstract", "an abstract class"], ["abstract class", "abstract", "class abstract"]),
               ("Look at the constructors row. Who calls that constructor, through super(…)?",
                "Liat baris constructors. Siapa yang manggil constructor itu, lewat super(…)?"),
               ("An abstract class. Its subclasses call it with super(…). An interface has no constructor at all.",
                "Abstract class. Subclass-nya manggil pake super(…). Interface gak punya constructor sama sekali."))),

    dict(tag="WHAT", title=("13.8 Class or interface?", "13.8 Class atau interface?"), practice="I-12",
         body=("• strong is-a (a clear parent): use a class. A staff member IS a person.\n"
               "• weak is-a (\"is a kind of\", a property it has): use an interface. Every String is comparable, so String implements Comparable.\n"
               "• want several parents? Make one the superclass and the others interfaces.\n"
               "An object is an instance of its class, all its superclasses, AND every interface they implement.",
               "• is-a yang kuat (induknya jelas): pake class. Staf ITU orang.\n"
               "• is-a yang lemah (\"semacam\", sifat yang dia punya): pake interface. Semua String bisa dibandingin, jadi String implements Comparable.\n"
               "• mau beberapa induk? Jadiin satu superclass, sisanya interface.\n"
               "Object itu instance dari class-nya, semua superclass-nya, DAN semua interface yang mereka implements."),
         code="""interface Interface1 { }
class Class1 implements Interface1 { }
class Class2 extends Class1 { }

Class2 c = new Class2();
c instanceof Class2       // true
c instanceof Class1       // true  (superclass)
c instanceof Interface1   // true  (inherited from Class1)
c instanceof Object       // true""",
         tests=[dict(classes="interface Interface1 { }\nclass Class1 implements Interface1 { }\nclass Class2 extends Class1 { }",
                     main='Class2 c = new Class2();\nSystem.out.println(c instanceof Class2);\nSystem.out.println(c instanceof Class1);\n'
                          "System.out.println(c instanceof Interface1);\nSystem.out.println(c instanceof Object);",
                     expect="true\ntrue\ntrue\ntrue\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["true false"],
               ("B extends A, and A implements I. Does B get I? Is a String an A?",
                "B extends A, dan A implements I. B ikut dapet I gak? String itu A bukan?"),
               ("true false. B inherits A's interfaces, so b is an I. A String isn't in that family, so it's not an A.",
                "true false. B ikut dapet interface punya A, jadi b itu I. String gak masuk silsilah itu, jadi bukan A."),
               code='interface I { }\nclass A implements I { }\nclass B extends A { }\n\nObject b = new B();\nObject s = "x";\n'
                    'System.out.println((b instanceof I) + " " + (s instanceof A));',
               test=dict(classes="interface I { }\nclass A implements I { }\nclass B extends A { }",
                         main='Object b = new B();\nObject s = "x";\nSystem.out.println((b instanceof I) + " " + (s instanceof A));'))),

    # 13.9
    dict(tag="HOW", title=("13.9 Case study: Rational", "13.9 Studi kasus: Rational"),
         body=("A fraction a/b that uses everything so far: it extends the abstract class Number "
               "and implements Comparable<Rational>.\n"
               "• the constructor divides by the GCD, so 2/4 is stored as 1/2, and the sign moves to the numerator\n"
               "• gcd is private static: a helper the users don't need\n"
               "• immutable: private fields, no setters, add() returns a NEW Rational\n"
               "• extends Number → must write intValue, longValue, floatValue, doubleValue\n"
               "a/b + c/d = (a·d + b·c) / (b·d)",
               "Pecahan a/b yang make semua materi sejauh ini: dia nge-extend abstract class Number "
               "dan implements Comparable<Rational>.\n"
               "• constructor-nya ngebagi pake FPB (gcd), jadi 2/4 disimpen sebagai 1/2, dan tanda minusnya pindah ke pembilang\n"
               "• gcd itu private static: helper yang gak perlu diliat user\n"
               "• immutable: field private, gak ada setter, add() ngasih Rational BARU\n"
               "• extends Number → wajib nulis intValue, longValue, floatValue, doubleValue\n"
               "a/b + c/d = (a·d + b·c) / (b·d)"),
         code=RATIONAL,
         tests=[dict(classes=RATIONAL,
                     main="System.out.println(new Rational(2, 4));\nSystem.out.println(new Rational(1, 2).add(new Rational(1, 3)));\n"
                          "System.out.println(new Rational(3, 1));\nSystem.out.println(new Rational(4, -8));\n"
                          "System.out.println(new Rational(1, 2).compareTo(new Rational(2, 3)));\nSystem.out.println(new Rational(1, 4).doubleValue());",
                     expect="1/2\n5/6\n3\n-1/2\n-1\n0.25\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["-3/4"],
               ("First reduce: the GCD of 6 and 8 is 2. Then the denominator is negative, so where does the minus go?",
                "Sederhanain dulu: FPB 6 sama 8 itu 2. Terus penyebutnya negatif, minusnya pindah ke mana?"),
               ("-3/4. 6/-8 is divided by 2 → 3 and 4. The denominator was negative, so the sign moves up: -3/4.",
                "-3/4. 6/-8 dibagi 2 → 3 sama 4. Penyebutnya tadinya negatif, jadi tandanya pindah ke atas: -3/4."),
               code="System.out.println(new Rational(6, -8));",
               test=dict(classes=RATIONAL, main="System.out.println(new Rational(6, -8));"))),

    # 13.10
    dict(tag="REMEMBER", title=("13.10 Class design guidelines", "13.10 Pedoman desain class"),
         body=("• coherence: one class = one thing. Students and staff don't share a class.\n"
               "• separate responsibilities: too many jobs → split (String, StringBuilder, StringBuffer)\n"
               "• reusable: properties can be set in any order, methods don't depend on call order\n"
               "• give a public no-arg constructor, override equals and toString\n"
               "• order: fields, then constructors, then methods\n"
               "• users get private fields + public get/set. Subclasses get protected. Internal helpers stay private.\n"
               "• shared by every object → static",
               "• kohesi: satu class = satu hal. Mahasiswa sama staf gak satu class.\n"
               "• pisahin tanggung jawab: kebanyakan tugas → pecah (String, StringBuilder, StringBuffer)\n"
               "• bisa dipake ulang: properti bisa diisi urutan apa aja, method gak tergantung urutan manggilnya\n"
               "• kasih constructor no-arg yang public, override equals sama toString\n"
               "• urutan: field, terus constructor, terus method\n"
               "• user dapet field private + get/set public. Subclass dapet protected. Helper internal tetep private.\n"
               "• dipake bareng semua object → static"),
         qc=QC(("Rational's gcd() is only used inside the class. Which modifier should it have?",
                "gcd() di Rational cuma dipake di dalem class-nya. Modifier-nya harusnya apa?"),
               ["private", "private static"],
               ("Users don't need it, and subclasses don't either. Which modifier hides it from everyone outside the class?",
                "User gak butuh, subclass juga nggak. Modifier apa yang nyembunyiin dia dari semua yang di luar class?"),
               ("private (Rational uses private static). Hide whatever isn't part of the contract with users.",
                "private (Rational pake private static). Sembunyiin apa pun yang bukan bagian dari kontrak sama user."))),
]
