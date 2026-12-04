// "Belajar" decks: one topic per screen, like a class lecture viewer, with the tutor-style text.
// Data: <subject>/learn.json = [{chapter, title, sub, slides: [{title, kind?, sub?, blocks: [...]}]}],
// built by tools/java-programming/make_learn.py (every Java snippet there is run with the JDK first).
// Routes:  #/<subject>/learn            the chapter list
//          #/<subject>/learn/<ch>/<n>   slide n of chapter ch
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
let lxQuery = "";  // the search words, highlighted on the slide that was opened from a search result

async function renderLearnList(subject) {
  const decks = await load(subject.id, "learn");
  if (!decks) return renderSubject(subject);
  app.replaceChildren(topbar("#/" + subject.id, "← " + subject.name), el("h1", {}, lx().title),
    el("p", { class: "muted" }, lx().sub(decks.length)),
    el("div", { class: "rows" }, ...decks.map(d =>
      row("#/" + subject.id + "/learn/" + d.chapter + "/1", ICON_LECTURE, lx().chapter(d.chapter) + " · " + d.title, d.sub + " · " + lx().slides(d.slides.length)))));
}

async function renderLearn(subject, ch, n) {
  const decks = await load(subject.id, "learn");
  const deck = decks && decks.find(d => d.chapter === ch);
  if (!deck) return renderLearnList(subject);
  const i = Math.min(Math.max(n - 1, 0), deck.slides.length - 1), s = deck.slides[i];
  const go = k => { location.hash = "#/" + subject.id + "/learn/" + ch + "/" + (k + 1); };
  const prev = deck.slides[i - 1], next = deck.slides[i + 1];

  const drawer = lxDrawer(subject, decks, deck, i);
  const card = el("article", { class: "lx-card" + (s.kind === "section" ? " lx-section" : "") },
    ...(s.kind === "section"
      ? [el("div", { class: "lx-badge" }, String(ch)), el("div", { class: "lx-kicker" }, lx().chapter(ch)),
         el("h2", {}, s.title), s.sub ? el("p", { class: "lx-sub" }, lessonInline(s.sub)) : null]
      : [el("div", { class: "lx-kicker" }, lx().chapter(ch) + " · " + (i + 1) + " / " + deck.slides.length),
         el("h2", {}, s.title)])
  );
  for (const b of s.blocks || []) card.append(lxBlock(b));

  const navBtn = (k, label, cls) => el("button", { class: "lx-go " + cls, onclick: () => go(k) }, label);
  app.replaceChildren(el("div", { class: "lx" },
    el("div", { class: "lx-bar" },
      el("button", { class: "lx-icon", "aria-label": lx().menu, onclick: () => drawer.open() }, "☰"),
      el("b", { class: "lx-title" }, deck.title),
      el("span", { class: "lx-count" }, (i + 1) + " / " + deck.slides.length),
      el("button", { class: "lx-icon", "aria-label": lx().close, onclick: () => { location.hash = "#/" + subject.id + "/learn"; } }, "✕")),
    el("div", { class: "lx-prog" }, el("i", { style: "width:" + (100 * (i + 1) / deck.slides.length) + "%" })),
    card,
    el("div", { class: "lx-nav" },
      prev ? navBtn(i - 1, "‹ " + prev.title, "back") : el("span"),
      next ? navBtn(i + 1, next.title + " ›", "primary") : el("button", { class: "lx-go primary", onclick: () => { location.hash = "#/" + subject.id + "/learn"; } }, "✓ " + lx().close)),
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

function lxBlock(b) {
  switch (b.t) {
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

// Slide list with a search over every chapter. Typing filters; with words, the hits from all chapters are listed.
function lxDrawer(subject, decks, deck, cur) {
  const input = el("input", { type: "search", class: "lx-search", placeholder: lx().search, "aria-label": lx().search });
  const list = el("div", { class: "lx-list" });
  const node = el("aside", { class: "lx-drawer", hidden: "" },
    el("div", { class: "lx-dhead" }, input, el("button", { class: "lx-icon", "aria-label": lx().close, onclick: () => close() }, "✕")), list);
  const scrim = el("div", { class: "lx-scrim", onclick: () => close() });
  node.prepend(scrim);
  const link = (d, k, title, snip) => el("a", { class: "lx-item" + (d === deck && k === cur ? " on" : ""), href: "#/" + subject.id + "/learn/" + d.chapter + "/" + (k + 1),
    onclick: () => { lxQuery = input.value.trim(); } },
    el("span", { class: "lx-no" }, (d === deck ? "" : d.chapter + "·") + (k + 1)),
    el("span", {}, el("span", { class: "lx-it" }, title), snip ? el("span", { class: "lx-snip" }, snip) : null));
  const paint = () => {
    const words = input.value.toLowerCase().split(/\s+/).filter(w => w);
    if (!words.length) return list.replaceChildren(...deck.slides.map((s, k) => link(deck, k, s.title)));
    const hits = [];
    for (const d of decks) d.slides.forEach((s, k) => {
      const text = lxText(s), low = text.toLowerCase();
      if (words.every(w => low.includes(w))) hits.push(link(d, k, (d === deck ? "" : lx().chapter(d.chapter) + " · ") + s.title, lxSnippet(text, words[0])));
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
  .lx-c { background: var(--surface-2); border-radius: 12px; padding: 12px 14px; } .lx-c b { display: block; margin-bottom: 4px; }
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
  .lx mark { background: #fde047; color: #111; border-radius: 3px; padding: 0 1px; }
`));
