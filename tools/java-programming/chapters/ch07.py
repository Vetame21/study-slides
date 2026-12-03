"""Chapter 7 – Single-Dimensional Arrays. Source: the Java app's sections 7.1–7.13 (Liang), in the chat's teaching style.
Same format as ch09.py: tests are run in the JDK, quick checks are fill-ins (question, hint that asks back, answer)."""

CHAPTER = ("Chapter 7 · Single-Dimensional Arrays", "Bab 7 · Array Satu Dimensi")

ARR = "import java.util.Arrays;"
NO = (["no"], ["nggak", "gak", "ga", "enggak", "tidak", "no"])

MAXI = ("int[] a = {3, 7, 2, 7};\nint max = a[0], indexOfMax = 0;\nfor (int i = 1; i < a.length; i++)\n"
        "  if (a[i] > max) { max = a[i]; indexOfMax = i; }\nSystem.out.println(max + \" at \" + indexOfMax);")

ALIAS = ("int[] list1 = {1, 2, 3};\nint[] list2 = {7, 8, 9};\nlist2 = list1;\nlist1[0] = 0;\nlist2[2] = 2;\n"
         "System.out.println(Arrays.toString(list1));")

PASS = "static void m(int number, int[] numbers) {\n  number = 1001;\n  numbers[0] = 5555;\n}"
PASS_MAIN = 'int x = 1;\nint[] y = new int[3];\nm(x, y);\nSystem.out.println(x + " " + y[0]);'

BAD_REV = ("static void reverse(int[] list) {\n  int[] newList = new int[list.length];\n"
           "  for (int i = 0; i < list.length; i++)\n    newList[i] = list[list.length - 1 - i];\n  list = newList;\n}")
GOOD_REV = ("static int[] reverse(int[] list) {\n  int[] result = new int[list.length];\n"
            "  for (int i = 0, j = result.length - 1; i < list.length; i++, j--)\n    result[j] = list[i];\n  return result;\n}")

BSEARCH = ("static int binarySearch(int[] list, int key) {\n  int low = 0;\n  int high = list.length - 1;\n"
           "  while (high >= low) {\n    int mid = (low + high) / 2;\n    if (key < list[mid]) high = mid - 1;\n"
           "    else if (key == list[mid]) return mid;\n    else low = mid + 1;\n  }\n  return -1 - low;\n}")
BS_MAIN = "int[] list = {1, 4, 6, 8, 10, 15, 20};\nSystem.out.println(binarySearch(list, 11));"

LINEAR = ("static int linearSearch(int[] list, int key) {\n  for (int i = 0; i < list.length; i++)\n"
          "    if (key == list[i]) return i;\n  return -1;\n}")

SEL = ("static void selectionSort(int[] list) {\n  for (int i = 0; i < list.length; i++) {\n    int currentMin = list[i];\n"
       "    int currentMinIndex = i;\n    for (int j = i + 1; j < list.length; j++)\n"
       "      if (currentMin > list[j]) { currentMin = list[j]; currentMinIndex = j; }\n"
       "    if (currentMinIndex != i) {\n      list[currentMinIndex] = list[i];\n      list[i] = currentMin;\n    }\n  }\n}")
SEL_ONE = SEL.replace("i < list.length; i++) {\n    int currentMin", "i < 1; i++) {\n    int currentMin")  # only pass 1

VARARGS = ('static void printMax(double... numbers) {\n  if (numbers.length == 0) { System.out.println("No argument passed"); return; }\n'
           "  double result = numbers[0];\n  for (int i = 1; i < numbers.length; i++)\n    if (numbers[i] > result) result = numbers[i];\n"
           '  System.out.println("The max value is " + result);\n}')

CALC = ("class Calculator {\n  public static void main(String[] args) {\n    int a = Integer.parseInt(args[0]);\n"
        "    char op = args[1].charAt(0);\n    int b = Integer.parseInt(args[2]);\n"
        '    if (op == \'+\') System.out.println(a + " + " + b + " = " + (a + b));\n  }\n}')


def QC(q, accept, hint, a, code=None, test=None):
    d = dict(q=q, accept=accept, hint=hint, a=a)
    if code: d["code"] = code
    if test: d["test"] = test
    return d


SLIDES = [
    # 7.1–7.2
    dict(tag="WHAT", title=("7.1 Arrays: declare and create", "7.1 Array: deklarasi sama bikin"),
         body=("An array holds many values of ONE type under one name. You reach each one by its index.\n"
               "Why? \"Read 100 numbers, then count how many are above the average\": you need them all again after the average.\n"
               "• double[] myList;  only makes a reference variable. No array yet.\n"
               "• new double[10] builds the array on the heap and returns its reference.\n"
               "• The size belongs to the array, not the type, and can never change.",
               "Array nyimpen banyak nilai SATU tipe di bawah satu nama. Tiap nilai diambil lewat index-nya.\n"
               "Kenapa? \"Baca 100 angka, terus itung berapa yang di atas rata-rata\": lu butuh semua angkanya lagi abis dapet rata-ratanya.\n"
               "• double[] myList;  cuma bikin variabel reference. Array-nya belum ada.\n"
               "• new double[10] bikin array-nya di heap terus ngebalikin reference-nya.\n"
               "• Ukurannya punya array-nya, bukan tipenya, dan gak bisa diubah lagi."),
         code="""double[] myList;               // declare (preferred)
double myList[];               // allowed, C style
myList = new double[10];       // create: myList[0] … myList[9]
double[] list2 = new double[10];   // both at once

new int(5)     // ❌
int[5] a;      // ❌ no size in the type""",
         tests=[dict(main="double[] myList = new double[10];\nSystem.out.println(myList.length);", expect="10\n"),
                dict(main="int[] a = new int(5);", expect="COMPILE_ERROR"),
                dict(main="int[5] a;", expect="COMPILE_ERROR"),
                dict(main="int[] a = new int[];", expect="COMPILE_ERROR")],
         qc=QC(("Fill in: int[] a = ____ ;  to make an array of 5 ints.", "Isi: int[] a = ____ ;  biar jadi array 5 int."),
               ["new int[5]", "new int[5];"],
               ("You need the new operator, the element type, and the size in square brackets.",
                "Butuh operator new, tipe elemennya, sama ukurannya di kurung siku."),
               ("new int[5]", "new int[5]"))),

    # 7.2 length, defaults, indexes
    dict(tag="REMEMBER", title=("7.2 length, default values, indexes", "7.2 length, nilai default, index"), practice="I-6, I-30",
         body=("• a.length is a field: no ( ), unlike String's length(). It's read-only.\n"
               "• New arrays are filled with defaults: 0 for numbers, 0.0, '\\u0000' for char, false, null for objects.\n"
               "• Indexes go from 0 to length - 1. Outside → ArrayIndexOutOfBoundsException (at RUN time).\n"
               "• No \"from the end\" indexes: a[-1] throws too.\n"
               "• The index must be an int (or byte, short, char), never a double.",
               "• a.length itu field: tanpa ( ), beda sama length() punya String. Cuma bisa dibaca.\n"
               "• Array baru langsung keisi default: 0 buat angka, 0.0, '\\u0000' buat char, false, null buat object.\n"
               "• Index dari 0 sampe length - 1. Di luar itu → ArrayIndexOutOfBoundsException (pas RUN).\n"
               "• Gak ada index \"dari belakang\": a[-1] juga error.\n"
               "• Index harus int (atau byte, short, char), gak boleh double."),
         code="""int[] x = new int[3];
System.out.println(x[0]);   // 0 (default)
System.out.println(x[3]);   // ArrayIndexOutOfBoundsException

for (int i = 0; i <= x.length; i++)   // ❌ <= goes one too far""",
         tests=[dict(main="int[] x = new int[3];\nSystem.out.println(x[0]);", expect="0\n"),
                dict(main="int[] x = new int[3];\nSystem.out.println(x[3]);", expect="EXC:ArrayIndexOutOfBoundsException"),
                dict(main="int[] x = new int[3];\nx.length = 10;", expect="COMPILE_ERROR"),
                dict(main="int[] x = new int[3];\nSystem.out.println(x[1.0]);", expect="COMPILE_ERROR"),
                dict(main='boolean[] b = new boolean[1];\nString[] s = new String[1];\nchar[] c = new char[1];\n'
                          'System.out.println(b[0] + " " + s[0] + " " + (int)c[0]);', expect="false null 0\n")],
         qc=QC(("int i is declared BEFORE the loop. After the loop, x[i] = 1; runs. Which exception?",
                "int i dideklarasiin SEBELUM loop. Abis loop, x[i] = 1; dijalanin. Exception apa?"),
               ["ArrayIndexOutOfBoundsException", "java.lang.ArrayIndexOutOfBoundsException"],
               ("When the loop ends, what is i? Is that a valid index?", "Pas loop-nya selesai, i berapa? Itu index yang valid gak?"),
               ("ArrayIndexOutOfBoundsException. The loop stops when i == x.length, and the last index is x.length - 1.",
                "ArrayIndexOutOfBoundsException. Loop-nya berhenti pas i == x.length, padahal index terakhir x.length - 1."),
               code="int[] x = new int[3];\nint i;\nfor (i = 0; i < x.length; i++) x[i] = i;\nx[i] = 1;")),

    # 7.2 initializer
    dict(tag="HOW", title=("7.2 Array initializers", "7.2 Array initializer"),
         body=("Shorthand: double[] myList = {1.9, 2.9, 3.4, 3.5}; makes the array and fills it in one go.\n"
               "It ONLY works in the declaration statement. Later, use new double[]{…} (an anonymous array).\n"
               "Never write a size AND a list: new int[3]{1, 2, 3} is an error.",
               "Singkatan: double[] myList = {1.9, 2.9, 3.4, 3.5}; bikin array-nya sekaligus ngisi.\n"
               "Ini CUMA bisa di statement deklarasi. Abis itu, pake new double[]{…} (array anonim).\n"
               "Jangan pernah nulis ukuran DAN isi: new int[3]{1, 2, 3} itu error."),
         code="""double[] myList = {1.9, 2.9, 3.4, 3.5};    // ✅

double[] other;
other = {1.9, 2.9};                      // ❌
other = new double[]{1.9, 2.9};          // ✅
int[] bad = new int[3]{1, 2, 3};         // ❌""",
         tests=[dict(main="double[] myList = {1.9, 2.9, 3.4, 3.5};\nSystem.out.println(myList.length + \" \" + myList[3]);", expect="4 3.5\n"),
                dict(main="double[] other;\nother = {1.9, 2.9};", expect="COMPILE_ERROR"),
                dict(main="double[] other;\nother = new double[]{1.9, 2.9};\nSystem.out.println(other[1]);", expect="2.9\n"),
                dict(main="int[] bad = new int[3]{1, 2, 3};", expect="COMPILE_ERROR")],
         qc=QC(("int[] a; a = {1, 2, 3};  Does this compile? (yes/no)", "int[] a; a = {1, 2, 3};  Ini ke-compile gak? (ya/nggak)"),
               NO,
               ("Is the { } on the same statement as the declaration?", "{ }-nya ada di statement yang sama kayak deklarasinya gak?"),
               ("No. {…} alone only works in the declaration. Write a = new int[]{1, 2, 3};",
                "Nggak. {…} doang cuma bisa pas deklarasi. Tulis a = new int[]{1, 2, 3};"))),

    # 7.2 common operations
    dict(tag="HOW", title=("7.2 Common array loops", "7.2 Loop array yang sering dipake"),
         body=("The usual: sum, largest value and its index, shift left (rotate), shuffle.\n"
               "Largest: start with a[0], go from 1, keep the best. A strict > keeps the FIRST position of the max.\n"
               "Average: if sum and length are both int, sum / length cuts the decimals (13 / 3 = 4).",
               "Yang biasa: jumlah, nilai terbesar sama index-nya, geser kiri (rotate), acak.\n"
               "Terbesar: mulai dari a[0], jalan dari 1, simpen yang paling gede. > yang strict nyimpen posisi max yang PERTAMA.\n"
               "Rata-rata: kalau sum sama length dua-duanya int, sum / length motong desimalnya (13 / 3 = 4)."),
         trace=dict(
             code=MAXI,
             steps=[(1, [["a", "[3, 7, 2, 7]"]], "", "Two 7s. Which index will win?", "Ada dua 7. Index mana yang menang?"),
                    (2, [["max", "3"], ["indexOfMax", "0"]], "", "Assume the first one is the biggest.", "Anggep yang pertama paling gede."),
                    (4, [["i", "1"], ["max", "7"], ["indexOfMax", "1"]], "", "7 > 3 → new max at index 1.", "7 > 3 → max baru di index 1."),
                    (4, [["i", "2"], ["max", "7"], ["indexOfMax", "1"]], "", "2 > 7? No.", "2 > 7? Nggak."),
                    (4, [["i", "3"], ["max", "7"], ["indexOfMax", "1"]], "", "7 > 7? No! Strict >, so index stays 1.",
                     "7 > 7? Nggak! > yang strict, jadi index tetep 1."),
                    (5, [["max", "7"], ["indexOfMax", "1"]], "7 at 1\n", "The first 7 wins.", "7 yang pertama menang.")],
             test=dict(main=MAXI)),
         tests=[dict(imports=ARR, main="int[] a = {1, 2, 3, 4};\nint temp = a[0];\nfor (int i = 1; i < a.length; i++) a[i - 1] = a[i];\n"
                                      "a[a.length - 1] = temp;\nSystem.out.println(Arrays.toString(a));", expect="[2, 3, 4, 1]\n"),
                dict(main="int[] a = {4, 4, 5};\nint sum = 0;\nfor (int v : a) sum += v;\nSystem.out.println(sum / a.length);", expect="4\n")],
         qc=QC(("Change > to >= in the loop. What does it print now?", "Ganti > jadi >= di loop-nya. Sekarang nge-print apa?"),
               ["7 at 3"],
               ("At i = 3: is 7 >= 7?", "Pas i = 3: 7 >= 7 gak?"),
               ("7 at 3. With >= an equal value also replaces it, so the LAST 7 wins.",
                "7 at 3. Pake >= nilai yang sama juga ngegantiin, jadi 7 yang TERAKHIR menang."),
               test=dict(main=MAXI.replace("a[i] > max", "a[i] >= max")))),

    # 7.2 foreach
    dict(tag="HOW", title=("7.2 The foreach loop", "7.2 Loop foreach"),
         body=("for (double value : myList) visits every element in order, no index needed.\n"
               "value is a COPY of the element: changing it doesn't change the array.\n"
               "Need to change elements, go backwards, or only do part? Use a normal for with an index.",
               "for (double value : myList) ngunjungin tiap elemen berurutan, gak perlu index.\n"
               "value itu COPY dari elemennya: ngubah dia gak ngubah array-nya.\n"
               "Mau ngubah elemen, jalan mundur, atau cuma sebagian? Pake for biasa yang pake index."),
         code="""int[] a = {1, 2, 3};
for (int v : a)
  v = v * 2;                         // only the copy changes
System.out.println(Arrays.toString(a));   // [1, 2, 3]""",
         tests=[dict(imports=ARR, main="int[] a = {1, 2, 3};\nfor (int v : a)\n  v = v * 2;\nSystem.out.println(Arrays.toString(a));", expect="[1, 2, 3]\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["[2, 4, 6]", "[2,4,6]", "2 4 6"],
               ("This one uses an index, not a copy. a[i] IS the element.", "Yang ini pake index, bukan copy. a[i] ITU elemennya."),
               ("[2, 4, 6]. a[i] *= 2 writes into the array itself.", "[2, 4, 6]. a[i] *= 2 nulis langsung ke array-nya."),
               code="int[] a = {1, 2, 3};\nfor (int i = 0; i < a.length; i++)\n  a[i] *= 2;\nSystem.out.println(Arrays.toString(a));",
               test=dict(imports=ARR, main="int[] a = {1, 2, 3};\nfor (int i = 0; i < a.length; i++)\n  a[i] *= 2;\nSystem.out.println(Arrays.toString(a));"))),

    # 7.3–7.4
    dict(tag="HOW", title=("7.3 Applications: counting and a deck of cards", "7.3 Aplikasi: ngitung sama dek kartu"),
         body=("Counting letters: int[] counts = new int[26]; then counts[ch - 'a']++. ch - 'a' turns 'a'..'z' into 0..25.\n"
               "Deck: int[] deck = new int[52] holding 0..51. For card c:\n"
               "• rank = c % 13 → A, 2, …, 10, J, Q, K\n"
               "• suit = c / 13 → 0 Spades, 1 Hearts, 2 Diamonds, 3 Clubs\n"
               "Shuffle: swap each card with a random one.",
               "Ngitung huruf: int[] counts = new int[26]; terus counts[ch - 'a']++. ch - 'a' ngubah 'a'..'z' jadi 0..25.\n"
               "Dek kartu: int[] deck = new int[52] isinya 0..51. Buat kartu c:\n"
               "• rank = c % 13 → A, 2, …, 10, J, Q, K\n"
               "• suit = c / 13 → 0 Spades, 1 Hearts, 2 Diamonds, 3 Clubs\n"
               "Acak: tuker tiap kartu sama satu kartu acak."),
         code="""String[] suits = {"Spades", "Hearts", "Diamonds", "Clubs"};
String[] ranks = {"Ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King"};
int c = 15;
System.out.println(ranks[c % 13] + " of " + suits[c / 13]);   // 3 of Hearts""",
         tests=[dict(main='String[] suits = {"Spades", "Hearts", "Diamonds", "Clubs"};\n'
                          'String[] ranks = {"Ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King"};\n'
                          'int c = 15;\nSystem.out.println(ranks[c % 13] + " of " + suits[c / 13]);', expect="3 of Hearts\n"),
                dict(main='int[] counts = new int[26];\nfor (char ch : "banana".toCharArray()) counts[ch - \'a\']++;\n'
                          "System.out.println(counts[0] + \" \" + counts['n' - 'a']);", expect="3 2\n")],
         qc=QC(("Card number 51: rank and suit?", "Kartu nomor 51: rank sama suit-nya?"),
               ["King of Clubs", "king clubs", "king of club"],
               ("51 % 13 = ? and 51 / 13 = ?", "51 % 13 = ? terus 51 / 13 = ?"),
               ("King of Clubs. 51 % 13 = 12 → King, 51 / 13 = 3 → Clubs. It's the last card.",
                "King of Clubs. 51 % 13 = 12 → King, 51 / 13 = 3 → Clubs. Itu kartu terakhir."),
               test=dict(main='String[] suits = {"Spades", "Hearts", "Diamonds", "Clubs"};\n'
                              'String[] ranks = {"Ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King"};\n'
                              'int c = 51;\nSystem.out.println(ranks[c % 13] + " of " + suits[c / 13]);'))),

    # 7.5
    dict(tag="HOW", title=("7.5 Copying arrays", "7.5 Ngopy array"),
         body=("list2 = list1; does NOT copy the array. It copies the reference: both names now point at the SAME array.\n"
               "The array list2 used to point at becomes garbage.\n"
               "Three real copies:\n"
               "• a loop: target[i] = source[i]\n"
               "• System.arraycopy(src, srcPos, dest, destPos, length): dest must already exist (all lowercase: arraycopy)\n"
               "• source.clone()",
               "list2 = list1; GAK ngopy array-nya. Yang dicopy reference-nya: dua nama itu sekarang nunjuk array yang SAMA.\n"
               "Array yang tadinya ditunjuk list2 jadi sampah (garbage).\n"
               "Tiga cara copy beneran:\n"
               "• loop: target[i] = source[i]\n"
               "• System.arraycopy(src, srcPos, dest, destPos, length): dest harus udah ada (huruf kecil semua: arraycopy)\n"
               "• source.clone()"),
         trace=dict(
             code=ALIAS,
             steps=[(1, [["list1", "→ A [1, 2, 3]"]], "", "Array A on the heap.", "Array A di heap."),
                    (2, [["list1", "→ A [1, 2, 3]"], ["list2", "→ B [7, 8, 9]"]], "", "Array B.", "Array B."),
                    (3, [["list1", "→ A [1, 2, 3]"], ["list2", "→ A [1, 2, 3]"]], "",
                     "Only the reference is copied. Both point at A. B is now garbage.",
                     "Cuma reference-nya yang dicopy. Dua-duanya nunjuk A. B sekarang sampah."),
                    (4, [["list1", "→ A [0, 2, 3]"], ["list2", "→ A [0, 2, 3]"]], "", "Change A through list1…",
                     "Ubah A lewat list1…"),
                    (5, [["list1", "→ A [0, 2, 2]"], ["list2", "→ A [0, 2, 2]"]], "", "…and through list2. Same array.",
                     "…terus lewat list2. Array-nya sama."),
                    (6, [["list1", "→ A [0, 2, 2]"], ["list2", "→ A [0, 2, 2]"]], "[0, 2, 2]\n", "list1 sees list2's change.",
                     "list1 ngeliat perubahan dari list2.")],
             test=dict(imports=ARR, main=ALIAS)),
         tests=[dict(imports=ARR, main="int[] src = {1, 2, 3, 4, 5};\nint[] dest = new int[5];\nSystem.arraycopy(src, 1, dest, 0, 3);\n"
                                      "System.out.println(Arrays.toString(dest));", expect="[2, 3, 4, 0, 0]\n"),
                dict(main="int[] a = {1, 2};\nint[] b = a.clone();\nb[0] = 9;\nSystem.out.println(a[0]);", expect="1\n"),
                dict(main="int[] a = {1}, b = new int[1];\nSystem.arrayCopy(a, 0, b, 0, 1);", expect="COMPILE_ERROR")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["[0, 3, 4, 0]", "[0,3,4,0]", "0 3 4 0"],
               ("Start reading src at index 2, write into dest from index 1, copy 2 values.",
                "Mulai baca src dari index 2, tulis ke dest mulai index 1, copy 2 nilai."),
               ("[0, 3, 4, 0]. src[2] = 3 goes to dest[1], src[3] = 4 to dest[2]. The rest stays 0.",
                "[0, 3, 4, 0]. src[2] = 3 masuk dest[1], src[3] = 4 ke dest[2]. Sisanya tetep 0."),
               code="int[] src = {1, 2, 3, 4, 5};\nint[] dest = new int[4];\nSystem.arraycopy(src, 2, dest, 1, 2);\nSystem.out.println(Arrays.toString(dest));",
               test=dict(imports=ARR, main="int[] src = {1, 2, 3, 4, 5};\nint[] dest = new int[4];\nSystem.arraycopy(src, 2, dest, 1, 2);\nSystem.out.println(Arrays.toString(dest));"))),

    # 7.6–7.7
    dict(tag="HOW", title=("7.6 Passing arrays to methods", "7.6 Ngirim array ke method"),
         body=("Still pass by value. But for an array, the value IS the reference.\n"
               "• int → the method gets a copy of the number. The caller's variable can't change.\n"
               "• int[] → the method gets a copy of the reference, so it shares the SAME array. Element changes show up for the caller.\n"
               "Arrays live on the heap, variables and parameters on the stack.",
               "Tetep pass by value. Tapi buat array, nilainya ITU reference.\n"
               "• int → method dapet copy angkanya. Variabel yang manggil gak bisa berubah.\n"
               "• int[] → method dapet copy reference-nya, jadi pake array yang SAMA. Perubahan elemen keliatan sama yang manggil.\n"
               "Array tinggal di heap, variabel sama parameter di stack."),
         trace=dict(
             code=PASS + "\n\n// in main:\n" + PASS_MAIN,
             steps=[(7, [["x", "1"]], "", "main: x = 1.", "main: x = 1."),
                    (8, [["x", "1"], ["y", "→ [0, 0, 0]"]], "", "y points at an array on the heap.", "y nunjuk array di heap."),
                    (9, [["x", "1"], ["y", "→ [0, 0, 0]"]], "", "Call: copy of 1, copy of the reference.", "Panggil: copy dari 1, copy dari reference-nya."),
                    (2, [["number", "1001"], ["numbers", "→ [0, 0, 0]"]], "", "number is m's own copy. x isn't touched.",
                     "number itu copy punya m sendiri. x gak kesentuh."),
                    (3, [["number", "1001"], ["numbers", "→ [5555, 0, 0]"]], "", "numbers points at the SAME array as y.",
                     "numbers nunjuk array yang SAMA kayak y."),
                    (10, [["x", "1"], ["y", "→ [5555, 0, 0]"]], "1 5555\n", "x still 1, but y[0] changed.",
                     "x tetep 1, tapi y[0] berubah.")],
             test=dict(extra=PASS, main=PASS_MAIN)),
         tests=[dict(extra="static void printArray(int[] a) { for (int v : a) System.out.print(v); System.out.println(); }",
                     main="printArray(new int[]{3, 1, 2});", expect="312\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["10 0"],
               ("Which one is an int and which one is an array?", "Yang mana int, yang mana array?"),
               ("10 0. a is a copy of n, so n stays 10. arr shares the array, so arr[0] really becomes 0.",
                "10 0. a itu copy dari n, jadi n tetep 10. arr pake array yang sama, jadi arr[0] beneran jadi 0."),
               code="static void f(int a, int[] arr) { a = 0; arr[0] = 0; }\n\n// in main:\nint n = 10;\nint[] t = {10};\nf(n, t);\n"
                    "System.out.println(n + \" \" + t[0]);",
               test=dict(extra="static void f(int a, int[] arr) { a = 0; arr[0] = 0; }",
                         main="int n = 10;\nint[] t = {10};\nf(n, t);\nSystem.out.println(n + \" \" + t[0]);"))),

    # 7.7–7.8
    dict(tag="HOW", title=("7.8 Returning an array (the reverse trap)", "7.8 Ngebalikin array (jebakan reverse)"),
         body=("A method can return an array: the return type is int[], and it returns the reference (no copy).\n"
               "Exam favourite: a method that builds a new array and ends with list = newList;. "
               "That only moves the method's own copy of the reference. The caller still sees the old array.\n"
               "Fix: return the new array, and let the caller store it.",
               "Method bisa ngebalikin array: tipe return-nya int[], dan yang dibalikin reference-nya (gak dicopy).\n"
               "Favorit ujian: method yang bikin array baru terus diakhirin list = newList;. "
               "Itu cuma mindahin copy reference punya method-nya sendiri. Yang manggil tetep ngeliat array lama.\n"
               "Benerinnya: return array barunya, terus yang manggil yang nyimpen."),
         wr=dict(wrong=BAD_REV + "\n// reverse(a);  a is unchanged ❌",
                 right=GOOD_REV + "\n// a = reverse(a);  ✅",
                 reason=("list = newList; changes only the local copy of the reference. Returning the array hands it to the caller.",
                         "list = newList; cuma ngubah copy reference yang lokal. Nge-return array-nya ngasih dia ke yang manggil.")),
         tests=[dict(imports=ARR, extra=BAD_REV, main="int[] a = {1, 2, 3};\nreverse(a);\nSystem.out.println(Arrays.toString(a));", expect="[1, 2, 3]\n"),
                dict(imports=ARR, extra=GOOD_REV, main="int[] a = {1, 2, 3, 4, 5, 6};\nint[] b = reverse(a);\n"
                                                     "System.out.println(Arrays.toString(a) + \" \" + Arrays.toString(b));",
                     expect="[1, 2, 3, 4, 5, 6] [6, 5, 4, 3, 2, 1]\n"),
                dict(extra="static int[] f() { return {1, 2}; }", main="", expect="COMPILE_ERROR")],
         qc=QC(("Using the WRONG reverse: int[] a = {1, 2, 3}; reverse(a); What is a[0]?",
                "Pake reverse yang SALAH: int[] a = {1, 2, 3}; reverse(a); a[0] berapa?"),
               ["1"],
               ("Did anything write into a's array, or only into newList?", "Ada yang nulis ke array a gak, atau cuma ke newList?"),
               ("1. Only newList was filled. a's array was never touched.", "1. Cuma newList yang diisi. Array a gak pernah disentuh."),
               test=dict(extra=BAD_REV, main="int[] a = {1, 2, 3};\nreverse(a);\nSystem.out.println(a[0]);"))),

    # 7.9
    dict(tag="REMEMBER", title=("7.9 Varargs: type... name", "7.9 Varargs: tipe... nama"),
         body=("double... numbers accepts any number of doubles (0 or more), or one double[]. Inside, it's a normal array.\n"
               "• only ONE varargs parameter per method\n"
               "• it must be the LAST parameter\n"
               "• ints get widened to double, but an int[] can't be passed as double...",
               "double... numbers nerima double berapa aja (0 atau lebih), atau satu double[]. Di dalem, dia array biasa.\n"
               "• cuma SATU parameter varargs per method\n"
               "• harus jadi parameter TERAKHIR\n"
               "• int dilebarin jadi double, tapi int[] gak bisa dikirim sebagai double..."),
         code=VARARGS + "\n\nprintMax(34, 3, 3, 2, 56.5);       // The max value is 56.5\nprintMax(new double[]{1, 2, 3});   // The max value is 3.0\nprintMax();                        // No argument passed",
         tests=[dict(extra=VARARGS, main="printMax(34, 3, 3, 2, 56.5);\nprintMax(new double[]{1, 2, 3});\nprintMax();",
                     expect="The max value is 56.5\nThe max value is 3.0\nNo argument passed\n"),
                dict(extra="static void p(double... n, String s) { }", main="", expect="COMPILE_ERROR"),
                dict(extra="static void p(int n, double... d) { System.out.println(n + d.length); }", main="p(1, 2, 3);", expect="3\n"),
                dict(extra=VARARGS, main="printMax(new int[]{1, 2});", expect="COMPILE_ERROR")],
         qc=QC(("static void p(double... n, String s)  Does this compile? (yes/no)",
                "static void p(double... n, String s)  Ini ke-compile gak? (ya/nggak)"),
               NO,
               ("Where must the varargs parameter be?", "Parameter varargs harus ada di mana?"),
               ("No. The varargs must be the last parameter. p(String s, double... n) would work.",
                "Nggak. Varargs harus parameter terakhir. p(String s, double... n) baru bisa."))),

    # 7.10
    dict(tag="HOW", title=("7.10 Linear and binary search", "7.10 Linear search sama binary search"),
         body=("Linear: check each element in order. Works on any array. Returns the first matching index, or -1. O(n).\n"
               "Binary: the array MUST be sorted. Compare with the middle: smaller → left half, bigger → right half. O(log n).\n"
               "Not found → returns -(insertion point) - 1, which is always negative. The insertion point is low when the loop ends.",
               "Linear: cek tiap elemen berurutan. Bisa di array apa aja. Ngebalikin index pertama yang cocok, atau -1. O(n).\n"
               "Binary: array-nya HARUS udah urut. Bandingin sama yang tengah: lebih kecil → setengah kiri, lebih gede → setengah kanan. O(log n).\n"
               "Gak ketemu → ngebalikin -(titik sisip) - 1, yang pasti negatif. Titik sisipnya itu low pas loop-nya selesai."),
         trace=dict(
             code=BSEARCH + "\n\n// in main:\n" + BS_MAIN,
             steps=[(14, [["list", "[1, 4, 6, 8, 10, 15, 20]"]], "", "Sorted. Search for 11.", "Udah urut. Cari 11."),
                    (3, [["low", "0"], ["high", "6"]], "", "The whole array.", "Seluruh array."),
                    (5, [["low", "0"], ["high", "6"], ["mid", "3"]], "", "list[3] = 8.", "list[3] = 8."),
                    (8, [["low", "4"], ["high", "6"]], "", "11 > 8 → right half: low = 4.", "11 > 8 → setengah kanan: low = 4."),
                    (5, [["low", "4"], ["high", "6"], ["mid", "5"]], "", "list[5] = 15.", "list[5] = 15."),
                    (6, [["low", "4"], ["high", "4"]], "", "11 < 15 → left: high = 4.", "11 < 15 → kiri: high = 4."),
                    (5, [["low", "4"], ["high", "4"], ["mid", "4"]], "", "list[4] = 10.", "list[4] = 10."),
                    (8, [["low", "5"], ["high", "4"]], "", "11 > 10 → low = 5.", "11 > 10 → low = 5."),
                    (4, [["low", "5"], ["high", "4"]], "", "4 >= 5 is false → stop. 11 would go at index 5.",
                     "4 >= 5 false → berhenti. 11 bakal masuk di index 5."),
                    (10, [["low", "5"]], "", "return -1 - 5 = -6.", "return -1 - 5 = -6."),
                    (15, [], "-6\n", "Negative = not found.", "Negatif = gak ketemu.")],
             test=dict(extra=BSEARCH, main=BS_MAIN)),
         tests=[dict(extra=LINEAR, main="int[] list = {1, 4, 4, 2, 5, -3, 6, 2};\n"
                                        "System.out.println(linearSearch(list, 4) + \" \" + linearSearch(list, -4) + \" \" + linearSearch(list, -3));",
                     expect="1 -1 5\n"),
                dict(extra=BSEARCH, main="System.out.println(binarySearch(new int[]{2, 4, 7}, 1));", expect="-1\n")],
         qc=QC(("linearSearch on {1, 4, 4, 2, 5, -3, 6, 2} for key 2. Result?",
                "linearSearch di {1, 4, 4, 2, 5, -3, 6, 2} nyari key 2. Hasilnya?"),
               ["3"],
               ("There are two 2s. Linear search stops at the first one. What's its index (from 0)?",
                "Ada dua angka 2. Linear search berhenti di yang pertama. Index-nya (dari 0) berapa?"),
               ("3. The first 2 is at index 3. It returns right away.", "3. Angka 2 pertama ada di index 3. Langsung di-return."),
               test=dict(extra=LINEAR, main="System.out.println(linearSearch(new int[]{1, 4, 4, 2, 5, -3, 6, 2}, 2));"))),

    # 7.11
    dict(tag="HOW", title=("7.11 Selection sort", "7.11 Selection sort"),
         body=("Pass i: find the smallest value in list[i..end], then SWAP it with list[i]. After pass i, position i is final.\n"
               "It's a swap, not a shift: the old list[i] jumps to where the minimum was.\n"
               "It sorts in place (the array is shared), so it returns nothing.",
               "Putaran i: cari nilai paling kecil di list[i..akhir], terus TUKER sama list[i]. Abis putaran i, posisi i udah final.\n"
               "Ini tuker, bukan geser: list[i] yang lama loncat ke tempat minimum-nya tadi.\n"
               "Ngurutinnya langsung di array-nya (array-nya dipake bareng), jadi gak ngebalikin apa-apa."),
         code="""{3.1, 3.1, 2.5, 6.4, 2.1}
pass 1: 2.1 3.1 2.5 6.4 3.1   (2.1 ↔ list[0])
pass 2: 2.1 2.5 3.1 6.4 3.1
pass 3: 2.1 2.5 3.1 6.4 3.1   (already the min)
pass 4: 2.1 2.5 3.1 3.1 6.4""",
         tests=[dict(imports=ARR, extra=SEL, main="int[] a = {5, 1, 4, 2};\nselectionSort(a);\nSystem.out.println(Arrays.toString(a));",
                     expect="[1, 2, 4, 5]\n")],
         qc=QC(("{5, 1, 4, 2}: what does the array look like after pass 1 only?",
                "{5, 1, 4, 2}: array-nya kayak gimana abis putaran 1 doang?"),
               ["[1, 5, 4, 2]", "[1,5,4,2]", "1 5 4 2"],
               ("The smallest is 1, at index 1. Swap it with index 0. Don't shift anything else.",
                "Yang paling kecil 1, di index 1. Tuker sama index 0. Yang lain jangan digeser."),
               ("[1, 5, 4, 2]. 1 and 5 swap places; 4 and 2 haven't moved yet.",
                "[1, 5, 4, 2]. 1 sama 5 tukeran tempat; 4 sama 2 belum gerak."),
               test=dict(imports=ARR, extra=SEL_ONE, main="int[] a = {5, 1, 4, 2};\nselectionSort(a);\nSystem.out.println(Arrays.toString(a));"))),

    # 7.12
    dict(tag="REMEMBER", title=("7.12 The Arrays class", "7.12 Class Arrays"),
         body=("java.util.Arrays has ready-made static methods:\n"
               "• Arrays.sort(a): ascending, in place\n"
               "• Arrays.binarySearch(a, key): a must be sorted; not found → -(insertion point) - 1\n"
               "• Arrays.equals(a, b): same length and same elements\n"
               "• Arrays.fill(a, v), Arrays.toString(a) → \"[1, 2, 3]\"\n"
               "a == b and a.equals(b) only compare references. println(a) prints junk like [I@1b6d3586.\n"
               "Sorting follows Unicode: digits < uppercase < lowercase.",
               "java.util.Arrays punya method static siap pakai:\n"
               "• Arrays.sort(a): naik, langsung di array-nya\n"
               "• Arrays.binarySearch(a, key): a harus urut; gak ketemu → -(titik sisip) - 1\n"
               "• Arrays.equals(a, b): panjang sama dan elemennya sama\n"
               "• Arrays.fill(a, v), Arrays.toString(a) → \"[1, 2, 3]\"\n"
               "a == b sama a.equals(b) cuma ngebandingin reference. println(a) nge-print sampah kayak [I@1b6d3586.\n"
               "Ngurutin ngikutin Unicode: angka < huruf besar < huruf kecil."),
         code="""char[] mix = {'a', 'A', '4', 'F', 'D', 'P'};
Arrays.sort(mix);
System.out.println(Arrays.toString(mix));   // [4, A, D, F, P, a]

char[] chars = {'a', 'c', 'g', 'x', 'y', 'z'};
Arrays.binarySearch(chars, 't')             // -4 (would go at index 3)""",
         tests=[dict(imports=ARR, main="char[] mix = {'a', 'A', '4', 'F', 'D', 'P'};\nArrays.sort(mix);\nSystem.out.println(Arrays.toString(mix));",
                     expect="[4, A, D, F, P, a]\n"),
                dict(imports=ARR, main="char[] chars = {'a', 'c', 'g', 'x', 'y', 'z'};\nSystem.out.println(Arrays.binarySearch(chars, 't'));", expect="-4\n"),
                dict(imports=ARR, main="int[] a = {1, 2}, b = {1, 2};\nSystem.out.println((a == b) + \" \" + a.equals(b) + \" \" + Arrays.equals(a, b));",
                     expect="false false true\n")],
         qc=QC(("int[] a = {1, 2}, b = {1, 2};  What is a.equals(b)?", "int[] a = {1, 2}, b = {1, 2};  a.equals(b) hasilnya apa?"),
               ["false"],
               ("For arrays, equals is the same as ==. Are a and b the same array object?",
                "Buat array, equals sama aja kayak ==. a sama b itu object array yang sama gak?"),
               ("false. Two different arrays. Use Arrays.equals(a, b) to compare contents (true).",
                "false. Dua array yang beda. Pake Arrays.equals(a, b) buat ngebandingin isinya (true)."),
               test=dict(main="int[] a = {1, 2}, b = {1, 2};\nSystem.out.println(a.equals(b));"))),

    # 7.13
    dict(tag="REMEMBER", title=("7.13 Command-line arguments", "7.13 Argumen command-line"),
         body=("main(String[] args) is a normal method. Words after the class name become args:\n"
               "java TestMain arg0 arg1 arg2 → args[0] = \"arg0\", …\n"
               "• the class name is NOT in args\n"
               "• no arguments → args is an empty array (length 0), not null\n"
               "• everything is a String: use Integer.parseInt(args[0]) for numbers\n"
               "• quote an argument with spaces: java Test a \"b c\" d has 3 args\n"
               "• * in a shell expands to file names, so write \"*\"",
               "main(String[] args) itu method biasa. Kata-kata abis nama class jadi args:\n"
               "java TestMain arg0 arg1 arg2 → args[0] = \"arg0\", …\n"
               "• nama class-nya GAK masuk args\n"
               "• gak ada argumen → args itu array kosong (length 0), bukan null\n"
               "• semuanya String: pake Integer.parseInt(args[0]) buat angka\n"
               "• argumen yang ada spasinya dikasih kutip: java Test a \"b c\" d itu 3 argumen\n"
               "• * di shell jadi nama-nama file, jadi tulis \"*\""),
         code=CALC + "\n// java Calculator 2 + 3   →   2 + 3 = 5",
         tests=[dict(classes=CALC, main='Calculator.main(new String[]{"2", "+", "3"});', expect="2 + 3 = 5\n"),
                dict(classes="class T {\n  public static void main(String[] args) { System.out.println(args.length); }\n}",
                     main="T.main(new String[0]);", expect="0\n")],
         qc=QC(("java Test 5 7  and main does System.out.println(args[0] + args[1]);  What prints?",
                "java Test 5 7  terus main ngejalanin System.out.println(args[0] + args[1]);  Yang ke-print apa?"),
               ["57"],
               ("What type are args[0] and args[1]? What does + do with that type?",
                "args[0] sama args[1] tipenya apa? + ngapain sama tipe itu?"),
               ("57. They're Strings, so + glues them. Use Integer.parseInt to get 12.",
                "57. Itu String, jadi + nyambungin. Pake Integer.parseInt biar dapet 12."),
               test=dict(classes="class Test {\n  public static void main(String[] args) { System.out.println(args[0] + args[1]); }\n}",
                         main='Test.main(new String[]{"5", "7"});'))),
]
