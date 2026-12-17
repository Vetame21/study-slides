"""Chapter 11. Graphs. No PPT yet: written from the classmate's guide (lesson 11) and Shaffer."""
from dslib import S, D, Q, F, O

CHAPTER = ("11. Graphs", "11. Graf")
QUIZ_CHAPTER = ("Chapter 11. Graphs", "Bab 11. Graf")
SRC = "Guide L11"

# 2024 Paper B, III.4: undirected weighted graph on v1..v8
EXAM_B_EDGES = "(v1,v2,3) (v1,v3,5) (v2,v4,7) (v2,v5,4) (v3,v6,6) (v3,v7,9) (v4,v8,2) (v5,v6,1) (v6,v7,2) (v6,v8,3)"

SLIDES = [
    D("WHAT", ("Graph Terms", "Istilah Graf"),
      ("A graph is vertices plus edges. Edges can have a direction (arrows) and a weight (a cost).",
       "Graf adalah kumpulan vertex dan edge. Edge bisa punya arah (panah) dan bobot (biaya)."),
      ("Cities and roads: a one-way street is a directed edge, and the distance is the weight.",
       "Kota dan jalan: jalan satu arah adalah edge berarah, dan jaraknya adalah bobot."),
      ("V = {A, B, C}, E = {(A, B), (B, C)}: A-B-C is a path. Add (C, A) and A-B-C-A is a cycle. Directed with no cycle "
       "= a DAG.",
       "V = {A, B, C}, E = {(A, B), (B, C)}: A-B-C adalah path. Tambah (C, A) dan A-B-C-A jadi cycle. Berarah tanpa "
       "cycle = DAG."),
      ("Graphs model anything with connections: maps, social networks, prerequisites. A DAG describes things that have "
       "an order, like courses and their prerequisites. Sparse graph: few edges compared to |V|²; dense: close to |V|².",
       "Graf memodelkan apa pun yang punya hubungan: peta, jaringan sosial, prasyarat. DAG menggambarkan hal yang punya "
       "urutan, seperti mata kuliah dan prasyaratnya. Graf sparse: edge sedikit dibanding |V|²; dense: mendekati |V|²."),
      (("What is a DAG?", "A directed graph with no cycles."), ("Apa itu DAG?", "Graf berarah tanpa cycle."))),
    D("REMEMBER", ("Degrees and the Handshake Lemma", "Derajat dan Handshake Lemma"),
      ("The degree of a vertex is the number of edges at it. Sum of all degrees = 2 × number of edges.",
       "Derajat vertex = jumlah edge yang menempel padanya. Jumlah semua derajat = 2 × jumlah edge."),
      ("Handshakes at a party: every handshake uses two hands, so the hands counted add up to twice the handshakes.",
       "Jabat tangan di pesta: setiap jabat tangan memakai dua tangan, jadi jumlah tangan yang dihitung = dua kali "
       "jumlah jabat tangan."),
      ("Triangle A-B-C: every degree is 2, the sum 6 = 2 · 3 edges ✓. If every degree is ≥ 3: 2|E| ≥ 3n, so |E| ≥ 3n/2 "
       "(2024 Paper A). K4 has n = 4 and exactly 6 edges.",
       "Segitiga A-B-C: setiap derajat 2, jumlahnya 6 = 2 · 3 edge ✓. Kalau setiap derajat ≥ 3: 2|E| ≥ 3n, jadi "
       "|E| ≥ 3n/2 (2024 Paper A). K4 punya n = 4 dan tepat 6 edge."),
      ("Each edge adds 1 to the degree of both of its ends. Related: a tree with k vertices has k − 1 edges, so a graph "
       "of 2024 vertices made of two trees has 2024 − 2 = 2022 edges (2024 Paper B). A simple undirected graph has at "
       "most n(n−1)/2 edges.",
       "Setiap edge menambah 1 ke derajat kedua ujungnya. Terkait: pohon dengan k vertex punya k − 1 edge, jadi graf "
       "2024 vertex yang terdiri dari dua pohon punya 2024 − 2 = 2022 edge (2024 Paper B). Graf sederhana tak berarah "
       "punya paling banyak n(n−1)/2 edge."),
      (("Degrees sum to 4044. How many edges?", "2022."), ("Jumlah derajat 4044. Berapa edge-nya?", "2022.")),
      formula=["\\sum_{v \\in V} \\deg(v) = 2|E|"]),
    D("HOW", ("Adjacency Matrix vs Adjacency List", "Adjacency Matrix vs Adjacency List"),
      ("Matrix: a |V| × |V| table, Θ(|V|²) space. List: each vertex keeps a list of its neighbours, Θ(|V| + |E|) space.",
       "Matrix: tabel |V| × |V|, ruang Θ(|V|²). List: setiap vertex menyimpan daftar tetangganya, ruang Θ(|V| + |E|)."),
      ("The matrix is a full distance table between every pair of cities. The list is each city's own list of direct roads.",
       "Matrix seperti tabel jarak lengkap antar semua pasangan kota. List seperti daftar jalan langsung milik setiap kota."),
      ("4 vertices with edges A-B and A-C. Matrix: 16 cells, only 4 of them used. List: A: [B, C], B: [A], C: [A], D: [].",
       "4 vertex dengan edge A-B dan A-C. Matrix: 16 sel, hanya 4 yang terpakai. List: A: [B, C], B: [A], C: [A], D: []."),
      ("Most real graphs are sparse, so lists save space, and visiting every neighbour of every vertex costs "
       "Θ(|V| + |E|) instead of Θ(|V|²). A matrix answers 'is there an edge from i to j?' in Θ(1). Shaffer calls them "
       "Graphm and Graphl.",
       "Kebanyakan graf nyata itu sparse, jadi list hemat ruang, dan mengunjungi semua tetangga setiap vertex butuh "
       "Θ(|V| + |E|), bukan Θ(|V|²). Matrix menjawab 'ada edge dari i ke j?' dalam Θ(1). Shaffer menamainya Graphm dan Graphl."),
      (("Which representation suits a sparse graph?", "The adjacency list."),
       ("Representasi mana yang cocok untuk graf sparse?", "Adjacency list."))),
    D("HOW", ("Depth-First Search", "Depth-First Search (DFS)"),
      ("Go as deep as you can along unvisited neighbours, then back up and try the next one. It uses recursion, i.e. a stack.",
       "Masuk sedalam mungkin lewat tetangga yang belum dikunjungi, lalu mundur dan coba yang berikutnya. Memakai rekursi, "
       "yaitu stack."),
      ("Exploring a maze: follow one corridor to its end, then walk back to the last junction and try another.",
       "Menjelajah labirin: ikuti satu lorong sampai ujung, lalu kembali ke persimpangan terakhir dan coba lorong lain."),
      ("Paper B graph from v1, neighbours in increasing order: v1 → v2 → v4 → v8 → v6 (via 8-6) → v3 → v7, then back up "
       "to v6 → v5. Order: 1, 2, 4, 8, 6, 3, 7, 5.",
       "Graf Paper B dari v1, tetangga urutan naik: v1 → v2 → v4 → v8 → v6 (lewat 8-6) → v3 → v7, lalu mundur ke v6 → v5. "
       "Urutan: 1, 2, 4, 8, 6, 3, 7, 5."),
      ("Marking stops it from going in circles. Every vertex is marked once and every edge is looked at once (twice if "
       "undirected), so Θ(|V| + |E|) with lists.",
       "Penandaan mencegahnya berputar-putar. Setiap vertex ditandai sekali dan setiap edge diperiksa sekali (dua kali "
       "kalau tak berarah), jadi Θ(|V| + |E|) dengan list."),
      (("Which structure does DFS use?", "A stack (the recursion)."), ("DFS memakai struktur apa?", "Stack (rekursi).")),
      code="void DFS(Graph* G, int v) {\n  G->setMark(v, VISITED);\n  for (int w = G->first(v); w < G->n(); w = G->next(v, w))\n"
           "    if (G->getMark(w) == UNVISITED) DFS(G, w);\n}"),
    D("HOW", ("Breadth-First Search", "Breadth-First Search (BFS)"),
      ("Visit all neighbours first, then their neighbours, and so on. It uses a queue.",
       "Kunjungi semua tetangga dulu, lalu tetangga mereka, dan seterusnya. Memakai queue."),
      ("A ripple in water spreading out ring by ring.", "Riak air yang menyebar lingkaran demi lingkaran."),
      ("Paper B graph from v1: distance 1: v2, v3; distance 2: v4, v5, v6, v7; distance 3: v8. Order 1, 2, 3, 4, 5, 6, 7, 8.",
       "Graf Paper B dari v1: jarak 1: v2, v3; jarak 2: v4, v5, v6, v7; jarak 3: v8. Urutan 1, 2, 3, 4, 5, 6, 7, 8."),
      ("The queue keeps vertices in order of distance, so the first time BFS reaches a vertex it is along a path with the "
       "fewest edges. Save parent[w] = v when w is discovered, then follow the parents back to get the path (2024 Paper B, "
       "IV.1). Θ(|V| + |E|).",
       "Queue menjaga vertex terurut menurut jarak, jadi saat BFS pertama kali mencapai suatu vertex, jalurnya punya edge "
       "paling sedikit. Simpan parent[w] = v saat w ditemukan, lalu ikuti parent ke belakang untuk mendapat jalurnya "
       "(2024 Paper B, IV.1). Θ(|V| + |E|)."),
      (("Which structure does BFS use?", "A queue."), ("BFS memakai struktur apa?", "Queue."))),
    D("HOW", ("Topological Sort", "Topological Sort"),
      ("Order the vertices of a DAG so every arrow points forward: repeatedly take a vertex whose in-degree is 0.",
       "Urutkan vertex DAG sehingga setiap panah menunjuk ke depan: berulang kali ambil vertex yang in-degree-nya 0."),
      ("Planning courses: take Calculus before Physics, and Physics before Electronics.",
       "Merencanakan mata kuliah: ambil Kalkulus sebelum Fisika, dan Fisika sebelum Elektronika."),
      ("a→b, a→c, b→d, c→d. In-degrees a 0, b 1, c 1, d 2. Output a → b and c drop to 0 → output b → d drops to 1 → "
       "output c → d drops to 0 → output d. Order: a, b, c, d.",
       "a→b, a→c, b→d, c→d. In-degree a 0, b 1, c 1, d 2. Keluarkan a → b dan c turun ke 0 → keluarkan b → d turun ke 1 → "
       "keluarkan c → d turun ke 0 → keluarkan d. Urutan: a, b, c, d."),
      ("A vertex on a cycle always has an incoming edge from another vertex of that cycle, so none of them ever reaches "
       "0. If fewer than |V| vertices come out, the graph has a cycle (2024 Paper A). Θ(|V| + |E|).",
       "Vertex di dalam cycle selalu punya edge masuk dari vertex lain di cycle itu, jadi tidak ada yang pernah mencapai 0. "
       "Kalau yang keluar kurang dari |V| vertex, graf punya cycle (2024 Paper A). Θ(|V| + |E|)."),
      (("How does topological sort detect a cycle?", "Fewer than |V| vertices are output."),
       ("Bagaimana topological sort mendeteksi cycle?", "Vertex yang keluar kurang dari |V|."))),
    D("HOW", ("Dijkstra's Shortest Paths", "Jalur Terpendek Dijkstra"),
      ("From one source: always finalize the closest unvisited vertex, then update its neighbours. Weights must not be "
       "negative.",
       "Dari satu sumber: selalu kunci vertex terdekat yang belum dikunjungi, lalu perbarui tetangganya. Bobot tidak boleh "
       "negatif."),
      ("Water spreading from a spring reaches the nearest places first.",
       "Air yang mengalir dari mata air mencapai tempat terdekat lebih dulu."),
      ("Paper B graph " + EXAM_B_EDGES + ". Visit v1: v2 = 3, v3 = 5. Visit v2: v4 = 10, v5 = 7. Visit v3: v6 = 11, v7 = 14. "
       "Visit v5: v6 = min(11, 7 + 1) = 8. Visit v6: v7 = 10, v8 = 11. Final: v2 3, v3 5, v5 7, v6 8, v4 10, v7 10, v8 11.",
       "Graf Paper B " + EXAM_B_EDGES + ". Kunjungi v1: v2 = 3, v3 = 5. Kunjungi v2: v4 = 10, v5 = 7. Kunjungi v3: v6 = 11, "
       "v7 = 14. Kunjungi v5: v6 = min(11, 7 + 1) = 8. Kunjungi v6: v7 = 10, v8 = 11. Akhir: v2 3, v3 5, v5 7, v6 8, "
       "v4 10, v7 10, v8 11."),
      ("Any other route to the closest unvisited vertex passes through something farther, and with non-negative weights "
       "it cannot get shorter later. A negative edge breaks that argument. Array scan Θ(|V|²), best for dense graphs; "
       "with a heap Θ((|V| + |E|) log |V|), best for sparse graphs.",
       "Rute lain ke vertex terdekat yang belum dikunjungi pasti lewat sesuatu yang lebih jauh, dan dengan bobot tidak "
       "negatif rute itu tidak bisa jadi lebih pendek. Edge negatif mematahkan alasan ini. Scan array Θ(|V|²), terbaik "
       "untuk graf dense; dengan heap Θ((|V| + |E|) log |V|), terbaik untuk graf sparse."),
      (("Does Dijkstra work with negative edges?", "No."), ("Apakah Dijkstra bekerja dengan edge negatif?", "Tidak."))),
    D("HOW", ("Floyd's All-Pairs Shortest Paths", "Floyd: Jalur Terpendek Semua Pasangan"),
      ("For every pair (i, j) and every possible stop k, ask: is going through k shorter? D[i][j] = min(D[i][j], "
       "D[i][k] + D[k][j]).",
       "Untuk setiap pasangan (i, j) dan setiap kemungkinan persinggahan k, tanya: apakah lewat k lebih pendek? "
       "D[i][j] = min(D[i][j], D[i][k] + D[k][j])."),
      ("Checking whether a flight with a layover in another city is cheaper than the direct flight.",
       "Mengecek apakah penerbangan dengan transit di kota lain lebih murah dari penerbangan langsung."),
      ("3 cities: 0→1 = 4, 0→2 = 11, 1→0 = 6, 1→2 = 2, 2→0 = 3. Via k = 1: 0→2 = min(11, 4 + 2) = 6. Via k = 2: "
       "1→0 = min(6, 2 + 3) = 5, and 2→1 = 3 + 4 = 7 (via k = 0).",
       "3 kota: 0→1 = 4, 0→2 = 11, 1→0 = 6, 1→2 = 2, 2→0 = 3. Lewat k = 1: 0→2 = min(11, 4 + 2) = 6. Lewat k = 2: "
       "1→0 = min(6, 2 + 3) = 5, dan 2→1 = 3 + 4 = 7 (lewat k = 0)."),
      ("After round k, D[i][j] is the shortest path that only stops at vertices 0 … k. After the last round it is the "
       "true shortest path. Three nested loops of n: Θ(|V|³). Negative edges are fine as long as there is no negative cycle.",
       "Setelah putaran k, D[i][j] adalah jalur terpendek yang hanya singgah di vertex 0 … k. Setelah putaran terakhir, itu "
       "jalur terpendek sebenarnya. Tiga loop bersarang sebanyak n: Θ(|V|³). Edge negatif tidak masalah selama tidak ada "
       "cycle negatif."),
      (("Cost of Floyd's algorithm?", "Θ(|V|³)."), ("Biaya algoritma Floyd?", "Θ(|V|³).")),
      code="for (int k = 0; k < n; k++)\n  for (int i = 0; i < n; i++)\n    for (int j = 0; j < n; j++)\n"
           "      if (D[i][k] + D[k][j] < D[i][j]) D[i][j] = D[i][k] + D[k][j];"),
    D("HOW", ("Minimum Spanning Tree: Prim", "Minimum Spanning Tree: Prim"),
      ("An MST connects all vertices with |V| − 1 edges of minimum total weight. Prim grows one tree, always adding the "
       "cheapest edge that leaves it.",
       "MST menghubungkan semua vertex dengan |V| − 1 edge berbobot total minimum. Prim menumbuhkan satu pohon, selalu "
       "menambah edge termurah yang keluar dari pohon itu."),
      ("A town building roads outward, always building the cheapest road that reaches a new village.",
       "Sebuah kota membangun jalan ke luar, selalu membangun jalan termurah yang mencapai desa baru."),
      ("Paper B graph from v1: v2 (3), v5 (4), v6 (1), v7 (2), v8 (3), v4 (2), v3 (5) → 7 edges, total 20.",
       "Graf Paper B dari v1: v2 (3), v5 (4), v6 (1), v7 (2), v8 (3), v4 (2), v3 (5) → 7 edge, total 20."),
      ("The cheapest edge between the tree and the rest of the graph is always safe to take (the cut property). The "
       "code is like Dijkstra, but D[w] is the weight of one edge from the tree to w, not a path length. Θ(|V|²) with an array.",
       "Edge termurah antara pohon dan sisa graf selalu aman untuk diambil (cut property). Kodenya mirip Dijkstra, tapi "
       "D[w] adalah bobot satu edge dari pohon ke w, bukan panjang jalur. Θ(|V|²) dengan array."),
      (("How many edges does an MST of 8 vertices have?", "7."), ("MST dengan 8 vertex punya berapa edge?", "7."))),
    D("HOW", ("Minimum Spanning Tree: Kruskal", "Minimum Spanning Tree: Kruskal"),
      ("Sort all edges by weight and take the cheapest one that does not create a cycle, until you have |V| − 1 edges.",
       "Urutkan semua edge menurut bobot dan ambil yang termurah yang tidak membuat cycle, sampai punya |V| − 1 edge."),
      ("Building the cheapest roads in the whole country first, but skipping a road if its two towns are already connected.",
       "Membangun jalan termurah di seluruh negeri lebih dulu, tapi melewati jalan yang dua kotanya sudah terhubung."),
      ("(A,B,3), (A,C,4), (B,C,2), (B,D,5), (C,D,6): (B,C,2) ✓, (A,B,3) ✓, (A,C,4) ✗ A and C are already connected via B, "
       "(B,D,5) ✓ → done with 3 edges (2024 Paper B). On the Paper B graph the MST is (v5,v6,1), (v4,v8,2), (v6,v7,2), "
       "(v1,v2,3), (v6,v8,3), (v2,v5,4), (v1,v3,5) = 20.",
       "(A,B,3), (A,C,4), (B,C,2), (B,D,5), (C,D,6): (B,C,2) ✓, (A,B,3) ✓, (A,C,4) ✗ A dan C sudah terhubung lewat B, "
       "(B,D,5) ✓ → selesai dengan 3 edge (2024 Paper B). Pada graf Paper B, MST-nya (v5,v6,1), (v4,v8,2), (v6,v7,2), "
       "(v1,v2,3), (v6,v8,3), (v2,v5,4), (v1,v3,5) = 20."),
      ("UNION/FIND answers 'are these two already connected?' almost in Θ(1). Sorting the edges dominates: Θ(|E| log |E|). "
       "Prim and Kruskal always reach the same total weight.",
       "UNION/FIND menjawab 'apakah dua ini sudah terhubung?' hampir dalam Θ(1). Yang dominan adalah mengurutkan edge: "
       "Θ(|E| log |E|). Prim dan Kruskal selalu mendapat total bobot yang sama."),
      (("Why is an edge skipped in Kruskal?", "Its two ends are already connected, so it would make a cycle."),
       ("Kenapa edge dilewati di Kruskal?", "Kedua ujungnya sudah terhubung, jadi akan membuat cycle."))),
    S("REMEMBER", ("Chapter 11 Cheat Sheet", "Ringkasan Bab 11"),
      ("Σ deg = 2|E|.\nMatrix Θ(|V|²) space; list Θ(|V|+|E|).\nDFS stack, BFS queue, both Θ(|V|+|E|).\nTopological "
       "sort: in-degree 0 queue; < |V| output → cycle.\nDijkstra Θ(|V|²) / Θ((|V|+|E|) log|V|), no negative edges.\n"
       "Floyd Θ(|V|³).\nPrim: closest vertex; Kruskal: cheapest edge + UNION/FIND.",
       "Σ deg = 2|E|.\nMatrix ruang Θ(|V|²); list Θ(|V|+|E|).\nDFS stack, BFS queue, keduanya Θ(|V|+|E|).\n"
       "Topological sort: queue in-degree 0; keluar < |V| → ada cycle.\nDijkstra Θ(|V|²) / Θ((|V|+|E|) log|V|), tanpa "
       "edge negatif.\nFloyd Θ(|V|³).\nPrim: vertex terdekat; Kruskal: edge termurah + UNION/FIND."),
      (("Which MST algorithm uses UNION/FIND?", "Kruskal."), ("Algoritma MST mana yang memakai UNION/FIND?", "Kruskal."))),
]

QUIZ = [
    F(SRC, ("An undirected graph's vertex degrees add up to 4044. How many edges does it have?",
            "Jumlah derajat semua vertex graf tak berarah adalah 4044. Berapa edge-nya?"),
      ["2022"], ("Σ deg = 2|E| → |E| = 4044 / 2.", "Σ deg = 2|E| → |E| = 4044 / 2.")),
    F(SRC, ("An undirected graph has 2024 vertices and two connected components, each a tree. How many edges?",
            "Graf tak berarah punya 2024 vertex dan dua komponen terhubung, masing-masing pohon. Berapa edge-nya?"),
      ["2022"], ("A tree with k vertices has k − 1 edges, so (a − 1) + (b − 1) = 2024 − 2 (2024 Paper B).",
                 "Pohon dengan k vertex punya k − 1 edge, jadi (a − 1) + (b − 1) = 2024 − 2 (2024 Paper B).")),
    Q(SRC, ("A simple graph with n vertices has every degree ≥ 3. What is a lower bound for |E|?",
            "Graf sederhana dengan n vertex, setiap derajat ≥ 3. Batas bawah |E|?"),
      ["n − 3", "n/3", "3n", "3n/2"], 3, ("2|E| = Σ deg ≥ 3n (2024 Paper A). 3n forgets that each edge is counted twice.",
                                          "2|E| = Σ deg ≥ 3n (2024 Paper A). 3n lupa bahwa setiap edge dihitung dua kali.")),
    Q(SRC, ("Which algorithm can check whether a directed graph has a cycle?", "Algoritma mana yang bisa mengecek apakah graf berarah punya cycle?"),
      [("Topological sort", "Topological sort"), ("Prim", "Prim"), ("Kruskal", "Kruskal"), ("Binary search", "Binary search")], 0,
      ("If fewer than |V| vertices come out, a cycle blocks the rest (2024 Paper A). DFS with back edges also works.",
       "Kalau vertex yang keluar kurang dari |V|, ada cycle yang menghalangi sisanya (2024 Paper A). DFS dengan back edge juga bisa.")),
    Q(SRC, ("Paper B graph: " + EXAM_B_EDGES + ". Kruskal: which edge is accepted THIRD?",
            "Graf Paper B: " + EXAM_B_EDGES + ". Kruskal: edge mana yang diterima KETIGA?"),
      ["(v5,v6,1)", "(v4,v8,2)", "(v6,v7,2)", "(v1,v2,3)"], 2,
      ("Sorted: (v5,v6,1), (v4,v8,2), (v6,v7,2), … Ties keep the listed order, so (v6,v7,2) is third.",
       "Terurut: (v5,v6,1), (v4,v8,2), (v6,v7,2), … Yang seri mengikuti urutan daftar, jadi (v6,v7,2) ketiga.")),
    F(SRC, ("Same graph. Dijkstra from v1: what is the shortest distance to v8?", "Graf yang sama. Dijkstra dari v1: jarak terpendek ke v8?"),
      ["11"], ("v1 → v2 (3) → v5 (7) → v6 (8) → v8 (11).", "v1 → v2 (3) → v5 (7) → v6 (8) → v8 (11).")),
    F(SRC, ("Same graph. What is the total weight of the minimum spanning tree?", "Graf yang sama. Berapa total bobot minimum spanning tree?"),
      ["20"], ("1 + 2 + 2 + 3 + 3 + 4 + 5 = 20, with 7 edges for 8 vertices.", "1 + 2 + 2 + 3 + 3 + 4 + 5 = 20, dengan 7 edge untuk 8 vertex.")),
    F(SRC, ("Directed graph v1→v2, v1→v3, v2→v4, v2→v5, v3→v6, v3→v7, v4→v8, v5→v9, v6→v10, v7→v10, v8→v9, v9→v10. "
            "BFS from v1 (neighbours in increasing order): which vertex is the parent of v10 in the BFS tree?",
            "Graf berarah v1→v2, v1→v3, v2→v4, v2→v5, v3→v6, v3→v7, v4→v8, v5→v9, v6→v10, v7→v10, v8→v9, v9→v10. "
            "BFS dari v1 (tetangga urutan naik): vertex mana parent v10 di pohon BFS?"),
      ["v6", "6"], ("v6 is dequeued before v7 and v9, so it discovers v10 first (2024 Paper A).",
                    "v6 di-dequeue sebelum v7 dan v9, jadi v6 yang pertama menemukan v10 (2024 Paper A).")),
    Q(SRC, ("For a dense graph, which Dijkstra version is better?", "Untuk graf dense, versi Dijkstra mana yang lebih baik?"),
      [("Array scan, Θ(|V|²)", "Scan array, Θ(|V|²)"), ("Heap, Θ((|V|+|E|) log |V|)", "Heap, Θ((|V|+|E|) log |V|)"),
       ("Both the same", "Keduanya sama"), ("Neither works", "Tidak ada yang bisa")], 0,
      ("With |E| ≈ |V|², the heap version is Θ(|V|² log |V|), worse than the plain scan.",
       "Dengan |E| ≈ |V|², versi heap jadi Θ(|V|² log |V|), lebih buruk dari scan biasa.")),
    Q(SRC, ("Space used by an adjacency matrix?", "Ruang yang dipakai adjacency matrix?"),
      ["Θ(|V|)", "Θ(|E|)", "Θ(|V| + |E|)", "Θ(|V|²)"], 3, ("One entry for every pair of vertices.", "Satu entri untuk setiap pasangan vertex.")),
    O(SRC, ("Write findShortestPath(G, s, t) for an unweighted graph that returns the path from s to t.",
            "Tulis findShortestPath(G, s, t) untuk graf tanpa bobot yang mengembalikan jalur dari s ke t."),
      ("BFS from s with a parent array (−1 = undiscovered, parent[s] = s). When w is first seen from v, set parent[w] = v "
       "and enqueue it; stop when t is dequeued. If parent[t] == −1 there is no path. Otherwise follow parent from t back "
       "to s and reverse. Θ(|V| + |E|) (2024 Paper B, IV.1).",
       "BFS dari s dengan array parent (−1 = belum ditemukan, parent[s] = s). Saat w pertama kali terlihat dari v, set "
       "parent[w] = v dan enqueue; berhenti saat t di-dequeue. Kalau parent[t] == −1, tidak ada jalur. Kalau ada, ikuti "
       "parent dari t ke s lalu balik urutannya. Θ(|V| + |E|) (2024 Paper B, IV.1).")),
]
