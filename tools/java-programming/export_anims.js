// Runs the Java app's step-by-step animations (java/index.html) in node and prints them as JSON, so the
// slides can show them as traces. The app's own tracer (window.JV.trace) records every step; this file
// only loads its scripts with a fake browser around them. Used by anims.py; run alone to look at the data:
//   node tools/java-programming/export_anims.js > anims.json
// Output: { lesson: {chapter: [[sectionIndex, [ids]]]}, guru: {"I-1": [ids]}, ex: {id: {title, code, wrap, steps}} }
"use strict";
const fs = require("fs"), path = require("path"), vm = require("vm");

const html = fs.readFileSync(path.join(__dirname, "..", "..", "java", "index.html"), "utf8");
const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map((m) => m[1]);
const pick = (marker) => {
  const s = scripts.find((x) => x.includes(marker));
  if (!s) throw new Error("script not found: " + marker);
  return s;
};

// a browser that does nothing: the scripts only touch the DOM when a page is shown
const noop = () => {};
const fakeEl = new Proxy(function () {}, { get: (t, k) => (k === Symbol.toPrimitive ? () => "" : fakeEl), apply: () => fakeEl });
const document = { addEventListener: noop, querySelector: () => null, querySelectorAll: () => [], createElement: () => fakeEl,
  getElementById: () => null, body: fakeEl, documentElement: fakeEl, readyState: "loading" };
const window = { addEventListener: noop, localStorage: { getItem: () => null, setItem: noop } };
const ctx = vm.createContext({ window, document, localStorage: window.localStorage, console, setTimeout: noop, clearTimeout: noop,
  requestAnimationFrame: noop, matchMedia: () => ({ matches: false, addEventListener: noop }) });
window.window = window;

vm.runInContext(pick("Step-by-step code animations"), ctx);  // window.JV: EX + trace
vm.runInContext(pick("window.GURU = {"), ctx);                 // window.GURU: which question has which animation
vm.runInContext(pick("window.GURU_ANIM"), ctx);                // the teacher's-mock animations, added to JV.EX
const { EX, trace, PLACES } = window.JV;

const text = (o) => (o && typeof o === "object" ? { en: o.en || "", id: o.id || o.en || "" } : { en: String(o ?? ""), id: String(o ?? "") });
const show = (v) => (Array.isArray(v) ? (Array.isArray(v[0]) ? "{" + v.map((r) => "{" + r.join(", ") + "}").join(", ") + "}" : "{" + v.join(", ") + "}") : String(v));

const ex = {};
for (const [id, e] of Object.entries(EX)) {
  if (typeof e.run !== "function" || !e.code) continue;  // e.g. the compile pipeline picture has no code to run
  const p = e.param ? e.param.def : undefined;
  const code = typeof e.code === "function" ? e.code(p) : e.code;
  const raw = trace(e, p);
  const typed = raw.map((s) => s.input).find(Boolean);  // keyboard input the example pretends to read
  const steps = raw.map((s) => {
    const frame = s.frames[s.frames.length - 1];
    const vars = Object.entries(frame.vars).map(([k, v]) => [k, show(v)]);
    for (const o of s.heap || []) vars.push([o.id + " " + o.cls, Object.entries(o.fields).map(([k, v]) => k + " = " + show(v)).join(", ")]);
    return { line: s.line + 1, method: frame.name, vars, out: s.out, note: text(s.note) };
  });
  ex[id] = { title: text(e.title), code: code.join("\n"), wrap: e.wrap || null, fillWith: e.fillWith || null,
    stdin: typed ? typed.join(" ") + "\n" : null, steps };
}

const guru = {};
const parts = { mc: "I", tf: "II", out: "III", code: "IV" };
for (const [k, part] of Object.entries(parts))
  for (const q of window.GURU[k] || []) if (q.anim) guru[part + "-" + q.n] = (window.GURU_ANIM && window.GURU_ANIM[q.anim]) || [q.anim];

process.stdout.write(JSON.stringify({ lesson: PLACES, guru, ex }, null, 1));
