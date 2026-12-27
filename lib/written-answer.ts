// Checks an answer a student WROTE when it is more than one number: an
// expression, an equation, an inequality, a point, two roots, a word.
//
// Three verdicts, and the third is what makes write-in practice fair:
//   correct    the same answer, whatever order or spelling it was written in
//   incorrect  a readable answer of the same kind with a different value, or
//              one of the known wrong answers
//   compare    anything else. The page then shows the answer and the student
//              marks their own. `sameValue` says the value agrees but the form
//              differs ($\sqrt{8}$ for $2\sqrt{2}$, 32 for $2^{5}$), which is
//              also what typing the question back looks like.
//
// So a right answer is never marked wrong for how it was typed, and a guess is
// never marked right. Pure module: lib/written-answer.test.ts pins the rules.

import { checkNumericAnswer, checkVariantNumber, parseNumericAnswer } from "@/lib/bank-answer";

export type WrittenVerdict = { kind: "correct" | "incorrect" } | { kind: "compare"; sameValue: boolean };

const COMPARE: WrittenVerdict = { kind: "compare", sameValue: false };
const CORRECT: WrittenVerdict = { kind: "correct" };
const INCORRECT: WrittenVerdict = { kind: "incorrect" };

// ---------------------------------------------------------------------------
// One plain spelling for LaTeX and keyboard maths
// ---------------------------------------------------------------------------

/** Index just past the group that opens at i. */
function closeOf(s: string, i: number, open: string, close: string): number {
  let d = 0;
  for (let j = i; j < s.length; j++) {
    if (s[j] === open) d++;
    else if (s[j] === close && --d === 0) return j + 1;
  }
  return -1;
}

function unfold(s: string): string {
  // \frac{a}{b}, \sqrt[n]{a}: innermost last, so re-scan until none is left.
  for (let guard = 0; guard < 40; guard++) {
    const m = /\\[dt]?frac|\\sqrt/.exec(s);
    if (!m) break;
    let i = m.index + m[0].length;
    const arg = (): string | null => {
      while (s[i] === " ") i++;
      if (s[i] === "{") {
        const e = closeOf(s, i, "{", "}");
        if (e < 0) return null;
        const body = s.slice(i + 1, e - 1);
        i = e;
        return body;
      }
      return i < s.length ? s[i++] : null;
    };
    if (m[0] === "\\sqrt") {
      let n = "2";
      if (s[i] === "[") {
        const e = s.indexOf("]", i);
        if (e < 0) return s;
        n = s.slice(i + 1, e);
        i = e + 1;
      }
      const a = arg();
      if (a === null) return s;
      s = `${s.slice(0, m.index)} root(${n}¦${a}) ${s.slice(i)}`;
    } else {
      const a = arg();
      const b = a === null ? null : arg();
      if (a === null || b === null) return s;
      s = `${s.slice(0, m.index)} ((${a})/(${b})) ${s.slice(i)}`;
    }
  }
  return s;
}

const SUPER: Record<string, string> = { "⁰": "0", "¹": "1", "²": "2", "³": "3", "⁴": "4", "⁵": "5", "⁶": "6", "⁷": "7", "⁸": "8", "⁹": "9", "⁻": "-" };

export function plainMath(raw: string): string {
  let s = raw
    .replace(/\\\{/g, "⟦").replace(/\\\}/g, "⟧")
    .replace(/\$/g, " ")
    .replace(/\{,\}/g, "")
    // 1\,574 and 1 574 are one number
    .replace(/(\d)(?:\\,|[ \u00a0])(?=\d{3}(?!\d))/g, "$1")
    .replace(/\\(?:left|right|displaystyle|limits)/g, "")
    .replace(/\\(?:text|textrm|mathrm|mbox|mathbf|operatorname|vec|overrightarrow)\{([^{}]*)\}/g, " $1 ")
    .replace(/\\(?:qquad|quad|[!,;: ])/g, " ")
    .replace(/\^\s*(?:\{\s*\\circ\s*\}|\\circ)|°/g, " ")
    .replace(/\\?%/g, " % ");
  // 2\frac{1}{3} and a typed "2 1/3" are mixed numbers, not products.
  s = s
    .replace(/(\d)\s*\\[dt]?frac\{(\d+)\}\{(\d+)\}/g, (m, w, a, b, at: number, all: string) => {
      // Not 12\frac{1}{3} read from its second digit, nor the base in \log_5\frac{1}{25}.
      const whole = /[\d_]*$/.exec(all.slice(0, at))![0];
      return whole ? m : `(${w}+${a}/${b})`;
    })
    .replace(/(?<![\d.\/_])(\d+)\s+(\d+)\/(\d+)(?![\d.])/g, "($1+$2/$3)");
  s = unfold(s)
    .replace(/\\langle/g, "(").replace(/\\rangle/g, ")")
    .replace(/\\(?:cdot|times)|[·×⋅∙]/g, "*")
    .replace(/\\div|÷/g, "/")
    .replace(/\\pm|±|\+\/-|\+-/g, "±")
    .replace(/\\leq?\b|≤|<=|=</g, "≤").replace(/\\geq?\b|≥|>=|=>/g, "≥")
    .replace(/\\neq?\b|≠|!=/g, "≠").replace(/\\lt\b/g, "<").replace(/\\gt\b/g, ">")
    .replace(/\\pi\b|π/g, " pi ").replace(/\\infty\b|∞/g, " inf ")
    // f’(x), f′(x), f″(x) and \frac{dy}{dx} or dy/dx for y'
    .replace(/[’′´]/g, "'").replace(/[″”]/g, "''").replace(/\^\s*\{?\\prime\}?/g, "'")
    .replace(/^\s*(?:\(\(dy\)\/\(dx\)\)|dy\s*\/\s*dx)\s*(?==)/, "y' ")
    .replace(/−/g, "-").replace(/(?<!\d)\s*–(?=\S)/g, " -")
    .replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+/g, (m) => `^(${m.split("").map((c) => SUPER[c]).join("")})`)
    .replace(/√\s*(\d+(?:\.\d+)?|[a-zA-Z])/g, " root(2¦$1) ").replace(/√\s*\(/g, " root(2¦")
    .replace(/∛\s*(\d+(?:\.\d+)?|[a-zA-Z])/g, " root(3¦$1) ").replace(/(?:∛|(?<![a-zA-Z])cbrt)\s*\(/gi, " root(3¦")
    // 5.07x10^-5, typed with the letter x
    .replace(/(\d)\s*[xх]\s*(?=10\s*\^)/gi, "$1*")
    .replace(/\\cup\b|∪/g, " or ")
    .replace(/(?<![a-zA-Z]{2})sqrt\s*\(/gi, " root(2¦").replace(/(?<![a-zA-Z]{2})sqrt\s*(\d+|[a-zA-Z])/gi, " root(2¦$1) ")
    .replace(/\\(sin|cos|tan|cot|sec|csc|ln|log|arcsin|arccos|arctan)/g, " $1 ")
    .replace(/[{]/g, "(").replace(/[}]/g, ")")
    .replace(/⟦/g, "{").replace(/⟧/g, "}")
    // Angles: one letter each, so sin θ reads like sin x.
    .replace(/\\(?:var)?theta(?![a-zA-Z])|(?<![a-zA-Z\\])theta(?![a-zA-Z])|[θϑ]/g, " q ").replace(/\\alpha(?![a-zA-Z])|(?<![a-zA-Z\\])alpha(?![a-zA-Z])|α/g, " w ")
    .replace(/\\beta(?![a-zA-Z])|(?<![a-zA-Z\\])beta(?![a-zA-Z])|β/g, " b_(z) ").replace(/\\gamma(?![a-zA-Z])|(?<![a-zA-Z\\])gamma(?![a-zA-Z])|γ/g, " g_(z) ")
    .replace(/\\(?:var)?phi(?![a-zA-Z])|(?<![a-zA-Z\\])phi(?![a-zA-Z])|[φϕ]/g, " p_(z) ")
    // Mongolian schools write tg and ctg, and k tg α run together.
    .replace(/(?<![a-zA-Z])([bd-z])(?=c?tg(?![a-zA-Z]{2}))/g, "$1 ")
    .replace(/(?<![a-zA-Z])(arc)?(c|co)?tg(?![a-zA-Z]{2})/gi, (_m, arc, co) => ` ${arc ? "arc" : ""}${co ? "cot" : "tan"} `)
    // sin xcos x, sinxcosx: a letter run into the next function.
    .replace(/((?<![a-zA-Z])|sin|cos|tan|cot)([b-zB-Z])(?=(?:sin|cos|tan|cot)(?![a-zA-Z]{2}))/g, "$1 $2 ");
  return s.replace(/\s+/g, " ").trim();
}

// ---------------------------------------------------------------------------
// Expressions
// ---------------------------------------------------------------------------

type Node =
  | { t: "num"; v: number }
  | { t: "var"; v: string }
  | { t: "add" | "mul"; a: Node[] }
  | { t: "neg" | "inv"; a: Node }
  | { t: "pow"; a: Node; b: Node }
  | { t: "root"; n: Node; a: Node }
  | { t: "fn"; f: string; a: Node };

const FNS = ["arcsin", "arccos", "arctan", "sin", "cos", "tan", "cot", "sec", "csc", "ln", "log"];

function parseExpr(src: string): Node | null {
  const s = src.replace(/\s+/g, " ").trim();
  let i = 0;
  let inAbs = false;
  const ws = () => { while (s[i] === " ") i++; };
  const fail = (): never => { throw new Error("parse"); };

  function sum(): Node {
    const parts: Node[] = [product()];
    for (ws(); s[i] === "+" || s[i] === "-"; ws()) {
      const neg = s[i++] === "-";
      const p = product();
      parts.push(neg ? { t: "neg", a: p } : p);
    }
    return parts.length === 1 ? parts[0] : { t: "add", a: parts };
  }
  function product(): Node {
    const parts: Node[] = [unary()];
    for (;;) {
      ws();
      if (s[i] === "*") { i++; parts.push(unary()); }
      else if (s[i] === "/") { i++; parts.push({ t: "inv", a: unary() }); }
      else if (i < s.length && /[\da-zA-Z(.]/.test(s[i])) parts.push(power()); // 2x, 3(x+1)
      else if (s[i] === "|" && !inAbs && /^\|\s*[-\da-zA-Z(]/.test(s.slice(i)) && parts.every((q) => !varsOf(q).size)) parts.push(power()); // 4|x + 3|, -2|x|, (1/2)|x|
      else break;
    }
    return parts.length === 1 ? parts[0] : { t: "mul", a: parts };
  }
  function unary(): Node {
    ws();
    if (s[i] === "-") { i++; return { t: "neg", a: unary() }; }
    if (s[i] === "+") { i++; return unary(); }
    return power();
  }
  function power(): Node {
    const base = atom();
    ws();
    if (s[i] === "^") { i++; return { t: "pow", a: base, b: unary() }; }
    return base;
  }
  function atom(): Node {
    ws();
    const num = /^(?:\d+(?:[.,]\d+)?|\.\d+)/.exec(s.slice(i));
    if (num) { i += num[0].length; return { t: "num", v: Number(num[0].replace(",", ".")) }; }
    if (s.startsWith("root(", i)) {
      i += 5;
      const n = sum();
      ws();
      if (s[i++] !== "¦") fail();
      const a = sum();
      ws();
      if (s[i++] !== ")") fail();
      return { t: "root", n, a };
    }
    if (s[i] === "(") {
      i++;
      const e = sum();
      ws();
      if (s[i++] !== ")") fail();
      return e;
    }
    if (s[i] === "|") {
      i++;
      inAbs = true;
      const e = sum();
      inAbs = false;
      ws();
      if (s[i++] !== "|") fail();
      return { t: "fn", f: "abs", a: e };
    }
    if (/^pi(?![a-zA-Z])/i.test(s.slice(i))) { i += 2; return { t: "var", v: "pi" }; }
    const low = s.slice(i).toLowerCase();
    for (const f of FNS) {
      if (!low.startsWith(f)) continue;
      i += f.length;
      let name = f;
      ws();
      if (s[i] === "_") {
        i++;
        // log_(3/2), log_1.5, log_12 (5): a base that is more than one sign.
        const over = /^\((?:\s|\()*(\d+)\s*\)?\s*\/\s*\(?\s*(\d+)\s*\)(?:\s|\))*/.exec(s.slice(i));
        const long = /^(?:\d+\.\d+|\d{2,}(?=\s*\(|\s))/.exec(s.slice(i));
        if (over || long) {
          name += `_${over ? Number(over[1]) / Number(over[2]) : Number(long![0])}`;
          i += (over ?? long)![0].length;
        } else {
          const m = (/^(?:\(\s*([\w.]+)\s*\)|(\w))/.exec(s.slice(i)) ?? fail()) as string[];
          name += `_${m[1] ?? m[2]}`;
          i += m[0].length;
        }
      }
      ws();
      let exp: Node | null = null;
      if (s[i] === "^") { i++; exp = atom(); }
      // sin 2x takes the whole product; sin(x) + 1 stops at the bracket.
      ws();
      const arg = s[i] === "(" ? power() : argument();
      const call: Node = { t: "fn", f: name, a: arg };
      return exp ? { t: "pow", a: call, b: exp } : call;
    }
    // r cis θ is short for r e^(iθ).
    if (low.startsWith("cis")) {
      i += 3;
      ws();
      const a = s[i] === "(" ? power() : argument();
      return { t: "pow", a: { t: "var", v: "e" }, b: { t: "mul", a: [{ t: "var", v: "i" }, a] } };
    }
    // f(-x) is the function f at -x, not f times -x: it is not -f(x).
    // f^(-1)(x) is the inverse function, not x over f, so its order in a composition counts.
    const back = /^([fg])\s*\^\s*(?:-\s*1|\(\s*-\s*1\s*\))\s*(?=\()/.exec(s.slice(i));
    if (back) {
      i += back[0].length;
      return { t: "fn", f: `${back[1]}inv`, a: atom() };
    }
    if (/^[fg]\(/.test(s.slice(i))) {
      const f = s[i++];
      return { t: "fn", f, a: atom() };
    }
    if (/[a-zA-Z]/.test(s[i] ?? "")) {
      let v = s[i++].toLowerCase();
      if (s[i] === "_") {
        const m = (/^_(?:\((\w+)\)|(\w))/.exec(s.slice(i)) ?? fail()) as string[];
        v += m[1] ?? m[2];
        i += m[0].length;
      }
      // Three letters in a row is a word, not a product of variables.
      if (/^[a-zA-Z]{2}/.test(s.slice(i))) fail();
      return { t: "var", v };
    }
    return fail();
  }
  function argument(): Node {
    const parts: Node[] = [power()];
    for (ws(); i < s.length && /[\da-zA-Z]/.test(s[i]) && !FNS.some((f) => s.startsWith(f, i)); ws()) parts.push(power());
    // cos π/9 is the cosine of a ninth of π.
    const over = parts.some((p) => p.t === "var" && p.v === "pi") && /^\/\s*(\d+)(?![\d.])/.exec(s.slice(i));
    if (over) { i += over[0].length; parts.push({ t: "inv", a: { t: "num", v: Number(over[1]) } }); }
    return parts.length === 1 ? parts[0] : { t: "mul", a: parts };
  }
  try {
    const e = sum();
    ws();
    return i === s.length ? e : null;
  } catch {
    return null;
  }
}

/** Stand-ins for "some function f": neither even, odd nor linear, so only equal arguments agree. */
const UNKNOWN_FN: Record<string, (x: number) => number> = {
  f: (x) => Math.sin(1.3 * x + 0.7) + 0.31 * x * x + 0.9 * x + 2.17,
  g: (x) => Math.cos(0.8 * x + 0.4) + 0.23 * x * x - 1.1 * x + 3.41,
  finv: (x) => Math.sin(0.9 * x + 1.1) + 0.17 * x * x + 1.3 * x + 1.63,
  ginv: (x) => Math.cos(1.1 * x + 0.2) + 0.29 * x * x - 0.7 * x + 2.87,
};

function varsOf(n: Node, out = new Set<string>()): Set<string> {
  if (n.t === "var") { if (n.v !== "pi") out.add(n.v); }
  else if (n.t === "add" || n.t === "mul") n.a.forEach((x) => varsOf(x, out));
  else if (n.t === "pow") { varsOf(n.a, out); varsOf(n.b, out); }
  else if (n.t === "root") { varsOf(n.n, out); varsOf(n.a, out); }
  else if (n.t !== "num") {
    if (n.t === "fn" && UNKNOWN_FN[n.f]) out.add(n.f[0]);
    varsOf(n.a as Node, out);
  }
  return out;
}

function value(n: Node, at: Record<string, number>): number {
  switch (n.t) {
    case "num": return n.v;
    case "var": return n.v === "pi" ? Math.PI : at[n.v];
    case "add": return n.a.reduce((s, x) => s + value(x, at), 0);
    case "mul": return n.a.reduce((s, x) => s * value(x, at), 1);
    case "neg": return -value(n.a, at);
    case "inv": return 1 / value(n.a, at);
    case "pow": {
      const b = value(n.a, at);
      return Math.pow(b, value(n.b, at));
    }
    case "root": {
      const k = value(n.n, at);
      const a = value(n.a, at);
      return a < 0 && k % 2 === 1 ? -Math.pow(-a, 1 / k) : Math.pow(a, 1 / k);
    }
    case "fn": {
      const a = value(n.a, at);
      const [f, base] = n.f.split("_");
      if (f === "log") return Math.log(a) / Math.log(base ? Number(base) : 10);
      if (f === "ln") return Math.log(a);
      if (f === "cot") return 1 / Math.tan(a);
      if (f === "sec") return 1 / Math.cos(a);
      if (f === "csc") return 1 / Math.sin(a);
      if (UNKNOWN_FN[f]) return UNKNOWN_FN[f](a);
      const g = { sin: Math.sin, cos: Math.cos, tan: Math.tan, arcsin: Math.asin, arccos: Math.acos, arctan: Math.atan, abs: Math.abs }[f];
      return g ? g(a) : NaN;
    }
  }
}

/** Written the same way up to order, signs and invisible ones. */
function shape(n: Node): string {
  // Terms of a product, with the sign pulled out front.
  function factors(m: Node, inv: boolean, out: string[]): number {
    if (m.t === "neg") return -factors(m.a, inv, out);
    if (m.t === "mul") return m.a.reduce((s, x) => s * factors(x, inv, out), 1);
    if (m.t === "inv") return factors(m.a, !inv, out);
    if (m.t === "num" && m.v === 1) return 1;
    out.push((inv ? "/" : "") + shape(m));
    return 1;
  }
  function terms(m: Node, sign: number, out: string[]) {
    if (m.t === "add") return m.a.forEach((x) => terms(x, sign, out));
    if (m.t === "neg") return terms(m.a, -sign, out);
    const f: string[] = [];
    const s = sign * factors(m, false, f);
    out.push(`${s < 0 ? "-" : "+"}${f.sort().join("*") || "1"}`);
  }
  switch (n.t) {
    case "num": return String(n.v);
    case "var": return n.v;
    case "pow": return `(${shape(n.a)})^(${shape(n.b)})`;
    case "root": return `root(${shape(n.n)}¦${shape(n.a)})`;
    case "fn": return `${n.f}(${shape(n.a)})`;
    default: {
      const out: string[] = [];
      terms(n, 1, out);
      if (out.length === 1) return out[0].replace(/^\+/, "");
      return `[${out.sort().join("")}]`;
    }
  }
}

const SAMPLES = [0.7312, 1.8421, 2.6173, 3.9047];
function point(vars: string[], k: number): Record<string, number> {
  return Object.fromEntries(vars.map((v, j) => [v, SAMPLES[(k + j) % 4] + j * 0.137]));
}

type Same = "shape" | "value" | "near" | "no" | "unknown";

function sameExpr(got: string, want: string): Same {
  const a = parseExpr(got);
  const b = parseExpr(want);
  if (!a || !b) return "unknown";
  if (shape(a) === shape(b)) return "shape";
  const va = varsOf(a);
  const vb = varsOf(b);
  if (Array.from(va).some((v) => !vb.has(v))) return "unknown";
  const vars = Array.from(vb);
  let seen = 0;
  let near = true;
  for (let k = 0; k < 4; k++) {
    const x = value(a, point(vars, k));
    const y = value(b, point(vars, k));
    if (!Number.isFinite(x) || !Number.isFinite(y)) continue;
    seen++;
    // Two plain numbers are compared by their size, so 0.005 is not 0.00005.
    const small = !vars.length && Math.abs(x) > 1e-10 && Math.abs(y) > 1e-10;
    const d = Math.abs(x - y) / (small ? Math.max(Math.abs(x), Math.abs(y)) : Math.max(1, Math.abs(y)));
    if (d > 1e-9) {
      if (d > 0.01 || vars.length) near = false;
      if (!near) return "no";
    } else if (!vars.length) return "value";
  }
  if (!seen) return "unknown";
  return vars.length ? "value" : "near";
}

// ---------------------------------------------------------------------------
// Relations, points, lists
// ---------------------------------------------------------------------------

/** Split at separators that sit outside every bracket. */
function splitTop(s: string, sep: RegExp): string[] {
  const out: string[] = [];
  let d = 0;
  let last = 0;
  for (let i = 0; i < s.length; i++) {
    if ("([{".includes(s[i])) d++;
    else if (")]}".includes(s[i])) d--;
    else if (d === 0) {
      const m = sep.exec(s.slice(i));
      if (m && m.index === 0 && m[0].length) {
        out.push(s.slice(last, i));
        i += m[0].length - 1;
        last = i + 1;
      }
    }
  }
  out.push(s.slice(last));
  return out.map((x) => x.trim()).filter(Boolean);
}

const WORD_SEP = /^(?:\s(?:or|and|эсвэл|буюу|ба|болон)(?=\s)|;)/i;
const COMMA_SEP = /^,(?=\s)/;
// "x=3,x=5" and "2,3" for two roots; "0,5" stays a decimal when it is alone.
const TIGHT_COMMA = /^,(?!\d{3}(?!\d))/;

function pieces(s: string, tight: boolean): string[] {
  let xs = splitTop(` ${s} `, WORD_SEP).flatMap((x) => splitTop(x, COMMA_SEP));
  if (tight) xs = xs.flatMap((x) => splitTop(x, TIGHT_COMMA));
  // Two values in one: x = ±4, x = 2 ± √3.
  xs = xs.flatMap((x) => (x.includes("±") ? [x.replace("±", "+"), x.replace("±", "-")] : [x]));
  // "x = 1, 2, 3": the name carries over.
  return xs.map((x) => x.replace(/^(?:and|or|ба|эсвэл)\s+/i, "").trim()).filter(Boolean);
}

const REL = /[<>≤≥≠]/;

function sameRelation(got: string, want: string): Same {
  const read = (s: string) => {
    let ex = s.split(REL).map((x) => x.trim());
    let ops: string[] = s.match(/[<>≤≥≠]/g) ?? [];
    if (ops.some((o) => o === ">" || o === "≥")) {
      ex = ex.reverse();
      ops = ops.reverse().map((o) => ({ ">": "<", "≥": "≤", "<": ">", "≤": "≥" })[o as string] ?? o);
    }
    return { ex, ops };
  };
  const a = read(got);
  const b = read(want);
  if (a.ex.length !== b.ex.length) return "unknown";
  // x < 3 for x > 3: the same two sides the other way round.
  if (a.ex.length === 2 && sameExpr(a.ex[0], b.ex[1]) === "shape" && sameExpr(a.ex[1], b.ex[0]) === "shape") return "no";
  const same = a.ex.map((e, i) => sameExpr(e, b.ex[i]));
  if (same.some((x) => x === "unknown")) return "unknown";
  // A rearranged inequality (x + 1 > 4 for x > 3) is not wrong, just not done.
  if (same.some((x) => x === "no" || x === "near")) {
    const bare = (x: string) => /^[a-zA-Z](?:\s*\(\s*[a-zA-Z]\s*\))?$/.test(x);
    return a.ex.some(bare) && b.ex.some(bare) ? "no" : "unknown";
  }
  return a.ops.join("") === b.ops.join("") ? (same.every((x, i) => x === "shape" || (x === "value" && !/[a-z]/i.test(a.ex[i] + b.ex[i]))) ? "shape" : "value") : "no";
}

/** An inequality as it is; an interval as the inequality it stands for, about the quantity the other side names. */
function asRelation(s: string, other: string): string | null {
  if (REL.test(s)) return s;
  const m = /^(?:[a-zA-Z]\s*(?:∈|\\in)\s*)?([([])(.+)([)\]])$/.exec(s);
  const ends = m && splitTop(m[2], /^[,;]/);
  const ex = other.split(REL).map((x) => x.trim());
  const middle = ex.length === 3 ? ex[1] : ex.find((x) => /^[a-zA-Z](?:\s*\(\s*[a-zA-Z]\s*\))?$/.test(x));
  if (!m || !ends || ends.length !== 2 || !middle || /≠/.test(other)) return null;
  const inf = (x: string) => /^[+-]?\s*(?:inf|oo|infinity)$/i.test(x);
  return `${inf(ends[0]) ? "" : `${ends[0]} ${m[1] === "[" ? "≤" : "<"} `}${middle}${inf(ends[1]) ? "" : ` ${m[3] === "]" ? "≤" : "<"} ${ends[1]}`}`;
}

/** Pairs whose order is the answer: a ratio, a clock time, a size, a range. */
const PAIRS = [/^(\S+?)\s*:\s*(\S+)$/, /^(\d+)\s*\*\s*(\d+)$/, /^(-?[\d.]+)\s*(?:to|–|-)\s*(-?[\d.]+)$/];

function sameOne(got: string, want: string): Same {
  for (const p of PAIRS) {
    const w = p.exec(want);
    if (!w) continue;
    const g = p.exec(got) ?? /^(\d+)\s*[xх]\s*(\d+)$/i.exec(got);
    if (!g) return p === PAIRS[0] ? "unknown" : sameExpr(got, want);
    const same = [sameExpr(g[1], w[1]), sameExpr(g[2], w[2])];
    if (same.includes("unknown")) return "unknown";
    if (same.every((x) => x === "shape")) return "shape";
    const q = [g, w].map((m) => Number(m[1]) / Number(m[2]));
    return p === PAIRS[0] && Math.abs(q[0] - q[1]) < 1e-9 ? "value" : p === PAIRS[1] && g[1] === w[2] ? "value" : "no";
  }
  if (REL.test(want) || REL.test(got)) {
    // [-3, 5] and -3 ≤ x ≤ 5 say the same thing; so do y and f(x) in a range.
    const [w, g] = [asRelation(want, got), asRelation(got, want)];
    if (!w || !g) return "unknown";
    const fn = /(?<![a-zA-Z])[a-zA-Z]\s*\(\s*[a-zA-Z]\s*\)/, y = /(?<![a-zA-Z])y(?![a-zA-Z(])/;
    if (fn.test(w) && !fn.test(g) && y.test(g)) return sameRelation(g, w.replace(fn, "y"));
    if (fn.test(g) && !fn.test(w) && y.test(w)) return sameRelation(g.replace(fn, "y"), w);
    return sameRelation(g, w);
  }

  const group = (s: string) => {
    const m = /^([([{])(.*)([)\]}])$/.exec(s);
    if (!m || closeOf(s.replace(/[[{]/g, "(").replace(/[\]}]/g, ")"), 0, "(", ")") !== s.length) return null;
    const semi = splitTop(m[2], /^;/);
    let xs = semi.length > 1 ? semi : splitTop(m[2], /^,\s/);
    if (xs.length < 2) xs = splitTop(m[2], /^,/);
    return xs.length > 1 || m[1] === "{" ? { l: m[1], r: m[3], xs } : null;
  };
  const strip = (s: string) => s.replace(/^[a-zA-Z]'?\s*=\s*(?=[([{])/, "").replace(/^[A-Z](?=\()/, "");
  const wg = group(strip(want));
  const gg = group(strip(got)) ?? (wg && (wg.l === "(" || wg.l === "{") ? group(`${wg.l}${got}${wg.r}`) : null);
  if (wg) {
    if (!gg || gg.xs.length !== wg.xs.length) return "unknown";
    if (wg.l === "{") return sameSet(gg.xs, wg.xs);
    const same = gg.xs.map((x, i) => sameExpr(x, wg.xs[i]));
    if (same.includes("unknown")) return "unknown";
    if (same.some((x) => x === "no" || x === "near")) return "no";
    if (gg.l !== wg.l || gg.r !== wg.r) return "no";
    return "shape";
  }

  const eq = (s: string) => {
    const xs = s.split("=").map((x) => x.trim());
    if (xs.length !== 2) return null;
    // y = 2x + 1, x = 3, f(x) = …, f'(x) = …, f^{-1}(x) = …: the right side is the answer.
    const named = /^[a-zA-Z](?:_?\w)?'{0,3}(?:\s*\^\s*\(\s*-\s*1\s*\))?(?:\s*\(\s*[a-zA-Z]\s*\))?'?$/.test(xs[0]);
    return { l: xs[0], r: xs[1], named };
  };
  const w = eq(want);
  const g = eq(got);
  if (!w && !g) return want.includes("=") || got.includes("=") ? "unknown" : sameExpr(got, want);
  if ((!w || w.named) && (!g || g.named)) {
    if (w && g && w.l[0].toLowerCase() !== g.l[0].toLowerCase()) return "unknown";
    return sameExpr(g ? g.r : got, w ? w.r : want);
  }
  if (!w || !g) return "unknown";
  // Two whole equations: the same curve when one is a multiple of the other.
  const exact = [sameExpr(g.l, w.l), sameExpr(g.r, w.r)];
  if (exact.every((x) => x === "shape")) return "shape";
  // 2x + 1 = 7 and 7 = 2x + 1 are one equation.
  if (sameExpr(g.l, w.r) === "shape" && sameExpr(g.r, w.l) === "shape") return "shape";
  const a = parseExpr(`(${g.l})-(${g.r})`);
  const b = parseExpr(`(${w.l})-(${w.r})`);
  if (!a || !b) return "unknown";
  const vars = Array.from(varsOf(b, varsOf(a)));
  const q = SAMPLES.map((_, k) => value(a, point(vars, k)) / value(b, point(vars, k)));
  if (!q.every(Number.isFinite)) return "unknown";
  return q.every((x) => Math.abs(x - q[0]) < 1e-7 * Math.max(1, Math.abs(q[0]))) && Math.abs(q[0]) > 1e-9 ? "value" : "no";
}

function sameSet(got: string[], want: string[]): Same {
  if (got.length === 1 && want.length === 1) return sameOne(got[0], want[0]);
  const grid = got.map((g) => want.map((w) => sameOne(g, w)));
  if (got.length === want.length) {
    const used = new Set<number>();
    const picks = grid.map((row) => {
      const j = row.findIndex((x, k) => !used.has(k) && (x === "shape" || x === "value"));
      if (j >= 0) used.add(j);
      return j < 0 ? null : row[j];
    });
    if (picks.every(Boolean)) return picks.every((x) => x === "shape") ? "shape" : "value";
  }
  return grid.every((row) => row.every((x) => x !== "unknown" && x !== "near")) ? "no" : "unknown";
}

// ---------------------------------------------------------------------------
// Words
// ---------------------------------------------------------------------------

/** The answer itself, without the reason printed after it. */
function head(s: string): string {
  return s.split(/\s[—–]\s(?!\s*-?\$?\d)|\s*,\s(?:so|because|учир)\s/)[0].replace(/\s*,\s*(?:with|үүнд)\s/, " ; ").trim();
}

function words(s: string): string {
  return plainMath(s)
    .toLowerCase()
    .replace(/[.,!?«»"'’:;()]/g, " ")
    .replace(/\b(?:an?|the|is|are|only)\b/g, " ")
    .replace(/\s+/g, " ")
    .trim();
}

// A word ends at a space or the end: words() leaves nothing else between them.
const YES = /^(?:yes|тийм|мөн)(?: |$)/;
const NO = /^(?:no|үгүй|биш)(?: |$)/;
const NONE = /^(?:no (?:real )?(?:solutions?|roots?)|none|шийдгүй|шийд байхгүй|∅)/;

function sameWords(got: string, want: string): Same {
  const g = words(got);
  const w = words(head(want));
  if (!g) return "unknown";
  if (g === w || g === words(want)) return "shape";
  if (NONE.test(g) && NONE.test(w)) return "shape";
  // "all numbers", "бүх бодит тоо" for "any number", "дурын тоо".
  const all = /^(?:any|all|every|дурын|бүх|аливаа)(?: (?:real|бодит))? (?:numbers?|тоо)$/;
  if (all.test(w) && all.test(g)) return "shape";
  const endless = /^(?:infinitely many|infinite|төгсгөлгүй олон|хязгааргүй олон)(?: (?:solutions?|шийд(?:тэй)?))?$/;
  if (endless.test(w) && endless.test(g)) return "shape";
  // "always true" for "always".
  const ever = /^(always|sometimes|never)(?: true)?$/;
  if (ever.test(w) && ever.test(g)) return ever.exec(w)![1] === ever.exec(g)![1] ? "shape" : "no";
  // "2" for "Step 2", "2-р алхам", "2 solutions".
  const sole = /^(?:step )?(\d+)(?:-р)?(?: [^\s\d]+)?$/;
  if (sole.test(w) && sole.test(g)) return sole.exec(w)![1] === sole.exec(g)![1] ? "shape" : "no";
  const bare = g.split(" ").length <= 1;
  if (bare && (YES.test(w) || NO.test(w)) && !NONE.test(w)) {
    if (YES.test(g)) return YES.test(w) ? "shape" : "no";
    if (NO.test(g)) return NO.test(w) ? "shape" : "no";
  }
  return "unknown";
}

/** Does this answer say something in words (rather than in symbols)? */
export function wordy(s: string): boolean {
  if (YES.test(words(s)) || NO.test(words(s))) return true;
  const t = plainMath(head(s)).replace(/\b(?:or|and|эсвэл|буюу|ба|болон|only|root|pi|inf|cis|arcsin|arccos|arctan|sin|cos|tan|cot|sec|csc|ln|log)\b/gi, " ")
    .replace(/(^|\s)(?:эсвэл|буюу|ба|болон)(?=\s|$)/gi, " ");
  return /[a-zA-Z]{3,}|[\u0400-\u04ff]/.test(t);
}

const UNITS: Record<string, string> = { см: "cm", мм: "mm", км: "km", м: "m", unit: "", units: "", нэгж: "", deg: "", degree: "", degrees: "", градус: "" };

/** The answer as plain maths, with its unit set aside (12π cm², 5 м). */
function tidy(raw: string): { s: string; unit: string } {
  const s = plainMath(head(raw)).replace(/\s*\bonly\b/i, "").replace(/\s*%\s*/g, " ").replace(/\s*[.]$/, "").trim();
  const m = /^(.*[\d)i])\s*(?<![a-zA-Z(])(cm|mm|km|m|см|мм|км|м|units?|нэгж|deg|degrees?|градус)(?:\s*\^\s*\(?(\d)\)?)?$/i.exec(s);
  return m ? { s: m[1].trim(), unit: (UNITS[m[2].toLowerCase()] ?? m[2].toLowerCase()) + (m[3] ?? "") } : { s, unit: "" };
}

/** A number and nothing but its unit: "$0.35$ кг", "$13.9$ м²", "$6$ cm", "$12$ сурагч". The number alone, or null. */
function withUnit(option: string): string | null {
  const m = /^\s*(\$[^$]+\$)(?:\\?%)?\s*(?:[a-zA-Z\u0400-\u04ff₮°]+(?:\/[a-zA-Z\u0400-\u04ff]+)?[²³]?\s*){1,3}$/.exec(option);
  return m && parseNumericAnswer(m[1]) !== null ? m[1] : null;
}

const ARROW = /\\(?:Rightarrow|implies|to)(?![a-zA-Z])|⇒|→|[=-]>/;

function compareTo(input: string, option: string): Same {
  // p ⇒ q, typed "p => q": each side is judged by itself, in this order.
  if (/\\(?:Rightarrow|implies)(?![a-zA-Z])|⇒/.test(option)) {
    const [g, w] = [input, option].map((s) => s.replace(/\$/g, "").split(ARROW).map((x) => x.trim()));
    if (g.length !== w.length || g.some((x) => !x)) return "unknown";
    const same = g.map((x, i) => compareTo(x, `$${w[i]}$`));
    if (same.includes("unknown")) return "unknown";
    if (same.some((x) => x === "no" || x === "near")) return "no";
    return same.every((x) => x === "shape") ? "shape" : "value";
  }
  // 6 cm² is not 6 cm. An answer typed without a unit is judged by its number.
  const units = [tidy(input).unit, tidy(option).unit];
  if (units[0] && units[1] && units[0] !== units[1]) return "unknown";
  if (checkNumericAnswer(input, option) === "correct") return "shape";
  // The question names the unit, so the bare number is the whole answer.
  const n = withUnit(option);
  if (n && parseNumericAnswer(input) !== null && checkNumericAnswer(input, n) === "correct") return "shape";
  if (n && units[0] && units[0] === units[1] && checkNumericAnswer(tidy(input).s, n) === "correct") return "shape";
  if (wordy(option)) return sameWords(input, option);
  const w = tidy(option);
  const g = tidy(input);
  if (!g.s) return "unknown";
  const list = pieces(w.s, false);
  // "-3, 1" for the point (-3, 1) is one answer, not two.
  if (list.length === 1 && /^[a-zA-Z]?'?\s*=?\s*[([{].*[,;].*[)\]}]$/.test(list[0])) return sameSet([g.s], list);
  let mine = pieces(g.s, false);
  if (list.length > 1 && mine.length < list.length) mine = pieces(g.s, true);
  // "1 2 3 6" for a list: numbers with only spaces between them.
  if (list.length > 1 && mine.length === 1 && /^-?[\d.]+(?: -?[\d.]+)+$/.test(g.s)) mine = g.s.split(" ");
  // (-3, -8) typed for "p = -3, q = -8": the brackets add nothing.
  if (list.length > 1 && mine.length === 1) {
    const inner = /^\(([^()]*,[^()]*)\)$/.exec(mine[0]);
    const xs = inner ? splitTop(inner[1], /^,/) : [];
    if (xs.length === list.length) mine = xs;
  }
  // Bare values for differently named constants are read in the order asked.
  const names = list.map((x) => /^([a-zA-Z])\s*=/.exec(x)?.[1]);
  if (list.length > 1 && mine.length === list.length && names.every(Boolean) && new Set(names).size === names.length && mine.every((x) => !x.includes("="))) {
    const each = mine.map((x, i) => sameOne(x, list[i]));
    if (each.includes("unknown")) return "unknown";
    if (each.some((x) => x === "no" || x === "near")) return "no";
    return each.every((x) => x === "shape") ? "shape" : "value";
  }
  return sameSet(mine, list);
}

/** +1 for an answer that is infinity alone, -1 for minus infinity, else 0. */
function infinite(raw: string): number {
  const m = /^\$?\s*([+\-\u2212\u2013]?)\s*(?:\\infty|\u221e|inf(?:inity|ty)?|oo|хязгааргүй)\s*\$?\.?$/i.exec(raw.replace(/^\s*(?:minus|хасах)\s+/i, "-").trim());
  return m ? (m[1] === "" || m[1] === "+" ? 1 : -1) : 0;
}

const LOOKALIKE: Record<string, string> = { А: "A", В: "B", С: "C", Е: "E", К: "K", М: "M", Н: "H", О: "O", Р: "P", Т: "T", Х: "X" };

/**
 * An answer made of the names in a figure (∠ABC, AB ∥ CD, △ABC ≅ △DEF, or a
 * list of them) in one fixed spelling, or null when it is anything else.
 * With `like`, the spelling of the right answer, signs a pupil leaves out are
 * filled in: "abc" for ∠ABC, "AB || CD".
 */
function figureNames(raw: string, like?: string): string | null {
  let s = raw
    .replace(/\$|\\left|\\right|\\[,;: !]|°/g, " ")
    .replace(/\\(?:overline|text|mathrm)\{([^{}]*)\}/g, " $1 ")
    .replace(/(\w)_\{?(\d)\}?/g, "$1$2").replace(/[₀-₉]/g, (c) => String(c.charCodeAt(0) - 0x2080))
    .replace(/\\(?:parallel|\|)|\|\|/g, "∥").replace(/\\perp/g, "⊥").replace(/\\cong|≡/g, "≅").replace(/\\sim(?:eq)?|∼/g, "~")
    .replace(/\\(?:m?angle)(?![a-z])|(?<![a-zA-Z])angle\s|өнцөг\s/gi, "∠").replace(/\\triangle|(?<![a-zA-Z])triangle\s|гурвалжин\s|Δ/gi, "△");
  if (like) {
    if (!/[A-Z\u0410-\u042f]/.test(s)) s = s.replace(/(?<=^|[\s=+∠△∥⊥≅~,;])[a-zа-я]{1,3}\d?(?=$|[\s=+∠△∥⊥≅~,;])/g, (m) => (/^(?:ба|and)$/.test(m) ? m : m.toUpperCase()));
    s = s.replace(/[АВСЕКМНОРТХ]/g, (c) => LOOKALIKE[c]);
  }
  const one = "[A-Z]'?\\d?";
  const letters = (t: string): string[] => Array.from(t.match(/[A-Z]'?\d?/g) ?? []);
  const term = (t: string): string | null => {
    let x = t.replace(/\s+/g, "");
    if (like && new RegExp(`^(?:${one}|\\d+)$`).test(x) && like.includes("∠")) x = `∠${x}`;
    if (like && new RegExp(`^(?:${one}){3}$`).test(x)) x = (like.includes("△") ? "△" : "∠") + x;
    if (new RegExp(`^(?:${one}){2}$`).test(x)) return letters(x).sort().join("");
    if (new RegExp(`^∠(?:${one}|\\d+)$`).test(x) || new RegExp(`^△(?:${one}){3}$`).test(x)) return x;
    if (new RegExp(`^∠(?:${one}){3}$`).test(x)) {
      const [a, b, c] = letters(x);
      return `∠${a < c ? a + b + c : c + b + a}`;
    }
    return null;
  };
  const item = (t: string): string | null => {
    const ops = t.match(/[=∥⊥≅~]/g) ?? [];
    if (new Set(ops).size > 1) return null;
    // One side is a name or a sum of names, in any order.
    const side = (x: string) => {
      const parts = x.split("+").map(term);
      return parts.some((y) => y === null) ? null : (parts as string[]).sort().join("+");
    };
    const ts = t.split(/[=∥⊥≅~]/).map(side);
    if (ts.some((x) => x === null)) return null;
    const xs = ts as string[];
    if (xs.length === 2 && xs.every((x) => x[0] === "△") && ops[0] !== "=") {
      // The order of the corners says which match: ABC ≅ DEF is BCA ≅ EFD.
      const [p, q] = xs.map(letters);
      const way = (u: string[], w: string[]) => u.map((c, i) => c + w[i]).sort().join(" ");
      return ops[0] + [way(p, q), way(q, p)].sort()[0];
    }
    return (ops[0] ?? "") + xs.map((x) => (x[0] === "△" && ops[0] === "=" ? `△${letters(x).sort().join("")}` : x)).sort().join(" ");
  };
  const items = s.split(/[,;]|\s(?:ба|and|болон)\s/).map((x) => x.trim()).filter(Boolean).map(item);
  if (!items.length || items.some((x) => x === null)) return null;
  // A lone AB is left to the expression reader: it may be a product.
  if (!like && items.length === 1 && /^[A-Z]'?\d?[A-Z]'?\d?$/.test(items[0]!)) return null;
  return items.sort().join(" ; ");
}

/**
 * Grade a written answer against the problem's own options: the right one, and
 * the wrong ones, each of which is a mistake we recognise.
 */
/** Other ways to read what was typed: 2⁴√5 is twice a fourth root as well as 16√5, and log2(8) has base 2. */
function rereadings(input: string): string[] {
  const index = (s: string) => s.replace(/([²³⁴-⁹])\s*√\s*(?:\(([^()]*)\)|(\d+(?:\.\d+)?|[a-zA-Z]))/g, (_m, n, a, b) => `\\sqrt[${SUPER[n]}]{${a ?? b}}`);
  const base = (s: string) => s
    .replace(/[₀-₉]+/g, (m) => `_{${Array.from(m).map((c) => c.charCodeAt(0) - 0x2080).join("")}}`)
    .replace(/(?<![a-zA-Z])log(\d+(?:\.\d+)?)(?=\s*\(|\s+[\da-zA-Z]|[a-zA-Z])/gi, "log_{$1}")
    // log_5 1/25 without brackets
    .replace(/(log_(?:\{[^{}]*\}|\w))\s*(\d+\s*\/\s*\d+)/gi, "$1($2)");
  const bare = input.replace(/\s*(?:₮|төгрөг|төг\.?|tugriks?|MNT)\s*$/i, "");
  // x = 50, y = 35 for the pair (50, 35), and ∠ACD for "ACD".
  const two = /^\s*([a-zA-Z])\s*=\s*([^=]+?)\s*(?:[,;]\s|[,;](?=[a-zA-Z])|\sба\s|\sand\s|\s)\s*([a-zA-Z])\s*=\s*([^=]+?)\s*$/.exec(input);
  const pair = two && two[1] < two[3] ? `(${two[2]}, ${two[4]})` : input;
  const name = input.replace(/^\s*(?:∠|angle\s|өнцөг\s)\s*(?=[A-Za-z]{3}\s*$)/i, "");
  const step = input.replace(/^\s*(?:step|line|алхам|мөр)\s*(?:№\s*)?(\d+)\s*$|^\s*(\d+)\s*(?:-?(?:р|дугаар|дүгээр))?\s*(?:алхам|мөр)\s*$/i, "$1$2");
  // cos x/30 is also how people type cos(x/30); and sinpix/2 for sin(πx/2).
  const wave = input
    .replace(/(sin|cos|tan|ctg|cot|tg)\s*pi(?![a-z]{2})/gi, "$1 pi ")
    .replace(/(sin|cos|tan|ctg|cot|tg)\s*((?:\d+(?:\.\d+)?|pi|π|[a-zA-Zα-ω]|\s|\*)+?)\s*\/\s*(\d+|pi|π)(?![\d.a-zA-Z(])/gi, "$1($2/$3)");
  // 1,104 is read as 1104 first; it may also be 1.104 or the two numbers 1 and 104.
  const comma = /^[^,;]*\d,\d{3}(?!\d)[^,;]*$/.test(input);
  const decimal = comma ? input.replace(",", ".") : input;
  const list = comma ? input.replace(",", ", ") : input;
  return [index(input), base(input), base(index(input)), bare, step, pair, name, wave, decimal, list].filter((s, i, all) => s !== input && all.indexOf(s) === i);
}

const RATE = /\s*(см|км|м|рад|cm|km|m|rad)\s*\/\s*(сек|с|мин|цаг|ц|sec|s|min|h)\s*\.?\s*$/i;
const SIZE = /\s*(?<![a-zA-Z])(мм|см|дм|км|м|mm|cm|dm|km|m)\s*(?:\^?\s*(?:\(\s*)?([23])(?:\s*\))?|([²³]))?\s*\.?\s*$/i;
const RATE_WORDS: Record<string, string> = { мм: "mm", см: "cm", дм: "dm", км: "km", м: "m", рад: "rad", сек: "s", с: "s", sec: "s", мин: "min", цаг: "h", ц: "h" };

/** "$\frac{3}{2}$ м/с", "$100\pi$ см²": the unit is set aside, on both sides, when it is the same one or not typed. One value only: two speeds have an order. */
function withoutRate(input: string, v: { options: string[]; correctIndex: number }): { input: string; v: { options: string[]; correctIndex: number } } | null {
  const unit = (s: string) => {
    const word = (x: string) => RATE_WORDS[x.toLowerCase()] ?? x.toLowerCase();
    const m = RATE.exec(s);
    if (m) return `${word(m[1])}/${word(m[2])}`;
    const z = SIZE.exec(s);
    return z && word(z[1]) + (z[2] ?? (z[3] ? (z[3] === "²" ? "2" : "3") : ""));
  };
  const asked = v.options[v.correctIndex] ?? "";
  const want = /^\s*\$[^$]+\$[^$]*$/.test(asked) ? unit(asked) : null;
  if (!want) return null;
  const typed = unit(input);
  if (typed && typed !== want) return null;
  const strip = (s: string) => (unit(s) === want ? s.replace(RATE.test(s) ? RATE : SIZE, "") : s);
  return { input: strip(input), v: { ...v, options: v.options.map(strip) } };
}

export function checkWritten(input: string, v: { options: string[]; correctIndex: number }): WrittenVerdict {
  const matrix = matrixCells(v.options[v.correctIndex] ?? "");
  if (matrix) return sameMatrix(matrixCells(input), matrix);
  // 2кг is 2 кг
  if (/^\s*[-−]?\d+(?:[.,/]\d+)?[а-яёөү]+\.?\s*$/i.test(input)) return checkWritten(input.replace(/(\d)(?=[а-яёөү])/i, "$1 "), v);
  const bare = withoutRate(input, v);
  if (bare) return checkWritten(bare.input, bare.v);
  const first = checkReading(input, v);
  if (first.kind === "correct") return first;
  // "How many percent?" keyed 70, typed "70%". The question may also have asked
  // for a plain number, so the pupil compares. 0.7% for 0.7 stays wrong.
  if (first.kind === "incorrect" && /^[^%]*\d\s*%\s*$/.test(input) && !v.options.some((o) => o.includes("%"))) {
    const n = input.replace("%", "").trim();
    if (Math.abs(parseNumericAnswer(n) ?? 0) > 1 && checkReading(n, v).kind === "correct") return COMPARE;
  }
  // C²/4π typed for C²/(4π): the line does not say what is under the fraction bar,
  // so the pupil compares instead of being marked wrong.
  if (first.kind === "incorrect") {
    const under = input.replace(/\/\s*(\d+\s*(?:π|pi|[a-z])(?:\^?\d+|[²³])?)(?![a-zA-Z(])/g, (_m, d: string) => "/" + `(${d})`);
    if (under !== input && checkReading(under, v).kind === "correct") return COMPARE;
  }
  const other = rereadings(input).map((s) => checkReading(s, v));
  return other.find((x) => x.kind === "correct") ?? (first.kind === "incorrect" ? other.find((x) => x.kind === "compare") : null) ?? first;
}

/** "B C" for \\overrightarrow{BC}, and for a typed BC, bc, →BC or "вектор BC". */
function vectorName(raw: string, arrowed = false): string | null {
  const one = "([A-Z]'?\\d?)";
  if (arrowed) return new RegExp(`^\\s*\\$?\\s*\\\\overrightarrow\\{${one}${one}\\}\\s*\\$?\\s*$`).exec(raw)?.slice(1, 3).join(" ") ?? null;
  const t = raw.replace(/\\overrightarrow|вектор(?:ыг)?|vector|[→$\s{}]|->/gi, "").toUpperCase().replace(/[АВСЕКМНОРТХ]/g, (c) => LOOKALIKE[c]);
  return new RegExp(`^${one}${one}$`).exec(t)?.slice(1, 3).join(" ") ?? null;
}

function checkReading(input: string, v: { options: string[]; correctIndex: number }): WrittenVerdict {
  const correct = v.options[v.correctIndex] ?? "";
  // ∠ABC is ∠CBA and AB = CD is DC = BA. Another name may still mean the same
  // angle, so only a mistake we wrote down ourselves is marked wrong.
  // A vector has a direction: BC is not CB, though the segments are the same.
  const arrow = vectorName(correct, true);
  if (arrow) {
    const mine = vectorName(input);
    if (mine) return mine === arrow ? CORRECT : mine === arrow.split(" ").reverse().join(" ") || v.options.some((o, i) => i !== v.correctIndex && vectorName(o, true) === mine) ? INCORRECT : COMPARE;
  }
  const named = figureNames(correct);
  if (named) {
    const mine = figureNames(input, named);
    if (mine) return mine === named ? CORRECT : v.options.some((o, i) => i !== v.correctIndex && figureNames(o) === mine) ? INCORRECT : COMPARE;
  }
  // "Put <, > or = between them": the answer is the sign alone.
  const sign = (s: string) => ({ "<": "<", ">": ">", "=": "=", "≤": "≤", "<=": "≤", "=<": "≤", "≥": "≥", ">=": "≥", "=>": "≥" } as Record<string, string>)[s.trim()];
  const want = sign(plainMath(correct));
  if (want) return sign(input) === want ? CORRECT : sign(input) ? INCORRECT : COMPARE;
  const inf = infinite(correct), typed = infinite(input);
  if (inf && typed) return inf === typed ? CORRECT : INCORRECT;
  if (inf ? parseNumericAnswer(input) !== null : typed && parseNumericAnswer(correct) !== null) return INCORRECT;
  if (checkVariantNumber(input, v) === "incorrect") return INCORRECT;
  const same = compareTo(input, correct);
  if (same === "shape") return CORRECT;
  if (same === "value" || same === "near") return { kind: "compare", sameValue: true };
  if (same === "no") return INCORRECT;
  return matchWritten(input, v.options.map((o, i) => (i === v.correctIndex ? "" : o))) === null ? COMPARE : INCORRECT;
}

/** The entries of a matrix, row by row: \\begin{pmatrix} 1 & 2 \\\\ 3 & 4 \\end{pmatrix}, or [1, 2; 3, 4] as the answer grid writes it. */
export function matrixCells(raw: string): string[][] | null {
  const tex = /^\s*\$?\s*\\begin\{pmatrix\}([\s\S]*)\\end\{pmatrix\}\s*\$?\s*$/.exec(raw);
  const typed = /^\s*\[([^[\]]*)\]\s*$/.exec(raw);
  if (!tex && !typed) return null;
  if (tex && tex[1].includes("pmatrix")) return null; // a product of two
  const rows = tex
    ? tex[1].split(/\\\\(?:\[[^\]]*\])?/).filter((r) => r.trim() !== "").map((r) => r.split("&"))
    : typed![1].split(";").map((r) => r.split(","));
  const cells = rows.map((r) => r.map((c) => c.trim()));
  return cells.every((r) => r.length === cells[0].length && r.every((c) => c !== "")) ? cells : null;
}

function sameMatrix(mine: string[][] | null, key: string[][]): WrittenVerdict {
  if (!mine) return COMPARE;
  if (mine.length !== key.length || mine[0].length !== key[0].length) return INCORRECT;
  let sure = true;
  for (let r = 0; r < key.length; r++)
    for (let c = 0; c < key[r].length; c++) {
      const e = checkWritten(mine[r][c], { options: [`$${key[r][c]}$`], correctIndex: 0 });
      if (e.kind === "incorrect") return INCORRECT;
      // 6/4 for 3/2 is the same entry: no form was asked for.
      if (e.kind === "compare" && !e.sameValue) sure = false;
    }
  return sure ? CORRECT : COMPARE;
}

/** Which authored option a written answer is, if any (for its diagnosis). */
export function matchWritten(input: string, options: string[]): number | null {
  const mine = matrixCells(input);
  if (mine) {
    const at = options.findIndex((o) => { const m = matrixCells(o); return m !== null && sameMatrix(mine, m).kind === "correct"; });
    return at < 0 ? null : at;
  }
  const i = options.findIndex((o) => o !== "" && compareTo(input, o) === "shape");
  return i < 0 ? null : i;
}
