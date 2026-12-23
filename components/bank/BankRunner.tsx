"use client";

import { useLang } from "@/lib/lang-context";

import { useMemo, useRef, useState } from "react";
import Link from "next/link";
import { ArrowLeft, ArrowRight, Lightbulb, PencilLine, RotateCcw, Repeat2, Layers, Target } from "lucide-react";
import MathText from "@/components/esh/MathText";
import GeoDiagram from "@/components/genmath/interactive/GeoDiagram";
import RatioFigure from "@/components/genmath/interactive/RatioFigure";
import { useAuth } from "@/lib/auth-context";
import { formAnswerMode, variantAnswerMode } from "@/lib/bank-answer";
import {
  type BankForm,
  type BankVariant,
  type BankTopic,
  type BankUnit,
  type BankSession,
  type BankLevel,
  type BankSummary,
  LEVEL_LABELS,
  initSession,
  currentItem,
  answerCurrent,
  isDone,
  summarize,
  getForm,
  getVariant,
  unitForms,
  saveBankSession, localizeTopic } from "@/lib/problem-bank";
import useScrollToTop from "@/lib/use-scroll-to-top";
import { logBankAttempt } from "@/lib/learning-log";
import AnswerPrompt, { type AnswerOutcome } from "./AnswerPrompt";
import { type BankChrome, defaultBankChrome, levelLabel } from "./bank-chrome";
import { Diagnosis, HintPanel, MethodCard, StepSolution, SelfAnswer, MasteryHeader } from "./Tutor";

type Phase = "setup" | "quiz" | "done" | "part";

// The bank runner, scoped to ONE course unit: pick a level → sweep one
// problem per exam form in the unit → any miss immediately queues a SIMILAR
// problem (sibling variant of the same form) → summary names the forms that
// still need work and can re-drill just those.
export default function BankRunner({ topic: topicEn, topicMn, unit: unitEn, chrome }: { topic: BankTopic; topicMn?: BankTopic | null; unit: BankUnit; chrome?: BankChrome }) {
  const { lang } = useLang();
  // Mongolian where the unit's rewrite has shipped; English otherwise.
  const topic = useMemo(() => (lang === "mn" ? localizeTopic(topicEn, topicMn) : topicEn), [lang, topicEn, topicMn]);
  const unit = topic.units.find((u) => u.id === unitEn.id) ?? unitEn;
  const c = chrome ?? defaultBankChrome(topic);
  const mn = lang === "mn";
  const { user } = useAuth();
  const [phase, setPhase] = useState<Phase>("setup");
  // Part mode (problem-bank-authoring §3): the forms to work through, in order.
  const [partQueue, setPartQueue] = useState<string[] | null>(null);
  const [level, setLevel] = useState<BankLevel>(0);
  const [session, setSession] = useState<BankSession | null>(null);
  const [summary, setSummary] = useState<BankSummary | null>(null);

  const scopedForms = unitForms(topic, unit.id);
  const scopedIds = scopedForms.map((f) => f.id);

  // Long problems leave the viewport scrolled down; every advance (including
  // the queued similar problem) starts the next one at the top.
  useScrollToTop(`${phase}:${session?.pos ?? 0}`, phase === "quiz");

  const item = session ? currentItem(session) : null;
  const form = item ? getForm(topic, item.formId) : null;
  const variantData = item ? getVariant(topic, item.formId, item.variantId) : null;
  // Per FORM, not per variant, so a retry never switches the student from a
  // text box to options mid-drill (lib/bank-answer).
  const mode = useMemo(() => (form ? formAnswerMode(form) : "choice"), [form]);

  function start(lv: BankLevel, formIds?: string[]) {
    const s = initSession(topic, lv, Math.random, formIds ?? scopedIds);
    setLevel(lv);
    setSession(s);
    setSummary(null);
    setPhase("quiz");
  }

  function next(o: AnswerOutcome) {
    if (!session) return;
    const advanced = answerCurrent(topic, session, o.correct);
    if (isDone(advanced)) {
      const sum = summarize(topic, advanced);
      saveBankSession(topic, sum, user?.id);
      setSummary(sum);
      setSession(advanced);
      setPhase("done");
    } else {
      setSession(advanced);
    }
  }

  return (
    <div className="min-h-screen pt-20" style={{ background: "var(--bg)" }}>
      <div className="max-w-2xl mx-auto px-4 sm:px-6 lg:px-8 pt-10 pb-20">
        <div className="flex items-center gap-3 mb-6">
          <Link href={`${c.topicBase}/${unit.id}`} className="p-2 rounded-md transition-colors" style={{ background: "var(--bg-2)", border: "1px solid var(--line)", color: "var(--fg-2)" }}>
            <ArrowLeft className="w-4 h-4" />
          </Link>
          <div className="eyebrow">{mn && c.eyebrowMn ? c.eyebrowMn : c.eyebrow} · {topic.title} · {mn ? "Дасгалын багц" : "Practice set"}</div>
        </div>

        {phase === "setup" && (
          <Setup
            unit={unit}
            forms={scopedForms}
            onStart={start}
            onStartParts={(ids) => {
              setPartQueue(ids);
              setPhase("part");
            }}
            mn={mn}
          />
        )}

        {phase === "part" && partQueue && (
          <PartRun topic={topic} formIds={partQueue} mn={mn} onExit={() => setPhase("setup")} />
        )}

        {phase === "quiz" && session && item && form && variantData && (
          <div>
            <div className="flex items-center justify-between mb-2 text-[12px]" style={{ color: "var(--fg-3)" }}>
              <span className="mono">
                {mn ? "Бодлого" : "Problem"} {session.pos + 1} / {session.queue.length}
              </span>
              <span className="mono">{levelLabel(form.level, LEVEL_LABELS, mn)}</span>
            </div>
            <div className="h-1.5 w-full overflow-hidden rounded-full mb-6" style={{ background: "var(--bg-2)" }}>
              <div className="h-full rounded-full" style={{ width: `${(session.pos / session.queue.length) * 100}%`, background: "var(--accent)", transition: "width 0.4s cubic-bezier(0.22,1,0.36,1)" }} />
            </div>

            <ProblemView
              bank={topic.slug}
              key={`${item.formId}:${item.variantId}:${session.pos}`}
              form={form}
              variant={variantData}
              mode={mode}
              isRetry={item.isRetry}
              salt={String(session.pos)}
              isLast={session.pos + 1 >= session.queue.length}
              mn={mn}
              onNext={(o) => next(o)}
            />
          </div>
        )}

        {phase === "done" && summary && (
          <Summary topic={topic} chrome={c} mn={mn} summary={summary} level={level} onRetake={() => start(level)} onDrill={(ids) => start(0, ids)} />
        )}
      </div>
    </div>
  );
}

// One problem, with its own tutoring state (hints opened, second try, steps
// shown), so moving to the next problem always starts clean.
//
// Scoring is the FIRST committed answer: a second try after the diagnosis is
// for learning and never turns a miss into a hit (lib/problem-bank queues the
// similar problem off that first answer, exactly as before).
function ProblemView({
  bank, form, variant, mode, isRetry, salt, isLast, mn, onNext,
}: {
  /** The bank's slug, for the learning-data log (form.unit gives the unit). */
  bank: string;
  form: BankForm; variant: BankVariant; mode: ReturnType<typeof formAnswerMode>; isRetry: boolean;
  salt: string; isLast: boolean; mn: boolean; onNext: (first: AnswerOutcome) => void;
}) {
  // Learning-data log (lib/learning-log.ts): time on this problem, hints opened.
  const startedAt = useRef(Date.now());
  const hintsOpened = useRef(0);
  const [first, setFirst] = useState<AnswerOutcome | null>(null);
  const [latest, setLatest] = useState<AnswerOutcome | null>(null);
  const [attempt, setAttempt] = useState(1);
  const [showSolution, setShowSolution] = useState(false);

  const answer = variant.options[variant.correctIndex];
  const tutored = Boolean(variant.steps?.length);
  const diagnosis =
    latest && !latest.correct && !latest.revealed && latest.picked != null
      ? variant.whyWrong?.[latest.picked] ?? null
      : null;
  // A tutored problem offers one second try after any wrong answer (with its
  // diagnosis when the answer matches a known mistake). Others behave as before.
  // (Not for a self-marked open answer: the model answer is already shown.)
  const canRetry =
    tutored && variant.answerFormat !== "self" && attempt === 1 && latest !== null && !latest.correct && !latest.revealed;
  const finished = latest !== null && (latest.correct || latest.revealed || !canRetry || showSolution);

  function commit(o: AnswerOutcome) {
    if (!first) setFirst(o);
    setLatest(o);
    if (o.revealed) setShowSolution(true);
    logBankAttempt({
      bank,
      unit: form.unit,
      formId: form.id,
      variantId: variant.id,
      answer: variant.answerFormat === "self"
        ? { selfMarkedCorrect: o.correct, revealed: o.revealed }
        : { picked: o.picked ?? null, typed: o.typed ?? null, revealed: o.revealed },
      source: isRetry ? "review" : "practice",
      timeSpentMs: Date.now() - startedAt.current,
      hintsUsed: hintsOpened.current,
      viewedSolution: o.revealed || showSolution,
    });
  }

  return (
    <div>
      <div className="flex items-center gap-2 flex-wrap mb-2">
        <span className="eyebrow">{form.title}</span>
        {isRetry && (
          <span className="inline-flex items-center gap-1 rounded-full px-2.5 py-0.5 text-[11px] font-medium" style={{ background: "rgba(216,150,32,0.12)", border: "1px solid rgba(216,150,32,0.4)", color: "var(--warn, #d89620)" }}>
            <Repeat2 className="h-3 w-3" /> {mn ? "Ижил төстэй бодлого. Дахин оролдоорой" : "Similar problem — try again"}
          </span>
        )}
      </div>

      <p className="font-sans" style={{ fontSize: 18, lineHeight: 1.5, color: "var(--fg)" }}>
        <MathText text={variant.statement} />
      </p>

      {variant.geoFigure && (
        <div className="mt-4">
          <GeoDiagram spec={variant.geoFigure} />
        </div>
      )}
      {variant.figure && (
        <div className="mt-4">
          <RatioFigure figure={variant.figure} />
        </div>
      )}

      <MethodCard method={form.method} mn={mn} />

      <div className="mt-5">
        {variant.answerFormat === "self" ? (
          <SelfAnswer key={`try${attempt}`} model={variant.modelAnswer ?? answer} outcome={latest} onCommit={commit} mn={mn} />
        ) : (
        <AnswerPrompt
          key={`try${attempt}`}
          variant={variant}
          mode={mode}
          outcome={latest}
          onCommit={commit}
          salt={`${salt}:${attempt}`}
          autoFocus
          hideAnswer={canRetry && !showSolution}
        />
        )}
      </div>

      <HintPanel hints={variant.hints} mn={mn} disabled={finished} onShow={(n) => { hintsOpened.current = n; }} />

      {diagnosis && <Diagnosis text={diagnosis} mn={mn} />}
      {!diagnosis && canRetry && !showSolution && (
        <p className="mt-4 text-[14px]" style={{ color: "var(--fg-2)" }}>
          {mn
            ? "Хариу таарсангүй. Сануулгыг уншаад алхам бүрээ дахин шалгаарай."
            : "That isn't it. Read a hint and check each step again."}
        </p>
      )}

      {latest && !latest.correct && canRetry && !showSolution && (
        <div className="mt-4 flex items-center gap-3 flex-wrap">
          <button
            type="button"
            onClick={() => {
              setAttempt(2);
              setLatest(null);
            }}
            className="btn btn-primary text-[13px]"
          >
            {mn ? "Алдаагаа засаад дахин оролдох" : "Fix it and try again"}
          </button>
          {tutored && (
            <button type="button" onClick={() => setShowSolution(true)} className="btn btn-line text-[13px]">
              {mn ? "Бодолтыг алхам алхмаар харах" : "See the solution step by step"}
            </button>
          )}
        </div>
      )}

      {finished && (
        <>
          {tutored ? (
            latest!.correct && !showSolution ? (
              <div className="mt-4">
                <button
                  type="button"
                  onClick={() => setShowSolution(true)}
                  className="text-[13px]"
                  style={{ color: "var(--accent)", textDecoration: "underline", textUnderlineOffset: 3 }}
                >
                  {mn ? "Бодолтыг алхам алхмаар харах" : "See the solution step by step"}
                </button>
              </div>
            ) : (
              <StepSolution steps={variant.steps!} answer={answer} mn={mn} />
            )
          ) : (
            <div className="mt-4 rounded-xl p-3" style={{ background: "var(--bg-1)", border: "1px solid var(--line)" }}>
              <p className="font-sans" style={{ fontSize: 14, lineHeight: 1.55, color: "var(--fg-1)" }}>
                <b>{mn ? "Хариу: " : "Answer: "}<MathText text={answer} /></b>{" "}
                <MathText text={variant.explanation} />
              </p>
            </div>
          )}
          {latest!.correct && tutored && form.skill && (
            <p className="mt-3 text-[13px]" style={{ color: "var(--fg-2)" }}>
              <b>{mn ? "Гол санаа: " : "Key idea: "}</b>
              <MathText text={form.skill} />
            </p>
          )}
          <div className="mt-5 flex items-center justify-between gap-3">
            <span className="text-[13px]" style={{ color: "var(--fg-3)" }}>
              {first && !first.correct
                ? (mn ? "Дараа нь ижил төстэй бодлого ирнэ: ижил хэлбэр, шинэ тоо." : "A similar problem is queued next — same form, new numbers.")
                : ""}
            </span>
            <button type="button" onClick={() => first && onNext(first)} className="btn btn-primary inline-flex items-center gap-1.5 flex-shrink-0">
              {isLast
                ? (mn ? "Дүнгээ харах" : "See my results")
                : first && !first.correct
                  ? (mn ? "Ижил төстэйг бодох" : "Try a similar one")
                  : (mn ? "Дараагийн бодлого" : "Next problem")}
              <ArrowRight className="h-4 w-4" />
            </button>
          </div>
        </>
      )}
    </div>
  );
}

function partOrder(p?: string) {
  if (!p) return 99;
  return p === "Challenge" ? 50 : p.charCodeAt(0) - 64;
}

function partLabel(p: string, mn: boolean) {
  if (p === "Challenge") return mn ? "Сорилт" : "Challenge";
  return mn ? `${p} хэсэг` : `Part ${p}`;
}

function Setup({ unit, forms, onStart, onStartParts, mn }: { unit: BankUnit; forms: ReturnType<typeof unitForms>; onStart: (lv: BankLevel) => void; onStartParts: (formIds: string[]) => void; mn: boolean }) {
  const parts = forms.filter((f) => f.part).sort((a, b) => partOrder(a.part) - partOrder(b.part));
  if (parts.length > 0) {
    return <PartSetup unit={unit} parts={parts} onStartParts={onStartParts} mn={mn} />;
  }
  const counts = [1, 2, 3].map((lv) => forms.filter((f) => f.level === lv).length);
  const total = forms.length;
  const problems = forms.reduce((n, f) => n + f.variants.length, 0);
  const tutored = forms.some((f) => f.variants.some((v) => v.steps && v.steps.length > 0));
  return (
    <div>
      <h1 className="serif" style={{ fontWeight: 400, fontSize: "clamp(30px, 5vw, 48px)", letterSpacing: "-0.04em", lineHeight: 1.02, color: "var(--fg)" }}>
        {unit.title}
      </h1>
      {unit.blurb && (
        <p className="mt-3" style={{ color: "var(--fg-1)", fontSize: 16, lineHeight: 1.6 }}>
          <MathText text={unit.blurb} />
        </p>
      )}
      <ul className="mt-5 space-y-2" style={{ color: "var(--fg-2)", fontSize: 14 }}>
        <li className="flex items-start gap-2">
          <Layers className="mt-0.5 h-4 w-4 flex-shrink-0" style={{ color: "var(--accent)" }} />
          {mn ? (
            <span><b>{total} төрлийн</b>, нийт {problems} бодлого. Энэ бүлгээс шалгалтад гардаг бүх төрлийн бодлого 1–3 түвшингээр ангилагдсан.</span>
          ) : (
            <span><b>{total} exam forms</b>, {problems} problems — every shape this unit takes on a test, labeled Level 1–3.</span>
          )}
        </li>
        <li className="flex items-start gap-2">
          <PencilLine className="mt-0.5 h-4 w-4 flex-shrink-0" style={{ color: "var(--accent)" }} />
          {mn ? (
            <span><b>Хариугаа өөрөө оруулна</b>: тоо бол бичнэ, тоо биш бол сонголтоос сонгоно. Бодолт нь хариугаа шалгуулсны дараа л нээгдэнэ.</span>
          ) : (
            <span>You <b>enter the answer</b> — typed where it's a number, picked from the options where it isn't. The solution opens after you check, never before.</span>
          )}
        </li>
        {tutored && (
          <li className="flex items-start gap-2">
            <Lightbulb className="mt-0.5 h-4 w-4 flex-shrink-0" style={{ color: "var(--accent)" }} />
            {mn ? (
              <span>Гацвал <b>сануулга</b> авч болно. Буруу хариулбал алдаа хаана байгааг тайлбарлаад, <b>дахин оролдох</b> боломж өгнө. Бодолт нь алхам алхмаар, алхам бүр яагаад ингэдгийг тайлбарласан байна.</span>
            ) : (
              <span>Stuck? Take a <b>hint</b>. Answer wrong and you are told what most likely went wrong, then get <b>a second try</b>. Solutions open step by step, each step saying why.</span>
            )}
          </li>
        )}
        <li className="flex items-start gap-2">
          <Repeat2 className="mt-0.5 h-4 w-4 flex-shrink-0" style={{ color: "var(--accent)" }} />
          {mn ? (
            <span>Алдвал <b>ижил төстэй бодлого</b> шууд гарч ирнэ: төрөл нь ижил, тоо нь өөр. Ингэснээр алдаагаа мартаагүй байхдаа засна.</span>
          ) : (
            <span>Miss one and a <b>similar problem</b> (same form, new numbers) comes right back — you fix the mistake while it's fresh.</span>
          )}
        </li>
        <li className="flex items-start gap-2">
          <Target className="mt-0.5 h-4 w-4 flex-shrink-0" style={{ color: "var(--accent)" }} />
          {mn ? (
            <span>Дүгнэлтэд дахин ажиллах шаардлагатай төрлүүд гарах бөгөөд <b>зөвхөн тэдгээрийг</b> дахин бодож болно.</span>
          ) : (
            <span>The summary names the forms that still need work, and you can re-drill <b>just those</b>.</span>
          )}
        </li>
      </ul>

      <div className="eyebrow mt-8 mb-3">{mn ? "Түвшнээ сонго" : "Choose your level"}</div>
      <div className="grid gap-2.5 sm:grid-cols-2">
        <button type="button" onClick={() => onStart(0)} className="card-edit gm-press p-4 text-left">
          <div className="serif" style={{ fontSize: 17, color: "var(--fg)" }}>{mn ? "Бүх түвшин" : "All levels"}</div>
          <div className="mt-1 text-[13px]" style={{ color: "var(--fg-2)" }}>
            {mn ? `Бүтэн давталт — ${total} хэлбэр, хялбараас нь эхэлнэ.` : `The full sweep — ${total} forms, easiest first.`}
          </div>
        </button>
        {[1, 2, 3]
          .filter((lv) => counts[lv - 1] > 0)
          .map((lv) => (
            <button key={lv} type="button" onClick={() => onStart(lv as BankLevel)} className="card-edit gm-press p-4 text-left">
              <div className="serif" style={{ fontSize: 17, color: "var(--fg)" }}>{levelLabel(lv, LEVEL_LABELS, mn)}</div>
              <div className="mt-1 text-[13px]" style={{ color: "var(--fg-2)" }}>
                {mn ? `Энэ түвшинд ${counts[lv - 1]} хэлбэр.` : `${counts[lv - 1]} form${counts[lv - 1] === 1 ? "" : "s"} at this level.`}
              </div>
            </button>
          ))}
      </div>
    </div>
  );
}

function Summary({
  topic, chrome, mn, summary, level, onRetake, onDrill,
}: {
  topic: BankTopic; chrome: BankChrome; mn: boolean; summary: BankSummary; level: BankLevel; onRetake: () => void; onDrill: (formIds: string[]) => void;
}) {
  const pct = Math.round(summary.accuracy * 100);
  const recovered = summary.forms.filter((f) => f.recovered);
  const clean = summary.forms.filter((f) => f.firstTryCorrect);
  return (
    <div>
      <h1 className="serif" style={{ fontWeight: 400, fontSize: "clamp(28px, 5vw, 44px)", letterSpacing: "-0.04em", lineHeight: 1.05, color: "var(--fg)" }}>
        {mn ? (
          <>{summary.total} бодлогоос <span style={{ color: "var(--accent)" }}>{pct}%</span></>
        ) : (
          <><span style={{ color: "var(--accent)" }}>{pct}%</span> across {summary.total} problems</>
        )}
      </h1>
      <p className="mt-3" style={{ color: "var(--fg-1)", fontSize: 15 }}>
        {mn ? (
          <>
            Эхний оролдлогоор зөв: {clean.length}/{summary.forms.length} хэлбэр
            {recovered.length > 0 && <> · ижил төстэй бодлогоор засагдсан: <b>{recovered.length}</b></>}
            {summary.needsWork.length > 0 && <> · дахин ажиллах: {summary.needsWork.length}</>}.
          </>
        ) : (
          <>
        {clean.length} of {summary.forms.length} forms first try
        {recovered.length > 0 && <> · <b>{recovered.length} recovered</b> on the similar problem</>}
        {summary.needsWork.length > 0 && <> · {summary.needsWork.length} still need work</>}.
          </>
        )}
      </p>

      {summary.perLevel.length > 1 && (
        <div className="mt-6 grid gap-2.5 sm:grid-cols-3">
          {summary.perLevel.map((l) => (
            <div key={l.level} className="rounded-xl p-3" style={{ background: "var(--bg-1)", border: "1px solid var(--line)" }}>
              <div className="text-[12px] mono" style={{ color: "var(--fg-3)" }}>{levelLabel(l.level, LEVEL_LABELS, mn)}</div>
              <div className="serif tabular mt-1" style={{ fontSize: 20, color: "var(--fg)" }}>
                {l.correct}/{l.total}
              </div>
            </div>
          ))}
        </div>
      )}

      {summary.needsWork.length > 0 ? (
        <div className="mt-8">
          <div className="eyebrow mb-3">{mn ? "Эдгээр хэлбэр дээр ажилла" : "Work on these forms"}</div>
          <div className="space-y-2.5">
            {summary.needsWork.map((f) => (
              <div key={f.formId} className="card-edit p-4">
                <div className="flex items-center gap-2 flex-wrap">
                  <p className="serif" style={{ fontSize: 16, color: "var(--fg)" }}>{f.title}</p>
                  <span className="mono text-[10px] uppercase rounded-full px-2 py-0.5" style={{ background: "var(--bg-2)", border: "1px solid var(--line)", color: "var(--fg-3)" }}>
                    {levelLabel(f.level, LEVEL_LABELS, mn)}
                  </span>
                </div>
                <p className="mt-1 text-[13px]" style={{ color: "var(--fg-2)" }}>{f.skill}</p>
              </div>
            ))}
          </div>
          <button
            type="button"
            onClick={() => onDrill(summary.needsWork.map((f) => f.formId))}
            className="btn btn-primary mt-4 inline-flex items-center gap-1.5"
          >
            <Repeat2 className="h-4 w-4" />{" "}
            {mn
              ? `Эдгээр ${summary.needsWork.length} хэлбэрийг дахин дасгалжуулах`
              : `Practice these ${summary.needsWork.length} forms again`}
          </button>
        </div>
      ) : (
        <div className="mt-8 rounded-xl p-4" style={{ background: "var(--accent-wash)", border: "1px solid var(--accent-line)", color: "var(--fg-1)" }}>
          {mn
            ? "Бүх хэлбэр зөв хариугаар төгссөн — энэ багцыг эзэмшсэн. Дараагийн түвшинд шилж, эсвэл өөр сэдэв сонго."
            : "Every form ended on a correct answer — this set is mastered. Step up a level, or take on another topic."}
        </div>
      )}

      {recovered.length > 0 && (
        <div className="mt-8">
          <div className="eyebrow mb-3">{mn ? "Ижил төстэй бодлогоор засагдсан" : "Recovered with a similar problem"}</div>
          <div className="flex flex-wrap gap-2">
            {recovered.map((f) => (
              <span key={f.formId} className="rounded-full px-3 py-1.5 text-[13px]" style={{ background: "var(--bg-2)", border: "1px solid var(--line)", color: "var(--fg-1)" }}>
                {f.title} ✓
              </span>
            ))}
          </div>
        </div>
      )}

      <div className="mt-10 flex items-center gap-3 flex-wrap">
        <button type="button" onClick={onRetake} className="btn btn-line inline-flex items-center gap-1.5">
          <RotateCcw className="h-4 w-4" /> {mn ? "Шинэ багц" : "New set"}{level !== 0 ? ` · ${levelLabel(level, LEVEL_LABELS, mn)}` : ""}
        </button>
        <Link href={chrome.topicBase} className="btn btn-line inline-flex items-center gap-1.5" style={{ textDecoration: "none" }}>
          {mn ? "Бүх бүлэг" : "All units"} <ArrowRight className="h-4 w-4" />
        </Link>
      </div>
    </div>
  );
}

// A bank written to the authoring manual is worked PART BY PART, in order:
// each part is one sub-skill whose problems ramp easiest first, so the order
// is the teaching (problem-bank-authoring §3).
function PartSetup({ unit, parts, onStartParts, mn }: { unit: BankUnit; parts: BankForm[]; onStartParts: (ids: string[]) => void; mn: boolean }) {
  const total = parts.reduce((n, f) => n + f.variants.length, 0);
  return (
    <div>
      <h1 className="serif" style={{ fontWeight: 400, fontSize: "clamp(30px, 5vw, 48px)", letterSpacing: "-0.04em", lineHeight: 1.02, color: "var(--fg)" }}>
        {unit.title}
      </h1>
      <MasteryHeader mastery={unit.mastery} calculator={unit.calculator} mn={mn} />
      <div className="mt-6 flex items-center justify-between gap-3 flex-wrap">
        <div className="eyebrow">{mn ? `${parts.length} хэсэг · ${total} бодлого` : `${parts.length} parts · ${total} problems`}</div>
        <button type="button" onClick={() => onStartParts(parts.map((f) => f.id))} className="btn btn-primary text-[13px]">
          {mn ? "Эхнээс нь дарааллаар бодох" : "Work through from the start"}
        </button>
      </div>
      <div className="mt-3 space-y-2.5">
        {parts.map((f) => (
          <button key={f.id} type="button" onClick={() => onStartParts([f.id])} className="card-edit gm-press w-full p-4 text-left">
            <div className="flex items-baseline justify-between gap-3">
              <span className="serif" style={{ fontSize: 17, color: "var(--fg)" }}>
                <span className="mono text-[12px] mr-2" style={{ color: f.part === "Challenge" ? "var(--warn, #d89620)" : "var(--accent)" }}>
                  {partLabel(f.part!, mn)}
                </span>
                {f.title}
              </span>
              <span className="mono text-[12px] flex-shrink-0" style={{ color: "var(--fg-3)" }}>
                {f.variants.length}
              </span>
            </div>
            {f.instruction && (
              <p className="mt-1 text-[13px]" style={{ color: "var(--fg-2)" }}>
                <MathText text={f.instruction} />
              </p>
            )}
          </button>
        ))}
      </div>
    </div>
  );
}

function PartRun({ topic, formIds, mn, onExit }: { topic: BankTopic; formIds: string[]; mn: boolean; onExit: () => void }) {
  const items = useMemo(
    () =>
      formIds.flatMap((id) => {
        const f = getForm(topic, id);
        return f ? f.variants.map((v) => ({ form: f, variant: v })) : [];
      }),
    [topic, formIds],
  );
  const [pos, setPos] = useState(0);
  const [results, setResults] = useState<boolean[]>([]);
  useScrollToTop(String(pos), true);
  const done = pos >= items.length;
  const cur = items[Math.min(pos, items.length - 1)];

  if (done) {
    const right = results.filter(Boolean).length;
    const byPart = formIds.map((id) => {
      const idx = items.map((it, i) => (it.form.id === id ? i : -1)).filter((i) => i >= 0);
      return { form: getForm(topic, id)!, right: idx.filter((i) => results[i]).length, total: idx.length };
    });
    return (
      <div>
        <h1 className="serif" style={{ fontWeight: 400, fontSize: "clamp(28px, 5vw, 44px)", letterSpacing: "-0.04em", color: "var(--fg)" }}>
          {mn ? (
            <>{items.length} бодлогоос <span style={{ color: "var(--accent)" }}>{right}</span> нь эхний оролдлогоор зөв</>
          ) : (
            <><span style={{ color: "var(--accent)" }}>{right}</span> of {items.length} right first time</>
          )}
        </h1>
        <div className="mt-6 space-y-2">
          {byPart.map((b) => (
            <div key={b.form.id} className="card-edit p-3.5 flex items-center justify-between gap-3">
              <span style={{ color: "var(--fg)" }}>
                <span className="mono text-[12px] mr-2" style={{ color: "var(--accent)" }}>{partLabel(b.form.part ?? "", mn)}</span>
                {b.form.title}
              </span>
              <span className="mono tabular text-[13px]" style={{ color: b.right / b.total < 0.7 ? "#c05a49" : "var(--fg-2)" }}>
                {b.right}/{b.total}
              </span>
            </div>
          ))}
        </div>
        <button type="button" onClick={onExit} className="btn btn-line mt-8">
          {mn ? "Хэсгүүд рүү буцах" : "Back to the parts"}
        </button>
      </div>
    );
  }

  return (
    <div>
      <div className="flex items-center justify-between mb-2 text-[12px]" style={{ color: "var(--fg-3)" }}>
        <span className="mono">
          {partLabel(cur.form.part ?? "", mn)} · {pos + 1} / {items.length}
        </span>
        <button type="button" onClick={onExit} className="mono" style={{ color: "var(--fg-3)", textDecoration: "underline", textUnderlineOffset: 3 }}>
          {mn ? "Хэсгүүд" : "Parts"}
        </button>
      </div>
      <div className="h-1.5 w-full overflow-hidden rounded-full mb-4" style={{ background: "var(--bg-2)" }}>
        <div className="h-full rounded-full" style={{ width: `${(pos / items.length) * 100}%`, background: "var(--accent)", transition: "width 0.4s" }} />
      </div>
      {cur.form.instruction && (pos === 0 || items[pos - 1].form.id !== cur.form.id) && (
        <p className="mb-4 rounded-xl p-3 text-[14px]" style={{ background: "var(--accent-wash)", border: "1px solid var(--accent-line)", color: "var(--fg-1)" }}>
          <b>{partLabel(cur.form.part ?? "", mn)}.</b> <MathText text={cur.form.instruction} />
        </p>
      )}
      <ProblemView
        bank={topic.slug}
        key={`${cur.form.id}:${cur.variant.id}`}
        form={cur.form}
        variant={cur.variant}
        mode={variantAnswerMode(cur.variant)}
        isRetry={false}
        salt="part"
        isLast={pos + 1 >= items.length}
        mn={mn}
        onNext={(o) => {
          setResults((r) => [...r, o.correct]);
          setPos((p) => p + 1);
        }}
      />
    </div>
  );
}
