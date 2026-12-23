"use client";

import { useLang } from "@/lib/lang-context";

import { useMemo, useState } from "react";
import Link from "next/link";
import { ArrowLeft, ArrowRight, BookOpen, PencilLine, RefreshCw, Zap } from "lucide-react";
import MathText from "@/components/esh/MathText";
import GeoDiagram from "@/components/genmath/interactive/GeoDiagram";
import { useAuth } from "@/lib/auth-context";
import { type AnswerMode, formAnswerMode } from "@/lib/bank-answer";
import {
  type BankTopic,
  type BankUnit,
  type BankForm,
  type BankLevel,
  LEVEL_LABELS,
  recordCheckedResult,
  unitForms, localizeTopic } from "@/lib/problem-bank";
import { bookFont } from "@/lib/book-font";
import AnswerPrompt, { type AnswerOutcome } from "./AnswerPrompt";
import { logBankAttempt } from "@/lib/learning-log";
import { type BankChrome, defaultBankChrome, levelLabel } from "./bank-chrome";
import { buildSlots, spreadIndex } from "@/lib/bank-slots";
import { catalogSubject, similarVariant } from "@/lib/worksheet";
import WorksheetBuilder from "@/components/pdf/WorksheetBuilder";
import RatioFigure from "@/components/genmath/interactive/RatioFigure";
import { SelfAnswer } from "./Tutor";

// The unit's exercise set, textbook style: a numbered list that INTERLEAVES
// the unit's problem types (round-robin), so consecutive problems are
// different kinds — recognizing which move applies is part of the exercise.
// Sibling variants power the per-problem "new numbers" reroll instead of
// being dumped on the page, and the same siblings feed the practice runner's
// miss→similar loop. Rows are compact (number · statement · actions) like a
// printed problem set; the solution expands inline with self-grading that
// feeds per-form mastery.
export default function BankBrowser({ topic: topicEn, topicMn, unit: unitEn, chrome }: { topic: BankTopic; topicMn?: BankTopic | null; unit: BankUnit; chrome?: BankChrome }) {
  const { lang } = useLang();
  // Mongolian where the unit's rewrite has shipped; English otherwise.
  const topic = useMemo(() => (lang === "mn" ? localizeTopic(topicEn, topicMn) : topicEn), [lang, topicEn, topicMn]);
  const unit = topic.units.find((u) => u.id === unitEn.id) ?? unitEn;
  const c = chrome ?? defaultBankChrome(topic);
  const mn = lang === "mn";
  const { user } = useAuth();
  const [level, setLevel] = useState<BankLevel>(0);

  const allForms = unitForms(topic, unit.id);
  const total = allForms.reduce((n, f) => n + f.variants.length, 0);
  const forms = useMemo(
    () =>
      allForms
        .filter((f) => level === 0 || f.level === level)
        .sort((a, b) => a.level - b.level),
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [topic, unit.id, level],
  );
  const unitIndex = topic.units.findIndex((u) => u.id === unit.id);

  return (
    <div className="min-h-screen pt-20" style={{ background: "var(--bg)" }}>
      <div className="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8 pt-10 pb-20">
        <div className="flex items-center gap-3 mb-6">
          <Link href={c.topicBase} className="p-2 rounded-md transition-colors" style={{ background: "var(--bg-2)", border: "1px solid var(--line)", color: "var(--fg-2)" }}>
            <ArrowLeft className="w-4 h-4" />
          </Link>
          <div className="eyebrow">
            {mn && c.eyebrowMn ? c.eyebrowMn : c.eyebrow} · {topic.title} · {mn ? "Бүлэг" : "Unit"} {unitIndex + 1}
          </div>
        </div>

        <div className="flex flex-wrap items-start justify-between gap-4">
          <h1 className="serif" style={{ fontWeight: 400, fontSize: "clamp(30px, 5vw, 48px)", letterSpacing: "-0.04em", lineHeight: 1.02, color: "var(--fg)" }}>
            {unit.title}
          </h1>
          <div className="flex-shrink-0 mt-2">
            <WorksheetBuilder subjects={[catalogSubject(topicEn, topicMn ?? null)]} unitId={unit.id} />
          </div>
        </div>
        <p className="mt-3" style={{ color: "var(--fg-1)", fontSize: 15.5, maxWidth: "58ch" }}>
          {mn ? (
            <>
              Сурах бичиг шиг холимог дасгал: энэ бүлгийн бүх бодлогын хэлбэр
              холилдож, улам хүндрэх дарааллаар ирнэ. Бодлого бүрийг цаасан дээр
              бодоод <b>хариугаа оруулж шалга</b> — хариугаа өгсний дараа бодолт
              нь нээгдэнэ. Аль ч бодлогын{" "}
              <RefreshCw className="inline h-3.5 w-3.5 -mt-0.5" /> товчийг дарвал
              ижил хэлбэрийн, шинэ тоотой бодлого гарна (нийт {total}).
            </>
          ) : (<>
          A mixed exercise set, like a textbook: every problem type this unit
          covers, shuffled together and getting harder as you go. Work each one
          on paper, then <b>enter your answer to check it</b> — the worked
          solution opens once you&apos;ve committed. Hit{" "}
          <RefreshCw className="inline h-3.5 w-3.5 -mt-0.5" /> on any problem for
          the same kind with new numbers ({total} in the pool).
          </>)}
        </p>

        <div className="mt-5 flex items-center gap-2 flex-wrap">
          {([0, 1, 2, 3] as const).map((lv) => (
            <button
              key={lv}
              type="button"
              onClick={() => setLevel(lv)}
              className="gm-press rounded-full px-3.5 py-1.5 text-[13px]"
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

        <div className="mt-5 grid gap-2 sm:grid-cols-2">
          <Link
            href={`${c.topicBase}/${unit.id}/practice`}
            className="card-edit px-4 py-3 flex items-center gap-2.5 transition-colors"
            style={{ textDecoration: "none" }}
          >
            <Zap className="h-4 w-4 flex-shrink-0" style={{ color: "var(--accent)" }} />
            <span className="flex-1 text-[13px]" style={{ color: "var(--fg-1)" }}>
              {mn ? (
                <><b>Дасгалын багц</b> — шууд үнэлгээ, дахин оролдлоготой сорил.</>
              ) : (
                <><b>Practice set</b> — quiz with instant feedback and retries.</>
              )}
            </span>
            <ArrowRight className="h-4 w-4 flex-shrink-0" style={{ color: "var(--fg-3)" }} />
          </Link>
          {c.courseHref && (
            <Link
              href={`${c.courseHref}/${unit.id}`}
              className="card-edit px-4 py-3 flex items-center gap-2.5 transition-colors"
              style={{ textDecoration: "none" }}
            >
              <BookOpen className="h-4 w-4 flex-shrink-0" style={{ color: "var(--accent)" }} />
              <span className="flex-1 text-[13px]" style={{ color: "var(--fg-1)" }}>
                {mn ? (
                  <>Эхлээд энэ бүлгийн <b>хичээлүүдийг давт</b>.</>
                ) : (
                  <><b>Review the lessons</b> for this unit first.</>
                )}
              </span>
              <ArrowRight className="h-4 w-4 flex-shrink-0" style={{ color: "var(--fg-3)" }} />
            </Link>
          )}
        </div>

        <ExerciseSet key={level} topic={topic} forms={forms} userId={user?.id} mn={mn} />
      </div>
    </div>
  );
}

// ---------------------------------------------------------------------------
// The interleaved, numbered exercise list
// ---------------------------------------------------------------------------

function ExerciseSet({ topic, forms, userId, mn }: { topic: BankTopic; forms: BankForm[]; userId?: string | null; mn: boolean }) {
  const maxRounds = forms.reduce((m, f) => Math.max(m, f.variants.length), 0);
  // Start with enough rounds to feel like a real set (~2 passes over the
  // types, at least 12 problems), never more than exists.
  const initialRounds = Math.min(
    maxRounds,
    Math.max(2, Math.ceil(12 / Math.max(forms.length, 1))),
  );
  const [rounds, setRounds] = useState(initialRounds);

  const slots = buildSlots(forms, Math.min(rounds, maxRounds));
  const totalSlots = buildSlots(forms, maxRounds).length;
  const remaining = totalSlots - slots.length;

  if (forms.length === 0) return null;

  return (
    <div className="mt-8">
      <div className="flex items-baseline justify-between gap-3 mb-1">
        <div className="eyebrow">{mn ? "Дасгалууд" : "Exercises"}</div>
        <span className="mono text-[11px] tabular" style={{ color: "var(--fg-3)" }}>
          {mn ? `${slots.length}/${totalSlots} харагдаж байна` : `${slots.length} of ${totalSlots} shown`}
        </span>
      </div>
      <p className="mb-1 flex items-start gap-1.5 text-[12px]" style={{ color: "var(--fg-3)" }}>
        <PencilLine className="mt-[3px] h-3 w-3 flex-shrink-0" />
        <span>
          {mn ? (
            <>
              Бодоод хариугаа бичээрэй. Хариугаа шалгуулсны дараа бодолт нээгдэнэ.
            </>
          ) : (<>
          Solve it, then write your answer. The solution opens after you check.
          </>)}
        </span>
      </p>
      <div style={{ borderTop: "1px solid var(--line)" }}>
        {slots.map((s, i) => (
          <ExerciseRow
            key={`${s.form.id}:${s.round}`}
            topic={topic}
            form={s.form}
            mode={formAnswerMode(s.form)}
            initialIndex={spreadIndex(s.round, s.form.variants.length)}
            number={i + 1}
            userId={userId}
            mn={mn}
          />
        ))}
      </div>
      {remaining > 0 && (
        <div className="mt-4 flex items-center gap-3">
          <button
            type="button"
            onClick={() => setRounds((r) => r + 1)}
            className="btn btn-line text-[13px]"
          >
            {mn ? "Илүү бодлого" : "More problems"} (+{Math.min(forms.length, remaining)})
          </button>
          <button
            type="button"
            onClick={() => setRounds(maxRounds)}
            className="text-[13px]"
            style={{ color: "var(--fg-2)", textDecoration: "underline", textUnderlineOffset: 3 }}
          >
            {mn ? `Бүгдийг харах (${totalSlots})` : `Show all ${totalSlots}`}
          </button>
        </div>
      )}
    </div>
  );
}

// One numbered exercise: compact row, an answer to commit, and only THEN the
// solution. The reroll swaps in a sibling variant (same type, new numbers)
// and resets the row for a fresh attempt.
//
// There is no bare "Solution" button any more. The old row put reveal one
// click away from an unsolved problem, which a student told us was too
// tempting to resist; the way to the solution now runs through an answer.
export function ExerciseRow({
  topic, form, mode, initialIndex, number, userId, mn, label,
}: {
  topic: BankTopic; form: BankForm; mode: AnswerMode; initialIndex: number; number: number; userId?: string | null; mn: boolean;
  /** The topic a mixed set's problem comes from. */
  label?: string;
}) {
  const [idx, setIdx] = useState(initialIndex);
  const [outcome, setOutcome] = useState<AnswerOutcome | null>(null);
  const v = form.variants[idx] ?? form.variants[0];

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

  return (
    <div className="py-6" style={{ borderBottom: "1px solid var(--line)" }}>
      <div className="flex items-start gap-3">
        <span className="grid h-6 flex-shrink-0 select-none place-items-center rounded-[3px] text-[12.5px] font-semibold tabular" style={{ background: "var(--fg)", color: "var(--bg)", width: 30, marginTop: 1 }}>
          {number}
        </span>
        <div className="flex-1 min-w-0">
          {label && <p className="mb-1 text-[12px]" style={{ color: "var(--fg-2)" }}>{label}</p>}
          <p className={bookFont.className} style={{ fontSize: 18, lineHeight: 1.5, color: "var(--fg)" }}>
            <MathText text={v.statement} />
          </p>
          {v.geoFigure && (
            <div className="mt-2" style={{ maxWidth: 300 }}>
              <GeoDiagram spec={v.geoFigure} />
            </div>
          )}
          {v.figure && (
            <div className="mt-2" style={{ maxWidth: 440 }}>
              <RatioFigure figure={v.figure} />
            </div>
          )}

          {v.answerFormat === "self" ? (
            <div className="mt-3">
              <SelfAnswer key={v.id} model={v.modelAnswer ?? v.options[v.correctIndex]} outcome={outcome} onCommit={commit} mn={mn} />
            </div>
          ) : (
            <AnswerPrompt
              key={v.id}
              variant={v}
              mode={mode}
              outcome={outcome}
              onCommit={commit}
            />
          )}

          {outcome && (
            <div className="mt-2.5 rounded-lg px-3.5 py-3" style={{ background: "var(--bg-1)", border: "1px solid var(--line)" }}>
              <p className={bookFont.className} style={{ fontSize: 16.5, lineHeight: 1.55, color: "var(--fg-1)" }}>
                <b>{mn ? "Хариу: " : "Answer: "}<MathText text={v.options[v.correctIndex]} /></b>{" "}
                <MathText text={v.explanation} />
              </p>
              <p className="mt-1.5 text-[12px]" style={{ color: "var(--fg-3)" }}>
                {form.skill}
              </p>
              <div className="mt-2.5">
                <button type="button" onClick={reroll} className="gm-press inline-flex items-center gap-1.5 rounded-full px-3 py-1 text-[12px]" style={{ background: "var(--bg-2)", border: "1px solid var(--line)", color: "var(--fg-1)" }}>
                  <RefreshCw className="h-3.5 w-3.5" />
                  {outcome.correct
                    ? (mn ? "Ийм бас нэгийг" : "Another like this")
                    : (mn ? "Шинэ тоогоор дахин оролдох" : "Try again with new numbers")}
                </button>
              </div>
            </div>
          )}
        </div>
        <div className="flex items-center gap-1 flex-shrink-0 mt-0.5">
          <button
            type="button"
            onClick={reroll}
            title={mn ? "Ижил хэлбэр, шинэ тоо" : "Same kind, new numbers"}
            aria-label={mn ? "Ижил хэлбэрийн бодлого, шинэ тоогоор" : "Same kind of problem with new numbers"}
            className="gm-press grid h-8 w-8 place-items-center rounded-md"
            style={{ background: "var(--bg-2)", border: "1px solid var(--line)", color: "var(--fg-2)" }}
          >
            <RefreshCw className="h-3.5 w-3.5" />
          </button>
        </div>
      </div>
    </div>
  );
}
