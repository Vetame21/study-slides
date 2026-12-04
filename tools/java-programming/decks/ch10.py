r"""Chapter 10 · Thinking in Objects, as a tutor-style deck (Indonesian, the way the tutor chat teaches).
Order follows the class lecture; the words, examples and checks are our own. Built by make_learn.py."""
from blocks import *  # noqa: F401,F403

CHAPTER = 10
TITLE = "Thinking in Objects"
SUB = "Dari class yang sekadar jalan, ke class yang enak dipake ulang"

STACK = """class StackOfIntegers {
  private int[] elements;
  private int size;

  public StackOfIntegers() { this(16); }
  public StackOfIntegers(int capacity) { elements = new int[capacity]; }

  public void push(int value) {
    if (size >= elements.length) {               // penuh? bikin array 2x lebih gede
      int[] temp = new int[elements.length * 2];
      System.arraycopy(elements, 0, temp, 0, elements.length);
      elements = temp;
    }
    elements[size++] = value;
  }
  public int pop()  { return elements[--size]; }
  public int peek() { return elements[size - 1]; }
  public boolean empty() { return size == 0; }
  public int getSize() { return size; }
}"""

SLIDES = [
    section("Thinking in Objects", "Bab 9 ngajarin **cara** bikin class. Bab ini soal **class apa** yang perlu dibikin, plus class-class yang udah disiapin Java."),

    slide("Masalah pembuka",
        md("""
        Lu mau ngitung cicilan pinjaman. Dua-duanya jalan. Kalau temen lu mau make, mana yang lu kasih?
        """),
        compare(
            cmp("Method doang", "bad", """
            double bayar = monthlyPayment(1000, 2.5, 5);
            double total = totalPayment(1000, 2.5, 5);
            // angka yang sama dioper terus-terusan.
            // 1000 itu jumlah pinjaman atau bunganya?
            """),
            cmp("Satu object", "good", """
            Loan loan = new Loan(2.5, 5, 1000);
            double bayar = loan.getMonthlyPayment();
            double total = loan.getTotalPayment();
            // datanya dibawa object-nya sendiri
            """)),
        tutor("""
        Yang kanan menang. Datanya **dibungkus sekali** waktu `new`, abis itu tinggal tanya ke object-nya. Gak ada lagi angka yang ketuker urutannya.
        """)),

    slide("Target bab ini",
        goals("Jelasin **abstraksi** dan **enkapsulasi** pakai contoh `Loan`",
              "Bedain gaya **prosedural** sama **OOP**",
              "Nyebut hubungan class: **association, aggregation, composition**",
              "Bikin dan nge-trace class **stack**",
              "Make **wrapper class**, autoboxing, `BigInteger`, `BigDecimal`",
              "Nguasain jebakan **String**: immutable, `==`, `+`, `split`, regex",
              "Make **StringBuilder**, termasuk `length` vs `capacity`"),
        tutor("Bab ini **paling banyak jebakan output** di ujian, terutama bagian String. Jadi pelan-pelan aja.")),

    section("Abstraksi class", "Tau **apa** yang dilakuin class. **Gimana** caranya? Itu urusan dalemnya."),

    slide("Dua sisi sebuah class",
        cards(("Pembuat class", "Nulis isinya, terus ngejelasin method `public`-nya ngapain aja."),
              ("Pemakai class", "Baca penjelasannya, terus pake. Gak perlu tau isinya."),
              ("Kontrak", "Field, constructor, sama method `public` beserta janjinya. Ini yang dipegang pemakai."),
              ("Enkapsulasi", "Isi dalemnya (field `private`, rumus) **disembunyiin** di balik kontrak itu.")),
        tutor("""
        Kayak **HP**: lu tau tombol volume buat apa, tapi gak perlu ngerti chip di dalemnya. Pabriknya bisa ganti chip, dan cara lu make HP tetep sama.
        """)),

    slide("Desain dulu, baru nulis",
        md("""
        Sebelum nulis kode, tulis dulu **kontraknya**: class ini ditanya apa aja?

        | Method `Loan` | Janjinya |
        |---|---|
        | `Loan(rate, years, amount)` | bikin pinjaman |
        | `getMonthlyPayment()` | cicilan per bulan |
        | `getTotalPayment()` | total yang dibayar |
        | `getLoanAmount()` / `setLoanAmount(x)` | baca / ganti jumlah pinjaman |
        """),
        code("""
        class Loan {
          private double annualInterestRate;   // disembunyiin
          private int numberOfYears;           // disembunyiin
          private double loanAmount;           // disembunyiin

          public Loan(double rate, int years, double amount) {
            annualInterestRate = rate; numberOfYears = years; loanAmount = amount;
          }
          public double getMonthlyPayment() {
            double r = annualInterestRate / 1200;   // 2.5 % per tahun -> per bulan
            return loanAmount * r / (1 - 1 / Math.pow(1 + r, numberOfYears * 12));
          }
          public double getTotalPayment() { return getMonthlyPayment() * numberOfYears * 12; }
        }
        """),
        tutor("Pemakai cuma liat baris-baris `public`. Kalau suatu hari rumusnya diganti, program yang manggil `getMonthlyPayment()` **gak perlu diubah sama sekali**.")),

    slide("Contoh: make class Loan",
        code("""
        Loan loan = new Loan(2.5, 5, 1000);
        System.out.printf("Per bulan: %.2f%n", loan.getMonthlyPayment());
        System.out.printf("Total:     %.2f%n", loan.getTotalPayment());
        """, out="""
        Per bulan: 17.75
        Total:     1064.84
        """, run={"classes": """class Loan {
  private double annualInterestRate; private int numberOfYears; private double loanAmount;
  public Loan(double rate, int years, double amount) { annualInterestRate = rate; numberOfYears = years; loanAmount = amount; }
  public double getMonthlyPayment() { double r = annualInterestRate / 1200; return loanAmount * r / (1 - 1 / Math.pow(1 + r, numberOfYears * 12)); }
  public double getTotalPayment() { return getMonthlyPayment() * numberOfYears * 12; }
}""", "main": """Loan loan = new Loan(2.5, 5, 1000);
System.out.printf("Per bulan: %.2f%n", loan.getMonthlyPayment());
System.out.printf("Total:     %.2f%n", loan.getTotalPayment());"""}),
        trap("""
        Soal yang bilang "pemakai gak tergantung sama **implementasi**-nya" atau "**nyembunyiin detail**" → jawabannya **abstraksi / enkapsulasi**.
        """)),

    section("Prosedural vs berorientasi object", "Bedanya ada di **siapa yang bawa datanya**."),

    slide("Apa yang berubah?",
        compare(
            cmp("Prosedural", "bad", """
            // data sama method kepisah
            double bmi = getBMI(70, 1.75);
            String status = getStatus(bmi);
            """),
            cmp("OOP", "good", """
            // object bawa datanya sendiri
            BMI b = new BMI("Andi", 70, 1.75);
            b.getBMI();
            b.getStatus();
            """)),
        md("""
        | | Prosedural | OOP |
        |---|---|---|
        | Data | kepisah dari method | **tinggal bareng** method-nya di object |
        | Manggilnya | data dioper lewat argumen | object-nya udah pegang datanya |
        | Dipake ulang | copas fungsi + variabel | tinggal `new` class-nya |
        """),
        tutor("Kayak **dompet**: daripada uang sama KTP dipegang kepisah terus dioper-oper, semuanya masuk satu dompet. Ke mana pun dompetnya pergi, isinya ikut.")),

    section("Hubungan antar class", "Tanya dulu: A **ngapain** B? A **punya** B? Atau A **adalah** B?"),

    slide("Empat jenis hubungan",
        md("""
        | Hubungan | Kalimatnya | Contoh | Di kode |
        |---|---|---|---|
        | **association** | A **ngapain** B | mahasiswa **ngambil** matkul | method / field |
        | **aggregation** | A **punya** B, B bisa hidup sendiri | klub **punya** anggota | field |
        | **composition** | A **punya** B, B **ikut mati** tanpa A | rumah **punya** kamar | field |
        | **inheritance** | A **adalah** B | mahasiswa **adalah** orang | `extends` (Bab 11) |
        """),
        md("""
        Di diagram UML, aggregation digambar pakai **berlian kosong ◇** dan composition pakai **berlian penuh ◆**. Berliannya nempel di sisi class **pemilik**.
        """),
        tutor("""
        Cara bedain aggregation vs composition: "Kalau pemiliknya dihapus, bagiannya masih masuk akal gak?"
        - Anggota tanpa klub → masih orang → **aggregation**
        - Kamar tanpa rumah → gak ada → **composition**
        """)),

    slide("\"Punya\" di kode = sebuah field",
        code("""
        class Name    { String first, last; }
        class Address { String street, city; }

        class Student {
          private Name name;          // Student punya Name     (composition)
          private Address address;    // Student punya Address  (aggregation)
        }
        """),
        md("""
        Di Java, **aggregation dan composition ditulis sama persis**: dua-duanya field. Bedanya cuma di **arti**-nya: bagiannya boleh dipake object lain atau gak.
        """),
        trap("Soal \"hubungan **has-a** diwujudkan pakai apa?\" → **data field**. Bukan `extends`, itu buat **is-a**.")),

    slide("Class yang punya tipe dirinya sendiri",
        code("""
        class Person {
          private String name;
          private Person supervisor;   // atasannya juga Person
          private Person[] team;       // lebih dari satu? pakai array
        }
        """),
        md("""
        Boleh banget: field **bertipe class-nya sendiri**. Isinya cuma **referensi** ke object lain, jadi gak bikin object di dalem object tanpa ujung.
        """),
        tutor("Ini dasar **linked list** nanti: tiap `Node` nyimpen `Node next`.")),

    section("Ngedesain class: Stack", "Satu contoh lengkap, dari kontrak sampai isi dalemnya."),

    slide("Contoh: stack",
        md("""
        **Stack** itu tumpukan piring: yang **masuk terakhir keluar duluan** (LIFO, *last in first out*).

        | Method | Kerjanya |
        |---|---|
        | `push(x)` | taruh `x` di paling atas |
        | `pop()` | **ambil** yang paling atas, terus balikin nilainya |
        | `peek()` | **liat** yang paling atas, **gak** diambil |
        | `empty()` | kosong gak? |
        | `getSize()` | ada berapa |
        """),
        tutor("Kontrak dulu. Pemakai cuma butuh tabel ini, gak peduli dalemnya array atau yang lain.")),

    slide("Isi dalem stack",
        code(STACK),
        trace("""
        StackOfIntegers s = new StackOfIntegers();
        s.push(10);
        s.push(20);
        s.push(30);
        System.out.println(s.pop());
        System.out.println(s.peek());
        System.out.println(s.getSize());
        """, [
            (1, [["s", "[ ]  size 0"]], "", "Stack kosong: array-nya udah ada, `size` masih 0."),
            (2, [["s", "[10]  size 1"]], "", "`push` naruh 10 di `elements[0]`, terus `size++`."),
            (3, [["s", "[10, 20]  size 2"]], "", "20 ditaruh di atas 10."),
            (4, [["s", "[10, 20, 30]  size 3"]], "", "Sekarang 30 yang paling atas."),
            (5, [["s", "[10, 20]  size 2"]], "30\n", "`pop`: `--size` dulu, terus balikin `elements[2]` = 30. Masuk terakhir, keluar duluan."),
            (6, [["s", "[10, 20]  size 2"]], "30\n20\n", "`peek` nunjukin yang paling atas (20) tapi **gak** ngambil."),
            (7, [["s", "[10, 20]  size 2"]], "30\n20\n2\n", "Sisa dua, soalnya `peek` gak ngambil apa-apa."),
        ], {"classes": STACK, "main": "StackOfIntegers s = new StackOfIntegers();\ns.push(10);\ns.push(20);\ns.push(30);\n"
                                     "System.out.println(s.pop());\nSystem.out.println(s.peek());\nSystem.out.println(s.getSize());"}),
        trap("""
        `pop()` di dalem `println` tetep **ngambil** elemennya. Jadi `System.out.println(s.pop() + " " + s.pop());` nge-pop **dua kali**, dari kiri ke kanan.
        """),
        quiz("Ini nge-print apa?", ["`3 2`", "`4 2`", "`4 3`", "`2 1`"], 1, """
        Gambar tumpukannya: push 1, 2, 3 → `[1, 2, 3]`. `pop()` → `[1, 2]`. `push(4)` → `[1, 2, 4]`.
        `pop()` pertama ngasih **4**, yang kedua ngasih **2**. Jadi `4 2`.
        """, code="""
        StackOfIntegers s = new StackOfIntegers();
        s.push(1); s.push(2); s.push(3);
        s.pop();
        s.push(4);
        System.out.println(s.pop() + " " + s.pop());
        """, run={"classes": STACK, "main": "StackOfIntegers s = new StackOfIntegers();\ns.push(1); s.push(2); s.push(3);\ns.pop();\ns.push(4);\n"
                                         'System.out.println(s.pop() + " " + s.pop());'}, expect="4 2\n")),

    section("Wrapper class", "Primitive yang dibungkus jadi object."),

    slide("Kenapa butuh wrapper?",
        md("""
        `int`, `double`, `char`… itu **bukan object**. Padahal banyak tempat yang **cuma nerima object**, misalnya `ArrayList` (Bab 11). Solusinya, bungkus pakai **wrapper class**:

        | Primitive | Wrapper |
        |---|---|
        | `byte` `short` `long` `float` `double` `boolean` | `Byte` `Short` `Long` `Float` `Double` `Boolean` |
        | `int` | **`Integer`** ← bukan `Int` |
        | `char` | **`Character`** ← bukan `Char` |
        """),
        trap("Yang namanya beda cuma dua: **`Integer`** dan **`Character`**. Sisanya tinggal huruf depannya dibesarin.")),

    slide("Integer dan Double",
        code("""
        Integer a = Integer.valueOf(42);           // bungkus
        int x = a.intValue();                      // buka lagi
        int y = Integer.parseInt("123");           // String -> int
        double d = Double.parseDouble("3.5");      // String -> double
        System.out.println(x + y);
        System.out.println(d * 2);
        System.out.println(Integer.MAX_VALUE);
        System.out.println(a.compareTo(50));       // 42 < 50 -> negatif
        """, out="""
        165
        7.0
        2147483647
        -1
        """, run=True),
        cards(("`valueOf(...)`", "bikin object wrapper"),
              ("`xxxValue()`", "`intValue()`, `doubleValue()`… buka jadi primitive"),
              ("`parseXxx(s)`", "String → primitive"),
              ("`compareTo`", "negatif / 0 / positif"))),

    slide("parseInt pakai basis",
        md("""
        `Integer.parseInt(s, basis)` baca string dalam **basis** tertentu, terus hasilnya angka biasa (desimal).
        """),
        code("""
        System.out.println(Integer.parseInt("11", 2));     // biner
        System.out.println(Integer.parseInt("12", 8));     // oktal
        System.out.println(Integer.parseInt("1A", 16));    // heksa
        System.out.println(Integer.toBinaryString(10));    // kebalikannya
        System.out.println(Integer.toHexString(255));
        """, out="""
        3
        10
        26
        1010
        ff
        """, run=True),
        tutor("""
        Cara ngitungnya: `"12"` basis 8 = 1×8 + 2 = **10**. `"1A"` basis 16 = 1×16 + 10 = **26**.
        Kalau string-nya gak valid buat basis itu (misal `parseInt("12", 2)`), Java ngelempar **`NumberFormatException`**.
        """)),

    slide("Boxing dan unboxing",
        md("""
        Java ngebungkus dan ngebuka **otomatis**:
        - **autoboxing**: `int` → `Integer`, waktu butuh object
        - **unboxing**: `Integer` → `int`, waktu butuh angka
        """),
        trace("""
        Integer a = 5;
        int b = a + 3;
        Integer[] arr = {1, 2, 3};
        System.out.println(arr[0] + arr[1] + arr[2]);
        """, [
            (1, [["a", "Integer(5)"]], "", "Autoboxing: 5 dibungkus jadi object `Integer`."),
            (2, [["a", "Integer(5)"], ["b", "8"]], "", "Unboxing: `a` dibuka jadi 5, terus ditambah 3."),
            (3, [["a", "Integer(5)"], ["b", "8"], ["arr", "{1, 2, 3} (Integer)"]], "", "Tiap angka di-autobox jadi `Integer`."),
            (4, [["a", "Integer(5)"], ["b", "8"], ["arr", "{1, 2, 3} (Integer)"]], "6\n", "Di-unbox lagi biar bisa dijumlah: 1 + 2 + 3 = 6."),
        ], {"main": "Integer a = 5;\nint b = a + 3;\nInteger[] arr = {1, 2, 3};\nSystem.out.println(arr[0] + arr[1] + arr[2]);"})),

    slide("Jebakan == di wrapper",
        code("""
        Integer a = 127, b = 127;
        Integer c = 128, d = 128;
        System.out.println(a == b);
        System.out.println(c == d);
        System.out.println(c.equals(d));
        """, out="""
        true
        false
        true
        """, run=True),
        trap("""
        `==` di object ngebandingin **alamat**, bukan nilai. Java nyimpen cache `Integer` dari **-128 sampai 127**, jadi di rentang itu kebetulan object-nya sama → `true`. Mulai 128, object-nya beda → `false`.
        **Aturan aman: bandingin isi wrapper pakai `equals`.**
        """)),

    section("BigInteger dan BigDecimal", "Angka yang terlalu gede, atau desimal yang harus pas."),

    slide("BigInteger: segede apa pun",
        md("""
        `long` mentok di sekitar 9,2 × 10¹⁸. Lewat dari itu, pakai **`BigInteger`** (`java.math`). Gak ada batasnya.
        """),
        code("""
        BigInteger f = BigInteger.ONE;
        for (int i = 1; i <= 30; i++)
          f = f.multiply(BigInteger.valueOf(i));   // gak bisa pakai *
        System.out.println("30! = " + f);
        System.out.println(new BigInteger("99999999999999999999").add(BigInteger.ONE));
        """, out="""
        30! = 265252859812191058636308480000000
        100000000000000000000
        """, run={"imports": "import java.math.BigInteger;", "main": """BigInteger f = BigInteger.ONE;
for (int i = 1; i <= 30; i++)
  f = f.multiply(BigInteger.valueOf(i));   // gak bisa pakai *
System.out.println("30! = " + f);
System.out.println(new BigInteger("99999999999999999999").add(BigInteger.ONE));"""}),
        tutor("Operator `+ - * /` **gak bisa** dipake. Pakainya method: `add`, `subtract`, `multiply`, `divide`, `remainder`, `compareTo`.")),

    slide("BigDecimal: desimal yang pas",
        compare(
            cmp("double", "bad", """
            System.out.println(1.0 - 0.9);
            """, out="0.09999999999999998", run=True),
            cmp("BigDecimal", "good", """
            BigDecimal a = new BigDecimal("1.0");
            BigDecimal b = new BigDecimal("0.9");
            System.out.println(a.subtract(b));
            """, out="0.1", run={"imports": "import java.math.BigDecimal;", "main": """BigDecimal a = new BigDecimal("1.0");
BigDecimal b = new BigDecimal("0.9");
System.out.println(a.subtract(b));"""})),
        code("""
        BigDecimal satu = new BigDecimal("1"), tiga = new BigDecimal("3");
        System.out.println(satu.divide(tiga, 20, RoundingMode.HALF_UP));
        System.out.println(satu.divide(tiga));   // gak ada ujungnya!
        """, out="""
        0.33333333333333333333
        Exception in thread "main" java.lang.ArithmeticException: Non-terminating decimal expansion...
        """, run={"imports": "import java.math.*;", "main": """BigDecimal satu = new BigDecimal("1"), tiga = new BigDecimal("3");
System.out.println(satu.divide(tiga, 20, RoundingMode.HALF_UP));
System.out.println(satu.divide(tiga));"""}, expect="EXC:ArithmeticException"),
        trap("""
        `divide` yang hasilnya desimal **tak berujung** (1/3) tanpa ngasih skala → **`ArithmeticException`**. Kasih jumlah digit + cara pembulatan.
        Bikin `BigDecimal` dari **String** (`"0.9"`), jangan dari `double` (`0.9`), soalnya `double`-nya sendiri udah gak pas.
        """)),

    slide("Awas: dua-duanya immutable",
        compare(
            cmp("Hasilnya kebuang", "bad", """
            BigInteger x = new BigInteger("3");
            x.add(new BigInteger("4"));
            System.out.println(x);
            """, out="3", run={"imports": "import java.math.BigInteger;", "main": 'BigInteger x = new BigInteger("3");\nx.add(new BigInteger("4"));\nSystem.out.println(x);'}),
            cmp("Disimpen lagi", "good", """
            BigInteger x = new BigInteger("3");
            x = x.add(new BigInteger("4"));
            System.out.println(x);
            """, out="7", run={"imports": "import java.math.BigInteger;", "main": 'BigInteger x = new BigInteger("3");\nx = x.add(new BigInteger("4"));\nSystem.out.println(x);'})),
        tutor("**Immutable** = object-nya gak pernah berubah. `add` gak ngubah `x`, tapi **bikin object baru**. Kalau gak lu tampung, hasilnya ilang. Ini sama kayak `String`, `Integer`, `Double`.")),

    section("Class String", "Bagian yang paling sering keluar jadi soal output."),

    slide("String itu immutable",
        trace("""
        String s = "Java";
        String t = s;
        s = s + "!";
        s.toUpperCase();
        System.out.println(s + " " + t);
        """, [
            (1, [["s", "→ \"Java\""]], "", "`s` nunjuk ke object `\"Java\"`."),
            (2, [["s", "→ \"Java\""], ["t", "→ \"Java\" (object yang sama)"]], "", "`t` nunjuk ke object **yang sama**."),
            (3, [["s", "→ \"Java!\" (object baru)"], ["t", "→ \"Java\""]], "", "`+` bikin object **baru**. `\"Java\"` yang lama gak berubah, `t` masih nunjuk ke situ."),
            (4, [["s", "→ \"Java!\""], ["t", "→ \"Java\""]], "", "`toUpperCase()` juga bikin object baru… tapi gak ditampung, jadi kebuang."),
            (5, [["s", "→ \"Java!\""], ["t", "→ \"Java\""]], "Java! Java\n", "Jadi tetep huruf kecil."),
        ], {"main": 'String s = "Java";\nString t = s;\ns = s + "!";\ns.toUpperCase();\nSystem.out.println(s + " " + t);'}),
        trap("Method String (`toUpperCase`, `replace`, `trim`, `concat`…) **gak pernah ngubah** string aslinya. Harus `s = s.toUpperCase();`.")),

    slide("String pool dan ==",
        code("""
        String s1 = "Welcome";                // literal -> masuk pool
        String s2 = "Welcome";                // ketemu di pool, dipake ulang
        String s3 = new String("Welcome");    // new -> selalu object baru
        System.out.println(s1 == s2);
        System.out.println(s1 == s3);
        System.out.println(s1.equals(s3));
        System.out.println(s1 == s3.intern());
        """, out="""
        true
        false
        true
        true
        """, run=True),
        md("""
        | Cara bikin | Masuk pool? | `==` sama literal lain |
        |---|---|---|
        | `"Welcome"` (literal) | **iya**, dipake bareng (*interned*) | `true` |
        | `new String("Welcome")` | **gak**, object baru | `false` |
        | `s.intern()` | balikin versi pool-nya | `true` |
        """),
        tutor("`==` = **alamatnya sama?** `equals` = **isinya sama?** Buat ngecek isi String, selalu pakai `equals`.")),

    slide("+ jalan dari kiri ke kanan",
        code("""
        System.out.println("Java" + 1 + 2);
        System.out.println(1 + 2 + "Java");
        System.out.println("Java" + (1 + 2));
        System.out.println('a' + 'b');
        System.out.println("" + 'a' + 'b');
        """, out="""
        Java12
        3Java
        Java3
        195
        ab
        """, run=True),
        trap("""
        Begitu ketemu String, **semua `+` setelahnya jadi sambung teks**. Sebelum ketemu String, `+` masih ngitung angka.
        `char + char` itu **angka** (97 + 98 = 195), bukan teks. Biar jadi teks, mulai dari `""`.
        """),
        quiz('`"Come" + 7 + (5 + 6)` hasilnya?', ["`Come711`", "`Come18`", "`Come756`", "`Come7 11`"], 0, """
        Kurung dulu: `5 + 6` = 11. Terus dari kiri: `"Come" + 7` = `"Come7"`, lalu `+ 11` = **`Come711`**.
        """, code='System.out.println("Come" + 7 + (5 + 6));', run=True, expect="Come711\n")),

    slide("Method String yang sering keluar",
        code("""
        String s = "Study in SCUT";
        System.out.println(s.length());
        System.out.println(s.charAt(6));
        System.out.println(s.substring(1, 3));
        System.out.println(s.substring(9));
        System.out.println(s.indexOf("in"));
        System.out.println(s.indexOf('z'));
        System.out.println(s.toLowerCase());
        """, out="""
        13
        i
        tu
        SCUT
        6
        -1
        study in scut
        """, run=True),
        trap("""
        - Index mulai dari **0**. `charAt(6)` = huruf ke-7.
        - `substring(a, b)` ngambil dari `a` sampai **sebelum** `b` → panjangnya `b - a`. `substring(1, 3)` = 2 huruf: `"tu"`.
        - `indexOf` yang gak ketemu → **-1**, bukan error.
        """)),

    slide("Ngeganti dan motong",
        code(r"""
        System.out.println("Java".replace('a', 'o'));
        System.out.println("a1b22c".replaceAll("\\d", "#"));
        System.out.println("a1b22c".replaceAll("\\d+", "#"));
        System.out.println("a1b22c".replaceFirst("\\d", "#"));
        String[] t = "x-y--z--".split("-");
        System.out.println(t.length + " " + java.util.Arrays.toString(t));
        """, out="""
        Jovo
        a#b##c
        a#b#c
        a#b22c
        4 [x, y, , z]
        """, run=True),
        trap("""
        - `\\d` = **satu** digit, `\\d+` = **satu atau lebih** digit berurutan. `"22"` kena `#` dua kali vs sekali.
        - `split`: dua pemisah nempel → ada string **kosong** di tengah. Tapi string kosong di **ujung** dibuang.
        """)),

    slide("Cocokin pakai pola (regex)",
        md("""
        | Pola | Artinya | Cocok sama |
        |---|---|---|
        | `.` | karakter apa aja | `a`, `7`, `#` |
        | `\\d` | satu digit | `5` |
        | `\\w` | huruf/angka/`_` | `x`, `9` |
        | `\\s` | spasi | ` ` |
        | `[abc]` / `[a-z]` | salah satu dari daftar | `b` |
        | `X*` `X+` `X?` | 0+ kali, 1+ kali, 0 atau 1 kali | |
        | `X{3}` `X{2,4}` | pas 3 kali, 2 sampai 4 kali | |
        """),
        code(r"""
        System.out.println("440-02-4534".matches("\\d{3}-\\d{2}-\\d{4}"));
        System.out.println("Java".matches("J.*"));
        System.out.println("A,B;C;D".split("[,;]").length);
        """, out="""
        true
        true
        4
        """, run=True),
        tutor("Di kode Java, backslash ditulis **dua kali** (`\"\\\\d\"`), soalnya `\\` di dalem string itu karakter escape.")),

    slide("String ↔ angka ↔ array",
        code("""
        char[] cs = "Java".toCharArray();           // String -> char[]
        cs[0] = 'L';
        System.out.println(new String(cs));         // char[] -> String
        System.out.println(String.valueOf(3.5) + 1);   // angka -> String
        System.out.println(Integer.parseInt("3") + 1); // String -> angka
        System.out.println(String.format("%.2f|%5d|%s", 3.14159, 42, "ok"));
        """, out="""
        Lava
        3.51
        4
        3.14|   42|ok
        """, run=True),
        cards(("`toCharArray()`", "String → `char[]`, bisa diubah-ubah"),
              ("`new String(chars)`", "`char[]` → String"),
              ("`String.valueOf(x)`", "apa aja → String"),
              ("`String.format`", "kayak `printf`, tapi hasilnya String"))),

    section("StringBuilder", "String yang **bisa diubah**."),

    slide("Kenapa butuh class lain?",
        compare(
            cmp("String di loop", "bad", """
            String s = "";
            for (int i = 0; i < 5; i++)
              s += i;          // tiap putaran bikin object baru
            System.out.println(s);
            """, out="01234", run=True),
            cmp("StringBuilder", "good", """
            StringBuilder sb = new StringBuilder();
            for (int i = 0; i < 5; i++)
              sb.append(i);    // ngubah object yang sama
            System.out.println(sb);
            """, out="01234", run=True)),
        md("""
        | Method | Kerjanya |
        |---|---|
        | `append(x)` | tambah di belakang |
        | `insert(i, x)` | sisipin di index `i` |
        | `delete(a, b)` / `deleteCharAt(i)` | hapus `a` sampai sebelum `b` / satu huruf |
        | `replace(a, b, s)` | ganti `a` sampai sebelum `b` jadi `s` |
        | `reverse()` | dibalik |
        | `setCharAt(i, c)` | ganti satu huruf |
        | `toString()` | jadiin String |
        """),
        tutor("Hasilnya sama, tapi `String` bikin 6 object, sedangkan `StringBuilder` cuma ngubah satu object. Di loop gede, bedanya kerasa banget.")),

    slide("Trace StringBuilder",
        trace("""
        StringBuilder sb = new StringBuilder("Java");
        sb.append(" is fun");
        sb.insert(0, "I think ");
        sb.delete(8, 13);
        sb.reverse();
        System.out.println(sb);
        """, [
            (1, [["sb", "\"Java\""]], "", "Isinya `\"Java\"`."),
            (2, [["sb", "\"Java is fun\""]], "", "`append` nambah di belakang."),
            (3, [["sb", "\"I think Java is fun\""]], "", "`insert(0, …)` nyisipin di paling depan."),
            (4, [["sb", "\"I think is fun\""]], "", "`delete(8, 13)` hapus index 8 sampai 12: `\"Java \"`."),
            (5, [["sb", "\"nuf si kniht I\""]], "", "`reverse` ngebalik **object yang sama**, gak bikin baru."),
            (6, [["sb", "\"nuf si kniht I\""]], "nuf si kniht I\n", "`println` manggil `toString()`."),
        ], {"main": 'StringBuilder sb = new StringBuilder("Java");\nsb.append(" is fun");\nsb.insert(0, "I think ");\n'
                    'sb.delete(8, 13);\nsb.reverse();\nSystem.out.println(sb);'}),
        trap("Beda sama String: method `StringBuilder` **ngubah object-nya langsung**. `sb.reverse();` tanpa ditampung pun udah kebalik.")),

    slide("length vs capacity",
        code("""
        StringBuilder a = new StringBuilder();
        StringBuilder b = new StringBuilder("Welcome to Java");
        System.out.println(a.length() + " " + a.capacity());
        System.out.println(b.length() + " " + b.capacity());
        a.append("12345678901234567");   // 17 huruf, lewat dari 16
        System.out.println(a.length() + " " + a.capacity());
        b.trimToSize();
        System.out.println(b.capacity());
        """, out="""
        0 16
        15 31
        17 34
        15
        """, run=True),
        md("""
        | | Artinya |
        |---|---|
        | `length()` | jumlah huruf yang **beneran ada** |
        | `capacity()` | ukuran **tempat** yang udah disiapin |
        | `new StringBuilder()` | capacity **16** |
        | `new StringBuilder(s)` | capacity **16 + panjang `s`** |
        | kepenuhan | capacity baru = **(lama + 1) × 2** |
        """),
        trap("`charAt(i)` cuma boleh `i < length()`, **bukan** `< capacity()`. Kalau lewat → `StringIndexOutOfBoundsException`.")),

    slide("Soal: palindrom dalam kalimat",
        md("""
        **Tugasnya:** cek apakah kalimat itu palindrom kalau **cuma huruf dan angka** yang dihitung (spasi, koma, besar-kecil huruf diabaikan).
        """),
        flow("Saring: ambil cuma huruf/angka pakai `Character.isLetterOrDigit`, masukin ke `StringBuilder`",
             "Samain besar-kecil hurufnya pakai `toLowerCase()`",
             "Balik pakai `reverse()`, terus bandingin pakai `equals`"),
        code("""
        public static boolean isPalindrome(String s) {
          StringBuilder sb = new StringBuilder();
          for (char c : s.toCharArray())
            if (Character.isLetterOrDigit(c)) sb.append(c);
          String clean = sb.toString().toLowerCase();
          String back = new StringBuilder(clean).reverse().toString();
          return clean.equals(back);
        }

        System.out.println(isPalindrome("Ah, Satan sees Natasha"));
        System.out.println(isPalindrome("Java"));
        """, out="""
        true
        false
        """, run={"extra": """public static boolean isPalindrome(String s) {
  StringBuilder sb = new StringBuilder();
  for (char c : s.toCharArray())
    if (Character.isLetterOrDigit(c)) sb.append(c);
  String clean = sb.toString().toLowerCase();
  String back = new StringBuilder(clean).reverse().toString();
  return clean.equals(back);
}""", "main": 'System.out.println(isPalindrome("Ah, Satan sees Natasha"));\nSystem.out.println(isPalindrome("Java"));'}),
        trap("Kenapa `new StringBuilder(clean).reverse()` dan bukan `sb.reverse()`? Soalnya `reverse` **ngubah `sb` sendiri**. Abis itu kita gak punya versi aslinya lagi buat dibandingin.")),

    slide("Cek diri sendiri",
        quiz("Outputnya?", ["`true true`", "`true false`", "`false true`", "`false false`"], 1, """
        Dua literal yang sama → object yang sama di pool → `true`. `new String` → object baru → `==` jadi `false`.
        """, code="""
        String a = "SCUT", b = "SCUT", c = new String("SCUT");
        System.out.println((a == b) + " " + (a == c));
        """, run=True, expect="true false\n"),
        quiz("Outputnya?", ["`3`", "`4`", "`5`", "`6`"], 1, """
        `"1,,2,3,,"` dipotong pakai `,` → `["1", "", "2", "3", "", ""]`. String kosong di **ujung** dibuang → `["1", "", "2", "3"]` = **4**.
        """, code='System.out.println("1,,2,3,,".split(",").length);', run=True, expect="4\n"),
        quiz("Outputnya?", ["`Javaabc`", "`JAVA`", "`Java`", "`JAVAabc`"], 2, """
        String immutable: `toUpperCase()` sama `concat` bikin object baru yang **gak ditampung**. `s` tetep `"Java"`.
        """, code="""
        String s = "Java";
        s.toUpperCase();
        s.concat("abc");
        System.out.println(s);
        """, run=True, expect="Java\n"),
        quiz("Mana yang **bener** soal `StringBuilder sb = new StringBuilder(\"abc\");`?",
             ["`sb.length()` = 3 dan `sb.capacity()` = 19", "`sb.length()` = 3 dan `sb.capacity()` = 16",
              "`sb.reverse()` gak ngubah `sb`", "`sb.charAt(10)` balikin spasi"], 0, """
        Capacity awal = 16 + panjang string = 19. `reverse()` ngubah `sb` langsung. `charAt(10)` lewat dari `length()` → exception.
        """),
        quiz("`Integer x = 1000, y = 1000;` mana yang **true**?", ["`x == y`", "`x.equals(y)`", "dua-duanya", "gak ada"], 1, """
        1000 di luar cache -128..127, jadi `x` sama `y` object yang **beda** → `==` false. `equals` ngebandingin isi → **true**.
        """, code="""
        Integer x = 1000, y = 1000;
        System.out.println((x == y) + " " + x.equals(y));
        """, run=True, expect="false true\n")),
]
