import { describe, expect, it } from "vitest";
import { readFileSync } from "fs";
import { join } from "path";
import {
  bankDifficulty,
  bankSkillId,
  contextForBank,
  judgeBankAnswer,
  learningWritesEnabled,
  parseBankAttempt,
} from "./learning-data";
import { drawGroup, findStudy, STUDIES } from "./studies";
import { CONSENT_TEXT, CONSENT_VERSION } from "./consent";
import { LEARNING_DATA_ERASE_TABLES, eraseTakesLearningData } from "./data-erase";
import type { BankForm, BankVariant } from "./problem-bank";

const form = { id: "f1", level: 2 } as unknown as BankForm;
const variant = (over: Partial<BankVariant> = {}) =>
  ({ id: "v1", options: ["3", "5", "7", "9"], correctIndex: 1, ...over }) as unknown as BankVariant;

describe("learningWritesEnabled", () => {
  it("writes only when explicitly switched on", () => {
    expect(learningWritesEnabled({ VERCEL_ENV: "production", LEARNING_DATA_WRITES: "on" })).toBe(true);
    expect(learningWritesEnabled({ VERCEL_ENV: "production", NODE_ENV: "production" })).toBe(false);
  });
  it("does NOT write by default in preview or dev: both share the production database (review L7)", () => {
    expect(learningWritesEnabled({ VERCEL_ENV: "preview" })).toBe(false);
    expect(learningWritesEnabled({ NODE_ENV: "development" })).toBe(false);
    expect(learningWritesEnabled({ LEARNING_DATA_WRITES: "yes" })).toBe(false);
  });
});

describe("every bank unit has a seeded skill", () => {
  it("bank.<subject>.<unit> is in migration 020 for every unit, so no log loses its skill", () => {
    const root = join(__dirname, "..");
    const seed = readFileSync(join(root, "supabase/migrations/020_seed_bank_skills.sql"), "utf8");
    const manifest = JSON.parse(readFileSync(join(root, "data/bank-manifest.json"), "utf8")) as { slug: string }[];
    const missing: string[] = [];
    for (const { slug } of manifest) {
      const bank = JSON.parse(readFileSync(join(root, "data/problembank", `${slug}.json`), "utf8")) as { units: { id: string }[] };
      for (const u of bank.units) {
        const id = bankSkillId(slug, u.id);
        if (!seed.includes(`'${id}'`)) missing.push(id);
      }
    }
    expect(missing, "new bank units: rerun scripts/learning/gen_skill_seed.py into a new migration").toEqual([]);
  });
});

describe("bank ids", () => {
  it("names the skill and context the way migration 020 seeded them", () => {
    expect(bankSkillId("algebra-2", "radicals")).toBe("bank.algebra-2.radicals");
    expect(contextForBank("algebra-2", "radicals")).toBe("course:algebra-2/radicals");
  });
  it("clamps difficulty to 1–5, preferring the variant", () => {
    expect(bankDifficulty(form, variant())).toBe(2);
    expect(bankDifficulty(form, variant({ difficulty: 3 } as Partial<BankVariant>))).toBe(3);
    expect(bankDifficulty({ level: 9 } as unknown as BankForm, variant())).toBe(5);
    expect(bankDifficulty({ level: 0 } as unknown as BankForm, variant())).toBe(1);
  });
});

describe("judgeBankAnswer — the server's own verdict", () => {
  it("grades a picked option against the key", () => {
    expect(judgeBankAnswer(form, variant(), { picked: 1 })).toEqual({ isCorrect: true, selfMarked: false });
    expect(judgeBankAnswer(form, variant(), { picked: 0 })).toEqual({ isCorrect: false, selfMarked: false });
  });
  it("rejects an out-of-range or non-integer pick", () => {
    expect(judgeBankAnswer(form, variant(), { picked: 4 })).toHaveProperty("error");
    expect(judgeBankAnswer(form, variant(), { picked: 1.5 })).toHaveProperty("error");
    expect(judgeBankAnswer(form, variant(), {})).toHaveProperty("error");
  });
  it("grades a written expression itself, and never lets a self-mark override it", () => {
    const v = variant({ options: ["$x+3$", "$x-3$", "$3x$", "$x$"], correctIndex: 0 } as Partial<BankVariant>);
    expect(judgeBankAnswer(form, v, { typed: "x + 3" })).toEqual({ isCorrect: true, selfMarked: false });
    expect(judgeBankAnswer(form, v, { typed: "x - 3", selfMarkedCorrect: true })).toEqual({ isCorrect: false, selfMarked: false });
  });
  it("records a self-mark as one when the answer is in words", () => {
    const v = variant({ options: ["The slope doubles every time", "It stays the same", "It halves", "It is zero"], correctIndex: 0 } as Partial<BankVariant>);
    expect(judgeBankAnswer(form, v, { typed: "gets twice as steep", selfMarkedCorrect: true })).toEqual({ isCorrect: true, selfMarked: true });
    expect(judgeBankAnswer(form, v, { typed: "gets twice as steep" })).toHaveProperty("error");
  });
  it("grades a typed answer, ignoring any claimed pick", () => {
    expect(judgeBankAnswer(form, variant(), { typed: "5", picked: 0 })).toEqual({ isCorrect: true, selfMarked: false });
    expect(judgeBankAnswer(form, variant(), { typed: "6", picked: 1 })).toEqual({ isCorrect: false, selfMarked: false });
  });
  it("counts a revealed answer as not correct", () => {
    expect(judgeBankAnswer(form, variant(), { revealed: true, picked: 1 })).toEqual({ isCorrect: false, selfMarked: false });
  });
  it("needs an explicit self-mark on a self-marked variant", () => {
    const v = variant({ answerFormat: "self" } as Partial<BankVariant>);
    expect(judgeBankAnswer(form, v, {})).toHaveProperty("error");
    expect(judgeBankAnswer(form, v, { selfMarkedCorrect: true })).toEqual({ isCorrect: true, selfMarked: true });
  });
});

describe("parseBankAttempt — fails closed", () => {
  const ok = { kind: "bank", bank: "algebra-2", unit: "radicals", formId: "A-01", variantId: "A-01.v1", answer: { picked: 2 } };
  it("accepts a well-formed body with defaults", () => {
    const p = parseBankAttempt(ok)!;
    expect(p.source).toBe("practice");
    expect(p.hintsUsed).toBe(0);
    expect(p.timeSpentMs).toBeNull();
    expect(p.answer.picked).toBe(2);
  });
  it("rejects bad slugs, ids, kinds and sources", () => {
    expect(parseBankAttempt(null)).toBeNull();
    expect(parseBankAttempt({ ...ok, kind: "test" })).toBeNull();
    expect(parseBankAttempt({ ...ok, bank: "../etc" })).toBeNull();
    expect(parseBankAttempt({ ...ok, unit: "Radicals" })).toBeNull();
    expect(parseBankAttempt({ ...ok, variantId: "x y" })).toBeNull();
    expect(parseBankAttempt({ ...ok, source: "server" })).toBeNull();
  });
  it("clamps time and hints, and caps typed length", () => {
    const p = parseBankAttempt({ ...ok, timeSpentMs: 1e12, hintsUsed: 999, answer: { typed: "9".repeat(500) } })!;
    expect(p.timeSpentMs).toBe(3 * 60 * 60 * 1000);
    expect(p.hintsUsed).toBe(20);
    expect(p.answer.typed).toHaveLength(200);
    expect(parseBankAttempt({ ...ok, timeSpentMs: -5, hintsUsed: -1 })).toMatchObject({ timeSpentMs: null, hintsUsed: 0 });
  });
  it("cannot smuggle server-only fields through", () => {
    const p = parseBankAttempt({ ...ok, logged_by: "server", user_id: "someone-else", is_correct: true }) as Record<string, unknown>;
    expect(p).not.toHaveProperty("logged_by");
    expect(p).not.toHaveProperty("user_id");
    expect(p).not.toHaveProperty("is_correct");
  });
  it("treats a reveal as having viewed the solution", () => {
    expect(parseBankAttempt({ ...ok, answer: { revealed: true } })!.viewedSolution).toBe(true);
  });
});

describe("studies", () => {
  it("every study has a valid name and at least two groups", () => {
    for (const s of STUDIES) {
      expect(s.name).toMatch(/^[a-z0-9][a-z0-9-]{1,62}$/);
      expect(s.groups.length).toBeGreaterThanOrEqual(2);
      expect(new Set(s.groups).size).toBe(s.groups.length);
    }
  });
  it("draws from the study's own groups", () => {
    const s = findStudy("hints-first-2027")!;
    expect(drawGroup(s, () => 0)).toBe("control");
    expect(drawGroup(s, () => 1)).toBe("hint-first");
    expect(s.groups).toContain(drawGroup(s));
  });
});

describe("erase covers the learning-data tables (review M3)", () => {
  it("an erase-everything sweeps sessions, test results and study groups", () => {
    expect([...LEARNING_DATA_ERASE_TABLES].sort()).toEqual(["study_assignments", "study_sessions", "test_results"]);
    expect(eraseTakesLearningData("all")).toBe(true);
    expect(eraseTakesLearningData("sat")).toBe(false);
  });
});

describe("consent text", () => {
  it("mn and en carry the same keys and paragraph count", () => {
    expect(Object.keys(CONSENT_TEXT.mn).sort()).toEqual(Object.keys(CONSENT_TEXT.en).sort());
    expect(CONSENT_TEXT.mn.body.length).toBe(CONSENT_TEXT.en.body.length);
  });
  it("the current version is accepted for export in migration 022", () => {
    const m = readFileSync(join(__dirname, "../supabase/migrations/022_learning_data_hardening.sql"), "utf8");
    expect(m).toContain(`'${CONSENT_VERSION}'`);
  });
});
