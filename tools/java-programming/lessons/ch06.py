r"""Chapter 6 lessons, written the way the "Learn Java fundamentals" tutor chat taught them (keys = English slide titles).
Markdown subset: ## heading, **bold**, `code`, ```code blocks```, - / 1. lists, > note, | tables (\| = a | in a cell) |, ---."""

ID = {
"6.1 What a method is": r'''
**Method** = kumpulan perintah yang dikasih **nama**, buat ngerjain **satu tugas**. Tulis sekali, panggil sesering yang lu mau.

Mirip **resep**: lu nulis cara bikin nasi goreng sekali. Tiap mau masak, tinggal bilang "bikin nasi goreng", gak perlu nulis ulang langkahnya.

```java
public static int sum(int i1, int i2) {   // header
    int sum = 0;                          // body
    for (int i = i1; i <= i2; i++)
        sum += i;
    return sum;
}
```
```java
System.out.println(sum(1, 10));    // 55
System.out.println(sum(20, 30));   // 275
```

## Bagian-bagian header
```
public static   int      sum   (int i1, int i2)
  modifier    tipe return  nama   parameter
```

| Istilah | Artinya | Di contoh |
|---|---|---|
| **parameter** (formal) | variabel di header | `i1`, `i2` |
| **argumen** (aktual) | nilai yang lu kirim pas manggil | `1`, `10` |
| **tipe return** | tipe nilai yang dibalikin | `int` |
| **`void`** | gak ngebalikin apa-apa | |
| **signature** | **nama + tipe parameter** (urut) | `sum(int, int)` |

> ⚠️ Tipe return **bukan** bagian dari signature. Jadi `int m(int x)` dan `double m(int x)` itu **bentrok** (compile error): signature-nya sama-sama `m(int)`.
''',

"6.2 Calling a method and return": r'''
Pas lu manggil method, ini yang terjadi:

1. Nilai **argumen** di-copy ke **parameter**
2. **Body** method jalan
3. `return` ngirim **satu nilai** balik ke yang manggil
4. Yang manggil **lanjut** tepat setelah panggilan itu

```java
static int max(int a, int b) {
    if (a > b) return a;
    else return b;
}
// di main:
int k = max(3, 7);    // a = 3, b = 7 → return 7 → k = 7
```

Dari class lain, panggil pakai nama class-nya: `Math.max(3, 5)`.

## `return` vs `break` vs `continue`
Ini yang sering dituker:
| Perintah | Keluar dari |
|---|---|
| `continue` | sisa **putaran ini** aja |
| `break` | **loop**-nya |
| `return` | **seluruh method**, langsung balik ke yang manggil |

`return` di dalam loop gak cuma berhenti loop, tapi **keluar dari method**.

## Jebakan: "missing return"
```java
static int sign(int n) {
    if (n > 0) return 1;
    else if (n <= 0) return 0;
}   // ❌ compile error: missing return statement
```
Lu tahu dua kondisi itu nutupin semua angka, tapi **compiler gak mikirin logikanya**. Dia cuma lihat: kalau dua `if` gagal, gak ada `return`. Benerinnya: ganti yang terakhir jadi `else return 0;`.

> ⚠️ Method `void` gak ngebalikin apa-apa, jadi `int x = v();` itu compile error.
''',

"6.2 The call stack": r'''
Tiap kali method dipanggil, Java bikin **frame** (kotak) di **stack**, isinya parameter dan variabel lokal method itu.

Stack itu kayak **tumpukan piring**: piring yang ditaruh **terakhir** diambil **duluan**.
- Method dipanggil → frame-nya **ditaruh** di atas
- Method selesai → frame-nya **dibuang**, terus yang di bawahnya **lanjut dari tempat dia berhenti**

```java
static void a() { System.out.print("a1 "); b(); System.out.print("a2 "); }
static void b() { System.out.print("b "); }
// main manggil a():
```

| Langkah | Stack (atas → bawah) | Ke-print |
|---|---|---|
| main manggil a | a, main | `a1 ` |
| a manggil b | **b**, a, main | `b ` |
| b selesai | a, main | |
| a lanjut | a, main | `a2 ` |
| a selesai | main | |

Hasil: `a1 b a2`.

> ⚠️ Kunci soal ujian: setelah method yang dipanggil selesai, yang manggil **lanjut dari baris setelah panggilan**, bukan mulai dari awal. Tulis stack-nya di kertas.
''',

"6.3 void vs. value-returning": r'''
2 jenis method:

| Jenis | Kerjanya | Cara dipanggil |
|---|---|---|
| **`void`** | **ngelakuin** sesuatu (misal nge-print) | sebagai statement: `printGrade(90);` |
| **ngebalikin nilai** | **ngitung** terus `return` hasilnya | di dalam ekspresi: `char g = getGrade(90);` |

Analogi: `void` itu kayak nyuruh orang **nyapu** (dikerjain, selesai). Yang ngebalikin nilai itu kayak nyuruh orang **ngitung kembalian** (lu nunggu jawabannya).

```java
static char getGrade(double s) {
    if (s >= 90) return 'A';
    else if (s >= 80) return 'B';
    else return 'F';
}
```

## Pilih tipe return-nya
| Tugas | Tipe |
|---|---|
| print angka 1..100 | `void` |
| angka acak 1..100 | `int` |
| angka ada di range atau nggak? | `boolean` |
| huruf besar → huruf kecil | `char` |

> ⚠️ **Nge-print itu BUKAN nge-return.** Method `int` yang cuma `System.out.println(...)` tanpa `return` → compile error (missing return).

> ⚠️ Boleh `return` int dari method `double` (dilebarin otomatis). Kebalikannya **gak boleh**.
''',

"6.4 Pass by value": r'''
Pas dipanggil, nilai argumen di-**copy** ke parameter. Method kerja pakai **fotokopinya**.

Kayak lu ngasih **fotokopi** KTP ke orang. Dia boleh nyoret-nyoret fotokopinya, KTP asli lu tetap aman.

```java
static void increment(int n) {
    n++;                      // yang nambah cuma fotokopinya
}
// di main:
int x = 1;
increment(x);
System.out.println(x);        // 1, x gak berubah
```

| | `x` (di main) | `n` (di increment) |
|---|---|---|
| sebelum panggil | 1 | |
| masuk method | 1 | 1 (copy) |
| `n++` | 1 | 2 |
| method selesai | **1** | (dibuang) |

## Argumen harus cocok
Jumlah, urutan, dan tipenya harus cocok sama parameter. Tipe yang lebih kecil boleh **dilebarin** otomatis (`int` → `long` → `float` → `double`).

> ⚠️ Nama sama gak ngaruh: kalau parameternya juga dinamain `x`, tetap dua kotak terpisah.

> ⚠️ Java **selalu** pass by value. Buat object dan array, yang di-copy itu **alamatnya**, jadi ceritanya beda dikit (Bab 7 dan 9).
''',

"6.5 Case study: hex → decimal": r'''
Studi kasus ini ngajarin 2 hal: **trik Horner**, dan **mecah tugas jadi method kecil**.

## Trik Horner
Daripada ngitung pangkat 16 satu-satu, jalan dari **kiri ke kanan**: kali 16, tambah digit berikutnya.
```
ABCD = ((A × 16 + B) × 16 + C) × 16 + D
```
```java
value = value * 16 + digit;
```
Contoh `"2F"`:
| Karakter | digit | `value * 16 + digit` |
|---|---|---|
| (awal) | | 0 |
| `2` | 2 | 0 × 16 + 2 = 2 |
| `F` | 15 | 2 × 16 + 15 = **47** |

## Pecah jadi 2 method
- `hexCharToDecimal(char)` → ngurus **satu** karakter
- `hexToDecimal(String)` → nge-loop String-nya, manggil method pertama

```java
static int hexCharToDecimal(char ch) {
    if (ch >= 'A' && ch <= 'F') return 10 + ch - 'A';   // char itu angka!
    else return ch - '0';
}
static int hexToDecimal(String hex) {
    int value = 0;
    for (int i = 0; i < hex.length(); i++)
        value = value * 16 + hexCharToDecimal(hex.charAt(i));
    return value;
}
```

> ⚠️ Kesalahan yang sering: nulis ulang isi `hexCharToDecimal` di dalam loop, padahal tinggal **dipanggil**. Kalau udah punya method, pakai.
''',

"6.6 Overloading": r'''
**Overloading** = beberapa method **namanya sama**, tapi **daftar parameternya beda** (jumlah, tipe, atau urutan).

Kayak tombol "play" yang bisa muter lagu, video, atau podcast: namanya satu, tapi Java milih versi yang cocok berdasarkan **apa yang lu kasih**.

```java
static int    max(int a, int b)       { ... }
static double max(double a, double b) { ... }

max(3, 4)       // max(int, int)       → 4
max(3.0, 4.5)   // max(double, double) → 4.5
max(3, 4.5)     // 3 dilebarin ke double → max(double, double) → 4.5
```

## Cara Java milih
1. Cari yang **cocok persis** → menang
2. Gak ada? Cari yang bisa dicapai dengan **pelebaran paling kecil** (misal `char → int` lebih deket dari `char → double`)
3. Dua kandidat **sama bagusnya** → compile error: *"reference to max is ambiguous"*

| Aturan | |
|---|---|
| beda **tipe return** doang | ❌ bukan overloading, compile error |
| `long` → `double` | ✅ bisa dilebarin |
| `long` → `int` | ❌ gak bisa dikecilin otomatis |
''',

"6.7 Scope of local variables": r'''
**Scope** = daerah di mana variabel itu "hidup". Variabel lokal hidup dari **deklarasinya** sampai **`}`** yang nutup blok-nya.

Kayak tamu di kamar hotel: dia cuma ada di **kamarnya**. Kamar lain boleh punya tamu dengan nama sama, gak ada urusan.

## Aturannya
| Situasi | Boleh? |
|---|---|
| nama sama di blok yang **terpisah** (dua loop berurutan) | ✅ |
| nama sama di blok yang **bersarang** (di dalam blok yang masih punya nama itu) | ❌ already defined |
| pakai variabel `for` setelah loop selesai | ❌ udah mati |
| deklarasi ulang **parameter** di body method | ❌ parameter juga lokal |
| `x` di `f()` dan `x` di `main` | ✅ gak ada hubungannya sama sekali |

```java
for (int i = 1; i < 10; i++) { x += i; }
for (int i = 1; i < 10; i++) { y += i; }   // ✅ i yang beda

int x = 1;
for (int i = 1; i < 10; i++) {
    int x = 0;      // ❌ x masih hidup dari luar
}
```

> ⚠️ Cara ngecek: tunjuk deklarasinya, terus tarik garis ke `}` pasangannya. Di dalam garis itu, nama yang sama gak boleh dideklarasiin lagi.
''',

"6.8 Random numbers and characters": r'''
Ingat dari Bab 3: `Math.random()` ngasih double di `[0, 1)`. 0 bisa keluar, 1 gak pernah.

## Rumus angka bulat dari min sampai max
```java
(int)(Math.random() * (max - min + 1)) + min
```
`max - min + 1` = **berapa banyak** angka yang mungkin.

| Mau | Banyaknya | Kode |
|---|---|---|
| 5..10 | 6 | `(int)(Math.random() * 6) + 5` |
| 0 atau 1 | | `(int)(Math.random() + 0.5)` |

## Karakter acak
Karena char itu angka (Bab 4), caranya sama:
```java
(char)(ch1 + Math.random() * (ch2 - ch1 + 1))
(char)('a' + Math.random() * ('z' - 'a' + 1))   // huruf kecil acak
```

> ⚠️ Lupa cast `(char)` → yang keluar **angka** (97..122), bukan huruf.

> ⚠️ `(int)Math.random()` itu **selalu 0**: cast-nya kena duluan, motong angka di bawah 1 jadi 0. Kurung `Math.random() * ...` dulu, baru cast.
''',

"6.9 Abstraction and stepwise refinement": r'''
## Abstraksi = black box
Yang manggil method cuma perlu tahu **method-nya ngapain** (nama, parameter, deskripsi). **Gimana caranya** disembunyiin di dalam body.

Kayak lu pakai `Math.sqrt(9)`: lu tahu hasilnya 3.0, tapi gak perlu tahu rumus di dalamnya. Ini namanya **information hiding** / **enkapsulasi**.

## Stepwise refinement = pecah-pecah
Masalah gede dipecah jadi kecil, terus dipecah lagi, sampai tiap bagian cukup kecil buat jadi **satu method**. Disebut juga *divide and conquer*.

Contoh program kalender:
```
PrintCalendar
├── readInput
└── printMonth
    ├── printMonthTitle
    └── printMonthBody
        ├── getStartDay
        └── getNumberOfDaysInMonth
```

## 2 cara bangunnya
| Cara | Mulai dari | Trik |
|---|---|---|
| **top-down** | `main` dulu | method yang belum jadi diisi **stub** |
| **bottom-up** | method kecil dulu | tiap method dites sendiri |

**Stub** = versi method yang **simpel dan belum lengkap**, cuma biar yang manggil bisa dites:
```java
static int getStartDay(int year, int month) {
    return 1;   // stub: belum ngitung beneran
}
```
Dua cara ini boleh dicampur. Intinya bangun program **sedikit-sedikit** dan tes tiap langkah.
''',
}
