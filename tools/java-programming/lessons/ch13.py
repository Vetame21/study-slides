r"""Chapter 13 lessons, written the way the "Learn Java fundamentals" tutor chat taught them (keys = English slide titles).
Markdown subset: ## heading, **bold**, `code`, ```code blocks```, - / 1. lists, > note, | tables (\| = a | in a cell) |, ---."""

ID = {
"13.2 Abstract classes": r'''
**Gambaran besarnya:** abstract class itu **cetak biru yang belum jadi**. Lingkaran ada, persegi ada, tapi "**objek geometri**" doang? Gak ada wujudnya.

Dia bilang **APA** yang wajib dipunya tiap anak (`getArea()`), tapi **gak** bilang **GIMANA**-nya.

```java
abstract class GeometricObject {
    private String color;
    protected GeometricObject(String color) { this.color = color; }   // boleh punya constructor
    public String getColor() { return color; }                         // method biasa
    public abstract double getArea();                                  // gak ada badan, cuma ;
}

class Circle extends GeometricObject {
    private double radius;
    public Circle(double radius) { super("red"); this.radius = radius; }
    @Override public double getArea() { return Math.PI * radius * radius; }   // ini "gimana"-nya
}
```

## Bisa di-`new`? Bisa jadi tipe?
| Kode | |
|---|---|
| `new GeometricObject("x")` | ❌ abstract gak bisa dibikin |
| `GeometricObject g = new Circle(2);` | ✅ dipake sebagai **TIPE** |

Kayak formulir **"Kendaraan"**: lu gak bisa beli "kendaraan" doang, harus mobil atau motor. Tapi garasi bisa ditulisin "buat kendaraan".

> ⚠️ Abstract method: **gak ada `{ }`**, langsung `;`. Kalau ada `{ }`, itu bukan abstract.
''',

"13.2 The abstract rules": r'''
| Aturan | Contoh |
|---|---|
| punya abstract method → class **WAJIB** abstract | `class A { abstract void f(); }` ❌ |
| abstract class **gak wajib** punya abstract method | `abstract class B { void g() { } }` ✅ |
| anak biasa **wajib** isi **SEMUA** abstract method, atau ikut abstract | `class D extends C { }` ❌ kalau `f()` belum diisi |
| abstract method **gak boleh** `private`, `final`, `static` | `private abstract void f();` ❌ |
| abstract class **boleh** punya constructor, field, method biasa, static | ✅ |

## Kenapa gak boleh private/final/static?
Abstract method **harus di-override** anak. Tapi:
- `private` → anak gak bisa liat
- `final` → gak boleh di-override
- `static` → gak ikut override (11.4)

Semuanya **kontradiksi**.

## ⚠️ Jebakan array
```java
GeometricObject[] geo = new GeometricObject[10];   // ✅ LEGAL
```
Yang dibikin itu **10 slot kosong (`null`)**, bukan 10 object. Inget Bab 9: array of object = array of **alamat**.
''',

"13.2 Why an abstract class has a constructor": r'''
**Gambaran besarnya:** lu gak bisa `new` abstract class, tapi **anaknya** manggil constructor-nya lewat `super(…)`. Inget constructor chaining (11.3): induk **selalu** jalan duluan.

`new Square(3)` → `Shape()` jalan dulu → baru `Square()`.

## ⚠️ Jebakan: constructor induk manggil method yang di-override
```java
abstract class Shape {
    Shape() { System.out.println(area()); }
    abstract double area();
}
class Square extends Shape {
    double side = 3;
    double area() { return side * side; }
}

new Square();   // 0.0 ⚠️
```

## Trace
| Langkah | `side` | |
|---|---|---|
| object dibikin | 0.0 | semua field nilai default dulu |
| `Square()` → `super()` → `Shape()` | 0.0 | |
| `Shape()` manggil `area()` | 0.0 | dynamic binding → versi **Square** |
| `area()` = 0.0 × 0.0 | 0.0 | **print 0.0** |
| balik ke `Square()`: `side = 3` | 3.0 | telat |

> Field anak baru diisi **setelah** constructor induk selesai. Dynamic binding (11.8) tetep milih versi anak, tapi datanya belum siap.
''',

"13.3 The abstract Number class": r'''
**Gambaran besarnya:** `Number` itu **induk abstract** semua angka. Satu variabel `Number` bisa nampung angka jenis apa aja.

```
Number (abstract)
 ├── Byte, Short, Integer, Long
 ├── Float, Double
 └── BigInteger, BigDecimal
```
> ⚠️ `Character` sama `Boolean` **bukan** anak `Number`.

## Abstract method-nya
`intValue()`, `longValue()`, `floatValue()`, `doubleValue()`: **semua** anak wajib ngisi.

```java
Number[] arr = {1, 2.5, 3L};          // Integer, Double, Long (autoboxing)
double sum = 0;
for (Number x : arr) sum += x.doubleValue();
System.out.println(sum);              // 6.5

Number n = 7;
System.out.println(n.doubleValue());  // 7.0
Number m = new Number();              // ❌ Number itu abstract
```

Satu loop, tiga tipe beda. Ini **polymorphism** (11.7) + **abstract class** kerja bareng.
''',

"13.4 Calendar and GregorianCalendar": r'''
**Gambaran besarnya:** `Calendar` itu **abstract**, jadi pake anaknya yang konkret: **`GregorianCalendar`**.

```java
Calendar c = new GregorianCalendar(2020, 0, 15);   // 0 = JANUARI!
System.out.println(c.get(Calendar.YEAR));            // 2020
System.out.println(c.get(Calendar.MONTH));           // 0
System.out.println(c.get(Calendar.DAY_OF_WEEK));     // 4 (Rabu)
System.out.println(c.getActualMaximum(Calendar.DAY_OF_MONTH));   // 31
c.add(Calendar.DAY_OF_MONTH, 20);                    // 4 Feb
System.out.println(c.get(Calendar.MONTH));           // 1
```

## ⚠️ Angka-angka aneh
| Field | Mulai dari | Contoh |
|---|---|---|
| `MONTH` | **0** | 0 = Januari, 11 = Desember |
| `DAY_OF_WEEK` | **1** | Minggu = 1 … Sabtu = 7 |
| `DAY_OF_MONTH` | 1 | normal |

`new GregorianCalendar(2020, 1, 1)` itu **1 FEBRUARI**. Tulis `Calendar.JANUARY` biar gak salah.

## `add` nyebrang otomatis
```java
Calendar c = new GregorianCalendar(2024, 11, 31);   // 31 Des 2024
c.add(Calendar.DAY_OF_MONTH, 1);                    // 1 Jan 2025
System.out.println(c.get(Calendar.YEAR) + " " + c.get(Calendar.MONTH));   // 2025 0
```
''',

"13.5 Interfaces": r'''
**Gambaran besarnya:** interface itu **"kemampuan"** atau **sertifikat**. Class yang **gak nyambung sama sekali** bisa punya kemampuan yang sama.

Ayam sama apel gak satu keluarga, tapi dua-duanya **"bisa dimakan"**.

| Interface | Artinya |
|---|---|
| `Edible` | bisa dimakan |
| `Comparable` | bisa dibandingin |
| `Cloneable` | bisa dikloning |

```java
interface Edible {
    String howToEat();              // = public abstract String howToEat();
}
class Chicken implements Edible {
    @Override public String howToEat() { return "Fry it"; }   // WAJIB public
}
class Apple implements Edible {
    @Override public String howToEat() { return "Bake it"; }
}

Edible[] food = {new Chicken(), new Apple()};
for (Edible e : food) System.out.println(e.howToEat());   // Fry it / Bake it
```

## Mirip abstract class
- Gak bisa di-`new`
- Bisa jadi **tipe** variabel / array
- Class yang `implements` wajib ngisi **semua** method-nya

Tiap object jalanin versi **dia sendiri**: dynamic binding lagi (11.8).
''',

"13.5 Interface rules": r'''
## Yang otomatis ditambahin Java
| Kamu tulis | Java bacanya |
|---|---|
| `int K = 1;` | `public static final int K = 1;` → **konstanta** |
| `void p();` | `public abstract void p();` |

```java
interface T1 {
    int K = 1;
    void p();
}
T1.K = 5;                     // ❌ K itu final
```

## ⚠️ Jebakan: lupa `public` pas implement
```java
class Apple implements Edible {
    String howToEat() { return "Bake it"; }          // ❌ default < public
}
class Apple implements Edible {
    public String howToEat() { return "Bake it"; }   // ✅
}
```
Di interface method-nya **public** (otomatis). Di class, gak nulis apa-apa = **default** → lebih sempit → compile error (aturan override 11.4).

## Berapa induk?
| | `extends` | `implements` |
|---|---|---|
| **class** | maks **SATU** class | **BANYAK** interface |
| **interface** | **BANYAK** interface | — |

```java
interface A { void a(); }
interface B { void b(); }
interface C extends A, B { }               // ✅ interface boleh banyak induk
class Impl extends Object implements C {   // satu class + interface
    public void a() { }
    public void b() { }
}
```

> Tiap interface dikompilasi jadi file **`.class`** sendiri.
''',

"13.6 The Comparable interface": r'''
**Gambaran besarnya:** `Comparable` = "**object gw bisa diurutin**". Isinya satu method:
```java
public interface Comparable<E> { public int compareTo(E o); }
```

## Arti hasil `a.compareTo(b)`
| Hasil | Artinya |
|---|---|
| **negatif** | `a` duluan (a < b) |
| **0** | sama |
| **positif** | `a` belakangan (a > b) |

> ⚠️ Jangan ngarep persis **-1 / 1**. Buat String hasilnya **selisih**.

## Cara String ngitung
1. Cari huruf **pertama yang beda** → hasil = kode huruf kiri − kode huruf kanan
2. Gak ada yang beda (satu awalan yang lain) → hasil = **selisih panjang**

| Kode | Beda di | Hasil |
|---|---|---|
| `"ABC".compareTo("ABE")` | `'C' - 'E'` | **-2** |
| `"banana".compareTo("apple")` | `'b' - 'a'` | **1** |
| `"apple".compareTo("apricot")` | index 2: `'p' - 'r'` = 112 − 114 | **-2** |
| `"ab".compareTo("abcd")` | panjang 2 − 4 | **-2** |
| `Integer.valueOf(3).compareTo(5)` | | -1 |

Yang udah `implements Comparable`: `Integer`, `Double`, …, `Character`, `String`, `Date`, `BigInteger`, `BigDecimal`.
''',

"13.6 Your own Comparable and sorting": r'''
**Gambaran besarnya:** `Arrays.sort` itu **wasit**. Dia gak tau cara bandingin object lu, jadi dia nanya ke **`compareTo`** punya lu.

```java
class Student implements Comparable<Student> {
    private String name;
    private int score;
    Student(String name, int score) { this.name = name; this.score = score; }
    @Override
    public int compareTo(Student o) {
        if (score > o.score) return 1;          // gw "lebih gede" → belakangan
        else if (score < o.score) return -1;    // gw "lebih kecil" → duluan
        else return 0;
    }
    @Override public String toString() { return name; }
}

Student[] st = { new Student("Ann", 90), new Student("Bob", 70), new Student("Cy", 80) };
Arrays.sort(st);                              // pake compareTo
System.out.println(Arrays.toString(st));      // [Bob, Cy, Ann]
```

## Hati-hati
- Class **gak** `implements Comparable` → `Arrays.sort` **crash**: **ClassCastException**
- String diurutin pake **Unicode**: **semua huruf besar** sebelum **semua huruf kecil**

```java
String[] a = {"pear", "Apple", "banana"};
Arrays.sort(a);
System.out.println(Arrays.toString(a));   // [Apple, banana, pear]
```
| Huruf | Kode |
|---|---|
| `'A'` | 65 |
| `'b'` | 98 |
| `'p'` | 112 |
''',

"13.7 The Cloneable interface": r'''
**Gambaran besarnya:** `Cloneable` itu **stempel izin**. **Kosong melompong**, 0 method. Dia cuma bilang "object class ini **boleh** dikloning".

```java
package java.lang;
public interface Cloneable { }        // udah, itu doang
```
Interface kosong kayak gini disebut **marker interface**.

## Cara kerjanya
| Langkah | |
|---|---|
| `clone()` ada di **`Object`** | sifatnya **`protected`** |
| override jadi **`public`** | biasanya `return super.clone();` |
| gak `implements Cloneable` | `super.clone()` → **CloneNotSupportedException** (checked) |
| hasil `clone()` itu `Object` | harus **di-cast**: `(House) h.clone()` |

```java
Calendar calendar = new GregorianCalendar(2003, 2, 1);
Calendar copy = (Calendar) calendar.clone();
System.out.println(calendar == copy);        // false (object baru)
System.out.println(calendar.equals(copy));   // true  (isinya sama)
```

> ⚠️ `clone()`-nya **bukan** di `Cloneable`. Interface-nya cuma izin, method-nya punya `Object`.
''',

"13.7 Shallow vs deep copy": r'''
**Gambaran besarnya:** sama kayak `clone()` di array 2D (Bab 8). `super.clone()` itu **dangkal** (shallow).

| Jenis field | Yang dicopy |
|---|---|
| primitif (`int`, `double`) | **nilainya** → pisah |
| reference (array, `Date`, …) | cuma **ALAMAT**-nya → **dipake bareng** ⚠️ |

## Shallow
```
h1 ──► [ a: • ]          h2 ──► [ a: • ]
             └──────┬──────────────┘
                    ▼
                 {1, 2}    ← array yang SAMA
```
`h2.a[0] = 9` → `h1.a[0]` **ikut** jadi 9.

## Deep: kloning juga yang ditunjuk
```java
class H implements Cloneable {
    int[] a = {1, 2};
    public Object clone() throws CloneNotSupportedException {
        H copy = (H) super.clone();
        copy.a = a.clone();       // deep: array sendiri
        return copy;
    }
}

H h1 = new H();
H h2 = (H) h1.clone();
h2.a[0] = 9;
System.out.println(h1.a[0]);      // 1 ✅ gak ikut berubah
```
```
h1 ──► [ a: • ] ──► {1, 2}
h2 ──► [ a: • ] ──► {9, 2}     ← masing-masing punya sendiri
```
''',

"13.8 Interface vs abstract class": r'''
**Gambaran besarnya:** abstract class = **ortu yang belum lengkap**. Interface = **sertifikat kemampuan**.

| | Abstract class | Interface |
|---|---|---|
| Variabel | jenis apa aja | cuma **konstanta** (`public static final`) |
| Constructor | ✅ ada (dipanggil anak lewat `super`) | ❌ **gak ada** |
| Method | biasa + abstract | abstract (cuma signature) |
| Berapa | class `extends` **SATU** | class `implements` **BANYAK** |
| Akar | semua di bawah `Object` | gak ada akar tunggal |

## Tes cepat ujian
| Pertanyaan | Jawaban |
|---|---|
| bisa punya **constructor / variabel instance**? | abstract class |
| class mau **dua induk**? | cuma bisa kalau yang tambahan itu **interface** |
''',

"13.8 Class or interface?": r'''
**Gambaran besarnya:** tanya seberapa **kuat** hubungan is-a-nya.

| Hubungan | Pake | Contoh |
|---|---|---|
| is-a **kuat** (induknya jelas) | **class** (`extends`) | staf **adalah** orang |
| is-a **lemah** ("semacam", sifat) | **interface** (`implements`) | String **bisa dibandingin** → `Comparable` |
| mau beberapa induk | **satu** superclass + sisanya interface | |

## instanceof ngecek semua "warisan"
Object itu instance dari: class-nya, **semua** superclass-nya, **dan semua interface** yang mereka implements.

```java
interface Interface1 { }
class Class1 implements Interface1 { }
class Class2 extends Class1 { }

Class2 c = new Class2();
c instanceof Class2       // true
c instanceof Class1       // true  (superclass)
c instanceof Interface1   // true  (diwarisin dari Class1)
c instanceof Object       // true
```

```
Object
  └── Class1  ── implements ──  Interface1
        └── Class2              ← dapet semuanya
```

> ⚠️ Interface **ikut diwarisin**. `B extends A` dan `A implements I` → `B` juga `I`.
''',

"13.9 Case study: Rational": r'''
**Gambaran besarnya:** pecahan `a/b` yang **ngegabungin semua materi** Bab 9–13.

| Materi | Di Rational |
|---|---|
| abstract class (13.3) | `extends Number` → wajib isi `intValue`, `longValue`, `floatValue`, `doubleValue` |
| interface (13.6) | `implements Comparable<Rational>` |
| immutable (Bab 10) | field `private`, **gak ada setter**, `add()` ngasih Rational **BARU** |
| `private static` helper | `gcd()`: user gak perlu liat |
| override (Bab 11) | `equals`, `toString` |

## Constructor: sederhanain + benerin tanda
```java
public Rational(long numerator, long denominator) {
    long gcd = gcd(numerator, denominator);
    this.numerator = (denominator > 0 ? 1 : -1) * numerator / gcd;   // tanda minus pindah ke atas
    this.denominator = Math.abs(denominator) / gcd;                  // bawah selalu positif
}
```

## Trace `new Rational(6, -8)`
| Langkah | |
|---|---|
| `gcd(6, -8)` | 2 |
| pembilang | `-1 × 6 / 2` = **-3** (penyebut negatif → kali -1) |
| penyebut | `abs(-8) / 2` = **4** |
| `toString()` | **-3/4** |

## Rumus tambah
`a/b + c/d = (a·d + b·c) / (b·d)`
```java
public Rational add(Rational r) {                     // object BARU
    return new Rational(numerator * r.denominator + denominator * r.numerator,
                        denominator * r.denominator);
}
```
Hasilnya otomatis disederhanain karena lewat constructor.
''',

"13.10 Class design guidelines": r'''
**Gambaran besarnya:** class yang bagus itu kayak **alat yang jelas fungsinya**: satu tugas, gampang dipake, isinya ketutup rapi.

| Prinsip | Artinya | Contoh |
|---|---|---|
| **kohesi** | satu class = **satu hal** | mahasiswa sama staf **gak** satu class |
| **pisahin tanggung jawab** | kebanyakan tugas → pecah | `String`, `StringBuilder`, `StringBuffer` |
| **bisa dipake ulang** | properti bisa diisi urutan apa aja | method gak tergantung urutan manggil |
| **standar** | constructor no-arg `public`, override `equals` + `toString` | (inget jebakan `super()` di 11.3) |
| **urutan kode** | field → constructor → method | |

## Siapa dapet akses apa
| Buat siapa | Modifier |
|---|---|
| **user** class | field `private` + get/set `public` |
| **anak** (subclass) | `protected` |
| **helper internal** | `private` (kayak `gcd` di Rational) |
| dipake bareng **semua object** | `static` |

> Aturan emasnya: **sembunyiin apa pun yang bukan bagian dari "kontrak" sama user**. Itu enkapsulasi dari 10.1.
''',
}
