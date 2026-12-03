"""Chapter 1 – Introduction to Computers, Programs, and Java (with Chapter 0). Source: the Java app's sections 0.1–1.8 (Liang),
in the chat's teaching style. Same format as ch09.py: tests are run in the JDK, quick checks are fill-ins."""

CHAPTER = ("Chapter 1 · Computers, Programs, and Java", "Bab 1 · Komputer, Program, dan Java")

WELCOME = 'public class Welcome {\n  public static void main(String[] args) {\n    System.out.println("Welcome to Java!");\n  }\n}\n'


def QC(q, accept, hint, a, code=None, test=None):
    d = dict(q=q, accept=accept, hint=hint, a=a)
    if code: d["code"] = code
    if test: d["test"] = test
    return d


SLIDES = [
    # 0.2
    dict(tag="WHAT", title=("0.2 Thinking in objects", "0.2 Mikir pake object"),
         body=("Java is object-oriented: everything you write lives inside a class.\n"
               "• class = the mold (blueprint): class Pizza { shape; topping; bake() }\n"
               "• object = one thing made from that mold: a durian pizza, a seafood pizza, a bacon pizza = 3 objects\n"
               "The 4 big ideas of OOP, each with its own win (Chapters 9–13 go deep):",
               "Java itu berorientasi object: semua yang lu tulis tinggal di dalem class.\n"
               "• class = cetakannya (blueprint): class Pizza { bentuk; topping; panggang() }\n"
               "• object = satu barang dari cetakan itu: pizza durian, pizza seafood, pizza bacon = 3 object\n"
               "4 ide besar OOP, masing-masing ada untungnya (dibahas dalem di Bab 9–13):"),
         code="""idea            win               meaning
inheritance     code reuse        a subclass gets its parent's fields and methods
encapsulation   modularity        data hidden behind methods, easy to maintain
polymorphism    extensibility     add features without touching old code
abstraction     real-world fit    the code looks like the problem it solves""",
         qc=QC(("Which OOP idea gives you code reuse (a subclass gets its parent's code for free)?",
                "Ide OOP mana yang ngasih code reuse (subclass dapet kode induknya gratis)?"),
               ["inheritance", "pewarisan"],
               ("Look at the table: which row says \"code reuse\"? It's about parents and children.",
                "Liat tabelnya: baris mana yang bilang \"code reuse\"? Ini soal induk sama anak."),
               ("Inheritance. A subclass takes the fields and methods of its superclass, so you write far less code.",
                "Inheritance. Subclass ngambil field sama method superclass-nya, jadi kode yang ditulis jauh lebih dikit."))),

    # 1.1
    dict(tag="WHAT", title=("1.1 Inside a computer", "1.1 Isi komputer"),
         body=("Hardware = the parts you can touch. Software = the instructions (programs).\n"
               "• CPU: the brain. It takes instructions from memory and runs them. Speed in hertz: 1 GHz = 1000 MHz.\n"
               "• memory (RAM): a row of bytes. A program and its data must be in memory to run. "
               "1 byte = 8 bits, the smallest unit. Memory is VOLATILE: power off → gone.\n"
               "• storage (disk, CD, USB): permanent.\n"
               "• monitor: resolution (pixels across × down, more = sharper), dot pitch (smaller = sharper).",
               "Hardware = bagian yang bisa dipegang. Software = instruksinya (program).\n"
               "• CPU: otaknya. Dia ngambil instruksi dari memori terus jalanin. Kecepatannya pake hertz: 1 GHz = 1000 MHz.\n"
               "• memori (RAM): deretan byte. Program sama datanya harus ada di memori biar bisa jalan. "
               "1 byte = 8 bit, satuan paling kecil. Memori itu VOLATILE: listrik mati → ilang.\n"
               "• storage (disk, CD, USB): permanen.\n"
               "• monitor: resolusi (piksel horizontal × vertikal, makin banyak makin tajem), dot pitch (makin kecil makin tajem)."),
         code="""'J'  →  one byte  →  0 1 0 0 1 0 1 0
                     └─ 8 bits ─┘

memory  = fast, temporary (volatile)
disk    = slower, permanent""",
         tests=[dict(main="System.out.println(Integer.toBinaryString('J'));", expect="1001010\n")],
         explain=("⚠️ Trap: \"main memory is permanent storage\" is FALSE. Disk, CD and USB are permanent.",
                  "⚠️ Jebakan: \"main memory itu penyimpanan permanen\" itu SALAH. Disk, CD sama USB yang permanen."),
         qc=QC(("Power goes off. Which one loses its contents: memory (RAM) or the disk?",
                "Listrik mati. Yang isinya ilang yang mana: memori (RAM) atau disk?"),
               (["memory", "ram", "main memory", "the memory"], ["memori", "ram", "memory", "main memory"]),
               ("One of them is called volatile. Which?", "Salah satunya disebut volatile. Yang mana?"),
               ("Memory (RAM). It's volatile. The disk is permanent storage.", "Memori (RAM). Dia volatile. Disk itu penyimpanan permanen."))),

    # 1.2
    dict(tag="WHAT", title=("1.2 Programming languages and translators", "1.2 Bahasa pemrograman sama penerjemahnya"),
         body=("The CPU only understands machine language (binary). Three levels:\n"
               "• machine language: 1101101010011010, the only thing the CPU runs directly\n"
               "• assembly: ADDF3 R1, R2, R3, turned into machine code by an ASSEMBLER\n"
               "• high-level: area = 5 * 5 * 3.1415; (Java, C++, Python…)\n"
               "High-level source code gets translated by:\n"
               "• an interpreter: one statement at a time, translate then run right away\n"
               "• a compiler: the whole program at once, into a file you run later\n"
               "The operating system (Windows, macOS, Linux) runs everything else. Java is a language, not an OS.",
               "CPU cuma ngerti bahasa mesin (biner). Ada tiga level:\n"
               "• bahasa mesin: 1101101010011010, satu-satunya yang langsung dijalanin CPU\n"
               "• assembly: ADDF3 R1, R2, R3, diubah ke kode mesin sama ASSEMBLER\n"
               "• high-level: area = 5 * 5 * 3.1415; (Java, C++, Python…)\n"
               "Source code high-level diterjemahin sama:\n"
               "• interpreter: satu statement satu-satu, terjemahin terus langsung jalan\n"
               "• compiler: seluruh program sekaligus, jadi file yang di-run belakangan\n"
               "Sistem operasi (Windows, macOS, Linux) yang ngejalanin semuanya. Java itu bahasa, bukan OS."),
         explain=("⚠️ Java uses BOTH: the compiler makes bytecode, then the JVM interprets it (1.6).",
                  "⚠️ Java make DUA-DUANYA: compiler bikin bytecode, terus JVM nge-interpret dia (1.6)."),
         qc=QC(("Which program translates assembly language into machine code?", "Program apa yang nerjemahin assembly ke kode mesin?"),
               (["assembler", "an assembler"], ["assembler"]),
               ("Not a compiler or an interpreter: it's named after the language it translates.",
                "Bukan compiler atau interpreter: namanya dari bahasa yang dia terjemahin."),
               ("An assembler.", "Assembler."))),

    # 1.3
    dict(tag="REMEMBER", title=("1.3 Java: history and traits", "1.3 Java: sejarah sama sifatnya"),
         body=("• made by James Gosling at Sun Microsystems, first named Oak, released May 20, 1995\n"
               "• HotJava was the first browser that ran Java\n"
               "• editions: Java SE (standard, this course), Java EE (enterprise, servers), Java ME (micro, small devices)\n"
               "Traits the exam lists: simple, object-oriented, distributed, interpreted, robust, secure, "
               "architecture-neutral, portable, high performance, multithreaded, dynamic.",
               "• dibikin James Gosling di Sun Microsystems, nama awalnya Oak, rilis 20 Mei 1995\n"
               "• HotJava itu browser pertama yang bisa jalanin Java\n"
               "• edisi: Java SE (standard, yang dipake di kuliah ini), Java EE (enterprise, server), Java ME (micro, perangkat kecil)\n"
               "Sifat yang sering keluar di ujian: simple, object-oriented, distributed, interpreted, robust, secure, "
               "architecture-neutral, portable, performance tinggi, multithreaded, dynamic."),
         code="""architecture-neutral / portable
   = \"write once, run anywhere\"
   the same bytecode runs on Windows, Mac, Linux… without recompiling""",
         qc=QC(("Who created Java?", "Siapa yang bikin Java?"),
               ["James Gosling", "Gosling"],
               ("He worked at Sun Microsystems. First name James…", "Dia kerja di Sun Microsystems. Nama depannya James…"),
               ("James Gosling, at Sun Microsystems. The language was first called Oak.",
                "James Gosling, di Sun Microsystems. Bahasanya awalnya dinamain Oak."))),

    # 1.4
    dict(tag="REMEMBER", title=("1.4 JLS, API, JDK, JRE, JVM, IDE", "1.4 JLS, API, JDK, JRE, JVM, IDE"),
         body=("Six names the exam loves to swap around. Match each with its definition.",
               "Enam nama yang suka dituker-tuker di ujian. Cocokin masing-masing sama definisinya."),
         code="""JLS   Java Language Specification  the technical definition: syntax and meaning
API   Application Program Interface predefined classes and interfaces (Scanner, Math…)
JDK   Java Development Kit         command-line tools to build programs: javac, java, javadoc
JRE   Java Runtime Environment     what you need to RUN Java: JVM + libraries
JVM   Java Virtual Machine         the program that runs bytecode, one per platform
IDE   Integrated Dev. Environment  edit + compile + debug in one window (VS Code, Eclipse, NetBeans)

JDK = JRE + development tools""",
         qc=QC(("\"Contains predefined classes and interfaces for developing Java programs.\" Which one?",
                "\"Berisi class dan interface siap pakai buat bikin program Java.\" Yang mana?"),
               ["API", "Application Program Interface", "Application Programming Interface"],
               ("It's the library you import from: Scanner, Math… Three letters.",
                "Itu library yang lu import: Scanner, Math… Tiga huruf."),
               ("API. The JLS is the language definition, the JDK is the tool set.",
                "API. JLS itu definisi bahasanya, JDK itu kumpulan tool-nya."))),

    # 1.5
    dict(tag="HOW", title=("1.5 Anatomy of a Java program", "1.5 Anatomi program Java"), practice="I-23, II-1",
         body=("• every program has at least one class. Class names start with an uppercase letter.\n"
               "• to run, the class needs EXACTLY this header: public static void main(String[] args). Running starts there.\n"
               "• a statement is one action and ends with ;  (headers, comments and } don't get one)\n"
               "• keywords (public, static, void, class, int…) are reserved and all lowercase\n"
               "• { } makes a block",
               "• tiap program punya minimal satu class. Nama class diawali huruf besar.\n"
               "• biar bisa jalan, class-nya butuh header PERSIS ini: public static void main(String[] args). Program mulai dari situ.\n"
               "• statement itu satu aksi dan diakhiri ;  (header, komentar sama } gak pake)\n"
               "• keyword (public, static, void, class, int…) itu dipesen dan huruf kecil semua\n"
               "• { } bikin blok"),
         code="""// This program prints Welcome to Java!       ← comment
public class Welcome {                        ← class block starts
  public static void main(String[] args) {   ← main method header
    System.out.println("Welcome to Java!");   ← statement, ends with ;
  }
}""",
         tests=[dict(full=WELCOME, name="Welcome", expect="Welcome to Java!\n"),
                dict(full=WELCOME.replace("String[]", "string[]"), name="Welcome", expect="COMPILE_ERROR"),
                dict(full=WELCOME.replace("static void", "static"), name="Welcome", expect="COMPILE_ERROR")],
         explain=("⚠️ Typical wrong headers: string (lowercase s), Main (capital M), missing void, missing static.",
                  "⚠️ Header salah yang sering muncul: string (s kecil), Main (M besar), gak ada void, gak ada static."),
         qc=QC(("Write the main method header exactly.", "Tulis header method main persis."),
               ["public static void main(String[] args)", "public static void main(String args[])", "public static void main(String[] args) {",
                "static public void main(String[] args)"],
               ("4 words before main: who can call it, no object needed, returns nothing… then the parameter: an array of Strings.",
                "4 kata sebelum main: siapa yang boleh manggil, gak butuh object, gak ngebalikin apa-apa… terus parameternya: array String."),
               ("public static void main(String[] args). Capital S in String, lowercase main.",
                "public static void main(String[] args). S besar di String, main huruf kecil."))),

    dict(tag="REMEMBER", title=("1.5 print, println and comments", "1.5 print, println sama komentar"),
         body=("• println prints, then moves to a new line. print stays on the same line.\n"
               "• \"…\" is a String. 'x' is ONE character.\n"
               "Comments: // line,  /* block */,  /** javadoc */.  -- and ** are not comments.",
               "• println nge-print, terus pindah baris. print tetep di baris yang sama.\n"
               "• \"…\" itu String. 'x' itu SATU karakter.\n"
               "Komentar: // satu baris,  /* blok */,  /** javadoc */.  -- sama ** bukan komentar."),
         tests=[dict(main='System.out.print("A");\nSystem.out.println("B");\nSystem.out.print("C");\nSystem.out.println();', expect="AB\nC\n")],
         qc=QC(("What does this print? (2 lines)", "Ini nge-print apa? (2 baris)"),
               ["12\n3"],
               ("print stays on the line, println ends it. After which number does the line break?",
                "print tetep di baris yang sama, println ngakhirin barisnya. Ganti barisnya abis angka berapa?"),
               ("12, then 3. \"1\" stays, \"2\" is printed with println so the line ends, then \"3\" starts the next line.",
                "12, terus 3. \"1\" tetep di baris, \"2\" pake println jadi barisnya selesai, terus \"3\" mulai di baris berikutnya."),
               code='System.out.print("1");\nSystem.out.println("2");\nSystem.out.print("3");',
               test=dict(main='System.out.print("1");\nSystem.out.println("2");\nSystem.out.print("3");\nSystem.out.println();'))),

    # 1.6
    dict(tag="HOW", title=("1.6 Compile, then run", "1.6 Compile, terus run"), practice="I-2, I-15, I-22, II-5",
         body=("1. write the source, save it as Welcome.java\n"
               "2. javac Welcome.java: the compiler checks it (syntax errors show up here) and makes bytecode, Welcome.class\n"
               "3. java Welcome: the JVM loads the bytecode and runs it. Class name only, no extension.\n"
               "The file name must match the public class name exactly (case-sensitive).",
               "1. tulis source-nya, simpen jadi Welcome.java\n"
               "2. javac Welcome.java: compiler ngecek (syntax error ketauan di sini) terus bikin bytecode, Welcome.class\n"
               "3. java Welcome: JVM nge-load bytecode-nya terus jalanin. Cuma nama class, tanpa ekstensi.\n"
               "Nama file harus persis sama kayak nama class public-nya (huruf besar/kecil ngaruh)."),
         code="""Welcome.java ──javac──→ Welcome.class ──java──→ JVM (Windows)
  (source)                (bytecode)              JVM (Mac)
                                                  JVM (Linux)

javac Welcome.java   ✅        javac Welcome        ❌ (needs .java)
java Welcome         ✅        java Welcome.class   ❌ (no extension)""",
         tests=[dict(full=WELCOME.replace("Welcome", "Test"), name="Main", expect="COMPILE_ERROR")],
         explain=("⚠️ public class Test must be saved in Test.java. Why bytecode? The SAME .class runs on every platform that has a JVM.",
                  "⚠️ public class Test harus disimpen di Test.java. Kenapa bytecode? File .class YANG SAMA bisa jalan di semua platform yang punya JVM."),
         qc=QC(("Welcome.class is ready. Type the command that runs it.", "Welcome.class udah jadi. Ketik command buat nge-run dia."),
               ["java Welcome"],
               ("javac compiles. Which command runs? And do you add .class?",
                "javac buat compile. Command buat run apa? Terus pake .class gak?"),
               ("java Welcome. Just the class name, no .java and no .class.", "java Welcome. Cuma nama class-nya, tanpa .java dan tanpa .class."))),

    # 1.7–1.8
    dict(tag="REMEMBER", title=("1.7–1.8 Style and the 3 kinds of errors", "1.7–1.8 Gaya nulis sama 3 jenis error"),
         body=("Good style (comments, clear names, 2-space indents, { at the end of the line) doesn't change what the program does, "
               "only how easy it is to read.\n"
               "Errors:\n"
               "• syntax (compile) error: the compiler refuses. Missing ;, missing \", Sytem.\n"
               "• runtime error: it compiles, then crashes while running. 1 / 0.\n"
               "• logic error: it runs fine but the answer is wrong. No message, so it's the hardest to find.",
               "Gaya yang bagus (komentar, nama jelas, indent 2 spasi, { di akhir baris) gak ngubah apa yang dikerjain program, "
               "cuma bikin gampang dibaca.\n"
               "Error:\n"
               "• syntax (compile) error: compiler-nya nolak. Lupa ;, lupa \", Sytem.\n"
               "• runtime error: bisa dikompilasi, terus crash pas jalan. 1 / 0.\n"
               "• logic error: jalan lancar tapi jawabannya salah. Gak ada pesan, jadi paling susah dicari."),
         code="""System.out.println("Welcome to Java);    // syntax: missing closing "
System.out.println(1 / 0);                 // runtime: ArithmeticException
System.out.println((9 / 5) * 35 + 32);     // logic: prints 67, should be 95
System.out.println((9.0 / 5) * 35 + 32);   // ✅ 95.0""",
         tests=[dict(main='System.out.println("Welcome to Java);', expect="COMPILE_ERROR"),
                dict(main="System.out.println(1 / 0);", expect="EXC:ArithmeticException"),
                dict(main="System.out.println((9 / 5) * 35 + 32);\nSystem.out.println((9.0 / 5) * 35 + 32);", expect="67\n95.0\n")],
         qc=QC(("A Fahrenheit program runs without any message but prints 67 instead of 95. Which kind of error?",
                "Program Fahrenheit jalan tanpa pesan apa-apa tapi nge-print 67, harusnya 95. Error jenis apa?"),
               (["logic", "logic error", "logical", "logical error"], ["logic", "logic error", "logika", "error logika"]),
               ("It compiled, and it didn't crash. So it's not syntax and not runtime…",
                "Bisa dikompilasi, dan gak crash. Jadi bukan syntax dan bukan runtime…"),
               ("A logic error. 9 / 5 is integer division = 1, so the formula is wrong but Java can't know that.",
                "Logic error. 9 / 5 itu pembagian int = 1, jadi rumusnya salah tapi Java gak mungkin tau."))),
]
