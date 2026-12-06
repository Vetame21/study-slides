r"""Chapter 11 · Inheritance and Polymorphism, as a tutor-style deck (English twin of decks/ch11.py). Built by make_learn.py."""
from blocks import *  # noqa: F401,F403

CHAPTER = 11
TITLE = "Inheritance and Polymorphism"
SUB = "One class hands its contents down to another, and one variable can hold many forms"

GEO = """class Shape {
  private String color = "white";
  public String getColor() { return color; }
  public void setColor(String c) { color = c; }
}

class Circle extends Shape {          // a Circle IS A Shape
  private double radius;
  public Circle(double r) { radius = r; }
  public double getArea() { return Math.PI * radius * radius; }
}"""

CHAIN = """class Vehicle {
  public Vehicle() { System.out.println("1. Vehicle"); }
}
class Car extends Vehicle {
  public Car() { this("2. Car (String version)"); System.out.println("3. Car"); }
  public Car(String s) { System.out.println(s); }
}
class Taxi extends Car {
  public Taxi() { System.out.println("4. Taxi"); }
}"""

ANIMAL = """class Animal {
  public String sound() { return "..."; }
  public void speak() { System.out.println(sound()); }
}
class Cat extends Animal {
  @Override public String sound() { return "Meow"; }
}
class Dog extends Animal {
  @Override public String sound() { return "Woof"; }
}"""

SLIDES = [
    section("Inheritance and Polymorphism", "Build a new class from one that already exists, and let one variable hold objects of **many forms**."),

    slide("The opening problem",
        md("You have `Circle` and `Rectangle`. Both have `color`, `filled`, and their getters and setters. The code is **copy-pasted** twice."),
        compare(
            cmp("Copy-paste in every class", "bad", """
            class Circle {
              private String color; private boolean filled;
              public String getColor() { ... }   // exactly the same
              ...
            }
            class Rectangle {
              private String color; private boolean filled;
              public String getColor() { ... }   // exactly the same
              ...
            }
            """),
            cmp("Write once, inherit", "good", """
            class Shape {
              private String color; private boolean filled;
              public String getColor() { ... }
            }
            class Circle extends Shape { ... }
            class Rectangle extends Shape { ... }
            """)),
        tutor("The shared parts go in the **superclass**, once. `Circle` and `Rectangle` just **`extends`** it and add what is special to them.")),

    slide("Goals for this chapter",
        goals("Make a **subclass** with `extends` and `super`",
              "Trace **constructor chaining**",
              "Tell **overriding** from **overloading**",
              "Explain **polymorphism** and **dynamic binding**",
              "**Cast** objects + `instanceof`, write a correct `equals`",
              "Use **`ArrayList`** without falling for the `remove` trap",
              "Use `protected` and `final`"),
        tutor("This chapter gives **lots of output questions** in the mocks: I-7, I-10, I-11, I-35, I-38. Focus on tracing.")),

    section("Superclass, subclass, and super", "The **is-a** relationship: a subclass **is a** superclass, plus extras."),

    slide("Inheriting from a class",
        code(GEO + """

Circle c = new Circle(2);
c.setColor("red");                     // method inherited from Shape
System.out.println(c.getColor());
System.out.printf("%.2f%n", c.getArea());   // Circle's own method""", out="""
        red
        12.57
        """, run={"classes": GEO, "main": 'Circle c = new Circle(2);\nc.setColor("red");\nSystem.out.println(c.getColor());\nSystem.out.printf("%.2f%n", c.getArea());'}),
        cards(("Superclass", "`Shape`: the parent class, holds what is general"),
              ("Subclass", "`Circle`: the child class, more **specific**"),
              ("`extends`", "the keyword for inheriting"),
              ("is-a", "a Circle **is a** Shape → inheritance fits"))),

    slide("Inheritance rules",
        md("""
        | Rule | Meaning |
        |---|---|
        | A subclass is **not** a smaller part of the superclass | it usually has **more** in it |
        | The superclass's `private` fields | **are inherited**, but can't be reached directly → use getters/setters |
        | Only **one** `extends` | Java has no *multiple inheritance* of classes (many interfaces are fine, Chapter 13) |
        | It must really be **is-a** | `Apple extends Fruit` ✓, `Person extends Head` ✗ (that's has-a) |
        """),
        trap("""
        Inside `Circle`, writing `color = "blue";` → **compile error**, because `color` is `private` to `Shape`. It has to be `setColor("blue")`.
        """)),

    slide("Constructors are not inherited",
        md("""
        Methods are inherited, but **constructors are not**. A subclass constructor **always** calls a superclass constructor first:
        - with a `super(...)` you write yourself, **or**
        - if you write nothing, Java quietly inserts **`super();`** as the first line.
        """),
        code("""
        public Circle(double r, String color) {
          super();            // must be the FIRST line (if written)
          this.radius = r;
          setColor(color);
        }
        """),
        trap("`super(...)` or `this(...)` must be the **first statement** in the constructor. Put it on the second line → compile error.")),

    slide("Constructor chaining",
        trace("""
        new Taxi();
        """, [
            (1, [["called", "Taxi()"]], "", "`Taxi()` doesn't write `super`, so Java inserts `super()` → jumps to `Car()` first."),
            (1, [["called", "Car() → this(\"2. ...\")"]], "", "`Car()` calls `this(...)`, the `Car(String)` constructor."),
            (1, [["called", "Car(String) → super()"]], "", "`Car(String)` also gets an inserted `super()` → jumps to `Vehicle()`."),
            (1, [["called", "Vehicle()"]], "1. Vehicle\n", "The one at the top runs **first**."),
            (1, [["called", "Car(String)"]], "1. Vehicle\n2. Car (String version)\n", "Back in `Car(String)`, it prints its argument."),
            (1, [["called", "Car()"]], "1. Vehicle\n2. Car (String version)\n3. Car\n", "Back in `Car()`, it goes on after `this(...)`."),
            (1, [["called", "Taxi()"]], "1. Vehicle\n2. Car (String version)\n3. Car\n4. Taxi\n", "Last, the body of `Taxi()` itself."),
        ], {"classes": CHAIN, "main": "new Taxi();"}, title="new Taxi()"),
        code(CHAIN, label="The classes"),
        tutor("The order is always **top to bottom**: grandparent, then parent, then child. Like building a house: foundation first, roof last.")),

    slide("A superclass with no no-arg constructor",
        compare(
            cmp("Compile error", "bad", """
            class Fruit {
              public Fruit(String name) { }
            }
            class Apple extends Fruit { }
            // Java inserts Apple() { super(); }
            // but Fruit() doesn't exist!
            """, run={"classes": "class Fruit {\n  public Fruit(String name) { }\n}\nclass Apple extends Fruit { }", "main": ""}, expect="COMPILE_ERROR"),
            cmp("Correct", "good", """
            class Fruit {
              public Fruit(String name) { }
            }
            class Apple extends Fruit {
              public Apple() { super("apple"); }
            }
            """, run={"classes": 'class Fruit {\n  public Fruit(String name) { }\n}\nclass Apple extends Fruit {\n  public Apple() { super("apple"); }\n}', "main": 'new Apple();\nSystem.out.println("ok");'}, expect="ok\n")),
        trap("""
        As soon as you write a constructor **with parameters**, Java **no longer makes** the empty one for you. A subclass that quietly calls `super()` then fails to compile.
        **Tip:** if a class is meant to be extended, give it a no-arg constructor.
        """)),

    section("Overriding and overloading", "Same method name, different behavior."),

    slide("Overriding a method",
        md("""
        **Override** = a subclass rewrites an inherited method with **exactly the same header** (name, parameters, return type) so it behaves differently.
        """),
        code(ANIMAL + """

new Cat().speak();
new Animal().speak();""", out="""
        Meow
        ...
        """, run={"classes": ANIMAL, "main": "new Cat().speak();\nnew Animal().speak();"}),
        tutor("""
        `@Override` is **optional**, but use it: if you mistype the header, the compiler complains right away.
        Want to call the parent's version from inside the subclass? Use `super.sound()`.
        """)),

    slide("Not everything can be overridden",
        md("""
        | Method | Can it be overridden? |
        |---|---|
        | ordinary `public` / `protected` / default | ✓ |
        | `private` | ✗ invisible in the subclass, so you just make a new method |
        | `static` | ✗ only **hidden**, no dynamic binding |
        | `final` | ✗ compile error |
        """),
        code("""
        class A {
          static String who() { return "A"; }
          String me() { return "A"; }
        }
        class B extends A {
          static String who() { return "B"; }   // hiding, not overriding
          String me() { return "B"; }           // overriding
        }

        A x = new B();
        System.out.println(x.who() + " " + x.me());
        """, out="A B", run={"classes": 'class A {\n  static String who() { return "A"; }\n  String me() { return "A"; }\n}\nclass B extends A {\n  static String who() { return "B"; }\n  String me() { return "B"; }\n}',
                             "main": 'A x = new B();\nSystem.out.println(x.who() + " " + x.me());'}),
        trap("A `static` method follows the **variable's type** (`A`), not the real object. An ordinary method follows the **real object** (`B`).")),

    slide("Override or overload?",
        compare(
            cmp("Override: same header", "good", """
            class A { void p(double i) { System.out.println(i * 2); } }
            class B extends A { void p(double i) { System.out.println(i); } }

            B b = new B();
            b.p(10);
            b.p(10.0);
            """, out="10.0\n10.0", run={"classes": "class A { void p(double i) { System.out.println(i * 2); } }\nclass B extends A { void p(double i) { System.out.println(i); } }",
                                        "main": "B b = new B();\nb.p(10);\nb.p(10.0);"}),
            cmp("Overload: different parameters", "good", """
            class A { void p(double i) { System.out.println(i * 2); } }
            class B extends A { void p(int i) { System.out.println(i); } }

            B b = new B();
            b.p(10);
            b.p(10.0);
            """, out="10\n20.0", run={"classes": "class A { void p(double i) { System.out.println(i * 2); } }\nclass B extends A { void p(int i) { System.out.println(i); } }",
                                      "main": "B b = new B();\nb.p(10);\nb.p(10.0);"})),
        md("""
        | | Overriding | Overloading |
        |---|---|---|
        | Where | subclass vs superclass | the same class **or** a subclass |
        | Parameters | **same** | **different** |
        | Return type | same (or a subtype) | anything |
        | Chosen when | **runtime** (the real object) | **compile time** (argument types) |
        """),
        tutor("Left: `B` has only **one** `p`, which replaces `A`'s, so both calls print the value as is. Right: `B` has **two** `p`s. `10` matches `p(int)`, `10.0` only matches the `p(double)` inherited from `A` → times 2.")),

    slide("The Object class and toString",
        md("""
        Every Java class **quietly `extends Object`**. So every object has `toString()`, `equals()`, `hashCode()`.
        The built-in `toString()` prints the class name + `@` + a hex number, e.g. `Circle@15db9742`. You usually override it.
        """),
        code("""
        class Point {
          int x, y;
          Point(int x, int y) { this.x = x; this.y = y; }
          @Override public String toString() { return "(" + x + ", " + y + ")"; }
        }

        Point p = new Point(3, 4);
        System.out.println(p);              // println calls toString()
        System.out.println("Point " + p);   // + calls toString() too
        """, out="""
        (3, 4)
        Point (3, 4)
        """, run={"classes": 'class Point {\n  int x, y;\n  Point(int x, int y) { this.x = x; this.y = y; }\n  @Override public String toString() { return "(" + x + ", " + y + ")"; }\n}',
                  "main": 'Point p = new Point(3, 4);\nSystem.out.println(p);\nSystem.out.println("Point " + p);'})),

    section("Polymorphism", "One supertype variable can hold an object of any subtype."),

    slide("Supertype variable, subtype object",
        code(ANIMAL + """

Animal[] zoo = { new Animal(), new Cat(), new Dog() };
for (Animal a : zoo)
  a.speak();""", out="""
        ...
        Meow
        Woof
        """, run={"classes": ANIMAL, "main": "Animal[] zoo = { new Animal(), new Cat(), new Dog() };\nfor (Animal a : zoo)\n  a.speak();"}),
        tutor("""
        **Polymorphism** = "many forms". A variable of type `Animal` may point to a `Cat` or a `Dog`, because a cat **is an** animal.
        The other way round is **not** allowed: `Cat c = new Animal();` → compile error. Not every animal is a cat.
        """)),

    slide("Dynamic binding: which method runs?",
        md("""
        When `a.speak()` calls `sound()`, Java looks for `sound()` starting at the **class of the real object**, then climbs up until it finds one.
        """),
        flow("The real object is a `Cat` → does `Cat` have `sound()`? **Yes** → use it → `\"Meow\"`",
             "The real object is an `Animal` → does `Animal` have `sound()`? **Yes** → `\"...\"`",
             "If that class doesn't have it, go up to its superclass, all the way to `Object`"),
        trap("""
        This is exactly mock **I-11** and **I-35**: a method called **from inside the superclass** (even from its constructor!) still uses the **real object's** version.
        """)),

    slide("Two moments: matching and binding",
        md("""
        | Moment | When | What is checked |
        |---|---|---|
        | **Matching** | compile time | does the **variable's type** have that method? |
        | **Binding** | runtime | the method version of the **real object** |
        """),
        compare(
            cmp("Compile error", "bad", """
            Object o = "Java";
            System.out.println(o.length());
            // the variable's type is Object,
            // and Object has no length()
            """, run={"main": 'Object o = "Java";\nSystem.out.println(o.length());'}, expect="COMPILE_ERROR"),
            cmp("Correct", "good", """
            Object o = "Java";
            System.out.println(o.toString());
            // Object has toString() → it compiles,
            // and String's version runs
            """, out="Java", run={"main": 'Object o = "Java";\nSystem.out.println(o.toString());'})),
        tutor("The compiler only sees the **label on the variable**. What's really inside is only known when the program runs.")),

    section("Casting and equals", "Going down from a supertype to a subtype, and comparing objects' contents."),

    slide("Casting objects",
        md("""
        - **Upcasting** (subtype → supertype): automatic. `Object o = new Cat();`
        - **Downcasting** (supertype → subtype): must be **written**. `Cat c = (Cat) o;`
        """),
        code("""
        Object o = "Java";
        String s = (String) o;          // safe: it really is a String
        System.out.println(s.length());
        Integer n = (Integer) o;        // compiles, fails when run
        """, out="""
        4
        Exception in thread "main" java.lang.ClassCastException: class java.lang.String cannot be cast to class java.lang.Integer
        """, run={"main": 'Object o = "Java";\nString s = (String) o;\nSystem.out.println(s.length());\nInteger n = (Integer) o;'}, expect="EXC:ClassCastException"),
        trap("A cast to the **wrong type** still compiles, but when it runs → **`ClassCastException`**. Mock 11-23 asks this.")),

    slide("Ask first: instanceof",
        code("""
        Object[] things = { "hello", 42, 3.5 };
        for (Object x : things) {
          if (x instanceof String)
            System.out.println("String of length " + ((String) x).length());
          else if (x instanceof Integer)
            System.out.println("Integer, times 2 = " + ((Integer) x * 2));
          else
            System.out.println("other: " + x);
        }
        """, out="""
        String of length 5
        Integer, times 2 = 84
        other: 3.5
        """, run=True),
        md("""
        `x instanceof T` = `true` if the object in `x` is **a T or a subclass of it**. Mock **I-10** example:

        | classes | `h3 instanceof H1` |
        |---|---|
        | `H3 extends H2`, `H2 extends H1` | **true** (a grandchild counts too) |
        | `H4 extends H1`, asked `h4 instanceof H2` | **false** (a sibling, not a descendant) |
        """),
        tutor("Always check `instanceof` before a downcast. That way a `ClassCastException` can never happen.")),

    slide("The equals method",
        compare(
            cmp("Overload, not override!", "bad", """
            class P {
              int x; P(int x) { this.x = x; }
              public boolean equals(P o) { return x == o.x; }
            }
            Object a = new P(1), b = new P(1);
            System.out.println(a.equals(b));
            """, out="false", run={"classes": "class P {\n  int x; P(int x) { this.x = x; }\n  public boolean equals(P o) { return x == o.x; }\n}",
                                  "main": "Object a = new P(1), b = new P(1);\nSystem.out.println(a.equals(b));"}),
            cmp("The right override", "good", """
            class P {
              int x; P(int x) { this.x = x; }
              @Override public boolean equals(Object o) {
                return o instanceof P && x == ((P) o).x;
              }
            }
            Object a = new P(1), b = new P(1);
            System.out.println(a.equals(b));
            """, out="true", run={"classes": "class P {\n  int x; P(int x) { this.x = x; }\n  @Override public boolean equals(Object o) {\n    return o instanceof P && x == ((P) o).x;\n  }\n}",
                                 "main": "Object a = new P(1), b = new P(1);\nSystem.out.println(a.equals(b));"})),
        trap("""
        The parameter of `equals` must be **`Object`**. Written as `equals(P o)`, it's an **overload**. A variable of type `Object` still calls the built-in `equals`, which compares **addresses** → `false`.
        """)),

    section("ArrayList", "An array that grows and shrinks by itself."),

    slide("Array or ArrayList?",
        md("""
        | To do | Array | `ArrayList<E>` |
        |---|---|---|
        | Create | `String[] a = new String[10];` | `ArrayList<String> a = new ArrayList<>();` |
        | Get | `a[i]` | `a.get(i)` |
        | Replace | `a[i] = x;` | `a.set(i, x);` |
        | Size | `a.length` | `a.size()` |
        | Add | ✗ fixed size | `a.add(x)`, `a.add(i, x)` |
        | Remove | ✗ | `a.remove(i)`, `a.remove(x)` |
        | Search | your own loop | `a.contains(x)`, `a.indexOf(x)` |
        """),
        trap("An `ArrayList` can only hold **objects**: `ArrayList<int>` ✗, `ArrayList<Integer>` ✓ (remember the wrappers from Chapter 10).")),

    slide("Tracing an ArrayList",
        trace("""
        ArrayList<String> cities = new ArrayList<>();
        cities.add("Beijing");
        cities.add("Singapore");
        cities.add(0, "Jakarta");
        cities.remove("Singapore");
        cities.set(1, "Guangzhou");
        System.out.println(cities + " " + cities.size());
        """, [
            (1, [["cities", "[]"]], "", "An empty list."),
            (2, [["cities", "[Beijing]"]], "", "`add` appends at the end."),
            (3, [["cities", "[Beijing, Singapore]"]], "", ""),
            (4, [["cities", "[Jakarta, Beijing, Singapore]"]], "", "`add(0, …)` inserts at the front, the rest shift right."),
            (5, [["cities", "[Jakarta, Beijing]"]], "", "`remove(Object)` removes the element **equal to** that value."),
            (6, [["cities", "[Jakarta, Guangzhou]"]], "", "`set(1, …)` replaces the element at index 1."),
            (7, [["cities", "[Jakarta, Guangzhou]"]], "[Jakarta, Guangzhou] 2\n", "ArrayList's `toString` prints with square brackets."),
        ], {"imports": "import java.util.ArrayList;", "main": 'ArrayList<String> cities = new ArrayList<>();\ncities.add("Beijing");\ncities.add("Singapore");\ncities.add(0, "Jakarta");\n'
                                                     'cities.remove("Singapore");\ncities.set(1, "Guangzhou");\nSystem.out.println(cities + " " + cities.size());'})),

    slide("remove(int) vs remove(Object)",
        code("""
        ArrayList<Integer> a = new ArrayList<>(Arrays.asList(10, 20, 30));
        a.remove(1);                     // int -> removes INDEX 1
        System.out.println(a);
        a.remove(Integer.valueOf(10));   // Object -> removes the VALUE 10
        System.out.println(a);
        """, out="""
        [10, 30]
        [30]
        """, run={"imports": "import java.util.*;", "main": "ArrayList<Integer> a = new ArrayList<>(Arrays.asList(10, 20, 30));\na.remove(1);\nSystem.out.println(a);\na.remove(Integer.valueOf(10));\nSystem.out.println(a);"}),
        trap("""
        On an `Integer` list, `remove(1)` is an **index**, not the number 1. To remove the value, wrap it first: `remove(Integer.valueOf(1))`.
        Mock 11-39/40: `x.remove(1)` on `[Beijing, Singapore]` → becomes `[Beijing]`. `x.remove(2)` → **`IndexOutOfBoundsException`**.
        """)),

    slide("Careful: removing inside a loop",
        compare(
            cmp("Skips one", "bad", """
            ArrayList<Integer> a = new ArrayList<>(Arrays.asList(1, 2, 2, 3));
            for (int i = 0; i < a.size(); i++)
              if (a.get(i) == 2) a.remove(i);
            System.out.println(a);
            """, out="[1, 2, 3]", run={"imports": "import java.util.*;", "main": "ArrayList<Integer> a = new ArrayList<>(Arrays.asList(1, 2, 2, 3));\nfor (int i = 0; i < a.size(); i++)\n  if (a.get(i) == 2) a.remove(i);\nSystem.out.println(a);"}),
            cmp("Loop from the back", "good", """
            ArrayList<Integer> a = new ArrayList<>(Arrays.asList(1, 2, 2, 3));
            for (int i = a.size() - 1; i >= 0; i--)
              if (a.get(i) == 2) a.remove(i);
            System.out.println(a);
            """, out="[1, 3]", run={"imports": "import java.util.*;", "main": "ArrayList<Integer> a = new ArrayList<>(Arrays.asList(1, 2, 2, 3));\nfor (int i = a.size() - 1; i >= 0; i--)\n  if (a.get(i) == 2) a.remove(i);\nSystem.out.println(a);"})),
        tutor("After `remove(1)`, the second 2 **shifts** to index 1. But `i` has already moved on to 2, so it gets skipped. Going from the back, only elements you've already checked shift.")),

    slide("Problem: distinct words",
        md("**The task:** from a sentence, take each word **only once**, in order of first appearance."),
        code("""
        String[] words = "to be or not to be".split(" ");
        ArrayList<String> distinct = new ArrayList<>();
        for (String w : words)
          if (!distinct.contains(w)) distinct.add(w);
        System.out.println(distinct + " " + distinct.size());
        """, out="[to, be, or, not] 4", run={"imports": "import java.util.ArrayList;", "main": 'String[] words = "to be or not to be".split(" ");\nArrayList<String> distinct = new ArrayList<>();\nfor (String w : words)\n  if (!distinct.contains(w)) distinct.add(w);\nSystem.out.println(distinct + " " + distinct.size());'}),
        tutor("`contains` uses `equals` inside, so it's safe for Strings.")),

    slide("Lists, arrays, and Collections",
        code("""
        Integer[] arr = {3, 1, 4, 1, 5};
        ArrayList<Integer> list = new ArrayList<>(Arrays.asList(arr));  // array -> list
        System.out.println(Collections.max(list) + " " + Collections.min(list));
        Collections.sort(list);
        System.out.println(list);
        Integer[] back = list.toArray(new Integer[0]);                  // list -> array
        System.out.println(back.length);
        """, out="""
        5 1
        [1, 1, 3, 4, 5]
        5
        """, run={"imports": "import java.util.*;", "main": "Integer[] arr = {3, 1, 4, 1, 5};\nArrayList<Integer> list = new ArrayList<>(Arrays.asList(arr));\nSystem.out.println(Collections.max(list) + \" \" + Collections.min(list));\nCollections.sort(list);\nSystem.out.println(list);\nInteger[] back = list.toArray(new Integer[0]);\nSystem.out.println(back.length);"}),
        trap("`Collections.max(c)` only takes a **collection** (a list). Give it an array `double[] c = {1, 2, 3}` → **compile error** (mock 11-54).")),

    slide("A stack from an ArrayList",
        code("""
        class MyStack {
          private ArrayList<Object> list = new ArrayList<>();   // has-a
          public boolean isEmpty() { return list.isEmpty(); }
          public void push(Object o) { list.add(o); }
          public Object pop() { return list.remove(list.size() - 1); }
          public Object peek() { return list.get(list.size() - 1); }
        }

        MyStack s = new MyStack();
        s.push("A"); s.push("B"); s.push("C");
        System.out.println(s.pop() + " " + s.peek());
        """, out="C B", run={"imports": "import java.util.ArrayList;", "classes": "class MyStack {\n  private ArrayList<Object> list = new ArrayList<>();\n  public boolean isEmpty() { return list.isEmpty(); }\n  public void push(Object o) { list.add(o); }\n  public Object pop() { return list.remove(list.size() - 1); }\n  public Object peek() { return list.get(list.size() - 1); }\n}",
                             "main": 'MyStack s = new MyStack();\ns.push("A"); s.push("B"); s.push("C");\nSystem.out.println(s.pop() + " " + s.peek());'}),
        tutor("""
        Why **not** `class MyStack extends ArrayList`? Because a stack **isn't** a list: with extends, anyone could `add(0, x)` into the middle of the stack. Use **has-a** (a field), so only the stack methods are visible.
        """)),

    section("protected and final", "Controlling who can see what, and what can't be changed."),

    slide("The protected modifier",
        md("""
        | Modifier | Same class | Same package | Subclass in another package | Anywhere |
        |---|---|---|---|---|
        | `public` | ✓ | ✓ | ✓ | ✓ |
        | `protected` | ✓ | ✓ | ✓ | ✗ |
        | *(default, nothing written)* | ✓ | ✓ | ✗ | ✗ |
        | `private` | ✓ | ✗ | ✗ | ✗ |
        """),
        trap("""
        Mock **I-37**: "classes in the same package may, other packages (subclasses included) may not" → **default** (no modifier).
        Mock **I-38**: a method in `B` can reach `j` (`protected`) from `A` plus its own `k`, `m`, but **not** `i` (`private` to `A`).
        """)),

    slide("A subclass can't narrow access",
        compare(
            cmp("public becomes default", "bad", """
            class A { public void m() { } }
            class B extends A {
              void m() { }   // narrower → error
            }
            """, run={"classes": "class A { public void m() { } }\nclass B extends A {\n  void m() { }\n}", "main": ""}, expect="COMPILE_ERROR"),
            cmp("protected becomes public", "good", """
            class A { protected void m() { } }
            class B extends A {
              public void m() { }   // widened: allowed
            }
            """, run={"classes": "class A { protected void m() { } }\nclass B extends A {\n  public void m() { }\n}", "main": 'new B().m();\nSystem.out.println("ok");'}, expect="ok\n")),
        tutor("From narrow to wide: `private` < default < `protected` < `public`. An override may be **the same or wider**, never narrower.")),

    slide("The final modifier",
        md("""
        | `final` on… | Meaning |
        |---|---|
        | a class | **can't be extended** (e.g. `String`, `Math`) |
        | a method | **can't be overridden** |
        | a variable | a **constant**, can't change once it has a value |
        """),
        compare(
            cmp("Extending a final class", "bad", """
            final class A { }
            class B extends A { }   // error
            """, run={"classes": "final class A { }\nclass B extends A { }", "main": ""}, expect="COMPILE_ERROR"),
            cmp("An ordinary class", "good", """
            class A { }
            class B extends A { }   // allowed
            """, run={"classes": "class A { }\nclass B extends A { }", "main": 'System.out.println(new B() instanceof A);'}, expect="true\n")),
        trap("Mock 11-63: a class that **can't** be extended → `final class A { }`. If its constructor is `private` too, the class practically can't be extended either (a subclass can't call `super()`).")),

    slide("Check yourself",
        quiz("What does `new C();` print?", ["`C`", "`A B C`", "`C B A`", "`A C`"], 1, """
        Constructor chaining runs from the **top**: `C()` → quietly `super()` → `B()` → `super()` → `A()`. `A` prints first, then `B`, then `C`.
        """, code="""
        class A { A() { System.out.print("A "); } }
        class B extends A { B() { System.out.print("B "); } }
        class C extends B { C() { System.out.print("C"); } }
        """, run={"classes": 'class A { A() { System.out.print("A "); } }\nclass B extends A { B() { System.out.print("B "); } }\nclass C extends B { C() { System.out.print("C"); } }', "main": "new C();"}, expect="A B C"),
        quiz("The output?", ["`10`", "`20`", "`30`", "`0`"], 2, """
        On `new Y()`, the `X()` constructor runs first and calls `set(10)`. Dynamic binding → `Y.set` runs, so `v = 3 * 10 = 30`. Then `print` prints 30.
        """, code="""
        class X {
          int v;
          X() { set(10); }
          void set(int i) { v = 2 * i; }
        }
        class Y extends X {
          @Override void set(int i) { v = 3 * i; }
        }
        System.out.println(new Y().v);
        """, run={"classes": "class X {\n  int v;\n  X() { set(10); }\n  void set(int i) { v = 2 * i; }\n}\nclass Y extends X {\n  @Override void set(int i) { v = 3 * i; }\n}", "main": "System.out.println(new Y().v);"}, expect="30\n"),
        quiz("`list` holds `[5, 6, 7]` (Integer). After `list.remove(1);` it is?", ["`[6, 7]`", "`[5, 7]`", "`[5, 6]`", "error"], 1, """
        `remove(1)` with an `int` argument = remove **index 1** = the number 6 → `[5, 7]`.
        """, code="""
        ArrayList<Integer> list = new ArrayList<>(Arrays.asList(5, 6, 7));
        list.remove(1);
        System.out.println(list);
        """, run={"imports": "import java.util.*;", "main": "ArrayList<Integer> list = new ArrayList<>(Arrays.asList(5, 6, 7));\nlist.remove(1);\nSystem.out.println(list);"}, expect="[5, 7]\n"),
        quiz("Which one is a **compile error**?",
             ["`Object o = new Cat();`", "`Animal a = new Cat();`", "`Cat c = new Animal();`", "`Animal a = (Animal) new Cat();`"], 2, """
        A subtype may go into a supertype variable (a cat **is an** animal), but not the other way round. `Cat c = new Animal();` → compile error.
        """),
        quiz("Pick **all** the true statements about overriding.",
             ["The method header must be the same", "A `private` method can be overridden", "A `static` method is overridden with dynamic binding",
              "An override may widen access"], [0, 3], """
        `private` is invisible, so it can't be overridden. `static` is only **hidden**, no dynamic binding. Access may get **wider**, never narrower.
        """)),
]
