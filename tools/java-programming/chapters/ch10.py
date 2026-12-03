"""Chapter 10 – Thinking in Objects. Source: the Java app's sections 10.1–10.10 (Liang), in the chat's teaching style.
Same format as ch09.py: tests are run in the JDK, quick checks are fill-ins (question, hint that asks back, answer)."""

CHAPTER = ("Chapter 10 · Thinking in Objects", "Bab 10 · Mikir pake Object")

NO = (["no"], ["nggak", "gak", "ga", "enggak", "tidak", "no"])
MATH = "import java.math.*;"

STACK = """class StackOfIntegers {
  private int[] elements = new int[16];
  private int size = 0;
  public boolean empty() { return size == 0; }
  public int peek() { return elements[size - 1]; }
  public void push(int value) {
    if (size >= elements.length) {               // full: grow the array
      int[] temp = new int[elements.length * 2];
      System.arraycopy(elements, 0, temp, 0, elements.length);
      elements = temp;
    }
    elements[size++] = value;
  }
  public int pop() { return elements[--size]; }
  public int getSize() { return size; }
}"""


def QC(q, accept, hint, a, code=None, test=None):
    d = dict(q=q, accept=accept, hint=hint, a=a)
    if code: d["code"] = code
    if test: d["test"] = test
    return d


SLIDES = [
    # 10.1
    dict(tag="WHAT", title=("10.1 Class abstraction and encapsulation", "10.1 Abstraksi class dan enkapsulasi"),
         body=("Class abstraction = keep HOW a class works apart from how you USE it.\n"
               "The class maker publishes the public methods and what they do. The user calls them and never looks inside. "
               "The details are hidden (encapsulated), like using a phone without knowing how the chip works.\n"
               "Win: the maker can change the inside (a better formula) and every program that uses the class keeps working.",
               "Abstraksi class = pisahin CARA class-nya kerja dari cara lu MAKE-nya.\n"
               "Yang bikin class ngasih tau method public-nya apa aja dan gunanya apa. Yang make tinggal manggil, gak perlu ngintip dalemnya. "
               "Detailnya disembunyiin (dienkapsulasi), kayak lu pake HP tanpa ngerti chip-nya kerja gimana.\n"
               "Untungnya: si pembuat bisa ganti isinya (rumus yang lebih bagus) dan semua program yang make class itu tetep jalan."),
         code="""class Loan {
  private double annualInterestRate;   // hidden
  private int numberOfYears;           // hidden
  private double loanAmount;           // hidden
  public Loan(double rate, int years, double amount) { … }
  public double getMonthlyPayment() { … }   // what you use
  public double getTotalPayment() { … }
}

Loan loan = new Loan(2.5, 5, 1000);
System.out.println(loan.getMonthlyPayment());   // how? not your problem""",
         explain=("⚠️ When a question says \"the user doesn't depend on the implementation\" or \"hiding the details\", the answer is abstraction / encapsulation.",
                  "⚠️ Kalau soalnya bilang \"user gak tergantung sama implementasinya\" atau \"nyembunyiin detail\", jawabannya abstraksi / enkapsulasi."),
         qc=QC(("The Loan maker changes the formula inside getMonthlyPayment(). Do the programs that call loan.getMonthlyPayment() have to change? (yes / no)",
                "Pembuat Loan ganti rumus di dalem getMonthlyPayment(). Program yang manggil loan.getMonthlyPayment() harus ikut diubah gak? (ya / nggak)"),
               NO,
               ("What do those programs actually see of Loan: the formula, or just the method name and what it returns?",
                "Program itu sebenernya ngeliat apa dari Loan: rumusnya, atau cuma nama method sama hasilnya?"),
               ("No. They only use the public method. The formula is hidden inside, so it can change freely. That's the point of abstraction.",
                "Nggak. Mereka cuma make method public-nya. Rumusnya ketutup di dalem, jadi bebas diganti. Itu gunanya abstraksi."))),

    # 10.2
    dict(tag="WHAT", title=("10.2 Procedural vs object-oriented", "10.2 Prosedural vs berorientasi object"),
         body=("Procedural: data and methods are separate. You pass the data into the methods as arguments.\n"
               "Object-oriented: the data and the methods that work on it live together in one object.\n"
               "Example: instead of computing BMI inside main, make a BMI class (fields name, age, weight, height; "
               "methods getBMI(), getStatus()). Now any program can reuse it instead of copying code.",
               "Prosedural: data sama method-nya kepisah. Datanya lu oper ke method lewat argumen.\n"
               "Berorientasi object: data sama method yang ngolah data itu tinggal bareng di satu object.\n"
               "Contoh: daripada ngitung BMI di dalem main, bikin class BMI (field name, age, weight, height; "
               "method getBMI(), getStatus()). Sekarang program mana pun bisa make ulang, gak perlu copas kode."),
         code="""// procedural: the data travels into a method
double bmi = getBMI(weight, height);

// object-oriented: the object carries its own data
BMI bmi1 = new BMI("Kim Yang", 18, 145, 70);
System.out.println(bmi1.getName() + " " + bmi1.getBMI() + " " + bmi1.getStatus());""",
         qc=QC(("In OO programming, data and the methods that work on it are bundled into one ____.",
                "Di OOP, data sama method yang ngolah data itu dibungkus jadi satu ____."),
               (["object", "an object", "objects"], ["object", "objek", "sebuah object"]),
               ("What do you get from new BMI(…)? It has fields AND methods.",
                "new BMI(…) ngasih lu apa? Dia punya field DAN method."),
               ("Object. bmi1 holds its own name, weight and height, and also knows how to compute getBMI().",
                "Object. bmi1 nyimpen name, weight, height-nya sendiri, dan juga tau cara ngitung getBMI()."))),

    # 10.3
    dict(tag="WHAT", title=("10.3 Class relationships", "10.3 Hubungan antar class"),
         body=("Four ways classes relate:\n"
               "• association: an activity between two classes (a student TAKES a course)\n"
               "• aggregation: has-a, the part can live on its own (a student HAS an address)\n"
               "• composition: has-a, but the part can't exist without the whole (a house HAS rooms)\n"
               "• inheritance: is-a, written with extends (a student IS a person) → Chapter 11\n"
               "Aggregation and composition are both written as a field.",
               "Empat cara class saling nyambung:\n"
               "• association: ada kegiatan antara dua class (mahasiswa NGAMBIL mata kuliah)\n"
               "• aggregation: has-a, bagiannya bisa hidup sendiri (mahasiswa PUNYA alamat)\n"
               "• composition: has-a, tapi bagiannya gak bisa ada tanpa induknya (rumah PUNYA kamar)\n"
               "• inheritance: is-a, ditulis pake extends (mahasiswa ITU orang) → Bab 11\n"
               "Aggregation sama composition dua-duanya ditulis sebagai field."),
         code="""class Student {
  private Name name;            // has-a  (aggregation)
  private Address address;      // has-a  (aggregation)
}

class Person {
  private Person supervisor;    // a class can have a field of its OWN type
  private Person[] team;        // several of them? use an array or a list
}""",
         tests=[dict(classes="class Person {\n  String name;\n  Person supervisor;\n  Person(String n) { name = n; }\n}",
                     main='Person boss = new Person("Ana");\nPerson me = new Person("Budi");\nme.supervisor = boss;\n'
                          "System.out.println(me.supervisor.name);", expect="Ana\n")],
         explain=("⚠️ has-a → a field. is-a → extends. Many books call both aggregation and composition just \"composition\".",
                  "⚠️ has-a → field. is-a → extends. Banyak buku nyebut aggregation sama composition dua-duanya \"composition\" aja."),
         qc=QC(("A house has rooms, and a room can't exist without its house. Which relationship is that?",
                "Rumah punya kamar, dan kamar gak bisa ada tanpa rumahnya. Itu hubungan apa?"),
               (["composition"], ["composition", "komposisi"]),
               ("It's has-a, and the part dies with the whole. What's the stronger kind of aggregation called?",
                "Ini has-a, dan bagiannya ikut ilang kalau induknya ilang. Aggregation versi yang lebih kuat namanya apa?"),
               ("Composition: has-a where the part belongs to only one whole and can't live without it.",
                "Composition: has-a yang bagiannya cuma punya satu induk dan gak bisa hidup tanpa dia."))),

    # 10.4
    dict(tag="HOW", title=("10.4 Designing a stack: StackOfIntegers", "10.4 Ngedesain stack: StackOfIntegers"),
         body=("A stack is LIFO: last in, first out, like a pile of plates.\n"
               "• push(v): put on top\n"
               "• pop(): take the top off and return it\n"
               "• peek(): look at the top without removing it\n"
               "• empty(), getSize()\n"
               "Inside it's a private array plus a size. Users only see the methods, so the array could be swapped for a list later.",
               "Stack itu LIFO: last in, first out, kayak tumpukan piring.\n"
               "• push(v): taruh di atas\n"
               "• pop(): ambil yang paling atas, terus balikin nilainya\n"
               "• peek(): liat yang paling atas tanpa ngambil\n"
               "• empty(), getSize()\n"
               "Dalemnya array private plus size. User cuma liat method-nya, jadi array-nya bisa diganti list nanti."),
         code=STACK,
         trace=dict(
             code="StackOfIntegers s = new StackOfIntegers();\ns.push(10);\ns.push(20);\ns.push(30);\n"
                  "System.out.println(s.pop());\nSystem.out.println(s.peek());\nSystem.out.println(s.getSize());",
             steps=[(1, [["s", "[ ]  size 0"]], "", "An empty stack: the array is there, size is 0.",
                     "Stack kosong: array-nya ada, size-nya 0."),
                    (2, [["s", "[10]  size 1"]], "", "push puts 10 at elements[0], then size++.",
                     "push naruh 10 di elements[0], terus size++."),
                    (3, [["s", "[10, 20]  size 2"]], "", "20 goes on top of 10.", "20 ditaruh di atas 10."),
                    (4, [["s", "[10, 20, 30]  size 3"]], "", "30 is the top now.", "Sekarang 30 yang paling atas."),
                    (5, [["s", "[10, 20]  size 2"]], "30\n", "pop: --size, then return elements[2] = 30. Last in, first out.",
                     "pop: --size, terus balikin elements[2] = 30. Masuk terakhir, keluar duluan."),
                    (6, [["s", "[10, 20]  size 2"]], "30\n20\n", "peek shows the top (20) but leaves it there.",
                     "peek nunjukin yang paling atas (20) tapi gak diambil."),
                    (7, [["s", "[10, 20]  size 2"]], "30\n20\n2\n", "Two left, because peek didn't remove anything.",
                     "Sisa dua, soalnya peek gak ngambil apa-apa.")],
             test=dict(classes=STACK, main="StackOfIntegers s = new StackOfIntegers();\ns.push(10);\ns.push(20);\ns.push(30);\n"
                       "System.out.println(s.pop());\nSystem.out.println(s.peek());\nSystem.out.println(s.getSize());")),
         tests=[dict(classes=STACK, main="StackOfIntegers s = new StackOfIntegers();\nfor (int i = 0; i < 20; i++) s.push(i);\n"
                     'System.out.println(s.getSize() + " " + s.pop());', expect="20 19\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["4 2"],
               ("Draw the pile: 1, 2, 3, then pop takes one off, then 4 goes on. Now take two off the top.",
                "Gambar tumpukannya: 1, 2, 3, terus pop ngambil satu, terus 4 masuk. Sekarang ambil dua dari atas."),
               ("4 2. After push 1, 2, 3 and pop() the pile is [1, 2]. push(4) makes [1, 2, 4]. Then pop() gives 4, and the next pop() gives 2.",
                "4 2. Abis push 1, 2, 3 terus pop() tumpukannya [1, 2]. push(4) jadi [1, 2, 4]. Terus pop() ngasih 4, pop() berikutnya ngasih 2."),
               code="StackOfIntegers s = new StackOfIntegers();\ns.push(1); s.push(2); s.push(3);\ns.pop();\ns.push(4);\n"
                    'System.out.println(s.pop() + " " + s.pop());',
               test=dict(classes=STACK, main="StackOfIntegers s = new StackOfIntegers();\ns.push(1); s.push(2); s.push(3);\ns.pop();\n"
                         's.push(4);\nSystem.out.println(s.pop() + " " + s.pop());'))),

    # 10.5
    dict(tag="HOW", title=("10.5 Wrapper classes", "10.5 Wrapper class"),
         body=("int, double, char… are not objects. When you need an object, use the wrapper class:\n"
               "Byte, Short, Integer, Long, Float, Double, Character, Boolean.\n"
               "• parseInt / parseDouble: String → primitive\n"
               "• valueOf: int or String → wrapper object\n"
               "• intValue(), doubleValue()…: wrapper → primitive\n"
               "• compareTo gives -1 / 0 / 1, equals compares the values\n"
               "Wrapper objects are immutable and have no no-arg constructor.",
               "int, double, char… itu bukan object. Kalau lu butuh object, pake wrapper class-nya:\n"
               "Byte, Short, Integer, Long, Float, Double, Character, Boolean.\n"
               "• parseInt / parseDouble: String → primitif\n"
               "• valueOf: int atau String → object wrapper\n"
               "• intValue(), doubleValue()…: wrapper → primitif\n"
               "• compareTo ngasih -1 / 0 / 1, equals ngebandingin nilainya\n"
               "Object wrapper itu immutable dan gak punya constructor no-arg."),
         code="""int n = Integer.parseInt("123");        // 123 (int)
Integer a = Integer.valueOf("12");      // 12 (Integer object)
Double d = 5.9;
System.out.println(d.intValue());       // 5   (cut off, not rounded)
System.out.println(a.compareTo(7));     // 1   (12 is bigger)
System.out.println(Integer.MAX_VALUE);  // 2147483647
System.out.println(Double.MIN_VALUE);   // 4.9E-324  (smallest POSITIVE!)
Integer.parseInt("12a");                // NumberFormatException""",
         tests=[dict(main='int n = Integer.parseInt("123");\nInteger a = Integer.valueOf("12");\nDouble d = 5.9;\n'
                          "System.out.println(n);\nSystem.out.println(d.intValue());\nSystem.out.println(a.compareTo(7));\n"
                          "System.out.println(Integer.MAX_VALUE);\nSystem.out.println(Double.MIN_VALUE);\nSystem.out.println(Integer.MIN_VALUE);",
                     expect="123\n5\n1\n2147483647\n4.9E-324\n-2147483648\n"),
                dict(main='Integer.parseInt("12a");', expect="EXC:NumberFormatException"),
                dict(main="Integer x = new Integer();", expect="COMPILE_ERROR")],
         explain=("⚠️ MIN_VALUE trap: Integer.MIN_VALUE is the most NEGATIVE int, but Double.MIN_VALUE / Float.MIN_VALUE is the smallest POSITIVE number.\n"
                  "⚠️ new Integer(5) is old (deprecated). Use Integer.valueOf(5).",
                  "⚠️ Jebakan MIN_VALUE: Integer.MIN_VALUE itu int paling NEGATIF, tapi Double.MIN_VALUE / Float.MIN_VALUE itu angka POSITIF paling kecil.\n"
                  "⚠️ new Integer(5) udah jadul (deprecated). Pake Integer.valueOf(5)."),
         qc=QC(("What does this print? (2 lines)", "Ini nge-print apa? (2 baris)"),
               ["123\n15"],
               ("Line 1 is String + int. Line 2 turns the String into an int first. What does + do in each case?",
                "Baris 1 itu String + int. Baris 2 ngubah String-nya jadi int dulu. + ngapain di masing-masing?"),
               ("123, then 15. \"12\" + 3 glues text, so 123. parseInt(\"12\") is the number 12, so 12 + 3 = 15.",
                "123, terus 15. \"12\" + 3 itu nyambung teks, jadi 123. parseInt(\"12\") itu angka 12, jadi 12 + 3 = 15."),
               code='String s = "12";\nSystem.out.println(s + 3);\nSystem.out.println(Integer.parseInt(s) + 3);',
               test=dict(main='String s = "12";\nSystem.out.println(s + 3);\nSystem.out.println(Integer.parseInt(s) + 3);'))),

    # 10.6
    dict(tag="HOW", title=("10.6 Autoboxing and unboxing", "10.6 Autoboxing sama unboxing"),
         body=("Java converts by itself:\n"
               "• boxing: primitive → wrapper (Integer x = 5;)\n"
               "• unboxing: wrapper → primitive (int y = x;)\n"
               "It happens wherever it's needed, even in math: intArray[0] + intArray[1] unboxes both.\n"
               "Boxing only goes to the MATCHING wrapper: an int becomes an Integer, never a Double.",
               "Java ngubahnya sendiri:\n"
               "• boxing: primitif → wrapper (Integer x = 5;)\n"
               "• unboxing: wrapper → primitif (int y = x;)\n"
               "Kejadiannya di mana pun dibutuhin, termasuk pas ngitung: intArray[0] + intArray[1] dua-duanya di-unbox.\n"
               "Boxing cuma ke wrapper yang COCOK: int jadi Integer, gak pernah jadi Double."),
         code="""Integer[] intArray = {1, 2, 3};          // boxing ×3
System.out.println(intArray[0] + intArray[1] + intArray[2]);   // 6 (unboxing)

Double d1 = 5.0;     // ✅ double → Double
Double d2 = 5;       // ❌ compile error: int can't box into Double

Integer i = null;
int j = i;           // 💥 NullPointerException (unboxing null)""",
         tests=[dict(main="Integer[] intArray = {1, 2, 3};\nSystem.out.println(intArray[0] + intArray[1] + intArray[2]);", expect="6\n"),
                dict(main="Double d2 = 5;", expect="COMPILE_ERROR"),
                dict(main="Integer i = null;\nint j = i;", expect="EXC:NullPointerException")],
         qc=QC(("Integer i = null;  int j = i;   Which exception happens when it runs?",
                "Integer i = null;  int j = i;   Pas jalan, exception apa yang muncul?"),
               ["NullPointerException", "NPE", "java.lang.NullPointerException"],
               ("int j = i needs the number inside i. Is there an object to take it from?",
                "int j = i butuh angka di dalem i. Ada object-nya gak buat diambil angkanya?"),
               ("NullPointerException. Unboxing calls i.intValue() behind the scenes, and i is null.",
                "NullPointerException. Unboxing diem-diem manggil i.intValue(), padahal i itu null."))),

    dict(tag="REMEMBER", title=("10.6 == on wrappers", "10.6 == di wrapper"),
         body=("A wrapper is an object, so == asks \"same object?\", not \"same number?\".\n"
               "Java keeps ready-made Integer objects for -128…127, so small numbers happen to be the same object. "
               "Bigger ones are new objects each time.\n"
               "Compare wrapper values with equals. And Integer.equals(Long) is always false: different types.",
               "Wrapper itu object, jadi == nanya \"object-nya sama?\", bukan \"angkanya sama?\".\n"
               "Java nyiapin object Integer buat -128…127, jadi angka kecil kebetulan object-nya sama. "
               "Angka yang lebih gede jadi object baru tiap kali.\n"
               "Bandingin nilai wrapper pake equals. Terus Integer.equals(Long) selalu false: tipenya beda."),
         code="""Integer a = 127, b = 127;
System.out.println(a == b);           // true  (cached, same object)
Integer c = 1000, d = 1000;
System.out.println(c == d);           // false (two objects)
System.out.println(c.equals(d));      // true  (same value)
System.out.println(Integer.valueOf(1).equals(Long.valueOf(1)));   // false""",
         tests=[dict(main="Integer a = 127, b = 127;\nSystem.out.println(a == b);\nInteger c = 1000, d = 1000;\n"
                          "System.out.println(c == d);\nSystem.out.println(c.equals(d));\n"
                          "System.out.println(Integer.valueOf(1).equals(Long.valueOf(1)));",
                     expect="true\nfalse\ntrue\nfalse\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["false"],
               ("Is 128 inside the cached range -128…127? If not, are a and b one object or two?",
                "128 masuk range cache -128…127 gak? Kalau nggak, a sama b itu satu object atau dua?"),
               ("false. 128 is just outside the cache, so a and b are two different Integer objects. a.equals(b) would be true.",
                "false. 128 pas di luar cache, jadi a sama b dua object Integer yang beda. a.equals(b) bakal true."),
               code="Integer a = 128, b = 128;\nSystem.out.println(a == b);",
               test=dict(main="Integer a = 128, b = 128;\nSystem.out.println(a == b);"))),

    # 10.7
    dict(tag="HOW", title=("10.7 BigInteger", "10.7 BigInteger"),
         body=("long stops at 9223372036854775807. Past that it overflows (wraps around) without any error.\n"
               "java.math.BigInteger holds integers of any size. Make it from a String, then use methods, not + - * /:\n"
               "add, subtract, multiply, divide, mod, pow, compareTo. Constants: BigInteger.ZERO, ONE, TEN.\n"
               "It's immutable: add() returns a NEW BigInteger. Write a = a.add(b), or the result is thrown away.",
               "long mentok di 9223372036854775807. Lewat dari itu dia overflow (muter balik) tanpa error.\n"
               "java.math.BigInteger bisa nyimpen bilangan bulat segede apa pun. Bikin dari String, terus pake method, bukan + - * /:\n"
               "add, subtract, multiply, divide, mod, pow, compareTo. Konstanta: BigInteger.ZERO, ONE, TEN.\n"
               "Dia immutable: add() ngasih BigInteger BARU. Tulis a = a.add(b), kalau nggak hasilnya kebuang."),
         code="""import java.math.*;

long big = Long.MAX_VALUE;
System.out.println(big * 2);              // -2  (overflow!)

BigInteger a = new BigInteger("9223372036854775807");
System.out.println(a.multiply(new BigInteger("2")));   // 18446744073709551614
a.add(BigInteger.ONE);                    // result thrown away
System.out.println(a);                    // 9223372036854775807 (unchanged)""",
         tests=[dict(imports=MATH, main='long big = Long.MAX_VALUE;\nSystem.out.println(big * 2);\n'
                     'BigInteger a = new BigInteger("9223372036854775807");\nSystem.out.println(a.multiply(new BigInteger("2")));\n'
                     "a.add(BigInteger.ONE);\nSystem.out.println(a);",
                     expect="-2\n18446744073709551614\n9223372036854775807\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["5"],
               ("BigInteger is immutable. Did anyone store what a.add(…) returned?",
                "BigInteger itu immutable. Ada yang nyimpen hasil a.add(…) gak?"),
               ("5. a.add(BigInteger.ONE) makes a new BigInteger 6, but nobody keeps it. Fix: a = a.add(BigInteger.ONE).",
                "5. a.add(BigInteger.ONE) bikin BigInteger baru 6, tapi gak disimpen siapa-siapa. Benerinnya: a = a.add(BigInteger.ONE)."),
               code='BigInteger a = new BigInteger("5");\na.add(BigInteger.ONE);\nSystem.out.println(a);',
               test=dict(imports=MATH, main='BigInteger a = new BigInteger("5");\na.add(BigInteger.ONE);\nSystem.out.println(a);'))),

    dict(tag="REMEMBER", title=("10.7 BigDecimal: exact decimals", "10.7 BigDecimal: desimal yang pas"),
         body=("double can't store 0.1 exactly, so 0.1 + 0.2 gives 0.30000000000000004.\n"
               "BigDecimal is exact, as long as you build it from a String: new BigDecimal(\"0.1\").\n"
               "divide() needs care: 1 ÷ 3 never ends, so plain x.divide(y) throws ArithmeticException. "
               "Give a scale and a rounding mode: x.divide(y, 20, RoundingMode.UP).",
               "double gak bisa nyimpen 0.1 dengan pas, makanya 0.1 + 0.2 jadi 0.30000000000000004.\n"
               "BigDecimal itu pas, asal bikinnya dari String: new BigDecimal(\"0.1\").\n"
               "divide() hati-hati: 1 ÷ 3 gak ada abisnya, jadi x.divide(y) polos bakal ngelempar ArithmeticException. "
               "Kasih skala sama cara pembulatannya: x.divide(y, 20, RoundingMode.UP)."),
         code="""System.out.println(0.1 + 0.2);                       // 0.30000000000000004
BigDecimal p = new BigDecimal("0.1"), q = new BigDecimal("0.2");
System.out.println(p.add(q));                         // 0.3

BigDecimal x = new BigDecimal("1"), y = new BigDecimal("3");
System.out.println(x.divide(y, 20, RoundingMode.UP)); // 0.33333333333333333334
x.divide(y);                                          // 💥 ArithmeticException""",
         tests=[dict(imports=MATH, main='System.out.println(0.1 + 0.2);\nBigDecimal p = new BigDecimal("0.1"), q = new BigDecimal("0.2");\n'
                     'System.out.println(p.add(q));\nBigDecimal x = new BigDecimal("1"), y = new BigDecimal("3");\n'
                     "System.out.println(x.divide(y, 20, RoundingMode.UP));",
                     expect="0.30000000000000004\n0.3\n0.33333333333333333334\n"),
                dict(imports=MATH, main='new BigDecimal("1").divide(new BigDecimal("3"));', expect="EXC:ArithmeticException"),
                dict(imports=MATH, main="System.out.println(new BigDecimal(0.1));",
                     expect="0.1000000000000000055511151231257827021181583404541015625\n")],
         explain=("⚠️ new BigDecimal(0.1) (a double, no quotes) is already wrong: it prints 0.1000000000000000055511151231257827021181583404541015625.",
                  "⚠️ new BigDecimal(0.1) (double, tanpa tanda kutip) udah salah dari awal: dia nge-print 0.1000000000000000055511151231257827021181583404541015625."),
         qc=QC(("new BigDecimal(\"1\").divide(new BigDecimal(\"3\"))   Which exception does this throw?",
                "new BigDecimal(\"1\").divide(new BigDecimal(\"3\"))   Ini ngelempar exception apa?"),
               ["ArithmeticException", "java.lang.ArithmeticException"],
               ("1 ÷ 3 = 0.333… forever, and BigDecimal must be exact. It's a math problem, so the exception is named after…?",
                "1 ÷ 3 = 0.333… gak abis-abis, padahal BigDecimal harus pas. Ini masalah hitungan, jadi exception-nya dinamain…?"),
               ("ArithmeticException. With no scale, an endless decimal can't be stored exactly. Use divide(y, scale, RoundingMode).",
                "ArithmeticException. Tanpa skala, desimal yang gak abis-abis gak bisa disimpen pas. Pake divide(y, skala, RoundingMode)."))),

    # 10.8
    dict(tag="WHAT", title=("10.8 Strings are immutable", "10.8 String itu immutable"), practice="II-3",
         body=("A String's contents can never change. s = \"HTML\" doesn't change the old \"Java\" object: "
               "it makes s point to a different String.\n"
               "Every method that seems to change a String (toUpperCase, replace, trim, concat…) returns a NEW String. "
               "If you don't store it, nothing happens.",
               "Isi String gak bisa diubah. s = \"HTML\" gak ngubah object \"Java\" yang lama: "
               "dia cuma bikin s nunjuk ke String lain.\n"
               "Semua method yang keliatannya ngubah String (toUpperCase, replace, trim, concat…) ngasih String BARU. "
               "Kalau gak lu simpen, gak ada yang berubah."),
         trace=dict(
             code='String s = "java";\ns.toUpperCase();\nSystem.out.println(s);\ns = s.toUpperCase();\nSystem.out.println(s);',
             steps=[(1, [["s", '→ "java"']], "", "s points to a String object \"java\".", "s nunjuk ke object String \"java\"."),
                    (2, [["s", '→ "java"']], "", "toUpperCase() builds a new \"JAVA\"… and nobody keeps it. \"java\" itself can't change.",
                     "toUpperCase() bikin \"JAVA\" baru… terus gak disimpen siapa-siapa. \"java\"-nya sendiri gak bisa berubah."),
                    (3, [["s", '→ "java"']], "java\n", "So s still prints java.", "Jadi s masih nge-print java."),
                    (4, [["s", '→ "JAVA"']], "java\n", "This time the new String is stored: s now points to \"JAVA\".",
                     "Kali ini String barunya disimpen: s sekarang nunjuk ke \"JAVA\"."),
                    (5, [["s", '→ "JAVA"']], "java\nJAVA\n", "The old \"java\" was never changed. s just moved.",
                     "\"java\" yang lama gak pernah diubah. s-nya aja yang pindah.")],
             test=dict(main='String s = "java";\ns.toUpperCase();\nSystem.out.println(s);\ns = s.toUpperCase();\nSystem.out.println(s);')),
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["Hi"],
               ("concat returns a new String. Was it stored back into s?", "concat ngasih String baru. Disimpen balik ke s gak?"),
               ("Hi. s.concat(\"!\") makes \"Hi!\" but it's thrown away. s = s.concat(\"!\") would print Hi!.",
                "Hi. s.concat(\"!\") bikin \"Hi!\" tapi kebuang. s = s.concat(\"!\") baru nge-print Hi!."),
               code='String s = "Hi";\ns.concat("!");\nSystem.out.println(s);',
               test=dict(main='String s = "Hi";\ns.concat("!");\nSystem.out.println(s);'))),

    dict(tag="REMEMBER", title=("10.8 The string pool and ==", "10.8 String pool sama =="), practice="II-3, II-4",
         body=("String literals with the same text share ONE object (the string pool, \"interned\" strings).\n"
               "new String(…) always makes a new object. A String built while the program runs (b + \"va\") is also a new object.\n"
               "So == on Strings is a lottery. Compare text with equals (or equalsIgnoreCase, compareTo).",
               "Literal String yang teksnya sama make SATU object bareng (string pool, string \"interned\").\n"
               "new String(…) selalu bikin object baru. String yang dirakit pas program jalan (b + \"va\") juga object baru.\n"
               "Jadi == di String itu untung-untungan. Bandingin teks pake equals (atau equalsIgnoreCase, compareTo)."),
         code="""String s1 = "Welcome to Java";
String s2 = new String("Welcome to Java");
String s3 = "Welcome to Java";
System.out.println(s1 == s2);        // false (s2 is a new object)
System.out.println(s1 == s3);        // true  (same pooled literal)
System.out.println(s1.equals(s2));   // true  (same text)

     pool: [ "Welcome to Java" ] ←── s1, s3
     heap: [ "Welcome to Java" ] ←── s2""",
         tests=[dict(main='String s1 = "Welcome to Java";\nString s2 = new String("Welcome to Java");\nString s3 = "Welcome to Java";\n'
                          "System.out.println(s1 == s2);\nSystem.out.println(s1 == s3);\nSystem.out.println(s1.equals(s2));",
                     expect="false\ntrue\ntrue\n"),
                dict(main='String a = "Java";\nSystem.out.println(a == "Ja" + "va");', expect="true\n")],
         explain=("⚠️ \"Ja\" + \"va\" (two literals) is joined by the COMPILER, so it IS the pooled \"Java\" and == is true. "
                  "With a variable (b + \"va\") it's joined at run time: a new object.",
                  "⚠️ \"Ja\" + \"va\" (dua literal) disambung sama COMPILER, jadi dia \"Java\" yang di pool dan == hasilnya true. "
                  "Kalau ada variabelnya (b + \"va\"), disambung pas jalan: object baru."),
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["false"],
               ("c is glued together while the program runs, from a variable. Does that land in the pool, or make a new object?",
                "c dirakit pas program jalan, dari variabel. Itu masuk pool, atau bikin object baru?"),
               ("false. b + \"va\" is built at run time, so c is a new object, not the pooled \"Java\". a.equals(c) is true.",
                "false. b + \"va\" dirakit pas jalan, jadi c object baru, bukan \"Java\" yang di pool. a.equals(c) hasilnya true."),
               code='String a = "Java";\nString b = "Ja";\nString c = b + "va";\nSystem.out.println(a == c);',
               test=dict(main='String a = "Java";\nString b = "Ja";\nString c = b + "va";\nSystem.out.println(a == c);'))),

    dict(tag="REMEMBER", title=("10.8 + goes left to right", "10.8 + jalan dari kiri ke kanan"), practice="I-27, I-33",
         body=("+ is done from left to right. As long as both sides are numbers, it adds. "
               "From the first String on, everything after it is glued as text.\n"
               "Primitives become text, and null becomes the text null.",
               "+ dikerjain dari kiri ke kanan. Selama dua sisinya angka, dia nambah. "
               "Begitu ketemu String pertama, semua yang di belakangnya disambung jadi teks.\n"
               "Primitif jadi teks, dan null jadi teks null."),
         code="""System.out.println("1" + 2 + 3);    // 123   ("1"+2 = "12", then "12"+3)
System.out.println(1 + 2 + "3");    // 33    (1+2 = 3 first, then 3+"3")
System.out.println("" + 'a' + 'b'); // ab
System.out.println('a' + 'b');      // 195   (char + char = int!)
String n = null;
System.out.println("x" + n);        // xnull""",
         tests=[dict(main='System.out.println("1" + 2 + 3);\nSystem.out.println(1 + 2 + "3");\nSystem.out.println("" + \'a\' + \'b\');\n'
                          "System.out.println('a' + 'b');\nString n = null;\nSystem.out.println(\"x\" + n);",
                     expect="123\n33\nab\n195\nxnull\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["3345"],
               ("Go one + at a time from the left. 1 + 2 is still number + number. When does it turn into text?",
                "Kerjain satu-satu + dari kiri. 1 + 2 masih angka + angka. Kapan dia berubah jadi teks?"),
               ("3345. 1 + 2 = 3, then 3 + \"3\" = \"33\", then \"33\" + 4 = \"334\", then + 5 = \"3345\".",
                "3345. 1 + 2 = 3, terus 3 + \"3\" = \"33\", terus \"33\" + 4 = \"334\", terus + 5 = \"3345\"."),
               code='System.out.println(1 + 2 + "3" + 4 + 5);',
               test=dict(main='System.out.println(1 + 2 + "3" + 4 + 5);'))),

    # 10.9
    dict(tag="HOW", title=("10.9 String methods", "10.9 Method String"), practice="I-5, I-26",
         body=("The ones the exam uses (index starts at 0):\n"
               "• length(), charAt(i): out of range → StringIndexOutOfBoundsException\n"
               "• substring(b): from b to the end. substring(b, e): from b to e-1 (e is NOT included)\n"
               "• indexOf(x), indexOf(x, from), lastIndexOf(x): the position, or -1 if not found\n"
               "• equals, equalsIgnoreCase, compareTo (<0, 0, >0)\n"
               "• trim(), toUpperCase(), toLowerCase(), String.valueOf(…)",
               "Yang dipake di ujian (index mulai dari 0):\n"
               "• length(), charAt(i): di luar range → StringIndexOutOfBoundsException\n"
               "• substring(b): dari b sampe akhir. substring(b, e): dari b sampe e-1 (e GAK ikut)\n"
               "• indexOf(x), indexOf(x, from), lastIndexOf(x): posisinya, atau -1 kalau gak ketemu\n"
               "• equals, equalsIgnoreCase, compareTo (<0, 0, >0)\n"
               "• trim(), toUpperCase(), toLowerCase(), String.valueOf(…)"),
         code="""        W  e  l  c  o  m  e
index:  0  1  2  3  4  5  6

"Welcome".length()          // 7
"Welcome".substring(3)      // "come"
"Welcome".substring(3, 5)   // "co"   (3 and 4, not 5)
"Welcome".indexOf('e')      // 1
"Welcome".lastIndexOf('e')  // 6
"Welcome".indexOf("z")      // -1
"Java".charAt(1) + "Java".charAt(2)   // 215 (char + char = int, not "av")""",
         tests=[dict(main='System.out.println("Welcome".length());\nSystem.out.println("Welcome".substring(3));\n'
                          'System.out.println("Welcome".substring(3, 5));\nSystem.out.println("Welcome".indexOf(\'e\'));\n'
                          'System.out.println("Welcome".lastIndexOf(\'e\'));\nSystem.out.println("Welcome".indexOf("z"));\n'
                          'System.out.println("Java".charAt(1) + "Java".charAt(2));',
                     expect="7\ncome\nco\n1\n6\n-1\n215\n"),
                dict(main='"Java".charAt(4);', expect="EXC:StringIndexOutOfBoundsException")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["co6"],
               ("Use the index row: substring(3, 5) takes index 3 and 4. indexOf(\"e\", 2) starts looking at index 2. Then glue them.",
                "Pake baris index-nya: substring(3, 5) ngambil index 3 sama 4. indexOf(\"e\", 2) mulai nyari dari index 2. Terus sambung."),
               ("co6. substring(3, 5) = \"co\". Searching for \"e\" from index 2 skips the e at 1 and finds the one at 6.",
                "co6. substring(3, 5) = \"co\". Nyari \"e\" mulai index 2 ngelewatin e di 1, terus ketemu yang di 6."),
               code='System.out.println("Welcome".substring(3, 5) + "Welcome".indexOf("e", 2));',
               test=dict(main='System.out.println("Welcome".substring(3, 5) + "Welcome".indexOf("e", 2));'))),

    dict(tag="HOW", title=("10.9 replace and split", "10.9 replace sama split"), practice="III-3",
         body=("• replace(old, new): replaces EVERY match (works with a char or a String)\n"
               "• replaceFirst(old, new): only the first match\n"
               "• split(sep): cuts the String into an array of pieces\n"
               "An empty piece in the middle (\"a,,c\") is kept as \"\". Empty pieces at the END are dropped.",
               "• replace(lama, baru): ganti SEMUA yang cocok (bisa pake char atau String)\n"
               "• replaceFirst(lama, baru): cuma yang pertama\n"
               "• split(pemisah): motong String jadi array potongan\n"
               "Potongan kosong di tengah (\"a,,c\") tetep ada sebagai \"\". Potongan kosong di AKHIR dibuang."),
         code=""""Welcome".replace('e', 'A')        // WAlcomA
"Welcome".replaceFirst("e", "AB")  // WABlcome
"Welcome".replace("el", "AB")      // WABcome

String[] t = "Java#HTML#Perl".split("#");   // {"Java", "HTML", "Perl"}
"a,b,,c".split(",").length         // 4  {"a", "b", "", "c"}
"a,b,,".split(",").length          // 2  {"a", "b"}  (trailing "" dropped)""",
         tests=[dict(main='System.out.println("Welcome".replace(\'e\', \'A\'));\nSystem.out.println("Welcome".replaceFirst("e", "AB"));\n'
                          'System.out.println("Welcome".replace("el", "AB"));\nSystem.out.println("Java#HTML#Perl".split("#").length);\n'
                          'System.out.println("a,b,,c".split(",").length);\nSystem.out.println("a,b,,".split(",").length);',
                     expect="WAlcomA\nWABlcome\nWABcome\n3\n4\n2\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["4 0"],
               ("Write the pieces between the commas: a | b | ? | c. What's between the two commas in a row?",
                "Tulis potongan di antara komanya: a | b | ? | c. Di antara dua koma yang nempel itu ada apa?"),
               ("4 0. The pieces are \"a\", \"b\", \"\", \"c\". t[2] is the empty String, so its length is 0.",
                "4 0. Potongannya \"a\", \"b\", \"\", \"c\". t[2] itu String kosong, jadi panjangnya 0."),
               code='String[] t = "a,b,,c".split(",");\nSystem.out.println(t.length + " " + t[2].length());',
               test=dict(main='String[] t = "a,b,,c".split(",");\nSystem.out.println(t.length + " " + t[2].length());'))),

    dict(tag="HOW", title=("10.9 Regular expressions", "10.9 Regular expression"),
         body=("matches, replaceAll, replaceFirst and split take a pattern (regex), not just plain text.\n"
               "• . any character   • * zero or more   • + one or more\n"
               "• [abc] one of these   • [^abc] anything else   • \\d a digit   • \\s whitespace\n"
               "matches() checks the WHOLE String. In Java source the backslash is written twice: \"\\\\d\".",
               "matches, replaceAll, replaceFirst sama split nerima pola (regex), bukan cuma teks biasa.\n"
               "• . karakter apa aja   • * nol atau lebih   • + satu atau lebih\n"
               "• [abc] salah satu ini   • [^abc] selain itu   • \\d angka   • \\s spasi/whitespace\n"
               "matches() ngecek String-nya SECARA UTUH. Di kode Java, backslash ditulis dua kali: \"\\\\d\"."),
         code=r'''"Java is fun".matches("Java.*")        // true  (the whole String fits)
"Java is fun".matches("Java")          // false (only the start fits)
"a+b$#c".replaceAll("[$+#]", "NNN")    // aNNNbNNNNNNc
"a  b   c".split("\\s+").length        // 3
"440-02-4534".matches("\\d{3}-\\d{2}-\\d{4}")   // true''',
         tests=[dict(main=r'''System.out.println("Java is fun".matches("Java.*"));
System.out.println("Java is fun".matches("Java"));
System.out.println("a+b$#c".replaceAll("[$+#]", "NNN"));
System.out.println("a  b   c".split("\\s+").length);
System.out.println("440-02-4534".matches("\\d{3}-\\d{2}-\\d{4}"));''',
                     expect="true\nfalse\naNNNbNNNNNNc\n3\ntrue\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["a#b#c"],
               ("\\d+ means one or more digits IN A ROW. How many runs of digits are there: 1, 22…?",
                "\\d+ artinya satu atau lebih angka YANG NEMPEL. Ada berapa kelompok angka: 1, 22…?"),
               ("a#b#c. \"1\" is one run and \"22\" is one run (+ takes as many digits as it can), so each becomes one #.",
                "a#b#c. \"1\" itu satu kelompok dan \"22\" satu kelompok (+ ngambil angka sebanyak mungkin), jadi masing-masing jadi satu #."),
               code=r'System.out.println("a1b22c".replaceAll("\\d+", "#"));',
               test=dict(main=r'System.out.println("a1b22c".replaceAll("\\d+", "#"));'))),

    # 10.10
    dict(tag="HOW", title=("10.10 StringBuilder", "10.10 StringBuilder"),
         body=("StringBuilder is a String you CAN change. Its methods change the same object, no new copies, "
               "so it's faster when text changes a lot (in loops).\n"
               "append, insert(i, x), delete(b, e) (e not included), deleteCharAt, replace(b, e, s), reverse, setCharAt, "
               "length, charAt, toString.\n"
               "StringBuffer is the same, but its methods are synchronized (safe for threads, a bit slower).",
               "StringBuilder itu String yang BISA diubah. Method-nya ngubah object yang sama, gak bikin salinan baru, "
               "jadi lebih cepet kalau teksnya sering berubah (di loop).\n"
               "append, insert(i, x), delete(b, e) (e gak ikut), deleteCharAt, replace(b, e, s), reverse, setCharAt, "
               "length, charAt, toString.\n"
               "StringBuffer sama aja, tapi method-nya synchronized (aman buat thread, agak lebih lambat)."),
         trace=dict(
             code='StringBuilder sb = new StringBuilder("Java");\nsb.append("!");\nsb.insert(0, "Hi ");\nsb.delete(0, 3);\n'
                  "sb.reverse();\nSystem.out.println(sb);",
             steps=[(1, [["sb", '→ "Java"']], "", "One StringBuilder object.", "Satu object StringBuilder."),
                    (2, [["sb", '→ "Java!"']], "", "append adds at the end of THE SAME object. No assignment needed.",
                     "append nambah di akhir object YANG SAMA. Gak perlu di-assign."),
                    (3, [["sb", '→ "Hi Java!"']], "", "insert(0, …) puts text before index 0.", "insert(0, …) nyelipin teks sebelum index 0."),
                    (4, [["sb", '→ "Java!"']], "", "delete(0, 3) removes index 0, 1, 2 (\"Hi \"). 3 is not included.",
                     "delete(0, 3) ngapus index 0, 1, 2 (\"Hi \"). 3 gak ikut."),
                    (5, [["sb", '→ "!avaJ"']], "", "reverse flips it in place.", "reverse ngebalik urutannya di tempat."),
                    (6, [["sb", '→ "!avaJ"']], "!avaJ\n", "println calls sb.toString().", "println manggil sb.toString().")],
             test=dict(main='StringBuilder sb = new StringBuilder("Java");\nsb.append("!");\nsb.insert(0, "Hi ");\nsb.delete(0, 3);\n'
                            "sb.reverse();\nSystem.out.println(sb);")),
         explain=("⚠️ Palindrome check: new StringBuilder(s).reverse().toString().equals(s).",
                  "⚠️ Cek palindrom: new StringBuilder(s).reverse().toString().equals(s)."),
         tests=[dict(main='String s = "level";\nSystem.out.println(new StringBuilder(s).reverse().toString().equals(s));', expect="true\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["dcba"],
               ("append returns the same builder, so .reverse() works on \"abcd\". Did sb change?",
                "append ngebalikin builder yang sama, jadi .reverse() jalan di \"abcd\". sb-nya berubah gak?"),
               ("dcba. append(\"d\") makes \"abcd\", reverse() flips it, both on the same object. Methods can be chained.",
                "dcba. append(\"d\") jadi \"abcd\", reverse() dibalik, dua-duanya di object yang sama. Method-nya bisa dirangkai."),
               code='StringBuilder sb = new StringBuilder("abc");\nsb.append("d").reverse();\nSystem.out.println(sb);',
               test=dict(main='StringBuilder sb = new StringBuilder("abc");\nsb.append("d").reverse();\nSystem.out.println(sb);'))),

    dict(tag="REMEMBER", title=("10.10 StringBuilder traps", "10.10 Jebakan StringBuilder"),
         body=("• StringBuilder does NOT override equals, so equals compares addresses like ==. "
               "Compare the text with a.toString().equals(b.toString()).\n"
               "• It's a mutable object: if a method gets it as a parameter and appends, the caller sees the change. "
               "A String parameter can't be changed like that.",
               "• StringBuilder GAK nge-override equals, jadi equals ngebandingin alamat kayak ==. "
               "Bandingin teksnya pake a.toString().equals(b.toString()).\n"
               "• Dia object yang bisa diubah: kalau method nerima dia sebagai parameter terus nge-append, si pemanggil ikut ngeliat. "
               "Parameter String gak bisa diubah kayak gitu."),
         code="""StringBuilder a = new StringBuilder("x");
StringBuilder b = new StringBuilder("x");
System.out.println(a.equals(b));                         // false
System.out.println(a.toString().equals(b.toString()));   // true""",
         tests=[dict(main='StringBuilder a = new StringBuilder("x");\nStringBuilder b = new StringBuilder("x");\n'
                          "System.out.println(a.equals(b));\nSystem.out.println(a.toString().equals(b.toString()));",
                     expect="false\ntrue\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["hi hi!"],
               ("s += \"!\" makes a new String for the LOCAL s only. b.append changes the object itself. Which one does main see?",
                "s += \"!\" bikin String baru buat s LOKAL doang. b.append ngubah object-nya langsung. main ngeliat yang mana?"),
               ("hi hi!. The String can't change, so main's s is still \"hi\". The StringBuilder is the same object main has, so it got the \"!\".",
                "hi hi!. String-nya gak bisa berubah, jadi s punya main tetep \"hi\". StringBuilder-nya object yang sama kayak punya main, jadi dapet \"!\"-nya."),
               code='static void f(String s, StringBuilder b) {\n  s += "!";\n  b.append("!");\n}\n\nString s = "hi";\n'
                    'StringBuilder b = new StringBuilder("hi");\nf(s, b);\nSystem.out.println(s + " " + b);',
               test=dict(extra='static void f(String s, StringBuilder b) {\n  s += "!";\n  b.append("!");\n}',
                         main='String s = "hi";\nStringBuilder b = new StringBuilder("hi");\nf(s, b);\nSystem.out.println(s + " " + b);'))),
]
