r"""Chapter 12 · Exception Handling and Text I/O, as a tutor-style deck (English twin of decks/ch12.py). Built by make_learn.py."""
from blocks import *  # noqa: F401,F403

CHAPTER = 12
TITLE = "Exception Handling and Text I/O"
SUB = "The program doesn't just die when something goes wrong, and it can read and write files"

UP = """static int divide(int a, int b) {
  return a / b;
}
static int compute(int x) {
  int r = divide(10, x);
  System.out.println("result " + r);
  return r;
}"""

BALANCE = """class InsufficientFundsException extends Exception {
  private double shortBy;
  public InsufficientFundsException(double shortBy) {
    super("Short by " + shortBy);
    this.shortBy = shortBy;
  }
  public double getShortBy() { return shortBy; }
}

class Account {
  double balance = 100;
  void withdraw(double x) throws InsufficientFundsException {
    if (x > balance) throw new InsufficientFundsException(x - balance);
    balance -= x;
  }
}"""

FILE_IO = """import java.io.*;
import java.util.Scanner;

public class Main {
  public static void main(String[] args) throws IOException {
    File f = File.createTempFile("scores", ".txt");

    try (PrintWriter out = new PrintWriter(f)) {   // write
      out.println("Bob 90");
      out.println("Sara 85");
    }                                              // close() is automatic

    try (Scanner in = new Scanner(f)) {            // read
      int total = 0;
      while (in.hasNext()) {
        String name = in.next();
        int score = in.nextInt();
        System.out.println(name + " -> " + score);
        total += score;
      }
      System.out.println("Total " + total);
    }
    f.delete();
  }
}"""

SLIDES = [
    section("Exception Handling and Text I/O", "How a program can **avoid crashing** when an error happens, and how to save and read data from **files**."),

    slide("The opening problem",
        md("The user types **0** as the divisor. The program dies on the spot, and the lines after it never run:"),
        code("""
        int a = 10, b = 0;
        System.out.println(a / b);
        System.out.println("this line never runs");
        """, out="""
        Exception in thread "main" java.lang.ArithmeticException: / by zero
        """, run=True, expect="EXC:ArithmeticException"),
        tutor("""
        **Exception** = an object that represents an error **while the program runs**. If nobody catches it, the program dies and prints a *stack trace* like the one above.
        This chapter teaches you how to **catch** exceptions and keep going.
        """)),

    slide("Goals for this chapter",
        goals("Use **try-catch-finally** and understand its flow",
              "Tell **checked** from **unchecked** exceptions",
              "Tell **`throw`** from **`throws`**",
              "Trace an exception that **climbs up** through several methods",
              "Write **your own exception**",
              "Write files with **`PrintWriter`**, read them with **`Scanner`**",
              "Use **try-with-resources**"),
        tutor("The mocks often ask: **which lines run** when an exception happens in the middle of a `try`. That's the heart of this chapter.")),

    section("Exception basics", "Throw, catch, and carry on."),

    slide("throw and catch",
        compare(
            cmp("Check with if", "bad", """
            int a = 10, b = 0;
            if (b != 0)
              System.out.println(a / b);
            else
              System.out.println("Divisor can't be 0");
            System.out.println("continue");
            """, out="Divisor can't be 0\ncontinue", run=True),
            cmp("Use try-catch", "good", """
            int a = 10, b = 0;
            try {
              System.out.println(a / b);
            } catch (ArithmeticException e) {
              System.out.println("Divisor can't be 0");
            }
            System.out.println("continue");
            """, out="Divisor can't be 0\ncontinue", run=True)),
        tutor("""
        The left isn't wrong, but if the error happens **deep inside another method**, an `if` can't tell the caller. An exception can be **thrown** from any method and **caught** by the caller.
        """)),

    slide("Throwing your own with throw",
        code("""
        static int divide(int a, int b) {
          if (b == 0)
            throw new ArithmeticException("Divisor can't be 0");   // throw
          return a / b;
        }

        // in main:
        try {
          System.out.println(divide(10, 2));
          System.out.println(divide(10, 0));
          System.out.println("never gets here");
        } catch (ArithmeticException e) {                     // catch
          System.out.println("Error: " + e.getMessage());
        }
        """, out="""
        5
        Error: Divisor can't be 0
        """, run={"extra": 'static int divide(int a, int b) {\n  if (b == 0)\n    throw new ArithmeticException("Divisor can\'t be 0");\n  return a / b;\n}',
                  "main": 'try {\n  System.out.println(divide(10, 2));\n  System.out.println(divide(10, 0));\n  System.out.println("never gets here");\n} catch (ArithmeticException e) {\n  System.out.println("Error: " + e.getMessage());\n}'}),
        cards(("`throw`", "**throws** one exception object: `throw new X(\"message\");`"),
              ("`try`", "the block of code that **might** fail"),
              ("`catch (X e)`", "catches exceptions of type **X** (or its subclasses)"),
              ("The rest of `try`", "once an exception is thrown, the remaining lines in `try` are **skipped**"))),

    slide("Ask again until the input is right",
        code("""
        Scanner in = new Scanner(System.in);
        boolean again = true;
        while (again) {
          try {
            System.out.print("Number: ");
            int n = in.nextInt();
            System.out.println("Got " + n);
            again = false;
          } catch (InputMismatchException e) {
            System.out.println("Wrong, it must be a whole number.");
            in.nextLine();              // throw away the bad input
          }
        }
        """, out="""
        Number: Wrong, it must be a whole number.
        Number: Got 5
        """, run={"imports": "import java.util.*;", "stdin": "abc\n5\n",
                  "main": 'Scanner in = new Scanner(System.in);\nboolean again = true;\nwhile (again) {\n  try {\n    System.out.print("Number: ");\n    int n = in.nextInt();\n    System.out.println("Got " + n);\n    again = false;\n  } catch (InputMismatchException e) {\n    System.out.println("Wrong, it must be a whole number.");\n    in.nextLine();\n  }\n}'},
             label="The user types abc, then 5"),
        trap("""
        Forget `in.nextLine()` in the `catch`? The text `abc` stays stuck in the Scanner, `nextInt()` fails again, and again… **an endless loop**.
        """)),

    slide("The exception family",
        md("""
        ```
        Throwable
        ├── Error                  ← JVM problems, don't catch them (OutOfMemoryError, StackOverflowError)
        └── Exception
            ├── IOException        ← checked (FileNotFoundException, ...)
            ├── ... other checked ones
            └── RuntimeException   ← unchecked
                ├── ArithmeticException
                ├── NullPointerException
                ├── IndexOutOfBoundsException (ArrayIndexOutOfBounds, StringIndexOutOfBounds)
                ├── ClassCastException
                ├── IllegalArgumentException (NumberFormatException)
                └── InputMismatchException
        ```
        """),
        md("""
        | Kind | Which | Must be caught / declared in `throws`? |
        |---|---|---|
        | **Unchecked** | `RuntimeException`, `Error`, and their subclasses | ✗ usually a programmer bug |
        | **Checked** | everything else (`IOException`, `Exception`, …) | ✓ the compiler forces it |
        """),
        trap("`NumberFormatException` is a subclass of **`IllegalArgumentException`**, so it's **unchecked**. `FileNotFoundException` is a subclass of `IOException`, so it's **checked**.")),

    slide("Checked: catch or declare",
        compare(
            cmp("Compile error", "bad", """
            static void read() {
              throw new IOException("failed");
              // checked, but not caught
              // and no throws
            }
            """, run={"imports": "import java.io.*;", "extra": 'static void read() {\n  throw new IOException("failed");\n}', "main": ""}, expect="COMPILE_ERROR"),
            cmp("Correct", "good", """
            static void read() throws IOException {
              throw new IOException("failed");
            }

            // in main:
            try { read(); }
            catch (IOException e) { System.out.println(e.getMessage()); }
            """, out="failed", run={"imports": "import java.io.*;", "extra": 'static void read() throws IOException {\n  throw new IOException("failed");\n}',
                                    "main": "try { read(); }\ncatch (IOException e) { System.out.println(e.getMessage()); }"})),
        md("""
        | | `throw` | `throws` |
        |---|---|---|
        | Where | **inside** a method | in the method **header** |
        | Holds | **one** exception **object** | a **list of** exception **types** |
        | Means | "throw it now!" | "careful, this method may throw these" |
        """),
        tutor("The **catch or declare** rule: a method that can throw a *checked* exception must catch it itself, **or** write `throws` so its caller deals with it.")),

    slide("An exception climbs up through methods",
        trace("""
        static int divide(int a, int b) {
          return a / b;
        }
        static int compute(int x) {
          int r = divide(10, x);
          System.out.println("result " + r);
          return r;
        }
        // in main:
        try {
          compute(0);
          System.out.println("done");
        } catch (ArithmeticException e) {
          System.out.println("caught: " + e.getMessage());
        }
        System.out.println("continue");
        """, [
            (11, [["called", "main"]], "", "`main` calls `compute(0)`."),
            (5, [["called", "main → compute"], ["x", "0"]], "", "`compute` calls `divide(10, 0)`."),
            (2, [["called", "main → compute → divide"], ["b", "0"]], "", "`10 / 0` → an **ArithmeticException** is thrown here."),
            (5, [["called", "main → compute"], ["exception", "ArithmeticException"]], "", "`divide` has no `catch` → the exception climbs to `compute`. No `catch` there either, so `println(\"result\")` is **skipped**."),
            (11, [["called", "main"], ["exception", "ArithmeticException"]], "", "It climbs again to `main`. This is inside the `try`, so `println(\"done\")` is skipped too."),
            (14, [["e", "/ by zero"]], "caught: / by zero\n", "A matching `catch` is found. It runs here."),
            (16, [], "caught: / by zero\ncontinue\n", "After the `catch`, the program **continues normally**."),
        ], {"extra": UP, "main": 'try {\n  compute(0);\n  System.out.println("done");\n} catch (ArithmeticException e) {\n  System.out.println("caught: " + e.getMessage());\n}\nSystem.out.println("continue");'}),
        tutor("An exception keeps **climbing** from a method to its caller until it meets a matching `catch`. If even `main` doesn't catch it → the program dies.")),

    slide("Inside an exception object",
        code("""
        try {
          int[] a = new int[2];
          a[5] = 1;
        } catch (ArrayIndexOutOfBoundsException e) {
          System.out.println(e.getMessage());
          System.out.println(e);
        }
        """, out="""
        Index 5 out of bounds for length 2
        java.lang.ArrayIndexOutOfBoundsException: Index 5 out of bounds for length 2
        """, run=True),
        md("""
        | Method | Gives |
        |---|---|
        | `getMessage()` | just the message |
        | `toString()` | the **full class name** + `: ` + the message |
        | `printStackTrace()` | `toString()` + the list of methods it passed through (to `System.err`) |
        | `getStackTrace()` | an array of `StackTraceElement` (method name, line number) |
        """)),

    slide("Example: a setter that rejects bad values",
        code("""
        class Circle {
          private double radius;
          public void setRadius(double r) {
            if (r < 0)
              throw new IllegalArgumentException("Radius can't be negative");
            radius = r;
          }
          public double getRadius() { return radius; }
        }

        Circle c = new Circle();
        try {
          c.setRadius(5);
          c.setRadius(-1);
        } catch (IllegalArgumentException e) {
          System.out.println(e.getMessage());
        }
        System.out.println(c.getRadius());
        """, out="""
        Radius can't be negative
        5.0
        """, run={"classes": 'class Circle {\n  private double radius;\n  public void setRadius(double r) {\n    if (r < 0)\n      throw new IllegalArgumentException("Radius can\'t be negative");\n    radius = r;\n  }\n  public double getRadius() { return radius; }\n}',
                  "main": 'Circle c = new Circle();\ntry {\n  c.setRadius(5);\n  c.setRadius(-1);\n} catch (IllegalArgumentException e) {\n  System.out.println(e.getMessage());\n}\nSystem.out.println(c.getRadius());'}),
        tutor("`IllegalArgumentException` is unchecked, so `setRadius` needs no `throws`. The radius stays 5.0, because the line `radius = r` never got to run.")),

    section("finally and friends", "What always runs, rethrowing, and your own exceptions."),

    slide("finally always runs",
        code("""
        for (int b : new int[]{2, 0}) {
          try {
            System.out.println("result " + 10 / b);
          } catch (ArithmeticException e) {
            System.out.println("error");
          } finally {
            System.out.println("finally");
          }
        }
        """, out="""
        result 5
        finally
        error
        finally
        """, run=True),
        md("""
        | What happens in `try` | The flow |
        |---|---|
        | No exception | `try` finishes → **`finally`** → continue |
        | Exception, a matching `catch` | rest of `try` skipped → `catch` → **`finally`** → continue |
        | Exception, **no** matching `catch` | rest of `try` skipped → **`finally`** → the exception climbs to the caller |
        """),
        tutor("`finally` is for **cleaning up**: closing files, closing connections. It runs no matter what happens.")),

    slide("finally even after return",
        code("""
        static int f() {
          try {
            return 1;
          } finally {
            System.out.println("finally runs");
          }
        }

        System.out.println(f());
        """, out="""
        finally runs
        1
        """, run={"extra": 'static int f() {\n  try {\n    return 1;\n  } finally {\n    System.out.println("finally runs");\n  }\n}', "main": "System.out.println(f());"}),
        trap("""
        A `return` in `try` **doesn't skip `finally`**. The value `1` is prepared, `finally` runs first, and only then does the method really return.
        If `finally` has a `return` too, the value from `finally` **wins**.
        """)),

    slide("Rethrowing and chained exceptions",
        code("""
        static void b() throws Exception {
          throw new Exception("failed in b");
        }
        static void a() throws Exception {
          try {
            b();
          } catch (Exception e) {
            throw new Exception("failed in a", e);   // e becomes the "cause"
          }
        }

        // in main:
        try {
          a();
        } catch (Exception e) {
          System.out.println(e.getMessage());
          System.out.println(e.getCause().getMessage());
        }
        """, out="""
        failed in a
        failed in b
        """, run={"extra": 'static void b() throws Exception {\n  throw new Exception("failed in b");\n}\nstatic void a() throws Exception {\n  try {\n    b();\n  } catch (Exception e) {\n    throw new Exception("failed in a", e);\n  }\n}',
                  "main": "try {\n  a();\n} catch (Exception e) {\n  System.out.println(e.getMessage());\n  System.out.println(e.getCause().getMessage());\n}"}),
        tutor("""
        **Rethrow**: catch it, do something (say, write a log), then `throw e;` again so the caller knows.
        **Chained**: wrap the old exception in a new, clearer one. The old one can still be fetched with `getCause()`.
        """)),

    slide("Writing your own exception",
        code(BALANCE + """

Account acc = new Account();
try {
  acc.withdraw(30);
  acc.withdraw(100);
  System.out.println("never gets here");
} catch (InsufficientFundsException e) {
  System.out.println(e.getMessage() + ", balance " + acc.balance);
}""", out="""
        Short by 30.0, balance 70.0
        """, run={"classes": BALANCE, "main": 'Account acc = new Account();\ntry {\n  acc.withdraw(30);\n  acc.withdraw(100);\n  System.out.println("never gets here");\n} catch (InsufficientFundsException e) {\n  System.out.println(e.getMessage() + ", balance " + acc.balance);\n}'}),
        tutor("""
        `extends Exception` → **checked** (the caller must deal with it). `extends RuntimeException` → unchecked.
        Call `super("message")` so that `getMessage()` has something in it.
        """)),

    slide("When to use exceptions?",
        compare(
            cmp("An exception for ordinary cases", "bad", """
            try {
              System.out.println(s.length());
            } catch (NullPointerException e) {
              System.out.println("s is empty");
            }
            """),
            cmp("An if is enough", "good", """
            if (s != null)
              System.out.println(s.length());
            else
              System.out.println("s is empty");
            """)),
        tutor("""
        Exceptions are **expensive** (Java has to build a stack trace) and make code harder to read.
        Use them for things that are **really unexpected** and that the caller must handle. If an `if` can check it, just use an `if`.
        """)),

    slide("catch order: most specific first",
        compare(
            cmp("Compile error", "bad", """
            try {
              int x = 1 / 0;
            } catch (Exception e) {
              System.out.println("general");
            } catch (ArithmeticException e) {
              // can never be used
            }
            """, run={"main": 'try {\n  int x = 1 / 0;\n} catch (Exception e) {\n  System.out.println("general");\n} catch (ArithmeticException e) {\n}'}, expect="COMPILE_ERROR"),
            cmp("Subclass first", "good", """
            try {
              int x = 1 / 0;
            } catch (ArithmeticException e) {
              System.out.println("arithmetic");
            } catch (Exception e) {
              System.out.println("general");
            }
            """, out="arithmetic", run=True)),
        trap("`catch` blocks are checked **from the top**. If `Exception` comes first, it catches everything, so the `catch` below can never be used → **compile error**.")),

    slide("Multi-catch",
        code("""
        for (String s : new String[]{"4", "0", "abc"}) {
          try {
            System.out.println(100 / Integer.parseInt(s));
          } catch (ArithmeticException | NumberFormatException e) {
            System.out.println("failed: " + e.getClass().getSimpleName());
          }
        }
        """, out="""
        25
        failed: ArithmeticException
        failed: NumberFormatException
        """, run=True),
        tutor("Handling is the same? Join them with `|`. The rule: the types **can't** be subclasses of each other.")),

    slide("Assertions",
        code("""
        int age = -3;
        assert age >= 0 : "negative age: " + age;
        """),
        md("""
        - `assert condition;` or `assert condition : message;`
        - If the condition is `false` → `AssertionError`.
        - **Off by default.** They only run when started with `java -ea Main`.
        - For checking **the programmer's assumptions** during development, not for checking user input.
        """)),

    section("Text I/O", "Save data to a file, then read it back."),

    slide("The File class",
        code("""
        File f = new File("data/scores.txt");   // just a name, the file may not exist
        System.out.println(f.exists());
        System.out.println(f.getName());        // scores.txt
        System.out.println(f.length());         // size in bytes, 0 if missing
        System.out.println(f.isDirectory());
        System.out.println(f.getAbsolutePath());
        f.delete();
        """),
        md("""
        | Method | Gives |
        |---|---|
        | `exists()`, `isFile()`, `isDirectory()` | whether it exists, and what kind |
        | `getName()`, `getPath()`, `getAbsolutePath()` | name and location |
        | `length()`, `lastModified()` | size, last change time |
        | `delete()`, `renameTo(f2)`, `mkdir()` | change the file/folder |
        """),
        trap("""
        `new File(...)` **doesn't create a file** and can't read or write its contents. It's just an "address". For the contents use `PrintWriter` and `Scanner`.
        On Windows, a path in a string uses `\\\\` (`"c:\\\\book\\\\a.txt"`), or just use `/`.
        """)),

    slide("Writing and reading a file",
        code(FILE_IO, out="""
        Bob -> 90
        Sara -> 85
        Total 175
        """, run="full"),
        cards(("`new PrintWriter(file)`", "makes a new file (**overwrites** it if it exists), then `print`/`println`/`printf` into it"),
              ("`new Scanner(file)`", "reads the file with `next()`, `nextInt()`, `nextLine()`, `hasNext()`"),
              ("`throws IOException`", "making a `PrintWriter`/`Scanner` from a file can throw `FileNotFoundException` (checked)"),
              ("try-with-resources", "`try (X x = ...) { }` closes it automatically, no `close()` needed"))),

    slide("try-with-resources",
        compare(
            cmp("Manual close", "bad", """
            PrintWriter out = new PrintWriter(f);
            out.println("hello");
            out.close();   // forget this → the file may be empty
            // if println fails, close is never called
            """),
            cmp("Automatic", "good", """
            try (PrintWriter out = new PrintWriter(f)) {
              out.println("hello");
            }   // close() is called even if there's an exception
            """)),
        trap("""
        `PrintWriter` keeps the text in a **buffer** first. Without `close()`, the file may end up **empty**.
        A resource inside `try (...)` must be a class that `implements AutoCloseable`.
        """)),

    slide("How Scanner reads tokens",
        md("""
        - `next()`, `nextInt()`, `nextDouble()`: **skip leading spaces/newlines**, then read until the next space/newline. The space/newline after it is **not consumed**.
        - `nextLine()`: reads **the rest of the line** up to the newline, then throws the newline away.
        """),
        compare(
            cmp("The nextInt + nextLine trap", "bad", """
            Scanner in = new Scanner("25\\nBob Smith\\n");
            int age = in.nextInt();
            String name = in.nextLine();     // rest of the "25" line → ""
            System.out.println("[" + age + "][" + name + "]");
            """, out="[25][]", run={"imports": "import java.util.Scanner;", "main": 'Scanner in = new Scanner("25\\nBob Smith\\n");\nint age = in.nextInt();\nString name = in.nextLine();\nSystem.out.println("[" + age + "][" + name + "]");'}),
            cmp("Throw away the rest of the line first", "good", """
            Scanner in = new Scanner("25\\nBob Smith\\n");
            int age = in.nextInt();
            in.nextLine();                   // throw away the newline
            String name = in.nextLine();
            System.out.println("[" + age + "][" + name + "]");
            """, out="[25][Bob Smith]", run={"imports": "import java.util.Scanner;", "main": 'Scanner in = new Scanner("25\\nBob Smith\\n");\nint age = in.nextInt();\nin.nextLine();\nString name = in.nextLine();\nSystem.out.println("[" + age + "][" + name + "]");'})),
        tutor("`new Scanner(String)` reads from **text**, not from a file. Handy for practice, and it shows up in questions often.")),

    slide("Problem: replace words in a file",
        md("**The task:** `java ReplaceText source.txt target.txt old new` → copy the file, replacing every `old` with `new`."),
        code("""
        public static void main(String[] args) throws Exception {
          if (args.length != 4) {
            System.out.println("Usage: java ReplaceText source target old new");
            System.exit(1);
          }
          File source = new File(args[0]), target = new File(args[1]);
          if (!source.exists()) { System.out.println("Source file doesn't exist"); System.exit(2); }
          if (target.exists()) { System.out.println("Target file already exists"); System.exit(3); }

          try (Scanner in = new Scanner(source);
               PrintWriter out = new PrintWriter(target)) {
            while (in.hasNextLine())
              out.println(in.nextLine().replaceAll(args[2], args[3]));
          }
        }
        """),
        tutor("Two resources in one `try (...)`, separated by `;`. They're closed in **reverse** order of opening.")),

    slide("Reading from the web",
        code("""
        URL url = new URL("https://www.example.com/index.html");
        try (Scanner in = new Scanner(url.openStream())) {
          int lines = 0;
          while (in.hasNextLine()) { in.nextLine(); lines++; }
          System.out.println(lines + " lines");
        } catch (MalformedURLException e) {
          System.out.println("The URL is badly formed");
        } catch (IOException e) {
          System.out.println("Can't connect");
        }
        """),
        md("""
        - `url.openStream()` gives an `InputStream`, which you wrap in a `Scanner`. Reading works just like a file.
        - **Web crawler** = read a page, find every `http...`, put them in a queue (`ArrayList`), visit them one by one, and record the visited ones so you don't go in circles.
        """),
        trap("`MalformedURLException` is a subclass of `IOException`, so its `catch` has to come **first**.")),

    slide("Check yourself",
        quiz("The output?", ["`1 2 4 5`", "`1 3 4 5`", "`1 3 5`", "`1 3 4`"], 1, """
        `5 / 0` throws an exception → `print("2 ")` is skipped → `catch` (3) → `finally` (4) → continues normally (5).
        """, code="""
        try {
          System.out.print("1 ");
          int x = 5 / 0;
          System.out.print("2 ");
        } catch (ArithmeticException e) {
          System.out.print("3 ");
        } finally {
          System.out.print("4 ");
        }
        System.out.print("5");
        """, run=True, expect="1 3 4 5"),
        quiz("Pick **all** the **checked** exceptions.", ["`IOException`", "`ArithmeticException`", "`NullPointerException`", "`FileNotFoundException`"], [0, 3], """
        Subclasses of `RuntimeException` (Arithmetic, NullPointer) are unchecked. `IOException` and its subclasses (`FileNotFoundException`) are checked.
        """),
        quiz("The output?", ["`[567]`", "`[ 567]`", "`[]`", "`[34 567]`"], 1, """
        `nextInt()` reads `34` and **stops before the space**. `nextLine()` takes the rest of the line, leading space included → `" 567"`.
        """, code="""
        Scanner in = new Scanner("34 567");
        int a = in.nextInt();
        String s = in.nextLine();
        System.out.println("[" + s + "]");
        """, run={"imports": "import java.util.Scanner;", "main": 'Scanner in = new Scanner("34 567");\nint a = in.nextInt();\nString s = in.nextLine();\nSystem.out.println("[" + s + "]");'}, expect="[ 567]\n"),
        quiz("What does `f()` return?", ["`1`", "`2`", "compile error", "exception"], 1, """
        `return 1` is prepared, but `finally` runs first and does **`return 2`**. The return from `finally` wins.
        """, code="""
        static int f() {
          try { return 1; }
          finally { return 2; }
        }
        """, run={"extra": "static int f() {\n  try { return 1; }\n  finally { return 2; }\n}", "main": "System.out.println(f());"}, expect="2\n"),
        quiz("The difference between `throw` and `throws`?",
             ["They're the same", "`throw` goes in the header, `throws` inside the method", "`throw` throws one object inside a method, `throws` lists types in the header",
              "`throws` is only for unchecked ones"], 2, """
        `throw new X()` = the act of throwing, now. `throws X, Y` = an announcement in the header that this method may throw X or Y.
        """)),
]
