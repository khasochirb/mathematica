import { practiceTopic } from "@/lib/bank-practice";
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
import { buildSheet, resolveBank, sheetItems } from "./sheet";
import { resetPdfLimits } from "./rate-limit";
import { bankParts } from "@/lib/bank-slots";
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

const BANK = { kind: "set", bank: "8", units: ["linear-equations"], style: "practice", count: 10, seed: 7, sheet: 1, of: 3, lang: "mn", answers: "key" };

describe("parsePdfOptions", () => {
  it("accepts the three sources and fills defaults", () => {
    expect(parsePdfOptions(BANK)?.source).toEqual({ kind: "set", bank: "8", units: ["linear-equations"], style: "practice", count: 10, seed: 7, sheet: 1, of: 3 });
    // The print page reads the same options back from the signed query string.
    const o = parsePdfOptions(BANK)!;
    expect(parsePdfOptions(Object.fromEntries(new URLSearchParams(canonicalQuery(o))))).toEqual(o);
    expect(parsePdfOptions({ kind: "exam", examId: "9-exam-1" })).toMatchObject({ lang: "mn", answers: "key", space: false, nameLine: true });
    expect(parsePdfOptions({ kind: "esh", testKey: "2024A", lang: "en" })?.lang).toBe("mn");
  });
  it("rejects anything malformed (fail closed)", () => {
    expect(parsePdfOptions({ kind: "solutions" })).toBeNull();
    expect(parsePdfOptions({ ...BANK, bank: "../etc" })).toBeNull();
    expect(parsePdfOptions({ ...BANK, count: 7 })).toBeNull();
    expect(parsePdfOptions({ ...BANK, count: "all" })).toBeNull();
    expect(parsePdfOptions({ ...BANK, of: 7 })).toBeNull();
    expect(parsePdfOptions({ ...BANK, sheet: 4 })).toBeNull();
    expect(parsePdfOptions({ ...BANK, seed: -1 })).toBeNull();
    expect(parsePdfOptions({ ...BANK, style: "nope" })).toBeNull();
    expect(parsePdfOptions({ ...BANK, units: ["../x"] })).toBeNull();
    expect(parsePdfOptions({ ...BANK, answers: "solutions" })).toBeNull();
    expect(parsePdfOptions({ kind: "esh", testKey: "2024a;drop" })).toBeNull();
  });
  it("names the file MongolPotential_<slug>_<date>.pdf", () => {
    expect(pdfFileName(parsePdfOptions(BANK)!, new Date("2026-11-23T10:00:00Z"))).toBe(
      "MongolPotential_grade-8-linear-equations-1of3_2026-11-23.pdf",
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
    expect(verifyPrint(q.replace("count=10", "count=30"), t)).toBe(false);
    expect(verifyPrint(q, t.replace(/.$/, (c) => (c === "A" ? "B" : "A")))).toBe(false);
    expect(verifyPrint(q, undefined)).toBe(false);
    expect(verifyPrint(q, "123.abc")).toBe(false);
    expect(verifyPrint(q, signPrint(q, Date.now() - 11 * 60 * 1000))).toBe(false);
  });
});

describe("worksheet model", () => {
  const at = (o: object) => buildSheet(parsePdfOptions({ ...BANK, ...o })!)!;

  it("makes a set of sheets on the same topic with no problem used twice", () => {
    const sheets = [1, 2, 3].map((sheet) => sheetItems(at({ sheet, count: 20 })));
    for (const items of sheets) {
      expect(items).toHaveLength(20);
      expect(items.map((i) => i.n)).toEqual(items.map((_, i) => String(i + 1)));
    }
    expect(new Set(sheets.flat().map((i) => i.statement + JSON.stringify(i.figure ?? ""))).size).toBe(60);
    // Same seed, same sheet; another seed, another sheet.
    expect(at({ count: 20 })).toEqual(at({ count: 20 }));
    expect(at({ seed: 8 })).not.toEqual(at({}));
  });
  it("keeps a lettered unit's parts, Challenge last, and shows no difficulty labels anywhere", () => {
    const labels = at({ lang: "en", count: 20 }).sections.map((s) => s.label);
    expect(labels[0]).toBe("Part A");
    expect(labels[labels.length - 1]).toBe("Challenge");
    for (const units of [["linear-equations"], []]) {
      expect(JSON.stringify(at({ units, count: 20 }))).not.toMatch(/Түвшин|Level \d|★/);
    }
  });
  it("a mixed sheet and an exam cover every topic; the exam has a time and a score", () => {
    const { topic } = resolveBank("8")!;
    for (const style of ["practice", "exam"]) {
      const s = at({ units: [], style, count: 20 });
      expect(s.topics!.map((t) => t.path)).toEqual(topic.units.map((u) => `/math/problem-bank/8/${u.id}`));
      expect(s.topics!.flatMap((t) => t.items)).toHaveLength(20);
      expect(s.sections).toHaveLength(1);
      expect(s.scoreOf).toBe(style === "exam" ? 20 : undefined);
    }
    expect(at({ units: [], style: "exam", count: 20 }).facts).toEqual(["20 бодлого", "40 минут", "1-р хувилбар"]);
  });
  it("lays the problem bank out in lettered parts, numbered inside each part, with no choices or repeats", () => {
    const bank = (o: object) => at({ style: "bank", count: 60, of: 1, sheet: 1, lang: "en", ...o });
    for (const units of [["linear-equations"], ["the-real-number-system"], []]) {
      const s = bank({ units });
      expect(s.style).toBe("bank");
      expect(s.sections.map((x) => x.label)).toEqual(s.sections.map((_, i) => `Part ${String.fromCharCode(65 + i)}`));
      s.sections.forEach((x, i) => expect(x.items.map((q) => q.n)).toEqual(x.items.map((_, k) => `${String.fromCharCode(65 + i)}${k + 1}`)));
      const items = sheetItems(s);
      expect(items).toHaveLength(60);
      expect(items.every((i) => !i.options && i.answer && i.sitePos)).toBe(true);
      expect(new Set(items.map((i) => i.statement + JSON.stringify(i.geoFigure ?? i.figure ?? ""))).size).toBe(60);
    }
    expect(bank({ units: [] }).sections.map((x) => x.title)).toEqual(resolveBank("8")!.topic.units.map((u) => u.title));
    // The shortest bank sheet of one topic keeps its parts too (Khas, 23 Dec 2026).
    for (const u of resolveBank("8")!.topic.units) expect(bank({ units: [u.id], count: 40 }).sections.length, u.id).toBeGreaterThanOrEqual(6);
    // Twenty topics share 60 problems: one list, and the key says which is which.
    const sat = bank({ bank: "sat", units: [] });
    expect(sat.sections).toHaveLength(1);
    expect(sat.topics).toHaveLength(20);
    // Its own lengths, not the short sheet's.
    expect(parsePdfOptions({ ...BANK, style: "bank", count: 20 })).toBeNull();
    expect(parsePdfOptions({ ...BANK, count: 60 })).toBeNull();
  });
  it("answers in the language asked for, and in English where there is no Mongolian", () => {
    expect(at({}).lang).toBe("mn");
    expect(at({ lang: "en" }).title).toBe("Linear Equations");
    expect(at({ bank: "3", units: [] }).lang).toBe("en");
  });
  it("prints a printOpen problem as a write-in, points each problem at its place on the site, and carries no solutions", () => {
    const topic = practiceTopic(resolveBank("algebra-2")!.topic);
    const unit = "radicals-and-rational-exponents";
    const sheet = at({ bank: "algebra-2", units: [unit], lang: "en", count: 30, of: 1, sheet: 1 });
    const parts = bankParts(topic, unit);
    let open = 0;
    for (const it of sheetItems(sheet)) {
      const part = parts.find((p) => p.letter === it.sitePos![0])!;
      const v = part.form.variants[part.order[Number(it.sitePos!.slice(1)) - 1]];
      expect(it.statement).toBe(v.statement);
      if (!v.printOpen) continue;
      open++;
      expect(it.spr).toBe(true);
      expect(it.options).toBeUndefined();
      expect(it.answer).toBe(v.options[v.correctIndex]);
    }
    expect(open).toBeGreaterThan(0);
    expect(sheet.solutionsPath).toBe("/math/problem-bank/algebra-2/radicals-and-rational-exponents");
    expect(JSON.stringify(sheet)).not.toMatch(/"steps"|"explanation"|"solution"|"markscheme"/);
  });
  it("picks the design from the source", () => {
    expect(buildSheet(parsePdfOptions(BANK)!)!.style).toBe("standard");
    const sat = buildSheet(parsePdfOptions({ ...BANK, bank: "sat", units: [resolveBank("sat")!.topic.units[0].id], count: 20 })!)!;
    expect(sat.style).toBe("standard");
    expect(sat.lang).toBe("en");
    const exam = (bank: string) => buildSheet(parsePdfOptions({ ...BANK, bank, units: [], style: "exam", count: 20 })!)!;
    expect([exam("sat").style, exam("ib-sl").style, exam("8").style]).toEqual(["sat", "ib", "standard"]);
  });
  it("keeps multiple choice for exams: practice is write-in, and so are IB papers", () => {
    for (const bank of ["8", "sat", "ib-sl"]) {
      const items = sheetItems(at({ bank, units: [], count: 20 }));
      expect(items.every((i) => i.spr && !i.options)).toBe(true);
    }
    const choices = (bank: string) => sheetItems(at({ bank, units: [], style: "exam", count: 20 })).filter((i) => i.options).length;
    expect(choices("8")).toBeGreaterThan(0);
    expect(choices("sat")).toBeGreaterThan(0);
    expect(choices("ib-sl")).toBe(0);
  });
  it("builds an ЭШ paper with both sections, points and boxed slots", () => {
    const sheet = buildSheet(parsePdfOptions({ kind: "esh", testKey: "2024A" })!)!;
    expect(sheet.style).toBe("esh");
    expect(sheet.sections[0].items).toHaveLength(36);
    expect(sheet.sections[0].items.flatMap((i) => i.heading ?? [])).toEqual([
      "Бодлого 1 - 12 тус бүр 1 оноотой.",
      "Бодлого 13 - 24 тус бүр 2 оноотой.",
      "Бодлого 25 - 36 тус бүр 3 оноотой.",
    ]);
    expect(sheet.esh).toEqual({ variant: "Хувилбар А", exam: "Элсэлтийн шалгалт 2024" });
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
    expect(buildSheet(parsePdfOptions({ ...BANK, units: ["nope"] })!)).toBeNull();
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
    expect(res.headers.get("content-disposition")).toMatch(/^attachment; filename="MongolPotential_grade-8-linear-equations-1of3_\d{4}-\d{2}-\d{2}\.pdf"$/);
    const url = renderPdf.mock.calls[0][0] as string;
    expect(url).toMatch(/^http:\/\/localhost:3000\/math\/print\?kind=set&/);
    const u = new URL(url);
    const t = u.searchParams.get("t");
    u.searchParams.delete("t");
    expect(verifyPrint(u.searchParams.toString(), t)).toBe(true);
  });

  it("hands back a signed print link for the browser fallback", async () => {
    getAuthUser.mockResolvedValue({ id: "u1" });
    const res = await POST(withUrl(req({ ...BANK, mode: "link" })));
    const json = (await res.json()) as { url: string };
    expect(json.url).toMatch(/^\/math\/print\?kind=set&.*&t=.*&print=1$/);
    expect(renderPdf).not.toHaveBeenCalled();
  });

  it("offers the fallback when the render fails", async () => {
    getAuthUser.mockResolvedValue({ id: "u1" });
    renderPdf.mockRejectedValue(new Error("timeout"));
    const res = await POST(withUrl(req(BANK)));
    expect(res.status).toBe(503);
    expect(((await res.json()) as { fallback: string }).fallback).toMatch(/^\/math\/print\?/);
  });

  it("rate-limits each account to 40 an hour", async () => {
    getAuthUser.mockResolvedValue({ id: "u-busy" });
    renderPdf.mockResolvedValue(Buffer.from("%PDF"));
    for (let i = 0; i < 40; i++) expect((await POST(withUrl(req(BANK)))).status).toBe(200);
    const res = await POST(withUrl(req(BANK)));
    expect(res.status).toBe(429);
    expect(Number(res.headers.get("retry-after"))).toBeGreaterThan(0);
    getAuthUser.mockResolvedValue({ id: "someone-else" });
    expect((await POST(withUrl(req(BANK)))).status).toBe(200);
  });
});
