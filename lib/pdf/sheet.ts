// Builds the printable worksheet model from the same data the site renders.
//
// Pure apart from the (static, bundled) data imports, so the numbering and
// answer key are unit-testable. SERVER ONLY in practice: the print page calls
// it in a server component and hands the result to the client renderer, so
// the whole corpus never ships to the browser.
//
// Five designs (Sheet.style), one model:
//   sat      — SAT bank units and SAT practice tests, laid out like a printed
//              Digital SAT booklet (parts/modules, answer boxes, reference sheet)
//   ib       — IB bank units and IB papers, laid out like an IB exam paper
//              ([Maximum mark: N], part marks in the margin, answer lines)
//   esh      — ЭШ papers, laid out like the official booklet (formula page,
//              one question column with working space beside it, points as
//              group headings), then our own answer sheet
//   standard — the short practice sheets, and the exams of the other courses
//   bank     — the problem bank: lettered parts, two columns, 25 to 30 to a page
//
// Practice sets are write-in, whatever the bank: choices are for exam papers
// (lib/bank-practice.ts).

import type { FigureSpec, GeoDiagramSpec } from "@/lib/genmath-interactive";
import {
  type BankForm,
  type BankTopic,
  localizeTopic,
} from "@/lib/problem-bank";
import { getBankMirrorMn, getBankTopic, getIbBankTopic, getSatBankTopic } from "@/lib/bank-data";
import { ascendingOptions, formAnswerMode, seededOptionOrder } from "@/lib/bank-answer";
import { practiceTopic } from "@/lib/bank-practice";
import { bankParts, partLetter } from "@/lib/bank-slots";
import { wordy } from "@/lib/written-answer";
import { getCourseExam } from "@/lib/course-exam";
import { EXAMS_MN } from "@/lib/course-exam-mn";
import { getTestInfo } from "@/lib/esh-questions";
import { getTestSection2, parseSlotLabel } from "@/lib/esh-section2";
import { getSatTest, type SatQuestion } from "@/lib/sat-test";
import { getIbPaper } from "@/lib/ib-test";
import { pickSheets } from "@/lib/worksheet";
import type { PdfOptions, SetSource } from "./options";

export type SheetStyle = "standard" | "bank" | "sat" | "ib" | "esh";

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
  /** ЭШ: the points heading printed above the first question of a group. */
  heading?: string;
  /** ЭШ section 2: the slot letters to fill (a, b, …), for the answer sheet. */
  slots?: string[];
  /** IB: the question's maximum mark; its parts carry their own marks. */
  marks?: number;
  parts?: SheetPart[];
  /** Answer-key text (may hold $…$ maths). */
  answer: string;
  /** Bank units: this problem's number on the site's unit page ("B7"), so
   *  the step-by-step solution can be found. */
  sitePos?: string;
  /** Generated sheets: the unit the problem comes from. */
  unit?: string;
  /** An answer in words: writing lines instead of a short answer line. */
  written?: boolean;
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
  /** Generated sheets: the short facts under the title (count, time, version). */
  facts?: string[];
  /** Print a "Score ___ / N" field. */
  scoreOf?: number;
  /** Mixed sheets: which problems came from which topic, printed with the key. */
  topics?: { title: string; path: string; items: string[] }[];
  /** IB: paper facts for the cover. */
  ib?: { course: string; level: string; paper: number; minutes: number; totalMarks: number; calculator: boolean };
  /** ЭШ: the variant (header) and the exam line (footer). */
  esh?: { variant: string; exam: string };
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

// ---------------------------------------------------------------------------
// Generated worksheet (problem bank)
// ---------------------------------------------------------------------------

export function resolveBank(slug: string): { topic: BankTopic; topicPath: string; unitPath: (unit: string) => string } | null {
  const course = getBankTopic(slug);
  if (course) return { topic: course, topicPath: `/math/problem-bank/${slug}`, unitPath: (u) => `/math/problem-bank/${slug}/${u}` };
  if (slug === "sat") return { topic: getSatBankTopic(), topicPath: "/practice/sat", unitPath: (u) => `/practice/sat/bank/${u}` };
  if (slug === "ib-sl" || slug === "ib-hl") {
    const tier = slug === "ib-sl" ? "sl" : "hl";
    return { topic: getIbBankTopic(tier), topicPath: `/practice/ib/bank/${tier}`, unitPath: (u) => `/practice/ib/bank/${tier}/${u}` };
  }
  return null;
}


const siteKey = (form: BankForm, vi: number) => `${form.id}:${form.variants[vi]?.id}`;

/** Each problem's number on the unit's page, where the solution opens. */
function sitePositions(practice: BankTopic, unitId: string): Map<string, string> {
  return new Map(
    bankParts(practice, unitId).flatMap((p) => p.order.map((vi, k): [string, string] => [siteKey(p.form, vi), `${p.letter}${k + 1}`])),
  );
}

// Fewer than this many problems a part and the headings outweigh the problems
// (SAT has 20 topics): the bank then runs as one numbered list.
const MIN_PART = 4;

/** Minutes for a generated paper: two a question, to the nearest five. */
export const examMinutes = (count: number) => Math.ceil((count * 2) / 5) * 5;

function setSheet(o: PdfOptions & { source: SetSource }): Sheet | null {
  const s = o.source;
  const found = resolveBank(s.bank);
  if (!found) return null;
  // Mongolian only where a Mongolian mirror exists (SAT, IB and grades 2-4 are
  // English-only): never Mongolian headings around English problems.
  const mirror = o.lang === "mn" ? getBankMirrorMn(found.topic.slug) : null;
  const exam = s.style === "exam";
  const full = mirror ? localizeTopic(found.topic, mirror) : found.topic;
  const practice = practiceTopic(found.topic);
  // IB papers have no multiple choice at all, so their exams are write-in too.
  const choices = exam && !s.bank.startsWith("ib-");
  const topic = choices ? full : mirror ? localizeTopic(practice, practiceTopic(mirror)) : practice;
  const mn = !!mirror;
  const units = s.units.length ? topic.units.filter((u) => s.units.includes(u.id)) : topic.units;
  if (units.length !== (s.units.length || topic.units.length)) return null;
  let picks = pickSheets(topic, units.map((u) => u.id), s.count, s.of, s.seed)?.[s.sheet - 1];
  if (!picks) return null;

  // The problem bank goes part by part: the kinds of problem inside one topic,
  // or the topics of a wider choice. Order inside a part stays as picked.
  const bank = s.style === "bank";
  const kinds = bank && units.length === 1 ? bankParts(topic, units[0].id).map((p) => p.form) : null;
  const parted = bank && s.count >= MIN_PART * (kinds?.length ?? units.length);
  const partOf = (p: { form: BankForm }) => (kinds ? kinds.indexOf(p.form) : units.findIndex((u) => u.id === p.form.unit));
  if (parted) {
    picks = picks.map((p, i) => ({ p, i })).sort((a, b) => partOf(a.p) - partOf(b.p) || a.i - b.i).map((x) => x.p);
  }

  const style: SheetStyle = bank ? "bank" : !exam ? "standard" : s.bank === "sat" ? "sat" : s.bank.startsWith("ib-") ? "ib" : "standard";
  const pos = new Map(units.map((u) => [u.id, sitePositions(practice, u.id)]));

  const items = picks.map(({ form, vi }, i): SheetItem => {
    const v = form.variants[vi];
    const base = {
      n: String(i + 1),
      statement: v.statement,
      geoFigure: v.geoFigure,
      figure: v.figure,
      unit: form.unit,
      sitePos: pos.get(form.unit)?.get(siteKey(form, vi)),
    };
    if (v.answerFormat === "self") return { ...base, spr: true, written: true, answer: v.modelAnswer ?? "" };
    const correct = v.options[v.correctIndex] ?? "";
    // A sentence needs lines; a word or two fits the answer box.
    if (!choices) return { ...base, spr: true, written: wordy(correct) && correct.length > 24, answer: correct };
    if (v.printOpen || formAnswerMode(form) === "numeric") return { ...base, spr: true, answer: correct };
    // The real SAT lists number options from least to greatest.
    const disp = (s.bank === "sat" && ascendingOptions(v)) || seededOptionOrder(v, `${v.id}:${s.seed}`);
    return {
      ...base,
      options: disp.options.map((text, k) => ({ label: LETTERS[k], text })),
      answer: `${LETTERS[disp.correctIndex]}) ${disp.options[disp.correctIndex]}`,
    };
  });

  // A unit written in lettered parts keeps them; every other sheet is one
  // continuous list. No difficulty labels: the order does that (Khas, 23 Dec 2026).
  const parts = !exam && !bank && units.length === 1 && picks.every((p) => !!p.form.part);
  const sections: SheetSection[] = [];
  if (parted) {
    picks.forEach((p, i) => {
      const first = i === 0 || partOf(picks![i - 1]) !== partOf(p);
      if (first) {
        const letter = partLetter(sections.length);
        const challenge = p.form.part === "Challenge";
        sections.push({
          label: mn ? `${letter} хэсэг` : `Part ${letter}`,
          title: !kinds ? units[partOf(p)].title : challenge ? (mn ? "Сорил" : "Challenge") : p.form.title,
          note: kinds ? p.form.instruction : undefined,
          items: [],
        });
      }
      const sec = sections[sections.length - 1];
      items[i].n = `${partLetter(sections.length - 1)}${sec.items.length + 1}`;
      sec.items.push(items[i]);
    });
  } else if (parts) {
    picks.forEach(({ form }, i) => {
      const last = sections[sections.length - 1];
      if (last && i > 0 && picks![i - 1].form === form) return void last.items.push(items[i]);
      const letter = partLetter(sections.length);
      const challenge = form.part === "Challenge";
      const label = challenge ? (mn ? "Сорил" : "Challenge") : mn ? `${letter} хэсэг` : `Part ${letter}`;
      sections.push({ label, title: challenge ? "" : form.title, note: form.instruction, items: [items[i]] });
    });
  } else sections.push({ label: "", title: "", items, minutes: exam ? examMinutes(s.count) : undefined });

  const subject = mn ? topic.titleMn || topic.title : topic.title;
  const whole = units.length === topic.units.length;
  const title = exam
    ? mn ? "Шалгалт" : "Exam"
    : bank && units.length > 1
      ? mn ? "Бодлогын сан" : "Problem bank"
    : units.length === 1
      ? units[0].title
      : mn ? "Холимог дасгал" : "Mixed practice";
  const names = units.map((u) => u.title).join(" · ");
  const facts = [
    mn ? `${items.length} бодлого` : `${items.length} questions`,
    ...(exam ? [mn ? `${examMinutes(s.count)} минут` : `${examMinutes(s.count)} minutes`] : []),
    ...(s.of > 1 ? [mn ? `${s.sheet}-р хувилбар` : `Version ${s.sheet}`] : []),
  ];
  return {
    style,
    lang: mn ? "mn" : "en",
    kicker: subject,
    title,
    subtitle: units.length > 1 && !whole ? names : "",
    tagline: facts.join(" · "),
    facts,
    scoreOf: exam ? items.length : undefined,
    sections,
    topics:
      units.length > 1 && !parted
        ? units
            .map((u) => ({ title: u.title, path: found.unitPath(u.id), items: items.filter((i) => i.unit === u.id).map((i) => i.n) }))
            .filter((t) => t.items.length)
        : undefined,
    solutionsPath: units.length === 1 ? found.unitPath(units[0].id) : found.topicPath,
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
    facts: [mn ? `${items.length} бодлого` : `${items.length} questions`, mn ? `${minutes} минут` : `${minutes} minutes`],
    scoreOf: items.length,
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
  // Points come in runs (1, then 2, then 3), announced above each run.
  part1.forEach((it, i) => {
    if (!it.points || part1[i - 1]?.points === it.points) return;
    let end = i;
    while (part1[end + 1]?.points === it.points) end++;
    it.heading = `Бодлого ${it.n} - ${part1[end].n} тус бүр ${it.points} оноотой.`;
  });
  const sum = (items: SheetItem[]) => items.reduce((a, i) => a + (i.points ?? 0), 0);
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
      label: "Нэгдүгээр хэсэг",
      title: "СОНГОХ ДААЛГАВАР",
      note: `Нэгдүгээр хэсгийн ${part1.length} сонгох даалгавар нь нийт ${sum(part1)} оноотой. Даалгавар тус бүр 5 сонгох хариулттай. Тэдгээрийн зөвхөн нэг зөв хариултыг сонгож, хариултын хуудсанд будаж тэмдэглээрэй. Зураг бодит хэмжээтэй биш байж болохыг анхаараарай.`,
      items: part1,
    },
  ];
  if (part2.length) {
    const problems = Array.from(new Set(s2.map((x) => x.problem)));
    const each = problems.map((pr) => sum(part2.filter((_, i) => s2[i].problem === pr)));
    if (each.every((x) => x === each[0])) part2[0].heading = `Хоёрдугаар хэсгийн бодлого бүр ${each[0]} оноотой.`;
    sections.push({
      label: "Хоёрдугаар хэсэг",
      title: "НӨХӨХ ДААЛГАВАР",
      note: "Хүрээтэй үсэг бүрийн оронд нэг цифр эсвэл тэмдэг тохирно. Хариугаа хариултын хуудасны 2-р хэсэгт бичээрэй. Зураг бодит хэмжээтэй биш байж болохыг анхаараарай.",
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
    esh: {
      variant: info.isPracticeSet ? info.label : (info.label.split(" · ")[1] ?? info.label),
      exam: info.isPracticeSet ? "Элсэлтийн шалгалтын дасгал" : `Элсэлтийн шалгалт ${info.key.slice(0, 4)}`,
    },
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
      note: "Answer **all** questions. Answers must be written within the answer boxes provided. Working may be continued below the lines, if necessary.",
      items: a,
    },
  ];
  if (b.length) {
    sections.push({
      label: "Section B",
      title: "",
      note: "Answer **all** questions on separate paper. Please start each question on a new page.",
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
  if (s.kind === "set") return setSheet({ ...o, source: s });
  if (s.kind === "exam") return examSheet({ ...o, source: s });
  if (s.kind === "esh") return eshSheet({ ...o, source: s });
  if (s.kind === "sat") return satSheet({ ...o, source: s });
  return ibSheet({ ...o, source: s });
}
