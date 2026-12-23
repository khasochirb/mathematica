import { describe, expect, it } from "vitest";
import { getBankMirrorMn, getBankTopics, getIbBankTopic, getSatBankTopic } from "./bank-data";
import { unitForms } from "./problem-bank";
import { catalogSubject, COUNT_CHOICES, MAX_SHEETS, maxSheets, pickSheets, similarVariant } from "./worksheet";

// The generator's promise, checked on every topic of every bank: as many
// sheets as the dialog offers, the length asked for, nothing repeated.

const banks = [...getBankTopics(), getSatBankTopic(), getIbBankTopic("sl"), getIbBankTopic("hl")];
const text = (p: { form: (typeof banks)[0]["forms"][0]; vi: number }) => {
  const v = p.form.variants[p.vi];
  return JSON.stringify([v.statement, v.geoFigure ?? v.figure ?? null, v.options]);
};

describe("pickSheets", () => {
  it.each(banks.map((b) => [b.slug, b] as const))("%s: full, distinct sheets for every topic and the mix", (_slug, topic) => {
    for (const ids of [...topic.units.map((u) => [u.id]), topic.units.map((u) => u.id)]) {
      const pools = catalogSubject(topic, null).units.filter((u) => ids.includes(u.id)).flatMap((u) => u.pools);
      for (const count of COUNT_CHOICES) {
        const n = maxSheets(pools, count);
        expect(n, `${topic.slug}/${ids.join()} × ${count}`).toBeGreaterThan(0);
        const sheets = pickSheets(topic, ids, count, n, 12345)!;
        expect(sheets).toHaveLength(n);
        // Same kind of problem in the same place on every sheet.
        for (const s of sheets) expect(s.map((p) => p.form)).toEqual(sheets[0].map((p) => p.form));
        expect(new Set(sheets[0].map((p) => p.form.unit)).size).toBe(Math.min(ids.length, count));
        const all = sheets.flat().map(text);
        expect(new Set(all).size, `${topic.slug}/${ids.join()}`).toBe(all.length);
      }
      expect(maxSheets(pools, 10)).toBe(MAX_SHEETS);
    }
  });
  it("refuses what a pool cannot fill", () => {
    const t = banks[0];
    expect(pickSheets(t, [t.units[0].id], 100, 6, 1)).toBeNull();
  });
});

describe("catalogSubject", () => {
  it("names every topic in Mongolian wherever the subject has a mirror", () => {
    for (const t of getBankTopics()) {
      const mirror = getBankMirrorMn(t.slug);
      if (mirror) for (const u of catalogSubject(t, mirror).units) expect(u.titleMn, `${t.slug}/${u.id}`).toBeTruthy();
    }
  });
});

describe("similarVariant", () => {
  it("never returns the same problem, and stays near in difficulty inside a lettered part", () => {
    const g8 = banks.find((b) => b.slug === "8")!;
    for (const f of unitForms(g8, "linear-equations")) {
      f.variants.forEach((v, i) => {
        for (const r of [0, 0.5, 0.999]) {
          const j = similarVariant(f, i, () => r);
          expect(j).not.toBe(i);
          expect(Math.abs((f.variants[j].difficulty ?? 3) - (v.difficulty ?? 3))).toBeLessThanOrEqual(2);
        }
      });
    }
  });
});
