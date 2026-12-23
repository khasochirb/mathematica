import { describe, expect, it } from "vitest";
import { getBankMirrorMn, getBankTopics, getIbBankTopic, getSatBankTopic } from "./bank-data";
import { practiceTopic } from "./bank-practice";
import { localizeTopic, unitForms } from "./problem-bank";

const topics = [...getBankTopics(), getSatBankTopic(), getIbBankTopic("sl"), getIbBankTopic("hl")];

// Wording that points at a list the student can no longer see.
const LEANS = /of the following|which (?:statement|conclusion)|^which of these(?!.*[:,])|^which is the \w+\?$|дараахын аль|дараах илэрхийллүүдийн|which (?:equation|expression|inequality|line|row)|аль (?:тэгшитгэл|илэрхийлэл|тэнцэтгэл|загвар нь)|эдгээрийн аль|аль (?:дүгнэлт|өгүүлбэр)|мөр аль нь/i;

describe("practice is write-in", () => {
  it("no practice problem leans on options that are not shown, in either language", () => {
    const bad = topics.flatMap((t) => {
      const mn = getBankMirrorMn(t.slug);
      return [practiceTopic(t), ...(mn ? [practiceTopic(mn)] : [])].flatMap((x) =>
        x.forms.flatMap((f) => f.variants.filter((v) => v.answerFormat !== "self" && LEANS.test(v.statement)).map((v) => `${f.id} ${v.id}: ${v.statement}`)),
      );
    });
    expect(bad.length, bad.slice(0, 30).join("\n")).toBe(0);
  });

  it("every unit keeps enough to practise", () => {
    for (const t of topics) for (const u of t.units) {
      const kept = unitForms(practiceTopic(t), u.id);
      expect(kept.length, `${t.slug}/${u.id}`).toBeGreaterThanOrEqual(Math.min(2, unitForms(t, u.id).length));
    }
  });

  it("instructions do not say choose", () => {
    const all = topics.flatMap((t) => [t, ...(getBankMirrorMn(t.slug) ? [getBankMirrorMn(t.slug)!] : [])]);
    expect(all.flatMap((t) => practiceTopic(t).forms).filter((f) => /choose|сонго/i.test(f.instruction ?? ""))).toEqual([]);
  });

  it("reworded problems read as tasks", () => {
    const get = (slug: string, form: string, mn = false) => {
      const src = slug === "sat" ? getSatBankTopic() : topics.find((t) => t.slug === slug)!;
      const p = practiceTopic(src);
      const m = getBankMirrorMn(slug);
      return (mn ? localizeTopic(p, practiceTopic(m)) : p).forms.find((f) => f.id === form)!.variants[0].statement;
    };
    expect(get("sat", "sat-eq-expand")).toBe("Expand and simplify $(x - 5)(x - 4)$.");
    expect(get("sat", "sat-eq-rational")).toMatch(/^For \$x \\ne \d+\$, simplify /);
    expect(get("calculus", "antiderivative")).toMatch(/^Find an antiderivative of \$f\(x\)/);
    expect(get("calculus", "antiderivative", true)).toMatch(/функцийн нэг эх функцийг олоорой\.$/);
    expect(get("precalculus", "general-solution-form", true)).toMatch(/^\$k\$ дурын бүхэл тоо/);
  });
});
