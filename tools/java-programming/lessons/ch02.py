r"""Chapter 2 lessons, written the way the "Learn Java fundamentals" tutor chat taught them (keys = English slide titles).
Markdown subset: ## heading, **bold**, `code`, ```code blocks```, - / 1. lists, > note, | tables |, ---."""

ID = {
"2.1 Your first calculation": r'''
Hampir semua program kecil alurnya **4 langkah**:

1. **Deklarasi** variabel: nyiapin kotak di memori
2. **Isi** nilainya
3. **Hitung**
4. **Print** hasilnya

```java
double radius;                         // 1. siapin kotak
radius = 20;                           // 2. isi
double area = radius * radius * 3.14159;   // 3. hitung
System.out.println("The area is " + area); // 4. print
```

Habis deklarasi, kotaknya **masih kosong**. Variabel belum bisa dibaca sampai lu isi.

## `+` dengan String = sambung
Kalau salah satu sisi `+` itu String, `+` artinya **sambung teks**, bukan tambah.

| Tulisan | Artinya |
|---|---|
| `"area"` (pakai kutip) | **kata** area, ditulis apa adanya |
| `area` (tanpa kutip) | **nilai** di dalam variabel area |

```java
double r = 2.0;
System.out.println("r = " + r);   // r = 2.0
System.out.println("r");          // r
```

> ⚠️ `+` gak nambahin spasi sendiri. Kalau mau ada spasi, tulis spasinya di dalam kutip: `"r = "`.
''',

"2.2 Reading input with Scanner": r'''
Biar program bisa nerima ketikan user, pakai **Scanner**. Langkahnya selalu 3:

1. **Import** di paling atas file:
```java
import java.util.Scanner;   // atau import java.util.*; (kecepatannya sama aja)
```
2. **Bikin satu** Scanner, sekali buat seluruh program:
```java
Scanner input = new Scanner(System.in);
```
3. **Panggil** method yang cocok sama tipe datanya:

| Method | Baca apa |
|---|---|
| `nextInt()` | satu int |
| `nextDouble()` | satu double |
| `nextLong()` | satu long |
| `next()` | satu **kata** (sampai spasi) |

```java
System.out.print("Enter three numbers: ");
double n1 = input.nextDouble();
double n2 = input.nextDouble();
double n3 = input.nextDouble();
System.out.println((n1 + n2 + n3) / 3);
// user ngetik: 1 2 3   →   2.0
```
User boleh misahin angkanya pakai **spasi** atau **Enter**, dua-duanya jalan.

> ⚠️ Kalau `nextInt()` lagi nunggu terus user ngetik `3.5` atau `abc`, program crash: **InputMismatchException**.
''',

"2.3 Identifiers": r'''
**Identifier** = nama yang lu kasih buat variabel, konstanta, method, atau class.

## 4 aturan
1. Isinya cuma **huruf, angka, `_`, dan `$`**
2. **Gak boleh diawali angka**
3. Gak boleh **keyword** (`class`, `int`, `public`...) atau `true`, `false`, `null`
4. Panjangnya bebas, dan **huruf besar/kecil ngaruh**: `radius` ≠ `Radius`

| Nama | Valid? | Kenapa |
|---|---|---|
| `$343` | ✅ | `$` boleh di awal |
| `_x` | ✅ | `_` boleh di awal |
| `area2` | ✅ | angka boleh, asal gak di depan |
| `9X` | ❌ | diawali angka |
| `class` | ❌ | keyword |
| `my-var` | ❌ | `-` gak boleh |
| `a b` | ❌ | gak boleh ada spasi |

> ⚠️ `$343` keliatan aneh, tapi **valid**. Soal ujian suka pakai yang aneh-aneh gini buat ngetes lu hafal aturannya atau cuma ngira-ngira.
''',

"2.4 Variables and assignment": r'''
**Variabel** = kotak bernama di memori yang nyimpan **satu nilai** dengan **satu tipe**. Nilainya boleh diganti.

## `=` itu "simpan", bukan "sama dengan"
Java ngitung **sisi kanan** dulu, terus hasilnya **disimpan** di variabel kiri.
```java
int x;            // deklarasi
x = 1;            // isi
x = x + 1;        // kanan dulu: 1 + 1 = 2, terus simpan → x = 2
double d = 1.4;   // deklarasi + isi sekaligus
1 = x;            // ❌ kiri harus variabel
```
`x = x + 1` kalau di matematika gak masuk akal, tapi di Java artinya "ambil x, tambah 1, simpan lagi di x".

## Beberapa sekaligus
```java
int length, width;     // ✅ dua int, tipenya ditulis sekali
int a, int b;          // ❌ compile error
i = j = k = 1;         // ✅ jalan dari KANAN: k = 1, j = 1, i = 1
```

## Assignment juga punya nilai
```java
System.out.println(x = 5);   // nyimpan 5 di x, terus nge-print 5
```

> ⚠️ Variabel harus **dideklarasiin DAN diisi** sebelum dibaca. Dan Java ngebedain huruf besar/kecil: deklarasi `interestRate` terus nulis `interestrate` → compile error, variabelnya dianggap gak ada.
''',

"2.5 Constants and naming conventions": r'''
**Konstanta** = variabel yang nilainya **gak bisa diubah lagi**. Pakai `final`:
```java
final double PI = 3.14159;
PI = 3;           // ❌ compile error: PI itu final
```

**Kenapa pakai konstanta?**
- Gak ada "angka ajaib" yang diulang-ulang di mana-mana
- Kalau mau ganti nilainya, cukup di **satu tempat**
- Lebih gampang dibaca: `PI` lebih jelas daripada `3.14159`

## Aturan penamaan
Compiler **gak peduli**, tapi ujian dan programmer lain **peduli**:

| Jenis | Gaya | Contoh |
|---|---|---|
| variabel, method | **camelCase** (kata pertama kecil, sisanya diawali besar) | `radius`, `computeArea` |
| class | **TiapKataDiawaliBesar** | `ComputeArea` |
| konstanta | **HURUF_BESAR_PAKAI_UNDERSCORE** | `PI`, `MAX_VALUE` |

> ⚠️ Di soal, lu bisa nebak jenisnya cuma dari bentuk namanya. `MaxValue` = class, `maxValue` = variabel/method, `MAX_VALUE` = konstanta.
''',

"2.6 Number types, / and %": r'''
## 6 tipe angka
| Tipe | Ukuran | Kira-kira |
|---|---|---|
| `byte` | 1 byte | -128 … 127 |
| `short` | 2 byte | -32768 … 32767 |
| `int` | 4 byte | ± 2,1 miliar |
| `long` | 8 byte | ± 9,2 × 10^18 |
| `float` | 4 byte | ~7 digit desimal |
| `double` | 8 byte | ~15 digit desimal (paling presisi) |

## `/` dengan int: desimalnya **dipotong**
Kalau **dua-duanya int**, hasilnya int. Bagian desimal **dibuang** (bukan dibulatin):
```java
5 / 2      // 2   (bukan 2.5, bukan 3)
-7 / 2     // -3  (dipotong ke arah nol)
5.0 / 2    // 2.5 (salah satunya desimal → hasil desimal)
```

## `%` = sisa bagi
```java
7 % 3      // 1   (7 = 3×2 + 1)
-24 % 5    // -4  tandanya ngikutin angka KIRI
24 % -5    // 4
```
Contoh dipakai: hari ini Sabtu (6), 10 hari lagi hari apa? `(6 + 10) % 7 = 2` → Selasa.

## Bagi nol
| Kode | Hasil |
|---|---|
| `5 / 0` (int) | 💥 ArithmeticException |
| `5.0 / 0` | `Infinity` |
| `0.0 / 0` | `NaN` |
''',

"2.6 Math.pow and round-off": r'''
## Pangkat pakai `Math.pow`
Java **gak punya** operator pangkat. `^` itu XOR (beda banget), dan `**` gak ada.
```java
Math.pow(2, 3)      // 8.0   ← hasilnya SELALU double
Math.pow(4, 0.5)    // 2.0   (akar 4)
Math.pow(2.5, -2)   // 0.16
```

## Angka desimal itu gak persis
Komputer nyimpan desimal dalam biner, jadi banyak angka cuma **kira-kira**. Mirip `1/3` yang gak bisa ditulis persis di desimal (0,3333...).
```java
1.0 - 0.9           // 0.09999999999999998, bukan 0.1
1.0 / 3.0           // 0.3333333333333333   (double)
1.0F / 3.0F         // 0.33333334           (float, digitnya lebih dikit)
```
Bilangan **bulat** (`int`, `long`) selalu **pas**.

> ⚠️ Jangan pernah bandingin `double` pakai `==`. `1.0 - 0.9 == 0.1` hasilnya `false`.

> ⚠️ Jebakan klasik: `Math.pow(4, 1 / 2)`. Perhatiin `1 / 2` itu pembagian **int**. Kerjain yang di dalam kurung dulu.
''',

"2.7 Number literals": r'''
**Literal** = nilai yang langsung lu ketik di kode, kayak `5`, `3.14`, `'A'`.

## Default tipenya
| Lu ngetik | Java nganggepnya |
|---|---|
| angka bulat: `100` | **int** |
| angka desimal: `1.5` | **double** |

Mau tipe lain? Kasih akhiran:
```java
long x = 3000000000L;   // L = long (angkanya kegedean buat int)
float f = 1.0F;         // F = float
float g = 1.0;          // ❌ 1.0 itu double, gak muat ke float tanpa cast
byte b = 1000;          // ❌ byte cuma sampai 127
```

## Bentuk lain
| Tulisan | Nilai |
|---|---|
| `1.23e+2` | 123.0 (1,23 × 10²) |
| `1.23e-2` | 0.0123 |
| `1_200_229` | 1200229 (`_` cuma buat gampang dibaca) |
| `0xFF` | 255 (awalan `0x` = hexadesimal) |
| `0b101` | 5 (awalan `0b` = biner) |
| `010` | **8** (awalan `0` doang = **oktal**!) |

> ⚠️ Angka yang diawali `0` itu **oktal** (basis 8). Makanya `int month = 09;` compile error: 9 bukan digit oktal.
''',

"2.8 Operator precedence": r'''
Urutannya sama kayak matematika SD, cuma ada tambahan:

1. `( )` kurung
2. unary: `++`, `--`, `+`/`-` tanda, cast `(int)`
3. `*`, `/`, `%` (dari kiri ke kanan)
4. `+`, `-` (dari kiri ke kanan)
5. `=`, `+=`, `-=`... (dari kanan ke kiri)

Yang sering bikin salah: **`*`, `/`, `%` itu selevel**, jadi dikerjain **urut dari kiri**, bukan `*` dulu.

```java
4 + 20 / (3 - 1) * 2     // 4 + (20 / 2) * 2 = 4 + 20 = 24
10 / 3 * 3               // (10 / 3) * 3 = 3 * 3 = 9, bukan 10
2 + 3 * 4 % 5            // 2 + (12 % 5) = 2 + 2 = 4
```

## Cara ngerjainnya di kertas
Tulis **satu langkah per baris**, kayak gini:
```
10 / 3 * 3
= 3 * 3        ← 10/3 = 3 (int, dipotong)
= 9
```

> ⚠️ `5 / 9 * (100 - 32)` hasilnya **0**, karena `5 / 9` itu pembagian int = 0. Rumus Celsius yang bener: `(5.0 / 9) * (100 - 32)`.
''',

"2.9 Splitting time with / and %": r'''
`/` dan `%` itu pasangan:
- **`/`** = berapa **satuan utuh**
- **`%`** = **sisanya**

Kayak uang 4000 detik dituker ke menit: dapet 66 menit **utuh**, sisa 40 detik.
```java
int seconds = 4000;
int minutes = seconds / 60;            // 66
int remainingSeconds = seconds % 60;   // 40
System.out.println(minutes + ":" + remainingSeconds);   // 66:40
```

## Jam sekarang dari `currentTimeMillis`
`System.currentTimeMillis()` = jumlah **milidetik** sejak 1 Jan 1970 (UTC). Dipecah pakai `/` dan `%` berkali-kali:

| Mau | Rumus |
|---|---|
| detik sekarang | `total / 1000 % 60` |
| menit sekarang | `total / 1000 / 60 % 60` |
| jam sekarang (UTC) | `total / 1000 / 60 / 60 % 24` |

Polanya: **bagi** buat naik ke satuan lebih gede, **`%`** buat ambil sisa yang masih muat di satuan itu.
''',

"2.10 Augmented assignment: += -= *=": r'''
`x += 3` itu singkatan dari `x = x + 3`. Ada juga `-=`, `*=`, `/=`, `%=`.

## Aturan penting: sisi kanan dihitung **duluan**, utuh
```
x op= y   artinya   x = x op (y)
```
Perhatiin **kurungnya**. Seluruh sisi kanan dikurung dulu:

| Kode | Artinya | Bukan |
|---|---|---|
| `x *= y + 1` | `x = x * (y + 1)` | `x * y + 1` |
| `x -= x + 4` | `x = x - (x + 4)` | `x - x + 4` |

Contoh dengan angka:
```java
int x = 2;
x *= 3 + 1;      // x = 2 * (3 + 1) = 8
```

## Bonus: dia nge-cast sendiri
```java
int sum = 0;
sum += 4.5;      // ✅ legal, sum jadi 4 (desimalnya dipotong)
sum = sum + 4.5; // ❌ compile error: double gak bisa masuk int
```
Makanya `short s = 10; s += 1;` jalan, tapi `s = s + 1;` gak (karena `s + 1` itu int).
''',

"2.10 ++ and --": r'''
`x++` dan `++x` dua-duanya **nambah 1**. Bedanya cuma **nilai mana yang dipakai** di baris itu.

| Bentuk | Nama | Langkahnya |
|---|---|---|
| `++x` | pre-increment | **tambah dulu**, baru pakai nilai **baru** |
| `x++` | post-increment | pakai nilai **lama** dulu, baru tambah |

Ingetnya: **posisi `++` = kapan nambahnya**. Di depan = duluan, di belakang = belakangan.

```java
int a = 5;
int b = a++;     // b = 5 (nilai lama), terus a jadi 6
int c = ++a;     // a jadi 7 dulu, terus c = 7
```

## Cara ngerjain soal yang ribet
Java jalan dari **kiri ke kanan**. Ganti tiap bagian dengan nilainya **satu per satu**, sambil catat nilai variabel yang berubah:
```
int i = 10;
int n = i++ + i;
  i++  → pakai 10, i jadi 11
  + i  → sekarang i = 11
  n = 10 + 11 = 21
```

> ⚠️ Kalau `x++;` atau `++x;` berdiri **sendirian** di satu baris, hasilnya sama aja: x nambah 1.
''',

"2.11 Type conversion and casting": r'''
## Otomatis naik (widening)
Kalau tipe dicampur, yang **lebih kecil** dinaikin ke yang lebih gede, otomatis:
```
byte → short → int → long → float → double
```
```java
double d = 3;        // ✅ 3 jadi 3.0
int x = 5 / 2.0;     // ❌ hasilnya double, gak muat ke int
```

## Paksa turun (narrowing) = **cast**
Dari gede ke kecil harus lu paksa sendiri pakai `(tipe)`. Desimalnya **dipotong ke arah nol**, gak dibulatin:
```java
int i = (int) 3.9;      // 3
int j = (int) -3.9;     // -3
int y = (int) (5 / 2.0);   // 2
```

## Jebakan: cast lebih kuat dari `/`
Cast nempel ke angka **tepat di sebelahnya**, sebelum `/` dijalanin:

| Kode | Langkah | Hasil |
|---|---|---|
| `(double) 7 / 2` | `7.0 / 2` | `3.5` |
| `(double) (7 / 2)` | `(double) 3` | `3.0` |

## Trik 2 angka di belakang koma
```java
double tax = 11.853;
(int) (tax * 100) / 100.0     // 1185 / 100.0 = 11.85
```

> ⚠️ Cast **gak ngubah** variabel aslinya, cuma ngasih nilai baru. Dan `boolean` gak bisa di-cast ke angka sama sekali.
''',

"2.12 From problem to program: making change": r'''
Sebelum nulis kode, programmer mikir dulu. Urutan hidup sebuah software:
```
requirements → analisis → desain → implementasi → testing → deployment → maintenance
```

Buat soal kecil, analisis + desain cukup pakai **IPO**:
- **I**nput: apa yang dimasukin?
- **P**rocess: diapain?
- **O**utput: apa yang keluar?

## Contoh: ngitung kembalian
Jumlah uang (dalam sen) dipecah jadi koin: **quarter** (25¢), **dime** (10¢), **nickel** (5¢), **penny** (1¢).

Polanya: **`/` buat jumlah koin**, terus **`%` buat sisa** yang dibawa ke koin berikutnya.
```java
int remaining = 68;
int quarters = remaining / 25;   // 2 koin 25¢
remaining %= 25;                 // sisa 18
int dimes = remaining / 10;      // 1 koin 10¢
remaining %= 10;                 // sisa 8
int nickels = remaining / 5;     // 1 koin 5¢
remaining %= 5;                  // sisa 3 → 3 penny
```
Mirip kasir yang ngasih kembalian: ambil koin **paling gede** sebanyak mungkin, sisanya pakai koin yang lebih kecil.
''',

"2.13 Overflow and other pitfalls": r'''
## Overflow: angka "muter balik"
Tiap tipe punya batas. Kalau lewat, **gak ada error**, angkanya **muter** ke ujung satunya. Mirip odometer motor yang habis 99999 balik ke 00000.
```java
int value = 2147483647 + 1;      // -2147483648 (int paling kecil)
```

## Jebakan: dihitung sebagai int **dulu**
```java
long big = 2147483647 + 1;       // -2147483648 ❌ masih negatif!
long ok  = 2147483647L + 1;      //  2147483648 ✅
```
Di baris pertama, `2147483647 + 1` itu hitungan **int** (dua-duanya int), jadi udah overflow **sebelum** disimpan ke long. Kasih `L` biar hitungannya pakai long.

## Checklist jebakan Bab 2
| Jebakan | Contoh |
|---|---|
| overflow | `byte` lewat 127 |
| pembagian int yang gak disengaja | `1 / 2` = 0 |
| `==` di double | `1.0 - 0.9 == 0.1` → false |
| bikin Scanner berkali-kali | cukup **satu** |
''',
}
