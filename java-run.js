// Copied unchanged from the Java app (java/index.html, the JRUN block), so both run Java the same way.
/* Runs real Java in the browser with CheerpJ (https://cheerpj.com – free for personal and educational use,
   loaded from the CheerpJ CDN, needs internet the first time). Nothing is loaded until the first ▶ Run.
   JRUN.run(source, inputs[], onStatus) → { compiled, log, results: [{ out, err }] }
   All inputs run in ONE JVM call through a small harness: every test gets a fresh class loader
   (so static fields start clean), its own System.in and captured System.out/err.
   CheerpJ runs Java on the page's own thread, so an endless loop would freeze the tab. To prevent that,
   every while/for/do-while condition gets a guard before compiling:  while (JIGuard.ok() && (cond)).
   The guard is inserted on the same line, so compile-error line numbers stay the same. */
(function () {
  "use strict";
  const CDN = "https://cjrtnc.leaningtech.com/5.0/loader.js";
  const LIMIT_MS = 3000;
  const HARNESS = `import java.io.*;
import java.net.*;
import java.nio.file.*;
import java.lang.reflect.*;
public class JIRunner {
  public static void main(String[] a) throws Exception {
    String[] ins = new String(Files.readAllBytes(Paths.get(a[2])), "UTF-8").split("\\u0001", -1);
    PrintStream realOut = System.out, realErr = System.err;
    for (int t = 0; t < ins.length; t++) {
      ByteArrayOutputStream bo = new ByteArrayOutputStream();
      PrintStream ps = new PrintStream(bo, true, "UTF-8");
      System.setIn(new ByteArrayInputStream(ins[t].getBytes("UTF-8")));
      System.setOut(ps); System.setErr(ps);
      String err = "";
      // a fresh class loader per test: static fields (and the loop guard's clock) start clean
      URLClassLoader cl = new URLClassLoader(new URL[] { new File(a[1]).toURI().toURL() }, JIRunner.class.getClassLoader().getParent());
      try {
        Method m = Class.forName(a[0], true, cl).getMethod("main", String[].class);
        m.setAccessible(true); // the class with main may be non-public
        m.invoke(null, (Object) new String[0]);
      } catch (InvocationTargetException e) {
        Throwable c = e.getCause();
        err = c != null && "JI_TIMEOUT".equals(c.getMessage()) ? "TIMEOUT" : String.valueOf(c);
      } catch (Throwable e) { err = String.valueOf(e); }
      ps.flush(); System.setOut(realOut); System.setErr(realErr);
      String o = bo.toString("UTF-8");
      if (o.length() > 20000) o = o.substring(0, 20000) + "\\n…";
      realOut.print("\\u0002T" + t + "\\u0002" + o + "\\u0002E" + err + "\\u0003");
      realOut.flush();
    }
    System.exit(0);
  }
}
class JIGuard {
  static long t0 = 0, n = 0;
  static boolean ok() {
    if ((++n & 1023) == 0) {
      long now = System.currentTimeMillis();
      if (t0 == 0) t0 = now;
      else if (now - t0 > ${LIMIT_MS}) throw new Error("JI_TIMEOUT");
    }
    return true;
  }
}
`;

  // ---- loop guard: walk the source (skipping strings, chars and comments) and wrap loop conditions ----
  function guardLoops(src) {
    let out = "", i = 0;
    const len = src.length;
    const skipLit = (k) => { // returns index after a string/char literal or comment starting at k, or -1
      if (src.startsWith("//", k)) { const e = src.indexOf("\n", k); return e < 0 ? len : e; }
      if (src.startsWith("/*", k)) { const e = src.indexOf("*/", k + 2); return e < 0 ? len : e + 2; }
      if (src.startsWith('"""', k)) { const e = src.indexOf('"""', k + 3); return e < 0 ? len : e + 3; }
      const q = src[k];
      if (q === '"' || q === "'") { let j = k + 1; while (j < len && src[j] !== q && src[j] !== "\n") j += src[j] === "\\" ? 2 : 1; return j + 1; }
      return -1;
    };
    const closeParen = (k) => { // k = index of "(" → index of the matching ")"
      let d = 0;
      for (let j = k; j < len; ) {
        const s = skipLit(j); if (s >= 0) { j = s; continue; }
        if (src[j] === "(") d++; else if (src[j] === ")" && --d === 0) return j;
        j++;
      }
      return -1;
    };
    const topSplit = (s) => { // split a for-header at top-level semicolons
      const parts = []; let d = 0, last = 0;
      for (let j = 0; j < s.length; ) {
        const q = s[j];
        if (q === '"' || q === "'") { j++; while (j < s.length && s[j] !== q) j += s[j] === "\\" ? 2 : 1; j++; continue; }
        if ("([{".includes(q)) d++; else if (")]}".includes(q)) d--; else if (q === ";" && d === 0) { parts.push(s.slice(last, j)); last = j + 1; }
        j++;
      }
      parts.push(s.slice(last)); return parts;
    };
    while (i < len) {
      const s = skipLit(i);
      if (s >= 0) { out += src.slice(i, s); i = s; continue; }
      const m = /^(while|for)\b/.exec(src.slice(i, i + 6));
      if (m && !/[\w$.]/.test(src[i - 1] || "")) {
        let j = i + m[1].length; while (j < len && /\s/.test(src[j])) j++;
        const e = src[j] === "(" ? closeParen(j) : -1;
        if (e > 0) {
          const inner = src.slice(j + 1, e);
          let guarded = null;
          if (m[1] === "while") guarded = `JIGuard.ok() && (${inner})`;
          else { const p = topSplit(inner); if (p.length === 3) guarded = `${p[0]};${p[1].trim() ? ` JIGuard.ok() && (${p[1]})` : " JIGuard.ok()"};${p[2]}`; }
          if (guarded != null) { out += src.slice(i, j + 1) + guardLoops(guarded) + ")"; i = e + 1; continue; }
        }
      }
      out += src[i]; i++;
    }
    return out;
  }

  let ready = null, queue = Promise.resolve(), runNo = 0;
  function load(status) {
    if (ready) return ready;
    status("load");
    ready = new Promise((res, rej) => {
      if (window.cheerpjInit) return res();
      const s = document.createElement("script");
      s.src = CDN; s.onload = res; s.onerror = () => rej(new Error("NET"));
      document.head.appendChild(s);
    }).then(() => window.cheerpjInit({ version: 17, status: "none" }))
      .catch((e) => { ready = null; throw e; });
    return ready;
  }
  function con() { // CheerpJ prints the program's console into #console
    let c = document.getElementById("console");
    if (!c) { c = document.createElement("pre"); c.id = "console"; c.hidden = true; document.body.appendChild(c); }
    return c;
  }
  // public class X → X; otherwise the class that has main
  function mainClass(src) {
    const p = /public\s+(?:final\s+)?class\s+(\w+)/.exec(src); if (p) return p[1];
    const m = src.search(/static\s+void\s+main\s*\(/); if (m < 0) return null;
    const before = src.slice(0, m).match(/class\s+(\w+)/g); return before ? before.pop().split(/\s+/)[1] : null;
  }
  async function javac(file, src, c) {
    window.cheerpOSAddStringFile("/str/" + file, new TextEncoder().encode(src));
    c.textContent = "";
    const code = await window.cheerpjRunMain("com.sun.tools.javac.Main", "/files/", "/str/" + file, "/str/JIRunner.java", "-d", "/files/", "-encoding", "UTF-8", "-nowarn");
    return { code, log: c.textContent.split("/str/").join("").trim() };
  }
  async function doRun(src, inputs, status) {
    const cls = mainClass(src);
    if (!cls) return { compiled: false, log: "No class with a main method found." };
    await load(status);
    // /str/ has no sub-folders, so the files are simply overwritten on every run
    const n = ++runNo, c = con(), file = cls + ".java";
    window.cheerpOSAddStringFile("/str/JIRunner.java", new TextEncoder().encode(HARNESS));
    window.cheerpOSAddStringFile("/str/in" + n + ".txt", new TextEncoder().encode(inputs.join("\u0001")));
    status("compile");
    let r = await javac(file, guardLoops(src), c);
    if (r.code !== 0) { // show the errors of the student's own code, without the inserted guards
      r = await javac(file, src, c);
      return { compiled: false, log: r.log || "Compile error" };
    }
    status("run"); c.textContent = "";
    await window.cheerpjRunMain("JIRunner", "/files/", cls, "/files/", "/str/in" + n + ".txt");
    const raw = c.textContent, results = [];
    raw.replace(/\u0002T(\d+)\u0002([\s\S]*?)\u0002E([\s\S]*?)\u0003/g, (_, t, out, err) => { results[+t] = { out: out.replace(/\r\n/g, "\n"), err }; });
    for (let t = 0; t < inputs.length; t++) if (!results[t]) results[t] = { out: "", err: "SKIPPED" };
    return { compiled: true, log: r.log, results };
  }
  // one run at a time (CheerpJ has one JVM)
  function run(src, inputs, status) {
    const job = queue.then(() => doRun(src, inputs && inputs.length ? inputs : [""], status || (() => {})));
    queue = job.catch(() => {});
    return job;
  }
  window.JRUN = { run, mainClass, guardLoops, loaded: () => !!ready };
})();
