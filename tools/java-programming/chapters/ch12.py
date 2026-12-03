"""Chapter 12 – Exception Handling and Text I/O. Source: the Java app's sections 12.2–12.13 (Liang), in the chat's teaching style.
Same format as ch09.py: tests are run in the JDK, quick checks are fill-ins (question, hint that asks back, answer).
No test writes a file: file reading is tested with a Scanner on a String or on stdin."""

CHAPTER = ("Chapter 12 · Exception Handling and Text I/O", "Bab 12 · Exception dan Text I/O")

NO = (["no"], ["nggak", "gak", "ga", "enggak", "tidak", "no"])

QUOTIENT = 'static int quotient(int a, int b) {\n  if (b == 0) throw new ArithmeticException("Divisor cannot be zero");\n  return a / b;\n}'
CALLS = ('static void b() {\n  System.out.println("b start");\n  int x = 1 / 0;\n  System.out.println("b end");\n}\n'
         'static void a() {\n  b();\n  System.out.println("a end");\n}')


def QC(q, accept, hint, a, code=None, test=None):
    d = dict(q=q, accept=accept, hint=hint, a=a)
    if code: d["code"] = code
    if test: d["test"] = test
    return d


SLIDES = [
    # 12.2
    dict(tag="WHAT", title=("12.2 Why exceptions?", "12.2 Kenapa ada exception?"),
         body=("A runtime error (dividing an int by 0, a missing file, bad input) normally kills the program on the spot.\n"
               "With exceptions, the method that finds the problem THROWS it, and the caller, who knows what to do, CATCHES it. "
               "The program can then recover and keep going.\n"
               "Bonus: the error handling sits apart from the normal code. Cost: a bit more time and memory.",
               "Error pas jalan (int dibagi 0, file gak ada, input ngaco) biasanya langsung matiin program.\n"
               "Pake exception, method yang nemu masalahnya NGELEMPAR dia, terus si pemanggil, yang tau harus ngapain, NANGKEP. "
               "Programnya bisa pulih terus lanjut.\n"
               "Bonusnya: kode buat ngurus error kepisah dari kode normal. Ongkosnya: sedikit lebih makan waktu sama memori."),
         trace=dict(
             code=QUOTIENT + '\n\ntry {\n  System.out.println(quotient(10, 0));\n  System.out.println("never printed");\n'
                  '} catch (ArithmeticException ex) {\n  System.out.println("Exception: " + ex.getMessage());\n}\n'
                  'System.out.println("Execution continues ...");',
             steps=[(7, [], "", "main calls quotient(10, 0) inside a try.", "main manggil quotient(10, 0) di dalem try."),
                    (2, [["a", "10"], ["b", "0"]], "", "b == 0, so quotient throws an ArithmeticException with a message. It stops right here.",
                     "b == 0, jadi quotient ngelempar ArithmeticException plus pesannya. Dia berhenti di sini."),
                    (10, [["ex", "ArithmeticException"]], "Exception: Divisor cannot be zero\n",
                     "The rest of the try (line 8) is skipped. The matching catch runs, and getMessage() gives the text.",
                     "Sisa try (baris 8) dilewatin. catch yang cocok jalan, dan getMessage() ngasih teksnya."),
                    (12, [], "Exception: Divisor cannot be zero\nExecution continues ...\n", "The program didn't die: it goes on after the try-catch.",
                     "Programnya gak mati: lanjut abis try-catch.")],
             test=dict(extra=QUOTIENT, main='try {\n  System.out.println(quotient(10, 0));\n  System.out.println("never printed");\n'
                       '} catch (ArithmeticException ex) {\n  System.out.println("Exception: " + ex.getMessage());\n}\n'
                       'System.out.println("Execution continues ...");')),
         tests=[dict(main="int a = 5, b = 0;\nSystem.out.println(a / b);", expect="EXC:ArithmeticException")],
         qc=QC(("int a = 5, b = 0;  System.out.println(a / b);   With no try-catch, which exception stops the program?",
                "int a = 5, b = 0;  System.out.println(a / b);   Tanpa try-catch, exception apa yang matiin programnya?"),
               ["ArithmeticException", "java.lang.ArithmeticException"],
               ("Dividing an int by zero is a math error. The exception is named after math…",
                "Int dibagi nol itu error hitungan. Nama exception-nya dari kata \"hitungan\" (arithmetic)…"),
               ("ArithmeticException: / by zero. Only for int (and long): 5.0 / 0 gives Infinity, no exception.",
                "ArithmeticException: / by zero. Cuma buat int (sama long): 5.0 / 0 hasilnya Infinity, gak ada exception."))),

    # 12.3
    dict(tag="WHAT", title=("12.3 The exception family", "12.3 Silsilah exception"),
         body=("Every exception is an object, and every class extends Throwable:\n"
               "• Error: serious JVM trouble (OutOfMemoryError, StackOverflowError). You rarely catch these.\n"
               "• Exception: problems your program can handle.\n"
               "• RuntimeException: programming mistakes (bad index, null, bad cast, / by zero).",
               "Semua exception itu object, dan semua class-nya nge-extend Throwable:\n"
               "• Error: masalah serius di JVM (OutOfMemoryError, StackOverflowError). Jarang ditangkep.\n"
               "• Exception: masalah yang bisa diurus program lu.\n"
               "• RuntimeException: salah ngoding (index ngaco, null, cast salah, / by zero)."),
         code="""Throwable
 ├── Error                         (JVM trouble)
 │    ├── OutOfMemoryError
 │    └── StackOverflowError
 └── Exception
      ├── IOException              (FileNotFoundException, …)
      ├── ClassNotFoundException
      └── RuntimeException
           ├── ArithmeticException
           ├── NullPointerException
           ├── ClassCastException
           ├── IndexOutOfBoundsException (ArrayIndexOutOfBounds…)
           └── IllegalArgumentException  (NumberFormatException)""",
         tests=[dict(extra="static void f() { f(); }", main='try { f(); } catch (Exception e) { System.out.println("caught"); }',
                     expect="EXC:StackOverflowError"),
                dict(extra="static void f() { f(); }", main='try { f(); } catch (StackOverflowError e) { System.out.println("caught"); }',
                     expect="caught\n")],
         qc=QC(("A method calls itself forever → StackOverflowError. Does  catch (Exception e)  catch it? (yes / no)",
                "Method manggil dirinya sendiri terus → StackOverflowError. catch (Exception e)  nangkep dia gak? (ya / nggak)"),
               NO,
               ("Find StackOverflowError in the tree. Is it under Exception, or on the other branch?",
                "Cari StackOverflowError di pohonnya. Dia di bawah Exception, atau di cabang yang satunya?"),
               ("No. It's an Error, and Error is not a subclass of Exception. Only catch (Error e) or catch (Throwable t) would get it.",
                "Nggak. Dia itu Error, dan Error bukan subclass Exception. Cuma catch (Error e) atau catch (Throwable t) yang bisa nangkep."),
               code='static void f() { f(); }\n\ntry {\n  f();\n} catch (Exception e) {\n  System.out.println("caught");\n}')),

    dict(tag="REMEMBER", title=("12.3 Checked vs unchecked", "12.3 Checked vs unchecked"),
         body=("• unchecked: RuntimeException, Error and their subclasses. The compiler doesn't force you to handle them.\n"
               "• checked: every other exception (IOException, FileNotFoundException, Exception itself…). "
               "The compiler FORCES you to catch them or declare them with throws.",
               "• unchecked: RuntimeException, Error, sama subclass-nya. Compiler gak maksa lu buat ngurus.\n"
               "• checked: semua exception lainnya (IOException, FileNotFoundException, Exception itu sendiri…). "
               "Compiler MAKSA lu nangkep atau ngedeklarasiin pake throws."),
         code="""exception                        type        typical cause
ArithmeticException              unchecked   int / 0
NullPointerException             unchecked   a method on null
ArrayIndexOutOfBoundsException   unchecked   a[a.length]
ClassCastException               unchecked   a wrong downcast
NumberFormatException            unchecked   Integer.parseInt("12a")
InputMismatchException           unchecked   nextInt() reads text
FileNotFoundException            checked     the file isn't there""",
         tests=[dict(main="System.out.println(10.0 / 0);", expect="Infinity\n"),
                dict(main="int[] a = new int[3];\na[3] = 1;", expect="EXC:ArrayIndexOutOfBoundsException"),
                dict(imports="import java.util.*;", main='new Scanner("abc").nextInt();', expect="EXC:InputMismatchException")],
         explain=("⚠️ 10 / 0 throws, but 10.0 / 0 just gives Infinity: floating-point division never throws.",
                  "⚠️ 10 / 0 ngelempar exception, tapi 10.0 / 0 cuma ngasih Infinity: pembagian desimal gak pernah ngelempar."),
         qc=QC(("Is FileNotFoundException checked or unchecked?", "FileNotFoundException itu checked atau unchecked?"),
               (["checked"], ["checked", "cek", "dicek"]),
               ("Is it under RuntimeException in the tree? Its parent is IOException.",
                "Dia di bawah RuntimeException gak di pohonnya? Induknya IOException."),
               ("Checked. It extends IOException, not RuntimeException, so you must catch it or write throws.",
                "Checked. Dia nge-extend IOException, bukan RuntimeException, jadi harus ditangkep atau ditulis throws."))),

    # 12.4
    dict(tag="HOW", title=("12.4 throw and throws", "12.4 throw sama throws"),
         body=("Two words, two jobs:\n"
               "• throw: the STATEMENT that actually throws. throw new IllegalArgumentException(\"…\");\n"
               "• throws: in the method HEADER, a warning label: \"I might throw this\". Needed for checked exceptions.",
               "Dua kata, dua tugas:\n"
               "• throw: STATEMENT yang beneran ngelempar. throw new IllegalArgumentException(\"…\");\n"
               "• throws: di HEADER method, semacam label peringatan: \"gw mungkin ngelempar ini\". Wajib buat checked exception."),
         code="""public void setRadius(double r) throws IllegalArgumentException {   // throws: a label
  if (r >= 0)
    radius = r;
  else
    throw new IllegalArgumentException("Radius cannot be negative");   // throw: do it
}

public void myMethod() throws IOException, OtherException   // several are fine""",
         tests=[dict(classes='class Circle {\n  double radius = 1;\n  public void setRadius(double r) throws IllegalArgumentException {\n'
                             '    if (r >= 0)\n      radius = r;\n    else\n      throw new IllegalArgumentException("Radius cannot be negative");\n  }\n}',
                     main='Circle c = new Circle();\ntry {\n  c.setRadius(-5);\n} catch (IllegalArgumentException e) {\n'
                          '  System.out.println(e.getMessage() + ", radius stays " + c.radius);\n}',
                     expect="Radius cannot be negative, radius stays 1.0\n")],
         qc=QC(("Fill the blank:   if (age < 0) ____ new IllegalArgumentException(\"age\");",
                "Isi titik-titiknya:   if (age < 0) ____ new IllegalArgumentException(\"age\");"),
               ["throw"],
               ("This line actually throws right now. Is that throw or throws?", "Baris ini beneran ngelempar sekarang. Itu throw atau throws?"),
               ("throw. throws (with an s) only goes in a method header.", "throw. throws (pake s) cuma ditaruh di header method."))),

    dict(tag="HOW", title=("12.4 How try-catch runs", "12.4 Cara try-catch jalan"),
         body=("When something in the try throws:\n"
               "1. the rest of the try is SKIPPED\n"
               "2. Java checks the catch blocks from the top, and runs the FIRST one whose type matches (that type or a parent of it)\n"
               "3. the program goes on AFTER the whole try-catch\n"
               "If nothing throws, all catch blocks are skipped.",
               "Kalau ada yang ngelempar di dalem try:\n"
               "1. sisa try-nya DILEWATIN\n"
               "2. Java ngecek catch dari atas, terus jalanin yang PERTAMA tipenya cocok (tipe itu atau induknya)\n"
               "3. program lanjut SETELAH seluruh try-catch\n"
               "Kalau gak ada yang ngelempar, semua catch dilewatin."),
         code="""try {
  statements;               // may throw
} catch (Exception1 ex1) {
  handler for Exception1;
} catch (Exception2 ex2) {
  handler for Exception2;
}
next statement;             // runs after a caught exception too""",
         qc=QC(("What does this print? (3 lines)", "Ini nge-print apa? (3 baris)"),
               ["A\nC\nD"],
               ("x has index 0 and 1 only. What happens to the line after x[2] = 1? Then where does Java jump?",
                "x cuma punya index 0 sama 1. Baris abis x[2] = 1 nasibnya gimana? Terus Java loncat ke mana?"),
               ("A, C, D. x[2] throws, so B is skipped. The catch matches and prints C, then the program goes on to D.",
                "A, C, D. x[2] ngelempar, jadi B dilewatin. catch-nya cocok terus nge-print C, abis itu program lanjut ke D."),
               code='try {\n  System.out.println("A");\n  int[] x = new int[2];\n  x[2] = 1;\n  System.out.println("B");\n'
                    '} catch (ArrayIndexOutOfBoundsException e) {\n  System.out.println("C");\n}\nSystem.out.println("D");',
               test=dict(main='try {\n  System.out.println("A");\n  int[] x = new int[2];\n  x[2] = 1;\n  System.out.println("B");\n'
                         '} catch (ArrayIndexOutOfBoundsException e) {\n  System.out.println("C");\n}\nSystem.out.println("D");'))),

    dict(tag="REMEMBER", title=("12.4 Catch order and multi-catch", "12.4 Urutan catch sama multi-catch"),
         body=("Put the SPECIFIC exception first, the general one last. "
               "A parent catch before its child is a compile error: the child's catch could never be reached.\n"
               "One block for several types: catch (ArithmeticException | NullPointerException e). "
               "Those types must not be parent and child.",
               "Taruh exception yang SPESIFIK duluan, yang umum belakangan. "
               "catch induk sebelum anaknya itu compile error: catch si anak gak bakal pernah kesentuh.\n"
               "Satu blok buat beberapa tipe: catch (ArithmeticException | NullPointerException e). "
               "Tipe-tipenya gak boleh induk sama anak."),
         wr=dict(wrong="try { … }\ncatch (Exception e) { … }\ncatch (ArithmeticException e) { … }   // ❌ unreachable",
                 right="try { … }\ncatch (ArithmeticException e) { … }   // ✅ specific first\ncatch (Exception e) { … }",
                 reason=("Exception already catches every ArithmeticException, so the second catch could never run. The compiler refuses.",
                         "Exception udah nangkep semua ArithmeticException, jadi catch kedua gak bakal pernah jalan. Compiler-nya nolak.")),
         tests=[dict(main="try { int x = 1 / 0; }\ncatch (Exception e) { }\ncatch (ArithmeticException e) { }", expect="COMPILE_ERROR"),
                dict(main='try { int x = 1 / 0; }\ncatch (ArithmeticException e) { System.out.println("arith"); }\n'
                          'catch (Exception e) { System.out.println("other"); }', expect="arith\n"),
                dict(main='try { String s = null; s.length(); }\ncatch (ArithmeticException | NullPointerException e) { System.out.println("one of them"); }',
                     expect="one of them\n")],
         qc=QC(("catch (RuntimeException e) comes first, then catch (NullPointerException e). Does it compile? (yes / no)",
                "catch (RuntimeException e) duluan, terus catch (NullPointerException e). Bisa dikompilasi gak? (ya / nggak)"),
               NO,
               ("Is NullPointerException a child of RuntimeException? Then can the second catch ever be reached?",
                "NullPointerException itu anaknya RuntimeException bukan? Terus catch kedua bisa kesentuh gak?"),
               ("No. RuntimeException is the parent, so it grabs every NullPointerException first. Swap the order.",
                "Nggak. RuntimeException itu induknya, jadi dia nangkep semua NullPointerException duluan. Tuker urutannya."))),

    dict(tag="REMEMBER", title=("12.4 Catch or declare", "12.4 Tangkep atau deklarasiin"),
         body=("For a CHECKED exception you must pick one:\n"
               "• catch it in a try-catch, or\n"
               "• declare it in the header with throws, and let the caller deal with it\n"
               "Unchecked ones (RuntimeException…) don't need either.\n"
               "Catching a checked exception the try can't even throw is also a compile error.",
               "Buat exception CHECKED lu wajib milih salah satu:\n"
               "• tangkep pake try-catch, atau\n"
               "• deklarasiin di header pake throws, terus biar si pemanggil yang ngurus\n"
               "Yang unchecked (RuntimeException…) gak perlu dua-duanya.\n"
               "Nangkep checked exception yang gak mungkin dilempar try-nya juga compile error."),
         code="""static void f() {
  throw new Exception("x");             // ❌ checked, not caught, not declared
}
static void g() throws Exception {      // ✅ declared
  throw new Exception("x");
}
static void h() {
  throw new RuntimeException("x");      // ✅ unchecked: no rule""",
         tests=[dict(extra='static void f() {\n  throw new Exception("x");\n}', main="", expect="COMPILE_ERROR"),
                dict(extra='static void g() throws Exception {\n  throw new Exception("x");\n}',
                     main="try { g(); } catch (Exception e) { System.out.println(e.getMessage()); }", expect="x\n"),
                dict(extra='static void h() {\n  throw new RuntimeException("x");\n}', main="", expect=""),
                dict(main="try { int x = 1; } catch (java.io.IOException e) { }", expect="COMPILE_ERROR")],
         qc=QC(("Fill the blank so it compiles:   static void f() ____ { throw new Exception(\"x\"); }",
                "Isi biar bisa dikompilasi:   static void f() ____ { throw new Exception(\"x\"); }"),
               ["throws Exception", "throws java.lang.Exception"],
               ("Exception is checked and f doesn't catch it. What goes in the header to pass it on?",
                "Exception itu checked dan f gak nangkep. Di header ditulis apa biar dioper ke pemanggilnya?"),
               ("throws Exception. Now whoever calls f() has to catch it or declare it too.",
                "throws Exception. Sekarang siapa pun yang manggil f() harus nangkep atau ikut ngedeklarasiin."))),

    dict(tag="HOW", title=("12.4 An exception climbs the call stack", "12.4 Exception naik ke pemanggilnya"),
         body=("If a method doesn't catch the exception, it ends right there and the exception goes up to its caller. "
               "Then to that caller's caller, and so on, until some catch matches.\n"
               "If nobody catches it, the program dies and prints the stack trace.",
               "Kalau method-nya gak nangkep exception, dia langsung berhenti di situ dan exception-nya naik ke pemanggilnya. "
               "Terus ke pemanggilnya pemanggil, dan seterusnya, sampe ada catch yang cocok.\n"
               "Kalau gak ada yang nangkep, programnya mati terus nge-print stack trace."),
         trace=dict(
             code=CALLS + '\n\ntry {\n  a();\n} catch (ArithmeticException e) {\n  System.out.println("caught in main");\n}',
             steps=[(12, [], "", "main calls a() inside a try.", "main manggil a() di dalem try."),
                    (7, [], "", "a() calls b().", "a() manggil b()."),
                    (2, [], "b start\n", "b prints its first line.", "b nge-print baris pertamanya."),
                    (3, [], "b start\n", "1 / 0 throws. b has no try-catch, so b ends here: \"b end\" never prints.",
                     "1 / 0 ngelempar. b gak punya try-catch, jadi b berhenti di sini: \"b end\" gak pernah kecetak."),
                    (7, [], "b start\n", "Back in a(): it has no catch either, so a ends too and skips \"a end\".",
                     "Balik ke a(): dia juga gak punya catch, jadi a ikut berhenti dan ngelewatin \"a end\"."),
                    (14, [["e", "ArithmeticException"]], "b start\ncaught in main\n", "main's catch matches. Two methods were left halfway.",
                     "catch di main cocok. Dua method ditinggal di tengah jalan.")],
             test=dict(extra=CALLS, main='try {\n  a();\n} catch (ArithmeticException e) {\n  System.out.println("caught in main");\n}')),
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["main"],
               ("f's catch is for ArithmeticException. Is a plain RuntimeException one? If not, does f finish, or does the exception go up?",
                "catch di f buat ArithmeticException. RuntimeException biasa itu termasuk gak? Kalau nggak, f selesai, atau exception-nya naik?"),
               ("main. A RuntimeException is not an ArithmeticException (it's the parent), so f's catch doesn't match. "
                "f ends at once (no \"f end\") and main's catch gets it.",
                "main. RuntimeException bukan ArithmeticException (dia induknya), jadi catch di f gak cocok. "
                "f langsung berhenti (gak ada \"f end\") dan catch di main yang dapet."),
               code='static void g() { throw new RuntimeException("x"); }\nstatic void f() {\n  try { g(); }\n'
                    '  catch (ArithmeticException e) { System.out.println("f"); }\n  System.out.println("f end");\n}\n\n'
                    'try { f(); }\ncatch (RuntimeException e) { System.out.println("main"); }',
               test=dict(extra='static void g() { throw new RuntimeException("x"); }\nstatic void f() {\n  try { g(); }\n'
                               '  catch (ArithmeticException e) { System.out.println("f"); }\n  System.out.println("f end");\n}',
                         main='try { f(); }\ncatch (RuntimeException e) { System.out.println("main"); }'))),

    # 12.5
    dict(tag="HOW", title=("12.5 finally", "12.5 finally"),
         body=("finally ALWAYS runs: with or without an exception, caught or not. Use it for cleanup (closing files).\n"
               "• no exception: try → finally → next\n"
               "• caught: try (up to the error) → catch → finally → next\n"
               "• not caught: try (up to the error) → finally → the exception goes up, and next does NOT run\n"
               "A try needs at least one catch or a finally (or resources).",
               "finally SELALU jalan: ada exception atau nggak, ketangkep atau nggak. Pake buat beres-beres (nutup file).\n"
               "• gak ada exception: try → finally → lanjut\n"
               "• ketangkep: try (sampe error) → catch → finally → lanjut\n"
               "• gak ketangkep: try (sampe error) → finally → exception-nya naik, dan baris lanjutannya GAK jalan\n"
               "try minimal harus punya satu catch atau finally (atau resource)."),
         code="""try {
  try {
    int x = 1 / 0;
  } finally {
    System.out.println("F");        // runs, even though nothing catches here
  }
  System.out.println("next");       // skipped: the exception is still flying
} catch (ArithmeticException e) {
  System.out.println("outer");
}
// prints F, then outer""",
         tests=[dict(main='try {\n  try {\n    int x = 1 / 0;\n  } finally {\n    System.out.println("F");\n  }\n  System.out.println("next");\n'
                          '} catch (ArithmeticException e) {\n  System.out.println("outer");\n}', expect="F\nouter\n"),
                dict(main="try { }", expect="COMPILE_ERROR")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["ACDE"],
               ("Follow the \"caught\" path: try up to the error → catch → finally → next. B comes after the error…",
                "Ikutin jalur \"ketangkep\": try sampe error → catch → finally → lanjut. B ada abis error-nya…"),
               ("ACDE. A prints, 1/0 throws so B is skipped, catch prints C, finally prints D, then the program goes on to E.",
                "ACDE. A kecetak, 1/0 ngelempar jadi B dilewatin, catch nge-print C, finally nge-print D, terus lanjut ke E."),
               code='try {\n  System.out.print("A");\n  int x = 1 / 0;\n  System.out.print("B");\n} catch (ArithmeticException e) {\n'
                    '  System.out.print("C");\n} finally {\n  System.out.print("D");\n}\nSystem.out.print("E");',
               test=dict(main='try {\n  System.out.print("A");\n  int x = 1 / 0;\n  System.out.print("B");\n} catch (ArithmeticException e) {\n'
                         '  System.out.print("C");\n} finally {\n  System.out.print("D");\n}\nSystem.out.print("E");\nSystem.out.println();'))),

    dict(tag="REMEMBER", title=("12.5 finally and return", "12.5 finally sama return"),
         body=("• return inside try: the value is saved first, then finally runs, then the method returns the SAVED value.\n"
               "• return inside finally overrides whatever try or catch returned (bad style, but exams love it).\n"
               "• System.exit(0) in the try stops the JVM, so finally does NOT run.",
               "• return di dalem try: nilainya disimpen dulu, terus finally jalan, terus method-nya ngebalikin nilai YANG DISIMPEN.\n"
               "• return di dalem finally nimpa apa pun yang di-return try atau catch (gaya jelek, tapi soal ujian suka).\n"
               "• System.exit(0) di dalem try matiin JVM, jadi finally GAK jalan."),
         code="""static int f() {
  int x = 1;
  try { return x; }                          // 1 is saved
  finally { x++; System.out.print("F "); }   // x becomes 2, too late
}
System.out.println(f());                     // F 1""",
         tests=[dict(extra='static int f() {\n  int x = 1;\n  try { return x; }\n  finally { x++; System.out.print("F "); }\n}',
                     main="System.out.println(f());", expect="F 1\n"),
                dict(main='try { System.exit(0); } finally { System.out.println("finally"); }', expect="")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["2"],
               ("try wants to return 1, but finally still runs before the method leaves. What does finally do?",
                "try mau ngebalikin 1, tapi finally tetep jalan sebelum method-nya keluar. finally ngapain?"),
               ("2. The return in finally replaces the 1 from try.", "2. return di finally nimpa angka 1 dari try."),
               code="static int g() {\n  try { return 1; }\n  finally { return 2; }\n}\n\nSystem.out.println(g());",
               test=dict(extra="static int g() {\n  try { return 1; }\n  finally { return 2; }\n}", main="System.out.println(g());"))),

    # 12.6–12.8
    dict(tag="HOW", title=("12.6–12.8 When to use, rethrow, chain", "12.6–12.8 Kapan dipake, rethrow, chain"),
         body=("• If the method can fix the problem itself, don't throw. Throw when the CALLER should decide.\n"
               "• Don't use try-catch for simple expected cases: write if (ref != null) …, not a catch for NullPointerException.\n"
               "• Rethrow: catch, do something (log it), then throw ex; again so the caller still gets it.\n"
               "• Chain: wrap the original as the cause, new RuntimeException(\"msg\", e). getCause() gets it back.",
               "• Kalau method-nya bisa beresin masalahnya sendiri, gak usah throw. Throw kalau si PEMANGGIL yang harus mutusin.\n"
               "• Jangan pake try-catch buat kasus gampang yang udah ketebak: tulis if (ref != null) …, bukan catch NullPointerException.\n"
               "• Rethrow: tangkep, lakuin sesuatu (catet log), terus throw ex; lagi biar si pemanggil tetep dapet.\n"
               "• Chain: bungkus yang asli jadi cause, new RuntimeException(\"pesan\", e). getCause() ngambil dia balik."),
         code="""try {
  try {
    throw new IllegalStateException("low-level");
  } catch (IllegalStateException e) {
    throw new RuntimeException("high-level", e);   // wrap, keep the cause
  }
} catch (RuntimeException e) {
  System.out.println(e.getMessage());              // high-level
  System.out.println(e.getCause().getMessage());   // low-level
}""",
         tests=[dict(main='try {\n  try {\n    throw new IllegalStateException("low-level");\n  } catch (IllegalStateException e) {\n'
                          '    throw new RuntimeException("high-level", e);\n  }\n} catch (RuntimeException e) {\n'
                          "  System.out.println(e.getMessage());\n  System.out.println(e.getCause().getMessage());\n}",
                     expect="high-level\nlow-level\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["bad input"],
               ("The inner catch throws a NEW exception. Which catch gets that new one, and what message does it carry?",
                "catch yang dalem ngelempar exception BARU. catch mana yang dapet yang baru itu, terus pesannya apa?"),
               ("bad input. parseInt throws NumberFormatException, the inner catch wraps it in a new RuntimeException(\"bad input\", e), "
                "and the outer catch prints that one's message.",
                "bad input. parseInt ngelempar NumberFormatException, catch dalem ngebungkus dia jadi RuntimeException(\"bad input\", e) baru, "
                "terus catch luar nge-print pesan yang baru itu."),
               code='try {\n  try { Integer.parseInt("x"); }\n  catch (NumberFormatException e) {\n    throw new RuntimeException("bad input", e);\n  }\n'
                    "} catch (RuntimeException e) {\n  System.out.println(e.getMessage());\n}",
               test=dict(main='try {\n  try { Integer.parseInt("x"); }\n  catch (NumberFormatException e) {\n    throw new RuntimeException("bad input", e);\n  }\n'
                         "} catch (RuntimeException e) {\n  System.out.println(e.getMessage());\n}"))),

    # 12.9
    dict(tag="HOW", title=("12.9 Your own exception class", "12.9 Bikin class exception sendiri"),
         body=("Use the built-in exceptions when they fit. When you need more (like passing the bad radius along), make your own:\n"
               "• extends Exception → checked (callers must catch or declare)\n"
               "• extends RuntimeException → unchecked\n"
               "Name it …Exception, and pass the message up with super(message).",
               "Pake exception bawaan kalau udah cocok. Kalau butuh lebih (misal mau ngoper radius yang salah), bikin sendiri:\n"
               "• extends Exception → checked (pemanggil wajib nangkep atau deklarasiin)\n"
               "• extends RuntimeException → unchecked\n"
               "Kasih nama …Exception, terus oper pesannya ke atas pake super(message)."),
         code="""class InvalidRadiusException extends Exception {
  private double radius;
  public InvalidRadiusException(double radius) {
    super("Invalid radius " + radius);       // the getMessage() text
    this.radius = radius;
  }
  public double getRadius() { return radius; }
}

void setRadius(double r) throws InvalidRadiusException {
  if (r >= 0) radius = r;
  else throw new InvalidRadiusException(r);
}""",
         tests=[dict(classes='class InvalidRadiusException extends Exception {\n  private double radius;\n'
                             '  public InvalidRadiusException(double radius) {\n    super("Invalid radius " + radius);\n    this.radius = radius;\n  }\n'
                             "  public double getRadius() { return radius; }\n}\n"
                             "class Circle {\n  double radius;\n  void setRadius(double r) throws InvalidRadiusException {\n"
                             "    if (r >= 0) radius = r;\n    else throw new InvalidRadiusException(r);\n  }\n}",
                     main="try { new Circle().setRadius(-5); }\ncatch (InvalidRadiusException ex) {\n"
                          '  System.out.println(ex.getMessage() + " / " + ex.getRadius());\n}',
                     expect="Invalid radius -5.0 / -5.0\n")],
         qc=QC(("You want your exception to be CHECKED. Which class do you extend?",
                "Lu mau exception lu jadi CHECKED. Class apa yang di-extend?"),
               ["Exception", "java.lang.Exception"],
               ("RuntimeException and its children are unchecked. Which class is one step above it?",
                "RuntimeException sama anak-anaknya itu unchecked. Class apa yang satu tingkat di atasnya?"),
               ("Exception. extends RuntimeException would make it unchecked.",
                "Exception. Kalau extends RuntimeException, jadinya unchecked."))),

    # 12.10
    dict(tag="REMEMBER", title=("12.10 Assertions", "12.10 Assertion"),
         body=("assert condition;  or  assert condition : message;\n"
               "If the condition is false, it throws an AssertionError (an Error).\n"
               "Assertions are OFF by default. Turn them on with java -ea Main (-da turns them off).\n"
               "Exceptions are for robustness (unusual situations), assertions for correctness (your own assumptions). "
               "Don't use assert to check arguments of a public method.",
               "assert kondisi;  atau  assert kondisi : pesan;\n"
               "Kalau kondisinya false, dia ngelempar AssertionError (sebuah Error).\n"
               "Assertion defaultnya MATI. Nyalain pake java -ea Main (-da buat matiin).\n"
               "Exception buat ketahanan (situasi gak biasa), assertion buat kebenaran (asumsi lu sendiri). "
               "Jangan pake assert buat ngecek argumen method public."),
         code="""int sum = 0;
for (int i = 0; i < 10; i++) sum += i;
assert sum > 10 && sum < 5 * 10 : "sum is " + sum;

switch (month) {
  …
  default: assert false : "Invalid month: " + month;   // should never happen
}""",
         tests=[dict(main='assert 1 > 2 : "oops";\nSystem.out.println("done");', expect="done\n")],
         explain=("⚠️ No side effects inside assert (assert i++ == 0;): with assertions off, the i++ never happens.",
                  "⚠️ Jangan ada efek samping di dalem assert (assert i++ == 0;): kalau assertion mati, i++-nya gak pernah kejadian."),
         qc=QC(("Run with plain  java Main  (no -ea). What does it print?", "Di-run pake  java Main  biasa (tanpa -ea). Nge-print apa?"),
               ["done"],
               ("1 > 2 is false, so normally assert would throw. But are assertions on without -ea?",
                "1 > 2 itu false, jadi biasanya assert bakal ngelempar. Tapi assertion nyala gak tanpa -ea?"),
               ("done. Assertions are off by default, so the assert line is skipped. With java -ea Main you'd get AssertionError: oops.",
                "done. Assertion defaultnya mati, jadi baris assert-nya dilewatin. Pake java -ea Main bakal dapet AssertionError: oops."),
               code='assert 1 > 2 : "oops";\nSystem.out.println("done");',
               test=dict(main='assert 1 > 2 : "oops";\nSystem.out.println("done");'))),

    # 12.11
    dict(tag="WHAT", title=("12.11 The File class", "12.11 Class File"),
         body=("java.io.File wraps a file or folder NAME and hides the difference between Windows and Unix paths.\n"
               "It holds no data and doesn't read or write. Making a File object does NOT create a file on disk.\n"
               "Methods: exists, length, getName, getAbsolutePath, isDirectory, isFile, canRead, canWrite, "
               "lastModified, delete, renameTo, mkdirs.",
               "java.io.File itu bungkus buat NAMA file atau folder, dan nyembunyiin beda path Windows sama Unix.\n"
               "Dia gak nyimpen data dan gak baca/nulis. Bikin object File GAK bikin file di disk.\n"
               "Method: exists, length, getName, getAbsolutePath, isDirectory, isFile, canRead, canWrite, "
               "lastModified, delete, renameTo, mkdirs."),
         code="""File file = new File("image/us.gif");      // relative path: works everywhere
System.out.println(file.exists());          // true / false
System.out.println(file.getName());         // us.gif
System.out.println(file.length());          // size in bytes

new File("c:\\\\book\\\\x.txt");                // Windows: \\ is written "\\\\" in a String
new File("c:/book/x.txt");                  // / works on every system""",
         tests=[dict(imports="import java.io.File;", main='File f = new File("image/us.gif");\nSystem.out.println(f.getName());', expect="us.gif\n"),
                dict(imports="import java.io.File;", main='File f = new File("no_such_file_123.txt");\nSystem.out.println(f.exists());',
                     expect="false\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["false"],
               ("Does new File(…) create a file on the disk, or does it just remember the name?",
                "new File(…) bikin file di disk, atau cuma nginget namanya?"),
               ("false. new File(\"notes.txt\") only stores the name. No file is created, so it doesn't exist (yet).",
                "false. new File(\"notes.txt\") cuma nyimpen namanya. Gak ada file yang dibikin, jadi file-nya (belum) ada."),
               code='File f = new File("notes.txt");   // there is no notes.txt yet\nSystem.out.println(f.exists());')),

    # 12.12
    dict(tag="HOW", title=("12.12 Writing and reading text files", "12.12 Nulis sama baca file teks"),
         body=("• write: new PrintWriter(file), then print / println / printf like System.out\n"
               "• read: new Scanner(file), then hasNext() / next() / nextInt() / nextLine()\n"
               "Both constructors throw the checked FileNotFoundException, so you need throws or try-catch.\n"
               "Close them, or the data may never be written. try (…) { } (try-with-resources) closes them for you, "
               "even after an exception.",
               "• nulis: new PrintWriter(file), terus print / println / printf kayak System.out\n"
               "• baca: new Scanner(file), terus hasNext() / next() / nextInt() / nextLine()\n"
               "Dua constructor itu ngelempar FileNotFoundException yang checked, jadi butuh throws atau try-catch.\n"
               "Tutup mereka, kalau nggak datanya bisa gak pernah ketulis. try (…) { } (try-with-resources) nutupin otomatis, "
               "bahkan abis ada exception."),
         code="""File file = new File("scores.txt");
try (PrintWriter output = new PrintWriter(file)) {   // creates or OVERWRITES
  output.print("John T Smith ");
  output.println(90);
  output.println("Eric K Jones 85");
}                                                    // closed automatically

try (Scanner input = new Scanner(file)) {
  while (input.hasNext()) {
    String first = input.next(), mi = input.next(), last = input.next();
    int score = input.nextInt();
    System.out.println(first + " " + mi + " " + last + " " + score);
  }
}""",
         tests=[dict(imports="import java.util.*;",
                     main='try (Scanner input = new Scanner("John T Smith 90\\nEric K Jones 85\\n")) {\n  while (input.hasNext()) {\n'
                          "    String first = input.next(), mi = input.next(), last = input.next();\n    int score = input.nextInt();\n"
                          '    System.out.println(first + " " + mi + " " + last + " " + score);\n  }\n}',
                     expect="John T Smith 90\nEric K Jones 85\n"),
                dict(imports="import java.io.*;", main='PrintWriter out = new PrintWriter(new File("x.txt"));', expect="COMPILE_ERROR")],
         qc=QC(("The file holds   3 4   on line 1 and   5   on line 2. What does this print?",
                "Isi file-nya   3 4   di baris 1 dan   5   di baris 2. Ini nge-print apa?"),
               ["12"],
               ("Scanner cuts on ANY whitespace: spaces and line breaks. How many int tokens is that?",
                "Scanner motong di whitespace APA PUN: spasi sama ganti baris. Jadi ada berapa token int?"),
               ("12. The tokens are 3, 4 and 5. A line break is just another separator, so 3 + 4 + 5 = 12.",
                "12. Token-nya 3, 4 sama 5. Ganti baris cuma pemisah biasa, jadi 3 + 4 + 5 = 12."),
               code="Scanner in = new Scanner(file);\nint sum = 0;\nwhile (in.hasNextInt()) sum += in.nextInt();\nSystem.out.println(sum);",
               test=dict(imports="import java.util.*;",
                         main='Scanner in = new Scanner("3 4\\n5");\nint sum = 0;\nwhile (in.hasNextInt()) sum += in.nextInt();\nSystem.out.println(sum);'))),

    dict(tag="REMEMBER", title=("12.12 The nextInt() + nextLine() trap", "12.12 Jebakan nextInt() + nextLine()"),
         body=("next(), nextInt(), nextDouble() read one token and STOP before the line break.\n"
               "nextLine() reads up to the end of the line. So right after nextInt(), nextLine() only finds the leftover "
               "line break and returns \"\".\n"
               "Fix: call one extra in.nextLine() to eat the rest of the line first.",
               "next(), nextInt(), nextDouble() baca satu token terus BERHENTI sebelum ganti baris.\n"
               "nextLine() baca sampe akhir baris. Jadi pas abis nextInt(), nextLine() cuma nemu sisa ganti baris "
               "terus ngasih \"\".\n"
               "Benerinnya: panggil satu in.nextLine() tambahan buat ngabisin sisa barisnya dulu."),
         code="""Scanner in = new Scanner(System.in);     // user types:  19⏎ Ana⏎
int age = in.nextInt();                  // 19, the ⏎ stays behind
in.nextLine();                           // ✅ eat the leftover ⏎
String name = in.nextLine();             // "Ana"
System.out.println(name + " " + age);    // Ana 19""",
         tests=[dict(imports="import java.util.*;", stdin="19\nAna\n",
                     main='Scanner in = new Scanner(System.in);\nint age = in.nextInt();\nin.nextLine();\nString name = in.nextLine();\n'
                          'System.out.println(name + " " + age);', expect="Ana 19\n")],
         qc=QC(("The user types  19  ⏎  Ana  ⏎.  What does this print?", "User ngetik  19  ⏎  Ana  ⏎.  Ini nge-print apa?"),
               ["[]", "[ ]"],
               ("nextInt() takes 19 and leaves the ⏎ right behind it. What's between that spot and the end of the line?",
                "nextInt() ngambil 19 terus ninggalin ⏎ persis di belakangnya. Di antara situ sama akhir baris ada apa?"),
               ("[]. nextLine() reads the empty rest of line 1, so name is \"\". \"Ana\" is still waiting for the next read.",
                "[]. nextLine() baca sisa baris 1 yang kosong, jadi name = \"\". \"Ana\" masih nunggu dibaca berikutnya."),
               code='Scanner in = new Scanner(System.in);\nint age = in.nextInt();\nString name = in.nextLine();\nSystem.out.println("[" + name + "]");',
               test=dict(imports="import java.util.*;", stdin="19\nAna\n",
                         main='Scanner in = new Scanner(System.in);\nint age = in.nextInt();\nString name = in.nextLine();\nSystem.out.println("[" + name + "]");'))),

    # 12.13
    dict(tag="WHAT", title=("12.13 Reading from the web", "12.13 Baca data dari web"),
         body=("A web page is read just like a file: make a java.net.URL, then a Scanner on url.openStream().\n"
               "• new URL(…) throws the checked MalformedURLException (a badly written address)\n"
               "• openStream() throws IOException (the page can't be read)\n"
               "Web crawler idea: keep a list of pages to visit and a list of visited pages. "
               "Take one, skip it if visited, read it, and add its new links to the to-visit list.",
               "Halaman web dibaca kayak file: bikin java.net.URL, terus Scanner dari url.openStream().\n"
               "• new URL(…) ngelempar MalformedURLException yang checked (alamatnya salah tulis)\n"
               "• openStream() ngelempar IOException (halamannya gak bisa dibaca)\n"
               "Ide web crawler: simpen list halaman yang mau dikunjungi sama list yang udah. "
               "Ambil satu, lewatin kalau udah pernah, baca, terus masukin link barunya ke list yang mau dikunjungi."),
         code="""try {
  URL url = new URL("https://www.example.com/index.html");
  try (Scanner input = new Scanner(url.openStream())) {
    while (input.hasNext())
      System.out.println(input.nextLine());
  }
} catch (MalformedURLException ex) {
  System.out.println("Invalid URL");
} catch (IOException ex) {
  System.out.println("I/O Errors: no such file");
}""",
         tests=[dict(main='java.net.URL u = new java.net.URL("https://example.com");', expect="COMPILE_ERROR")],
         explain=("⚠️ The catch order above matters: MalformedURLException is a child of IOException, so it must come first.",
                  "⚠️ Urutan catch di atas penting: MalformedURLException itu anaknya IOException, jadi harus duluan."),
         qc=QC(("Which checked exception does new URL(…) throw for a badly written address?",
                "Checked exception apa yang dilempar new URL(…) kalau alamatnya salah tulis?"),
               ["MalformedURLException", "java.net.MalformedURLException"],
               ("\"Badly formed\" URL… the exception name is that, in one word, plus URLException.",
                "URL yang \"bentuknya rusak\" (malformed)… nama exception-nya itu, digabung sama URLException."),
               ("MalformedURLException. It's checked, so new URL(…) must be inside a try-catch or a method that throws.",
                "MalformedURLException. Dia checked, jadi new URL(…) harus ada di dalem try-catch atau method yang pake throws."))),
]
