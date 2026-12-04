r"""Chapter 3 lessons, written the way the "Learn Java fundamentals" tutor chat taught them (keys = English slide titles).
Markdown subset: ## heading, **bold**, `code`, ```code blocks```, - / 1. lists, > note, | tables |, ---."""

ID = {
"3.2 boolean and comparisons": r'''
Program yang bisa **milih** butuh jawaban ya/nggak. Di Java itu tipe **`boolean`**: isinya cuma `true` atau `false`.

## 6 operator perbandingan
| Operator | Artinya | `5 ? 3` |
|---|---|---|
| `<` | kurang dari | false |
| `<=` | kurang dari atau sama | false |
| `>` | lebih dari | true |
| `>=` | lebih dari atau sama | true |
| `==` | sama dengan | false |
| `!=` | gak sama | true |

```java
int age = 20;
boolean isAdult = age >= 18;   // hasil perbandingan bisa disimpan: true
```

## 3 jebakan
- **`==`** (dua `=`) buat bandingin. **`=`** (satu) buat ngisi. `=<`, `=>`, `<>` gak ada di Java.
- `true`/`false` **bukan** 1/0. `if (1)` itu compile error di Java.
- `double` itu kira-kira, jadi `0.1 + 0.2 == 0.3` hasilnya **false**. Bandingin double pakai toleransi:
```java
Math.abs(a - b) < 1E-14     // "cukup deket" dianggap sama
```

> ⚠️ `<=` dan `>=` juga ngitung yang **sama**. `5 >= 5` itu true.
''',

"3.3–3.4 if and if-else": r'''
## `if`: jalan cuma kalau true
```java
if (radius >= 0) {
    System.out.println("Area: " + radius * radius * 3.14159);
}
```
Kurung `( )` di kondisi **wajib**.

## `if-else`: pilih **tepat satu** dari dua
```java
if (radius >= 0) {
    System.out.println("Area: " + radius * radius * 3.14159);
} else {
    System.out.println("Negative input");
}
```
Kayak persimpangan: lu cuma bisa belok **kiri atau kanan**, gak bisa dua-duanya.

## Dua `if` terpisah = dua pertanyaan terpisah
```java
if (number % 5 == 0) System.out.println("HiFive");
if (number % 2 == 0) System.out.println("HiEven");
```
Ini **bukan** if-else. Tiap `if` dicek sendiri-sendiri, jadi **dua-duanya bisa jalan**, atau dua-duanya gak jalan.

| Struktur | Berapa cabang yang bisa jalan |
|---|---|
| `if-else` | tepat **1** |
| dua `if` terpisah | **0, 1, atau 2** |

`{ }` boleh gak ditulis kalau isinya cuma satu statement, tapi mending **tulis aja**: nanti kalau nambah baris, gak ada yang rusak.

> ⚠️ Mau nyimpen hasil tes? Gak perlu if: `boolean even = number % 2 == 0;`
''',

"3.5 Multi-way if: order matters": r'''
Rantai `else if` itu kayak **satpam berlapis**: dicek dari **atas ke bawah**, dan kondisi true **pertama** yang menang. Sisanya **dilewatin**, walaupun sebenernya juga true.

```java
if (score >= 90.0)      grade = 'A';
else if (score >= 80.0) grade = 'B';   // di sini score pasti < 90
else if (score >= 70.0) grade = 'C';
else if (score >= 60.0) grade = 'D';
else                    grade = 'F';
```

Perhatiin baris `B`: gak perlu nulis `score >= 80 && score < 90`. Kalau score ≥ 90, dia udah "ditangkep" di baris `A` dan gak pernah nyampe sini.

## Aturannya
- Taruh kondisi **paling ketat** (paling susah dipenuhi) **paling atas**
- Kondisi berikutnya gak perlu ngulang yang udah disaring

## Kalau urutannya kebalik
```java
if (score >= 60)      grade = 'D';   // 95 juga ≥ 60 → berhenti di sini!
else if (score >= 90) grade = 'A';   // gak pernah kesampean
```
Semua nilai ≥ 60 nyangkut di `D`. Ini **logic error**: bisa di-compile, tapi hasilnya salah.
''',

"3.6 The dangling else": r'''
**Aturan:** `else` itu punya **`if` terdekat di atasnya** yang belum punya `else`.

Indentasi (spasi di depan baris) **gak ada artinya** buat compiler. Itu cuma buat mata manusia, dan bisa nipu.

```java
int i = 1, j = 2, k = 3;
if (i > j)
    if (i > k)
        System.out.println("A");
else                          // keliatannya punya if (i > j)...
    System.out.println("B");  // ...tapi sebenernya punya if (i > k)
```
Compiler bacanya begini:
```java
if (i > j) {
    if (i > k) System.out.println("A");
    else       System.out.println("B");
}
```
`i > j` itu false, jadi **seluruh blok dilewatin**: gak ada yang ke-print.

## Cara benerinnya: kurung kurawal
```java
if (i > j) {
    if (i > k) System.out.println("A");
} else
    System.out.println("B");    // sekarang punya if (i > j) → nge-print B
```

> ⚠️ Di soal ujian, **abaikan indentasinya**. Pasangin tiap `else` ke `if` terdekat yang masih "jomblo", baru trace.
''',

"3.6 Common if mistakes": r'''
4 kesalahan yang paling sering keluar di soal:

## 1. Titik koma setelah kondisi
```java
if (x > 0);                         // ← ; ini badan if-nya (kosong)
    System.out.println("positive"); // ← ini BUKAN bagian if, selalu jalan
```
Bisa di-compile, jadi ini **logic error**. Sama kayak jebakan `;` di `for` di Bab 5.

## 2. `=` bukannya `==`
```java
boolean even = false;
if (even = true) { ... }   // ngisi even dengan true, terus cek → SELALU true
int x = 3;
if (x = 5) { ... }         // ❌ compile error: hasil x = 5 itu int, bukan boolean
```

## 3. `== true` itu mubazir
| Ditulis | Lebih bagus |
|---|---|
| `if (isPrime == true)` | `if (isPrime)` |
| `if (isPrime == false)` | `if (!isPrime)` |

## 4. Lupa kurung
```java
if x > 5 { ... }      // ❌ compile error, kurungnya wajib
```
''',

"3.7 Random numbers": r'''
`Math.random()` ngasih angka desimal acak:
```
0.0 <= Math.random() < 1.0
```
`0.0` **bisa** keluar, `1.0` **gak pernah**.

## Resep angka acak bulat
Kali dulu, **baru** cast ke int (cast motong desimalnya):
```java
(int)(Math.random() * 10)        // 0 … 9
(int)(Math.random() * 6) + 1     // 1 … 6  (dadu)
```

Rumus umumnya:
```
a + (int)(Math.random() * b)   →   a sampai a + b - 1
```
`b` = **berapa banyak** angka yang mungkin, `a` = angka **paling kecil**.

Contoh: mau 20 … 29 → ada 10 angka, mulai dari 20 → `20 + (int)(Math.random() * 10)`.

## Jebakan kurung
```java
(int)Math.random() * 4      // SELALU 0!
(int)(Math.random() * 4)    // 0 … 3 ✅
```
Di baris pertama, cast nempel ke `Math.random()` **duluan** (cast lebih kuat dari `*`). Angka di bawah 1.0 dipotong jadi `0`, terus `0 * 4 = 0`.
''',

"3.8–3.9 BMI, tax and System.exit": r'''
Dua contoh program di buku yang pakai `if` bertingkat.

## BMI
`BMI = berat / (tinggi × tinggi)`
```java
if (bmi < 18.5)      System.out.println("Underweight");
else if (bmi < 25)   System.out.println("Normal");
else if (bmi < 30)   System.out.println("Overweight");
else                 System.out.println("Obese");
```
Tiap baris cuma butuh **batas atas**, karena batas bawahnya udah disaring baris sebelumnya (ingat 3.5).

## Pajak
1. Pilih **status** (single, married, ...) pakai `if / else if`
2. Di dalam tiap status, hitung pajak per **bracket**
3. `else` terakhir buat nangkep status yang ngaco:
```java
else {
    System.out.println("Error: invalid status");
    System.exit(1);    // stop program, kode error
}
```

## `System.exit(kode)`
Langsung **mematikan** program di baris itu juga.

| Kode | Artinya |
|---|---|
| `0` | selesai **normal** |
| selain 0 (misal `1`) | selesai karena **error** |
''',

"3.10 Logical operators and XOR": r'''
4 operator buat gabungin `boolean`:

| Operator | Nama | true kalau... |
|---|---|---|
| `!` | NOT | kebalikannya |
| `&&` | AND | **dua-duanya** true |
| `\|\|` | OR | **minimal satu** true |
| `^` | XOR | dua-duanya **beda** (persis satu yang true) |

## Tabel kebenaran
| p1 | p2 | `p1 && p2` | `p1 \|\| p2` | `p1 ^ p2` |
|---|---|---|---|---|
| T | T | T | T | **F** |
| T | F | F | T | T |
| F | T | F | T | T |
| F | F | F | F | F |

Bedanya OR sama XOR cuma di **baris pertama**: dua-duanya true → OR bilang true, XOR bilang **false**.

Analogi XOR: lampu tangga dengan **dua saklar**. Lampu nyala kalau posisi saklarnya **beda**.

```java
int n = 15;
boolean both = (n % 3 == 0) && (n % 5 == 0);   // true: habis dibagi 3 DAN 5
boolean one  = (n % 3 == 0) ^ (n % 5 == 0);    // false: dua-duanya true, gak beda
```

> ⚠️ Cara ngerjain soal: hitung **tiap sisi dulu** jadi T/F, tulis di kertas, baru gabungin pakai tabel.
''',

"3.10 Ranges and De Morgan": r'''
## Range ala matematika gak jalan
```java
if (-10 < x < 0)               // ❌ compile error
if ((-10 < x) && (x < 0))      // ✅
```
Kenapa? Java ngerjain `-10 < x` dulu → hasilnya `boolean`. Terus `boolean < 0` itu gak masuk akal, jadi compile error.

## Hukum De Morgan
Cara "buka kurung" yang ada `!`-nya: **balik operatornya**, terus **kasih `!` ke tiap sisi**.

| Sebelum | Sesudah |
|---|---|
| `!(a && b)` | `!a \|\| !b` |
| `!(a \|\| b)` | `!a && !b` |

Dalam bahasa sehari-hari:
- "**Gak** (hujan **dan** dingin)" = "gak hujan **atau** gak dingin" (minimal satu yang gak)
- "**Gak** (kopi **atau** teh)" = "gak kopi **dan** gak teh" (dua-duanya gak)

Contoh dipakai: `x != y` itu sama aja dengan `!(x == y)`.

> ⚠️ Kesalahan paling sering: cuma ngasih `!` ke tiap sisi tapi **lupa balik** `&&` jadi `||` (atau sebaliknya).
''',

"3.10 Short-circuit && and ||": r'''
`&&` dan `||` itu **males**: begitu jawabannya udah pasti, sisi kanan **gak dihitung sama sekali**.

| Kalau sisi kiri... | Hasil pasti | Sisi kanan |
|---|---|---|
| `false && ...` | false | **dilewatin** |
| `true \|\| ...` | true | **dilewatin** |

Kayak satpam: kalau KTP-nya udah gak ada, gak perlu ngecek tiketnya lagi.

## Kenapa ini penting: `++` / `--` di sisi kanan
```java
int x = 10, y = 10;
boolean b1 = (y > 10) && (x-- > 10);   // kiri false → x-- gak jalan, x tetap 10
boolean b2 = (y >= 10) || (x++ > 10);  // kiri true  → x++ gak jalan, x tetap 10
```

## `&` dan `|` tunggal: **selalu** ngitung dua sisi
```java
int z = 1;
boolean b3 = (z > 1) & (z++ < 10);     // kiri false, tapi kanan TETAP jalan → z jadi 2
```

## Dipakai buat jaga-jaga
```java
if (y != 0 && x / y > 1) { ... }   // kalau y = 0, pembagiannya gak pernah dijalanin
```

> ⚠️ Di soal "x jadi berapa?", cek dulu sisi kiri. Kalau udah nentuin hasil, coret sisi kanan.
''',

"3.11–3.12 Leap year and lottery": r'''
## Tahun kabisat
Aturannya: habis dibagi **4** tapi **gak** habis dibagi **100**, **ATAU** habis dibagi **400**.
```java
boolean isLeapYear = (year % 4 == 0 && year % 100 != 0) || (year % 400 == 0);
```

| Tahun | ÷4? | ÷100? | ÷400? | Kabisat? |
|---|---|---|---|---|
| 2024 | ✅ | ❌ | ❌ | ✅ (sisi kiri) |
| 2023 | ❌ | ❌ | ❌ | ❌ |
| 2000 | ✅ | ✅ | ✅ | ✅ (sisi kanan) |
| 1900 | ✅ | ✅ | ❌ | ❌ |

## Lotre: pecah angka 2 digit
Pakai pasangan `/` dan `%` dari Bab 2:
```java
int lottery = 73;
int digit1 = lottery / 10;   // 7 (puluhan)
int digit2 = lottery % 10;   // 3 (satuan)
```
Terus cek hadiah dari yang **paling ketat** duluan (ingat 3.5):
1. angkanya **persis sama** → hadiah gede
2. dua digitnya cocok tapi **kebalik** → hadiah sedang
3. **satu** digit cocok → hadiah kecil
''',

"3.13 switch and fall-through": r'''
`switch` ngebandingin **satu nilai** sama banyak pilihan (`case`). Lebih rapi dari `if` bertingkat kalau yang dicek cuma "sama dengan".

```java
switch (day) {
    case 1:  System.out.println("Mon"); break;
    case 2:  System.out.println("Tue"); break;
    default: System.out.println("Other");
}
```

## Aturannya
- Nilai yang di-switch: `byte`, `short`, `int`, `char`, atau `String`. **Bukan** `long`, `float`, `double`, `boolean`.
- Nilai `case` harus **konstanta**, tipenya sama, gak boleh dobel
- `default` boleh gak ada

## Jebakan besar: fall-through
Begitu ada `case` yang cocok, **semua baris di bawahnya ikut jalan** sampai ketemu `break` (atau `}`). Label `case` di bawahnya **gak dicek lagi**.

Kayak naik lift tanpa tombol stop: masuk di lantai yang cocok, terus kebawa turun terus sampai ada `break`.
```java
int k = 1;
switch (k) {
    case 1: System.out.print("x");
    case 2: System.out.print("y"); break;
    case 3: System.out.print("z");
}
// output: xy   (masuk di case 1, jatuh ke case 2, berhenti di break)
```

## Fall-through yang disengaja
```java
case 1: case 2: case 3: case 4: case 5:
    System.out.println("Weekday"); break;
```
''',

"3.14 The conditional operator ? :": r'''
`? :` itu **if-else versi satu baris** yang ngasih **nilai**.
```
kondisi ? nilai1 : nilai2
```
Kondisi true → hasilnya `nilai1`. False → `nilai2`.

```java
y = (x > 0) ? 1 : -1;
```
sama persis dengan:
```java
if (x > 0) y = 1;
else       y = -1;
```

Bedanya: `if` itu **perintah**, `? :` itu **ekspresi** (punya nilai). Jadi bisa ditaruh langsung di `println`:
```java
System.out.println(n % 2 == 0 ? "even" : "odd");
```
Ini satu-satunya operator di Java yang punya **3 operand**.

## Bisa ditumpuk
```java
String size = x > 10 ? "big" : x > 3 ? "medium" : "small";
```
Bacanya dari kiri: >10? big. Kalau nggak, >3? medium. Kalau nggak, small.

> ⚠️ Kalau satu sisi `int` dan sisi lain `double`, hasilnya **selalu double**, walaupun yang kepilih sisi int.

> ⚠️ Mau nyimpen boolean? Gak usah `? :` sama sekali: `even = number % 2 == 0;`
''',

"3.15 Precedence and associativity": r'''
Kalau satu baris punya banyak operator, Java ngerjain yang **paling tinggi** duluan:

| Urutan | Operator |
|---|---|
| 1 | `x++` `x--` |
| 2 | `++x` `--x`, unary `+` `-` |
| 3 | `(cast)` |
| 4 | `!` |
| 5 | `*` `/` `%` |
| 6 | `+` `-` |
| 7 | `<` `<=` `>` `>=` |
| 8 | `==` `!=` |
| 9 | `^` |
| 10 | `&&` |
| 11 | `\|\|` |
| 12 | `=` `+=` `-=` ... |

Buat logika, ingat aja: **`!` → `^` → `&&` → `||`**. Hitungan dan perbandingan selalu duluan sebelum semua itu.

## Cara ngerjain
Kurungin **satu langkah** per baris:
```
true || false && false
= true || (false && false)   ← && dulu
= true || false
= true
```

## Level sama
Dari **kiri ke kanan**, **kecuali** assignment (`=`, `+=`...) yang dari **kanan ke kiri**:
```java
a = b += c = 5;    // a = (b += (c = 5))
```

> ⚠️ Kalau ragu waktu nulis kode sendiri, **tambahin kurung**. Gak ada ruginya.
''',
}
