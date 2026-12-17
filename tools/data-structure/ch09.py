"""Chapter 9. Searching. Follows the teacher's PPT chapter9.ppt (page numbers = PPT slide numbers)."""
from dslib import S, D, Q, F, O, table_svg

CHAPTER = ("9. Searching and Hashing", "9. Pencarian dan Hashing")
QUIZ_CHAPTER = ("Chapter 9. Searching and Hashing", "Bab 9. Pencarian dan Hashing")


def figures():
    # PPT p. 56: h(K) = K % 10, linear probing, insert 12, 20, 18, 28, 39, 21, 8
    table_svg("hash-ppt-56", [20, 39, 12, 21, 8, "", "", "", 18, 28])
    # PPT p. 62: after deleting 20 with a tombstone
    table_svg("hash-ppt-62", ["T", 39, 12, 21, 8, "", "", "", 18, 28], mark=(0,))


SLIDES = [
    D("WHAT", ("The Search Problem", "Masalah Pencarian"),
      ("Given a key K, find the record whose key is K. Found = successful search; doesn't exist = unsuccessful. (pp. 2–4)",
       "Diberi key K, cari record dengan key K. Ketemu = pencarian berhasil; tidak ada = pencarian gagal. (hlm. 2–4)"),
      ("Searching a name in your phone contacts.", "Mencari nama di kontak HP-mu."),
      ("Records (2024001, Alice), (2024002, Bob). Search 2024002 → Bob: successful. Search 2024009 → nothing: unsuccessful.",
       "Record (2024001, Alice), (2024002, Bob). Cari 2024002 → Bob: berhasil. Cari 2024009 → tidak ada: gagal."),
      ("An unsuccessful search is often the expensive one: you must check everything, or everything up to where the key "
       "would be, before you can say it is not there. This chapter searches lists (sorted arrays, self-organizing lists, "
       "sets, hashing); chapter 10 uses tree indexes.",
       "Pencarian gagal sering justru yang mahal: kamu harus memeriksa semua, atau semua sampai tempat key itu seharusnya "
       "berada, sebelum bisa bilang tidak ada. Bab ini mencari di list (array terurut, self-organizing list, set, hashing); "
       "bab 10 memakai index pohon."),
      (("What is an unsuccessful search?", "No record with key K is found, and none exists."),
       ("Apa itu pencarian yang gagal?", "Tidak ada record dengan key K yang ditemukan, dan memang tidak ada."))),
    D("HOW", ("Binary Search and Dictionary Search", "Binary Search dan Dictionary Search"),
      ("In a sorted array, check the middle and throw away the half that cannot contain K: Θ(log n). (pp. 6–8)",
       "Di array terurut, periksa bagian tengah dan buang separuh yang tidak mungkin berisi K: Θ(log n). (hlm. 6–8)"),
      ("The 'guess my number from 1 to 100' game: always guess the middle.",
       "Permainan 'tebak angka 1 sampai 100': selalu tebak angka tengah."),
      ("[10, 20, 30, 40, 50, 60, 70], search 60 with the slide code: l = −1, r = 7 → i = 3 (40), 60 > 40 → l = 3; "
       "i = 5 (60) → found after 2 checks.",
       "[10, 20, 30, 40, 50, 60, 70], cari 60 dengan kode slide: l = −1, r = 7 → i = 3 (40), 60 > 40 → l = 3; "
       "i = 5 (60) → ketemu setelah 2 pemeriksaan."),
      ("Each check halves the range, n → n/2 → … → 1, which takes log₂ n steps: about 20 checks for a million elements. "
       "Sequential search needs Θ(n). Dictionary search guesses even smarter from the key distribution, like opening a "
       "dictionary near the end for 'S'.",
       "Setiap pemeriksaan membagi dua rentang, n → n/2 → … → 1, butuh log₂ n langkah: sekitar 20 pemeriksaan untuk sejuta "
       "elemen. Sequential search butuh Θ(n). Dictionary search menebak lebih pintar dari distribusi key, seperti membuka "
       "kamus dekat akhir untuk 'S'."),
      (("What does the slide's binary() return when K is missing?", "n."),
       ("binary() di slide mengembalikan apa kalau K tidak ada?", "n.")),
      code="int binary(int array[], int n, int K) {\n  int l = -1, r = n;          // l, r are beyond array bounds\n"
           "  while (l+1 != r) {          // stop when l, r meet\n    int i = (l+r)/2;          // check middle\n"
           "    if (K < array[i]) r = i;  // left half\n    if (K == array[i]) return i;\n"
           "    if (K > array[i]) l = i;  // right half\n  }\n  return n;                   // not in array\n}"),
    D("WHAT", ("Self-Organizing Lists", "Self-Organizing List"),
      ("Keep the most used records at the front, so a sequential search usually stops early. (pp. 10–12)",
       "Taruh record yang paling sering dipakai di depan, supaya sequential search biasanya berhenti lebih awal. (hlm. 10–12)"),
      ("The apps you use most are on your phone's first home screen.",
       "Aplikasi yang paling sering kamu pakai ada di layar utama pertama HP-mu."),
      ("Access probabilities A 0.5, B 0.3, C 0.2. Order A, B, C: cost 1·0.5 + 2·0.3 + 3·0.2 = 1.7 comparisons. "
       "Order C, B, A: 3·0.5 + 2·0.3 + 1·0.2 = 2.3.",
       "Peluang akses A 0,5, B 0,3, C 0,2. Urutan A, B, C: biaya 1·0,5 + 2·0,3 + 3·0,2 = 1,7 perbandingan. "
       "Urutan C, B, A: 3·0,5 + 2·0,3 + 1·0,2 = 2,3."),
      ("The expected cost weights each position by how often that record is used. We do not know the probabilities in "
       "advance, so the list learns them as it goes, using a heuristic after every access.",
       "Biaya yang diharapkan memberi bobot setiap posisi menurut seberapa sering record itu dipakai. Kita tidak tahu "
       "peluangnya sebelumnya, jadi list mempelajarinya sambil jalan, dengan heuristik setelah setiap akses."),
      (("Where should frequently accessed records be?", "At the front of the list."),
       ("Record yang sering diakses sebaiknya di mana?", "Di depan list.")),
      formula=["C_n = 1p_1 + 2p_2 + \\cdots + np_n"]),
    D("HOW", ("Count, Move-to-Front, Transpose", "Count, Move-to-Front, Transpose"),
      ("Count: order by access count. Move-to-front: the found record jumps to the front. Transpose: it swaps one place "
       "forward. (pp. 13–17)",
       "Count: urutkan menurut jumlah akses. Move-to-front: record yang ditemukan lompat ke depan. Transpose: maju satu "
       "tempat. (hlm. 13–17)"),
      ("Move-to-front is the 'recently used' list in an app. Transpose is a football league table where a winning team "
       "climbs one place.",
       "Move-to-front seperti daftar 'baru dipakai' di aplikasi. Transpose seperti klasemen liga di mana tim yang menang "
       "naik satu peringkat."),
      ("ABCDEFGH, access F, then D. Move-to-front: FABCDEGH → DFABCEGH. Transpose: ABCDFEGH → ABDCFEGH. For the slide's "
       "12 accesses FDFGEGFADFGE the end results are Count FGDEABCH, MTF EGFDABCH, Transpose ABFDGECH.",
       "ABCDEFGH, akses F, lalu D. Move-to-front: FABCDEGH → DFABCEGH. Transpose: ABCDFEGH → ABDCFEGH. Untuk 12 akses "
       "slide FDFGEGFADFGE, hasil akhirnya Count FGDEABCH, MTF EGFDABCH, Transpose ABFDGECH."),
      ("Move-to-front adapts fast, but one rare access jumps all the way to the front. Transpose adapts slowly but is "
       "steady. Count is the most accurate but needs a counter per record. Comparisons for one access = the record's "
       "position before the change (the first F costs 6).",
       "Move-to-front cepat beradaptasi, tapi satu akses langka langsung lompat ke paling depan. Transpose lambat "
       "beradaptasi tapi stabil. Count paling akurat tapi butuh penghitung per record. Perbandingan untuk satu akses = "
       "posisi record sebelum diubah (F pertama butuh 6)."),
      (("ABCDEFGH, access F with move-to-front. New list?", "FABCDEGH."),
       ("ABCDEFGH, akses F dengan move-to-front. List barunya?", "FABCDEGH."))),
    D("HOW", ("Sets as Bit Vectors", "Set sebagai Bit Vector"),
      ("For keys in a small range, store a set as a row of bits: bit i = 1 means i is in the set. (pp. 19–20)",
       "Untuk key dalam rentang kecil, simpan set sebagai deretan bit: bit i = 1 berarti i ada di set. (hlm. 19–20)"),
      ("An attendance checklist: one box per student, ticked or not.",
       "Daftar hadir: satu kotak per siswa, dicentang atau tidak."),
      ("Numbers 0–15. Primes: 0011010100010100. Odd: 0101010101010101. AND: 0001010100010100 = {3, 5, 7, 11, 13}, "
       "the odd primes.",
       "Angka 0–15. Prima: 0011010100010100. Ganjil: 0101010101010101. AND: 0001010100010100 = {3, 5, 7, 11, 13}, "
       "bilangan prima ganjil."),
      ("Checking membership is reading one bit: O(1). The CPU does AND / OR on 32 or 64 bits at once, so union (OR) "
       "and intersection (AND) are extremely fast.",
       "Cek keanggotaan cukup membaca satu bit: O(1). CPU melakukan AND / OR pada 32 atau 64 bit sekaligus, jadi union "
       "(OR) dan irisan (AND) sangat cepat."),
      (("Which bitwise operation gives the intersection?", "AND."), ("Operasi bitwise mana yang memberi irisan?", "AND."))),
    D("WHAT", ("Hashing and Hash Functions", "Hashing dan Fungsi Hash"),
      ("A hash function turns a key straight into a table slot, Addr = h(K), so there is no searching. (pp. 22–26)",
       "Fungsi hash mengubah key langsung menjadi slot tabel, Addr = h(K), jadi tidak perlu mencari. (hlm. 22–26)"),
      ("A coat check: your ticket number tells the attendant exactly which hook your coat is on.",
       "Penitipan jaket: nomor tiketmu memberi tahu petugas tepatnya di gantungan mana jaketmu."),
      ("About 100 students with IDs 0–16383. h(K) = K would need 16384 slots. h(K) = K % 128 needs only 128: ID 2024 → "
       "slot 2024 % 128 = 104.",
       "Sekitar 100 siswa dengan ID 0–16383. h(K) = K butuh 16384 slot. h(K) = K % 128 hanya butuh 128: ID 2024 → "
       "slot 2024 % 128 = 104."),
      ("Two rules. It MUST return a slot in 0 … M − 1. It SHOULD spread the keys evenly; if they pile up in a few "
       "slots, we are back to slow searching.",
       "Dua aturan. HARUS mengembalikan slot di 0 … M − 1. SEBAIKNYA menyebar key secara merata; kalau menumpuk di "
       "beberapa slot, kita kembali ke pencarian yang lambat."),
      (("What must a hash function always do?", "Return a slot inside the table, 0…M−1."),
       ("Apa yang harus selalu dilakukan fungsi hash?", "Mengembalikan slot di dalam tabel, 0…M−1."))),
    D("HOW", ("Hash Functions for Integers and Strings", "Fungsi Hash untuk Integer dan String"),
      ("Modulo, mid-square, string sum and sfold all turn a key into a slot. A good one uses all of the key. (pp. 27–33)",
       "Modulo, mid-square, jumlah string, dan sfold semuanya mengubah key jadi slot. Yang bagus memakai seluruh bagian "
       "key. (hlm. 27–33)"),
      ("Grouping people only by the last digit of their phone number: millions of people share each group.",
       "Mengelompokkan orang hanya dari digit terakhir nomor HP: jutaan orang berbagi satu kelompok."),
      ("M = 16: 3 = 0000 0011 and 19 = 0001 0011 → both slot 3, because only the last 4 bits count. Mid-square: "
       "3² = 9 and 19² = 361, whose middle bits differ. sfold, M = 101: h(\"aaaabbbb\") = 3,284,386,755 % 101 = 75.",
       "M = 16: 3 = 0000 0011 dan 19 = 0001 0011 → keduanya slot 3, karena hanya 4 bit terakhir yang dihitung. "
       "Mid-square: 3² = 9 dan 19² = 361, bit tengahnya beda. sfold, M = 101: h(\"aaaabbbb\") = 3.284.386.755 % 101 = 75."),
      ("If a hash ignores part of the key, keys that differ only in that part always collide. Summing the letters of ten "
       "capitals only gives 650–900, so a 1000-slot table uses a quarter of its slots. sfold adds 4 characters at a time "
       "as one big number, so the sums are huge and spread over all slots.",
       "Kalau fungsi hash mengabaikan sebagian key, key yang hanya beda di bagian itu selalu bertabrakan. Menjumlah huruf "
       "sepuluh huruf kapital hanya menghasilkan 650–900, jadi tabel 1000 slot cuma memakai seperempatnya. sfold "
       "menjumlahkan 4 karakter sekaligus sebagai satu angka besar, jadi jumlahnya besar dan tersebar ke semua slot."),
      (("With h(K) = K % 16, do 3 and 19 collide?", "Yes, both give 3."),
       ("Dengan h(K) = K % 16, apakah 3 dan 19 bertabrakan?", "Ya, keduanya 3."))),
    D("WHAT", ("Collisions: Open vs Closed Hashing", "Tabrakan: Open vs Closed Hashing"),
      ("A collision is two keys with the same slot. Open hashing keeps a list per slot; closed hashing finds another "
       "slot inside the table. (pp. 35–42)",
       "Tabrakan adalah dua key dengan slot yang sama. Open hashing menyimpan list per slot; closed hashing mencari slot "
       "lain di dalam tabel. (hlm. 35–42)"),
      ("Open hashing: several cars queue at the same parking spot. Closed hashing: your spot is taken, so you look for "
       "another free spot.",
       "Open hashing: beberapa mobil antre di satu tempat parkir yang sama. Closed hashing: tempatmu sudah terisi, jadi "
       "kamu mencari tempat lain yang kosong."),
      ("h(K) = K % 10, keys 12 and 22 → both slot 2. Open: slot 2 → [12, 22]. Closed: 22 has to go to another slot, "
       "for example slot 3.",
       "h(K) = K % 10, key 12 dan 22 → keduanya slot 2. Open: slot 2 → [12, 22]. Closed: 22 harus ke slot lain, "
       "misalnya slot 3."),
      ("There are many more possible keys than slots, so collisions cannot be avoided, only handled. Bucket hashing is "
       "in between: slots are grouped into buckets, and a full bucket sends the record to an overflow bucket.",
       "Kemungkinan key jauh lebih banyak dari slot, jadi tabrakan tidak bisa dihindari, hanya bisa ditangani. Bucket "
       "hashing ada di tengah: slot dikelompokkan jadi bucket, dan bucket yang penuh mengirim record ke bucket overflow."),
      (("Where does open hashing keep colliding records?", "In a list attached to the slot."),
       ("Open hashing menyimpan record yang bertabrakan di mana?", "Di list yang menempel pada slot itu."))),
    D("HOW", ("Probing and Linear Probing", "Probing dan Linear Probing"),
      ("Closed hashing tries Pos(i) = (h(K) + p(K, i)) % M; the home slot counts as probe 1. Linear probing: p = i, "
       "the next slot, then the next. (pp. 44–47)",
       "Closed hashing mencoba Pos(i) = (h(K) + p(K, i)) % M; home slot dihitung sebagai probe ke-1. Linear probing: "
       "p = i, slot berikutnya, lalu berikutnya lagi. (hlm. 44–47)"),
      ("Your parking spot is taken, so you try the next spot, then the next.",
       "Tempat parkirmu terisi, jadi kamu coba tempat berikutnya, lalu berikutnya lagi."),
      ("M = 10, h(39) = 9 but slot 9 is full: try (9 + 1) % 10 = 0, then 1, until a slot is free.",
       "M = 10, h(39) = 9 tapi slot 9 penuh: coba (9 + 1) % 10 = 0, lalu 1, sampai ada slot kosong."),
      ("Primary clustering: full slots form runs. Any key landing anywhere in a run ends up at its end and makes it "
       "longer, so long runs grow faster and faster.",
       "Primary clustering: slot yang penuh membentuk deretan. Key yang mendarat di mana pun dalam deretan itu berakhir "
       "di ujungnya dan membuatnya makin panjang, jadi deretan panjang tumbuh makin cepat."),
      (("M = 10, h = 9, slot 9 is full. Next slot with linear probing?", "0 (wrap around)."),
       ("M = 10, h = 9, slot 9 penuh. Slot berikutnya dengan linear probing?", "0 (berputar).")),
      formula=["\\text{Pos}(i) = (h(K) + p(K, i)) \\bmod M"]),
    D("HOW", ("Better Probe Functions", "Fungsi Probe yang Lebih Baik"),
      ("Jump differently: i·c, i², a pseudo-random sequence, or double hashing i·h2(K). (pp. 48–54)",
       "Lompat dengan cara lain: i·c, i², urutan pseudo-random, atau double hashing i·h2(K). (hlm. 48–54)"),
      ("Instead of every driver checking the next spot, each driver has their own jumping pattern, so they don't all "
       "crowd into the same row.",
       "Daripada semua pengemudi mengecek tempat sebelahnya, setiap pengemudi punya pola lompatnya sendiri, jadi tidak "
       "semua berdesakan di baris yang sama."),
      ("M = 101, h = 30. Linear: 30, 31, 32, 33. Quadratic: 30, 31, 34, 39. Double hashing with h2 = 2: 30, 32, 34, 36; "
       "another key with h = 30 but h2 = 5: 30, 35, 40, 45.",
       "M = 101, h = 30. Linear: 30, 31, 32, 33. Quadratic: 30, 31, 34, 39. Double hashing dengan h2 = 2: 30, 32, 34, 36; "
       "key lain dengan h = 30 tapi h2 = 5: 30, 35, 40, 45."),
      ("i·c still links sequences together. i² and pseudo-random break up the runs (primary clustering), but two keys "
       "with the same home slot still follow the same path: secondary clustering. Double hashing gives each key its own "
       "step h2(K), which fixes both. A random sequence must be fixed in advance, or searching could not repeat it.",
       "i·c masih membuat urutan saling menyambung. i² dan pseudo-random memecah deretan (primary clustering), tapi dua key "
       "dengan home slot sama tetap mengikuti jalur yang sama: secondary clustering. Double hashing memberi setiap key "
       "langkahnya sendiri, h2(K), yang mengatasi keduanya. Urutan acak harus ditetapkan di awal, kalau tidak pencarian "
       "tidak bisa mengulanginya."),
      (("M = 101, h = 30, h2 = 2. First four probes with double hashing?", "30, 32, 34, 36."),
       ("M = 101, h = 30, h2 = 2. Empat probe pertama dengan double hashing?", "30, 32, 34, 36."))),
    D("HOW", ("Insert and Search Exercise", "Latihan Insert dan Search"),
      ("M = 10, h(K) = K % 10, linear probing: insert 12, 20, 18, 28, 39, 21, 8, then search them. (pp. 56–59)",
       "M = 10, h(K) = K % 10, linear probing: sisipkan 12, 20, 18, 28, 39, 21, 8, lalu cari semuanya. (hlm. 56–59)"),
      None,
      ("12 → 2; 20 → 0; 18 → 8; 28: 8 full → 9; 39: 9 full → 0 full → 1; 21: 1 full → 2 full → 3; 8: tries 8, 9, 0, "
       "1, 2, 3 and lands in 4. Probes per key: 1, 1, 1, 2, 3, 3, 7 → average 18/7 ≈ 2.57.",
       "12 → 2; 20 → 0; 18 → 8; 28: 8 penuh → 9; 39: 9 penuh → 0 penuh → 1; 21: 1 penuh → 2 penuh → 3; 8: mencoba 8, 9, "
       "0, 1, 2, 3 lalu masuk ke 4. Probe per key: 1, 1, 1, 2, 3, 3, 7 → rata-rata 18/7 ≈ 2,57."),
      ("A search follows the same probe sequence as the insert and stops at the key or at an empty slot. 8 alone needs "
       "7 probes because it landed behind a long run: primary clustering in action.",
       "Pencarian mengikuti urutan probe yang sama dengan insert dan berhenti di key itu atau di slot kosong. 8 sendiri "
       "butuh 7 probe karena mendarat di belakang deretan panjang: primary clustering secara nyata."),
      (("How many probes does searching 8 take?", "7 (slots 8, 9, 0, 1, 2, 3, 4)."),
       ("Mencari 8 butuh berapa probe?", "7 (slot 8, 9, 0, 1, 2, 3, 4).")),
      images=[("hash-ppt-56.svg", ("The table after the 7 insertions (PPT p. 56).", "Tabel setelah 7 penyisipan (PPT hlm. 56)."))]),
    D("HOW", ("Deletion and Tombstones", "Penghapusan dan Tombstone"),
      ("Deleting leaves a tombstone: searches pass over it, but new inserts may reuse the slot. (pp. 60–65)",
       "Menghapus meninggalkan tombstone: pencarian melewatinya, tapi insert baru boleh memakai slot itu. (hlm. 60–65)"),
      ("A sign on a seat saying 'someone sat here before, now free'. People looking for a friend keep walking; a "
       "newcomer may sit down.",
       "Tanda di kursi bertuliskan 'tadi ada yang duduk, sekarang kosong'. Orang yang mencari temannya terus berjalan; "
       "orang baru boleh duduk."),
      ("Delete 20 from slot 0 in the table above. Search 8 (home 8): 8 holds 18, 9 holds 28, 0 is a tombstone → keep "
       "going, 1, 2, 3, then 4 → found. If slot 0 were simply empty, the search would stop there and wrongly say 8 is "
       "missing.",
       "Hapus 20 dari slot 0 di tabel tadi. Cari 8 (home 8): slot 8 berisi 18, 9 berisi 28, 0 tombstone → lanjut, 1, 2, "
       "3, lalu 4 → ketemu. Kalau slot 0 cuma dikosongkan, pencarian berhenti di sana dan salah bilang 8 tidak ada."),
      ("Tombstones make search paths longer, so tables are reorganized or rehashed now and then. The load factor "
       "α = N/M measures how full the table is; once α passes about 0.5, the expected number of probes rises sharply.",
       "Tombstone memperpanjang jalur pencarian, jadi tabel sesekali ditata ulang atau di-rehash. Load factor α = N/M "
       "mengukur seberapa penuh tabel; begitu α melewati sekitar 0,5, jumlah probe yang diharapkan naik tajam."),
      (("Does a tombstone stop a search?", "No, the search goes past it."),
       ("Apakah tombstone menghentikan pencarian?", "Tidak, pencarian melewatinya.")),
      images=[("hash-ppt-62.svg", ("Slot 0 holds a tombstone T after deleting 20 (PPT p. 62).",
                                   "Slot 0 berisi tombstone T setelah 20 dihapus (PPT hlm. 62)."))]),
    S("REMEMBER", ("Chapter 9 Cheat Sheet", "Ringkasan Bab 9"),
      ("Binary search Θ(log n) on sorted arrays.\nSelf-organizing: count, move-to-front, transpose.\nSets: bit vector, "
       "OR = union, AND = intersection.\nPos(i) = (h(K) + p(K,i)) % M; home slot = probe 1.\nLinear i → primary "
       "clustering; i², random → secondary clustering; double hashing i·h2(K).\nDelete with tombstones. α = N/M.",
       "Binary search Θ(log n) di array terurut.\nSelf-organizing: count, move-to-front, transpose.\nSet: bit vector, "
       "OR = union, AND = irisan.\nPos(i) = (h(K) + p(K,i)) % M; home slot = probe 1.\nLinear i → primary clustering; "
       "i², acak → secondary clustering; double hashing i·h2(K).\nHapus dengan tombstone. α = N/M."),
      (("Which probing removes secondary clustering?", "Double hashing."),
       ("Probing mana yang menghilangkan secondary clustering?", "Double hashing."))),
]

QUIZ = [
    Q("p. 14", ("Start ABCDEFGH, accesses FDFGEGFADFGE, move-to-front heuristic. What is the final list?",
                "Awal ABCDEFGH, akses FDFGEGFADFGE, heuristik move-to-front. Bagaimana list akhirnya?"),
      ["FGDEABCH", "EGFDABCH", "ABFDGECH", "GFEDABCH"], 1,
      ("FGDEABCH is the count result and ABFDGECH the transpose result.", "FGDEABCH adalah hasil count dan ABFDGECH hasil transpose.")),
    F("p. 17", ("ABCDEFGH with the transpose heuristic: access F once. Write the new list.",
                "ABCDEFGH dengan heuristik transpose: akses F sekali. Tulis list barunya."),
      ["ABCDFEGH"], ("F swaps with the record before it, E.", "F ditukar dengan record sebelumnya, E.")),
    Q("p. 20", ("Sets of 0–15 as bit vectors. How do you compute 'prime AND odd'?",
                "Set 0–15 sebagai bit vector. Bagaimana menghitung 'prima DAN ganjil'?"),
      [("Bitwise OR", "OR bitwise"), ("Bitwise AND", "AND bitwise"), ("Bitwise XOR", "XOR bitwise"), ("Add them", "Dijumlahkan")], 1,
      ("Intersection = AND; union = OR.", "Irisan = AND; union = OR.")),
    Q("p. 27", ("h(K) = K % 16. Why is this a weak hash function?", "h(K) = K % 16. Kenapa fungsi hash ini lemah?"),
      [("It can return 16", "Bisa mengembalikan 16"), ("It only depends on the lowest 4 bits of the key", "Hanya bergantung pada 4 bit terbawah key"),
       ("It is too slow", "Terlalu lambat"), ("It needs a string key", "Butuh key string")], 1,
      ("Keys that differ only in higher bits (3 and 19) always collide.", "Key yang hanya beda di bit atas (3 dan 19) selalu bertabrakan.")),
    F("p. 56", ("M = 10, h(K) = K % 10, linear probing. Insert 12, 20, 18, 28, 39, 21, 8. In which slot is 8?",
                "M = 10, h(K) = K % 10, linear probing. Sisipkan 12, 20, 18, 28, 39, 21, 8. 8 ada di slot berapa?"),
      ["4"], ("8 tries 8 (18), 9 (28), 0 (20), 1 (39), 2 (12), 3 (21), then 4 is empty.", "8 mencoba 8 (18), 9 (28), 0 (20), 1 (39), 2 (12), 3 (21), lalu 4 kosong.")),
    F("p. 58", ("Same table. What is the average number of comparisons for a successful search? (write a fraction)",
                "Tabel yang sama. Berapa rata-rata perbandingan untuk pencarian yang berhasil? (tulis pecahan)"),
      ["18/7"], ("12:1, 20:1, 18:1, 28:2, 39:3, 21:3, 8:7 → 18 comparisons for 7 keys.", "12:1, 20:1, 18:1, 28:2, 39:3, 21:3, 8:7 → 18 perbandingan untuk 7 key.")),
    Q("p. 49", ("M = 101, quadratic probing p(K,i) = i², h(K) = 29. What are the first four slots tried?",
                "M = 101, quadratic probing p(K,i) = i², h(K) = 29. Empat slot pertama yang dicoba?"),
      ["29, 30, 31, 32", "29, 30, 33, 38", "29, 31, 35, 41", "29, 30, 34, 39"], 1, ("29 + 0, 1, 4, 9.", "29 + 0, 1, 4, 9.")),
    Q("p. 53", ("Two keys with the same home slot follow the same probe sequence. What is this called?",
                "Dua key dengan home slot sama mengikuti urutan probe yang sama. Disebut apa?"),
      ["Primary clustering", "Secondary clustering", ("A tombstone", "Tombstone"), ("Overflow", "Overflow")], 1,
      ("Double hashing p = i·h2(K) avoids it, because h2 differs between the keys.", "Double hashing p = i·h2(K) menghindarinya, karena h2 berbeda antar key.")),
    Q("p. 54", ("M = 101, double hashing, h(k) = 28, h2(k) = 5. Which probe sequence?",
                "M = 101, double hashing, h(k) = 28, h2(k) = 5. Urutan probe-nya?"),
      ["28, 29, 30, 31", "28, 33, 38, 43", "28, 30, 32, 34", "28, 29, 32, 37"], 1, ("Pos(i) = 28 + 5i.", "Pos(i) = 28 + 5i.")),
    Q("p. 62", ("Why is a deleted slot marked with a tombstone instead of being emptied?",
                "Kenapa slot yang dihapus diberi tombstone, bukan dikosongkan?"),
      [("To save memory", "Menghemat memori"), ("So later searches do not stop early at that slot", "Agar pencarian berikutnya tidak berhenti terlalu cepat di slot itu"),
       ("So the slot can never be reused", "Agar slot tidak bisa dipakai lagi"), ("To make insert faster", "Agar insert lebih cepat")], 1,
      ("An empty slot ends a search; a tombstone does not. Insertions may still reuse it.", "Slot kosong menghentikan pencarian; tombstone tidak. Penyisipan tetap boleh memakainya.")),
    O("p. 65", ("Define the load factor α and say what happens to closed hashing as α approaches 1.",
                "Definisikan load factor α dan jelaskan apa yang terjadi pada closed hashing saat α mendekati 1."),
      ("α = N/M (records in the table / number of slots). As α → 1, probe sequences get long and the expected number "
       "of accesses grows sharply, so keep α around 0.5 or below.",
       "α = N/M (record di tabel / jumlah slot). Saat α → 1, urutan probe makin panjang dan jumlah akses yang "
       "diharapkan naik tajam, jadi jaga α sekitar 0,5 atau kurang.")),
]
