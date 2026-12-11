// "Drill HW": the real homework questions, one per screen, answered by typing and checked here.
// Data: <subject>/drill.json = [{pr, title: {id, en}, items: [...]}], built by tools/digital-logic/make_drill.py
// (every answer key checked with logic.py first; that file also documents the item kinds).
// Routes:  #/<subject>/drill            the homework list with best scores
//          #/<subject>/drill/<pr>/<n>   question n of homework pr (n = count + 1 is the score screen)
// Uses el, rich, load, topbar, row, keep, lang and the .lx / .fill / .qc-* styles from index.html and learn.js.

const DX = {
  en: { title: "Homework drill", sub: n => n + " homeworks · type your answer, it's checked right away", unit: "HW",
        q: n => "QUESTION " + n, bonus: "BONUS · HEX", check: "Check", giveUp: "Show answer", next: "Next question ›", toScore: "See my score ›",
        right: "✅ Right!", wrong: "❌ Not yet.", hint: "Hint: ", answer: "Answer: ", shown: "Answer shown, this one counts as wrong.",
        paper: "Do this one on paper, then open the answer and check yourself.", open: "Open the answer", iWasRight: "✓ I got it right", iWasWrong: "✗ I got it wrong",
        learn: n => "📖 Study it in the HW " + n + " deck", best: (b, n) => "best " + b + " / " + n, notYet: "not tried yet",
        score: (c, n) => c + " / " + n + " right", retry: "Try again", nextHw: n => "Next: HW " + n + " ›", list: "Back to the list",
        badChar: (c, vars) => "I can't read \"" + c + "\". The variables are " + vars + "; use ' for NOT and + for OR.",
        badDigit: (d, b) => "\"" + d + "\" is not a base-" + b + " digit (only 0–" + "0123456789ABCDEF"[b - 1] + ").",
        empty: "Type an answer first.", cutOff: "Something is missing at the end of your expression.",
        diff: (inp, mine, want) => "It differs at " + inp + ": yours gives " + mine + ", it should be " + want + ".",
        notSop: "The function is right, but write it as a sum of products (AND terms joined by +, no brackets).",
        notMin: (m, w) => "The function is right, but it isn't minimal yet: yours has " + m + ", the minimum is " + w + ".",
        terms: c => c[0] + " terms, " + c[1] + " literals",
        notCanon: "The function is right, but a canonical sum needs every variable in every term.",
        extra: x => "Not in the answer: " + x + ".", missing: k => k + " still missing.",
        cellsWrong: k => k + (k === 1 ? " cell is" : " cells are") + " wrong (marked red).", noPenalty: " Fix it, this try doesn't count." },
  id: { title: "Drill HW", sub: n => n + " PR · ketik jawaban, langsung dicek", unit: "PR",
        q: n => "SOAL " + n, bonus: "BONUS · HEKSA", check: "Cek", giveUp: "Lihat jawaban", next: "Soal berikutnya ›", toScore: "Liat skor ›",
        right: "✅ Bener!", wrong: "❌ Belum tepat.", hint: "Hint: ", answer: "Jawaban: ", shown: "Jawaban dibuka, soal ini dihitung salah.",
        paper: "Yang ini kerjain di kertas, terus buka jawabannya dan cek sendiri.", open: "Buka jawaban", iWasRight: "✓ Gw bener", iWasWrong: "✗ Gw salah",
        learn: n => "📖 Pelajari di deck PR " + n, best: (b, n) => "terbaik " + b + " / " + n, notYet: "belum dicoba",
        score: (c, n) => c + " / " + n + " bener", retry: "Ulangi", nextHw: n => "Lanjut: PR " + n + " ›", list: "Balik ke daftar",
        badChar: (c, vars) => "\"" + c + "\" gak kebaca. Variabelnya " + vars + "; pakai ' buat NOT dan + buat OR.",
        badDigit: (d, b) => "\"" + d + "\" bukan digit basis " + b + " (cuma 0–" + "0123456789ABCDEF"[b - 1] + ").",
        empty: "Ketik jawabannya dulu.", cutOff: "Ekspresinya kepotong, ada yang kurang di ujungnya.",
        diff: (inp, mine, want) => "Beda di " + inp + ": punya lu kasih " + mine + ", harusnya " + want + ".",
        notSop: "Fungsinya udah bener, tapi tulis dalam bentuk SOP (suku AND yang di-OR, tanpa kurung).",
        notMin: (m, w) => "Fungsinya udah bener, tapi belum minimal: punya lu " + m + ", minimalnya " + w + ".",
        terms: c => c[0] + " suku, " + c[1] + " literal",
        notCanon: "Fungsinya udah bener, tapi canonical sum: tiap suku harus punya semua variabel.",
        extra: x => "Ini gak termasuk: " + x + ".", missing: k => "Masih kurang " + k + ".",
        cellsWrong: k => k + " sel masih salah (yang merah).", noPenalty: " Benerin aja, percobaan ini gak dihitung." },
};
const dx = () => DX[lang] || DX.en;
const dxT = t => (t && typeof t === "object" ? t[lang] || t.en : t);
const DX_SUB = "₀₁₂₃₄₅₆₇₈₉";
const dxSub = n => String(n).replace(/\d/g, d => DX_SUB[d]);
let dxRun = null;  // {pr, res: [true | false | undefined per question]} for the homework being worked through

const dxBest = subject => keep.get("drill:" + subject.id, {});

async function renderDrillList(subject) {
  const sets = await load(subject.id, "drill");
  if (!sets) return renderSubject(subject);
  const best = dxBest(subject);
  app.replaceChildren(topbar("#/" + subject.id, "← " + subject.name), el("h1", {}, dx().title),
    el("p", { class: "muted" }, dx().sub(sets.length)),
    el("div", { class: "rows" }, ...sets.map(s => row("#/" + subject.id + "/drill/" + s.pr + "/1", ICON_HW,
      dx().unit + " " + s.pr + " · " + dxT(s.title),
      s.items.length + (lang === "id" ? " soal · " : " questions · ") + (s.pr in best ? dx().best(best[s.pr], s.items.length) : dx().notYet)))));
}

// Solution text: ```code``` blocks become <pre>, the rest goes through rich() (**bold**, $math$).
function dxRich(text) {
  const box = el("div", {});
  String(text).split(/```\n?([\s\S]*?)```/).forEach((part, k) => {
    if (k % 2) box.append(el("pre", {}, part.replace(/\n$/, "")));
    else if (part.trim()) part.trim().split(/\n+/).forEach(line => box.append(rich(line, "p")));
  });
  return box;
}

async function renderDrill(subject, pr, n) {
  const sets = await load(subject.id, "drill");
  const set = sets && sets.find(s => s.pr === pr);
  if (!set) return renderDrillList(subject);
  if (!dxRun || dxRun.pr !== pr || n === 1 && dxRun.res.every(r => r !== undefined)) dxRun = { pr, res: [] };
  const total = set.items.length, i = Math.min(Math.max(n - 1, 0), total);
  const go = k => { location.hash = "#/" + subject.id + "/drill/" + pr + "/" + (k + 1); };
  const bar = el("div", { class: "lx-bar" },
    el("a", { class: "lx-icon dx-back", href: "#/" + subject.id + "/drill", "aria-label": dx().list }, "←"),
    el("b", { class: "lx-title" }, dx().unit + " " + pr + " · " + dxT(set.title)),
    el("span", { class: "lx-count" }, i < total ? (i + 1) + " / " + total : "✓"));
  const prog = el("div", { class: "lx-prog" }, el("i", { style: "width:" + (100 * Math.min(i + 1, total) / total) + "%" }));
  if (i === total) return dxScore(subject, sets, set, bar, prog);

  const it = set.items[i], card = el("article", { class: "lx-card dx" });
  card.append(el("div", { class: "lx-kicker" }, dx().q(i + 1) + (it.bonus ? " · " + dx().bonus : "")),
    set.fig ? el("a", { href: subject.id + "/" + set.fig, target: "_blank" }, el("img", { class: "hwfig", src: subject.id + "/" + set.fig, alt: "figure" })) : null,
    rich(dxT(it.q), "p"));
  const msg = el("div", { class: "qc-msg" }), after = el("div", { class: "dx-after" });
  const nextBtn = el("button", { class: "primary", onclick: () => go(i + 1) }, i + 1 < total ? dx().next : dx().toScore);
  let done = false, tries = 0;
  const finish = ok => {
    done = true; dxRun.res[i] = ok;
    card.querySelectorAll("input, .dx-check, .dx-give").forEach(x => x.disabled = true);
    after.replaceChildren(
      el("div", { class: "why" }, el("b", { class: "ok" }, dx().answer), it.show),
      el("div", { class: "lx-goals dx-sol" }, dxRich(dxT(it.sol))),
      el("a", { class: "dx-learn", href: "#/" + subject.id + "/learn/" + pr + "/1" }, dx().learn(pr)),
      el("div", { class: "qc-btns dx-nav" }, nextBtn));
    nextBtn.focus();
  };

  if (it.kind === "paper") {
    const open = el("button", { class: "primary", onclick: () => {
      open.remove();
      after.replaceChildren(el("div", { class: "why" }, el("b", { class: "ok" }, dx().answer), it.show),
        el("div", { class: "lx-goals dx-sol" }, dxRich(dxT(it.sol))),
        el("div", { class: "qc-btns dx-nav" },
          el("button", { class: "primary", onclick: () => { finish(true); msg.className = "qc-msg ok"; msg.textContent = dx().right; } }, dx().iWasRight),
          el("button", { onclick: () => { finish(false); msg.className = "qc-msg bad"; msg.textContent = dx().iWasWrong; } }, dx().iWasWrong)));
    } }, dx().open);
    card.append(el("p", { class: "muted" }, dx().paper),
      it.hint ? el("p", { class: "muted" }, dx().hint + dxT(it.hint)) : null, el("div", { class: "qc-btns" }, open), msg, after);
  } else {
    const field = dxField(it);
    const check = () => {
      if (done) return;
      const r = dxCheck(it, field);
      if (r.ok) { msg.className = "qc-msg ok"; msg.textContent = dx().right; return finish(true); }
      if (r.empty) { msg.className = "qc-msg bad"; msg.textContent = dx().empty; return; }
      if (!r.free) tries++;
      msg.className = "qc-msg bad";
      msg.replaceChildren(el("b", {}, dx().wrong), " ", r.why || "", r.free ? dx().noPenalty : "",
        tries === 1 && !r.free && it.hint ? el("div", { class: "dx-hint" }, dx().hint, rich(dxT(it.hint))) : "");
      if (tries >= 2) { msg.append(el("div", {}, dx().shown)); finish(false); }
    };
    field.onEnter = check;
    card.append(field.node,
      el("div", { class: "qc-btns dx-btns" },
        el("button", { class: "primary dx-check", onclick: check }, dx().check),
        el("button", { class: "ghost dx-give", onclick: () => { msg.className = "qc-msg shown"; msg.textContent = dx().shown; finish(false); } }, dx().giveUp)),
      msg, after);
  }
  app.replaceChildren(el("div", { class: "lx" }, bar, prog, card));
  document.onkeydown = e => { if (e.key === "Enter" && done && e.target.tagName !== "BUTTON") { e.preventDefault(); go(i + 1); } };
  const first = card.querySelector("input"); if (first) first.focus();
}

function dxScore(subject, sets, set, bar, prog) {
  const total = set.items.length, right = dxRun.res.filter(r => r === true).length;
  const best = dxBest(subject);
  if (dxRun.res.filter(r => r !== undefined).length === total && !(best[set.pr] >= right)) { best[set.pr] = right; keep.set("drill:" + subject.id, best); }
  const nx = sets[sets.indexOf(set) + 1];
  const pct = right / total;
  app.replaceChildren(el("div", { class: "lx" }, bar, prog, el("article", { class: "lx-card done-card" },
    el("div", { class: "done-big" }, pct === 1 ? "🏆" : pct >= .7 ? "💪" : "📚"),
    el("h2", {}, dx().score(right, total)),
    el("div", { class: "dx-dots" }, ...set.items.map((_, k) => el("a", {
      class: "dx-dot " + (dxRun.res[k] === true ? "ok" : dxRun.res[k] === false ? "no" : ""), href: "#/" + subject.id + "/drill/" + set.pr + "/" + (k + 1) }, String(k + 1)))),
    el("div", { class: "done-btns" },
      nx ? el("button", { class: "primary", onclick: () => { location.hash = "#/" + subject.id + "/drill/" + nx.pr + "/1"; } }, dx().nextHw(nx.pr)) : null,
      el("button", { onclick: () => { dxRun = { pr: set.pr, res: [] }; location.hash = "#/" + subject.id + "/drill/" + set.pr + "/1"; } }, dx().retry),
      el("button", { onclick: () => { location.hash = "#/" + subject.id + "/drill"; } }, dx().list)))));
}

// ---------- the answer fields ----------
const dxInput = (extra = {}) => el("input", { class: "fill", autocomplete: "off", autocapitalize: "off", spellcheck: "false", ...extra });

function dxField(it) {
  const f = { onEnter: null };
  const enter = inp => inp.addEventListener("keydown", e => { if (e.key === "Enter") { e.preventDefault(); e.stopPropagation(); f.onEnter && f.onEnter(); } });
  if (it.kind === "cells") {
    f.inputs = it.answer.map(r => r.map(() => { const x = dxInput({ class: "fill dx-cell" }); enter(x); return x; }));
    const head = el("tr", {}, it.rows ? el("th", {}) : null, ...it.cols.map(c => el("th", {}, c)));
    f.node = el("div", { class: "dx-table" }, el("table", {}, head, ...f.inputs.map((r, k) =>
      el("tr", {}, it.rows ? el("th", {}, it.rows[k]) : null, ...r.map(x => el("td", {}, x))))));
    return f;
  }
  const numeric = it.kind === "list" || it.kind === "num" && it.base <= 10;
  f.inp = dxInput(numeric ? { inputmode: "decimal" } : {});
  enter(f.inp);
  const pre = it.kind === "expr" ? it.lhs + " =" : it.kind === "list" ? it.lhs + ":" : it.lhs ? it.lhs + " =" : null;
  const post = it.kind === "num" ? dxSub(it.base) : null;
  f.node = el("div", { class: "dx-row" }, pre ? el("span", { class: "dx-pre" }, pre) : null, f.inp, post ? el("span", { class: "dx-post" }, post) : null);
  return f;
}

// ---------- the checks: {ok} or {why, free (this try is not counted), empty} ----------
function dxCheck(it, f) {
  if (it.kind === "cells") {
    let bad = 0, empty = true;
    const norm = s => s.replace(/\s+/g, "").replace(/[’‘`´]/g, "'").toUpperCase();
    f.inputs.forEach((r, a) => r.forEach((x, b) => {
      const v = norm(x.value); if (v) empty = false;
      const ok = v === norm(it.answer[a][b]);
      x.classList.toggle("chosen-wrong", !ok); x.classList.toggle("correct", ok);
      if (!ok) bad++;
    }));
    if (empty) return { empty: true };
    return bad ? { why: dx().cellsWrong(bad) } : { ok: true };
  }
  const raw = f.inp.value.trim();
  if (!raw) return { empty: true };
  const mark = ok => { f.inp.classList.toggle("correct", ok); f.inp.classList.toggle("chosen-wrong", !ok); };
  let r;
  if (it.kind === "num") r = dxNum(raw, it);
  else if (it.kind === "text") r = it.answer.includes(raw.replace(/\s+/g, "").toLowerCase()) ? { ok: true } : {};
  else if (it.kind === "list") r = dxList(raw, it);
  else r = dxExpr(raw, it);
  mark(!!r.ok);
  return r;
}

function dxNum(raw, it) {
  let s = raw.toUpperCase().replace(/\s+/g, "").replace(",", ".").replace(/[₀-₉]+$/, "");
  for (const ch of s.replace(".", "")) {
    const d = "0123456789ABCDEF".indexOf(ch);
    if (d < 0 || d >= it.base) return { why: dx().badDigit(ch, it.base), free: true };
  }
  if ((s.match(/\./g) || []).length > 1) return { why: dx().badDigit(".", it.base), free: true };
  let [w, fr = ""] = s.split(".");
  w = w.replace(/^0+/, "") || "0"; fr = fr.replace(/0+$/, "");
  return (fr ? w + "." + fr : w) === it.answer ? { ok: true } : {};
}

function dxList(raw, it) {
  const got = [...new Set((raw.match(/\d+/g) || []).map(Number))], want = new Set(it.answer);
  const extra = got.filter(x => !want.has(x)), missing = it.answer.filter(x => !got.includes(x)).length;
  if (!extra.length && !missing) return { ok: true };
  return { why: [extra.length ? dx().extra(extra.join(", ")) : "", missing ? dx().missing(missing) : ""].filter(Boolean).join(" ") };
}

// Boolean expressions: ' NOT (also after a bracket), juxtaposition / · / * AND, ^ / ⊕ XOR, + OR, 0 and 1.
// Variable names are matched case-insensitively, longest first (so CIN, Q1, QD work).
function dxParse(src, vars) {
  const s = src.replace(/^\s*[A-Za-z][\w*]*\s*=/, "").replace(/[’‘`´]/g, "'").replace(/[\s·*.]+/g, "");
  const names = vars.map((v, k) => [v.toUpperCase(), k]).sort((a, b) => b[0].length - a[0].length);
  let i = 0;
  const fail = () => { throw { at: s[i] || "end" }; };
  const sum = () => { const k = [xor()]; while (s[i] === "+") { i++; k.push(xor()); } return k.length > 1 ? { t: "or", k } : k[0]; };
  const xor = () => { const k = [prod()]; while (s[i] === "^" || s[i] === "⊕") { i++; k.push(prod()); } return k.length > 1 ? { t: "xor", k } : k[0]; };
  const prod = () => { const k = [fac()]; while (i < s.length && !"+^⊕)".includes(s[i])) k.push(fac()); return k.length > 1 ? { t: "and", k } : k[0]; };
  const fac = () => {
    let n;
    if (s[i] === "(") { i++; n = sum(); if (s[i] !== ")") fail(); i++; n.paren = true; }
    else if (s[i] === "0" || s[i] === "1") { n = { t: "const", v: s[i] === "1" }; i++; }
    else {
      const up = s.slice(i).toUpperCase(), hit = names.find(([v]) => up.startsWith(v));
      if (!hit) fail();
      n = { t: "var", v: hit[1] }; i += hit[0].length;
    }
    while (s[i] === "'") { i++; n = { t: "not", k: [n] }; }
    return n;
  };
  if (!s) fail();
  const tree = sum();
  if (i < s.length) fail();
  return tree;
}

function dxEval(n, bits) {
  switch (n.t) {
    case "var": return bits[n.v];
    case "const": return n.v;
    case "not": return !dxEval(n.k[0], bits);
    case "and": return n.k.every(k => dxEval(k, bits));
    case "or": return n.k.some(k => dxEval(k, bits));
    case "xor": return n.k.reduce((a, k) => a !== dxEval(k, bits), false);
  }
}

// A sum of products: [[literal var numbers...] per term], or null if the tree isn't one.
function dxSop(tree) {
  if (tree.t === "const") return [];
  const lit = n => n.t === "var" ? n.v : n.t === "not" && n.k[0].t === "var" ? n.k[0].v : null;
  const term = n => { const ks = n.t === "and" && !n.paren ? n.k : [n]; const ls = ks.map(lit); return ls.includes(null) ? null : ls; };
  const terms = (tree.t === "or" && !tree.paren ? tree.k : [tree]).map(term);
  return terms.includes(null) ? null : terms;
}

function dxExpr(raw, it) {
  let tree;
  try { tree = dxParse(raw, it.vars); } catch (e) { return { why: e.at === "end" ? dx().cutOff : dx().badChar(e.at, it.vars.join(", ")), free: true }; }
  const n = it.vars.length, on = new Set(it.on), dc = new Set(it.dc);
  for (let m = 0; m < 1 << n; m++) {
    if (dc.has(m)) continue;
    const bits = it.vars.map((_, k) => !!(m >> (n - 1 - k) & 1));
    const mine = dxEval(tree, bits), want = on.has(m);
    if (mine !== want) return { why: dx().diff(it.vars.map((v, k) => v + "=" + +bits[k]).join(", "), +mine, +want) };
  }
  if (it.mode === "any") return { ok: true };
  const sop = dxSop(tree);
  if (!sop) return { why: dx().notSop, free: true };
  if (it.mode === "canon") return sop.every(t => t.length === n && new Set(t).size === n) ? { ok: true } : { why: dx().notCanon, free: true };
  const cost = [sop.length, sop.reduce((a, t) => a + t.length, 0)];
  const worse = cost[0] > it.cost[0] || cost[0] === it.cost[0] && cost[1] > it.cost[1];
  return worse ? { why: dx().notMin(dx().terms(cost), dx().terms(it.cost)), free: true } : { ok: true };
}

document.head.append(el("style", {}, `
  .dx > .rich { font-size: 1.15rem; }
  .dx-row { display: flex; align-items: center; gap: 10px; margin-top: 16px; }
  .dx-pre, .dx-post { font: 700 1.15rem ui-monospace, Menlo, Consolas, monospace; white-space: nowrap; }
  .dx-post { font: 700 1.9rem/1 system-ui, sans-serif; color: var(--muted); }
  .dx-row .fill { font: 1.1rem ui-monospace, Menlo, Consolas, monospace; }
  .dx-btns { margin-top: 12px; }
  .dx-table { overflow-x: auto; margin-top: 16px; }
  .dx-table table { border-collapse: collapse; }
  .dx-table th { font: 700 .85rem ui-monospace, Menlo, Consolas, monospace; color: var(--muted); padding: 4px 6px; text-align: center; white-space: nowrap; }
  .dx-table td { padding: 3px; }
  .dx-cell { width: 64px; min-height: 44px; text-align: center; font: 1rem ui-monospace, Menlo, Consolas, monospace; padding: 8px 4px; }
  .dx-hint { margin-top: 6px; color: var(--text); }
  .dx-sol { margin-top: 12px; } .dx-sol p { margin: 4px 0; }
  .dx-sol pre { background: var(--code-bg); border: 1px solid var(--line); border-radius: 10px; padding: 12px 14px; overflow-x: auto; font: .85rem/1.5 ui-monospace, Menlo, Consolas, monospace; }
  .dx-learn { display: inline-block; margin-top: 10px; }
  .dx-nav { margin-top: 14px; }
  .dx-back { display: grid; place-items: center; text-decoration: none; }
  .dx-dots { display: flex; flex-wrap: wrap; gap: 6px; justify-content: center; margin-top: 14px; }
  .dx-dot { width: 34px; height: 34px; display: grid; place-items: center; border-radius: 50%; border: 1px solid var(--line); text-decoration: none; color: var(--text); font-weight: 700; font-size: .85rem; }
  .dx-dot.ok { background: var(--right-bg); border-color: var(--right); } .dx-dot.no { background: var(--wrong-bg); border-color: var(--wrong); }
`));
