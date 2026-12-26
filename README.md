# Study Slides

Bilingual (English + Bahasa Indonesia) lecture slides and quizzes, made from our teachers' PPTs.

**Live site:** https://vetame21.github.io/study-slides/

Each subject has two parts:
- **Lectures**: short slides, one idea each, with explanations, common mistakes and a quick check.
- **Class quizzes**: one multiple-choice quiz per chapter, with instant feedback.

This README explains how to add content so that every subject looks and reads the same way.

---

## Folder layout

```
index.html                  the whole website (no build step)
demos.js                    interactive demos used by slides ("demo" field)
data-structure/
  slides.json               lecture slides
  quiz.json                 chapter quizzes
  img/*.svg                 figures (generated, don't edit by hand)
statistics-probability/
  slides.json, quiz.json    S01–S05, with 7 interactive demos
  homework.json, homework/  H01–H02 practice + solution PDFs (generated, see Homework)
digital-logic/
  slides.json, quiz.json    Ch 1, 2, 4, 5 (VHDL), 6, with 5 logic demos
  homework.json, homework/  PS1–PS5 practice + solution PDFs (generated)
college-physics-2/
  slides.json, quiz.json    Ch 21–24 (charge, field, Gauss' law, potential), with 13 physics demos
  homework.json, homework/  HW01, HW02, HW04, HW05 practice + solution PDFs (generated)
comprehensive-chinese-a/
  slides.json, quiz.json    Lessons with 汉字 + pinyin on every slide (generated, see below)
mobile-development/
  slides.json, quiz.json    8 chapters + chapter quizzes + teacher's mock exam + AI-made mock test, with 5 animated demos
tools/figures.py            draws the Data Structure figures
tools/data-structure/      source of Data Structure ch 4–7, 9–11 and the 2024 exam reviews
tools/statistics/          source of all Statistics slides and quizzes
tools/physics/             source of the Physics II exam-draft and potential-questions practice sets (homework.json); twins.py = the worked twins, twins_en.py = their English steps; essay.py = the 11 calculation problems in a short form to memorise (essay.json + homework/essay-short.pdf, page `#/college-physics-2/essay`)
tools/chinese/              source of the Comprehensive Chinese A lessons
tools/mobile-development/   source of the Mobile Application Development slides, quizzes and demos
```

A subject folder shows **"Coming soon"** until it has a `slides.json` or `quiz.json`.
The subject page only shows the parts whose file exists.

---

## Adding a new subject

1. Make a folder, using lowercase words joined by `-`, for example `college-physics-2/`.
2. Add one line to the `SUBJECTS` list near the top of the script in `index.html`:
   ```js
   { id: "college-physics-2", name: "College Physics 2", icon: "⚛️",
     book: "Title, Edition, Author" },
   ```
   Only fill in `book` if the PPT names the textbook. Never guess it.
   Add `defaultLang: "id"` to open the subject in Indonesian until the visitor picks a language.
3. Add `slides.json` and/or `quiz.json` to the folder (formats below).
4. Test it locally (see [Testing](#testing-before-you-push)), then push.

---

## The content rules

These rules apply to every subject. They are what make the slides trustworthy.

1. **Faithful first.** Teach only what is in the teacher's PPT. Never invent facts.
   - Anything helpful that is **not** in the PPT gets the tag **`[ADDED]`**, so readers know to check it.
   - If the PPT is unclear, incomplete, or has an error, write a **`[NOTE]`** instead of guessing.
2. **Accuracy.** Every code example must actually compile and run. Test it.
   If the teacher's code has a bug, keep their version in `wrong_right.wrong` and explain it.
   Don't silently fix it.
3. **One idea per slide.** Short title, one tag, a body of **about 40 words or fewer**.
4. **Tags** (exactly one per slide):

   | Tag | Use it for |
   |---|---|
   | `WHAT` | a definition or a concept |
   | `HOW` | a method, steps, worked example or code |
   | `WHY` | motivation: why this matters |
   | `REMEMBER` | a rule, formula or list to memorise |

5. **Teach the hard parts.** If a point is confusing, add an `explain` in plain words, as if to a beginner.
6. **Show mistakes.** For a common error, add a `wrong_right` (wrong version, right version, one-line reason).
7. **Active recall.** Every concept ends with one `quick_check` question and answer.
8. **Bilingual.** Every slide and quiz question has English and Indonesian.
   Technical terms that Indonesian classes say in English stay in English (array, loop, Big-Oh…).
   Code is never translated.
9. **Cite the page.** Quiz questions say which PPT page they come from (`"source": "p. 38"`).
10. **No copyrighted pictures.** The site is public. Don't upload textbook figures, screenshots, TV stills
    or logos. Redraw diagrams as SVG instead (see [Figures](#figures)).
11. **Homework lives only in the homework section.** Homework questions and solutions are published in
    `homework.json` and the solution PDFs (see [Homework](#homework)), not mixed into the lecture slides
    or class quizzes. Slides may point to it with `"practice": "H01 Q3"`.

---

## `slides.json` format

A list of slides, in order. Each slide's chapter name groups it in the Lectures list,
so **keep each chapter's slides together**.

```json
{
  "chapter": "3. Algorithm Analysis",
  "title": "Example 1: Find the Largest Value",
  "tag": "HOW",
  "body": "One loop over the array, constant work per pass.\nT(n) = c1·n + c2.",
  "code": "for (int i = 1; i < n; i++)\n  ...",
  "explain": "c1 = cost of one pass. c2 = one-time cost...",
  "wrong_right": {
    "wrong": "for (int i = 1; i <= n; i++)   // as on the source slide",
    "right": "for (int i = 1; i < n; i++)",
    "reason": "Off-by-one: i <= n reads array[n], past the end."
  },
  "quick_check": { "q": "Last valid index of an array of size n?", "a": "n-1." },
  "images": [
    { "src": "img/example.svg",
      "caption": { "en": "What the picture shows (redrawn from p. 40).",
                   "id": "Apa yang ditunjukkan gambar (digambar ulang dari hlm. 40)." } }
  ],
  "id": {
    "chapter": "3. Analisis Algoritma",
    "title": "Contoh 1: Mencari Nilai Terbesar",
    "body": "...",
    "explain": "...",
    "wrong_right_reason": "...",
    "quick_check": { "q": "...", "a": "..." }
  }
}
```

| Field | Required? | Notes |
|---|---|---|
| `chapter`, `title`, `tag`, `body` | yes | `body` uses `\n` for line breaks |
| `quick_check` | yes | one question per concept |
| `code` | optional | shown in a code box; must compile |
| `explain` | optional | for anything subtle |
| `wrong_right` | optional | `wrong`, `right`, `reason` |
| `images` | optional | list of figures, paths relative to the subject folder |
| `formula` | optional | list of LaTeX strings, typeset by KaTeX in a box under the body (see [Formulas](#formulas)) |
| `demo` | optional | name of an interactive demo in `demos.js`, e.g. `"bayes"` (see [Interactive demos](#interactive-demos)) |
| `practice` | optional | homework this slide prepares for, e.g. `"H01 Q3"`; shown as a small tag. Never the answer. |
| `id` | yes | Indonesian versions of the text fields. `code` and `wrong_right.wrong/right` are **not** repeated here. If `explain` or `wrong_right` exists in English, it must exist in `id` too. |

---

## `quiz.json` format

A list of chapters, each holding its questions:

```json
[
  {
    "chapter": { "en": "Chapter 1. Data Structures and Algorithms",
                 "id": "Bab 1. Struktur Data dan Algoritma" },
    "note": { "en": "[NOTE] optional message shown above the quiz",
              "id": "[NOTE] pesan opsional di atas kuis" },
    "questions": [
      {
        "source": "p. 14",
        "q": { "en": "A social network is modelled with which data structure?",
               "id": "Jejaring sosial dimodelkan dengan struktur data apa?" },
        "options": [
          { "en": "Graph", "id": "Graph" },
          { "en": "List",  "id": "List" },
          { "en": "Tree",  "id": "Tree" }
        ],
        "answer": 0,
        "why": { "en": "Page 14: Social network → Graph.",
                 "id": "Halaman 14: Jejaring sosial → Graph." }
      }
    ]
  }
]
```

- **`answer` counts from 0**: `0` = first option, `1` = second, and so on.
  ⚠️ If you reorder the options, update `answer` too.
- Mix up where the right answer sits; don't always make it the first option.
- `why` explains the right answer, and ideally why the tempting wrong one is wrong.
- `code` (optional) shows a code snippet under the question.
- Questions that are not from the PPT get `[ADDED]` in `source`.
- A **fill-in** question has `"accept": ["答案", ...]` instead of `options` and `answer`: the student types the
  answer, and it is marked right if it matches any accepted answer (spaces and punctuation are ignored).
  Put the best answer first; it is shown when the student is wrong.
- An **open** question has `"model": {"en", "id"}` instead: the student types freely, then sees the sample
  answer. It is not scored.
- Aim for about 10 questions per chapter.

---

## Comprehensive Chinese A

The 汉字 and pinyin of a slide are the same in both languages, so they are written once in
`tools/chinese/lessonN.py`. `cclib.py` stores them as two extra slide fields that `index.html` draws:

- `word`: new-word boxes, `{hz, py, pos: {en, id}, mean: {en, id}}`
- `zh`: Chinese lines, `{sp?, hz, py, tr: {en, id}}`; `sp` is the speaker, split off a line like `张东：…`

`build.py` closes every lesson with a `vocab` slide: all words from its `word` boxes in one list.

Only the translations follow the language switch. The midterm review (`review.py`) and the mock exam
(`mock.py`) are quiz chapters only, without slides. Quiz questions whose `source` mentions 课文 or 阅读 get
that story attached automatically (`stories` in `quiz.json`), built from the lesson's own 课文/阅读 slides. Edit the lesson file, not the JSON, then run:

```bash
python3 tools/chinese/build.py
```

**Exercises follow the PPT exactly.** Each quiz question keeps the format of the exercise it comes from,
and nothing is added that the PPT doesn't have:

| In the PPT | On the site |
|---|---|
| 选词填空 with a word box (e.g. `A.不 没(有)`, `B.再 又`) | typed fill-in **with** that word box, words in the PPT's order |
| 用"就"或"才"填空, 用"上、成、到"填空 (the words are in the instruction) | typed fill-in with those words |
| a blank with no word box (课文 dialogue blanks, 用结果补语填空, picture blanks) | typed fill-in, **no** word box |
| 选择正确答案 with A/B/C options, 判断正误 ✓/✗ | multiple choice with the same options |
| 改错, 完成句子, 回答问题 | typed answer (改错, short answers) or open answer with a sample (free sentences) |
| a 课文/阅读 question with the answer written under it | typed answer for a short answer, open answer (the PPT's answer as the sample) for a long one; the story is shown above |
| an example or rule on a grammar page (not an exercise) | no quiz question |

Don't turn an exercise into another format (for example a 填空 into multiple choice), don't invent
options or word boxes, and don't write extra instructions. If an exercise can't work the same way on a
page, keep it as close as possible and say so in a `[NOTE]`.

The teacher's PDFs are images, so everything is typed by hand from the pages. The vocabulary pinyin is the
teacher's. Sentence pinyin and sentence translations are added for the site, and the first slide of each
lesson says so. Use full-width Chinese punctuation in 汉字 lines.

**Lessons 7–11 come from the teacher's final review PPT** (`A班期末复习PPT.pptx`). Its exercises and 课文
are photos of textbook pages, so they are retyped as data in `tools/chinese/f7.py`–`f11.py`; `final.py`
turns each into slides (生词 → 选词填空 → 课文 → 语法 → 练习 → 改错, answers behind **Show**) and a quiz in
the final mock paper's order (一 选词填空 … 七 阅读理解). `fmock.py` is the final mock paper
(`汉语教程MOCK.doc`) itself, quiz only (`finalmock.py`); it has no key, so its answers are the PPT's for the
same questions, and answers written for the site are marked `[ADDED]`. The pictures in
`comprehensive-chinese-a/img/` are cartoons and photos from that PPT, shrunk to 560 px.

After a typed question of these lessons or the mock is answered, the card shows the answer word's meaning and the
sentence's translation (`mean` in `quiz.json`), written for the site in `tools/chinese/meanings.py` and
`data/quiz_tr.json`. A new question without one stops the build and is named in the error.

In these lessons the closed fill-in **slides** are word cards to drag or tap (`bank` in `slides.json`), also where
the PPT has no word box (跟/比, 结果补语): the cards are then the exercise's own answers, plus the other right words
in `alt`. The **quiz** has cards only where the exercise names its words, so 结果补语 stays typed, as on the exam.

Sentence pinyin for these lessons is generated once (pypinyin + jieba) into `data/pinyin_final.json`;
fix a wrong reading there. The word boxes still come from the classmate's study guide (`guide.py`,
`data/lesson7-11.json`, Serbian translated in `data/trN.json`), because they are the textbook's own
word lists.

---

## Figures

Figures are SVG files in the subject's `img/` folder. They should not set their own colours.
Instead they use these CSS classes, which `index.html` colours for light and dark mode:

| Class | Looks like |
|---|---|
| `t` / `m` | normal text / grey text |
| `box`, `box empty`, `box found` | cell / dashed empty cell / green "found" cell |
| `ax`, `grid`, `edge` | axis lines / grid lines / tree or graph edges |
| `node` | graph node circle |
| `hl`, `ahead` | highlighted arrow line / its arrow head |
| `curve c1` … `curve c6` | chart lines in 6 colours (`text.c1` etc. for their labels) |
| `cell`, `cell on` | grid square / filled grid square |

For Data Structure, the figures are generated by a script, so edit the script, not the SVGs:

```bash
python3 tools/figures.py
```

The step-by-step explanations on every Data Structure slide (all chapters) are in `tools/data-structure/lessons/*.txt`;
`lessons.py` wraps each slide's own text in them (format at the top of that file) and `lessonfigs.py` draws their
figures. Draw every figure at most 340 wide, so it fits a 360 px phone without scrolling sideways (stack parts if
needed). The slide's title, body, code and old explanation stay word for word, and the added part is marked `[ADDED]`.
Keep the added steps short: they sit in the same section as the slide's own text, so don't repeat the body, the old
example or the figure. `@skip example` hides an old example that the steps already work through.
Edit those files, then run `build.py`. Every slide must have an explanation in both languages or the build stops.

Chapters 1–3 of Data Structure are hand-written in `slides.json` and `quiz.json`. Chapters 4–7, 9–11 and the
two exam-review quizzes come from `tools/data-structure/` (one file per chapter, `exams.py` for Paper A and B).
Run `python3 tools/data-structure/build.py`: it keeps chapters 1–3 as they are, replaces only its own chapters,
and draws their figures. Chapters 9 and 10 follow the teacher's PPT (sources are PPT page numbers). No PPT was
available for 4–7 and 11, so they are written from a classmate's study guide and the textbook, and their first
slide says so in a `[NOTE]`. Chapter 8 (file processing) is not covered yet.

All of Statistics is built by `tools/statistics/`. S01–S05 were written by hand and their text lives in
`tools/statistics/s01-s05.json`; S06–S14 have one file per lecture (`statlib.py` draws the charts and reuses the Data
Structure slide helpers). Run `python3 tools/statistics/build.py`, and edit those sources, never the JSON in
`statistics-probability/`, which the build overwrites. Their source is a
set of condensed summaries of the teacher's lecture slides, so sources read "S06 summary p. N"; quiz questions marked
[ADDED] are extra practice written for the site.
Formulas inside the text get the math font: the builder finds them (`auto_math` in `build.py`) and writes them as
`$…$` LaTeX, which the site typesets with KaTeX because the subject has `math: true` in `SUBJECTS`. Other subjects
keep plain text, so a price like "$343" in Java stays as it is.
When math changes the text of an S01–S05 slide or question, the builder stores its old text in `key`, and the site
computes the id from `key`, so bookmarks and progress saved before the change still match.

For a new subject, add your figure functions to `tools/figures.py` the same way, or make a similar script.
Draw from the PPT's own data, and caption it "redrawn from p. X" (or `[ADDED]` if it's new).

---

## Homework

Each subject can have a **Homework practice** page and a **Homework solutions** page (PDFs).
Both are generated from one source file per subject in `tools/homework/`:

| File | Content |
|---|---|
| `phys_hw01.py` … `phys_hw05.py` | College Physics HW01, HW02, HW04, HW05 (official answer keys) |
| `stats_hw.py` | Statistics H01, H02 (solutions written for the site, marked [ADDED]) |
| `dl_hw.py` | Digital Logic PS1–PS5 (solutions written for the site, marked [ADDED]) |
| `dl_figs.py` | draws the PS5 PLA figure (`python3 tools/homework/dl_figs.py .`) |
| `hwlib.py` | helpers: `M(...)` multiple-choice item, `P(...)` problem with `part(...)`s |
| `hwbuild.py` | builds `<subject>/homework.json`, copies figures, prints the PDFs with Chrome |

Text can contain LaTeX between `$…$` (inline) or `$$…$$` (display), and `**bold**`.
Every solution should say **why** the method is used (`method=` for problem parts).

To change a solution or add a homework set: edit the source file, then from the repo root run

```bash
python3 tools/homework/hwbuild.py .
```

It regenerates `homework.json` and every PDF. Add subject ids to rebuild only those
(`python3 tools/homework/hwbuild.py . digital-logic`), so other subjects' PDFs don't change.
Code blocks in a solution go between ```` ``` ```` lines, and a part can carry its own figure with
`part(..., fig="homework/img/x.svg")`. Check the answers in code before publishing, and if the
official solution has a slip, keep the official answer but explain it in a **[NOTE]**.

---

## Formulas

Key formulas go in a slide's `formula` list as LaTeX, one line per entry. KaTeX draws them as real
fractions, roots and integrals in a box under the body:

```json
"formula": [
  "F = k\\,\\frac{|q_1|\\,|q_2|}{r^2}",
  "\\varepsilon_0 = 8.85\\times10^{-12}\\ \\mathrm{C^2/(N\\,m^2)}"
]
```

- In JSON every backslash is doubled: `\\frac`, not `\frac`.
- Keep each line short enough for a phone (split long ones into several entries).
- Use `\dfrac` / `\dbinom` when a fraction sits inside another fraction, so it stays readable.
- Keep the plain-text version in `body` too; the formula box is the tidy, typeset copy.
- Check that every formula renders: open the page and run this in the browser console
  (it prints the titles of any formula with a LaTeX mistake):

```js
for (const sub of ["data-structure", "statistics-probability", "college-physics-2"])
  for (const s of await fetch(sub + "/slides.json").then(r => r.json()))
    for (const tex of s.formula || [])
      try { katex.renderToString(tex, { throwOnError: true }); } catch (e) { console.log(sub, s.title, e.message); }
```

---

## Interactive demos

A slide with `"demo": "<name>"` gets a live widget under it ("▶ Try it"). Demos live in `demos.js`:

| Name | Slide | What it shows |
|---|---|---|
| `mean-median` | S01 Mean or Median? | drag one value: the mean moves, the median doesn't |
| `spread` | S01 Variance and SD | deviations, Sxx, s², s update as you move values |
| `long-run` | S02 Relative Frequency | real random flips; the running share settles near P(A) |
| `venn` | S02 General Addition Rule | sliders for P(A), P(B), P(A∩B); shades union / exactly one / neither |
| `order-or-not` | S03 Combinations | 60 officer lists collapse into 10 delegate groups |
| `bayes` | S04 Likelihood ≠ Posterior | 1000 people; why a good test can still give a low P(D \| +) |
| `pmf-cdf` | S05 The CDF | edit the pmf, the cdf steps follow; P(a ≤ Y ≤ b) = F(b) − F(a − 1) |
| `coulomb` | Ch 21 Coulomb's Law | change q₁, q₂, r; force arrows and the 1/r² curve |
| `field-explorer` | Ch 22 Field Lines | drag charges and a probe; field lines, each E vector and the vector sum |
| `dipole-axis` | Ch 22 Dipole Field | exact field vs 2kp/z³ on a log scale |
| `ink-jet` | Ch 22 Ink-Jet Printing | fire a drop between the plates; y = QEL²/(2mvₓ²) |
| `dipole-field` | Ch 22 Dipole in a Field | rotate or release the dipole; τ = pE sinθ, U = −pE cosθ |
| `layers` | Mobile Dev ch 1 | animated request travelling down the five Android layers and back (photo, location, video) |
| `lifecycle` | Mobile Dev ch 3 | press Home / Back / Rotate and watch the callbacks; a variable is lost, SharedPreferences is kept |
| `xml-activity` | Mobile Dev ch 4 | decide for 8 changes whether they belong in XML or the Activity; the phone updates |
| `parking` | Mobile Dev ch 5 | the 5-step event pattern lights up as you tap Calculate (empty, abc, 0, -2, 3) |
| `study-planner` | Mobile Dev ch 6 | TimePickerDialog + Save Plan; close and reopen the app with or without SharedPreferences |
| `flux-loop` | Ch 23 Flux | tilt a loop; Φ = EA cosθ goes +, 0, − |
| `gauss` | Ch 23 Gauss' Law | drag a Gaussian sphere; numerically integrated ∮E·dA vs q_enc/ε₀ |
| `spheres` | Ch 23 Spherical Symmetry | E(r) for shell, solid sphere, and sphere + conducting shell |
| `accelerate` | Ch 24 Accelerating Through 100 V | electron vs proton race; v = √(2qΔV/m) |
| `equipotential` | Ch 24 Equipotential Surfaces | equipotential contours + field lines; 12-electron ring even vs 120° arc |
| `potential-sphere` | Ch 24 Potential of a Charged Sphere | E(r) and V(r): conductor (V flat inside) vs solid sphere |
| `e-from-v` | Ch 24 Field from the Potential | tangent to V(x) gives Eₓ = −dV/dx |
| `assemble` | Ch 24 Potential Energy of a System | bring 3 charges in from ∞; work adds to −17 mJ |
| `base-convert` | DL Ch 2 Converting Between Bases | exact base 2/3/8/10/13/16 conversion, fractions too, with the division steps |
| `truth-table` | DL Ch 4 Theorems, Minterms | type two expressions; truth table, Σ lists, and whether they are equivalent |
| `kmap` | DL Ch 4 K-maps, Don't-Cares | click cells (1 / d); exact minimal sum with the groups marked |
| `decoder-mux` | DL Ch 6 Decoders, MUX | 74x138 with enables + NAND function builder; 8:1 MUX as a function generator |
| `vhdl-loop` | DL Ch 5–6 loops | step through CONV_INTEGER, CONV_STD_LOGIC_VECTOR, parity9 and prime9 |
| `ds-growth` | DS Ch 3 Growth Rates | drag n; six functions sorted by size, with the time they would take |
| `ds-binary` | DS Ch 3, 9 Binary Search | the slide's code step by step; l, r, i and the thrown-away boxes |
| `ds-fence`, `ds-stack`, `ds-queue` | DS Ch 4 | press the operations; the queue is circular with front / rear as in the slides |
| `ds-traversal`, `ds-heap` | DS Ch 5 | pre/in/post/level order step by step; insert and removemax on tree + array |
| `ds-sort-…` | DS Ch 7 | insertion, bubble, selection, shell, merge, quick, heap on your own numbers |
| `ds-hash` | DS Ch 9 Insert and Search Exercise | the PPT p. 56 exercise with linear, quadratic and double probing |
| `ds-dfs`, `ds-bfs`, `ds-dijkstra`, `ds-prim`, `ds-kruskal` | DS Ch 11 | the 2024 Paper B graph, one step at a time |

**Phones:** a wide SVG has to be scrolled sideways on a phone. If a demo's drawing is wider than about 340 units, give it a
second layout: `const ph = onPhone()`, a `W` of about 300, and `phoneBox(W, H)` instead of `svgBox(W, H)` (stack side-by-side
parts, keep text at 11 or more). Don't give an SVG shape the class `bar`: that is the site's top bar and it overrides the height.

To add one, write a function in `demos.js`:

```js
DEMOS["my-demo"] = function (root, lang) {
  const { t, num } = makeT(lang);        // t("English", "Indonesia"), num(0.5) → "0.50" / "0,50"
  // build controls with slider() / button(), draw with s("svg"...), append everything to root
};
```

Rules for demos:
- **Start from the slide's own example** (same numbers), so the demo and the slide agree.
- **Show the formula with the live numbers**, not just a picture.
- **Never fake randomness.** A simulation must use real random draws, triggered by the student.
- Use the CSS classes from [Figures](#figures) for colours, so it works in light and dark mode.
- Put text through `fill(node, ...)`, not `replaceChildren`, which prints `null` for empty slots.

---

## Testing before you push

The page loads JSON files, so double-clicking `index.html` won't work.
Run a small local server from the repo folder instead:

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000 and check:
- [ ] the subject shows up on the home page, with its chapters and slide count
- [ ] every slide opens, in both 🇬🇧 English and 🇮🇩 Bahasa Indonesia
- [ ] figures show up and are readable in dark and light mode, and on a phone-width window
- [ ] each quiz marks the right answer as correct
- [ ] every demo opens, its numbers match the slide's example, and nothing shows `null`
- [ ] the JSON is valid: `python3 -m json.tool your-folder/slides.json > /dev/null`
- [ ] VHDL code compiles: paste it into a file and run `ghdl -a --std=08 file.vhd` (a test bench with
      `assert`s is even better). Fix the teacher's typos in the code and explain them in a **[NOTE]**.

---

## Working together

- Work on a **branch** and open a **pull request**. Don't push straight to `main`,
  because `main` is the live site.
- The other person reviews the PR against the content rules above before merging.
- One subject per PR keeps reviews easy.

---

## Making slides with an AI assistant

You can turn a PPT into `slides.json` with an AI assistant. Give it the PPT text and this prompt,
then **check everything it writes against the PPT**: it can make mistakes.

```
Turn my teacher's source material into slides for a [SUBJECT] lesson.

Rules:
1. FAITHFUL FIRST. Teach ONLY what's in the source. Never invent facts.
   If the source is unclear or incomplete, write a [NOTE] instead of guessing.
   Tag anything helpful that is NOT in the source with [ADDED].
2. ACCURACY. Every code example must be correct and runnable. Show error-prone
   points (off-by-one, scope, missing return, precedence) explicitly.
3. ONE IDEA PER SLIDE: short title + a tag (WHAT/HOW/WHY/REMEMBER) + body of
   ~40 words max, optional code.
4. TEACH THE HARD PARTS: add an "explain" in plain language for subtle points.
5. SHOW MISTAKES: "wrong_right" with wrong, right and a one-line reason.
6. ACTIVE RECALL: end each concept with one quick_check question + answer.
7. BILINGUAL: English + Bahasa Indonesia, in the "id" field.

Output JSON matching the slides.json format in this repo's README.
```

---

## Credits

Slide content is based on our lecturers' course materials. Each subject page names its textbook
when the course slides do. Figures are redrawn for this site.

---

## Mobile Application Development

The slides, quizzes and demos are written in `tools/mobile-development/` (`slides_src.py`, `quiz_src.py`,
`demos_mobile.js`). Edit those, then run:

```bash
python3 tools/mobile-development/build.py
```

It rewrites `mobile-development/slides.json` and `quiz.json`, and copies `demos_mobile.js` into `demos.js` between
the `<mobile-demos>` markers. Quiz options are shuffled with a fixed seed, so `answer` is always computed for you.

- Sources: the teacher's Android Architecture PPT, the Mobile Application Architecture deck, the SCUT lecture and the
  five class-practice guides. Anything else is marked `[ADDED]`.
- **Mock Exam (teacher's paper)**: Section A (10 MCQ) as written by the teacher; Q11-Q13 are open questions whose
  model answers were written for this site (`[ADDED]`).
- **Mock Test (AI-made practice)**: new questions in the same style, all `[ADDED]`.
