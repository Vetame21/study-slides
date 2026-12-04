r"""Chapter 8 lessons, written the way the "Learn Java fundamentals" tutor chat taught them (keys = English slide titles).
Markdown subset: ## heading, **bold**, `code`, ```code blocks```, - / 1. lists, > note, | tables (\| = a | in a cell) |, ---."""

ID = {
"8.1 Two-dimensional arrays": r'''
**Gambaran besarnya:** array 1D itu **daftar**. Array 2D itu **tabel**, ada baris dan kolom.

```
             kol 0  kol 1  kol 2
   baris 0  [  1      2      3  ]
   baris 1  [  4      5      6  ]
```

Satu kotak diambil pakai **dua index, selalu `[baris][kolom]`**:
```java
int[][] seats = new int[2][3];   // 2 baris, 3 kolom, semuanya 0
seats[1][2] = 7;                 // baris 1, kolom 2
```
Kayak kursi bioskop: sebut **baris** dulu, baru **nomor kursi**.

**Ide kuncinya:** array 2D itu sebenernya **array berisi baris**, dan tiap baris itu array 1D.
```
seats ──→ [ • , • ]
            ↓   ↓
     [0, 0, 0] [0, 0, 7]
```

| Kode | Artinya | Nilai |
|---|---|---|
| `seats.length` | jumlah **baris** | 2 |
| `seats[0].length` | jumlah **kolom** di baris 0 | 3 |
| total kotak | 2 × 3 | 6 |

```java
int[][] matrix = new int[10][10];    // deklarasi + bikin
int matrix2[][] = new int[10][10];   // boleh, tapi jarang
```

> ⚠️ `length` sendirian = **baris**. Mau kolom? Masuk ke satu baris dulu: `x[0].length`.
''',

"8.2 Initializers and indexes": r'''
**Singkatan dengan isi** (tiap `{...}` di dalam = satu baris):
```java
int[][] array = {
    {1, 2, 3},      // baris 0
    {4, 5, 6},      // baris 1
    {7, 8, 9},      // baris 2
    {10, 11, 12}    // baris 3
};
// array.length = 4, array[0].length = 3
```

Cara baca `array[1][2]`: **masuk baris 1** dulu (`{4, 5, 6}`), terus ambil **index 2** di baris itu → `6`.

## Hati-hati
- Singkatan `{...}` cuma jalan di baris **deklarasi**, sama kayak Bab 7
- Jangan taruh ukuran di tipe: `int[2][3] t` ❌
- Kotak pertama: `a[0][0]`. Kotak terakhir: `a[a.length - 1][a[0].length - 1]`
- `array[4][0]` → **ArrayIndexOutOfBoundsException**, gak ada baris 4

## Jebakan klasik: satu baris vs satu kolom
| Mau | Tulis | Yang tetap | Yang jalan |
|---|---|---|---|
| **satu baris** (baris 1) | `m[1][j]` | baris | `j` (kolom) |
| **satu kolom** (kolom 1) | `m[i][1]` | kolom | `i` (baris) |

Ingat: angka yang **tetap** itu yang lagi lu "kunci". Kalau yang dikunci angka **kedua**, berarti lu jalan turun di **satu kolom**.
''',

"8.2 Ragged arrays and null rows": r'''
Karena tiap baris itu **array sendiri**, panjang barisnya boleh **beda-beda**. Namanya **ragged array** (array bergerigi).

```java
int[][] t = new int[3][];        // 3 slot baris, SEMUANYA null
for (int i = 0; i < t.length; i++)
    t[i] = new int[i + 1];       // baris i dapet i + 1 kotak
```
```
t ──→ [ • , • , • ]
        ↓   ↓   ↓
      [0] [0,0] [0,0,0]
```

## Ukuran mana yang boleh dikosongin
| Kode | |
|---|---|
| `new int[3][]` | ✅ ukuran **belakang** boleh kosong |
| `new int[][3]` | ❌ ukuran depan harus ada |

## 2 error yang beda
| Kode | Error | Kenapa |
|---|---|---|
| `r[0][0]` dengan `r = new int[3][]` | **NullPointerException** | barisnya **belum dibikin** (`null`) |
| `x[5][0]` di array 3 baris | **ArrayIndexOutOfBoundsException** | baris 5 **gak ada** |

> ⚠️ Baris yang belum dibikin itu **`null`**, bukan `0`. Yang bernilai 0 itu **kotak** di dalam baris yang udah dibikin. Mirip array of object di Bab 9: `new Circle[3]` juga isinya null semua.
''',

"8.3 Processing with nested loops": r'''
**Gambaran besarnya:** satu loop buat baris, dan loop lain **di dalamnya** buat kolom. Ini loop bersarang yang sama kayak di Bab 5.

```java
for (int row = 0; row < m.length; row++) {              // tiap baris
    for (int col = 0; col < m[row].length; col++) {     // tiap kotak di baris itu
        System.out.print(m[row][col] + " ");
    }
    System.out.println();                                // baris baru
}
```
Pakai `m[row].length` di loop dalam, biar ragged array juga jalan.

## Pola-pola yang sering keluar
| Mau | Caranya |
|---|---|
| jumlah **semua** | `total += m[row][col];` di dalam dua loop |
| jumlah **tiap kolom** | **tuker loop-nya**: kolom di luar, baris di dalam |
| **satu baris** (baris 1) | `m[1][j]` → baris tetap, `j` jalan |
| **satu kolom** (kolom 1) | `m[i][1]` → kolom tetap, `i` jalan ⚠️ |
| **diagonal utama** | `m[i][i]` → (0,0), (1,1), (2,2) |
| **anti-diagonal** (n × n) | `m[i][n - 1 - i]` |

## Jebakan "satu kolom vs semuanya"
```java
int[][] m = { {1, 2, 3},
              {4, 5, 6} };
int total = 0;
for (int row = 0; row < m.length; row++)
    total += m[row][0];          // cuma kolom 0!
System.out.println(total);       // 1 + 4 = 5
```
Cuma **satu** loop, kolomnya **dikunci** di 0. Tulis kotaknya satu-satu: `m[0][0]` = 1, `m[1][0]` = 4.

## foreach di 2D
```java
for (int[] row : m)          // row = satu BARIS utuh (array asli, bukan copy)
    for (int v : row)        // v = copy nilai kotaknya
        total += v;
```
''',

"8.4 Passing 2D arrays, rows are references": r'''
**Gambaran besarnya:** sama kayak Bab 7. Method dapet **copy alamat**, bukan copy tabelnya.
```java
public static void zero(int[][] m) {
    m[0][0] = 0;          // tabel punya pemanggil ikut berubah
}
```

## Ngebalikin array 2D
```java
public static int[][] make() {
    return new int[][]{ {1, 2}, {3, 4} };   // ✅
    // return { {1, 2}, {3, 4} };           ❌ singkatan cuma pas deklarasi
}
```

## ⚠️ Baris juga reference (penting buat ujian)
```java
int[][] a = { {1, 2}, {3, 4} };
int[] r = a[0];      // r dan a[0] itu baris yang SAMA
r[1] = 50;           // a[0][1] sekarang 50
```
Method yang nerima `int[]` juga bisa dikasih satu baris: `sum(values[row])`.

## `clone()` di array 2D itu **dangkal** (shallow)
Yang dicopy cuma **daftar alamat baris** di luar. Barisnya **dipakai bareng**:
```
a ──► [ • , • ]          c ──► [ • , • ]
        │   └──────┬──────────────┘   │
        │          ▼                  │
        └──► {1, 2}   {3, 4} ◄────────┘
```
| Kode | Ngaruh ke `a`? |
|---|---|
| `c[0][0] = 7;` | ✅ ya, barisnya sama |
| `c[0] = new int[]{8, 8};` | ❌ cuma `c` yang dapet baris baru |

## Nuker baris
```java
int[] t = m[0]; m[0] = m[1]; m[1] = t;   // yang ditukar cuma alamat barisnya
```
''',

"8.5 Applications: grading, closest pair, Sudoku": r'''
Contoh-contoh ini gak nambah syntax baru. Yang dilatih: **milih bentuk tabel buat data beneran**.

## Nilai ujian
- `char[][] answers`: **baris = mahasiswa**, **kolom = soal**
- `char[] keys`: kunci jawaban tiap soal
```java
for (int i = 0; i < answers.length; i++) {      // tiap mahasiswa
    int correct = 0;                            // reset DI DALAM loop mahasiswa
    for (int j = 0; j < answers[i].length; j++)  // tiap soal
        if (answers[i][j] == keys[j]) correct++;
    System.out.println("Student " + i + ": " + correct);
}
```
> ⚠️ `correct = 0` harus **di dalam** loop mahasiswa, biar tiap mahasiswa mulai dari 0.

## Pasangan titik terdekat
- `double[][] points`: **tiap baris satu titik** `{x, y}`
- Cek semua pasangan pakai `j = i + 1`, biar gak ada pasangan yang dicek dua kali
- Simpan jarak terkecil sejauh ini, kayak nyari minimum di 1D. Totalnya **O(n²)**.

## Cek Sudoku
`int[9][9]`. Tiap **baris**, tiap **kolom**, dan tiap **kotak 3×3** harus punya 1–9 tepat sekali: **27 grup**.

Pojok kiri atas kotak `k` (0–8) pakai trik `/` dan `%` kayak kartu di Bab 7:
```
 kotak 0 | kotak 1 | kotak 2
 kotak 3 | kotak 4 | kotak 5
 kotak 6 | kotak 7 | kotak 8
```
| | Rumus | Kotak 5 |
|---|---|---|
| baris | `(k / 3) * 3` | `(5/3)*3 = 3` |
| kolom | `(k % 3) * 3` | `(5%3)*3 = 6` |

Kotak 5 mulai di `[3][6]`.
''',

"8.8 Three and more dimensions": r'''
**Gambaran besarnya:** tambah satu `[]` lagi, jadinya array 3D = **daftar tabel**.

Kayak **gedung**: lantai (tabel) → baris → kolom.
```java
double[][][] x = new double[4][5][6];
x.length          // 4  → jumlah tabel
x[0].length       // 5  → baris di tiap tabel
x[0][0].length    // 6  → kolom di tiap baris
// total = 4 × 5 × 6 = 120 kotak
```

## Contoh nyata dari slide
- `double[10][24][2]` → **hari**, **jam**, terus **suhu atau kelembapan**
- `scores[mahasiswa][ujian][bagian]` → total satu mahasiswa = jumlah semua ujian dan semua bagian

## Initializer = 3 lapis `{ }`
```java
int[][][] data = { { {1, 2}, {3, 4} },      // tabel 0
                   { {5, 6}, {7, 8} } };    // tabel 1
data[1][0][0]     // 5
```
Baca index dari **kiri ke kanan**: tabel → baris → kolom. Masuk satu lapis per index.

## Hati-hati
- `data[0]` itu **satu tabel 2D utuh**, jadi bisa dikirim ke method yang nerima `int[][]`
- Yang boleh dikosongin cuma ukuran **belakang**: `new int[2][2][]` ✅
- Tipe 3D tapi cuma 2 lapis `{ }` → compile error
''',
}
