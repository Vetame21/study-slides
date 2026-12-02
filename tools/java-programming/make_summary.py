"""Puts the "⚡ Quick summary" chapter at the front of java-programming/slides.json.

For the lazy route: one slide per topic the teacher's mock tests, with a tiny example and the trap,
and `practice` naming the mock questions it covers. Written for the site, so every body starts with [ADDED].
Every code example is compiled and run with the local JDK, and must print exactly `out`.
Run again after editing: the old summary chapter is replaced, the Mock Guru slides are untouched.
Run:  python tools/java-programming/make_summary.py
"""
import json, os, re, subprocess, sys, tempfile

PATH = os.path.join(os.path.dirname(__file__), "..", "..", "java-programming", "slides.json")
CH_EN, CH_ID = "⚡ Quick summary (Mock Guru)", "⚡ Rangkuman kilat (Mock Guru)"


def S(title, title_id, body, body_id, practice, qc, qc_id, code=None, out=None, extra=""):
    return dict(title=title, title_id=title_id, body=body, body_id=body_id, practice=practice,
                qc=qc, qc_id=qc_id, code=code, out=out, extra=extra)


SLIDES = [
    S("Compile, run, file name", "Compile, run, nama file",
      "javac compiles and needs .java: javac Test.java → Test.class. java runs the class, no extension: java Test. "
      "A public class lives in a file with the SAME name. Entry point: public static void main(String[] args).",
      "javac buat compile, wajib pakai .java: javac Test.java → jadi Test.class. java buat run, tanpa ekstensi: java Test. "
      "public class harus disimpan di file yang namanya SAMA. Pintu masuknya: public static void main(String[] args).",
      "I-2, I-15, I-22, I-23, II-1, II-5",
      ("public class HelloScut must be saved as…?", "HelloScut.java (exact name + .java). Compile: javac HelloScut.java, run: java HelloScut."),
      ("public class HelloScut harus disimpan sebagai…?", "HelloScut.java (nama persis + .java). Compile: javac HelloScut.java, run: java HelloScut.")),
    S("Operators: %, comparisons, ^, +=", "Operator: %, perbandingan, ^, +=",
      "% is the remainder: 37 % 6 = 1, anything % 1 = 0. == compares, = assigns. ^ (XOR) is true only when the two sides DIFFER. n += 1 means n = n + 1.",
      "% itu sisa bagi: 37 % 6 = 1, apa pun % 1 = 0. == buat bandingin, = buat ngisi. ^ (XOR) true cuma kalau dua sisinya BEDA. n += 1 sama aja n = n + 1.",
      "I-1, I-16, I-17, I-18, I-20, I-21, II-10",
      ("What is 15 % 4?", "3 (15 = 4 × 3 + 3)."), ("15 % 4 berapa?", "3 (15 = 4 × 3 + 3)."),
      "int x = 4, y = 5;\nSystem.out.println(37 % 6);           // 1\nSystem.out.println(25 % 1);           // 0\n"
      "System.out.println(x != 4 ^ y == 5);  // false ^ true -> true\nSystem.out.println(true ^ true);      // same sides -> false\n"
      "int n = 3;\nn += 1;\nSystem.out.println(n);                // 4",
      "1\n0\ntrue\nfalse\n4\n"),
    S("char is a number", "char itu angka",
      "Every char has a Unicode number, and letters are consecutive: 'a' = 97, 'b' = 98 … 'd' = 100. char − char gives an int.",
      "Tiap char punya nomor Unicode, dan hurufnya urut: 'a' = 97, 'b' = 98 … 'd' = 100. char − char hasilnya int.",
      "I-4, I-25",
      ("What is 'c' - 'a'?", "2 (99 − 97)."), ("'c' - 'a' berapa?", "2 (99 − 97)."),
      "System.out.println('z' - 'a');  // 25\nSystem.out.println((int) 'd');  // 100\nchar c = 'a';\nc++;\nSystem.out.println(c);          // b",
      "25\n100\nb\n"),
    S("Strings: + from the left, substring, == vs equals", "String: + dari kiri, substring, == vs equals",
      "+ works left to right: once a String is on the left, numbers are glued as text. substring(b, e) takes b up to e − 1. "
      "Same literals share one object (==), new String(...) is always a new object: compare text with equals.",
      "+ jalan dari kiri ke kanan: begitu kiri udah String, angka cuma ditempel jadi teks. substring(b, e) ambil b sampai e − 1. "
      "Literal yang sama nunjuk ke satu objek (==), new String(...) selalu objek baru: bandingin teks pakai equals.",
      "I-5, I-26, I-27, I-33, II-3, II-4",
      ("What is 1 + 2 + \"Java\"?", "\"3Java\" – left to right, 1 + 2 = 3 is done while both are still numbers."),
      ("1 + 2 + \"Java\" hasilnya?", "\"3Java\" – dari kiri, 1 + 2 = 3 dihitung duluan pas dua-duanya masih angka."),
      "System.out.println(\"Java\" + 1 + 2 + 3);              // Java123\nSystem.out.println(\"Come\" + 7 + (5 + 6));            // Come711\n"
      "System.out.println(\"Study in SCUT\".substring(1, 3));  // tu\nString a = \"Hi\", b = \"Hi\";\nString c = new String(\"Hi\");\n"
      "System.out.println(a == b);       // true: the same literal object\nSystem.out.println(a == c);       // false: new makes another object\n"
      "System.out.println(a.equals(c));  // true: same text",
      "Java123\nCome711\ntu\ntrue\nfalse\ntrue\n"),
    S("x++ and ++x", "x++ dan ++x",
      "++x adds 1 first, then gives the NEW value. x++ gives the OLD value, then adds 1 right away, so an x later in the same line is already bigger.",
      "++x nambah 1 dulu, baru ngasih nilai BARU. x++ ngasih nilai LAMA, terus langsung nambah 1, jadi x berikutnya di baris yang sama udah lebih gede.",
      "III-2, III-5",
      ("int a = 5; int b = a++ * 2; what are a and b?", "b = 10 (old value 5 × 2), a = 6."),
      ("int a = 5; int b = a++ * 2; a sama b berapa?", "b = 10 (nilai lama 5 × 2), a = 6."),
      "int x = 1;\nint y = x++ + x;   // 1 + 2\nSystem.out.println(\"y = \" + y + \", x = \" + x);\n"
      "int j = 0;\nint i = ++j + j * 5;   // 1 + 1 * 5\nSystem.out.println(\"i = \" + i + \", j = \" + j);",
      "y = 3, x = 2\ni = 6, j = 1\n"),
    S("if, else if, ? :", "if, else if, ? :",
      "In an if – else if chain only the FIRST true branch runs; the rest is skipped. An if runs at most once (it is not a loop). cond ? a : b gives a when cond is true, else b.",
      "Di rantai if – else if, cuma cabang PERTAMA yang true yang jalan; sisanya di-skip. if jalan maksimal sekali (bukan loop). cond ? a : b ngasih a kalau cond true, kalau gak b.",
      "I-14, I-19, I-24, II-2",
      ("With income = 150, what does the code print?", ">100"), ("Kalau income = 150, yang ke-print apa?", ">100"),
      "int income = 301;\nif (income > 100) {\n  System.out.println(\">100\");\n} else if (income > 200) {   // never reached\n  System.out.println(\">200\");\n}\n"
      "int h = (0 > 0) ? 20 : -20;\nSystem.out.println(h);   // -20",
      ">100\n-20\n"),
    S("switch without break falls through", "switch tanpa break jatuh terus",
      "switch jumps to the matching case and then runs EVERY case below it until a break (or the end). Forget the break and the later cases run too.",
      "switch lompat ke case yang cocok, terus jalanin SEMUA case di bawahnya sampai ketemu break (atau habis). Lupa break, case di bawahnya ikut jalan.",
      "I-8, I-36",
      ("Same first switch, but switch (3): what is y?", "3 – y = 1, falls to y = 2, falls to y += 1."),
      ("switch pertama yang sama, tapi switch (3): y berapa?", "3 – y = 1, jatuh ke y = 2, jatuh ke y += 1."),
      "int y = 0;\nswitch (4) {\n  case 3:  y = 1;\n  case 4:  y = 2;    // starts here...\n  default: y += 1;   // ...and falls into default\n}\nSystem.out.println(y);   // 3\n"
      "int z = 0;\nswitch (4) {\n  case 3:  z = 1; break;\n  case 4:  z = 2; break;   // stops here\n  default: z += 1;\n}\nSystem.out.println(z);   // 2",
      "3\n2\n"),
    S("Loops: how many times?", "Loop: jalan berapa kali?",
      "for (c = start; c < end; c++) runs end − start times; <= runs one more. do-while runs the body FIRST, so at least once.",
      "for (c = start; c < end; c++) jalan end − start kali; pakai <= jadi lebih satu. do-while jalanin badannya DULU, jadi minimal sekali.",
      "I-3, I-28, III-7",
      ("for (int c = 0; c <= 5; c++) runs how many times?", "6 (c = 0 … 5)."), ("for (int c = 0; c <= 5; c++) jalan berapa kali?", "6 (c = 0 … 5)."),
      "int n = 0;\nfor (int c = 0; c < 5; c++) n++;\nSystem.out.println(n);   // 5\nn = 0;\nfor (int c = 1; c <= 5; c++) n++;\nSystem.out.println(n);   // 5\n"
      "int k = 10;\ndo {\n  k++;                   // runs once even though 10 < 5 is false\n} while (k < 5);\nSystem.out.println(k);   // 11",
      "5\n5\n11\n"),
    S("Arrays: length, last index, 2D", "Array: length, index terakhir, 2D",
      "length counts the elements; indexes go 0 … length − 1. In a 2D array m[row][col]: m.length is the number of rows, m[0].length the columns.",
      "length ngitung jumlah elemen; index-nya 0 … length − 1. Di array 2D m[baris][kolom]: m.length itu jumlah baris, m[0].length jumlah kolom.",
      "I-6, I-30, III-1, III-4",
      ("In matrix[i][1], which column is that?", "The SECOND column (index 1)."), ("matrix[i][1] itu kolom yang mana?", "Kolom KEDUA (index 1)."),
      "double[] list = {2, 3, 4, 5, 6};\nSystem.out.println(list.length);       // 5\nSystem.out.println(list.length - 1);   // 4 = last index\n"
      "int[][] m = {{1, 2, 3}, {4, 5, 6}};\nSystem.out.println(m[1][0]);           // 4\nSystem.out.println(m.length + \" rows, \" + m[0].length + \" cols\");",
      "5\n4\n4\n2 rows, 3 cols\n"),
    S("Pass by value", "Pass by value",
      "Java always passes a COPY. For a primitive (int) the method changes only its copy. For an object or array the copy is a reference to the SAME object, so changes inside it stay.",
      "Java selalu ngirim SALINAN. Buat primitive (int), method cuma ngubah salinannya. Buat objek atau array, salinannya nunjuk ke objek yang SAMA, jadi perubahan isinya kebawa.",
      "I-29, III-6",
      ("After nPrint(\"A\", k) with k = 2, what is k?", "Still 2 – the method only counted down its own copy."),
      ("Abis nPrint(\"A\", k) dengan k = 2, k jadi berapa?", "Tetap 2 – method-nya cuma ngurangin salinannya sendiri."),
      "int k = 2;\nint[] arr = {2};\nchange(k, arr);\nSystem.out.println(k + \" \" + arr[0]);   // 2 99",
      "2 99\n",
      "\n  static void change(int n, int[] a) {\n    n = 99;      // only the copy changes\n    a[0] = 99;   // the shared array changes\n  }\n"),
    S("static vs instance", "static vs instance",
      "An instance field belongs to each object (every new one starts fresh). A static field is ONE variable shared by all objects. main is static, so it can call other methods directly only if they are static too.",
      "Field instance punya masing-masing objek (tiap new mulai dari awal). Field static itu SATU variabel yang dipakai bareng semua objek. main itu static, jadi cuma bisa langsung manggil method yang static juga.",
      "I-31, I-32, III-8",
      ("After a 4th new Foo(), what are its i and s?", "i = 1, s = 4."), ("Abis new Foo() yang ke-4, i sama s-nya berapa?", "i = 1, s = 4."),
      "Foo f1 = new Foo(), f2 = new Foo(), f3 = new Foo();\nSystem.out.println(\"f3.i = \" + f3.i + \", s = \" + Foo.s);",
      "f3.i = 1, s = 3\n",
      "}\n\nclass Foo {\n  int i;          // one per object\n  static int s;   // one for the whole class\n\n  Foo() {\n    i++;\n    s++;\n  }\n"),
    S("Constructors: super() runs first", "Constructor: super() jalan duluan",
      "Every constructor first calls super() (Java adds it if you don't), so the parent's constructor runs BEFORE the child's body. this(...) calls another constructor of the same class.",
      "Tiap constructor manggil super() dulu (Java nambahin sendiri kalau lu gak nulis), jadi constructor parent jalan SEBELUM badan constructor anaknya. this(...) manggil constructor lain di class yang sama.",
      "I-7, I-9, I-13, I-34, I-35",
      ("What does Java put as the first line of a constructor that calls neither this(...) nor super(...)?", "super(); – that is why A's constructor runs first."),
      ("Java nambahin apa di baris pertama constructor yang gak manggil this(...) atau super(...)?", "super(); – makanya constructor A jalan duluan."),
      "new B();",
      "A()\nB(int)\nB()\n",
      "}\n\nclass A {\n  A() { System.out.println(\"A()\"); }\n}\n\nclass B extends A {\n  B() {\n    this(5);   // another constructor of B\n    System.out.println(\"B()\");\n  }\n  B(int x) {   // super() is added here: A() runs first\n    System.out.println(\"B(int)\");\n  }\n"),
    S("Overriding and instanceof", "Overriding dan instanceof",
      "A call runs the version of the ACTUAL object (dynamic binding), even from a method written in the parent. x instanceof T is true if the object is a T or a subclass (or implements T).",
      "Pemanggilan method jalanin versi dari objek ASLINYA (dynamic binding), walaupun dipanggil dari method punya parent. x instanceof T true kalau objeknya T atau turunannya (atau implement T).",
      "I-10, I-11, I-12, I-35",
      ("Person p = new Student(); p.show() prints?", "Student – the object is a Student."), ("Person p = new Student(); p.show() nge-print apa?", "Student – objeknya Student."),
      "Person p = new Student();\np.show();                                         // Student\nSystem.out.println(p instanceof Person);          // true\n"
      "System.out.println(new Person() instanceof Student);   // false",
      "Student\ntrue\nfalse\n",
      "}\n\nclass Person {\n  String info() { return \"Person\"; }\n  void show() { System.out.println(info()); }\n}\n\nclass Student extends Person {\n  @Override\n  String info() { return \"Student\"; }\n"),
    S("Modifiers, abstract, interface", "Modifier, abstract, interface",
      "private: only the class itself. No modifier (default): same package. protected: same package + subclasses anywhere. public: everyone. "
      "An abstract class can't be created with new, but can be extended. An interface method has no body: void print();",
      "private: cuma class itu sendiri. Tanpa modifier (default): satu package. protected: satu package + subclass di mana aja. public: semua. "
      "Class abstract gak bisa di-new, tapi bisa di-extend. Method di interface gak punya badan: void print();",
      "I-37, I-38, I-39, II-6, II-7, II-8, II-9",
      ("class B extends A: can B use A's private field i?", "No – private is only for A itself (\"i has private access in A\")."),
      ("class B extends A: B bisa pakai field private i punya A?", "Gak bisa – private cuma buat A sendiri (\"i has private access in A\").")),
]


def program(code, extra):
    ind = "\n".join(("    " + l) if l.strip() else "" for l in code.split("\n"))
    return "public class Main {\n  public static void main(String[] args) {\n" + ind + "\n  }\n" + extra + "}\n"


def run(src):
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, "Main.java"), "w", encoding="utf-8").write(src)
        c = subprocess.run(["javac", "-encoding", "UTF-8", "Main.java"], cwd=d, capture_output=True, text=True)
        if c.returncode: sys.exit("compile error:\n" + src + c.stderr)
        return subprocess.run(["java", "-cp", d, "Main"], capture_output=True, text=True, encoding="utf-8").stdout.replace("\r\n", "\n")


out = []
for s in SLIDES:
    for b in (s["body"], s["body_id"]):
        if len(b.split()) > 50: sys.exit("body too long: " + b)
    slide = {"chapter": CH_EN, "title": s["title"], "tag": "REMEMBER", "practice": s["practice"], "body": "[ADDED] " + s["body"]}
    if s["code"]:
        got = run(program(s["code"], s["extra"]))
        if got != s["out"]: sys.exit(f"{s['title']}: expected {s['out']!r}, Java printed {got!r}")
        slide["code"] = s["code"]
    slide["quick_check"] = {"q": s["qc"][0], "a": s["qc"][1]}
    slide["id"] = {"chapter": CH_ID, "title": s["title_id"], "body": "[ADDED] " + s["body_id"],
                   "quick_check": {"q": s["qc_id"][0], "a": s["qc_id"][1]}}
    out.append(slide)
    print("ok", s["title"])

slides = [x for x in json.load(open(PATH, encoding="utf-8")) if x["chapter"] != CH_EN]
json.dump(out + slides, open(PATH, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print(len(out), "summary slides +", len(slides), "Mock Guru slides")
