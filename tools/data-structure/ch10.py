"""Chapter 10. Indexing. Follows the teacher's PPT chapter10.ppt (page numbers = PPT slide numbers)."""
from dslib import S, D, Q, F, O, tree_svg

CHAPTER = ("10. Indexing", "10. Indexing")
QUIZ_CHAPTER = ("Chapter 10. Indexing", "Bab 10. Indexing")


def figures():
    # 2-3 tree after inserting 10, 20, …, 120 (2024 Paper B, III.5)
    tree_svg("tt-exam-b", ("40 80", [("20", [("10", []), ("30", [])]), ("60", [("50", []), ("70", [])]),
                                      ("100", [("90", []), ("110 120", [])])]))
    # B+ tree of order 4 from PPT p. 59 (leaves hold at most 5 records)
    tree_svg("bplus-ppt-59", ("18 24 33", [("10 12 15", []), ("18 20 21", []), ("24 26 30", []), ("33 45 47", [])]))


SLIDES = [
    D("WHAT", ("Why Indexing?", "Kenapa Indexing?"),
      ("An index maps key values to record addresses, so we don't have to scan the whole disk. (pp. 2–4)",
       "Index memetakan nilai key ke alamat record, jadi kita tidak perlu memindai seluruh disk. (hlm. 2–4)"),
      ("The index at the back of a textbook: look up a word, get the page number.",
       "Indeks di belakang buku teks: cari satu kata, dapat nomor halamannya."),
      ("Student ID index: 2024002 → R2. Major index: Computer Science → R1, R3. Same records, two indexes for two "
       "search keys.",
       "Index Student ID: 2024002 → R2. Index jurusan: Computer Science → R1, R3. Record yang sama, dua index untuk dua "
       "key pencarian."),
      ("Records live on disk, and one disk read is about a million times slower than a memory access. An index lets "
       "you read a few blocks instead of all of them, and it should also support fast insert, delete and range queries.",
       "Record disimpan di disk, dan satu kali baca disk sekitar sejuta kali lebih lambat dari akses memori. Index "
       "membuatmu cukup membaca beberapa blok, bukan semuanya, dan harus mendukung insert, delete, dan range query yang cepat."),
      (("Can one table have several indexes?", "Yes, one per search key (e.g. ID, name, major)."),
       ("Apakah satu tabel bisa punya beberapa index?", "Ya, satu per key pencarian (misalnya ID, nama, jurusan)."))),
    D("HOW", ("Linear Index", "Linear Index"),
      ("A linear index is a sorted list of (key, pointer) pairs, searched with binary search. (pp. 6–8)",
       "Linear index adalah daftar pasangan (key, pointer) yang terurut, dicari dengan binary search. (hlm. 6–8)"),
      ("The index pages of a textbook, sorted alphabetically.", "Halaman indeks buku teks, urut abjad."),
      ("Index 10 → R7, 20 → R2, 35 → R9. Search 35: binary search → R9. Insert key 15: the entries 20 and 35 must "
       "shift one place to keep the order.",
       "Index 10 → R7, 20 → R2, 35 → R9. Cari 35: binary search → R9. Sisipkan key 15: entri 20 dan 35 harus digeser "
       "satu tempat agar tetap urut."),
      ("Searching is fast, but every insert or delete may shift the whole file: Θ(n). If the index is too big for "
       "memory, a second-level index stores the first key of each disk block of the index.",
       "Pencarian cepat, tapi setiap insert atau delete bisa menggeser seluruh file: Θ(n). Kalau index terlalu besar "
       "untuk memori, second-level index menyimpan key pertama dari setiap blok disk index itu."),
      (("Why is insertion into a linear index expensive?", "The sorted file may have to shift, Θ(n)."),
       ("Kenapa insert ke linear index mahal?", "File terurut mungkin harus digeser, Θ(n)."))),
    D("WHY", ("Why Not a BST?", "Kenapa Bukan BST?"),
      ("A balanced BST gives Θ(log n), but keeping it balanced after every insert costs too much. (pp. 10–11)",
       "BST yang seimbang memberi Θ(log n), tapi menjaganya tetap seimbang setelah setiap insert terlalu mahal. (hlm. 10–11)"),
      ("Rearranging the whole class seating plan every time one new student joins.",
       "Mengatur ulang seluruh denah tempat duduk kelas setiap kali ada satu siswa baru."),
      ("Insert the sorted keys 1, 2, 3, 4, 5 into a BST: you get a chain of height 5 instead of 3. Forcing it back into "
       "a complete shape after each insert would move many nodes.",
       "Sisipkan key terurut 1, 2, 3, 4, 5 ke BST: hasilnya rantai setinggi 5, bukan 3. Memaksanya kembali ke bentuk "
       "complete setiap selesai insert akan memindahkan banyak node."),
      ("We want a tree that stays balanced with only small, local fixes. That is exactly what the 2-3 tree and the "
       "B-tree do.",
       "Kita ingin pohon yang tetap seimbang hanya dengan perbaikan kecil dan lokal. Itulah yang dilakukan 2-3 tree dan B-tree."),
      (("What is the problem with BSTs as indexes?", "Keeping them balanced is expensive."),
       ("Apa masalah BST sebagai index?", "Menjaganya tetap seimbang itu mahal."))),
    D("WHAT", ("2-3 Tree Properties", "Sifat 2-3 Tree"),
      ("A node holds 1 or 2 keys and has 2 or 3 children. All leaves are on the same level. (pp. 13–15, 22)",
       "Satu node berisi 1 atau 2 key dan punya 2 atau 3 anak. Semua leaf ada di level yang sama. (hlm. 13–15, 22)"),
      ("A bookshelf where every shelf is filled to exactly the same depth.",
       "Rak buku di mana setiap rak terisi sampai kedalaman yang persis sama."),
      ("Node [23 30]: K < 23 → left child; 23 < K < 30 → center child; K > 30 → right child. Search 25 → center.",
       "Node [23 30]: K < 23 → anak kiri; 23 < K < 30 → anak tengah; K > 30 → anak kanan. Cari 25 → tengah."),
      ("All leaves on one level means the tree is always perfectly height balanced, so its height is at most log₂ n "
       "and search is Θ(log n), like a BST but without the bad chain case.",
       "Semua leaf di satu level berarti pohon selalu seimbang sempurna tingginya, jadi tingginya paling banyak log₂ n dan "
       "search Θ(log n), seperti BST tapi tanpa kasus rantai yang buruk."),
      (("A node has keys 23 and 30. Where do you look for 25?", "In the center child."),
       ("Node punya key 23 dan 30. Di mana mencari 25?", "Di anak center.")),
      code="template <class Elem>\nclass TTNode {          // 2-3 tree node\npublic:\n  Elem lkey, rkey;\n"
           "  TTNode *left, *center, *right;\n  bool isLeaf() { return left == NULL; }\n};"),
    D("HOW", ("2-3 Tree Insertion", "Penyisipan 2-3 Tree"),
      ("Insert into the right leaf. If it now has 3 keys, split it and send the middle key up. The tree only grows at "
       "the root. (pp. 16–20)",
       "Sisipkan ke leaf yang tepat. Kalau sekarang berisi 3 key, pecah (split) dan kirim key tengah ke atas. Pohon hanya "
       "tumbuh di root. (hlm. 16–20)"),
      ("A two-seat car gets a third passenger: it splits into two cars, and the person in the middle goes up to report "
       "to the boss.",
       "Mobil dua kursi kedatangan penumpang ketiga: mobilnya pecah jadi dua, dan orang yang di tengah naik melapor ke atasan."),
      ("Insert 10, 20 → leaf [10 20]. Insert 30 → [10 20 30] is too full → split into [10] and [30], 20 goes up as the "
       "new root. Insert 40 → [30 40]. Insert 50 → [30 40 50] splits → 40 goes up → root [20 40], leaves [10] [30] [50].",
       "Sisipkan 10, 20 → leaf [10 20]. Sisipkan 30 → [10 20 30] terlalu penuh → pecah jadi [10] dan [30], 20 naik jadi "
       "root baru. Sisipkan 40 → [30 40]. Sisipkan 50 → [30 40 50] pecah → 40 naik → root [20 40], leaf [10] [30] [50]."),
      ("A split only pushes a key upward. If the parent is full too, it splits the same way (continuous split). A new "
       "level appears only when the root splits, so all leaves stay on the same level forever: balance comes for free. "
       "Θ(log n).",
       "Split hanya mendorong key ke atas. Kalau parent juga penuh, ia pecah dengan cara sama (continuous split). Level "
       "baru hanya muncul saat root pecah, jadi semua leaf selalu tetap di level yang sama: seimbang dengan sendirinya. "
       "Θ(log n)."),
      (("Leaf [20 21] receives 19. Which key goes up?", "20, the middle of 19, 20, 21."),
       ("Leaf [20 21] menerima 19. Key mana yang naik?", "20, tengah dari 19, 20, 21.")),
      images=[("tt-exam-b.svg", ("After inserting 10, 20, …, 120 in order (2024 Paper B). Searching 120 visits 3 nodes.",
                                 "Setelah menyisipkan 10, 20, …, 120 berurutan (2024 Paper B). Mencari 120 mengunjungi 3 node."))]),
    D("WHAT", ("B-Trees", "B-Tree"),
      ("A B-tree is a 2-3 tree with big nodes: in a B-tree of order m a node has up to m children. (pp. 49–54)",
       "B-tree adalah 2-3 tree dengan node besar: di B-tree orde m, satu node punya sampai m anak. (hlm. 49–54)"),
      ("A phone book with 100 tabs per step instead of 2: you reach any name in very few steps.",
       "Buku telepon dengan 100 tab per langkah, bukan 2: kamu sampai ke nama mana pun dalam sangat sedikit langkah."),
      ("Order 100: three levels can hold about 100³ = 1,000,000 keys, so any search reads only 3 disk blocks.",
       "Orde 100: tiga level bisa menampung sekitar 100³ = 1.000.000 key, jadi pencarian apa pun hanya membaca 3 blok disk."),
      ("One node = one disk block, and every level costs one disk read. Wide nodes make the tree very short. Rules: the "
       "root is a leaf or has ≥ 2 children, other internal nodes have ⌈m/2⌉ … m children, all leaves on one level. "
       "A 2-3 tree is a B-tree of order 3.",
       "Satu node = satu blok disk, dan setiap level berbiaya satu kali baca disk. Node yang lebar membuat pohon sangat "
       "pendek. Aturannya: root adalah leaf atau punya ≥ 2 anak, internal node lain punya ⌈m/2⌉ … m anak, semua leaf di "
       "satu level. 2-3 tree adalah B-tree orde 3."),
      (("A 2-3 tree is a B-tree of which order?", "3."), ("2-3 tree adalah B-tree orde berapa?", "3."))),
    D("WHAT", ("B+-Trees", "B+-Tree"),
      ("In a B+-tree the records sit only in the leaves, internal nodes only guide the search, and the leaves are "
       "linked. (pp. 55–56)",
       "Di B+-tree, record hanya ada di leaf, internal node hanya memandu pencarian, dan leaf-leaf-nya saling terhubung. "
       "(hlm. 55–56)"),
      ("Internal nodes are the signposts in a library; the leaves are the shelves, and the shelves are connected by "
       "one corridor.",
       "Internal node seperti papan petunjuk di perpustakaan; leaf adalah raknya, dan rak-rak itu terhubung oleh satu lorong."),
      ("Range query [30, 50]: go down the tree once to find 30, then walk right along the linked leaves until a key is "
       "> 50.",
       "Range query [30, 50]: turun di pohon sekali untuk menemukan 30, lalu berjalan ke kanan di sepanjang leaf yang "
       "terhubung sampai ada key > 50."),
      ("In a plain B-tree the keys of a range are scattered over different levels, so you would jump up and down. "
       "Fill rules for order m: internal nodes ⌈m/2⌉ … m children and ⌈m/2⌉ − 1 … m − 1 keys; a leaf that can hold n "
       "records keeps at least ⌈n/2⌉ (order 4, leaves ≤ 5 → at least 3).",
       "Di B-tree biasa, key dalam satu rentang tersebar di level berbeda, jadi harus naik-turun. Aturan isi untuk orde "
       "m: internal node ⌈m/2⌉ … m anak dan ⌈m/2⌉ − 1 … m − 1 key; leaf yang bisa menampung n record berisi minimal "
       "⌈n/2⌉ (orde 4, leaf ≤ 5 → minimal 3)."),
      (("Order 4, leaves hold at most 5 records. Minimum records per leaf?", "3."),
       ("Orde 4, leaf menampung maksimal 5 record. Minimal record per leaf?", "3."))),
    D("HOW", ("B+-Tree Insertion", "Penyisipan B+-Tree"),
      ("Room in the leaf → insert. Leaf overflows → split it and copy the first key of the new right leaf into the parent. "
       "Parent overflows → split it too. (pp. 57–61)",
       "Leaf masih muat → sisipkan. Leaf meluap → pecah dan salin key pertama leaf kanan yang baru ke parent. Parent "
       "meluap → pecah juga. (hlm. 57–61)"),
      ("A shelf gets too full, so it is split into two shelves and a new signpost is put up for the second one.",
       "Satu rak terlalu penuh, jadi dipecah jadi dua rak dan dipasang papan petunjuk baru untuk rak kedua."),
      ("Order 4, leaves ≤ 5. Leaf [18 20 21 24 30] receives 26 → six records → split into [18 20 21] and [24 26 30]; "
       "24 is copied into the parent: [18 33] → [18 24 33].",
       "Orde 4, leaf ≤ 5. Leaf [18 20 21 24 30] menerima 26 → enam record → pecah jadi [18 20 21] dan [24 26 30]; "
       "24 disalin ke parent: [18 33] → [18 24 33]."),
      ("A leaf split COPIES the key up, because the record itself must stay in a leaf. An internal split MOVES its middle "
       "key up. Like the 2-3 tree, a new level appears only when the root splits, so it stays balanced. Θ(log n).",
       "Split di leaf MENYALIN key ke atas, karena record-nya harus tetap di leaf. Split di internal node MEMINDAHKAN key "
       "tengahnya ke atas. Seperti 2-3 tree, level baru hanya muncul saat root pecah, jadi tetap seimbang. Θ(log n)."),
      (("After a leaf split, which key goes into the parent?", "A copy of the first key of the new right leaf."),
       ("Setelah leaf pecah, key mana yang masuk ke parent?", "Salinan key pertama dari leaf kanan yang baru.")),
      images=[("bplus-ppt-59.svg", ("Order 4, leaves ≤ 5 records: after inserting 26 (PPT p. 59).",
                                    "Orde 4, leaf ≤ 5 record: setelah menyisipkan 26 (PPT hlm. 59)."))]),
    D("HOW", ("B+-Tree Deletion", "Penghapusan B+-Tree"),
      ("Remove from the leaf. Too few records left → borrow from a 'rich brother', or merge with a 'poor brother'. "
       "(pp. 62–68)",
       "Hapus dari leaf. Kalau record tersisa terlalu sedikit → pinjam dari 'rich brother', atau gabung dengan "
       "'poor brother'. (hlm. 62–68)"),
      ("A team falls below the minimum size: it borrows a member from a bigger neighbouring team, or merges with a "
       "neighbouring team that is also small.",
       "Satu tim jatuh di bawah ukuran minimum: meminjam anggota dari tim tetangga yang lebih besar, atau bergabung dengan "
       "tim tetangga yang juga kecil."),
      ("Order 4, leaves ≤ 5, so at least 3. Leaf [10 12 15] deletes 12 → [10 15], too few. Its sibling [18 19 20 21] has "
       "4, one to spare → borrow 18 → [10 15 18] and [19 20 21], and the parent's key becomes 19.",
       "Orde 4, leaf ≤ 5, jadi minimal 3. Leaf [10 12 15] menghapus 12 → [10 15], terlalu sedikit. Sibling-nya "
       "[18 19 20 21] berisi 4, lebih satu → pinjam 18 → [10 15 18] dan [19 20 21], dan key di parent jadi 19."),
      ("If no sibling has a spare record, two leaves merge and the parent loses a key. That can make the parent too "
       "small, so the fix may repeat upward; if the root ends up with a single child, the tree loses a level (it "
       "collapses). Still Θ(log n).",
       "Kalau tidak ada sibling yang punya record lebih, dua leaf digabung dan parent kehilangan satu key. Itu bisa membuat "
       "parent terlalu kecil, jadi perbaikan bisa berulang ke atas; kalau root tinggal punya satu anak, pohon kehilangan "
       "satu level (menyusut). Tetap Θ(log n)."),
      (("A leaf underflows and its sibling is at the minimum. What happens?", "The two leaves merge and the parent loses a key."),
       ("Leaf underflow dan sibling-nya di batas minimum. Apa yang terjadi?", "Dua leaf digabung dan parent kehilangan satu key."))),
    D("HOW", ("B+-Tree Capacity", "Kapasitas B+-Tree"),
      ("How many records fit in k levels depends on the order and the leaf size; the cost is Θ(log_r n) for branching "
       "factor r. (pp. 69–71)",
       "Berapa record yang muat di k level tergantung orde dan ukuran leaf; biayanya Θ(log_r n) untuk branching factor r. "
       "(hlm. 69–71)"),
      None,
      ("Order 40, leaves ≤ 100. Max: every node full → 40^(k−1) × 100: 2 levels 4,000; 3 levels 160,000; 4 levels "
       "6,400,000. Min: root 2 children, other internal nodes 20, leaves 50 → 3 levels 2 × 20 × 50 = 2,000; 4 levels "
       "2 × 20 × 20 × 50 = 40,000.",
       "Orde 40, leaf ≤ 100. Maks: semua node penuh → 40^(k−1) × 100: 2 level 4.000; 3 level 160.000; 4 level 6.400.000. "
       "Min: root 2 anak, internal node lain 20, leaf 50 → 3 level 2 × 20 × 50 = 2.000; 4 level 2 × 20 × 20 × 50 = 40.000."),
      ("Each extra level multiplies the capacity by the branching factor, so even millions of records need only 3–4 "
       "levels, i.e. 3–4 disk reads per search. For the minimum, use the smallest allowed fill: the root may have only "
       "2 children, everything else must be at least half full.",
       "Setiap level tambahan mengalikan kapasitas dengan branching factor, jadi jutaan record pun cukup 3–4 level, yaitu "
       "3–4 kali baca disk per pencarian. Untuk minimum, pakai isi terkecil yang diizinkan: root boleh hanya 2 anak, "
       "sisanya minimal setengah penuh."),
      (("Order 100, leaves ≤ 100: max records in 3 levels?", "100³ = 1,000,000."),
       ("Orde 100, leaf ≤ 100: maksimum record di 3 level?", "100³ = 1.000.000."))),
    S("REMEMBER", ("Chapter 10 Cheat Sheet", "Ringkasan Bab 10"),
      ("Linear index: sorted (key, pointer); update Θ(n).\n2-3 tree: 1–2 keys, 2–3 children, leaves level; split "
       "promotes the middle key; grows at the root.\nB-tree order m: ⌈m/2⌉…m children.\nB+-tree: records only in "
       "linked leaves → range queries; leaf split copies the first right key up; delete: borrow from a rich "
       "brother or merge with a poor one.\nAll Θ(log n).",
       "Linear index: (key, pointer) terurut; update Θ(n).\n2-3 tree: 1–2 key, 2–3 anak, leaf sejajar; split menaikkan "
       "key tengah; tumbuh di root.\nB-tree orde m: ⌈m/2⌉…m anak.\nB+-tree: record hanya di leaf yang terhubung → "
       "range query; leaf yang pecah menyalin key pertama kanan ke atas; delete: pinjam dari rich brother atau gabung "
       "dengan poor brother.\nSemuanya Θ(log n)."),
      (("Where does a 2-3 tree grow a new level?", "At the root."), ("2-3 tree menambah level baru di mana?", "Di root."))),
]

QUIZ = [
    Q("p. 14", ("Which is NOT a property of a 2-3 tree?", "Mana yang BUKAN sifat 2-3 tree?"),
      [("A node holds one or two keys", "Node berisi satu atau dua key"), ("All leaves are on the same level", "Semua leaf di level yang sama"),
       ("An internal node with two keys has three children", "Internal node dengan dua key punya tiga anak"),
       ("Every node has exactly two children", "Setiap node punya tepat dua anak")], 3,
      ("Internal nodes have two or three children, and leaves have none.", "Internal node punya dua atau tiga anak, dan leaf tidak punya.")),
    Q("p. 17", ("A full leaf [20 21] receives 19. After the split, which key moves to the parent?",
                "Leaf penuh [20 21] menerima 19. Setelah split, key mana yang naik ke parent?"),
      ["19", "20", "21", ("None", "Tidak ada")], 1, ("Sorted 19 20 21: the middle key 20 is promoted.", "Terurut 19 20 21: key tengah 20 dinaikkan.")),
    F("Paper B", ("Insert 10, 20, 30, …, 120 in order into an empty 2-3 tree. What are the keys of the root? (If there is more than one, write them from small to large with a space between them.)",
                  "Sisipkan 10, 20, 30, …, 120 berurutan ke 2-3 tree kosong. Apa key di root? (Kalau lebih dari satu, tulis dari yang kecil ke besar, dipisah spasi.)"),
      ["40 80", "40,80", "40, 80"], ("Final tree: root [40 80], children [20] [60] [100], leaves [10][30] [50][70] [90][110 120].",
                                     "Pohon akhir: root [40 80], anak [20] [60] [100], leaf [10][30] [50][70] [90][110 120]."),
      # the question as it was before its hint stopped giving the answer away, so saved progress stays
      key=[{"en": "Insert 10, 20, 30, …, 120 in order into an empty 2-3 tree. What are the keys of the root? (e.g. 40 80)",
            "id": "Sisipkan 10, 20, 30, …, 120 berurutan ke 2-3 tree kosong. Apa key di root? (misalnya 40 80)"},
           "", ["40 80", "40,80", "40, 80"]]),
    F("Paper B", ("In that final 2-3 tree, how many nodes does a search for 120 visit?",
                  "Di 2-3 tree akhir itu, berapa node yang dikunjungi saat mencari 120?"),
      ["3"], ("Root [40 80] → right child [100] → leaf [110 120].", "Root [40 80] → anak kanan [100] → leaf [110 120].")),
    Q("p. 55", ("Why is a B+-tree better than a B-tree for range queries like [30, 50]?",
                "Kenapa B+-tree lebih baik dari B-tree untuk range query seperti [30, 50]?"),
      [("It has fewer levels", "Levelnya lebih sedikit"), ("All records are in leaves that are linked together", "Semua record ada di leaf yang saling terhubung"),
       ("It never splits", "Tidak pernah split"), ("It stores no keys in internal nodes", "Tidak menyimpan key di internal node")], 1,
      ("Find 30 once, then walk along the linked leaves until 50.", "Cari 30 sekali, lalu jalan di sepanjang leaf yang terhubung sampai 50.")),
    F("p. 56", ("B+-tree of order 4. How many children can an internal (non-root) node have? (write min-max, e.g. 1-3)",
                "B+-tree orde 4. Internal node (bukan root) boleh punya berapa anak? (tulis min-max, misalnya 1-3)"),
      ["2-4", "2–4"], ("⌈4/2⌉ = 2 up to 4.", "⌈4/2⌉ = 2 sampai 4.")),
    Q("p. 58", ("Order 4, leaves ≤ 5 records. Leaf 18 20 21 24 30 receives 26. What is the result?",
                "Orde 4, leaf ≤ 5 record. Leaf 18 20 21 24 30 menerima 26. Hasilnya?"),
      [("Leaves 18 20 21 | 24 26 30, and 24 is copied into the parent", "Leaf 18 20 21 | 24 26 30, dan 24 disalin ke parent"),
       ("Leaves 18 20 | 21 24 26 30, and 21 moves up", "Leaf 18 20 | 21 24 26 30, dan 21 naik"),
       ("26 is rejected", "26 ditolak"), ("The tree gets a new root at once", "Pohon langsung dapat root baru")], 0,
      ("Six records split 3 + 3, and the first key of the right leaf is copied up.", "Enam record dibagi 3 + 3, dan key pertama leaf kanan disalin ke atas.")),
    Q("p. 64", ("During B+-tree deletion a leaf underflows and its sibling has only the minimum. What is done?",
                "Saat delete di B+-tree, leaf underflow dan sibling-nya hanya punya jumlah minimum. Apa yang dilakukan?"),
      [("Borrow from the sibling", "Pinjam dari sibling"), ("Merge with the sibling and delete a key from the parent", "Gabung dengan sibling dan hapus satu key di parent"),
       ("Leave it under-full", "Dibiarkan kurang"), ("Rebuild the whole tree", "Bangun ulang seluruh pohon")], 1,
      ("Borrowing is only possible from a 'rich brother'; with a 'poor brother' the two leaves merge.",
       "Meminjam hanya bisa dari 'rich brother'; dengan 'poor brother' dua leaf digabung.")),
    F("p. 71", ("B+-tree of order 40, leaves hold at most 100 records. Maximum records in a 3-level tree?",
                "B+-tree orde 40, leaf menampung maksimal 100 record. Maksimum record di pohon 3 level?"),
      ["160000", "160,000", "160.000"], ("40 × 40 leaves × 100 records = 160,000.", "40 × 40 leaf × 100 record = 160.000.")),
    F("p. 71", ("Same tree. Minimum records in a 3-level tree?", "Pohon yang sama. Minimum record di pohon 3 level?"),
      ["2000", "2,000", "2.000"], ("Root 2 children × 20 children × 50 records = 2,000.", "Root 2 anak × 20 anak × 50 record = 2.000.")),
    O("p. 8", ("Why do databases use B+-trees instead of a sorted linear index?", "Kenapa database memakai B+-tree, bukan linear index terurut?"),
      ("A linear index needs Θ(n) shifting on insert/delete. A B+-tree stays balanced with local splits/merges in "
       "Θ(log n), its nodes match disk blocks so the height (and disk reads) is tiny, and linked leaves support range queries.",
       "Linear index butuh pergeseran Θ(n) saat insert/delete. B+-tree tetap seimbang dengan split/merge lokal dalam "
       "Θ(log n), node-nya seukuran blok disk sehingga tinggi (dan jumlah baca disk) sangat kecil, dan leaf yang "
       "terhubung mendukung range query.")),
]
