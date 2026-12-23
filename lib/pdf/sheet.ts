// Builds the printable worksheet model from the same data the site renders.
//
// Pure apart from the (static, bundled) data imports, so the numbering and
// answer key are unit-testable. SERVER ONLY in practice: the print page calls
// it in a server component and hands the result to the client renderer, so
// the whole corpus never ships to the browser.
//
// Four designs (Sheet.style), one model:
//   sat      — SAT bank units and SAT practice tests, laid out like a printed
//              Digital SAT booklet (parts/modules, answer boxes, reference sheet)
//   ib       — IB bank units and IB papers, laid out like an IB exam paper
//              ([Maximum mark: N], part marks in the margin, answer lines)
//   esh      — ЭШ papers, laid out like the ЭШ booklet (points per question,
//              I/II хэсэг, an answer grid)
//   standard — every other bank unit and course exam

import type { FigureSpec, GeoDiagramSpec } from "@/lib/genmath-interactive";
import {
  type BankForm,
  type BankTopic,
  LEVEL_LABELS,
  localizeTopic,
  unitForms,
} from "@/lib/problem-bank";
import { getBankMirrorMn, getBankTopic, getIbBankTopic, getSatBankTopic } from "@/lib/bank-data";
import { formAnswerMode, seededOptionOrder } from "@/lib/bank-answer";
import { buildSlots, spreadIndex } from "@/lib/bank-slots";
import { getCourseExam } from "@/lib/course-exam";
import { EXAMS_MN } from "@/lib/course-exam-mn";
import { getTestInfo } from "@/lib/esh-questions";
import { getTestSection2, parseSlotLabel } from "@/lib/esh-section2";
import { getSatTest, type SatQuestion } from "@/lib/sat-test";
import { getIbPaper } from "@/lib/ib-test";
import type { PdfOptions } from "./options";

export type SheetStyle = "standard" | "sat" | "ib" | "esh";

export type SheetImage = { src: string; width: number; height: number; alt: string };

export type SheetPart = { label: string; body: string; marks: number; answer: string };

export type SheetItem = {
  /** The number printed on the sheet ("7", "2.3"). */
  n: string;
  /** Shared context printed above the item (ЭШ section 2, IB stem). */
  context?: string;
  statement: string;
  options?: { label: string; text: string }[];
  geoFigure?: GeoDiagramSpec;
  figure?: FigureSpec;
  image?: SheetImage;
  /** Student-produced answer: an answer box instead of options. */
  spr?: boolean;
  /** ЭШ: points the question is worth. */
  points?: number;
  /** ЭШ section 2: the slot letters to fill (a, b, …), for the answer sheet. */
  slots?: string[];
  /** IB: the question's maximum mark; its parts carry their own marks. */
  marks?: number;
  parts?: SheetPart[];
  /** Answer-key text (may hold $…$ maths). */
  answer: string;
  /** Bank units: this problem's number on the site's unit page, so the
   *  step-by-step solution can be found. */
  sitePos?: number;
};

export type SheetSection = {
  /** "Part A", "Module 1", "Section A", "I хэсэг". Empty for one-section sheets. */
  label: string;
  /** "Level 1 · Basics". Empty when the label says it all. */
  title: string;
  items: SheetItem[];
  /** Timed sections (SAT modules, course exams). */
  minutes?: number;
  /** Section-level directions printed under the banner. */
  note?: string;
  /** Close the section with a STOP box (SAT modules). */
  stop?: boolean;
};

export type Sheet = {
  style: SheetStyle;
  lang: "mn" | "en";
  /** Small line above the title ("SAT Math Problem Bank", "Дасгалын хуудас"). */
  kicker: string;
  title: string;
  subtitle: string;
  /** One-line description under the title. */
  tagline: string;
  sections: SheetSection[];
  /** IB: paper facts for the cover. */
  ib?: { course: string; level: string; paper: number; minutes: number; totalMarks: number; calculator: boolean };
  /** SAT tests: print the formula reference sheet at the back. */
  reference?: boolean;
  /** Site path with the step-by-step solutions, printed with the key. */
  solutionsPath: string;
  /** "browse": solutions open problem by problem on that page.
   *  "sit": the paper is sat online first, then every solution is shown. */
  solutionsMode: "browse" | "sit";
};

/** Every item in print order. */
export function sheetItems(sheet: Sheet): SheetItem[] {
  return sheet.sections.flatMap((s) => s.items);
}

/** Full tests (SAT test, IB paper, ЭШ paper) put each section on its own
 *  pages, with the section's name in the running header. Bank worksheets
 *  flow part into part, so they keep one page style. */
export function usesNamedPages(sheet: Sheet): boolean {
  return !!sheet.reference || !!sheet.ib || sheet.style === "esh";
}

const LETTERS = ["A", "B", "C", "D", "E", "F"];
const PART_LETTERS = ["A", "B", "C", "D", "E", "F", "G", "H"];

const LEVEL_MN: Record<number, string> = {
  1: "Түвшин 1 · Суурь",
  2: "Түвшин 2 · Стандарт",
  3: "Түвшин 3 · Шалгалт",
};

// ---------------------------------------------------------------------------
// Problem bank unit
// ---------------------------------------------------------------------------

export function resolveBank(slug: string): { topic: BankTopic; unitPath: (unit: string) => string } | null {
  const course = getBankTopic(slug);
  if (course) return { topic: course, unitPath: (u) => `/math/problem-bank/${slug}/${u}` };
  if (slug === "sat") return { topic: getSatBankTopic(), unitPath: (u) => `/practice/sat/bank/${u}` };
  if (slug === "ib-sl" || slug === "ib-hl") {
    const tier = slug === "ib-sl" ? "sl" : "hl";
    return { topic: getIbBankTopic(tier), unitPath: (u) => `/practice/ib/bank/${tier}/${u}` };
  }
  return null;
}

/** The unit's forms in the browse page's order for a level filter. */
export function orderedForms(topic: BankTopic, unitId: string, level: 0 | 1 | 2 | 3): BankForm[] {
  return unitForms(topic, unitId)
    .filter((f) => level === 0 || f.level === level)
    .sort((a, b) => a.level - b.level);
}

function bankSheet(o: PdfOptions & { source: { kind: "bank" } }): Sheet | null {
  const s = o.source;
  const found = resolveBank(s.bank);
  if (!found) return null;
  // Mongolian only where a Mongolian mirror exists (the SAT and IB banks are
  // English-only): never Mongolian headings around English problems.
  const mirror = o.lang === "mn" ? getBankMirrorMn(found.topic.slug) : null;
  const topic = mirror ? localizeTopic(found.topic, mirror) : found.topic;
  const unit = topic.units.find((u) => u.id === s.unit);
  if (!unit) return null;
  const forms = orderedForms(topic, unit.id, s.level);
  if (forms.length === 0) return null;
  const maxRounds = forms.reduce((m, f) => Math.max(m, f.variants.length), 0);
  const siteSlots = buildSlots(forms, maxRounds);
  const style: SheetStyle = s.bank === "sat" ? "sat" : s.bank.startsWith("ib-") ? "ib" : "standard";
  const mn = !!mirror;

  const toItem = (form: BankForm, vi: number, sitePos: number | undefined): SheetItem => {
    const v = form.variants[vi] ?? form.variants[0];
    const base = { n: "", statement: v.statement, geoFigure: v.geoFigure, figure: v.figure, sitePos };
    if (v.answerFormat === "self") return { ...base, spr: true, answer: v.modelAnswer ?? "" };
    const correct = v.options[v.correctIndex] ?? "";
    if (v.printOpen || formAnswerMode(form) === "numeric") return { ...base, spr: true, answer: correct };
    // Same salt as the browse page's AnswerPrompt, so the letters match.
    const disp = seededOptionOrder(v, v.id);
    return {
      ...base,
      options: disp.options.map((text, k) => ({ label: LETTERS[k], text })),
      answer: `${LETTERS[disp.correctIndex]}) ${disp.options[disp.correctIndex]}`,
    };
  };

  let n = 0;
  let sections: SheetSection[];
  const byPart = forms.every((f) => !!f.part);
  if (byPart) {
    // A unit written to the problem-bank manual: lettered parts, each one
    // sub-skill, its variants already in ramp order. Print it the way it is
    // written, part by part, with the part's instruction, and take an even
    // share of each part spread along its ramp (first and last included), so
    // a short sheet still climbs from the easiest item to the hardest.
    const rank = (p: string) => (p === "Challenge" ? "~" : p);
    const order = Array.from(new Set(forms.map((f) => f.part as string))).sort((a, b) => (rank(a) < rank(b) ? -1 : rank(a) > rank(b) ? 1 : 0));
    const partForms = order.map((p) => forms.filter((f) => f.part === p));
    const sizes = partForms.map((fs) => fs.reduce((t, f) => t + f.variants.length, 0));
    const total = sizes.reduce((a, b) => a + b, 0);
    const want = Math.min(s.count, total);
    // Largest-remainder shares, at least one per part, summing to `want`.
    const raw = sizes.map((sz) => (want * sz) / total);
    const share = raw.map((r, i) => Math.min(sizes[i], Math.max(1, Math.floor(r))));
    const byRem = raw.map((r, i) => ({ i, rem: r - Math.floor(r) })).sort((x, y) => y.rem - x.rem);
    for (let k = 0, sum = share.reduce((a, b) => a + b, 0); sum < want && k < 4 * sizes.length; k++) {
      const i = byRem[k % byRem.length].i;
      if (share[i] < sizes[i]) { share[i]++; sum++; }
    }
    const pos = (form: BankForm, vi: number) => {
      const k = siteSlots.findIndex((sl) => sl.form === form && spreadIndex(sl.round, form.variants.length) === vi);
      return k < 0 ? undefined : k + 1;
    };
    sections = partForms.map((fs, i) => {
      const flat = fs.flatMap((f) => f.variants.map((_, vi) => ({ f, vi })));
      const k = share[i];
      const idx = k >= flat.length ? flat.map((_, j) => j) : Array.from({ length: k }, (_, j) => (k === 1 ? 0 : Math.round((j * (flat.length - 1)) / (k - 1))));
      const label = order[i] === "Challenge" ? (mn ? "Сорил" : "Challenge") : mn ? `${order[i]} хэсэг` : `Part ${order[i]}`;
      return {
        label,
        // "Challenge | Challenge": a part whose title is its label says it once.
        title: fs[0].title === label || fs[0].title === order[i] ? "" : fs[0].title,
        note: fs[0].instruction,
        items: idx.map((j) => ({ ...toItem(flat[j].f, flat[j].vi, pos(flat[j].f, flat[j].vi)), n: String(++n) })),
      };
    });
  } else {
    // The site's order is round-robin across every form, so the first N slots
    // are one of each kind before any kind repeats. Take those, then group them
    // by level for print: each part runs easier to harder, like a printed bank.
    const picked = siteSlots.slice(0, s.count).map((slot, i) => ({ slot, sitePos: i + 1 }));
    const levels = Array.from(new Set(picked.map((p) => p.slot.form.level))).sort();
    sections = levels.map((lvl, i) => ({
      label: mn ? `${PART_LETTERS[i]} хэсэг` : `Part ${PART_LETTERS[i]}`,
      title: mn ? LEVEL_MN[lvl] : LEVEL_LABELS[lvl],
      items: picked
        .filter((p) => p.slot.form.level === lvl)
        .map((p) => {
          const f = p.slot.form;
          return { ...toItem(f, spreadIndex(p.slot.round, f.variants.length), p.sitePos), n: String(++n) };
        }),
    }));
  }

  const levelNote = s.level === 0 ? "" : ` · ${mn ? LEVEL_MN[s.level] : LEVEL_LABELS[s.level]}`;
  const kicker =
    style === "sat"
      ? "SAT Math Problem Bank"
      : style === "ib"
        ? `IB Mathematics ${s.bank === "ib-hl" ? "HL" : "SL"} · Problem Bank`
        : mn
          ? "Бодлогын сан"
          : "Problem Bank";
  const key = o.answers === "key";
  const tagline = mn
    ? `${n} бодлого · хэсэг бүр хялбараас хэцүү рүү${key ? " · хариу ард нь" : ""}`
    : style === "sat"
      ? `Digital SAT style • ${n} questions • easier to harder in each part${key ? " • answers at the back" : ""}`
      : `${n} questions • easier to harder in each part${key ? " • answers at the back" : ""}`;
  return {
    style,
    lang: mn ? "mn" : "en",
    kicker,
    title: unit.title,
    subtitle: style === "standard" ? `${mn ? topic.titleMn || topic.title : topic.title}${levelNote}` : levelNote.slice(3),
    tagline,
    sections,
    solutionsPath: found.unitPath(unit.id),
    solutionsMode: "browse",
  };
}

// ---------------------------------------------------------------------------
// Course exam
// ---------------------------------------------------------------------------

function examSheet(o: PdfOptions & { source: { kind: "exam" } }): Sheet | null {
  const en = getCourseExam(o.source.examId);
  if (!en) return null;
  const exam = (o.lang === "mn" ? EXAMS_MN[o.source.examId] : null) ?? en;
  const mn = o.lang === "mn" && exam !== en;
  const items: SheetItem[] = exam.questions.map((q, i) => ({
    n: String(i + 1),
    statement: q.statement,
    options: q.options.map((text, k) => ({ label: LETTERS[k], text })),
    geoFigure: q.geoFigure,
    answer: `${LETTERS[q.correctIndex]}) ${q.options[q.correctIndex]}`,
  }));
  const minutes = exam.meta.minutes;
  return {
    style: "standard",
    lang: mn ? "mn" : "en",
    kicker: mn ? "Хичээлийн шалгалт" : "Course exam",
    title: exam.meta.label,
    subtitle: exam.meta.label.includes(exam.meta.courseTitle) ? "" : exam.meta.courseTitle,
    tagline: mn
      ? `${items.length} бодлого · ${minutes} минут${o.answers === "key" ? " · хариу ард нь" : ""}`
      : `${items.length} questions • ${minutes} minutes${o.answers === "key" ? " • answers at the back" : ""}`,
    sections: [{ label: "", title: "", items, minutes }],
    solutionsPath: `/math/${en.meta.course}/exam`,
    solutionsMode: "sit",
  };
}

// ---------------------------------------------------------------------------
// ЭШ paper (Mongolian only)
// ---------------------------------------------------------------------------

/** `[a]` slots shown as boxes, as on the site's section 2 card. */
export function boxSlots(text: string): string {
  return text.replace(/\[([A-Za-z0-9]+)\]/g, (_m, label: string) => {
    const { prefix, varPart } = parseSlotLabel(label);
    return `${prefix}\\boxed{${varPart}}`;
  });
}

function eshSheet(o: PdfOptions & { source: { kind: "esh" } }): Sheet | null {
  const info = getTestInfo(o.source.testKey);
  if (!info) return null;
  const part1: SheetItem[] = info.data.map((q, i) => {
    const entries = Object.entries(q.options ?? {});
    const answerText = q.options?.[q.answer];
    return {
      n: String(q.questionNumber ?? i + 1),
      statement: q.body,
      options: entries.length ? entries.map(([label, text]) => ({ label, text })) : undefined,
      image: q.figure
        ? { src: q.figure.src, width: q.figure.width, height: q.figure.height, alt: q.figure.alt_mn }
        : undefined,
      // Section 1 points follow difficulty (12 × 1, 12 × 2, 12 × 3 = 72).
      points: typeof q.difficulty === "number" && q.difficulty >= 1 && q.difficulty <= 3 ? q.difficulty : undefined,
      answer: answerText ? `${q.answer}) ${answerText}` : q.answer,
    };
  });
  const s2 = getTestSection2(o.source.testKey) ?? [];
  let lastProblem = "";
  const part2: SheetItem[] = s2.map((it) => {
    const first = it.problem !== lastProblem;
    lastProblem = it.problem;
    return {
      n: `${it.problem}.${it.subproblem}`,
      context: first ? it.context : undefined,
      statement: boxSlots(it.instruction),
      image: first && it.figure
        ? { src: it.figure.src, width: it.figure.width, height: it.figure.height, alt: it.figure.alt_mn }
        : undefined,
      points: it.points,
      slots: it.slots.map((sl) => sl.label),
      answer: it.slots.map((sl) => `$${sl.label} = ${sl.answer}$`).join(", "),
    };
  });
  const sections: SheetSection[] = [
    {
      label: "I хэсэг",
      title: "Сонгох даалгавар",
      note: "Зөв хариултын үсгийг хариултын хуудсанд будна. Даалгавар бүрийн оноог дугаарын доор бичсэн.",
      items: part1,
    },
  ];
  if (part2.length) {
    sections.push({
      label: "II хэсэг",
      title: "Нөхөх даалгавар",
      note: "Хүрээтэй нүд бүрт нэг цифр эсвэл тэмдэг бичнэ.",
      items: part2,
    });
  }
  return {
    style: "esh",
    lang: "mn",
    kicker: "Элсэлтийн ерөнхий шалгалт",
    title: "Математик",
    subtitle: info.label,
    tagline: part2.length
      ? `I хэсэг: ${part1.length} даалгавар · II хэсэг: ${new Set(s2.map((x) => x.problem)).size} бодлого`
      : `${part1.length} даалгавар`,
    sections,
    // The list, not the paper: opening the paper itself starts the timer.
    solutionsPath: `/practice/esh/test?type=${info.isPracticeSet ? "practice" : "previous"}`,
    solutionsMode: "sit",
  };
}

// ---------------------------------------------------------------------------
// SAT practice test (English only)
// ---------------------------------------------------------------------------

function satItem(q: SatQuestion, n: number): SheetItem {
  const spr = q.format === "spr";
  const options = !spr && q.options ? Object.entries(q.options).map(([label, text]) => ({ label, text })) : undefined;
  const answer = spr
    ? (q.acceptedAnswers ?? []).map((a) => `$${a}$`).join(" or ")
    : q.answer && q.options
      ? `${q.answer}) ${q.options[q.answer]}`
      : (q.answer ?? "");
  return {
    n: String(n),
    statement: q.body,
    options,
    spr,
    image: q.figure ? { src: q.figure.src, width: q.figure.width, height: q.figure.height, alt: q.figure.alt_en } : undefined,
    answer,
  };
}

const SAT_DIRECTIONS =
  "**Directions.** The questions in this module address a number of important math skills. A calculator is allowed on every question. " +
  "For multiple-choice questions, circle the one correct answer. For student-produced response questions, write your answer in the box. " +
  "A reference sheet is at the back of this booklet. **Unless otherwise indicated:** all variables and expressions represent real numbers; " +
  "figures are drawn to scale and lie in a plane; the domain of a function $f$ is the set of all real numbers $x$ for which $f(x)$ is a real number.";

function satSheet(o: PdfOptions & { source: { kind: "sat" } }): Sheet | null {
  const t = getSatTest(o.source.testId);
  if (!t) return null;
  const min = t.meta.minutesPerModule;
  // On paper nothing adapts: Module 2 is the harder version, the one a
  // student aiming high meets on test day.
  const m1 = t.module1.map((q, i) => satItem(q, i + 1));
  const m2 = t.module2Hard.map((q, i) => satItem(q, i + 1));
  return {
    style: "sat",
    lang: "en",
    kicker: "SAT Math",
    title: t.meta.label.replace(/^SAT Math\s*/, ""),
    subtitle: "",
    tagline: "Digital SAT format • Math section",
    sections: [
      { label: "Module 1", title: "", items: m1, minutes: min, note: SAT_DIRECTIONS, stop: true },
      { label: "Module 2", title: "", items: m2, minutes: min, note: SAT_DIRECTIONS, stop: true },
    ],
    reference: true,
    solutionsPath: `/practice/sat/test`,
    solutionsMode: "sit",
  };
}

// ---------------------------------------------------------------------------
// IB paper (English only)
// ---------------------------------------------------------------------------

function ibSheet(o: PdfOptions & { source: { kind: "ib" } }): Sheet | null {
  const p = getIbPaper(o.source.testId, o.source.paper);
  if (!p) return null;
  const m = p.meta;
  const toItem = (q: (typeof p.questions)[number]): SheetItem => ({
    n: String(q.number),
    context: q.contextIntro,
    statement: "",
    image: q.figure ? { src: q.figure.src, width: q.figure.width, height: q.figure.height, alt: q.figure.alt_en } : undefined,
    marks: q.maximumMark,
    parts: q.parts.map((pt) => ({ label: pt.label, body: pt.body, marks: pt.marks, answer: pt.answer })),
    answer: q.parts.map((pt) => `(${pt.label}) ${pt.answer}`).join("; "),
  });
  const a = p.questions.filter((q) => q.section !== "B").map(toItem);
  const b = p.questions.filter((q) => q.section === "B").map(toItem);
  const sections: SheetSection[] = [
    {
      label: "Section A",
      title: "",
      note: "Answer **all** questions. Answers must be written within the answer space provided. Working may be continued below the lines, if necessary.",
      items: a,
    },
  ];
  if (b.length) {
    sections.push({
      label: "Section B",
      title: "",
      note: "Answer **all** questions on separate paper. Start each question on a new page.",
      items: b,
    });
  }
  const course = m.course === "aa" ? "Mathematics: analysis and approaches" : "Mathematics: applications and interpretation";
  const level = m.level === "hl" ? "Higher level" : "Standard level";
  const h = Math.floor(m.timeMinutes / 60);
  const mins = m.timeMinutes % 60;
  const time = [h ? `${h} hour${h > 1 ? "s" : ""}` : "", mins ? `${mins} minutes` : ""].filter(Boolean).join(" ");
  return {
    style: "ib",
    lang: "en",
    kicker: course,
    title: level,
    subtitle: `Paper ${m.paper}`,
    tagline: time,
    sections,
    ib: { course, level, paper: m.paper, minutes: m.timeMinutes, totalMarks: m.totalMarks, calculator: m.calculator },
    solutionsPath: `/practice/ib/test`,
    solutionsMode: "sit",
  };
}

export function buildSheet(o: PdfOptions): Sheet | null {
  const s = o.source;
  if (s.kind === "bank") return bankSheet({ ...o, source: s });
  if (s.kind === "exam") return examSheet({ ...o, source: s });
  if (s.kind === "esh") return eshSheet({ ...o, source: s });
  if (s.kind === "sat") return satSheet({ ...o, source: s });
  return ibSheet({ ...o, source: s });
}
