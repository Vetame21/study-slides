r"""Chapter 12 · Exception Handling and Text I/O, as a tutor-style deck (Indonesian). Built by make_learn.py."""
from blocks import *  # noqa: F401,F403

CHAPTER = 12
TITLE = "Exception Handling and Text I/O"
SUB = "Program gak langsung mati pas ada yang salah, terus bisa baca dan nulis file"

NAIK = """static int bagi(int a, int b) {
  return a / b;
}
static int hitung(int x) {
  int h = bagi(10, x);
  System.out.println("hasil " + h);
  return h;
}"""

SALDO = """class SaldoKurangException extends Exception {
  private double kurang;
  public SaldoKurangException(double kurang) {
    super("Saldo kurang " + kurang);
    this.kurang = kurang;
  }
  public double getKurang() { return kurang; }
}

class Rekening {
  double saldo = 100;
  void tarik(double x) throws SaldoKurangException {
    if (x > saldo) throw new SaldoKurangException(x - saldo);
    saldo -= x;
  }
}"""

FILE_IO = """import java.io.*;
import java.util.Scanner;

public class Main {
  public static void main(String[] args) throws IOException {
    File f = File.createTempFile("skor", ".txt");

    try (PrintWriter out = new PrintWriter(f)) {   // nulis
      out.println("Budi 90");
      out.println("Sari 85");
    }                                              // otomatis close()

    try (Scanner in = new Scanner(f)) {            // baca
      int total = 0;
      while (in.hasNext()) {
        String nama = in.next();
        int nilai = in.nextInt();
        System.out.println(nama + " -> " + nilai);
        total += nilai;
      }
      System.out.println("Total " + total);
    }
    f.delete();
  }
}"""

SLIDES = [
    section("Exception Handling and Text I/O", "Gimana caranya program **gak langsung crash** pas ada error, terus nyimpen dan baca data dari **file**."),

    slide("Masalah pembuka",
        md("User ngetik angka pembagi **0**. Programnya langsung mati, baris sesudahnya gak pernah jalan:"),
        code("""
        int a = 10, b = 0;
        System.out.println(a / b);
        System.out.println("baris ini gak pernah jalan");
        """, out="""
        Exception in thread "main" java.lang.ArithmeticException: / by zero
        """, run=True, expect="EXC:ArithmeticException"),
        tutor("""
        **Exception** = object yang mewakili error **pas program jalan**. Kalau gak ada yang nangkep, program mati dan nge-print *stack trace* kayak di atas.
        Bab ini ngajarin cara **nangkep** exception, terus lanjut jalan.
        """)),

    slide("Target bab ini",
        goals("Pakai **try-catch-finally** dan ngerti alurnya",
              "Bedain **checked** vs **unchecked** exception",
              "Bedain **`throw`** vs **`throws`**",
              "Nge-trace exception yang **naik** lewat beberapa method",
              "Bikin **exception sendiri**",
              "Nulis file pakai **`PrintWriter`**, baca pakai **`Scanner`**",
              "Pakai **try-with-resources**"),
        tutor("Mock sering nanya: **baris mana yang jalan** kalau exception muncul di tengah `try`. Itu inti bab ini.")),

    section("Dasar exception", "Lempar, tangkep, terus lanjut."),

    slide("throw dan catch",
        compare(
            cmp("Cek pakai if", "bad", """
            int a = 10, b = 0;
            if (b != 0)
              System.out.println(a / b);
            else
              System.out.println("Pembagi gak boleh 0");
            System.out.println("lanjut");
            """, out="Pembagi gak boleh 0\nlanjut", run=True),
            cmp("Pakai try-catch", "good", """
            int a = 10, b = 0;
            try {
              System.out.println(a / b);
            } catch (ArithmeticException e) {
              System.out.println("Pembagi gak boleh 0");
            }
            System.out.println("lanjut");
            """, out="Pembagi gak boleh 0\nlanjut", run=True)),
        tutor("""
        Kiri gak salah, tapi kalau errornya muncul **jauh di dalem method lain**, `if` gak bisa ngasih tau pemanggilnya. Exception bisa **dilempar** dari method mana aja dan **ditangkep** di pemanggil.
        """)),

    slide("Lempar sendiri pakai throw",
        code("""
        static int bagi(int a, int b) {
          if (b == 0)
            throw new ArithmeticException("Pembagi gak boleh 0");   // lempar
          return a / b;
        }

        // di main:
        try {
          System.out.println(bagi(10, 2));
          System.out.println(bagi(10, 0));
          System.out.println("gak kesini");
        } catch (ArithmeticException e) {                      // tangkep
          System.out.println("Error: " + e.getMessage());
        }
        """, out="""
        5
        Error: Pembagi gak boleh 0
        """, run={"extra": 'static int bagi(int a, int b) {\n  if (b == 0)\n    throw new ArithmeticException("Pembagi gak boleh 0");\n  return a / b;\n}',
                  "main": 'try {\n  System.out.println(bagi(10, 2));\n  System.out.println(bagi(10, 0));\n  System.out.println("gak kesini");\n} catch (ArithmeticException e) {\n  System.out.println("Error: " + e.getMessage());\n}'}),
        cards(("`throw`", "**melempar** satu object exception: `throw new X(\"pesan\");`"),
              ("`try`", "blok kode yang **mungkin** error"),
              ("`catch (X e)`", "nangkep exception tipe **X** (atau turunannya)"),
              ("Sisa `try`", "begitu exception dilempar, baris sisanya di `try` **di-skip**"))),

    slide("Minta ulang sampai inputnya bener",
        code("""
        Scanner in = new Scanner(System.in);
        boolean lanjut = true;
        while (lanjut) {
          try {
            System.out.print("Angka: ");
            int n = in.nextInt();
            System.out.println("Dapet " + n);
            lanjut = false;
          } catch (InputMismatchException e) {
            System.out.println("Salah, harus angka bulat.");
            in.nextLine();              // buang input yang salah
          }
        }
        """, out="""
        Angka: Salah, harus angka bulat.
        Angka: Dapet 5
        """, run={"imports": "import java.util.*;", "stdin": "abc\n5\n",
                  "main": 'Scanner in = new Scanner(System.in);\nboolean lanjut = true;\nwhile (lanjut) {\n  try {\n    System.out.print("Angka: ");\n    int n = in.nextInt();\n    System.out.println("Dapet " + n);\n    lanjut = false;\n  } catch (InputMismatchException e) {\n    System.out.println("Salah, harus angka bulat.");\n    in.nextLine();\n  }\n}'},
             label="User ngetik abc, terus 5"),
        trap("""
        Lupa `in.nextLine()` di `catch`? Tulisan `abc` masih nyangkut di Scanner, `nextInt()` gagal lagi, gagal lagi… **loop selamanya**.
        """)),

    slide("Keluarga exception",
        md("""
        ```
        Throwable
        ├── Error                  ← masalah JVM, jangan ditangkep (OutOfMemoryError, StackOverflowError)
        └── Exception
            ├── IOException        ← checked (FileNotFoundException, ...)
            ├── ... checked lain
            └── RuntimeException   ← unchecked
                ├── ArithmeticException
                ├── NullPointerException
                ├── IndexOutOfBoundsException (ArrayIndexOutOfBounds, StringIndexOutOfBounds)
                ├── ClassCastException
                ├── IllegalArgumentException (NumberFormatException)
                └── InputMismatchException
        ```
        """),
        md("""
        | Jenis | Siapa | Wajib ditangkep/di-`throws`? |
        |---|---|---|
        | **Unchecked** | `RuntimeException`, `Error`, dan turunannya | ✗ biasanya bug programmer |
        | **Checked** | sisanya (`IOException`, `Exception`, …) | ✓ compiler maksa |
        """),
        trap("`NumberFormatException` itu turunan **`IllegalArgumentException`**, jadi **unchecked**. `FileNotFoundException` turunan `IOException`, jadi **checked**.")),

    slide("Checked: tangkep atau deklarasiin",
        compare(
            cmp("Compile error", "bad", """
            static void baca() {
              throw new IOException("gagal");
              // checked, tapi gak di-catch
              // dan gak ada throws
            }
            """, run={"imports": "import java.io.*;", "extra": 'static void baca() {\n  throw new IOException("gagal");\n}', "main": ""}, expect="COMPILE_ERROR"),
            cmp("Bener", "good", """
            static void baca() throws IOException {
              throw new IOException("gagal");
            }

            // di main:
            try { baca(); }
            catch (IOException e) { System.out.println(e.getMessage()); }
            """, out="gagal", run={"imports": "import java.io.*;", "extra": 'static void baca() throws IOException {\n  throw new IOException("gagal");\n}',
                                   "main": "try { baca(); }\ncatch (IOException e) { System.out.println(e.getMessage()); }"})),
        md("""
        | | `throw` | `throws` |
        |---|---|---|
        | Tempat | **di dalem** method | di **header** method |
        | Isinya | **satu object** exception | **daftar tipe** exception |
        | Artinya | "lempar sekarang!" | "hati-hati, method ini bisa ngelempar ini" |
        """),
        tutor("Aturan **catch or declare**: method yang bisa ngelempar *checked* exception harus nangkep sendiri, **atau** nulis `throws` biar pemanggilnya yang ngurus.")),

    slide("Exception naik lewat method",
        trace("""
        static int bagi(int a, int b) {
          return a / b;
        }
        static int hitung(int x) {
          int h = bagi(10, x);
          System.out.println("hasil " + h);
          return h;
        }
        // di main:
        try {
          hitung(0);
          System.out.println("selesai");
        } catch (ArithmeticException e) {
          System.out.println("ketangkep: " + e.getMessage());
        }
        System.out.println("lanjut");
        """, [
            (11, [["dipanggil", "main"]], "", "`main` manggil `hitung(0)`."),
            (5, [["dipanggil", "main → hitung"], ["x", "0"]], "", "`hitung` manggil `bagi(10, 0)`."),
            (2, [["dipanggil", "main → hitung → bagi"], ["b", "0"]], "", "`10 / 0` → **ArithmeticException** dilempar di sini."),
            (5, [["dipanggil", "main → hitung"], ["exception", "ArithmeticException"]], "", "`bagi` gak punya `catch` → exception naik ke `hitung`. Di sana juga gak ada `catch`, jadi `println(\"hasil\")` **di-skip**."),
            (11, [["dipanggil", "main"], ["exception", "ArithmeticException"]], "", "Naik lagi ke `main`. Ini di dalem `try`, jadi `println(\"selesai\")` juga di-skip."),
            (14, [["e", "/ by zero"]], "ketangkep: / by zero\n", "Ketemu `catch` yang cocok. Jalan di sini."),
            (16, [], "ketangkep: / by zero\nlanjut\n", "Abis `catch`, program **lanjut normal**."),
        ], {"extra": NAIK, "main": 'try {\n  hitung(0);\n  System.out.println("selesai");\n} catch (ArithmeticException e) {\n  System.out.println("ketangkep: " + e.getMessage());\n}\nSystem.out.println("lanjut");'}),
        tutor("Exception **naik** terus dari method ke pemanggilnya sampai ketemu `catch` yang cocok. Kalau sampai `main` juga gak ketemu → program mati.")),

    slide("Isi object exception",
        code("""
        try {
          int[] a = new int[2];
          a[5] = 1;
        } catch (ArrayIndexOutOfBoundsException e) {
          System.out.println(e.getMessage());
          System.out.println(e);
        }
        """, out="""
        Index 5 out of bounds for length 2
        java.lang.ArrayIndexOutOfBoundsException: Index 5 out of bounds for length 2
        """, run=True),
        md("""
        | Method | Isinya |
        |---|---|
        | `getMessage()` | pesannya aja |
        | `toString()` | **nama class lengkap** + `: ` + pesan |
        | `printStackTrace()` | `toString()` + daftar method yang dilewatin (ke `System.err`) |
        | `getStackTrace()` | array `StackTraceElement` (nama method, nomor baris) |
        """)),

    slide("Contoh: setter yang nolak nilai ngaco",
        code("""
        class Lingkaran {
          private double radius;
          public void setRadius(double r) {
            if (r < 0)
              throw new IllegalArgumentException("Radius gak boleh negatif");
            radius = r;
          }
          public double getRadius() { return radius; }
        }

        Lingkaran c = new Lingkaran();
        try {
          c.setRadius(5);
          c.setRadius(-1);
        } catch (IllegalArgumentException e) {
          System.out.println(e.getMessage());
        }
        System.out.println(c.getRadius());
        """, out="""
        Radius gak boleh negatif
        5.0
        """, run={"classes": 'class Lingkaran {\n  private double radius;\n  public void setRadius(double r) {\n    if (r < 0)\n      throw new IllegalArgumentException("Radius gak boleh negatif");\n    radius = r;\n  }\n  public double getRadius() { return radius; }\n}',
                  "main": 'Lingkaran c = new Lingkaran();\ntry {\n  c.setRadius(5);\n  c.setRadius(-1);\n} catch (IllegalArgumentException e) {\n  System.out.println(e.getMessage());\n}\nSystem.out.println(c.getRadius());'}),
        tutor("`IllegalArgumentException` itu unchecked, jadi `setRadius` gak perlu `throws`. Radius-nya tetep 5.0, soalnya baris `radius = r` gak sempet jalan.")),

    section("finally dan kawan-kawan", "Yang selalu jalan, ngelempar ulang, dan exception buatan sendiri."),

    slide("finally selalu jalan",
        code("""
        for (int b : new int[]{2, 0}) {
          try {
            System.out.println("hasil " + 10 / b);
          } catch (ArithmeticException e) {
            System.out.println("error");
          } finally {
            System.out.println("finally");
          }
        }
        """, out="""
        hasil 5
        finally
        error
        finally
        """, run=True),
        md("""
        | Yang kejadian di `try` | Alurnya |
        |---|---|
        | Gak ada exception | `try` selesai → **`finally`** → lanjut |
        | Exception, ada `catch` cocok | sisa `try` di-skip → `catch` → **`finally`** → lanjut |
        | Exception, **gak** ada `catch` cocok | sisa `try` di-skip → **`finally`** → exception naik ke pemanggil |
        """),
        tutor("`finally` cocok buat **beres-beres**: nutup file, nutup koneksi. Jalan apa pun yang kejadian.")),

    slide("finally bahkan setelah return",
        code("""
        static int f() {
          try {
            return 1;
          } finally {
            System.out.println("finally jalan");
          }
        }

        System.out.println(f());
        """, out="""
        finally jalan
        1
        """, run={"extra": 'static int f() {\n  try {\n    return 1;\n  } finally {\n    System.out.println("finally jalan");\n  }\n}', "main": "System.out.println(f());"}),
        trap("""
        `return` di `try` **gak bikin `finally` di-skip**. Nilai `1` disiapin, `finally` jalan dulu, baru method-nya beneran balik.
        Kalau `finally` juga punya `return`, nilai dari `finally` yang **menang**.
        """)),

    slide("Lempar ulang dan chained exception",
        code("""
        static void b() throws Exception {
          throw new Exception("gagal di b");
        }
        static void a() throws Exception {
          try {
            b();
          } catch (Exception e) {
            throw new Exception("gagal di a", e);   // e jadi "penyebab"
          }
        }

        // di main:
        try {
          a();
        } catch (Exception e) {
          System.out.println(e.getMessage());
          System.out.println(e.getCause().getMessage());
        }
        """, out="""
        gagal di a
        gagal di b
        """, run={"extra": 'static void b() throws Exception {\n  throw new Exception("gagal di b");\n}\nstatic void a() throws Exception {\n  try {\n    b();\n  } catch (Exception e) {\n    throw new Exception("gagal di a", e);\n  }\n}',
                  "main": "try {\n  a();\n} catch (Exception e) {\n  System.out.println(e.getMessage());\n  System.out.println(e.getCause().getMessage());\n}"}),
        tutor("""
        **Rethrow**: tangkep, lakuin sesuatu (misalnya catat log), terus `throw e;` lagi biar pemanggil tau.
        **Chained**: bungkus exception lama ke exception baru yang lebih jelas. Yang lama tetep bisa diambil lewat `getCause()`.
        """)),

    slide("Bikin exception sendiri",
        code(SALDO + """

Rekening r = new Rekening();
try {
  r.tarik(30);
  r.tarik(100);
  System.out.println("gak kesini");
} catch (SaldoKurangException e) {
  System.out.println(e.getMessage() + ", saldo " + r.saldo);
}""", out="""
        Saldo kurang 30.0, saldo 70.0
        """, run={"classes": SALDO, "main": 'Rekening r = new Rekening();\ntry {\n  r.tarik(30);\n  r.tarik(100);\n  System.out.println("gak kesini");\n} catch (SaldoKurangException e) {\n  System.out.println(e.getMessage() + ", saldo " + r.saldo);\n}'}),
        tutor("""
        `extends Exception` → **checked** (pemanggil wajib ngurus). `extends RuntimeException` → unchecked.
        Panggil `super("pesan")` biar `getMessage()` ada isinya.
        """)),

    slide("Kapan pakai exception?",
        compare(
            cmp("Exception buat hal biasa", "bad", """
            try {
              System.out.println(s.length());
            } catch (NullPointerException e) {
              System.out.println("s kosong");
            }
            """),
            cmp("Cukup pakai if", "good", """
            if (s != null)
              System.out.println(s.length());
            else
              System.out.println("s kosong");
            """)),
        tutor("""
        Exception itu **mahal** (Java harus nyusun stack trace) dan bikin kode susah dibaca.
        Pakai buat hal yang **beneran gak terduga** dan harus diurus pemanggil. Yang bisa dicek pakai `if`, cek aja pakai `if`.
        """)),

    slide("Urutan catch: yang spesifik duluan",
        compare(
            cmp("Compile error", "bad", """
            try {
              int x = 1 / 0;
            } catch (Exception e) {
              System.out.println("umum");
            } catch (ArithmeticException e) {
              // gak akan pernah kepake
            }
            """, run={"main": 'try {\n  int x = 1 / 0;\n} catch (Exception e) {\n  System.out.println("umum");\n} catch (ArithmeticException e) {\n}'}, expect="COMPILE_ERROR"),
            cmp("Subclass dulu", "good", """
            try {
              int x = 1 / 0;
            } catch (ArithmeticException e) {
              System.out.println("aritmatika");
            } catch (Exception e) {
              System.out.println("umum");
            }
            """, out="aritmatika", run=True)),
        trap("`catch` dicek **dari atas**. Kalau `Exception` duluan, dia nangkep semua, jadi `catch` di bawahnya gak kepake → **compile error**.")),

    slide("Multi-catch",
        code("""
        for (String s : new String[]{"4", "0", "abc"}) {
          try {
            System.out.println(100 / Integer.parseInt(s));
          } catch (ArithmeticException | NumberFormatException e) {
            System.out.println("gagal: " + e.getClass().getSimpleName());
          }
        }
        """, out="""
        25
        gagal: ArithmeticException
        gagal: NumberFormatException
        """, run=True),
        tutor("Penanganannya sama? Gabungin pakai `|`. Syaratnya: tipe-tipenya **gak boleh** saling turunan.")),

    slide("Assertion",
        code("""
        int umur = -3;
        assert umur >= 0 : "umur negatif: " + umur;
        """),
        md("""
        - `assert kondisi;` atau `assert kondisi : pesan;`
        - Kalau kondisinya `false` → `AssertionError`.
        - **Defaultnya mati.** Baru jalan kalau dijalanin pakai `java -ea Main`.
        - Buat ngecek **asumsi programmer** pas development, bukan buat ngecek input user.
        """)),

    section("Text I/O", "Nyimpen data ke file, terus dibaca lagi."),

    slide("Class File",
        code("""
        File f = new File("data/skor.txt");   // cuma nama, file-nya belum tentu ada
        System.out.println(f.exists());
        System.out.println(f.getName());      // skor.txt
        System.out.println(f.length());       // ukuran byte, 0 kalau gak ada
        System.out.println(f.isDirectory());
        System.out.println(f.getAbsolutePath());
        f.delete();
        """),
        md("""
        | Method | Isinya |
        |---|---|
        | `exists()`, `isFile()`, `isDirectory()` | cek ada/jenisnya |
        | `getName()`, `getPath()`, `getAbsolutePath()` | nama dan lokasi |
        | `length()`, `lastModified()` | ukuran, waktu terakhir diubah |
        | `delete()`, `renameTo(f2)`, `mkdir()` | ngubah file/folder |
        """),
        trap("""
        `new File(...)` **gak bikin file** dan gak bisa baca/nulis isinya. Itu cuma "alamat". Buat isi file pakai `PrintWriter` dan `Scanner`.
        Di Windows path pakai `\\\\` di string (`"c:\\\\book\\\\a.txt"`), atau pakai `/` aja.
        """)),

    slide("Nulis dan baca file",
        code(FILE_IO, out="""
        Budi -> 90
        Sari -> 85
        Total 175
        """, run="full"),
        cards(("`new PrintWriter(file)`", "bikin file baru (**nimpa** kalau udah ada), terus `print`/`println`/`printf` ke file"),
              ("`new Scanner(file)`", "baca file pakai `next()`, `nextInt()`, `nextLine()`, `hasNext()`"),
              ("`throws IOException`", "bikin `PrintWriter`/`Scanner` dari file bisa ngelempar `FileNotFoundException` (checked)"),
              ("try-with-resources", "`try (X x = ...) { }` nutup otomatis, gak perlu `close()`"))),

    slide("try-with-resources",
        compare(
            cmp("close manual", "bad", """
            PrintWriter out = new PrintWriter(f);
            out.println("halo");
            out.close();   // lupa ini → isi file bisa kosong
            // kalau println error, close gak kepanggil
            """),
            cmp("Otomatis", "good", """
            try (PrintWriter out = new PrintWriter(f)) {
              out.println("halo");
            }   // close() dipanggil walaupun ada exception
            """)),
        trap("""
        `PrintWriter` nyimpen tulisan di **buffer** dulu. Kalau gak di-`close()`, file-nya bisa **kosong**.
        Resource di dalem `try (...)` harus class yang `implements AutoCloseable`.
        """)),

    slide("Cara Scanner baca token",
        md("""
        - `next()`, `nextInt()`, `nextDouble()`: **lewatin spasi/enter di depan**, terus baca sampai ketemu spasi/enter. Spasi/enter di belakangnya **gak dibuang**.
        - `nextLine()`: baca **semua sisa baris** sampai enter, terus buang enter-nya.
        """),
        compare(
            cmp("Jebakan nextInt + nextLine", "bad", """
            Scanner in = new Scanner("25\\nBudi Santoso\\n");
            int umur = in.nextInt();
            String nama = in.nextLine();     // sisa baris "25" → ""
            System.out.println("[" + umur + "][" + nama + "]");
            """, out="[25][]", run={"imports": "import java.util.Scanner;", "main": 'Scanner in = new Scanner("25\\nBudi Santoso\\n");\nint umur = in.nextInt();\nString nama = in.nextLine();\nSystem.out.println("[" + umur + "][" + nama + "]");'}),
            cmp("Buang dulu sisa barisnya", "good", """
            Scanner in = new Scanner("25\\nBudi Santoso\\n");
            int umur = in.nextInt();
            in.nextLine();                   // buang enter
            String nama = in.nextLine();
            System.out.println("[" + umur + "][" + nama + "]");
            """, out="[25][Budi Santoso]", run={"imports": "import java.util.Scanner;", "main": 'Scanner in = new Scanner("25\\nBudi Santoso\\n");\nint umur = in.nextInt();\nin.nextLine();\nString nama = in.nextLine();\nSystem.out.println("[" + umur + "][" + nama + "]");'})),
        tutor("`new Scanner(String)` baca dari **teks**, bukan dari file. Enak buat latihan dan sering muncul di soal.")),

    slide("Soal: ganti kata di file",
        md("**Tugasnya:** `java ReplaceText asal.txt tujuan.txt lama baru` → salin file, tiap `lama` diganti `baru`."),
        code("""
        public static void main(String[] args) throws Exception {
          if (args.length != 4) {
            System.out.println("Pakai: java ReplaceText asal tujuan lama baru");
            System.exit(1);
          }
          File asal = new File(args[0]), tujuan = new File(args[1]);
          if (!asal.exists()) { System.out.println("File asal gak ada"); System.exit(2); }
          if (tujuan.exists()) { System.out.println("File tujuan udah ada"); System.exit(3); }

          try (Scanner in = new Scanner(asal);
               PrintWriter out = new PrintWriter(tujuan)) {
            while (in.hasNextLine())
              out.println(in.nextLine().replaceAll(args[2], args[3]));
          }
        }
        """),
        tutor("Dua resource sekaligus di satu `try (...)`, dipisah `;`. Ditutup **kebalikan** urutan bukanya.")),

    slide("Baca dari web",
        code("""
        URL url = new URL("https://www.example.com/index.html");
        try (Scanner in = new Scanner(url.openStream())) {
          int baris = 0;
          while (in.hasNextLine()) { in.nextLine(); baris++; }
          System.out.println(baris + " baris");
        } catch (MalformedURLException e) {
          System.out.println("URL-nya salah format");
        } catch (IOException e) {
          System.out.println("Gak bisa konek");
        }
        """),
        md("""
        - `url.openStream()` ngasih `InputStream`, terus dibungkus `Scanner`. Bacanya sama kayak file.
        - **Web crawler** = baca halaman, cari semua `http...`, masukin ke antrian (`ArrayList`), kunjungin satu-satu, catat yang udah dikunjungin biar gak muter.
        """),
        trap("`MalformedURLException` turunan `IOException`, jadi `catch`-nya harus **duluan**.")),

    slide("Cek diri sendiri",
        quiz("Outputnya?", ["`1 2 4 5`", "`1 3 4 5`", "`1 3 5`", "`1 3 4`"], 1, """
        `5 / 0` ngelempar exception → `print("2 ")` di-skip → `catch` (3) → `finally` (4) → lanjut normal (5).
        """, code="""
        try {
          System.out.print("1 ");
          int x = 5 / 0;
          System.out.print("2 ");
        } catch (ArithmeticException e) {
          System.out.print("3 ");
        } finally {
          System.out.print("4 ");
        }
        System.out.print("5");
        """, run=True, expect="1 3 4 5"),
        quiz("Pilih **semua** yang **checked** exception.", ["`IOException`", "`ArithmeticException`", "`NullPointerException`", "`FileNotFoundException`"], [0, 3], """
        Turunan `RuntimeException` (Arithmetic, NullPointer) itu unchecked. `IOException` dan turunannya (`FileNotFoundException`) itu checked.
        """),
        quiz("Outputnya?", ["`[567]`", "`[ 567]`", "`[]`", "`[34 567]`"], 1, """
        `nextInt()` baca `34` dan **berhenti sebelum spasi**. `nextLine()` ngambil sisa barisnya, termasuk spasi di depan → `" 567"`.
        """, code="""
        Scanner in = new Scanner("34 567");
        int a = in.nextInt();
        String s = in.nextLine();
        System.out.println("[" + s + "]");
        """, run={"imports": "import java.util.Scanner;", "main": 'Scanner in = new Scanner("34 567");\nint a = in.nextInt();\nString s = in.nextLine();\nSystem.out.println("[" + s + "]");'}, expect="[ 567]\n"),
        quiz("`f()` ngembaliin berapa?", ["`1`", "`2`", "compile error", "exception"], 1, """
        `return 1` disiapin, tapi `finally` jalan dulu dan **`return 2`**. Return dari `finally` yang menang.
        """, code="""
        static int f() {
          try { return 1; }
          finally { return 2; }
        }
        """, run={"extra": "static int f() {\n  try { return 1; }\n  finally { return 2; }\n}", "main": "System.out.println(f());"}, expect="2\n"),
        quiz("Bedanya `throw` sama `throws`?",
             ["Sama aja", "`throw` di header, `throws` di dalem method", "`throw` ngelempar satu object di dalem method, `throws` di header buat daftar tipe",
              "`throws` cuma buat unchecked"], 2, """
        `throw new X()` = aksi ngelempar sekarang. `throws X, Y` = pengumuman di header bahwa method ini bisa ngelempar X atau Y.
        """)),
]
