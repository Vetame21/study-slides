r"""Chapter 7 lessons, written the way the "Learn Java fundamentals" tutor chat taught them (keys = English slide titles).
Markdown subset: ## heading, **bold**, `code`, ```code blocks```, - / 1. lists, > note, | tables (\| = a | in a cell) |, ---."""

ID = {
"7.1 Arrays: declare and create": r'''
**Kapan butuh array?** Soal: *"baca 100 angka, terus hitung berapa yang di atas rata-rata."* Rata-ratanya baru ketahuan **setelah** semua angka dibaca, terus lu harus **ngecek semua angkanya lagi**. 100 variabel `n1`, `n2`, ... gak mungkin. Jadi simpan di **satu** tempat: array.

**Array** = deretan kotak bersebelahan, **semuanya satu tipe**, di bawah **satu nama**. Tiap kotak diambil lewat **nomornya** (index).

Kayak **loker sekolah**: satu lorong (nama array), loker bernomor 0, 1, 2, ...

## 2 langkah: deklarasi, terus bikin
```java
double[] myList;               // 1. deklarasi: cuma variabel, array-nya BELUM ada
myList = new double[10];       // 2. bikin: 10 kotak, myList[0] … myList[9]

double[] list2 = new double[10];   // dua-duanya sekaligus
double myList3[];                  // boleh juga (gaya C), tapi jarang dipakai
```

```
myList ──→ [ 0.0 | 0.0 | 0.0 | ... | 0.0 ]
              0     1     2          9
```

- Variabel `myList` cuma nyimpan **alamat** array-nya (kayak object di Bab 9)
- Ukuran itu punya **array-nya**, bukan tipenya, dan **gak bisa diubah** setelah dibikin

| Kode | |
|---|---|
| `int[] a = new int[5];` | ✅ |
| `new int(5)` | ❌ kurung biasa, harus `[ ]` |
| `int[5] a;` | ❌ ukuran gak boleh di tipe |
''',

"7.2 length, default values, indexes": r'''
## `length`
```java
int[] x = new int[3];
x.length          // 3  ← field, TANPA ( )
"abc".length()    // 3  ← method String, PAKAI ( )
```
`length` cuma bisa dibaca, gak bisa diubah.

## Nilai default
Array baru **langsung keisi** nilai default (beda sama variabel lokal biasa!):
| Tipe elemen | Default |
|---|---|
| `int`, `long`, ... | `0` |
| `double` | `0.0` |
| `char` | `'\u0000'` |
| `boolean` | `false` |
| object (`String`, ...) | `null` |

## Index: 0 sampai length - 1
```
x ──→ [ 0 | 0 | 0 ]
        0   1   2      ← gak ada index 3!
```
```java
System.out.println(x[0]);   // 0
System.out.println(x[3]);   // 💥 ArrayIndexOutOfBoundsException (pas RUN, bukan compile)
x[-1]                       // 💥 juga error, gak ada index "dari belakang"
```

## Jebakan: `<=`
```java
for (int i = 0; i <= x.length; i++)   // ❌ kelebihan satu → i = 3 crash
for (int i = 0; i < x.length; i++)    // ✅
```

> ⚠️ Kalau `i` dideklarasiin **di luar** loop, setelah loop selesai nilainya **`x.length`**, bukan index terakhir. Pakai `x[i]` setelah loop → crash.
''',

"7.2 Array initializers": r'''
Daripada bikin array terus ngisi satu-satu, ada **singkatan**:
```java
double[] myList = {1.9, 2.9, 3.4, 3.5};    // bikin + isi sekaligus, length = 4
```
Sama aja dengan:
```java
double[] myList = new double[4];
myList[0] = 1.9; myList[1] = 2.9; myList[2] = 3.4; myList[3] = 3.5;
```

## Jebakan: `{ }` doang cuma boleh pas **deklarasi**
```java
double[] other;
other = {1.9, 2.9};                      // ❌ compile error
other = new double[]{1.9, 2.9};          // ✅ array anonim
```

## Jebakan: ukuran **dan** isi sekaligus
```java
int[] bad = new int[3]{1, 2, 3};         // ❌ pilih salah satu
int[] ok1 = new int[3];                  // ✅ cuma ukuran
int[] ok2 = new int[]{1, 2, 3};          // ✅ cuma isi (ukurannya dihitung sendiri)
```

| Bentuk | Kapan boleh |
|---|---|
| `{1, 2, 3}` | **cuma** di baris deklarasi |
| `new int[]{1, 2, 3}` | di mana aja |
| `new int[3]{1, 2, 3}` | **gak pernah** |
''',

"7.2 Common array loops": r'''
Pola loop array yang paling sering keluar:

## Jumlah dan rata-rata
```java
int sum = 0;
for (int i = 0; i < a.length; i++) sum += a[i];
double avg = (double) sum / a.length;   // cast biar gak dipotong
```
> ⚠️ Kalau `sum` dan `length` dua-duanya int, `sum / length` **dipotong**: 13 / 3 = 4.

## Nilai terbesar dan index-nya
```java
int max = a[0], indexOfMax = 0;          // mulai dari elemen pertama
for (int i = 1; i < a.length; i++) {     // jalan dari index 1
    if (a[i] > max) {
        max = a[i];
        indexOfMax = i;
    }
}
```
| Pakai | Kalau ada nilai max yang dobel |
|---|---|
| `>` (strict) | yang **pertama** menang |
| `>=` | yang **terakhir** menang |

## Geser kiri (rotate)
```java
int temp = a[0];                          // simpan yang paling depan
for (int i = 1; i < a.length; i++) a[i - 1] = a[i];
a[a.length - 1] = temp;                   // taruh di belakang
```

## Acak
Tiap elemen ditukar sama elemen di posisi acak:
```java
int j = (int)(Math.random() * a.length);
int t = a[i]; a[i] = a[j]; a[j] = t;
```
''',

"7.2 The foreach loop": r'''
**foreach** = cara singkat ngunjungin **tiap elemen** berurutan, tanpa index:
```java
for (double value : myList) {
    System.out.println(value);
}
```
Bacanya: "**untuk tiap** `value` **di** `myList`".

## Jebakan: `value` itu **fotokopi**
```java
int[] a = {1, 2, 3};
for (int v : a)
    v = v * 2;                            // cuma fotokopinya yang berubah
System.out.println(Arrays.toString(a));   // [1, 2, 3] ← gak berubah!
```
Mirip pass by value di Bab 6: `v` dapet **copy** nilai elemennya. Ngubah `v` gak nyentuh array.

## Kapan pakai yang mana
| Mau | Loop |
|---|---|
| cuma **baca** semua elemen dari depan | foreach ✅ |
| **ngubah** elemen | `for` pakai index |
| jalan **mundur** | `for` pakai index |
| cuma **sebagian** elemen | `for` pakai index |
| butuh **posisinya** (index) | `for` pakai index |

Yang beneran ngubah array:
```java
for (int i = 0; i < a.length; i++)
    a[i] = a[i] * 2;      // nulis langsung ke kotaknya
```
''',

"7.3 Applications: counting and a deck of cards": r'''
## Ngitung huruf
Mau ngitung berapa kali tiap huruf `a`–`z` muncul. Pakai **26 counter** dalam satu array:
```java
int[] counts = new int[26];
counts[ch - 'a']++;
```
Triknya: `ch - 'a'` ngubah huruf jadi **index** (ingat char itu angka, Bab 4):
| `ch` | `ch - 'a'` |
|---|---|
| `'a'` | 0 |
| `'b'` | 1 |
| `'z'` | 25 |

## Dek kartu
52 kartu disimpan sebagai angka **0 … 51**. Dari satu angka `c`, kita bisa dapet 2 info:
```java
String[] suits = {"Spades", "Hearts", "Diamonds", "Clubs"};
String[] ranks = {"Ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King"};
int c = 15;
System.out.println(ranks[c % 13] + " of " + suits[c / 13]);   // 3 of Hearts
```

| Info | Rumus | Kenapa |
|---|---|---|
| **suit** | `c / 13` | tiap 13 kartu ganti jenis (0–12 Spades, 13–25 Hearts, ...) |
| **rank** | `c % 13` | posisi di dalam jenisnya |

Ingat **sisa** (`%`) kayak jam: 13 % 13 = 0 balik ke Ace lagi.

> ⚠️ `ranks[0]` itu **Ace**, `ranks[1]` itu **2**. Jadi rank 1 = kartu **2**, bukan Ace.

**Acak dek:** tuker tiap kartu dengan satu kartu di posisi acak (pola acak di 7.2).
''',

"7.5 Copying arrays": r'''
## Jebakan: `=` gak ngopy array
```java
int[] list1 = {1, 2, 3};
int[] list2 = {9, 9, 9};
list2 = list1;          // yang dicopy cuma ALAMATNYA
list2[0] = 100;
System.out.println(list1[0]);   // 100 ← list1 ikut berubah!
```
```
sebelum:  list1 ──→ [1, 2, 3]       sesudah:  list1 ─┐
          list2 ──→ [9, 9, 9]                 list2 ─┴─→ [100, 2, 3]
                                                     [9, 9, 9]  ← sampah
```
Sekarang dua nama nunjuk ke array yang **sama** (alias). Array `{9, 9, 9}` udah gak ditunjuk siapa-siapa → jadi **sampah** (garbage).

Kayak lu ngasih **alamat rumah**, bukan bangun rumah baru.

## 3 cara copy beneran
1. **Loop**:
```java
for (int i = 0; i < source.length; i++) target[i] = source[i];
```
2. **`System.arraycopy`** (huruf kecil semua, target harus udah ada):
```java
System.arraycopy(src, srcPos, dest, destPos, length);
```
3. **`clone()`**:
```java
int[] copy = source.clone();
```

## Baca `arraycopy` pelan-pelan
`System.arraycopy(src, 1, dest, 0, 3)` = "ambil **3** elemen dari `src` mulai index **1**, taruh di `dest` mulai index **0**".
''',

"7.6 Passing arrays to methods": r'''
Java **tetap** pass by value (Bab 6). Tapi buat array, "nilai" yang dicopy itu **alamatnya**.

| Dikirim | Yang dicopy | Method bisa ngubah punya pemanggil? |
|---|---|---|
| `int` | **angkanya** | ❌ gak bisa |
| `int[]` | **alamat** array | ✅ isi elemennya bisa |

Kayak bedanya ngasih **fotokopi foto** (dicoret gak ngaruh ke foto asli) vs ngasih **alamat rumah** (orangnya bisa dateng dan ngecat rumah lu).

```java
static void m(int number, int[] numbers) {
    number = 1001;        // cuma copy-nya
    numbers[0] = 5555;    // ada index → ngubah array ASLI
}
// main:
int x = 1;
int[] y = new int[10];
m(x, y);
System.out.println(x + " " + y[0]);   // 1 5555
```

## Di memori
- **Variabel dan parameter** tinggal di **stack** (dibuang pas method selesai)
- **Array** tinggal di **heap** (dipakai bareng lewat alamatnya)

```
stack:  x = 1          heap:  [5555, 0, 0, ...]
        y ─────────────────────↑
        numbers (copy alamat) ─┘
```

> ⚠️ Aturan "ada index/titik atau enggak": `numbers[0] = ...` ngubah array asli. `numbers = new int[5]` cuma mindahin fotokopi alamatnya.
''',

"7.8 Returning an array (the reverse trap)": r'''
Method boleh **ngebalikin array**. Tipe return-nya `int[]`, dan yang dibalikin itu **alamatnya**.

## Favorit ujian: reverse yang **gak** jalan
```java
static void reverse(int[] list) {
    int[] newList = new int[list.length];
    for (int i = 0; i < list.length; i++)
        newList[i] = list[list.length - 1 - i];
    list = newList;          // ← cuma mindahin fotokopi alamat punya method
}
int[] a = {1, 2, 3};
reverse(a);                  // a tetap {1, 2, 3} ❌
```
Kenapa? `list = newList` **gak ada index**, jadi cuma `list` (fotokopinya) yang pindah nunjuk ke array baru. `a` di main masih nunjuk array lama, yang gak pernah disentuh.

```
main:    a ────→ [1, 2, 3]     ← gak berubah
reverse: list ─→ [3, 2, 1]     ← dibuang pas method selesai
```

## Cara benerinnya: `return`, terus simpan
```java
static int[] reverse(int[] list) {
    int[] result = new int[list.length];
    for (int i = 0, j = result.length - 1; i < list.length; i++, j--)
        result[j] = list[i];
    return result;
}
a = reverse(a);   // ✅ yang manggil yang nyimpan alamat baru
```

> ⚠️ Di soal: kalau method ngisi **array baru** tapi gak `return` dan cuma `list = ...`, array asli pasti **gak berubah**.
''',

"7.9 Varargs: type... name": r'''
**Varargs** = parameter yang nerima **berapa aja** nilai (0, 1, banyak). Ditulis pakai `...`:
```java
static void printMax(double... numbers) {
    if (numbers.length == 0) { System.out.println("No argument passed"); return; }
    double result = numbers[0];
    for (int i = 1; i < numbers.length; i++)
        if (numbers[i] > result) result = numbers[i];
    System.out.println("The max value is " + result);
}
```
Di dalam method, `numbers` itu **array biasa**.

```java
printMax(34, 3, 3, 2, 56.5);       // The max value is 56.5
printMax(new double[]{1, 2, 3});   // The max value is 3.0  (kirim array juga boleh)
printMax();                        // No argument passed    (0 argumen)
```

## 3 aturan
| Aturan | Contoh |
|---|---|
| cuma **satu** varargs per method | |
| varargs harus **paling terakhir** | `p(String s, double... n)` ✅, `p(double... n, String s)` ❌ |
| `int` dilebarin ke `double` ✅, tapi `int[]` **gak bisa** dikirim ke `double...` | |

## Kalau ada parameter biasa di depannya
```java
static void party(String host, String... guests)
party("Budi", "Ana", "Cici");
// host = "Budi", guests = {"Ana", "Cici"}  → guests.length = 2
```
Argumen **pertama** diambil parameter biasa dulu. **Sisanya** baru masuk ke varargs.
''',

"7.10 Linear and binary search": r'''
## Linear search
Cek **satu per satu** dari depan. Ketemu → balikin index-nya. Sampai habis gak ketemu → `-1`.
```java
for (int i = 0; i < list.length; i++)
    if (key == list[i]) return i;    // yang PERTAMA ketemu langsung di-return
return -1;
```
Bisa di array apa aja, tapi lambat buat array gede: **O(n)**.

## Binary search
Syarat: array **harus udah urut**. Kayak nyari kata di **kamus**: buka tengah, terus buang setengah yang gak mungkin.
```java
int low = 0, high = list.length - 1;
while (high >= low) {
    int mid = (low + high) / 2;
    if (key < list[mid])      high = mid - 1;    // buang kanan
    else if (key == list[mid]) return mid;
    else                       low = mid + 1;    // buang kiri
}
return -low - 1;     // gak ketemu
```
Tiap langkah buang setengah: **O(log n)**.

## Trace pakai tabel
`list = {2, 4, 7, 10, 11}`, `key = 10`:
| `low` | `high` | `mid` | `list[mid]` | bandingin **key** |
|---|---|---|---|---|
| 0 | 4 | 2 | 7 | 10 > 7 → `low = 3` |
| 3 | 4 | 3 | 10 | 10 == 10 → **return 3** |

> ⚠️ Yang dibandingin itu **`key`** sama `list[mid]`, bukan angka lain. Pisahin kolom key, low, high, mid di tabel lu.

> ⚠️ Gak ketemu → `-(titik sisip) - 1`. Titik sisipnya = nilai **`low`** pas loop selesai. Hasilnya pasti negatif.
''',

"7.11 Selection sort": r'''
Ide **selection sort**: tiap putaran, **pilih** (select) yang **paling kecil** dari bagian yang belum urut, terus **tuker** ke depan.

Kayak ngurutin kartu di tangan: cari kartu terkecil, taruh paling kiri. Cari terkecil dari sisanya, taruh di posisi kedua. Dan seterusnya.

```java
for (int i = 0; i < list.length - 1; i++) {
    // cari yang paling kecil di list[i..akhir]
    double min = list[i];
    int minIndex = i;
    for (int j = i + 1; j < list.length; j++)
        if (list[j] < min) { min = list[j]; minIndex = j; }
    // tuker sama list[i]
    if (minIndex != i) {
        list[minIndex] = list[i];
        list[i] = min;
    }
}
```

## Trace `{6, 3, 8, 1}`
| Putaran | Min dari sisa | Tuker | Hasil |
|---|---|---|---|
| 1 (i=0) | 1 | 6 ↔ 1 | `1 3 8 6` |
| 2 (i=1) | 3 | (udah di tempat) | `1 3 8 6` |
| 3 (i=2) | 6 | 8 ↔ 6 | `1 3 6 8` |

Setelah putaran `i`, posisi `i` udah **final**, gak bakal disentuh lagi.

> ⚠️ Ini **tuker**, bukan geser. Elemen lama di `list[i]` **loncat** ke tempat minimum tadi. Elemen lain gak gerak.

Method-nya `void`: dia ngurutin **langsung di array aslinya** (ingat 7.6, array dikirim lewat alamat).
''',

"7.12 The Arrays class": r'''
`java.util.Arrays` = kotak perkakas buat array. Semua method-nya **static**.

| Method | Kerjanya |
|---|---|
| `Arrays.sort(a)` | urutin naik, **langsung di array-nya** |
| `Arrays.binarySearch(a, key)` | cari (a harus urut). Gak ketemu → `-(titik sisip) - 1` |
| `Arrays.equals(a, b)` | panjang sama **dan** elemennya sama? |
| `Arrays.fill(a, v)` | isi semua elemen dengan v |
| `Arrays.toString(a)` | jadi teks `"[1, 2, 3]"` |

## Jebakan: bandingin dan nge-print array
```java
int[] a = {1, 2}, b = {1, 2};
a == b                  // false: alamatnya beda (2 array)
a.equals(b)             // false: equals bawaan array juga cuma bandingin alamat!
Arrays.equals(a, b)     // true:  ini yang bandingin ISI
System.out.println(a);  // sampah kayak [I@1b6d3586
System.out.println(Arrays.toString(a));   // [1, 2] ✅
```

## Urutan karakter = urutan Unicode
**angka < huruf besar < huruf kecil**
```java
char[] mix = {'a', 'A', '4', 'F', 'D', 'P'};
Arrays.sort(mix);
System.out.println(Arrays.toString(mix));   // [4, A, D, F, P, a]
```

## binarySearch yang gak ketemu
```java
char[] chars = {'a', 'c', 'g', 'x', 'y', 'z'};
Arrays.binarySearch(chars, 't')    // -4
```
`'t'` harusnya masuk di index **3** (antara g dan x), jadi `-3 - 1 = -4`.
''',

"7.13 Command-line arguments": r'''
`main(String[] args)` itu method biasa, dan `args` itu array **String** biasa. Isinya: kata-kata yang lu ketik **setelah nama class** pas nge-run.

```
java TestMain apple 5 "ice cream"
               ↓     ↓     ↓
           args[0] args[1] args[2]
```

| Kasus | `args` |
|---|---|
| `java Test a b c` | `{"a", "b", "c"}`, length 3 |
| `java Test` | array **kosong**, length **0** (bukan `null`) |
| `java Test a "b c" d` | 3 argumen: `"b c"` satu argumen karena dikutip |

- **Nama class** (`Test`) **gak** masuk `args`
- **Semuanya String**. Mau angka? `Integer.parseInt(args[0])`
- `*` di shell berubah jadi daftar nama file. Tulis `"*"` biar jadi karakter bintang

```java
class Calculator {
    public static void main(String[] args) {
        int a = Integer.parseInt(args[0]);
        char op = args[1].charAt(0);
        int b = Integer.parseInt(args[2]);
        if (op == '+') System.out.println(a + " + " + b + " = " + (a + b));
    }
}
// java Calculator 2 + 3   →   2 + 3 = 5
```

> ⚠️ Lupa parse → `args[0] + args[1]` itu **nyambung String**, bukan jumlah (ingat 4.4).
''',
}
