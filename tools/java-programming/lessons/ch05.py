r"""Chapter 5 lessons, written the way the "Learn Java fundamentals" tutor chat taught them (keys = English slide titles).
Markdown subset: ## heading, **bold**, `code`, ```code blocks```, - / 1. lists, > note, | tables (\| = a | in a cell) |, ---."""

ID = {
"5.1 The while loop": r'''
Misalnya lu harus nge-print `Welcome to Java!` **100 kali**. Bisa aja nulis `println` 100 baris, tapi lama dan berantakan. **Loop** bikin lu nulis **sekali**, terus Java yang ngulang.

> **Loop** = kode yang ngulang satu blok **terus-terusan, selama kondisinya true.**

```java
while (condition) {
    // body
}
```

## Cara Java ngejalaninnya
1. Cek kondisi.
2. Kalau **true**, jalanin body, terus **balik ke langkah 1**.
3. Kalau **false**, berhenti dan lanjut ke kode setelah `}`.

Kondisinya dicek **sebelum tiap putaran**, termasuk yang pertama. Jadi kalau dari awal udah false, body-nya jalan **0 kali**. Satu kali jalan body = satu **iterasi**.

## 3 bagian loop hitungan
Kalau lu bisa nemuin tiga ini, lu ngerti loop-nya:
1. **Awal**: `int count = 0;`
2. **Kondisi**: `count < 3`
3. **Update**: `count++;` (di dalam body)

Lupa update → kondisinya true selamanya → **infinite loop**.

Trace di tabel:
| `count` sebelum cek | `count < 3`? | ke-print |
|---|---|---|
| 0 | ✅ | Hi 0 |
| 1 | ✅ | Hi 1 |
| 2 | ✅ | Hi 2 |
| 3 | ❌ stop | |

> ⚠️ `<` vs `<=` dari 0: `count < 10` jalan **10** kali, `count <= 10` jalan **11** kali (off-by-one).

> ⚠️ `while (count++ < 10)` ngebandingin nilai **lama** dulu, baru nambah. Cek terakhir yang **gagal** juga tetap nambah 1. Catat nilai count di **tiap cek**, termasuk yang gagal.
''',

"5.2 Sentinel values": r'''
Sejauh ini lu selalu tahu jumlah putarannya. Tapi kadang **gak tahu**. Misalnya: *"jumlahin angka terus sampai user ngetik 0."*

Nilai stop khusus itu (di sini `0`) namanya **sentinel**. Artinya "stop", dan dia **bukan data** (gak dijumlah, gak dihitung).

## Pola yang wajib inget
```java
int data = input.nextInt();      // 1. baca nilai PERTAMA sebelum loop
int sum = 0;
while (data != 0) {              // 2. berhenti pas sentinel muncul
    sum += data;                 // 3. pakai nilainya
    data = input.nextInt();      // 4. baca nilai BERIKUTNYA di AKHIR body
}
System.out.println("Sum is " + sum);
```
Input `3 5 0` → `Sum is 8`. Kalau input pertama udah `0`, loop jalan **0 kali**.

## 2 peringatan
- Lupa baca nilai berikutnya di akhir body → `data` gak pernah berubah → **infinite loop**
- Bikin `Scanner` **sekali, sebelum** loop. Jangan di dalam loop.

> ⚠️ Jangan pernah pakai `double` dengan `==` atau `!=` di kondisi loop:
```java
double item = 1;
while (item != 0) { item -= 0.1; }   // bisa gak pernah PAS 0 → gak berhenti
```

Input-nya banyak? Taruh di file: `java SentinelValue < input.txt` nyuapin isi file seolah-olah lu yang ngetik.
''',

"5.3 do-while: at least once": r'''
Sama kayak `while`, bedanya body jalan **duluan**, ngeceknya **belakangan**:
```java
do {
    System.out.println("Hello");
} while (condition);   // ← ; di sini WAJIB
```
Artinya body **selalu jalan minimal sekali**.

## Satu aturan yang wajib inget
| Loop | Ngecek kapan | Minimal jalan |
|---|---|---|
| `while` | **sebelum** body | **0** kali |
| `do-while` | **setelah** body | **1** kali |

```java
int count = 10;
do {
    System.out.println("Hello");
} while (count < 5);     // nge-print Hello 1×, terus cek 10 < 5 → false, stop
```

Dipakai buat **menu** ("tampilin menu, terus tanya lagi sampai user pilih Exit") atau "tanya password sampai bener": lu harus nanya **minimal sekali** sebelum bisa ngecek apa-apa.

## Jebakan: `;` setelah `while (...)` yang biasa
Di `do-while`, `;` itu wajib. Tapi di `while` biasa, `;` setelah kondisi itu **jadi body-nya** (body kosong):
```java
while (i < 10);   // ← body kosong, i gak pernah berubah → gak berhenti
{ i++; }          // ← blok ini BUKAN bagian loop
```
''',

"5.4 The for loop": r'''
Loop `for` itu **3 bagian yang udah lu kenal**, cuma ditulis di **satu baris**:
```java
for (int i = 0; i < 3; i++) {
    System.out.print(i + " ");    // 0 1 2
}
```

| Bagian | Versi `while` | Di `for` |
|---|---|---|
| awal | `int i = 0;` di atas loop | tempat ke-1 |
| kondisi | `while (i < 3)` | tempat ke-2 |
| update | `i++;` di akhir body | tempat ke-3 |

## Urutan jalannya
```
awal (SEKALI) → cek → body → update → cek → body → update → cek ✗ stop
```
Update jalan **setelah body**, sebelum cek berikutnya.

## Berapa kali jalan?
| Header | Jalan |
|---|---|
| `i = 0; i < n` | n kali |
| `i = 1; i <= n` | n kali |
| `i = 1; i < n` | n - 1 kali |

## Hal-hal lain
- `int i` yang dideklarasiin di header **cuma ada di dalam loop**. Dipakai setelah loop → compile error.
- Bagian mana aja boleh dikosongin. `for (;;)` = infinite loop, sama kayak `while (true)`.
- Kalau body juga ngubah `i`, i-nya loncat lebih jauh tiap putaran. Trace pelan-pelan.

## Jebakan: `;` di akhir baris `for`
```java
int i;
for (i = 0; i < 3; i++);          // ← ; ini SELURUH body-nya (kosong)
    System.out.println("Hi " + i); // ← bukan bagian loop, jalan SEKALI: Hi 3
```
''',

"5.5 Which loop to use?": r'''
Loop mana aja bisa ditulis ulang jadi loop lain. Dua ini sama persis:
```java
int i = 0;
while (i < 5) { body; i++; }

for (int i = 0; i < 5; i++) { body; }
```

Tapi di ujian, pilih yang **paling pas**:

| Loop | Pakai kalau... | Contoh |
|---|---|---|
| **`for`** | lu **tahu** berapa kali | "print 100 kali" |
| **`while`** | lu **gak tahu** berapa kali | "baca sampai user ngetik 0" |
| **`do-while`** | harus jalan **minimal sekali** | "tampilin menu dulu" |

Cara mikirnya: tanya diri lu sendiri, **"sebelum mulai, gw udah tahu jumlah putarannya belum?"** Kalau udah → `for`. Kalau belum → `while`. Kalau body harus jalan dulu sebelum bisa ngecek → `do-while`.

> ⚠️ Satu beda kecil yang suka keluar: `continue` di loop `for` **tetap ngejalanin update** (`i++`). Di loop `while`, kalau `i++`-nya ditulis **setelah** `continue`, update itu **kelewat**, dan loop-nya bisa gak berhenti.
''',

"5.6 Nested loops": r'''
**Aturan:** tiap **satu** putaran loop luar, loop dalam jalan **semua** putarannya.

```java
for (int i = 1; i <= 3; i++) {        // luar = baris
    for (int j = 1; j <= 4; j++) {    // dalam = kolom
        System.out.print("*");
    }
    System.out.println();             // baris baru setelah tiap baris
}
```
```
****
****
****
```

Bayangin **jam**: jarum menit (`j`) muter satu lingkaran penuh dulu, baru jarum jam (`i`) maju satu langkah.

## Ngitung total putaran loop dalam
Jumlahin putaran dalam **buat tiap nilai** loop luar:

| Loop dalam | Total |
|---|---|
| `j < 10` (selalu 10) dengan `i < 10` | 10 + 10 + ... = 10 × 10 = **100** |
| `j < i` (tergantung i) dengan `i < 4` | 0 + 1 + 2 + 3 = **6** (segitiga) |

Kalau batas loop dalam **pakai `i`**, jangan dikali. Bikin tabel kecil: tiap `i`, loop dalam jalan berapa kali, terus jumlahin.

> ⚠️ Loop dalam gak boleh deklarasi ulang `int i` milik loop luar (compile error). Pakai nama lain, biasanya `j`.
''',

"5.7 Numerical errors in loops": r'''
Lu udah tahu ini dari 5.2: `double` **gak persis**. Angka kayak `0.1` gak punya bentuk biner yang pas, jadi errornya **numpuk** tiap putaran.
```java
double sum = 0;
for (int i = 0; i < 10; i++) sum += 0.1;
System.out.println(sum);          // 0.9999999999999999, bukan 1.0!
System.out.println(sum == 1.0);   // false
```

## Aturannya
- Pakai **`int`** buat ngitung putaran loop, **jangan** `double`
- Butuh nilai desimal? Hitung dari int-nya: `double x = i * 0.1;`
- Jangan tes double pakai `==` / `!=`. Pakai `<`, atau toleransi: `Math.abs(a - b) < 1e-9`
- Ngejumlahin deret? Tambahin dari yang **paling kecil** dulu, presisinya lebih kejaga

## Loop A vs B
```java
for (double x = 0; x <= 0.3; x += 0.1) { ... }   // A
for (int i = 0; i <= 3; i++) { ... }              // B ✅
```
`A` **bisa** di-compile. Masalahnya `0.1 + 0.1 + 0.1` itu `0.30000000000000004`, sedikit **lebih gede** dari 0.3. Jadi `x <= 0.3` udah false **lebih cepat** dari yang lu kira. Loop `B` pakai int, selalu pas.

> ⚠️ Overflow int juga diem-diem (ingat Bab 2): `13!` udah gak muat di int. Pakai `long`.
''',

"5.8 Case studies: GCD and decimal → hex": r'''
Tiga contoh di buku. Yang penting: **pola** loop-nya.

## FPB (GCD)
Coba semua kandidat `k = 2, 3, ...` sampai angka yang lebih kecil. Simpan `k` **terakhir** yang ngebagi dua-duanya.
```java
int gcd = 1;
for (int k = 2; k <= n1 && k <= n2; k++) {
    if (n1 % k == 0 && n2 % k == 0) gcd = k;
}
```
Lu gak tahu kapan ketemu, jadi **cek semua**, dan simpan yang terakhir cocok.

## Desimal → hex
Bagi 16 terus-terusan sampai 0. **Sisa** tiap pembagian itu satu digit hex.
```java
String hex = "";
while (dec != 0) {
    int r = dec % 16;
    char ch = (r <= 9) ? (char)(r + '0') : (char)(r - 10 + 'A');
    hex = ch + hex;          // digit baru ditaruh di DEPAN
    dec = dec / 16;
}
```
Contoh `dec = 26`:
| `dec` | `dec % 16` | digit | `hex` |
|---|---|---|---|
| 26 | 10 | A | "A" |
| 1 | 1 | 1 | "1A" |
| 0 | | | stop |

Kenapa ditaruh di depan? Sisa pertama itu digit **paling kanan**. Jadi tiap digit baru masuk di sebelah **kiri**.

## Monte Carlo
Lempar titik acak ke persegi. Rasio yang jatuh di dalam lingkaran ≈ π/4, jadi `pi ≈ 4 × kena / percobaan`.
''',

"5.9 break and continue": r'''
- **`break`** = keluar dari loop **saat itu juga**
- **`continue`** = lewatin **sisa putaran ini**, lanjut ke putaran berikutnya

```java
for (int i = 1; i <= 5; i++) {
    if (i == 3) break;
    System.out.print(i + " ");
}
// 1 2        ← berhenti total di 3
```
```java
for (int i = 1; i <= 5; i++) {
    if (i == 3) continue;
    System.out.print(i + " ");
}
// 1 2 4 5    ← cuma 3 yang dilewatin
```

| | Analogi | Hasil di contoh |
|---|---|---|
| `break` | pulang dari pesta | `1 2` |
| `continue` | skip satu lagu di playlist | `1 2 4 5` |

## Habis `continue`, lompat ke mana?
- di **`for`** → ke **update** (`i++`), terus cek
- di **`while` / `do-while`** → langsung ke **cek**

Di loop bersarang, `break` dan `continue` cuma ngaruh ke loop **paling dalam** tempat dia berada.

> ⚠️ Jebakan infinite loop:
```java
int balance = 10;
while (true) {
    if (balance < 9) continue;   // balance = 1 → continue selamanya
    balance -= 9;
}
```
`continue` ngelewatin **satu-satunya baris** yang ngubah `balance`, jadi gak pernah keluar.
''',

"5.10 Primes: where does i stop?": r'''
**Bilangan prima** = lebih dari 1, cuma bisa dibagi 1 dan dirinya sendiri (2, 3, 5, 7, 11...).
Cara ngetes: coba semua pembagi dari 2 ke atas. Begitu ada yang ngebagi pas (`number % i == 0`), berarti **bukan** prima.

## Favorit ujian: nilai `i` setelah loop
Ada 2 cara loop berhenti, dan hasilnya **beda 1**:

| Keluar lewat... | `i++` terakhir |
|---|---|
| **`break`** | **gak jalan** (langsung keluar dari tengah body) |
| kondisi jadi **false** | **udah jalan** duluan sebelum cek |

```java
int number = 25, i;
boolean isPrime = true;

// Versi 1: break
for (i = 2; i < number; i++)
    if (number % i == 0) { isPrime = false; break; }
// i == 5   (berhenti tepat di pembaginya)

// Versi 2: && isPrime di kondisi
isPrime = true;
for (i = 2; i < number && isPrime; i++)
    if (number % i == 0) isPrime = false;
// i == 6   (i++ jalan dulu, baru cek gagal)
```

Cara ngerjain soalnya: trace **sampai ketemu pembagi pertama**, terus tanya: keluarnya lewat `break` atau lewat cek kondisi?
''',

"5.10 Palindromes": r'''
**Palindrom** = dibaca dari kiri atau kanan **sama**: "mom", "noon", "kasurrusak".

## Ide: dua jari
Taruh satu jari di **huruf pertama** (`low`), satu di **huruf terakhir** (`high`). Bandingin, terus **dua-duanya geser ke tengah**.
```java
String s = "level";
int low = 0, high = s.length() - 1;
boolean isPal = true;
while (low < high) {
    if (s.charAt(low) != s.charAt(high)) { isPal = false; break; }
    low++;
    high--;
}
```

Trace `"level"`:
| `low` | `high` | huruf | sama? |
|---|---|---|---|
| 0 | 4 | l / l | ✅ |
| 1 | 3 | e / e | ✅ |
| 2 | 2 | | `low < high` false → stop |

Hasilnya `true`.

- Cuma perlu ngecek **n/2 pasang**
- Kalau panjangnya ganjil, huruf **tengah** gak perlu dicek (cocok sama dirinya sendiri)
- Begitu ketemu satu pasang yang beda → langsung `break`, gak usah cek sisanya
''',
}
