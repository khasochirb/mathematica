// The site uses two fonts (owner, 1 Jan 2027: "we don't want to use more than
// 2 fonts"): Inter for the interface, the book face for problems and figure
// labels. KaTeX brings its own glyphs for formulas and is not a choice here.
import { describe, expect, it } from "vitest";
import { readFileSync, readdirSync } from "node:fs";
import { join } from "node:path";

const ROOT = join(__dirname, "..");
const files = ["app", "components", "lib"].flatMap((dir) =>
  (readdirSync(join(ROOT, dir), { recursive: true }) as string[])
    .filter((f) => /\.(tsx?|css)$/.test(f) && !/\.test\./.test(f))
    .map((f) => join(dir, f)),
);
// The printed booklets reproduce the exams' own typography.
const PRINT = /^(lib\/pdf\/|components\/pdf\/|app\/math\/print\/)/;
const read = (f: string) => readFileSync(join(ROOT, f), "utf8");
const strip = (s: string) => s.replace(/\/\*[\s\S]*?\*\//g, "").replace(/(^|\s)\/\/.*$/gm, "");

describe("two fonts", () => {
  it("loads Inter and the book face, and nothing else", () => {
    const loads = files.filter((f) => !PRINT.test(f)).flatMap((f) => {
      const s = strip(read(f));
      const google = Array.from(s.matchAll(/import\s*\{([^}]*)\}\s*from\s*"next\/font\/google"/g), (m) => m[1].trim());
      const local = /from\s*"next\/font\/local"/.test(s) ? [`local:${f}`] : [];
      return [...google, ...local];
    });
    // lib/ui-font.ts is Inter as well: the signs Google leaves out of it.
    expect(loads.sort()).toEqual(["Inter", "local:lib/book-font.ts", "local:lib/ui-font.ts"]);
    expect(files.filter((f) => /fonts\.googleapis|@font-face/.test(strip(read(f))))).toEqual([]);
  });

  it("names no other family anywhere on screen", () => {
    const bad: string[] = [];
    for (const f of files.filter((f) => !PRINT.test(f))) {
      for (const m of Array.from(strip(read(f)).matchAll(/(?:font-family|fontFamily)["']?\s*[:=]\s*\{?\s*([^;\n}]+)/g))) {
        if (!/--font-inter|--font-book|inherit|bookFont|"Inter"|'Inter'/.test(m[1])) bad.push(`${f}: ${m[1].trim()}`);
      }
      if (/["'\s`](?:serif-italic|font-display)["'\s`]/.test(strip(read(f)))) bad.push(`${f}: an old font class`);
    }
    expect(bad).toEqual([]);
  });
});
