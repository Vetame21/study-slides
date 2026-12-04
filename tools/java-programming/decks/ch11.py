r"""Chapter 11 · Inheritance and Polymorphism, as a tutor-style deck (Indonesian). Built by make_learn.py."""
from blocks import *  # noqa: F401,F403

CHAPTER = 11
TITLE = "Inheritance and Polymorphism"
SUB = "Satu class nurunin isinya ke class lain, terus satu variabel bisa megang banyak bentuk"

GEO = """class Shape {
  private String color = "putih";
  public String getColor() { return color; }
  public void setColor(String c) { color = c; }
}

class Circle extends Shape {          // Circle ADALAH Shape
  private double radius;
  public Circle(double r) { radius = r; }
  public double getArea() { return Math.PI * radius * radius; }
}"""

CHAIN = """class Kendaraan {
  public Kendaraan() { System.out.println("1. Kendaraan"); }
}
class Mobil extends Kendaraan {
  public Mobil() { this("2. Mobil (versi String)"); System.out.println("3. Mobil"); }
  public Mobil(String s) { System.out.println(s); }
}
class Taksi extends Mobil {
  public Taksi() { System.out.println("4. Taksi"); }
}"""

HEWAN = """class Hewan {
  public String suara() { return "..."; }
  public void bicara() { System.out.println(suara()); }
}
class Kucing extends Hewan {
  @Override public String suara() { return "Meong"; }
}
class Anjing extends Hewan {
  @Override public String suara() { return "Guk"; }
}"""

SLIDES = [
    section("Inheritance and Polymorphism", "Bikin class baru dari class yang udah ada, terus satu variabel bisa megang object dengan **banyak bentuk**."),

    slide("Masalah pembuka",
        md("Lu punya `Circle` sama `Rectangle`. Dua-duanya punya `color`, `filled`, sama getter-setter-nya. Kodenya **copas** dua kali."),
        compare(
            cmp("Copas di tiap class", "bad", """
            class Circle {
              private String color; private boolean filled;
              public String getColor() { ... }   // sama persis
              ...
            }
            class Rectangle {
              private String color; private boolean filled;
              public String getColor() { ... }   // sama persis
              ...
            }
            """),
            cmp("Tulis sekali, turunin", "good", """
            class Shape {
              private String color; private boolean filled;
              public String getColor() { ... }
            }
            class Circle extends Shape { ... }
            class Rectangle extends Shape { ... }
            """)),
        tutor("Yang sama ditaruh di **superclass** sekali aja. `Circle` sama `Rectangle` tinggal **`extends`** dan nambahin yang khusus punya mereka.")),

    slide("Target bab ini",
        goals("Bikin **subclass** pakai `extends` dan `super`",
              "Nge-trace **constructor chaining**",
              "Bedain **overriding** vs **overloading**",
              "Jelasin **polymorphism** dan **dynamic binding**",
              "**Casting** object + `instanceof`, nulis `equals` yang bener",
              "Pakai **`ArrayList`** tanpa kena jebakan `remove`",
              "Pakai `protected` dan `final`"),
        tutor("Bab ini nyumbang **banyak soal output** di mock: I-7, I-10, I-11, I-35, I-38. Fokus di trace.")),

    section("Superclass, subclass, dan super", "Hubungan **is-a**: subclass **adalah** superclass, plus tambahan."),

    slide("Nurunin sebuah class",
        code(GEO + """

Circle c = new Circle(2);
c.setColor("merah");                   // method warisan dari Shape
System.out.println(c.getColor());
System.out.printf("%.2f%n", c.getArea());   // method punya Circle sendiri""", out="""
        merah
        12.57
        """, run={"classes": GEO, "main": 'Circle c = new Circle(2);\nc.setColor("merah");\nSystem.out.println(c.getColor());\nSystem.out.printf("%.2f%n", c.getArea());'}),
        cards(("Superclass", "`Shape`: class induk, isinya yang umum"),
              ("Subclass", "`Circle`: class turunan, isinya lebih **spesifik**"),
              ("`extends`", "kata kunci buat nurunin"),
              ("is-a", "Circle **adalah** Shape → cocok pakai inheritance"))),

    slide("Aturan inheritance",
        md("""
        | Aturan | Artinya |
        |---|---|
        | Subclass **bukan** bagian kecil superclass | justru biasanya **lebih banyak** isinya |
        | Field `private` superclass | **ikut diwarisi**, tapi gak bisa diakses langsung → pakai getter/setter |
        | Cuma **satu** `extends` | Java gak ada *multiple inheritance* class (interface boleh banyak, Bab 13) |
        | Harus beneran **is-a** | `Apel extends Buah` ✓, `Orang extends Kepala` ✗ (itu has-a) |
        """),
        trap("""
        Di dalem `Circle`, nulis `color = "biru";` → **compile error**, soalnya `color` itu `private` punya `Shape`. Harus `setColor("biru")`.
        """)),

    slide("Constructor gak diwarisi",
        md("""
        Method diwarisi, tapi **constructor enggak**. Constructor subclass **selalu** manggil constructor superclass duluan:
        - pakai `super(...)` yang lu tulis sendiri, **atau**
        - kalau gak nulis apa-apa, Java diem-diem nyisipin **`super();`** di baris pertama.
        """),
        code("""
        public Circle(double r, String color) {
          super();            // harus baris PERTAMA (kalau ditulis)
          this.radius = r;
          setColor(color);
        }
        """),
        trap("`super(...)` atau `this(...)` harus jadi **statement pertama** di constructor. Ditaruh di baris kedua → compile error.")),

    slide("Constructor chaining",
        trace("""
        new Taksi();
        """, [
            (1, [["dipanggil", "Taksi()"]], "", "`Taksi()` gak nulis `super`, jadi Java nyisipin `super()` → lompat ke `Mobil()` dulu."),
            (1, [["dipanggil", "Mobil() → this(\"2. ...\")"]], "", "`Mobil()` manggil `this(...)`, constructor `Mobil(String)`."),
            (1, [["dipanggil", "Mobil(String) → super()"]], "", "`Mobil(String)` juga nyisipin `super()` → lompat ke `Kendaraan()`."),
            (1, [["dipanggil", "Kendaraan()"]], "1. Kendaraan\n", "Yang paling atas jalan **duluan**."),
            (1, [["dipanggil", "Mobil(String)"]], "1. Kendaraan\n2. Mobil (versi String)\n", "Balik ke `Mobil(String)`, nge-print argumennya."),
            (1, [["dipanggil", "Mobil()"]], "1. Kendaraan\n2. Mobil (versi String)\n3. Mobil\n", "Balik ke `Mobil()`, lanjut baris setelah `this(...)`."),
            (1, [["dipanggil", "Taksi()"]], "1. Kendaraan\n2. Mobil (versi String)\n3. Mobil\n4. Taksi\n", "Terakhir badan `Taksi()` sendiri."),
        ], {"classes": CHAIN, "main": "new Taksi();"}, title="new Taksi()"),
        code(CHAIN, label="Class-nya"),
        tutor("Urutannya selalu **dari atas ke bawah**: kakek dulu, terus bapak, terus anak. Kayak bangun rumah: fondasi dulu, baru atap.")),

    slide("Superclass tanpa constructor kosong",
        compare(
            cmp("Compile error", "bad", """
            class Buah {
              public Buah(String nama) { }
            }
            class Apel extends Buah { }
            // Java nyisipin Apel() { super(); }
            // padahal Buah() gak ada!
            """, run={"classes": "class Buah {\n  public Buah(String nama) { }\n}\nclass Apel extends Buah { }", "main": ""}, expect="COMPILE_ERROR"),
            cmp("Bener", "good", """
            class Buah {
              public Buah(String nama) { }
            }
            class Apel extends Buah {
              public Apel() { super("apel"); }
            }
            """, run={"classes": 'class Buah {\n  public Buah(String nama) { }\n}\nclass Apel extends Buah {\n  public Apel() { super("apel"); }\n}', "main": 'new Apel();\nSystem.out.println("ok");'}, expect="ok\n")),
        trap("""
        Begitu lu nulis constructor **pakai parameter**, Java **gak bikin** constructor kosong otomatis lagi. Subclass yang diem-diem manggil `super()` jadi error.
        **Tips:** kalau class-nya mau diturunin, kasih constructor tanpa argumen.
        """)),

    section("Overriding dan overloading", "Nama method sama, tapi kerjanya beda."),

    slide("Overriding sebuah method",
        md("""
        **Override** = subclass nulis ulang method warisan dengan **header yang sama persis** (nama, parameter, return type) supaya kerjanya beda.
        """),
        code(HEWAN + """

new Kucing().bicara();
new Hewan().bicara();""", out="""
        Meong
        ...
        """, run={"classes": HEWAN, "main": "new Kucing().bicara();\nnew Hewan().bicara();"}),
        tutor("""
        `@Override` itu **opsional**, tapi pakai aja: kalau header-nya salah ketik, compiler langsung protes.
        Mau manggil versi induknya dari dalem subclass? Pakai `super.suara()`.
        """)),

    slide("Gak semua bisa di-override",
        md("""
        | Method | Bisa di-override? |
        |---|---|
        | `public` / `protected` / default biasa | ✓ |
        | `private` | ✗ gak keliatan di subclass, jadi cuma bikin method baru |
        | `static` | ✗ cuma **disembunyiin** (*hidden*), gak ada dynamic binding |
        | `final` | ✗ compile error |
        """),
        code("""
        class A {
          static String siapa() { return "A"; }
          String aku() { return "A"; }
        }
        class B extends A {
          static String siapa() { return "B"; }   // hiding, bukan override
          String aku() { return "B"; }            // override
        }

        A x = new B();
        System.out.println(x.siapa() + " " + x.aku());
        """, out="A B", run={"classes": 'class A {\n  static String siapa() { return "A"; }\n  String aku() { return "A"; }\n}\nclass B extends A {\n  static String siapa() { return "B"; }\n  String aku() { return "B"; }\n}',
                             "main": 'A x = new B();\nSystem.out.println(x.siapa() + " " + x.aku());'}),
        trap("Method `static` ngikutin **tipe variabelnya** (`A`), bukan object aslinya. Method biasa ngikutin **object aslinya** (`B`).")),

    slide("Override atau overload?",
        compare(
            cmp("Override: header sama", "good", """
            class A { void p(double i) { System.out.println(i * 2); } }
            class B extends A { void p(double i) { System.out.println(i); } }

            B b = new B();
            b.p(10);
            b.p(10.0);
            """, out="10.0\n10.0", run={"classes": "class A { void p(double i) { System.out.println(i * 2); } }\nclass B extends A { void p(double i) { System.out.println(i); } }",
                                        "main": "B b = new B();\nb.p(10);\nb.p(10.0);"}),
            cmp("Overload: parameter beda", "good", """
            class A { void p(double i) { System.out.println(i * 2); } }
            class B extends A { void p(int i) { System.out.println(i); } }

            B b = new B();
            b.p(10);
            b.p(10.0);
            """, out="10\n20.0", run={"classes": "class A { void p(double i) { System.out.println(i * 2); } }\nclass B extends A { void p(int i) { System.out.println(i); } }",
                                      "main": "B b = new B();\nb.p(10);\nb.p(10.0);"})),
        md("""
        | | Overriding | Overloading |
        |---|---|---|
        | Di mana | subclass vs superclass | class yang sama **atau** subclass |
        | Parameter | **sama** | **beda** |
        | Return type | sama (atau subtipe) | bebas |
        | Dipilih kapan | **runtime** (object asli) | **compile time** (tipe argumen) |
        """),
        tutor("Kiri: `B` cuma punya **satu** `p`, yang nimpa punya `A`, jadi dua-duanya nge-print apa adanya. Kanan: `B` punya **dua** `p`. `10` cocok sama `p(int)`, `10.0` cuma cocok sama `p(double)` warisan `A` → dikali 2.")),

    slide("Class Object dan toString",
        md("""
        Semua class di Java **diam-diam `extends Object`**. Jadi tiap object punya `toString()`, `equals()`, `hashCode()`.
        `toString()` bawaan nge-print nama class + `@` + angka heksa, misalnya `Circle@15db9742`. Biasanya di-override.
        """),
        code("""
        class Titik {
          int x, y;
          Titik(int x, int y) { this.x = x; this.y = y; }
          @Override public String toString() { return "(" + x + ", " + y + ")"; }
        }

        Titik t = new Titik(3, 4);
        System.out.println(t);              // println manggil toString()
        System.out.println("Titik " + t);   // + juga manggil toString()
        """, out="""
        (3, 4)
        Titik (3, 4)
        """, run={"classes": 'class Titik {\n  int x, y;\n  Titik(int x, int y) { this.x = x; this.y = y; }\n  @Override public String toString() { return "(" + x + ", " + y + ")"; }\n}',
                  "main": 'Titik t = new Titik(3, 4);\nSystem.out.println(t);\nSystem.out.println("Titik " + t);'})),

    section("Polymorphism", "Satu variabel supertype bisa megang object subtype apa aja."),

    slide("Variabel supertype, object subtype",
        code(HEWAN + """

Hewan[] kebun = { new Hewan(), new Kucing(), new Anjing() };
for (Hewan h : kebun)
  h.bicara();""", out="""
        ...
        Meong
        Guk
        """, run={"classes": HEWAN, "main": "Hewan[] kebun = { new Hewan(), new Kucing(), new Anjing() };\nfor (Hewan h : kebun)\n  h.bicara();"}),
        tutor("""
        **Polymorphism** = "banyak bentuk". Variabel bertipe `Hewan` boleh nunjuk ke `Kucing` atau `Anjing`, soalnya kucing **adalah** hewan.
        Kebalikannya **gak** boleh: `Kucing k = new Hewan();` → compile error. Gak semua hewan itu kucing.
        """)),

    slide("Dynamic binding: method mana yang jalan?",
        md("""
        Waktu `h.bicara()` manggil `suara()`, Java nyari `suara()` mulai dari **class object aslinya**, terus naik ke atas sampai ketemu.
        """),
        flow("Object aslinya `Kucing` → `Kucing` punya `suara()`? **Ada** → pakai itu → `\"Meong\"`",
             "Object aslinya `Hewan` → `Hewan` punya `suara()`? **Ada** → `\"...\"`",
             "Kalau gak ketemu di class itu, naik ke superclass-nya, terus sampai `Object`"),
        trap("""
        Ini persis mock **I-11** dan **I-35**: method yang dipanggil **dari dalem superclass** (bahkan dari constructor-nya!) tetep pakai versi **object aslinya**.
        """)),

    slide("Dua momen: matching dan binding",
        md("""
        | Momen | Kapan | Yang dicek |
        |---|---|---|
        | **Matching** | compile time | **tipe variabel** punya method itu gak? |
        | **Binding** | runtime | versi method milik **object aslinya** |
        """),
        compare(
            cmp("Compile error", "bad", """
            Object o = "Java";
            System.out.println(o.length());
            // tipe variabelnya Object,
            // Object gak punya length()
            """, run={"main": 'Object o = "Java";\nSystem.out.println(o.length());'}, expect="COMPILE_ERROR"),
            cmp("Bener", "good", """
            Object o = "Java";
            System.out.println(o.toString());
            // Object punya toString() → lolos compile,
            // jalan versi String-nya
            """, out="Java", run={"main": 'Object o = "Java";\nSystem.out.println(o.toString());'})),
        tutor("Compiler cuma liat **label di variabel**. Isi aslinya baru ketauan pas program jalan.")),

    section("Casting dan equals", "Turun dari supertype ke subtype, dan ngebandingin isi object."),

    slide("Casting object",
        md("""
        - **Upcasting** (subtype → supertype): otomatis. `Object o = new Kucing();`
        - **Downcasting** (supertype → subtype): harus **ditulis**. `Kucing k = (Kucing) o;`
        """),
        code("""
        Object o = "Java";
        String s = (String) o;          // aman: isinya emang String
        System.out.println(s.length());
        Integer n = (Integer) o;        // lolos compile, error pas jalan
        """, out="""
        4
        Exception in thread "main" java.lang.ClassCastException: class java.lang.String cannot be cast to class java.lang.Integer
        """, run={"main": 'Object o = "Java";\nString s = (String) o;\nSystem.out.println(s.length());\nInteger n = (Integer) o;'}, expect="EXC:ClassCastException"),
        trap("Cast yang **salah isi** tetep lolos compile, tapi pas jalan → **`ClassCastException`**. Mock 11-23 nanya ini.")),

    slide("Tanya dulu: instanceof",
        code("""
        Object[] isi = { "halo", 42, 3.5 };
        for (Object x : isi) {
          if (x instanceof String)
            System.out.println("String panjang " + ((String) x).length());
          else if (x instanceof Integer)
            System.out.println("Integer, dikali 2 = " + ((Integer) x * 2));
          else
            System.out.println("lainnya: " + x);
        }
        """, out="""
        String panjang 4
        Integer, dikali 2 = 84
        lainnya: 3.5
        """, run=True),
        md("""
        `x instanceof T` = `true` kalau object di `x` itu **T atau turunannya**. Contoh mock **I-10**:

        | class | `h3 instanceof H1` |
        |---|---|
        | `H3 extends H2`, `H2 extends H1` | **true** (cucu juga terhitung) |
        | `H4 extends H1`, ditanya `h4 instanceof H2` | **false** (saudara, bukan turunan) |
        """),
        tutor("Selalu `instanceof` dulu sebelum downcast. Dengan begitu `ClassCastException` gak bakal kejadian.")),

    slide("Method equals",
        compare(
            cmp("Overload, bukan override!", "bad", """
            class P {
              int x; P(int x) { this.x = x; }
              public boolean equals(P o) { return x == o.x; }
            }
            Object a = new P(1), b = new P(1);
            System.out.println(a.equals(b));
            """, out="false", run={"classes": "class P {\n  int x; P(int x) { this.x = x; }\n  public boolean equals(P o) { return x == o.x; }\n}",
                                  "main": "Object a = new P(1), b = new P(1);\nSystem.out.println(a.equals(b));"}),
            cmp("Override yang bener", "good", """
            class P {
              int x; P(int x) { this.x = x; }
              @Override public boolean equals(Object o) {
                return o instanceof P && x == ((P) o).x;
              }
            }
            Object a = new P(1), b = new P(1);
            System.out.println(a.equals(b));
            """, out="true", run={"classes": "class P {\n  int x; P(int x) { this.x = x; }\n  @Override public boolean equals(Object o) {\n    return o instanceof P && x == ((P) o).x;\n  }\n}",
                                 "main": "Object a = new P(1), b = new P(1);\nSystem.out.println(a.equals(b));"})),
        trap("""
        Parameter `equals` harus **`Object`**. Kalau ditulis `equals(P o)`, itu **overload**. Variabel bertipe `Object` tetep manggil `equals` bawaan yang ngebandingin **alamat** → `false`.
        """)),

    section("ArrayList", "Array yang ukurannya bisa nambah dan ngurang sendiri."),

    slide("Array atau ArrayList?",
        md("""
        | Mau ngapain | Array | `ArrayList<E>` |
        |---|---|---|
        | Bikin | `String[] a = new String[10];` | `ArrayList<String> a = new ArrayList<>();` |
        | Ambil | `a[i]` | `a.get(i)` |
        | Ganti | `a[i] = x;` | `a.set(i, x);` |
        | Ukuran | `a.length` | `a.size()` |
        | Tambah | ✗ ukurannya tetap | `a.add(x)`, `a.add(i, x)` |
        | Hapus | ✗ | `a.remove(i)`, `a.remove(x)` |
        | Cari | loop sendiri | `a.contains(x)`, `a.indexOf(x)` |
        """),
        trap("`ArrayList` cuma bisa nyimpen **object**: `ArrayList<int>` ✗, `ArrayList<Integer>` ✓ (inget wrapper di Bab 10).")),

    slide("Trace sebuah ArrayList",
        trace("""
        ArrayList<String> kota = new ArrayList<>();
        kota.add("Beijing");
        kota.add("Singapore");
        kota.add(0, "Jakarta");
        kota.remove("Singapore");
        kota.set(1, "Guangzhou");
        System.out.println(kota + " " + kota.size());
        """, [
            (1, [["kota", "[]"]], "", "List kosong."),
            (2, [["kota", "[Beijing]"]], "", "`add` nambah di belakang."),
            (3, [["kota", "[Beijing, Singapore]"]], "", ""),
            (4, [["kota", "[Jakarta, Beijing, Singapore]"]], "", "`add(0, …)` nyisipin di depan, sisanya geser ke kanan."),
            (5, [["kota", "[Jakarta, Beijing]"]], "", "`remove(Object)` ngapus elemen yang **isinya** itu."),
            (6, [["kota", "[Jakarta, Guangzhou]"]], "", "`set(1, …)` ganti elemen di index 1."),
            (7, [["kota", "[Jakarta, Guangzhou]"]], "[Jakarta, Guangzhou] 2\n", "`toString` milik ArrayList nge-print pakai kurung siku."),
        ], {"imports": "import java.util.ArrayList;", "main": 'ArrayList<String> kota = new ArrayList<>();\nkota.add("Beijing");\nkota.add("Singapore");\nkota.add(0, "Jakarta");\n'
                                                     'kota.remove("Singapore");\nkota.set(1, "Guangzhou");\nSystem.out.println(kota + " " + kota.size());'})),

    slide("remove(int) vs remove(Object)",
        code("""
        ArrayList<Integer> a = new ArrayList<>(Arrays.asList(10, 20, 30));
        a.remove(1);                     // int -> hapus INDEX 1
        System.out.println(a);
        a.remove(Integer.valueOf(10));   // Object -> hapus NILAI 10
        System.out.println(a);
        """, out="""
        [10, 30]
        [30]
        """, run={"imports": "import java.util.*;", "main": "ArrayList<Integer> a = new ArrayList<>(Arrays.asList(10, 20, 30));\na.remove(1);\nSystem.out.println(a);\na.remove(Integer.valueOf(10));\nSystem.out.println(a);"}),
        trap("""
        Di list `Integer`, `remove(1)` itu **index**, bukan angka 1. Mau ngapus nilainya? Bungkus dulu: `remove(Integer.valueOf(1))`.
        Mock 11-39/40: `x.remove(1)` di `[Beijing, Singapore]` → jadi `[Beijing]`. `x.remove(2)` → **`IndexOutOfBoundsException`**.
        """)),

    slide("Awas: ngapus di dalem loop",
        compare(
            cmp("Kelewatan satu", "bad", """
            ArrayList<Integer> a = new ArrayList<>(Arrays.asList(1, 2, 2, 3));
            for (int i = 0; i < a.size(); i++)
              if (a.get(i) == 2) a.remove(i);
            System.out.println(a);
            """, out="[1, 2, 3]", run={"imports": "import java.util.*;", "main": "ArrayList<Integer> a = new ArrayList<>(Arrays.asList(1, 2, 2, 3));\nfor (int i = 0; i < a.size(); i++)\n  if (a.get(i) == 2) a.remove(i);\nSystem.out.println(a);"}),
            cmp("Loop dari belakang", "good", """
            ArrayList<Integer> a = new ArrayList<>(Arrays.asList(1, 2, 2, 3));
            for (int i = a.size() - 1; i >= 0; i--)
              if (a.get(i) == 2) a.remove(i);
            System.out.println(a);
            """, out="[1, 3]", run={"imports": "import java.util.*;", "main": "ArrayList<Integer> a = new ArrayList<>(Arrays.asList(1, 2, 2, 3));\nfor (int i = a.size() - 1; i >= 0; i--)\n  if (a.get(i) == 2) a.remove(i);\nSystem.out.println(a);"})),
        tutor("Abis `remove(1)`, angka 2 yang kedua **geser** ke index 1. Tapi `i` udah naik jadi 2, jadi dia kelewat. Dari belakang, yang geser cuma elemen yang udah dicek.")),

    slide("Soal: kata yang beda-beda",
        md("**Tugasnya:** dari sebuah kalimat, ambil tiap kata **sekali aja**, urutannya sesuai kemunculan pertama."),
        code("""
        String[] kata = "to be or not to be".split(" ");
        ArrayList<String> beda = new ArrayList<>();
        for (String k : kata)
          if (!beda.contains(k)) beda.add(k);
        System.out.println(beda + " " + beda.size());
        """, out="[to, be, or, not] 4", run={"imports": "import java.util.ArrayList;", "main": 'String[] kata = "to be or not to be".split(" ");\nArrayList<String> beda = new ArrayList<>();\nfor (String k : kata)\n  if (!beda.contains(k)) beda.add(k);\nSystem.out.println(beda + " " + beda.size());'}),
        tutor("`contains` pakai `equals` di dalemnya, jadi aman buat String.")),

    slide("List, array, dan Collections",
        code("""
        Integer[] arr = {3, 1, 4, 1, 5};
        ArrayList<Integer> list = new ArrayList<>(Arrays.asList(arr));  // array -> list
        System.out.println(Collections.max(list) + " " + Collections.min(list));
        Collections.sort(list);
        System.out.println(list);
        Integer[] balik = list.toArray(new Integer[0]);                 // list -> array
        System.out.println(balik.length);
        """, out="""
        5 1
        [1, 1, 3, 4, 5]
        5
        """, run={"imports": "import java.util.*;", "main": "Integer[] arr = {3, 1, 4, 1, 5};\nArrayList<Integer> list = new ArrayList<>(Arrays.asList(arr));\nSystem.out.println(Collections.max(list) + \" \" + Collections.min(list));\nCollections.sort(list);\nSystem.out.println(list);\nInteger[] balik = list.toArray(new Integer[0]);\nSystem.out.println(balik.length);"}),
        trap("`Collections.max(c)` cuma nerima **collection** (list). Dikasih array `double[] c = {1, 2, 3}` → **compile error** (mock 11-54).")),

    slide("Stack dari ArrayList",
        code("""
        class MyStack {
          private ArrayList<Object> list = new ArrayList<>();   // has-a
          public boolean isEmpty() { return list.isEmpty(); }
          public void push(Object o) { list.add(o); }
          public Object pop() { return list.remove(list.size() - 1); }
          public Object peek() { return list.get(list.size() - 1); }
        }

        MyStack s = new MyStack();
        s.push("A"); s.push("B"); s.push("C");
        System.out.println(s.pop() + " " + s.peek());
        """, out="C B", run={"imports": "import java.util.ArrayList;", "classes": "class MyStack {\n  private ArrayList<Object> list = new ArrayList<>();\n  public boolean isEmpty() { return list.isEmpty(); }\n  public void push(Object o) { list.add(o); }\n  public Object pop() { return list.remove(list.size() - 1); }\n  public Object peek() { return list.get(list.size() - 1); }\n}",
                             "main": 'MyStack s = new MyStack();\ns.push("A"); s.push("B"); s.push("C");\nSystem.out.println(s.pop() + " " + s.peek());'}),
        tutor("""
        Kenapa **gak** `class MyStack extends ArrayList`? Soalnya stack **bukan** list: kalau extends, orang bisa `add(0, x)` nyelip ke tengah tumpukan. Pakai **has-a** (field), jadi yang keliatan cuma method stack.
        """)),

    section("protected dan final", "Ngatur siapa yang boleh liat, dan apa yang gak boleh diubah."),

    slide("Modifier protected",
        md("""
        | Modifier | Class sendiri | Package sama | Subclass beda package | Mana aja |
        |---|---|---|---|---|
        | `public` | ✓ | ✓ | ✓ | ✓ |
        | `protected` | ✓ | ✓ | ✓ | ✗ |
        | *(default, gak ditulis)* | ✓ | ✓ | ✗ | ✗ |
        | `private` | ✓ | ✗ | ✗ | ✗ |
        """),
        trap("""
        Mock **I-37**: "class se-package boleh, beda package (termasuk subclass) gak boleh" → **default** (gak pakai modifier).
        Mock **I-38**: method di `B` bisa akses `j` (`protected`) dari `A` plus `k`, `m` milik sendiri, tapi **bukan** `i` (`private` milik `A`).
        """)),

    slide("Subclass gak boleh mempersempit",
        compare(
            cmp("public jadi default", "bad", """
            class A { public void m() { } }
            class B extends A {
              void m() { }   // lebih sempit → error
            }
            """, run={"classes": "class A { public void m() { } }\nclass B extends A {\n  void m() { }\n}", "main": ""}, expect="COMPILE_ERROR"),
            cmp("protected jadi public", "good", """
            class A { protected void m() { } }
            class B extends A {
              public void m() { }   // diperluas: boleh
            }
            """, run={"classes": "class A { protected void m() { } }\nclass B extends A {\n  public void m() { }\n}", "main": 'new B().m();\nSystem.out.println("ok");'}, expect="ok\n")),
        tutor("Urutan lebarnya: `private` < default < `protected` < `public`. Override boleh **sama atau lebih lebar**, gak boleh lebih sempit.")),

    slide("Modifier final",
        md("""
        | `final` di… | Artinya |
        |---|---|
        | class | **gak bisa diturunin** (contoh: `String`, `Math`) |
        | method | **gak bisa di-override** |
        | variabel | **konstanta**, gak bisa diubah setelah dikasih nilai |
        """),
        compare(
            cmp("Nurunin class final", "bad", """
            final class A { }
            class B extends A { }   // error
            """, run={"classes": "final class A { }\nclass B extends A { }", "main": ""}, expect="COMPILE_ERROR"),
            cmp("Class biasa", "good", """
            class A { }
            class B extends A { }   // boleh
            """, run={"classes": "class A { }\nclass B extends A { }", "main": 'System.out.println(new B() instanceof A);'}, expect="true\n")),
        trap("Mock 11-63: class yang **gak bisa** di-extend → `final class A { }`. Kalau constructor-nya `private` juga, class itu praktis gak bisa diturunin (subclass gak bisa manggil `super()`).")),

    slide("Cek diri sendiri",
        quiz("`new C();` nge-print apa?", ["`C`", "`A B C`", "`C B A`", "`A C`"], 1, """
        Constructor chaining jalan dari **atas**: `C()` → diem-diem `super()` → `B()` → `super()` → `A()`. Yang nge-print duluan `A`, terus `B`, terus `C`.
        """, code="""
        class A { A() { System.out.print("A "); } }
        class B extends A { B() { System.out.print("B "); } }
        class C extends B { C() { System.out.print("C"); } }
        """, run={"classes": 'class A { A() { System.out.print("A "); } }\nclass B extends A { B() { System.out.print("B "); } }\nclass C extends B { C() { System.out.print("C"); } }', "main": "new C();"}, expect="A B C"),
        quiz("Outputnya?", ["`10`", "`20`", "`30`", "`0`"], 2, """
        Waktu `new Y()`, constructor `X()` jalan dulu dan manggil `set(10)`. Dynamic binding → yang jalan `Y.set`, jadi `v = 3 * 10 = 30`. Terus `print` nge-print 30.
        """, code="""
        class X {
          int v;
          X() { set(10); }
          void set(int i) { v = 2 * i; }
        }
        class Y extends X {
          @Override void set(int i) { v = 3 * i; }
        }
        System.out.println(new Y().v);
        """, run={"classes": "class X {\n  int v;\n  X() { set(10); }\n  void set(int i) { v = 2 * i; }\n}\nclass Y extends X {\n  @Override void set(int i) { v = 3 * i; }\n}", "main": "System.out.println(new Y().v);"}, expect="30\n"),
        quiz("`list` isinya `[5, 6, 7]` (Integer). Abis `list.remove(1);` jadi?", ["`[6, 7]`", "`[5, 7]`", "`[5, 6]`", "error"], 1, """
        `remove(1)` dengan argumen `int` = hapus **index 1** = angka 6 → `[5, 7]`.
        """, code="""
        ArrayList<Integer> list = new ArrayList<>(Arrays.asList(5, 6, 7));
        list.remove(1);
        System.out.println(list);
        """, run={"imports": "import java.util.*;", "main": "ArrayList<Integer> list = new ArrayList<>(Arrays.asList(5, 6, 7));\nlist.remove(1);\nSystem.out.println(list);"}, expect="[5, 7]\n"),
        quiz("Mana yang **compile error**?",
             ["`Object o = new Kucing();`", "`Hewan h = new Kucing();`", "`Kucing k = new Hewan();`", "`Hewan h = (Hewan) new Kucing();`"], 2, """
        Subtype boleh masuk ke variabel supertype (kucing **adalah** hewan), tapi gak sebaliknya. `Kucing k = new Hewan();` → compile error.
        """),
        quiz("Pilih **semua** yang bener soal overriding.",
             ["Header method-nya harus sama", "Method `private` bisa di-override", "Method `static` di-override pakai dynamic binding",
              "Override boleh bikin akses lebih lebar"], [0, 3], """
        `private` gak keliatan, jadi gak bisa di-override. `static` cuma **hidden**, gak ada dynamic binding. Akses boleh **lebih lebar**, gak boleh lebih sempit.
        """)),
]
