r"""Chapter 10 lessons, written the way the "Learn Java fundamentals" tutor chat taught them (keys = English slide titles).
Markdown subset: ## heading, **bold**, `code`, ```code blocks```, - / 1. lists, > note, | tables (\| = a | in a cell) |, ---."""

ID = {
"10.1 Class abstraction and encapsulation": r'''
**Gambaran besarnya:** class itu kayak **HP**. Lu tau tombolnya buat apa, tapi gak perlu ngerti chip di dalemnya.

| | Siapa yang liat | Contoh di `Loan` |
|---|---|---|
| **Abstraksi** (apa yang bisa dipake) | yang **make** class | `getMonthlyPayment()`, `getTotalPayment()` |
| **Enkapsulasi** (yang disembunyiin) | cuma yang **bikin** class | field `private`, rumus di dalem method |

```java
class Loan {
    private double annualInterestRate;   // disembunyiin
    private int numberOfYears;           // disembunyiin
    private double loanAmount;           // disembunyiin
    public Loan(double rate, int years, double amount) { … }
    public double getMonthlyPayment() { … }   // yang lu pake
}

Loan loan = new Loan(2.5, 5, 1000);
System.out.println(loan.getMonthlyPayment());   // caranya? bukan urusan lu
```

**Untungnya:** si pembuat bisa ganti rumusnya, dan semua program yang manggil `getMonthlyPayment()` **tetep jalan tanpa diubah**.

> ⚠️ Soal yang bilang "user gak tergantung sama implementasinya" atau "nyembunyiin detail" → jawabannya **abstraksi / enkapsulasi**.
''',

"10.2 Procedural vs object-oriented": r'''
**Gambaran besarnya:** bedanya ada di **siapa yang bawa datanya**.

| | Prosedural | Berorientasi object (OOP) |
|---|---|---|
| Data | kepisah dari method | **tinggal bareng** method-nya di object |
| Cara manggil | data dioper lewat argumen | object-nya udah bawa data sendiri |
| Contoh | `getBMI(weight, height)` | `bmi1.getBMI()` |

```java
// prosedural: datanya jalan-jalan masuk ke method
double bmi = getBMI(weight, height);

// OOP: object-nya bawa datanya sendiri
BMI bmi1 = new BMI("Kim Yang", 18, 145, 70);
System.out.println(bmi1.getName() + " " + bmi1.getBMI() + " " + bmi1.getStatus());
```

Kayak **dompet**: daripada uang sama KTP-nya lu pegang terpisah dan dioper-oper, semuanya dimasukin ke satu dompet. Ke mana pun dompetnya pergi, isinya ikut.

**Untungnya:** class `BMI` bisa dipake ulang di program mana pun, gak perlu copas rumusnya.
''',

"10.3 Class relationships": r'''
**Gambaran besarnya:** ada 4 cara class nyambung. Tanya dulu: "**ngapain**", "**punya**", atau "**adalah**"?

| Hubungan | Kalimatnya | Contoh | Di kode |
|---|---|---|---|
| **association** | A **ngapain** B | mahasiswa **ngambil** matkul | method / field |
| **aggregation** | A **punya** B, B bisa hidup sendiri | mahasiswa **punya** alamat | field |
| **composition** | A **punya** B, B **mati** tanpa A | rumah **punya** kamar | field |
| **inheritance** | A **adalah** B | mahasiswa **adalah** orang | `extends` → Bab 11 |

```java
class Student {
    private Name name;            // has-a (aggregation)
    private Address address;      // has-a (aggregation)
}

class Person {
    private Person supervisor;    // field dengan tipe class-nya SENDIRI, boleh
    private Person[] team;        // lebih dari satu? pake array atau list
}
```

## Cara bedain aggregation vs composition
Tanya: "Kalau induknya dihapus, bagiannya masih masuk akal gak?"
- Alamat tanpa mahasiswa → masih alamat → **aggregation**
- Kamar tanpa rumah → gak ada → **composition**

> ⚠️ **has-a → field**, **is-a → `extends`**. Banyak buku nyebut aggregation sama composition dua-duanya "composition" aja.
''',

"10.4 Designing a stack: StackOfIntegers": r'''
**Gambaran besarnya:** stack itu **tumpukan piring**. Yang terakhir ditaruh, itu yang pertama diambil: **LIFO** (last in, first out).

| Method | Ngapain |
|---|---|
| `push(v)` | taruh di **atas** |
| `pop()` | **ambil** yang paling atas, balikin nilainya |
| `peek()` | **liat** yang paling atas, gak diambil |
| `empty()`, `getSize()` | kosong? isinya berapa? |

```java
class StackOfIntegers {
    private int[] elements = new int[16];
    private int size = 0;                       // = jumlah isi = index slot kosong berikutnya
    public boolean empty() { return size == 0; }
    public int peek() { return elements[size - 1]; }
    public void push(int value) {
        if (size >= elements.length) {          // penuh: gedein array-nya 2×
            int[] temp = new int[elements.length * 2];
            System.arraycopy(elements, 0, temp, 0, elements.length);
            elements = temp;
        }
        elements[size++] = value;   // taruh dulu, BARU size naik
    }
    public int pop() { return elements[--size]; }   // size turun dulu, BARU diambil
    public int getSize() { return size; }
}
```

## Trace: push 1, 2, 3 → pop → push 4
| Langkah | Tumpukan (bawah → atas) | size |
|---|---|---|
| push 1, 2, 3 | `[1, 2, 3]` | 3 |
| `pop()` → 3 | `[1, 2]` | 2 |
| `push(4)` | `[1, 2, 4]` | 3 |
| `pop()` → 4 | `[1, 2]` | 2 |

> ⚠️ `size++` vs `--size`: push **taruh dulu baru naik**, pop **turun dulu baru ambil**. Inget Bab 2: posisi `++` nentuin kapan nilainya berubah.

Array-nya `private`, jadi nanti bisa diganti list tanpa ngerusak program yang make. Itu abstraksi dari 10.1.
''',

"10.5 Wrapper classes": r'''
**Gambaran besarnya:** `int`, `double`, `char` itu **bukan object**. Wrapper itu **"kotak object"** buat bungkus nilai primitif.

| Primitif | Wrapper |
|---|---|
| `byte`, `short`, `long`, `float`, `double`, `boolean` | huruf depan gede: `Byte`, `Short`, `Long`, … |
| `int` | **`Integer`** ⚠️ |
| `char` | **`Character`** ⚠️ |

## Ubah-ubahan
| Dari → ke | Pake | Contoh |
|---|---|---|
| String → primitif | `parseXxx` | `Integer.parseInt("123")` → `123` |
| String / int → wrapper | `valueOf` | `Integer.valueOf("12")` |
| wrapper → primitif | `xxxValue()` | `d.intValue()` |

```java
Double d = 5.9;
System.out.println(d.intValue());       // 5   (dipotong, BUKAN dibulatin)
Integer a = Integer.valueOf("12");
System.out.println(a.compareTo(7));     // 1   (12 lebih gede)
Integer.parseInt("12a");                // 💥 NumberFormatException
```

## Jebakan MIN_VALUE
| | Artinya |
|---|---|
| `Integer.MIN_VALUE` | int paling **negatif** (-2147483648) |
| `Double.MIN_VALUE` | angka **positif** paling kecil (4.9E-324) ⚠️ |

## Jebakan `+` sama String
```java
String s = "12";
System.out.println(s + 3);                    // 123 (nyambung teks)
System.out.println(Integer.parseInt(s) + 3);  // 15  (ngitung)
```

> ⚠️ Wrapper itu **immutable** dan gak punya constructor no-arg. `new Integer(5)` udah jadul (deprecated), pake `Integer.valueOf(5)`.
''',

"10.6 Autoboxing and unboxing": r'''
**Gambaran besarnya:** Java **ngebungkus** dan **ngebuka bungkus** sendiri, otomatis.

| | Arah | Contoh |
|---|---|---|
| **boxing** | primitif → wrapper | `Integer x = 5;` |
| **unboxing** | wrapper → primitif | `int y = x;` |

```java
Integer[] intArray = {1, 2, 3};          // boxing ×3
System.out.println(intArray[0] + intArray[1] + intArray[2]);   // 6 (unboxing pas ngitung)
```

## Boxing cuma ke wrapper yang COCOK
```java
Double d1 = 5.0;     // ✅ double → Double
Double d2 = 5;       // ❌ compile error: int gak bisa jadi Double
```
`int` cuma bisa dibungkus jadi `Integer`. Gak ada "naik tipe dulu baru dibungkus".

## Jebakan null
```java
Integer i = null;
int j = i;           // 💥 NullPointerException
```
Unboxing diem-diem manggil `i.intValue()`. Kalau `i` itu `null`, manggil method di null → **NullPointerException**.

> ⚠️ Kotak kosong (`null`) gak bisa dibuka jadi angka.
''',

"10.6 == on wrappers": r'''
**Gambaran besarnya:** wrapper itu **object**. `==` di object nanya "**ini object yang sama?**", bukan "angkanya sama?". Sama kayak String.

## Cache -128 sampe 127
Java udah nyiapin object `Integer` buat angka **-128…127**. Angka kecil jadi **kebetulan** object-nya sama.

```java
Integer a = 127, b = 127;
System.out.println(a == b);           // true  (dari cache, object sama)
Integer c = 1000, d = 1000;
System.out.println(c == d);           // false (dua object beda)
System.out.println(c.equals(d));      // true  (nilainya sama)
```

| Angka | `a == b` | `a.equals(b)` |
|---|---|---|
| 127 | true (cache) | true |
| **128** | **false** ⚠️ | true |
| 1000 | false | true |

## `equals` beda tipe
```java
Integer.valueOf(1).equals(Long.valueOf(1))   // false: Integer ≠ Long
```

> ⚠️ Aturan aman: **bandingin nilai wrapper pake `equals`**, jangan `==`.
''',

"10.7 BigInteger": r'''
**Gambaran besarnya:** `long` itu **gelas**: ada batasnya. `BigInteger` itu **ember yang bisa gede terus**.

`long` mentok di 9223372036854775807. Lewat dari itu dia **overflow**: muter balik **tanpa error**.
```java
long big = Long.MAX_VALUE;
System.out.println(big * 2);              // -2 (overflow!)
```

## Cara make BigInteger
- Bikin dari **String**: `new BigInteger("9223372036854775807")`
- Ngitung pake **method**, bukan `+ - * /`:

| Operator biasa | BigInteger |
|---|---|
| `a + b` | `a.add(b)` |
| `a - b` | `a.subtract(b)` |
| `a * b` | `a.multiply(b)` |
| `a / b`, `a % b` | `a.divide(b)`, `a.mod(b)` |
| `a < b` | `a.compareTo(b) < 0` |

Konstanta siap pake: `BigInteger.ZERO`, `ONE`, `TEN`.

## ⚠️ Jebakan immutable
```java
BigInteger a = new BigInteger("5");
a.add(BigInteger.ONE);       // bikin 6 baru... terus kebuang
System.out.println(a);       // 5
a = a.add(BigInteger.ONE);   // ✅ disimpen, sekarang 6
```
Sama persis kayak String: method-nya ngasih object **BARU**. Gak disimpen = gak ada yang berubah.
''',

"10.7 BigDecimal: exact decimals": r'''
**Gambaran besarnya:** `double` nyimpen angka dalam **biner**, dan 0.1 gak bisa ditulis pas di biner (kayak 1/3 gak bisa ditulis pas di desimal).

```java
System.out.println(0.1 + 0.2);                 // 0.30000000000000004
BigDecimal p = new BigDecimal("0.1"), q = new BigDecimal("0.2");
System.out.println(p.add(q));                   // 0.3 ✅
```

## Bikin dari String, bukan double
| Kode | Hasil |
|---|---|
| `new BigDecimal("0.1")` | ✅ pas 0.1 |
| `new BigDecimal(0.1)` | ❌ 0.1000000000000000055511… (salahnya udah kebawa dari double) |

## ⚠️ Jebakan divide
1 ÷ 3 = 0.333… **gak ada abisnya**. BigDecimal mau **pas**, jadi dia nyerah:
```java
BigDecimal x = new BigDecimal("1"), y = new BigDecimal("3");
x.divide(y);                                          // 💥 ArithmeticException
System.out.println(x.divide(y, 20, RoundingMode.UP)); // 0.33333333333333333334
```
Kasih tau **berapa digit** (skala) dan **cara bulatinnya**: `divide(y, skala, RoundingMode)`.
''',

"10.8 Strings are immutable": r'''
**Gambaran besarnya:** String itu **tulisan di batu**. Gak bisa dihapus atau diubah. Mau teks lain? Bikin batu baru.

```java
String s = "Java";
s = "HTML";
```
```
sebelum:  s ──→ "Java"
sesudah:  s ──→ "HTML"      "Java" masih ada, cuma gak ditunjuk lagi
```
Yang berubah itu **panahnya** (variabel `s`), bukan object `"Java"`.

## Method yang "keliatannya ngubah"
`toUpperCase`, `replace`, `trim`, `concat`, … semuanya ngasih String **BARU**.

```java
String s = "Hi";
s.concat("!");              // "Hi!" dibikin... terus kebuang
System.out.println(s);      // Hi
s = s.concat("!");          // ✅ disimpen
System.out.println(s);      // Hi!
```

> ⚠️ Pola ujian: method String dipanggil **tanpa `s = ...`** → isinya **gak berubah**. Sama kayak `BigInteger.add`.
''',

"10.8 The string pool and ==": r'''
**Gambaran besarnya:** Java punya **"lemari bersama"** (string pool). Literal yang teksnya sama **pake satu object** di situ.

```java
String s1 = "Welcome to Java";
String s2 = new String("Welcome to Java");
String s3 = "Welcome to Java";
```
```
pool: [ "Welcome to Java" ] ←── s1, s3
heap: [ "Welcome to Java" ] ←── s2   (new = selalu object baru)
```

| Perbandingan | Hasil | Kenapa |
|---|---|---|
| `s1 == s3` | true | literal sama → object pool yang sama |
| `s1 == s2` | false | `new` → object baru |
| `s1.equals(s2)` | true | teksnya sama |

## Kapan dirakit compiler vs pas jalan
| Kode | `== "Java"`? | Kenapa |
|---|---|---|
| `"Ja" + "va"` | **true** | dua literal → disambung **compiler** → masuk pool |
| `b + "va"` (b = "Ja") | **false** | ada variabel → disambung **pas jalan** → object baru |

> ⚠️ `==` di String itu **untung-untungan**. Bandingin teks **selalu pake `equals`** (atau `equalsIgnoreCase`, `compareTo`).
''',

"10.8 + goes left to right": r'''
**Gambaran besarnya:** `+` jalan **dari kiri ke kanan**, satu-satu. Selama dua sisinya angka → **nambah**. Begitu ketemu **String pertama** → semua sisanya **nyambung teks**.

## Trace `1 + 2 + "3" + 4 + 5`
| Langkah | Hasil | Jenis |
|---|---|---|
| `1 + 2` | `3` | angka |
| `3 + "3"` | `"33"` | **teks mulai di sini** |
| `"33" + 4` | `"334"` | teks |
| `"334" + 5` | `"3345"` | teks |

## Contoh lain
```java
System.out.println("1" + 2 + 3);    // 123  ("1"+2 = "12", terus "12"+3)
System.out.println(1 + 2 + "3");    // 33   (1+2 = 3 dulu, baru 3+"3")
System.out.println("" + 'a' + 'b'); // ab
System.out.println('a' + 'b');      // 195  ⚠️ char + char = int!
String n = null;
System.out.println("x" + n);        // xnull
```

> ⚠️ `'a' + 'b'` gak ada String-nya, jadi dua char dijumlahin kodenya: 97 + 98 = **195**. Mau jadi teks? Taruh `""` di depan.
''',

"10.9 String methods": r'''
**Gambaran besarnya:** String itu **deretan kotak bernomor**, mulai dari 0. Sama kayak array.

```
        W  e  l  c  o  m  e
index:  0  1  2  3  4  5  6
```

| Method | Hasil | Catatan |
|---|---|---|
| `"Welcome".length()` | `7` | pake `()`, beda sama array `.length` ⚠️ |
| `charAt(1)` | `'e'` | di luar range → **StringIndexOutOfBoundsException** |
| `substring(3)` | `"come"` | dari 3 sampe akhir |
| `substring(3, 5)` | `"co"` | 3 dan 4, **5 gak ikut** ⚠️ |
| `indexOf('e')` | `1` | yang pertama |
| `indexOf("e", 2)` | `6` | mulai nyari dari index 2 |
| `lastIndexOf('e')` | `6` | yang terakhir |
| `indexOf("z")` | `-1` | gak ketemu |

Lainnya: `equals`, `equalsIgnoreCase`, `compareTo` (<0, 0, >0), `trim()`, `toUpperCase()`, `toLowerCase()`, `String.valueOf(…)`.

## Trik substring
`substring(b, e)` → panjang hasilnya **`e - b`**. `substring(3, 5)` → 2 huruf.

> ⚠️ `"Java".charAt(1) + "Java".charAt(2)` = `'a' + 'v'` = **215**, bukan `"av"`. char + char = int (lihat 10.8).
''',

"10.9 replace and split": r'''
## replace
| Method | Ganti apa | `"Welcome"` jadi |
|---|---|---|
| `replace('e', 'A')` | **semua** yang cocok | `WAlcomA` |
| `replaceFirst("e", "AB")` | cuma yang **pertama** | `WABlcome` |
| `replace("el", "AB")` | semua (bisa String juga) | `WABcome` |

Inget 10.8: hasilnya String **baru**. `s.replace(...)` tanpa `s =` gak ngubah apa-apa.

## split
**Gambaran besarnya:** `split` itu **gunting**. Tiap ketemu pemisah, dipotong.
```java
String[] t = "Java#HTML#Perl".split("#");   // {"Java", "HTML", "Perl"}
```

## ⚠️ Potongan kosong
| Kode | Potongan | `.length` |
|---|---|---|
| `"a,b,,c".split(",")` | `"a"`, `"b"`, **`""`**, `"c"` | **4** |
| `"a,b,,".split(",")` | `"a"`, `"b"` | **2** |

Kosong **di tengah** → tetep ada sebagai `""`. Kosong **di akhir** → dibuang.

```java
String[] t = "a,b,,c".split(",");
System.out.println(t.length + " " + t[2].length());   // 4 0
```
''',

"10.9 Regular expressions": r'''
**Gambaran besarnya:** regex itu **pola pencarian**. Bukan "cari teks ini persis", tapi "cari yang **bentuknya** kayak gini".

Dipake sama: `matches`, `replaceAll`, `replaceFirst`, `split`.

| Pola | Artinya |
|---|---|
| `.` | karakter apa aja (satu) |
| `*` | nol atau lebih dari yang sebelumnya |
| `+` | satu atau lebih |
| `[abc]` | salah satu dari a, b, c |
| `[^abc]` | **selain** a, b, c |
| `\d` | angka 0–9 |
| `\s` | spasi / whitespace |
| `{3}` | persis 3 kali |

## ⚠️ Backslash dobel
Di kode Java, `\` harus ditulis **dua kali**: `"\\d"`, `"\\s+"`.

## matches = cocok SATU String UTUH
```java
"Java is fun".matches("Java.*")   // true  (Java + apa aja sisanya)
"Java is fun".matches("Java")     // false (cuma awalnya yang cocok)
"440-02-4534".matches("\\d{3}-\\d{2}-\\d{4}")   // true
```

## Contoh lain
```java
"a+b$#c".replaceAll("[$+#]", "NNN")      // aNNNbNNNNNNc
"a  b   c".split("\\s+").length          // 3
"a1b22c".replaceAll("\\d+", "#")         // a#b#c
```
`\d+` ngambil angka **sebanyak mungkin** sekaligus, jadi `"22"` jadi **satu** `#`.
''',

"10.10 StringBuilder": r'''
**Gambaran besarnya:** String itu **batu** (gak bisa diubah). StringBuilder itu **papan tulis**: ditulis, dihapus, dibalik, di papan yang **sama**.

| | String | StringBuilder |
|---|---|---|
| Bisa diubah? | ❌ immutable | ✅ mutable |
| Method-nya | bikin object **baru** | ngubah object **yang sama** |
| Di loop | lambat (bikin object terus) | cepet |

## Method
`append`, `insert(i, x)`, `delete(b, e)` (**e gak ikut**), `deleteCharAt`, `replace(b, e, s)`, `reverse`, `setCharAt`, `length`, `charAt`, `toString`.

```java
StringBuilder sb = new StringBuilder("abc");
sb.append("d").reverse();       // rantai: "abcd" → "dcba"
System.out.println(sb);         // dcba
```
Beda sama String: **gak perlu `sb = ...`**, object-nya langsung berubah. Method-nya ngebalikin object yang sama, jadi bisa **dirangkai**.

## Cek palindrom
```java
new StringBuilder(s).reverse().toString().equals(s)
```

> `StringBuffer` = sama aja, tapi method-nya **synchronized** (aman buat thread, sedikit lebih lambat).
''',

"10.10 StringBuilder traps": r'''
## Jebakan 1: equals
StringBuilder **gak nge-override `equals`**, jadi `equals`-nya sama aja kayak `==`: nanya alamat.
```java
StringBuilder a = new StringBuilder("x");
StringBuilder b = new StringBuilder("x");
System.out.println(a.equals(b));                         // false ⚠️
System.out.println(a.toString().equals(b.toString()));   // true
```
Ubah ke String dulu, baru bandingin.

## Jebakan 2: dioper ke method
Inget Bab 6: Java selalu oper **copy**. Buat object, yang dicopy **alamatnya**.

```java
static void f(String s, StringBuilder b) {
    s += "!";          // s lokal nunjuk ke String BARU, punya main gak kena
    b.append("!");     // b nunjuk ke object yang SAMA, punya main ikut berubah
}

String s = "hi";
StringBuilder b = new StringBuilder("hi");
f(s, b);
System.out.println(s + " " + b);   // hi hi!
```

| Parameter | Di dalem method | Punya pemanggil |
|---|---|---|
| `String s` | `s += "!"` → panah lokal pindah | tetep `"hi"` |
| `StringBuilder b` | `append` → object-nya diubah | jadi `"hi!"` |

> ⚠️ Bedanya bukan "String itu primitif" (bukan!). Bedanya: String **gak bisa diubah**, jadi `+=` terpaksa bikin object baru.
''',
}
