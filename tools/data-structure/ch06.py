"""Chapter 6. General Trees. No PPT yet: written from the classmate's guide (lesson 6) and Shaffer."""
from dslib import S, D, Q, F, O, tree_svg

CHAPTER = ("6. General Trees", "6. Pohon Umum (General Tree)")
QUIZ_CHAPTER = ("Chapter 6. General Trees", "Bab 6. Pohon Umum (General Tree)")
SRC = "Guide L6"

T = ("A", [("B", [("D", []), ("E", []), ("G", []), ("H", []), ("I", [])]), ("C", []), ("F", [])])


def figures():
    tree_svg("gtree-exam-b", T)
    # the same tree as left-child / right-sibling binary tree: left = first child, right = next sibling
    tree_svg("lcrs-exam-b", ("A", [("B", [("D", [None, ("E", [None, ("G", [None, ("H", [None, ("I", [])])])])]),
                                          ("C", [None, ("F", [])])]), None]))


SLIDES = [
    D("WHAT", ("General Trees", "Pohon Umum"),
      ("In a general tree a node can have any number of children, ordered from left to right.",
       "Di general tree satu node boleh punya berapa pun anak, berurutan dari kiri ke kanan."),
      ("The folders on your laptop: a folder can hold 0, 3 or 50 subfolders.",
       "Folder di laptopmu: satu folder bisa berisi 0, 3, atau 50 subfolder."),
      ("A has children B, C, F; B has children D, E, G, H, I. A has 3 children, B has 5, the rest are leaves.",
       "A punya anak B, C, F; B punya anak D, E, G, H, I. A punya 3 anak, B punya 5, sisanya leaf."),
      ("We cannot give every node a fixed number of child pointers. Shaffer's GTNode only offers leftmostChild() and "
       "rightSibling(), and those two are enough to reach every node. A set of trees is called a forest.",
       "Kita tidak bisa memberi setiap node jumlah pointer anak yang tetap. GTNode versi Shaffer hanya menyediakan "
       "leftmostChild() dan rightSibling(), dan dua itu cukup untuk mencapai semua node. Kumpulan pohon disebut forest."),
      (("Do the children of a general-tree node have a fixed maximum?", "No, any number of children."),
       ("Apakah anak node general tree punya batas maksimum?", "Tidak, boleh berapa pun."))),
    D("HOW", ("Traversing a General Tree", "Traversal General Tree"),
      ("Preorder: the node, then its children's subtrees from left to right. Postorder: the children's subtrees first, "
       "then the node. There is no inorder.",
       "Preorder: node-nya, lalu subtree anak-anaknya dari kiri ke kanan. Postorder: subtree anak-anak dulu, baru "
       "node-nya. Tidak ada inorder."),
      ("Preorder is how a folder listing prints: the folder name, then its contents. Postorder is how you delete a "
       "folder: empty its contents first, then the folder itself.",
       "Preorder seperti cara daftar folder dicetak: nama folder, lalu isinya. Postorder seperti cara menghapus folder: "
       "kosongkan isinya dulu, baru foldernya."),
      ("The tree shown: preorder A B D E G H I C F; postorder D E G H I B C F A.",
       "Pohon di gambar: preorder A B D E G H I C F; postorder D E G H I B C F A."),
      ("Inorder means 'root between left and right'. With 3 or 5 children there is no single middle, so it is not "
       "defined for general trees.",
       "Inorder berarti 'root di antara kiri dan kanan'. Dengan 3 atau 5 anak tidak ada satu tengah, jadi inorder "
       "tidak didefinisikan untuk general tree."),
      (("Why does a general tree have no inorder?", "A node can have more than two children, so there is no single middle."),
       ("Kenapa general tree tidak punya inorder?", "Node bisa punya lebih dari dua anak, jadi tidak ada satu tengah.")),
      images=[("gtree-exam-b.svg", ("Post-order: D E G H I B C F A. Pre-order: A B D E G H I C F.",
                                    "Post-order: D E G H I B C F A. Pre-order: A B D E G H I C F."))]),
    D("HOW", ("Parent Pointer Representation", "Representasi Parent Pointer"),
      ("Each node only stores the index of its parent; a root stores −1.",
       "Setiap node hanya menyimpan indeks parent-nya; root menyimpan −1."),
      ("Every employee only knows who their own boss is.", "Setiap karyawan hanya tahu siapa atasannya sendiri."),
      ("parent = [−1, 0, 0, 1]: node 0 is the root, 1 and 2 are its children, 3 is a child of 1. Are 3 and 2 in the "
       "same tree? Walk up: 3 → 1 → 0 and 2 → 0. Same root → yes.",
       "parent = [−1, 0, 0, 1]: node 0 adalah root, 1 dan 2 anaknya, 3 anak dari 1. Apakah 3 dan 2 di pohon yang sama? "
       "Naik ke atas: 3 → 1 → 0 dan 2 → 0. Root-nya sama → ya."),
      ("It is compact and perfect for 'are these in the same group?'. It is bad at 'list my children': you would have "
       "to scan the whole array. So it is used for disjoint sets (UNION/FIND), not for traversals.",
       "Ringkas dan pas untuk 'apakah ini satu kelompok?'. Tapi buruk untuk 'sebutkan anak-anakku': harus scan seluruh "
       "array. Jadi dipakai untuk disjoint set (UNION/FIND), bukan traversal."),
      (("What does a root store in the parent array?", "−1 (no parent)."),
       ("Root menyimpan apa di array parent?", "−1 (tidak punya parent)."))),
    D("HOW", ("UNION/FIND", "UNION/FIND"),
      ("FIND walks up to the root of a node's tree. UNION hangs one root under the other. Weighted union and path "
       "compression keep the trees flat.",
       "FIND naik ke root pohon suatu node. UNION menggantung satu root di bawah root lainnya. Weighted union dan path "
       "compression menjaga pohon tetap pendek."),
      ("Two companies merge: the small company goes under the big company's CEO. Path compression is everyone saving "
       "the CEO's number directly, so next time they skip the middle managers.",
       "Dua perusahaan merger: perusahaan kecil masuk di bawah CEO perusahaan besar. Path compression berarti semua orang "
       "menyimpan nomor CEO langsung, jadi lain kali tidak perlu lewat manajer di tengah."),
      ("Sets {0, 1, 2} with root 0 and {3, 4} with root 3, where parent[4] = 3. UNION: the smaller set goes under 0 → "
       "parent[3] = 0. FIND(4): 4 → 3 → 0. With path compression it then sets parent[4] = 0, so the next FIND(4) "
       "takes one step.",
       "Set {0, 1, 2} dengan root 0 dan {3, 4} dengan root 3, di mana parent[4] = 3. UNION: set yang lebih kecil masuk "
       "di bawah 0 → parent[3] = 0. FIND(4): 4 → 3 → 0. Dengan path compression, lalu parent[4] = 0, jadi FIND(4) "
       "berikutnya cukup satu langkah."),
      ("FIND costs the depth of the node. With weighted union a node only gets one level deeper when its group at least "
       "doubles in size, so the depth stays ≤ log n. Path compression flattens even more, making each operation almost "
       "Θ(1). Kruskal's MST algorithm uses this.",
       "Biaya FIND = depth node. Dengan weighted union, node hanya bertambah satu level saat kelompoknya minimal jadi dua "
       "kali lipat, jadi depth tetap ≤ log n. Path compression meratakan lebih jauh lagi, sehingga setiap operasi hampir "
       "Θ(1). Algoritma MST Kruskal memakai ini."),
      (("In weighted union, which tree goes under which?", "The smaller tree goes under the root of the larger one."),
       ("Di weighted union, pohon mana yang digantung di bawah?", "Pohon yang lebih kecil di bawah root pohon yang lebih besar.")),
      code="int FIND(int curr) {\n  while (array[curr] != ROOT) curr = array[curr];\n  return curr;\n}\n"
           "int FIND_PC(int curr) {            // with path compression\n  if (array[curr] == ROOT) return curr;\n"
           "  return array[curr] = FIND_PC(array[curr]);\n}"),
    D("HOW", ("Left-Child / Right-Sibling", "Left-Child / Right-Sibling"),
      ("Any general tree becomes a binary tree: the left pointer = first child, the right pointer = next sibling.",
       "General tree apa pun bisa jadi binary tree: pointer kiri = anak pertama, pointer kanan = sibling berikutnya."),
      ("Each person holds two hands: one down to their eldest child, one sideways to their next brother or sister.",
       "Setiap orang memegang dua tangan: satu ke bawah ke anak sulungnya, satu ke samping ke adik berikutnya."),
      ("A's first child is B → A.left = B. B's next sibling is C → B.right = C, then C.right = F. B's first child is D "
       "→ B.left = D, then D.right = E, E.right = G, G.right = H, H.right = I.",
       "Anak pertama A adalah B → A.left = B. Sibling berikutnya B adalah C → B.right = C, lalu C.right = F. Anak "
       "pertama B adalah D → B.left = D, lalu D.right = E, E.right = G, G.right = H, H.right = I."),
      ("Every node needs exactly two pointers, however many children it has. The root has no sibling, so its right "
       "pointer is empty. Bonus: the binary tree's preorder equals the general tree's preorder, and its inorder equals "
       "the general tree's postorder.",
       "Setiap node butuh tepat dua pointer, berapa pun anaknya. Root tidak punya sibling, jadi pointer kanannya "
       "kosong. Bonus: preorder binary tree-nya sama dengan preorder general tree, dan inorder-nya sama dengan "
       "postorder general tree."),
      (("In LC/RS, what does the right pointer mean?", "The next sibling."),
       ("Di LC/RS, pointer kanan artinya apa?", "Sibling berikutnya.")),
      images=[("lcrs-exam-b.svg", ("The tree above as LC/RS: B's children D, E, G, H, I become a chain of right pointers.",
                                   "Pohon di atas dalam LC/RS: anak B (D, E, G, H, I) menjadi rantai pointer kanan."))]),
    D("HOW", ("Sequential Representation", "Representasi Sekuensial"),
      ("Write the nodes in preorder as a string; ')' closes a node's list of children.",
       "Tulis node dalam preorder sebagai string; ')' menutup daftar anak suatu node."),
      ("Nested brackets in maths, or opening and closing tags in HTML.",
       "Kurung bersarang di matematika, atau tag buka dan tutup di HTML."),
      ("RAC)D)E))BF))) (from the slides): R, A, C) → C has no children; D) and E) the same; ) closes A; B, F) → F is a "
       "leaf; ) closes B; ) closes R. So R(A(C, D, E), B(F)).",
       "RAC)D)E))BF))) (dari slide): R, A, C) → C tanpa anak; D) dan E) sama; ) menutup A; B, F) → F leaf; ) menutup B; "
       ") menutup R. Jadi R(A(C, D, E), B(F))."),
      ("No pointers are stored, so it is compact, which is good for saving a tree to disk. But to find a node you must "
       "read from the start. Every node is closed exactly once, so a valid string has as many ')' as letters. 2024 Paper B "
       "gave AB)D)E)G)H)I))C)F)) with 9 letters and 10 ')' — one too many; the natural reading is the tree drawn earlier.",
       "Tidak ada pointer yang disimpan, jadi ringkas, cocok untuk menyimpan pohon ke disk. Tapi untuk mencari node harus "
       "membaca dari awal. Setiap node ditutup tepat sekali, jadi string yang valid punya jumlah ')' sama dengan jumlah "
       "huruf. 2024 Paper B memberi AB)D)E)G)H)I))C)F)) dengan 9 huruf dan 10 ')' — kelebihan satu; bacaan yang wajar "
       "adalah pohon yang digambar sebelumnya."),
      (("How many ')' does a valid string for 6 nodes have?", "6."),
       ("String yang valid untuk 6 node punya berapa ')'?", "6."))),
    S("REMEMBER", ("Chapter 6 Cheat Sheet", "Ringkasan Bab 6"),
      ("General tree: any number of children; preorder and postorder, no inorder.\nParent pointers → UNION/FIND; "
       "weighted union + path compression.\nLC/RS: left = first child, right = next sibling; LC/RS inorder = "
       "general postorder.\nSequential: preorder with ')' after each node's children.",
       "General tree: anak berapa pun; preorder dan postorder, tanpa inorder.\nParent pointer → UNION/FIND; weighted "
       "union + path compression.\nLC/RS: kiri = anak pertama, kanan = sibling berikutnya; inorder LC/RS = postorder "
       "general tree.\nSekuensial: preorder dengan ')' setelah anak-anak tiap node."),
      (("LC/RS inorder equals which general-tree traversal?", "Postorder."),
       ("Inorder LC/RS sama dengan traversal general tree yang mana?", "Postorder."))),
]

QUIZ = [
    F(SRC, ("A has children B, C, F; B has children D, E, G, H, I. Write the postorder.",
            "A punya anak B, C, F; B punya anak D, E, G, H, I. Tulis postorder-nya."),
      ["DEGHIBCFA"], ("Children's subtrees first, left to right, then the root: D E G H I B, C, F, A (2024 Paper B).",
                      "Subtree anak dulu, kiri ke kanan, lalu root: D E G H I B, C, F, A (2024 Paper B).")),
    Q(SRC, ("In the left-child/right-sibling binary tree of the same tree, what is the right child of D?",
            "Di binary tree left-child/right-sibling dari pohon yang sama, apa anak kanan D?"),
      ["B", "E", "I", ("None", "Tidak ada")], 1, ("Right = next sibling; D's next sibling is E.", "Kanan = sibling berikutnya; sibling berikutnya D adalah E.")),
    Q(SRC, ("In the LC/RS tree, what is the right child of the root A?", "Di pohon LC/RS, apa anak kanan root A?"),
      ["B", "C", "F", ("None", "Tidak ada")], 3, ("The root has no sibling, so its right pointer is NULL.", "Root tidak punya sibling, jadi pointer kanannya NULL.")),
    Q(SRC, ("Which representation is best for UNION/FIND?", "Representasi mana yang paling cocok untuk UNION/FIND?"),
      [("Parent pointers", "Parent pointer"), ("List of children", "Daftar anak"), ("Left-child/right-sibling", "Left-child/right-sibling"),
       ("Sequential string", "String sekuensial")], 0,
      ("FIND only needs to walk up to the root, and UNION only changes one parent entry.",
       "FIND hanya perlu naik ke root, dan UNION hanya mengubah satu entri parent.")),
    Q(SRC, ("What does path compression do?", "Apa yang dilakukan path compression?"),
      [("Joins the smaller tree under the larger", "Menggabungkan pohon kecil di bawah yang besar"),
       ("Makes every node on the FIND path point straight to the root", "Membuat setiap node di jalur FIND langsung menunjuk root"),
       ("Deletes empty sets", "Menghapus set kosong"), ("Sorts the parent array", "Mengurutkan array parent")], 1,
      ("Later FINDs on those nodes take one step. Joining by size is weighted union.",
       "FIND berikutnya pada node itu cukup satu langkah. Menggabungkan menurut ukuran adalah weighted union.")),
    O(SRC, ("Draw the tree for the sequential string RAC)D)E))BF))) and give its postorder.",
            "Gambar pohon dari string sekuensial RAC)D)E))BF))) dan berikan postorder-nya."),
      ("R has children A and B; A has children C, D, E; B has child F. Postorder: C D E A F B R.",
       "R punya anak A dan B; A punya anak C, D, E; B punya anak F. Postorder: C D E A F B R.")),
    Q(SRC, ("The inorder of an LC/RS binary tree equals which traversal of the original general tree?",
            "Inorder binary tree LC/RS sama dengan traversal mana dari general tree aslinya?"),
      ["Preorder", "Postorder", "Level order", ("None of them", "Tidak satu pun")], 1,
      ("Left (first child, then its siblings chain) is visited before the node: exactly 'children first, then parent'.",
       "Kiri (anak pertama, lalu rantai sibling-nya) dikunjungi sebelum node: persis 'anak dulu, lalu parent'.")),
]
