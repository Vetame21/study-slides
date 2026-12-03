"""Chapter 4 – Mathematical Functions, Characters, and Strings. Source: the Java app's sections 4.2–4.6 (Liang),
in the chat's teaching style. Same format as ch09.py: tests are run in the JDK, quick checks are fill-ins."""

CHAPTER = ("Chapter 4 · Math, Characters, and Strings", "Bab 4 · Math, Karakter, dan String")

SCAN = "import java.util.Scanner;"


def QC(q, accept, hint, a, code=None, test=None):
    d = dict(q=q, accept=accept, hint=hint, a=a)
    if code: d["code"] = code
    if test: d["test"] = test
    return d


SLIDES = [
    # 4.2
    dict(tag="HOW", title=("4.2 The Math class", "4.2 Class Math"),
         body=("Math's methods are static: call them on the class, no object needed. Math.sqrt(4). Constants: Math.PI, Math.E.\n"
               "• trig (sin, cos, tan, asin…) works in RADIANS. Convert with Math.toRadians / Math.toDegrees.\n"
               "• exp(a) = eᵃ, log(a) = ln, log10(a), pow(a, b), sqrt(a)\n"
               "They all return a double: Math.pow(2, 3) is 8.0, not 8.",
               "Method Math itu static: panggil lewat class-nya, gak perlu object. Math.sqrt(4). Konstanta: Math.PI, Math.E.\n"
               "• trigonometri (sin, cos, tan, asin…) pake RADIAN. Ubah pake Math.toRadians / Math.toDegrees.\n"
               "• exp(a) = eᵃ, log(a) = ln, log10(a), pow(a, b), sqrt(a)\n"
               "Semuanya ngebalikin double: Math.pow(2, 3) itu 8.0, bukan 8."),
         code="""Math.sin(Math.PI / 2)              // 1.0
Math.sin(Math.toRadians(30))       // 0.49999999999999994 (≈ 0.5)
Math.sin(35)                       // ❌ that's 35 RADIANS, not degrees
Math.log10(1000)                   // 3.0
Math.sqrt(4)                       // 2.0""",
         tests=[dict(main="System.out.println(Math.sin(Math.PI / 2));\nSystem.out.println(Math.sin(Math.toRadians(30)));\n"
                          "System.out.println(Math.log10(1000));\nSystem.out.println(Math.sqrt(4));\nSystem.out.println(Math.log(Math.E));",
                     expect="1.0\n0.49999999999999994\n3.0\n2.0\n1.0\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["8.0"],
               ("sqrt(16) = 4 and pow(2, 2) = 4. But what TYPE do these methods return?",
                "sqrt(16) = 4 dan pow(2, 2) = 4. Tapi method-method ini ngebalikin TIPE apa?"),
               ("8.0. Both return doubles, 4.0 + 4.0 = 8.0.", "8.0. Dua-duanya ngebalikin double, 4.0 + 4.0 = 8.0."),
               code="System.out.println(Math.sqrt(16) + Math.pow(2, 2));",
               test=dict(main="System.out.println(Math.sqrt(16) + Math.pow(2, 2));"))),

    dict(tag="REMEMBER", title=("4.2 Rounding, min, max, abs", "4.2 Pembulatan, min, max, abs"),
         body=("• ceil(x): round UP → double\n"
               "• floor(x): round DOWN → double\n"
               "• rint(x): nearest; exactly halfway → the EVEN one → double\n"
               "• round(x): (long) Math.floor(x + 0.5) → a long (an int for a float)\n"
               "Only round gives a whole-number type.\n"
               "max, min, abs keep the argument type: two ints → int, any double → double. Math.max(2.5, 3) = 3.0.",
               "• ceil(x): bulatin ke ATAS → double\n"
               "• floor(x): bulatin ke BAWAH → double\n"
               "• rint(x): yang terdekat; pas di tengah → yang GENAP → double\n"
               "• round(x): (long) Math.floor(x + 0.5) → long (int kalau argumennya float)\n"
               "Cuma round yang ngasih tipe bilangan bulat.\n"
               "max, min, abs ngikutin tipe argumennya: dua int → int, ada double → double. Math.max(2.5, 3) = 3.0."),
         code="""          ceil    floor   rint    round
 2.1      3.0     2.0     2.0     2
-2.1     -2.0    -3.0    -2.0    -2
 2.5      3.0     2.0     2.0     3
-2.5     -2.0    -3.0    -2.0    -2      (floor(-2.5 + 0.5) = -2)""",
         tests=[dict(main="for (double v : new double[]{2.1, -2.1, 2.5, -2.5})\n"
                          '  System.out.println(Math.ceil(v) + " " + Math.floor(v) + " " + Math.rint(v) + " " + Math.round(v));\n'
                          'System.out.println(Math.max(2, 3) + " " + Math.max(2.5, 3) + " " + Math.abs(-2.1));',
                     expect="3.0 2.0 2.0 2\n-2.0 -3.0 -2.0 -2\n3.0 2.0 2.0 3\n-2.0 -3.0 -2.0 -2\n3 3.0 2.1\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["4 4.0"],
               ("round gives a whole-number type, ceil gives a double. 3.6 rounded is…? 3.6 rounded UP is…?",
                "round ngasih tipe bilangan bulat, ceil ngasih double. 3.6 dibulatin jadi…? 3.6 dibulatin ke ATAS jadi…?"),
               ("4 4.0. Math.round(3.6) is the long 4. Math.ceil(3.6) is the double 4.0.",
                "4 4.0. Math.round(3.6) itu long 4. Math.ceil(3.6) itu double 4.0."),
               code='System.out.println(Math.round(3.6) + " " + Math.ceil(3.6));',
               test=dict(main='System.out.println(Math.round(3.6) + " " + Math.ceil(3.6));'))),

    # 4.3
    dict(tag="WHAT", title=("4.3 char, Unicode and escape sequences", "4.3 char, Unicode sama escape sequence"), practice="I-4",
         body=("char holds ONE character, in single quotes: 'A'. \"A\" (double quotes) is a String.\n"
               "Java uses Unicode: 16 bits, written '\\u0041' (4 hex digits, \\u0000 … \\uFFFF). ASCII is the first part of it.\n"
               "Remember: '0' = 48, 'A' = 65, 'a' = 97. Digits and letters are in order, so 'c' = 99 and 'a' - 'A' = 32.\n"
               "Escape sequences start with \\:  \\t tab  \\n new line  \\\\ backslash  \\\" double quote  \\' single quote",
               "char nyimpen SATU karakter, pake kutip satu: 'A'. \"A\" (kutip dua) itu String.\n"
               "Java pake Unicode: 16 bit, ditulis '\\u0041' (4 digit hex, \\u0000 … \\uFFFF). ASCII itu bagian awalnya.\n"
               "Inget: '0' = 48, 'A' = 65, 'a' = 97. Angka sama huruf urut, jadi 'c' = 99 dan 'a' - 'A' = 32.\n"
               "Escape sequence diawali \\:  \\t tab  \\n baris baru  \\\\ backslash  \\\" kutip dua  \\' kutip satu"),
         code=r'''char letter = 'A';                         // 'A'
System.out.println("smith\\exam1\\test.txt");   // smith\exam1\test.txt
System.out.println("He said \"Hi\"");           // He said "Hi"
"smith\exam1"                                   // ❌ \e isn't a valid escape''',
         tests=[dict(main=r'''char letter = 'A';
System.out.println(letter);
System.out.println("smith\\exam1\\test.txt");
System.out.println("He said \"Hi\"");
System.out.println((int) '0' + " " + (int) 'A' + " " + (int) 'a');''',
                     expect='A\nsmith\\exam1\\test.txt\nHe said "Hi"\n48 65 97\n'),
                dict(main=r'String s = "smith\exam1";', expect="COMPILE_ERROR")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["a\\b"],
               ("\\\\ inside a String is an escape. How many backslashes actually get printed?",
                "\\\\ di dalem String itu escape. Backslash yang beneran kecetak ada berapa?"),
               ("a\\b. The two backslashes in the code stand for ONE printed backslash.",
                "a\\b. Dua backslash di kode itu artinya SATU backslash yang kecetak."),
               code=r'System.out.println("a\\b");',
               test=dict(main=r'System.out.println("a\\b");'))),

    dict(tag="HOW", title=("4.3 char is a number", "4.3 char itu angka"), practice="I-25",
         body=("A char is really a 16-bit number (its code):\n"
               "• char → int is automatic: int i = 'a';  → 97\n"
               "• a constant int that fits can go into a char: char c = 97;  → 'a'. An int VARIABLE needs a cast: (char) i\n"
               "• in math, a char becomes an int: 'a' + 1 = 98. Cast back for a letter: (char)('a' + 1) = 'b'\n"
               "• ++, -- and += work on a char: char d = 'a'; d += 2;  → 'c'\n"
               "• chars compare by code: ch >= 'A' && ch <= 'Z' means uppercase",
               "char itu sebenernya angka 16-bit (kodenya):\n"
               "• char → int otomatis: int i = 'a';  → 97\n"
               "• int konstanta yang muat bisa masuk char: char c = 97;  → 'a'. VARIABEL int butuh cast: (char) i\n"
               "• pas ngitung, char jadi int: 'a' + 1 = 98. Cast balik buat dapet hurufnya: (char)('a' + 1) = 'b'\n"
               "• ++, -- sama += jalan di char: char d = 'a'; d += 2;  → 'c'\n"
               "• char dibandingin pake kodenya: ch >= 'A' && ch <= 'Z' artinya huruf besar"),
         code="""System.out.println('z' - 'a');            // 25
System.out.println('3' - '2' + 'm' / 'n'); // 1 + 0 = 1
char d = 'a';
char e = d + 1;                            // ❌ int can't go into char without a cast
System.out.println((char) 4);              // NOT "4": the invisible character with code 4""",
         tests=[dict(main="int i = 'a';\nchar c = 97;\nchar d = 'a';\nd += 2;\nchar ch = 'a';\n"
                          "System.out.println(i + \" \" + c + \" \" + d + \" \" + ++ch + \" \" + ('z' - 'a') + \" \" + ('3' - '2' + 'm' / 'n'));",
                     expect="97 a c b 25 1\n"),
                dict(main="char d = 'a';\nchar e = d + 1;", expect="COMPILE_ERROR")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["98 b"],
               ("Left: char + int with no String yet → a number. Right: the cast turns 98 back into a character.",
                "Kiri: char + int belum ada String → angka. Kanan: cast-nya ngubah 98 balik jadi karakter."),
               ("98 b. 'a' + 1 = 97 + 1 = 98, and (char) 98 = 'b'.", "98 b. 'a' + 1 = 97 + 1 = 98, dan (char) 98 = 'b'."),
               code="System.out.println('a' + 1 + \" \" + (char)('a' + 1));",
               test=dict(main="System.out.println('a' + 1 + \" \" + (char)('a' + 1));"))),

    dict(tag="HOW", title=("4.3 The Character class", "4.3 Class Character"),
         body=("Static helpers, each taking a char:\n"
               "isDigit, isLetter, isLetterOrDigit, isLowerCase, isUpperCase, toLowerCase, toUpperCase.\n"
               "Character has no equalsIgnoreCase or compareToIgnoreCase (those are String methods).",
               "Helper static, masing-masing nerima char:\n"
               "isDigit, isLetter, isLetterOrDigit, isLowerCase, isUpperCase, toLowerCase, toUpperCase.\n"
               "Character gak punya equalsIgnoreCase atau compareToIgnoreCase (itu method String)."),
         code="""char ch = 'q';
if (ch >= 'A' && ch <= 'Z')      System.out.println("uppercase");
else if (ch >= 'a' && ch <= 'z') System.out.println("lowercase");
else if (ch >= '0' && ch <= '9') System.out.println("digit");
// same idea, shorter: Character.isUpperCase(ch), Character.isDigit(ch)…""",
         tests=[dict(main="char ch = 'q';\nif (ch >= 'A' && ch <= 'Z') System.out.println(\"uppercase\");\n"
                          "else if (ch >= 'a' && ch <= 'z') System.out.println(\"lowercase\");\nelse if (ch >= '0' && ch <= '9') System.out.println(\"digit\");",
                     expect="lowercase\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["true Q"],
               ("Is '7' a digit character? And q in uppercase is…?", "'7' itu karakter angka gak? Terus q huruf besarnya…?"),
               ("true Q.", "true Q."),
               code="System.out.println(Character.isDigit('7') + \" \" + Character.toUpperCase('q'));",
               test=dict(main="System.out.println(Character.isDigit('7') + \" \" + Character.toUpperCase('q'));"))),

    # 4.4
    dict(tag="HOW", title=("4.4 String basics", "4.4 Dasar String"), practice="I-27, I-33",
         body=("String is a class (a reference type), not a primitive. Its methods are INSTANCE methods: s.length(), "
               "called on an object. Math's are static.\n"
               "• s.length(): with ( ). (Arrays use .length without ( ).)\n"
               "• s.charAt(i): index 0 … length()-1. Outside → StringIndexOutOfBoundsException. s[0] doesn't exist.\n"
               "• + with a String glues, from left to right. No String yet → it's still math.",
               "String itu class (tipe referensi), bukan primitif. Method-nya method INSTANCE: s.length(), "
               "dipanggil di object. Punya Math itu static.\n"
               "• s.length(): pake ( ). (Array pake .length tanpa ( ).)\n"
               "• s.charAt(i): index 0 … length()-1. Di luar itu → StringIndexOutOfBoundsException. s[0] gak ada.\n"
               "• + sama String itu nyambung, dari kiri ke kanan. Belum ketemu String → masih ngitung."),
         code="""String message = "Welcome to Java";
message.length()     // 15
message.charAt(0)    // 'W'
message.charAt(14)   // 'a' (the last one)

"Java " + 1 + 2      // "Java 12"
1 + 2 + "A" + 3 + 4  // "3A34"
'A' + 1              // 66 (no String → char + int = int)""",
         tests=[dict(main='String message = "Welcome to Java";\nSystem.out.println(message.length() + " " + message.charAt(0) + " " + message.charAt(14));\n'
                          'System.out.println("Java " + 1 + 2);\nSystem.out.println(1 + 2 + "A" + 3 + 4);\nSystem.out.println(\'A\' + 1);',
                     expect="15 W a\nJava 12\n3A34\n66\n"),
                dict(main='"Java".charAt(4);', expect="EXC:StringIndexOutOfBoundsException")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["195a"],
               ("Left to right: 'a' + 'b' happens before any String shows up. What's 97 + 98? Then + \"\" + 'a'…",
                "Kiri ke kanan: 'a' + 'b' kejadian sebelum ada String. 97 + 98 berapa? Terus + \"\" + 'a'…"),
               ("195a. 'a' + 'b' = 97 + 98 = 195 (math). Then + \"\" makes \"195\", and + 'a' glues the letter.",
                "195a. 'a' + 'b' = 97 + 98 = 195 (hitungan). Terus + \"\" jadi \"195\", dan + 'a' nyambungin hurufnya."),
               code="System.out.println('a' + 'b' + \"\" + 'a');",
               test=dict(main="System.out.println('a' + 'b' + \"\" + 'a');"))),

    dict(tag="HOW", title=("4.4 Changing and reading Strings", "4.4 Ngubah sama baca String"),
         body=("• toUpperCase(), toLowerCase(), trim(): return a NEW String. Call them on the object: \"Java\".toUpperCase().\n"
               "• input.next(): one word (stops at whitespace)\n"
               "• input.nextLine(): the rest of the line (up to Enter)\n"
               "• there's no nextChar(). For one character: input.next().charAt(0)",
               "• toUpperCase(), toLowerCase(), trim(): ngebalikin String BARU. Panggil di object-nya: \"Java\".toUpperCase().\n"
               "• input.next(): satu kata (berhenti di spasi)\n"
               "• input.nextLine(): sisa barisnya (sampe Enter)\n"
               "• gak ada nextChar(). Buat satu karakter: input.next().charAt(0)"),
         code="""\"  Welcome  \".trim()           // "Welcome"
Scanner input = new Scanner(System.in);
String word = input.next();     // one word
char ch = input.next().charAt(0);""",
         tests=[dict(imports=SCAN, stdin="hello x\n", main='System.out.println("[" + "  Welcome  ".trim() + "]");\nScanner input = new Scanner(System.in);\n'
                     'String word = input.next();\nchar ch = input.next().charAt(0);\nSystem.out.println(word.toUpperCase() + " " + ch);',
                     expect="[Welcome]\nHELLO x\n")],
         qc=QC(("The user types  Ana Budi ⏎.  What does this print?", "User ngetik  Ana Budi ⏎.  Ini nge-print apa?"),
               ["[ Budi]"],
               ("next() takes \"Ana\" and stops right before the space. nextLine() takes everything from there to the end of the line…",
                "next() ngambil \"Ana\" terus berhenti persis sebelum spasi. nextLine() ngambil semuanya dari situ sampe akhir baris…"),
               ("[ Budi]. The space after Ana is still there, so nextLine() returns \" Budi\" with the space in front.",
                "[ Budi]. Spasi abis Ana masih ada, jadi nextLine() ngasih \" Budi\" plus spasi di depannya."),
               code='Scanner in = new Scanner(System.in);\nString a = in.next();\nString b = in.nextLine();\nSystem.out.println("[" + b + "]");',
               test=dict(imports=SCAN, stdin="Ana Budi\n",
                         main='Scanner in = new Scanner(System.in);\nString a = in.next();\nString b = in.nextLine();\nSystem.out.println("[" + b + "]");'))),

    dict(tag="HOW", title=("4.4 Comparing, substring, searching", "4.4 Bandingin, substring, nyari"), practice="I-5, I-26",
         body=("• equals / equalsIgnoreCase: same text? Never == (that compares addresses).\n"
               "• compareTo: <0, 0, >0. The difference of the first different chars, or of the lengths. < and > don't work on Strings.\n"
               "• startsWith, endsWith, contains\n"
               "• substring(b, e): from b to e-1, length e - b. substring(b, b) = \"\"\n"
               "• indexOf / lastIndexOf: position, or -1",
               "• equals / equalsIgnoreCase: teksnya sama? Jangan pernah == (itu ngebandingin alamat).\n"
               "• compareTo: <0, 0, >0. Selisih karakter beda pertama, atau selisih panjangnya. < sama > gak jalan di String.\n"
               "• startsWith, endsWith, contains\n"
               "• substring(b, e): dari b sampe e-1, panjangnya e - b. substring(b, b) = \"\"\n"
               "• indexOf / lastIndexOf: posisinya, atau -1"),
         code="""\"abc\".compareTo("aba")      // 2   ('c' - 'a')
"Zebra".compareTo("apple")  // -7  ('Z' 90 - 'a' 97)
"abc".compareTo("abcd")     // -1  (length)
"SELECT".substring(0, 5)    // "SELEC"
"Programming".indexOf("m")  // 6

String name = "John Smith";
int k = name.indexOf(' ');               // 4
String first = name.substring(0, k);     // "John"
String last = name.substring(k + 1);     // "Smith\"""",
         tests=[dict(main='System.out.println("abc".compareTo("aba") + " " + "Zebra".compareTo("apple") + " " + "abc".compareTo("abcd"));\n'
                          'System.out.println("SELECT".substring(0, 5) + " [" + "SELECT".substring(4, 4) + "] " + "Programming".indexOf("m") + " " + "Programming".lastIndexOf("m"));\n'
                          'String name = "John Smith";\nint k = name.indexOf(\' \');\nSystem.out.println(name.substring(0, k) + "/" + name.substring(k + 1));',
                     expect="2 -7 -1\nSELEC [] 6 7\nJohn/Smith\n")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["Ada3"],
               ("Count from 0: A d a ␣. Where's the space? substring(0, k) stops right before it.",
                "Hitung dari 0: A d a ␣. Spasinya di index berapa? substring(0, k) berhenti persis sebelum dia."),
               ("Ada3. The space is at index 3, so substring(0, 3) = \"Ada\", then + 3.",
                "Ada3. Spasinya di index 3, jadi substring(0, 3) = \"Ada\", terus + 3."),
               code='String name = "Ada Lovelace";\nint k = name.indexOf(\' \');\nSystem.out.println(name.substring(0, k) + k);',
               test=dict(main='String name = "Ada Lovelace";\nint k = name.indexOf(\' \');\nSystem.out.println(name.substring(0, k) + k);'))),

    dict(tag="REMEMBER", title=("4.4 Strings ↔ numbers", "4.4 String ↔ angka"),
         body=("• String → number: Integer.parseInt(s), Double.parseDouble(s). Capital I and D!\n"
               "• number → String: number + \"\"  or  String.valueOf(number)\n"
               "• not a valid number → NumberFormatException when it runs (\"12.5\" isn't an int)",
               "• String → angka: Integer.parseInt(s), Double.parseDouble(s). I sama D huruf besar!\n"
               "• angka → String: angka + \"\"  atau  String.valueOf(angka)\n"
               "• bukan angka yang valid → NumberFormatException pas jalan (\"12.5\" bukan int)"),
         tests=[dict(main='System.out.println(Integer.parseInt("12") + Integer.parseInt("30"));\nSystem.out.println(Double.parseDouble("12.5") + 1);\n'
                          'String s = 456 + "";\nSystem.out.println(s.length());', expect="42\n13.5\n3\n"),
                dict(main='Integer.parseInt("12.5");', expect="EXC:NumberFormatException")],
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["1230"],
               ("parseInt gives the number 12. Then 12 + a String does what?", "parseInt ngasih angka 12. Terus 12 + String itu ngapain?"),
               ("1230. int + String = String, so 12 and \"30\" are glued.", "1230. int + String = String, jadi 12 sama \"30\" disambung."),
               code='System.out.println(Integer.parseInt("12") + "30");',
               test=dict(main='System.out.println(Integer.parseInt("12") + "30");'))),

    # 4.5
    dict(tag="HOW", title=("4.5 Case studies: hex digits and birthdays", "4.5 Studi kasus: digit hex sama ulang tahun"), practice="IV-2",
         body=("HexDigit2Dec: for a letter A–F, value = ch - 'A' + 10 (char math!). For a digit, the char itself.\n"
               "GuessBirthday: 5 cards for the bits 1, 2, 4, 8, 16. The day is the sum of the cards it appears on: 19 = 16 + 2 + 1.\n"
               "Lottery with Strings: \"\" + number turns it into a String, then charAt picks the digits.",
               "HexDigit2Dec: buat huruf A–F, nilainya = ch - 'A' + 10 (ngitung pake char!). Buat angka, char-nya sendiri.\n"
               "GuessBirthday: 5 kartu buat bit 1, 2, 4, 8, 16. Tanggalnya = jumlah kartu yang ada tanggal itu: 19 = 16 + 2 + 1.\n"
               "Lotre pake String: \"\" + angka ngubah dia jadi String, terus charAt ngambil digitnya."),
         code="""char ch = Character.toUpperCase('c');
if (ch >= 'A' && ch <= 'F') {
  int value = ch - 'A' + 10;            // 'C' - 'A' + 10 = 12
  System.out.println("The decimal value is " + value);
} else if (Character.isDigit(ch)) {
  System.out.println("The decimal value is " + ch);
}""",
         tests=[dict(main="char ch = Character.toUpperCase('c');\nif (ch >= 'A' && ch <= 'F') {\n  int value = ch - 'A' + 10;\n"
                          '  System.out.println("The decimal value is " + value);\n}', expect="The decimal value is 12\n"),
                dict(main="System.out.println(Integer.toBinaryString(19));", expect="10011\n")],
         qc=QC(("Using  ch - 'A' + 10,  what's the decimal value of the hex digit E?", "Pake  ch - 'A' + 10,  nilai desimal digit hex E berapa?"),
               ["14"],
               ("'E' - 'A' = how many letters apart? Then + 10.", "'E' - 'A' = beda berapa huruf? Terus + 10."),
               ("14. 'E' - 'A' = 4, and 4 + 10 = 14.", "14. 'E' - 'A' = 4, terus 4 + 10 = 14."),
               test=dict(main="System.out.println('E' - 'A' + 10);"))),

    # 4.6
    dict(tag="HOW", title=("4.6 printf", "4.6 printf"),
         body=("System.out.printf(format, items…): each % specifier is replaced by the next item.\n"
               "%d int   %f double   %e scientific   %c char   %b boolean   %s String (anything)   %n new line\n"
               "• %5d: width at least 5, right-aligned.  %-5d: left-aligned.  %05d: pad with zeros.\n"
               "• %.2f: 2 decimals, rounded.  %8.3f: width 8, 3 decimals. The width is only a minimum.\n"
               "• the type must match: %d with a double compiles, then throws IllegalFormatConversionException. %8.2d is invalid.",
               "System.out.printf(format, item…): tiap specifier % diganti item berikutnya.\n"
               "%d int   %f double   %e notasi ilmiah   %c char   %b boolean   %s String (apa aja)   %n baris baru\n"
               "• %5d: lebar minimal 5, rata kanan.  %-5d: rata kiri.  %05d: diisi nol.\n"
               "• %.2f: 2 desimal, dibulatin.  %8.3f: lebar 8, 3 desimal. Lebarnya cuma minimum.\n"
               "• tipenya harus cocok: %d pake double bisa dikompilasi, terus ngelempar IllegalFormatConversionException. %8.2d gak valid."),
         code="""System.out.printf("%5d|%-5d|%05d%n", 42, 42, 42);   //    42|42   |00042
System.out.printf("%8.3f|%n", 3.14159);             //    3.142|
System.out.printf("%b %c %s%n", true, 'x', "y");    // true x y
System.out.printf("%3.1f%n", 1234.56);              // 1234.6 (wider than 3: fine)""",
         tests=[dict(main='System.out.printf("%5d|%-5d|%05d%n", 42, 42, 42);\nSystem.out.printf("%8.3f|%n", 3.14159);\n'
                          'System.out.printf("%b %c %s%n", true, \'x\', "y");\nSystem.out.printf("%3.1f%n", 1234.56);',
                     expect="   42|42   |00042\n   3.142|\ntrue x y\n1234.6\n"),
                dict(main='System.out.printf("%d", 3.5);', expect="EXC:IllegalFormatConversionException")],
         qc=QC(("What does this print? (spaces count)", "Ini nge-print apa? (spasi ikut diitung)"),
               [" 3.14|"],
               ("%.2f part: 3.14 (4 characters). The width is 5, so how many spaces go in front?",
                "Bagian %.2f: 3.14 (4 karakter). Lebarnya 5, jadi di depannya ada berapa spasi?"),
               ("\" 3.14|\": one space, then 3.14 (rounded to 2 decimals), right-aligned in 5 characters.",
                "\" 3.14|\": satu spasi, terus 3.14 (dibulatin 2 desimal), rata kanan di 5 karakter."),
               code='System.out.printf("%5.2f|%n", 3.14159);',
               test=dict(main='System.out.printf("%5.2f|%n", 3.14159);'))),
]
