// "Belajar" decks: one topic per screen, like a class lecture viewer, with the tutor-style text.
// Data: <subject>/learn.json = [{chapter, title, sub, slides: [{title, kind?, sub?, blocks: [...]}]}],
// built by tools/java-programming/make_learn.py (every Java snippet run with the JDK first) and
// tools/digital-logic/make_learn.py (every number, Boolean step and K-map checked by logic.py first).
// Routes:  #/<subject>/learn            the chapter list
//          #/<subject>/learn/<ch>/<n>   slide n of chapter ch
//          #/<subject>/lecture[/<ch>/<n>]  the same viewer for <subject>/lecture.json (lecture chapters written tutor-style)
// Uses el, lessonText, lessonInline, codeText, traceBox, load, topbar, row, ui and lang from index.html.

const LX = {
  en: { title: "Learn like the tutor", sub: n => n + " chapters · one topic per screen", slides: n => n + " slides",
        search: "Search all chapters…", none: "Nothing found.", close: "Close", menu: "Slides", start: "Start",
        chapter: n => "CHAPTER " + n, check: "Check", right: "✅ Right.", wrong: "❌ Not quite.", out: "Output",
        tutor: "Tutor", trap: "⚠️ Exam trap", goals: "After this chapter you can:", hits: n => n + " slides" },
  id: { title: "Belajar ala tutor", sub: n => n + " bab · satu topik per layar", slides: n => n + " slide",
        search: "Cari di semua bab…", none: "Gak ketemu.", close: "Tutup", menu: "Daftar slide", start: "Mulai",
        chapter: n => "BAB " + n, check: "Periksa", right: "✅ Bener.", wrong: "❌ Belum tepat.", out: "Output",
        tutor: "Tutor", trap: "⚠️ Jebakan ujian", goals: "Abis bab ini lu bisa:", hits: n => n + " slide" },
};
const lx = () => LX[lang] || LX.en;
const lxCh = d => d.unit ? d.unit + " " + d.chapter : lx().chapter(d.chapter);  // a deck can say "PR 3" instead of "BAB 3"
let lxView = "learn";  // "learn" or "lecture": which deck file the viewer is showing, and the route it links to
// The decks in the current language: <view>.en.json replaces the chapters it has, the rest stay as <view>.json.
async function lxDecks(subject) {
  const decks = await load(subject.id, lxView);
  const en = decks && lang === "en" && await load(subject.id, lxView + ".en");
  return en ? decks.map(d => en.find(e => e.chapter === d.chapter) || d) : decks;
}
let lxQuery = "";  // the search words, highlighted on the slide that was opened from a search result

async function renderLearnList(subject, view = "learn") {
  lxView = view;
  const decks = await lxDecks(subject);
  if (!decks) return renderSubject(subject);
  // Lecture chapters not rewritten yet still open in the old slide viewer.
  const old = view === "lecture" ? chaptersOf(await load(subject.id, "slides") || []).filter(c => !decks.some(d => d.chapter === parseInt(c.key))) : [];
  app.replaceChildren(topbar("#/" + subject.id, "← " + subject.name), el("h1", {}, view === "lecture" ? ui().lectures : lx().title),
    el("p", { class: "muted" }, decks[0].unit ? lx().sub(decks.length).replace(/^\d+ \S+/, decks.length + " " + decks[0].unit) : lx().sub(decks.length)),
    el("div", { class: "rows" }, ...decks.map(d =>
      row("#/" + subject.id + "/" + view + "/" + d.chapter + "/1", ICON_LECTURE, lxCh(d) + " · " + d.title, d.sub + " · " + lx().slides(d.slides.length))),
      ...old.map(c => row("#/" + subject.id + "/slides/" + (c.start + 1), ICON_LECTURE, c.name, ui().slides(c.count)))));
}

async function renderLearn(subject, ch, n, view = "learn") {
  lxView = view;
  const decks = await lxDecks(subject);
  const deck = decks && decks.find(d => d.chapter === ch);
  if (!deck) return renderLearnList(subject, view);
  const i = Math.min(Math.max(n - 1, 0), deck.slides.length - 1), s = deck.slides[i];
  const go = k => { location.hash = "#/" + subject.id + "/" + lxView + "/" + ch + "/" + (k + 1); };
  const prev = deck.slides[i - 1], next = deck.slides[i + 1];

  const drawer = lxDrawer(subject, decks, deck, i);
  const card = el("article", { class: "lx-card" + (s.kind === "section" ? " lx-section" : "") },
    ...(s.kind === "section"
      ? [el("div", { class: "lx-badge" }, String(ch)), el("div", { class: "lx-kicker" }, lxCh(deck)),
         el("h2", {}, s.title), s.sub ? el("p", { class: "lx-sub" }, lessonInline(s.sub)) : null]
      : [el("div", { class: "lx-kicker" }, lxCh(deck) + " · " + (i + 1) + " / " + deck.slides.length),
         el("h2", {}, s.title)])
  );
  for (const b of s.blocks || []) card.append(lxBlock(b, subject));

  const navBtn = (k, label, cls) => el("button", { class: "lx-go " + cls, onclick: () => go(k) }, label);
  app.replaceChildren(el("div", { class: "lx" },
    el("div", { class: "lx-bar" },
      el("button", { class: "lx-icon", "aria-label": lx().menu, onclick: () => drawer.open() }, "☰"),
      el("b", { class: "lx-title" }, deck.title),
      el("span", { class: "lx-count" }, gotoBox(i + 1, deck.slides.length, k => go(k - 1))),
      el("button", { class: "lx-icon", "aria-label": lx().close, onclick: () => { location.hash = "#/" + subject.id + "/" + lxView; } }, "✕")),
    el("div", { class: "lx-prog" }, el("i", { style: "width:" + (100 * (i + 1) / deck.slides.length) + "%" })),
    card,
    el("div", { class: "lx-nav" },
      prev ? navBtn(i - 1, "‹ " + prev.title, "back") : el("span"),
      next ? navBtn(i + 1, next.title + " ›", "primary") : el("button", { class: "lx-go primary", onclick: () => { location.hash = "#/" + subject.id + "/" + lxView; } }, "✓ " + lx().close)),
    drawer.node));

  if (lxQuery) lxMark(card, lxQuery);
  lxQuery = "";
  document.onkeydown = e => {
    const typing = /INPUT|TEXTAREA/.test(document.activeElement.tagName);
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k" || (e.key === "/" && !typing)) { e.preventDefault(); drawer.open(); }
    else if (e.key === "Escape") drawer.close();
    else if (typing) return;
    else if (e.key === "ArrowRight" && next) go(i + 1);
    else if (e.key === "ArrowLeft" && prev) go(i - 1);
  };
}

function lxBlock(b, subject) {
  switch (b.t) {
    case "figure": return el("figure", { class: "lx-fig" },
      el("a", { href: subject.id + "/" + b.src, target: "_blank" }, el("img", { class: "hwfig", src: subject.id + "/" + b.src, alt: b.caption || "figure" })),
      b.caption ? el("figcaption", {}, b.caption) : null);
    case "md": return el("div", { class: "lx-md" }, lessonText(b.md));
    case "tutor": return el("div", { class: "lx-tutor" }, el("span", { class: "lx-face", "aria-hidden": "true" }, "🧑‍🏫"),
                            el("div", {}, el("b", {}, lx().tutor), lessonText(b.md)));
    case "trap": return el("div", { class: "lx-trap" }, el("b", {}, lx().trap), lessonText(b.md));
    case "goals": return el("div", { class: "lx-goals" }, el("b", {}, lx().goals),
                            el("ul", {}, ...b.items.map(x => el("li", {}, lessonInline(x)))));
    case "code": return el("div", { class: "lx-code" }, b.label ? el("div", { class: "lx-label" }, b.label) : null,
                           el("pre", {}, b.code),
                           b.out != null ? el("div", { class: "lx-out" }, el("span", {}, lx().out), el("pre", {}, b.out)) : null);
    case "compare": return el("div", { class: "lx-compare" }, ...b.items.map(x =>
                              el("div", { class: "lx-cmp " + x.kind }, el("div", { class: "lx-label" }, (x.kind === "bad" ? "✗ " : "✓ ") + x.label),
                                el("pre", {}, x.code), x.out != null ? el("div", { class: "lx-out" }, el("span", {}, lx().out), el("pre", {}, x.out)) : null)));
    case "cards": return el("div", { class: "lx-cards" }, ...b.items.map(x =>
                            el("div", { class: "lx-c" }, el("b", {}, lessonInline(x.title)), el("div", {}, lessonInline(x.text)))));
    case "flow": return el("div", { class: "lx-flow" }, ...b.items.map((x, k) =>
                           el("div", { class: "lx-step" }, el("span", {}, String(k + 1)), el("div", {}, lessonInline(x)))));
    case "trace": return traceBox(b.trace);
    case "quiz": return lxQuiz(b);
    case "kmap": return lxKmap(b);
    case "circuit": return lxCircuit(b);
    case "mux": return lxMux(b);
    case "pla": return lxPla(b);
    case "fsm": return lxFsm(b);
    case "wave": return lxWave(b);
    case "demo": return window.DEMOS && DEMOS[b.demo] ? demoBox(b.demo) : el("div");
  }
  return el("div");
}

// A quick check: pick (one or several), Periksa, then the reason.
function lxQuiz(q) {
  const many = Array.isArray(q.answer), want = [].concat(q.answer).sort().join();
  const picked = new Set(), why = el("div", { class: "lx-why" });
  const btns = q.options.map((o, k) => el("button", { class: "lx-opt", onclick: () => {
    if (box.dataset.done) return;
    if (!many) picked.clear();
    picked.has(k) ? picked.delete(k) : picked.add(k);
    btns.forEach((b, j) => b.classList.toggle("on", picked.has(j)));
  } }, String.fromCharCode(65 + k) + ". ", lessonInline(o)));
  const check = el("button", { class: "primary", onclick: () => {
    if (!picked.size) return;
    box.dataset.done = "1";
    const ok = [...picked].sort().join() === want;
    btns.forEach((b, j) => b.classList.add([].concat(q.answer).includes(j) ? "right" : picked.has(j) ? "wrong" : "dim"));
    why.replaceChildren(el("b", {}, ok ? lx().right : lx().wrong), lessonText(q.why));
    check.remove();
  } }, lx().check);
  const box = el("div", { class: "lx-quiz" }, el("div", { class: "lx-q" }, lessonInline(q.q)),
    q.code ? el("pre", {}, q.code) : null, el("div", { class: "lx-opts" }, ...btns), check, why);
  return box;
}

// Animated K-map: step 1 shows the empty map with minterm numbers, step 2 fills in the 1s and don't cares,
// then each group lights up in its own colour and adds its term to F. Same ◀ ▶ Play controls as the trace box.
// Layout like the K-map demo: rows = the first variable(s) (2 of 4, else 1), columns = the rest, in Gray order.
function lxKmap(b) {
  const n = b.vars.length, rb = n === 4 ? 2 : 1, cb = n - rb, GRAY = [0, 1, 3, 2];
  const rows = rb === 2 ? GRAY : [0, 1], cols = cb === 2 ? GRAY : [0, 1];
  const bits = (v, k) => v.toString(2).padStart(k, "0");
  const on = new Set(b.on), dc = new Set(b.dc), G = b.groups, last = G.length + 1;
  const col = k => "var(--c" + (k % 6 + 1) + ")";
  const cells = {};
  const grid = el("div", { class: "km-grid", style: "grid-template-columns: auto repeat(" + cols.length + ", minmax(42px, 58px))" },
    el("div", { class: "km-corner" }, b.vars.slice(0, rb).join("") + " \\ " + b.vars.slice(rb).join("")),
    ...cols.map(c => el("div", { class: "km-head" }, bits(c, cb))),
    ...rows.flatMap(r => [el("div", { class: "km-head" }, bits(r, rb)), ...cols.map(c => {
      const m = (r << cb) | c;
      return cells[m] = el("div", { class: "km-cell" }, el("small", {}, String(m)), el("b", {}));
    })]));
  const f = el("div", { class: "km-f" }), note = el("div", { class: "tr-note" }), count = el("span", { class: "tr-count muted" });
  let i = 0, timer = null;
  const show = () => {
    for (const [m, c] of Object.entries(cells)) {
      const val = i >= 1 ? (on.has(+m) ? "1" : dc.has(+m) ? "d" : "") : "";
      c.lastChild.textContent = val;
      c.classList.toggle("pop", i === 1 && val !== "");
      const mine = G.map((g, k) => k).filter(k => k <= i - 2 && G[k].cells.includes(+m));
      c.style.boxShadow = mine.map((k, j) => "inset 0 0 0 " + (3 * (j + 1)) + "px " + col(k)).join(", ");
      const cur = i >= 2 && G[i - 2].cells.includes(+m);
      c.style.background = cur ? "color-mix(in srgb, " + col(i - 2) + " 30%, transparent)" : "";
      c.classList.toggle("flash", cur);
    }
    const done = G.slice(0, Math.max(0, i - 1));
    f.replaceChildren(el("span", {}, "F = "), ...(done.length ? done.flatMap((g, k) => [k ? " + " : "", el("b", { style: "color:" + col(k) }, g.term)]) : [el("span", { class: "muted" }, "…")]));
    note.replaceChildren(lessonInline(i === 0 ? (lang === "id" ? "Peta kosong. Angka kecil di pojok = **nomor minterm**. Perhatiin urutannya 00, 01, **11, 10**."
        : "An empty map. The small number in the corner = the **minterm number**. Note the order 00, 01, **11, 10**.")
      : i === 1 ? (lang === "id" ? "Isi **1** di minterm-nya" + (dc.size ? ", **d** di don't care" : "") + ". Sel kosong = 0."
        : "Put **1** in its minterms" + (dc.size ? ", **d** in the don't cares" : "") + ". An empty cell = 0.")
      : (G[i - 2].note || "") + (i === last && b.note ? " " + b.note : "")));
    count.textContent = ui().trStep(i + 1, last + 1);
    back.disabled = i === 0; fwd.disabled = i === last;
  };
  const stop = () => { clearInterval(timer); timer = null; play.textContent = ui().trPlay; };
  const go = k => { i = Math.max(0, Math.min(last, k)); show(); };
  const back = el("button", { onclick: () => { stop(); go(i - 1); } }, "◀");
  const fwd = el("button", { class: "primary", onclick: () => { stop(); go(i + 1); } }, "▶");
  const play = el("button", { onclick: () => {
    if (timer) return stop();
    if (i === last) go(0);
    play.textContent = ui().trPause;
    timer = setInterval(() => { if (!box.isConnected || i === last) return stop(); go(i + 1); }, 1600);
  } }, ui().trPlay);
  const box = el("div", { class: "trace km" }, el("div", { class: "label" }, "K-map" + (b.title ? " · " + b.title : "")),
    el("div", { class: "km-wrap" }, grid), f, note, el("div", { class: "tr-ctl" }, back, fwd, play, count));
  show();
  return box;
}

// ◀ ▶ Play controls shared by the step-by-step widgets below. show(i) draws step i of n.
function lxStepper(n, show, box, ms = 1500) {
  let i = 0, timer = null;
  const count = el("span", { class: "tr-count muted" });
  const stop = () => { clearInterval(timer); timer = null; play.textContent = ui().trPlay; };
  const go = k => { i = Math.max(0, Math.min(n - 1, k)); show(i); count.textContent = ui().trStep(i + 1, n); back.disabled = i === 0; fwd.disabled = i === n - 1; };
  const back = el("button", { onclick: () => { stop(); go(i - 1); } }, "◀");
  const fwd = el("button", { class: "primary", onclick: () => { stop(); go(i + 1); } }, "▶");
  const play = el("button", { onclick: () => {
    if (timer) return stop();
    if (i === n - 1) go(0);
    play.textContent = ui().trPause;
    timer = setInterval(() => { if (!box.isConnected || i === n - 1) return stop(); go(i + 1); }, ms);
  } }, ui().trPlay);
  return { ctl: el("div", { class: "tr-ctl" }, back, fwd, play, count), go };
}
const lxBit = v => el("span", { class: "lx-bit b" + (v ? 1 : 0) }, v ? "1" : "0");
const LX_GATE = { AND: a => a.every(x => x), OR: a => a.some(x => x), XOR: a => a.filter(x => x).length % 2 === 1, NOT: a => !a[0],
                  NAND: a => !a.every(x => x), NOR: a => !a.some(x => x) };

// Gate network: tap an input to flip it; the gates then light up one after another in the order the signal flows.
// b = {title, inputs: [names], start: {name: 0|1}, gates: [{name, type, ins: [wires], out}], outputs: [wires],
//      notes: {"101": text shown when the inputs are 1, 0, 1}}
function lxCircuit(b) {
  const val = Object.assign({}, b.start);
  const rows = b.gates.map(g => el("div", { class: "cx-row" }));
  const outs = el("div", { class: "cx-outs" }), note = el("div", { class: "tr-note" });
  const btns = b.inputs.map(n => el("button", { class: "cx-in", onclick: () => { val[n] = val[n] ? 0 : 1; draw(true); } }));
  const draw = animate => {
    const w = Object.assign({}, val);
    b.gates.forEach((g, k) => {
      w[g.out] = LX_GATE[g.type](g.ins.map(x => w[x])) ? 1 : 0;
      rows[k].replaceChildren(el("b", {}, g.name), el("span", { class: "cx-type" }, g.type + (g.ins.length > 1 && g.type !== "NOT" ? g.ins.length : "")),
        el("span", { class: "cx-ins" }, "(", ...g.ins.flatMap((x, j) => [j ? ", " : "", x + "=", lxBit(w[x])]), ")"),
        el("span", {}, "→ " + g.out + " = "), lxBit(w[g.out]));
      rows[k].classList.remove("hot");
      if (animate) setTimeout(() => { rows[k].classList.add("hot"); }, 280 * k); else rows[k].classList.add("hot");
    });
    btns.forEach((x, k) => { const n = b.inputs[k]; x.replaceChildren(n + " = ", lxBit(val[n])); });
    outs.replaceChildren(...b.outputs.map(o => el("span", { class: "cx-out" }, o + " = ", lxBit(w[o]))));
    note.replaceChildren(lessonInline((b.notes && b.notes[b.inputs.map(n => w[n]).join("")]) || ""));
  };
  const box = el("div", { class: "trace cx" }, el("div", { class: "label" }, "▶ " + (lang === "id" ? "Klik inputnya" : "Tap the inputs") + (b.title ? " · " + b.title : "")),
    el("div", { class: "cx-btns" }, ...btns), el("div", { class: "cx-gates" }, ...rows), outs, note);
  draw(false);
  return box;
}

// 8-to-1 (or 4-to-1) multiplexer: flip the select and data inputs; the chosen data line lights up and goes to Y.
// b = {title, sel: [names, MSB first], dataVar, data: ["0" | "1" | "D" | "D'" …], vars: [function variables], on: [minterms]}
function lxMux(b) {
  const vars = b.vars, val = Object.fromEntries(vars.map(v => [v, 0]));
  const rows = b.data.map(() => el("div", { class: "mx-row" }));
  const btns = vars.map(v => el("button", { class: "cx-in", onclick: () => { val[v] ^= 1; draw(); } }));
  const out = el("div", { class: "cx-outs" });
  const ev = d => d === "0" ? 0 : d === "1" ? 1 : d.endsWith("'") ? 1 - val[d[0]] : val[d];
  const draw = () => {
    const s = b.sel.reduce((a, v) => a * 2 + val[v], 0);
    rows.forEach((r, k) => {
      r.replaceChildren(el("b", {}, "D" + k), el("span", { class: "mx-sel" }, k.toString(2).padStart(b.sel.length, "0")), el("span", {}, "= " + b.data[k] + " → "), lxBit(ev(b.data[k])));
      r.classList.toggle("on", k === s);
    });
    btns.forEach((x, k) => x.replaceChildren(vars[k] + (b.sel.includes(vars[k]) ? " (S)" : " (data)") + " = ", lxBit(val[vars[k]])));
    const m = vars.reduce((a, v) => a * 2 + val[v], 0), y = ev(b.data[s]), f = b.on.includes(m) ? 1 : 0;
    out.replaceChildren(el("span", { class: "cx-out" }, "Y = D" + s + " = ", lxBit(y)),
      el("span", { class: "muted" }, " · " + vars.join("") + " = " + vars.map(v => val[v]).join("") + " → m" + m + ", F = " + f + (y === f ? " ✓" : " ✗")));
  };
  const box = el("div", { class: "trace cx" }, el("div", { class: "label" }, "▶ MUX" + (b.title ? " · " + b.title : "")),
    el("div", { class: "cx-btns" }, ...btns), el("div", { class: "mx" }, ...rows), out);
  draw();
  return box;
}

// PLA in compact form: input lines (A, A', B, B', …) and outputs as rows, product terms as columns.
// Each step adds one product term: its × marks appear in the AND array and the OR array.
// b = {title, inputs: [names], outputs: [names], terms: [{name, text, lits: {A: 0|1}, outs: [names], note}]}
function lxPla(b) {
  const lines = b.inputs.flatMap(v => [[v, 1], [v, 0]]), T = b.terms;
  const cells = [], heads = T.map(t => el("th", {}, t.name));
  const tbl = el("table", { class: "pla" },
    el("tr", {}, el("th", {}, ""), ...heads),
    ...lines.map(([v, p]) => el("tr", {}, el("th", {}, v + (p ? "" : "'")), ...T.map((t, k) => { const c = el("td", {}); cells.push([c, k, t.lits[v] === p]); return c; }))),
    el("tr", { class: "pla-gap" }, el("td", { colspan: T.length + 1 }, "")),
    ...b.outputs.map(o => el("tr", {}, el("th", {}, o), ...T.map((t, k) => { const c = el("td", {}); cells.push([c, k, t.outs.includes(o)]); return c; }))));
  const fs = el("div", { class: "km-f" }), note = el("div", { class: "tr-note" });
  const box = el("div", { class: "trace" }, el("div", { class: "label" }, "▶ PLA" + (b.title ? " · " + b.title : "")), el("div", { class: "km-wrap" }, tbl), fs, note);
  const st = lxStepper(T.length + 1, i => {
    for (const [c, k, x] of cells) { c.textContent = x && k < i ? "×" : ""; c.classList.toggle("cur", k === i - 1); }
    heads.forEach((h, k) => h.classList.toggle("cur", k === i - 1));
    fs.replaceChildren(...b.outputs.map(o => el("div", {}, o + " = " + (T.slice(0, i).filter(t => t.outs.includes(o)).map(t => t.text).join(" + ") || "…"))));
    note.replaceChildren(lessonInline(i === 0 ? (lang === "id" ? "Baris = garis input (biasa dan komplemen) lalu output. Kolom = product term. × = nyambung."
      : "Rows = the input lines (true and complemented), then the outputs. Columns = product terms. × = connected.") : T[i - 1].note || (T[i - 1].name + " = " + T[i - 1].text)));
  }, box);
  box.append(st.ctl); st.go(0);
  return box;
}

// Clocked state machine: each step is one clock tick. The current state, the input column and the table cell light up.
// b = {title, states: [[name, code]], inputName, cols: [input values], table: {state: {col: [next, z]}}, start, seq: [inputs], notes: [...]}
function lxFsm(b) {
  const nodes = Object.fromEntries(b.states.map(([n, c]) => [n, el("div", { class: "fs-node" }, el("b", {}, n), el("small", {}, c))]));
  const cell = {}, colH = {};
  const tbl = el("table", { class: "fs-tbl" },
    el("tr", {}, el("th", {}, "S \\ " + b.inputName), ...b.cols.map(c => colH[c] = el("th", {}, c))),
    ...b.states.map(([n, c]) => el("tr", {}, el("th", {}, n + " (" + c + ")"), ...b.cols.map(x => cell[n + x] = el("td", {}, b.table[n][x][0] + ", " + b.table[n][x][1])))));
  const hist = el("div", { class: "km-f" }), note = el("div", { class: "tr-note" });
  const path = [b.start];
  b.seq.forEach(x => path.push(b.table[path[path.length - 1]][x][0]));
  const box = el("div", { class: "trace fs" }, el("div", { class: "label" }, "▶ " + (lang === "id" ? "Detak clock" : "Clock ticks") + (b.title ? " · " + b.title : "")),
    el("div", { class: "fs-nodes" }, ...Object.values(nodes)), el("div", { class: "km-wrap" }, tbl), hist, note);
  const st = lxStepper(b.seq.length + 1, i => {
    const s = path[Math.min(i, b.seq.length)], x = b.seq[i];
    for (const [n, d] of Object.entries(nodes)) d.classList.toggle("on", n === s);
    for (const [k, c] of Object.entries(cell)) c.classList.toggle("cur", x !== undefined && k === s + x);
    for (const [k, c] of Object.entries(colH)) c.classList.toggle("cur", k === x);
    hist.replaceChildren(el("span", {}, b.seq.slice(0, i + 1).map((y, k) => path[k] + " --" + y + "/" + b.table[path[k]][y][1] + "→ ").join("") + (i < b.seq.length ? "" : path[i])));
    note.replaceChildren(lessonInline(x === undefined ? (lang === "id" ? "Inputnya habis. Mesin berhenti di **" + s + "**." : "No more input. The machine stops in **" + s + "**.") :
      (b.notes && b.notes[i] ? b.notes[i] + " " : "") + "State **" + s + "**, input " + b.inputName + " = **" + x + "** → output Z = **" + b.table[s][x][1] + "**, "
      + (lang === "id" ? "abis clock pindah ke **" : "after the clock it moves to **") + b.table[s][x][0] + "**."));
  }, box);
  box.append(st.ctl); st.go(0);
  return box;
}

// Timing diagram that grows one clock period per step. b = {title, cols: [labels], signals: [{name, vals}], notes: [...]}
function lxWave(b) {
  const rows = b.signals.map(s => { const bin = s.vals.every(v => v === 0 || v === 1);  // only 0/1 signals get the high/low colour
    return [s, s.vals.map(v => el("td", { class: "wv" + (bin ? " v" + v : "") }, String(v)))]; });
  const heads = b.cols.map(c => el("th", {}, c));
  const tbl = el("table", { class: "wv-tbl" }, el("tr", {}, el("th", {}, ""), ...heads), ...rows.map(([s, cs]) => el("tr", {}, el("th", {}, s.name), ...cs)));
  const note = el("div", { class: "tr-note" });
  const box = el("div", { class: "trace" }, el("div", { class: "label" }, "▶ Timing" + (b.title ? " · " + b.title : "")), el("div", { class: "km-wrap" }, tbl), note);
  const st = lxStepper(b.cols.length, i => {
    rows.forEach(([, cs]) => cs.forEach((c, k) => { c.style.visibility = k <= i ? "" : "hidden"; c.classList.toggle("cur", k === i); }));
    heads.forEach((h, k) => h.classList.toggle("cur", k === i));
    note.replaceChildren(lessonInline((b.notes && b.notes[i]) || ""));
  }, box, 1100);
  box.append(st.ctl); st.go(0);
  return box;
}

// Slide list with a search over every chapter. Typing filters; with words, the hits from all chapters are listed.
function lxDrawer(subject, decks, deck, cur) {
  const input = el("input", { type: "search", class: "lx-search", placeholder: lx().search, "aria-label": lx().search });
  const list = el("div", { class: "lx-list" });
  const node = el("aside", { class: "lx-drawer", hidden: "" },
    el("div", { class: "lx-dhead" }, input, el("button", { class: "lx-icon", "aria-label": lx().close, onclick: () => close() }, "✕")), list);
  const scrim = el("div", { class: "lx-scrim", onclick: () => close() });
  node.prepend(scrim);
  const link = (d, k, title, snip) => el("a", { class: "lx-item" + (d === deck && k === cur ? " on" : ""), href: "#/" + subject.id + "/" + lxView + "/" + d.chapter + "/" + (k + 1),
    onclick: () => { lxQuery = input.value.trim(); } },
    el("span", { class: "lx-no" }, (d === deck ? "" : d.chapter + "·") + (k + 1)),
    el("span", {}, el("span", { class: "lx-it" }, title), snip ? el("span", { class: "lx-snip" }, snip) : null));
  const paint = () => {
    const words = input.value.toLowerCase().split(/\s+/).filter(w => w);
    if (!words.length) return list.replaceChildren(...deck.slides.map((s, k) => link(deck, k, s.title)));
    const hits = [];
    for (const d of decks) d.slides.forEach((s, k) => {
      const text = lxText(s), low = text.toLowerCase();
      if (words.every(w => low.includes(w))) hits.push(link(d, k, (d === deck ? "" : lxCh(d) + " · ") + s.title, lxSnippet(text, words[0])));
    });
    list.replaceChildren(el("div", { class: "lx-hits muted" }, hits.length ? lx().hits(hits.length) : lx().none), ...hits);
    lxMark(list, input.value);
  };
  input.oninput = paint;
  const open = () => { node.hidden = false; paint(); input.focus(); input.select(); const on = list.querySelector(".on"); if (on) on.scrollIntoView({ block: "center" }); };
  const close = () => { node.hidden = true; };
  return { node, open, close };
}

// Everything searchable on a slide, as plain text.
function lxText(s) {
  const parts = [s.title, s.sub || ""];
  for (const b of s.blocks || []) parts.push(b.md || "", b.code || "", b.out || "", b.q || "", b.why || "", b.label || "",
    ...(b.items || []).map(x => typeof x === "string" ? x : [x.title, x.text, x.label, x.code].join(" ")),
    ...(b.options || []), b.trace ? b.trace.code : "");
  return parts.join(" \n ").replace(/[*`]/g, "");
}
function lxSnippet(text, w) {
  const flat = text.replace(/\s+/g, " "), k = flat.toLowerCase().indexOf(w);
  if (k < 0) return "";
  const a = Math.max(0, k - 40);
  return (a ? "…" : "") + flat.slice(a, k + w.length + 60) + "…";
}

// Wrap every search word inside node's text in <mark>, and bring the first one into view.
function lxMark(node, query) {
  const words = query.toLowerCase().split(/\s+/).filter(w => w).map(w => w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"));
  if (!words.length) return;
  const split = new RegExp("(" + words.join("|") + ")", "i"), whole = new RegExp("^(" + words.join("|") + ")$", "i");
  const walker = document.createTreeWalker(node, NodeFilter.SHOW_TEXT), texts = [];
  while (walker.nextNode()) if (split.test(walker.currentNode.nodeValue)) texts.push(walker.currentNode);
  for (const t of texts) {
    const frag = document.createDocumentFragment();
    for (const piece of t.nodeValue.split(new RegExp(split.source, "gi"))) if (piece) frag.append(whole.test(piece) ? el("mark", {}, piece) : piece);
    t.replaceWith(frag);
  }
  const first = node.querySelector("mark");
  if (first && node.classList.contains("lx-card")) requestAnimationFrame(() => first.scrollIntoView({ block: "center" }));
}

document.head.append(el("style", {}, `
  .lx { --lx-navy: #1f2a5c; --lx-kick: #fb923c; max-width: 860px; margin: 0 auto; }
  :root[data-theme="light"] .lx { --lx-kick: #c2410c; }
  .lx-bar { position: sticky; top: var(--bar-h); z-index: 20; display: flex; align-items: center; gap: 10px; padding: 8px 10px;
            background: var(--lx-navy); color: #fff; border-radius: 14px 14px 0 0; }
  .lx-title { flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; font-size: 1.05rem; }
  .lx-count { font-weight: 700; opacity: .85; white-space: nowrap; }
  .lx-count .goto { color: inherit; } .lx-count input { min-height: 36px; color: inherit; background: rgba(255,255,255,.1); border-color: rgba(255,255,255,.25); }
  .lx-icon { min-height: 40px; width: 42px; padding: 0; background: rgba(255,255,255,.1); border-color: transparent; color: inherit; border-radius: 10px; }
  .lx-prog { height: 4px; background: var(--line); } .lx-prog i { display: block; height: 100%; background: var(--lx-kick); transition: width .3s; }
  .lx-card { background: var(--card); border: 1px solid var(--line); border-radius: 0 0 16px 16px; padding: 22px clamp(16px, 4vw, 34px) 26px; box-shadow: var(--shadow); }
  .lx-card > h2 { font-size: 1.6rem; line-height: 1.2; margin: 4px 0 14px; letter-spacing: -.01em; }
  .lx-kicker { color: var(--lx-kick); font-weight: 800; font-size: .78rem; letter-spacing: .08em; }
  .lx-section { text-align: center; padding-top: 40px; padding-bottom: 40px; }
  .lx-section > h2 { font-size: 2rem; }
  .lx-badge { width: 84px; height: 84px; margin: 0 auto 14px; border-radius: 50%; display: grid; place-items: center; font-size: 2.2rem; font-weight: 900;
              color: #fff; background: linear-gradient(135deg, var(--lx-navy), #6d5bd0); }
  .lx-sub { color: var(--muted); font-size: 1.08rem; max-width: 560px; margin: 0 auto; }
  .lx-card > div { margin: 14px 0; }
  .lx-md .lesson p:first-child { margin-top: 0; }
  .lx-fig { margin: 14px 0; } .lx-fig .hwfig, .dx .hwfig { max-width: min(100%, 520px); max-height: 300px; width: auto; margin: 0 auto; box-sizing: border-box; }
  .dx .hwfig { max-height: 220px; }
  .lx-fig figcaption { text-align: center; font-size: .85rem; color: var(--muted); margin-top: 6px; }
  .lx-tutor { display: flex; gap: 12px; align-items: flex-start; background: var(--accent-soft); border-radius: 14px; padding: 12px 14px; }
  .lx-face { font-size: 1.7rem; line-height: 1; }
  .lx-tutor > div { min-width: 0; flex: 1; } .lx-tutor .lesson p { margin: 4px 0; }
  .lx-trap { background: var(--warn-bg); border-left: 4px solid var(--warn); border-radius: 10px; padding: 10px 14px; }
  .lx-trap > b { color: var(--warn); } .lx-trap .lesson p { margin: 4px 0; }
  .lx-goals { background: var(--surface-2); border-radius: 14px; padding: 12px 16px; } .lx-goals ul { margin: 8px 0 0; padding-left: 20px; }
  .lx-label { font-weight: 800; font-size: .85rem; margin-bottom: 6px; }
  .lx pre { background: var(--code-bg); border: 1px solid var(--line); border-radius: 10px; padding: 12px 14px; overflow-x: auto; margin: 0;
            font: .9rem/1.5 ui-monospace, Menlo, Consolas, monospace; }
  .lx-out { margin-top: 6px; } .lx-out span { font-size: .75rem; font-weight: 800; color: var(--muted); letter-spacing: .05em; text-transform: uppercase; }
  .lx-out pre { border-style: dashed; margin-top: 2px; }
  .lx-compare { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 12px; }
  .lx-cmp.bad .lx-label { color: var(--wrong); } .lx-cmp.good .lx-label { color: var(--right); }
  .lx-cmp.bad pre { border-left: 3px solid var(--wrong); } .lx-cmp.good pre { border-left: 3px solid var(--right); }
  .lx-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 10px; }
  .lx-c { background: var(--surface-2); border-radius: 12px; padding: 12px 14px; } .lx-c > b { display: block; margin-bottom: 4px; }
  .lx-flow { display: grid; gap: 8px; } .lx-step { display: flex; gap: 10px; align-items: flex-start; }
  .lx-step > span { flex: none; width: 28px; height: 28px; border-radius: 50%; display: grid; place-items: center; font-weight: 800; font-size: .85rem;
                    background: var(--lx-navy); color: #fff; }
  .lx-quiz { border: 1px solid var(--line); border-radius: 14px; padding: 14px; } .lx-q { font-weight: 700; margin-bottom: 10px; }
  .lx-quiz pre { margin-bottom: 10px; } .lx-opts { display: grid; gap: 8px; margin-bottom: 10px; }
  .lx-opt { text-align: left; } .lx-opt.on { border-color: var(--accent); background: var(--accent-soft); }
  .lx-opt.right { border-color: var(--right); background: var(--right-bg); } .lx-opt.wrong { border-color: var(--wrong); background: var(--wrong-bg); }
  .lx-opt.dim { opacity: .55; } .lx-why .lesson p { margin: 6px 0; }
  .lx-nav { position: sticky; bottom: 0; display: flex; justify-content: space-between; gap: 10px; padding: 12px 0 calc(12px + env(safe-area-inset-bottom)); background: var(--bg); }
  .lx-go { max-width: 48%; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; font-weight: 700; }
  .lx-go.primary { background: var(--lx-navy); color: #fff; border-color: var(--lx-navy); margin-left: auto; }
  .lx-drawer { position: fixed; inset: 0; z-index: 80; }
  .lx-scrim { position: absolute; inset: 0; background: rgba(0,0,0,.45); }
  .lx-dhead, .lx-list { position: relative; width: min(420px, 92vw); background: var(--card); }
  .lx-dhead { display: flex; gap: 8px; padding: 12px; border-bottom: 1px solid var(--line); }
  .lx-dhead .lx-icon { background: var(--surface-2); color: var(--text); }
  .lx-search { flex: 1; min-width: 0; font: inherit; padding: 10px 14px; border-radius: 999px; border: 1px solid var(--line); background: var(--surface-2); color: var(--text); }
  .lx-list { height: calc(100% - 69px); overflow-y: auto; padding: 6px 8px 24px; }
  .lx-item { display: flex; gap: 10px; padding: 10px; border-radius: 10px; color: var(--text); text-decoration: none; }
  .lx-item:hover { background: var(--surface-2); } .lx-item.on { background: var(--accent-soft); font-weight: 700; }
  .lx-no { color: var(--lx-kick); font-weight: 800; min-width: 2.2em; } .lx-it { display: block; }
  .lx-snip { display: block; font-size: .85rem; color: var(--muted); font-weight: 400; margin-top: 2px; }
  .lx-hits { padding: 6px 10px; font-size: .85rem; }
  .km-wrap { overflow-x: auto; margin-top: 8px; }
  .km-grid { display: grid; gap: 4px; width: max-content; font-family: ui-monospace, Menlo, Consolas, monospace; }
  .km-corner { font-size: .8rem; color: var(--muted); align-self: end; padding: 0 6px 4px 0; white-space: nowrap; }
  .km-head { font-weight: 700; text-align: center; align-self: center; padding: 2px 6px; }
  .km-cell { position: relative; aspect-ratio: 1; border: 1px solid var(--line); border-radius: 8px; background: var(--card);
             display: grid; place-items: center; font-size: 1.3rem; transition: background .35s, box-shadow .35s; }
  .km-cell small { position: absolute; top: 3px; left: 5px; font-size: .65rem; color: var(--muted); }
  .km-cell.pop b { animation: km-pop .45s ease-out; } .km-cell.flash { animation: km-flash .7s ease-out; }
  @keyframes km-pop { from { transform: scale(.2); opacity: 0; } to { transform: scale(1); opacity: 1; } }
  @keyframes km-flash { 0% { transform: scale(1); } 40% { transform: scale(1.08); } 100% { transform: scale(1); } }
  .km-f { margin-top: 12px; font: 1.15rem ui-monospace, Menlo, Consolas, monospace; }
  .lx-bit { display: inline-block; min-width: 1.4em; text-align: center; border-radius: 6px; font: 700 .9rem ui-monospace, Menlo, Consolas, monospace; padding: 0 3px; }
  .lx-bit.b1 { background: var(--right); color: #fff; } .lx-bit.b0 { background: var(--surface-2); color: var(--muted); border: 1px solid var(--line); }
  .cx-btns { display: flex; flex-wrap: wrap; gap: 8px; margin: 8px 0; } .cx-in { font-family: ui-monospace, Menlo, Consolas, monospace; }
  .cx-gates, .mx { display: grid; gap: 4px; font: .88rem ui-monospace, Menlo, Consolas, monospace; overflow-x: auto; }
  .cx-row, .mx-row { display: flex; gap: 8px; align-items: center; padding: 4px 8px; border-radius: 8px; border: 1px solid var(--line); background: var(--card);
                     opacity: .45; transition: opacity .3s, background .3s; flex-wrap: wrap; }
  .cx-row.hot { opacity: 1; } .mx-row { opacity: .6; } .mx-row.on { opacity: 1; background: var(--accent-soft); border-color: var(--accent); }
  .cx-type, .mx-sel { color: var(--muted); } .cx-outs { margin-top: 10px; display: flex; flex-wrap: wrap; gap: 14px; align-items: center; font: 1.05rem ui-monospace, Menlo, Consolas, monospace; }
  .pla, .fs-tbl, .wv-tbl { border-collapse: collapse; font: .85rem ui-monospace, Menlo, Consolas, monospace; }
  .pla th, .pla td, .fs-tbl th, .fs-tbl td, .wv-tbl th, .wv-tbl td { border: 1px solid var(--line); padding: 3px 7px; text-align: center; min-width: 2em; }
  .pla td { color: var(--accent); font-weight: 800; } .pla-gap td { border: none; height: 6px; padding: 0; }
  .pla .cur, .fs-tbl .cur, .wv-tbl .cur { background: var(--accent-soft); }
  .fs-nodes { display: flex; gap: 12px; flex-wrap: wrap; margin: 6px 0 10px; }
  .fs-node { width: 64px; height: 64px; border-radius: 50%; border: 2px solid var(--line); display: grid; place-content: center; text-align: center; transition: all .35s; background: var(--card); }
  .fs-node small { color: var(--muted); } .fs-node.on { border-color: var(--accent); background: var(--accent-soft); transform: scale(1.12); }
  .wv.v1 { background: color-mix(in srgb, var(--right) 35%, transparent); font-weight: 800; } .wv.v0 { color: var(--muted); }
  .lx mark { background: #fde047; color: #111; border-radius: 3px; padding: 0 1px; }
`));
