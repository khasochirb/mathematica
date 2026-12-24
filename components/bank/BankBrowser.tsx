"use client";

import { useLang } from "@/lib/lang-context";

import { useMemo, useState } from "react";
import Link from "next/link";
import { ArrowLeft, BookOpen, Check, RefreshCw, X, Zap } from "lucide-react";
import MathText from "@/components/esh/MathText";
import GeoDiagram from "@/components/genmath/interactive/GeoDiagram";
import { useAuth } from "@/lib/auth-context";
import { formAnswerMode } from "@/lib/bank-answer";
import {
  type BankTopic,
  type BankUnit,
  type BankForm,
  type BankLevel,
  LEVEL_LABELS,
  recordCheckedResult,
  localizeTopic } from "@/lib/problem-bank";
import { bookFont } from "@/lib/book-font";
import { useFitTables } from "@/lib/fit-tables";
import AnswerPrompt, { type AnswerOutcome } from "./AnswerPrompt";
import { logBankAttempt } from "@/lib/learning-log";
import { type BankChrome, defaultBankChrome, levelLabel } from "./bank-chrome";
import { type BankPart, bankParts } from "@/lib/bank-slots";
import { type CatalogSubject, similarVariant } from "@/lib/worksheet";
import WorksheetBuilder from "@/components/pdf/WorksheetBuilder";
import RatioFigure from "@/components/genmath/interactive/RatioFigure";
import { SelfAnswer } from "./Tutor";

// The unit's problem bank, laid out like a printed one (Khas, 23 Dec 2026):
// lettered parts, each one kind of problem, short problems side by side, as
// many on a screen as stay easy to read. A problem is only its number and its
// text until the student opens it; then the answer box, the verdict and the
// solution appear in place. The practice set and the mixed page are where
// kinds of problem are shuffled together.
export default function BankBrowser({ topic: topicEn, topicMn, unit: unitEn, catalog, chrome }: { topic: BankTopic; topicMn?: BankTopic | null; unit: BankUnit; catalog: CatalogSubject; chrome?: BankChrome }) {
  const { lang } = useLang();
  // Mongolian where the unit's rewrite has shipped; English otherwise.
  const topic = useMemo(() => (lang === "mn" ? localizeTopic(topicEn, topicMn) : topicEn), [lang, topicEn, topicMn]);
  const unit = topic.units.find((u) => u.id === unitEn.id) ?? unitEn;
  const c = chrome ?? defaultBankChrome(topic);
  const mn = lang === "mn";
  const { user } = useAuth();
  const [level, setLevel] = useState<BankLevel>(0);

  const parts = useMemo(() => bankParts(topic, unit.id), [topic, unit.id]);
  const total = parts.reduce((n, p) => n + p.order.length, 0);
  const unitIndex = topic.units.findIndex((u) => u.id === unit.id);
  const link = "inline-flex items-center gap-1.5 text-[13px]";

  return (
    <div className="min-h-screen pt-20" style={{ background: "var(--bg)" }}>
      <div className="mx-auto max-w-6xl px-4 pb-20 pt-6 sm:px-6 lg:px-8">
        <div className="flex items-center gap-3">
          <Link href={c.topicBase} aria-label={mn ? "Буцах" : "Back"} className="rounded-md p-2 transition-colors" style={{ background: "var(--bg-2)", border: "1px solid var(--line)", color: "var(--fg-2)" }}>
            <ArrowLeft className="h-4 w-4" />
          </Link>
          <div className="eyebrow">
            {mn && c.eyebrowMn ? c.eyebrowMn : c.eyebrow} · {topic.title} · {mn ? "Бүлэг" : "Unit"} {unitIndex + 1}
          </div>
        </div>

        <div className="mt-4 flex flex-wrap items-center justify-between gap-x-6 gap-y-3">
          <h1 className="serif" style={{ fontWeight: 400, fontSize: "clamp(26px, 3.4vw, 36px)", letterSpacing: "-0.03em", lineHeight: 1.1, color: "var(--fg)" }}>
            {unit.title}
          </h1>
          <WorksheetBuilder subjects={[catalog]} unitId={unit.id} />
        </div>

        <div className="mt-3 flex flex-wrap items-center gap-x-5 gap-y-2.5">
          <div className="flex flex-wrap gap-1.5">
            {([0, 1, 2, 3] as const).map((lv) => (
              <button
                key={lv}
                type="button"
                aria-pressed={level === lv}
                onClick={() => setLevel(lv)}
                className="gm-press rounded-full px-3 py-1 text-[12.5px]"
                style={
                  level === lv
                    ? { background: "var(--accent)", border: "1px solid var(--accent)", color: "var(--accent-ink, #fff)" }
                    : { background: "var(--bg-2)", border: "1px solid var(--line)", color: "var(--fg-1)" }
                }
              >
                {lv === 0 ? (mn ? "Бүх түвшин" : "All levels") : levelLabel(lv, LEVEL_LABELS, mn)}
              </button>
            ))}
          </div>
          <Link href={`${c.topicBase}/${unit.id}/practice`} className={link} style={{ color: "var(--accent)" }}>
            <Zap className="h-3.5 w-3.5" /> {mn ? "Нэг нэгээр нь бодох" : "Solve one at a time"}
          </Link>
          {c.courseHref && (
            <Link href={`${c.courseHref}/${unit.id}`} className={link} style={{ color: "var(--accent)" }}>
              <BookOpen className="h-3.5 w-3.5" /> {mn ? "Хичээлийг нь давтах" : "Review the lessons"}
            </Link>
          )}
        </div>

        <BankHint mn={mn} total={total} />
        {parts
          .filter((p) => level === 0 || p.form.level === level)
          .map((p) => (
            <PartBlock key={p.form.id} part={p} topic={topic} userId={user?.id} mn={mn} />
          ))}
      </div>
    </div>
  );
}

export function BankHint({ mn, total }: { mn: boolean; total?: number }) {
  return (
    <p className="mt-4 text-[13px]" style={{ color: "var(--fg-2)" }}>
      {mn
        ? `${total ? `${total} бодлого. ` : ""}Бодлого дээр дарж хариугаа бичээд шалгана. `
        : `${total ? `${total} problems. ` : ""}Click a problem to write and check your answer. `}
      <RefreshCw className="-mt-0.5 inline h-3 w-3" /> {mn ? "товч ижил төрлийн өөр бодлого гаргана." : "gives you a similar one."}
    </p>
  );
}

/** Problems side by side: one column on a phone, two on a tablet, three on a desktop. */
export const PROBLEM_GRID = "problem-grid grid gap-x-5 gap-y-0.5 md:grid-cols-2 xl:grid-cols-3";

const FIRST = 12;

function PartBlock({ part, topic, userId, mn }: { part: BankPart; topic: BankTopic; userId?: string | null; mn: boolean }) {
  const [all, setAll] = useState(false);
  const { form, letter, order } = part;
  const shown = all ? order : order.slice(0, part.kinds ?? FIRST);
  const challenge = form.part === "Challenge";
  return (
    <section className="mt-6">
      <div className="mb-1.5 flex flex-wrap items-baseline gap-x-3 pb-1.5" style={{ borderBottom: "1.5px solid var(--accent)" }}>
        <h2 className="text-[15px] font-semibold" style={{ color: "var(--fg)", margin: 0 }}>
          <span style={{ color: "var(--accent)" }}>{mn ? `${letter} хэсэг` : `Part ${letter}`}</span>
          <span className="ml-2.5">{challenge ? (mn ? "Сорил" : "Challenge") : form.title}</span>
        </h2>
        {form.instruction && (
          <p className="text-[13px]" style={{ color: "var(--fg-2)" }}>
            <MathText text={form.instruction} />
          </p>
        )}
      </div>
      <div className={PROBLEM_GRID}>
        {shown.map((vi, i) => (
          <ProblemCell key={vi} topic={topic} form={form} initialIndex={vi} number={`${letter}${i + 1}`} userId={userId} mn={mn} />
        ))}
      </div>
      {shown.length < order.length && (
        <button type="button" onClick={() => setAll(true)} className="mt-1 px-2 py-1 text-[13px]" style={{ color: "var(--accent)" }}>
          {mn ? `Бусад ${order.length - shown.length} бодлогыг харах` : `Show ${order.length - shown.length} more`}
        </button>
      )}
    </section>
  );
}

// One problem. Closed, it is its number and text. Opened, it takes an answer
// first; the solution comes only after one is given or given up on (students
// told us a "show solution" button beside an unsolved problem is too
// tempting). The reroll swaps in a sibling and starts the problem afresh.
export function ProblemCell({
  topic, form, initialIndex, number, userId, mn,
}: {
  topic: BankTopic; form: BankForm; initialIndex: number; number: string; userId?: string | null; mn: boolean;
}) {
  const [idx, setIdx] = useState(initialIndex);
  const [open, setOpen] = useState(false);
  const [outcome, setOutcome] = useState<AnswerOutcome | null>(null);
  const v = form.variants[idx] ?? form.variants[0];
  const statement = useFitTables<HTMLParagraphElement>(v.statement);

  function reroll() {
    setIdx((i) => similarVariant(form, i));
    setOutcome(null);
  }

  function commit(o: AnswerOutcome) {
    setOutcome(o);
    recordCheckedResult(topic, form.id, o.correct, userId);
    // Browse list: no per-problem clock (the page is a list, not one problem
    // at a time), so time is left unrecorded rather than guessed.
    logBankAttempt({
      bank: topic.slug,
      unit: form.unit,
      formId: form.id,
      variantId: v.id,
      answer: v.answerFormat === "self"
        ? { selfMarkedCorrect: o.correct, revealed: o.revealed }
        : { picked: o.picked ?? null, typed: o.typed ?? null, revealed: o.revealed, ...(o.selfMarked && { selfMarkedCorrect: o.correct }) },
      source: "practice",
      timeSpentMs: null,
      hintsUsed: 0,
      viewedSolution: o.revealed,
    });
  }

  function toggle() {
    // Selecting the text of a problem is not a click on it.
    if (!window.getSelection()?.toString()) setOpen((x) => !x);
  }

  return (
    <div className="min-w-0 rounded-lg px-2 py-1.5" style={open ? { background: "var(--bg-1)", boxShadow: "inset 0 0 0 1px var(--line)" } : undefined}>
      <div className="flex items-start gap-1.5">
        <div className="min-w-0 flex-1 cursor-pointer" onClick={toggle}>
          <p ref={statement} className={bookFont.className} style={{ fontSize: 16.5, lineHeight: 1.45, color: "var(--fg)" }}>
            <button
              type="button"
              aria-expanded={open}
              aria-label={mn ? `${number} бодлогын хариу бичих` : `Answer problem ${number}`}
              onClick={(e) => {
                e.stopPropagation();
                setOpen((x) => !x);
              }}
              className="mr-1.5 font-bold"
              style={{ color: open ? "var(--accent)" : "var(--fg)" }}
            >
              {number}.
            </button>
            {outcome && !open && (outcome.correct
              ? <Check aria-label={mn ? "Зөв" : "Correct"} className="-mt-0.5 mr-1 inline h-4 w-4" style={{ color: "#2f9868" }} />
              : <X aria-label={mn ? "Буруу" : "Wrong"} className="-mt-0.5 mr-1 inline h-4 w-4" style={{ color: "#c05a49" }} />)}
            <MathText text={v.statement} />
          </p>
          {v.geoFigure && (
            <div className="mt-1.5" style={{ maxWidth: 220 }}>
              <GeoDiagram spec={v.geoFigure} />
            </div>
          )}
          {v.figure && (
            <div className="mt-1.5" style={{ maxWidth: 320 }}>
              <RatioFigure figure={v.figure} />
            </div>
          )}
        </div>
        <button
          type="button"
          onClick={reroll}
          title={mn ? "Ижил төрлийн өөр бодлого" : "A similar problem"}
          aria-label={mn ? `${number}: ижил төрлийн өөр бодлого` : `${number}: a similar problem`}
          className="gm-press -mr-1 grid h-7 w-7 flex-shrink-0 place-items-center rounded-md opacity-50 hover:opacity-100 focus-visible:opacity-100"
          style={{ color: "var(--fg-2)" }}
        >
          <RefreshCw className="h-3 w-3" />
        </button>
      </div>

      {open && (
        <div className="pb-1.5">
          {v.answerFormat === "self" ? (
            <SelfAnswer key={v.id} model={v.modelAnswer ?? v.options[v.correctIndex]} outcome={outcome} onCommit={commit} mn={mn} />
          ) : (
            <AnswerPrompt key={v.id} variant={v} mode={formAnswerMode(form)} outcome={outcome} onCommit={commit} autoFocus />
          )}
          {outcome && (
            <div className="mt-2.5">
              <p className={bookFont.className} style={{ fontSize: 16, lineHeight: 1.5, color: "var(--fg-1)" }}>
                <b className="block">{mn ? "Хариу: " : "Answer: "}<MathText text={v.options[v.correctIndex]} /></b>
                <MathText text={v.explanation} />
              </p>
              <button type="button" onClick={reroll} className="gm-press mt-2 inline-flex items-center gap-1.5 rounded-full px-3 py-1 text-[12px]" style={{ background: "var(--bg-2)", border: "1px solid var(--line)", color: "var(--fg-1)" }}>
                <RefreshCw className="h-3.5 w-3.5" />
                {outcome.correct
                  ? (mn ? "Ийм бас нэгийг" : "Another like this")
                  : (mn ? "Шинэ тоогоор дахин оролдох" : "Try again with new numbers")}
              </button>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
