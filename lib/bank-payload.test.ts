import { readFileSync } from "node:fs";
import { describe, expect, it } from "vitest";
import { getBankMirrorMn, getBankTopicMn, getBankTopics, getIbBankTopic, getSatBankTopic } from "./bank-data";
import { bankOutline, MIXED_COUNTS, mixedSet, outlineMastered, slimTopic, unitTopic } from "./bank-payload";
import { practiceTopic } from "./bank-practice";
import { bankParts } from "./bank-slots";
import { bankSize, localizeTopic, unitForms, unitMastery } from "./problem-bank";
import { maxSheets, catalogSubject, pickSheets } from "./worksheet";

const TOPICS = [...getBankTopics(), getSatBankTopic(), getIbBankTopic("sl"), getIbBankTopic("hl")].map((t) => practiceTopic(t));
const kb = (x: unknown) => JSON.stringify(x).length / 1024;

describe("what a bank page sends", () => {
  it("the unit list sends names and counts, never a problem", () => {
    for (const t of TOPICS) {
      const mn = getBankTopicMn(t.slug);
      const o = bankOutline(t, mn);
      expect(kb([o, catalogSubject(t, mn)]), t.slug).toBeLessThan(40);
      expect(o.problems).toBe(bankSize(t));
      expect(o.units.reduce((n, u) => n + u.problems, 0), t.slug).toBe(o.problems);
      const local = localizeTopic(t, mn);
      o.units.forEach((u, i) => {
        expect(u.titleMn ?? u.title).toBe(local.units[i].title);
        const id = u.formIds[0];
        const progress = { version: 1 as const, forms: { [id]: { mastered: true, attempts: 1, correct: 1, updatedAt: 0 } } };
        expect(outlineMastered(u, progress)).toBe(unitMastery(t, u.id, progress).mastered);
      });
    }
  });

  it("a unit page lists exactly what it listed with the whole course", () => {
    for (const t of TOPICS) for (const u of t.units) {
      const cut = slimTopic(unitTopic(t, u.id));
      const line = (x: typeof t) => bankParts(x, u.id).map((p) => [p.letter, p.kinds, p.order, p.form.id, p.form.variants.map((v) => v.id)]);
      expect(line(cut), `${t.slug}/${u.id}`).toEqual(line(t));
      expect(cut.units.map((x) => x.id)).toEqual(t.units.map((x) => x.id));
      expect(cut.forms.every((f) => f.unit === u.id)).toBe(true);
    }
  });

  it("a mixed set is the picker's set, in both languages, and stays small", () => {
    for (const t of TOPICS) {
      const mn = practiceTopic(getBankMirrorMn(t.slug));
      const units = t.units.map((u) => u.id);
      for (const count of MIXED_COUNTS) {
        if (!maxSheets(units.flatMap((u) => catalogSubject(t, null).units.find((x) => x.id === u)!.pools), count)) continue;
        const set = mixedSet(t, mn, units, count, 7)!;
        const want = pickSheets(t, units, count, 1, 7)![0];
        expect(set.picks.map((p) => [set.topic.forms[p.form].unit, set.topic.forms[p.form].id, p.variantId])).toEqual(
          want.map((p) => [p.form.unit, p.form.id, p.form.variants[p.vi].id]),
        );
        expect(kb(set), `${t.slug} ${count}`).toBeLessThan(900);
        for (const p of set.picks) expect(set.topic.forms[p.form].variants.length, `${t.slug}: a similar problem to swap in`).toBeGreaterThan(1);
        if (set.topicMn) {
          const local = localizeTopic(set.topic, set.topicMn);
          const full = localizeTopic(t, mn);
          for (const p of set.picks) {
            const f = local.forms[p.form];
            const whole = unitForms(full, f.unit).find((x) => x.id === f.id)!;
            expect(f.variants.find((v) => v.id === p.variantId)!.statement).toBe(whole.variants.find((v) => v.id === p.variantId)!.statement);
          }
        }
      }
    }
  }, 30_000);

  it("no page hands the browser a whole course", () => {
    const pages = [
      "app/math/problem-bank/[topic]/page.tsx", "app/math/problem-bank/[topic]/mixed/page.tsx",
      ...["app/math/problem-bank/[topic]", "app/practice/sat/bank", "app/practice/ib/bank/[tier]"].flatMap((b) => [`${b}/page.tsx`, `${b}/[unit]/page.tsx`, `${b}/[unit]/practice/page.tsx`]),
    ];
    for (const p of pages) expect(readFileSync(p, "utf8"), p).not.toMatch(/<Bank(UnitList|Browser|Runner|Mixed)\s+topic=\{(topic|practiceTopic\()/);
  });
});
