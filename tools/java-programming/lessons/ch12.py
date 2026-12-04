r"""Chapter 12 lessons, written the way the "Learn Java fundamentals" tutor chat taught them (keys = English slide titles).
Markdown subset: ## heading, **bold**, `code`, ```code blocks```, - / 1. lists, > note, | tables (\| = a | in a cell) |, ---."""

ID = {
"12.2 Why exceptions?": r'''
**Gambaran besarnya:** exception itu **lempar-tangkep bola masalah**.

Method yang **nemu** masalah gak selalu tau harus ngapain. Jadi dia **ngelempar** (throw). Yang **manggil**, yang tau konteksnya, **nangkep** (catch) dan mutusin.

```
main()  ──manggil──→  hitung()
  ↑                      │
  └──── 💥 lempar ───────┘   "pembaginya 0!"
main nangkep → kasih pesan ke user → program lanjut
```

Tanpa exception, error pas jalan langsung **matiin program**:
```java
int a = 5, b = 0;
System.out.println(a / b);   // 💥 ArithmeticException: / by zero
```

## Untung rugi
| ✅ Untung | ❌ Ongkos |
|---|---|
| program bisa **pulih** dan lanjut | sedikit lebih makan waktu + memori |
| kode urus-error **kepisah** dari kode normal | |

> ⚠️ `/ by zero` cuma buat **int** (dan long). `5.0 / 0` → **Infinity**, gak ada exception.
''',

"12.3 The exception family": r'''
**Gambaran besarnya:** exception itu **object**, dan semuanya satu keluarga di bawah **`Throwable`**.

```
Throwable
 ├── Error                         ← masalah JVM, jarang ditangkep
 │    ├── OutOfMemoryError
 │    └── StackOverflowError
 └── Exception                     ← masalah yang bisa diurus program
      ├── IOException              (FileNotFoundException, …)
      ├── ClassNotFoundException
      └── RuntimeException         ← salah ngoding
           ├── ArithmeticException
           ├── NullPointerException
           ├── ClassCastException
           ├── IndexOutOfBoundsException (ArrayIndexOutOfBounds…)
           └── IllegalArgumentException  (NumberFormatException)
```

| Cabang | Artinya | Contoh |
|---|---|---|
| **Error** | JVM-nya yang sakit | memori abis, rekursi gak berhenti |
| **Exception** | dunia luar bermasalah | file gak ada |
| **RuntimeException** | **lu** yang salah ngoding | index ngaco, null, `/ 0` |

## ⚠️ Jebakan: Error bukan Exception
```java
static void f() { f(); }        // rekursi gak berhenti → StackOverflowError
try { f(); }
catch (Exception e) { … }       // ❌ GAK ketangkep
```
`Error` itu **saudara** `Exception`, bukan anaknya. Cuma `catch (Error e)` atau `catch (Throwable t)` yang bisa.
''',

"12.3 Checked vs unchecked": r'''
**Gambaran besarnya:** compiler itu kayak **satpam**. Buat exception **checked**, dia **maksa** lu siap-siap. Buat **unchecked**, dia diem aja.

| | Siapa | Compiler maksa? |
|---|---|---|
| **unchecked** | `RuntimeException`, `Error`, dan anak-anaknya | ❌ |
| **checked** | **semua yang lain** (`IOException`, `Exception` itu sendiri, …) | ✅ tangkep atau `throws` |

## Cara inget
Turunan **RuntimeException** atau **Error**? → unchecked. Selain itu → checked.

## Tabel yang sering keluar
| Exception | Jenis | Penyebab |
|---|---|---|
| `ArithmeticException` | unchecked | `int / 0` |
| `NullPointerException` | unchecked | method di `null` |
| `ArrayIndexOutOfBoundsException` | unchecked | `a[a.length]` |
| `ClassCastException` | unchecked | downcast salah |
| `NumberFormatException` | unchecked | `Integer.parseInt("12a")` |
| `InputMismatchException` | unchecked | `nextInt()` baca teks |
| **`FileNotFoundException`** | **checked** | file gak ada |

> ⚠️ `10 / 0` → exception, tapi `10.0 / 0` → **Infinity**. Pembagian desimal gak pernah ngelempar.
''',

"12.4 throw and throws": r'''
**Gambaran besarnya:** dua kata mirip, tugasnya **beda total**.

| | Di mana | Ngapain | Analogi |
|---|---|---|---|
| **`throw`** | di **badan** method (statement) | **beneran ngelempar** | ngelempar bolanya |
| **`throws`** | di **header** method | **label peringatan** | tulisan "awas, bisa ada bola" |

```java
public void setRadius(double r) throws IllegalArgumentException {   // throws: label
    if (r >= 0)
        radius = r;
    else
        throw new IllegalArgumentException("Radius cannot be negative");   // throw: lempar!
}
```

## Hati-hati
- `throw` diikutin **object**: `throw new Xxx(...)`, ada **`new`**-nya
- `throws` diikutin **nama class**, boleh banyak: `throws IOException, OtherException`
- `throws` **wajib** buat checked exception (kecuali ditangkep di dalem)

> Cara inget: `throws` (pake **s**) = di **s**ignature / header.
''',

"12.4 How try-catch runs": r'''
**Gambaran besarnya:** `try` = "coba jalanin ini". Begitu ada **lemparan**, sisanya **dilompatin**, langsung ke `catch` yang cocok.

```java
try {
    statements;               // bisa ngelempar
} catch (Exception1 ex1) {
    handler buat Exception1;
} catch (Exception2 ex2) {
    handler buat Exception2;
}
next statement;               // tetep jalan abis exception ketangkep
```

## Urutan kejadian kalau ada yang ngelempar
1. **Sisa `try` dilewatin**
2. Cek `catch` **dari atas**, jalanin yang **PERTAMA** cocok (tipe itu atau induknya)
3. Lanjut **setelah** seluruh blok try-catch

Gak ada yang ngelempar? Semua `catch` **dilewatin**.

## Trace
```java
try {
    System.out.println("A");
    int[] x = new int[2];
    x[2] = 1;                         // 💥 index 2 gak ada
    System.out.println("B");          // dilewatin
} catch (ArrayIndexOutOfBoundsException e) {
    System.out.println("C");
}
System.out.println("D");
```
| Baris | Kecetak? |
|---|---|
| A | ✅ sebelum lemparan |
| B | ❌ dilewatin |
| C | ✅ catch-nya cocok |
| D | ✅ lanjut normal |

Output: **A, C, D**.
''',

"12.4 Catch order and multi-catch": r'''
**Gambaran besarnya:** catch itu kayak **saringan bertingkat**. Saringan halus (**spesifik**) di atas, saringan kasar (**umum**) di bawah.

```java
try { … }
catch (Exception e) { … }              // ❌ saringan kasar duluan
catch (ArithmeticException e) { … }    // gak bakal pernah kesentuh → compile error
```
```java
try { … }
catch (ArithmeticException e) { … }    // ✅ spesifik duluan
catch (Exception e) { … }              // sisanya
```

## Kenapa error?
`Exception` udah nangkep **semua** `ArithmeticException`. Catch kedua jadi **unreachable**, dan compiler nolak kode yang gak bakal pernah jalan.

| Urutan | Bisa dikompilasi? |
|---|---|
| anak → induk | ✅ |
| induk → anak | ❌ |
| dua tipe gak nyambung | ✅ urutan bebas |

## Multi-catch
Satu blok buat beberapa tipe, pake `|`:
```java
catch (ArithmeticException | NullPointerException e) { … }
```
> ⚠️ Tipe di multi-catch **gak boleh** induk-anak (misal `RuntimeException | NullPointerException` ❌).
''',

"12.4 Catch or declare": r'''
**Gambaran besarnya:** buat **checked** exception, compiler nanya: "**Mau lu urus sendiri, atau oper ke yang manggil?**" Harus milih salah satu.

| Pilihan | Caranya |
|---|---|
| **tangkep** | `try { … } catch (Xxx e) { … }` |
| **deklarasiin** | `throws Xxx` di header → pemanggil yang ngurus |

```java
static void f() {
    throw new Exception("x");             // ❌ checked, gak ditangkep, gak dideklarasiin
}
static void g() throws Exception {        // ✅ dideklarasiin
    throw new Exception("x");
}
static void h() {
    throw new RuntimeException("x");      // ✅ unchecked: bebas aturan
}
```

## Efek domino
Kalau `g()` nulis `throws Exception`, **siapa pun yang manggil `g()`** sekarang juga harus milih: tangkep atau ikut `throws`.

> ⚠️ Kebalikannya juga error: **nangkep checked exception yang gak mungkin dilempar** `try`-nya. Misal `catch (IOException e)` padahal di dalem `try` gak ada yang bisa ngelempar IOException → compile error.
''',

"12.4 An exception climbs the call stack": r'''
**Gambaran besarnya:** exception yang gak ditangkep itu **naik tangga**. Method-nya **langsung berhenti**, terus exception-nya pindah ke **pemanggilnya**. Terus naik sampe ada `catch` yang cocok.

```
main()      ← catch (RuntimeException) ✅ ketangkep di sini
  ↑
 f()        ← catch (ArithmeticException) ❌ gak cocok, f berhenti
  ↑
 g()        ← 💥 throw new RuntimeException
```

## Trace
```java
static void g() { throw new RuntimeException("x"); }
static void f() {
    try { g(); }
    catch (ArithmeticException e) { System.out.println("f"); }
    System.out.println("f end");
}

try { f(); }
catch (RuntimeException e) { System.out.println("main"); }
```
| Langkah | |
|---|---|
| `g()` ngelempar `RuntimeException` | |
| catch di `f` minta `ArithmeticException` | ❌ RuntimeException itu **induknya**, bukan anaknya |
| `f` langsung berhenti | `"f end"` **gak** kecetak |
| catch di main minta `RuntimeException` | ✅ cocok → print **main** |

> ⚠️ Catch cocok kalau exception-nya **tipe itu atau anaknya**. Induk gak masuk ke catch anak.

Gak ada yang nangkep sampe `main`? Program **mati** dan nge-print **stack trace**.
''',

"12.5 finally": r'''
**Gambaran besarnya:** `finally` itu **"apa pun yang terjadi, jalanin ini"**. Kayak matiin kompor sebelum pergi, mau rencananya lancar atau kacau.

Dipake buat **beres-beres**: nutup file, nutup koneksi.

## 3 skenario
| Skenario | Urutan |
|---|---|
| gak ada exception | try → **finally** → lanjut |
| ada, **ketangkep** | try (sampe error) → catch → **finally** → lanjut |
| ada, **gak ketangkep** | try (sampe error) → **finally** → exception naik, **gak lanjut** ⚠️ |

## Trace
```java
try {
    System.out.print("A");
    int x = 1 / 0;            // 💥
    System.out.print("B");    // dilewatin
} catch (ArithmeticException e) {
    System.out.print("C");
} finally {
    System.out.print("D");
}
System.out.print("E");
// ACDE
```

## Skenario 3: gak ketangkep
```java
try {
    try {
        int x = 1 / 0;
    } finally {
        System.out.println("F");      // tetep jalan
    }
    System.out.println("next");       // dilewatin: exception masih "terbang"
} catch (ArithmeticException e) {
    System.out.println("outer");
}
// F, terus outer
```

> `try` minimal harus punya **satu** `catch` atau `finally` (atau resource).
''',

"12.5 finally and return": r'''
**Gambaran besarnya:** `finally` itu **keras kepala**. Bahkan `return` gak bisa ngelewatin dia.

## Aturan 1: return di try → nilainya **difoto** dulu
```java
static int f() {
    int x = 1;
    try { return x; }                          // nilai 1 difoto
    finally { x++; System.out.print("F "); }   // x jadi 2, tapi udah telat
}
System.out.println(f());                       // F 1
```
| Langkah | |
|---|---|
| `return x` | nilai **1** disimpen |
| finally jalan | print `F `, `x` jadi 2 |
| method selesai | balikin yang **disimpen**: **1** |

## Aturan 2: return di finally **nimpa** semuanya
```java
static int g() {
    try { return 1; }
    finally { return 2; }
}
System.out.println(g());   // 2
```
Gaya jelek, tapi **soal ujian suka**.

## Aturan 3: `System.exit(0)` = satu-satunya yang ngalahin finally
`System.exit(0)` di dalam try **matiin JVM**, jadi finally **gak** jalan.
''',

"12.6–12.8 When to use, rethrow, chain": r'''
## Kapan throw?
| Situasi | Lakuin |
|---|---|
| method bisa beresin sendiri | **gak usah** throw |
| **pemanggil** yang harus mutusin | throw |
| kasus gampang yang udah ketebak | pake **`if`**, bukan try-catch |

```java
if (ref != null) ref.doSomething();   // ✅
try { ref.doSomething(); } catch (NullPointerException e) { }   // ❌ berlebihan
```

## Rethrow
Tangkep → lakuin sesuatu (catet log) → **lempar lagi**, biar pemanggil tetep dapet:
```java
catch (IOException ex) {
    log(ex);
    throw ex;
}
```

## Chain: bungkus yang asli
Kayak **paket di dalem paket**: exception baru (pesan yang lebih jelas) **bawa** exception aslinya sebagai **cause**.
```java
try {
    try {
        throw new IllegalStateException("low-level");
    } catch (IllegalStateException e) {
        throw new RuntimeException("high-level", e);   // bungkus, simpen cause-nya
    }
} catch (RuntimeException e) {
    System.out.println(e.getMessage());              // high-level
    System.out.println(e.getCause().getMessage());   // low-level
}
```
| Method | Dapet |
|---|---|
| `getMessage()` | pesan exception **luar** |
| `getCause()` | exception **asli** di dalemnya |
''',

"12.9 Your own exception class": r'''
**Gambaran besarnya:** exception bawaan udah cocok? Pake itu. Butuh **info tambahan** (misal radius yang salah)? **Bikin sendiri**.

## Mau checked atau unchecked?
| `extends` | Jadinya |
|---|---|
| **`Exception`** | **checked**: pemanggil wajib tangkep / `throws` |
| **`RuntimeException`** | **unchecked** |

```java
class InvalidRadiusException extends Exception {     // checked
    private double radius;                           // info tambahan
    public InvalidRadiusException(double radius) {
        super("Invalid radius " + radius);           // jadi teks getMessage()
        this.radius = radius;
    }
    public double getRadius() { return radius; }
}

void setRadius(double r) throws InvalidRadiusException {   // checked → wajib throws
    if (r >= 0) radius = r;
    else throw new InvalidRadiusException(r);
}
```

## Resepnya
1. Nama diakhiri **`…Exception`**
2. `extends Exception` atau `RuntimeException`
3. Oper pesannya ke induk pake **`super(message)`** (Bab 11)
4. Tambahin field + getter kalau butuh info lebih
''',

"12.10 Assertions": r'''
**Gambaran besarnya:** `assert` itu **catatan buat diri sendiri**: "di titik ini, ini **pasti** bener". Kalau ternyata salah, kode lu yang bug.

```java
assert kondisi;
assert kondisi : pesan;
```
Kondisi `false` → ngelempar **`AssertionError`** (sebuah **Error**, bukan Exception).

## ⚠️ Defaultnya MATI
| Cara jalanin | assert dicek? |
|---|---|
| `java Main` | ❌ dilewatin |
| `java -ea Main` | ✅ (**e**nable **a**ssertions) |
| `java -da Main` | ❌ (**d**isable) |

```java
assert 1 > 2 : "oops";
System.out.println("done");   // java Main → done.   java -ea Main → AssertionError: oops
```

## Exception vs assertion
| | Exception | Assertion |
|---|---|---|
| Buat | **ketahanan**: situasi gak biasa dari luar | **kebenaran**: asumsi lu sendiri |
| Contoh | file gak ada, input ngaco | "switch ini gak mungkin masuk default" |

```java
default: assert false : "Invalid month: " + month;   // harusnya gak pernah kejadian
```

> ⚠️ Jangan pake `assert` buat ngecek argumen method **public**, dan **jangan ada efek samping** di dalemnya (`assert i++ == 0;`): kalau assertion mati, `i++`-nya gak pernah jalan.
''',

"12.11 The File class": r'''
**Gambaran besarnya:** `File` itu **label nama**, bukan **isi** file. Kayak nulis alamat di kertas: rumahnya belum tentu ada.

```java
File f = new File("notes.txt");       // belum ada notes.txt
System.out.println(f.exists());       // false
```
**Bikin object `File` gak bikin file di disk.** Dia juga gak bisa baca/nulis isinya.

## Method
| Method | Ngasih |
|---|---|
| `exists()` | ada gak? |
| `getName()` | `us.gif` |
| `getAbsolutePath()` | path lengkap |
| `length()` | ukuran dalam **byte** |
| `isFile()`, `isDirectory()` | jenisnya |
| `canRead()`, `canWrite()`, `lastModified()` | info lain |
| `delete()`, `renameTo()`, `mkdirs()` | ubah-ubah di disk |

## Path
```java
new File("image/us.gif");        // relatif: jalan di mana aja ✅
new File("c:\\book\\x.txt");     // Windows: \ ditulis "\\" di String
new File("c:/book/x.txt");       // / jalan di semua sistem ✅
```

> `File` nyembunyiin beda path Windows (`\`) sama Unix (`/`). Buat baca/nulis isinya → `Scanner` / `PrintWriter` (12.12).
''',

"12.12 Writing and reading text files": r'''
**Gambaran besarnya:** baca/nulis file itu **sama kayak** baca keyboard dan nulis ke layar. Cuma sumbernya diganti.

| | Layar / keyboard | File |
|---|---|---|
| Nulis | `System.out.println` | `new PrintWriter(file)` → `println` |
| Baca | `new Scanner(System.in)` | `new Scanner(file)` → `next()`, `nextInt()`, … |

```java
File file = new File("scores.txt");
try (PrintWriter output = new PrintWriter(file)) {   // bikin atau NIMPA file
    output.print("John T Smith ");
    output.println(90);
    output.println("Eric K Jones 85");
}                                                    // ketutup otomatis

try (Scanner input = new Scanner(file)) {
    while (input.hasNext()) {
        String first = input.next(), mi = input.next(), last = input.next();
        int score = input.nextInt();
        System.out.println(first + " " + mi + " " + last + " " + score);
    }
}
```

## Yang wajib diinget
- Dua constructor itu ngelempar **`FileNotFoundException`** (checked) → butuh `throws` / try-catch
- **Tutup** file-nya, kalau nggak data bisa gak ketulis
- **try-with-resources** `try (…) { }` nutupin **otomatis**, bahkan abis exception
- `PrintWriter` **nimpa** isi lama ⚠️

## Token
Spasi **dan ganti baris** sama-sama pemisah:
```
3 4
5
```
`while (in.hasNextInt()) sum += in.nextInt();` → 3 + 4 + 5 = **12**.
''',

"12.12 The nextInt() + nextLine() trap": r'''
**Gambaran besarnya:** `nextInt()` itu **makan angkanya doang**, ⏎ (Enter)-nya **ditinggal**. `nextLine()` makan **sampe ⏎ berikutnya**.

User ngetik: `19⏎Ana⏎`
```
19 ⏎ A n a ⏎
↑nextInt() berhenti di sini
   ↑nextLine() langsung ketemu ⏎ → ngasih ""
```

```java
Scanner in = new Scanner(System.in);
int age = in.nextInt();          // 19, ⏎ ketinggalan
String name = in.nextLine();     // "" ⚠️ cuma makan sisa ⏎
System.out.println("[" + name + "]");   // []
```

## Benerinnya: nextLine() tambahan
```java
int age = in.nextInt();          // 19
in.nextLine();                   // ✅ buang sisa ⏎
String name = in.nextLine();     // "Ana"
System.out.println(name + " " + age);   // Ana 19
```

| Method | Berhenti di |
|---|---|
| `next()`, `nextInt()`, `nextDouble()` | **sebelum** spasi / ⏎ |
| `nextLine()` | **setelah** ⏎ (⏎-nya dibuang) |
''',

"12.13 Reading from the web": r'''
**Gambaran besarnya:** halaman web dibaca **kayak file**. Bedanya cuma cara bikin Scanner-nya.

```java
try {
    URL url = new URL("https://www.example.com/index.html");
    try (Scanner input = new Scanner(url.openStream())) {
        while (input.hasNext())
            System.out.println(input.nextLine());
    }
} catch (MalformedURLException ex) {
    System.out.println("Invalid URL");
} catch (IOException ex) {
    System.out.println("I/O Errors: no such file");
}
```

| Kode | Bisa ngelempar | Kapan |
|---|---|---|
| `new URL(…)` | **`MalformedURLException`** (checked) | alamatnya salah tulis |
| `url.openStream()` | **`IOException`** (checked) | halamannya gak bisa dibaca |

> ⚠️ Urutan catch di atas penting: `MalformedURLException` itu **anaknya** `IOException`, jadi harus **duluan** (12.4).

## Ide web crawler
1. Simpen 2 list: **mau dikunjungi** dan **udah dikunjungi**
2. Ambil satu dari "mau dikunjungi"
3. Udah pernah? Lewatin. Belum? Baca halamannya
4. Masukin link-link baru di halaman itu ke "mau dikunjungi"
5. Ulang
''',
}
