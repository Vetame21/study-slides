// Interactive demos. A slide with "demo": "<name>" gets DEMOS[name](root, lang) drawn under it.
// Each demo builds its own controls and SVG inside `root` and re-draws itself on input.
// Colours come from the page's CSS classes (see the .demo / .fig styles in index.html).
(function () {
  const NS = "http://www.w3.org/2000/svg";

  // SVG element: s("circle", {cx: 1}, child, "text")
  function s(tag, attrs = {}, ...kids) {
    const n = document.createElementNS(NS, tag);
    for (const [k, v] of Object.entries(attrs)) n.setAttribute(k, v);
    for (const k of kids) if (k != null) n.append(k);
    return n;
  }

  // HTML element; attributes starting with "on" become event listeners.
  function h(tag, attrs = {}, ...kids) {
    const n = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs)) {
      if (k.startsWith("on")) n.addEventListener(k.slice(2), v);
      else n.setAttribute(k, v);
    }
    for (const k of kids) if (k != null) n.append(k);
    return n;
  }

  // replaceChildren() would print "null" for an empty slot, so skip those.
  function fill(node, ...kids) {
    node.replaceChildren(...kids.filter(k => k != null));
  }

  // minW: narrowest the drawing may shrink to before it scrolls sideways (charts with small
  // text need ~520px; pictures with big labels can fit a phone).
  function svgBox(w, hgt, minW = Math.min(w * 0.85, 520)) {
    const svg = s("svg", { viewBox: `0 0 ${w} ${hgt}` });
    svg.style.minWidth = minW + "px";
    return svg;
  }

  function slider(label, min, max, step, value, onInput) {
    const out = h("output", {});
    const input = h("input", { type: "range", min, max, step, value });
    const show = () => { out.textContent = input.value; };
    input.addEventListener("input", () => { onInput(+input.value); show(); });
    show();
    return { wrap: h("label", { class: "demo-slider" }, h("span", {}, label), input, out), input, out, show };
  }

  function button(label, onClick, cls = "") {
    return h("button", { type: "button", class: cls, onclick: onClick }, label);
  }

  function makeT(lang) {
    const t = (en, id) => (lang === "id" ? id : en);
    // Decimal comma in Indonesian.
    const num = (x, d = 2) => {
      const str = (Math.round(x * 10 ** d) / 10 ** d).toFixed(d).replace("-", "−");   // real minus sign
      return (lang === "id" ? str.replace(".", ",") : str).replace(/^−(0[.,]?0*)$/, "$1");   // no "−0.00"
    };
    return { t, num };
  }

  // Phones (the site's 600 px breakpoint) get a narrow drawing: about 300 units wide, so nothing has to be scrolled
  // sideways and the labels stay readable. Wider screens keep the original drawing. Decided when the demo opens.
  const onPhone = () => window.matchMedia("(max-width: 600px)").matches;
  function phoneBox(w, hgt) {
    const svg = svgBox(w, hgt, 240);
    svg.style.maxWidth = "440px";
    return svg;
  }

  const DEMOS = {};

  // ---- S01: mean vs median --------------------------------------------------------------
  DEMOS["mean-median"] = function (root, lang) {
    const { t, num } = makeT(lang);
    const base = [1, 2, 2, 2];
    let last = 3;
    const ph = onPhone(), W = ph ? 300 : 600, H = 150, X = v => ph ? 16 + (v / 30) * 268 : 30 + (v / 30) * 540, AXIS = 100;
    const svg = ph ? phoneBox(W, H) : svgBox(W, H);
    const readout = h("div", { class: "demo-readout" });
    const sl = slider(t("Last server time (s)", "Waktu server terakhir (dtk)"), 3, 30, 1, last, v => { last = v; draw(); });

    function draw() {
      const data = [...base, last];
      const mean = data.reduce((a, b) => a + b, 0) / data.length;
      const sorted = [...data].sort((a, b) => a - b);
      const median = sorted[2];
      svg.replaceChildren();
      svg.append(s("line", { x1: X(0), y1: AXIS, x2: X(30), y2: AXIS, class: "ax" }));
      for (let v = 0; v <= 30; v += 5) {
        svg.append(s("line", { x1: X(v), y1: AXIS, x2: X(v), y2: AXIS + 5, class: "ax" }));
        svg.append(s("text", { x: X(v), y: AXIS + 20, class: "m", "font-size": 12, "text-anchor": "middle" }, String(v)));
      }
      const seen = {};
      data.forEach((v, i) => {
        const k = (seen[v] = (seen[v] || 0) + 1) - 1;
        svg.append(s("circle", { cx: X(v), cy: AXIS - (ph ? 7 : 10) - k * (ph ? 11 : 18), r: ph ? 4.4 : 8, class: i === 4 ? "dot hot" : "dot" }));
      });
      // median: dashed line; mean: fulcrum triangle under the axis
      svg.append(s("line", { x1: X(median), y1: 16, x2: X(median), y2: AXIS, class: "c1 curve", "stroke-dasharray": "5 4" }));
      svg.append(s("text", { x: X(median) + 6, y: 20, class: "lbl c1", "font-size": 13 }, t("median", "median") + " = " + num(median, 0)));
      svg.append(s("path", { d: `M${X(mean)},${AXIS + 2} l-9,16 h18 z`, class: "fulcrum" }));
      svg.append(s("text", { x: ph ? Math.max(56, X(mean)) : X(mean), y: AXIS + 44, class: "lbl c4", "font-size": 13, "text-anchor": "middle" },
        t("mean", "rata-rata") + " = " + num(mean)));
      readout.innerHTML = "";
      readout.append(
        h("div", {}, t("Data: ", "Data: ") + data.join(", ") + t(" s", " dtk")),
        h("div", {}, `x̄ = (${data.join(" + ")}) / 5 = ${num(mean)}  ·  x̃ = ${num(median, 0)}`),
        h("div", { class: "muted" }, last >= 10
          ? t("One slow value drags the mean (the balance point) toward it. The median, the middle position, doesn't move.",
              "Satu nilai lambat menarik rata-rata (titik keseimbangan) ke arahnya. Median, posisi tengah, tidak bergeser.")
          : t("Drag the slider to make the last server slow. Watch which center moves.",
              "Geser slider agar server terakhir lambat. Perhatikan ukuran pusat mana yang bergeser.")));
    }
    root.append(h("div", { class: "demo-controls" }, sl.wrap,
      button(t("Slide example: 13 s", "Contoh slide: 13 dtk"), () => { sl.input.value = 13; last = 13; sl.show(); draw(); })),
      h("div", { class: "fig" }, svg), readout);
    draw();
  };

  // ---- S01: spread builder ------------------------------------------------------------------
  DEMOS["spread"] = function (root, lang) {
    const { t, num } = makeT(lang);
    let data = [2, 4, 6];
    const ph = onPhone(), W = ph ? 300 : 600, X = v => ph ? 46 + (v / 10) * 206 : 40 + (v / 10) * 520;
    const svg = ph ? phoneBox(W, 200) : svgBox(W, 200);
    const sliders = h("div", { class: "demo-controls" });
    const table = h("div", { class: "demo-readout" });

    function rebuildSliders() {
      sliders.replaceChildren(...data.map((v, i) => slider(`x${"₁₂₃₄₅₆"[i]}`, 0, 10, 1, v, nv => { data[i] = nv; draw(); }).wrap));
    }
    function draw() {
      const n = data.length;
      const mean = data.reduce((a, b) => a + b, 0) / n;
      const devs = data.map(v => v - mean);
      const Sxx = devs.reduce((a, d) => a + d * d, 0);
      const s2 = Sxx / (n - 1), sd = Math.sqrt(s2);
      const H = 50 + n * 24;
      svg.setAttribute("viewBox", `0 0 ${W} ${H + 30}`);
      svg.replaceChildren();
      // x̄ ± s band
      svg.append(s("rect", { x: X(Math.max(0, mean - sd)), y: 10, width: X(Math.min(10, mean + sd)) - X(Math.max(0, mean - sd)), height: H - 10, class: "band" }));
      svg.append(s("line", { x1: X(mean), y1: 6, x2: X(mean), y2: H, class: "curve c4" }));
      svg.append(s("text", { x: X(mean), y: H + 26, class: "lbl c4", "font-size": 13, "text-anchor": "middle" }, "x̄ = " + num(mean)));
      data.forEach((v, i) => {
        const y = 30 + i * 24;
        svg.append(s("line", { x1: X(mean), y1: y, x2: X(v), y2: y, class: "curve " + (v >= mean ? "c2" : "c6") }));
        svg.append(s("circle", { cx: X(v), cy: y, r: 7, class: "dot" }));
        svg.append(s("text", { x: X(v) + (v >= mean ? 12 : -12), y: y + 4, class: "t", "font-size": 12, "text-anchor": v >= mean ? "start" : "end" },
          (devs[i] >= 0 ? "+" : "") + num(devs[i])));
      });
      svg.append(s("line", { x1: X(0), y1: H, x2: X(10), y2: H, class: "ax" }));
      for (let v = 0; v <= 10; v++) svg.append(s("text", { x: X(v), y: H + 14, class: "m", "font-size": 11, "text-anchor": "middle" }, String(v)));
      svg.append(s("text", { x: X(Math.min(10, mean + sd)) - 4, y: 22, class: "m", "font-size": 12, "text-anchor": "end" }, "x̄ ± s"));

      const rows = data.map((v, i) => h("tr", {}, h("td", {}, String(v)), h("td", {}, num(devs[i])), h("td", {}, num(devs[i] ** 2))));
      table.replaceChildren(
        h("table", { class: "demo-table" },
          h("tr", {}, h("th", {}, "xᵢ"), h("th", {}, "xᵢ − x̄"), h("th", {}, "(xᵢ − x̄)²")),
          ...rows,
          h("tr", { class: "sum" }, h("td", {}, "Σ"), h("td", {}, num(Math.abs(devs.reduce((a, b) => a + b, 0)) < 1e-9 ? 0 : devs.reduce((a, b) => a + b, 0))), h("td", {}, "Sxx = " + num(Sxx)))),
        h("div", {}, `s² = Sxx / (n − 1) = ${num(Sxx)} / ${n - 1} = ${num(s2)}   ·   s = √s² = ${num(sd)}`),
        h("div", { class: "muted" }, t("The deviations always add to 0, so we square them. Spread the dots out and s grows; stack them on one value and s = 0.",
          "Deviasi selalu berjumlah 0, jadi kita kuadratkan. Sebarkan titik-titiknya dan s membesar; tumpuk di satu nilai dan s = 0.")));
    }
    const set = arr => { data = arr; rebuildSliders(); draw(); };
    root.append(
      h("div", { class: "demo-controls" },
        button("2, 4, 6", () => set([2, 4, 6])),
        button("4, 4, 4", () => set([4, 4, 4])),
        button("3, 4, 5", () => set([3, 4, 5])),
        button("1, 4, 7", () => set([1, 4, 7])),
        button(t("+ value", "+ nilai"), () => { if (data.length < 6) set([...data, 5]); }),
        button(t("− value", "− nilai"), () => { if (data.length > 2) set(data.slice(0, -1)); })),
      sliders, h("div", { class: "fig" }, svg), table);
    rebuildSliders();
    draw();
  };

  // ---- S02: long-run relative frequency ---------------------------------------------------
  DEMOS["long-run"] = function (root, lang) {
    const { t, num } = makeT(lang);
    let p = 0.5, n = 0, k = 0, hist = [], last = [];
    const ph = onPhone(), W = ph ? 300 : 600, H = 220, L = ph ? 36 : 46, R = ph ? 8 : 16, T = 12, B = 34;
    const svg = ph ? phoneBox(W, H) : svgBox(W, H);
    const readout = h("div", { class: "demo-readout" });
    const sl = slider("P(A)", 0.1, 0.9, 0.1, p, v => { p = v; reset(); });

    function flip(times) {
      for (let i = 0; i < times && n < 20000; i++) {
        const hit = Math.random() < p;
        n++; if (hit) k++;
        hist.push(k / n);
        last.push(hit ? "A" : "–");
      }
      last = last.slice(-20);
      draw();
    }
    function reset() { n = 0; k = 0; hist = []; last = []; draw(); }
    function draw() {
      svg.replaceChildren();
      const pw = W - L - R, ph = H - T - B;
      const X = i => L + (n <= 1 ? 0 : (i / (n - 1)) * pw), Y = v => T + ph - v * ph;
      for (const v of [0, 0.25, 0.5, 0.75, 1]) {
        svg.append(s("line", { x1: L, y1: Y(v), x2: L + pw, y2: Y(v), class: "grid" }));
        svg.append(s("text", { x: L - 8, y: Y(v) + 4, class: "m", "font-size": 11, "text-anchor": "end" }, num(v)));
      }
      svg.append(s("line", { x1: L, y1: Y(p), x2: L + pw, y2: Y(p), class: "curve c6", "stroke-dasharray": "6 5" }));
      svg.append(s("text", { x: L + pw, y: Y(p) - 6, class: "lbl c6", "font-size": 12, "text-anchor": "end" }, "P(A) = " + num(p, 1)));
      if (hist.length) {
        const step = Math.max(1, Math.floor(hist.length / 600));
        const pts = [];
        for (let i = 0; i < hist.length; i += step) pts.push(`${X(i).toFixed(1)},${Y(hist[i]).toFixed(1)}`);
        pts.push(`${X(hist.length - 1).toFixed(1)},${Y(hist[hist.length - 1]).toFixed(1)}`);
        svg.append(s("polyline", { points: pts.join(" "), class: "curve c1" }));
      }
      svg.append(s("text", { x: L + pw / 2, y: H - 6, class: "m", "font-size": 12, "text-anchor": "middle" },
        t("number of repetitions n", "banyak pengulangan n") + (n ? ` (1 … ${n})` : "")));
      fill(readout, 
        h("div", {}, n ? `n(A)/n = ${k}/${n} = ${num(k / n, 3)}` : t("Press a button to start repeating the experiment.", "Tekan tombol untuk mulai mengulang eksperimen.")),
        n ? h("div", { class: "mono" }, t("Last results: ", "Hasil terakhir: ") + last.join(" ")) : null,
        h("div", { class: "muted" }, t("Short runs jump around; over many repetitions the share settles near P(A). Every press uses real random draws.",
          "Rangkaian pendek naik-turun; setelah banyak pengulangan, proporsinya mendekati P(A). Setiap tekanan memakai undian acak sungguhan.")));
    }
    root.append(h("div", { class: "demo-controls" }, sl.wrap,
      button("+1", () => flip(1)), button("+10", () => flip(10)), button("+100", () => flip(100)),
      button("+1000", () => flip(1000)), button(t("Reset", "Ulang"), reset)),
      h("div", { class: "fig" }, svg), readout);
    draw();
  };

  // ---- S02: Venn calculator ---------------------------------------------------------------
  DEMOS["venn"] = function (root, lang) {
    const { t, num } = makeT(lang);
    let a = 0.6, b = 0.8, ab = 0.5, query = "union";
    const id = "v" + Math.random().toString(36).slice(2, 8);
    const ph = onPhone(), W = ph ? 300 : 600, H = ph ? 196 : 300;
    const svg = ph ? phoneBox(W, H) : svgBox(W, H, 280);
    const readout = h("div", { class: "demo-readout" });
    const sa = slider("P(A)", 0, 1, 0.01, a, v => { a = v; draw(); });
    const sb = slider("P(B)", 0, 1, 0.01, b, v => { b = v; draw(); });
    const sab = slider("P(A ∩ B)", 0, 1, 0.01, ab, v => { ab = v; draw(); });
    const QUERIES = {
      union: [t("At least one (A ∪ B)", "Paling sedikit satu (A ∪ B)"), ["aonly", "both", "bonly"]],
      exactly: [t("Exactly one", "Tepat satu"), ["aonly", "bonly"]],
      both: [t("Both (A ∩ B)", "Keduanya (A ∩ B)"), ["both"]],
      aonly: [t("A only", "Hanya A"), ["aonly"]],
      neither: [t("Neither", "Tidak keduanya"), ["neither"]],
    };
    const qButtons = Object.entries(QUERIES).map(([key, [label]]) => {
      const btn = button(label, () => { query = key; draw(); });
      btn.dataset.key = key;
      return btn;
    });

    const cA = ph ? { cx: 112, cy: 98, r: 68 } : { cx: 245, cy: 150, r: 105 }, cB = ph ? { cx: 188, cy: 98, r: 68 } : { cx: 355, cy: 150, r: 105 };
    const S = ph ? { x: 3, y: 3, width: 294, height: 190 } : { x: 20, y: 18, width: 560, height: 264 };
    // label positions: 𝒮, A, B, then the numbers in A only, both, B only, neither
    const L = ph ? { s: [14, 24], a: [44, 44], b: [242, 44], ao: [83, 103], ab: [150, 103], bo: [217, 103], n: [286, 184], name: 18, val: 15 }
      : { s: [36, 42], a: [170, 64], b: [420, 64], ao: [190, 156], ab: [300, 156], bo: [410, 156], n: [548, 268], name: 24, val: 22 };
    function draw() {
      const r2 = x => Math.round(x * 100) / 100;
      const err = ab > Math.min(a, b) + 1e-9 ? t("Impossible: P(A ∩ B) can't be bigger than P(A) or P(B).", "Mustahil: P(A ∩ B) tidak boleh lebih besar dari P(A) atau P(B).")
        : a + b - ab > 1 + 1e-9 ? t("Impossible: P(A ∪ B) = P(A) + P(B) − P(A ∩ B) would be more than 1.", "Mustahil: P(A ∪ B) = P(A) + P(B) − P(A ∩ B) akan lebih dari 1.")
        : null;
      const region = { aonly: r2(a - ab), both: r2(ab), bonly: r2(b - ab), neither: r2(1 - (a + b - ab)) };
      const on = QUERIES[query][1];
      svg.replaceChildren(
        s("defs", {},
          s("clipPath", { id: id + "cB" }, s("circle", cB)),
          s("mask", { id: id + "nA" }, s("rect", { ...S, fill: "white" }), s("circle", { ...cA, fill: "black" })),
          s("mask", { id: id + "nB" }, s("rect", { ...S, fill: "white" }), s("circle", { ...cB, fill: "black" })),
          s("mask", { id: id + "nAB" }, s("rect", { ...S, fill: "white" }), s("circle", { ...cA, fill: "black" }), s("circle", { ...cB, fill: "black" }))),
        s("rect", { ...S, rx: 8, class: "box" }),
        s("rect", { ...S, rx: 8, mask: `url(#${id}nAB)`, class: "region" + (!err && on.includes("neither") ? " on" : "") }),
        s("circle", { ...cA, mask: `url(#${id}nB)`, class: "region" + (!err && on.includes("aonly") ? " on" : "") }),
        s("circle", { ...cB, mask: `url(#${id}nA)`, class: "region" + (!err && on.includes("bonly") ? " on" : "") }),
        s("circle", { ...cA, "clip-path": `url(#${id}cB)`, class: "region" + (!err && on.includes("both") ? " on" : "") }),
        s("circle", { ...cA, class: "outline" }), s("circle", { ...cB, class: "outline" }),
        s("text", { x: L.s[0], y: L.s[1], class: "m", "font-size": 14 }, "𝒮"),
        s("text", { x: L.a[0], y: L.a[1], class: "t", "font-size": L.name, "font-weight": 700 }, "A"),
        s("text", { x: L.b[0], y: L.b[1], class: "t", "font-size": L.name, "font-weight": 700 }, "B"),
        ...(err ? [] : [
          s("text", { x: L.ao[0], y: L.ao[1], class: "t", "font-size": L.val, "text-anchor": "middle" }, num(region.aonly)),
          s("text", { x: L.ab[0], y: L.ab[1], class: "t", "font-size": L.val, "text-anchor": "middle" }, num(region.both)),
          s("text", { x: L.bo[0], y: L.bo[1], class: "t", "font-size": L.val, "text-anchor": "middle" }, num(region.bonly)),
          s("text", { x: L.n[0], y: L.n[1], class: "t", "font-size": L.val, "text-anchor": "end" }, num(region.neither))]));
      qButtons.forEach(btn => btn.classList.toggle("active", btn.dataset.key === query));
      const f = {
        union: `P(A ∪ B) = P(A) + P(B) − P(A ∩ B) = ${num(a)} + ${num(b)} − ${num(ab)} = ${num(a + b - ab)}`,
        exactly: `P(A only) + P(B only) = (${num(a)} − ${num(ab)}) + (${num(b)} − ${num(ab)}) = ${num(a + b - 2 * ab)}`,
        both: `P(A ∩ B) = ${num(ab)}`,
        aonly: `P(A ∩ B′) = P(A) − P(A ∩ B) = ${num(a)} − ${num(ab)} = ${num(a - ab)}`,
        neither: `P((A ∪ B)′) = 1 − P(A ∪ B) = 1 − ${num(a + b - ab)} = ${num(1 - (a + b - ab))}`,
      }[query];
      fill(readout, 
        err ? h("div", { class: "warn" }, err) : h("div", { class: "mono" }, f),
        h("div", { class: "muted" }, t("Start: the slide's household example (Internet 0.6, TV 0.8, both 0.5). Note how 'at least one' includes the overlap and 'exactly one' leaves it out.",
          "Awal: contoh rumah tangga di slide (Internet 0,6, TV 0,8, keduanya 0,5). Perhatikan 'paling sedikit satu' mencakup irisan, 'tepat satu' tidak.")));
    }
    root.append(h("div", { class: "demo-controls" }, sa.wrap, sb.wrap, sab.wrap),
      h("div", { class: "demo-controls" }, ...qButtons),
      h("div", { class: "fig" }, svg), readout);
    draw();
  };

  // ---- S03: permutations collapse into combinations ---------------------------------------
  DEMOS["order-or-not"] = function (root, lang) {
    const { t } = makeT(lang);
    const people = ["A", "B", "C", "D", "E"];
    const groups = [];
    for (let i = 0; i < 5; i++) for (let j = i + 1; j < 5; j++) for (let k = j + 1; k < 5; k++) groups.push([people[i], people[j], people[k]]);
    const perms = g => [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]].map(o => o.map(i => g[i]));
    let mode = "officers";
    const grid = h("div", { class: "perm-grid" });
    const readout = h("div", { class: "demo-readout" });
    const bOff = button(t("Officers: order by role matters", "Pengurus: urutan peran berpengaruh"), () => { mode = "officers"; draw(); });
    const bDel = button(t("Delegates: only the group matters", "Delegasi: hanya kelompoknya"), () => { mode = "delegates"; draw(); });

    groups.forEach(g => {
      const row = h("div", { class: "perm-row" });
      perms(g).forEach((p, i) => row.append(h("span", { class: "chip" + (i ? " dup-able" : " first"), "data-set": "{" + g.join(", ") + "}" }, p.join(" "))));
      row.append(h("span", { class: "perm-count" }));
      grid.append(row);
    });
    function draw() {
      const del = mode === "delegates";
      bOff.classList.toggle("active", !del);
      bDel.classList.toggle("active", del);
      grid.classList.toggle("collapsed", del);
      grid.querySelectorAll(".chip.first").forEach(c => { c.textContent = del ? c.dataset.set : c.dataset.set.slice(1, -1).split(", ").join(" "); });
      grid.querySelectorAll(".perm-count").forEach(c => { c.textContent = del ? "× 3! = 6 → 1" : ""; });
      fill(readout, 
        h("div", { class: "mono" }, del
          ? "C(5,3) = P(3,5) / 3! = 60 / 6 = 10"
          : "P(3,5) = 5 · 4 · 3 = 60"),
        h("div", { class: "muted" }, del
          ? t("Each row holds the same 3 people in 3! = 6 orders. As delegates they are ONE group, so the 6 lists collapse into 1.",
              "Setiap baris berisi 3 orang yang sama dalam 3! = 6 urutan. Sebagai delegasi mereka SATU kelompok, jadi 6 daftar melebur menjadi 1.")
          : t("Read 'A B C' as chair A, vice-chair B, secretary C. Swapping two people changes the assignment, so all 60 lists are different outcomes.",
              "Baca 'A B C' sebagai ketua A, wakil B, sekretaris C. Menukar dua orang mengubah susunan, jadi ke-60 daftar adalah hasil berbeda.")));
    }
    root.append(h("div", { class: "demo-controls" }, bOff, bDel), grid, readout);
    draw();
  };

  // ---- S04: Bayes base rate on 1000 people --------------------------------------------------
  DEMOS["bayes"] = function (root, lang) {
    const { t, num } = makeT(lang);
    let prior = 0.1, sens = 0.8, fpr = 0.2;
    const COLS = 40, ROWS = 25, C = 14;
    const svg = svgBox(COLS * C + 4, ROWS * C + 4, 240);
    const readout = h("div", { class: "demo-readout" });
    const sP = slider(t("P(D) prior", "P(D) prior"), 0.01, 0.5, 0.01, prior, v => { prior = v; draw(); });
    const sS = slider("P(+ | D)", 0.5, 1, 0.01, sens, v => { sens = v; draw(); });
    const sF = slider("P(+ | D′)", 0, 0.5, 0.01, fpr, v => { fpr = v; draw(); });
    const cells = [];
    for (let i = 0; i < COLS * ROWS; i++) {
      const r = s("rect", { x: 2 + (i % COLS) * C, y: 2 + Math.floor(i / COLS) * C, width: C - 2, height: C - 2, rx: 2 });
      cells.push(r); svg.append(r);
    }
    const legend = h("div", { class: "demo-legend" });
    function draw() {
      const D = Math.round(1000 * prior), TP = Math.round(D * sens), FN = D - TP;
      const FP = Math.round((1000 - D) * fpr), TN = 1000 - D - FP;
      const kinds = [...Array(TP).fill("tp"), ...Array(FN).fill("fn"), ...Array(FP).fill("fp"), ...Array(TN).fill("tn")];
      cells.forEach((c, i) => c.setAttribute("class", "person " + kinds[i]));
      const post = (prior * sens) / (prior * sens + (1 - prior) * fpr);
      legend.replaceChildren(
        h("span", {}, h("i", { class: "sw tp" }), `${TP} ` + t("sick, test +", "sakit, tes +")),
        h("span", {}, h("i", { class: "sw fn" }), `${FN} ` + t("sick, test −", "sakit, tes −")),
        h("span", {}, h("i", { class: "sw fp" }), `${FP} ` + t("healthy, test + (false positive)", "sehat, tes + (positif palsu)")),
        h("span", {}, h("i", { class: "sw tn" }), `${TN} ` + t("healthy, test −", "sehat, tes −")));
      fill(readout, 
        h("div", {}, t(`Out of ${TP + FP} people who test positive, only ${TP} are sick.`, `Dari ${TP + FP} orang yang tesnya positif, hanya ${TP} yang sakit.`)),
        h("div", { class: "mono" }, `P(D | +) = P(D)P(+|D) / [P(D)P(+|D) + P(D′)P(+|D′)] = ${num(prior * sens, 3)} / ${num(prior * sens + (1 - prior) * fpr, 3)} = ${num(post, 3)}`),
        h("div", { class: "bayes-compare" },
          h("span", {}, t("likelihood ", "likelihood ") + "P(+ | D) = ", h("b", {}, num(sens))),
          h("span", {}, t("posterior ", "posterior ") + "P(D | +) = ", h("b", {}, num(post)))),
        h("div", { class: "muted" }, t("Lower the prior and watch the false positives (orange) swamp the true positives. Each square is one of 1000 people (counts rounded).",
          "Turunkan prior dan lihat positif palsu (oranye) mengalahkan positif benar. Setiap kotak adalah satu dari 1000 orang (jumlah dibulatkan).")));
    }
    const preset = (p, se, f) => () => {
      prior = p; sens = se; fpr = f;
      [[sP, p], [sS, se], [sF, f]].forEach(([sl, v]) => { sl.input.value = v; sl.show(); });
      draw();
    };
    root.append(
      h("div", { class: "demo-controls" }, sP.wrap, sS.wrap, sF.wrap),
      h("div", { class: "demo-controls" },
        button(t("Core 4: 1/10, 4/5, 1/5", "Core 4: 1/10, 4/5, 1/5"), preset(0.1, 0.8, 0.2)),
        button(t("Optional B: 1/20, 9/10, 1/10", "Opsional B: 1/20, 9/10, 1/10"), preset(0.05, 0.9, 0.1))),
      h("div", { class: "fig" }, svg), legend, readout);
    draw();
  };

  // ---- S05: PMF ↔ CDF ------------------------------------------------------------------------
  DEMOS["pmf-cdf"] = function (root, lang) {
    const { t, num } = makeT(lang);
    const xs = [1, 2, 4, 8, 16];
    let mass = [5, 10, 35, 40, 10];          // in hundredths, so sums stay exact
    let a = 2, b = 8;
    const ph = onPhone(), W = ph ? 300 : 600, L = ph ? 32 : 46, R = ph ? 6 : 16, XMAX = 18, X = v => L + (v / XMAX) * (W - L - R);
    const svg = ph ? phoneBox(W, 340) : svgBox(W, 350);
    const readout = h("div", { class: "demo-readout" });
    const sliders = xs.map((x, i) => {
      const sl = slider(`p(${x})`, 0, 1, 0.01, mass[i] / 100, v => { mass[i] = Math.round(v * 100); draw(); });
      return sl.wrap;
    });
    const inA = h("input", { type: "number", min: 0, max: 17, value: a, class: "num" });
    const inB = h("input", { type: "number", min: 0, max: 17, value: b, class: "num" });
    inA.addEventListener("input", () => { a = Math.max(0, Math.min(17, Math.round(+inA.value || 0))); draw(); });
    inB.addEventListener("input", () => { b = Math.max(0, Math.min(17, Math.round(+inB.value || 0))); draw(); });
    const F = x => xs.reduce((acc, v, i) => acc + (v <= x ? mass[i] : 0), 0);  // hundredths

    function draw() {
      const total = mass.reduce((p, q) => p + q, 0);
      svg.replaceChildren();
      // PMF panel (top) and CDF panel (bottom)
      const P = { top: 30, h: 110 }, Q = { top: 200, h: 110 };
      for (const [panel, title] of [[P, "p(y)"], [Q, "F(y)"]]) {
        const Y = v => panel.top + panel.h - v * panel.h;
        for (const v of [0, 0.5, 1]) {
          svg.append(s("line", { x1: L, y1: Y(v), x2: W - R, y2: Y(v), class: "grid" }));
          svg.append(s("text", { x: L - 8, y: Y(v) + 4, class: "m", "font-size": 11, "text-anchor": "end" }, num(v, 1)));
        }
        svg.append(s("text", { x: L, y: panel.top - 12, class: "t", "font-size": 13, "font-weight": 700 }, title));
        for (const x of xs) svg.append(s("text", { x: X(x), y: panel.top + panel.h + 15, class: "m", "font-size": 11, "text-anchor": "middle" }, String(x)));
      }
      const YP = v => P.top + P.h - v * P.h, YQ = v => Q.top + Q.h - Math.min(v, 1.2) * Q.h;
      xs.forEach((x, i) => {
        const inRange = x >= a && x <= b;
        svg.append(s("rect", { x: X(x) - (ph ? 5 : 9), y: YP(mass[i] / 100), width: ph ? 10 : 18, height: P.h * mass[i] / 100, class: inRange ? "c4" : "c1", rx: 2 }));
        svg.append(s("text", { x: X(x) + (ph && i === 0 ? 5 : ph && i === 1 ? -5 : 0), y: YP(mass[i] / 100) - 4, class: "t", "font-size": 11,
          "text-anchor": ph && i === 0 ? "end" : ph && i === 1 ? "start" : "middle" }, num(mass[i] / 100)));
      });
      // CDF steps: flat between values, filled dot at each jump
      const edges = [0, ...xs, XMAX];
      for (let i = 0; i < edges.length - 1; i++) {
        const level = F(edges[i]) / 100;
        svg.append(s("line", { x1: X(edges[i]), y1: YQ(level), x2: X(edges[i + 1]), y2: YQ(level), class: "curve c2" }));
        if (i > 0) svg.append(s("circle", { cx: X(edges[i]), cy: YQ(level), r: 4, class: "stepdot" }));
      }
      // query markers on the CDF
      for (const [x, cls] of [[b, "c4"], [a - 1, "c6"]]) {
        if (x < 0) continue;
        svg.append(s("line", { x1: X(x), y1: Q.top, x2: X(x), y2: Q.top + Q.h, class: "curve " + cls, "stroke-dasharray": "4 4" }));
      }
      const Fb = F(b) / 100, Fa1 = a - 1 >= 0 ? F(a - 1) / 100 : 0;
      fill(readout, 
        total !== 100 ? h("div", { class: "warn" }, t(`Not a valid pmf: the masses add to ${num(total / 100)}, not 1.`, `Bukan PMF yang sah: total massanya ${num(total / 100)}, bukan 1.`)) : null,
        h("div", { class: "mono" }, b < a ? t("Empty interval: b < a.", "Interval kosong: b < a.")
          : `P(${a} ≤ Y ≤ ${b}) = F(${b}) − F(${a - 1}) = ${num(Fb)} − ${num(Fa1)} = ${num(Fb - Fa1)}`),
        h("div", { class: "muted" }, t("Orange bars are inside the interval. On the cdf, the orange line is F(b) and the red line is F(a − 1): subtracting F(a − 1), not F(a), keeps the mass at a.",
          "Batang oranye berada di dalam interval. Pada cdf, garis oranye adalah F(b) dan garis merah F(a − 1): mengurangkan F(a − 1), bukan F(a), menjaga massa di a.")));
    }
    // The a/b inputs live outside the readout so redrawing never steals focus while typing.
    root.append(h("div", { class: "demo-controls" }, ...sliders),
      h("div", { class: "fig" }, svg),
      h("div", { class: "demo-controls", ...(ph ? { style: "flex-wrap: nowrap; gap: 7px" } : {}) }, h("span", {}, "P("), inA, h("span", {}, " ≤ Y ≤ "), inB, h("span", {}, ")")),
      readout);
    draw();
  };

  // =====================================================================================
  // Physics (College Physics 2, Ch 21–23)
  // =====================================================================================
  const K = 8.99e9, EPS0 = 8.85e-12;
  const SUP = { "-": "⁻", "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹" };

  // 1.08e-8 → "1.08 × 10⁻⁸" (decimal comma in Indonesian)
  function sci(x, lang, d = 2) {
    if (!isFinite(x)) return "∞";
    if (x === 0) return "0";
    let e = Math.floor(Math.log10(Math.abs(x)));
    let m = x / 10 ** e;
    if (Math.abs(+m.toFixed(d)) >= 10) { m /= 10; e += 1; }
    let str = e === 0 ? m.toFixed(d) : `${m.toFixed(d)} × 10${String(e).split("").map(c => SUP[c]).join("")}`;
    return lang === "id" ? str.replace(".", ",") : str;
  }

  // Line plus a filled triangular head, in SVG units.
  function arrow(x1, y1, x2, y2, cls, head = 8) {
    const a = Math.atan2(y2 - y1, x2 - x1), len = Math.hypot(x2 - x1, y2 - y1);
    if (len < 1) return [];
    const h = Math.min(head, len * 0.6);
    const p = (r, t) => `${x2 - h * Math.cos(a - t)},${y2 - h * Math.sin(a - t)}`;
    return [s("line", { x1, y1, x2: x2 - h * 0.5 * Math.cos(a), y2: y2 - h * 0.5 * Math.sin(a), class: "vec " + cls }),
            s("polygon", { points: `${x2},${y2} ${p(0, 0.45)} ${p(0, -0.45)}`, class: "vechead " + cls })];
  }

  // World coordinates (metres) ↔ SVG pixels.
  function worldMap(W, H, xmin, xmax, ymin, ymax) {
    const sx = W / (xmax - xmin), sy = H / (ymax - ymin);
    return { X: x => (x - xmin) * sx, Y: y => H - (y - ymin) * sy, xmin, xmax, ymin, ymax, scale: sx };
  }

  // Pointer position in SVG units, for dragging.
  function svgPoint(svg, e) {
    const pt = svg.createSVGPoint();
    pt.x = e.clientX; pt.y = e.clientY;
    return pt.matrixTransform(svg.getScreenCTM().inverse());
  }

  // Field of point charges in the plane; q in nC, positions in m → E in N/C.
  function fieldAt(charges, x, y) {
    let ex = 0, ey = 0;
    for (const c of charges) {
      const dx = x - c.x, dy = y - c.y, r2 = dx * dx + dy * dy;
      if (r2 < 1e-9) continue;
      const f = K * c.q * 1e-9 / (r2 * Math.sqrt(r2));
      ex += f * dx; ey += f * dy;
    }
    return [ex, ey];
  }

  // Field lines: start around each positive charge (or each negative one, traced backwards,
  // when there are no positives) and follow E until leaving the view or hitting a charge.
  function traceLines(charges, m) {
    const pos = charges.filter(c => c.q > 0);
    const sources = pos.length ? pos : charges.filter(c => c.q < 0);
    const dir = pos.length ? 1 : -1, lines = [], ds = 0.05;
    const unit = (x, y) => { const [ex, ey] = fieldAt(charges, x, y); const n = Math.hypot(ex, ey) || 1; return [dir * ex / n, dir * ey / n]; };
    for (const c of sources) {
      const n = Math.min(24, Math.max(6, Math.round(6 * Math.abs(c.q))));
      for (let i = 0; i < n; i++) {
        const a = (2 * Math.PI * (i + 0.5)) / n;
        let x = c.x + 0.1 * Math.cos(a), y = c.y + 0.1 * Math.sin(a);
        const pts = [[x, y]];
        for (let step = 0; step < 600; step++) {
          const [ux, uy] = unit(x, y);
          const [vx, vy] = unit(x + ux * ds / 2, y + uy * ds / 2);   // midpoint (RK2) step
          x += vx * ds; y += vy * ds;
          pts.push([x, y]);
          if (x < m.xmin - 1 || x > m.xmax + 1 || y < m.ymin - 1 || y > m.ymax + 1) break;
          if (charges.some(o => o !== c && Math.hypot(x - o.x, y - o.y) < 0.09)) break;
        }
        lines.push(pts);
      }
    }
    return lines;
  }

  // Shared drawing of charges + field lines; returns the <g> nodes to append.
  function drawCharges(m, charges, lines, selected = -1) {
    const out = [];
    for (const pts of lines) {
      out.push(s("polyline", { points: pts.map(([x, y]) => `${m.X(x).toFixed(1)},${m.Y(y).toFixed(1)}`).join(" "), class: "fline" }));
      // one small direction chevron near the middle of each line
      const k = Math.floor(pts.length / 2);
      if (pts.length > 6) out.push(...arrow(m.X(pts[k - 2][0]), m.Y(pts[k - 2][1]), m.X(pts[k][0]), m.Y(pts[k][1]), "fdir", 6));
    }
    charges.forEach((c, i) => {
      out.push(s("circle", { cx: m.X(c.x), cy: m.Y(c.y), r: (11 + Math.min(6, Math.abs(c.q))) * (m.scale < 45 ? 0.72 : 1), class: "charge " + (c.q > 0 ? "pos" : "neg") + (i === selected ? " sel" : "") }));
      out.push(s("text", { x: m.X(c.x), y: m.Y(c.y) + 4, class: "chg-t", "font-size": 11, "text-anchor": "middle" }, (c.q > 0 ? "+" : "−") + Math.abs(c.q)));
    });
    return out;
  }

  // Drag handling on an SVG: hit(pt) returns a key or null; move(key, worldX, worldY).
  function enableDrag(svg, m, hit, move) {
    let key = null;
    svg.style.touchAction = "none";
    svg.addEventListener("pointerdown", e => {
      const p = svgPoint(svg, e);
      key = hit((p.x / m.scale) + m.xmin, m.ymin + (svg.viewBox.baseVal.height - p.y) / m.scale);
      if (key !== null) { svg.setPointerCapture(e.pointerId); e.preventDefault(); }
    });
    svg.addEventListener("pointermove", e => {
      if (key === null) return;
      const p = svgPoint(svg, e);
      const x = Math.max(m.xmin, Math.min(m.xmax, p.x / m.scale + m.xmin));
      const y = Math.max(m.ymin, Math.min(m.ymax, m.ymin + (svg.viewBox.baseVal.height - p.y) / m.scale));
      move(key, x, y);
    });
    const end = () => { key = null; };
    svg.addEventListener("pointerup", end);
    svg.addEventListener("pointercancel", end);
  }

  // Which handle is under the pointer: the nearest one within its own reach, so a handle next to another stays draggable.
  // targets: [[key, {x, y}, reach in metres], …]
  function nearestHandle(x, y, targets) {
    let best = null, bd = Infinity;
    for (const [key, p, reach] of targets) {
      const d = Math.hypot(x - p.x, y - p.y);
      if (d < reach && d < bd) { best = key; bd = d; }
    }
    return best;
  }

  // Redraw at most once per animation frame while dragging.
  function frameThrottle(fn) {
    let queued = false;
    return () => { if (!queued) { queued = true; requestAnimationFrame(() => { queued = false; fn(); }); } };
  }

  // ---- Ch 21: Coulomb force lab ------------------------------------------------------------
  DEMOS["coulomb"] = function (root, lang) {
    const { t, num } = makeT(lang);
    let q1 = 3, q2 = -2, r = 2;   // μC, μC, m
    const ph = onPhone(), W = ph ? 300 : 600, H = 300;
    const svg = ph ? phoneBox(W, H) : svgBox(W, H);
    const readout = h("div", { class: "demo-readout" });
    const s1 = slider("q₁ (μC)", -5, 5, 1, q1, v => { q1 = v; draw(); });
    const s2 = slider("q₂ (μC)", -5, 5, 1, q2, v => { q2 = v; draw(); });
    const sr = slider("r (m)", 0.5, 5, 0.1, r, v => { r = v; draw(); });
    const F = (a, b, d) => K * Math.abs(a * b) * 1e-12 / (d * d);

    function draw() {
      svg.replaceChildren();
      // top: the two charges and their force arrows
      const X = d => ph ? 50 + (d / 5) * 195 : 70 + (d / 5) * 440, cy = 70;
      const x1 = X(0), x2 = X(r);
      svg.append(s("line", { x1: x1, y1: cy, x2: x2, y2: cy, class: "grid" }));
      svg.append(s("text", { x: (x1 + x2) / 2, y: cy - 22, class: "m", "font-size": 12, "text-anchor": "middle" }, `r = ${num(r, 1)} m`));
      const f = F(q1, q2, r), repel = q1 * q2 > 0;
      const len = (q1 && q2 ? Math.max(14, Math.min(110, 30 * Math.log10(1 + f * 1e3) + 14)) : 0) * (ph ? 0.45 : 1);
      if (len) {
        const d1 = repel ? -1 : 1;   // direction of the force on q1 along +x
        svg.append(...arrow(x1, cy, x1 + d1 * len, cy, "c4", 10), ...arrow(x2, cy, x2 - d1 * len, cy, "c4", 10));
      }
      for (const [x, q, name] of [[x1, q1, "q₁"], [x2, q2, "q₂"]]) {
        svg.append(s("circle", { cx: x, cy, r: ph ? 9 : 13, class: "charge " + (q > 0 ? "pos" : q < 0 ? "neg" : "zero") }));
        svg.append(s("text", { x, y: cy + 4, class: "chg-t", "font-size": 12, "text-anchor": "middle" }, q > 0 ? "+" : q < 0 ? "−" : "0"));
        svg.append(s("text", { x, y: cy + (ph && name === "q₂" && x2 - x1 < 72 ? 50 : 34), class: "t", "font-size": 12, "text-anchor": "middle" }, `${name} = ${q} μC`));
      }
      // bottom: F(r) curve for these charges, showing the inverse square
      const P = { x: ph ? 24 : 70, y: 140, w: ph ? 266 : 440, h: 130 }, GX = d => P.x + (d / 5) * P.w, Fmax = F(q1, q2, 0.5) || 1;
      svg.append(s("line", { x1: P.x, y1: P.y + P.h, x2: P.x + P.w, y2: P.y + P.h, class: "ax" }));
      svg.append(s("line", { x1: P.x, y1: P.y, x2: P.x, y2: P.y + P.h, class: "ax" }));
      svg.append(s("text", { x: P.x - 6, y: P.y + 10, class: "m", "font-size": 11, "text-anchor": "end" }, "F"));
      svg.append(s("text", { x: P.x + P.w, y: P.y + P.h + (ph ? 28 : 16), class: "m", "font-size": 11, "text-anchor": "end" }, "r (m)"));
      for (const d of [1, 2, 3, 4, 5]) svg.append(s("text", { x: GX(d), y: P.y + P.h + 16, class: "m", "font-size": 11, "text-anchor": "middle" }, String(d)));
      if (q1 && q2) {
        const pts = [];
        for (let d = 0.5; d <= 5.001; d += 0.05) pts.push(`${GX(d).toFixed(1)},${(P.y + P.h - (F(q1, q2, d) / Fmax) * P.h).toFixed(1)}`);
        svg.append(s("polyline", { points: pts.join(" "), class: "curve c1" }));
        const py = P.y + P.h - (f / Fmax) * P.h;
        svg.append(s("line", { x1: GX(r), y1: py, x2: GX(r), y2: P.y + P.h, class: "curve c4", "stroke-dasharray": "4 4" }));
        svg.append(s("circle", { cx: GX(r), cy: py, r: 5, class: "stepdot" }));
      }
      fill(readout,
        h("div", { class: "mono" }, `F = k|q₁||q₂|/r² = 8.99×10⁹ · ${Math.abs(q1)}×10⁻⁶ · ${Math.abs(q2)}×10⁻⁶ / ${num(r, 1)}² = ${sci(f, lang)} N`),
        h("div", {}, !q1 || !q2 ? t("One charge is zero: no force.", "Satu muatan nol: tidak ada gaya.")
          : repel ? t("Same signs → they REPEL (arrows point apart).", "Tanda sama → TOLAK-MENOLAK (panah saling menjauh).")
                  : t("Opposite signs → they ATTRACT (arrows point together).", "Tanda berlawanan → TARIK-MENARIK (panah saling mendekat).")),
        h("div", { class: "muted" }, t("Try r = 1 m then r = 2 m: the force drops to a quarter. Each charge feels the same size force (Newton's third law).",
          "Coba r = 1 m lalu r = 2 m: gaya turun menjadi seperempat. Kedua muatan merasakan gaya sama besar (hukum III Newton).")));
    }
    root.append(h("div", { class: "demo-controls" }, s1.wrap, s2.wrap, sr.wrap), h("div", { class: "fig" }, svg), readout);
    draw();
  };

  // ---- Ch 21–22: field explorer ----------------------------------------------------------------
  DEMOS["field-explorer"] = function (root, lang) {
    const { t, num } = makeT(lang);
    const ph = onPhone(), W = ph ? 300 : 600, H = ph ? 210 : 420, m = worldMap(W, H, -5, 5, -3.5, 3.5);
    const svg = ph ? phoneBox(W, H) : svgBox(W, H, 300);
    const readout = h("div", { class: "demo-readout" });
    let charges = [], probe = { x: 2, y: 1.5 }, q0 = 1, note = null;
    const sq = slider(t("test charge q₀ (nC)", "muatan uji q₀ (nC)"), -5, 5, 1, q0, v => { q0 = v || 1; redraw(); });
    const PRESETS = {
      single: () => ({ c: [{ x: 0, y: 0, q: 2 }], p: { x: 2, y: 1 }, q0: 1, note: null }),
      dipole: () => ({ c: [{ x: -1, y: 0, q: 2 }, { x: 1, y: 0, q: -2 }], p: { x: 0, y: 1.5 }, q0: 1, note: null }),
      like: () => ({ c: [{ x: -1.3, y: 0, q: 2 }, { x: 1.3, y: 0, q: 2 }], p: { x: 0, y: 0.01 }, q0: 1, note: null }),
      triangle: () => ({ c: [{ x: -2, y: -1.5, q: 6 }, { x: -2, y: 1.5, q: -2 }], p: { x: 2, y: 1.5 }, q0: 5,
        note: t("Ch 21 Example 1: q₁ = +6 nC, q₂ = −2 nC, q₃ = 5 nC at the probe (3-4-5 m triangle). Slide answer: 7.16 × 10⁻⁹ N at 65.2° (it rounds the angle to 37.0°).",
                "Contoh 1 Bab 21: q₁ = +6 nC, q₂ = −2 nC, q₃ = 5 nC di probe (segitiga 3-4-5 m). Jawaban slide: 7,16 × 10⁻⁹ N pada 65,2° (sudutnya dibulatkan 37,0°).") }),
    };
    const load = key => { const p = PRESETS[key](); charges = p.c; probe = p.p; q0 = p.q0; note = p.note; sq.input.value = q0; sq.show(); redraw(); };
    let lines = [];
    const redraw = frameThrottle(() => { lines = traceLines(charges, m); draw(); });

    function draw() {
      svg.replaceChildren(...drawCharges(m, charges, lines));
      const parts = charges.map(c => fieldAt([c], probe.x, probe.y));
      const [ex, ey] = fieldAt(charges, probe.x, probe.y);
      const En = Math.hypot(ex, ey), maxE = Math.max(En, ...parts.map(([a, b]) => Math.hypot(a, b))) || 1;
      const px = m.X(probe.x), py = m.Y(probe.y), L = ph ? 55 : 95;
      parts.forEach(([a, b]) => svg.append(...arrow(px, py, px + L * a / maxE, py - L * b / maxE, "part", 7)));
      if (En > 0) svg.append(...arrow(px, py, px + L * ex / maxE, py - L * ey / maxE, "net", 11));
      svg.append(s("circle", { cx: px, cy: py, r: ph ? 6 : 7, class: "probe" }));
      const ang = Math.atan2(ey, ex) * 180 / Math.PI;
      fill(readout,
        h("div", { class: "mono" }, `E = (${sci(ex, lang)}, ${sci(ey, lang)}) N/C   |E| = ${sci(En, lang)} N/C at ${num(ang, 1)}°`),
        h("div", { class: "mono" }, `F = q₀E = ${q0} nC × E → |F| = ${sci(Math.abs(q0) * 1e-9 * En, lang)} N` + (q0 < 0 ? t("  (opposite to E)", "  (berlawanan E)") : "")),
        note ? h("div", {}, note) : null,
        h("div", { class: "muted" }, t("Drag the charges or the probe (●). Thin arrows: each charge's field; thick arrow: the vector sum. Field lines leave + and end on −.",
          "Geser muatan atau probe (●). Panah tipis: medan tiap muatan; panah tebal: jumlah vektornya. Garis medan keluar dari + dan berakhir di −.")));
    }
    enableDrag(svg, m,
      (x, y) => nearestHandle(x, y, [["probe", probe, ph ? 0.6 : 0.35], ...charges.map((c, i) => [i, c, ph ? 0.6 : 0.4])]),
      (key, x, y) => {
        if (key === "probe") { probe = { x, y }; draw(); }
        else { charges[key] = { ...charges[key], x, y }; note = null; redraw(); }
      });
    root.append(
      h("div", { class: "demo-controls" },
        button(t("Single charge", "Satu muatan"), () => load("single")),
        button(t("Dipole", "Dipol"), () => load("dipole")),
        button(t("Two like charges", "Dua muatan sejenis"), () => load("like")),
        button(t("Ch 21 Ex. 1 triangle", "Segitiga Contoh 1 Bab 21"), () => load("triangle"))),
      h("div", { class: "demo-controls" },
        button(t("+ add positive", "+ tambah positif"), () => { if (charges.length < 4) { charges.push({ x: Math.random() * 4 - 2, y: Math.random() * 3 - 1.5, q: 2 }); redraw(); } }),
        button(t("− add negative", "− tambah negatif"), () => { if (charges.length < 4) { charges.push({ x: Math.random() * 4 - 2, y: Math.random() * 3 - 1.5, q: -2 }); redraw(); } }),
        button(t("Remove last", "Hapus terakhir"), () => { charges.pop(); redraw(); }),
        sq.wrap),
      h("div", { class: "fig" }, svg), readout);
    load("dipole");
  };

  // ---- Ch 22: dipole field on its axis, exact vs 2kp/z³ ----------------------------------------
  DEMOS["dipole-axis"] = function (root, lang) {
    const { t, num } = makeT(lang);
    let z = 3;   // in units of d; k = q = d = 1
    const ph = onPhone(), W = ph ? 300 : 600, H = 260, L = ph ? 34 : 56, R = ph ? 10 : 16, T = 14, B = 34;
    const svg = ph ? phoneBox(W, H) : svgBox(W, H);
    const readout = h("div", { class: "demo-readout" });
    const sz = slider("z / d", 0.6, 10, 0.1, z, v => { z = v; draw(); });
    const exact = z => 1 / (z - 0.5) ** 2 - 1 / (z + 0.5) ** 2, approx = z => 2 / z ** 3;
    const ZMIN = 0.6, ZMAX = 10, YMIN = -3, YMAX = 1.5;   // log10(E)
    const X = v => L + ((v - ZMIN) / (ZMAX - ZMIN)) * (W - L - R), Y = lg => T + ((YMAX - lg) / (YMAX - YMIN)) * (H - T - B);
    function draw() {
      svg.replaceChildren();
      for (let lg = YMIN; lg <= YMAX; lg++) {
        svg.append(s("line", { x1: L, y1: Y(lg), x2: W - R, y2: Y(lg), class: "grid" }));
        svg.append(s("text", { x: L - 6, y: Y(lg) + 4, class: "m", "font-size": 11, "text-anchor": "end" }, "10" + String(lg).split("").map(c => SUP[c]).join("")));
      }
      for (const v of [1, 2, 4, 6, 8, 10]) svg.append(s("text", { x: X(v), y: H - 14, class: "m", "font-size": 11, "text-anchor": "middle" }, String(v)));
      svg.append(s("text", { x: W - R, y: H - 2, class: "m", "font-size": 11, "text-anchor": "end" }, "z / d"));
      for (const [fn, cls, label, ly] of [[exact, "c1", t("exact", "eksak"), 0], [approx, "c4", "2kp/z³", 1]]) {
        const pts = [];
        for (let v = ZMIN; v <= ZMAX + 1e-9; v += 0.05) pts.push(`${X(v).toFixed(1)},${Y(Math.max(YMIN - 1, Math.log10(fn(v)))).toFixed(1)}`);
        svg.append(s("polyline", { points: pts.join(" "), class: "curve " + cls, "clip-path": "none", ...(cls === "c4" ? { "stroke-dasharray": "6 5" } : {}) }));
        svg.append(s("text", { x: W - R - 4, y: T + 14 + ly * 16, class: "lbl " + cls, "font-size": 12, "text-anchor": "end" }, label));
      }
      svg.append(s("line", { x1: X(z), y1: T, x2: X(z), y2: H - B, class: "curve c6", "stroke-dasharray": "4 4" }));
      const ex = exact(z), ap = approx(z), err = (ap - ex) / ex * 100;
      fill(readout,
        h("div", { class: "mono" }, `${t("exact", "eksak")}: kq[1/(z − d/2)² − 1/(z + d/2)²] = ${num(ex, 4)}   ·   2kp/z³ = ${num(ap, 4)}   (kq/d² ${t("units", "satuan")})`),
        h("div", {}, t(`The approximation is off by ${num(Math.abs(err), 1)}%.`, `Pendekatannya meleset ${num(Math.abs(err), 1)}%.`)),
        h("div", { class: "muted" }, t("Close to the dipole (z ≈ d) the approximation is poor; by z = 10d it's within about 0.5%. On this log scale, the 1/z³ fall-off is a straight line.",
          "Dekat dipol (z ≈ d) pendekatannya buruk; pada z = 10d selisihnya sekitar 0,5%. Pada skala log ini, penurunan 1/z³ berupa garis lurus.")));
    }
    root.append(h("div", { class: "demo-controls" }, sz.wrap), h("div", { class: "fig" }, svg), readout);
    draw();
  };

  // ---- Ch 22: ink-jet printer ----------------------------------------------------------------
  DEMOS["ink-jet"] = function (root, lang) {
    const { t, num } = makeT(lang);
    const m_ = 1.3e-10, L = 0.016;
    let Q = -1.5, E = 1.4, vx = 18;   // ×10⁻¹³ C, ×10⁶ N/C (downward), m/s
    const ph = onPhone(), W = ph ? 300 : 600, H = ph ? 150 : 240;
    const svg = ph ? phoneBox(W, H) : svgBox(W, H);
    const readout = h("div", { class: "demo-readout" });
    const sQ = slider("Q (×10⁻¹³ C)", -3, 3, 0.1, Q, v => { Q = v; draw(); });
    const sE = slider(t("E down (×10⁶ N/C)", "E ke bawah (×10⁶ N/C)"), 0, 3, 0.1, E, v => { E = v; draw(); });
    const sv = slider("vₓ (m/s)", 6, 40, 1, vx, v => { vx = v; draw(); });
    const X0 = ph ? 22 : 70, PX = ph ? 180 : 330, MM = ph ? 24.5 : 45, GAP = ph ? 76 : 140, k = PX / 330;   // plate length 16 mm = 330 px (~21 px/mm); vertical 45 px/mm (~2× stretch)
    let anim = null;
    function physics() {
      const ay = (Q * 1e-13) * (-E * 1e6) / m_;   // E points down (−y)
      const tt = L / vx, y = 0.5 * ay * tt * tt, vy = ay * tt;
      return { ay, tt, y, vy };
    }
    function draw(progress = 1) {
      const { ay, tt, y, vy } = physics();
      const cy = H / 2;
      const Y = ym => cy - Math.max(-1.6, Math.min(1.6, ym * 1000)) * MM;
      svg.replaceChildren(
        s("rect", { x: X0, y: cy - 1.75 * MM - 8, width: PX, height: 8, class: "plate" }),
        s("rect", { x: X0, y: cy + 1.75 * MM, width: PX, height: 8, class: "plate" }),
        s("line", { x1: X0 + PX + GAP, y1: 10, x2: X0 + PX + GAP, y2: H - 10, class: "ax" }),
        s("text", { x: X0 + PX + GAP + (ph ? -5 : 6), y: 22, class: "m", "font-size": 12, "text-anchor": ph ? "end" : "start" }, t("paper", "kertas")),
        s("text", { x: X0 + PX / 2, y: cy - 1.75 * MM - 14, class: "m", "font-size": 12, "text-anchor": "middle" }, "L = 1.6 cm"));
      for (let i = 0; i < 5 && E > 0; i++) svg.append(...arrow(X0 + (40 + i * 65) * k, cy - (ph ? 34 : 60), X0 + (40 + i * 65) * k, cy - (ph ? 9 : 20), "efield", 7));
      if (E > 0) svg.append(s("text", { x: X0 + (ph ? 27 : 30), y: cy - (ph ? 22 : 66), class: "m", "font-size": 12 }, "E ↓"));
      // path inside the plates, then straight on (dashed) to the paper; positions in px
      const pts = [];
      for (let i = 0; i <= 40 * progress; i++) {
        const ti = (i / 40) * tt;
        pts.push(`${X0 + (i / 40) * PX},${Y(0.5 * ay * ti * ti)}`);
      }
      svg.append(s("line", { x1: ph ? 2 : 20, y1: cy, x2: X0, y2: cy, class: "curve c1" }));
      svg.append(s("polyline", { points: pts.join(" "), class: "curve c1" }));
      if (progress >= 1) {
        const extra = GAP / PX * L;   // same horizontal scale beyond the plates
        const yPaper = y + vy * (extra / vx);
        svg.append(s("line", { x1: X0 + PX, y1: Y(y), x2: X0 + PX + GAP, y2: Y(yPaper), class: "curve c1", "stroke-dasharray": "5 4" }));
        svg.append(s("circle", { cx: X0 + PX, cy: Y(y), r: 5, class: "stepdot" }));
      }
      const last = pts[pts.length - 1].split(",");
      svg.append(s("circle", { cx: +last[0], cy: +last[1], r: 6, class: "drop" }));
      const dir = y > 0 ? t("UP", "ATAS") : y < 0 ? t("DOWN", "BAWAH") : "—";
      fill(readout,
        h("div", { class: "mono" }, `t = L/vₓ = ${sci(tt, lang)} s   a_y = QE/m = ${sci(ay, lang)} m/s²`),
        h("div", { class: "mono" }, `y = QEL²/(2mvₓ²) = ${sci(Math.abs(y), lang)} m = ${num(Math.abs(y) * 1000, 2)} mm ${dir}`),
        h("div", { class: "muted" }, t("Starts at the slide's example (0.64 mm, deflected up because the drop is negative and E points down). The vertical scale is stretched about 2× so the bend is visible. Gravity is ignored, as on the slide.",
          "Dimulai dari contoh slide (0,64 mm, dibelokkan ke atas karena tetes negatif dan E ke bawah). Skala vertikal diregangkan sekitar 2× agar belokannya terlihat. Gravitasi diabaikan, seperti di slide.")));
    }
    function fire() {
      cancelAnimationFrame(anim);
      const start = performance.now();
      const stepFn = now => { const p = Math.min(1, (now - start) / 900); draw(p); if (p < 1) anim = requestAnimationFrame(stepFn); };
      anim = requestAnimationFrame(stepFn);
    }
    root.append(h("div", { class: "demo-controls" }, sQ.wrap, sE.wrap, sv.wrap, button(t("▶ Fire a drop", "▶ Tembakkan tetes"), fire)),
      h("div", { class: "fig" }, svg), readout);
    draw();
  };

  // ---- Ch 22: dipole in a uniform field --------------------------------------------------------
  DEMOS["dipole-field"] = function (root, lang) {
    const { t, num } = makeT(lang);
    let theta = 60, omega = 0, running = false, anim = null;   // degrees, deg/frame
    const ph = onPhone(), W = ph ? 300 : 600, H = ph ? 440 : 250;
    const svg = ph ? phoneBox(W, H) : svgBox(W, H);
    const readout = h("div", { class: "demo-readout" });
    const sTh = slider("θ (°)", 0, 180, 1, theta, v => { stop(); theta = v; draw(); });
    function stop() { running = false; cancelAnimationFrame(anim); }
    function draw() {
      const th = theta * Math.PI / 180, cx = 150, cy = 125, half = 70;
      svg.replaceChildren();
      for (let i = 0; i < 4; i++) svg.append(...arrow(20, 40 + i * 60, 285, 40 + i * 60, "efield", 8));
      svg.append(s("text", { x: 270, y: 30, class: "m", "font-size": 12 }, "E →"));
      const px = Math.cos(th) * half, py = -Math.sin(th) * half;
      svg.append(s("line", { x1: cx - px, y1: cy - py, x2: cx + px, y2: cy + py, class: "rod" }));
      svg.append(...arrow(cx - px * 0.4, cy - py * 0.4, cx + px * 0.4, cy + py * 0.4, "net", 9));
      svg.append(s("circle", { cx: cx + px, cy: cy + py, r: 12, class: "charge pos" }), s("text", { x: cx + px, y: cy + py + 4, class: "chg-t", "font-size": 12, "text-anchor": "middle" }, "+"));
      svg.append(s("circle", { cx: cx - px, cy: cy - py, r: 12, class: "charge neg" }), s("text", { x: cx - px, y: cy - py + 4, class: "chg-t", "font-size": 12, "text-anchor": "middle" }, "−"));
      // force arrows on each end: +qE right, −qE left
      svg.append(...arrow(cx + px, cy + py, cx + px + 40, cy + py, "c4", 7), ...arrow(cx - px, cy - py, cx - px - 40, cy - py, "c4", 7));
      // U(θ) = −pE cosθ graph
      const G = ph ? { x: 34, y: 256, w: 252, h: 165 } : { x: 330, y: 30, w: 250, h: 180 };
      const GX = d => G.x + (d / 180) * G.w, GY = u => G.y + G.h / 2 - u * (G.h / 2.3);
      svg.append(s("line", { x1: G.x, y1: GY(0), x2: G.x + G.w, y2: GY(0), class: "ax" }));
      svg.append(s("line", { x1: G.x, y1: G.y, x2: G.x, y2: G.y + G.h, class: "ax" }));
      for (const d of [0, 90, 180]) svg.append(s("text", { x: GX(d), y: G.y + G.h + 14, class: "m", "font-size": 11, "text-anchor": "middle" }, d + "°"));
      svg.append(s("text", { x: G.x - 6, y: GY(1) + 4, class: "m", "font-size": 11, "text-anchor": "end" }, "+pE"));
      svg.append(s("text", { x: G.x - 6, y: GY(-1) + 4, class: "m", "font-size": 11, "text-anchor": "end" }, "−pE"));
      const ptsU = [], ptsT = [];
      for (let d = 0; d <= 180; d += 3) { ptsU.push(`${GX(d)},${GY(-Math.cos(d * Math.PI / 180))}`); ptsT.push(`${GX(d)},${GY(Math.sin(d * Math.PI / 180))}`); }
      svg.append(s("polyline", { points: ptsU.join(" "), class: "curve c1" }), s("polyline", { points: ptsT.join(" "), class: "curve c4", "stroke-dasharray": "5 4" }));
      svg.append(s("text", { x: GX(178), y: ph ? GY(-0.35) : GY(-Math.cos(Math.PI)) + 16, class: "lbl c1", "font-size": 12, "text-anchor": "end" }, "U = −pE cosθ"));
      svg.append(s("text", { x: GX(90), y: GY(1) - 6, class: "lbl c4", "font-size": 12, "text-anchor": "middle" }, "|τ| = pE sinθ"));
      const dth = ((theta % 360) + 360) % 360, shown = dth > 180 ? 360 - dth : dth;
      svg.append(s("circle", { cx: GX(shown), cy: GY(-Math.cos(th)), r: 6, class: "stepdot" }));
      const tau = Math.sin(th), U = -Math.cos(th);
      fill(readout,
        h("div", { class: "mono" }, `θ = ${num(shown, 0)}°   τ = pE sinθ = ${num(Math.abs(tau), 2)} pE   U = −pE cosθ = ${num(U, 2)} pE`),
        h("div", {}, shown < 2 ? t("θ ≈ 0°: U is minimum and τ = 0 → stable equilibrium.", "θ ≈ 0°: U minimum dan τ = 0 → kesetimbangan stabil.")
          : shown > 178 ? t("θ ≈ 180°: τ = 0 but U is maximum → unstable; a tiny nudge and it swings away.", "θ ≈ 180°: τ = 0 tetapi U maksimum → labil; sedikit dorongan dan ia berayun menjauh.")
          : t("The torque turns p toward E. Press Release to let it swing.", "Torsi memutar p ke arah E. Tekan Lepas agar berayun.")),
        h("div", { class: "muted" }, t("Net force is zero (the two qE arrows cancel), but they twist the dipole. The swing is like a pendulum; a little damping makes it settle at 0°.",
          "Gaya total nol (dua panah qE saling meniadakan), tetapi keduanya memuntir dipol. Ayunannya seperti bandul; sedikit redaman membuatnya diam di 0°.")));
    }
    function release() {
      stop(); running = true; omega = 0;
      const tick = () => {
        if (!running) return;
        // θ'' = −(pE/I) sinθ − c θ'  (arbitrary units, small damping)
        for (let i = 0; i < 4; i++) { omega += -0.25 * Math.sin(theta * Math.PI / 180) - 0.012 * omega; theta += omega * 0.25; }
        sTh.input.value = Math.round(Math.abs(((theta + 180) % 360 + 360) % 360 - 180)); sTh.show();
        draw();
        if (Math.abs(omega) < 0.01 && Math.abs(Math.sin(theta * Math.PI / 180)) < 0.005) { running = false; return; }
        anim = requestAnimationFrame(tick);
      };
      anim = requestAnimationFrame(tick);
    }
    root.append(h("div", { class: "demo-controls" }, sTh.wrap, button(t("▶ Release", "▶ Lepas"), release),
      button("179°", () => { stop(); theta = 179; sTh.input.value = 179; sTh.show(); draw(); })),
      h("div", { class: "fig" }, svg), readout);
    draw();
  };

  // ---- Ch 23: flux through a tilted loop -------------------------------------------------------
  DEMOS["flux-loop"] = function (root, lang) {
    const { t, num } = makeT(lang);
    let theta = 30;
    const ph = onPhone(), W = ph ? 300 : 600, H = 260;
    const svg = ph ? phoneBox(W, H) : svgBox(W, H);
    const readout = h("div", { class: "demo-readout" });
    const sTh = slider(t("θ between E and the normal (°)", "θ antara E dan normal (°)"), 0, 180, 1, theta, v => { theta = v; draw(); });
    function draw() {
      const th = theta * Math.PI / 180, cx = W / 2, cy = 130, half = 90;
      // edge-on view of the loop: a segment perpendicular to its normal n
      const nx = Math.cos(th), ny = -Math.sin(th);
      const ax = cx - ny * half, ay = cy + nx * half, bx = cx + ny * half, by = cy - nx * half;
      svg.replaceChildren();
      const yTop = Math.min(ay, by), yBot = Math.max(ay, by);
      for (let y = 20; y <= H - 20; y += 20) {
        const crosses = y >= yTop && y <= yBot && Math.abs(Math.cos(th)) > 1e-3;
        svg.append(...arrow(ph ? 6 : 20, y, W - (ph ? 6 : 20), y, crosses ? "fhit" : "efield", 7));
      }
      svg.append(s("line", { x1: ax, y1: ay, x2: bx, y2: by, class: "loop" }));
      svg.append(...arrow(cx, cy, cx + nx * 70, cy + ny * 70, "net", 10));
      svg.append(s("text", { x: cx + nx * 82, y: cy + ny * 82 + 4, class: "lbl c4", "font-size": 13, "text-anchor": "middle" }, "A (n̂)"));
      const phi = Math.cos(th);
      const nLines = Array.from({ length: Math.floor((H - 40) / 20) + 1 }, (_, i) => 20 + i * 20).filter(y => y >= yTop && y <= yBot).length;
      fill(readout,
        h("div", { class: "mono" }, `Φ = EA cosθ = EA · cos${num(theta, 0)}° = ${num(phi, 2)} EA`),
        h("div", {}, Math.abs(phi) < 0.02 ? t("Edge-on: no field lines pass through, so Φ = 0.", "Menyamping: tidak ada garis medan yang menembus, jadi Φ = 0.")
          : phi > 0 ? t(`${nLines} field lines pass through in the direction of A: Φ > 0.`, `${nLines} garis medan menembus searah A: Φ > 0.`)
                    : t(`${nLines} field lines pass through against A: Φ < 0.`, `${nLines} garis medan menembus berlawanan A: Φ < 0.`)),
        h("div", { class: "muted" }, t("The loop is seen edge-on; the arrow is its area vector A, normal to the loop. Highlighted lines cross it. More tilt → fewer lines → less flux.",
          "Loop dilihat dari samping; panahnya adalah vektor luas A, tegak lurus loop. Garis yang disorot menembusnya. Makin miring → makin sedikit garis → fluks makin kecil.")));
    }
    root.append(h("div", { class: "demo-controls" }, sTh.wrap), h("div", { class: "fig" }, svg), readout);
    draw();
  };

  // ---- Ch 23: Gauss' law playground ------------------------------------------------------------
  DEMOS["gauss"] = function (root, lang) {
    const { t, num } = makeT(lang);
    const ph = onPhone(), W = ph ? 300 : 600, H = ph ? 210 : 420, m = worldMap(W, H, -5, 5, -3.5, 3.5);
    const svg = ph ? phoneBox(W, H) : svgBox(W, H, 300);
    const readout = h("div", { class: "demo-readout" });
    let charges = [{ x: -1.2, y: 0.3, q: 3 }, { x: 1.6, y: -0.6, q: -2 }, { x: 3.4, y: 1.8, q: 2 }];
    let G = { x: -1, y: 0, r: 1.6 }, lines = [];
    const sr = slider(t("Gaussian sphere radius (m)", "jari-jari bola Gauss (m)"), 0.3, 3.4, 0.1, G.r, v => { G.r = v; draw(); });
    const redraw = frameThrottle(() => { lines = traceLines(charges, m); draw(); });

    // ∮E·dA over the 3D sphere (charges lie in the plane z = 0), midpoint rule.
    function fluxNumeric() {
      const NT = 60, NP = 120, R = G.r;
      let sum = 0;
      for (let i = 0; i < NT; i++) {
        const th = (i + 0.5) * Math.PI / NT, st = Math.sin(th), ct = Math.cos(th);
        for (let j = 0; j < NP; j++) {
          const ph = (j + 0.5) * 2 * Math.PI / NP;
          const nx = st * Math.cos(ph), ny = st * Math.sin(ph), nz = ct;
          const x = G.x + R * nx, y = G.y + R * ny, z = R * nz;
          let En = 0;
          for (const c of charges) {
            const dx = x - c.x, dy = y - c.y, dz = z, r2 = dx * dx + dy * dy + dz * dz;
            En += K * c.q * 1e-9 * (dx * nx + dy * ny + dz * nz) / (r2 * Math.sqrt(r2));
          }
          sum += En * R * R * st;
        }
      }
      return sum * (Math.PI / NT) * (2 * Math.PI / NP);
    }
    function draw() {
      svg.replaceChildren(...drawCharges(m, charges, lines));
      // circle coloured by the sign of E·n: red where flux leaves, blue where it enters
      const N = 120;
      for (let i = 0; i < N; i++) {
        const a1 = 2 * Math.PI * i / N, a2 = 2 * Math.PI * (i + 1) / N, am = (a1 + a2) / 2;
        const [ex, ey] = fieldAt(charges, G.x + G.r * Math.cos(am), G.y + G.r * Math.sin(am));
        const out = ex * Math.cos(am) + ey * Math.sin(am) > 0;
        svg.append(s("line", { x1: m.X(G.x + G.r * Math.cos(a1)), y1: m.Y(G.y + G.r * Math.sin(a1)), x2: m.X(G.x + G.r * Math.cos(a2)), y2: m.Y(G.y + G.r * Math.sin(a2)), class: "gsurf " + (out ? "out" : "in") }));
      }
      svg.append(s("circle", { cx: m.X(G.x), cy: m.Y(G.y), r: 6, class: "probe" }));
      const inside = charges.filter(c => Math.hypot(c.x - G.x, c.y - G.y) < G.r);
      const qenc = inside.reduce((a, c) => a + c.q, 0);
      const exact = qenc * 1e-9 / EPS0, numeric = fluxNumeric();
      const nearEdge = charges.some(c => Math.abs(Math.hypot(c.x - G.x, c.y - G.y) - G.r) < 0.15);
      fill(readout,
        h("div", {}, t("Inside: ", "Di dalam: ") + (inside.length ? inside.map(c => (c.q > 0 ? "+" : "−") + Math.abs(c.q) + " nC").join(", ") : t("no charge", "tidak ada muatan")) + `   →   q_enc = ${qenc} nC`),
        h("div", { class: "mono" }, `${t("integrated", "diintegralkan")} ∮E·dA ≈ ${num(numeric, 1)} N·m²/C   ·   q_enc/ε₀ = ${num(exact, 1)} N·m²/C`),
        nearEdge ? h("div", { class: "warn" }, t("A charge is almost on the surface; the numerical integral gets inaccurate there.", "Ada muatan hampir di permukaan; integral numerik menjadi kurang akurat di sana.")) : null,
        h("div", { class: "muted" }, t("Drag the centre (●) or any charge, and change the radius. Red arcs: field leaving; blue: entering. The flux only changes when a charge crosses the surface; outside charges send in as much as they send out.",
          "Geser pusat (●) atau muatan mana pun, dan ubah jari-jarinya. Busur merah: medan keluar; biru: masuk. Fluks hanya berubah saat muatan melewati permukaan; muatan di luar memasukkan sebanyak yang dikeluarkannya.")));
    }
    enableDrag(svg, m,
      (x, y) => nearestHandle(x, y, [["centre", G, ph ? 0.7 : 0.5], ...charges.map((c, i) => [i, c, ph ? 0.6 : 0.4])]),
      (key, x, y) => {
        if (key === "centre") { G = { ...G, x, y }; draw(); }
        else { charges[key] = { ...charges[key], x, y }; redraw(); }
      });
    root.append(h("div", { class: "demo-controls" }, sr.wrap), h("div", { class: "fig" }, svg), readout);
    redraw();
  };

  // ---- Ch 23: shells, solid spheres, and the sphere-in-conducting-shell quiz ----------------------
  DEMOS["spheres"] = function (root, lang) {
    const { t, num } = makeT(lang);
    let mode = "shell", r = 4;   // cm; kq = 1
    const ph = onPhone(), W = ph ? 300 : 600, H = ph ? 416 : 280;
    const svg = ph ? phoneBox(W, H) : svgBox(W, H);
    const readout = h("div", { class: "demo-readout" });
    const sr = slider("r (cm)", 0.2, 20, 0.1, r, v => { r = v; draw(); });
    const MODES = {
      shell: { label: t("Uniform shell (R = 5)", "Kulit seragam (R = 5)"),
        E: r => (r < 5 ? 0 : 1 / (r * r)), qenc: r => (r < 5 ? 0 : 1),
        why: r => r < 5 ? t("Inside the shell the Gaussian sphere encloses no charge → E = 0.", "Di dalam kulit, bola Gauss tidak melingkupi muatan → E = 0.")
                        : t("Outside, all of q is enclosed → E = kq/r², like a point charge.", "Di luar, seluruh q terlingkupi → E = kq/r², seperti muatan titik.") },
      solid: { label: t("Uniform solid sphere (R = 5)", "Bola pejal seragam (R = 5)"),
        E: r => (r < 5 ? r / 125 : 1 / (r * r)), qenc: r => Math.min(1, (r / 5) ** 3),
        why: r => r < 5 ? t("Inside, only q(r/R)³ is enclosed → E = kqr/R³, growing linearly.", "Di dalam, hanya q(r/R)³ yang terlingkupi → E = kqr/R³, naik linear.")
                        : t("Outside, all of q is enclosed → E = kq/r².", "Di luar, seluruh q terlingkupi → E = kq/r².") },
      combo: { label: t("Sphere + neutral conducting shell (quiz)", "Bola + kulit konduktor netral (kuis)"),
        E: r => (r < 5 ? r / 125 : r < 10 ? 1 / (r * r) : r < 15 ? 0 : 1 / (r * r)),
        qenc: r => (r < 5 ? (r / 5) ** 3 : r < 10 ? 1 : r < 15 ? 0 : 1),
        why: r => r < 5 ? t("Inside the insulating sphere: E = kqr/R³.", "Di dalam bola isolator: E = kqr/R³.")
          : r < 10 ? t("In the gap: all of q is enclosed → E = kq/r².", "Di celah: seluruh q terlingkupi → E = kq/r².")
          : r < 15 ? t("Inside the metal: E = 0. The inner wall holds −q, so q_enc = 0.", "Di dalam logam: E = 0. Dinding dalam memegang −q, jadi q_enc = 0.")
          : t("Outside: q − q + q = q enclosed → E = kq/r² again.", "Di luar: q − q + q = q terlingkupi → E = kq/r² lagi.") },
    };
    const modeBtns = Object.entries(MODES).map(([key, md]) => { const b = button(md.label, () => { mode = key; draw(); }); b.dataset.key = key; return b; });
    function draw() {
      const md = MODES[mode];
      modeBtns.forEach(b => b.classList.toggle("active", b.dataset.key === mode));
      svg.replaceChildren();
      // left: cross-section with the Gaussian circle at r
      const cx = ph ? 150 : 125, cy = ph ? 102 : 140, S = ph ? 5.2 : 6.2;   // px per cm
      if (mode === "shell") svg.append(s("circle", { cx, cy, r: 5 * S, class: "shellline" }));
      else svg.append(s("circle", { cx, cy, r: 5 * S, class: "solid" }));
      if (mode === "combo") {
        svg.append(s("circle", { cx, cy, r: 12.5 * S, class: "metal", "stroke-width": 5 * S }));
        for (const [name, rr] of [["A", 4], ["B", 8], ["C", 12], ["D", 16]]) {
          svg.append(s("circle", { cx: cx + rr * S * 0.707, cy: cy - rr * S * 0.707, r: 3, class: "stepdot" }));
          svg.append(s("text", { x: cx + rr * S * 0.707 + 5, y: cy - rr * S * 0.707 - 4, class: "t", "font-size": 11 }, name));
        }
      }
      svg.append(s("circle", { cx, cy, r: Math.min(r, 19) * S, class: "gsurf out", "stroke-dasharray": "5 4", fill: "none" }));
      // right: E(r) graph
      const P = ph ? { x: 14, y: 218, w: 274, h: 165 } : { x: 280, y: 20, w: 300, h: 220 }, RMAX = 20, EMAX = 0.045;
      const GX = v => P.x + (v / RMAX) * P.w, GY = e => P.y + P.h - Math.min(e, EMAX) / EMAX * P.h;
      svg.append(s("line", { x1: P.x, y1: P.y + P.h, x2: P.x + P.w, y2: P.y + P.h, class: "ax" }), s("line", { x1: P.x, y1: P.y, x2: P.x, y2: P.y + P.h, class: "ax" }));
      for (const v of [0, 5, 10, 15, 20]) svg.append(s("text", { x: GX(v), y: P.y + P.h + 15, class: "m", "font-size": 11, "text-anchor": "middle" }, String(v)));
      svg.append(s("text", { x: P.x + P.w, y: P.y + P.h + 28, class: "m", "font-size": 11, "text-anchor": "end" }, "r (cm)"));
      svg.append(s("text", { x: P.x + 4, y: P.y + 10, class: "m", "font-size": 11 }, "E (kq/cm²)"));
      const pts = [];
      for (let v = 0.05; v <= RMAX; v += 0.05) pts.push(`${GX(v).toFixed(1)},${GY(md.E(v)).toFixed(1)}`);
      svg.append(s("polyline", { points: pts.join(" "), class: "curve c1" }));
      if (mode === "combo") for (const [name, rr] of [["A", 4], ["B", 8], ["C", 12], ["D", 16]]) {
        svg.append(s("circle", { cx: GX(rr), cy: GY(md.E(rr)), r: 4, class: "stepdot" }));
        svg.append(s("text", { x: GX(rr) + 5, y: GY(md.E(rr)) - 6, class: "t", "font-size": 11 }, name));
      }
      svg.append(s("line", { x1: GX(r), y1: P.y, x2: GX(r), y2: P.y + P.h, class: "curve c4", "stroke-dasharray": "4 4" }));
      const E = md.E(r);
      fill(readout,
        h("div", { class: "mono" }, `r = ${num(r, 1)} cm   q_enc = ${num(md.qenc(r), 3)} q   E = ${num(E, 4)} kq/cm²`),
        h("div", {}, md.why(r)),
        mode === "combo" ? h("div", { class: "mono" }, `A ${num(md.E(4), 4)} > B ${num(md.E(8), 4)} > D ${num(md.E(16), 4)} > C ${num(md.E(12), 0)}`) : null,
        h("div", { class: "muted" }, t("Move r: the dashed circle is the Gaussian sphere. E only depends on the charge it encloses.",
          "Geser r: lingkaran putus-putus adalah bola Gauss. E hanya bergantung pada muatan yang dilingkupinya.")));
    }
    root.append(h("div", { class: "demo-controls" }, ...modeBtns), h("div", { class: "demo-controls" }, sr.wrap), h("div", { class: "fig" }, svg), readout);
    draw();
  };

  // ---- Ch 24: electric potential ----------------------------------------------------------------

  // Potential of point charges in the plane; q in nC, positions in m → V in volts.
  function potentialAt(charges, x, y) {
    let v = 0;
    for (const c of charges) v += K * c.q * 1e-9 / Math.max(0.03, Math.hypot(x - c.x, y - c.y));
    return v;
  }

  // Contour lines of V on a grid (marching squares). Returns one SVG path string per level.
  function contours(charges, m, levels, nx = 110, ny = 77) {
    const dx = (m.xmax - m.xmin) / nx, dy = (m.ymax - m.ymin) / ny;
    const V = [];
    for (let j = 0; j <= ny; j++) { V.push([]); for (let i = 0; i <= nx; i++) V[j].push(potentialAt(charges, m.xmin + i * dx, m.ymin + j * dy)); }
    const P = (i, j) => [m.X(m.xmin + i * dx), m.Y(m.ymin + j * dy)];
    return levels.map(L => {
      let d = "";
      for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) {
        const v = [V[j][i], V[j][i + 1], V[j + 1][i + 1], V[j + 1][i]];
        const corners = [[i, j], [i + 1, j], [i + 1, j + 1], [i, j + 1]];
        const pts = [];
        for (let e = 0; e < 4; e++) {   // edge e joins corner e and corner e+1
          const a = v[e], b = v[(e + 1) % 4];
          if ((a < L) !== (b < L)) {
            const t = (L - a) / (b - a), [i1, j1] = corners[e], [i2, j2] = corners[(e + 1) % 4];
            const [x1, y1] = P(i1, j1), [x2, y2] = P(i2, j2);
            pts.push([x1 + t * (x2 - x1), y1 + t * (y2 - y1)]);
          }
        }
        for (let k = 0; k + 1 < pts.length; k += 2) d += `M${pts[k][0].toFixed(1)},${pts[k][1].toFixed(1)}L${pts[k + 1][0].toFixed(1)},${pts[k + 1][1].toFixed(1)}`;
      }
      return { level: L, d };
    });
  }

  DEMOS["equipotential"] = function (root, lang) {
    const { t, num } = makeT(lang);
    const ph = onPhone(), W = ph ? 300 : 600, H = ph ? 210 : 420, m = worldMap(W, H, -5, 5, -3.5, 3.5);
    const svg = ph ? phoneBox(W, H) : svgBox(W, H, 300);
    const readout = h("div", { class: "demo-readout" });
    const LEVELS = [-160, -80, -40, -20, -10, -5, 0, 5, 10, 20, 40, 80, 160];
    let charges = [], probe = { x: 0, y: 1.5 }, lines = [], iso = [], note = null;
    const ring = arc => Array.from({ length: 12 }, (_, i) => {
      const a = arc ? (-60 + i * (120 / 11)) * Math.PI / 180 : i * Math.PI / 6;
      return { x: 2 * Math.cos(a), y: 2 * Math.sin(a), q: -1 };
    });
    const PRESETS = {
      point: () => ({ c: [{ x: 0, y: 0, q: 2 }], p: { x: 1.5, y: 1 }, n: null }),
      dipole: () => ({ c: [{ x: -1.2, y: 0, q: 2 }, { x: 1.2, y: 0, q: -2 }], p: { x: 0, y: 1.5 }, n: null }),
      ringEven: () => ({ c: ring(false), p: { x: 0, y: 0 }, n: t("12 charges of −1 nC evenly spaced on a 2 m circle: at the centre E = 0 but V ≠ 0.", "12 muatan −1 nC berjarak sama pada lingkaran 2 m: di pusat E = 0 tetapi V ≠ 0.") }),
      ringArc: () => ({ c: ring(true), p: { x: 0, y: 0 }, n: t("Same 12 charges bunched into a 120° arc: V at the centre is unchanged, but E is no longer zero.", "12 muatan yang sama dikumpulkan dalam busur 120°: V di pusat tidak berubah, tetapi E tidak lagi nol.") }),
    };
    const recompute = frameThrottle(() => { lines = traceLines(charges, m); iso = contours(charges, m, LEVELS); draw(); });
    const load = key => { const p = PRESETS[key](); charges = p.c; probe = p.p; note = p.n; recompute(); };

    function draw() {
      svg.replaceChildren();
      for (const { level, d } of iso) if (d) svg.append(s("path", { d, class: "iso " + (level > 0 ? "pos" : level < 0 ? "neg" : "zero") }));
      svg.append(...drawCharges(m, charges, lines));
      const [ex, ey] = fieldAt(charges, probe.x, probe.y), En = Math.hypot(ex, ey);
      const px = m.X(probe.x), py = m.Y(probe.y);
      if (En > 1e-6) { const L = ph ? 40 : 60; svg.append(...arrow(px, py, px + L * ex / En, py - L * ey / En, "net", 10)); }
      svg.append(s("circle", { cx: px, cy: py, r: 7, class: "probe" }));
      const V = potentialAt(charges, probe.x, probe.y);
      fill(readout,
        h("div", { class: "mono" }, `V = ${num(V, 1)} V   |E| = ${En < 0.05 ? "0" : sci(En, lang)} N/C`),
        note ? h("div", {}, note) : null,
        h("div", { class: "muted" }, t("Coloured lines are equipotentials (red: V > 0, blue: V < 0, dashed: V = 0) at ±5, 10, 20, 40, 80, 160 V. Grey lines are field lines. Drag the charges or the probe: equipotentials always cross field lines at 90°.",
          "Garis berwarna adalah ekuipotensial (merah: V > 0, biru: V < 0, putus-putus: V = 0) pada ±5, 10, 20, 40, 80, 160 V. Garis abu-abu adalah garis medan. Geser muatan atau probe: ekuipotensial selalu memotong garis medan 90°.")));
    }
    enableDrag(svg, m,
      (x, y) => nearestHandle(x, y, [["probe", probe, ph ? 0.6 : 0.35], ...charges.map((c, i) => [i, c, ph ? 0.6 : 0.35])]),
      (key, x, y) => {
        if (key === "probe") { probe = { x, y }; draw(); }
        else { charges[key] = { ...charges[key], x, y }; note = null; recompute(); }
      });
    root.append(h("div", { class: "demo-controls" },
      button(t("Point charge", "Muatan titik"), () => load("point")),
      button(t("Dipole", "Dipol"), () => load("dipole")),
      button(t("12 electrons: even", "12 elektron: merata"), () => load("ringEven")),
      button(t("12 electrons: 120° arc", "12 elektron: busur 120°"), () => load("ringArc"))),
      h("div", { class: "fig" }, svg), readout);
    load("dipole");
  };

  DEMOS["accelerate"] = function (root, lang) {
    const { t, num } = makeT(lang);
    const e = 1.6e-19, me = 9.11e-31, mp = 1.67e-27, GAP = 0.01;   // 1 cm gap
    let dV = 100, anim = null, progress = 0;
    const ph = onPhone(), W = ph ? 300 : 600, H = 200;
    const svg = ph ? phoneBox(W, H) : svgBox(W, H);
    const readout = h("div", { class: "demo-readout" });
    const sv = slider("ΔV (V)", 10, 1000, 10, dV, v => { dV = v; progress = 0; draw(); });
    const X0 = ph ? 28 : 70, X1 = ph ? 268 : 530;
    function draw() {
      const ve = Math.sqrt(2 * e * dV / me), vp = Math.sqrt(2 * e * dV / mp);
      // uniform acceleration from rest: x = gap * (t/T)², with T = 2·gap/v
      const te = 2 * GAP / ve, tp = 2 * GAP / vp, tNow = progress * te;
      const fe = Math.min(1, (tNow / te) ** 2), fp = Math.min(1, (tNow / tp) ** 2);
      svg.replaceChildren(
        s("rect", { x: X0 - 10, y: 20, width: 8, height: 160, class: "plate" }),
        s("rect", { x: X1 + 2, y: 20, width: 8, height: 160, class: "plate" }),
        s("text", { x: X0 - 6, y: 14, class: "m", "font-size": 12, "text-anchor": "middle" }, "0 V"),
        s("text", { x: X1 + 6, y: 14, class: "m", "font-size": 12, "text-anchor": "middle" }, `${dV} V`),
        s("text", { x: (X0 + X1) / 2, y: 196, class: "m", "font-size": 12, "text-anchor": "middle" }, t("1 cm gap", "celah 1 cm")));
      for (const [name, f, y, cls] of [[t("electron", "elektron"), fe, 70, "neg"], [t("proton (reversed field)", "proton (medan dibalik)"), fp, 140, "pos"]]) {
        svg.append(s("line", { x1: X0, y1: y, x2: X1, y2: y, class: "grid" }));
        svg.append(s("circle", { cx: X0 + f * (X1 - X0), cy: y, r: cls === "pos" ? 11 : 6, class: "charge " + cls }));
        svg.append(s("text", { x: X0 + 4, y: y - 16, class: "t", "font-size": 12 }, name));
      }
      fill(readout,
        h("div", { class: "mono" }, `K = |q|ΔV = ${dV} eV = ${sci(e * dV, lang)} J  (${t("both", "keduanya")})`),
        h("div", { class: "mono" }, `v_e = √(2eΔV/m_e) = ${sci(ve, lang)} m/s    v_p = ${sci(vp, lang)} m/s    v_e/v_p = ${num(ve / vp, 1)}`),
        progress >= 1 ? h("div", {}, t(`When the electron arrives, the proton has covered only ${num(fp * 100, 2)}% of the gap.`, `Saat elektron tiba, proton baru menempuh ${num(fp * 100, 2)}% celah.`)) : null,
        h("div", { class: "muted" }, t("Same charge size → same energy gained. The proton is about 1836× heavier, so it's √1836 ≈ 43× slower. (Slow motion: the real crossing takes nanoseconds.)",
          "Besar muatan sama → energi yang didapat sama. Proton sekitar 1836× lebih berat, jadi √1836 ≈ 43× lebih lambat. (Gerak lambat: penyeberangan sebenarnya hanya nanodetik.)")));
    }
    function race() {
      cancelAnimationFrame(anim);
      const start = performance.now();
      const step = now => { progress = Math.min(1, (now - start) / 1500); draw(); if (progress < 1) anim = requestAnimationFrame(step); };
      anim = requestAnimationFrame(step);
    }
    root.append(h("div", { class: "demo-controls" }, sv.wrap, button(t("▶ Race", "▶ Adu"), race)), h("div", { class: "fig" }, svg), readout);
    draw();
  };

  DEMOS["potential-sphere"] = function (root, lang) {
    const { t, num } = makeT(lang);
    let mode = "conductor", r = 3;   // cm, R = 5 cm, kq = 1
    const ph = onPhone(), R = 5, W = ph ? 300 : 600, H = 320;
    const svg = ph ? phoneBox(W, H) : svgBox(W, H);
    const readout = h("div", { class: "demo-readout" });
    const sr = slider("r (cm)", 0, 20, 0.1, r, v => { r = v; draw(); });
    const MODES = {
      conductor: { label: t("Conducting sphere / shell", "Bola konduktor / kulit"),
        E: x => (x < R ? 0 : 1 / (x * x)), V: x => (x < R ? 1 / R : 1 / x) },
      solid: { label: t("Uniform solid sphere [ADDED]", "Bola pejal seragam [ADDED]"),
        E: x => (x < R ? x / R ** 3 : 1 / (x * x)), V: x => (x < R ? (3 * R * R - x * x) / (2 * R ** 3) : 1 / x) },
    };
    const btns = Object.entries(MODES).map(([k, md]) => { const b = button(md.label, () => { mode = k; draw(); }); b.dataset.key = k; return b; });
    function graph(y0, hgt, fn, ymax, label, cls) {
      const L = ph ? 24 : 70, Wd = ph ? 266 : 500, X = v => L + (v / 20) * Wd, Y = v => y0 + hgt - (v / ymax) * hgt;
      svg.append(s("line", { x1: L, y1: y0 + hgt, x2: L + Wd, y2: y0 + hgt, class: "ax" }), s("line", { x1: L, y1: y0, x2: L, y2: y0 + hgt, class: "ax" }));
      svg.append(s("line", { x1: X(R), y1: y0, x2: X(R), y2: y0 + hgt, class: "grid" }));
      svg.append(s("text", { x: X(R), y: y0 + hgt + 14, class: "m", "font-size": 11, "text-anchor": "middle" }, "R"));
      svg.append(s("text", { x: L - 8, y: y0 + 12, class: "lbl " + cls, "font-size": 12, "text-anchor": "end" }, label));
      const pts = [];
      for (let v = 0.02; v <= 20; v += 0.05) pts.push(`${X(v).toFixed(1)},${Y(Math.min(fn(v), ymax * 1.05)).toFixed(1)}`);
      svg.append(s("polyline", { points: pts.join(" "), class: "curve " + cls }));
      svg.append(s("line", { x1: X(r), y1: y0, x2: X(r), y2: y0 + hgt, class: "curve c4", "stroke-dasharray": "4 4" }));
      svg.append(s("circle", { cx: X(r), cy: Y(Math.min(fn(Math.max(r, 0.02)), ymax * 1.05)), r: 5, class: "stepdot" }));
    }
    function draw() {
      const md = MODES[mode];
      btns.forEach(b => b.classList.toggle("active", b.dataset.key === mode));
      svg.replaceChildren();
      graph(14, 120, md.E, 0.045, "E", "c1");
      graph(170, 120, md.V, 0.32, "V", "c2");
      svg.append(s("text", { x: ph ? 290 : 570, y: 315, class: "m", "font-size": 11, "text-anchor": "end" }, "r (cm)"));
      const rr = Math.max(r, 0.001);
      fill(readout,
        h("div", { class: "mono" }, `r = ${num(r, 1)} cm   E = ${num(md.E(rr), 4)} kq/cm²   V = ${num(md.V(rr), 4)} kq/cm`),
        h("div", {}, r < R
          ? (mode === "conductor" ? t("Inside: E = 0, so V stays flat at kq/R, the surface value.", "Di dalam: E = 0, jadi V tetap datar pada kq/R, nilai permukaan.")
                                  : t("Inside a solid sphere E ≠ 0, so V keeps rising toward the centre: V = kq(3R² − r²)/(2R³), 1.5× the surface value at r = 0.", "Di dalam bola pejal E ≠ 0, jadi V terus naik ke arah pusat: V = kq(3R² − r²)/(2R³), 1,5× nilai permukaan di r = 0."))
          : t("Outside: E = kq/r² and V = kq/r, exactly like a point charge.", "Di luar: E = kq/r² dan V = kq/r, persis seperti muatan titik.")),
        h("div", { class: "muted" }, t("V(r) = ∫ E dr from r out to infinity: V is the area under the E curve to the right of r. Where E = 0, V is flat.",
          "V(r) = ∫ E dr dari r sampai tak hingga: V adalah luas di bawah kurva E di sebelah kanan r. Di tempat E = 0, V datar.")));
    }
    root.append(h("div", { class: "demo-controls" }, ...btns), h("div", { class: "demo-controls" }, sr.wrap), h("div", { class: "fig" }, svg), readout);
    draw();
  };

  DEMOS["e-from-v"] = function (root, lang) {
    const { t, num } = makeT(lang);
    let mode = "disk", x = 0.5;
    const ph = onPhone(), W = ph ? 300 : 600, H = 300;
    const svg = ph ? phoneBox(W, H) : svgBox(W, H);
    const readout = h("div", { class: "demo-readout" });
    const MODES = {
      disk: { label: t("Charged disk V(z)", "Piringan bermuatan V(z)"), x0: 0, x1: 3, V: z => Math.sqrt(z * z + 1) - z,
        exact: z => 1 - z / Math.sqrt(z * z + 1), units: "σ/2ε₀, R = 1" },
      uniform: { label: t("Uniform field", "Medan seragam"), x0: 0, x1: 3, V: z => 3 - z, exact: () => 1, units: "E = 1" },
      point: { label: t("Point charge V = kq/x", "Muatan titik V = kq/x"), x0: 0.3, x1: 3, V: z => 1 / z, exact: z => 1 / (z * z), units: "kq = 1" },
      hill: { label: t("A bump [ADDED]", "Gundukan [ADDED]"), x0: -3, x1: 3, V: z => Math.exp(-z * z), exact: z => 2 * z * Math.exp(-z * z), units: "" },
    };
    const sx = slider("x", 0, 1, 0.005, 0.2, v => { x = MODES[mode].x0 + v * (MODES[mode].x1 - MODES[mode].x0); draw(); });
    const btns = Object.entries(MODES).map(([k, md]) => {
      const b = button(md.label, () => { mode = k; sx.input.value = 0.2; x = md.x0 + 0.2 * (md.x1 - md.x0); draw(); });
      b.dataset.key = k; return b;
    });
    x = MODES.disk.x0 + 0.2 * 3;
    function draw() {
      const md = MODES[mode];
      btns.forEach(b => b.classList.toggle("active", b.dataset.key === mode));
      const L = ph ? 26 : 60, R = ph ? 10 : 20, T = 20, Hp = 190;
      const xs = []; for (let i = 0; i <= 300; i++) xs.push(md.x0 + (i / 300) * (md.x1 - md.x0));
      const vs = xs.map(md.V), vmin = Math.min(0, ...vs), vmax = Math.max(...vs);
      const X = v => L + ((v - md.x0) / (md.x1 - md.x0)) * (W - L - R), Y = v => T + Hp - ((v - vmin) / (vmax - vmin || 1)) * Hp;
      svg.replaceChildren(
        s("line", { x1: L, y1: Y(0), x2: W - R, y2: Y(0), class: "ax" }),
        s("line", { x1: L, y1: T, x2: L, y2: T + Hp, class: "ax" }),
        s("text", { x: L - 8, y: T + 10, class: "lbl c2", "font-size": 12, "text-anchor": "end" }, "V"),
        s("polyline", { points: xs.map((v, i) => `${X(v).toFixed(1)},${Y(vs[i]).toFixed(1)}`).join(" "), class: "curve c2" }));
      // tangent line from a numerical derivative
      const hh = (md.x1 - md.x0) / 2000, slope = (md.V(x + hh) - md.V(x - hh)) / (2 * hh), Ex = -slope;
      const span = (md.x1 - md.x0) * 0.18;
      svg.append(s("line", { x1: X(x - span), y1: Y(md.V(x) - slope * span), x2: X(x + span), y2: Y(md.V(x) + slope * span), class: "curve c4", "stroke-dasharray": "6 4" }));
      svg.append(s("circle", { cx: X(x), cy: Y(md.V(x)), r: 6, class: "stepdot" }));
      // E arrow under the axis: length ∝ Ex
      const ay = T + Hp + 50, len = Math.max(-200, Math.min(200, Ex * 90)) * (ph ? 0.5 : 1);
      svg.append(s("text", { x: L - 8, y: ay + 4, class: "lbl c4", "font-size": 12, "text-anchor": "end" }, "Eₓ"));
      if (Math.abs(len) > 2) svg.append(...arrow(X(x), ay, X(x) + len, ay, "net", 10));
      else svg.append(s("circle", { cx: X(x), cy: ay, r: 4, class: "stepdot" }));
      fill(readout,
        h("div", { class: "mono" }, `x = ${num(x, 2)}   dV/dx = ${num(slope, 3)}   Eₓ = −dV/dx = ${num(Ex, 3)}` + (md.units ? `   (${md.units})` : "")),
        mode === "disk" ? h("div", { class: "mono" }, `${t("formula", "rumus")}: σ/2ε₀ · (1 − z/√(z² + R²)) = ${num(md.exact(x), 3)}`) : null,
        h("div", { class: "muted" }, t("The dashed line is the tangent. Where V slopes down, E points forward (+x); where V slopes up, E points back; where V is flat, E = 0.",
          "Garis putus-putus adalah garis singgung. Di tempat V menurun, E mengarah maju (+x); di tempat V menanjak, E mengarah mundur; di tempat V datar, E = 0.")));
    }
    root.append(h("div", { class: "demo-controls" }, ...btns), h("div", { class: "demo-controls" }, sx.wrap), h("div", { class: "fig" }, svg), readout);
    draw();
  };

  DEMOS["assemble"] = function (root, lang) {
    const { t, num } = makeT(lang);
    const q = 150e-9, d = 0.12;
    const ph = onPhone();
    const CH = [{ name: "q₁", mult: 1, x: 300, y: 50 }, { name: "q₂", mult: -4, x: 200, y: 223 }, { name: "q₃", mult: 2, x: 400, y: 223 }];
    if (ph) [[110, 40], [30, 178.6], [190, 178.6]].forEach(([x, y], i) => { CH[i].x = x; CH[i].y = y; });
    let placed = 0;
    const W = ph ? 300 : 600, H = ph ? 225 : 270, WX = ph ? 268 : 560;   // WX: where the waiting charges stand
    const svg = ph ? phoneBox(W, H) : svgBox(W, H);
    const readout = h("div", { class: "demo-readout" });
    function workFor(i) {   // work to bring charge i in, given charges 0..i-1 already placed
      let sum = 0;
      for (let j = 0; j < i; j++) sum += K * CH[i].mult * CH[j].mult * q * q / d;
      return sum;
    }
    function draw() {
      svg.replaceChildren();
      for (let i = 0; i < placed; i++) for (let j = i + 1; j < placed; j++)
        svg.append(s("line", { x1: CH[i].x, y1: CH[i].y, x2: CH[j].x, y2: CH[j].y, class: "edge" }));
      if (placed >= 2) svg.append(s("text", { x: CH[0].x, y: ph ? 216 : 262, class: "m", "font-size": 12, "text-anchor": "middle" }, "d = 12 cm"));
      CH.forEach((c, i) => {
        const here = i < placed;
        svg.append(s("circle", { cx: here ? c.x : WX, cy: here ? c.y : 40 + i * 70, r: 16, class: "charge " + (c.mult > 0 ? "pos" : "neg") + (here ? "" : " waiting") }));
        svg.append(s("text", { x: here ? c.x : WX, y: (here ? c.y : 40 + i * 70) + 4, class: "chg-t", "font-size": 11, "text-anchor": "middle" }, (c.mult > 0 ? "+" : "") + c.mult + "q"));
      });
      svg.append(s("text", { x: WX, y: ph ? 14 : 20, class: "m", "font-size": 11, "text-anchor": "middle" }, t("at ∞", "di ∞")));
      const rows = [];
      let total = 0;
      for (let i = 0; i < placed; i++) {
        const w = workFor(i); total += w;
        const terms = i === 0 ? t("no other charges yet", "belum ada muatan lain")
          : CH.slice(0, i).map(o => `k(${CH[i].mult}q)(${o.mult}q)/d`).join(" + ");
        rows.push(h("div", { class: "mono" }, `${t("bring", "bawa")} ${CH[i].name}: W = ${terms} = ${num(w * 1000, 2)} mJ`));
      }
      fill(readout, ...rows,
        h("div", {}, h("b", {}, `U = ${t("total work", "total usaha")} = ${num(total * 1000, 2)} mJ`)),
        placed === 3 ? h("div", {}, t("= −10kq²/d ≈ −17 mJ. Negative: the charges 'want' to come together, so you'd have to do +17 mJ to pull them apart.",
          "= −10kq²/d ≈ −17 mJ. Negatif: muatan-muatan 'ingin' berkumpul, jadi Anda harus melakukan +17 mJ untuk memisahkannya.")) : null,
        h("div", { class: "muted" }, t("q = 150 nC. Each new charge costs (its charge) × (potential made by the charges already there).",
          "q = 150 nC. Setiap muatan baru butuh (muatannya) × (potensial dari muatan yang sudah ada).")));
    }
    root.append(h("div", { class: "demo-controls" },
      button(t("▶ Bring the next charge", "▶ Bawa muatan berikutnya"), () => { if (placed < 3) { placed++; draw(); } }),
      button(t("Reset", "Ulang"), () => { placed = 0; draw(); })),
      h("div", { class: "fig" }, svg), readout);
    draw();
  };

  // ---- Digital Logic ---------------------------------------------------------------------

  // Small toggle button that shows 0/1 and flips on click.
  function bitButton(get, set, label = "") {
    const b = button("", () => { set(get() ? 0 : 1); });
    const show = () => { b.textContent = label + get(); b.classList.toggle("active", !!get()); };
    show();
    return { b, show };
  }

  function table(head, rows) {
    return h("table", { class: "demo-table" },
      h("tr", {}, ...head.map(c => h("th", {}, c))),
      ...rows.map(r => h("tr", { class: r.cls || "" }, ...r.cells.map(c => h("td", {}, c)))));
  }

  // ---- Ch 2: base converter (exact, with fractions) ----
  DEMOS["base-convert"] = function (root, lang) {
    const { t } = makeT(lang);
    const DIG = "0123456789ABCDEF";
    const input = h("input", { type: "text", value: "10100.1101", class: "num", style: "width: 11em" });
    const base = h("select", {}, ...[2, 3, 8, 10, 13, 16].map(b => h("option", { value: b }, t("base ", "basis ") + b)));
    const readout = h("div", { class: "demo-readout" });
    // Value as an exact fraction num / den (BigInt).
    function parse(str, r) {
      const m = str.trim().toUpperCase().match(/^([0-9A-F]*)(?:\.([0-9A-F]*))?$/);
      if (!m || (!m[1] && !m[2])) return null;
      const digits = (m[1] || "") + (m[2] || "");
      let num = 0n;
      for (const ch of digits) {
        const d = DIG.indexOf(ch);
        if (d < 0 || d >= r) return null;
        num = num * BigInt(r) + BigInt(d);
      }
      return { num, den: BigInt(r) ** BigInt((m[2] || "").length), whole: m[1] || "0", frac: m[2] || "" };
    }
    function toBase(num, den, b, maxFrac = 10) {
      const B = BigInt(b);
      let w = num / den, rem = num % den, ws = "";
      do { ws = DIG[Number(w % B)] + ws; w /= B; } while (w > 0n);
      let fs = "";
      while (rem > 0n && fs.length < maxFrac) { rem *= B; fs += DIG[Number(rem / den)]; rem %= den; }
      return ws + (fs ? "." + fs : "") + (rem > 0n ? " …" : "");
    }
    function draw() {
      const r = +base.value, v = parse(input.value, r);
      if (!v) {
        fill(readout, h("div", { class: "warn" }, t(`Not a valid base-${r} number.`, `Bukan bilangan basis ${r} yang sah.`)));
        return;
      }
      const terms = [];
      [...v.whole].forEach((ch, i) => terms.push(`${ch}·${r}^${v.whole.length - 1 - i}`));
      [...v.frac].forEach((ch, i) => terms.push(`${ch}·${r}^−${i + 1}`));
      const dec = Number(v.num) / Number(v.den);
      // Whole part → binary by repeated division, the slide method.
      let q = Number(v.num / v.den), steps = [];
      if (q > 0 && q < 2 ** 20) while (q > 0) { steps.push(`${q} ÷ 2 = ${Math.floor(q / 2)} r ${q % 2}`); q = Math.floor(q / 2); }
      fill(readout,
        table([t("Base", "Basis"), t("Value", "Nilai")], [2, 8, 10, 16].map(b => ({ cells: [String(b), toBase(v.num, v.den, b)], cls: b === r ? "hl" : "" }))),
        h("div", { class: "mono" }, `= ${terms.join(" + ")} = ${dec}`),
        steps.length ? h("div", { class: "mono" }, t("Whole part to binary (read remainders bottom-up): ", "Bagian bulat ke biner (baca sisa dari bawah): ") + steps.join(" · ")) : null,
        h("div", { class: "muted" }, t("“…” means the fraction doesn't end in that base: it was cut after 10 digits.",
          "“…” berarti pecahannya tidak berakhir di basis itu: dipotong setelah 10 digit.")));
    }
    input.addEventListener("input", draw);
    base.addEventListener("change", draw);
    const preset = (txt, b) => button(`${txt}₍${b}₎`, () => { input.value = txt; base.value = b; draw(); });
    root.append(h("div", { class: "demo-controls" }, input, base),
      h("div", { class: "demo-controls" }, preset("329", 13), preset("923", 16), preset("0.7875", 10), preset("174003", 8), preset("15C.38", 16)),
      readout);
    draw();
  };

  // ---- Ch 4: Boolean expressions ----
  // Grammar: sum of products; juxtaposition, · or * = AND; + = OR; ⊕ or ^ = XOR; postfix ' = NOT.
  function parseBool(src) {
    const s = src.replace(/[’′]/g, "'").replace(/\s+/g, "");
    let i = 0;
    const vars = new Set();
    const peek = () => s[i];
    function primary() {
      let node;
      if (peek() === "(") { i++; node = expr(); if (s[i++] !== ")") throw "paren"; }
      else if (/[A-Za-z]/.test(peek() || "")) { const v = s[i++].toUpperCase(); vars.add(v); node = env => env[v]; }
      else if (peek() === "0" || peek() === "1") { const c = s[i++] === "1"; node = () => c; }
      else throw "token";
      while (peek() === "'") { i++; const inner = node; node = env => !inner(env); }
      return node;
    }
    function product() {
      let node = primary();
      while (i < s.length && (/[A-Za-z01(]/.test(peek()) || peek() === "·" || peek() === "*")) {
        if (peek() === "·" || peek() === "*") i++;
        const a = node, b = primary(); node = env => a(env) && b(env);
      }
      return node;
    }
    function xor() {
      let node = product();
      while (peek() === "⊕" || peek() === "^") { i++; const a = node, b = product(); node = env => a(env) !== b(env); }
      return node;
    }
    function expr() {
      let node = xor();
      while (peek() === "+") { i++; const a = node, b = xor(); node = env => a(env) || b(env); }
      return node;
    }
    const f = expr();
    if (i !== s.length) throw "trailing";
    return { f, vars };
  }

  DEMOS["truth-table"] = function (root, lang) {
    const { t } = makeT(lang);
    const e1 = h("input", { type: "text", value: "XY + X'Z + YZ", class: "num", style: "width: 15em" });
    const e2 = h("input", { type: "text", value: "XY + X'Z", class: "num", style: "width: 15em" });
    const readout = h("div", { class: "demo-readout" });
    function draw() {
      let p1, p2;
      try { p1 = parseBool(e1.value); p2 = parseBool(e2.value); }
      catch (e) { fill(readout, h("div", { class: "warn" }, t("Can't read that expression. Use letters, ', +, ·, ⊕ and ( ).", "Ekspresi tidak terbaca. Pakai huruf, ', +, ·, ⊕, dan ( ).")) ); return; }
      const vars = [...new Set([...p1.vars, ...p2.vars])].sort();
      if (vars.length > 5) { fill(readout, h("div", { class: "warn" }, t("At most 5 variables.", "Maksimal 5 variabel."))); return; }
      const n = vars.length, rows = [], on1 = [], on2 = [], diff = [];
      for (let m = 0; m < 2 ** n; m++) {
        const env = {};
        vars.forEach((v, k) => { env[v] = !!((m >> (n - 1 - k)) & 1); });
        const a = +p1.f(env), b = +p2.f(env);
        if (a) on1.push(m); if (b) on2.push(m); if (a !== b) diff.push(m);
        rows.push({ cells: [String(m), ...vars.map(v => +env[v] + ""), a + "", b + ""], cls: a !== b ? "bad" : "" });
      }
      const sig = on => `Σ(${on.join(", ")})`;
      fill(readout,
        h("div", {}, h("b", { class: diff.length ? "no" : "ok" }, diff.length
          ? t(`Not equivalent: they differ in row(s) ${diff.join(", ")}.`, `Tidak ekuivalen: berbeda di baris ${diff.join(", ")}.`)
          : t("Equivalent: same output in every row (perfect induction).", "Ekuivalen: output sama di setiap baris (induksi sempurna)."))),
        h("div", { class: "mono" }, `F₁ = ${sig(on1)}`), h("div", { class: "mono" }, `F₂ = ${sig(on2)}`),
        table(["#", ...vars, "F₁", "F₂"], rows));
    }
    e1.addEventListener("input", draw); e2.addEventListener("input", draw);
    const preset = (label, a, b) => button(label, () => { e1.value = a; e2.value = b; draw(); });
    root.append(
      h("div", { class: "demo-controls" }, h("label", {}, "F₁ = ", e1), h("label", {}, "F₂ = ", e2)),
      h("div", { class: "demo-controls" },
        preset(t("Consensus", "Konsensus"), "XY + X'Z + YZ", "XY + X'Z"),
        preset("DeMorgan", "(XY)'", "X' + Y'"),
        preset(t("Common mistake", "Kesalahan umum"), "(X+Y)(X+Z)", "X+Y+Z"),
        preset("PS2 (a)", "BC+D+D'(B'+C')(AD+B)", "B+D"),
        preset(t("Blood types", "Golongan darah"), "XY + MN' + X'Y'N' + YM'N", "X'Y'M'N' + X'Y'MN' + X'YM'N + X'YMN' + XY'MN' + XYM'N' + XYM'N + XYMN' + XYMN")),
      readout);
    draw();
  };

  // ---- Ch 4: Karnaugh map with an exact minimizer ----
  function primeImplicants(on, dc) {
    let terms = [...new Set([...on, ...dc])].map(m => [m, 0]);
    const primes = [];
    while (terms.length) {
      const used = new Set(), next = new Map();
      for (let a = 0; a < terms.length; a++) for (let b = a + 1; b < terms.length; b++) {
        const [va, ma] = terms[a], [vb, mb] = terms[b], d = va ^ vb;
        if (ma === mb && d && !(d & (d - 1))) { next.set(`${va & ~d},${ma | d}`, [va & ~d, ma | d]); used.add(a); used.add(b); }
      }
      terms.forEach((tm, k) => { if (!used.has(k)) primes.push(tm); });
      terms = [...next.values()];
    }
    return primes;
  }
  const covers = ([v, mask], m) => (m & ~mask) === v;
  function minimalCover(n, on, dc) {
    if (!on.length) return [];
    const all = primeImplicants(on, dc), lits = ([, mask]) => n - mask.toString(2).split("1").length + 1;
    // Essential primes (the only cover of some 1) belong to every minimal sum: take them first.
    const ess = [];
    for (const m of on) {
      const cov = all.filter(p => covers(p, m));
      if (cov.length === 1 && !ess.includes(cov[0])) ess.push(cov[0]);
    }
    const left = on.filter(m => !ess.some(p => covers(p, m)));
    const P = all.filter(p => !ess.includes(p) && left.some(m => covers(p, m)));
    let best = left.length ? null : { terms: [] };
    const pick = (start, chosen, k) => {
      if (chosen.length === k) {
        if (left.every(m => chosen.some(p => covers(p, m)))) {
          const cost = chosen.reduce((c, p) => c + lits(p), 0);
          if (!best || cost < best.cost) best = { cost, terms: [...chosen] };
        }
        return;
      }
      for (let j = start; j < P.length; j++) { chosen.push(P[j]); pick(j + 1, chosen, k); chosen.pop(); }
    };
    for (let k = 1; k <= P.length && !best; k++) pick(0, [], k);
    return [...ess, ...best.terms];
  }
  function termText([v, mask], names) {
    const n = names.length;
    const out = names.map((x, k) => { const bit = 1 << (n - 1 - k); return mask & bit ? "" : x + (v & bit ? "" : "′"); }).join("");
    return out || "1";
  }

  DEMOS["kmap"] = function (root, lang) {
    const { t } = makeT(lang);
    const GRAY = [0, 1, 3, 2];
    const NAMES = { 2: ["X", "Y"], 3: ["X", "Y", "Z"], 4: ["W", "X", "Y", "Z"] };
    let n = 4, cell = {};      // minterm → 0 | 1 | "d"
    const ph = onPhone(), svg = ph ? phoneBox(292, 300) : svgBox(360, 300, 300);
    const readout = h("div", { class: "demo-readout" });
    const sizeBtns = [2, 3, 4].map(k => button(t(`${k} variables`, `${k} variabel`), () => { n = k; cell = {}; draw(); }));
    function layout() {
      const rb = n === 4 ? 2 : 1, cb = n - rb;
      const rows = rb === 2 ? GRAY : [0, 1], cols = cb === 2 ? GRAY : [0, 1];
      return { rb, cb, rows, cols, at: (r, c) => (rows[r] << cb) | cols[c] };
    }
    function draw() {
      sizeBtns.forEach((b, k) => b.classList.toggle("active", k + 2 === n));
      const names = NAMES[n], L = layout(), on = [], dc = [];
      for (const [m, v] of Object.entries(cell)) { if (v === 1) on.push(+m); if (v === "d") dc.push(+m); }
      const sol = minimalCover(n, on, dc);
      const X0 = ph ? 62 : 90, Y0 = 70, S = 56;
      svg.replaceChildren();
      const bits = (v, k) => v.toString(2).padStart(k, "0");
      svg.append(s("text", { x: X0 - 12, y: Y0 - 12, class: "m", "font-size": 13, "text-anchor": "end" },
        names.slice(0, L.rb).join("") + " \\ " + names.slice(L.rb).join("")));
      L.cols.forEach((c, j) => svg.append(s("text", { x: X0 + j * S + S / 2, y: Y0 - 10, class: "t", "font-size": 14, "text-anchor": "middle" }, bits(c, L.cb))));
      L.rows.forEach((r, i) => svg.append(s("text", { x: X0 - 12, y: Y0 + i * S + S / 2 + 5, class: "t", "font-size": 14, "text-anchor": "end" }, bits(r, L.rb))));
      L.rows.forEach((_, i) => L.cols.forEach((_, j) => {
        const m = L.at(i, j), v = cell[m] || 0, x = X0 + j * S, y = Y0 + i * S;
        const g = s("g", { style: "cursor: pointer" },
          s("rect", { x, y, width: S, height: S, class: "cell" + (v === 1 ? " on" : "") }),
          s("text", { x: x + S / 2, y: y + S / 2 + 6, class: "t", "font-size": 18, "text-anchor": "middle", "font-weight": 700 }, v === 0 ? "" : v === 1 ? "1" : "d"),
          s("text", { x: x + 4, y: y + 12, class: "m", "font-size": ph ? 11 : 10 }, String(m)));
        sol.forEach((p, k) => { if (covers(p, m)) g.append(s("circle", { cx: x + 10 + k * 9, cy: y + S - 9, r: 3.5, style: `fill: var(--c${(k % 6) + 1})` })); });
        g.addEventListener("click", () => { cell[m] = v === 0 ? 1 : v === 1 ? "d" : 0; draw(); });
        svg.append(g);
      }));
      fill(readout,
        h("div", { class: "mono" }, `F = Σ(${on.sort((a, b) => a - b).join(", ")})` + (dc.length ? ` + d(${dc.sort((a, b) => a - b).join(", ")})` : "")),
        h("div", {}, h("b", {}, t("Minimal sum: ", "Jumlah minimal: ")),
          on.length === 0 ? "F = 0" : sol.length === 1 && sol[0][1] === 2 ** n - 1 ? "F = 1" :
          h("span", {}, "F = ", ...sol.flatMap((p, k) => [k ? " + " : "", h("b", { style: `color: var(--c${(k % 6) + 1})` }, termText(p, names))]))),
        h("div", { class: "muted" }, t("Click a cell: blank → 1 → d → blank. Coloured dots show which group covers each cell. Remember the map wraps around at the edges.",
          "Klik sel: kosong → 1 → d → kosong. Titik berwarna menunjukkan kelompok yang menutup setiap sel. Ingat peta menyambung di tepinya.")));
    }
    const preset = (label, k, on, dc = []) => button(label, () => { n = k; cell = {}; on.forEach(m => cell[m] = 1); dc.forEach(m => cell[m] = "d"); draw(); });
    root.append(h("div", { class: "demo-controls" }, ...sizeBtns, button(t("Clear", "Hapus"), () => { cell = {}; draw(); })),
      h("div", { class: "demo-controls" },
        preset(t("Slide: primes", "Slide: prima"), 4, [1, 2, 3, 5, 7, 11, 13]),
        preset(t("Slide: Σ(1,2,5,7)", "Slide: Σ(1,2,5,7)"), 3, [1, 2, 5, 7]),
        preset(t("Don't-care demo", "Contoh don't-care"), 3, [0, 1, 2, 4], [5, 6])),
      h("div", { class: "fig" }, svg), readout);
    draw();
  };

  // ---- Ch 6: decoder and multiplexer lab ----
  DEMOS["decoder-mux"] = function (root, lang) {
    const { t } = makeT(lang);
    let mode = "dec", A = [0, 1, 1], G1 = 1, G2A = 0, G2B = 0, D = [0, 0, 0, 1, 0, 1, 1, 1], pick = new Set();
    const readout = h("div", { class: "demo-readout" }), controls = h("div", {});
    const modeBtns = [["dec", t("74x138 decoder", "Decoder 74x138")], ["mux", t("8:1 multiplexer", "Multiplexer 8:1")]]
      .map(([m, label]) => button(label, () => { mode = m; draw(); }));
    const led = on => h("span", { style: `display:inline-block;width:12px;height:12px;border-radius:50%;margin-right:4px;vertical-align:-1px;background:${on ? "var(--accent)" : "var(--line)"}` });
    function draw() {
      modeBtns.forEach((b, k) => b.classList.toggle("active", ["dec", "mux"][k] === mode));
      const sel = A[0] * 4 + A[1] * 2 + A[2];
      const selBits = ["A2", "A1", "A0"].map((nm, k) => bitButton(() => A[k], v => { A[k] = v; draw(); }, nm + " = ").b);
      if (mode === "dec") {
        const en = G1 === 1 && G2A === 0 && G2B === 0;
        fill(controls, h("div", { class: "demo-controls" }, ...selBits),
          h("div", { class: "demo-controls" },
            bitButton(() => G1, v => { G1 = v; draw(); }, "G1 = ").b,
            bitButton(() => G2A, v => { G2A = v; draw(); }, "G2A_L = ").b,
            bitButton(() => G2B, v => { G2B = v; draw(); }, "G2B_L = ").b));
        const yl = [...Array(8)].map((_, i) => (en && i === sel ? 0 : 1));
        const F = [...pick].some(i => yl[i] === 0) ? 1 : 0;
        fill(readout,
          h("div", {}, h("b", {}, en ? t(`Enabled: output Y${sel}_L goes LOW.`, `Aktif: output Y${sel}_L menjadi LOW.`)
            : t("Disabled (needs G1 = 1, G2A_L = 0, G2B_L = 0): every output stays HIGH.", "Nonaktif (perlu G1 = 1, G2A_L = 0, G2B_L = 0): semua output tetap HIGH."))),
          h("div", { class: "mono" }, "Y_L(0 to 7) = \"" + yl.join("") + "\""),
          h("div", { class: "demo-controls" }, ...yl.map((v, i) => {
            const b = button("", () => { pick.has(i) ? pick.delete(i) : pick.add(i); draw(); });
            b.append(led(v === 0), `Y${i}_L`); b.classList.toggle("active", pick.has(i)); return b;
          })),
          h("div", {}, t("Build a function: click outputs to feed them into a NAND. ", "Bangun fungsi: klik output untuk memasukkannya ke NAND. "),
            pick.size ? h("b", {}, `F = Σ(${[...pick].sort().join(", ")}) = NAND(${[...pick].sort().map(i => `Y${i}_L`).join(", ")}) = ${F}`) : null),
          h("div", { class: "muted" }, t("A NAND outputs 1 when ANY of its inputs is 0, so it ORs the active-low minterm lines.",
            "NAND mengeluarkan 1 jika SALAH SATU inputnya 0, jadi ia meng-OR-kan garis minterm aktif-rendah.")));
      } else {
        fill(controls, h("div", { class: "demo-controls" }, ...selBits.map((b, k) => { b.textContent = ["C", "B", "A"][k] + " = " + A[k]; return b; })),
          h("div", { class: "demo-controls" }, ...D.map((_, i) => bitButton(() => D[i], v => { D[i] = v; draw(); }, `D${i} = `).b)));
        const on = D.map((v, i) => (v ? i : -1)).filter(i => i >= 0);
        fill(readout,
          h("div", {}, h("b", {}, t(`Select CBA = ${A.join("")} = ${sel} → Y = D${sel} = ${D[sel]}`, `Pilih CBA = ${A.join("")} = ${sel} → Y = D${sel} = ${D[sel]}`))),
          h("div", { class: "mono" }, `Y = Σ mᵢ·Dᵢ  →  F(C,B,A) = Σ(${on.join(", ")})`),
          h("div", { class: "muted" }, t("Setting each Dᵢ to the function's value in row i turns the MUX into that function (the slide example 0,0,0,1,0,1,1,1 is the majority function).",
            "Mengisi setiap Dᵢ dengan nilai fungsi di baris i mengubah MUX menjadi fungsi itu (contoh slide 0,0,0,1,0,1,1,1 adalah fungsi mayoritas).")));
      }
    }
    root.append(h("div", { class: "demo-controls" }, ...modeBtns), controls, readout);
    draw();
  };

  // ---- Ch 5–6: step through VHDL loops ----
  DEMOS["vhdl-loop"] = function (root, lang) {
    const { t } = makeT(lang);
    const PROGS = {
      conv_int: { label: "CONV_INTEGER", input: "10011", head: ["i", "X(i)", "RESULT*2", "RESULT"],
        run(x) {
          if (!/^[01]{1,16}$/.test(x)) return null;
          let R = 0; const rows = [];
          [...x].forEach((b, i) => { const d = R * 2; R = d + +b; rows.push([i, `'${b}'`, d, R]); });
          return { rows, result: `RESULT = ${R}` };
        } },
      conv_vec: { label: "CONV_STD_LOGIC_VECTOR", input: "19, 5", head: ["i", "temp", "temp mod 2", "result(i)", "temp/2"],
        run(x) {
          const m = x.match(/^\s*(\d{1,6})\s*,\s*(\d{1,2})\s*$/); if (!m) return null;
          let temp = +m[1]; const size = +m[2], res = Array(size).fill("0"), rows = [];
          if (size < 1 || size > 20) return null;
          for (let i = 0; i < size; i++) { const r = temp % 2; res[size - 1 - i] = String(r); rows.push([i, temp, r, `'${r}'`, Math.floor(temp / 2)]); temp = Math.floor(temp / 2); }
          return { rows, result: `result = "${res.join("")}"` + (temp ? t("  (too few bits: the high part was lost)", "  (bit kurang: bagian atas hilang)") : "") };
        } },
      parity: { label: "parity9", input: "100110101", head: ["j", "I(j)", "p := not p?", "p"],
        run(x) {
          if (!/^[01]{9}$/.test(x)) return null;
          let p = +x[0]; const rows = [["—", `'${x[0]}'`, "p := I(1)", `'${p}'`]];
          for (let j = 2; j <= 9; j++) { const flip = x[j - 1] === "1"; if (flip) p ^= 1; rows.push([j, `'${x[j - 1]}'`, flip ? t("yes", "ya") : "—", `'${p}'`]); }
          return { rows, result: `ODD <= '${p}', EVEN <= '${1 - p}'` };
        } },
      prime: { label: "prime9", input: "9", head: ["i", "NI mod i", "NI /= i", "prime"],
        run(x) {
          if (!/^\d{1,3}$/.test(x) || +x > 255) return null;
          const NI = +x, rows = []; let prime = true;
          if (NI === 1 || NI === 2) rows.push(["—", "—", "—", t("true (boundary case)", "true (kasus batas)")]);
          else for (let i = 2; i <= 253; i++) {
            const r = NI % i, hit = r === 0 && NI !== i;
            if (hit) prime = false;
            if (i <= 8 || hit) rows.push([i, r, NI !== i ? t("yes", "ya") : t("no", "tidak"), hit ? "false → exit" : "true"]);
            if (hit) break;
            if (i === 9) rows.push(["…", "…", "…", t("true (keeps going to 253)", "true (terus sampai 253)")]);
          }
          return { rows, result: `F <= '${prime ? 1 : 0}'` };
        } },
    };
    let key = "conv_int", shown = 0;
    const input = h("input", { type: "text", class: "num", style: "width: 9em" });
    const readout = h("div", { class: "demo-readout" });
    const progBtns = Object.entries(PROGS).map(([k, p]) => button(p.label, () => { key = k; input.value = p.input; shown = 0; draw(); }));
    function draw() {
      progBtns.forEach((b, k) => b.classList.toggle("active", Object.keys(PROGS)[k] === key));
      const P = PROGS[key], out = P.run(input.value);
      if (!out) { fill(readout, h("div", { class: "warn" }, t(`Input format: ${P.input}`, `Format input: ${P.input}`))); return; }
      const rows = out.rows.slice(0, shown);
      fill(readout,
        table(P.head, rows.map((r, k) => ({ cells: r.map(String), cls: k === shown - 1 ? "hl" : "" }))),
        shown >= out.rows.length ? h("div", {}, h("b", { class: "ok" }, out.result))
          : h("div", { class: "muted" }, t(`Step ${shown} of ${out.rows.length}`, `Langkah ${shown} dari ${out.rows.length}`)));
    }
    input.addEventListener("input", () => { shown = 0; draw(); });
    root.append(h("div", { class: "demo-controls" }, ...progBtns),
      h("div", { class: "demo-controls" }, h("label", {}, t("Input ", "Input "), input),
        button(t("▶ Step", "▶ Langkah"), () => { shown++; draw(); }),
        button(t("Run all", "Jalankan semua"), () => { shown = 1e9; draw(); }),
        button(t("Reset", "Ulang"), () => { shown = 0; draw(); })),
      readout);
    input.value = PROGS[key].input;
    draw();
  };

  // <mobile-demos>
  // ================= Mobile Development demos (spliced into demos.js; source: tools/mobile-development/) =================
  // Animations use setTimeout chains that stop by themselves when the demo is removed from the page.
  function mobTimers(root) {
    const ids = [];
    return {
      later(fn, ms) { const id = setTimeout(() => { if (root.isConnected) fn(); }, ms); ids.push(id); return id; },
      clear() { ids.splice(0).forEach(clearTimeout); },
    };
  }
  function mobPhone(...kids) {
    return h("div", { class: "mob-phone" }, h("div", { class: "mob-notch" }), ...kids);
  }

  // ---- Ch 1: the five layers, animated request ----
  DEMOS["layers"] = function (root, lang) {
    const { t } = makeT(lang);
    const tm = mobTimers(root);
    const NAMES = ["Applications", "Application Framework", "Android Runtime", "Platform Libraries", "Linux Kernel"];
    const FEATURES = {
      photo: { label: t("Take a photo", "Ambil foto"), steps: [
        [0, "down", t("The user taps the shutter button in the Camera app.", "User menekan tombol shutter di app Kamera.")],
        [1, "down", t("The app calls the Camera API; the camera system service (Framework) handles the request.", "App memanggil Camera API; camera system service (Framework) menangani permintaan.")],
        [3, "down", t("Native camera and image-processing libraries prepare the request.", "Library native kamera dan pemrosesan gambar menyiapkan permintaan.")],
        [4, "down", t("The camera driver in the Linux Kernel talks to the camera hardware, which captures light.", "Driver kamera di Linux Kernel berbicara dengan hardware kamera, yang menangkap cahaya.")],
        [3, "up", t("Image data travels back up to the native libraries.", "Data gambar naik kembali ke library native.")],
        [1, "up", t("The framework hands the result to the app.", "Framework menyerahkan hasil ke app.")],
        [0, "up", t("The app shows the photo.", "App menampilkan foto.")]] },
      location: { label: t("Get location", "Ambil lokasi"), steps: [
        [0, "down", t("The navigation app asks for the current location (the user must allow the permission).", "App navigasi meminta lokasi saat ini (user harus mengizinkan permission).")],
        [1, "down", t("The framework Location API passes the request to the system location service.", "Location API framework meneruskan permintaan ke system location service.")],
        [4, "down", t("Drivers for GPS, Wi-Fi and sensors read the hardware.", "Driver GPS, Wi-Fi, dan sensor membaca hardware.")],
        [1, "up", t("The system location service returns the position through the framework.", "System location service mengembalikan posisi lewat framework.")],
        [0, "up", t("The app draws the position on the map.", "App menggambar posisi di peta.")]] },
      video: { label: t("Play a video", "Putar video"), steps: [
        [0, "down", t("The user taps Play in the video app.", "User menekan Play di app video.")],
        [1, "down", t("The media framework opens the file or stream.", "Media framework membuka file atau stream.")],
        [3, "down", t("Media and codec libraries decode the video and audio.", "Library media dan codec mendekode video dan audio.")],
        [4, "down", t("Audio and display drivers play sound and draw frames.", "Driver audio dan layar memutar suara dan menggambar frame.")],
        [0, "up", t("Pictures and sound reach the user. One tap crossed several layers.", "Gambar dan suara sampai ke user. Satu tap melewati beberapa layer.")]] },
    };
    let key = "photo", step = -1, playing = false;
    const phone = onPhone(), LW = phone ? 236 : 400, MX = phone ? 276 : 465;   // layer width, marker position
    const svg = phone ? phoneBox(300, 300) : svgBox(520, 300, 420);
    const rects = NAMES.map((n, i) => {
      const r = s("rect", { x: 10, y: 10 + i * 50, width: LW, height: 42, rx: 8, class: "mob-lay" });
      const tx = s("text", { x: 10 + LW / 2, y: 36 + i * 50, "text-anchor": "middle", class: "mob-laytxt" }, n);
      svg.append(r, tx);
      return r;
    });
    svg.append(s("rect", { x: 10, y: 262, width: LW, height: 28, rx: 8, class: "mob-hw" }),
      s("text", { x: 10 + LW / 2, y: 281, "text-anchor": "middle", class: "mob-laytxt", style: phone ? "font-size: 13px" : "" }, t("Hardware (camera, GPS, screen)", "Hardware (kamera, GPS, layar)")));
    const marker = s("g", { class: "mob-marker" }, s("circle", { cx: MX, cy: 31, r: 13 }), s("text", { x: MX, y: 36, "text-anchor": "middle", class: "mob-arrow" }, ""));
    svg.append(marker);
    const arrow = marker.querySelector("text");
    const caption = h("div", { class: "demo-readout" });
    const btnRow = h("div", { class: "demo-controls" });
    const featBtns = Object.entries(FEATURES).map(([k, f]) => button(f.label, () => { tm.clear(); playing = false; key = k; step = -1; draw(); }));
    const playBtn = button("▶ " + t("Play", "Putar"), () => { if (playing) return; playing = true; if (step >= FEATURES[key].steps.length - 1) step = -1; tick(); });
    function tick() {
      if (!playing) return;
      if (step >= FEATURES[key].steps.length - 1) { playing = false; draw(); return; }
      step++; draw();
      tm.later(tick, 1700);
    }
    function draw() {
      const F = FEATURES[key];
      featBtns.forEach((b, i) => b.classList.toggle("active", Object.keys(FEATURES)[i] === key));
      rects.forEach((r, i) => r.classList.toggle("on", step >= 0 && F.steps[step][0] === i));
      const cur = step >= 0 ? F.steps[step] : null;
      marker.style.transform = `translateY(${(cur ? cur[0] : 0) * 50}px)`;
      marker.classList.toggle("idle", !cur);
      arrow.textContent = cur ? (cur[1] === "down" ? "↓" : "↑") : "";
      fill(caption,
        cur ? h("div", {}, h("b", {}, t(`Step ${step + 1} of ${F.steps.length}`, `Langkah ${step + 1} dari ${F.steps.length}`)),
          " · ", cur[1] === "down" ? t("request goes down", "permintaan turun") : t("result comes back up", "hasil naik kembali"))
          : h("div", { class: "muted" }, t("Pick a feature and press Play or Step.", "Pilih fitur lalu tekan Putar atau Langkah.")),
        cur ? h("div", {}, NAMES[cur[0]] + ": " + cur[2]) : null);
    }
    btnRow.append(...featBtns, playBtn,
      button(t("Step ▶", "Langkah ▶"), () => { tm.clear(); playing = false; if (step < FEATURES[key].steps.length - 1) step++; draw(); }),
      button(t("Reset", "Ulang"), () => { tm.clear(); playing = false; step = -1; draw(); }));
    root.append(btnRow, svg, caption);
    draw();
  };

  // ---- Ch 3: Activity lifecycle, with a variable that is lost and a value that is saved ----
  DEMOS["lifecycle"] = function (root, lang) {
    const { t } = makeT(lang);
    const tm = mobTimers(root);
    const M = ["onCreate()", "onStart()", "onResume()", "onPause()", "onStop()", "onDestroy()"];
    let phase = "off", cur = -1, busy = false, memory = "", prefs = "", restore = false;
    let logLines = [], note = t("The app is not running. Press Open app.", "App belum berjalan. Tekan Buka app.");
    const chips = M.map(m => h("div", { class: "mob-chip" }, m));
    const chipRow = h("div", { class: "mob-chiprow" });
    chips.forEach((c, i) => { chipRow.append(c); if (i < chips.length - 1) chipRow.append(h("span", { class: "mob-arrow-s" }, "→")); });
    const logBox = h("div", { class: "mono mob-log" });
    const noteBox = h("div", { class: "muted" });
    const varInput = h("input", { type: "text", class: "num", style: "width: 10em", placeholder: t("type something", "ketik sesuatu") });
    varInput.addEventListener("input", () => { memory = varInput.value; draw(); });
    const memBox = h("div", { class: "mob-store" }), prefBox = h("div", { class: "mob-store" });
    const chk = h("input", { type: "checkbox" });
    chk.addEventListener("change", () => { restore = chk.checked; });
    const b = {};
    function run(seq, onEnd, hook) {
      busy = true; draw();
      seq.forEach((m, i) => tm.later(() => {
        cur = m; logLines.push(M[m]); if (logLines.length > 7) logLines.shift();
        if (hook) hook(m);
        draw();
        if (i === seq.length - 1) tm.later(() => { busy = false; onEnd(); draw(); }, 350);
      }, 600 * (i + 1)));
    }
    function onCb(m) {   // what our own code does inside each callback
      if (m === 5) memory = "";
      if (m === 0 && restore) memory = prefs;
      varInput.value = memory;
    }
    const actions = {
      open: () => { memory = ""; varInput.value = ""; run([0, 1, 2], () => { phase = "resumed"; note = restore && prefs ? t("onCreate() restored the saved value.", "onCreate() memulihkan nilai tersimpan.") : t("The user can interact now.", "User sudah bisa berinteraksi."); }, onCb); },
      home: () => run([3, 4], () => { phase = "stopped"; note = t("The app is in the background. The Activity (and its variable) still exists.", "App di latar belakang. Activity (dan variabelnya) masih ada."); }, onCb),
      back: () => run([3, 4, 5], () => { phase = "off"; note = t("The Activity was destroyed. The variable is lost; the saved value is not.", "Activity dihancurkan. Variabel hilang; nilai tersimpan tidak."); }, onCb),
      again: () => run([1, 2], () => { phase = "resumed"; note = t("Back in front. (Real Android also calls onRestart() first.)", "Kembali ke depan. (Android asli juga memanggil onRestart() dulu.)"); }, onCb),
      rotate: () => run([3, 4, 5, 0, 1, 2], () => { phase = "resumed"; note = restore ? t("Rotation recreated the Activity; onCreate() restored the saved value.", "Rotasi membuat ulang Activity; onCreate() memulihkan nilai tersimpan.") : t("Rotation destroyed and recreated the Activity: the variable was lost!", "Rotasi menghancurkan dan membuat ulang Activity: variabel hilang!"); }, onCb),
      save: () => { prefs = memory; note = t("Saved to SharedPreferences (it survives destroy and restart).", "Disimpan ke SharedPreferences (bertahan setelah destroy dan restart)."); draw(); },
    };
    b.open = button(t("Open app", "Buka app"), actions.open);
    b.home = button(t("Press Home", "Tekan Home"), actions.home);
    b.again = button(t("Return to app", "Kembali ke app"), actions.again);
    b.rotate = button(t("Rotate screen", "Putar layar"), actions.rotate);
    b.back = button(t("Press Back (close)", "Tekan Back (tutup)"), actions.back);
    b.save = button(t("Save in SharedPreferences", "Simpan di SharedPreferences"), actions.save);
    function draw() {
      chips.forEach((c, i) => c.classList.toggle("on", i === cur));
      b.open.disabled = busy || phase !== "off";
      b.home.disabled = busy || phase !== "resumed";
      b.rotate.disabled = busy || phase !== "resumed";
      b.back.disabled = busy || phase === "off";
      b.again.disabled = busy || phase !== "stopped";
      b.save.disabled = busy || phase !== "resumed";
      varInput.disabled = busy || phase !== "resumed";
      fill(logBox, ...logLines.map((l, i) => h("div", { class: i === logLines.length - 1 ? "mob-newest" : "" }, "▸ " + l)));
      fill(noteBox, note);
      fill(memBox, h("b", {}, t("Variable in the Activity", "Variabel di Activity")), h("div", { class: "mob-val" }, phase === "off" ? "—" : (memory || "∅")));
      fill(prefBox, h("b", {}, "SharedPreferences"), h("div", { class: "mob-val" }, prefs || "∅"));
    }
    root.append(chipRow,
      h("div", { class: "demo-controls" }, b.open, b.home, b.again, b.rotate, b.back),
      h("div", { class: "demo-controls" }, h("label", {}, t("Variable: ", "Variabel: "), varInput), b.save,
        h("label", { class: "mob-check" }, chk, " " + t("onCreate() restores the saved value", "onCreate() memulihkan nilai tersimpan"))),
      h("div", { class: "mob-stores" }, memBox, prefBox), logBox, noteBox);
    draw();
  };

  // ---- Ch 4: is it XML or Activity? ----
  DEMOS["xml-activity"] = function (root, lang) {
    const { t } = makeT(lang);
    const tm = mobTimers(root);
    const REQ = [
      { en: "Change the button text from \"Calculate\" to \"Hitung\".", id: "Ubah teks tombol dari \"Calculate\" menjadi \"Hitung\".", ans: "xml", hot: "btn", set: { btn: "Hitung" }, why_en: "Text that is seen on the screen is set in the XML (android:text).", why_id: "Teks yang terlihat di layar diatur di XML (android:text)." },
      { en: "Change the fee from Rs. 100 to Rs. 150 per hour.", id: "Ubah tarif dari Rs. 100 menjadi Rs. 150 per jam.", ans: "act", hot: "res", set: { rate: 150 }, why_en: "A formula is logic: it lives in the Activity (fee = hours * 150).", why_id: "Rumus adalah logika: ada di Activity (fee = hours * 150)." },
      { en: "Make the title text bigger (24sp).", id: "Perbesar teks judul (24sp).", ans: "xml", hot: "title", set: { big: true }, why_en: "Size and style are appearance, so XML (android:textSize).", why_id: "Ukuran dan gaya adalah tampilan, jadi XML (android:textSize)." },
      { en: "Show a red error when the box is empty.", id: "Tampilkan error merah saat kotak kosong.", ans: "act", hot: "inp", set: { err: t("Enter hours", "Enter hours") }, why_en: "Checking input is validation: Activity (setError).", why_id: "Mengecek input adalah validasi: Activity (setError)." },
      { en: "Move the button above the text box.", id: "Pindahkan tombol ke atas kotak input.", ans: "xml", hot: "btn", set: { first: true }, why_en: "Position and order are arrangement, so XML.", why_id: "Posisi dan urutan adalah susunan, jadi XML." },
      { en: "Show the total after the button is tapped.", id: "Tampilkan total setelah tombol ditekan.", ans: "act", hot: "res", set: { shown: true }, why_en: "What happens on a tap is an action: Activity (setOnClickListener + setText).", why_id: "Apa yang terjadi saat tap adalah aksi: Activity (setOnClickListener + setText)." },
      { en: "Change the hint text of the input box.", id: "Ubah teks hint kotak input.", ans: "xml", hot: "inp", set: { hint: t("Hours parked", "Jam parkir") }, why_en: "A hint is displayed text: XML (android:hint).", why_id: "Hint adalah teks yang ditampilkan: XML (android:hint)." },
      { en: "Reject negative hours.", id: "Tolak jam negatif.", ans: "act", hot: "inp", set: { err: "Must be > 0" }, why_en: "A rule about the input is validation: Activity (if hours <= 0).", why_id: "Aturan tentang input adalah validasi: Activity (if hours <= 0)." },
    ];
    let i = 0, score = 0, answered = false, answers = 0;
    let st = { btn: "Calculate", rate: 100, big: false, err: "", first: false, hint: "Enter hours", shown: false };
    const phoneBox = h("div", { class: "mob-phonewrap" });
    const reqBox = h("div", { class: "mob-req" });
    const fb = h("div", { class: "demo-readout" });
    const scoreBox = h("div", { class: "muted" });
    const bx = button("XML", () => answer("xml"), "mob-big"), ba = button("Activity", () => answer("act"), "mob-big");
    const next = button(t("Next ▶", "Berikutnya ▶"), () => { i = (i + 1) % REQ.length; if (i === 0) { score = 0; answers = 0; st = { btn: "Calculate", rate: 100, big: false, err: "", first: false, hint: "Enter hours", shown: false }; } answered = false; draw(); });
    function phone(hot, pulse) {
      const el = (id, node) => { if (id === hot) node.classList.add("mob-hot"); if (id === hot && pulse) node.classList.add("mob-pulse"); return node; };
      const title = el("title", h("div", { class: "mob-title" + (st.big ? " big" : "") }, t("Parking Fee", "Parking Fee")));
      const inp = el("inp", h("div", { class: "mob-input" }, h("span", {}, st.hint), st.err ? h("em", { class: "mob-err" }, st.err) : null));
      const btn = el("btn", h("div", { class: "mob-btn" }, st.btn));
      const res = el("res", h("div", { class: "mob-res" }, st.shown ? `Total Fee: Rs. ${3 * st.rate}` : `Rs. ${st.rate} / h`));
      return mobPhone(title, ...(st.first ? [btn, inp, res] : [inp, btn, res]));
    }
    function answer(a) {
      if (answered) return;
      answered = true; answers++;
      const r = REQ[i], ok = a === r.ans;
      if (ok) { score++; Object.assign(st, r.set); }
      draw(ok, true);
    }
    function draw(ok, pulse) {
      const r = REQ[i];
      fill(phoneBox, phone(r.hot, pulse));
      fill(reqBox, h("div", { class: "mob-qno" }, t(`Request ${i + 1} of ${REQ.length}`, `Permintaan ${i + 1} dari ${REQ.length}`)), h("div", { class: "mob-qtxt" }, t(r.en, r.id)));
      bx.disabled = ba.disabled = answered; next.disabled = !answered;
      fill(fb, answered ? h("div", {}, h("b", { class: ok ? "ok" : "no" }, ok ? t("Correct. ", "Benar. ") : t("Not quite. ", "Belum tepat. ")),
        (ok ? "" : t("It belongs in the ", "Ini ada di ") + (r.ans === "xml" ? "XML" : "Activity") + ". ") + t(r.why_en, r.why_id)) : h("div", { class: "muted" }, t("Where would you make this change?", "Di mana kamu akan membuat perubahan ini?")));
      fill(scoreBox, t(`Score: ${score} / ${answers}`, `Skor: ${score} / ${answers}`));
    }
    root.append(h("div", { class: "mob-split" }, phoneBox, h("div", {}, reqBox, h("div", { class: "demo-controls" }, bx, ba, next), fb, scoreBox)));
    draw();
  };

  // ---- Ch 5: the event pattern, animated (Parking Fee) ----
  DEMOS["parking"] = function (root, lang) {
    const { t } = makeT(lang);
    const tm = mobTimers(root);
    const STEPS = [
      ["find", t("1 find view", "1 find view"), "etHours = findViewById(R.id.etHours)"],
      ["click", t("2 listen for click", "2 listen for click"), "btnCalc.setOnClickListener(...)"],
      ["valid", t("3 validate", "3 validate"), "empty? number? hours <= 0 ?"],
      ["proc", t("4 process", "4 process"), "fee = hours * 100"],
      ["ui", t("5 update UI", "5 update UI"), "tvResult.setText(...)"],
    ];
    const input = h("input", { type: "text", class: "mob-realinput", value: "3", placeholder: t("Enter hours", "Enter hours"), inputmode: "numeric" });
    const errBox = h("em", { class: "mob-err" });
    const resBox = h("div", { class: "mob-res" }, "—");
    const goBtn = button("Calculate", () => go(), "mob-btn-real");
    const list = h("div", { class: "mob-steps" });
    const detail = h("div", { class: "demo-readout" });
    let states = ["", "", "", "", ""], busy = false;
    function evalInput(raw) {
      const text = raw.trim();
      if (text === "") return { ok: false, msg: "Enter hours", why: t("The text is empty, so setError and return.", "Teks kosong, jadi setError lalu return.") };
      if (!/^-?\d+$/.test(text)) return { ok: false, msg: "Numbers only", why: t("parseInt throws NumberFormatException, so the catch block shows the error.", "parseInt melempar NumberFormatException, jadi blok catch menampilkan error.") };
      const hours = parseInt(text, 10);
      if (hours <= 0) return { ok: false, msg: "Must be > 0", why: t("hours <= 0 is rejected (0 and negatives).", "hours <= 0 ditolak (0 dan negatif).") };
      return { ok: true, hours };
    }
    function go() {
      if (busy) return;
      busy = true; tm.clear(); states = ["", "", "", "", ""]; errBox.textContent = ""; resBox.textContent = "—";
      const r = evalInput(input.value);
      const seq = r.ok ? [0, 1, 2, 3, 4] : [0, 1, 2];
      let info = "";
      seq.forEach((k, n) => tm.later(() => {
        states = states.map((s, j) => (j < k ? "done" : j === k ? "now" : s === "skip" ? "skip" : ""));
        if (k === 2) {
          if (!r.ok) { states[2] = "fail"; states[3] = "skip"; states[4] = "skip"; errBox.textContent = r.msg; info = r.why; }
          else info = t("All three checks passed.", "Ketiga cek lolos.");
        }
        if (k === 3) info = `fee = ${r.hours} * 100 = ${r.hours * 100}`;
        if (k === 4) { states[4] = "done"; resBox.textContent = `Total Fee: Rs. ${r.hours * 100}`; info = t("Result shown on the screen.", "Hasil tampil di layar."); }
        if (k === 4 || (k === 2 && !r.ok)) busy = false;
        draw(info);
      }, 650 * (n + 1)));
      draw("");
    }
    function draw(info) {
      fill(list, ...STEPS.map((s, k) => h("div", { class: "mob-step " + (states[k] || "") },
        h("b", {}, s[1]), h("span", { class: "mono" }, s[2]))));
      fill(detail, info ? h("div", {}, info) : h("div", { class: "muted" }, t("Type hours and press Calculate. Try empty, abc, 0, -2 and 3.", "Ketik jam lalu tekan Calculate. Coba kosong, abc, 0, -2 dan 3.")));
    }
    const chips = ["3", "", "abc", "0", "-2"].map(v => button(v === "" ? t("(empty)", "(kosong)") : v, () => { input.value = v; go(); }));
    root.append(h("div", { class: "mob-split" },
      mobPhone(h("div", { class: "mob-title" }, "Parking Fee"), input, errBox, goBtn, resBox),
      h("div", {}, list, detail)),
      h("div", { class: "demo-controls" }, h("span", { class: "muted" }, t("Quick tries:", "Coba cepat:")), ...chips));
    draw("");
  };

  // ---- Ch 6: Study Planner with TimePickerDialog and SharedPreferences ----
  DEMOS["study-planner"] = function (root, lang) {
    const { t } = makeT(lang);
    const tm = mobTimers(root);
    let mem = { subject: "", time: "", plan: "" }, prefs = { subject: "", time: "" };
    let usePrefs = true, picker = false, running = true, pickH = 8, pickM = 0;
    const subj = h("input", { type: "text", class: "mob-realinput", placeholder: t("Study subject", "Subjek belajar") });
    subj.addEventListener("input", () => { mem.subject = subj.value; drawStores(); });
    const timeTxt = h("div", { class: "mob-res" });
    const planTxt = h("div", { class: "mob-res" });
    const errBox = h("em", { class: "mob-err" });
    const toast = h("div", { class: "mob-toast" });
    const pickerBox = h("div", { class: "mob-picker" });
    const memBox = h("div", { class: "mob-store" }), prefBox = h("div", { class: "mob-store" });
    const chk = h("input", { type: "checkbox", checked: "checked" });
    chk.addEventListener("change", () => { usePrefs = chk.checked; });
    function showToast(msg) { toast.textContent = msg; toast.classList.add("show"); tm.later(() => toast.classList.remove("show"), 1800); }
    const pad = n => String(n).padStart(2, "0");
    function openPicker() {
      picker = true;
      const hs = h("select", {}, ...Array.from({ length: 24 }, (_, k) => h("option", { value: k }, pad(k))));
      const ms = h("select", {}, ...[0, 15, 30, 45].map(k => h("option", { value: k }, pad(k))));
      hs.value = pickH; ms.value = pickM;
      hs.addEventListener("change", () => { pickH = +hs.value; });
      ms.addEventListener("change", () => { pickM = +ms.value; });
      fill(pickerBox, h("b", {}, "TimePickerDialog"), h("div", { class: "demo-controls" }, hs, ":", ms,
        button("OK", () => { mem.time = `${pickH}:${pad(pickM)}`; picker = false; errBox.textContent = ""; draw(); }),
        button(t("Cancel", "Batal"), () => { picker = false; draw(); })));
      draw();
    }
    function savePlan() {
      errBox.textContent = "";
      if (!mem.subject.trim()) { errBox.textContent = "Enter subject"; return; }
      if (!mem.time) { showToast("Select a time first"); return; }
      mem.plan = `Subject: ${mem.subject.trim()}, Time: ${mem.time}`;
      if (usePrefs) { prefs.subject = mem.subject.trim(); prefs.time = mem.time; showToast(t("Saved (SharedPreferences)", "Tersimpan (SharedPreferences)")); }
      else showToast(t("Shown, but NOT saved", "Tampil, tapi TIDAK tersimpan"));
      draw();
    }
    function restart() {
      if (!running) return;
      running = false; mem = { subject: "", time: "", plan: "" }; subj.value = ""; errBox.textContent = ""; draw();
      tm.later(() => {   // onCreate again
        running = true;
        if (usePrefs && prefs.subject) { mem.subject = prefs.subject; mem.time = prefs.time; mem.plan = `Subject: ${prefs.subject}, Time: ${prefs.time}`; subj.value = prefs.subject; }
        draw();
      }, 1100);
    }
    function drawStores() {
      fill(memBox, h("b", {}, t("Variables (lost on restart)", "Variabel (hilang saat restart)")), h("div", { class: "mono" }, `subject = "${mem.subject}"`), h("div", { class: "mono" }, `time = "${mem.time}"`));
      fill(prefBox, h("b", {}, t("SharedPreferences (kept)", "SharedPreferences (tetap)")), h("div", { class: "mono" }, `subject = "${prefs.subject}"`), h("div", { class: "mono" }, `time = "${prefs.time}"`));
    }
    function draw() {
      timeTxt.textContent = mem.time ? "Time: " + mem.time : "Time: —";
      planTxt.textContent = mem.plan || t("No saved plan yet", "Belum ada rencana tersimpan");
      pickerBox.style.display = picker ? "block" : "none";
      phoneEl.classList.toggle("mob-off", !running);
      drawStores();
    }
    const phoneEl = mobPhone(h("div", { class: "mob-title" }, "Study Planner"), subj, errBox, button("Select Time", openPicker, "mob-btn-real"), timeTxt,
      button("Save Plan", savePlan, "mob-btn-real"), planTxt, pickerBox, toast);
    root.append(h("div", { class: "mob-split" }, phoneEl, h("div", {}, memBox, prefBox,
      h("div", { class: "demo-controls" }, button(t("Close and reopen the app", "Tutup dan buka ulang app"), restart),
        h("label", { class: "mob-check" }, chk, " " + t("Save with SharedPreferences", "Simpan dengan SharedPreferences"))),
      h("div", { class: "muted" }, t("Try: enter a subject, pick a time, Save Plan, then close and reopen. Untick the box to see the plan disappear.", "Coba: isi subjek, pilih jam, Save Plan, lalu tutup dan buka ulang. Hilangkan centang untuk melihat rencana hilang.")))));
    draw();
  };

  // </mobile-demos>

  // ==== Data Structure ====================================================================
  // Most of these are step-through demos: compute every step first ("frames"), then walk through them.

  // frames: list of anything; draw(frame) returns { fig: node, text: string | node }.
  function stepper(root, lang, title, controls, makeFrames, draw) {
    const { t } = makeT(lang);
    let frames = makeFrames(), i = 0, timer = null;
    const view = h("div", { class: "fig" }), text = h("div", { class: "demo-readout", "aria-live": "polite" });
    const stop = () => { clearInterval(timer); timer = null; play.textContent = t("▶ Play", "▶ Putar"); };
    const go = k => { i = Math.max(0, Math.min(frames.length - 1, k)); show(); };
    const back = button(t("← Back", "← Mundur"), () => { stop(); go(i - 1); });
    const next = button(t("Next step →", "Langkah berikutnya →"), () => { stop(); go(i + 1); });
    const play = button(t("▶ Play", "▶ Putar"), () => {
      if (timer) return stop();
      if (i === frames.length - 1) go(0);
      play.textContent = t("⏸ Pause", "⏸ Jeda");
      timer = setInterval(() => {
        if (!root.isConnected || i >= frames.length - 1) return stop();
        go(i + 1);
      }, 1100);
    });
    const again = button(t("Start over", "Ulang dari awal"), () => { stop(); go(0); });
    const count = h("span", { class: "muted" });
    function show() {
      const { fig, text: words } = draw(frames[i]);
      fill(view, fig);
      fill(text, typeof words === "string" ? h("div", {}, words) : words);
      count.textContent = t("step ", "langkah ") + (i + 1) + " / " + frames.length;
      back.disabled = i === 0; next.disabled = i === frames.length - 1;
    }
    root.append(h("p", {}, title), ...controls, view, text, h("div", { class: "demo-controls" }, back, next, play, again, count));
    show();
    return { reset() { stop(); frames = makeFrames(); i = 0; show(); } };
  }

  const mid = (x, y, str, cls = "t", size = 14) => s("text", { x, y, class: cls, "font-size": size, "text-anchor": "middle" }, String(str));
  // Whole numbers typed by the reader: "5, 3 9" → [5, 3, 9]
  const parseNums = (str, max) => (str.match(/\d+/g) || []).map(Number).filter(x => x < 1000).slice(0, max);
  function numbersBox(label, value, max, onSet, lang) {
    const { t } = makeT(lang);
    const input = h("input", { class: "num", value: value.join(", "), "aria-label": label, inputmode: "text" });
    input.style.width = "14em";
    input.style.maxWidth = "100%";
    const use = () => { const v = parseNums(input.value, max); if (v.length > 1) { input.value = v.join(", "); onSet(v); } };
    input.addEventListener("keydown", e => { if (e.key === "Enter") use(); });
    return h("div", { class: "demo-controls" }, h("span", {}, label), input, button(t("Use these", "Pakai ini"), use));
  }

  // A row of cells. state(i) → "found" | "empty" | "on" | "" ; marks: { index: "label under it" }
  function cells(arr, { state = () => "", marks = {}, index = true } = {}) {
    // more than 8 boxes: two rows, so the numbers stay readable on a phone
    const n = arr.length, per = n > 8 ? Math.ceil(n / 2) : n, w = 40;
    const W = Math.max(per * w + 12, 120), svg = svgBox(W, n > per ? 176 : 88, Math.min(W * 0.85, 250));
    arr.forEach((v, i) => {
      const st = state(i), x = 6 + i % per * w, y = Math.floor(i / per) * 88;
      svg.append(s("rect", { x, y: y + 24, width: w, height: 36, class: st === "found" ? "box found" : st === "on" ? "cell on" : st === "empty" ? "box empty" : "box" }));
      svg.append(mid(x + w / 2, y + 47, v));
      if (index) svg.append(mid(x + w / 2, y + 16, i, "m", 12));
      if (marks[i]) svg.append(mid(x + w / 2, y + 78, marks[i], "t", 13));
    });
    svg.style.maxWidth = W * 1.2 + "px";
    return svg;
  }

  // ---- Ch 3: growth rates ----------------------------------------------------------------
  DEMOS["ds-growth"] = function (root, lang) {
    const { t } = makeT(lang);
    const loc = lang === "id" ? "id-ID" : "en-US";
    const fs = [["log₂ n", n => Math.log2(n)], ["20n", n => 20 * n], ["5n·log₂ n", n => 5 * n * Math.log2(n)], ["2n²", n => 2 * n * n],
      ["2ⁿ", n => 2 ** n], ["n!", n => { let p = 1; for (let i = 2; i <= n; i++) p *= i; return p; }]];
    const show = x => x < 1e9 ? x.toLocaleString(loc, { maximumFractionDigits: 1 })
      : (x / 10 ** Math.floor(Math.log10(x))).toLocaleString(loc, { maximumFractionDigits: 1 }) + " × 10^" + Math.floor(Math.log10(x));
    // at a made-up 1 million steps per second
    const time = x => {
      const sec = x / 1e6;
      if (sec < 1) return t("under 1 second", "kurang dari 1 detik");
      for (const [size, en, id] of [[3.156e7, "years", "tahun"], [86400, "days", "hari"], [3600, "hours", "jam"], [60, "minutes", "menit"], [1, "seconds", "detik"]])
        if (sec >= size) return show(sec / size) + " " + t(en, id);
    };
    const table = h("table", { class: "demo-table" }), note = h("div", { class: "demo-readout" });
    let n = 5;
    function draw() {
      const rows = fs.map(([name, f]) => [name, f(n)]).sort((a, b) => a[1] - b[1]);
      fill(table, h("tr", {}, h("th", {}, "T(n)"), h("th", {}, t("steps", "langkah")), h("th", {}, t("time", "waktu"))),
        ...rows.map(([name, v]) => h("tr", {}, h("td", {}, name), h("td", {}, show(v)), h("td", {}, time(v)))));
      const a = 20 * n, b = 2 * n * n;
      fill(note, h("div", {}, `n = ${n}: 20n = ${show(a)}, 2n² = ${show(b)}. ` + (a > b ? t("20n is still bigger.", "20n masih lebih besar.")
        : a === b ? t("A tie!", "Seri!") : t("2n² has overtaken 20n.", "2n² sudah menyalip 20n."))),
        h("div", { class: "muted" }, t("Smallest at the top. The time assumes 1 million steps per second.", "Yang terkecil di atas. Waktunya memakai misalan 1 juta langkah per detik.")));
    }
    const sl = slider("n", 2, 40, 1, n, v => { n = v; draw(); });
    root.append(h("p", {}, t("Drag n and watch who ends up at the bottom.", "Geser n dan lihat siapa yang akhirnya paling bawah.")),
      h("div", { class: "demo-controls" }, sl.wrap), h("div", { class: "fig" }, table), note);
    draw();
  };

  // ---- Ch 3 / 9: binary search, the slide's own code ---------------------------------------
  DEMOS["ds-binary"] = function (root, lang) {
    const { t } = makeT(lang);
    const arr = [11, 13, 21, 26, 29, 36, 40, 41, 45, 51, 54, 56, 65, 72, 77, 83];
    let K = 45;
    const frames = () => {
      const out = [{ l: -1, r: arr.length, i: -1, say: t(`Search ${K}. Everything is still possible.`, `Cari ${K}. Semua kotak masih mungkin.`) }];
      let l = -1, r = arr.length, checks = 0;
      while (l + 1 !== r) {
        const i = (l + r) >> 1; checks++;
        const at = `(${l} + ${r}) / 2 → i = ${i}. `;
        if (K === arr[i]) { out.push({ l, r, i, hit: true, say: at + t(`Box ${i} holds ${K}. Found after ${checks} checks.`, `Kotak ${i} berisi ${K}. Ketemu setelah ${checks} kali cek.`) }); return out; }
        out.push({ l, r, i, say: at + (K < arr[i] ? t(`${K} < ${arr[i]}: throw away the right part, r = ${i}.`, `${K} < ${arr[i]}: buang bagian kanan, r = ${i}.`)
          : t(`${K} > ${arr[i]}: throw away the left part, l = ${i}.`, `${K} > ${arr[i]}: buang bagian kiri, l = ${i}.`)) });
        if (K < arr[i]) r = i; else l = i;
      }
      out.push({ l, r, i: -1, say: t(`Nothing is left between l = ${l} and r = ${r}. ${K} is not here: return n = ${arr.length}. That took ${checks} checks.`,
        `Tidak ada kotak lagi di antara l = ${l} dan r = ${r}. ${K} tidak ada: kembalikan n = ${arr.length}. Butuh ${checks} kali cek.`) });
      return out;
    };
    const input = h("input", { class: "num", type: "number", value: K, "aria-label": "K" });
    const set = v => { K = v; input.value = v; st.reset(); };
    input.addEventListener("change", () => { if (input.value !== "") set(Math.trunc(+input.value)); });
    const st = stepper(root, lang, t("Dashed boxes are already thrown away. Try a number that isn't there, such as 46.", "Kotak putus-putus sudah dibuang. Coba angka yang tidak ada, misalnya 46."),
      [h("div", { class: "demo-controls" }, h("span", {}, "K ="), input, ...[45, 11, 83, 46].map(v => button(String(v), () => set(v))))],
      frames, f => ({ text: f.say, fig: cells(arr, { state: i => i === f.i ? (f.hit ? "found" : "on") : i <= f.l || i >= f.r ? "empty" : "",
        marks: { ...(f.l >= 0 ? { [f.l]: "l" } : {}), ...(f.r < arr.length ? { [f.r]: "r" } : {}), ...(f.i >= 0 ? { [f.i]: "i" } : {}) } }) }));
  };

  // ---- Ch 4: list with a fence -------------------------------------------------------------
  DEMOS["ds-fence"] = function (root, lang) {
    const { t } = makeT(lang);
    let list = ["A", "B", "C", "D"], fence = 2, letter = 0;
    const view = h("div", { class: "fig" }), text = h("div", { class: "demo-readout", "aria-live": "polite" });
    const names = "XYZPQRSTUVW";
    function draw(say) {
      const W = 324, svg = svgBox(W, 86, 250), w = 36;
      list.forEach((v, i) => {
        const x = 12 + i * w + (i >= fence ? 20 : 0);
        svg.append(s("rect", { x, y: 26, width: w, height: 36, class: i === fence ? "box found" : "box" }), mid(x + w / 2, 49, v));
      });
      svg.style.maxWidth = W * 1.3 + "px";
      const fx = 12 + fence * w + 10;
      svg.append(s("line", { x1: fx, y1: 12, x2: fx, y2: 76, class: "hl" }));
      fill(view, svg);
      const str = "(" + list.slice(0, fence).join(", ") + " | " + list.slice(fence).join(", ") + ")";
      fill(text, h("div", {}, h("b", {}, str)), h("div", {}, say));
    }
    const ops = [
      ["insert", () => { if (list.length >= 8) return t("Full: this demo stops at 8.", "Penuh: demo ini berhenti di 8."); const c = names[letter++ % names.length]; list.splice(fence, 0, c); return t(`${c} goes in just right of the fence.`, `${c} masuk tepat di kanan pagar.`); }],
      ["remove", () => { if (fence >= list.length) return t("Nothing right of the fence, so nothing to remove.", "Tidak ada apa-apa di kanan pagar, jadi tidak ada yang dihapus."); const [c] = list.splice(fence, 1); return t(`${c}, just right of the fence, is removed.`, `${c}, yang tepat di kanan pagar, dihapus.`); }],
      ["prev", () => { if (!fence) return t("The fence is already at the start.", "Pagar sudah di awal."); fence--; return t("Only the fence moved.", "Cuma pagarnya yang pindah."); }],
      ["next", () => { if (fence >= list.length) return t("The fence is already at the end.", "Pagar sudah di akhir."); fence++; return t("Only the fence moved.", "Cuma pagarnya yang pindah."); }],
      ["setStart", () => { fence = 0; return t("Fence to the start.", "Pagar ke awal."); }],
      ["setEnd", () => { fence = list.length; return t("Fence to the end.", "Pagar ke akhir."); }]];
    root.append(h("p", {}, t("The upright line is the fence. Green is what remove() would take.", "Garis tegak adalah pagar. Yang hijau adalah yang akan diambil remove().")),
      h("div", { class: "demo-controls" }, ...ops.map(([n, f]) => button(n + "()", () => draw(f())))), view, text);
    draw(t("Press a button.", "Tekan salah satu tombol."));
  };

  // ---- Ch 4: stack -------------------------------------------------------------------------
  DEMOS["ds-stack"] = function (root, lang) {
    const { t } = makeT(lang);
    let st = [], n = 1;
    const MAX = 5, view = h("div", { class: "fig" }), text = h("div", { class: "demo-readout", "aria-live": "polite" });
    function draw(say) {
      const svg = svgBox(260, 210, 200);
      svg.style.maxWidth = "300px";
      for (let i = 0; i < MAX; i++) {
        const y = 166 - i * 36, top = i === st.length - 1;
        svg.append(s("rect", { x: 70, y, width: 110, height: 34, class: i < st.length ? (top ? "box found" : "box") : "box empty" }));
        if (i < st.length) svg.append(mid(125, y + 22, st[i]));
        if (top) svg.append(mid(212, y + 22, "← top", "m", 13));
      }
      fill(view, svg);
      fill(text, h("div", {}, say));
    }
    root.append(h("p", {}, t("Try to get number 1 out while something is on top of it.", "Coba keluarkan angka 1 selagi ada yang menindihnya.")),
      h("div", { class: "demo-controls" },
        button("push", () => { if (st.length === MAX) return draw(t("Full.", "Penuh.")); st.push(n++); draw(t(`push(${st[st.length - 1]}): it goes on top.`, `push(${st[st.length - 1]}): ditaruh di atas.`)); }),
        button("pop", () => { if (!st.length) return draw(t("Empty: nothing to pop.", "Kosong: tidak ada yang diambil.")); const v = st.pop(); draw(t(`pop() gives ${v}, the last one in.`, `pop() memberi ${v}, yang terakhir masuk.`)); }),
        button("topValue", () => draw(st.length ? t(`topValue() is ${st[st.length - 1]}. Nothing is removed.`, `topValue() adalah ${st[st.length - 1]}. Tidak ada yang diambil.`) : t("Empty.", "Kosong."))),
        button(t("Start over", "Ulang dari awal"), () => { st = []; n = 1; draw(t("Empty stack.", "Stack kosong.")); })), view, text);
    draw(t("Empty stack. Press push a few times.", "Stack kosong. Tekan push beberapa kali."));
  };

  // ---- Ch 4: circular queue (front = first element, rear = last element) ---------------------
  DEMOS["ds-queue"] = function (root, lang) {
    const { t } = makeT(lang);
    const size = 6;
    let q, front, rear, n;
    const view = h("div", { class: "fig" }), text = h("div", { class: "demo-readout", "aria-live": "polite" });
    const len = () => (rear + size - front + 1) % size;
    const start = () => { q = Array(size).fill(""); q[2] = "A"; q[3] = "B"; q[4] = "C"; front = 2; rear = 4; n = 3; };
    function draw(say) {
      const L = len(), live = i => (i - front + size) % size < L;
      const svg = svgBox(300, 250, 230);
      svg.style.maxWidth = "360px";
      svg.append(s("circle", { cx: 150, cy: 125, r: 78, class: "grid", fill: "none" }));
      for (let i = 0; i < size; i++) {
        const a = -Math.PI / 2 + i * 2 * Math.PI / size, x = 150 + 78 * Math.cos(a), y = 125 + 78 * Math.sin(a);
        svg.append(s("circle", { cx: x, cy: y, r: 22, class: live(i) ? (i === front ? "box found" : "node") : "box empty" }), mid(x, y + 5, live(i) ? q[i] : ""));
        svg.append(mid(150 + 45 * Math.cos(a), 125 + 45 * Math.sin(a) + 4, i, "m", 12));
        const tag = [L && i === front ? "front" : "", L && i === rear ? "rear" : ""].filter(Boolean).join("+");
        if (tag) svg.append(mid(Math.max(28, Math.min(272, 150 + 122 * Math.cos(a))), 125 + 112 * Math.sin(a) + 5, tag, "t", 13));
      }
      fill(view, svg);
      fill(text, h("div", {}, say), h("div", {}, `front = ${front}, rear = ${rear}, ` + t("length", "panjang") + ` = (${rear} + ${size} − ${front} + 1) % ${size} = ${L}`));
    }
    start();
    root.append(h("p", {}, t("Starts like the example: size 6, front 2, rear 4. The small number is the index.", "Mulai seperti contoh: size 6, front 2, rear 4. Angka kecil adalah indeksnya.")),
      h("div", { class: "demo-controls" },
        button("enqueue", () => {
          if (front === (rear + 2) % size) return draw(t(`Full: (rear + 2) % ${size} = ${(rear + 2) % size} = front. One slot stays empty.`, `Penuh: (rear + 2) % ${size} = ${(rear + 2) % size} = front. Satu slot tetap kosong.`));
          const old = rear; rear = (rear + 1) % size; q[rear] = String.fromCharCode(65 + n++ % 26);
          draw(t(`rear = (${old} + 1) % ${size} = ${rear}. ${q[rear]} joins at the back.`, `rear = (${old} + 1) % ${size} = ${rear}. ${q[rear]} masuk di belakang.`));
        }),
        button("dequeue", () => {
          if (!len()) return draw(t(`Empty: (rear + 1) % ${size} = ${(rear + 1) % size} = front.`, `Kosong: (rear + 1) % ${size} = ${(rear + 1) % size} = front.`));
          const v = q[front]; front = (front + 1) % size;
          draw(t(`${v} leaves from the front. front is now ${front}.`, `${v} keluar dari depan. front sekarang ${front}.`));
        }),
        button(t("Start over", "Ulang dari awal"), () => { start(); draw(t("Back to the example.", "Kembali ke contoh.")); })), view, text);
    draw(t("Press enqueue twice, then dequeue.", "Tekan enqueue dua kali, lalu dequeue."));
  };

  // A binary tree stored in an array (index 0 = root; children 2i+1, 2i+2)
  function arrayTree(arr, state = () => "", labels) {
    const levels = Math.floor(Math.log2(Math.max(arr.length, 1))) + 1, W = Math.max(2 ** (levels - 1) * 41, 180), svg = svgBox(W, levels * 58 + 4, Math.min(W * 0.85, 250));
    const at = i => { const d = Math.floor(Math.log2(i + 1)), k = i + 1 - 2 ** d; return [(k + 0.5) * W / 2 ** d, 24 + d * 58]; };
    arr.forEach((v, i) => { if (i && v !== null) { const a = at((i - 1) >> 1), b = at(i); svg.append(s("line", { x1: a[0], y1: a[1], x2: b[0], y2: b[1], class: "edge" })); } });
    arr.forEach((v, i) => {
      if (v === null) return;
      const [x, y] = at(i), st = state(i);
      // an opaque disc first, so the edge never shows through a see-through fill
      svg.append(s("circle", { cx: x, cy: y, r: 18, class: "box" }));
      if (st) svg.append(s("circle", { cx: x, cy: y, r: 18, class: st === "found" ? "box found" : st === "on" ? "cell on" : "box empty" }));
      svg.append(mid(x, y + 5, labels ? labels[i] : v));
    });
    svg.style.maxWidth = W * 1.3 + "px";
    return svg;
  }

  // ---- Ch 5: traversals --------------------------------------------------------------------
  DEMOS["ds-traversal"] = function (root, lang) {
    const { t } = makeT(lang);
    const tree = ["A", "B", "C", "D", "E"];
    let kind = "pre";
    const order = () => {
      const out = [], go = i => {
        if (i >= tree.length) return;
        if (kind === "pre") out.push(i);
        go(2 * i + 1);
        if (kind === "in") out.push(i);
        go(2 * i + 2);
        if (kind === "post") out.push(i);
      };
      if (kind === "level") tree.forEach((_, i) => out.push(i)); else go(0);
      return out;
    };
    const names = { pre: "Preorder", in: "Inorder", post: "Postorder", level: "Level order" };
    const rule = { pre: t("root, left, right", "root, kiri, kanan"), in: t("left, root, right", "kiri, root, kanan"),
      post: t("left, right, root", "kiri, kanan, root"), level: t("row by row", "baris demi baris") };
    const btns = Object.keys(names).map(k => [k, button(names[k], () => { kind = k; mark(); st.reset(); })]);
    const mark = () => btns.forEach(([k, b]) => b.classList.toggle("active", k === kind));
    const st = stepper(root, lang, t("Guess the next letter before you press Next.", "Tebak huruf berikutnya sebelum menekan tombol lanjut."),
      [h("div", { class: "demo-controls" }, ...btns.map(b => b[1]))],
      () => { const o = order(); return Array.from({ length: o.length + 1 }, (_, k) => o.slice(0, k)); },
      done => ({ fig: arrayTree(tree, i => i === done[done.length - 1] ? "on" : done.includes(i) ? "found" : ""),
        text: `${names[kind]} (${rule[kind]}): ` + (done.map(i => tree[i]).join(" ") || "…") }));
    mark();
  };

  // ---- Ch 5: max-heap ----------------------------------------------------------------------
  DEMOS["ds-heap"] = function (root, lang) {
    const { t } = makeT(lang);
    let base = [50, 30, 40], op = { insert: 60 };
    const frames = () => {
      const a = base.slice(), out = [], add = (say, on = []) => out.push({ a: a.slice(), on, say });
      if (op.insert != null) {
        a.push(op.insert); let i = a.length - 1;
        add(t(`${a[i]} goes to the first free place, index ${i}.`, `${a[i]} ditaruh di tempat kosong pertama, indeks ${i}.`), [i]);
        while (i > 0) {
          const p = (i - 1) >> 1;
          if (a[p] >= a[i]) { add(t(`Parent ${a[p]} ≥ ${a[i]}: stop.`, `Parent ${a[p]} ≥ ${a[i]}: berhenti.`), [i]); break; }
          const say = t(`Parent ${a[p]} < ${a[i]}: swap.`, `Parent ${a[p]} < ${a[i]}: tukar.`);
          [a[p], a[i]] = [a[i], a[p]]; i = p; add(say, [i]);
        }
        if (i === 0) add(t(`${a[0]} reached the root.`, `${a[0]} sampai di root.`), [0]);
      } else if (op.remove) {
        add(t(`The maximum is at the root: ${a[0]}.`, `Yang terbesar ada di root: ${a[0]}.`), [0]);
        const max = a[0], last = a.pop();
        if (a.length) {
          a[0] = last; let i = 0;
          add(t(`Take ${max} out and move the last value, ${last}, to the root.`, `Ambil ${max}, lalu pindahkan nilai terakhir, ${last}, ke root.`), [0]);
          for (;;) {
            let c = 2 * i + 1;
            if (c >= a.length) { add(t("No children left: done.", "Tidak punya anak lagi: selesai."), [i]); break; }
            if (c + 1 < a.length && a[c + 1] > a[c]) c++;
            if (a[c] <= a[i]) { add(t(`Largest child ${a[c]} ≤ ${a[i]}: stop.`, `Anak terbesar ${a[c]} ≤ ${a[i]}: berhenti.`), [i]); break; }
            const say = t(`Largest child ${a[c]} > ${a[i]}: swap.`, `Anak terbesar ${a[c]} > ${a[i]}: tukar.`);
            [a[c], a[i]] = [a[i], a[c]]; i = c; add(say, [i]);
          }
        }
      } else add(t("The starting heap.", "Heap awal."));
      result = a;
      return out;
    };
    let result = [];
    const input = h("input", { class: "num", type: "number", min: 0, max: 999, value: 60, "aria-label": t("value to insert", "nilai yang disisipkan") });
    const run = next => { base = result; op = next; st.reset(); };
    const note = h("span", { class: "muted" });
    const st = stepper(root, lang, t("The tree and the array below it are the same heap.", "Pohon dan array di bawahnya adalah heap yang sama."),
      [h("div", { class: "demo-controls" }, input,
        button("insert", () => { note.textContent = ""; if (input.value === "") return; if (result.length >= 12) { note.textContent = t("12 values is enough here.", "Cukup 12 nilai di sini."); return; } run({ insert: Math.trunc(+input.value) }); }),
        button("removemax", () => { note.textContent = ""; if (result.length > 1) run({ remove: true }); else note.textContent = t("Keep at least one value.", "Sisakan minimal satu nilai."); }),
        button(t("Example again", "Contoh awal"), () => { result = [50, 30, 40]; input.value = 60; run({ insert: 60 }); }), note)],
      frames, f => ({ text: f.say, fig: h("div", {}, arrayTree(f.a, i => f.on.includes(i) ? "on" : ""), cells(f.a, { state: i => f.on.includes(i) ? "on" : "" })) }));
  };

  // ---- Ch 7: sorting -----------------------------------------------------------------------
  // Each sorter returns frames { a, on: compared or moved, done: final places, sub: [from, to] being worked on, say, cmp, mv }.
  const SORTS = {
    insertion(a, F, t) {
      F.push(t("Box 0 alone is already sorted.", "Kotak 0 sendirian sudah pasti urut."), { sorted: [0, 0] });
      for (let i = 1; i < a.length; i++) {
        F.push(t(`i = ${i}: pick up ${a[i]}.`, `i = ${i}: ambil ${a[i]}.`), { on: [i], sorted: [0, i - 1] });
        for (let j = i; j > 0; j--) {
          F.cmp++;
          if (!(a[j] < a[j - 1])) { F.push(t(`${a[j]} is not smaller than ${a[j - 1]}: it stays here.`, `${a[j]} tidak lebih kecil dari ${a[j - 1]}: tetap di sini.`), { on: [j], sorted: [0, i] }); break; }
          const say = t(`${a[j]} < ${a[j - 1]}: swap.`, `${a[j]} < ${a[j - 1]}: tukar.`);
          F.swap(j, j - 1); F.push(say, { on: [j - 1], sorted: [0, i] });
        }
      }
    },
    bubble(a, F, t) {
      const n = a.length;
      for (let i = 0; i < n - 1; i++) {
        for (let j = 0; j < n - 1 - i; j++) {
          F.cmp++;
          const [x, y] = [a[j], a[j + 1]];
          if (y < x) { F.swap(j, j + 1); F.push(t(`${x} > ${y}: swap.`, `${x} > ${y}: tukar.`), { on: [j, j + 1] }); }
          else F.push(t(`${x} ≤ ${y}: fine.`, `${x} ≤ ${y}: sudah benar.`), { on: [j, j + 1] });
        }
        F.done.push(n - 1 - i); F.push(t(`${a[n - 1 - i]} has bubbled to its place.`, `${a[n - 1 - i]} sudah menggelembung ke tempatnya.`));
      }
    },
    selection(a, F, t) {
      const n = a.length;
      for (let i = 0; i < n - 1; i++) {
        let m = i;
        for (let j = i + 1; j < n; j++) { F.cmp++; if (a[j] < a[m]) m = j; }
        F.push(t(`The smallest of the rest is ${a[m]}.`, `Yang terkecil dari sisanya adalah ${a[m]}.`), { on: [m], sub: [i, n - 1] });
        const same = m === i;
        if (!same) F.swap(i, m);
        F.done.push(i);
        F.push(same ? t("It is already in place, no swap needed.", "Sudah di tempatnya, tidak perlu ditukar.") : t(`One swap puts it at index ${i}.`, `Satu kali tukar menaruhnya di indeks ${i}.`), { on: [i] });
      }
    },
    shell(a, F, t) {
      const n = a.length;
      for (let g = n >> 1; g >= 1; g >>= 1) {
        F.push(t(`Increment ${g}: compare boxes ${g} apart.`, `Jarak ${g}: bandingkan kotak yang berjarak ${g}.`));
        for (let i = g; i < n; i++)
          for (let j = i; j >= g; j -= g) {
            F.cmp++;
            const [x, y] = [a[j - g], a[j]];
            if (!(y < x)) { F.push(t(`${x} ≤ ${y}: fine.`, `${x} ≤ ${y}: sudah benar.`), { on: [j - g, j] }); break; }
            F.swap(j, j - g); F.push(t(`${x} > ${y}: swap.`, `${x} > ${y}: tukar.`), { on: [j - g, j] });
          }
      }
    },
    merge(a, F, t) {
      const go = (l, r) => {
        if (l === r) return;
        const m = (l + r) >> 1;
        F.push(t(`Split [${a.slice(l, r + 1).join(", ")}] in two.`, `Belah [${a.slice(l, r + 1).join(", ")}] jadi dua.`), { sub: [l, r] });
        go(l, m); go(m + 1, r);
        const L = a.slice(l, m + 1), R = a.slice(m + 1, r + 1), l0 = L.join(", "), r0 = R.join(", ");
        for (let k = l; k <= r; k++) { if (L.length && R.length) F.cmp++; a[k] = !R.length || (L.length && L[0] <= R[0]) ? L.shift() : R.shift(); F.mv++; }
        F.push(t(`Merge [${l0}] and [${r0}].`, `Gabung [${l0}] dan [${r0}].`), { sub: [l, r], on: Array.from({ length: r - l + 1 }, (_, k) => l + k) });
      };
      go(0, a.length - 1);
    },
    quick(a, F, t) {
      const go = (l, r) => {
        if (l > r) return;
        if (l === r) { F.done.push(l); return F.push(t(`${a[l]} is alone, so it is in place.`, `${a[l]} sendirian, jadi sudah di tempatnya.`), { sub: [l, r] }); }
        const p = (l + r) >> 1, v = a[p];
        F.push(t(`Pivot = the middle one, ${v}.`, `Pivot = yang di tengah, ${v}.`), { sub: [l, r], on: [p] });
        const rest = a.slice(l, r + 1).filter((_, k) => k + l !== p);
        F.cmp += rest.length;
        const small = rest.filter(x => x < v), big = rest.filter(x => x >= v), q = l + small.length;
        [...small, v, ...big].forEach((x, k) => { a[l + k] = x; });
        F.done.push(q);
        F.push(t(`Smaller than ${v} to the left, the others to the right. ${v} is now final.`, `Yang lebih kecil dari ${v} ke kiri, lainnya ke kanan. ${v} sudah final.`), { sub: [l, r], on: [q] });
        go(l, q - 1); go(q + 1, r);
      };
      go(0, a.length - 1);
    },
    heap(a, F, t) {
      let n = a.length;
      const down = i => {
        for (;;) {
          let c = 2 * i + 1;
          if (c >= n) return;
          if (c + 1 < n) { F.cmp++; if (a[c + 1] > a[c]) c++; }
          F.cmp++;
          if (a[c] <= a[i]) return;
          const say = t(`${a[i]} sinks below its largest child ${a[c]}.`, `${a[i]} turun ke bawah anak terbesarnya, ${a[c]}.`);
          F.swap(i, c); i = c; F.push(say, { on: [i] });
        }
      };
      for (let i = (n >> 1) - 1; i >= 0; i--) { F.push(t(`buildHeap: check index ${i} (${a[i]}).`, `buildHeap: cek indeks ${i} (${a[i]}).`), { on: [i] }); down(i); }
      F.push(t(`It is a max-heap: ${a[0]} is on top.`, `Sudah jadi max-heap: ${a[0]} di puncak.`), { on: [0] });
      while (n > 1) {
        const v = a[0]; n--; F.swap(0, n); F.done.push(n);
        F.push(t(`Swap the largest, ${v}, to the end. It is final.`, `Tukar yang terbesar, ${v}, ke belakang. Sudah final.`), { on: [0] });
        down(0);
      }
    }
  };
  function sortFrames(kind, input, t) {
    const a = input.slice(), out = [];
    const F = { cmp: 0, mv: 0, done: [], swap(i, j) { [a[i], a[j]] = [a[j], a[i]]; F.mv++; },
      push(say, o = {}) { out.push({ a: a.slice(), on: o.on || [], sub: o.sub, sorted: o.sorted, done: F.done.slice(), say, cmp: F.cmp, mv: F.mv }); } };
    F.push(t("The start.", "Keadaan awal."));
    SORTS[kind](a, F, t);
    F.done = a.map((_, i) => i);
    F.push(t("Sorted.", "Sudah urut."));
    return out;
  }
  function sortDemo(kinds, start) {
    return function (root, lang) {
      const { t } = makeT(lang);
      let kind = kinds[0], data = start;
      const names = { insertion: "Insertion", bubble: "Bubble", selection: "Selection", shell: "Shellsort", merge: "Mergesort", quick: "Quicksort", heap: "Heapsort" };
      const btns = kinds.map(k => [k, button(names[k], () => { kind = k; mark(); st.reset(); })]);
      const mark = () => btns.forEach(([k, b]) => b.classList.toggle("active", k === kind));
      const extra = kinds.includes("quick") ? t(" The split is shown in its simplest form: the order inside each side is kept.", " Pemisahannya ditampilkan dalam bentuk paling sederhana: urutan di dalam tiap sisi dipertahankan.") : "";
      const st = stepper(root, lang, t("Solid colour = being worked on. Thick green border = finished. Type your own numbers (up to 8).", "Warna penuh = sedang dikerjakan. Bingkai hijau tebal = sudah selesai. Ketik angkamu sendiri (maksimal 8).") + extra,
        [kinds.length > 1 ? h("div", { class: "demo-controls" }, ...btns.map(b => b[1])) : null,
          numbersBox(t("Numbers", "Angka"), start, 8, v => { data = v; st.reset(); }, lang)].filter(Boolean),
        () => sortFrames(kind, data, t),
        f => ({ fig: cells(f.a, { state: i => f.on.includes(i) ? "on" : f.done.includes(i) ? "found" : f.sub && (i < f.sub[0] || i > f.sub[1]) ? "empty" : "" }),
          text: h("div", {}, h("div", {}, f.say), f.sorted ? h("div", {}, t("Sorted part: boxes ", "Bagian yang sudah urut: kotak ") + f.sorted.join("–")) : "",
            h("div", { class: "muted" }, t("Comparisons: ", "Perbandingan: ") + f.cmp + " · " + (kind === "merge" ? t("values written: ", "nilai ditulis: ") + f.mv
              : kind === "quick" ? t("shown as whole splits, not single swaps", "ditampilkan per pemisahan, bukan per tukar") : t("swaps: ", "tukar: ") + f.mv))) }));
      mark();
    };
  }
  DEMOS["ds-sort-insertion"] = sortDemo(["insertion"], [5, 3, 4, 6, 2]);
  DEMOS["ds-sort-bubble"] = sortDemo(["bubble", "selection"], [5, 3, 4, 6, 2]);
  DEMOS["ds-sort-shell"] = sortDemo(["shell", "insertion"], [8, 7, 6, 5, 4, 3, 2, 1]);
  DEMOS["ds-sort-merge"] = sortDemo(["merge"], [38, 27, 43, 3]);
  DEMOS["ds-sort-quick"] = sortDemo(["quick"], [5, 2, 8, 4, 9, 3, 7]);
  DEMOS["ds-sort-heap"] = sortDemo(["heap"], [4, 10, 3, 5, 1]);

  // ---- Ch 9: hashing with linear, quadratic and double probing -------------------------------
  DEMOS["ds-hash"] = function (root, lang) {
    const { t } = makeT(lang);
    const M = 10;
    let keys = [12, 20, 18, 28, 39, 21, 8], mode = "linear";
    // double hashing: steps 1, 3, 7, 9 share no factor with 10, so every slot is reached
    const jump = { linear: (K, i) => i, quadratic: (K, i) => i * i, double: (K, i) => i * [1, 3, 7, 9][Math.floor(K / M) % 4] };
    const names = { linear: "Linear", quadratic: t("Quadratic (i²)", "Kuadratik (i²)"), double: "Double hashing" };
    const frames = () => {
      const T = Array(M).fill(""), out = [{ T: T.slice(), say: t("The empty table.", "Tabel kosong.") }];
      let total = 0, stored = 0;
      for (const K of keys) {
        const tried = []; let ok = false;
        for (let i = 0; i < M && !ok; i++) {
          const pos = (K % M + jump[mode](K, i)) % M;
          tried.push(pos);
          if (T[pos] === "") { T[pos] = K; ok = true; }
          const head = `${K}: h = ${K} % ${M} = ${K % M}. `;
          out.push({ T: T.slice(), tried: tried.slice(), hit: ok ? pos : -1, say: head + t(`Probe ${i + 1}: slot ${pos} `, `Probe ${i + 1}: slot ${pos} `)
            + (ok ? t("is free, put it here.", "kosong, taruh di sini.") : t(`is full (${T[pos]}).`, `penuh (${T[pos]}).`)) });
        }
        if (ok) { total += tried.length; stored++; }
        else out.push({ T: T.slice(), tried, hit: -1, say: t(`${K}: no free slot after ${M} probes, so it is not stored.`, `${K}: tidak dapat slot kosong setelah ${M} probe, jadi tidak disimpan.`) });
      }
      out.push({ T: T.slice(), say: t(`Done: ${total} probes for ${stored} keys, average ${(total / stored).toFixed(2)}.`, `Selesai: ${total} probe untuk ${stored} key, rata-rata ${(total / stored).toFixed(2).replace(".", ",")}.`) });
      return out;
    };
    const btns = Object.keys(names).map(k => [k, button(names[k], () => { mode = k; mark(); st.reset(); })]);
    const mark = () => btns.forEach(([k, b]) => b.classList.toggle("active", k === mode));
    const st = stepper(root, lang, t("The slide's exercise is Linear. Compare the other two with the same keys. For double hashing this demo uses its own h2: step 1, 3, 7 or 9.",
      "Latihan di slide memakai Linear. Bandingkan dua cara lainnya dengan key yang sama. Untuk double hashing, demo ini memakai h2 sendiri: langkah 1, 3, 7, atau 9."),
      [h("div", { class: "demo-controls" }, ...btns.map(b => b[1])), numbersBox("Key", keys, 9, v => { keys = [...new Set(v)]; st.reset(); }, lang)],
      frames, f => ({ text: f.say, fig: cells(f.T, { state: i => i === f.hit ? "found" : f.tried && f.tried.includes(i) ? "on" : f.T[i] === "" ? "empty" : "",
        marks: f.tried ? Object.fromEntries(f.tried.map((p, k) => [p, f.tried.indexOf(p) === k ? k + 1 : f.tried.indexOf(p) + 1])) : {} }) }));
    mark();
  };

  // ---- Ch 11: one graph (2024 Paper B), five algorithms --------------------------------------
  const GPOS = { 1: [28, 130], 2: [105, 50], 3: [105, 220], 4: [208, 42], 5: [180, 122], 6: [262, 150], 7: [240, 242], 8: [296, 56] };
  const GEDGES = [[1, 2, 3], [1, 3, 5], [2, 4, 7], [2, 5, 4], [3, 6, 6], [3, 7, 9], [4, 8, 2], [5, 6, 1], [6, 7, 2], [6, 8, 3]];
  const near = v => GEDGES.filter(e => e[0] === v || e[1] === v).map(e => [e[0] === v ? e[1] : e[0], e[2]]).sort((a, b) => a[0] - b[0]);
  const ekey = (a, b) => Math.min(a, b) + "-" + Math.max(a, b);
  const V8 = [1, 2, 3, 4, 5, 6, 7, 8];
  const GRAPH = {
    dfs(add, t) {
      const seen = [], used = [], path = [];
      (function go(v) {
        seen.push(v); path.push(v);
        add({ seen, used, now: v, say: t(`Visit v${v}. Stack: `, `Kunjungi v${v}. Stack: `) + path.join(" → ") });
        for (const [w] of near(v)) if (!seen.includes(w)) {
          used.push(ekey(v, w)); go(w);
          add({ seen, used, now: v, say: t(`Stuck, back up to v${v}. Stack: `, `Mentok, mundur ke v${v}. Stack: `) + path.join(" → ") });
        }
        path.pop();
      })(1);
      add({ seen, used, say: t("Done. Order: ", "Selesai. Urutan: ") + seen.join(", ") });
    },
    bfs(add, t) {
      const seen = [1], used = [], out = [], q = [1];
      add({ seen, used, say: t("v1 joins the queue. Queue: 1", "v1 masuk antrean. Antrean: 1") });
      while (q.length) {
        const v = q.shift(), fresh = [];
        out.push(v);
        for (const [w] of near(v)) if (!seen.includes(w)) { seen.push(w); fresh.push(w); q.push(w); used.push(ekey(v, w)); }
        add({ seen, used, now: v, say: t(`v${v} leaves. New: ${fresh.join(", ") || "none"}. Queue: ${q.join(", ") || "empty"}`,
          `v${v} keluar. Baru: ${fresh.join(", ") || "tidak ada"}. Antrean: ${q.join(", ") || "kosong"}`) });
      }
      add({ seen, used, say: t("Done. Order: ", "Selesai. Urutan: ") + out.join(", ") });
    },
    dijkstra(add, t) {
      const D = Object.fromEntries(V8.map(v => [v, v === 1 ? 0 : Infinity])), from = {}, seen = [], used = [];
      add({ seen, used, D, say: t("Start: v1 is 0, the rest unknown (∞).", "Awal: v1 bernilai 0, sisanya belum tahu (∞).") });
      while (seen.length < 8) {
        const v = V8.filter(x => !seen.includes(x)).reduce((a, b) => D[b] < D[a] ? b : a);
        seen.push(v); if (from[v]) used.push(ekey(v, from[v]));
        const ch = [];
        for (const [w, c] of near(v)) if (!seen.includes(w) && D[v] + c < D[w]) { ch.push(`v${w} = ${D[v]} + ${c} = ${D[v] + c}`); D[w] = D[v] + c; from[w] = v; }
        add({ seen, used, now: v, D, say: t(`Smallest is v${v} (${D[v]}): lock it. `, `Yang terkecil v${v} (${D[v]}): kunci. `) + (ch.length ? t("Update ", "Perbarui ") + ch.join(", ") : t("Nothing gets shorter.", "Tidak ada yang jadi lebih pendek.")) });
      }
      add({ seen, used, D, say: t("Done. Green edges are the shortest routes from v1.", "Selesai. Garis hijau adalah rute terpendek dari v1.") });
    },
    prim(add, t) {
      const seen = [1], used = []; let total = 0;
      add({ seen, used, say: t("The tree starts as v1 alone.", "Pohonnya mulai dari v1 saja.") });
      while (seen.length < 8) {
        const out = GEDGES.filter(e => seen.includes(e[0]) !== seen.includes(e[1])), best = out.reduce((a, b) => b[2] < a[2] ? b : a);
        const w = seen.includes(best[0]) ? best[1] : best[0];
        const list = out.map(e => `v${e[0]}–v${e[1]} (${e[2]})`).join(", ");
        seen.push(w); used.push(ekey(best[0], best[1])); total += best[2];
        add({ seen, used, now: w, say: t(`Edges leaving the tree: ${list}. Cheapest: v${best[0]}–v${best[1]} (${best[2]}). Total ${total}.`,
          `Garis yang keluar dari pohon: ${list}. Termurah: v${best[0]}–v${best[1]} (${best[2]}). Total ${total}.`) });
      }
      add({ seen, used, say: t(`Done: 7 edges, total ${total}.`, `Selesai: 7 garis, total ${total}.`) });
    },
    kruskal(add, t) {
      const g = Object.fromEntries(V8.map(v => [v, v])), used = [], seen = [], bad = []; let total = 0;
      add({ seen, used, bad, say: t("Sort the edges by weight. Every vertex is its own group.", "Urutkan garis menurut bobot. Tiap titik jadi kelompok sendiri.") });
      for (const [a, b, c] of GEDGES.slice().sort((x, y) => x[2] - y[2])) {
        if (used.length === 7) break;
        const same = g[a] === g[b];
        if (same) bad.push(ekey(a, b));
        else {
          const old = g[b]; V8.forEach(v => { if (g[v] === old) g[v] = g[a]; });
          used.push(ekey(a, b)); total += c; [a, b].forEach(v => { if (!seen.includes(v)) seen.push(v); });
        }
        add({ seen, used, bad, say: `v${a}–v${b} (${c}): ` + (same ? t("already in one group, skip it.", "sudah satu kelompok, lewati.") : t(`different groups, take it. Total ${total}.`, `beda kelompok, ambil. Total ${total}.`)) });
      }
      add({ seen, used, bad, say: t(`Done: ${used.length} edges, total ${total}.`, `Selesai: ${used.length} garis, total ${total}.`) });
    }
  };
  function graphFrames(kind, t) {
    const out = [];
    GRAPH[kind](f => out.push(JSON.parse(JSON.stringify(f, (k, v) => v === Infinity ? "∞" : v))), t);
    return out;
  }
  function graphDemo(kind) {
    return function (root, lang) {
      const { t } = makeT(lang);
      const weighted = kind !== "dfs" && kind !== "bfs";
      stepper(root, lang, t("The 2024 Paper B graph. Thick green border = visited or chosen, solid colour = where we are now.", "Graph dari 2024 Paper B. Bingkai hijau tebal = sudah dikunjungi atau dipilih, warna penuh = posisi sekarang.")
        + (kind === "dijkstra" ? t(" The number beside each vertex is its best distance so far.", " Angka di samping tiap titik adalah jarak terbaiknya sejauh ini.") : ""), [],
        () => graphFrames(kind, t), f => {
          const svg = svgBox(330, 270, 250);
          svg.style.maxWidth = "430px";
          for (const [a, b, c] of GEDGES) {
            const [x1, y1] = GPOS[a], [x2, y2] = GPOS[b], k = ekey(a, b);
            const ln = s("line", { x1, y1, x2, y2, class: f.used.includes(k) ? "ok" : "edge" });
            if (f.bad && f.bad.includes(k)) ln.setAttribute("stroke-dasharray", "4 4");
            svg.append(ln);
            if (weighted) {
              const L = Math.hypot(x2 - x1, y2 - y1);
              svg.append(mid((x1 + x2) / 2 + 11 * (y2 - y1) / L, (y1 + y2) / 2 - 11 * (x2 - x1) / L + 5, c, "m", 13));
            }
          }
          for (const v of V8) {
            const [x, y] = GPOS[v];
            svg.append(s("circle", { cx: x, cy: y, r: 17, class: "box" }));
            if (v === f.now) svg.append(s("circle", { cx: x, cy: y, r: 17, class: "cell on" }));
            else if (f.seen.includes(v)) svg.append(s("circle", { cx: x, cy: y, r: 17, class: "box found" }));
            svg.append(mid(x, y + 5, "v" + v));
            if (f.D) svg.append(mid(x + ({ 1: 0, 6: 26, 7: 28, 8: 0 }[v] ?? 0), y + ({ 3: 34, 5: 34, 6: 6, 7: 6 }[v] ?? -23), f.D[v], "t lbl", 14));
          }
          return { fig: svg, text: f.say };
        });
    };
  }
  for (const k of Object.keys(GRAPH)) DEMOS["ds-" + k] = graphDemo(k);

  window.DEMOS = DEMOS;
})();
