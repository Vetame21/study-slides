r"""Chapter 9 lessons, written the way the "Learn Java fundamentals" tutor chat taught them (keys = English slide titles).
Markdown subset: ## heading, **bold**, `code`, ```code blocks```, - / 1. lists, > note, | tables |, ---."""

ID = {
"9.1 Class vs object": r'''
**Class = cetakan kue. Object = kuenya.**
Satu cetakan bisa bikin banyak kue. Bentuknya sama, tapi isinya (rasa, topping) bisa beda-beda.

```java
class Phone {
    String brand;              // data (field)
    int battery = 100;

    void use() {               // perilaku (method)
        battery -= 10;
    }
}
```
```java
Phone a = new Phone();     // kue 1
Phone b = new Phone();     // kue 2
a.brand = "Xiaomi";
a.use();
a.use();                   // a.battery = 80, b.battery tetap 100
```

- **Field** = data yang dimiliki tiap object (`brand`, `battery`)
- **Method** = apa yang bisa dilakukan object (`use()`)
- **`new`** = bikin object baru dari cetakan
- **Titik (`.`)** = akses isi object: `a.brand`, `a.use()`

## 3 hal yang dimiliki tiap object
- **identity**: dia object sendiri, walaupun datanya sama persis dengan object lain
- **state**: nilai field-nya **sekarang**
- **behavior**: method-nya

> ⚠️ Soal favorit: "the state of an object" = **nilai field-nya sekarang**. Behavior = method-nya.

Contoh di buku pakai `Circle`:
```java
class Circle {
    double radius = 1;            // field = state
    Circle() { }                  // constructor tanpa parameter
    Circle(double newRadius) {    // constructor dengan parameter
        radius = newRadius;
    }
    double getArea() {            // method = behavior
        return radius * radius * Math.PI;
    }
}
```
''',

"9.1 Reading a UML class diagram": r'''
UML itu cara **gambar class** di kertas, tanpa nulis kodenya. Kotaknya selalu **3 bagian**:

```
┌────────────────────────────┐
│ Circle                     │  ← 1. nama class
├────────────────────────────┤
│ -radius: double            │  ← 2. field   (nama: tipe)
├────────────────────────────┤
│ +Circle()                  │  ← 3. constructor & method
│ +Circle(newRadius: double) │
│ +getArea(): double         │     (parameter): tipe return
└────────────────────────────┘
```

| Tanda | Artinya |
|---|---|
| `+` | public |
| `-` | private |
| `#` | protected |
| digaris bawah | static |

Perhatiin urutannya **kebalik** dari Java: di UML ditulis `radius: double`, di Java ditulis `double radius`.

> ⚠️ Di ujian sering disuruh nerjemahin satu baris UML ke Java. `+getArea(): double` jadi `public double getArea()`.
''',

"9.2 Constructors": r'''
**Constructor** = method khusus yang jalan **sekali**, pas object dibikin pakai `new`. Tugasnya ngisi nilai awal.

Aturannya cuma 3:
- namanya **sama persis** dengan nama class (huruf besar/kecil ngaruh)
- **gak ada return type**, `void` pun nggak
- cuma jalan lewat `new`

```java
class Student {
    String name;
    int age;
    Student() { name = "?"; }            // tanpa parameter (no-arg)
    Student(String n, int a) {           // dengan parameter
        name = n;
        age = a;
    }
}
```
```java
Student s1 = new Student();             // pakai Student()
Student s2 = new Student("Ana", 19);    // pakai Student(String, int)
```

Satu class boleh punya **banyak constructor** asal **parameternya beda**. Namanya **overloading**, sama kayak method overloading di Bab 6. Java milih constructor dari argumen yang lu kasih.

## Jebakan: `void`
```java
void Student() { name = "?"; }   // ❌ ini BUKAN constructor
```
Gara-gara ada `void`, dia jadi **method biasa** yang kebetulan namanya sama dengan class. Kodenya tetap bisa di-compile, tapi `new Student()` **gak bakal** jalanin dia.
''',

"9.2 The free constructor disappears": r'''
Yang udah lu tahu: constructor namanya sama dengan class, gak ada return type, dan jalan pas `new`.

**Satu jebakan yang sering keluar di ujian:**
> Default constructor (yang kosong, tanpa parameter) cuma dibikinin Java **kalau lu gak nulis constructor sama sekali.**
> Begitu lu nulis **satu** constructor apa pun, yang gratis itu **hilang**.

```java
class Circle {
    double radius;
    Circle(double r) { radius = r; }
}
```
```java
new Circle(5.0);   // ✅ OK, ada Circle(double)
new Circle();      // ❌ compile error: gak ada constructor tanpa parameter
```

| Lu nulis constructor? | `new Circle()` |
|---|---|
| gak nulis sama sekali | ✅ Java kasih yang gratis |
| nulis `Circle(double r)` aja | ❌ compile error |
| nulis `Circle()` **dan** `Circle(double r)` | ✅ |

Kalau mau dua-duanya jalan, tulis sendiri constructor yang kosong: `Circle() { }`.
''',

"9.3 Reference variables and the dot": r'''
Variabel object **gak nyimpan object-nya**. Yang disimpan cuma **alamat** ke object. Namanya **reference**.

```java
Circle c;                  // variabel kosong, belum nunjuk ke mana pun
c = new Circle(5.0);       // bikin object, simpan ALAMATNYA di c
```
```
  c ───→ [ Circle | radius = 5.0 ]
```

Mirip kontak di HP: lu nyimpan **nomor** temen lu, bukan orangnya. Lewat nomor itu lu bisa ngehubungin dia.

## Titik (`.`) = buka isi object
```java
System.out.println(c.radius);      // field  → 5.0
System.out.println(c.getArea());   // method → 78.53981633974483
```

> ⚠️ Method biasa (instance) **butuh object**. `Circle.getArea()` itu **compile error**, karena Java gak tahu circle yang mana. Yang boleh dipanggil lewat nama class cuma yang `static`, kayak `Math.pow(2, 3)`.
''',

"9.3 Default values and null": r'''
Kalau lu pakai titik (`.`) di variabel yang isinya `null`, hasilnya **NullPointerException** (error pas runtime):
```java
Circle q = null;    // sengaja dibilang: "gak nunjuk ke mana-mana"
q.radius = 3;       // 💥 NullPointerException: q gak nunjuk ke object mana pun
```

**Default value field** (yang ada di dalam class, bukan di method):

| Tipe | Default |
|---|---|
| `int`, `long`, `short`, `byte` | `0` |
| `float`, `double` | `0.0` |
| `boolean` | `false` |
| `char` | `'\u0000'` |
| object (`String`, `Circle`, array, ...) | `null` |

## Jebakan: variabel lokal gak dapet default
```java
void test() {
    int x;
    System.out.println(x);   // ❌ compile error: x belum dikasih nilai
}
```
Yang dapet default **cuma field**. Variabel di dalam method harus lu isi sendiri dulu.

> ⚠️ `Student s = null; s.age = 5;` itu **bisa di-compile**, tapi crash pas jalan (NullPointerException). Compile error dan runtime error itu beda, di ujian sering ditanya yang mana.
''',

"9.4 Copying: value vs address": r'''
**Primitive** (`int`, `double`, ...): yang di-copy **nilainya**. Hasilnya dua kotak yang terpisah.
```java
int a = 5;
int b = a;
b = 9;        // a tetap 5
```

**Reference** (object): yang di-copy **alamatnya**. Hasilnya dua variabel yang nunjuk ke **object yang sama**. Gak ada object baru.
```java
Circle c1 = new Circle(5);
Circle c2 = c1;        // c2 nunjuk ke object yang sama dengan c1
c2.radius = 9;         // ada titik → ngubah object-nya
System.out.println(c1.radius);   // 9.0
```

Bayangin **satu rumah, dua kunci**. Siapa pun yang masuk terus ngecat tembok, rumahnya ya rumah yang sama.

## Aturan "ada titik atau enggak"
| Baris | Yang berubah |
|---|---|
| `c2.radius = 9;` (ada titik) | **object-nya**, keliatan dari c1 juga |
| `c2 = new Circle(1);` (gak ada titik) | cuma **variabel c2**, sekarang nunjuk ke object lain |

Ini aturan yang sama dengan yang lu pakai pas swap array di Bab 7.
''',

"9.4 Garbage and ==": r'''
**Garbage collection:** kalau sebuah object udah **gak ditunjuk siapa-siapa**, Java otomatis buang object itu dari memori.
```java
Circle m = new Circle(1);   // object A
m = new Circle(2);          // object A udah gak ditunjuk siapa pun → sampah
```
Ngisi variabel dengan `null` juga mutusin link-nya.

> ⚠️ Di ujian biasanya ditulis: *"the object previously referenced by m"* (object yang **sebelumnya** ditunjuk m). Yang jadi sampah itu **object-nya**, bukan variabelnya. Variabel `m` masih hidup.

Cara ngitung sampah: ikutin **tiap object**. Dia jadi sampah cuma kalau **panah terakhir** ke dia udah hilang.

## `==` di object = bandingin alamat
```java
Circle a = new Circle(3);
Circle b = new Circle(3);
Circle c = a;
System.out.println(a == b);   // false: dua object, isinya sama tapi rumahnya beda
System.out.println(a == c);   // true:  object yang sama
```
`==` cuma nanya **"ini object yang sama gak?"**. Isinya gak dibandingin.
''',

"9.5 Library classes: Date, Random, Point2D": r'''
Ini class bawaan Java, tinggal di-`new`. Cara pakainya sama kayak class bikinan lu: bikin pakai `new`, pakai lewat titik.

```java
java.util.Date d = new java.util.Date();
d.getTime();      // milidetik sejak 1 Jan 1970
d.toString();     // tanggal & jam sekarang, kayak "Sun Mar 09 13:50:19 EST 2003"

java.util.Random r = new java.util.Random(3);   // 3 = seed
r.nextInt(10);    // angka acak 0..9 (10 gak termasuk)
r.nextDouble();   // 0.0 .. di bawah 1.0
r.nextBoolean();  // true atau false

javafx.geometry.Point2D p = new Point2D(0, 0);
p.distance(new Point2D(3, 4));   // 5.0
// juga ada: midpoint(...), getX(), getY()
```

**Fakta penting soal `Random`:**
> Dua object `Random` dengan **seed yang sama** bakal ngasih **deretan angka yang persis sama**, tiap kali di-run.

```java
Random r1 = new Random(3);
Random r2 = new Random(3);
// r1.nextInt(1000) 5×: 734 660 210 581 128
// r2.nextInt(1000) 5×: 734 660 210 581 128  ← sama persis
```
`new Random()` **tanpa** seed pakai jam komputer, jadi hasilnya beda tiap run.

> ⚠️ `nextInt(n)` ngasih `0` sampai `n - 1`. Angka `n` sendiri **gak pernah** keluar.
''',

"9.6 static vs instance": r'''
Bayangin satu kelas di kampus:
- **Instance field** = **buku catatan** tiap mahasiswa. Tiap orang punya sendiri.
- **Static field** = **papan tulis** di depan kelas. Cuma satu, dilihat dan dipakai bareng semua orang.

```java
class Circle {
    double radius;                     // instance: tiap circle punya sendiri
    static int numberOfObjects = 0;    // static: satu counter buat semua
    Circle(double r) {
        radius = r;
        numberOfObjects++;
    }
}
```
```java
Circle a = new Circle(1);
Circle b = new Circle(5);
// a.radius = 1.0, b.radius = 5.0  → beda-beda
// Circle.numberOfObjects = 2      → satu angka, dipakai bareng
```

Kalau **satu** object ngubah field static, **semua** object ngeliat perubahannya, karena memang cuma ada satu.

- Field static paling bener dipanggil lewat **nama class**: `Circle.numberOfObjects`
- `static final` = **konstanta** bareng, contohnya `Math.PI`

> ⚠️ Di soal "nge-print apa", hitung field static **sekali buat semua object**. Field instance dihitung **per object**.
''',

"9.6 What static code may use": r'''
Satu tabel yang wajib hafal, soal ujiannya hampir selalu ini:

| Dari dalam... | Boleh pakai **instance**? | Boleh pakai **static**? |
|---|---|---|
| **instance** method | ✅ | ✅ |
| **static** method | ❌ | ✅ |

Logikanya: static method **gak terikat ke object mana pun**, jadi dia gak tahu field instance itu punya object yang mana. `this` juga gak ada di sana. Instance method selalu terikat ke satu object, dan papan tulis bersama (static) bisa dilihat semua object.

```java
class Counter {
    static int total;
    int id;

    static void a() { total++; }   // ✅
    static void b() { id++; }      // ❌ static pakai field instance
    void c() { total++; }          // ✅
    void d() { id++; }             // ✅
}
```

## Jebakan: `main` itu static
`main` sendiri static, jadi dia **gak bisa langsung** pakai field atau method non-static di class-nya. Solusinya: bikin field-nya `static`, atau bikin object dulu (`new Main().count++`).
''',

"9.7 private, getters and setters": r'''
| Modifier | Siapa yang boleh akses |
|---|---|
| `public` | semua class |
| *(gak ditulis)* = default | class lain yang ada di **package yang sama** |
| `private` | **cuma class itu sendiri** |

(`protected` nanti di Bab 11.)

**Encapsulation** = bikin field `private`, terus kasih akses lewat method `get` / `set`. Tujuannya biar data gak bisa diubah sembarangan.

```java
class Circle {
    private double radius = 1;

    public double getRadius() { return radius; }

    public void setRadius(double radius) {
        this.radius = (radius >= 0) ? radius : 0;   // bisa ngecek dulu
    }
}
```
```java
Circle c = new Circle();
c.setRadius(-5);                    // ditolak, jadi 0
System.out.println(c.getRadius());  // 0.0
c.radius = 3;                       // ❌ compile error: radius itu private
```

Penamaan getter: `getX()`. Kalau `boolean`, pakai `isX()`. Setter: `setX(...)`.

> ⚠️ `private` itu **per class**, bukan per object. Method di dalam `Circle` boleh baca `radius` milik **Circle lain**.
''',

"9.8 Passing objects to methods": r'''
Java **selalu pass-by-value**: method dapet **fotokopi** dari apa pun yang ada di variabel.

| Yang dikirim | Yang difotokopi | Akibatnya |
|---|---|---|
| primitive (`int`, ...) | **nilainya** | variabel si pemanggil **gak pernah** berubah |
| object | **alamatnya** | method nunjuk ke **object yang sama** |

Jadi buat object, aturan "ada titik atau enggak" berlaku lagi:
```java
static void grow(Circle c) {
    c.radius = 10;          // ada titik → object asli ikut berubah ✅
}
static void replace(Circle c) {
    c = new Circle(99);     // gak ada titik → cuma fotokopinya yang pindah
}
```
```java
Circle x = new Circle(1);
grow(x);       // x.radius = 10.0
replace(x);    // x.radius tetap 10.0
```

Mirip lu ngasih **fotokopi alamat rumah** ke tukang cat. Dia bisa datang dan ngecat rumah lu (titik). Tapi kalau dia nyoret alamat di kertasnya dan nulis alamat lain, rumah lu gak pindah.

> ⚠️ Method `swap(a, b)` yang cuma nuker variabel (`t = a; a = b; b = t;`) **gak nuker** apa-apa di luar method.
''',

"9.8 Arrays of objects": r'''
**Jebakan besar:**
```java
Circle[] arr = new Circle[3];
```
Baris ini cuma bikin **array berisi 3 alamat kosong**: `[null, null, null]`.
Object `Circle`-nya **belum ada sama sekali**. Mirip ragged array di Bab 8, di mana barisnya masih `null`.

```
  arr ──→ [ null | null | null ]
```

Object-nya harus dibikin **satu per satu**:
```java
for (int i = 0; i < arr.length; i++) {
    arr[i] = new Circle(i);
}
System.out.println(arr[2].radius);   // 2.0
```
```
  arr ──→ [ • | • | • ]
            ↓   ↓   ↓
          [0] [1] [2]   ← 3 object Circle
```

| Kode | Hasil |
|---|---|
| `arr[0]` sebelum loop | `null` |
| `arr[0].radius` sebelum loop | 💥 NullPointerException |
| `arr[3]` | 💥 ArrayIndexOutOfBoundsException |
''',

"9.9 Immutable objects": r'''
**Immutable** = object yang isinya **gak bisa diubah** setelah dibikin. Contoh paling terkenal: `String`.

**3 syarat class immutable:**
1. Semua field `private`
2. Gak ada setter (method yang ngubah field)
3. Gak ada getter yang **ngembaliin alamat** field yang bisa diubah (array atau object lain)

Syarat 3 itu jebakannya:
```java
class Student {
    private int[] scores = {90, 80};
    public int[] getScores() { return scores; }   // ngembaliin ALAMAT array
}
```
```java
Student s = new Student();
s.getScores()[0] = 0;                  // ada index → array di dalam s ikut berubah!
System.out.println(s.getScores()[0]);  // 0
```
Field-nya `private` dan gak ada setter, tapi isinya tetap bisa diubah dari luar. Jadi class ini **bukan** immutable.

**Cara benerinnya:** kasih **salinan**, bukan aslinya.
```java
public int[] getScores() { return scores.clone(); }
```

> ⚠️ Getter yang ngembaliin `int`, `double`, atau `String` itu aman, karena yang dikasih cuma copy nilai (dan `String` sendiri immutable).
''',

"9.10 Scope and this": r'''
**Scope:**
- **Field** → berlaku di seluruh class
- **Local variable / parameter** → cuma berlaku di dalam method atau blok `{ }` tempat dia dibuat, dan harus dikasih nilai dulu sebelum dipakai

Kalau **parameter namanya sama dengan field**, parameter yang **menang** di dalam method itu. Field-nya jadi "ketutupan".

**`this`** = "object ini sendiri", yaitu object yang lagi jalanin method-nya. Dipakai buat nunjuk ke **field**, bukan ke parameter:
```java
class Circle {
    private double radius;
    Circle(double radius) {
        this.radius = radius;   // field radius = parameter radius
    }
}
```

## Jebakan: lupa `this`
```java
Circle(double radius) {
    radius = radius;        // parameter = dirinya sendiri
}
```
Dua-duanya artinya **parameter**, jadi field-nya gak pernah keisi dan tetap `0.0`. Kodenya **bisa di-compile**, jadi bug-nya diem-diem. Di ujian ini muncul sebagai soal "outputnya apa?".
''',

"9.10 this(...) calls another constructor": r'''
`this(...)` dipakai buat **manggil constructor lain** di class yang sama. Gunanya biar kode ngisi field gak ditulis dua kali.

```java
class Circle {
    double radius;
    Circle(double radius) {
        this.radius = radius;
    }
    Circle() {
        this(1.0);            // panggil Circle(double) dengan 1.0
    }
}
```
`new Circle()` → jalan ke `Circle()` → langsung lompat ke `Circle(1.0)` → `radius = 1.0`.

**2 aturan:**
1. `this(...)` harus ditulis di **baris pertama** constructor
2. Constructor yang dipanggil **jalan duluan**, baru sisa baris di constructor pemanggil

```java
Circle() {
    System.out.println("hi");
    this(1.0);                // ❌ compile error: bukan baris pertama
}
```

> ⚠️ `this` (dan `this(...)`) gak bisa dipakai di method `static`, karena di sana gak ada "object ini".
''',
}
