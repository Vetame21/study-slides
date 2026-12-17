"""Exam review: the 2024–2025-1 Paper A (sample) and Paper B, as quiz chapters with worked solutions.

Every computed answer was rechecked with a Python script (the hash tables, the trees, Dijkstra, Kruskal, the 2-3 tree,
heapsort and the loop counts). Questions that are worded badly in the original say so in a [NOTE].
"""
from dslib import Q, F, O

CODE_A = {
    "a": "for (int i = 0; i < n; i++)\n  for (int j = 1; j < n * n; j *= 4)\n    sum++;",
    "b": "for (int i = 0; i < n * n; i++) {\n  if (i % 5 == 0) {\n    for (int j = 0; j < i; j++) sum++;\n  } else {\n"
         "    for (int k = 0; k < n; k++) sum += n;\n  }\n}",
    "c": "for (int i = 0; i < n; i++)\n  for (int j = 0; j < i; j++)\n    for (int k = 0; k < n * n; k++)\n      sum++;",
}
CODE_B = {
    "a": "for (int i = 1; i <= n; i++)\n  for (int j = 1; j <= n; j++)\n    for (int k = 1; k <= i * j; k++)\n      sum++;",
    "b": "for (int i = 0; i < n; i++)\n  for (int j = 0; j < n * n; j++)\n    for (int k = 0; k < j; k++)\n      sum++;",
    "c": "for (int i = 1; i <= n; i *= 2)\n  for (int j = 1; j <= n; j *= 3)\n    for (int k = 1; k <= n; k++)\n      sum++;",
}


def theta(src, part, code, accept, why):
    return F(src, (f"III.1 ({part}) Determine Θ of this code fragment (average case). Θ(____)",
                   f"III.1 ({part}) Tentukan Θ dari fragmen kode ini (kasus rata-rata). Θ(____)"), accept, why, code=code)


PAPER_A = {
    "chapter": {"en": "Exam Review: 2024 Paper A (sample)", "id": "Review Ujian: 2024 Paper A (contoh)"},
    "note": {"en": "Paper A is the sample exam handed out mid-course: 100 points, 120 minutes, closed book. I: 5 MC (10), "
                   "II: 5 blanks (10), III: 6 problems × 10, IV: 2 C++ functions × 10. Solve on paper first. "
                   "Answers were rechecked with Python.",
             "id": "Paper A adalah contoh ujian yang dibagikan di tengah semester: 100 poin, 120 menit, closed book. I: 5 PG "
                   "(10), II: 5 isian (10), III: 6 soal × 10, IV: 2 fungsi C++ × 10. Kerjakan di kertas dulu. "
                   "Jawaban sudah dicek ulang dengan Python."},
    "questions": [
        Q("I(1)", ("Circular queue, array size 6, front at the 2nd position, rear at the 4th (indexing from 0). Enqueue two "
                   "elements, then dequeue one. Where are front and rear?",
                   "Circular queue, array berukuran 6, front di posisi ke-2, rear di posisi ke-4 (indeks mulai 0). Enqueue dua "
                   "elemen, lalu dequeue satu. Di mana front dan rear?"),
          ["Front 3rd, Rear 6th", "Front 3rd, Rear 0th", "Front 1st, Rear 5th", "Front 0th, Rear 4th"], 1,
          ("[NOTE] The wording is loose; read the positions as indexes 2 and 4. rear 4 → 5 → (5+1) % 6 = 0, front 2 → 3. "
           "'6th' forgets the % size. After the two enqueues the queue is full: (0 + 2) % 6 = 2 = front.",
           "[NOTE] Kalimatnya kurang jelas; baca posisi sebagai indeks 2 dan 4. rear 4 → 5 → (5+1) % 6 = 0, front 2 → 3. "
           "'6th' lupa % size. Setelah dua enqueue queue penuh: (0 + 2) % 6 = 2 = front.")),
        Q("I(2)", ("push(1), push(2), pop(), push(3), push(4), pop(), pop(). What is on top?",
                   "push(1), push(2), pop(), push(3), push(4), pop(), pop(). Apa yang di top?"),
          ["1", "3", ("None (empty)", "Tidak ada (kosong)"), "4"], 0,
          ("[1] → [1,2] → [1] → [1,3] → [1,3,4] → [1,3] → [1]. 4 pushes, 3 pops: one element is left.",
           "[1] → [1,2] → [1] → [1,3] → [1,3,4] → [1,3] → [1]. 4 push, 3 pop: tersisa satu elemen.")),
        Q("I(3)", ("n2 = nodes with 2 children, n1 = with 1 child, n0 = leaves. Which always holds for a binary tree?",
                   "n2 = node dengan 2 anak, n1 = dengan 1 anak, n0 = leaf. Mana yang selalu benar untuk pohon biner?"),
          ["n0 = n2 + 1", "n1 = n2 + 1", "n0 = n1 + 1", "n0 = n1 = n2"], 0,
          ("Count edges twice: n0 + n1 + n2 − 1 = n1 + 2n2, so n0 = n2 + 1. A single node breaks B; root + two leaves breaks C and D.",
           "Hitung edge dua kali: n0 + n1 + n2 − 1 = n1 + 2n2, jadi n0 = n2 + 1. Satu node mematahkan B; root + dua leaf mematahkan C dan D.")),
        Q("I(4)", ("A simple graph has every vertex degree ≥ 3 and |V| = n. A lower bound for |E|?",
                   "Graf sederhana, setiap derajat vertex ≥ 3 dan |V| = n. Batas bawah |E|?"),
          ["n − 3", "n/3", "3n", "3n/2"], 3,
          ("Σ deg = 2|E| ≥ 3n → |E| ≥ 3n/2 (reached by K4: 4 vertices, 6 edges). 3n is not a lower bound: K4 has 6 < 12.",
           "Σ deg = 2|E| ≥ 3n → |E| ≥ 3n/2 (dicapai K4: 4 vertex, 6 edge). 3n bukan batas bawah: K4 punya 6 < 12.")),
        Q("I(5)", ("Heap sort on n elements: the time to build the initial heap is?", "Heap sort pada n elemen: waktu membangun heap awal?"),
          ["O(n)", "O(n log n)", "O(log n)", "O(n²)"], 0,
          ("buildHeap siftdowns from n/2 − 1 to 0; Σ k·n/2^(k+1) = Θ(n). n log n is n inserts or the whole heapsort.",
           "buildHeap melakukan siftdown dari n/2 − 1 ke 0; Σ k·n/2^(k+1) = Θ(n). n log n adalah n kali insert atau seluruh heapsort.")),
        F("II(1)", ("Searching for an element in a sorted linked list takes ____ time (big-O).",
                    "Mencari elemen di linked list terurut butuh waktu ____ (big-O)."),
          ["O(n)", "Θ(n)", "n"], ("No random access → no binary search; sortedness only lets you stop early.",
                                   "Tanpa akses acak → tidak bisa binary search; keterurutan hanya membuat bisa berhenti lebih awal.")),
        F("II(2)", ("A full binary tree with n leaves has ____ nodes.", "Full binary tree dengan n leaf punya ____ node."),
          ["2n-1", "2n−1"], ("n1 = 0 and n0 = n2 + 1 → n2 = n − 1 → total 2n − 1.", "n1 = 0 dan n0 = n2 + 1 → n2 = n − 1 → total 2n − 1.")),
        O("II(3)", ("Give the conditions for a full and an empty circular queue (front = start, rear = end, size = array size).",
                    "Tulis kondisi circular queue penuh dan kosong (front = awal, rear = akhir, size = ukuran array)."),
          ("Slide convention (rear = last element): full front == (rear + 2) % size; empty front == (rear + 1) % size. If rear "
           "points one past the last element: full (rear + 1) % size == front; empty front == rear. Say which one you use.",
           "Konvensi slide (rear = elemen terakhir): penuh front == (rear + 2) % size; kosong front == (rear + 1) % size. Kalau "
           "rear menunjuk satu setelah elemen terakhir: penuh (rear + 1) % size == front; kosong front == rear. Sebutkan yang kamu pakai.")),
        F("II(4)", ("Quick sort on n elements: the number of swaps in the worst case is Θ(____).",
                    "Quick sort pada n elemen: jumlah swap di kasus terburuk Θ(____)."),
          ["n^2", "n²", "n2"], ("[NOTE] Expected answer n² (quicksort's worst case). Counted literally, the slide partition "
                                "does fewer swaps; if there is room, add one sentence about that.",
                                "[NOTE] Jawaban yang diharapkan n² (kasus terburuk quicksort). Kalau dihitung harfiah, partisi di "
                                "slide melakukan lebih sedikit swap; kalau ada tempat, tambahkan satu kalimat soal itu.")),
        F("II(5)", ("To check whether a directed graph has cycles we can use the ____ algorithm.",
                    "Untuk mengecek apakah graf berarah punya cycle, kita bisa memakai algoritma ____."),
          ["topological sort", "topological", "toposort", "DFS"],
          ("Topological sort outputs fewer than |V| vertices if there is a cycle. DFS with a back edge also works.",
           "Topological sort mengeluarkan kurang dari |V| vertex kalau ada cycle. DFS dengan back edge juga bisa.")),
        theta("III.1", "a", CODE_A["a"], ["n log n", "nlogn"],
              ("j = 1, 4, 16, … < n²: log₄(n²) = log₂ n iterations, times n. Count check: n = 100 → 700.",
               "j = 1, 4, 16, … < n²: log₄(n²) = log₂ n iterasi, dikali n. Cek hitungan: n = 100 → 700.")),
        theta("III.1", "b", CODE_A["b"], ["n^4", "n⁴", "n4"],
              ("Every 5th i runs i times: Σ ≈ n⁴/10. The other i run n times: ≈ 4n³/5. n⁴ wins. n = 100 → 10,795,000.",
               "Setiap i ke-5 berjalan i kali: Σ ≈ n⁴/10. i lainnya n kali: ≈ 4n³/5. n⁴ menang. n = 100 → 10.795.000.")),
        theta("III.1", "c", CODE_A["c"], ["n^4", "n⁴", "n4"],
              ("Σ i · n² for i < n = n² · n(n−1)/2 = Θ(n⁴). n = 10 → 4500.", "Σ i · n² untuk i < n = n² · n(n−1)/2 = Θ(n⁴). n = 10 → 4500.")),
        O("III.2", ("Frequencies a10 b15 c20 d30 e35 f40 g50 h60. Build the Huffman tree, give the codes, and compare the bits "
                    "with a fixed-length code.",
                    "Frekuensi a10 b15 c20 d30 e35 f40 g50 h60. Bangun pohon Huffman, tulis kodenya, dan bandingkan jumlah bit "
                    "dengan kode panjang tetap."),
          ("Merges: a+b=25, c+25=45, d+e=65, f+45=85, g+h=110, 65+85=150, 110+150=260. Codes (left 0): g 00, h 01, d 100, e 101, "
           "f 110, c 1110, a 11110, b 11111. WPL = 740 bits per 260 characters (≈ 2.85 per char) vs 3 bits fixed = 780: 40 bits "
           "or ≈ 5.1 % fewer.",
           "Penggabungan: a+b=25, c+25=45, d+e=65, f+45=85, g+h=110, 65+85=150, 110+150=260. Kode (kiri 0): g 00, h 01, d 100, "
           "e 101, f 110, c 1110, a 11110, b 11111. WPL = 740 bit per 260 karakter (≈ 2,85 per karakter) vs 3 bit tetap = 780: "
           "40 bit atau ≈ 5,1 % lebih sedikit.")),
        O("III.3", ("Table size 10, h(x) = (3x + 5) % 10, linear probing. Insert 12, 25, 37, 49, 52, 64, 76, 88, 91, 103. "
                    "Show the table, then search 91.",
                    "Tabel ukuran 10, h(x) = (3x + 5) % 10, linear probing. Sisipkan 12, 25, 37, 49, 52, 64, 76, 88, 91, 103. "
                    "Tunjukkan tabelnya, lalu cari 91."),
          ("Slots 0–9: 25, 12, 49, 52, 76, 103, 37, 64, 91, 88. Collisions: 52 (h=1 → 2 → 3), 76 (h=3 → 4), 103 (h=4 → 5); "
           "14 probes in total. Search 91: h = 278 % 10 = 8, slot 8 holds 91 → found in 1 probe.",
           "Slot 0–9: 25, 12, 49, 52, 76, 103, 37, 64, 91, 88. Tabrakan: 52 (h=1 → 2 → 3), 76 (h=3 → 4), 103 (h=4 → 5); "
           "total 14 probe. Cari 91: h = 278 % 10 = 8, slot 8 berisi 91 → ketemu dalam 1 probe.")),
        F("III.4", ("Preorder ABDECFGHIJKLMNO, inorder DBEAFCGHIKJLNMO. Write the level-order traversal.",
                    "Preorder ABDECFGHIJKLMNO, inorder DBEAFCGHIKJLNMO. Tulis traversal level-order."),
          ["ABCDEFGHIJKLMNO"], ("Tree: A(B(D,E), C(F, G)); G → right H → right I → right J(K, L); L → right M(N, O). "
                                "Level by level it is alphabetical. Postorder: DEBFKNOMLJIHGCA.",
                                "Pohon: A(B(D,E), C(F, G)); G → kanan H → kanan I → kanan J(K, L); L → kanan M(N, O). "
                                "Level demi level hasilnya urut abjad. Postorder: DEBFKNOMLJIHGCA.")),
        O("III.5", ("Directed graph v1→v2, v1→v3, v2→v4, v2→v5, v3→v6, v3→v7, v4→v8, v5→v9, v6→v10, v7→v10, v8→v9, v9→v10. "
                    "Give the BFS tree from v1 and one topological order.",
                    "Graf berarah v1→v2, v1→v3, v2→v4, v2→v5, v3→v6, v3→v7, v4→v8, v5→v9, v6→v10, v7→v10, v8→v9, v9→v10. "
                    "Tulis pohon BFS dari v1 dan satu urutan topologis."),
          ("BFS order v1 … v10; tree edges (v1,v2) (v1,v3) (v2,v4) (v2,v5) (v3,v6) (v3,v7) (v4,v8) (v5,v9) (v6,v10). "
           "Non-tree: (v7,v10) (v8,v9) (v9,v10). Topological (queue method): v1, v2, v3, v4, v5, v6, v7, v8, v9, v10.",
           "Urutan BFS v1 … v10; edge pohon (v1,v2) (v1,v3) (v2,v4) (v2,v5) (v3,v6) (v3,v7) (v4,v8) (v5,v9) (v6,v10). "
           "Bukan pohon: (v7,v10) (v8,v9) (v9,v10). Topologis (metode queue): v1, v2, v3, v4, v5, v6, v7, v8, v9, v10.")),
        O("III.6", ("Heap sort [15, 9, 25, 7, 30, 12, 35, 5, 40, 3, 45, 1, 50, 2, 55]. Show buildHeap and the first removals.",
                    "Heap sort [15, 9, 25, 7, 30, 12, 35, 5, 40, 3, 45, 1, 50, 2, 55]. Tunjukkan buildHeap dan pengambilan pertama."),
          ("buildHeap (siftdown i = 6 … 0, 10 swaps): [55, 45, 50, 40, 30, 15, 35, 5, 7, 3, 9, 1, 12, 2, 25]. "
           "Remove 55 → heap [50, 45, 35, 40, 30, 15, 25, 5, 7, 3, 9, 1, 12, 2] | 55. Remove 50 → [45, 40, 35, 7, 30, 15, 25, 5, 2, 3, 9, 1, 12] | 50 55. "
           "Remove 45 → [40, 30, 35, 7, 12, 15, 25, 5, 2, 3, 9, 1] | 45 50 55. Continue until sorted: 1 2 3 5 7 9 12 15 25 30 35 40 45 50 55.",
           "buildHeap (siftdown i = 6 … 0, 10 swap): [55, 45, 50, 40, 30, 15, 35, 5, 7, 3, 9, 1, 12, 2, 25]. "
           "Ambil 55 → heap [50, 45, 35, 40, 30, 15, 25, 5, 7, 3, 9, 1, 12, 2] | 55. Ambil 50 → [45, 40, 35, 7, 30, 15, 25, 5, 2, 3, 9, 1, 12] | 50 55. "
           "Ambil 45 → [40, 30, 35, 7, 12, 15, 25, 5, 2, 3, 9, 1] | 45 50 55. Lanjutkan sampai terurut: 1 2 3 5 7 9 12 15 25 30 35 40 45 50 55.")),
        O("IV.1", ("Write countLeaves(BinNode<Elem>* root), recursive.", "Tulis countLeaves(BinNode<Elem>* root), rekursif."),
          ("if (root == NULL) return 0; if (root->isLeaf()) return 1; return countLeaves(root->left()) + countLeaves(root->right()); "
           "— Θ(n). For the III.4 tree it returns 6.",
           "if (root == NULL) return 0; if (root->isLeaf()) return 1; return countLeaves(root->left()) + countLeaves(root->right()); "
           "— Θ(n). Untuk pohon III.4 hasilnya 6.")),
        O("IV.2", ("Write insertionSortLinkedList(ListNode<Elem>* head) that sorts a singly linked list in place.",
                   "Tulis insertionSortLinkedList(ListNode<Elem>* head) yang mengurutkan singly linked list secara in place."),
          ("head is passed by value, so move values, not nodes. Keep 'last' = end of the sorted part. For cur = last->next: if "
           "cur->data ≥ last->data, last = cur. Else find the first p from head with p->data > key, shift the values p…last one "
           "node right (carry the value along), write key into p, and set last = cur. Θ(n²) worst, Θ(n) on sorted input, O(1) space, stable.",
           "head dikirim by value, jadi pindahkan nilai, bukan node. Simpan 'last' = akhir bagian terurut. Untuk cur = last->next: "
           "kalau cur->data ≥ last->data, last = cur. Kalau tidak, cari p pertama dari head dengan p->data > key, geser nilai p…last "
           "satu node ke kanan (bawa nilainya), tulis key ke p, lalu last = cur. Θ(n²) terburuk, Θ(n) untuk input terurut, ruang O(1), stabil.")),
    ],
}

PAPER_B = {
    "chapter": {"en": "Exam Review: 2024 Paper B", "id": "Review Ujian: 2024 Paper B"},
    "note": {"en": "2024–2025-1 Paper B, same format as Paper A (100 points, 120 minutes). It covers the whole course, including "
                   "2-3 trees, Dijkstra and Kruskal. Answers were rechecked with Python.",
             "id": "2024–2025-1 Paper B, format sama dengan Paper A (100 poin, 120 menit). Mencakup seluruh materi, termasuk "
                   "2-3 tree, Dijkstra, dan Kruskal. Jawaban sudah dicek ulang dengan Python."},
    "questions": [
        Q("I(1)", ("Doubly linked list: insert newNode after nodeA. Which sequence is correct?",
                   "Doubly linked list: sisipkan newNode setelah nodeA. Urutan mana yang benar?"),
          ["newNode->next = nodeA; newNode->prev = nodeA->next; nodeA->prev = newNode; nodeA->next->next = newNode;",
           "nodeA->next = newNode; newNode->prev = nodeA; newNode->next = nodeA->next; nodeA->next->prev = newNode;",
           "nodeA->next->prev = newNode; newNode->next = nodeA->next; newNode->prev = nodeA; nodeA->next = newNode;",
           "newNode->prev = nodeA; newNode->next = nodeA->next; nodeA->next = newNode; nodeA->next->prev = newNode;"], 2,
          ("(C) uses nodeA->next (= B) twice before overwriting it. (D) is the trap: its last line sets newNode->prev = newNode. "
           "(B) loses B at once.",
           "(C) memakai nodeA->next (= B) dua kali sebelum menimpanya. (D) jebakan: baris terakhirnya membuat newNode->prev = "
           "newNode. (B) langsung kehilangan B.")),
        Q("I(2)", ("BST insert order 5, 3, 7, 2, 4, 6, 8. In-order traversal?", "Urutan sisip BST 5, 3, 7, 2, 4, 6, 8. Traversal in-order?"),
          ["5, 3, 2, 4, 7, 6, 8", "2, 3, 4, 5, 6, 7, 8", "8, 7, 6, 5, 4, 3, 2", "3, 2, 4, 5, 7, 6, 8"], 1,
          ("In-order of a BST is always sorted. (A) is the pre-order.", "In-order BST selalu terurut. (A) adalah pre-order.")),
        Q("I(3)", ("A full binary tree has 32 leaves. Total nodes?", "Full binary tree punya 32 leaf. Total node?"),
          ["61", "62", "63", "64"], 2, ("I = L − 1 = 31, n = 63. Full trees have an odd node count.", "I = L − 1 = 31, n = 63. Full tree punya jumlah node ganjil.")),
        Q("I(4)", ("Kruskal on (A,B,3), (A,C,4), (B,C,2), (B,D,5), (C,D,6). Which edge is the THIRD one added?",
                   "Kruskal pada (A,B,3), (A,C,4), (B,C,2), (B,D,5), (C,D,6). Edge mana yang ditambahkan KETIGA?"),
          ["(A, B, 3)", "(A, C, 4)", "(B, D, 5)", "(C, D, 6)"], 2,
          ("(B,C,2) ✓, (A,B,3) ✓, (A,C,4) ✗ cycle A-B-C, (B,D,5) ✓ third. (A,C,4) is the third edge considered, but rejected.",
           "(B,C,2) ✓, (A,B,3) ✓, (A,C,4) ✗ cycle A-B-C, (B,D,5) ✓ ketiga. (A,C,4) edge ketiga yang dicek, tapi ditolak.")),
        Q("I(5)", ("Insertion sort on A = [5,3,4,6,2]. The array after the third iteration?",
                   "Insertion sort pada A = [5,3,4,6,2]. Array setelah iterasi ketiga?"),
          ["[3, 4, 5, 2, 6]", "[3, 4, 5, 6, 2]", "[3, 5, 4, 6, 2]", "[2, 3, 4, 5, 6]"], 1,
          ("[NOTE] The original drops which element is inserted; iteration i = after inserting A[i]. i=1 [3,5,4,6,2], "
           "i=2 [3,4,5,6,2], i=3 (6 stays) [3,4,5,6,2]. (A) is halfway through iteration 4.",
           "[NOTE] Soal aslinya tidak menyebut elemen yang disisipkan; iterasi i = setelah menyisipkan A[i]. i=1 [3,5,4,6,2], "
           "i=2 [3,4,5,6,2], i=3 (6 tetap) [3,4,5,6,2]. (A) adalah keadaan di tengah iterasi 4.")),
        O("II(1)", ("A complete binary tree of height h has how many nodes?", "Complete binary tree dengan height h punya berapa node?"),
          ("2^(h−1) ≤ n ≤ 2^h − 1 (height = number of levels): the last level has 1 to 2^(h−1) nodes.",
           "2^(h−1) ≤ n ≤ 2^h − 1 (height = jumlah level): level terakhir berisi 1 sampai 2^(h−1) node.")),
        F("II(2)", ("Reversing the first m nodes of a linked list of n nodes (m ≤ n): Θ(____).",
                    "Membalik m node pertama linked list berisi n node (m ≤ n): Θ(____)."),
          ["m"], ("m pointer reversals, O(1) each; the rest is reattached once.", "m kali membalik pointer, masing-masing O(1); sisanya disambung sekali.")),
        F("II(3)", ("Post-order DECBFA, in-order DBCEAF. Pre-order?", "Post-order DECBFA, in-order DBCEAF. Pre-order?"),
          ["ABDCEF"], ("Root A; left: root B, left D, right C with right child E; right F.", "Root A; kiri: root B, kiri D, kanan C dengan anak kanan E; kanan F.")),
        F("II(4)", ("Insertion sort, n elements: number of comparisons in the best case?", "Insertion sort, n elemen: jumlah perbandingan di kasus terbaik?"),
          ["n-1", "n−1"], ("Sorted input: one comparison per i = 1 … n−1.", "Input terurut: satu perbandingan per i = 1 … n−1.")),
        F("II(5)", ("Undirected G with 2024 nodes, two connected components, each a tree. Number of edges?",
                    "G tak berarah dengan 2024 node, dua komponen terhubung, masing-masing pohon. Jumlah edge?"),
          ["2022"], ("Each tree has (its nodes − 1) edges: 2024 − 2.", "Setiap pohon punya (jumlah node − 1) edge: 2024 − 2.")),
        theta("III.1", "a", CODE_B["a"], ["n^4", "n⁴", "n4"],
              ("Σ i·j = (n(n+1)/2)² = Θ(n⁴). n = 10 → 3025.", "Σ i·j = (n(n+1)/2)² = Θ(n⁴). n = 10 → 3025.")),
        theta("III.1", "b", CODE_B["b"], ["n^5", "n⁵", "n5"],
              ("Σ_{j<n²} j = n²(n²−1)/2 per i, times n → Θ(n⁵). n = 10 → 49,500.", "Σ_{j<n²} j = n²(n²−1)/2 per i, dikali n → Θ(n⁵). n = 10 → 49.500.")),
        theta("III.1", "c", CODE_B["c"], ["n log^2 n", "nlog^2n", "n log² n", "n log n log n", "n (log n)^2"],
              ("i doubles (log₂ n), j triples (log₃ n), k runs n: Θ(n log² n) — the two logs multiply.",
               "i dikali 2 (log₂ n), j dikali 3 (log₃ n), k jalan n: Θ(n log² n) — dua log-nya dikalikan.")),
        O("III.2", ("BST from 50, 30, 20, 40, 70, 60, 80, 90, 10, 15: draw it, give the pre-order, then delete 40.",
                    "BST dari 50, 30, 20, 40, 70, 60, 80, 90, 10, 15: gambar, tulis pre-order, lalu hapus 40."),
          ("50(30(20(10(—,15), —), 40), 70(60, 80(—, 90))). Pre-order 50 30 20 10 15 40 70 60 80 90. 40 is a leaf: set 30->right = NULL.",
           "50(30(20(10(—,15), —), 40), 70(60, 80(—, 90))). Pre-order 50 30 20 10 15 40 70 60 80 90. 40 adalah leaf: set 30->right = NULL.")),
        O("III.3", ("Table size 15, h(x) = (5x + 3) % 10, quadratic probing p(k,i) = i². Insert 23, 31, 42, 57, 68, 73, 85, 94, "
                    "106, 112. Show the table, then search 94.",
                    "Tabel ukuran 15, h(x) = (5x + 3) % 10, quadratic probing p(k,i) = i². Sisipkan 23, 31, 42, 57, 68, 73, 85, 94, "
                    "106, 112. Tunjukkan tabelnya, lalu cari 94."),
          ("[NOTE] Flawed question: h uses % 10 but M = 15, and h only gives 3 or 8. Table: 2:73, 3:42, 4:68, 7:94, 8:23, 9:31, "
           "12:57, 13:106, 14:85. 112 cannot be inserted: i² % 15 ∈ {0,1,4,6,9,10}, so from 3 it only reaches 3, 4, 7, 9, 12, 13, "
           "all full. Search 94: h = 3 (42) → 4 (68) → 7 = 94: 3 probes. Write this note in the exam.",
           "[NOTE] Soal cacat: h memakai % 10 tapi M = 15, dan h hanya menghasilkan 3 atau 8. Tabel: 2:73, 3:42, 4:68, 7:94, 8:23, "
           "9:31, 12:57, 13:106, 14:85. 112 tidak bisa disisipkan: i² % 15 ∈ {0,1,4,6,9,10}, jadi dari 3 hanya bisa ke 3, 4, 7, 9, "
           "12, 13, semuanya penuh. Cari 94: h = 3 (42) → 4 (68) → 7 = 94: 3 probe. Tulis catatan ini di ujian.")),
        O("III.4", ("Graph E = (v1,v2,3) (v1,v3,5) (v2,v4,7) (v2,v5,4) (v3,v6,6) (v3,v7,9) (v4,v8,2) (v5,v6,1) (v6,v7,2) (v6,v8,3). "
                    "Dijkstra from v1 and Kruskal's MST.",
                    "Graf E = (v1,v2,3) (v1,v3,5) (v2,v4,7) (v2,v5,4) (v3,v6,6) (v3,v7,9) (v4,v8,2) (v5,v6,1) (v6,v7,2) (v6,v8,3). "
                    "Dijkstra dari v1 dan MST Kruskal."),
          ("Dijkstra visits v1, v2, v3, v5, v6, v4, v7, v8; distances v2 3, v3 5, v4 10, v5 7, v6 8, v7 10, v8 11. Kruskal: "
           "(v5,v6,1) (v4,v8,2) (v6,v7,2) (v1,v2,3) (v6,v8,3) (v2,v5,4) (v1,v3,5); total 20.",
           "Dijkstra mengunjungi v1, v2, v3, v5, v6, v4, v7, v8; jarak v2 3, v3 5, v4 10, v5 7, v6 8, v7 10, v8 11. Kruskal: "
           "(v5,v6,1) (v4,v8,2) (v6,v7,2) (v1,v2,3) (v6,v8,3) (v2,v5,4) (v1,v3,5); total 20.")),
        O("III.5", ("Insert 10, 20, …, 120 into an empty 2-3 tree. Draw the final tree and search 120.",
                    "Sisipkan 10, 20, …, 120 ke 2-3 tree kosong. Gambar pohon akhirnya dan cari 120."),
          ("Splits at 30 (root 20), 50 (root 20 40), 70 (root splits → 40 with children 20 and 60), 90, 110. Final: root [40 80]; "
           "children [20] [60] [100]; leaves [10] [30] [50] [70] [90] [110 120]. Search 120: root → right [100] → leaf: 3 nodes.",
           "Split di 30 (root 20), 50 (root 20 40), 70 (root pecah → 40 dengan anak 20 dan 60), 90, 110. Akhir: root [40 80]; "
           "anak [20] [60] [100]; leaf [10] [30] [50] [70] [90] [110 120]. Cari 120: root → kanan [100] → leaf: 3 node.")),
        O("III.6", ("General tree AB)D)E)G)H)I))C)F)): draw it, give the post-order, and convert it to a binary tree (LC/RS).",
                    "General tree AB)D)E)G)H)I))C)F)): gambar, tulis post-order, dan ubah ke binary tree (LC/RS)."),
          ("[NOTE] The string has one ')' too many (9 letters, 10 marks). Reading: A has children B, C, F; B has D, E, G, H, I. "
           "Post-order D E G H I B C F A. LC/RS: A.left = B; B.left = D, B.right = C; D → E → G → H → I by right pointers; C.right = F.",
           "[NOTE] String-nya kelebihan satu ')' (9 huruf, 10 tanda). Bacaan: A punya anak B, C, F; B punya D, E, G, H, I. "
           "Post-order D E G H I B C F A. LC/RS: A.left = B; B.left = D, B.right = C; D → E → G → H → I lewat pointer kanan; C.right = F.")),
        O("IV.1", ("Write findShortestPath(graph, numVertices, source, destination) returning the path as an array ending with −1.",
                   "Tulis findShortestPath(graph, numVertices, source, destination) yang mengembalikan jalur sebagai array berakhir −1."),
          ("BFS from source with visited[] and parent[] (all −1). On discovering w from v: parent[w] = v. If destination is never "
           "reached, return {−1}. Else count the path length by following parent from destination, fill the array backwards, and "
           "end it with −1. Θ(V²) with an adjacency matrix.",
           "BFS dari source dengan visited[] dan parent[] (semua −1). Saat menemukan w dari v: parent[w] = v. Kalau destination "
           "tidak tercapai, kembalikan {−1}. Kalau tercapai, hitung panjang jalur dengan mengikuti parent dari destination, isi "
           "array dari belakang, dan akhiri dengan −1. Θ(V²) dengan adjacency matrix.")),
        O("IV.2", ("Write mergeSortLinkedList(head) for a singly linked list.", "Tulis mergeSortLinkedList(head) untuk singly linked list."),
          ("Base: 0 or 1 node. Split with slow/fast pointers (slow = head, fast = head->next), cut after slow, sort both halves "
           "recursively, and merge iteratively with a dummy head, taking the smaller (≤ keeps it stable). Θ(n log n), O(log n) stack.",
           "Basis: 0 atau 1 node. Bagi dengan pointer slow/fast (slow = head, fast = head->next), potong setelah slow, urutkan "
           "kedua bagian secara rekursif, lalu merge secara iteratif dengan dummy head, ambil yang lebih kecil (≤ menjaga stabil). "
           "Θ(n log n), stack O(log n).")),
    ],
}

QUIZZES = [PAPER_A, PAPER_B]
