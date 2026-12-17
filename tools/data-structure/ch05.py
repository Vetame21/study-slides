"""Chapter 5. Binary Trees. No PPT yet: written from the classmate's guide (lesson 5) and Shaffer."""
from dslib import S, D, Q, F, O, B, tree_svg

CHAPTER = ("5. Binary Trees", "5. Pohon Biner")
QUIZ_CHAPTER = ("Chapter 5. Binary Trees", "Bab 5. Pohon Biner")
SRC = "Guide L5"


def figures():
    # BST of 50, 30, 20, 40, 70, 60, 80, 90, 10, 15 (2024 Paper B, III.2)
    tree_svg("bst-exam-b", B((50, (30, (20, (10, None, 15), None), 40), (70, 60, (80, None, 90)))))
    # max-heap after buildHeap of [15,9,25,7,30,12,35,5,40,3,45,1,50,2,55] (2024 Paper A, III.6)
    tree_svg("heap-exam-a", B((55, (45, (40, 5, 7), (30, 3, 9)), (50, (15, 1, 12), (35, 2, 25)))))
    # Huffman tree for a10 b15 c20 d30 e35 f40 g50 h60 (2024 Paper A, III.2)
    tree_svg("huffman-exam-a", B((260, (110, "g:50", "h:60"),
                                  (150, (65, "d:30", "e:35"), (85, "f:40", (45, "c:20", (25, "a:10", "b:15")))))))


SLIDES = [
    D("WHAT", ("Binary Tree Terms", "Istilah Pohon Biner"),
      ("Every node has at most a left and a right child. Height = number of levels (the course convention).",
       "Setiap node punya paling banyak anak kiri dan anak kanan. Height = jumlah level (konvensi kuliah)."),
      ("A family tree where every parent has at most two children.",
       "Silsilah keluarga di mana setiap orang tua punya paling banyak dua anak."),
      ("Root A, children B and C, B has a child D. Levels 0, 1, 2 → height 3. Depth of D = 2 (edges from the root). "
       "Leaves: C and D. Internal nodes: A and B.",
       "Root A, anak B dan C, B punya anak D. Level 0, 1, 2 → height 3. Depth D = 2 (jumlah edge dari root). "
       "Leaf: C dan D. Internal node: A dan B."),
      ("Level d holds at most 2^d nodes, because each level can at most double the one above. That doubling is where "
       "every log n in tree costs comes from: n nodes fit in about log₂ n levels.",
       "Level d berisi paling banyak 2^d node, karena setiap level paling banyak dua kali level di atasnya. Penggandaan "
       "itulah asal semua log n di biaya pohon: n node muat dalam sekitar log₂ n level."),
      (("A tree has levels 0, 1, 2. What is its height?", "3 (height = number of levels)."),
       ("Pohon punya level 0, 1, 2. Berapa height-nya?", "3 (height = jumlah level)."))),
    D("WHAT", ("Full and Complete Binary Trees", "Full dan Complete Binary Tree"),
      ("Full: every node has 0 or 2 children. Complete: filled level by level, left to right, with no gaps.",
       "Full: setiap node punya 0 atau 2 anak. Complete: diisi level demi level, kiri ke kanan, tanpa celah."),
      ("Complete is a cinema filled seat by seat, row by row, starting front left. Full is a family where every "
       "parent has either no children or exactly two.",
       "Complete seperti bioskop yang diisi kursi demi kursi, baris demi baris, mulai dari depan kiri. Full seperti "
       "keluarga di mana setiap orang tua punya nol anak atau tepat dua."),
      ("Complete tree of height 3: at least 4 nodes (levels 0 and 1 full = 3, plus 1 on level 2), at most 7 (all "
       "three levels full).",
       "Complete tree dengan height 3: minimal 4 node (level 0 dan 1 penuh = 3, ditambah 1 di level 2), maksimal 7 "
       "(ketiga level penuh)."),
      ("The first h − 1 levels are full: 2^(h−1) − 1 nodes. The last level adds 1 to 2^(h−1). So 2^(h−1) ≤ n ≤ 2^h − 1. "
       "Complete is the most compact shape, which is why heaps use it. Careful: in Chinese books 满二叉树 often means "
       "'perfect' (all levels full), which is also full.",
       "h − 1 level pertama penuh: 2^(h−1) − 1 node. Level terakhir menambah 1 sampai 2^(h−1). Jadi 2^(h−1) ≤ n ≤ 2^h − 1. "
       "Complete adalah bentuk paling padat, karena itu heap memakainya. Hati-hati: di buku Mandarin 满二叉树 sering "
       "berarti 'perfect' (semua level penuh), yang juga full."),
      (("How many nodes can a complete tree of height 3 have?", "From 4 to 7."),
       ("Berapa node yang bisa dimiliki complete tree dengan height 3?", "Dari 4 sampai 7.")),
      formula=["2^{h-1} \\le n \\le 2^h - 1"]),
    D("REMEMBER", ("n0 = n2 + 1", "n0 = n2 + 1"),
      ("In every non-empty binary tree: leaves = (nodes with two children) + 1. A full tree with L leaves has 2L − 1 nodes.",
       "Di setiap pohon biner tidak kosong: jumlah leaf = (node dengan dua anak) + 1. Full tree dengan L leaf punya "
       "2L − 1 node."),
      ("A knockout tournament. Every match (a node with two children) knocks out one player, and one champion is left, "
       "so L players need L − 1 matches.",
       "Turnamen sistem gugur. Setiap pertandingan (node dengan dua anak) menyingkirkan satu pemain, dan tersisa satu "
       "juara, jadi L pemain butuh L − 1 pertandingan."),
      ("Root with two children, and the left child has two children: n2 = 2, leaves = 3 ✓. Full tree with 32 leaves: "
       "31 internal nodes, 63 in total (2024 Paper B).",
       "Root dengan dua anak, dan anak kiri punya dua anak: n2 = 2, leaf = 3 ✓. Full tree dengan 32 leaf: 31 internal "
       "node, total 63 (2024 Paper B)."),
      ("Count the edges in two ways. Every node except the root has one edge from its parent: n0 + n1 + n2 − 1. Every "
       "node sends one edge per child: n1 + 2·n2. Set them equal and n1 cancels: n0 = n2 + 1.",
       "Hitung edge dengan dua cara. Setiap node kecuali root punya satu edge dari parent-nya: n0 + n1 + n2 − 1. Setiap "
       "node mengirim satu edge per anak: n1 + 2·n2. Samakan, dan n1 hilang: n0 = n2 + 1."),
      (("A full binary tree has 32 leaves. How many nodes?", "2·32 − 1 = 63."),
       ("Full binary tree punya 32 leaf. Berapa total node?", "2·32 − 1 = 63."))),
    D("HOW", ("Storing a Complete Tree in an Array", "Menyimpan Complete Tree di Array"),
      ("Number the nodes level by level from 0. Then the children of i are 2i + 1 and 2i + 2, and its parent is "
       "(i − 1) / 2. No pointers needed.",
       "Beri nomor node level demi level mulai dari 0. Maka anak dari i adalah 2i + 1 dan 2i + 2, dan parent-nya "
       "(i − 1) / 2. Tidak perlu pointer."),
      ("House numbers on a street: you can work out where the neighbours live from your own number.",
       "Nomor rumah di satu jalan: kamu bisa menghitung di mana tetangga tinggal dari nomormu sendiri."),
      ("Array [A, B, C, D, E, F]. B is index 1 → children 3 and 4 = D and E. F is index 5 → parent (5 − 1) / 2 = 2 = C.",
       "Array [A, B, C, D, E, F]. B di indeks 1 → anak 3 dan 4 = D dan E. F di indeks 5 → parent (5 − 1) / 2 = 2 = C."),
      ("A complete tree has no gaps, so numbering it level by level leaves no holes in the array and the formulas "
       "always land on the right node. This is how heaps are stored. Other trees use BinNode objects with left and "
       "right pointers, and about half of those pointers are NULL.",
       "Complete tree tidak punya celah, jadi penomoran level demi level tidak meninggalkan lubang di array dan rumusnya "
       "selalu tepat ke node yang benar. Begitulah heap disimpan. Pohon lain memakai objek BinNode dengan pointer left "
       "dan right, dan sekitar separuh pointer itu bernilai NULL."),
      (("In the array, what are the children of index 3?", "7 and 8."),
       ("Di array, anak dari indeks 3 adalah?", "7 dan 8."))),
    D("HOW", ("Traversals", "Traversal"),
      ("Preorder: root, left, right. Inorder: left, root, right. Postorder: left, right, root. Level order: row by row "
       "with a queue.",
       "Preorder: root, kiri, kanan. Inorder: kiri, root, kanan. Postorder: kiri, kanan, root. Level order: baris "
       "demi baris dengan queue."),
      ("Introducing a family. Pre: say your own name, then introduce your children. Post: introduce the children "
       "first, then yourself.",
       "Memperkenalkan keluarga. Pre: sebut namamu dulu, lalu kenalkan anak-anakmu. Post: kenalkan anak-anak dulu, "
       "baru dirimu."),
      ("Tree A(B(D, E), C): pre A B D E C; in D B E A C; post D E B C A; level A B C D E.",
       "Pohon A(B(D, E), C): pre A B D E C; in D B E A C; post D E B C A; level A B C D E."),
      ("The name tells where the root goes: PRE before the children, IN between, POST after. Each node is visited "
       "once, so all four are Θ(n). In a BST, inorder gives the keys sorted, because everything on the left is smaller.",
       "Namanya memberi tahu posisi root: PRE sebelum anak, IN di tengah, POST sesudah. Setiap node dikunjungi sekali, "
       "jadi keempatnya Θ(n). Di BST, inorder menghasilkan key terurut, karena semua yang di kiri lebih kecil."),
      (("Which traversal visits the root last?", "Postorder."), ("Traversal mana yang mengunjungi root paling akhir?", "Postorder.")),
      code="void preorder(BinNode<Elem>* rt) {\n  if (rt == NULL) return;\n  visit(rt);\n  preorder(rt->left());\n  preorder(rt->right());\n}"),
    D("HOW", ("Rebuilding a Tree from Two Traversals", "Membangun Ulang Pohon dari Dua Traversal"),
      ("Preorder or postorder tells you the root. The inorder then splits the rest into the left and the right subtree. "
       "Repeat on each part.",
       "Preorder atau postorder memberi tahu root-nya. Inorder lalu membagi sisanya menjadi subtree kiri dan kanan. "
       "Ulangi untuk setiap bagian."),
      ("Finding the middle candle on a cake first, then cutting the cake into a left and a right half.",
       "Mencari lilin di tengah kue dulu, lalu memotong kue menjadi bagian kiri dan kanan."),
      ("Post DECBFA, in DBCEAF. Root A (last in post). Inorder: DBCE | A | F. Left part's post DECB → root B → inorder "
       "D | B | CE. Part CE: post EC → root C, E is its right child. So pre = A B D C E F (2024 Paper B).",
       "Post DECBFA, in DBCEAF. Root A (terakhir di post). Inorder: DBCE | A | F. Post bagian kiri DECB → root B → inorder "
       "D | B | CE. Bagian CE: post EC → root C, E anak kanannya. Jadi pre = A B D C E F (2024 Paper B)."),
      ("Inorder alone cannot tell which node is the root. Pre or post alone cannot tell left from right. Together they "
       "can. Pre + post is not enough: for A with one child B, pre AB and post BA are the same whether B is on the left "
       "or the right.",
       "Inorder saja tidak bisa memberi tahu mana root-nya. Pre atau post saja tidak bisa membedakan kiri dan kanan. "
       "Berdua baru bisa. Pre + post tidak cukup: untuk A dengan satu anak B, pre AB dan post BA sama saja entah B di "
       "kiri atau di kanan."),
      (("Postorder ends with A. What is A?", "The root."), ("Postorder berakhir dengan A. A itu apa?", "Root."))),
    D("WHAT", ("Binary Search Tree (BST)", "Binary Search Tree (BST)"),
      ("Left subtree smaller, right subtree greater or equal (equal goes right, slide convention). Search and insert "
       "follow one path from the root.",
       "Subtree kiri lebih kecil, subtree kanan lebih besar atau sama (yang sama ke kanan, konvensi slide). Search dan "
       "insert mengikuti satu jalur dari root."),
      ("The 'higher or lower?' number guessing game: every answer throws away a whole range.",
       "Permainan tebak angka 'lebih besar atau lebih kecil?': setiap jawaban membuang satu rentang sekaligus."),
      ("Insert 50, 30, 70, 20: 30 < 50 → left; 70 ≥ 50 → right; 20 < 50 → left, 20 < 30 → left. Search 20: "
       "50 → 30 → 20, three comparisons.",
       "Sisipkan 50, 30, 70, 20: 30 < 50 → kiri; 70 ≥ 50 → kanan; 20 < 50 → kiri, 20 < 30 → kiri. Cari 20: "
       "50 → 30 → 20, tiga perbandingan."),
      ("Each step throws away one whole subtree, so the cost is the height. Balanced: Θ(log n). But inserting sorted "
       "keys 1, 2, 3, 4, 5 makes a chain of height 5, and then it is Θ(n) like a list.",
       "Setiap langkah membuang satu subtree utuh, jadi biayanya = height. Seimbang: Θ(log n). Tapi menyisipkan key "
       "terurut 1, 2, 3, 4, 5 membuat rantai setinggi 5, dan jadinya Θ(n) seperti list."),
      (("Insert 50, 30, 70 into an empty BST. Where is 70?", "Right child of 50."),
       ("Sisipkan 50, 30, 70 ke BST kosong. 70 di mana?", "Anak kanan 50.")),
      images=[("bst-exam-b.svg", ("BST after inserting 50, 30, 20, 40, 70, 60, 80, 90, 10, 15 (2024 Paper B).",
                                  "BST setelah menyisipkan 50, 30, 20, 40, 70, 60, 80, 90, 10, 15 (2024 Paper B)."))]),
    D("HOW", ("Removing from a BST", "Menghapus dari BST"),
      ("Leaf: just delete it. One child: the child takes its place. Two children: copy in the smallest key of the right "
       "subtree, then delete that node.",
       "Leaf: langsung hapus. Satu anak: anaknya menggantikan posisinya. Dua anak: salin key terkecil dari subtree "
       "kanan ke dalamnya, lalu hapus node itu."),
      ("A manager leaves. No team: the desk is just removed. One employee: that person moves up. Two teams: the most "
       "junior person of the right team takes over, because they fit between both teams.",
       "Seorang manajer keluar. Tanpa tim: mejanya langsung dihapus. Satu karyawan: orang itu naik. Dua tim: orang "
       "paling junior dari tim kanan yang menggantikan, karena dia pas di antara kedua tim."),
      ("In the tree shown, delete 30 (children 20 and 40). The smallest key in its right subtree is 40 → copy 40 into "
       "30's node and delete the old 40 leaf. Preorder after: 50 40 20 10 15 70 60 80 90.",
       "Di pohon contoh, hapus 30 (anak 20 dan 40). Key terkecil di subtree kanannya adalah 40 → salin 40 ke node 30 "
       "dan hapus leaf 40 yang lama. Preorder sesudahnya: 50 40 20 10 15 70 60 80 90."),
      ("The minimum of the right subtree is bigger than everything on the left and smaller than everything else on the "
       "right, so the BST order stays correct. It never has a left child, so removing it is always one of the easy cases.",
       "Minimum subtree kanan lebih besar dari semua yang di kiri dan lebih kecil dari semua yang lain di kanan, jadi "
       "urutan BST tetap benar. Node itu tidak pernah punya anak kiri, jadi menghapusnya selalu termasuk kasus mudah."),
      (("Delete a node with two children: what replaces it?", "The minimum of its right subtree."),
       ("Menghapus node dengan dua anak: diganti dengan apa?", "Nilai minimum dari subtree kanannya.")),
      images=[("bst-exam-b.svg", ("Same BST: 40 is a leaf, 30 has two children.", "BST yang sama: 40 adalah leaf, 30 punya dua anak."))]),
    D("WHAT", ("Heaps", "Heap"),
      ("A max-heap is a complete tree where every parent is ≥ its children, so the maximum is at the root. It is "
       "stored in an array.",
       "Max-heap adalah complete tree di mana setiap parent ≥ anak-anaknya, jadi nilai maksimum ada di root. Disimpan "
       "di array."),
      ("A company where every boss earns more than their own staff. The CEO earns the most, but two people in "
       "different teams can be in any order.",
       "Perusahaan di mana setiap atasan bergaji lebih besar dari stafnya sendiri. CEO bergaji paling besar, tapi dua "
       "orang di tim berbeda bisa urutan apa saja."),
      ("Insert 60 into [50, 30, 40]: put it at index 3. Parent index 1 (30) < 60 → swap → [50, 60, 40, 30]. Parent "
       "index 0 (50) < 60 → swap → [60, 50, 40, 30].",
       "Sisipkan 60 ke [50, 30, 40]: taruh di indeks 3. Parent indeks 1 (30) < 60 → tukar → [50, 60, 40, 30]. Parent "
       "indeks 0 (50) < 60 → tukar → [60, 50, 40, 30]."),
      ("insert sifts the new value up and removemax sifts the last value down from the root. Each fixes only one "
       "root-to-leaf path, and a complete tree has height log n, so both are Θ(log n). That makes a heap a good "
       "priority queue.",
       "insert menaikkan nilai baru (sift up) dan removemax menurunkan nilai terakhir dari root (sift down). Masing-masing "
       "hanya memperbaiki satu jalur root ke leaf, dan complete tree tingginya log n, jadi keduanya Θ(log n). Itu "
       "membuat heap cocok jadi priority queue."),
      (("Where is the largest value in a max-heap?", "At the root, index 0."),
       ("Di mana nilai terbesar di max-heap?", "Di root, indeks 0."))),
    D("HOW", ("buildHeap is Θ(n)", "buildHeap adalah Θ(n)"),
      ("To turn an array into a heap, fix the nodes from the bottom up with siftdown, for i = n/2 − 1 down to 0. "
       "The cost is Θ(n).",
       "Untuk mengubah array jadi heap, perbaiki node dari bawah ke atas dengan siftdown, untuk i = n/2 − 1 turun ke 0. "
       "Biayanya Θ(n)."),
      ("A human pyramid. The people at the bottom barely move; only the one at the top may have to climb all the way down.",
       "Piramida manusia. Orang di bawah hampir tidak bergerak; hanya yang di puncak yang mungkin harus turun jauh."),
      ("[3, 9, 5, 7], n = 4, start at i = 4/2 − 1 = 1: 9 vs its child 7 → no change. i = 0: 3 vs children 9 and 5 → "
       "swap with 9 → [9, 3, 5, 7]; 3 vs child 7 → swap → [9, 7, 5, 3]. Only 2 swaps.",
       "[3, 9, 5, 7], n = 4, mulai di i = 4/2 − 1 = 1: 9 vs anaknya 7 → tidak berubah. i = 0: 3 vs anak 9 dan 5 → "
       "tukar dengan 9 → [9, 3, 5, 7]; 3 vs anak 7 → tukar → [9, 7, 5, 3]. Hanya 2 tukar."),
      ("Half of the nodes are leaves and do not move at all. A quarter can sink at most 1 level, an eighth at most 2, "
       "and so on. Adding it up: n/4·1 + n/8·2 + n/16·3 + … ≈ n. Only a few nodes near the top can sink far, so it is "
       "Θ(n), not Θ(n log n).",
       "Separuh node adalah leaf dan tidak bergerak sama sekali. Seperempat paling banyak turun 1 level, seperdelapan "
       "paling banyak 2, dan seterusnya. Dijumlah: n/4·1 + n/8·2 + n/16·3 + … ≈ n. Hanya sedikit node di dekat puncak "
       "yang bisa turun jauh, jadi Θ(n), bukan Θ(n log n)."),
      (("For n = 15, which index does buildHeap start at?", "15/2 − 1 = 6."),
       ("Untuk n = 15, buildHeap mulai dari indeks berapa?", "15/2 − 1 = 6.")),
      images=[("heap-exam-a.svg", ("Max-heap built from [15,9,25,7,30,12,35,5,40,3,45,1,50,2,55] (2024 Paper A).",
                                   "Max-heap dari [15,9,25,7,30,12,35,5,40,3,45,1,50,2,55] (2024 Paper A)."))]),
    D("HOW", ("Huffman Coding", "Huffman Coding"),
      ("Repeatedly join the two lightest trees under a new node (lighter on the left). Left edge = 0, right = 1. "
       "Frequent letters end up near the root and get short codes.",
       "Gabungkan berulang kali dua pohon teringan di bawah node baru (yang lebih ringan di kiri). Edge kiri = 0, "
       "kanan = 1. Huruf yang sering muncul berakhir dekat root dan dapat kode pendek."),
      ("Morse code: the most common letter E is just one dot, while a rare letter like Q is long.",
       "Kode Morse: huruf paling sering, E, cuma satu titik, sedangkan huruf jarang seperti Q panjang."),
      ("a5 b7 c10 d15. Join a + b = 12. Now c10, 12, d15 → join c + 12 = 22. Now d15, 22 → join = 37. Codes: d 0, "
       "c 10, a 110, b 111. Bits = 15·1 + 10·2 + 5·3 + 7·3 = 71 = 12 + 22 + 37 (the internal weights).",
       "a5 b7 c10 d15. Gabung a + b = 12. Sekarang c10, 12, d15 → gabung c + 12 = 22. Sekarang d15, 22 → gabung = 37. "
       "Kode: d 0, c 10, a 110, b 111. Bit = 15·1 + 10·2 + 5·3 + 7·3 = 71 = 12 + 22 + 37 (bobot internal)."),
      ("Each extra level of depth costs one bit for every occurrence of the letter. Joining the rarest first puts them "
       "deepest, where the extra bits cost the least: this greedy choice gives the minimum total. Letters are only in "
       "leaves, so no code is a prefix of another and a message decodes without separators.",
       "Setiap level kedalaman tambahan berbiaya satu bit untuk setiap kemunculan huruf itu. Menggabungkan yang paling "
       "jarang duluan menaruh mereka paling dalam, di mana bit tambahan paling murah: pilihan greedy ini memberi total "
       "minimum. Huruf hanya ada di leaf, jadi tidak ada kode yang jadi awalan kode lain dan pesan bisa dibaca tanpa pemisah."),
      (("Which two trees are joined first?", "The two with the smallest weights."),
       ("Dua pohon mana yang digabung pertama?", "Dua pohon dengan bobot terkecil.")),
      images=[("huffman-exam-a.svg", ("Huffman tree for a10 b15 c20 d30 e35 f40 g50 h60: WPL = 740 (2024 Paper A).",
                                      "Pohon Huffman untuk a10 b15 c20 d30 e35 f40 g50 h60: WPL = 740 (2024 Paper A)."))]),
    S("REMEMBER", ("Chapter 5 Cheat Sheet", "Ringkasan Bab 5"),
      ("n0 = n2 + 1; full tree with L leaves has 2L − 1 nodes.\nComplete tree, height h: 2^(h−1) … 2^h − 1 nodes.\n"
       "Array: children 2i+1, 2i+2; parent (i−1)/2.\nInorder of a BST is sorted.\nBST delete with two children: "
       "min of the right subtree.\nbuildHeap Θ(n); insert/removemax Θ(log n).\nHuffman: join the two lightest.",
       "n0 = n2 + 1; full tree dengan L leaf punya 2L − 1 node.\nComplete tree, height h: 2^(h−1) … 2^h − 1 node.\n"
       "Array: anak 2i+1, 2i+2; parent (i−1)/2.\nInorder BST pasti terurut.\nHapus BST dengan dua anak: min subtree "
       "kanan.\nbuildHeap Θ(n); insert/removemax Θ(log n).\nHuffman: gabungkan dua yang teringan."),
      (("Cost of buildHeap?", "Θ(n)."), ("Biaya buildHeap?", "Θ(n)."))),
]

QUIZ = [
    Q(SRC, ("In a full binary tree with 32 leaves, how many nodes are there?", "Full binary tree dengan 32 leaf punya berapa node?"),
      ["61", "62", "63", "64"], 2,
      ("Leaves = internal + 1, so 31 internal nodes: 31 + 32 = 63. A full tree always has an odd number of nodes.",
       "Leaf = internal + 1, jadi 31 internal node: 31 + 32 = 63. Full tree selalu punya jumlah node ganjil.")),
    Q(SRC, ("n0 = leaves, n1 = nodes with one child, n2 = nodes with two children. Which always holds?",
            "n0 = leaf, n1 = node dengan satu anak, n2 = node dengan dua anak. Mana yang selalu benar?"),
      ["n0 = n2 + 1", "n1 = n2 + 1", "n0 = n1 + 1", "n0 = n1 = n2"], 0,
      ("Edges = n − 1 = n1 + 2·n2, so n0 + n1 + n2 − 1 = n1 + 2n2 → n0 = n2 + 1 (2024 Paper A).",
       "Edge = n − 1 = n1 + 2·n2, jadi n0 + n1 + n2 − 1 = n1 + 2n2 → n0 = n2 + 1 (2024 Paper A).")),
    Q(SRC, ("Insert 5, 3, 7, 2, 4, 6, 8 into a BST. What is the inorder traversal?",
            "Sisipkan 5, 3, 7, 2, 4, 6, 8 ke BST. Apa hasil inorder-nya?"),
      ["5, 3, 2, 4, 7, 6, 8", "2, 3, 4, 5, 6, 7, 8", "8, 7, 6, 5, 4, 3, 2", "3, 2, 4, 5, 7, 6, 8"], 1,
      ("Inorder of any BST is sorted. 5, 3, 2, 4, 7, 6, 8 is the preorder (2024 Paper B).",
       "Inorder BST apa pun pasti terurut. 5, 3, 2, 4, 7, 6, 8 adalah preorder-nya (2024 Paper B).")),
    F(SRC, ("Postorder DECBFA, inorder DBCEAF. Write the preorder.", "Postorder DECBFA, inorder DBCEAF. Tulis preorder-nya."),
      ["ABDCEF"], ("Root A; left {D,B,C,E} with root B (left D, right C with right child E); right F → A B D C E F.",
                   "Root A; kiri {D,B,C,E} dengan root B (kiri D, kanan C yang punya anak kanan E); kanan F → A B D C E F.")),
    F(SRC, ("A full binary tree has n leaves. How many nodes does it have? (write in terms of n)",
            "Full binary tree punya n leaf. Berapa total node? (tulis dalam n)"),
      ["2n-1", "2n−1", "2*n-1"], ("Internal = n − 1, total = n + (n − 1) = 2n − 1.", "Internal = n − 1, total = n + (n − 1) = 2n − 1.")),
    Q(SRC, ("What is the cost of building a heap from an array of n elements with buildHeap?",
            "Berapa biaya membangun heap dari array n elemen dengan buildHeap?"),
      ["O(n)", "O(n log n)", "O(log n)", "O(n²)"], 0,
      ("Most nodes sit near the bottom and sink only a little: Σ k·n/2^(k+1) = Θ(n). n log n is the cost of n inserts or of all of heapsort.",
       "Kebanyakan node di bawah dan hanya turun sedikit: Σ k·n/2^(k+1) = Θ(n). n log n adalah biaya n kali insert atau seluruh heapsort.")),
    F(SRC, ("In the array form of a complete tree, what is the index of the LEFT child of node 4?",
            "Di bentuk array complete tree, berapa indeks anak KIRI dari node 4?"),
      ["9"], ("Left child = 2i + 1 = 9; right child = 10.", "Anak kiri = 2i + 1 = 9; anak kanan = 10.")),
    O(SRC, ("BST from 50, 30, 20, 40, 70, 60, 80, 90, 10, 15. Delete 40 and then 30. Describe each step.",
            "BST dari 50, 30, 20, 40, 70, 60, 80, 90, 10, 15. Hapus 40 lalu 30. Jelaskan tiap langkah."),
      ("40 is a leaf: 30->right = NULL. Now 30 has only the left child 20, so deleting 30 links 50->left to 20. "
       "Preorder after both: 50 20 10 15 70 60 80 90.",
       "40 adalah leaf: 30->right = NULL. Sekarang 30 hanya punya anak kiri 20, jadi menghapus 30 menghubungkan "
       "50->left ke 20. Preorder setelah keduanya: 50 20 10 15 70 60 80 90.")),
    Q(SRC, ("Frequencies a10 b15 c20 d30 e35 f40 g50 h60. What is the Huffman code length of 'a'?",
            "Frekuensi a10 b15 c20 d30 e35 f40 g50 h60. Panjang kode Huffman untuk 'a' berapa?"),
      ["3", "4", "5", "6"], 2,
      ("a and b are joined first (25), then with c (45), then with f (85), then with d+e (150) under the root: a = 11110.",
       "a dan b digabung pertama (25), lalu dengan c (45), lalu dengan f (85), lalu dengan d+e (150) di bawah root: a = 11110.")),
    F(SRC, ("Same frequencies (total 260). What is the total number of bits (WPL) of the Huffman code?",
            "Frekuensi yang sama (total 260). Berapa total bit (WPL) dari kode Huffman?"),
      ["740"], ("Sum of internal weights 25+45+65+85+110+150+260 = 740. A fixed 3-bit code needs 780.",
                "Jumlah bobot internal 25+45+65+85+110+150+260 = 740. Kode tetap 3 bit butuh 780.")),
    O(SRC, ("Write a recursive function countLeaves(BinNode<Elem>* root) that returns the number of leaves.",
            "Tulis fungsi rekursif countLeaves(BinNode<Elem>* root) yang mengembalikan jumlah leaf."),
      ("if (root == NULL) return 0;\nif (root->isLeaf()) return 1;\nreturn countLeaves(root->left()) + countLeaves(root->right());\n"
       "Θ(n) time, Θ(height) stack (2024 Paper A, IV.1).",
       "if (root == NULL) return 0;\nif (root->isLeaf()) return 1;\nreturn countLeaves(root->left()) + countLeaves(root->right());\n"
       "Waktu Θ(n), stack Θ(height) (2024 Paper A, IV.1).")),
]
