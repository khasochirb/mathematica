import { describe, it, expect } from "vitest";
import fs from "node:fs";
import path from "node:path";
import { getBankTopics, getSatBankTopic, getIbBankTopic } from "./bank-data";
import { bankManifest, courseLadderManifest } from "./bank-manifest";

// The bank data/logic split (2026-08-01): lib/bank-data.ts holds the
// corpus and is SERVER-ONLY; client code renders topic lists from the ~55 KB
// manifest. Before the split, lib/problem-bank.ts mixed both, so every
// client page touching bank logic — including the ratings card, i.e. the
// dashboard and the whole /math catalog — shipped a 10 MB chunk. These
// tests are the fence that keeps the corpus from creeping back.

const ROOT = path.resolve(__dirname, "..");
const CORPUS_MODULES = [/@\/lib\/bank-data/, /@\/lib\/bank-file/, /@\/lib\/placement-course-bank/, /@\/data\/problembank\//];

function walk(dir: string, out: string[] = []): string[] {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (entry.name === "node_modules" || entry.name.startsWith(".")) continue;
    const p = path.join(dir, entry.name);
    if (entry.isDirectory()) walk(p, out);
    else if (/\.(ts|tsx)$/.test(entry.name) && !entry.name.endsWith(".test.ts")) out.push(p);
  }
  return out;
}

describe("the corpus stays out of the client bundle", () => {
  it("no client component or page imports a corpus module", () => {
    const offenders: string[] = [];
    for (const dir of ["app", "components"]) {
      for (const file of walk(path.join(ROOT, dir))) {
        const src = fs.readFileSync(file, "utf8");
        // "use client" appears in the directive prologue; server files never
        // carry it. A client file importing the corpus bundles all 16 topics.
        if (!/^\s*["']use client["']/m.test(src.slice(0, 200))) continue;
        if (CORPUS_MODULES.some((re) => re.test(src))) {
          offenders.push(path.relative(ROOT, file));
        }
      }
    }
    expect(offenders, `client files importing the corpus: ${offenders.join(", ")}`).toEqual([]);
  });

  // The print page once shipped every bank to the browser: PrintSheet, a client
  // component, took one helper from lib/pdf/sheet.ts, which reads the banks.
  // So follow the imports, not only the first step of them.
  it("no client component reaches the bank files through its imports", () => {
    const resolve = (from: string, spec: string): string | null => {
      const base = spec.startsWith("@/") ? path.join(ROOT, spec.slice(2)) : spec.startsWith(".") ? path.resolve(path.dirname(from), spec) : null;
      if (!base) return null;
      return [base, `${base}.ts`, `${base}.tsx`, path.join(base, "index.ts"), path.join(base, "index.tsx")].find((p) => /\.tsx?$/.test(p) && fs.existsSync(p)) ?? null;
    };
    const edges = new Map<string, string[]>();
    const importsOf = (file: string) => {
      const known = edges.get(file);
      if (known) return known;
      const src = fs.readFileSync(file, "utf8");
      const out: string[] = [];
      for (const m of Array.from(src.matchAll(/^(?:import|export)\s+(?!type\b)(?:[^;"']*?\sfrom\s+)?["']([^"']+)["']|\bimport\(\s*["']([^"']+)["']/gm))) {
        const p = resolve(file, m[1] ?? m[2]);
        if (p) out.push(p);
      }
      edges.set(file, out);
      return out;
    };
    const target = path.join(ROOT, "lib/bank-file.ts");
    const from = new Map<string, string>();
    const queue = [...walk(path.join(ROOT, "app")), ...walk(path.join(ROOT, "components"))].filter((f) => /^\s*["']use client["']/m.test(fs.readFileSync(f, "utf8").slice(0, 200)));
    const seen = new Set(queue);
    expect(queue.length).toBeGreaterThan(50);
    while (queue.length) {
      const file = queue.shift()!;
      for (const next of importsOf(file)) if (!seen.has(next)) { seen.add(next); from.set(next, file); queue.push(next); }
    }
    const trail: string[] = [];
    if (seen.has(target)) for (let f: string | undefined = target; f; f = from.get(f)) trail.push(path.relative(ROOT, f));
    expect(trail, "a client component reaches the banks").toEqual([]);
  });

  it("client-reachable lib modules do not import the corpus", () => {
    // These modules are (directly or via hooks) in client import graphs.
    // Any of them importing bank-data would drag the corpus into the shared
    // chunk exactly the way lib/problem-bank.ts used to.
    const clientReachable = [
      "lib/problem-bank.ts",
      "lib/bank-manifest.ts",
      "lib/use-ratings.ts",
      "lib/placement-bank.ts",
      "lib/band-placement.ts",
      "lib/use-performance.ts",
    ];
    for (const rel of clientReachable) {
      const src = fs.readFileSync(path.join(ROOT, rel), "utf8");
      for (const re of CORPUS_MODULES) {
        expect(re.test(src), `${rel} matches ${re}`).toBe(false);
      }
    }
  });
});

describe("the manifest mirrors the corpus", () => {
  it("course-ladder entries match getBankTopics() exactly", () => {
    const ladder = courseLadderManifest();
    const topics = getBankTopics();
    expect(ladder.map((t) => t.slug)).toEqual(topics.map((t) => t.slug));
    for (let i = 0; i < topics.length; i++) {
      const m = ladder[i];
      const t = topics[i];
      expect(m.title).toBe(t.title);
      expect(m.unitCount).toBe(t.units.length);
      expect(m.problemCount).toBe(t.forms.reduce((n, f) => n + f.variants.length, 0));
      expect(m.forms.map((f) => f.id)).toEqual(t.forms.map((f) => f.id));
      expect(m.forms.map((f) => f.unit)).toEqual(t.forms.map((f) => f.unit));
      expect(m.forms.map((f) => f.level)).toEqual(t.forms.map((f) => f.level));
    }
  });

  it("hub-owned entries are present and flagged off the ladder", () => {
    const bySlug = new Map(bankManifest().map((t) => [t.slug, t]));
    for (const t of [getSatBankTopic(), getIbBankTopic("sl"), getIbBankTopic("hl")]) {
      const m = bySlug.get(t.slug);
      expect(m, t.slug).toBeTruthy();
      expect(m!.courseLadder).toBe(false);
      expect(m!.forms.map((f) => f.id)).toEqual(t.forms.map((f) => f.id));
    }
  });
});

describe("check[] never leaves the gate", () => {
  it("loaded topics carry no sympy source", () => {
    // The verify gate reads the JSON files directly; at runtime the checks
    // are dead weight in every RSC payload, so the loader strips them.
    const all = [...getBankTopics(), getSatBankTopic(), getIbBankTopic("sl"), getIbBankTopic("hl")];
    for (const t of all) {
      for (const f of t.forms) {
        for (const v of f.variants) {
          expect("check" in v, `${t.slug}/${f.id}/${v.id} still has check[]`).toBe(false);
        }
      }
    }
  });
});
