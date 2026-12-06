r"""Chapter 13 · Abstract Classes and Interfaces, as a tutor-style deck (English twin of decks/ch13.py). Built by make_learn.py."""
from blocks import *  # noqa: F401,F403

CHAPTER = 13
TITLE = "Abstract Classes and Interfaces"
SUB = "Half-finished classes, and contracts that any class can sign"

SHAPE = """abstract class Shape {
  private String color = "white";
  public String getColor() { return color; }
  public abstract double getArea();          // no body
  public boolean isBigger(Shape other) {
    return getArea() > other.getArea();      // used even though it has no body yet
  }
}
class Circle extends Shape {
  private double r;
  Circle(double r) { this.r = r; }
  public double getArea() { return Math.PI * r * r; }
}
class Square extends Shape {
  private double s;
  Square(double s) { this.s = s; }
  public double getArea() { return s * s; }
}"""

FLY = """interface Flyable {
  String fly();
}
class Animal { }
class Bird extends Animal implements Flyable {
  public String fly() { return "flap wings"; }
}
class Plane implements Flyable {
  public String fly() { return "start the jet engines"; }
}"""

STUDENT = """class Student implements Comparable<Student> {
  String name; double gpa;
  Student(String n, double g) { name = n; gpa = g; }
  @Override public int compareTo(Student o) {
    if (gpa > o.gpa) return 1;
    else if (gpa < o.gpa) return -1;
    else return 0;
  }
  @Override public String toString() { return name + "(" + gpa + ")"; }
}"""

CLASS_SHALLOW = """class Course implements Cloneable {
  String name; int[] scores;
  Course(String n, int[] v) { name = n; scores = v; }
  @Override public Course clone() {
    try {
      return (Course) super.clone();       // copies the fields as they are
    } catch (CloneNotSupportedException e) { return null; }
  }
}"""

CLASS_DEEP = """class Course implements Cloneable {
  String name; int[] scores;
  Course(String n, int[] v) { name = n; scores = v; }
  @Override public Course clone() {
    try {
      Course c = (Course) super.clone();
      c.scores = scores.clone();           // the array is copied too
      return c;
    } catch (CloneNotSupportedException e) { return null; }
  }
}"""

CLONE_MAIN = """Course a = new Course("A", new int[]{80, 90});
Course b = a.clone();
b.scores[0] = 0;
System.out.println(a == b);
System.out.println(a.scores == b.scores);
System.out.println(a.scores[0]);"""

RATIONAL = """class Rational implements Comparable<Rational> {
  private long a, b;                       // means a/b, b is always positive
  Rational(long a, long b) {
    long g = gcd(Math.abs(a), Math.abs(b));
    this.a = (b > 0 ? 1 : -1) * a / g;
    this.b = Math.abs(b) / g;
  }
  static long gcd(long x, long y) { return y == 0 ? x : gcd(y, x % y); }
  Rational add(Rational o) { return new Rational(a * o.b + b * o.a, b * o.b); }
  @Override public int compareTo(Rational o) { return Long.compare(a * o.b, o.a * b); }
  @Override public String toString() { return b == 1 ? a + "" : a + "/" + b; }
}"""

SLIDES = [
    section("Abstract Classes and Interfaces", "Classes that are **half-finished on purpose**, and **contracts** that can be attached to any class."),

    slide("The opening problem",
        md("""
        In Chapter 11, `Shape` has a color. But **what's its area?** `Shape` doesn't know, because the area formula is different for every shape.
        If you put `getArea()` in `Shape` with `return 0;`, that's a lie. If you leave it out, `shape.getArea()` can't be called (compile error, remember *matching* from Chapter 11).
        """),
        tutor("""
        The fix: an **abstract method**. `Shape` says "every shape **definitely** has `getArea()`, but its children fill in the body".
        """)),

    slide("Goals for this chapter",
        goals("Write **abstract classes** and **abstract methods**",
              "Know the **rules** of abstract classes (what's allowed, what's an error)",
              "Use the **`Number`** and **`Calendar`** classes",
              "Write and use **interfaces**",
              "Implement **`Comparable`** so objects can be sorted",
              "Tell **shallow** from **deep** copy with **`Cloneable`**",
              "Choose: **abstract class or interface?**"),
        tutor("Chapter 13 questions in the mocks are mostly about **rules**: \"which one compiles?\". Focus on the rules slide.")),

    section("Abstract classes", "Classes you can't `new`: a template for their children."),

    slide("Abstract classes and methods",
        code(SHAPE + """

Shape[] s = { new Circle(1), new Square(2) };
for (Shape x : s)
  System.out.printf("%.2f%n", x.getArea());
System.out.println(s[1].isBigger(s[0]));""", out="""
        3.14
        4.00
        true
        """, run={"classes": SHAPE, "main": 'Shape[] s = { new Circle(1), new Square(2) };\nfor (Shape x : s)\n  System.out.printf("%.2f%n", x.getArea());\nSystem.out.println(s[1].isBigger(s[0]));'}),
        cards(("`abstract class`", "a class that **can't** be `new`-ed, only extended"),
              ("`abstract` method", "just a header + `;`, **no body** `{ }`"),
              ("Subclass", "**must** fill in every abstract method (or be abstract too)"),
              ("What for", "a `Shape x` can call `x.getArea()` → polymorphism"))),

    slide("The abstract method is called, the body comes from the child",
        trace("""
        Shape a = new Circle(1);
        Shape b = new Square(2);
        boolean result = b.isBigger(a);
        System.out.println(result);
        """, [
            (1, [["a", "Circle r=1"]], "", "The variable's type is `Shape`, the real object is a `Circle`."),
            (2, [["a", "Circle r=1"], ["b", "Square s=2"]], "", ""),
            (3, [["b.getArea()", "4.0 (Square's version)"], ["a.getArea()", "3.14… (Circle's version)"]], "",
             "`isBigger` is written in `Shape`, but the `getArea()` calls inside it use **dynamic binding** → the real object's version."),
            (3, [["result", "true"]], "", "`4.0 > 3.14` → `true`."),
            (4, [["result", "true"]], "true\n", ""),
        ], {"classes": SHAPE, "main": "Shape a = new Circle(1);\nShape b = new Square(2);\nboolean result = b.isBigger(a);\nSystem.out.println(result);"}),
        tutor("A superclass can **use** a method that has no body yet. The body is found at runtime, from the real object.")),

    slide("Abstract class rules",
        md("""
        | Statement | True? |
        |---|---|
        | Abstract methods can **only** be in an abstract class | ✓ |
        | An abstract class **can't** be `new`-ed | ✓ `new Shape()` is an error |
        | An abstract class **may have constructors** | ✓ called through `super()` from its children |
        | An abstract class **may have no** abstract methods at all | ✓ |
        | A subclass of a concrete class **may** be abstract | ✓ (`Object` is concrete, `Shape` is abstract) |
        | A subclass may override a concrete method as **abstract** | ✓ |
        | An abstract class can be used as a **type** | ✓ `Shape[] s = new Shape[10];` (the array, not Shape objects) |
        | An abstract method may be `static` | ✗ |
        """),
        compare(
            cmp("Ordinary class + abstract method", "bad", """
            class A {
              abstract void m();   // error: A must be abstract
            }
            """, run={"classes": "class A {\n  abstract void m();\n}", "main": ""}, expect="COMPILE_ERROR"),
            cmp("new on an abstract class", "bad", """
            abstract class A { }
            A x = new A();         // error
            """, run={"classes": "abstract class A { }", "main": "A x = new A();"}, expect="COMPILE_ERROR"))),

    slide("The Number class",
        md("""
        `Number` is an **abstract class**, the parent of `Integer`, `Double`, `Long`, `BigInteger`, `BigDecimal`, …
        It has the abstract methods `intValue()`, `longValue()`, `doubleValue()`, `floatValue()`.
        """),
        code("""
        Number[] nums = { 5, 2.5, new BigInteger("100") };
        double total = 0;
        for (Number n : nums)
          total += n.doubleValue();     // each child has its own version
        System.out.println(total);
        """, out="107.5", run={"imports": "import java.math.BigInteger;", "main": 'Number[] nums = { 5, 2.5, new BigInteger("100") };\ndouble total = 0;\nfor (Number n : nums)\n  total += n.doubleValue();\nSystem.out.println(total);'}),
        trap("""
        `Number n = 7; Double d = (Double) n;` → compiles, but the real object is an `Integer`, so at runtime: **`ClassCastException`**. Want the number? Use `n.doubleValue()`.
        """)),

    slide("Calendar and GregorianCalendar",
        code("""
        Calendar c = new GregorianCalendar(2026, 11, 4);   // months start at 0 → 11 = December
        System.out.println(c.get(Calendar.YEAR));
        System.out.println(c.get(Calendar.MONTH));
        System.out.println(c.get(Calendar.DAY_OF_MONTH));
        System.out.println(c.get(Calendar.DAY_OF_WEEK));     // 1 = Sunday, ..., 7 = Saturday
        c.add(Calendar.DAY_OF_MONTH, 30);
        System.out.println(c.get(Calendar.MONTH) + " " + c.get(Calendar.DAY_OF_MONTH));
        """, out="""
        2026
        11
        4
        6
        0 3
        """, run={"imports": "import java.util.*;", "main": "Calendar c = new GregorianCalendar(2026, 11, 4);\nSystem.out.println(c.get(Calendar.YEAR));\nSystem.out.println(c.get(Calendar.MONTH));\nSystem.out.println(c.get(Calendar.DAY_OF_MONTH));\nSystem.out.println(c.get(Calendar.DAY_OF_WEEK));\nc.add(Calendar.DAY_OF_MONTH, 30);\nSystem.out.println(c.get(Calendar.MONTH) + \" \" + c.get(Calendar.DAY_OF_MONTH));"}),
        tutor("""
        `Calendar` is an **abstract class**, and `GregorianCalendar` is its concrete child. A real example of the Chapter 13 pattern.
        December 4, 2026 is a **Friday** (6). Add 30 days → January 3, 2027, and the month is `0`.
        """),
        trap("`MONTH` starts at **0** (January = 0, December = 11), but `DAY_OF_MONTH` starts at **1**.")),

    section("Interfaces", "A \"what it can do\" contract that can be attached to any class."),

    slide("Writing and using an interface",
        code(FLY + """

Object[] things = { new Bird(), new Plane(), new Animal() };
for (Object o : things)
  if (o instanceof Flyable)
    System.out.println(((Flyable) o).fly());
  else
    System.out.println("can't fly");""", out="""
        flap wings
        start the jet engines
        can't fly
        """, run={"classes": FLY, "main": 'Object[] things = { new Bird(), new Plane(), new Animal() };\nfor (Object o : things)\n  if (o instanceof Flyable)\n    System.out.println(((Flyable) o).fly());\n  else\n    System.out.println("can\'t fly");'}),
        tutor("""
        `Bird` and `Plane` aren't related at all, but both **can fly**. That's what an interface gives you: a shared ability for classes from different families.
        A class may `extends` **one** class, but `implements` **many** interfaces: `class Duck extends Animal implements Flyable, Swimmable`.
        """)),

    slide("What goes in an interface",
        md("""
        | What you write | What the compiler reads |
        |---|---|
        | `int MAX = 10;` | `public static final int MAX = 10;` (a constant) |
        | `void m();` | `public abstract void m();` |
        | `default void n() { ... }` | a method **with a body**, may be overridden (Java 8+) |
        | `static void s() { ... }` | a static method, called as `InterfaceName.s()` |
        """),
        code("""
        interface Greeter {
          String name();
          default String hello() { return "Hello, " + name(); }
        }
        class Bob implements Greeter {
          public String name() { return "Bob"; }
        }

        System.out.println(new Bob().hello());
        """, out="Hello, Bob", run={"classes": 'interface Greeter {\n  String name();\n  default String hello() { return "Hello, " + name(); }\n}\nclass Bob implements Greeter {\n  public String name() { return "Bob"; }\n}',
                                    "main": "System.out.println(new Bob().hello());"}),
        compare(
            cmp("Forgot public", "bad", """
            interface I { void m(); }
            class A implements I {
              void m() { }   // default < public → error
            }
            """, run={"classes": "interface I { void m(); }\nclass A implements I {\n  void m() { }\n}", "main": ""}, expect="COMPILE_ERROR"),
            cmp("With public", "good", """
            interface I { void m(); }
            class A implements I {
              public void m() { }
            }
            """, run={"classes": "interface I { void m(); }\nclass A implements I {\n  public void m() { }\n}", "main": 'new A().m();\nSystem.out.println("ok");'}, expect="ok\n")),
        trap("Interface methods are automatically **`public`**. The implementing class **must** write `public`, otherwise access gets narrower → compile error.")),

    slide("The Comparable interface",
        code(STUDENT + """

Student[] s = { new Student("Bob", 3.2), new Student("Sara", 3.8), new Student("Andy", 2.9) };
Arrays.sort(s);                        // sorts using our compareTo
System.out.println(Arrays.toString(s));
System.out.println(s[0].compareTo(s[2]));""", out="""
        [Andy(2.9), Bob(3.2), Sara(3.8)]
        -1
        """, run={"imports": "import java.util.Arrays;", "classes": STUDENT,
                  "main": 'Student[] s = { new Student("Bob", 3.2), new Student("Sara", 3.8), new Student("Andy", 2.9) };\nArrays.sort(s);\nSystem.out.println(Arrays.toString(s));\nSystem.out.println(s[0].compareTo(s[2]));'}),
        md("""
        `x.compareTo(y)` → **negative** if `x` is smaller, **0** if equal, **positive** if bigger.
        """),
        trap("""
        `Arrays.sort` and `Collections.sort` need elements that **`implements Comparable`**. If not → **`ClassCastException`** at runtime.
        """)),

    slide("Built-in compareTo",
        code("""
        System.out.println("apple".compareTo("jelly"));  // 'a' - 'j'
        System.out.println("abc".compareTo("abcde"));    // length 3 - 5
        System.out.println(Integer.valueOf(7).compareTo(3));
        System.out.println(Double.valueOf(2.5).compareTo(2.5));
        """, out="""
        -9
        -2
        1
        0
        """, run=True),
        tutor("""
        `String`, `Integer`, `Double`, `Character`, `BigInteger`, `Date`… all of them already `implements Comparable`.
        `String.compareTo` gives the **difference of the first letters that differ**. If one is a prefix of the other, the difference of the **lengths**.
        """)),

    slide("Cloneable: shallow vs deep copy",
        compare(
            cmp("Shallow: the array is shared", "bad", CLASS_SHALLOW + "\n\n" + CLONE_MAIN, out="false\ntrue\n0",
                run={"classes": CLASS_SHALLOW, "main": CLONE_MAIN}),
            cmp("Deep: the array is copied too", "good", CLASS_DEEP + "\n\n" + CLONE_MAIN, out="false\nfalse\n80",
                run={"classes": CLASS_DEEP, "main": CLONE_MAIN})),
        tutor("""
        `super.clone()` copies the fields **as they are**. An `int` field gets its value copied, but for an array/object field only the **address** is copied → `a` and `b` hold the **same** array. That's a **shallow copy**.
        **Deep copy** = the object fields are cloned too.
        """),
        trap("""
        `Cloneable` is a **marker interface**: it's empty, just a tag. Forgot `implements Cloneable`? `super.clone()` throws **`CloneNotSupportedException`**.
        """)),

    slide("Interface or abstract class?",
        md("""
        | | Abstract class | Interface |
        |---|---|---|
        | Fields | anything | only `public static final` |
        | Constructors | **yes** | **no** |
        | Methods | anything (abstract or concrete) | abstract, `default`, `static` |
        | Inherited | only **one** (`extends`) | **many** (`implements A, B`) |
        | Relationship | **strong is-a**: "a Circle **is a** Shape" | **is-kind-of / can**: "a Bird **can** fly" |
        """),
        tutor("""
        A simple rule of thumb: a clear family relationship (parent-child) → **abstract class**. A trait or ability that can be attached to anyone → **interface**.
        An interface can also `extends` other interfaces, **more than one** even: `interface C extends A, B`.
        """),
        trap("""
        Two interfaces with a **constant** of the same name, or a **default method** with the same header → a class implementing both must override it to make it clear (otherwise, compile error).
        """)),

    slide("Problem: a Rational class",
        md("**The task:** make a fraction that is always **reduced** (using the gcd), can be added, and can be compared."),
        code(RATIONAL + """

Rational x = new Rational(1, 2), y = new Rational(1, 3);
System.out.println(x.add(y));
System.out.println(new Rational(4, -6));
System.out.println(x.compareTo(y));
System.out.println(new Rational(2, 4).add(new Rational(1, 2)));""", out="""
        5/6
        -2/3
        1
        1
        """, run={"classes": RATIONAL, "main": "Rational x = new Rational(1, 2), y = new Rational(1, 3);\nSystem.out.println(x.add(y));\nSystem.out.println(new Rational(4, -6));\nSystem.out.println(x.compareTo(y));\nSystem.out.println(new Rational(2, 4).add(new Rational(1, 2)));"}),
        tutor("""
        The constructor reduces right away: `4/-6` → divide by the gcd 2 → move the minus sign to the top → `-2/3`.
        The object is **immutable** (no setters), and `add` makes a **new** object. Just like `BigInteger` in Chapter 10.
        """)),

    slide("Class design guidelines",
        md("""
        | Principle | Meaning |
        |---|---|
        | **Cohesion** | one class = one thing. `Student` doesn't handle teachers' salaries |
        | **Consistency** | uniform names and style, give a no-arg constructor when it makes sense |
        | **Encapsulation** | `private` fields, access through getters/setters |
        | **Clarity** | methods whose purpose is easy to guess, not depending on call order |
        | **Completeness** | provide the methods users would reasonably need |
        | **Instance vs static** | data that differs per object → instance. Shared data → `static` |
        | **Inheritance vs composition** | is-a → `extends`, has-a → a field |
        """),
        compare(
            cmp("Bad design", "bad", """
            class Account {
              public double balance;          // anyone can change it
              public static String owner;     // every account has the same owner?!
            }
            """),
            cmp("Better", "good", """
            class Account {
              private double balance;
              private String owner;
              public double getBalance() { return balance; }
              public void deposit(double x) { if (x > 0) balance += x; }
            }
            """))),

    slide("Check yourself",
        quiz("Which one **compiles**?",
             ["`class A { abstract void m(); }`", "`abstract class A { abstract void m() { } }`",
              "`abstract class A { abstract void m(); }`", "`abstract class A { void m(); }`"], 2, """
        An abstract method must be in an abstract class **and** have no body. An ordinary (non-abstract) method must have a body.
        """),
        quiz("The output?", ["`7.0`", "`7`", "compile error", "`ClassCastException` at runtime"], 3, """
        `7` is autoboxed into an **`Integer`**. The cast `Number` → `Double` compiles (Double is a subclass of Number), but the real object is an Integer → an error at runtime.
        """, code="""
        Number n = 7;
        Double d = (Double) n;
        System.out.println(d);
        """, run=True, expect="EXC:ClassCastException"),
        quiz("The output?", ["`9`", "`1`", "`0`", "compile error"], 1, """
        `clone()` on an array makes a **new** array. `b[0] = 9` doesn't change `a`.
        """, code="""
        int[] a = {1, 2};
        int[] b = a.clone();
        b[0] = 9;
        System.out.println(a[0]);
        """, run=True, expect="1\n"),
        quiz("In `interface I { int X = 5; }`, `X` is…", ["an ordinary instance variable", "`private static`", "`public static final`", "`public abstract`"], 2, """
        Every field in an interface is automatically **`public static final`** = a constant. `I.X = 6;` → compile error.
        """),
        quiz("Pick **all** the true ones.",
             ["An abstract class may have constructors", "An interface may have constructors",
              "One class may implement many interfaces", "An abstract class can be `new`-ed if it has no abstract methods"], [0, 2], """
        An interface **has no** constructors. An abstract class **still can't** be `new`-ed, even with no abstract methods in it.
        """)),
]
