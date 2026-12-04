r"""Chapter 1 lessons, written the way the "Learn Java fundamentals" tutor chat taught them (keys = English slide titles).
Markdown subset: ## heading, **bold**, `code`, ```code blocks```, - / 1. lists, > note, | tables |, ---."""

ID = {
"0.2 Thinking in objects": r'''
Java itu bahasa **berorientasi object** (OOP): semua kode yang lu tulis tinggal di dalam **class**.

**Class = cetakan. Object = barang jadi dari cetakan itu.**
```java
class Pizza {
    String topping;          // data
    void bake() { ... }      // yang bisa dilakukan
}
```
Pizza durian, pizza seafood, pizza bacon = **3 object** dari **1 class** `Pizza`. Bentuknya sama, isinya beda.

## 4 ide besar OOP
Gak usah hafal detailnya sekarang, nanti dibahas dalam di Bab 9–13. Yang penting tahu **untungnya** masing-masing:

| Ide | Untungnya | Artinya |
|---|---|---|
| **inheritance** | code reuse | subclass dapet field & method induknya gratis |
| **encapsulation** | modularity | data disembunyiin di balik method, gampang dirawat |
| **polymorphism** | extensibility | nambah fitur tanpa ngutak-ngatik kode lama |
| **abstraction** | mirip dunia nyata | kodenya keliatan kayak masalah yang diselesaiin |

> ⚠️ Di ujian biasanya ditanya kebalikannya: "ide mana yang ngasih X?". Cocokin kolom **Untungnya** ke kolom **Ide**.
''',

"1.1 Inside a computer": r'''
**Hardware** = bagian yang bisa dipegang. **Software** = instruksinya (program).

## Bagian-bagian penting
- **CPU** = otaknya. Ngambil instruksi dari memori, terus jalanin. Kecepatannya pakai **hertz**: 1 GHz = 1000 MHz.
- **Memori (RAM)** = meja kerja. Program dan datanya harus ada di sini biar bisa jalan.
- **Storage** (disk, CD, USB) = lemari arsip. Isinya **permanen**.
- **Monitor**: **resolusi** (piksel horizontal × vertikal, makin banyak makin tajam) dan **dot pitch** (jarak antar titik, makin **kecil** makin tajam).

Bayangin lu ngerjain PR: bukunya diambil dari **lemari** (disk), ditaruh di **meja** (RAM), terus **otak** lu (CPU) yang ngerjain. Pas lampu mati dan lu pergi, meja dikosongin, tapi lemarinya tetap isi.

## Byte dan bit
Memori itu deretan **byte**. 1 byte = **8 bit** (8 angka 0/1).
```
'J'  →  satu byte  →  0 1 0 0 1 0 1 0
                      └── 8 bit ──┘
```

| | Memori (RAM) | Storage (disk) |
|---|---|---|
| kecepatan | cepat | lebih lambat |
| listrik mati | **isinya hilang** (volatile) | tetap ada |

> ⚠️ Jebakan: "main memory itu penyimpanan permanen" → **SALAH**. Yang permanen itu disk, CD, USB.
''',

"1.2 Programming languages and translators": r'''
CPU cuma ngerti **bahasa mesin**: deretan 0 dan 1. Manusia susah nulis itu, jadi ada bahasa yang lebih gampang, terus **diterjemahin**.

## 3 level bahasa
| Level | Contoh | Diterjemahin sama |
|---|---|---|
| bahasa mesin | `1101101010011010` | gak perlu, langsung dijalanin CPU |
| assembly | `ADDF3 R1, R2, R3` | **assembler** |
| high-level | `area = 5 * 5 * 3.1415;` | **compiler** atau **interpreter** |

Java, C++, Python itu **high-level**.

## Compiler vs interpreter
- **Interpreter**: kayak penerjemah di rapat. Satu kalimat diterjemahin, langsung diomongin, baru kalimat berikutnya.
- **Compiler**: kayak penerjemah buku. **Seluruh** isinya diterjemahin dulu jadi file baru, baru dibaca belakangan.

> ⚠️ Java pakai **dua-duanya**: compiler (`javac`) bikin **bytecode**, terus JVM nge-**interpret** bytecode itu. Dibahas lagi di 1.6.

Satu lagi: **sistem operasi** (Windows, macOS, Linux) itu yang ngatur dan ngejalanin semua program. Java itu **bahasa**, bukan sistem operasi.
''',

"1.3 Java: history and traits": r'''
Bagian ini hafalan, tapi pendek.

## Sejarah singkat
- Dibikin **James Gosling** di **Sun Microsystems**
- Nama awalnya **Oak**
- Rilis **20 Mei 1995**
- **HotJava** = browser pertama yang bisa jalanin Java

## 3 edisi Java
| Edisi | Buat apa |
|---|---|
| **Java SE** (Standard) | aplikasi biasa, **yang dipakai di kuliah ini** |
| **Java EE** (Enterprise) | aplikasi server |
| **Java ME** (Micro) | perangkat kecil |

## Sifat Java yang sering keluar di ujian
simple, object-oriented, distributed, interpreted, robust, secure, **architecture-neutral**, **portable**, high-performance, multithreaded, dynamic.

Yang paling sering ditanya: **architecture-neutral / portable**.
> "Write once, run anywhere": bytecode yang **sama** bisa jalan di Windows, Mac, Linux, tanpa di-compile ulang.
''',

"1.4 JLS, API, JDK, JRE, JVM, IDE": r'''
Enam singkatan yang suka dituker-tuker di ujian. Cara paling gampang ingetnya: pakai analogi **dapur**.

| Singkatan | Kepanjangan | Artinya | Analogi dapur |
|---|---|---|---|
| **JLS** | Java Language Specification | definisi resmi bahasanya: syntax & artinya | buku aturan masak |
| **API** | Application Program Interface | class & interface siap pakai (`Scanner`, `Math`, ...) | bumbu jadi |
| **JDK** | Java Development Kit | tool buat **bikin** program: `javac`, `java`, `javadoc` | dapur lengkap + alat masak |
| **JRE** | Java Runtime Environment | yang dibutuhin buat **jalanin** Java: JVM + library | meja makan |
| **JVM** | Java Virtual Machine | program yang jalanin bytecode, satu per platform | pelayan yang nyajiin |
| **IDE** | Integrated Development Environment | edit + compile + debug di satu jendela (VS Code, Eclipse, NetBeans) | dapur modern semua-dalam-satu |

**Rumus yang wajib inget:**
```
JDK = JRE + tool buat development
JRE = JVM + library
```

> ⚠️ Mau **jalanin** program aja → cukup JRE. Mau **bikin** program → butuh JDK.
''',

"1.5 Anatomy of a Java program": r'''
Ini program Java paling kecil. Tiap baris punya peran:

```java
// This program prints Welcome to Java!        ← komentar, dilewatin Java
public class Welcome {                         ← class dimulai
    public static void main(String[] args) {   ← method main: program MULAI di sini
        System.out.println("Welcome to Java!"); ← statement, diakhiri ;
    }                                          ← main selesai
}                                              ← class selesai
```

## Aturannya
- Tiap program punya minimal **satu class**. Nama class diawali **huruf besar**.
- Biar bisa jalan, harus ada header main yang **persis** begini:
```java
public static void main(String[] args)
```
- **Statement** = satu perintah, diakhiri `;`. Header, komentar, dan `}` gak pakai `;`.
- **Keyword** (`public`, `static`, `void`, `class`, `int`...) itu kata yang dipesen Java, semuanya **huruf kecil**.
- `{ }` bikin **blok**. Tiap `{` harus ada pasangan `}`-nya.

> ⚠️ Header main yang salah dan sering muncul di soal: `string` (s kecil), `Main` (M besar), gak ada `void`, gak ada `static`. Semua itu **bukan** titik mulai program.
''',

"1.5 print, println and comments": r'''
## `print` vs `println`
- **`println`** = print, **terus pindah baris** (ln = line)
- **`print`** = print, **tetap di baris yang sama**

```java
System.out.print("A");
System.out.print("B");
System.out.println("C");
System.out.println("D");
```
```
ABC
D
```
`A` dan `B` nempel karena pakai `print`. `C` pakai `println`, jadi barisnya ditutup, dan `D` mulai di baris baru.

## String vs char
| Tulisan | Tipe | Isinya |
|---|---|---|
| `"Hello"` | String (tanda kutip dua) | teks, boleh banyak huruf |
| `'H'` | char (tanda kutip satu) | **satu** karakter aja |

## 3 jenis komentar
```java
// komentar satu baris
/* komentar
   beberapa baris */
/** komentar javadoc (buat dokumentasi) */
```
> ⚠️ `--` dan `**` di awal baris itu **bukan** komentar di Java.
''',

"1.6 Compile, then run": r'''
Dari kode sampai jalan ada **3 langkah**:

1. **Tulis** source code, simpan jadi `Welcome.java`
2. **Compile**: `javac Welcome.java` → compiler ngecek kodenya (syntax error ketahuan di sini) terus bikin **bytecode**: `Welcome.class`
3. **Run**: `java Welcome` → JVM nge-load bytecode-nya terus jalanin

```
Welcome.java ──javac──→ Welcome.class ──java──→ JVM (Windows)
  (source)                (bytecode)             JVM (Mac)
                                                 JVM (Linux)
```

## Jebakan di command-nya
| Command | |
|---|---|
| `javac Welcome.java` | ✅ javac butuh nama file **lengkap** pakai `.java` |
| `javac Welcome` | ❌ |
| `java Welcome` | ✅ java cuma butuh **nama class**, tanpa ekstensi |
| `java Welcome.class` | ❌ |

Gampang inget: **javac** = **c**ompiler, butuh **file**. **java** = jalanin **class**.

> ⚠️ `public class Test` **harus** disimpan di file `Test.java` (huruf besar/kecil ngaruh).

**Kenapa pakai bytecode?** File `.class` yang **sama** bisa jalan di semua platform yang punya JVM. Itu yang bikin Java portable.
''',

"1.7–1.8 Style and the 3 kinds of errors": r'''
**Gaya nulis yang bagus** (komentar, nama yang jelas, indent rapi, `{` di akhir baris) **gak ngubah** apa yang dikerjain program. Gunanya cuma biar gampang dibaca, termasuk sama lu sendiri minggu depan.

## 3 jenis error
| Jenis | Kapan ketahuan | Contoh |
|---|---|---|
| **syntax** (compile) error | pas **compile**, compiler nolak | lupa `;`, lupa `"`, `Sytem` |
| **runtime** error | pas **jalan**, program crash | `1 / 0` → ArithmeticException |
| **logic** error | **gak** ketahuan otomatis, hasilnya salah | rumus salah |

```java
System.out.println("Welcome to Java);      // syntax: tutup " hilang
System.out.println(1 / 0);                 // runtime: ArithmeticException
System.out.println((9 / 5) * 35 + 32);     // logic: nge-print 67, harusnya 95
System.out.println((9.0 / 5) * 35 + 32);   // ✅ 95.0
```

Kenapa yang ketiga salah? `9 / 5` itu pembagian **int**, hasilnya `1` (desimalnya dibuang). Java gak ngasih pesan apa-apa, karena dari sisi Java semuanya sah.

> ⚠️ **Logic error paling susah dicari**: programnya jalan lancar, cuma jawabannya salah.
''',
}
