"""Chapter 8 – Multidimensional Arrays. Source: the Java app's sections 8.1–8.8 (Liang), in the chat's teaching style.
Same format as ch09.py: tests are run in the JDK, quick checks are fill-ins (question, hint that asks back, answer)."""

CHAPTER = ("Chapter 8 · Multidimensional Arrays", "Bab 8 · Array Multidimensi")

ARR = "import java.util.Arrays;"

TABLE = "int[][] array = {\n  {1, 2, 3},\n  {4, 5, 6},\n  {7, 8, 9},\n  {10, 11, 12}\n};"

COLSUM = ("int[][] m = {{1, 2}, {3, 4}, {5, 6}};\nfor (int column = 0; column < m[0].length; column++) {\n  int sum = 0;\n"
          "  for (int row = 0; row < m.length; row++)\n    sum += m[row][column];\n"
          '  System.out.println("column " + column + ": " + sum);\n}')

GRADE = ("char[] keys = {'D', 'B', 'D'};\nchar[][] answers = {{'A', 'B', 'D'}, {'D', 'B', 'D'}};\n"
         "for (int i = 0; i < answers.length; i++) {\n  int correct = 0;\n  for (int j = 0; j < answers[i].length; j++)\n"
         "    if (answers[i][j] == keys[j]) correct++;\n  System.out.println(\"Student \" + i + \": \" + correct);\n}")

SUM2 = "static int sum(int[][] m) {\n  int total = 0;\n  for (int[] row : m)\n    for (int v : row)\n      total += v;\n  return total;\n}"


def QC(q, accept, hint, a, code=None, test=None):
    d = dict(q=q, accept=accept, hint=hint, a=a)
    if code: d["code"] = code
    if test: d["test"] = test
    return d


SLIDES = [
    # 8.1–8.2
    dict(tag="WHAT", title=("8.1 Two-dimensional arrays", "8.1 Array dua dimensi"), practice="III-1",
         body=("A 2D array is a table: matrix[row][column]. Always row first.\n"
               "It's really an ARRAY OF ARRAYS: the outer array holds references to the rows.\n"
               "• x.length = number of rows\n"
               "• x[i].length = number of columns in row i\n"
               "new int[4][5] → 4 × 5 = 20 elements, all 0.",
               "Array 2D itu tabel: matrix[baris][kolom]. Selalu baris dulu.\n"
               "Sebenernya dia ARRAY DARI ARRAY: array luarnya nyimpen reference ke tiap baris.\n"
               "• x.length = jumlah baris\n"
               "• x[i].length = jumlah kolom di baris i\n"
               "new int[4][5] → 4 × 5 = 20 elemen, semuanya 0."),
         code="""int[][] matrix = new int[10][10];   // declare + create
int matrix2[][] = new int[10][10];  // allowed, not preferred
matrix[0][0] = 3;                   // first row, first column

int[][] x = new int[4][5];
x.length       // 4 rows
x[2].length    // 5 columns""",
         tests=[dict(main="int[][] x = new int[4][5];\nSystem.out.println(x.length + \" \" + x[2].length + \" \" + x[3][4]);", expect="4 5 0\n"),
                dict(main="int[2][3] x;", expect="COMPILE_ERROR"),
                dict(main="int[][] x = new int[2,3];", expect="COMPILE_ERROR")],
         qc=QC(("int[][] x = new int[3][7];  What is x.length?", "int[][] x = new int[3][7];  x.length berapa?"),
               ["3"],
               ("x itself is the outer array. What does it hold: rows or columns?",
                "x itu array luarnya. Isinya apa: baris atau kolom?"),
               ("3. x.length counts rows. x[0].length would be 7.", "3. x.length ngitung baris. x[0].length baru 7."))),

    # 8.2 initializer
    dict(tag="HOW", title=("8.2 Initializers and indexes", "8.2 Initializer sama index"),
         body=("{ {…}, {…} } fills a 2D array: each inner { } is one row. Like 1D, only in the declaration statement.\n"
               "First cell: a[0][0]. Last cell: a[a.length - 1][a[0].length - 1].\n"
               "One column: m[i][1] (the row changes). One row: m[1][j] (the column changes). Mixing them up is a classic trick.",
               "{ {…}, {…} } ngisi array 2D: tiap { } dalem itu satu baris. Kayak 1D, cuma bisa di statement deklarasi.\n"
               "Sel pertama: a[0][0]. Sel terakhir: a[a.length - 1][a[0].length - 1].\n"
               "Satu kolom: m[i][1] (barisnya yang berubah). Satu baris: m[1][j] (kolomnya yang berubah). Ketuker itu jebakan klasik."),
         code=TABLE + "\n// array.length = 4, array[0].length = 3\n// array[1][2] = 6\n// array[4][0] → ArrayIndexOutOfBoundsException",
         tests=[dict(main=TABLE + "\nSystem.out.println(array.length + \" \" + array[0].length + \" \" + array[1][2]);", expect="4 3 6\n"),
                dict(main=TABLE + "\nSystem.out.println(array[4][0]);", expect="EXC:ArrayIndexOutOfBoundsException"),
                dict(main="int[][] a;\na = {{1, 2}, {3, 4}};", expect="COMPILE_ERROR")],
         qc=QC(("Same array. What is array[3][1]?", "Array yang sama. array[3][1] berapa?"),
               ["11"],
               ("Row 3 is the fourth row (count from 0). Then column 1 is its second value.",
                "Baris 3 itu baris keempat (ngitung dari 0). Terus kolom 1 itu nilai keduanya."),
               ("11. Row 3 is {10, 11, 12}, and index 1 there is 11.", "11. Baris 3 itu {10, 11, 12}, index 1-nya 11."),
               test=dict(main=TABLE + "\nSystem.out.println(array[3][1]);"))),

    # ragged
    dict(tag="REMEMBER", title=("8.2 Ragged arrays and null rows", "8.2 Ragged array sama baris null"),
         body=("Each row is its own array, so rows can have different lengths: a ragged array.\n"
               "You can give only the first size and make the rows later: new int[3][] → 3 row slots, all null.\n"
               "Only trailing sizes may be left out: new int[3][] ✅, new int[][3] ❌.\n"
               "• row is null → r[0][0] throws NullPointerException\n"
               "• row doesn't exist → x[5][0] throws ArrayIndexOutOfBoundsException",
               "Tiap baris itu array sendiri, jadi panjang barisnya boleh beda-beda: ragged array.\n"
               "Lu boleh ngasih ukuran pertama doang terus bikin barisnya belakangan: new int[3][] → 3 slot baris, semuanya null.\n"
               "Cuma ukuran yang di belakang yang boleh dikosongin: new int[3][] ✅, new int[][3] ❌.\n"
               "• barisnya null → r[0][0] ngelempar NullPointerException\n"
               "• barisnya gak ada → x[5][0] ngelempar ArrayIndexOutOfBoundsException"),
         code="""int[][] t = new int[3][];        // rows are null
for (int i = 0; i < t.length; i++)
  t[i] = new int[i + 1];         // row i gets i + 1 slots
System.out.println(t[2].length); // 3""",
         tests=[dict(main="int[][] t = new int[3][];\nfor (int i = 0; i < t.length; i++)\n  t[i] = new int[i + 1];\nSystem.out.println(t[2].length);", expect="3\n"),
                dict(main="int[][] m = {{1, 2, 3, 4, 5}, {2, 3, 4, 5}, {3, 4, 5}, {4, 5}, {5}};\nSystem.out.println(m.length + \" \" + m[1].length + \" \" + m[4].length);",
                     expect="5 4 1\n"),
                dict(main="int[][] x = new int[][3];", expect="COMPILE_ERROR"),
                dict(main="boolean[][] x = new boolean[3][];\nSystem.out.println(x[2]);\nx[2] = new boolean[3];\nSystem.out.println(x[2][2]);",
                     expect="null\nfalse\n")],
         qc=QC(("int[][] r = new int[3][];  r[0][0] = 1;  Which exception?", "int[][] r = new int[3][];  r[0][0] = 1;  Exception apa?"),
               ["NullPointerException", "java.lang.NullPointerException"],
               ("Row 0 exists as a slot. But what is in that slot right now?", "Slot baris 0 ada. Tapi isinya sekarang apa?"),
               ("NullPointerException. r[0] is null, there's no row array to put a 1 into.",
                "NullPointerException. r[0] itu null, gak ada array baris buat dimasukin 1."),
               code="int[][] r = new int[3][];\nr[0][0] = 1;")),

    # 8.3
    dict(tag="HOW", title=("8.3 Processing with nested loops", "8.3 Ngolah pake loop bersarang"),
         body=("Usual pattern: outer loop over rows, inner over columns. Use m[row].length inside so ragged arrays work too.\n"
               "Sum by COLUMN: flip it, outer loop over columns, inner over rows.\n"
               "Diagonal: m[i][i]. Anti-diagonal of n × n: m[i][n - 1 - i].\n"
               "foreach: for (int[] row : m) gives the REAL row (row[0] = 0 changes m), but v in for (int v : row) is a copy.",
               "Pola biasa: loop luar buat baris, loop dalem buat kolom. Pake m[row].length di dalem biar ragged array juga jalan.\n"
               "Jumlah per KOLOM: dibalik, loop luar buat kolom, loop dalem buat baris.\n"
               "Diagonal: m[i][i]. Anti-diagonal n × n: m[i][n - 1 - i].\n"
               "foreach: for (int[] row : m) ngasih baris yang ASLI (row[0] = 0 ngubah m), tapi v di for (int v : row) itu copy."),
         trace=dict(
             code=COLSUM,
             steps=[(1, [["m", "{{1, 2}, {3, 4}, {5, 6}}"]], "", "3 rows, 2 columns.", "3 baris, 2 kolom."),
                    (2, [["column", "0"]], "", "Outer loop: columns. m[0].length = 2.", "Loop luar: kolom. m[0].length = 2."),
                    (5, [["column", "0"], ["row", "0"], ["sum", "1"]], "", "Go DOWN column 0: m[0][0] = 1.", "Turun di kolom 0: m[0][0] = 1."),
                    (5, [["column", "0"], ["row", "2"], ["sum", "9"]], "", "+ m[1][0] + m[2][0] = 1 + 3 + 5.", "+ m[1][0] + m[2][0] = 1 + 3 + 5."),
                    (6, [["column", "0"], ["sum", "9"]], "column 0: 9\n", "Print column 0.", "Print kolom 0."),
                    (5, [["column", "1"], ["row", "2"], ["sum", "12"]], "column 0: 9\n", "sum starts at 0 again: 2 + 4 + 6.",
                     "sum mulai dari 0 lagi: 2 + 4 + 6."),
                    (6, [["column", "1"], ["sum", "12"]], "column 0: 9\ncolumn 1: 12\n", "Print column 1. column = 2 fails, done.",
                     "Print kolom 1. column = 2 gagal, selesai.")],
             test=dict(main=COLSUM)),
         tests=[dict(imports=ARR, main="int[][] values = {{3, 4, 5, 1}, {33, 6, 1, 2}};\nfor (int[] row : values) Arrays.sort(row);\n"
                                      "System.out.println(Arrays.toString(values[0]) + Arrays.toString(values[1]));",
                     expect="[1, 3, 4, 5][1, 2, 6, 33]\n"),
                dict(main="int[][] m = {{1, 2}, {3, 4}};\nfor (int[] row : m) row[0] = 0;\nfor (int[] row : m) for (int v : row) v = 9;\n"
                          "System.out.println(m[0][0] + \" \" + m[1][0] + \" \" + m[1][1]);", expect="0 0 4\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["15"],
               ("Which cells are m[0][0], m[1][1], m[2][2]?", "Sel mana aja m[0][0], m[1][1], m[2][2]?"),
               ("15. The main diagonal is 1, 5, 9.", "15. Diagonal utamanya 1, 5, 9."),
               code="int[][] m = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};\nint s = 0;\nfor (int i = 0; i < m.length; i++)\n  s += m[i][i];\nSystem.out.println(s);",
               test=dict(main="int[][] m = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};\nint s = 0;\nfor (int i = 0; i < m.length; i++)\n  s += m[i][i];\nSystem.out.println(s);"))),

    # 8.4
    dict(tag="HOW", title=("8.4 Passing 2D arrays, rows are references", "8.4 Ngirim array 2D, baris itu reference"), practice="III-4",
         body=("Like 1D: the method gets a copy of the reference, so element changes show up for the caller. Parameter type: int[][].\n"
               "Return one with new int[][]{…} (not a bare {{…}}).\n"
               "A method for int[] can take one row: m(values[row]).\n"
               "• int[] row = a[0]; is an alias of the row\n"
               "• a.clone() is SHALLOW: a new outer array, but the SAME rows\n"
               "• swapping rows only swaps references: int[] t = m[0]; m[0] = m[1]; m[1] = t;",
               "Kayak 1D: method dapet copy reference-nya, jadi perubahan elemen keliatan sama yang manggil. Tipe parameternya: int[][].\n"
               "Nge-return pake new int[][]{…} (bukan {{…}} doang).\n"
               "Method buat int[] bisa nerima satu baris: m(values[row]).\n"
               "• int[] row = a[0]; itu alias dari barisnya\n"
               "• a.clone() itu DANGKAL (shallow): array luar baru, tapi barisnya SAMA\n"
               "• nuker baris cuma nuker reference: int[] t = m[0]; m[0] = m[1]; m[1] = t;"),
         code=SUM2 + "\n\nsum(new int[][]{{1, 2}, {3, 4}})   // 10\n\n"
                     "int[][] a = {{1, 2}, {3, 4}};\nint[][] c = a.clone();\nc[0][0] = 5;            // a[0][0] is 5 too!\n"
                     "c[0] = new int[]{7, 7}; // only c's row 0 is replaced",
         tests=[dict(extra=SUM2, main="System.out.println(sum(new int[][]{{1, 2}, {3, 4}}));", expect="10\n"),
                dict(extra="static int[][] p() { return new int[][]{{1, 2, 3}, {2, 4, 5}}; }", main="System.out.println(p()[1][2]);", expect="5\n"),
                dict(extra="static int[][] p() { return {{1, 2, 3}, {2, 4, 5}}; }", main="", expect="COMPILE_ERROR"),
                dict(main="int[][] a = {{1, 2}, {3, 4}};\nint[][] c = a.clone();\nc[0][0] = 5;\nc[0] = new int[]{7, 7};\n"
                          "System.out.println(a[0][0] + \" \" + a[0][1] + \" \" + c[0][0]);", expect="5 2 7\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["99"],
               ("row is not a copy. Which array does it point at?", "row itu bukan copy. Dia nunjuk array yang mana?"),
               ("99. row and a[0] are the same array.", "99. row sama a[0] itu array yang sama."),
               code="int[][] a = {{1, 2}, {3, 4}};\nint[] row = a[0];\nrow[0] = 99;\nSystem.out.println(a[0][0]);",
               test=dict(main="int[][] a = {{1, 2}, {3, 4}};\nint[] row = a[0];\nrow[0] = 99;\nSystem.out.println(a[0][0]);"))),

    # 8.5–8.7
    dict(tag="HOW", title=("8.5 Applications: grading, closest pair, Sudoku", "8.5 Aplikasi: nilai ujian, pasangan terdekat, Sudoku"),
         body=("Grading: char[][] answers (row = student, column = question) against char[] keys.\n"
               "Closest pair: double[][] points, each row is {x, y}. Try every pair i < j, keep the smallest distance. O(n²).\n"
               "Sudoku: int[9][9]. Every row, every column and every 3×3 box must have 1–9 once (27 groups). "
               "Box k starts at row (k / 3) * 3, column (k % 3) * 3.",
               "Nilai ujian: char[][] answers (baris = mahasiswa, kolom = soal) dibandingin sama char[] keys.\n"
               "Pasangan terdekat: double[][] points, tiap baris itu {x, y}. Coba semua pasangan i < j, simpen jarak terkecil. O(n²).\n"
               "Sudoku: int[9][9]. Tiap baris, tiap kolom sama tiap kotak 3×3 harus punya 1–9 sekali (27 grup). "
               "Kotak k mulai dari baris (k / 3) * 3, kolom (k % 3) * 3."),
         code=GRADE + "\n// Student 0: 2\n// Student 1: 3",
         tests=[dict(main=GRADE, expect="Student 0: 2\nStudent 1: 3\n"),
                dict(main="int k = 5;\nSystem.out.println((k / 3) * 3 + \" \" + (k % 3) * 3);", expect="3 6\n")],
         qc=QC(("Add a third student {'D', 'A', 'A'}. What is their correct count?",
                "Tambahin mahasiswa ketiga {'D', 'A', 'A'}. Jumlah benernya berapa?"),
               ["1"],
               ("Compare column by column with keys {'D', 'B', 'D'}.", "Bandingin kolom per kolom sama keys {'D', 'B', 'D'}."),
               ("1. Only the first answer D matches.", "1. Cuma jawaban pertama D yang cocok."),
               test=dict(main="char[] keys = {'D', 'B', 'D'};\nchar[] s = {'D', 'A', 'A'};\nint correct = 0;\n"
                              "for (int j = 0; j < s.length; j++) if (s[j] == keys[j]) correct++;\nSystem.out.println(correct);"))),

    # 8.8
    dict(tag="REMEMBER", title=("8.8 Three and more dimensions", "8.8 Tiga dimensi atau lebih"),
         body=("Each extra dimension is one more pair of [ ]. Read indexes left to right: block, row, column.\n"
               "double[][][] x = new double[4][5][6] → x.length 4, x[2].length 5, x[0][0].length 6, 4 × 5 × 6 = 120 elements.\n"
               "A 3D initializer has THREE levels of { }. Only trailing sizes can be left out: new char[2][2][] ✅.\n"
               "A part is a smaller array: data[0] is an int[][] you can pass to a method.",
               "Tiap dimensi tambahan itu satu pasang [ ] lagi. Baca index dari kiri ke kanan: blok, baris, kolom.\n"
               "double[][][] x = new double[4][5][6] → x.length 4, x[2].length 5, x[0][0].length 6, 4 × 5 × 6 = 120 elemen.\n"
               "Initializer 3D punya TIGA lapis { }. Cuma ukuran belakang yang boleh dikosongin: new char[2][2][] ✅.\n"
               "Sebagian array itu array yang lebih kecil: data[0] itu int[][] yang bisa dikirim ke method."),
         code="""int[][][] data = {{{1, 2}, {3, 4}},
                  {{5, 6}, {7, 8}}};
data[1][0][0]     // 5
data[0]           // {{1, 2}, {3, 4}}

double[][][] weather = new double[10][24][2];  // day, hour, {temp, humidity}""",
         tests=[dict(main="double[][][] x = new double[4][5][6];\nSystem.out.println(x.length + \" \" + x[2].length + \" \" + x[0][0].length);", expect="4 5 6\n"),
                dict(main="int[][][] data = {{{1, 2}, {3, 4}}, {{5, 6}, {7, 8}}};\nSystem.out.println(data[1][0][0] + \" \" + data[0].length);", expect="5 2\n"),
                dict(main="char[][][] c = {{'a', 'b'}, {'c', 'd'}};", expect="COMPILE_ERROR"),
                dict(main="char[][][] c = new char[2][2][];\nSystem.out.println(c[1][1] == null);", expect="true\n")],
         qc=QC(("Same data. What is data[1][1][0]?", "data yang sama. data[1][1][0] berapa?"),
               ["7"],
               ("Second block {{5, 6}, {7, 8}} → second row → first value.", "Blok kedua {{5, 6}, {7, 8}} → baris kedua → nilai pertama."),
               ("7. Block 1 is {{5, 6}, {7, 8}}, row 1 is {7, 8}, index 0 is 7.",
                "7. Blok 1 itu {{5, 6}, {7, 8}}, baris 1 itu {7, 8}, index 0-nya 7."),
               test=dict(main="int[][][] data = {{{1, 2}, {3, 4}}, {{5, 6}, {7, 8}}};\nSystem.out.println(data[1][1][0]);"))),
]
