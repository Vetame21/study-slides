r"""Chapter 11 lessons, written the way the "Learn Java fundamentals" tutor chat taught them (keys = English slide titles).
Markdown subset: ## heading, **bold**, `code`, ```code blocks```, - / 1. lists, > note, | tables (\| = a | in a cell) |, ---."""

ID = {
"11.2 Superclass and subclass": r'''
**Gambaran besarnya:** inheritance itu **warisan keluarga**. Anak dapet semua yang dipunya ortunya, terus boleh nambah punya sendiri.

Kalau `Circle` sama `Rectangle` sama-sama punya `color` dan `filled`, jangan tulis dua kali. Taruh di **induk** (superclass), terus anak-anaknya **`extends`**.

```java
class GeometricObject {                     // INDUK
    private String color = "white";
    private boolean filled;
    public String getColor() { return color; }
    public boolean isFilled() { return filled; }
}

class Circle extends GeometricObject {      // ANAK: Circle ADALAH GeometricObject
    private double radius;                  // + field baru
    public Circle(double radius) { this.radius = radius; }
    public double getArea() {               // + method baru
        return radius * radius * Math.PI;
    }
}

Circle c = new Circle(1);
System.out.println(c.getColor() + " " + c.isFilled());   // white false (warisan)
```

## Subclass bisa
1. **Nambah** field
2. **Nambah** method
3. **Override** method warisan (11.4)

## Tes is-a
Ucapin: "lingkaran **adalah** objek geometri". Masuk akal? → `extends` ✅

> ⚠️ Induknya cuma boleh **SATU**: `class C extends A, B` → compile error. Mau banyak? Itu gunanya interface (Bab 13).
''',

"11.2 What a subclass gets": r'''
| Yang di induk | Diwarisin? | Cara make |
|---|---|---|
| `public`, `protected` | ✅ | langsung pake |
| field **`private`** | ⚠️ **ada** di object, tapi **gak bisa disebut** namanya | lewat getter / setter |
| **constructor** | ❌ **gak** diwarisin | panggil pake `super(…)` |

```java
class A {
    private int secret = 1;
    public int getSecret() { return secret; }
}
class B extends A {
    int peek1() { return secret; }        // ❌ compile error: secret private di A
    int peek2() { return getSecret(); }   // ✅ lewat getter
}
```

Kayak **brankas warisan**: brankasnya ada di rumah lu, tapi kodenya cuma ortu yang tau. Lu harus minta lewat ortu (getter).

## Gak nulis `extends`?
Induknya otomatis **`java.lang.Object`**. Makanya **semua** object punya `toString()` sama `equals()`.

## has-a vs is-a
| | Pake |
|---|---|
| mobil **adalah** kendaraan | `extends` |
| mobil **punya** mesin | **field** (`private Engine engine;`) |
''',

"11.3 The super keyword": r'''
**Gambaran besarnya:** `this` = "**gue**", `super` = "**ortu gue**".

| Bentuk | Tugasnya | Aturan |
|---|---|---|
| `super(args)` | manggil **constructor** induk | harus **baris pertama** di constructor |
| `super.method()` | manggil **versi induk** dari method | boleh di mana aja |

```java
class Shape {
    String color;
    Shape(String color) { this.color = color; }
    String describe() { return "a " + color + " shape"; }
}
class Circle extends Shape {
    double r;
    Circle(double r, String color) {
        super(color);              // constructor induk, BARIS PERTAMA
        this.r = r;
    }
    String describe() {
        return super.describe() + " with radius " + r;   // versi induk + tambahan
    }
}

System.out.println(new Circle(2, "red").describe());   // a red shape with radius 2.0
```

## Hati-hati
- Constructor induk **gak bisa** dipanggil pake namanya: `Shape(color);` ❌
- `this(…)` dan `super(…)` **gak bisa barengan**: dua-duanya mau jadi baris pertama
''',

"11.3 Constructor chaining": r'''
**Gambaran besarnya:** bikin object anak = **bangun rumah dari pondasi**. Lantai paling bawah (induk paling atas) dibangun **duluan**.

Kalau baris pertama constructor **bukan** `this(…)` atau `super(…)`, Java diem-diem nyelipin **`super();`**.

```java
class A { A() { System.out.print("A"); } }
class B extends A { B() { System.out.print("B"); } }
class C extends B { C() { System.out.print("C"); } }

new C();   // ABC
```

## Trace `new C()`
| Langkah | Yang jalan |
|---|---|
| 1 | `C()` → baris pertama: `super();` tersembunyi |
| 2 | `B()` → `super();` tersembunyi |
| 3 | `A()` → `super();` → `Object()` |
| 4 | `A()` lanjut: print **A** |
| 5 | balik ke `B()`: print **B** |
| 6 | balik ke `C()`: print **C** |

**Dipanggil** dari bawah ke atas, tapi **badannya selesai** dari atas ke bawah. Kayak `new Faculty()`: Object → Person → Employee → Faculty.

> ⚠️ Soal ujian: hitung print-nya. Urutannya **selalu induk dulu**.
''',

"11.3 The hidden super() trap": r'''
**Gambaran besarnya:** `super();` yang disisipin Java itu manggil constructor **tanpa argumen** di induk. Kalau gak ada → **compile error**.

```java
class Fruit {
    Fruit(String name) { }        // cuma ini. Fruit() GAK ada
}
class Apple extends Fruit { }     // ❌
```

## Kenapa error?
1. `Apple` gak nulis constructor → Java kasih gratisan: `Apple() { super(); }`
2. `super();` nyari `Fruit()` → **gak ada** (begitu lu nulis constructor sendiri, yang gratisan ilang, Bab 9)
3. → compile error

## 2 cara benerin
| Cara | Kode |
|---|---|
| kasih induk constructor no-arg | `Fruit() { }` |
| panggil yang ada secara eksplisit | `Apple() { super("apple"); }` |

> ⚠️ Jebakan yang sama: `class B extends A { B() { System.out.println("B"); } }` dengan `A` cuma punya `A(int x)` → **error**. Walaupun `B()` ditulis sendiri, baris pertamanya tetep `super();` tersembunyi.

Kebiasaan bagus: **selalu** kasih superclass constructor no-arg.
''',

"11.4 Overriding methods": r'''
**Gambaran besarnya:** override = anak **nulis ulang** method warisan dengan versinya sendiri. Kayak resep keluarga yang lu modif.

Syaratnya: **nama + tipe parameter SAMA**, return type sama.

```java
class Circle extends GeometricObject {
    private double radius = 2;
    @Override
    public String toString() {
        return super.toString() + " radius " + radius;
    }
}
```

## Aturan-aturannya
| Aturan | Contoh |
|---|---|
| kasih **`@Override`**: compiler ngecek beneran override | typo `F()` → compiler protes ✅ |
| akses boleh **dilebarin** | `protected` → `public` ✅ |
| akses **gak boleh disempitin** | `public` → `protected` / default ❌ |
| method **`private`** gak bisa di-override | nama sama = method **baru** |
| method **`static`** di-**hide**, bukan override | gak ikut dynamic binding |

```java
class A { public void f() { } }
class B extends A { void f() { } }                    // ❌ akses lebih sempit dari public
class C extends A { @Override public void F() { } }   // ❌ typo: gak ada F() buat di-override
```

> ⚠️ Kenapa gak boleh disempitin? Kode yang make `A` janji bisa manggil `f()` di mana aja. Kalau anak nutup aksesnya, janjinya rusak.
''',

"11.5 Overriding vs overloading": r'''
**Gambaran besarnya:** dua-duanya nama sama, tapi **beda jauh**.

| | **Override** | **Overload** |
|---|---|---|
| Parameter | **SAMA** | **BEDA** |
| Di mana | subclass nulis ulang | class yang sama (atau warisan + baru) |
| Dipilih kapan | **pas jalan** | **pas compile** |
| Dipilih pake | object **asli** | tipe yang **dideklarasiin** |

## ⚠️ Jebakan klasik
```java
class A { void f(A a) { System.out.println("A.f"); } }
class B extends A { void f(B b) { System.out.println("B.f"); } }

A x = new B();
x.f(new B());   // A.f
```

## Kenapa A.f?
1. Parameternya `A` vs `B` → **beda** → ini **overload**, bukan override
2. `x` dideklarasiin `A` → compiler cuma ngeliat method punya `A`: cuma ada `f(A a)`
3. `f(A a)` gak di-override siapa-siapa → yang jalan versi A

> Cek cepat: **tutup nama method-nya**, liat parameternya. Sama persis? Override. Beda? Overload. Kasih `@Override` biar compiler yang ngecek.
''',

"11.6 Object and toString()": r'''
**Gambaran besarnya:** semua class itu anak `Object`, jadi semua dapet `toString()`, `equals(Object)`, `hashCode()`.

`toString()` bawaan ngasih **`NamaClass@kodehex`**, kayak `Loan@15037e5`. Gak kebaca. Override biar enak diliat:

```java
class Point {
    int x, y;
    Point(int x, int y) { this.x = x; this.y = y; }
    @Override public String toString() { return "Point(" + x + "," + y + ")"; }
}

Point p = new Point(1, 2);
System.out.println(p);            // Point(1,2)   ← toString() dipanggil otomatis
System.out.println("p = " + p);   // p = Point(1,2)
```

## Null: kapan crash, kapan nggak
| Kode | Hasil |
|---|---|
| `System.out.println("q = " + q)` | `q = null` ✅ |
| `System.out.println(q)` | `null` ✅ |
| `q.toString()` | 💥 **NullPointerException** |

> ⚠️ `+` sama `println` ngecek null dulu. Manggil method **langsung** di null → crash.
''',

"11.7 Polymorphism": r'''
**Gambaran besarnya:** poly = banyak, morph = bentuk. Satu variabel bertipe **induk** bisa nyimpen object **anak mana pun**.

Kayak tempat parkir yang tulisannya "**Kendaraan**": mobil boleh, motor boleh. Tapi tempat parkir "**Mobil**" gak bisa dimasukin sembarang kendaraan.

```java
Person p = new Student();     // ✅ Student ADALAH Person
Object o = new Student();     // ✅ semua ADALAH Object
Student s = new Person();     // ❌ compile error: Person belum tentu Student
```

| Arah | Boleh? | Kenapa |
|---|---|---|
| induk ← anak (`Person p = new Student()`) | ✅ | semua Student itu Person |
| anak ← induk (`Student s = new Person()`) | ❌ | gak semua Person itu Student |

## Kenapa berguna
```java
static void m(Object x) { … }   // nerima Student, Person, String, apa aja
```
Satu method bisa kerja buat **banyak tipe**. Ini dasar **generic programming**.
''',

"11.8 Dynamic binding": r'''
**Gambaran besarnya:** method override **yang mana** yang jalan? Punya **object ASLINYA**, ditentuin **pas jalan**.

## Cara JVM nyari
Mulai dari class **object-nya sendiri**, terus **naik** ke induk satu-satu. Yang **pertama** punya method itu → menang.
```
GraduateStudent → Student → Person → Object
   (gak punya)   (punya ✅)
```
```java
class Person { public String toString() { return "Person"; } }
class Student extends Person { public String toString() { return "Student"; } }
class GraduateStudent extends Student { }

System.out.println(new GraduateStudent());   // Student
```

## ⚠️ Jebakan: method warisan manggil method yang di-override
```java
class A {
    String name() { return "A"; }
    String hi() { return "hi " + name(); }
}
class B extends A {
    String name() { return "B"; }
}

System.out.println(new B().hi());   // hi B
```
| Langkah | |
|---|---|
| `hi()` | B gak punya → naik → pake punya A |
| di dalem `hi()`, `name()` | itu `this.name()`, dan `this` = object **B** |
| `name()` | B punya → **"B"** |

> Walaupun kodenya ditulis di A, `this` tetep object aslinya (B). Dynamic binding selalu mulai dari object asli.
''',

"11.8 Compile time vs run time": r'''
**Gambaran besarnya:** ada **dua penjaga** dan mereka liat hal yang beda.

| | Compiler (waktu compile) | JVM (waktu jalan) |
|---|---|---|
| Liat apa | tipe **variabel** (yang dideklarasiin) | **object asli** |
| Tugasnya | "method ini **ada** gak di tipe itu?" | "versi **siapa** yang dijalanin?" |

```java
Object o = new Student();
o.toString();      // ✅ Object punya toString → versi Student yang jalan
o.getName();       // ❌ compile error: Object gak punya getName()
```
Compiler gak tau `o` isinya Student. Dia cuma liat `Object`.

## ⚠️ Yang GAK dinamis: field dan static
Cuma **method instance** yang ikut object asli. **Field** sama **static** ngikutin **tipe variabel**.
```java
class A { int x = 1; }
class B extends A { int x = 2; }

A a = new B();
System.out.println(a.x);          // 1  (field ikut tipe variabel A)
System.out.println(((B) a).x);    // 2  (abis cast, tipenya B)
```
Object-nya punya **dua** `x`. Yang kebaca tergantung dari **"kacamata"** tipe variabelnya.
''',

"11.9 Casting objects and instanceof": r'''
**Gambaran besarnya:** casting object **gak ngubah object-nya**. Yang berubah cuma **kacamata** (tipe variabel) yang dipake buat ngeliat.

| | Arah | Cara | Aman? |
|---|---|---|---|
| **upcasting** | anak → induk | otomatis: `Object o = new Student();` | ✅ selalu |
| **downcasting** | induk → anak | pake cast: `Student s = (Student) o;` | ⚠️ bisa gagal |

## 3 kemungkinan hasil cast
| Kode | Hasil |
|---|---|
| `(String) o` dengan `o = "hi"` | ✅ jalan |
| `(Integer) o` dengan `o = "hi"` | 💥 **ClassCastException** pas jalan |
| `(Integer) "7"` | ❌ **compile error**: String sama Integer gak nyambung |

## Cek dulu, baru cast
```java
Object o = "hi";
if (o instanceof String) {           // cek dulu
    String s = (String) o;           // baru cast, aman
    System.out.println(s.length());  // 2
}
```

`x instanceof T` → **true** kalau `x` itu `T` **atau anaknya**. `null instanceof` apa aja → **false**.

> ⚠️ `((Circle) obj).getDiameter()` butuh **kurung tambahan**. Titik lebih kuat dari cast: `(Circle) obj.getDiameter()` nge-cast **hasil method-nya**, bukan `obj`.
''',

"11.10 The equals method": r'''
**Gambaran besarnya:** `equals` punya `Object` itu cuma **`return this == obj;`**. Nanya "object yang sama?", bukan "isinya sama?". Override biar yang dibandingin isinya.

```java
class Circle {
    double radius;
    @Override
    public boolean equals(Object o) {          // parameter HARUS Object
        if (o instanceof Circle)
            return radius == ((Circle) o).radius;
        return false;
    }
}
```
Pola: **cek `instanceof`** → **cast** → **bandingin field**.

## ⚠️ Jebakan: `equals(Circle c)`
```java
public boolean equals(Circle c) { return r == c.r; }   // ini OVERLOAD, bukan override
```
| Panggilan | Method yang kepilih | Hasil |
|---|---|---|
| `new Circle(1).equals(new Circle(1))` | `equals(Circle)` punya lu | **true** |
| `list.contains(new Circle(1))` | `equals(Object)` punya **Object** (`==`) | **false** ⚠️ |

`ArrayList.contains`, `indexOf`, `remove` manggil **`equals(Object)`**. Mereka gak tau ada `equals(Circle)` punya lu.

> Kasih `@Override` → kalau parameternya salah, compiler langsung protes.
''',

"11.11 ArrayList": r'''
**Gambaran besarnya:** array itu **kotak telur**: ukurannya tetep. `ArrayList` itu **tas**: bisa diisi terus, bisa dikurangin.

```java
import java.util.ArrayList;
ArrayList<String> list = new ArrayList<>();
```

## Array → ArrayList
| Array | ArrayList |
|---|---|
| `a[i]` | `list.get(i)` |
| `a[i] = v` | `list.set(i, v)` |
| `a.length` | `list.size()` ⚠️ |
| — | `add(x)`, `add(i, x)`, `remove(i)`, `remove(obj)` |
| — | `contains(x)`, `indexOf(x)`, `clear()`, `isEmpty()` |

## ⚠️ Tipe harus class
`ArrayList<int>` ❌ → tulis **`ArrayList<Integer>`**. Autoboxing (Bab 10) yang ngurus sisanya.

## Trace
```java
list.add("a"); list.add("b"); list.add("c");   // [a, b, c]
list.remove(1);                                 // [a, c]   ← "b" keluar, sisanya geser kiri
System.out.println(list + " " + list.indexOf("c"));   // [a, c] 1
```
Abis `remove`, item di belakangnya **geser ke kiri**: index-nya berubah!
''',

"11.11 remove(int) vs remove(Object)": r'''
**Gambaran besarnya:** di `ArrayList<Integer>`, `remove` punya **dua arti**. Java milih berdasarkan **tipe argumennya**.

| Panggilan | Ngapus | `[1, 2, 3]` jadi |
|---|---|---|
| `list.remove(1)` | item di **INDEX** 1 | `[1, 3]` |
| `list.remove(Integer.valueOf(1))` | item yang **NILAINYA** 1 | `[2, 3]` |

`1` itu `int` → cocok persis sama `remove(int index)`. Gak perlu boxing, jadi itu yang kepilih.

## ⚠️ Ngapus di dalam loop maju
```
[a, b, c] , i = 0, hapus a → [b, c]
            i = 1 → langsung ke c, b KELEWAT
```
Item geser kiri, tapi `i` tetep naik. **Loop-nya mundur** (`i--` dari belakang).

## Helper berguna
```java
ArrayList<String> c = new ArrayList<>(Arrays.asList("red", "green", "blue"));
Collections.max(c);       // red (urutan abjad)
Collections.sort(c);      // [blue, green, red]
```
Lainnya: `Collections.min`, `Collections.shuffle`.
''',

"11.12 MyStack: has-a, not is-a": r'''
**Gambaran besarnya:** stack dibangun **di atas** ArrayList. Puncak stack = item **TERAKHIR** di list.

```java
class MyStack {
    private ArrayList<Object> list = new ArrayList<>();   // PUNYA list
    public boolean isEmpty() { return list.isEmpty(); }
    public int getSize() { return list.size(); }
    public Object peek() { return list.get(getSize() - 1); }
    public Object pop() { return list.remove(getSize() - 1); }
    public void push(Object o) { list.add(o); }
}
```

## Kenapa field, bukan `extends ArrayList`?
| | Kalau `extends ArrayList` | Kalau field (has-a) |
|---|---|---|
| Tes is-a | "stack **adalah** list"? ❌ gak masuk akal | "stack **punya** list" ✅ |
| User bisa | `add(0, x)` → nyelip di bawah, **LIFO rusak** | cuma `push` / `pop` / `peek` |

Kayak **ATM**: di dalemnya ada uang, tapi lu cuma dikasih tombol tarik/setor. Gak bisa ngambil langsung dari laci.

## Trace
```java
s.push("a"); s.push("b"); s.push("c");   // [a, b, c]
s.pop();                                  // keluarin "c" → [a, b]
System.out.println(s.peek() + " " + s.getSize());   // b 2
```
''',

"11.13 protected": r'''
**Gambaran besarnya:** `protected` = **default + anak di package lain**.

Kayak rumah: `private` = kamar lu, default = satu rumah, `protected` = satu rumah **+ anak lu yang udah pindah**, `public` = semua orang.

| | Class sendiri | Package sama | Anak di package lain | Semua orang |
|---|---|---|---|---|
| `private` | ✅ | ❌ | ❌ | ❌ |
| (default) | ✅ | ✅ | ❌ | ❌ |
| **`protected`** | ✅ | ✅ | ✅ | ❌ |
| `public` | ✅ | ✅ | ✅ | ✅ |

## Urutan dari sempit ke luas
**`private` < default < `protected` < `public`**

## Sambungan ke override
Pas override, akses cuma boleh **naik** di urutan ini, gak boleh turun (11.4).
- `protected` → `public` ✅
- `public` → `protected` ❌

> ⚠️ Default itu **gak nulis apa-apa**. Jangan ketuker sama `protected`: default **gak** ngebolehin anak di package lain.
''',

"11.14 final": r'''
**Gambaran besarnya:** `final` = **"udah fix, gak bisa diubah lagi"**. Artinya beda tergantung ditempel di mana.

| Ditempel di | Artinya | Contoh |
|---|---|---|
| **class** | gak bisa di-**extend** | `String`, `Math` |
| **method** | gak bisa di-**override** (overload masih boleh) | |
| **variabel** | diisi **sekali doang** | `static final double PI = 3.14159;` |

```java
final class A { }
class B extends A { }               // ❌ A itu final

class C { final void f() { } }
class D extends C { void f() { } }  // ❌ f itu final

final int x = 1;
x = 2;                              // ❌ x itu final
```

## ⚠️ Jebakan: reference final
```java
final ArrayList<String> list = new ArrayList<>();
list.add("x");                      // ✅ object-nya boleh diubah
System.out.println(list.size());    // 1
list = new ArrayList<>();           // ❌ panahnya gak boleh dipindah
```
`final` ngunci **panahnya**, bukan **isi** object-nya. Kayak **alamat rumah** yang dikunci: lu gak bisa pindah rumah, tapi perabotannya bebas diganti.
''',
}
