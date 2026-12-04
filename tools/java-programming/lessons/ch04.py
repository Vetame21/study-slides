r"""Chapter 4 lessons, written the way the "Learn Java fundamentals" tutor chat taught them (keys = English slide titles).
Markdown subset: ## heading, **bold**, `code`, ```code blocks```, - / 1. lists, > note, | tables (\| = a | in a cell) |, ---."""

ID = {
"4.2 The Math class": r'''
`Math` itu **kotak perkakas** bawaan Java. Method-nya **static**, jadi dipanggil lewat nama class, **gak perlu `new`**:
```java
Math.sqrt(4)      // 2.0
Math.PI           // 3.141592653589793
Math.E            // 2.718281828459045
```

## Yang sering dipakai
| Method | Artinya | Contoh |
|---|---|---|
| `Math.pow(a, b)` | a pangkat b | `Math.pow(2, 3)` → `8.0` |
| `Math.sqrt(a)` | akar | `Math.sqrt(9)` → `3.0` |
| `Math.exp(a)` | e pangkat a | |
| `Math.log(a)` | ln (logaritma natural) | |
| `Math.log10(a)` | log basis 10 | `Math.log10(1000)` → `3.0` |

> ⚠️ Semuanya ngebalikin **double**. `Math.pow(2, 3)` itu `8.0`, bukan `8`. Di soal "nge-print apa", jangan lupa `.0`-nya.

## Trigonometri pakai **radian**
`sin`, `cos`, `tan`, `asin`... semuanya mikir dalam **radian**, bukan derajat.
```java
Math.sin(Math.PI / 2)              // 1.0  (π/2 radian = 90°)
Math.sin(Math.toRadians(30))       // 0.49999999999999994 (≈ 0.5)
Math.sin(35)                       // ❌ ini 35 RADIAN, bukan 35°
```
Ubah dulu pakai `Math.toRadians(derajat)`, atau balik pakai `Math.toDegrees(radian)`.
''',

"4.2 Rounding, min, max, abs": r'''
4 cara bulatin angka. Bayangin angkanya di **garis bilangan**:

- **`ceil`** = **ceiling** (langit-langit) → naik ke bilangan bulat di **atasnya**
- **`floor`** = **lantai** → turun ke bilangan bulat di **bawahnya**
- **`rint`** = ke yang **terdekat**. Kalau pas di tengah (x.5) → pilih yang **genap**
- **`round`** = `(long) Math.floor(x + 0.5)` → tambah 0.5, terus lantai

| x | `ceil` | `floor` | `rint` | `round` |
|---|---|---|---|---|
| 2.1 | 3.0 | 2.0 | 2.0 | 2 |
| -2.1 | -2.0 | -3.0 | -2.0 | -2 |
| 2.5 | 3.0 | 2.0 | 2.0 | 3 |
| -2.5 | -2.0 | -3.0 | -2.0 | -2 |

Perhatiin kolom terakhir: **cuma `round`** yang ngasih bilangan bulat beneran (`long`, atau `int` kalau argumennya float). Tiga lainnya ngasih **double** (`.0`).

> ⚠️ Angka negatif sering bikin salah. `floor(-2.1)` itu **-3.0** (turun = makin negatif), bukan -2.0. `round(-2.5)` = `floor(-2.5 + 0.5)` = `floor(-2.0)` = **-2**.

## `max`, `min`, `abs`
Tipe hasilnya **ngikutin argumen**: dua int → int, ada double → double.
```java
Math.max(2, 3)       // 3
Math.max(2.5, 3)     // 3.0  (ada double)
Math.abs(-7)         // 7
```
''',

"4.3 char, Unicode and escape sequences": r'''
**`char`** nyimpan **satu karakter**, pakai **kutip satu**:
```java
char letter = 'A';     // char
String word = "A";     // String (kutip dua), beda tipe!
```

## Unicode
Tiap karakter sebenernya punya **nomor kode**. Java pakai **Unicode** (16 bit), ditulis `'\u0041'` (4 digit hex). **ASCII** itu bagian awal Unicode.

3 angka yang wajib inget:
| Karakter | Kode |
|---|---|
| `'0'` | 48 |
| `'A'` | 65 |
| `'a'` | 97 |

Angka dan huruf **urut**, jadi sisanya bisa diitung: `'c'` = 97 + 2 = 99, dan `'a' - 'A'` = 32.

## Escape sequence
Karakter yang susah diketik ditulis pakai `\` di depannya:
| Tulisan | Artinya |
|---|---|
| `\t` | tab |
| `\n` | baris baru |
| `\\` | satu backslash `\` |
| `\"` | kutip dua di dalam String |
| `\'` | kutip satu |

```java
System.out.println("He said \"Hi\"");        // He said "Hi"
System.out.println("C:\\docs\\a.txt");       // C:\docs\a.txt
"smith\exam1"                                // ❌ \e bukan escape yang valid
```

> ⚠️ Di kode, **dua** backslash `\\` = **satu** backslash yang kecetak.
''',

"4.3 char is a number": r'''
Rahasia `char`: dia itu sebenernya **angka** (kodenya). Huruf cuma cara Java **nampilin** angka itu.

## char ↔ int
```java
int i = 'a';          // otomatis: 97
char c = 97;          // konstanta yang muat boleh: 'a'
int n = 98;
char d = (char) n;    // variabel int butuh cast: 'b'
```

## Pas ngitung, char jadi int
```java
'a' + 1               // 98 (angka, bukan 'b')
(char)('a' + 1)       // 'b' (cast balik ke char)
'z' - 'a'             // 25
```

| Kode | Hasil | Kenapa |
|---|---|---|
| `'a' + 1` | `98` | char + int = int |
| `(char)('a' + 1)` | `'b'` | di-cast balik |
| `char e = d + 1;` | ❌ compile error | `d + 1` itu int, butuh cast |
| `d++` / `d += 2` | ✅ | `++` dan `+=` nge-cast sendiri (ingat Bab 2) |

## Bandingin char = bandingin kodenya
```java
if (ch >= 'A' && ch <= 'Z')   // huruf besar
```

> ⚠️ `(char) 4` **bukan** `'4'`. Itu karakter dengan **kode 4** (gak keliatan). Karakter `'4'` kodenya 52.
''',

"4.3 The Character class": r'''
Daripada nulis `ch >= 'A' && ch <= 'Z'` terus-terusan, Java punya class **`Character`** yang isinya helper **static**. Semuanya nerima satu `char`:

| Method | Ngecek / ngasih |
|---|---|
| `Character.isDigit(ch)` | angka 0–9? |
| `Character.isLetter(ch)` | huruf? |
| `Character.isLetterOrDigit(ch)` | huruf atau angka? |
| `Character.isLowerCase(ch)` | huruf kecil? |
| `Character.isUpperCase(ch)` | huruf besar? |
| `Character.toLowerCase(ch)` | versi huruf kecilnya |
| `Character.toUpperCase(ch)` | versi huruf besarnya |

Dua cara ini sama aja:
```java
char ch = 'q';
// cara manual
if (ch >= 'a' && ch <= 'z') System.out.println("lowercase");
// pakai Character
if (Character.isLowerCase(ch)) System.out.println("lowercase");
```

> ⚠️ `Character` **gak punya** `equalsIgnoreCase` atau `compareToIgnoreCase`. Itu method **String**. Soal ujian suka nyampur dua class ini.
''',

"4.4 String basics": r'''
**`String`** = deretan karakter. Dia **class** (tipe referensi), bukan primitive kayak `int`.

Bedanya sama `Math`: method String itu method **instance**, jadi dipanggil di **object**-nya:
```java
String message = "Welcome to Java";
message.length()     // 15          ← dipanggil di message
Math.sqrt(4)         // 2.0         ← dipanggil di class Math
```

## Index mulai dari 0
```
 W  e  l  c  o  m  e     t  o     J  a  v  a
 0  1  2  3  4  5  6  7  8  9 10 11 12 13 14
```
```java
message.charAt(0)    // 'W'
message.charAt(14)   // 'a' (terakhir = length() - 1)
message.charAt(15)   // 💥 StringIndexOutOfBoundsException
message[0]           // ❌ gak ada di Java, pakai charAt
```

> ⚠️ String pakai `length()` (ada kurung). Array pakai `.length` (**tanpa** kurung). Ini sering dituker di soal.

## `+` jalan dari kiri ke kanan
Selama **belum ketemu String**, `+` masih **ngitung**. Begitu ada String, sisanya **nyambung**.
```java
"Java " + 1 + 2      // "Java 12"   (String duluan → nyambung semua)
1 + 2 + "A" + 3 + 4  // "3A34"      (1+2 dihitung dulu, baru nyambung)
'A' + 1              // 66          (gak ada String → char + int = int)
```
Kerjain satu `+` per langkah, dari kiri.
''',

"4.4 Changing and reading Strings": r'''
## String gak pernah berubah
`toUpperCase()`, `toLowerCase()`, `trim()` **gak ngubah** String aslinya. Mereka ngasih **String baru**.
```java
String s = "  Java  ";
s.trim();                  // hasilnya dibuang, s tetap "  Java  "
s = s.trim();              // ✅ simpan hasilnya: s = "Java"
"Java".toUpperCase()       // "JAVA"
```
`trim()` buang spasi di **depan dan belakang** aja, yang di tengah gak.

## Baca String dari Scanner
| Method | Baca apa | Berhenti di |
|---|---|---|
| `input.next()` | satu **kata** | spasi / Enter |
| `input.nextLine()` | **sisa baris** | Enter |

Bayangin `next()` itu ngambil **satu kata**, sedangkan `nextLine()` ngambil **semua sisa** di baris itu, termasuk spasi di depannya.
```java
// user ngetik:  Hello World
String a = input.next();       // "Hello"
String b = input.nextLine();   // " World"  ← spasinya ikut!
```

## Gak ada `nextChar()`
Buat baca satu karakter: ambil satu kata, terus ambil huruf pertamanya.
```java
char ch = input.next().charAt(0);
```
''',

"4.4 Comparing, substring, searching": r'''
## Bandingin isi: `equals`, bukan `==`
```java
s1.equals(s2)              // isinya sama?
s1.equalsIgnoreCase(s2)    // sama, huruf besar/kecil gak dipeduliin
s1 == s2                   // ❌ ngebandingin ALAMAT (ingat Bab 9), bukan isi
```

## `compareTo`: urutan kamus
Hasilnya angka: **negatif** (s1 duluan), **0** (sama), **positif** (s1 belakangan).
Cara ngitung: cari karakter **pertama yang beda**, kurangin kodenya. Kalau semua sama tapi panjangnya beda, kurangin **panjangnya**.
```java
"abc".compareTo("aba")      // 2   ('c' 99 - 'a' 97)
"Zebra".compareTo("apple")  // -7  ('Z' 90 - 'a' 97)
"abc".compareTo("abcd")     // -1  (panjang 3 - 4)
```
`<` dan `>` gak jalan di String.

## Nyari dan motong
| Method | Hasil |
|---|---|
| `startsWith(x)`, `endsWith(x)`, `contains(x)` | true/false |
| `indexOf(x)` | posisi **pertama**, atau **-1** kalau gak ada |
| `lastIndexOf(x)` | posisi **terakhir** |
| `substring(b)` | dari index b sampai habis |
| `substring(b, e)` | dari b sampai **e - 1** (panjangnya e - b) |

```java
"SELECT".substring(0, 5)    // "SELEC"  (index 0–4, yang ke-5 gak ikut)
```

## Pola: pisahin nama depan & belakang
```java
String name = "John Smith";
int k = name.indexOf(' ');               // 4
String first = name.substring(0, k);     // "John"
String last  = name.substring(k + 1);    // "Smith"
```

> ⚠️ `substring(b, e)` itu **e gak ikut**. Mirip `for (i = b; i < e; i++)`.
''',

"4.4 Strings ↔ numbers": r'''
Input dari user sering dateng sebagai **teks**. Buat ngitung, ubah dulu jadi angka.

## String → angka
```java
int i = Integer.parseInt("123");         // 123
double d = Double.parseDouble("1.5");    // 1.5
```
`I` dan `D` **huruf besar**: `Integer` dan `Double` itu nama class.

## Angka → String
```java
String s1 = 123 + "";             // "123" (trik nyambung sama String kosong)
String s2 = String.valueOf(123);  // "123"
```

| Dari → Ke | Cara |
|---|---|
| `"12"` → `12` | `Integer.parseInt("12")` |
| `"1.5"` → `1.5` | `Double.parseDouble("1.5")` |
| `12` → `"12"` | `12 + ""` atau `String.valueOf(12)` |

> ⚠️ Teks yang bukan angka valid → crash pas jalan: **NumberFormatException**. `Integer.parseInt("12.5")` juga crash, karena `12.5` bukan int.

> ⚠️ Habis di-parse, hasilnya int beneran. Tapi kalau langsung di-`+` sama String lagi, ya nyambung lagi (ingat 4.4 String basics).
''',

"4.5 Case studies: hex digits and birthdays": r'''
Dua contoh program yang manfaatin **char itu angka**.

## Digit hex → desimal
Hex pakai `0–9` lalu `A–F` (A = 10, B = 11, ... F = 15).

Karena huruf urut, nilai huruf = **jaraknya dari `'A'`** + 10:
```java
char ch = Character.toUpperCase('c');   // 'C'
if (ch >= 'A' && ch <= 'F') {
    int value = ch - 'A' + 10;          // 'C' - 'A' = 2, + 10 = 12
    System.out.println("The decimal value is " + value);
} else if (Character.isDigit(ch)) {
    System.out.println("The decimal value is " + ch);
}
```

| Huruf | `ch - 'A'` | `+ 10` |
|---|---|---|
| A | 0 | 10 |
| B | 1 | 11 |
| F | 5 | 15 |

## Tebak ulang tahun
5 kartu, masing-masing mewakili angka **1, 2, 4, 8, 16** (bit). User bilang tanggalnya ada di kartu mana aja, terus program **jumlahin** angka kartunya.
```
tanggal 19 ada di kartu 16, 2, 1  →  16 + 2 + 1 = 19
```

## Lotre pakai String
```java
String lottery = "" + 73;         // ubah ke String
char d1 = lottery.charAt(0);      // '7'
char d2 = lottery.charAt(1);      // '3'
```
''',

"4.6 printf": r'''
`printf` = print dengan **format**. Tiap `%...` di dalam teks **diganti** sama item berikutnya, urut.
```java
System.out.printf("Total: %d, avg: %.2f%n", 7, 2.3456);   // Total: 7, avg: 2.35
```

## Kode format
| Kode | Buat |
|---|---|
| `%d` | int |
| `%f` | double |
| `%e` | notasi ilmiah |
| `%c` | char |
| `%b` | boolean |
| `%s` | String (atau apa aja) |
| `%n` | baris baru |

## Lebar dan desimal
| Format | Artinya | `42` / `3.14159` jadi |
|---|---|---|
| `%5d` | lebar min 5, rata **kanan** | `   42` |
| `%-5d` | lebar min 5, rata **kiri** | `42   ` |
| `%05d` | diisi **nol** | `00042` |
| `%.2f` | 2 desimal (dibulatin) | `3.14` |
| `%8.3f` | lebar 8, 3 desimal | `   3.142` |

Cara ngitung spasinya: **lebar - panjang angkanya** = jumlah spasi di depan.

> ⚠️ Lebar itu cuma **minimum**. Kalau angkanya lebih panjang, ditulis utuh: `%3.1f` buat `1234.56` → `1234.6`.

> ⚠️ Tipenya harus cocok. `%d` dikasih double → bisa di-compile, tapi crash pas jalan (IllegalFormatConversionException). `%8.2d` gak valid sama sekali.
''',
}
