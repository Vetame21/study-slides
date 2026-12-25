"""Chapter 4. Lists, Stacks and Queues. No PPT yet: written from the classmate's guide (lesson 4) and Shaffer."""
from dslib import S, D, Q, F, O

CHAPTER = ("4. Lists, Stacks and Queues", "4. List, Stack, dan Queue")
QUIZ_CHAPTER = ("Chapter 4. Lists, Stacks and Queues", "Bab 4. List, Stack, dan Queue")
SRC = "Guide L4"

SLIDES = [
    S("WHAT", ("[NOTE] Where chapters 4–7 and 11 come from", "[NOTE] Sumber bab 4–7 dan 11"),
      ("There is no teacher PPT for this chapter on the site yet. It is written from a classmate's study guide, "
       "which follows the course slides and the textbook (Shaffer, Data Structures and Algorithm Analysis in C++). "
       "Chapters 9 and 10 follow the teacher's PPT directly. If your PPT says something different, the PPT wins.\n\n"
       "How to read a slide: first an everyday picture, then the core idea. After that come small steps with the new words "
       "explained, an example with the reason why it works, and one line to remember.",
       "Belum ada PPT dosen untuk bab ini di situs. Isinya ditulis dari panduan belajar teman sekelas, yang mengikuti "
       "slide kuliah dan buku teks (Shaffer, Data Structures and Algorithm Analysis in C++). Bab 9 dan 10 langsung "
       "mengikuti PPT dosen. Kalau PPT kamu bilang lain, ikuti PPT.\n\n"
       "Cara membaca slide: mulai dari gambaran sehari-hari, lalu inti idenya. Sesudah itu ada langkah pelan-pelan dengan "
       "arti istilah barunya, contoh beserta alasannya, dan satu kalimat untuk diingat."),
      (("Which book does the course follow?", "Shaffer, Data Structures and Algorithm Analysis in C++."),
       ("Mata kuliah ini mengikuti buku apa?", "Shaffer, Data Structures and Algorithm Analysis in C++."))),
    D("WHAT", ("Lists and the Fence", "List dan Fence (Pagar)"),
      ("A list is an ordered row of elements. The fence marks the current position: insert() and remove() always "
       "work right after it.",
       "List adalah deretan elemen yang berurutan. Fence menandai posisi saat ini: insert() dan remove() selalu "
       "bekerja tepat setelahnya."),
      ("The text cursor in an editor. Typing inserts at the cursor; Delete removes the character to its right.",
       "Kursor teks di editor. Mengetik menyisipkan di kursor; Delete menghapus karakter di kanannya."),
      ("List (A, B | C, D) with the fence after B. insert(X) → (A, B | X, C, D). remove() → back to (A, B | C, D).",
       "List (A, B | C, D) dengan fence setelah B. insert(X) → (A, B | X, C, D). remove() → kembali ke (A, B | C, D)."),
      ("With one fixed working spot, the operations need no position argument, and a linked list can do them by "
       "changing a couple of pointers.",
       "Dengan satu titik kerja yang tetap, operasi tidak butuh argumen posisi, dan linked list bisa melakukannya "
       "hanya dengan mengubah beberapa pointer."),
      (("Where does insert() put the new element?", "Right after the fence (first element of the right part)."),
       ("Di mana insert() menaruh elemen baru?", "Tepat setelah fence (elemen pertama bagian kanan)."))),
    D("HOW", ("Array-Based List (AList)", "List Berbasis Array (AList)"),
      ("Elements sit side by side in one array. Reading position i is Θ(1); inserting or removing in the middle is Θ(n).",
       "Elemen disimpan berdampingan dalam satu array. Membaca posisi i bernilai Θ(1); menyisipkan atau menghapus di "
       "tengah bernilai Θ(n)."),
      ("A full row in a cinema. When someone arrives for a middle seat, everyone to their right shifts one seat.",
       "Satu baris penuh di bioskop. Kalau ada yang datang ke kursi tengah, semua orang di kanannya geser satu kursi."),
      ("[10, 20, 30, 40], insert 15 at position 1: 40, 30 and 20 each move one place right → [10, 15, 20, 30, 40]. "
       "That is 3 moves.",
       "[10, 20, 30, 40], sisipkan 15 di posisi 1: 40, 30, dan 20 masing-masing geser satu tempat ke kanan → "
       "[10, 15, 20, 30, 40]. Itu 3 kali geser."),
      ("Inserting at position i moves n − i elements. Averaged over all positions that is about n/2 moves, so Θ(n). "
       "Appending at the end moves nothing: Θ(1). The array also has a fixed maximum size.",
       "Menyisipkan di posisi i menggeser n − i elemen. Dirata-rata untuk semua posisi, sekitar n/2 geser, jadi Θ(n). "
       "Menambah di akhir tidak menggeser apa pun: Θ(1). Array juga punya ukuran maksimum yang tetap."),
      (("Why is insert in an array list Θ(n)?", "All elements after the position must shift one place right."),
       ("Kenapa insert di array list Θ(n)?", "Semua elemen setelah posisi itu harus digeser satu tempat ke kanan.")),
      code="bool insert(const Elem& item) {\n  if (rightcnt + leftcnt == maxSize) return false;  // list is full\n"
           "  for (int i = leftcnt + rightcnt; i > leftcnt; i--)\n    listArray[i] = listArray[i-1];  // shift right part\n"
           "  listArray[leftcnt] = item;\n  rightcnt++;\n  return true;\n}"),
    D("HOW", ("Linked List with a Header Node", "Linked List dengan Header Node"),
      ("Each node points to the next one. An empty header node at the front means the empty list and the front of "
       "the list need no special case.",
       "Setiap node menunjuk ke node berikutnya. Header node kosong di depan membuat list kosong dan bagian depan list "
       "tidak butuh kasus khusus."),
      ("A train that always has a locomotive. There is always a car to hook the next one onto, even when no "
       "passenger car is attached yet.",
       "Kereta yang selalu punya lokomotif. Selalu ada gerbong untuk menyambung gerbong berikutnya, bahkan saat belum "
       "ada gerbong penumpang."),
      ("Empty list: head → [header] → NULL, and fence = header. insert(7) just sets header->next = new node(7). "
       "No \"if the list is empty\" check is needed.",
       "List kosong: head → [header] → NULL, dan fence = header. insert(7) cukup mengatur header->next = node baru(7). "
       "Tidak perlu cek \"kalau list kosong\"."),
      ("The fence points to the node before the current position, so insert/remove there change one or two "
       "pointers: Θ(1). But reaching position i means walking i nodes from the head: Θ(n). prev() also walks from the "
       "head, because nodes only point forward.",
       "Fence menunjuk node sebelum posisi saat ini, jadi insert/remove di sana hanya mengubah satu atau dua pointer: "
       "Θ(1). Tapi mencapai posisi i berarti berjalan i node dari head: Θ(n). prev() juga berjalan dari head, karena "
       "node hanya menunjuk ke depan."),
      (("What does the header node save us from?", "Special cases for the empty list and for inserting at the front."),
       ("Header node menghindarkan kita dari apa?", "Kasus khusus untuk list kosong dan sisip di depan.")),
      code="bool insert(const Elem& item) {   // insert after fence\n  fence->next = new Link<Elem>(item, fence->next);\n"
           "  if (tail == fence) tail = fence->next;  // new tail\n  rightcnt++;\n  return true;\n}"),
    D("WHY", ("Array List vs Linked List", "Array List vs Linked List"),
      ("Array: fast access by position, slow insert, fixed size. Linked: fast insert at the fence, slow access by "
       "position, one extra pointer per element.",
       "Array: akses posisi cepat, insert lambat, ukuran tetap. Linked: insert di fence cepat, akses posisi lambat, "
       "satu pointer tambahan per elemen."),
      ("Numbered lockers vs a treasure hunt. With lockers you walk straight to number 57. In a treasure hunt each "
       "clue only tells you where the next one is.",
       "Loker bernomor vs perburuan harta karun. Dengan loker kamu langsung ke nomor 57. Di perburuan harta karun, "
       "setiap petunjuk hanya memberi tahu di mana petunjuk berikutnya."),
      ("Element size E = 4 bytes, pointer size P = 4 bytes, array of D = 100 slots. Break-even n = DE / (P + E) = "
       "400 / 8 = 50. Below 50 elements the linked list uses less space; above 50 the array does.",
       "Ukuran elemen E = 4 byte, ukuran pointer P = 4 byte, array D = 100 slot. Titik impas n = DE / (P + E) = "
       "400 / 8 = 50. Di bawah 50 elemen linked list lebih hemat; di atas 50 array yang lebih hemat."),
      ("The array always pays for all D slots, DE bytes, even the empty ones. The linked list pays only for what it "
       "holds, but each element costs P + E. It wins while n(P + E) < DE.",
       "Array selalu membayar semua D slot, DE byte, termasuk yang kosong. Linked list hanya membayar yang diisi, tapi "
       "setiap elemen berbiaya P + E. Linked list menang selama n(P + E) < DE."),
      (("Which list gives Θ(1) access to the i-th element?", "The array-based list."),
       ("List mana yang memberi akses Θ(1) ke elemen ke-i?", "List berbasis array.")),
      formula=["n > \\frac{DE}{P + E}"]),
    D("HOW", ("Freelists", "Freelist"),
      ("Keep removed nodes in a spare list and reuse them, instead of calling new and delete every time.",
       "Simpan node yang dihapus di list cadangan dan pakai lagi, daripada memanggil new dan delete setiap kali."),
      ("A restaurant washes and reuses its plates instead of buying new ones for every customer.",
       "Restoran mencuci dan memakai ulang piringnya, bukan membeli piring baru untuk setiap pelanggan."),
      ("remove() three nodes → the freelist holds 3. The next three insert() calls take nodes from the freelist; "
       "only the 4th insert calls new.",
       "remove() tiga node → freelist berisi 3. Tiga panggilan insert() berikutnya mengambil node dari freelist; baru "
       "insert ke-4 yang memanggil new."),
      ("new and delete ask the system for memory, which is slow. Taking a node from the freelist is just moving one "
       "pointer: Θ(1). Shaffer overloads operator new/delete in the Link class to do this automatically.",
       "new dan delete meminta memori ke sistem, dan itu lambat. Mengambil node dari freelist cukup memindahkan satu "
       "pointer: Θ(1). Shaffer meng-overload operator new/delete di kelas Link agar ini terjadi otomatis."),
      (("What does a freelist reuse?", "Nodes that were removed earlier."),
       ("Apa yang dipakai ulang oleh freelist?", "Node yang sebelumnya sudah dihapus."))),
    D("HOW", ("Doubly Linked List", "Doubly Linked List"),
      ("Each node has prev and next pointers. To insert after node A, set four links and change A->next last.",
       "Setiap node punya pointer prev dan next. Untuk menyisipkan setelah node A, atur empat link dan ubah A->next "
       "paling akhir."),
      ("People holding hands in a line. If A lets go of B before the newcomer holds B's hand, nobody knows where B is "
       "any more.",
       "Orang bergandengan tangan dalam satu baris. Kalau A melepas tangan B sebelum orang baru memegang tangan B, "
       "tidak ada lagi yang tahu di mana B."),
      ("A ⇄ B, insert N: B->prev = N; N->next = B; N->prev = A; A->next = N → A ⇄ N ⇄ B.",
       "A ⇄ B, sisipkan N: B->prev = N; N->next = B; N->prev = A; A->next = N → A ⇄ N ⇄ B."),
      ("A->next is the only way we can still reach B. Overwrite it first and B is lost. The 2024 Paper B exam had "
       "exactly this trap.",
       "A->next satu-satunya jalan yang masih bisa mencapai B. Kalau ditimpa duluan, B hilang. Ujian 2024 Paper B "
       "punya jebakan persis seperti ini."),
      (("Which link must be overwritten last?", "A->next, because it is the only way to reach B."),
       ("Link mana yang harus ditimpa paling akhir?", "A->next, karena itu satu-satunya jalan ke B.")),
      code="A->next->prev = newNode;   // B->prev\nnewNode->next = A->next;   // = B\nnewNode->prev = A;\nA->next = newNode;         // last!",
      wr=("newNode->prev = A;\nnewNode->next = A->next;\nA->next = newNode;\nA->next->prev = newNode;  // = newNode->prev!",
          "A->next->prev = newNode;\nnewNode->next = A->next;\nnewNode->prev = A;\nA->next = newNode;",
          ("After A->next = newNode, the expression A->next->prev means newNode->prev, so B->prev is never fixed. "
           "This was option (D) in the 2024 Paper B exam; (C) is correct.",
           "Setelah A->next = newNode, ekspresi A->next->prev berarti newNode->prev, jadi B->prev tidak pernah "
           "diperbaiki. Ini opsi (D) di ujian 2024 Paper B; yang benar (C)."))),
    D("WHAT", ("Stack (LIFO)", "Stack (LIFO)"),
      ("A stack only adds and removes at the top: last in, first out. push, pop and topValue are all Θ(1).",
       "Stack hanya menambah dan menghapus di atas (top): last in, first out. push, pop, dan topValue semuanya Θ(1)."),
      ("A stack of plates: you put a plate on top and take the top one off.",
       "Tumpukan piring: kamu menaruh piring di atas dan mengambil yang paling atas."),
      ("push 1, push 2, pop → returns 2, push 3: the stack is [1, 3] and the top is 3.",
       "push 1, push 2, pop → mengembalikan 2, push 3: stack berisi [1, 3] dan top-nya 3."),
      ("Only the top is touched, so nothing has to shift. In an array the top is an index; in a linked list it is "
       "the first node. Either way each operation is a constant amount of work.",
       "Hanya top yang disentuh, jadi tidak ada yang perlu digeser. Di array, top adalah indeks; di linked list, top "
       "adalah node pertama. Dua-duanya membuat setiap operasi butuh kerja yang konstan."),
      (("push(1), push(2), pop(), push(3): what is on top?", "3 (the stack holds 1, 3)."),
       ("push(1), push(2), pop(), push(3): apa yang di top?", "3 (stack berisi 1, 3)."))),
    D("WHY", ("Stack Applications", "Kegunaan Stack"),
      ("Use a stack whenever the last thing opened must be closed first: brackets, recursion, postfix expressions.",
       "Pakai stack setiap kali hal yang terakhir dibuka harus ditutup duluan: kurung, rekursi, ekspresi postfix."),
      ("Boxes inside boxes: you must close the innermost box before the one around it.",
       "Kotak di dalam kotak: kamu harus menutup kotak paling dalam sebelum kotak yang membungkusnya."),
      ("Brackets \"( [ ] )\": ( push, [ push, ] pops [ ✓, ) pops ( ✓, stack empty → balanced. Postfix 3 4 + 2 *: "
       "push 3, push 4, + → 7, push 2, * → 14.",
       "Kurung \"( [ ] )\": ( push, [ push, ] pop [ ✓, ) pop ( ✓, stack kosong → seimbang. Postfix 3 4 + 2 *: "
       "push 3, push 4, + → 7, push 2, * → 14."),
      ("Brackets close in the reverse order of opening, which is exactly LIFO. A recursive call also waits for its "
       "inner call to finish first, so the computer keeps calls on a stack (activation records with parameters, local "
       "variables and the return address). That is why any recursion can be rewritten as a loop with your own stack.",
       "Kurung ditutup dalam urutan terbalik dari pembukaannya, persis LIFO. Pemanggilan rekursif juga menunggu "
       "pemanggilan di dalamnya selesai dulu, jadi komputer menyimpan pemanggilan di stack (activation record berisi "
       "parameter, variabel lokal, dan alamat kembali). Itu sebabnya rekursi apa pun bisa ditulis ulang sebagai loop "
       "dengan stack sendiri."),
      (("For \"( [ ) ]\", where does the check fail?", "At ')': the popped bracket is '[', which does not match."),
       ("Untuk \"( [ ) ]\", di mana pengecekan gagal?", "Di ')': yang di-pop adalah '[', tidak cocok."))),
    D("WHAT", ("Queue (FIFO) and the Circular Queue", "Queue (FIFO) dan Circular Queue"),
      ("A queue adds at the rear and removes at the front: first in, first out. In an array both ends move forward "
       "and wrap around with % size. Slide convention: front = first element, rear = last element.",
       "Queue menambah di belakang (rear) dan menghapus di depan (front): first in, first out. Di array, kedua ujung "
       "maju dan berputar dengan % size. Konvensi slide: front = elemen pertama, rear = elemen terakhir."),
      ("The canteen queue. The circular version is a round table: after the last seat you continue at the first.",
       "Antrean kantin. Versi melingkar seperti meja bundar: setelah kursi terakhir kamu lanjut ke kursi pertama."),
      ("size 6, front 2, rear 4. enqueue → rear 5; enqueue → rear (5 + 1) % 6 = 0; dequeue → front 3. "
       "(This is 2024 Paper A, I(1).)",
       "size 6, front 2, rear 4. enqueue → rear 5; enqueue → rear (5 + 1) % 6 = 0; dequeue → front 3. "
       "(Ini 2024 Paper A, I(1).)"),
      ("Shifting all elements left on every dequeue would cost Θ(n). Moving the front index instead costs Θ(1), and "
       "% size lets the rear reuse the slots freed at the start of the array.",
       "Menggeser semua elemen ke kiri setiap dequeue akan berbiaya Θ(n). Memindahkan indeks front cukup Θ(1), dan "
       "% size membuat rear bisa memakai lagi slot yang sudah kosong di awal array."),
      (("size = 6, rear = 5: where does the next enqueue go?", "Index (5+1) % 6 = 0."),
       ("size = 6, rear = 5: enqueue berikutnya ke mana?", "Indeks (5+1) % 6 = 0.")),
      code="void enqueue(const Elem& it) { rear = (rear+1) % size; listArray[rear] = it; }\n"
           "Elem dequeue() { Elem it = listArray[front]; front = (front+1) % size; return it; }"),
    D("REMEMBER", ("Full and Empty Circular Queue", "Circular Queue Penuh dan Kosong"),
      ("Empty: front == (rear + 1) % size. Full: front == (rear + 2) % size. So the array holds at most size − 1 "
       "elements.",
       "Kosong: front == (rear + 1) % size. Penuh: front == (rear + 2) % size. Jadi array menampung paling banyak "
       "size − 1 elemen."),
      ("A clock with only 6 hours: from the hand positions alone you cannot tell \"0 hours passed\" from "
       "\"6 hours passed\".",
       "Jam yang hanya punya 6 jam: dari posisi jarum saja kamu tidak bisa membedakan \"0 jam berlalu\" dari "
       "\"6 jam berlalu\"."),
      ("size 4, front 0. Empty: rear 3, since (3 + 1) % 4 = 0. Add three elements → rear 0, 1, 2. Now (2 + 2) % 4 = 0 = "
       "front → full. A fourth element would make rear 3 again, which looks exactly like empty.",
       "size 4, front 0. Kosong: rear 3, karena (3 + 1) % 4 = 0. Tambah tiga elemen → rear 0, 1, 2. Sekarang "
       "(2 + 2) % 4 = 0 = front → penuh. Elemen keempat akan membuat rear 3 lagi, persis terlihat seperti kosong."),
      ("front and rear can only form size different gaps, but a queue can hold 0 … size elements: size + 1 cases. "
       "One slot is sacrificed so full and empty look different. Length = (rear + size − front + 1) % size. Other "
       "books let rear point to the first free slot: then empty is front == rear and full is (rear + 1) % size == front. "
       "In the exam, say which convention you use.",
       "front dan rear hanya bisa membentuk size jarak berbeda, padahal queue bisa berisi 0 … size elemen: size + 1 "
       "kasus. Satu slot dikorbankan supaya penuh dan kosong terlihat beda. Panjang = (rear + size − front + 1) % size. "
       "Buku lain membuat rear menunjuk slot kosong pertama: maka kosong adalah front == rear dan penuh "
       "(rear + 1) % size == front. Di ujian, sebutkan konvensi yang kamu pakai."),
      (("size = 6, front = 2: which rear means full?", "rear = 0, since (0 + 2) % 6 = 2."),
       ("size = 6, front = 2: rear berapa artinya penuh?", "rear = 0, karena (0 + 2) % 6 = 2."))),
    S("REMEMBER", ("Chapter 4 Cheat Sheet", "Ringkasan Bab 4"),
      ("Array list: access Θ(1), insert/remove Θ(n).\nLinked list: insert/remove at fence Θ(1), access Θ(n), "
       "search in a sorted linked list still Θ(n) (no binary search without random access).\n"
       "Doubly linked: overwrite A->next last.\nStack: LIFO, all ops Θ(1).\nQueue: FIFO, circular array, "
       "full = (rear+2)%size == front.\nReversing the first m nodes of a list: Θ(m).",
       "Array list: akses Θ(1), insert/remove Θ(n).\nLinked list: insert/remove di fence Θ(1), akses Θ(n), mencari "
       "di linked list terurut tetap Θ(n) (tanpa akses acak tidak bisa binary search).\nDoubly linked: timpa A->next "
       "paling akhir.\nStack: LIFO, semua operasi Θ(1).\nQueue: FIFO, array melingkar, penuh = (rear+2)%size == front.\n"
       "Membalik m node pertama list: Θ(m)."),
      (("Search in a sorted linked list costs?", "Θ(n)."), ("Mencari di linked list terurut butuh?", "Θ(n)."))),
]

QUIZ = [
    Q(SRC, ("Operations on an empty stack: push(1), push(2), pop(), push(3), push(4), pop(), pop(). What is on top?",
            "Operasi pada stack kosong: push(1), push(2), pop(), push(3), push(4), pop(), pop(). Apa yang di top?"),
      ["1", "3", ("The stack is empty", "Stack kosong"), "4"], 0,
      ("[1] → [1,2] → [1] → [1,3] → [1,3,4] → [1,3] → [1]. Only 1 is left (2024 Paper A).",
       "[1] → [1,2] → [1] → [1,3] → [1,3,4] → [1,3] → [1]. Tinggal 1 (2024 Paper A).")),
    Q(SRC, ("Circular queue, size 6, front = 2, rear = 4 (0-based). Enqueue twice, then dequeue once. Where are front and rear?",
            "Circular queue, size 6, front = 2, rear = 4 (mulai 0). Enqueue dua kali, lalu dequeue sekali. Di mana front dan rear?"),
      ["front 3, rear 6", "front 3, rear 0", "front 1, rear 5", "front 0, rear 4"], 1,
      ("rear: 4 → 5 → (5+1)%6 = 0. front: 2 → 3. Index 6 does not exist in an array of size 6.",
       "rear: 4 → 5 → (5+1)%6 = 0. front: 2 → 3. Indeks 6 tidak ada di array berukuran 6.")),
    F(SRC, ("Circular queue, slide convention (rear = last element). The queue is FULL when front == ____ (write the expression).",
            "Circular queue, konvensi slide (rear = elemen terakhir). Queue PENUH jika front == ____ (tulis ekspresinya)."),
      ["(rear+2)%size", "(rear + 2) % size"],
      ("One slot always stays free, so a full queue has rear two places behind front. Empty is front == (rear+1)%size.",
       "Satu slot selalu kosong, jadi saat penuh rear dua tempat di belakang front. Kosong: front == (rear+1)%size.")),
    Q(SRC, ("Insert newNode after nodeA in a doubly linked list. Which order is correct?",
            "Sisipkan newNode setelah nodeA di doubly linked list. Urutan mana yang benar?"),
      ["newNode->prev = nodeA; newNode->next = nodeA->next; nodeA->next = newNode; nodeA->next->prev = newNode;",
       "nodeA->next->prev = newNode; newNode->next = nodeA->next; newNode->prev = nodeA; nodeA->next = newNode;",
       "nodeA->next = newNode; newNode->prev = nodeA; newNode->next = nodeA->next; nodeA->next->prev = newNode;",
       "newNode->next = nodeA; newNode->prev = nodeA->next; nodeA->prev = newNode; nodeA->next->next = newNode;"], 1,
      ("nodeA->next must be overwritten last. In the first option the last line sets newNode->prev = newNode.",
       "nodeA->next harus ditimpa paling akhir. Di opsi pertama, baris terakhir membuat newNode->prev = newNode.")),
    F(SRC, ("Searching for an element in a SORTED singly linked list of n nodes costs Θ(____).",
            "Mencari elemen di singly linked list TERURUT berisi n node butuh Θ(____)."),
      ["n"], ("No random access, so no binary search: we still walk node by node.",
              "Tidak ada akses acak, jadi tidak bisa binary search: tetap jalan node demi node.")),
    F(SRC, ("Reversing the first m nodes of a linked list with n nodes (m ≤ n) costs Θ(____).",
            "Membalik m node pertama dari linked list berisi n node (m ≤ n) butuh Θ(____)."),
      ["m"], ("Each of the m nodes has its next pointer turned around once; the other n − m nodes are not touched (2024 Paper B).",
              "Setiap m node dibalik pointer next-nya sekali; n − m node lainnya tidak disentuh (2024 Paper B).")),
    Q(SRC, ("Which operation is Θ(n) in an array-based list but Θ(1) in a linked list (at the fence)?",
            "Operasi mana yang Θ(n) di array list tapi Θ(1) di linked list (di fence)?"),
      [("Access to position i", "Akses ke posisi i"), ("insert", "insert"), ("append to the end", "append di akhir"),
       ("length()", "length()")], 1,
      ("Insert in an array shifts the right part; in a linked list only two pointers change.",
       "Insert di array menggeser bagian kanan; di linked list hanya dua pointer yang berubah.")),
    Q(SRC, ("What is the main purpose of the header node in Shaffer's LList?",
            "Apa tujuan utama header node di LList versi Shaffer?"),
      [("It stores the length", "Menyimpan panjang list"), ("It removes special cases for the empty list and the front",
        "Menghilangkan kasus khusus untuk list kosong dan bagian depan"), ("It makes search Θ(log n)", "Membuat search Θ(log n)"),
       ("It saves memory", "Menghemat memori")], 1,
      ("With a header the fence always has a node before it, even in an empty list.",
       "Dengan header, fence selalu punya node sebelumnya, bahkan di list kosong.")),
    O(SRC, ("Check the brackets \"{ ( [ ] ) ( }\" with a stack. Show the stack after each symbol and say where it fails.",
            "Cek kurung \"{ ( [ ] ) ( }\" dengan stack. Tunjukkan isi stack setelah tiap simbol dan di mana gagal."),
      ("{ → [{]; ( → [{(]; [ → [{([]; ] pops [ ✓ → [{(]; ) pops ( ✓ → [{]; ( → [{(]; } pops ( ✗ — '(' does not match '}', so the string is not balanced.",
       "{ → [{]; ( → [{(]; [ → [{([]; ] pop [ ✓ → [{(]; ) pop ( ✓ → [{]; ( → [{(]; } pop ( ✗ — '(' tidak cocok dengan '}', jadi tidak seimbang.")),
    Q(SRC, ("A circular queue array has size 10. How many elements can it hold at most (slide convention)?",
            "Array circular queue berukuran 10. Berapa elemen maksimum yang bisa ditampung (konvensi slide)?"),
      ["8", "9", "10", "11"], 1,
      ("One slot stays free so that full and empty look different: size − 1 = 9.",
       "Satu slot dibiarkan kosong supaya penuh dan kosong terlihat beda: size − 1 = 9.")),
]
