import { beforeEach, describe, expect, it, vi } from "vitest";

// PDF export: option parsing, the print-token signature, the worksheet model
// and the API route's access rules (docs/pdf-export.md).

const getAuthUser = vi.fn();
vi.mock("@/lib/server-auth", () => ({ getAuthUser: (...a: unknown[]) => getAuthUser(...a) }));
const renderPdf = vi.fn();
vi.mock("@/lib/pdf/render", () => ({ renderPdf: (...a: unknown[]) => renderPdf(...a) }));

process.env.PDF_PRINT_SECRET = "test-secret";

import { canonicalQuery, parsePdfOptions, pdfFileName } from "./options";
import { signPrint, verifyPrint } from "./token";
import { buildSheet, orderedForms, resolveBank, sheetItems } from "./sheet";
import { resetPdfLimits } from "./rate-limit";
import { buildSlots, spreadIndex } from "@/lib/bank-slots";
import { seededOptionOrder } from "@/lib/bank-answer";
import { POST } from "@/app/api/pdf/route";

function req(body: unknown, auth = true) {
  return new Request("http://localhost:3000/api/pdf", {
    method: "POST",
    headers: { "content-type": "application/json", ...(auth ? { authorization: "Bearer x" } : {}) },
    body: typeof body === "string" ? body : JSON.stringify(body),
  }) as unknown as import("next/server").NextRequest;
}
// NextRequest carries nextUrl; the route reads its origin.
function withUrl(r: ReturnType<typeof req>) {
  Object.defineProperty(r, "nextUrl", { value: new URL("http://localhost:3000/api/pdf") });
  return r;
}

const BANK = { kind: "bank", bank: "8", unit: "linear-equations", level: 0, count: 10, lang: "mn", answers: "key" };

describe("parsePdfOptions", () => {
  it("accepts the three sources and fills defaults", () => {
    expect(parsePdfOptions(BANK)?.source).toEqual({ kind: "bank", bank: "8", unit: "linear-equations", level: 0, count: 10 });
    expect(parsePdfOptions({ kind: "exam", examId: "9-exam-1" })).toMatchObject({ lang: "mn", answers: "key", space: false, nameLine: true });
    expect(parsePdfOptions({ kind: "esh", testKey: "2024A", lang: "en" })?.lang).toBe("mn");
  });
  it("rejects anything malformed (fail closed)", () => {
    expect(parsePdfOptions({ kind: "solutions" })).toBeNull();
    expect(parsePdfOptions({ ...BANK, bank: "../etc" })).toBeNull();
    expect(parsePdfOptions({ ...BANK, count: 7 })).toBeNull();
    expect(parsePdfOptions({ ...BANK, level: 4 })).toBeNull();
    expect(parsePdfOptions({ ...BANK, answers: "solutions" })).toBeNull();
    expect(parsePdfOptions({ kind: "esh", testKey: "2024a;drop" })).toBeNull();
  });
  it("names the file MongolPotential_<slug>_<date>.pdf", () => {
    expect(pdfFileName(parsePdfOptions(BANK)!, new Date("2026-11-23T10:00:00Z"))).toBe(
      "MongolPotential_8-linear-equations_2026-11-23.pdf",
    );
  });
});

describe("print token", () => {
  const q = canonicalQuery(parsePdfOptions(BANK)!);
  it("verifies the exact query it signed", () => {
    expect(verifyPrint(q, signPrint(q))).toBe(true);
  });
  it("rejects an edited query, a forged or missing token, and an expired one", () => {
    const t = signPrint(q);
    expect(verifyPrint(q.replace("count=10", "count=40"), t)).toBe(false);
    expect(verifyPrint(q, t.replace(/.$/, (c) => (c === "A" ? "B" : "A")))).toBe(false);
    expect(verifyPrint(q, undefined)).toBe(false);
    expect(verifyPrint(q, "123.abc")).toBe(false);
    expect(verifyPrint(q, signPrint(q, Date.now() - 11 * 60 * 1000))).toBe(false);
  });
});

describe("worksheet model", () => {
  it("prints a unit without parts as the site's first N problems, grouped by level, with the browse page's option letters", () => {
    const { topic } = resolveBank("8")!;
    const unit = topic.units.find((u) => orderedForms(topic, u.id, 0).every((f) => !f.part))!;
    const o = parsePdfOptions({ ...BANK, unit: unit.id, lang: "en", count: 40 })!;
    const sheet = buildSheet(o)!;
    const items = sheetItems(sheet);
    const forms = orderedForms(topic, unit.id, 0);
    const slots = buildSlots(forms, Math.max(...forms.map((f) => f.variants.length))).slice(0, 40);
    expect(items).toHaveLength(slots.length);
    // Numbered 1..N straight through the parts.
    expect(items.map((i) => i.n)).toEqual(items.map((_, i) => String(i + 1)));
    // Parts run level 1 → 3; every item points back at its place on the site.
    const levels = sheet.sections.map((s) => s.title);
    expect(levels).toEqual([...levels].sort());
    for (const it of items) {
      const s = slots[it.sitePos! - 1];
      const v = s.form.variants[spreadIndex(s.round, s.form.variants.length)];
      expect(it.statement).toBe(v.statement);
      if (it.options) expect(it.options.map((x) => x.text)).toEqual(seededOptionOrder(v, v.id).options);
    }
  });
  it("prints a unit written in lettered parts part by part, Challenge last, each part climbing its ramp", () => {
    const { topic } = resolveBank("8")!;
    const forms = orderedForms(topic, "linear-equations", 0);
    expect(forms.every((f) => !!f.part)).toBe(true);
    const sheet = buildSheet(parsePdfOptions({ ...BANK, lang: "en", count: 40 })!)!;
    const items = sheetItems(sheet);
    expect(items).toHaveLength(40);
    expect(items.map((i) => i.n)).toEqual(items.map((_, i) => String(i + 1)));
    const parts = Array.from(new Set(forms.map((f) => f.part!)));
    const letters = parts.filter((p) => p !== "Challenge").sort();
    expect(sheet.sections.map((s) => s.label)).toEqual([...letters.map((p) => `Part ${p}`), "Challenge"]);
    for (const sec of sheet.sections) {
      const p = sec.label === "Challenge" ? "Challenge" : sec.label.slice(5);
      const ramp = forms.filter((f) => f.part === p).flatMap((f) => f.variants);
      expect(sec.note).toBe(forms.find((f) => f.part === p)!.instruction);
      // In ramp order, starting at the easiest; the hardest is there whenever the part gets two or more.
      const at = sec.items.map((it) => ramp.findIndex((v) => v.statement === it.statement));
      expect(at.every((k) => k >= 0)).toBe(true);
      expect(at).toEqual([...at].sort((x, y) => x - y));
      expect(at[0]).toBe(0);
      if (at.length > 1) expect(at[at.length - 1]).toBe(ramp.length - 1);
    }
  });
  it("prints a printOpen problem as a write-in with the correct option as its answer, and keeps A–D for the rest", () => {
    const { topic } = resolveBank("algebra-2")!;
    const forms = orderedForms(topic, "radicals-and-rational-exponents", 0);
    const sheet = buildSheet(
      parsePdfOptions({ ...BANK, bank: "algebra-2", unit: "radicals-and-rational-exponents", lang: "en", count: 40 })!,
    )!;
    const items = sheetItems(sheet);
    expect(items).toHaveLength(40);
    const all = forms.flatMap((f) => f.variants);
    let open = 0;
    let choice = 0;
    for (const it of items) {
      const v = all.find((x) => x.statement === it.statement)!;
      if (v.printOpen) {
        open++;
        expect(it.spr).toBe(true);
        expect(it.options).toBeUndefined();
        expect(it.answer).toBe(v.options[v.correctIndex]);
      } else {
        choice++;
        expect(it.options).toHaveLength(4);
      }
    }
    expect(open).toBeGreaterThan(0);
    expect(choice).toBeGreaterThan(0);
  });
  it("caps the count, rejects 'all', and puts solutions on the site, not in the PDF", () => {
    const sheet = buildSheet(parsePdfOptions(BANK)!)!;
    expect(sheetItems(sheet)).toHaveLength(10);
    expect(parsePdfOptions({ ...BANK, count: "all" })).toBeNull();
    expect(parsePdfOptions({ ...BANK, count: undefined })?.source).toMatchObject({ count: 20 });
    expect(sheet.solutionsPath).toBe("/math/problem-bank/8/linear-equations");
    expect(JSON.stringify(sheet)).not.toMatch(/"steps"|"explanation"|"solution"|"markscheme"/);
  });
  it("picks the design from the source", () => {
    expect(buildSheet(parsePdfOptions(BANK)!)!.style).toBe("standard");
    const sat = buildSheet(parsePdfOptions({ kind: "bank", bank: "sat", unit: resolveBank("sat")!.topic.units[0].id, count: 20 })!)!;
    expect(sat.style).toBe("sat");
    expect(sat.lang).toBe("en");
  });
  it("builds an ЭШ paper with both sections, points and boxed slots", () => {
    const sheet = buildSheet(parsePdfOptions({ kind: "esh", testKey: "2024A" })!)!;
    expect(sheet.style).toBe("esh");
    expect(sheet.sections[0].items).toHaveLength(36);
    expect(sheet.sections[0].items.reduce((a, i) => a + (i.points ?? 0), 0)).toBe(72);
    const s2 = sheet.sections[1].items;
    expect(s2.reduce((a, i) => a + (i.points ?? 0), 0)).toBe(28);
    expect(s2.some((i) => i.statement.includes("\\boxed{"))).toBe(true);
    expect(s2.every((i) => (i.slots ?? []).length > 0)).toBe(true);
    expect(sheet.solutionsPath).toBe("/practice/esh/test?type=previous");
  });
  it("builds a SAT test as two 22-question modules with a reference sheet, English only", () => {
    const o = parsePdfOptions({ kind: "sat", testId: "sat-practice-1", lang: "mn" })!;
    expect(o.lang).toBe("en");
    const sheet = buildSheet(o)!;
    expect(sheet.sections.map((s) => [s.label, s.items.length])).toEqual([["Module 1", 22], ["Module 2", 22]]);
    expect(sheet.reference).toBe(true);
    const spr = sheetItems(sheet).filter((i) => i.spr);
    expect(spr.length).toBeGreaterThan(0);
    expect(spr.every((i) => !i.options && i.answer.length > 0)).toBe(true);
  });
  it("builds an IB paper whose part marks add up to the paper total", () => {
    const sheet = buildSheet(parsePdfOptions({ kind: "ib", testId: "ib-practice-1", paper: 1 })!)!;
    expect(sheet.style).toBe("ib");
    const items = sheetItems(sheet);
    for (const it of items) expect(it.parts!.reduce((a, p) => a + p.marks, 0)).toBe(it.marks);
    expect(items.reduce((a, i) => a + (i.marks ?? 0), 0)).toBe(sheet.ib!.totalMarks);
    expect(sheet.sections.map((s) => s.label)).toEqual(["Section A", "Section B"]);
  });
  it("returns null for unknown sources", () => {
    expect(buildSheet(parsePdfOptions({ kind: "exam", examId: "nope" })!)).toBeNull();
    expect(buildSheet(parsePdfOptions({ ...BANK, unit: "nope" })!)).toBeNull();
    expect(buildSheet(parsePdfOptions({ kind: "sat", testId: "nope" })!)).toBeNull();
    expect(buildSheet(parsePdfOptions({ kind: "ib", testId: "ib-practice-1", paper: 3 })!)).toBeNull();
    expect(parsePdfOptions({ kind: "ib", testId: "ib-practice-1", paper: 4 })).toBeNull();
  });
});

describe("POST /api/pdf access", () => {
  beforeEach(() => {
    getAuthUser.mockReset();
    renderPdf.mockReset();
    resetPdfLimits();
  });

  it("refuses an anonymous request before doing any work", async () => {
    getAuthUser.mockResolvedValue(null);
    const res = await POST(withUrl(req(BANK, false)));
    expect(res.status).toBe(401);
    expect(renderPdf).not.toHaveBeenCalled();
  });

  it("rejects malformed options and unknown sources", async () => {
    getAuthUser.mockResolvedValue({ id: "u1" });
    expect((await POST(withUrl(req("not json")))).status).toBe(400);
    expect((await POST(withUrl(req({ ...BANK, answers: "solutions" })))).status).toBe(400);
    expect((await POST(withUrl(req({ kind: "exam", examId: "nope" })))).status).toBe(404);
    expect(renderPdf).not.toHaveBeenCalled();
  });

  it("returns a PDF attachment for a signed-in student", async () => {
    getAuthUser.mockResolvedValue({ id: "u1" });
    renderPdf.mockResolvedValue(Buffer.from("%PDF-1.7 test"));
    const res = await POST(withUrl(req(BANK)));
    expect(res.status).toBe(200);
    expect(res.headers.get("content-type")).toBe("application/pdf");
    expect(res.headers.get("content-disposition")).toMatch(/^attachment; filename="MongolPotential_8-linear-equations_\d{4}-\d{2}-\d{2}\.pdf"$/);
    const url = renderPdf.mock.calls[0][0] as string;
    expect(url).toMatch(/^http:\/\/localhost:3000\/math\/print\?kind=bank&/);
    const u = new URL(url);
    const t = u.searchParams.get("t");
    u.searchParams.delete("t");
    expect(verifyPrint(u.searchParams.toString(), t)).toBe(true);
  });

  it("hands back a signed print link for the browser fallback", async () => {
    getAuthUser.mockResolvedValue({ id: "u1" });
    const res = await POST(withUrl(req({ ...BANK, mode: "link" })));
    const json = (await res.json()) as { url: string };
    expect(json.url).toMatch(/^\/math\/print\?kind=bank&.*&t=.*&print=1$/);
    expect(renderPdf).not.toHaveBeenCalled();
  });

  it("offers the fallback when the render fails", async () => {
    getAuthUser.mockResolvedValue({ id: "u1" });
    renderPdf.mockRejectedValue(new Error("timeout"));
    const res = await POST(withUrl(req(BANK)));
    expect(res.status).toBe(503);
    expect(((await res.json()) as { fallback: string }).fallback).toMatch(/^\/math\/print\?/);
  });

  it("rate-limits each account to 20 an hour", async () => {
    getAuthUser.mockResolvedValue({ id: "u-busy" });
    renderPdf.mockResolvedValue(Buffer.from("%PDF"));
    for (let i = 0; i < 20; i++) expect((await POST(withUrl(req(BANK)))).status).toBe(200);
    const res = await POST(withUrl(req(BANK)));
    expect(res.status).toBe(429);
    expect(Number(res.headers.get("retry-after"))).toBeGreaterThan(0);
    getAuthUser.mockResolvedValue({ id: "someone-else" });
    expect((await POST(withUrl(req(BANK)))).status).toBe(200);
  });
});
