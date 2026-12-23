// What a printable worksheet is: which source, and how it is laid out.
//
// One canonical shape, parsed strictly from untrusted input (a JSON body or a
// query string) and serialized back to a fixed query string. The signed print
// token covers that exact string, so the print page renders only what the API
// route authorised, and nothing a reader edits into the URL.
//
// Answers, not solutions: a PDF carries at most an answer key, and the key
// points at the site for the step-by-step solution (Khas, 23 Nov 2026; the
// reasoning is in docs/pdf-export.md).

import { BANK_COUNT_CHOICES, COUNT_CHOICES, MAX_SHEETS } from "@/lib/worksheet";

/** A generated worksheet: sheet `sheet` of a set of `of`, all from one seed. */
export type SetSource = {
  kind: "set";
  bank: string;
  /** Unit ids; empty means the whole subject, mixed. */
  units: string[];
  /** "bank": 40 to 100 problems in lettered parts, two columns.
   *  "practice": a short sheet with answer boxes.
   *  "exam": one paper across the topics, with a time and a score line. */
  style: "bank" | "practice" | "exam";
  count: number;
  seed: number;
  sheet: number;
  of: number;
};

export type PdfSource =
  | SetSource
  | { kind: "exam"; examId: string }
  | { kind: "esh"; testKey: string }
  | { kind: "sat"; testId: string }
  | { kind: "ib"; testId: string; paper: 1 | 2 | 3 };

export type PdfOptions = {
  source: PdfSource;
  lang: "mn" | "en";
  /** "none": problems only. "key": an answer key on its own page at the end. */
  answers: "none" | "key";
  /** Blank space under every problem for working. */
  space: boolean;
  /** A "Name ____ Date ____" line at the top of page 1. */
  nameLine: boolean;
};

const SLUG = /^[a-z0-9][a-z0-9-]{0,63}$/;
const TEST_KEY = /^[0-9A-Z]{2,6}$/;

type Raw = Record<string, unknown>;

function str(v: unknown): string | null {
  return typeof v === "string" ? v : null;
}

/** Parse untrusted input. Returns null on anything malformed: fail closed. */
export function parsePdfOptions(raw: Raw): PdfOptions | null {
  const kind = str(raw.kind);
  let source: PdfSource;
  if (kind === "set") {
    const bank = str(raw.bank);
    if (!bank || !SLUG.test(bank)) return null;
    const list = Array.isArray(raw.units) ? raw.units : str(raw.units)?.split(",").filter(Boolean) ?? [];
    if (list.length > 40 || !list.every((u): u is string => typeof u === "string" && SLUG.test(u))) return null;
    const style = str(raw.style) ?? "practice";
    if (style !== "bank" && style !== "practice" && style !== "exam") return null;
    const counts: readonly number[] = style === "bank" ? BANK_COUNT_CHOICES : COUNT_CHOICES;
    const int = (v: unknown, lo: number, hi: number) => {
      const n = typeof v === "number" ? v : typeof v === "string" && /^\d{1,10}$/.test(v) ? Number(v) : NaN;
      return Number.isInteger(n) && n >= lo && n <= hi ? n : null;
    };
    const count = int(raw.count, 1, 100);
    const seed = int(raw.seed, 0, 0xffffffff);
    const of = int(raw.of, 1, MAX_SHEETS);
    const sheet = of === null ? null : int(raw.sheet, 1, of);
    if (count === null || !counts.includes(count) || seed === null || of === null || sheet === null) return null;
    source = { kind, bank, units: Array.from(new Set(list)).sort(), style, count, seed, sheet, of };
  } else if (kind === "exam") {
    const examId = str(raw.examId);
    if (!examId || !SLUG.test(examId)) return null;
    source = { kind, examId };
  } else if (kind === "esh") {
    const testKey = str(raw.testKey);
    if (!testKey || !TEST_KEY.test(testKey)) return null;
    source = { kind, testKey };
  } else if (kind === "sat") {
    const testId = str(raw.testId);
    if (!testId || !SLUG.test(testId)) return null;
    source = { kind, testId };
  } else if (kind === "ib") {
    const testId = str(raw.testId);
    const paper = Number(raw.paper);
    if (!testId || !SLUG.test(testId) || ![1, 2, 3].includes(paper)) return null;
    source = { kind, testId, paper: paper as 1 | 2 | 3 };
  } else return null;

  const lang = str(raw.lang) ?? "mn";
  if (lang !== "mn" && lang !== "en") return null;
  const answers = str(raw.answers) ?? "key";
  if (answers !== "none" && answers !== "key") return null;
  const flag = (v: unknown, dflt: boolean) =>
    v === undefined ? dflt : v === true || v === "1" ? true : v === false || v === "0" ? false : null;
  const space = flag(raw.space, false);
  const nameLine = flag(raw.nameLine, true);
  if (space === null || nameLine === null) return null;
  // ЭШ papers exist only in Mongolian; SAT tests and IB papers only in English.
  const fixed = source.kind === "esh" ? "mn" : source.kind === "sat" || source.kind === "ib" ? "en" : lang;
  return { source, lang: fixed, answers, space, nameLine };
}

/** Fixed-order query string. The print token signs exactly this. */
export function canonicalQuery(o: PdfOptions): string {
  const p = new URLSearchParams();
  const s = o.source;
  p.set("kind", s.kind);
  if (s.kind === "set") {
    p.set("bank", s.bank);
    p.set("units", s.units.join(","));
    p.set("style", s.style);
    p.set("count", String(s.count));
    p.set("seed", String(s.seed));
    p.set("sheet", String(s.sheet));
    p.set("of", String(s.of));
  } else if (s.kind === "exam") p.set("examId", s.examId);
  else if (s.kind === "esh") p.set("testKey", s.testKey);
  else if (s.kind === "sat") p.set("testId", s.testId);
  else {
    p.set("testId", s.testId);
    p.set("paper", String(s.paper));
  }
  p.set("lang", o.lang);
  p.set("answers", o.answers);
  p.set("space", o.space ? "1" : "0");
  p.set("nameLine", o.nameLine ? "1" : "0");
  return p.toString();
}

/** `MongolPotential_<slug>_<YYYY-MM-DD>.pdf`, ASCII only (safe in headers). */
export function pdfFileName(o: PdfOptions, date = new Date()): string {
  const s = o.source;
  const slug =
    s.kind === "set"
      ? // "grade-8-linear-equations-2of3"; a mix of topics or a paper says so instead.
        [/^\d+$/.test(s.bank) ? `grade-${s.bank}` : s.bank, s.style === "exam" ? "exam" : s.units.length === 1 ? s.units[0] : "mixed", s.style === "bank" ? "bank" : "", s.of > 1 ? `${s.sheet}of${s.of}` : ""]
          .filter(Boolean)
          .join("-")
      : s.kind === "exam"
        ? s.examId
        : s.kind === "esh"
          ? `ESH-${s.testKey}`
          : s.kind === "sat"
            ? s.testId
            : `${s.testId}-paper${s.paper}`;
  const day = date.toISOString().slice(0, 10);
  return `MongolPotential_${slug.replace(/[^A-Za-z0-9-]/g, "")}_${day}.pdf`;
}
