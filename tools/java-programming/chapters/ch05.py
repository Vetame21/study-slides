"""Chapter 5 – Loops. Source: the Java app's sections 5.1–5.10 (Liang), in the chat's teaching style.
Same format as ch09.py: tests are run in the JDK, quick checks are fill-ins (question, hint that asks back, answer)."""

CHAPTER = ("Chapter 5 · Loops", "Bab 5 · Perulangan")

SCAN = "import java.util.Scanner;"
NO = (["no"], ["nggak", "gak", "ga", "enggak", "tidak", "no"])

WHILE = ('int count = 0;\nwhile (count < 2) {\n  System.out.println("Welcome!");\n  count++;\n}\n'
         'System.out.println("count = " + count);')

SENTINEL = ("Scanner input = new Scanner(System.in);\nint data = input.nextInt();\nint sum = 0;\n"
            "while (data != 0) {\n  sum += data;\n  data = input.nextInt();\n}\n"
            'System.out.println("Sum is " + sum);')

FOR = 'for (int i = 0; i < 3; i++) {\n  System.out.print(i + " ");\n}\nSystem.out.println("done");'

NESTED = ('for (int i = 1; i <= 2; i++) {\n  for (int j = 1; j <= 3; j++)\n    System.out.print(i * j + " ");\n'
          '  System.out.println();\n}')

DEC2HEX = ('int dec = 26;\nString hex = "";\nwhile (dec != 0) {\n  int r = dec % 16;\n'
           "  char ch = (r <= 9) ? (char)(r + '0') : (char)(r - 10 + 'A');\n  hex = ch + hex;\n  dec /= 16;\n}\n"
           "System.out.println(hex);")

PAL = ('String s = "noon";\nint low = 0, high = s.length() - 1;\nboolean isPal = true;\nwhile (low < high) {\n'
       '  if (s.charAt(low) != s.charAt(high)) { isPal = false; break; }\n  low++; high--;\n}\nSystem.out.println(isPal);')


def QC(q, accept, hint, a, code=None, test=None):
    d = dict(q=q, accept=accept, hint=hint, a=a)
    if code: d["code"] = code
    if test: d["test"] = test
    return d


SLIDES = [
    # 5.1
    dict(tag="HOW", title=("5.1 The while loop", "5.1 Loop while"),
         body=("A loop repeats a block while a condition is true. One run of the body is one iteration.\n"
               "while tests the condition BEFORE every iteration. False → jump past the loop.\n"
               "Every counting loop has 3 parts: start (count = 0), condition (count < 2), update (count++).\n"
               "Forget the update → infinite loop. count < 10 from 0 runs 10 times, count <= 10 runs 11.",
               "Loop ngulang satu blok selama kondisinya true. Sekali jalan body-nya = satu iterasi.\n"
               "while ngecek kondisi SEBELUM tiap iterasi. False → loncat ke abis loop.\n"
               "Tiap loop hitungan punya 3 bagian: awal (count = 0), kondisi (count < 2), update (count++).\n"
               "Lupa update → infinite loop. count < 10 dari 0 jalan 10 kali, count <= 10 jalan 11 kali."),
         trace=dict(
             code=WHILE,
             steps=[(1, [["count", "0"]], "", "The counter starts at 0.", "Counter-nya mulai dari 0."),
                    (2, [["count", "0"]], "", "0 < 2 is true → go into the body.", "0 < 2 true → masuk body."),
                    (3, [["count", "0"]], "Welcome!\n", "First iteration prints.", "Iterasi pertama nge-print."),
                    (4, [["count", "1"]], "Welcome!\n", "The update. Without it, this would never end.",
                     "Update-nya. Tanpa ini, loop-nya gak bakal selesai."),
                    (2, [["count", "1"]], "Welcome!\n", "Back to the test: 1 < 2 is true.", "Balik ke cek: 1 < 2 true."),
                    (3, [["count", "1"]], "Welcome!\nWelcome!\n", "Second iteration prints.", "Iterasi kedua nge-print."),
                    (4, [["count", "2"]], "Welcome!\nWelcome!\n", "count becomes 2.", "count jadi 2."),
                    (2, [["count", "2"]], "Welcome!\nWelcome!\n", "2 < 2 is false → leave the loop.", "2 < 2 false → keluar loop."),
                    (6, [["count", "2"]], "Welcome!\nWelcome!\ncount = 2\n", "After the loop, count is 2.",
                     "Abis loop, count-nya 2.")],
             test=dict(main=WHILE)),
         tests=[dict(main="int count = 0;\nwhile (count++ < 10) { }\nSystem.out.println(count);", expect="11\n"),
                dict(main="int c = 0, n = 0;\nwhile (++c < 10) n++;\nSystem.out.println(n);", expect="9\n")],
         explain=("⚠️ while (count++ < 10) compares the OLD value, then adds 1: the body runs 10 times and count ends at 11, "
                  "because the last (false) test also adds 1. while (++c < 10) adds first: only 9 times.",
                  "⚠️ while (count++ < 10) ngebandingin nilai LAMA, baru nambah 1: body-nya jalan 10 kali dan count akhirnya 11, "
                  "soalnya cek terakhir (yang false) juga nambah 1. while (++c < 10) nambah dulu: cuma 9 kali."),
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["4"],
               ("Write a table: count before the test, the test, count after. The last test (the false one) still does ++…",
                "Bikin tabel: count sebelum cek, hasil cek, count sesudahnya. Cek terakhir (yang false) tetep nge-++…"),
               ("4. Tests: 0<3 ✓, 1<3 ✓, 2<3 ✓, 3<3 ✗. Each test adds 1, the failing one too: 4.",
                "4. Ceknya: 0<3 ✓, 1<3 ✓, 2<3 ✓, 3<3 ✗. Tiap cek nambah 1, yang gagal juga: 4."),
               code="int count = 0;\nwhile (count++ < 3) { }\nSystem.out.println(count);",
               test=dict(main="int count = 0;\nwhile (count++ < 3) { }\nSystem.out.println(count);"))),

    # 5.2
    dict(tag="HOW", title=("5.2 Sentinel values", "5.2 Nilai sentinel"),
         body=("Don't know how many inputs there are? Use a sentinel: a special value that means \"stop\" and isn't data.\n"
               "Pattern: read the FIRST value before the loop, read the NEXT one at the end of the body.\n"
               "Lots of input? Put it in a file: java SentinelValue < input.txt feeds the file in as if you typed it.\n"
               "Make ONE Scanner before the loop, never inside it.",
               "Gak tau ada berapa input? Pake sentinel: nilai khusus yang artinya \"stop\", bukan data.\n"
               "Polanya: baca nilai PERTAMA sebelum loop, baca nilai BERIKUTNYA di akhir body.\n"
               "Input-nya banyak? Taro di file: java SentinelValue < input.txt nyuapin isi file seolah-olah lu ngetik.\n"
               "Bikin SATU Scanner sebelum loop, jangan di dalem loop."),
         code=SENTINEL + "\n// type: 3 5 0   →   Sum is 8",
         tests=[dict(imports=SCAN, stdin="3 5 0\n", main=SENTINEL, expect="Sum is 8\n"),
                dict(imports=SCAN, stdin="0\n", main=SENTINEL, expect="Sum is 0\n")],
         explain=("⚠️ Never use == or != with double in a loop condition: double item = 1; while (item != 0) item -= 0.1; "
                  "may never hit exactly 0, so it never stops.",
                  "⚠️ Jangan pernah pake == atau != sama double di kondisi loop: double item = 1; while (item != 0) item -= 0.1; "
                  "bisa gak pernah pas 0, jadi gak berhenti-berhenti."),
         qc=QC(("The user types 4 -1 0 7. What does the program above print?",
                "User ngetik 4 -1 0 7. Program di atas nge-print apa?"),
               ["Sum is 3"],
               ("Which value stops the loop? Is it added? And does the program ever read the 7?",
                "Nilai mana yang ngestop loop? Ikut dijumlah gak? Terus 7-nya kebaca gak?"),
               ("Sum is 3. 4 + (-1) = 3, then 0 is the sentinel: not added, loop ends. 7 is never read.",
                "Sum is 3. 4 + (-1) = 3, terus 0 itu sentinel: gak dijumlah, loop selesai. 7-nya gak pernah dibaca."),
               test=dict(imports=SCAN, stdin="4 -1 0 7\n", main=SENTINEL))),

    # 5.3
    dict(tag="HOW", title=("5.3 do-while: at least once", "5.3 do-while: minimal sekali"), practice="I-28",
         body=("do-while runs the body FIRST, then tests. So the body always runs at least once.\n"
               "The ; after while (…) is required here.\n"
               "Use it for menus and \"ask until the input is valid\".",
               "do-while jalanin body DULU, baru ngecek. Jadi body-nya pasti jalan minimal sekali.\n"
               "; abis while (…) wajib di sini.\n"
               "Pake buat menu sama \"tanya terus sampe input-nya valid\"."),
         code="""int count = 0;
do {
  System.out.println("Welcome");
  count++;
} while (count < 10);          // 10 prints

do { … } while (count++ < 10);   // 11 prints, count ends 11
do { … } while (++count < 10);   // 10 prints""",
         tests=[dict(main="int count = 0, n = 0;\ndo { n++; count++; } while (count < 10);\nSystem.out.println(n + \" \" + count);", expect="10 10\n"),
                dict(main="int count = 0, n = 0;\ndo { n++; } while (count++ < 10);\nSystem.out.println(n + \" \" + count);", expect="11 11\n"),
                dict(main="int count = 0, n = 0;\ndo { n++; } while (++count < 10);\nSystem.out.println(n + \" \" + count);", expect="10 10\n"),
                dict(main="int x = 5, n = 0;\ndo { n++; } while (x < 0);\nSystem.out.println(n);", expect="1\n")],
         wr=dict(wrong='int i = 0;\nwhile (i < 10);      // ❌ empty body\n{\n  System.out.println("i is " + i);\n  i++;\n}',
                 right='int i = 0;\nwhile (i < 10) {     // ✅\n  System.out.println("i is " + i);\n  i++;\n}',
                 reason=("The ; after while (…) is the whole body. i never changes, so the loop never ends.",
                         "; abis while (…) itu udah jadi body-nya. i gak pernah berubah, jadi loop-nya gak selesai-selesai.")),
         qc=QC(("How many times does Hi print?", "Hi ke-print berapa kali?"),
               ["1"],
               ("Is 5 < 0? Now remember when a do-while checks…", "5 < 0 gak? Sekarang inget do-while ngeceknya kapan…"),
               ("1. The condition is false, but do-while runs the body before it checks.",
                "1. Kondisinya false, tapi do-while jalanin body sebelum ngecek."),
               code='int x = 5;\ndo {\n  System.out.println("Hi");\n} while (x < 0);')),

    # 5.4
    dict(tag="HOW", title=("5.4 The for loop", "5.4 Loop for"), practice="I-3",
         body=("for (start; condition; update) { body }\n"
               "Order: start runs ONCE → test → body → update → test → body → …\n"
               "• int i declared in the header only exists inside the loop. After it: compile error.\n"
               "• Any part can be left out. for (;;) is an infinite loop, like while (true).\n"
               "• i < n from 0 runs n times. i <= n from 1 runs n times. i < n from 1 runs n-1.",
               "for (awal; kondisi; update) { body }\n"
               "Urutannya: awal jalan SEKALI → cek → body → update → cek → body → …\n"
               "• int i yang dideklarasiin di header cuma ada di dalem loop. Abis loop: compile error.\n"
               "• Bagian mana aja boleh dikosongin. for (;;) itu infinite loop, sama kayak while (true).\n"
               "• i < n dari 0 jalan n kali. i <= n dari 1 jalan n kali. i < n dari 1 jalan n-1 kali."),
         trace=dict(
             code=FOR,
             steps=[(1, [["i", "0"]], "", "Start: i = 0, only once. Test 0 < 3: true.", "Awal: i = 0, sekali doang. Cek 0 < 3: true."),
                    (2, [["i", "0"]], "0 ", "Body.", "Body."),
                    (1, [["i", "1"]], "0 ", "Update i++, then test 1 < 3: true.", "Update i++, terus cek 1 < 3: true."),
                    (2, [["i", "1"]], "0 1 ", "Body.", "Body."),
                    (1, [["i", "2"]], "0 1 ", "i++, test 2 < 3: true.", "i++, cek 2 < 3: true."),
                    (2, [["i", "2"]], "0 1 2 ", "Body.", "Body."),
                    (1, [["i", "3"]], "0 1 2 ", "i++, test 3 < 3: false → leave.", "i++, cek 3 < 3: false → keluar."),
                    (4, [], "0 1 2 done\n", "i is gone now: it only lived inside the loop.",
                     "i udah gak ada: dia cuma hidup di dalem loop.")],
             test=dict(main=FOR)),
         tests=[dict(main="for (int i = 0; i < 3; i++) { }\nSystem.out.println(i);", expect="COMPILE_ERROR"),
                dict(main="int i = 0;\nfor (i = 0; i < 10; i++);\n  System.out.println(i + 4);", expect="14\n"),
                dict(main="for (char c = 'a'; c < 'e'; c += 2)\n  System.out.print(c);\nSystem.out.println();", expect="ac\n")],
         explain=("⚠️ for (i = 0; i < 10; i++); has an empty body. The loop just counts i to 10, then the next line runs ONCE: prints 14.",
                  "⚠️ for (i = 0; i < 10; i++); body-nya kosong. Loop-nya cuma ngitung i sampe 10, terus baris berikutnya jalan SEKALI: nge-print 14."),
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["1 3 5 7 9", "13579"],
               ("i changes in TWO places: in the body and in the update. How much does it grow per iteration?",
                "i berubah di DUA tempat: di body sama di update. Per iterasi nambah berapa?"),
               ("1 3 5 7 9. i++ in the body plus i++ in the update: i jumps by 2.",
                "1 3 5 7 9. i++ di body ditambah i++ di update: i loncat 2-2."),
               code='for (int i = 1; i <= 10; i++) {\n  System.out.print(i + " ");\n  i++;\n}',
               test=dict(main='String s = "";\nfor (int i = 1; i <= 10; i++) {\n  s += i + " ";\n  i++;\n}\nSystem.out.println(s.trim());'))),

    # 5.5
    dict(tag="REMEMBER", title=("5.5 Which loop to use?", "5.5 Pake loop yang mana?"),
         body=("All three can do the same job. Pick the one that reads most naturally:\n"
               "• for → you know how many times (\"print 100 times\")\n"
               "• while → you don't know (\"read until the user types 0\")\n"
               "• do-while → the body must run at least once (\"show the menu, then ask\")",
               "Ketiganya bisa ngerjain hal yang sama. Pilih yang paling enak dibaca:\n"
               "• for → lu tau berapa kali (\"print 100 kali\")\n"
               "• while → lu gak tau (\"baca terus sampe user ngetik 0\")\n"
               "• do-while → body-nya harus jalan minimal sekali (\"tampilin menu, baru tanya\")"),
         code="""// these two do the same thing
int i = 0;
while (i < 5) { body; i++; }

for (int i = 0; i < 5; i++) { body; }""",
         tests=[dict(main='int i = 0, a = 0;\nwhile (i < 5) { a += i; i++; }\nint b = 0;\nfor (int k = 0; k < 5; k++) b += k;\n'
                          'System.out.println(a + " " + b);', expect="10 10\n")],
         explain=("⚠️ One catch: continue in a for loop still runs the update. In a while loop, an update after the continue is skipped.",
                  "⚠️ Satu jebakan: continue di loop for tetep ngejalanin update. Di loop while, update yang ada abis continue jadi kelewat."),
         qc=QC(("\"Keep reading numbers until the user types 0.\" Which loop is the natural pick?",
                "\"Baca angka terus sampe user ngetik 0.\" Loop yang paling pas yang mana?"),
               ["while", "while loop"],
               ("Do you know in advance how many numbers come?", "Lu tau dari awal ada berapa angka gak?"),
               ("while, with 0 as the sentinel. You don't know how many times it will run.",
                "while, dengan 0 sebagai sentinel. Lu gak tau bakal jalan berapa kali."))),

    # 5.6
    dict(tag="HOW", title=("5.6 Nested loops", "5.6 Loop bersarang"), practice="III-7",
         body=("A loop inside a loop. For EVERY outer iteration, the inner loop runs all the way through.\n"
               "Outer loop = rows, inner loop = columns, println() at the end of each row.\n"
               "Total inner runs = add up the inner count for each outer value: 10 × 10 = 100.\n"
               "The inner loop can't redeclare the outer's i (compile error).",
               "Loop di dalem loop. Tiap SATU iterasi luar, loop dalemnya jalan sampe habis.\n"
               "Loop luar = baris, loop dalem = kolom, println() di akhir tiap baris.\n"
               "Total jalannya loop dalem = jumlahin hitungan dalem buat tiap nilai luar: 10 × 10 = 100.\n"
               "Loop dalem gak boleh deklarasi ulang i punya loop luar (compile error)."),
         trace=dict(
             code=NESTED,
             steps=[(1, [["i", "1"]], "", "Outer: i = 1.", "Luar: i = 1."),
                    (3, [["i", "1"], ["j", "1"]], "1 ", "Inner starts at j = 1: 1×1.", "Dalem mulai j = 1: 1×1."),
                    (3, [["i", "1"], ["j", "2"]], "1 2 ", "j = 2: 1×2.", "j = 2: 1×2."),
                    (3, [["i", "1"], ["j", "3"]], "1 2 3 ", "j = 3: 1×3. Then j = 4 fails the test.",
                     "j = 3: 1×3. Terus j = 4 gagal dicek."),
                    (4, [["i", "1"]], "1 2 3 \n", "End of the row.", "Akhir baris."),
                    (1, [["i", "2"]], "1 2 3 \n", "Outer: i = 2. The inner loop starts over from j = 1.",
                     "Luar: i = 2. Loop dalem mulai lagi dari j = 1."),
                    (3, [["i", "2"], ["j", "3"]], "1 2 3 \n2 4 6 ", "j = 1, 2, 3: 2, 4, 6.", "j = 1, 2, 3: 2, 4, 6."),
                    (4, [["i", "2"]], "1 2 3 \n2 4 6 \n", "End of row 2. i = 3 fails, done.", "Akhir baris 2. i = 3 gagal, selesai.")],
             test=dict(main=NESTED)),
         tests=[dict(main="for (int i = 0; i < 3; i++)\n  for (int i = 0; i < 3; i++) { }", expect="COMPILE_ERROR"),
                dict(main='for (int i = 1; i <= 3; i++) {\n  for (int j = 1; j <= i; j++)\n    System.out.print("*");\n  System.out.println();\n}',
                     expect="*\n**\n***\n")],
         qc=QC(("How many times does n++ run?", "n++ jalan berapa kali?"),
               ["10"],
               ("For i = 0 the inner loop runs 0 times, for i = 1 once… Add them up.",
                "Pas i = 0 loop dalem jalan 0 kali, pas i = 1 sekali… Jumlahin."),
               ("10. 0 + 1 + 2 + 3 + 4 = 10 (a triangle).", "10. 0 + 1 + 2 + 3 + 4 = 10 (segitiga)."),
               code="int n = 0;\nfor (int i = 0; i < 5; i++)\n  for (int j = 0; j < i; j++)\n    n++;\nSystem.out.println(n);",
               test=dict(main="int n = 0;\nfor (int i = 0; i < 5; i++)\n  for (int j = 0; j < i; j++)\n    n++;\nSystem.out.println(n);"))),

    # 5.7
    dict(tag="REMEMBER", title=("5.7 Numerical errors in loops", "5.7 Error numerik di loop"),
         body=("double is an approximation: 0.1 has no exact binary form, so small errors pile up.\n"
               "• Never test doubles with == / != in a loop. Use < or a tolerance: Math.abs(a - b) < 1e-9\n"
               "• Summing a series? Add from the smallest to the largest: less precision lost.\n"
               "• Better: count with an int and compute the double from it.\n"
               "• int overflow is silent: 13! doesn't fit in an int. Use long.",
               "double itu perkiraan: 0.1 gak punya bentuk biner yang pas, jadi error kecil numpuk.\n"
               "• Jangan ngetes double pake == / != di loop. Pake < atau toleransi: Math.abs(a - b) < 1e-9\n"
               "• Ngejumlahin deret? Tambahin dari yang paling kecil ke paling gede: presisinya lebih kejaga.\n"
               "• Lebih bagus: ngitung pake int, terus double-nya dihitung dari situ.\n"
               "• Overflow int itu diem-diem: 13! gak muat di int. Pake long."),
         code="""double sum = 0;
for (int i = 0; i < 10; i++) sum += 0.1;
System.out.println(sum);          // 0.9999999999999999
System.out.println(sum == 1.0);   // false""",
         tests=[dict(main="double sum = 0;\nfor (int i = 0; i < 10; i++) sum += 0.1;\nSystem.out.println(sum);\nSystem.out.println(sum == 1.0);",
                     expect="0.9999999999999999\nfalse\n"),
                dict(main="int f = 1;\nfor (int i = 1; i <= 13; i++) f *= i;\nSystem.out.println(f);", expect="1932053504\n")],
         qc=QC(("How many times does this loop run?", "Loop ini jalan berapa kali?"),
               ["3"],
               ("0, 0.1, 0.2… what is the third + 0.1 really? 0.30000000000000004 <= 0.3?",
                "0, 0.1, 0.2… yang ketiga + 0.1 sebenernya berapa? 0.30000000000000004 <= 0.3?"),
               ("3, not 4. x becomes 0.30000000000000004, which is bigger than 0.3.",
                "3, bukan 4. x jadi 0.30000000000000004, dan itu lebih gede dari 0.3."),
               code="int n = 0;\nfor (double x = 0; x <= 0.3; x += 0.1) n++;\nSystem.out.println(n);",
               test=dict(main="int n = 0;\nfor (double x = 0; x <= 0.3; x += 0.1) n++;\nSystem.out.println(n);"))),

    # 5.8
    dict(tag="HOW", title=("5.8 Case studies: GCD and decimal → hex", "5.8 Studi kasus: FPB sama desimal → hex"),
         body=("GCD: try k = 2, 3, … up to the smaller number, keep the last k that divides both.\n"
               "Dec → hex: divide by 16 until 0. The remainders are the hex digits, but they come out right to left, "
               "so each new digit goes in FRONT: hex = ch + hex.\n"
               "Monte Carlo: random points in a square, pi ≈ 4 × hits / trials.",
               "FPB (GCD): coba k = 2, 3, … sampe angka yang lebih kecil, simpen k terakhir yang ngebagi dua-duanya.\n"
               "Desimal → hex: bagi 16 terus sampe 0. Sisanya itu digit hex, tapi keluarnya dari kanan ke kiri, "
               "jadi digit baru ditaro di DEPAN: hex = ch + hex.\n"
               "Monte Carlo: titik acak di persegi, pi ≈ 4 × kena / percobaan."),
         trace=dict(
             code=DEC2HEX,
             steps=[(1, [["dec", "26"]], "", "Convert 26.", "Konversi 26."),
                    (2, [["dec", "26"], ["hex", "\"\""]], "", "Start with an empty String.", "Mulai dari String kosong."),
                    (3, [["dec", "26"], ["hex", "\"\""]], "", "26 != 0 → go.", "26 != 0 → jalan."),
                    (4, [["dec", "26"], ["hex", "\"\""], ["r", "10"]], "", "26 % 16 = 10.", "26 % 16 = 10."),
                    (5, [["dec", "26"], ["hex", "\"\""], ["r", "10"], ["ch", "'A'"]], "", "10 > 9 → 10 - 10 + 'A' = 'A'.",
                     "10 > 9 → 10 - 10 + 'A' = 'A'."),
                    (6, [["dec", "26"], ["hex", "\"A\""]], "", "Put 'A' in front.", "'A' ditaro di depan."),
                    (7, [["dec", "1"], ["hex", "\"A\""]], "", "26 / 16 = 1.", "26 / 16 = 1."),
                    (4, [["dec", "1"], ["hex", "\"A\""], ["r", "1"]], "", "1 != 0 → again. 1 % 16 = 1.",
                     "1 != 0 → lagi. 1 % 16 = 1."),
                    (5, [["dec", "1"], ["hex", "\"A\""], ["r", "1"], ["ch", "'1'"]], "", "1 <= 9 → 1 + '0' = '1'.",
                     "1 <= 9 → 1 + '0' = '1'."),
                    (6, [["dec", "1"], ["hex", "\"1A\""]], "", "In FRONT: \"1A\", not \"A1\".", "Di DEPAN: \"1A\", bukan \"A1\"."),
                    (7, [["dec", "0"], ["hex", "\"1A\""]], "", "1 / 16 = 0.", "1 / 16 = 0."),
                    (9, [["dec", "0"], ["hex", "\"1A\""]], "1A\n", "0 != 0 is false → print.", "0 != 0 false → print.")],
             test=dict(main=DEC2HEX)),
         tests=[dict(main="int n1 = 16, n2 = 24, gcd = 1;\nfor (int k = 2; k <= n1 && k <= n2; k++)\n"
                          "  if (n1 % k == 0 && n2 % k == 0) gcd = k;\nSystem.out.println(gcd);", expect="8\n"),
                dict(main="double tuition = 10000;\nint year = 0;\nwhile (tuition < 20000) {\n  tuition = tuition * 1.07;\n  year++;\n}\n"
                          "System.out.println(year);", expect="11\n")],
         qc=QC(("Run the same loop with dec = 255. What does it print?", "Jalanin loop yang sama pake dec = 255. Nge-print apa?"),
               ["FF"],
               ("255 % 16 = ? and 255 / 16 = ? Which letter is 15?", "255 % 16 = ? terus 255 / 16 = ? Huruf buat 15 apa?"),
               ("FF. 255 % 16 = 15 → F, 255 / 16 = 15 → F, then 0.", "FF. 255 % 16 = 15 → F, 255 / 16 = 15 → F, terus 0."),
               test=dict(main=DEC2HEX.replace("26", "255")))),

    # 5.9
    dict(tag="HOW", title=("5.9 break and continue", "5.9 break sama continue"),
         body=("• break: leave the nearest loop (or switch) right now.\n"
               "• continue: skip the rest of THIS iteration. In for → go to the update. In while/do-while → straight to the test.\n"
               "In a nested loop, both only affect the inner loop.",
               "• break: keluar dari loop terdekat (atau switch) saat itu juga.\n"
               "• continue: lewatin sisa iterasi INI. Di for → lanjut ke update. Di while/do-while → langsung ke cek.\n"
               "Di loop bersarang, dua-duanya cuma ngaruh ke loop dalem."),
         code="""for (int i = 1; i < 100; i++)
  if (i % 7 == 0) { System.out.println(i); break; }   // 7

int s = 0;
for (int i = 1; i <= 6; i++) {
  if (i % 2 == 0) continue;
  s += i;
}
System.out.println(s);   // 1 + 3 + 5 = 9""",
         tests=[dict(main="for (int i = 1; i < 100; i++)\n  if (i % 7 == 0) { System.out.println(i); break; }", expect="7\n"),
                dict(main="int s = 0;\nfor (int i = 1; i <= 6; i++) {\n  if (i % 2 == 0) continue;\n  s += i;\n}\nSystem.out.println(s);",
                     expect="9\n"),
                dict(main="int balance = 10;\nwhile (true) {\n  if (balance < 9) break;\n  balance = balance - 9;\n}\n"
                          "System.out.println(balance);", expect="1\n")],
         explain=("⚠️ balance = 10; while (true) { if (balance < 9) continue; balance -= 9; } never ends: "
                  "balance gets to 1, then continue skips the only line that changes it, forever.",
                  "⚠️ balance = 10; while (true) { if (balance < 9) continue; balance -= 9; } gak pernah selesai: "
                  "balance jadi 1, terus continue ngelewatin satu-satunya baris yang ngubah dia, selamanya."),
         qc=QC(("What does this print?", "Ini nge-print apa?"),
               ["12"],
               ("Which i values are skipped (i % 3 == 0)? Add the rest.", "Nilai i mana aja yang dilewatin (i % 3 == 0)? Jumlahin sisanya."),
               ("12. 3 and 6 are skipped: 1 + 2 + 4 + 5 = 12.", "12. 3 sama 6 dilewatin: 1 + 2 + 4 + 5 = 12."),
               code="int s = 0;\nfor (int i = 1; i <= 6; i++) {\n  if (i % 3 == 0) continue;\n  s += i;\n}\nSystem.out.println(s);",
               test=dict(main="int s = 0;\nfor (int i = 1; i <= 6; i++) {\n  if (i % 3 == 0) continue;\n  s += i;\n}\nSystem.out.println(s);"))),

    # 5.9 / 5.10 primes
    dict(tag="HOW", title=("5.10 Primes: where does i stop?", "5.10 Bilangan prima: i berhentinya di mana?"),
         body=("A prime is > 1 and only divisible by 1 and itself. Test divisors 2, 3, … until number % i == 0.\n"
               "Exam favourite: the value of i after the loop.\n"
               "• leave with break → the update (i++) does NOT run after the last body\n"
               "• leave because the condition is false → i++ DID run first\n"
               "So for 25: with break i is 5. With && isPrime in the condition, i is 6.",
               "Prima itu > 1 dan cuma bisa dibagi 1 sama dirinya sendiri. Coba pembagi 2, 3, … sampe number % i == 0.\n"
               "Favorit ujian: nilai i abis loop.\n"
               "• keluar lewat break → update (i++) GAK jalan abis body terakhir\n"
               "• keluar karena kondisi false → i++ UDAH jalan duluan\n"
               "Jadi buat 25: pake break i-nya 5. Pake && isPrime di kondisi, i-nya 6."),
         code="""int number = 25, i;
boolean isPrime = true;
for (i = 2; i < number; i++)
  if (number % i == 0) { isPrime = false; break; }
// i == 5

isPrime = true;
for (i = 2; i < number && isPrime; i++)
  if (number % i == 0) isPrime = false;
// i == 6""",
         tests=[dict(main="int number = 25, i;\nboolean isPrime = true;\nfor (i = 2; i < number; i++)\n"
                          "  if (number % i == 0) { isPrime = false; break; }\nSystem.out.println(isPrime + \" \" + i);",
                     expect="false 5\n"),
                dict(main="int number = 25, i;\nboolean isPrime = true;\nfor (i = 2; i < number && isPrime; i++)\n"
                          "  if (number % i == 0) isPrime = false;\nSystem.out.println(i);", expect="6\n")],
         qc=QC(("Same as the second loop, but number = 9. What is i at the end?",
                "Sama kayak loop kedua, tapi number = 9. i-nya berapa di akhir?"),
               ["4"],
               ("At which i is the first divisor found? Then the update runs once more before the test fails…",
                "Pembagi pertama ketemu pas i berapa? Terus update-nya jalan sekali lagi sebelum ceknya gagal…"),
               ("4. 9 % 3 == 0 at i = 3 → isPrime = false, then i++ makes it 4, then the test fails.",
                "4. 9 % 3 == 0 pas i = 3 → isPrime = false, terus i++ bikin jadi 4, baru ceknya gagal."),
               test=dict(main="int number = 9, i;\nboolean isPrime = true;\nfor (i = 2; i < number && isPrime; i++)\n"
                              "  if (number % i == 0) isPrime = false;\nSystem.out.println(i);"))),

    # 5.10 palindrome
    dict(tag="HOW", title=("5.10 Palindromes", "5.10 Palindrom"), practice="IV-4",
         body=("A palindrome reads the same both ways: \"mom\", \"noon\".\n"
               "Two indexes: low from the left, high from the right. Compare, then move both inward.\n"
               "Only n/2 pairs are needed. In an odd-length word the middle letter matches itself.",
               "Palindrom itu dibaca dari dua arah sama: \"mom\", \"noon\".\n"
               "Dua index: low dari kiri, high dari kanan. Bandingin, terus dua-duanya geser ke tengah.\n"
               "Cuma perlu n/2 pasang. Di kata yang panjangnya ganjil, huruf tengahnya cocok sama dirinya sendiri."),
         code=PAL,
         tests=[dict(main=PAL, expect="true\n"),
                dict(main=PAL.replace('"noon"', '"level"'), expect="true\n")],
         qc=QC(("Change s to \"abca\". What does it print?", "Ganti s jadi \"abca\". Nge-print apa?"),
               ["false"],
               ("First pair: a and a. Second pair: b and…?", "Pasangan pertama: a sama a. Pasangan kedua: b sama…?"),
               ("false. a = a, but b ≠ c → isPal = false, break.",
                "false. a = a, tapi b ≠ c → isPal = false, break."),
               test=dict(main=PAL.replace('"noon"', '"abca"')))),
]
