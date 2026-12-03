"""Builds java-programming/code.json: the "Latihan coding" problems (LeetCode-style editor).

Every problem points at a Mock Guru slide by `ref` (the "I-8" / "III-2" / "IV-1" at the start of its title),
so the statement, options and answer come from slides.json. This file only adds what the editor needs:
  kind    run    – the slide's code as a full program you can run and change (multiple-choice questions)
          fill   – fill the ____ blank so the program compiles and prints the right thing
          output – predict the output first, then run it to check
          task   – write the program yourself; it is checked against test inputs
  code    what the editor starts with      solution  the teacher's / a correct program
  tests   task: [{in, show, check, ...}]   others: expect = the exact output (filled in here by running Java)

The 4 tasks (statement, tests, checks) are copied from the Java app's guru/review1.js (the teacher's mock).
Run:  python tools/java-programming/make_code.py      (needs javac/java on PATH)
Every solution is compiled and run; every task test must pass its own check, or the script stops.
"""
import json, os, re, subprocess, sys, tempfile

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "java-programming", "code.json")
START = "import java.util.Scanner;\n\npublic class Main {\n  public static void main(String[] args) {\n    Scanner input = new Scanner(System.in);\n\n    // your code here\n\n  }\n}\n"


def main_of(body, extra=""):
    """Wrap statements in a runnable Main class (extra = classes/methods outside main)."""
    ind = "\n".join(("    " + l) if l.strip() else "" for l in body.strip("\n").split("\n"))
    return f"public class Main {{\n  public static void main(String[] args) {{\n{ind}\n  }}\n{extra}}}\n"


P = []  # the problems, in slide order

# ---------- I. multiple choice: the slide's code as a program to run ----------
loops = ""
for name, start, op in [("A", 1, "<="), ("B", 1, "<"), ("C", 0, "<"), ("D", 0, "<=")]:
    loops += f'System.out.println("--- {name} ---");\nfor (int count = {start}; count {op} 5; count++) {{\n  System.out.println("Welcome to Scut");\n}}\n'
P.append({"ref": "I-3", "kind": "run", "code": main_of(loops)})
P.append({"ref": "I-7", "kind": "run", "code": "class A {\n  public A() {\n    System.out.println(\n      \"The default constructor of A is invoked\");\n  }\n}\n\nclass B extends A {\n  public B() {\n    System.out.println(\n      \"The default constructor of B is invoked\");\n  }\n}\n\npublic class C  {\n  public static void main(String[] args) {\n    B b = new B();\n  }\n}\n"})
P.append({"ref": "I-8", "kind": "run", "code": main_of("int h1 = 3; int h3 = 4;\nswitch (h1 + 3) {\n  case 6:  h3 = 0;\n  case 7:  h3 = 1;\n  default: h3 += 1;\n}\nSystem.out.println(\"h3 = \" + h3);")})
P.append({"ref": "I-9", "kind": "fill", "blank": "_____", "answer": "this",
          "code": "public class Hello {\n  private int id;\n\n  public void m1() {\n    _____.id = 45;\n  }\n\n  public static void main(String[] args) {\n    Hello h = new Hello();\n    h.m1();\n    System.out.println(\"id = \" + h.id);\n  }\n}\n"})
P.append({"ref": "I-10", "kind": "run", "code": main_of(
    "H1 h1 = new H1();\nH2 h2 = new H2();\nH3 h3 = new H3();\nH4 h4 = new H4();\n\n"
    "// h4 instanceof H2 does not even compile (H4 and H2 are siblings), so h4 is stored as an H1 first\nH1 x = h4;\n"
    "System.out.println(\"a) h4 instanceof H2: \" + (x instanceof H2));\nSystem.out.println(\"b) h1 instanceof H1: \" + (h1 instanceof H1));\n"
    "System.out.println(\"c) h2 instanceof H1: \" + (h2 instanceof H1));\nSystem.out.println(\"d) h3 instanceof H1: \" + (h3 instanceof H1));",
    "}\n\nclass H1 {}\nclass H2 extends H1 { }\nclass H3 extends H2 { }\nclass H4 extends H1 {\n")})
P.append({"ref": "I-11", "kind": "run", "code": "public class Scut {\n  public static void main(String[] args) {\n    new Person().printPerson();\n    new Student().printPerson();\n  }\n}\n\nclass Student extends Person {\n  @Override\n  public String getInfo() {\n    return \"Student\";\n  }\n}\n\nclass Person {\n  public String getInfo() {\n    return \"Person\";\n  }\n\n  public void printPerson() {\n    System.out.println(getInfo());\n  }\n}\n"})
P.append({"ref": "I-12", "kind": "run", "code": "interface A {\n}\n\nclass C {\n}\n\nclass B extends D implements A {\n}\n\npublic class Test {\n  public static void main(String[] args) {\n    B b = new B();\n    if (b instanceof A)\n      System.out.println(\"b is an instance of A\");\n    if (b instanceof C)\n      System.out.println(\"b is an instance of C\");\n  }\n}\n\nclass D extends C {\n}\n"})
P.append({"ref": "I-14", "kind": "run", "code": main_of("int income = 301;\nif (income > 100) {\n  System.out.println(\"Income is greater than 100\");\n}\nelse if (income > 200) {\n  System.out.println(\"Income is greater than 200\");\n}")})
P.append({"ref": "I-19", "kind": "run", "code": main_of("int x = 0;\nif (x < 5) {\n  x = x + 1;\n}\nSystem.out.println(\"x is \" + x);")})
P.append({"ref": "I-24", "kind": "run", "code": main_of("int h1, h2;\nh1 = 0;\nh2 = (h1 > 0) ? 20 : -20;\nSystem.out.println(\"h2 = \" + h2);")})
P.append({"ref": "I-28", "kind": "run", "code": main_of("int count = 0;\ndo {\n  System.out.println(\"Welcome to Java\");\n  count++;\n} while (count < 4);")})
P.append({"ref": "I-29", "kind": "run", "code": main_of(
    "int k = 2;\nnPrint(\"A message\", k);\nSystem.out.println();\nSystem.out.println(\"k = \" + k);",
    "\n  static void nPrint(String message, int n) {\n    while (n > 0) {\n      System.out.print(message);\n      n--;\n    }\n  }\n")})
P.append({"ref": "I-31", "kind": "fill", "blank": "______", "answer": "static",
          "code": "public class Main {\n  public static void main(String[] args) {\n    xMethod();\n  }\n\n  public ______ void xMethod() {\n    System.out.println(\"xMethod() was called\");\n  }\n}\n"})
P.append({"ref": "I-35", "kind": "run", "code": "public class HelloScut{\n  public static void main(String[] args) {\n    new B();\n  }\n}\n\nclass A {\n  int i = 7;\n\n  public A() {\n    System.out.println(\"i from A is \" + i);\n  }\n\n  public void setI(int i) {\n    this.i = 2 * i;\n  }\n}\n\nclass B extends A {\n  public B() {\n    setI(20);\n    // System.out.println(\"i from B is \" + i);\n  }\n\n  @Override\n  public void setI(int i) {\n    this.i = 3 * i;\n  }\n}\n"})
P.append({"ref": "I-36", "kind": "run", "code": main_of("int x = 3; int y=0;\nswitch (x + 1) {\n  case 3:  y = 1;\n  case 4:  y = 2;\n  default: y += 1;\n}\nSystem.out.println(\"y = \" + y);")})
P.append({"ref": "I-38", "kind": "run", "code": "public class Main {\n  public static void main(String[] args) {\n    new B().show();\n  }\n}\n\nclass A {\n  private int i = 1;\n  protected int j = 2;\n}\n\nclass B extends A {\n  private int k = 3;\n  protected int m = 4;\n\n  void show() {\n    // System.out.println(\"i = \" + i);   // remove the // : compile error, i has private access in A\n    System.out.println(\"j = \" + j + \", k = \" + k + \", m = \" + m);\n  }\n}\n"})
P.append({"ref": "I-40", "kind": "fill", "blank": "__________", "answer": "void",
          "code": "public class SHello{\n  public static void main(String[] args) {\n    System.out.print(\"The grade is \");\n    printGrade(76.4);\n\n    System.out.print(\"The grade is \");\n    printGrade(89.9);\n  }\n\n  public static __________ printGrade(double score) {\n    if (score >= 90.0) {\n      System.out.println('A');\n    }\n    else if (score >= 80.0) {\n      System.out.println('B');\n    }\n    else if (score >= 70.0) {\n      System.out.println('C');\n    }\n    else if (score >= 60.0) {\n      System.out.println('D');\n    }\n    else {\n      System.out.println('F');\n    }\n  }\n}\n"})


# ---------- III. predict the output: the slide's code is already a full program ----------
def slide_code(slides, ref):
    for s in slides:
        if s["title"].startswith(ref + " "):
            return s.get("code") or s["quick_check"]["solution"]  # make_mock.py moves a task's model answer here
    sys.exit("no slide " + ref)


slides = json.load(open(os.path.join(os.path.dirname(OUT), "slides.json"), encoding="utf-8"))
for n in range(1, 9):
    P.append({"ref": f"III-{n}", "kind": "output", "code": slide_code(slides, f"III-{n}")})

# ---------- IV. programming tasks (from guru/review1.js) ----------
E = lambda en, id_: {"en": en, "id": id_}
P += [
    {"ref": "IV-1", "kind": "task", "code": START, "solution": slide_code(slides, "IV-1"),
     "desc": E("<p>Write a program that reads in investment amount, annual interest rate, and number of years, and displays the future investment value using the following formula:</p><p><u>futureInvestmentValue =</u><br><u>&nbsp;&nbsp;investmentAmount * (1 + monthlyInterestRate)<sup>numberOfYears*12</sup></u></p><p>For example, if you enter amount 1000, annual interest rate 3.25%, and number of years 1, the future investment value is 1032.98.</p><p>Hint: Use the Math.pow(a, b) method to compute a raised to the power of b.</p>",
               "<p>Bikin program yang baca jumlah investasi, bunga per tahun (dalam persen), sama jumlah tahun, terus tampilin nilai investasinya nanti pakai rumus ini:</p><p><u>futureInvestmentValue =</u><br><u>&nbsp;&nbsp;investmentAmount * (1 + monthlyInterestRate)<sup>numberOfYears*12</sup></u></p><p>Contoh: kalau lu masukin 1000, bunga 3.25%, 1 tahun, hasilnya 1032.98.</p><p>Hint: pakai <code>Math.pow(a, b)</code> buat a pangkat b.</p>"),
     "samples": [["1000\n4.25\n1", "Enter investment amount: 1000\nEnter annual interest rate: 4.25\nEnter number of years: 1\nAccumulated value is 1043.34"]],
     "note": E("[NOTE] The tests read the LAST number you print (±0.01). With 3.25% Java prints 1032.99; the book's 1032.98 cuts the decimals off. Both pass.",
               "[NOTE] Tesnya ngecek angka TERAKHIR yang lu print (boleh beda ±0.01). Dengan 3.25%, Java nge-print 1032.99; 1032.98 di buku itu karena desimalnya dipotong. Dua-duanya lolos."),
     "tests": [{"in": "1000\n4.25\n1\n", "show": "1000 / 4.25 / 1", "check": "near", "val": 1043.34},
               {"in": "1000\n3.25\n1\n", "show": "1000 / 3.25 / 1", "check": "near", "val": 1032.99},
               {"in": "10000\n3.5\n5\n", "show": "10000 / 3.5 / 5", "check": "near", "val": 11909.43},
               {"in": "500\n6\n10\n", "show": "500 / 6 / 10", "check": "near", "val": 909.70},
               {"in": "2500\n0\n3\n", "show": "2500 / 0 / 3", "check": "near", "val": 2500}]},
    {"ref": "IV-2", "kind": "task", "code": START, "solution": slide_code(slides, "IV-2"),
     "desc": E("<p>The international standard letter/number mapping found on the telephone is shown below:</p><div class=\"keys\"><span><b>1</b></span><span><b>2</b> ABC</span><span><b>3</b> DEF</span><span><b>4</b> GHI</span><span><b>5</b> JKL</span><span><b>6</b> MNO</span><span><b>7</b> PQRS</span><span><b>8</b> TUV</span><span><b>9</b> WXYZ</span><span></span><span><b>0</b></span><span></span></div><p>Write a program that reads a letter and displays its corresponding digit.</p>",
               "<p>Ini mapping huruf ke angka di keypad telepon:</p><div class=\"keys\"><span><b>1</b></span><span><b>2</b> ABC</span><span><b>3</b> DEF</span><span><b>4</b> GHI</span><span><b>5</b> JKL</span><span><b>6</b> MNO</span><span><b>7</b> PQRS</span><span><b>8</b> TUV</span><span><b>9</b> WXYZ</span><span></span><span><b>0</b></span><span></span></div><p>Bikin program yang baca satu huruf, terus print angkanya.</p>"),
     "samples": [["A", "Enter a letter: A\nThe corresponding number is 2"]],
     "note": E("[NOTE] The task has no sample run. The tests check the LAST number you print, so any wording works. Lowercase letters are bonus tests.",
               "[NOTE] Soalnya gak ada contoh run. Tesnya cuma ngecek angka TERAKHIR yang lu print, jadi kalimatnya bebas. Huruf kecil itu tes bonus."),
     "tests": [{"in": "A\n", "show": "A", "check": "lastNum", "val": 2}, {"in": "D\n", "show": "D", "check": "lastNum", "val": 3},
               {"in": "O\n", "show": "O", "check": "lastNum", "val": 6}, {"in": "S\n", "show": "S", "check": "lastNum", "val": 7},
               {"in": "V\n", "show": "V", "check": "lastNum", "val": 8}, {"in": "Z\n", "show": "Z", "check": "lastNum", "val": 9},
               {"in": "s\n", "show": "s", "check": "lastNum", "val": 7, "bonus": True},
               {"in": "b\n", "show": "b", "check": "lastNum", "val": 2, "bonus": True}]},
    {"ref": "IV-3", "kind": "task", "code": START, "solution": slide_code(slides, "IV-3"),
     "desc": E("<p>Write a program that prompts the user to enter a point (x, y) and checks whether the point is within the rectangle centered at (0, 0) with width 10 and height 5. For example, (2, 2) is inside the rectangle and (6, 4) is outside the rectangle.</p><p>(Hint: A point is in the rectangle if its horizontal distance to (0, 0) is less than or equal to 10 / 2 and its vertical distance to (0, 0) is less than or equal to 5 / 2.)</p>",
               "<p>Bikin program yang minta user masukin titik (x, y), terus cek titiknya ada di dalam persegi panjang yang pusatnya di (0, 0), lebar 10, tinggi 5. Contoh: (2, 2) di dalam, (6, 4) di luar.</p><p>(Hint: titiknya di dalam kalau jarak horizontalnya ke (0, 0) &lt;= 10 / 2 DAN jarak vertikalnya &lt;= 5 / 2.)</p>"),
     "samples": [["2 2", "Enter a point with two coordinates: 2 2\nPoint (2.0, 2.0) is in the rectangle"],
                 ["6 4", "Enter a point with two coordinates: 6 4\nPoint (6.0, 4.0) is not in the rectangle"]],
     "note": E("[NOTE] The tests look at your last line: it must contain \"not\" (or \"outside\") for points outside, and must NOT for points inside.",
               "[NOTE] Tesnya liat baris terakhir lu: harus ada kata \"not\" (atau \"outside\") buat titik di luar, dan GAK BOLEH ada buat titik di dalam."),
     "tests": [{"in": "2 2\n", "show": "2 2", "check": "inOut", "inside": True}, {"in": "6 4\n", "show": "6 4", "check": "inOut", "inside": False},
               {"in": "5 2.5\n", "show": "5 2.5", "check": "inOut", "inside": True}, {"in": "-5 -2.5\n", "show": "-5 -2.5", "check": "inOut", "inside": True},
               {"in": "5.1 0\n", "show": "5.1 0", "check": "inOut", "inside": False}, {"in": "0 -3\n", "show": "0 -3", "check": "inOut", "inside": False},
               {"in": "-6 1\n", "show": "-6 1", "check": "inOut", "inside": False}]},
    {"ref": "IV-4", "kind": "task", "code": START, "solution": slide_code(slides, "IV-4"),
     "desc": E("<p>Write a program that reads integers, finds the largest of them, and counts its occurrences. Assume that the input ends with number 0. Suppose that you entered 3 5 2 5 5 5 0; the program finds that the largest is 5 and the occurrence count for 5 is 4.</p><p>(Hint: Maintain two variables, max and count. max stores the current max number, and count stores its occurrences. Initially, assign the first number to max and 1 to count. Compare each subsequent number with max. If the number is greater than max, assign it to max and reset count to 1. If the number is equal to max, increment count by 1.)</p>",
               "<p>Bikin program yang baca angka-angka integer, cari yang paling gede, terus hitung muncul berapa kali. Input-nya selesai pas ketemu angka 0. Misal lu masukin 3 5 2 5 5 5 0: yang paling gede 5, dan 5 muncul 4 kali.</p><p>(Hint: pegang dua variabel, max sama count. Awalnya max = angka pertama, count = 1. Tiap angka berikutnya bandingin sama max: lebih gede → jadi max baru, count balik ke 1; sama → count++.)</p>"),
     "samples": [["3 5 2 5 5 5 0", "Enter numbers: 3 5 2 5 5 5 0\nThe largest number is 5\nThe occurrence count of the largest number is 4"],
                 ["3 6 5 4 2 4 5 4 5 5 0", "Enter numbers: 3 6 5 4 2 4 5 4 5 5 0\nThe largest number is 6\nThe occurrence count of the largest number is 1"]],
     "note": E("[NOTE] The tests check the last two numbers you print: first the largest, then the count.",
               "[NOTE] Tesnya ngecek dua angka terakhir yang lu print: pertama yang paling gede, terus count-nya."),
     "tests": [{"in": "3 5 2 5 5 5 0\n", "show": "3 5 2 5 5 5 0", "check": "lastTwo", "val": [5, 4]},
               {"in": "3 6 5 4 2 4 5 4 5 5 0\n", "show": "3 6 5 4 2 4 5 4 5 5 0", "check": "lastTwo", "val": [6, 1]},
               {"in": "9 9 9 9 0\n", "show": "9 9 9 9 0", "check": "lastTwo", "val": [9, 4]},
               {"in": "7 0\n", "show": "7 0", "check": "lastTwo", "val": [7, 1]},
               {"in": "5 5 7 0\n", "show": "5 5 7 0", "check": "lastTwo", "val": [7, 1]},
               {"in": "-1 -5 -1 -3 0\n", "show": "-1 -5 -1 -3 0", "check": "lastTwo", "val": [-1, 2]}]},
]


# ---------- checks: the same rules index.html uses ----------
def nums(s):
    return [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", s)]


def last_lines(s):
    return "\n".join(s.strip().split("\n")[-2:])


def check(out, t):
    c = t["check"]
    if c == "near":
        v = nums(last_lines(out)); return bool(v) and abs(v[-1] - t["val"]) <= 0.0101
    if c == "lastNum":
        v = nums(last_lines(out)); return bool(v) and v[-1] == t["val"]
    if c == "lastTwo":
        v = nums(last_lines(out))[-2:]; return v == [float(x) for x in t["val"]]
    if c == "inOut":
        l = (out.strip().split("\n") or [""])[-1]
        no = re.search(r"\bnot\b|outside", l, re.I); yes = re.search(r"\bin\b|inside|within", l, re.I)
        return bool(yes and not no) if t["inside"] else bool(no)
    sys.exit("unknown check " + c)


def main_class(src):
    m = re.search(r"public\s+(?:final\s+)?class\s+(\w+)", src)
    if m: return m.group(1)
    i = src.find("static void main")
    return re.findall(r"class\s+(\w+)", src[:i])[-1]


def run_java(src, stdin=""):
    with tempfile.TemporaryDirectory() as d:
        cls = main_class(src)
        open(os.path.join(d, cls + ".java"), "w", encoding="utf-8").write(src)
        c = subprocess.run(["javac", "-encoding", "UTF-8", "-nowarn", cls + ".java"], cwd=d, capture_output=True, text=True)
        if c.returncode: sys.exit(f"compile error:\n{src}\n{c.stderr}")
        r = subprocess.run(["java", "-cp", d, cls], input=stdin, capture_output=True, text=True, encoding="utf-8", timeout=20)
        if r.returncode: sys.exit(f"runtime error:\n{src}\n{r.stderr}")
        return r.stdout.replace("\r\n", "\n")


refs = {s["title"].split(" ")[0] for s in slides}
for p in P:
    assert p["ref"] in refs, p["ref"]
    if p["kind"] == "task":
        for t in p["tests"]:
            out = run_java(p["solution"], t["in"])
            if not check(out, t): sys.exit(f"{p['ref']} solution fails test {t['show']}:\n{out}")
        for inp, shown in p["samples"]:  # the samples shown in the statement must be what the solution prints
            out = run_java(p["solution"], inp + "\n")
            for line in re.sub(r"Enter[^:]*: ", "", out).strip().split("\n"):  # prompts aside, every line appears
                assert line in shown, (p["ref"], out, shown)
    elif p["kind"] == "fill":
        assert p["blank"] in p["code"]
        p["solution"] = p["code"].replace(p["blank"], p["answer"], 1)
        p["expect"] = run_java(p["solution"])
    else:
        p["expect"] = run_java(p["code"])
    print("ok", p["ref"], p["kind"])

json.dump(P, open(OUT, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
print(len(P), "problems ->", os.path.normpath(OUT))
