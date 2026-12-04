r"""Chapter 13 · Abstract Classes and Interfaces, as a tutor-style deck (Indonesian). Built by make_learn.py."""
from blocks import *  # noqa: F401,F403

CHAPTER = 13
TITLE = "Abstract Classes and Interfaces"
SUB = "Class yang setengah jadi, dan kontrak yang bisa dipakai class mana aja"

BENTUK = """abstract class Bentuk {
  private String warna = "putih";
  public String getWarna() { return warna; }
  public abstract double getLuas();          // gak ada badan
  public boolean lebihBesar(Bentuk lain) {
    return getLuas() > lain.getLuas();       // dipakai walaupun belum ada isinya
  }
}
class Lingkaran extends Bentuk {
  private double r;
  Lingkaran(double r) { this.r = r; }
  public double getLuas() { return Math.PI * r * r; }
}
class Persegi extends Bentuk {
  private double s;
  Persegi(double s) { this.s = s; }
  public double getLuas() { return s * s; }
}"""

TERBANG = """interface BisaTerbang {
  String terbang();
}
class Hewan { }
class Burung extends Hewan implements BisaTerbang {
  public String terbang() { return "kepak sayap"; }
}
class Pesawat implements BisaTerbang {
  public String terbang() { return "nyalain mesin jet"; }
}"""

MHS = """class Mahasiswa implements Comparable<Mahasiswa> {
  String nama; double ipk;
  Mahasiswa(String n, double i) { nama = n; ipk = i; }
  @Override public int compareTo(Mahasiswa o) {
    if (ipk > o.ipk) return 1;
    else if (ipk < o.ipk) return -1;
    else return 0;
  }
  @Override public String toString() { return nama + "(" + ipk + ")"; }
}"""

KELAS_SHALLOW = """class Kelas implements Cloneable {
  String nama; int[] nilai;
  Kelas(String n, int[] v) { nama = n; nilai = v; }
  @Override public Kelas clone() {
    try {
      return (Kelas) super.clone();        // salin field apa adanya
    } catch (CloneNotSupportedException e) { return null; }
  }
}"""

KELAS_DEEP = """class Kelas implements Cloneable {
  String nama; int[] nilai;
  Kelas(String n, int[] v) { nama = n; nilai = v; }
  @Override public Kelas clone() {
    try {
      Kelas k = (Kelas) super.clone();
      k.nilai = nilai.clone();             // array-nya disalin juga
      return k;
    } catch (CloneNotSupportedException e) { return null; }
  }
}"""

CLONE_MAIN = """Kelas a = new Kelas("A", new int[]{80, 90});
Kelas b = a.clone();
b.nilai[0] = 0;
System.out.println(a == b);
System.out.println(a.nilai == b.nilai);
System.out.println(a.nilai[0]);"""

RASIONAL = """class Rasional implements Comparable<Rasional> {
  private long a, b;                       // artinya a/b, b selalu positif
  Rasional(long a, long b) {
    long g = gcd(Math.abs(a), Math.abs(b));
    this.a = (b > 0 ? 1 : -1) * a / g;
    this.b = Math.abs(b) / g;
  }
  static long gcd(long x, long y) { return y == 0 ? x : gcd(y, x % y); }
  Rasional tambah(Rasional o) { return new Rasional(a * o.b + b * o.a, b * o.b); }
  @Override public int compareTo(Rasional o) { return Long.compare(a * o.b, o.a * b); }
  @Override public String toString() { return b == 1 ? a + "" : a + "/" + b; }
}"""

SLIDES = [
    section("Abstract Classes and Interfaces", "Class yang **sengaja dibikin setengah jadi**, dan **kontrak** yang bisa ditempel ke class mana aja."),

    slide("Masalah pembuka",
        md("""
        Di Bab 11, `Shape` punya warna. Tapi **luasnya berapa?** `Shape` gak tau, soalnya rumus luas beda-beda tiap bentuk.
        Kalau `getLuas()` ditaruh di `Shape` dengan `return 0;`, itu bohong. Kalau gak ditaruh, `shape.getLuas()` gak bisa dipanggil (compile error, inget *matching* di Bab 11).
        """),
        tutor("""
        Solusinya: **abstract method**. `Shape` bilang "semua bentuk **pasti** punya `getLuas()`, tapi isinya diurus anak-anaknya".
        """)),

    slide("Target bab ini",
        goals("Bikin **abstract class** dan **abstract method**",
              "Hafal **aturan** abstract class (apa yang boleh, apa yang error)",
              "Pakai class **`Number`** dan **`Calendar`**",
              "Bikin dan pakai **interface**",
              "Implement **`Comparable`** biar bisa di-sort",
              "Bedain **shallow** vs **deep** copy pakai **`Cloneable`**",
              "Milih: **abstract class atau interface?**"),
        tutor("Soal Bab 13 di mock kebanyakan soal **aturan**: \"mana yang compile?\". Fokus di slide aturan.")),

    section("Abstract class", "Class yang gak bisa di-`new`, isinya cetakan buat anak-anaknya."),

    slide("Abstract class dan method",
        code(BENTUK + """

Bentuk[] b = { new Lingkaran(1), new Persegi(2) };
for (Bentuk x : b)
  System.out.printf("%.2f%n", x.getLuas());
System.out.println(b[1].lebihBesar(b[0]));""", out="""
        3.14
        4.00
        true
        """, run={"classes": BENTUK, "main": 'Bentuk[] b = { new Lingkaran(1), new Persegi(2) };\nfor (Bentuk x : b)\n  System.out.printf("%.2f%n", x.getLuas());\nSystem.out.println(b[1].lebihBesar(b[0]));'}),
        cards(("`abstract class`", "class yang **gak bisa** di-`new`, cuma buat diturunin"),
              ("`abstract` method", "cuma header + `;`, **gak ada badan** `{ }`"),
              ("Subclass", "**wajib** ngisi semua abstract method (atau ikut jadi abstract)"),
              ("Gunanya", "`Bentuk x` bisa manggil `x.getLuas()` → polymorphism"))),

    slide("Method abstract dipanggil, isinya dari anak",
        trace("""
        Bentuk a = new Lingkaran(1);
        Bentuk b = new Persegi(2);
        boolean hasil = b.lebihBesar(a);
        System.out.println(hasil);
        """, [
            (1, [["a", "Lingkaran r=1"]], "", "Variabelnya bertipe `Bentuk`, object aslinya `Lingkaran`."),
            (2, [["a", "Lingkaran r=1"], ["b", "Persegi s=2"]], "", ""),
            (3, [["b.getLuas()", "4.0 (versi Persegi)"], ["a.getLuas()", "3.14… (versi Lingkaran)"]], "",
             "`lebihBesar` ditulis di `Bentuk`, tapi `getLuas()` di dalemnya kena **dynamic binding** → versi object aslinya."),
            (3, [["hasil", "true"]], "", "`4.0 > 3.14` → `true`."),
            (4, [["hasil", "true"]], "true\n", ""),
        ], {"classes": BENTUK, "main": "Bentuk a = new Lingkaran(1);\nBentuk b = new Persegi(2);\nboolean hasil = b.lebihBesar(a);\nSystem.out.println(hasil);"}),
        tutor("Superclass bisa **pakai** method yang isinya belum ada. Isinya baru ketauan pas jalan, dari object aslinya.")),

    slide("Aturan abstract class",
        md("""
        | Pernyataan | Bener? |
        |---|---|
        | Abstract method **cuma boleh** ada di abstract class | ✓ |
        | Abstract class **gak bisa** di-`new` | ✓ `new Bentuk()` error |
        | Abstract class **boleh punya constructor** | ✓ dipanggil lewat `super()` dari anaknya |
        | Abstract class **boleh gak punya** abstract method sama sekali | ✓ |
        | Subclass dari class konkret **boleh** jadi abstract | ✓ (`Object` konkret, `Bentuk` abstract) |
        | Subclass boleh override method konkret jadi **abstract** | ✓ |
        | Abstract class bisa dipakai jadi **tipe** | ✓ `Bentuk[] b = new Bentuk[10];` (array-nya, bukan object Bentuk) |
        | Abstract method boleh `static` | ✗ |
        """),
        compare(
            cmp("Class biasa + abstract method", "bad", """
            class A {
              abstract void m();   // error: A harus abstract
            }
            """, run={"classes": "class A {\n  abstract void m();\n}", "main": ""}, expect="COMPILE_ERROR"),
            cmp("new abstract class", "bad", """
            abstract class A { }
            A x = new A();         // error
            """, run={"classes": "abstract class A { }", "main": "A x = new A();"}, expect="COMPILE_ERROR"))),

    slide("Class Number",
        md("""
        `Number` itu **abstract class**, induk dari `Integer`, `Double`, `Long`, `BigInteger`, `BigDecimal`, …
        Isinya abstract method `intValue()`, `longValue()`, `doubleValue()`, `floatValue()`.
        """),
        code("""
        Number[] angka = { 5, 2.5, new BigInteger("100") };
        double total = 0;
        for (Number n : angka)
          total += n.doubleValue();     // tiap anak punya versinya sendiri
        System.out.println(total);
        """, out="107.5", run={"imports": "import java.math.BigInteger;", "main": 'Number[] angka = { 5, 2.5, new BigInteger("100") };\ndouble total = 0;\nfor (Number n : angka)\n  total += n.doubleValue();\nSystem.out.println(total);'}),
        trap("""
        `Number n = 7; Double d = (Double) n;` → lolos compile, tapi object aslinya `Integer`, jadi pas jalan **`ClassCastException`**. Mau angkanya? Pakai `n.doubleValue()`.
        """)),

    slide("Calendar dan GregorianCalendar",
        code("""
        Calendar c = new GregorianCalendar(2026, 11, 4);   // bulan mulai dari 0 → 11 = Desember
        System.out.println(c.get(Calendar.YEAR));
        System.out.println(c.get(Calendar.MONTH));
        System.out.println(c.get(Calendar.DAY_OF_MONTH));
        System.out.println(c.get(Calendar.DAY_OF_WEEK));     // 1 = Minggu, ..., 7 = Sabtu
        c.add(Calendar.DAY_OF_MONTH, 30);
        System.out.println(c.get(Calendar.MONTH) + " " + c.get(Calendar.DAY_OF_MONTH));
        """, out="""
        2026
        11
        4
        6
        0 3
        """, run={"imports": "import java.util.*;", "main": "Calendar c = new GregorianCalendar(2026, 11, 4);\nSystem.out.println(c.get(Calendar.YEAR));\nSystem.out.println(c.get(Calendar.MONTH));\nSystem.out.println(c.get(Calendar.DAY_OF_MONTH));\nSystem.out.println(c.get(Calendar.DAY_OF_WEEK));\nc.add(Calendar.DAY_OF_MONTH, 30);\nSystem.out.println(c.get(Calendar.MONTH) + \" \" + c.get(Calendar.DAY_OF_MONTH));"}),
        tutor("""
        `Calendar` itu **abstract class**, `GregorianCalendar` anaknya yang konkret. Contoh nyata pola Bab 13.
        Tanggal 4 Desember 2026 hari **Jumat** (6). Tambah 30 hari → 3 Januari 2027, bulannya `0`.
        """),
        trap("`MONTH` mulai dari **0** (Januari = 0, Desember = 11), tapi `DAY_OF_MONTH` mulai dari **1**.")),

    section("Interface", "Kontrak \"bisa ngapain\", boleh dipasang ke class mana aja."),

    slide("Bikin dan pakai interface",
        code(TERBANG + """

Object[] benda = { new Burung(), new Pesawat(), new Hewan() };
for (Object o : benda)
  if (o instanceof BisaTerbang)
    System.out.println(((BisaTerbang) o).terbang());
  else
    System.out.println("gak bisa terbang");""", out="""
        kepak sayap
        nyalain mesin jet
        gak bisa terbang
        """, run={"classes": TERBANG, "main": 'Object[] benda = { new Burung(), new Pesawat(), new Hewan() };\nfor (Object o : benda)\n  if (o instanceof BisaTerbang)\n    System.out.println(((BisaTerbang) o).terbang());\n  else\n    System.out.println("gak bisa terbang");'}),
        tutor("""
        `Burung` sama `Pesawat` gak ada hubungan keluarga sama sekali, tapi dua-duanya **bisa terbang**. Itu yang dikasih interface: sifat yang sama buat class yang beda keluarga.
        Satu class boleh `extends` **satu** class, tapi `implements` **banyak** interface: `class Bebek extends Hewan implements BisaTerbang, BisaRenang`.
        """)),

    slide("Isi interface",
        md("""
        | Yang ditulis | Yang dibaca compiler |
        |---|---|
        | `int MAX = 10;` | `public static final int MAX = 10;` (konstanta) |
        | `void m();` | `public abstract void m();` |
        | `default void n() { ... }` | method **dengan badan**, boleh di-override (Java 8+) |
        | `static void s() { ... }` | method static, dipanggil `NamaInterface.s()` |
        """),
        code("""
        interface Sapa {
          String nama();
          default String halo() { return "Halo, " + nama(); }
        }
        class Budi implements Sapa {
          public String nama() { return "Budi"; }
        }

        System.out.println(new Budi().halo());
        """, out="Halo, Budi", run={"classes": 'interface Sapa {\n  String nama();\n  default String halo() { return "Halo, " + nama(); }\n}\nclass Budi implements Sapa {\n  public String nama() { return "Budi"; }\n}',
                                    "main": "System.out.println(new Budi().halo());"}),
        compare(
            cmp("Lupa public", "bad", """
            interface I { void m(); }
            class A implements I {
              void m() { }   // default < public → error
            }
            """, run={"classes": "interface I { void m(); }\nclass A implements I {\n  void m() { }\n}", "main": ""}, expect="COMPILE_ERROR"),
            cmp("Pakai public", "good", """
            interface I { void m(); }
            class A implements I {
              public void m() { }
            }
            """, run={"classes": "interface I { void m(); }\nclass A implements I {\n  public void m() { }\n}", "main": 'new A().m();\nSystem.out.println("ok");'}, expect="ok\n")),
        trap("Method interface otomatis **`public`**. Class yang implement **wajib** nulis `public`, kalau gak, aksesnya jadi lebih sempit → compile error.")),

    slide("Interface Comparable",
        code(MHS + """

Mahasiswa[] m = { new Mahasiswa("Budi", 3.2), new Mahasiswa("Sari", 3.8), new Mahasiswa("Andi", 2.9) };
Arrays.sort(m);                        // sort pakai compareTo kita
System.out.println(Arrays.toString(m));
System.out.println(m[0].compareTo(m[2]));""", out="""
        [Andi(2.9), Budi(3.2), Sari(3.8)]
        -1
        """, run={"imports": "import java.util.Arrays;", "classes": MHS,
                  "main": 'Mahasiswa[] m = { new Mahasiswa("Budi", 3.2), new Mahasiswa("Sari", 3.8), new Mahasiswa("Andi", 2.9) };\nArrays.sort(m);\nSystem.out.println(Arrays.toString(m));\nSystem.out.println(m[0].compareTo(m[2]));'}),
        md("""
        `x.compareTo(y)` → **negatif** kalau `x` lebih kecil, **0** kalau sama, **positif** kalau lebih besar.
        """),
        trap("""
        `Arrays.sort` sama `Collections.sort` butuh elemen yang **`implements Comparable`**. Kalau gak → **`ClassCastException`** pas jalan.
        """)),

    slide("compareTo bawaan",
        code("""
        System.out.println("apel".compareTo("jeruk"));   // 'a' - 'j'
        System.out.println("abc".compareTo("abcde"));    // panjang 3 - 5
        System.out.println(Integer.valueOf(7).compareTo(3));
        System.out.println(Double.valueOf(2.5).compareTo(2.5));
        """, out="""
        -9
        -2
        1
        0
        """, run=True),
        tutor("""
        `String`, `Integer`, `Double`, `Character`, `BigInteger`, `Date`… semuanya udah `implements Comparable`.
        `String.compareTo` ngasih **selisih huruf pertama yang beda**. Kalau satu awalan dari yang lain, selisih **panjangnya**.
        """)),

    slide("Cloneable: shallow vs deep copy",
        compare(
            cmp("Shallow: array-nya dipakai bareng", "bad", KELAS_SHALLOW + "\n\n" + CLONE_MAIN, out="false\ntrue\n0",
                run={"classes": KELAS_SHALLOW, "main": CLONE_MAIN}),
            cmp("Deep: array-nya disalin juga", "good", KELAS_DEEP + "\n\n" + CLONE_MAIN, out="false\nfalse\n80",
                run={"classes": KELAS_DEEP, "main": CLONE_MAIN})),
        tutor("""
        `super.clone()` nyalin field **apa adanya**. Field `int` nilainya kesalin, tapi field array/object yang kesalin cuma **alamatnya** → `a` sama `b` megang array yang **sama**. Itu **shallow copy**.
        **Deep copy** = field object-nya di-clone juga.
        """),
        trap("""
        `Cloneable` itu **marker interface**: isinya kosong, cuma tanda. Lupa `implements Cloneable`? `super.clone()` ngelempar **`CloneNotSupportedException`**.
        """)),

    slide("Interface atau abstract class?",
        md("""
        | | Abstract class | Interface |
        |---|---|---|
        | Field | bebas | cuma `public static final` |
        | Constructor | **ada** | **gak ada** |
        | Method | bebas (abstract atau konkret) | abstract, `default`, `static` |
        | Diwarisi | cuma **satu** (`extends`) | **banyak** (`implements A, B`) |
        | Hubungannya | **is-a kuat**: "Lingkaran **adalah** Bentuk" | **is-kind-of / bisa**: "Burung **bisa** terbang" |
        """),
        tutor("""
        Pegangan simpel: hubungan keluarga yang jelas (anak-induk) → **abstract class**. Sifat/kemampuan yang bisa ditempel ke siapa aja → **interface**.
        Interface juga bisa `extends` interface lain, boleh **lebih dari satu**: `interface C extends A, B`.
        """),
        trap("""
        Dua interface punya **konstanta** nama sama, atau **default method** dengan header sama → class yang implement dua-duanya harus override biar jelas (kalau enggak, compile error).
        """)),

    slide("Soal: class Rasional",
        md("**Tugasnya:** bikin pecahan yang selalu **disederhanain** (pakai FPB/gcd), bisa ditambah, bisa dibandingin."),
        code(RASIONAL + """

Rasional x = new Rasional(1, 2), y = new Rasional(1, 3);
System.out.println(x.tambah(y));
System.out.println(new Rasional(4, -6));
System.out.println(x.compareTo(y));
System.out.println(new Rasional(2, 4).tambah(new Rasional(1, 2)));""", out="""
        5/6
        -2/3
        1
        1
        """, run={"classes": RASIONAL, "main": "Rasional x = new Rasional(1, 2), y = new Rasional(1, 3);\nSystem.out.println(x.tambah(y));\nSystem.out.println(new Rasional(4, -6));\nSystem.out.println(x.compareTo(y));\nSystem.out.println(new Rasional(2, 4).tambah(new Rasional(1, 2)));"}),
        tutor("""
        Constructor-nya langsung nyederhanain: `4/-6` → bagi gcd 2 → tanda minus dipindah ke atas → `-2/3`.
        Object-nya **immutable** (gak ada setter), `tambah` bikin object **baru**. Persis kayak `BigInteger` di Bab 10.
        """)),

    slide("Panduan desain class",
        md("""
        | Prinsip | Maksudnya |
        |---|---|
        | **Cohesion** | satu class = satu hal. `Mahasiswa` gak ngurusin gaji dosen |
        | **Consistency** | nama dan gaya seragam, kasih constructor tanpa argumen kalau masuk akal |
        | **Encapsulation** | field `private`, akses lewat getter/setter |
        | **Clarity** | method gampang ditebak gunanya, gak bergantung urutan pemanggilan |
        | **Completeness** | sediain method yang wajar dibutuhin pemakainya |
        | **Instance vs static** | data yang beda tiap object → instance. Data bersama → `static` |
        | **Inheritance vs composition** | is-a → `extends`, has-a → field |
        """),
        compare(
            cmp("Desain jelek", "bad", """
            class Akun {
              public double saldo;            // bisa diubah siapa aja
              public static String pemilik;   // semua akun pemiliknya sama?!
            }
            """),
            cmp("Lebih baik", "good", """
            class Akun {
              private double saldo;
              private String pemilik;
              public double getSaldo() { return saldo; }
              public void setor(double x) { if (x > 0) saldo += x; }
            }
            """))),

    slide("Cek diri sendiri",
        quiz("Mana yang **compile**?",
             ["`class A { abstract void m(); }`", "`abstract class A { abstract void m() { } }`",
              "`abstract class A { abstract void m(); }`", "`abstract class A { void m(); }`"], 2, """
        Abstract method harus di abstract class **dan** gak punya badan. Method biasa (bukan abstract) harus punya badan.
        """),
        quiz("Outputnya?", ["`7.0`", "`7`", "compile error", "`ClassCastException` pas jalan"], 3, """
        `7` di-autobox jadi **`Integer`**. Cast `Number` → `Double` lolos compile (Double turunan Number), tapi object aslinya Integer → error pas jalan.
        """, code="""
        Number n = 7;
        Double d = (Double) n;
        System.out.println(d);
        """, run=True, expect="EXC:ClassCastException"),
        quiz("Outputnya?", ["`9`", "`1`", "`0`", "compile error"], 1, """
        `clone()` array bikin array **baru**. `b[0] = 9` gak ngubah `a`.
        """, code="""
        int[] a = {1, 2};
        int[] b = a.clone();
        b[0] = 9;
        System.out.println(a[0]);
        """, run=True, expect="1\n"),
        quiz("Di `interface I { int X = 5; }`, `X` itu…", ["variabel instance biasa", "`private static`", "`public static final`", "`public abstract`"], 2, """
        Semua field di interface otomatis **`public static final`** = konstanta. `I.X = 6;` → compile error.
        """),
        quiz("Pilih **semua** yang bener.",
             ["Abstract class boleh punya constructor", "Interface boleh punya constructor",
              "Satu class boleh implement banyak interface", "Abstract class bisa di-`new` kalau gak punya abstract method"], [0, 2], """
        Interface **gak punya** constructor. Abstract class **tetep gak bisa** di-`new`, walaupun isinya gak ada abstract method.
        """)),
]
