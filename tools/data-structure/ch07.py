"""Chapter 7. Internal Sorting. No PPT yet: written from the classmate's guide (lesson 7) and Shaffer."""
from dslib import S, D, Q, F, O

CHAPTER = ("7. Internal Sorting", "7. Pengurutan Internal (Internal Sorting)")
QUIZ_CHAPTER = ("Chapter 7. Internal Sorting", "Bab 7. Pengurutan Internal")
SRC = "Guide L7"

SLIDES = [
    D("WHAT", ("Sorting: Terms", "Sorting: Istilah"),
      ("Internal sort: all data in memory. Stable: equal keys keep their original order. In place: only O(1) extra memory.",
       "Internal sort: semua data di memori. Stabil: key yang sama tetap dalam urutan aslinya. In place: hanya butuh "
       "memori tambahan O(1)."),
      ("Sorting a class by grade, where students with the same grade stay in alphabetical order. That is stable.",
       "Mengurutkan kelas berdasarkan nilai, di mana siswa dengan nilai sama tetap urut abjad. Itu stabil."),
      ("[(B, 2), (A, 1), (C, 2)] sorted by number. Stable → (A, 1), (B, 2), (C, 2). An unstable sort may give "
       "(A, 1), (C, 2), (B, 2).",
       "[(B, 2), (A, 1), (C, 2)] diurutkan menurut angka. Stabil → (A, 1), (B, 2), (C, 2). Sort tidak stabil bisa "
       "menghasilkan (A, 1), (C, 2), (B, 2)."),
      ("Stability matters when you sort by several keys one after another, as radix sort does. We measure a sort by "
       "its comparisons and its swaps.",
       "Stabil itu penting saat mengurutkan dengan beberapa key berturut-turut, seperti radix sort. Kita mengukur sort "
       "dari jumlah perbandingan dan pertukarannya (swap)."),
      (("What does 'stable' mean?", "Equal keys keep their original order."),
       ("Apa arti 'stabil'?", "Key yang sama tetap dalam urutan aslinya."))),
    D("HOW", ("Insertion Sort", "Insertion Sort"),
      ("Take the next element and slide it left into the sorted part. Iteration i ends when A[0..i] is sorted.",
       "Ambil elemen berikutnya dan geser ke kiri masuk ke bagian yang sudah terurut. Iterasi i selesai saat A[0..i] terurut."),
      ("Sorting the playing cards in your hand: pick up the next card and slide it into the right spot.",
       "Menyusun kartu di tanganmu: ambil kartu berikutnya dan selipkan ke tempat yang pas."),
      ("[5, 3, 4, 6, 2]: i = 1 → [3, 5, 4, 6, 2]; i = 2 → [3, 4, 5, 6, 2]; i = 3 → 6 stays; i = 4 → 2 slides to the "
       "front → [2, 3, 4, 5, 6].",
       "[5, 3, 4, 6, 2]: i = 1 → [3, 5, 4, 6, 2]; i = 2 → [3, 4, 5, 6, 2]; i = 3 → 6 diam; i = 4 → 2 bergeser ke depan "
       "→ [2, 3, 4, 5, 6]."),
      ("Each element slides past every bigger element before it. Sorted input: one comparison each → n − 1, Θ(n). "
       "Reverse input: element i slides i places → n(n−1)/2, Θ(n²). Average Θ(n²). It is stable and in place.",
       "Setiap elemen bergeser melewati semua elemen yang lebih besar di depannya. Input terurut: satu perbandingan "
       "masing-masing → n − 1, Θ(n). Input terbalik: elemen i bergeser i tempat → n(n−1)/2, Θ(n²). Rata-rata Θ(n²). "
       "Stabil dan in place."),
      (("[5,3,4,6,2]: the state after iteration 2?", "[3,4,5,6,2]."),
       ("[5,3,4,6,2]: keadaan setelah iterasi 2?", "[3,4,5,6,2].")),
      code="for (int i = 1; i < n; i++)\n  for (int j = i; (j > 0) && (A[j] < A[j-1]); j--)\n    swap(A, j, j-1);"),
    D("HOW", ("Bubble Sort and Selection Sort", "Bubble Sort dan Selection Sort"),
      ("Bubble: swap neighbours that are out of order, pass after pass. Selection: find the minimum of the rest and "
       "swap it into place once.",
       "Bubble: tukar tetangga yang salah urut, pass demi pass. Selection: cari minimum dari sisanya lalu tukar ke "
       "tempatnya sekali."),
      ("Bubble is bubbles rising one step at a time. Selection is picking the shortest remaining person each time to "
       "stand at the front of the line.",
       "Bubble seperti gelembung yang naik satu langkah demi satu langkah. Selection seperti memilih orang terpendek "
       "yang tersisa setiap kali untuk berdiri di depan barisan."),
      ("Selection on [3, 1, 2]: pass 0 finds min 1 → swap with 3 → [1, 3, 2]; pass 1 finds min 2 → swap → [1, 2, 3]. "
       "3 comparisons, 2 swaps.",
       "Selection pada [3, 1, 2]: pass 0 menemukan min 1 → tukar dengan 3 → [1, 3, 2]; pass 1 menemukan min 2 → tukar "
       "→ [1, 2, 3]. 3 perbandingan, 2 swap."),
      ("Both always scan the rest of the array: (n−1) + (n−2) + … + 1 = n(n−1)/2 comparisons, Θ(n²), even on sorted "
       "input. Selection does only n − 1 swaps, useful when moving a record is expensive, but it is not stable.",
       "Keduanya selalu memindai sisa array: (n−1) + (n−2) + … + 1 = n(n−1)/2 perbandingan, Θ(n²), bahkan untuk input "
       "terurut. Selection hanya melakukan n − 1 swap, berguna kalau memindahkan record mahal, tapi tidak stabil."),
      (("Which simple sort does the fewest swaps?", "Selection sort (n − 1)."),
       ("Sort sederhana mana yang paling sedikit swap?", "Selection sort (n − 1)."))),
    D("WHY", ("Why the Simple Sorts Are Θ(n²)", "Kenapa Sort Sederhana Θ(n²)"),
      ("An inversion is a pair in the wrong order. Swapping two neighbours fixes exactly one inversion.",
       "Inversi adalah pasangan yang salah urut. Menukar dua tetangga memperbaiki tepat satu inversi."),
      ("Untangling knots in a rope one by one: each small move undoes only one knot.",
       "Mengurai simpul tali satu per satu: setiap gerakan kecil hanya membuka satu simpul."),
      ("[3, 1, 2]: the pairs (3, 1) and (3, 2) are wrong → 2 inversions. Insertion sort does exactly 2 swaps on it.",
       "[3, 1, 2]: pasangan (3, 1) dan (3, 2) salah → 2 inversi. Insertion sort melakukan tepat 2 swap."),
      ("A random array has about n(n−1)/4 inversions (half of all pairs). If one swap fixes one inversion, that is "
       "Θ(n²) swaps. To be faster, a sort must move elements far in one step, like Shellsort, quicksort and mergesort do.",
       "Array acak punya sekitar n(n−1)/4 inversi (separuh dari semua pasangan). Kalau satu swap memperbaiki satu "
       "inversi, berarti Θ(n²) swap. Agar lebih cepat, sort harus memindahkan elemen jauh dalam satu langkah, seperti "
       "Shellsort, quicksort, dan mergesort."),
      (("How many inversions does [3,1,2] have?", "2: (3,1) and (3,2)."),
       ("Berapa inversi [3,1,2]?", "2: (3,1) dan (3,2)."))),
    D("HOW", ("Shellsort", "Shellsort"),
      ("Insertion-sort elements that are far apart first, then closer and closer, ending with an ordinary insertion sort.",
       "Lakukan insertion sort pada elemen yang berjauhan dulu, lalu makin dekat, diakhiri insertion sort biasa."),
      ("Tidying a room: first move the big things roughly into place, then fix the small details.",
       "Merapikan kamar: pindahkan barang besar kira-kira ke tempatnya dulu, baru rapikan detail kecil."),
      ("n = 8, increments 4, 2, 1 (Shaffer halves). With 4: sort the pairs (0, 4), (1, 5), (2, 6), (3, 7). With 2: sort "
       "positions 0, 2, 4, 6 and 1, 3, 5, 7. With 1: a normal insertion sort.",
       "n = 8, increment 4, 2, 1 (Shaffer membagi dua). Dengan 4: urutkan pasangan (0, 4), (1, 5), (2, 6), (3, 7). "
       "Dengan 2: urutkan posisi 0, 2, 4, 6 dan 1, 3, 5, 7. Dengan 1: insertion sort biasa."),
      ("A long jump removes many inversions at once. By the last pass the array is almost sorted, and insertion sort "
       "is fast on almost sorted data. Average about Θ(n^1.5). Not stable.",
       "Lompatan jauh menghilangkan banyak inversi sekaligus. Saat pass terakhir, array sudah hampir terurut, dan "
       "insertion sort cepat untuk data hampir terurut. Rata-rata sekitar Θ(n^1.5). Tidak stabil."),
      (("What is the last increment in Shellsort?", "1 (a plain insertion sort)."),
       ("Increment terakhir di Shellsort berapa?", "1 (insertion sort biasa)."))),
    D("HOW", ("Mergesort", "Mergesort"),
      ("Split the list in half, sort each half, then merge the two sorted halves.",
       "Bagi list jadi dua, urutkan tiap bagian, lalu gabungkan (merge) dua bagian yang sudah terurut."),
      ("Merging two sorted piles of exam papers: always take the smaller of the two top papers.",
       "Menggabungkan dua tumpukan kertas ujian yang sudah urut: selalu ambil kertas teratas yang lebih kecil."),
      ("[38, 27, 43, 3] → [38, 27] and [43, 3] → [27, 38] and [3, 43] → merge: 3, 27, 38, 43.",
       "[38, 27, 43, 3] → [38, 27] dan [43, 3] → [27, 38] dan [3, 43] → merge: 3, 27, 38, 43."),
      ("Halving gives log n levels, and each level merges n elements in total, so n log n, whatever the input. "
       "It is stable. The array version needs an extra array of size n; on a linked list it needs no extra array "
       "(find the middle with slow/fast pointers).",
       "Pembagian dua menghasilkan log n level, dan setiap level menggabungkan total n elemen, jadi n log n, apa pun "
       "inputnya. Stabil. Versi array butuh array tambahan berukuran n; di linked list tidak butuh array tambahan "
       "(cari tengah dengan pointer slow/fast)."),
      (("Mergesort's worst case?", "Θ(n log n)."), ("Kasus terburuk mergesort?", "Θ(n log n)."))),
    D("HOW", ("Quicksort", "Quicksort"),
      ("Pick a pivot (slides: A[(i+j)/2]), put smaller keys left and bigger keys right, then sort both sides.",
       "Pilih pivot (slide: A[(i+j)/2]), taruh key lebih kecil di kiri dan lebih besar di kanan, lalu urutkan kedua sisi."),
      ("A teacher says: 'Everyone shorter than Budi to the left, everyone taller to the right.' Then does the same in "
       "each group.",
       "Guru bilang: 'Semua yang lebih pendek dari Budi ke kiri, yang lebih tinggi ke kanan.' Lalu melakukan hal sama di "
       "setiap kelompok."),
      ("[5, 2, 8, 4, 9, 3, 7]: pivot A[(0+6)/2] = A[3] = 4 → left {2, 3}, right {5, 8, 9, 7}. Then sort each side "
       "the same way.",
       "[5, 2, 8, 4, 9, 3, 7]: pivot A[(0+6)/2] = A[3] = 4 → kiri {2, 3}, kanan {5, 8, 9, 7}. Lalu urutkan tiap sisi "
       "dengan cara sama."),
      ("Good pivots halve the work: log n levels × n = Θ(n log n) on average. If the pivot is always the smallest or "
       "largest, the sizes go n, n − 1, …, 1 → Θ(n²). Taking the middle element avoids that for already sorted input. "
       "Not stable, but usually the fastest in practice.",
       "Pivot yang bagus membagi kerja jadi dua: log n level × n = Θ(n log n) rata-rata. Kalau pivot selalu yang terkecil "
       "atau terbesar, ukurannya n, n − 1, …, 1 → Θ(n²). Mengambil elemen tengah menghindari itu untuk input yang sudah "
       "terurut. Tidak stabil, tapi biasanya paling cepat dalam praktik."),
      (("When is quicksort Θ(n²)?", "When every pivot splits the array into 0 and m − 1 elements."),
       ("Kapan quicksort Θ(n²)?", "Kalau setiap pivot membagi array menjadi 0 dan m − 1 elemen."))),
    D("HOW", ("Heapsort", "Heapsort"),
      ("Build a max-heap, then repeatedly swap the root (the maximum) to the end and fix the heap.",
       "Bangun max-heap, lalu berulang kali tukar root (maksimum) ke akhir dan perbaiki heap-nya."),
      ("Picking the tallest person from a crowd each time and sending them to the back of the line.",
       "Memilih orang tertinggi dari kerumunan setiap kali dan menyuruhnya ke ujung belakang barisan."),
      ("[4, 10, 3, 5, 1] → buildHeap [10, 5, 3, 4, 1]. Swap 10 to the end: [1, 5, 3, 4 | 10], siftdown → "
       "[5, 4, 3, 1 | 10]. Swap 5: [1, 4, 3 | 5, 10] → [4, 1, 3 | 5, 10]. Continue → [1, 3, 4, 5, 10].",
       "[4, 10, 3, 5, 1] → buildHeap [10, 5, 3, 4, 1]. Tukar 10 ke akhir: [1, 5, 3, 4 | 10], siftdown → "
       "[5, 4, 3, 1 | 10]. Tukar 5: [1, 4, 3 | 5, 10] → [4, 1, 3 | 5, 10]. Lanjutkan → [1, 3, 4, 5, 10]."),
      ("buildHeap is Θ(n), then n removals at Θ(log n) each: Θ(n log n) in every case, with no extra array. Swapping "
       "with the end jumps over equal keys, so it is not stable.",
       "buildHeap Θ(n), lalu n kali pengambilan masing-masing Θ(log n): Θ(n log n) di semua kasus, tanpa array tambahan. "
       "Menukar dengan ujung melompati key yang sama, jadi tidak stabil."),
      (("Where does the first removed maximum go?", "To the last position of the array."),
       ("Maksimum pertama yang diambil ditaruh di mana?", "Di posisi terakhir array."))),
    D("HOW", ("Binsort and Radix Sort", "Binsort dan Radix Sort"),
      ("No comparisons: drop each key into a bin by its value, or by one digit at a time from the right.",
       "Tanpa perbandingan: masukkan setiap key ke bin menurut nilainya, atau satu digit demi satu digit dari kanan."),
      ("Sorting letters at the post office by postal code, one digit at a time.",
       "Memilah surat di kantor pos menurut kode pos, satu digit demi satu digit."),
      ("[27, 15, 22, 13]. By the last digit: 22 | 13 | 15 | 27. Then by the first digit, keeping that order inside each "
       "bin: 13, 15 | 22, 27 → [13, 15, 22, 27].",
       "[27, 15, 22, 13]. Menurut digit terakhir: 22 | 13 | 15 | 27. Lalu menurut digit pertama, dengan urutan tadi "
       "dipertahankan di tiap bin: 13, 15 | 22, 27 → [13, 15, 22, 27]."),
      ("Each pass is Θ(n + r) for base r, so d digits cost Θ(d(n + r)). Each pass must be stable, or the order from "
       "the earlier digit is lost. Binsort alone (bin[key]) only works for a small range of integers. No comparisons, "
       "so the n log n limit does not apply.",
       "Setiap pass Θ(n + r) untuk basis r, jadi d digit berbiaya Θ(d(n + r)). Setiap pass harus stabil, kalau tidak "
       "urutan dari digit sebelumnya hilang. Binsort saja (bin[key]) hanya bisa untuk rentang integer kecil. Tanpa "
       "perbandingan, jadi batas n log n tidak berlaku."),
      (("Which digit does radix sort start with?", "The least significant (rightmost) digit."),
       ("Radix sort mulai dari digit mana?", "Digit paling tidak signifikan (paling kanan)."))),
    D("REMEMBER", ("Lower Bound for Comparison Sorting", "Batas Bawah Sorting Berbasis Perbandingan"),
      ("A sort that only compares keys needs about n log n comparisons in the worst case. No comparison sort can do better.",
       "Sort yang hanya membandingkan key butuh sekitar n log n perbandingan di kasus terburuk. Tidak ada comparison "
       "sort yang bisa lebih baik."),
      ("The game of 20 questions: each yes/no answer can at best cut the remaining possibilities in half.",
       "Permainan 20 pertanyaan: setiap jawaban ya/tidak paling bagus memotong kemungkinan yang tersisa jadi separuh."),
      ("n = 3 keys → 3! = 6 possible orders. Each comparison has 2 outcomes, so we need at least log₂ 6 ≈ 2.6, i.e. "
       "3 comparisons in the worst case.",
       "n = 3 key → 3! = 6 kemungkinan urutan. Setiap perbandingan punya 2 hasil, jadi butuh minimal log₂ 6 ≈ 2,6, "
       "yaitu 3 perbandingan di kasus terburuk."),
      ("A comparison sort is a decision tree with n! leaves, one per possible order. A binary tree with n! leaves has "
       "height ≥ log₂(n!) = Θ(n log n). Mergesort and heapsort reach this, so they are optimal.",
       "Comparison sort adalah decision tree dengan n! leaf, satu per kemungkinan urutan. Pohon biner dengan n! leaf "
       "tingginya ≥ log₂(n!) = Θ(n log n). Mergesort dan heapsort mencapai batas ini, jadi keduanya optimal."),
      (("How many leaves does the decision tree for n keys have?", "n!"),
       ("Decision tree untuk n key punya berapa leaf?", "n!")),
      formula=["\\log_2(n!) = \\Theta(n \\log n)"]),
    S("REMEMBER", ("Chapter 7 Cheat Sheet", "Ringkasan Bab 7"),
      ("Insertion: best Θ(n) (n−1 comparisons), else Θ(n²), stable.\nBubble/selection: Θ(n²); selection n−1 swaps.\n"
       "Shellsort ≈ Θ(n^1.5).\nMergesort: Θ(n log n) always, stable, Θ(n) extra.\nQuicksort: avg Θ(n log n), "
       "worst Θ(n²).\nHeapsort: Θ(n log n) always, in place.\nRadix: Θ(d(n + r)), no comparisons.\n"
       "Comparison sorts: Ω(n log n).",
       "Insertion: terbaik Θ(n) (n−1 perbandingan), selain itu Θ(n²), stabil.\nBubble/selection: Θ(n²); selection "
       "n−1 swap.\nShellsort ≈ Θ(n^1.5).\nMergesort: selalu Θ(n log n), stabil, tambahan Θ(n).\nQuicksort: "
       "rata-rata Θ(n log n), terburuk Θ(n²).\nHeapsort: selalu Θ(n log n), in place.\nRadix: Θ(d(n + r)), tanpa "
       "perbandingan.\nComparison sort: Ω(n log n)."),
      (("Which sort is Θ(n log n) in the worst case and in place?", "Heapsort."),
       ("Sort mana yang Θ(n log n) di kasus terburuk dan in place?", "Heapsort."))),
]

QUIZ = [
    Q(SRC, ("Insertion sort on [5,3,4,6,2]. What is the array after the third iteration?",
            "Insertion sort pada [5,3,4,6,2]. Bagaimana array setelah iterasi ketiga?"),
      ["[3,5,4,6,2]", "[3,4,5,6,2]", "[2,3,4,5,6]", "[3,4,5,2,6]"], 1,
      ("i=1 → [3,5,4,6,2]; i=2 → [3,4,5,6,2]; i=3 (6 stays) → [3,4,5,6,2] (2024 Paper B).",
       "i=1 → [3,5,4,6,2]; i=2 → [3,4,5,6,2]; i=3 (6 tetap) → [3,4,5,6,2] (2024 Paper B).")),
    F(SRC, ("Insertion sort on n elements: how many comparisons in the best case?",
            "Insertion sort pada n elemen: berapa perbandingan di kasus terbaik?"),
      ["n-1", "n−1"], ("Sorted input: each A[i] is compared once with A[i−1] and stays.", "Input terurut: setiap A[i] dibandingkan sekali dengan A[i−1] lalu diam.")),
    Q(SRC, ("Which sort is Θ(n log n) in its worst case?", "Sort mana yang Θ(n log n) di kasus terburuknya?"),
      ["Quicksort", "Insertion sort", "Mergesort", "Shellsort"], 2,
      ("Mergesort always splits in half. Quicksort's worst case is Θ(n²).", "Mergesort selalu membagi dua. Kasus terburuk quicksort Θ(n²).")),
    F(SRC, ("Quicksort on n elements: the worst-case time is Θ(____).", "Quicksort pada n elemen: waktu kasus terburuk Θ(____)."),
      ["n^2", "n²", "n2"], ("Partitions of size n, n−1, …, 1 cost Σ m = Θ(n²) (2024 Paper A).",
                             "Partisi berukuran n, n−1, …, 1 berbiaya Σ m = Θ(n²) (2024 Paper A).")),
    Q(SRC, ("Which of these sorts is NOT stable?", "Sort mana yang TIDAK stabil?"),
      ["Insertion sort", "Mergesort", "Bubble sort", "Heapsort"], 3,
      ("Heapsort swaps the root with the end of the heap, jumping over equal keys.", "Heapsort menukar root dengan ujung heap, melompati key yang sama.")),
    Q(SRC, ("Heapsort on [15,9,25,7,30,12,35,5,40,3,45,1,50,2,55]. What is A[0] after buildHeap?",
            "Heapsort pada [15,9,25,7,30,12,35,5,40,3,45,1,50,2,55]. Berapa A[0] setelah buildHeap?"),
      ["15", "50", "55", "45"], 2, ("buildHeap makes a max-heap, so the maximum 55 is at the root (2024 Paper A).",
                                     "buildHeap membuat max-heap, jadi maksimum 55 di root (2024 Paper A).")),
    O(SRC, ("Same array: write the max-heap array after buildHeap (siftdown for i = 6 … 0).",
            "Array yang sama: tulis array max-heap setelah buildHeap (siftdown untuk i = 6 … 0)."),
      ("[55, 45, 50, 40, 30, 15, 35, 5, 7, 3, 9, 1, 12, 2, 25] — 10 swaps in total, fewer than n = 15.",
       "[55, 45, 50, 40, 30, 15, 35, 5, 7, 3, 9, 1, 12, 2, 25] — total 10 swap, kurang dari n = 15.")),
    F(SRC, ("Any comparison-based sort needs Ω(____) comparisons in the worst case.",
            "Sort berbasis perbandingan apa pun butuh Ω(____) perbandingan di kasus terburuk."),
      ["n log n", "nlogn", "n log2 n"], ("A decision tree with n! leaves has height ≥ log₂ n! = Θ(n log n).",
                                         "Decision tree dengan n! leaf punya tinggi ≥ log₂ n! = Θ(n log n).")),
    Q(SRC, ("Selection sort on n elements performs how many swaps?", "Selection sort pada n elemen melakukan berapa swap?"),
      ["n − 1", "n log n", "n(n−1)/2", "n²"], 0, ("One swap per pass puts the minimum into place.", "Satu swap per pass menaruh minimum ke tempatnya.")),
    O(SRC, ("Write mergesort for a singly linked list (split with slow/fast pointers, then merge).",
            "Tulis mergesort untuk singly linked list (bagi dengan pointer slow/fast, lalu merge)."),
      ("If the list has 0 or 1 node, return it. slow = head, fast = head->next; while fast && fast->next: slow = slow->next, "
       "fast = fast->next->next. second = slow->next; slow->next = NULL. Sort both halves recursively, then merge: a dummy "
       "node, attach the smaller front node each time, then the leftover. Θ(n log n), O(log n) stack (2024 Paper B, IV.2).",
       "Kalau list berisi 0 atau 1 node, kembalikan. slow = head, fast = head->next; selama fast && fast->next: slow = "
       "slow->next, fast = fast->next->next. second = slow->next; slow->next = NULL. Urutkan kedua bagian secara rekursif, "
       "lalu merge: node dummy, sambungkan node depan yang lebih kecil setiap kali, lalu sisanya. Θ(n log n), stack "
       "O(log n) (2024 Paper B, IV.2).")),
]
